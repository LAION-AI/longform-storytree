#!/usr/bin/env python3
"""4-Tier Hierarchical 800k-Token Long-Form RPG Engine (6 Seasons x 10 Sessions x 5 Beats = 300 Beats).

Designed specifically to sustain ~515k-540k pure Fountain screenplay words (~815k-855k Gemini tokens)
AFTER deterministically stripping all private GM reasoning, latent NPC mind-states, and simulation tokens.

Architecture:
  - Tier 0: Master Campaign Bible (`tier0_campaign_bible.json`)
  - Tier 1: Compact World & Compressed NPC Mind-State Ledger (`tier1_world_simulation_ledger.json`)
  - Tier 2: Verified Session Extracts (`tier2_session_extracts.jsonl`) & Season Recaps (`tier2_season_recaps.json`)
  - Tier 3: Dual-Record Beats (`beats.jsonl`, containing player_input + raw_thinking + npc_mind_states
            + simulation_delta + clean_script) AND Stripped Pure Fountain Screenplays
            (`s01/screenplay/s01_sess-01.fountain` .. `s06/screenplay/s06_sess-10.fountain`
            and `FULL_CLEAN_SCREENPLAY.fountain`)
  - Protocol: Immutable timestamped JSONL logs (`protocol_log.jsonl` + fleet log)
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

RPG_800K_ROOT = REPO_ROOT / "rpg_rollouts_800k"
FLEET_PROTOCOL_LOG = RPG_800K_ROOT / "FLEET_RPG_PROTOCOL_LOG.jsonl"

RPG_CATALOG: dict[str, dict[str, Any]] = {
    "r6_01_glass_harbor_1979": {
        "title": "Glass Harbor 1979",
        "style": "Cold War Spy-Noir Diplomatic RPG (1979-1984 Trieste/Vienna/Lisbon/Helsinki)",
        "protagonist": "Martin Brenner",
        "rating": "18+ Adult HBO Prestige (strictly consenting adults 22+, zero minor sexualization)",
        "seasons": 6,
        "sessions_per_season": 10,
        "beats_per_session": 5,
        "target_words_per_session": 8600,
        "min_words_per_session": 7200,
    },
    "r6_02_iron_marches_440": {
        "title": "Chronicle of the Iron Marches",
        "style": "Low-Fantasy Dynastic War & Border-Keep Intrigue RPG (440-445 IM Custom Calendar)",
        "protagonist": "Rowan Redmayne",
        "rating": "18+ Adult HBO Prestige (strictly consenting adults 22+, zero minor sexualization)",
        "seasons": 6,
        "sessions_per_season": 10,
        "beats_per_session": 5,
        "target_words_per_session": 8600,
        "min_words_per_session": 7200,
    },
    "r6_03_orbital_ward_nine": {
        "title": "Orbital Ward Nine",
        "style": "Hard Sci-Fi & Synth-Ethics Space-Habitat RPG (2043-2048 Lagrange-4 Station Helios-Nine)",
        "protagonist": "Dr. Nadia Okafor",
        "rating": "Clean TV-14 / PG-13 (grounded ethical sci-fi, zero explicit content)",
        "seasons": 6,
        "sessions_per_season": 10,
        "beats_per_session": 5,
        "target_words_per_session": 8600,
        "min_words_per_session": 7200,
    },
    "r6_04_clockwork_cove_chronicles": {
        "title": "The Clockwork Cove Chronicles",
        "style": "Cozy Supernatural Coastal Mystery & Classical Cipher RPG (2025-2027 Maine, EDT/EST)",
        "protagonist": "Sammy Carter",
        "rating": "Strict Clean PG Ages 8-12 (wholesome clever mystery-adventure, zero adult content)",
        "seasons": 6,
        "sessions_per_season": 10,
        "beats_per_session": 5,
        "target_words_per_session": 8600,
        "min_words_per_session": 7200,
    },
    "r6_05_sky_monastery_accord": {
        "title": "The Sky-Monastery Accord",
        "style": "Elemental Martial-Arts & Geopolitical Journey RPG (Y112-Y115 SA Four-Republic Epic)",
        "protagonist": "Taro Windward",
        "rating": "Clean PG-13 / TV-14 (kinetic adventure, spiritual craft, zero explicit content)",
        "seasons": 6,
        "sessions_per_season": 10,
        "beats_per_session": 5,
        "target_words_per_session": 8600,
        "min_words_per_session": 7200,
    },
}

CLICHE_RX = re.compile(
    r"\b(tapestry|testament to|palpable|symphony of|a beat passes|let out a breath|"
    r"didn't realize|unspoken understanding|delve into|kaleidoscope of|"
    r"heart\s+pound(?:ed|ing)|throat\s+(?:tighten(?:ed|ing)|work(?:ed|ing))|"
    r"mouth\s+(?:went|going)\s+dry|jaw\s+(?:clench(?:ed|ing)|tighten(?:ed|ing))|"
    r"eyes\s+(?:widen(?:ed|ing)|narrow(?:ed|ing))|breath\s+(?:caught|catching|ragged)|"
    r"voice\s+(?:trembl(?:ed|ing)|thick\s+with)|swallow(?:ed|ing|s)\s+hard|"
    r"cold\s+sweat|knuckles\s+turn(?:ed|ing)\s+white|shivers?\s+down\s+(?:his|her|their)\s+spine|"
    r"something\s+shifted|for\s+a\s+long\s+moment|couldn't\s+help\s+but|"
    r"emotional\s+engine|recursive\s+loop|operational\s+parameters|background\s+processes)\b",
    re.I,
)
PROMPTONYM_RX = re.compile(
    r"\b(?:Elara|Alara|Lyra|Seraphina|Kael|Kaelen|Cassian|Varek|Malakor|Corvus|Vance|Thorne|Mercer|Blackwell|Hawthorne)\b"
)
SIM_LEAK_RX = re.compile(
    r"(?i)(<think>|</think>|\[GM[\s_-]?NOTE\]|\[SIMULATION\]|\[MIND[\s_-]?STATE\]|"
    r"\"state_change\"|internal_monologue|trust_in_pc|suspicion_score|roll\s+d20|\bDC\s+\d{1,2}\b|"
    r"inside\s+(?:his|her|their)\s+head|she\s+thinks\s*:|he\s+thinks\s*:|"
    r"internally\s+(?:calculating|running\s+a\s+triage)|mentally\s+rehearsing|"
    r"\bSEED_\d{2}\b|\bWR_\d{2}\b|\bRULE_\d{2}\b|\bR0[1-9]\b|\bR1[0-2]\b|\bM2\b|"
    r"\bSeason\s+(?:One|Two|Three|Four|Five|Six|[1-6])\b|\bs0[1-6]_sess-\d{2}\b|"
    r"\bTier\s+[0-3]\b|\bGate-0\b|\bPERMA\b)"
)
STUB_RX = re.compile(
    r"(?i)(\[TBD\]|\[TODO\]|\[INSERT |TO BE CONTINUED IN NEXT PROMPT|Lorem ipsum|"
    r"as an AI language model|\{\{.*?\}\})"
)
SLUG_RX = re.compile(r"(?m)^\s*(INT\.|EXT\.|INT/EXT\.|I/E\.)")
VALID_ENDING_RX = re.compile(
    r"(FADE OUT|SMASH.*BLACK|CUT TO:?|END OF (SESSION|EPISODE|CHAPTER)[^\n]*|THE END|[.!?\)\"'\*\]])\s*$",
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
    rpg_id: str,
    stage: str,
    event_type: str,
    details: dict[str, Any],
    *,
    root: Path = RPG_800K_ROOT,
) -> dict[str, Any]:
    """Append an immutable timestamped protocol event to both per-RPG and fleet logs."""
    entry = {
        "timestamp": _now_iso(),
        "rpg_id": rpg_id,
        "stage": stage,
        "event_type": event_type,
        "details": details,
    }
    _locked_append_jsonl(root / rpg_id / "protocol_log.jsonl", entry)
    _locked_append_jsonl(root / "FLEET_RPG_PROTOCOL_LOG.jsonl", entry)
    return entry


def session_unit_id(season: int, session: int) -> str:
    return f"s{season:02d}_sess-{session:02d}"


def session_screenplay_path(rpg_dir: Path, season: int, session: int) -> Path:
    return rpg_dir / f"s{season:02d}" / "screenplay" / f"s{season:02d}_sess-{session:02d}.fountain"


def strip_reasoning_and_simulation(beat: dict[str, Any]) -> str:
    """Deterministically strip all GM reasoning, latent NPC mind-states, and simulation deltas.

    Returns ONLY the visible player turn + pure Fountain screenplay text for this beat.
    """
    player_input = (beat.get("player_input") or "").strip()
    clean_script = (beat.get("clean_script") or "").strip()
    parts: list[str] = []
    if player_input:
        parts.append(f"[PLAYER ACTION]\n{player_input}")
    if clean_script:
        parts.append(clean_script)
    return "\n\n".join(parts).strip()


def render_session_clean_screenplay(
    beats: list[dict[str, Any]],
    *,
    season: int,
    session: int,
    session_title: str = "",
) -> str:
    """Render a 5-beat session into a pure stripped Fountain screenplay block."""
    blocks: list[str] = []
    for b in beats:
        beat_id = int(b["beat_id"])
        scene_title = (b.get("scene_title") or "").strip()
        clock = (b.get("in_world_timestamp") or "").strip()
        loc = (b.get("location_id") or "").strip()
        header = f"/* BEAT {beat_id:03d} | {scene_title} | {clock} | {loc} */"
        blocks.append(f"{header}\n\n{strip_reasoning_and_simulation(b)}")
    title_hdr = f"Title: {session_title}\n" if session_title else ""
    return f"{title_hdr}\n" + "\n\n".join(blocks).strip() + "\n"


def init_rpg_workspace(rpg_id: str, *, root: Path = RPG_800K_ROOT) -> Path:
    """Initialize 4-tier directory layout and empty artifacts for an 800k-token RPG."""
    if rpg_id not in RPG_CATALOG:
        raise ValueError(f"Unknown rpg_id: {rpg_id}. Must be one of {sorted(RPG_CATALOG)}")
    rdir = root / rpg_id
    for s in range(1, 7):
        (rdir / f"s{s:02d}" / "screenplay").mkdir(parents=True, exist_ok=True)
    for fname, default in [
        ("tier2_season_recaps.json", "{}\n"),
        ("tier2_session_extracts.jsonl", ""),
        ("beats.jsonl", ""),
        ("protocol_log.jsonl", ""),
    ]:
        p = rdir / fname
        if not p.exists():
            p.write_text(default, encoding="utf-8")
    record_protocol_event(
        rpg_id,
        "STAGE_0_INIT",
        "WORKSPACE_INITIALIZED",
        {"catalog": RPG_CATALOG[rpg_id]},
        root=root,
    )
    return rdir


def validate_rpg_session(
    beats: list[dict[str, Any]],
    *,
    season: int,
    session: int,
    min_words: int = 7200,
    max_words: int = 12500,
    expected_beats: int = 5,
    strict_promptonyms: bool = True,
    max_cliche_per_10k: float = 0.0,
) -> dict[str, Any]:
    """Run hard deterministic quality, simulation-separation, and hygiene checks on a 5-beat session."""
    errors: list[str] = []
    warnings: list[str] = []

    if len(beats) != expected_beats:
        errors.append(f"BEAT_COUNT: got {len(beats)}, expected {expected_beats}")
        return {"ok": False, "errors": errors, "warnings": warnings, "metrics": {}}

    expected_start_id = ((season - 1) * 10 + (session - 1)) * expected_beats + 1
    total_visible_words = 0
    total_sim_words = 0
    total_slugs = 0
    all_visible_texts: list[str] = []
    seen_paras: set[str] = set()
    dup_paras = 0

    for offset, beat in enumerate(beats):
        exp_id = expected_start_id + offset
        got_id = int(beat.get("beat_id", -1))
        if got_id != exp_id:
            errors.append(f"BEAT_ID: beat {offset} has beat_id={got_id}, expected {exp_id}")

        for req in ("in_world_timestamp", "scene_title", "location_id", "player_input", "raw_thinking", "npc_mind_states", "clean_script"):
            val = beat.get(req)
            if not val:
                errors.append(f"BEAT_{exp_id:03d}_MISSING: required field `{req}` is empty/missing")

        p_in = str(beat.get("player_input") or "").strip()
        raw_t = str(beat.get("raw_thinking") or "").strip()
        mind_s = beat.get("npc_mind_states")
        sim_d = beat.get("simulation_delta", {})
        c_scr = str(beat.get("clean_script") or "").strip()

        if len(p_in.split()) < 10:
            errors.append(f"BEAT_{exp_id:03d}_SHORT_PLAYER_INPUT: {len(p_in.split())} words (min 10)")
        if len(raw_t.split()) < 25:
            errors.append(f"BEAT_{exp_id:03d}_SHORT_RAW_THINKING: {len(raw_t.split())} words (min 25)")
        if not isinstance(mind_s, dict) or not mind_s:
            errors.append(f"BEAT_{exp_id:03d}_MIND_STATES: npc_mind_states must be a non-empty dict")

        visible = strip_reasoning_and_simulation(beat)
        vis_words = len(visible.split())
        total_visible_words += vis_words
        if vis_words < 1200:
            errors.append(f"BEAT_{exp_id:03d}_SHORT_SCREENPLAY: {vis_words} visible words (min 1200/beat)")

        sim_blob = raw_t + " " + json.dumps(mind_s, ensure_ascii=True) + " " + json.dumps(sim_d, ensure_ascii=True)
        total_sim_words += len(sim_blob.split())

        slugs = len(SLUG_RX.findall(c_scr))
        total_slugs += slugs
        if slugs < 1:
            errors.append(f"BEAT_{exp_id:03d}_NO_SLUGLINE: clean_script must contain >=1 INT./EXT. slugline")

        if not VALID_ENDING_RX.search(c_scr):
            errors.append(f"BEAT_{exp_id:03d}_CUTOFF: clean_script ends mid-sentence: {c_scr[-80:]!r}")

        # Pure ASCII & typography hygiene on visible text
        non_ascii = sum(1 for ch in visible if ord(ch) > 127)
        if non_ascii > 0:
            errors.append(f"BEAT_{exp_id:03d}_NON_ASCII: {non_ascii} non-ASCII chars in visible screenplay")
        if "\u2014" in visible or "\u2013" in visible:
            errors.append(f"BEAT_{exp_id:03d}_DASH: em/en-dash found in visible screenplay")
        if "`" in visible:
            errors.append(f"BEAT_{exp_id:03d}_BACKTICK: backtick found in visible screenplay")
        if "**" in visible:
            errors.append(f"BEAT_{exp_id:03d}_MARKDOWN_BOLD: '**' found in visible screenplay")

        # Hard leakage / simulation bleed / stub check
        sim_leaks = SIM_LEAK_RX.findall(visible)
        if sim_leaks:
            errors.append(f"BEAT_{exp_id:03d}_SIM_OR_META_LEAK: {sim_leaks[:5]}")
        stubs = STUB_RX.findall(visible)
        if stubs:
            errors.append(f"BEAT_{exp_id:03d}_STUB: {stubs[:3]}")
        ext_leaks = extended_leakage_scan(visible)
        if ext_leaks:
            errors.append(f"BEAT_{exp_id:03d}_EXTENDED_LEAKAGE: {ext_leaks[:5]}")

        if strict_promptonyms:
            p_hits = PROMPTONYM_RX.findall(visible)
            if p_hits:
                errors.append(f"BEAT_{exp_id:03d}_PROMPTONYM: {sorted(set(p_hits))[:5]}")

        for para in visible.split("\n\n"):
            norm = re.sub(r"\s+", " ", para).strip()
            if len(norm) >= 120:
                if norm in seen_paras:
                    dup_paras += 1
                seen_paras.add(norm)

        all_visible_texts.append(visible)

    if total_visible_words < min_words:
        errors.append(f"TOO_SHORT_SESSION: {total_visible_words} visible words < min {min_words}")
    if total_visible_words > max_words:
        warnings.append(f"LONG_SESSION: {total_visible_words} visible words > soft max {max_words}")
    if dup_paras > 0:
        errors.append(f"DUPLICATE_PARAGRAPHS: {dup_paras} repeated long paragraphs in session")

    joined = "\n\n".join(all_visible_texts)
    cliche_hits = len(CLICHE_RX.findall(joined))
    cliches_per_10k = round(cliche_hits / max(total_visible_words / 10000.0, 0.1), 2)
    if cliches_per_10k > max_cliche_per_10k:
        errors.append(f"CLICHE_DENSITY: {cliches_per_10k}/10k ({cliche_hits} hits) > {max_cliche_per_10k}/10k")

    return {
        "ok": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "metrics": {
            "visible_words": total_visible_words,
            "est_gemini_tokens": int(round(total_visible_words * 1.58)),
            "stripped_simulation_words": total_sim_words,
            "sluglines": total_slugs,
            "cliche_hits": cliche_hits,
            "cliches_per_10k": cliches_per_10k,
            "dup_paragraphs": dup_paras,
            "sha256_visible": hashlib.sha256(joined.encode("utf-8")).hexdigest()[:16],
        },
    }


def _deep_merge_dict(base: dict[str, Any], delta: dict[str, Any]) -> dict[str, Any]:
    out = dict(base)
    for k, v in delta.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _deep_merge_dict(out[k], v)
        else:
            out[k] = v
    return out


def _read_jsonl(path: Path) -> list[dict[str, Any]]:
    if not path.is_file():
        return []
    return [json.loads(ln) for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]


def _write_jsonl_atomic(path: Path, rows: list[dict[str, Any]]) -> None:
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + ("\n" if rows else ""), encoding="utf-8")
    tmp.replace(path)


def ingest_session(
    rpg_id: str,
    season: int,
    session: int,
    beats: list[dict[str, Any]],
    session_extract: dict[str, Any],
    ledger_delta: dict[str, Any],
    *,
    root: Path = RPG_800K_ROOT,
    min_words: int | None = None,
) -> dict[str, Any]:
    """Validate and atomically ingest a 5-beat RPG session into Tier 3 (beats + stripped screenplay), Tier 2, and Tier 1."""
    rdir = root / rpg_id
    if not rdir.is_dir():
        raise FileNotFoundError(f"RPG workspace not initialized: {rdir}")
    cfg = RPG_CATALOG[rpg_id]
    min_w = min_words if min_words is not None else int(cfg["min_words_per_session"])

    val = validate_rpg_session(beats, season=season, session=session, min_words=min_w)
    if not val["ok"]:
        raise ValueError(f"Session {rpg_id} S{season:02d} Sess{session:02d} FAILED validation: {val['errors']}")

    uid = session_unit_id(season, session)
    title = str(session_extract.get("title") or beats[0].get("scene_title") or uid)

    # Normalize & enrich each beat record before appending/replacing in beats.jsonl
    enriched_beats: list[dict[str, Any]] = []
    for idx, b in enumerate(beats, 1):
        visible = strip_reasoning_and_simulation(b)
        sim_blob = (
            str(b.get("raw_thinking") or "")
            + " "
            + json.dumps(b.get("npc_mind_states") or {}, ensure_ascii=True)
            + " "
            + json.dumps(b.get("simulation_delta") or {}, ensure_ascii=True)
        )
        rec = dict(b)
        rec["beat_id"] = int(b["beat_id"])
        rec["season"] = season
        rec["session"] = session
        rec["beat_in_session"] = idx
        rec["session_unit_id"] = uid
        rec["visible_words"] = len(visible.split())
        rec["stripped_simulation_words"] = len(sim_blob.split())
        enriched_beats.append(rec)

    # 1. Upsert into Tier 3 beats.jsonl (idempotent on beat_id)
    beats_path = rdir / "beats.jsonl"
    existing_beats = _read_jsonl(beats_path)
    replace_ids = {b["beat_id"] for b in enriched_beats}
    kept_beats = [b for b in existing_beats if int(b.get("beat_id", -1)) not in replace_ids]
    all_beats = sorted(kept_beats + enriched_beats, key=lambda x: int(x["beat_id"]))
    _write_jsonl_atomic(beats_path, all_beats)

    # 2. Materialize stripped pure Fountain screenplay for this session
    screenplay_txt = render_session_clean_screenplay(
        enriched_beats, season=season, session=session, session_title=title
    )
    sp_path = session_screenplay_path(rdir, season, session)
    sp_path.parent.mkdir(parents=True, exist_ok=True)
    sp_path.write_text(screenplay_txt, encoding="utf-8")

    # 3. Update Tier 2 session extracts (idempotent on session_unit_id)
    extract_row = {
        "unit_id": uid,
        "season": season,
        "session": session,
        "title": title,
        "beat_ids": [b["beat_id"] for b in enriched_beats],
        "in_world_date_start": enriched_beats[0]["in_world_timestamp"],
        "in_world_date_end": enriched_beats[-1]["in_world_timestamp"],
        "visible_words": val["metrics"]["visible_words"],
        "est_gemini_tokens": val["metrics"]["est_gemini_tokens"],
        "stripped_simulation_words": val["metrics"]["stripped_simulation_words"],
        "sha256_visible": val["metrics"]["sha256_visible"],
        "ingested_at": _now_iso(),
        **{
            k: v
            for k, v in session_extract.items()
            if k not in {"unit_id", "season", "session", "title", "visible_words", "sha256_visible"}
        },
    }
    ext_path = rdir / "tier2_session_extracts.jsonl"
    existing_exts = [r for r in _read_jsonl(ext_path) if r.get("unit_id") != uid]
    existing_exts.append(extract_row)
    existing_exts.sort(key=lambda r: (int(r.get("season", 0)), int(r.get("session", 0))))
    _write_jsonl_atomic(ext_path, existing_exts)

    # 4. Update Tier 1 compressed world & NPC mind-state ledger
    ledger_path = rdir / "tier1_world_simulation_ledger.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.is_file() else {}
    merged = _deep_merge_dict(ledger, ledger_delta)
    merged["last_ingested_session"] = uid
    merged["last_ingested_beat_id"] = enriched_beats[-1]["beat_id"]
    merged["current_in_world_timestamp"] = enriched_beats[-1]["in_world_timestamp"]
    merged["updated_at"] = _now_iso()
    ledger_path.write_text(json.dumps(merged, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # 5. Record immutable protocol event
    record_protocol_event(
        rpg_id,
        "STAGE_1_RPG_GENERATION",
        "SESSION_INGESTED",
        {
            "unit_id": uid,
            "season": season,
            "session": session,
            "beat_ids": [b["beat_id"] for b in enriched_beats],
            "title": title,
            "visible_words": val["metrics"]["visible_words"],
            "est_gemini_tokens": val["metrics"]["est_gemini_tokens"],
            "stripped_simulation_words": val["metrics"]["stripped_simulation_words"],
            "cliches_per_10k": val["metrics"]["cliches_per_10k"],
            "sha256_visible": val["metrics"]["sha256_visible"],
        },
        root=root,
    )
    return {"unit_id": uid, "screenplay_path": str(sp_path), "validation": val}


def export_clean_screenplay(rpg_id: str, *, root: Path = RPG_800K_ROOT) -> dict[str, Any]:
    """Deterministically build FULL_CLEAN_SCREENPLAY.fountain by stripping all reasoning & simulation tokens."""
    rdir = root / rpg_id
    beats = sorted(_read_jsonl(rdir / "beats.jsonl"), key=lambda x: int(x["beat_id"]))
    if not beats:
        raise FileNotFoundError(f"No beats found in {rdir / 'beats.jsonl'}")

    title = RPG_CATALOG.get(rpg_id, {}).get("title", rpg_id)
    blocks: list[str] = [f"Title: {title}\nFormat: Stripped Pure Fountain RPG Screenplay\n"]
    total_vis_words = 0
    total_sim_words = 0

    for b in beats:
        bid = int(b["beat_id"])
        season = int(b.get("season", ((bid - 1) // 50) + 1))
        scene_title = (b.get("scene_title") or "").strip()
        clock = (b.get("in_world_timestamp") or "").strip()
        loc = (b.get("location_id") or "").strip()
        vis = strip_reasoning_and_simulation(b)
        total_vis_words += len(vis.split())
        total_sim_words += int(b.get("stripped_simulation_words", 0))
        hdr = f"-------------------- [beat-{bid:03d}] Season {season} | {scene_title} | {clock} | {loc} --------------------"
        blocks.append(f"{hdr}\n{vis}")

    full_txt = "\n\n".join(blocks).strip() + "\n"
    out_path = rdir / "FULL_CLEAN_SCREENPLAY.fountain"
    out_path.write_text(full_txt, encoding="utf-8")
    return {
        "path": str(out_path),
        "beats": len(beats),
        "visible_words": total_vis_words,
        "est_gemini_tokens": int(round(total_vis_words * 1.58)),
        "stripped_simulation_words": total_sim_words,
        "sha256": hashlib.sha256(full_txt.encode("utf-8")).hexdigest(),
    }


def seal_season(
    rpg_id: str,
    season: int,
    season_recap_md: str,
    *,
    gate0_notes: str = "",
    root: Path = RPG_800K_ROOT,
) -> dict[str, Any]:
    """Seal a completed 10-session (50-beat) RPG season into Tier 2 recaps and compact Tier 1."""
    rdir = root / rpg_id
    exts = [r for r in _read_jsonl(rdir / "tier2_session_extracts.jsonl") if int(r.get("season", 0)) == season]
    if len(exts) != 10:
        raise ValueError(f"Cannot seal {rpg_id} S{season:02d}: expected 10 sessions, found {len(exts)}")

    if "\u2014" in season_recap_md or "\u2013" in season_recap_md:
        raise ValueError("Season recap contains em/en-dash; keep pure ASCII.")
    if any(ord(ch) > 127 for ch in season_recap_md):
        raise ValueError("Season recap contains non-ASCII chars; keep pure ASCII.")

    vis_words = sum(int(r.get("visible_words", 0)) for r in exts)
    sim_words = sum(int(r.get("stripped_simulation_words", 0)) for r in exts)

    recaps_path = rdir / "tier2_season_recaps.json"
    recaps = json.loads(recaps_path.read_text(encoding="utf-8")) if recaps_path.is_file() else {}
    recaps[f"s{season:02d}"] = {
        "season": season,
        "sessions": 10,
        "beats": 50,
        "visible_words": vis_words,
        "est_gemini_tokens": int(round(vis_words * 1.58)),
        "stripped_simulation_words": sim_words,
        "gate0_notes": gate0_notes,
        "recap": season_recap_md.strip(),
        "sealed_at": _now_iso(),
    }
    recaps_path.write_text(json.dumps(recaps, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # Compact Tier 1 ledger record of sealed seasons
    ledger_path = rdir / "tier1_world_simulation_ledger.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.is_file() else {}
    sealed_list = [c for c in ledger.get("sealed_seasons", []) if c.get("season") != season]
    sealed_list.append({"season": season, "visible_words": vis_words, "sealed_at": recaps[f"s{season:02d}"]["sealed_at"]})
    sealed_list.sort(key=lambda x: int(x["season"]))
    ledger["sealed_seasons"] = sealed_list
    ledger["updated_at"] = _now_iso()
    ledger_path.write_text(json.dumps(ledger, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    export_info: dict[str, Any] = {}
    if season == 6:
        export_info = export_clean_screenplay(rpg_id, root=root)

    record_protocol_event(
        rpg_id,
        f"STAGE_1_S{season:02d}_SEAL",
        "SEASON_SEALED",
        {
            "season": season,
            "sessions": 10,
            "beats": 50,
            "visible_words": vis_words,
            "est_gemini_tokens": int(round(vis_words * 1.58)),
            "stripped_simulation_words": sim_words,
            "full_clean_export": export_info,
        },
        root=root,
    )
    return recaps[f"s{season:02d}"]


def build_gm_context(
    rpg_id: str,
    season: int,
    session: int,
    *,
    callback_sessions: list[str] | None = None,
    root: Path = RPG_800K_ROOT,
) -> dict[str, Any]:
    """Assemble the bounded 4-Tier GM + Player Simulation Context for writing Session (season, session).

    Includes:
      - Tier 0: Campaign rules, cast sheet, active seeds, and THIS session's outline
      - Tier 1: Live compressed world & latent NPC mind-state ledger (M2 Fog-of-War!)
      - Tier 2: Sealed prior-season recaps + current-season session extracts
      - Tier 3: Verbatim stripped screenplay of immediately preceding session + targeted callback sessions
    """
    rdir = root / rpg_id
    bible_path = rdir / "tier0_campaign_bible.json"
    bible = json.loads(bible_path.read_text(encoding="utf-8")) if bible_path.is_file() else {}
    ledger_path = rdir / "tier1_world_simulation_ledger.json"
    ledger = json.loads(ledger_path.read_text(encoding="utf-8")) if ledger_path.is_file() else {}
    recaps_path = rdir / "tier2_season_recaps.json"
    recaps = json.loads(recaps_path.read_text(encoding="utf-8")) if recaps_path.is_file() else {}

    all_exts = _read_jsonl(rdir / "tier2_session_extracts.jsonl")
    curr_season_exts = [r for r in all_exts if int(r.get("season", 0)) == season and int(r.get("session", 0)) < session]

    # Immediate previous session verbatim stripped screenplay
    prev_text = ""
    prev_uid = None
    if session > 1:
        prev_uid = session_unit_id(season, session - 1)
        p = session_screenplay_path(rdir, season, session - 1)
        if p.is_file():
            prev_text = p.read_text(encoding="utf-8")
    elif season > 1:
        prev_uid = session_unit_id(season - 1, 10)
        p = session_screenplay_path(rdir, season - 1, 10)
        if p.is_file():
            prev_text = p.read_text(encoding="utf-8")

    callbacks: dict[str, str] = {}
    for cb_uid in callback_sessions or []:
        m = re.match(r"^s(\d{2})_sess-(\d{2})$", cb_uid)
        if m:
            cp = session_screenplay_path(rdir, int(m.group(1)), int(m.group(2)))
            if cp.is_file():
                callbacks[cb_uid] = cp.read_text(encoding="utf-8")

    # Find session plan in Tier 0
    uid = session_unit_id(season, session)
    sess_plan = None
    for s_obj in bible.get("seasons", []):
        if int(s_obj.get("season", 0)) == season:
            for sp in s_obj.get("sessions", []):
                if sp.get("unit_id") == uid or int(sp.get("session", 0)) == session:
                    sess_plan = sp
                    break

    ctx = {
        "rpg_id": rpg_id,
        "target_unit_id": uid,
        "target_beat_range": [
            ((season - 1) * 10 + (session - 1)) * 5 + 1,
            ((season - 1) * 10 + (session - 1)) * 5 + 5,
        ],
        "tier0_session_plan": sess_plan,
        "tier0_hard_rules": bible.get("hard_world_rules", []),
        "tier0_protagonist": bible.get("protagonist", {}),
        "tier0_long_range_seeds": bible.get("long_range_seeds", []),
        "tier1_world_simulation_ledger": ledger,
        "tier2_prior_season_recaps": {k: v for k, v in recaps.items() if int(v.get("season", 99)) < season},
        "tier2_current_season_extracts": curr_season_exts,
        "tier3_previous_session": {"unit_id": prev_uid, "screenplay": prev_text},
        "tier3_callbacks": callbacks,
    }
    approx_words = len(json.dumps(ctx, ensure_ascii=True).split())
    ctx["context_stats"] = {
        "approx_words": approx_words,
        "est_gemini_tokens": int(round(approx_words * 1.58)),
    }
    return ctx


def main() -> None:
    ap = argparse.ArgumentParser(description="4-Tier 800k-Token RPG Engine CLI")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p_init = sub.add_parser("init-all", help="Initialize workspaces for all 5 800k-token RPGs")
    p_init.add_argument("--root", default=str(RPG_800K_ROOT))
    args = ap.parse_args()
    if args.cmd == "init-all":
        for rid in RPG_CATALOG:
            init_rpg_workspace(rid, root=Path(args.root))
        print(json.dumps({"initialized": sorted(RPG_CATALOG)}, indent=2))


if __name__ == "__main__":
    main()
