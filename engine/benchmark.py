"""Benchmark assembly, anti-slop scanning, leakage auditing, and MMB-48 fork builder."""

from __future__ import annotations

import hashlib
import json
import re
from pathlib import Path
from typing import Any

from .schemas import MMB48_IDS, MMB48_STATUSES

# --------------------------------------------------------------------------
# Anti-Slop & Restraint-Tic Scanner (from reference/prose_constraints.md)
# --------------------------------------------------------------------------

BANNED_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("somatic:mouth_dry", re.compile(r"\bmouth\s+(?:went|was|felt)\s+dry\b", re.I)),
    ("somatic:throat_tight", re.compile(r"\bthroat\s+tightened\b|\blump\s+in\s+(?:her|his|their)\s+throat\b", re.I)),
    ("somatic:jaw_tight", re.compile(r"\bjaw\s+(?:tightened|clenched)\b", re.I)),
    ("somatic:stomach_drop", re.compile(r"\bstomach\s+dropped\b", re.I)),
    ("somatic:blood_cold", re.compile(r"\bblood\s+(?:ran|went)\s+cold\b", re.I)),
    ("somatic:heart_hammer", re.compile(r"\b(?:heart\s+(?:hammered|pounded)|pulse\s+quickened)\b", re.I)),
    ("somatic:breath_caught", re.compile(r"\bbreath\s+caught\b", re.I)),
    ("somatic:chest_tight", re.compile(r"\bchest\s+tightened\b", re.I)),
    ("somatic:knuckles_white", re.compile(r"\bknuckles\s+(?:turned\s+)?white\b|\bfingers\s+tightened\s+around\b", re.I)),
    ("somatic:eyes_flicked", re.compile(r"\b(?:eyes|gaze)\s+flicked\b|\beyes\s+snapped\s+open\b|\bsqueezed\s+(?:her|his|their)\s+eyes\s+shut\b", re.I)),
    ("somatic:shiver_spine", re.compile(r"\bshivers?\s+(?:down|up)\b.*\bspine\b|\bskin\s+crawled\b", re.I)),
    ("somatic:felt_mix", re.compile(r"\bfelt\s+a\s+mix\s+of\b", re.I)),
    ("rhetoric:not_just_but", re.compile(r"\bnot\s+just\b[^.!?]{1,80}\bbut\b|\bit\s+wasn['’]t\s+[^.!?]{1,50}\.\s*it\s+was\b", re.I)),
    ("cliche:phrase", re.compile(
        r"\b(?:couldn['’]t\s+help\s+but|despite\s+(?:herself|himself)|a\s+testament\s+to|"
        r"tapestry|kaleidoscope|cacophony|ethereal|delve|myriad|"
        r"the\s+air\s+was\s+(?:filled|thick)\s+with|like\s+a\s+physical\s+blow|"
        r"barely\s+above\s+a\s+whisper|voice\s+thick\s+with|chuckled\s+darkly)\b",
        re.I,
    )),
    ("tag:voice_modifier", re.compile(r"\bsaid,\s*(?:her|his|their)?\s*voice\s+(?:low|flat|rough|tight|trembling|quiet|steady)\b", re.I)),
    ("verb:banned_speech", re.compile(r"\b(?:rasped|hissed|purred|growled|wheezed|droned|stammered|shrieked)\b", re.I)),
    ("cliche:fantasy_slop", re.compile(r"\b(?:obsidian|crackled\s+with\s+ozone|shattered\s+veil|hollow\s+crown|iron\s+spire|whispering\s+shadows)\b", re.I)),
]

RESTRAINT_TICS: list[tuple[str, re.Pattern[str]]] = [
    ("silence", re.compile(r"\b(?:nobody\s+said\s+anything|without\s+saying\s+anything|says\s+nothing|said\s+nothing)\b|\(silence\)", re.I)),
    ("long_look", re.compile(r"\b(?:for\s+a\s+long\s+time|a\s+beat\s+too\s+long|stares\s+at\s+\w+\s+for\s+a\s+long)\b", re.I)),
    ("hand_flat", re.compile(r"\b(?:hand\s+flat\s+on|sets\s+(?:her|his|their)\s+palm\s+flat)\b", re.I)),
    ("clock_time", re.compile(r"\b(?:ten\s+past|quarter\s+past|half\s+past|\d{1,2}:\d{2}\s*(?:a\.?m\.?|p\.?m\.?))\b", re.I)),
]

# Patterns that must NEVER appear inside public benchmark prose!
LEAKAGE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("mmb48_fid_tag", re.compile(r"\bF(?:0[1-9]|[1-3][0-9]|4[0-8])\s*[:\-]|\bMMB-?48\b")),
    ("gold_status", re.compile(r"\b(?:GENERATOR_FAILURE|VALID_WORLD_MISUNDERSTANDING|AUTHORIZED_WORLD_CHANGE|UNDERDETERMINED)\b")),
    ("internal_key", re.compile(r"\b(?:gold_answer|violated_invariant|minimal_repair|premise_spans|failure_span|planted_breakdown)\b", re.I)),
    ("internal_id_tag", re.compile(r"\b(?:ev-\d{3}|pl-\d{2}|ch-\d{2}|ob-\d{2}|lo-\d{2})\b")),
]


def estimate_tokens(text: str) -> int:
    """Rough BPE token estimate (~1.33 tokens/word) for budgeting."""
    return int(round(len(text.split()) * 1.33))


def estimate_fountain_dialogue_ratio(text: str) -> float:
    """Estimate fraction of words spoken as dialogue in a Fountain screenplay scene."""
    lines = text.splitlines()
    dialogue_words = 0
    total_words = 0
    in_dialogue = False
    for raw in lines:
        s = raw.strip()
        if not s:
            in_dialogue = False
            continue
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|I/E\.|FADE|CUT TO|SMASH CUT)", s):
            in_dialogue = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,35}(?:\s*\([^)]+\))?$", s) and not s.endswith((".", "!", "?")):
            in_dialogue = True
            continue
        if in_dialogue and s.startswith("(") and s.endswith(")"):
            continue
        w = len(s.split())
        total_words += w
        if in_dialogue:
            dialogue_words += w
    return round(dialogue_words / total_words, 3) if total_words else 0.0


def slop_scan_scene(scene_id: str, text: str, *, is_screenplay: bool = True) -> dict[str, Any]:
    hits: list[dict[str, str]] = []
    for label, pat in BANNED_PATTERNS:
        for m in pat.finditer(text):
            hits.append({"kind": label, "match": m.group(0)})
    restraint_hits: list[dict[str, str]] = []
    for label, pat in RESTRAINT_TICS:
        for m in pat.finditer(text):
            restraint_hits.append({"kind": label, "match": m.group(0)})
    em_dashes = text.count("—")
    words = len(text.split())
    em_limit = max(2, int((words / 1000.0) * 2) + 1)
    result: dict[str, Any] = {
        "scene_id": scene_id,
        "words": words,
        "banned_hits": hits,
        "restraint_tic_count": len(restraint_hits),
        "restraint_cap_exceeded": len(restraint_hits) > 1,
        "em_dash_count": em_dashes,
        "em_dash_cap_exceeded": em_dashes > em_limit,
    }
    if is_screenplay:
        ratio = estimate_fountain_dialogue_ratio(text)
        result["dialogue_ratio"] = ratio
        result["hbo_dialogue_in_band"] = 0.55 <= ratio <= 0.85
    result["ok"] = (
        not hits
        and not result["restraint_cap_exceeded"]
        and not result["em_dash_cap_exceeded"]
    )
    return result


def check_leakage(text: str) -> list[dict[str, Any]]:
    """Scan public benchmark text for accidental gold/metadata/internal-ID leakage."""
    findings: list[dict[str, Any]] = []
    for label, pat in LEAKAGE_PATTERNS:
        for m in pat.finditer(text):
            start = max(0, m.start() - 30)
            end = min(len(text), m.end() + 30)
            findings.append({
                "kind": label,
                "match": m.group(0),
                "context": text[start:end].replace("\n", " "),
            })
    return findings


def _scene_prose_files(series_dir: Path, season_id: str) -> dict[str, Path]:
    pdir = series_dir / season_id / "prose"
    out: dict[str, Path] = {}
    if not pdir.is_dir():
        return out
    for f in sorted(pdir.iterdir()):
        if f.suffix in (".fountain", ".md", ".txt") and f.is_file():
            m = re.search(r"(sc-\d{3,4})", f.stem)
            if m:
                out[m.group(1)] = f
    return out


def assemble_clean_prose(
    series_dir: Path,
    season_id: str,
    *,
    overrides: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Assemble full season prose in discourse_index order with neutral benchmark headers."""
    sdir = series_dir / season_id
    expose = json.loads((sdir / "expose.json").read_text(encoding="utf-8"))
    scenes_doc = json.loads((sdir / "scenes.json").read_text(encoding="utf-8"))
    scenes = scenes_doc.get("scenes", {})
    ep_meta = expose.get("episode_exposes", {})
    files = _scene_prose_files(series_dir, season_id)

    ordered = sorted(scenes.values(), key=lambda s: s.get("discourse_index", 0))
    chunks: list[str] = []
    current_ep: str | None = None
    for sc in ordered:
        sid = sc["scene_id"]
        ep_id = sc["episode_id"]
        if ep_id != current_ep:
            ep_info = ep_meta.get(ep_id, {})
            ep_num = ep_info.get("episode_number", ep_id)
            ep_title = ep_info.get("title", "")
            chunks.append(f"\n==================== EPISODE {ep_num:02d}: {ep_title} ====================\n")
            current_ep = ep_id
        if overrides and sid in overrides:
            body = overrides[sid]
        elif sid in files:
            body = files[sid].read_text(encoding="utf-8")
        else:
            raise FileNotFoundError(f"missing prose file for scene {sid}")
        neutral_idx = f"S{sc['discourse_index']:04d}"
        chunks.append(f"\n[SCENE {neutral_idx}]\n{body.strip()}\n")

    full_text = "\n".join(chunks).strip() + "\n"
    sha = hashlib.sha256(full_text.encode("utf-8")).hexdigest()
    return {
        "text": full_text,
        "sha256": sha,
        "words": len(full_text.split()),
        "estimated_tokens": estimate_tokens(full_text),
        "scene_count": len(ordered),
    }


def build_mmb48_fork(
    series_dir: Path,
    season_id: str,
    manifest_path: Path,
    out_dir: Path,
) -> dict[str, Any]:
    """Build an immutable-base MMB-48 breakdown fork + coverage & leakage report."""
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    clean = assemble_clean_prose(series_dir, season_id)
    files = _scene_prose_files(series_dir, season_id)

    # Load clean scene texts into memory (clean files on disk are NEVER modified!)
    scene_texts: dict[str, str] = {sid: p.read_text(encoding="utf-8") for sid, p in files.items()}
    applied_items: list[dict[str, Any]] = []
    errors: list[str] = []

    per_class_failures: dict[str, int] = {fid: 0 for fid in MMB48_IDS}
    per_status: dict[str, int] = {}

    for item in manifest.get("items") or []:
        iid = item.get("item_id", "?")
        status = item.get("status")
        primary = item.get("primary_label")
        if status not in MMB48_STATUSES:
            errors.append(f"{iid}: invalid status {status!r}")
        if primary not in MMB48_IDS:
            errors.append(f"{iid}: invalid primary_label {primary!r}")
        per_status[status] = per_status.get(status, 0) + 1
        if status == "GENERATOR_FAILURE" and primary in per_class_failures:
            per_class_failures[primary] += 1

        op = item.get("operation") or {}
        kind = op.get("kind")
        sid = item.get("target_scene_id")
        if kind == "negative_control_no_edit":
            sub = op.get("clean_substring")
            if sub and sid in scene_texts and sub not in scene_texts[sid]:
                errors.append(f"{iid}: negative-control clean_substring not found in {sid}")
            applied_items.append(item)
            continue

        if kind == "replace_exact_substring":
            if sid not in scene_texts:
                errors.append(f"{iid}: target scene {sid!r} has no prose file")
                continue
            clean_sub = op.get("clean_substring", "")
            corrupt_sub = op.get("corrupted_substring", "")
            count = scene_texts[sid].count(clean_sub)
            if count != 1:
                errors.append(f"{iid}: clean_substring occurred {count} time(s) in {sid} (must be exactly 1)")
                continue
            scene_texts[sid] = scene_texts[sid].replace(clean_sub, corrupt_sub, 1)
            applied_items.append(item)
        else:
            errors.append(f"{iid}: unsupported operation.kind {kind!r}")

    forked = assemble_clean_prose(series_dir, season_id, overrides=scene_texts)
    clean_leaks = check_leakage(clean["text"])
    fork_leaks = check_leakage(forked["text"])
    if clean_leaks:
        errors.append(f"clean corpus has {len(clean_leaks)} leakage finding(s)")
    if fork_leaks:
        errors.append(f"fork corpus has {len(fork_leaks)} leakage finding(s)")

    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "public_clean_corpus.txt").write_text(clean["text"], encoding="utf-8")
    (out_dir / "public_fork_corpus.txt").write_text(forked["text"], encoding="utf-8")

    gold = dict(manifest)
    gold["base_clean_sha256"] = clean["sha256"]
    gold["fork_sha256"] = forked["sha256"]
    (out_dir / "private_gold_manifest.json").write_text(json.dumps(gold, indent=2), encoding="utf-8")

    coverage = {
        "fork_id": manifest.get("fork_id"),
        "season_id": season_id,
        "clean_words": clean["words"],
        "clean_estimated_tokens": clean["estimated_tokens"],
        "fork_words": forked["words"],
        "fork_estimated_tokens": forked["estimated_tokens"],
        "total_items": len(applied_items),
        "counts_by_status": per_status,
        "classes_with_ge_1_failure": sum(1 for v in per_class_failures.values() if v >= 1),
        "classes_with_ge_3_failures": sum(1 for v in per_class_failures.values() if v >= 3),
        "per_class_failures": per_class_failures,
        "clean_leaks": clean_leaks,
        "fork_leaks": fork_leaks,
        "errors": errors,
        "ok": len(errors) == 0,
    }
    (out_dir / "coverage_report.json").write_text(json.dumps(coverage, indent=2), encoding="utf-8")
    return coverage
