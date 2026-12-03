#!/usr/bin/env python3
"""4-Tier Hierarchical 6-Season (6x10 = 60 Episode, ~800k Token) StoryTree Engine.

Manages:
  - Tier 0: Master Series Bible & 6-Season Arc Skeleton (`tier0_master_bible.json`)
  - Tier 1: Compact Living Canon & Epistemic Ledger (`tier1_world_ledger.json`)
  - Tier 2: Verified Episode Extracts (`tier2_episode_extracts.jsonl`) & Season Recaps (`tier2_season_recaps.json`)
  - Tier 3: Verbatim Fountain Screenplays (`s01/prose/s01_ep-01.fountain` .. `s06/prose/s06_ep-10.fountain`)
  - Protocol: Immutable timestamped JSONL logs (`protocol_log.jsonl` + fleet log)

Every episode must pass hard quality/hygiene validation on ingest before updating Tier 1 & Tier 2.
"""

from __future__ import annotations

import argparse
import fcntl
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmark_suite.schema import extended_leakage_scan  # noqa: E402

SERIES_6S_ROOT = REPO_ROOT / "series_6season"
FLEET_PROTOCOL_LOG = SERIES_6S_ROOT / "FLEET_PROTOCOL_LOG.jsonl"

SERIES_CATALOG: dict[str, dict[str, Any]] = {
    "s6_01_villa_solstice_84": {
        "title": "Villa Solstice '84",
        "style": "Hotel Paradiso Style (1980s Cold War Spy-Resort Noir & Synthetic Hosts)",
        "rating": "18+ Adult HBO Prestige (strictly consenting adults 22+, zero minor sexualization)",
        "seasons": 6,
        "episodes_per_season": 10,
        "target_words_per_episode": 8400,
        "min_words_per_episode": 7200,
    },
    "s6_02_crown_of_salt_and_ash": {
        "title": "Crown of Salt and Ash",
        "style": "Game of Thrones Style (Multi-POV Feudal-Political & Low-Occult Dynasty Epic)",
        "rating": "18+ Adult HBO Prestige (strictly consenting adults 22+, zero minor sexualization)",
        "seasons": 6,
        "episodes_per_season": 10,
        "target_words_per_episode": 8400,
        "min_words_per_episode": 7200,
    },
    "s6_03_second_skin_protocol": {
        "title": "Second Skin Protocol",
        "style": "Humans Style (Grounded Near-Future Domestic & Institutional Conscious-Synth Drama)",
        "rating": "Clean TV-14 / PG-13 (zero explicit content, grounded emotional/ethical drama)",
        "seasons": 6,
        "episodes_per_season": 10,
        "target_words_per_episode": 8400,
        "min_words_per_episode": 7200,
    },
    "s6_04_pinehollow_almanac": {
        "title": "The Pinehollow Almanac",
        "style": "Gravity Falls Style (Sibling Summer-Mystery Comedy-Adventure & Clockwork Folklore)",
        "rating": "Strict Clean PG Ages 8-12 (zero romance/adult content, wholesome clever mystery-comedy)",
        "seasons": 6,
        "episodes_per_season": 10,
        "target_words_per_episode": 8400,
        "min_words_per_episode": 7200,
    },
    "s6_05_four_tides_chronicle": {
        "title": "The Four Tides Chronicle",
        "style": "Avatar: The Last Airbender Style (Four-Nation Elemental-Craft Journey & Found-Family Epic)",
        "rating": "Clean PG-13 / TV-14 (kinetic adventure, spiritual craft, zero explicit content)",
        "seasons": 6,
        "episodes_per_season": 10,
        "target_words_per_episode": 8400,
        "min_words_per_episode": 7200,
    },
}

CLICHE_RX = re.compile(
    r"\b(tapestry|testament to|palpable|symphony of|a beat passes|let out a breath|"
    r"didn't realize|unspoken understanding|delve into|kaleidoscope of)\b",
    re.I,
)
STUB_RX = re.compile(
    r"(?i)(\[TBD\]|\[TODO\]|\[INSERT |TO BE CONTINUED IN NEXT PROMPT|Lorem ipsum|"
    r"as an AI language model|\{\{.*?\}\})"
)
SLUG_RX = re.compile(r"(?m)^\s*(INT\.|EXT\.|INT/EXT\.|I/E\.)")
VALID_ENDING_RX = re.compile(
    r"(FADE OUT|SMASH.*BLACK|CUT TO:?|END OF (EPISODE|SEASON|BOOK|CHAPTER)[^\n]*|THE END|[.!?\)\"'\*\]`<>])\s*$",
    re.I,
)


def _now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


def _locked_append_jsonl(path: Path, row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as fh:
        fcntl.flock(fh, fcntl.LOCK_EX)
        fh.write(json.dumps(row, ensure_ascii=False) + "\n")
        fh.flush()
        fcntl.flock(fh, fcntl.LOCK_UN)


def record_protocol_event(
    series_id: str,
    stage: str,
    event_type: str,
    details: dict[str, Any],
    *,
    root: Path = SERIES_6S_ROOT,
) -> dict[str, Any]:
    """Append an immutable timestamped protocol event to both per-series and fleet logs."""
    entry = {
        "timestamp": _now_iso(),
        "series_id": series_id,
        "stage": stage,
        "event_type": event_type,
        "details": details,
    }
    _locked_append_jsonl(root / series_id / "protocol_log.jsonl", entry)
    _locked_append_jsonl(root / "FLEET_PROTOCOL_LOG.jsonl", entry)
    return entry


def episode_unit_id(season: int, episode: int) -> str:
    return f"s{season:02d}_ep-{episode:02d}"


def episode_file_path(series_dir: Path, season: int, episode: int) -> Path:
    return series_dir / f"s{season:02d}" / "prose" / f"s{season:02d}_ep-{episode:02d}.fountain"


def init_series(
    series_id: str,
    *,
    master_bible: dict[str, Any] | None = None,
    initial_ledger: dict[str, Any] | None = None,
    root: Path = SERIES_6S_ROOT,
) -> Path:
    """Initialize a 6-season 4-tier series directory structure."""
    meta = SERIES_CATALOG.get(series_id, {
        "title": series_id,
        "style": "Custom 6-Season Series",
        "rating": "TV-14",
        "seasons": 6,
        "episodes_per_season": 10,
        "target_words_per_episode": 8400,
        "min_words_per_episode": 7200,
    })
    sdir = root / series_id
    sdir.mkdir(parents=True, exist_ok=True)
    for s in range(1, int(meta["seasons"]) + 1):
        (sdir / f"s{s:02d}" / "prose").mkdir(parents=True, exist_ok=True)

    t0_path = sdir / "tier0_master_bible.json"
    if master_bible is not None or not t0_path.exists():
        bible_doc = master_bible or {
            "series_id": series_id,
            **meta,
            "created_at": _now_iso(),
            "world_rules": [],
            "calendar_and_timeline": {},
            "main_cast": [],
            "season_arcs": [],
            "long_range_seeds": [],
        }
        t0_path.write_text(json.dumps(bible_doc, indent=2, ensure_ascii=False), encoding="utf-8")

    t1_path = sdir / "tier1_world_ledger.json"
    if initial_ledger is not None or not t1_path.exists():
        ledger_doc = initial_ledger or {
            "series_id": series_id,
            "last_ingested_unit": None,
            "current_in_world_date": "",
            "entities": {},
            "epistemic_matrix": {},
            "object_custody": {},
            "chronology_log": [],
            "open_promises": {},
            "resolved_promises": [],
            "world_rules_active": [],
            "season_compactions": [],
        }
        t1_path.write_text(json.dumps(ledger_doc, indent=2, ensure_ascii=False), encoding="utf-8")

    t2_ext = sdir / "tier2_episode_extracts.jsonl"
    if not t2_ext.exists():
        t2_ext.write_text("", encoding="utf-8")

    t2_rec = sdir / "tier2_season_recaps.json"
    if not t2_rec.exists():
        t2_rec.write_text(json.dumps({}, indent=2, ensure_ascii=False), encoding="utf-8")

    record_protocol_event(
        series_id,
        "STAGE_0_INIT",
        "SERIES_INITIALIZED",
        {"title": meta["title"], "has_bible": master_bible is not None},
        root=root,
    )
    return sdir


def validate_episode_text(
    text: str,
    *,
    min_words: int = 7200,
    min_sluglines: int = 8,
    max_cliche_per_10k: float = 1.5,
) -> dict[str, Any]:
    """Run strict deterministic quality, length, Fountain structure, and hygiene checks on one episode."""
    errors: list[str] = []
    warnings: list[str] = []
    clean = text.strip()
    words = len(clean.split())
    sluglines = len(SLUG_RX.findall(clean))
    em_dashes = clean.count("\u2014")
    en_dashes = clean.count("\u2013")
    perma_hits = len(re.findall(r"\bPERMA\b", clean))
    leak_hits = extended_leakage_scan(clean)
    stub_hits = STUB_RX.findall(clean)
    cliche_hits = CLICHE_RX.findall(clean)
    cliche_rate = (10000.0 * len(cliche_hits) / max(1, words))

    paras = [p.strip() for p in re.split(r"\n\s*\n", clean) if len(p.strip()) > 120]
    dup_paras = len(paras) - len(set(paras))

    tail = clean[-120:] if clean else ""
    ending_ok = bool(VALID_ENDING_RX.search(tail))

    if words < min_words:
        errors.append(f"TOO_SHORT: {words} words < {min_words} minimum")
    if sluglines < min_sluglines:
        errors.append(f"LOW_SLUGLINES: {sluglines} INT./EXT. sluglines < {min_sluglines}")
    if em_dashes > 0:
        errors.append(f"EM_DASH_FOUND: {em_dashes} occurrences of U+2014")
    if en_dashes > 0:
        errors.append(f"EN_DASH_FOUND: {en_dashes} occurrences of U+2013")
    if perma_hits > 0:
        errors.append(f"PERMA_TOKEN_LEAK: {perma_hits} occurrences")
    if leak_hits:
        errors.append(f"LEAKAGE_HITS: {leak_hits[:5]}")
    if stub_hits:
        errors.append(f"STUB_OR_PLACEHOLDER: {stub_hits[:5]}")
    if not ending_ok:
        errors.append(f"ABRUPT_ENDING: tail={tail[-60:]!r}")
    if dup_paras > 0:
        errors.append(f"DUPLICATE_PARAGRAPHS: {dup_paras} duplicate long paragraphs")
    if cliche_rate > max_cliche_per_10k:
        warnings.append(f"CLICHE_DENSITY_HIGH: {cliche_rate:.2f}/10k ({len(cliche_hits)} hits)")

    return {
        "ok": len(errors) == 0,
        "words": words,
        "est_gemini_tokens": int(round(words * 1.58)),
        "sluglines": sluglines,
        "em_dashes": em_dashes,
        "en_dashes": en_dashes,
        "perma_hits": perma_hits,
        "leak_hits": len(leak_hits),
        "dup_paras": dup_paras,
        "cliche_per_10k": round(cliche_rate, 2),
        "ending_ok": ending_ok,
        "errors": errors,
        "warnings": warnings,
    }


def _merge_ledger_delta(ledger: dict[str, Any], delta: dict[str, Any], unit_id: str) -> dict[str, Any]:
    """Apply a structured episode delta to Tier 1 `world_ledger.json`."""
    ledger["last_ingested_unit"] = unit_id
    if delta.get("in_world_date"):
        ledger["current_in_world_date"] = delta["in_world_date"]

    for ent_id, patch in (delta.get("entities_upsert") or {}).items():
        cur = ledger.setdefault("entities", {}).get(ent_id, {})
        if isinstance(cur, dict) and isinstance(patch, dict):
            cur.update(patch)
            cur["last_updated"] = unit_id
            ledger["entities"][ent_id] = cur
        else:
            ledger["entities"][ent_id] = patch

    for char_id, ep_patch in (delta.get("epistemic_updates") or {}).items():
        cur = ledger.setdefault("epistemic_matrix", {}).get(char_id, {"knows": [], "false_beliefs": [], "unaware_of": []})
        if isinstance(ep_patch, dict):
            for key in ("knows", "false_beliefs", "unaware_of"):
                if key in ep_patch:
                    if isinstance(ep_patch[key], list):
                        existing = list(cur.get(key, []))
                        for item in ep_patch[key]:
                            if item not in existing:
                                existing.append(item)
                        cur[key] = existing
                    else:
                        cur[key] = ep_patch[key]
            for rem in ep_patch.get("remove_false_beliefs") or []:
                cur["false_beliefs"] = [x for x in cur.get("false_beliefs", []) if rem not in str(x)]
            for rem in ep_patch.get("remove_unaware_of") or []:
                cur["unaware_of"] = [x for x in cur.get("unaware_of", []) if rem not in str(x)]
            cur["last_updated"] = unit_id
            ledger["epistemic_matrix"][char_id] = cur

    for obj_id, custody in (delta.get("object_custody_updates") or {}).items():
        cur = ledger.setdefault("object_custody", {}).get(obj_id, {"history": []})
        if isinstance(custody, dict):
            holder = custody.get("holder", cur.get("holder"))
            status = custody.get("status", cur.get("status"))
            note = custody.get("note", "")
            cur["holder"] = holder
            cur["status"] = status
            cur.setdefault("history", []).append({"unit_id": unit_id, "holder": holder, "note": note})
            ledger["object_custody"][obj_id] = cur
        else:
            ledger["object_custody"][obj_id] = {"holder": str(custody), "unit_id": unit_id}

    if delta.get("chronology_entry"):
        clog = ledger.setdefault("chronology_log", [])
        # Replace existing entry for same unit_id on re-ingest
        clog = [c for c in clog if c.get("unit_id") != unit_id]
        clog.append({
            "unit_id": unit_id,
            "date": delta.get("in_world_date", ""),
            "summary": delta["chronology_entry"],
        })
        ledger["chronology_log"] = clog

    for pid, pinfo in (delta.get("open_promises_add") or {}).items():
        ledger.setdefault("open_promises", {})[pid] = {
            "planted_in": unit_id,
            **(pinfo if isinstance(pinfo, dict) else {"description": str(pinfo)}),
        }

    for pid in (delta.get("resolve_promises") or []):
        prev = ledger.setdefault("open_promises", {}).pop(pid, None)
        ledger.setdefault("resolved_promises", []).append({
            "promise_id": pid,
            "resolved_in": unit_id,
            "planted_in": prev.get("planted_in") if isinstance(prev, dict) else None,
        })

    for rule in (delta.get("world_rules_add") or []):
        if rule not in ledger.setdefault("world_rules_active", []):
            ledger["world_rules_active"].append(rule)

    return ledger


def ingest_episode(
    series_id: str,
    season: int,
    episode: int,
    title: str,
    screenplay_text: str,
    extract_400_600w: str,
    ledger_delta: dict[str, Any],
    *,
    callbacks_used: list[str] | None = None,
    min_words: int | None = None,
    root: Path = SERIES_6S_ROOT,
) -> dict[str, Any]:
    """Validate and atomically ingest one episode into Tier 3, updating Tier 1, Tier 2, and protocol logs."""
    sdir = root / series_id
    if not sdir.is_dir():
        raise FileNotFoundError(f"Series not initialized: {sdir}")

    meta = SERIES_CATALOG.get(series_id, {})
    mw = min_words if min_words is not None else int(meta.get("min_words_per_episode", 7200))
    val = validate_episode_text(screenplay_text, min_words=mw)
    if not val["ok"]:
        record_protocol_event(
            series_id,
            "STAGE_1_GENERATION",
            "EPISODE_REJECTED",
            {"unit_id": episode_unit_id(season, episode), "validation": val},
            root=root,
        )
        raise ValueError(f"Episode {episode_unit_id(season, episode)} failed validation: {val['errors']}")

    ext_words = len(extract_400_600w.split())
    if ext_words < 180:
        raise ValueError(f"Tier-2 extract too short ({ext_words} words; target 400-600w)")
    if "\u2014" in extract_400_600w or "\u2013" in extract_400_600w:
        raise ValueError("Tier-2 extract contains em/en-dash")

    uid = episode_unit_id(season, episode)
    ep_path = episode_file_path(sdir, season, episode)
    ep_path.parent.mkdir(parents=True, exist_ok=True)
    ep_path.write_text(screenplay_text.strip() + "\n", encoding="utf-8")

    # Update season expose.json metadata for story_loader compatibility
    exp_path = sdir / f"s{season:02d}" / "expose.json"
    expose = json.loads(exp_path.read_text(encoding="utf-8")) if exp_path.exists() else {"season": season, "episode_exposes": {}}
    expose.setdefault("episode_exposes", {})[uid] = {
        "unit_id": uid,
        "season": season,
        "episode": episode,
        "title": title,
        "words": val["words"],
        "in_world_date": ledger_delta.get("in_world_date", ""),
        "callbacks_used": callbacks_used or [],
    }
    exp_path.write_text(json.dumps(expose, indent=2, ensure_ascii=False), encoding="utf-8")

    # Update Tier 1 Living World Ledger
    t1_path = sdir / "tier1_world_ledger.json"
    ledger = json.loads(t1_path.read_text(encoding="utf-8"))
    ledger = _merge_ledger_delta(ledger, ledger_delta, uid)
    t1_path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")

    # Upsert Tier 2 Episode Extract (deduplicated by unit_id)
    t2_path = sdir / "tier2_episode_extracts.jsonl"
    existing_lines = [
        json.loads(ln)
        for ln in t2_path.read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    existing_lines = [x for x in existing_lines if x.get("unit_id") != uid]
    existing_lines.append({
        "unit_id": uid,
        "season": season,
        "episode": episode,
        "title": title,
        "in_world_date": ledger_delta.get("in_world_date", ""),
        "words": val["words"],
        "extract_words": ext_words,
        "callbacks_used": callbacks_used or [],
        "extract": extract_400_600w.strip(),
        "sha256": hashlib.sha256(screenplay_text.strip().encode("utf-8")).hexdigest()[:16],
    })
    existing_lines.sort(key=lambda x: (int(x["season"]), int(x["episode"])))
    t2_path.write_text(
        "\n".join(json.dumps(x, ensure_ascii=False) for x in existing_lines) + "\n",
        encoding="utf-8",
    )

    record_protocol_event(
        series_id,
        "STAGE_1_GENERATION",
        "EPISODE_INGESTED",
        {
            "unit_id": uid,
            "title": title,
            "words": val["words"],
            "est_gemini_tokens": val["est_gemini_tokens"],
            "sluglines": val["sluglines"],
            "cliche_per_10k": val["cliche_per_10k"],
            "callbacks_used": callbacks_used or [],
        },
        root=root,
    )
    return {"unit_id": uid, "path": str(ep_path), "validation": val}


def seal_season(
    series_id: str,
    season: int,
    season_recap_md: str,
    *,
    gate0_notes: str = "",
    compact_resolved_history: bool = True,
    root: Path = SERIES_6S_ROOT,
) -> dict[str, Any]:
    """Verify all 10 episodes of a season, write Tier 2 Season Master Recap, and compact Tier 1 ledger."""
    sdir = root / series_id
    season_key = f"s{season:02d}"
    ep_stats = []
    missing = []
    for ep in range(1, 11):
        p = episode_file_path(sdir, season, ep)
        if not p.exists():
            missing.append(episode_unit_id(season, ep))
            continue
        v = validate_episode_text(p.read_text(encoding="utf-8"))
        if not v["ok"]:
            raise ValueError(f"Season {season} episode {ep} failed re-check: {v['errors']}")
        ep_stats.append({"unit_id": episode_unit_id(season, ep), "words": v["words"], "sluglines": v["sluglines"]})
    if missing:
        raise FileNotFoundError(f"Cannot seal {series_id} {season_key}; missing episodes: {missing}")

    if "\u2014" in season_recap_md or "\u2013" in season_recap_md:
        raise ValueError("Season recap contains em/en-dash")

    rec_path = sdir / "tier2_season_recaps.json"
    recaps = json.loads(rec_path.read_text(encoding="utf-8"))
    total_w = sum(x["words"] for x in ep_stats)
    recaps[season_key] = {
        "season": season,
        "sealed_at": _now_iso(),
        "episodes": len(ep_stats),
        "words": total_w,
        "est_gemini_tokens": int(round(total_w * 1.58)),
        "gate0_notes": gate0_notes,
        "recap": season_recap_md.strip(),
    }
    rec_path.write_text(json.dumps(recaps, indent=2, ensure_ascii=False), encoding="utf-8")

    # Compact Tier 1 ledger at season boundary (keep all active state & long-range seeds, trim verbose per-obj history > 4 entries)
    t1_path = sdir / "tier1_world_ledger.json"
    ledger = json.loads(t1_path.read_text(encoding="utf-8"))
    if compact_resolved_history:
        for obj_id, oinfo in (ledger.get("object_custody") or {}).items():
            if isinstance(oinfo, dict) and isinstance(oinfo.get("history"), list) and len(oinfo["history"]) > 6:
                oinfo["history"] = [oinfo["history"][0]] + oinfo["history"][-5:]
    ledger.setdefault("season_compactions", []).append({
        "season": season,
        "sealed_at": _now_iso(),
        "words_in_season": total_w,
        "open_promises_count": len(ledger.get("open_promises") or {}),
        "entities_count": len(ledger.get("entities") or {}),
    })
    t1_path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False), encoding="utf-8")

    record_protocol_event(
        series_id,
        "STAGE_1_SEASON_GATE0",
        "SEASON_SEALED",
        {
            "season": season,
            "words": total_w,
            "est_gemini_tokens": int(round(total_w * 1.58)),
            "gate0_notes": gate0_notes[:300],
        },
        root=root,
    )
    return recaps[season_key]


def build_writer_context(
    series_id: str,
    target_season: int,
    target_episode: int,
    *,
    callback_unit_ids: list[str] | None = None,
    rolling_full_episodes: int = 2,
    root: Path = SERIES_6S_ROOT,
) -> dict[str, Any]:
    """Assemble the bounded 4-Tier Writer Context Pack for writing `target_season`/`target_episode`."""
    sdir = root / series_id
    t0 = json.loads((sdir / "tier0_master_bible.json").read_text(encoding="utf-8"))
    t1 = json.loads((sdir / "tier1_world_ledger.json").read_text(encoding="utf-8"))
    t2_recaps = json.loads((sdir / "tier2_season_recaps.json").read_text(encoding="utf-8"))
    t2_extracts = [
        json.loads(ln)
        for ln in (sdir / "tier2_episode_extracts.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]

    # Collect all prior completed episodes in order
    prior_eps: list[tuple[int, int, Path]] = []
    for s in range(1, target_season + 1):
        max_e = 10 if s < target_season else (target_episode - 1)
        for e in range(1, max_e + 1):
            p = episode_file_path(sdir, s, e)
            if p.exists():
                prior_eps.append((s, e, p))

    rolling = prior_eps[-rolling_full_episodes:] if rolling_full_episodes > 0 else []
    rolling_texts = {
        episode_unit_id(s, e): p.read_text(encoding="utf-8")
        for s, e, p in rolling
    }

    callbacks: dict[str, str] = {}
    for cuid in (callback_unit_ids or []):
        if cuid in rolling_texts:
            continue
        m = re.match(r"s(\d{2})_ep-(\d{2})", cuid)
        if m:
            cp = episode_file_path(sdir, int(m.group(1)), int(m.group(2)))
            if cp.exists():
                callbacks[cuid] = cp.read_text(encoding="utf-8")

    # Assemble clean markdown context pack
    sections = [
        f"# 4-TIER WRITER CONTEXT PACK: {series_id} -> Target {episode_unit_id(target_season, target_episode)}",
        "## TIER 0: MASTER SERIES BIBLE & 6-SEASON ARC SKELETON\n```json\n" + json.dumps(t0, indent=2, ensure_ascii=False) + "\n```",
        "## TIER 1: COMPACT LIVING WORLD & EPISTEMIC LEDGER\n```json\n" + json.dumps(t1, indent=2, ensure_ascii=False) + "\n```",
    ]
    if t2_recaps:
        sections.append("## TIER 2A: COMPLETED SEASON MASTER RECAPS\n" + "\n\n".join(
            f"### {k.upper()} ({v['words']}w)\n{v['recap']}" for k, v in sorted(t2_recaps.items())
        ))
    # Include all episode extracts for the current season (plus compact list of earlier seasons)
    cur_season_ext = [x for x in t2_extracts if int(x["season"]) == target_season]
    earlier_ext = [x for x in t2_extracts if int(x["season"]) < target_season]
    if earlier_ext:
        sections.append("## TIER 2B: PRIOR-SEASON EPISODE EXTRACTS\n" + "\n\n".join(
            f"#### {x['unit_id']} — {x['title']} ({x.get('in_world_date', '')})\n{x['extract']}" for x in earlier_ext
        ))
    if cur_season_ext:
        sections.append("## TIER 2C: CURRENT-SEASON EPISODE EXTRACTS\n" + "\n\n".join(
            f"#### {x['unit_id']} — {x['title']} ({x.get('in_world_date', '')})\n{x['extract']}" for x in cur_season_ext
        ))
    if rolling_texts:
        sections.append("## TIER 3A: ROLLING FULL-TEXT (RECENT EPISODES)\n" + "\n\n".join(
            f"=== [{uid}] ===\n{txt}" for uid, txt in rolling_texts.items()
        ))
    if callbacks:
        sections.append("## TIER 3B: SELECTIVE VERBATIM CALLBACKS (EARLIER SEASONS)\n" + "\n\n".join(
            f"=== CALLBACK [{uid}] ===\n{txt}" for uid, txt in callbacks.items()
        ))

    packed = "\n\n".join(sections)
    w = len(packed.split())
    return {
        "target_unit_id": episode_unit_id(target_season, target_episode),
        "rolling_units": list(rolling_texts.keys()),
        "callback_units": list(callbacks.keys()),
        "extracts_included": len(t2_extracts),
        "context_words": w,
        "est_context_tokens": int(round(w * 1.58)),
        "context_text": packed,
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="StoryTree 4-Tier 6-Season Pipeline CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p_init = sub.add_parser("init-all", help="Initialize all 5 flagship 6-season series folders")
    p_init.add_argument("--root", type=Path, default=SERIES_6S_ROOT)

    p_val = sub.add_parser("validate-ep", help="Validate one .fountain file")
    p_val.add_argument("file", type=Path)
    p_val.add_argument("--min-words", type=int, default=7200)

    p_ctx = sub.add_parser("context", help="Inspect writer context pack stats for a target episode")
    p_ctx.add_argument("series_id")
    p_ctx.add_argument("--season", type=int, required=True)
    p_ctx.add_argument("--episode", type=int, required=True)
    p_ctx.add_argument("--callbacks", nargs="*", default=[])

    args = ap.parse_args()
    if args.cmd == "init-all":
        for sid in SERIES_CATALOG:
            p = init_series(sid, root=args.root)
            print("Initialized:", p)
    elif args.cmd == "validate-ep":
        res = validate_episode_text(args.file.read_text(encoding="utf-8"), min_words=args.min_words)
        print(json.dumps(res, indent=2))
        sys.exit(0 if res["ok"] else 1)
    elif args.cmd == "context":
        ctx = build_writer_context(args.series_id, args.season, args.episode, callback_unit_ids=args.callbacks)
        print(json.dumps({k: v for k, v in ctx.items() if k != "context_text"}, indent=2))


if __name__ == "__main__":
    main()
