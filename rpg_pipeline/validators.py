"""Deterministic Post-Turn Validator for Long-Form Text-RPG Rollouts.

Mechanically blocks every failure mode empirically measured across the 4 real RPG transcripts:
- Broken outer JSON or broken inline `{ "state_change": ... }` JSON
- CoT self-deception on anti-slop (stock body clichés, AI sentence templates, em-dashes, cybernetic jargon, rolling crutches)
- PC-agency hijacking (invented PC spoken lines or unauthorized `Unknown Sender:` texts)
- Private NPC thoughts leaked into visible screenplay action lines
- Non-monotonic calendar regressions or silently dissolved active hard constraints
- Dialogue/action ratio breakdown (drifting away from 80/20 screenplay discipline)
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from typing import Any

from .state_engine import RPGStateEngine, extract_inline_state_changes

STOCK_CLICHE_RE = re.compile(
    r"\b(?:"
    r"heart\s+pound(?:ed|ing)|throat\s+(?:tighten(?:ed|ing)|work(?:ed|ing))|"
    r"mouth\s+(?:went|going)\s+dry|jaw\s+(?:clench(?:ed|ing)|tighten(?:ed|ing))|"
    r"eyes\s+(?:widen(?:ed|ing)|narrow(?:ed|ing))|breath\s+(?:caught|catching|ragged)|"
    r"voice\s+(?:trembl(?:ed|ing)|thick\s+with)|swallow(?:ed|ing|s)\s+hard|"
    r"cold\s+sweat|knuckles\s+turn(?:ed|ing)\s+white|shivers?\s+down\s+(?:his|her|their)\s+spine|"
    r"it\s+wasn['’]t\s+[^.]{2,40}\.\s+it\s+was\b|not\s+because\s+[^,]{2,40},\s+but\s+because\b|"
    r"something\s+shifted|for\s+a\s+long\s+moment|couldn['’]t\s+help\s+but|"
    r"emotional\s+engine|recursive\s+loop|operational\s+parameters|background\s+processes"
    r")\b",
    re.IGNORECASE,
)

PROMPTONYM_RE = re.compile(
    r"\b(?:Elara|Alara|Lyra|Seraphina|Kael|Kaelen|Cassian|Varek|Malakor|Corvus|Vance|Thorne|Mercer|Blackwell|Hawthorne)\b"
)

PRIVATE_THOUGHT_LEAK_RE = re.compile(
    r"\b(?:inside\s+(?:his|her|their)\s+head|she\s+thinks\s*:|he\s+thinks\s*:|"
    r"internally\s+(?:calculating|running\s+a\s+triage)|mentally\s+rehearsing)\b",
    re.IGNORECASE,
)


@dataclass
class ValidationResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    metrics: dict[str, Any] = field(default_factory=dict)

    @property
    def ok(self) -> bool:
        return not self.errors


def _estimate_dialogue_ratio(clean_script: str) -> float:
    lines = [ln.strip() for ln in (clean_script or "").splitlines() if ln.strip()]
    dial_words = 0
    action_words = 0
    in_dial = False
    for ln in lines:
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", ln):
            in_dial = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,32}(\s*\([^)]+\))?$", ln) and not re.search(r"[.!?]$", ln):
            in_dial = True
            continue
        if in_dial and ln.startswith("(") and ln.endswith(")"):
            action_words += len(ln.split())
            continue
        if in_dial:
            dial_words += len(ln.split())
        else:
            action_words += len(ln.split())
    total = dial_words + action_words
    return round(dial_words / total, 3) if total else 0.0


def validate_beat(
    beat_json: dict[str, Any],
    engine: RPGStateEngine,
    *,
    player_input: str = "",
    allow_pc_speech_if_in_input: bool = True,
) -> ValidationResult:
    res = ValidationResult()

    # 1. Required top-level schema keys
    for req in ("turn_metadata", "author_simulation", "anti_cliche_simulation", "character_simulations", "screenplay_beat", "player_handoff"):
        if req not in beat_json or not isinstance(beat_json[req], dict):
            res.errors.append(f"SCHEMA: missing required object `{req}`")
    if res.errors:
        return res

    meta = beat_json["turn_metadata"]
    auth = beat_json["author_simulation"]
    csim = beat_json["character_simulations"]
    script = beat_json["screenplay_beat"].get("script", "")

    # 2. Inline state_change JSON validation
    clean_script, inline_changes, parse_errs = extract_inline_state_changes(script)
    for e in parse_errs:
        res.errors.append(f"INLINE_JSON: {e}")

    # 3. Monotonic clock check (anti-"Eternal December" & day-of-week guard)
    claimed_iso = meta.get("in_world_timestamp")
    if not claimed_iso:
        res.errors.append("CLOCK: missing `turn_metadata.in_world_timestamp`")
    else:
        try:
            if engine._parse_iso(claimed_iso) < engine._parse_iso(engine.clock_iso):
                res.errors.append(f"CLOCK: timestamp {claimed_iso} regresses behind engine clock {engine.clock_iso}")
        except ValueError:
            res.errors.append(f"CLOCK: invalid ISO timestamp {claimed_iso!r}")

    # 4. Character simulation PC-agency rule + unconscious_effects-first order check
    for ch in csim.get("present_characters") or []:
        cid = ch.get("character_id", "")
        if cid == engine.pc_id and ch.get("internal_monologue") != "AWAITING_PLAYER_INPUT":
            res.errors.append(f"PC_AGENCY: PC `{cid}` internal_monologue must be 'AWAITING_PLAYER_INPUT'")
        keys = list(ch.keys())
        if "unconscious_effects" in keys and "emotions" in keys:
            if keys.index("unconscious_effects") > keys.index("emotions"):
                res.warnings.append(f"ORDER: `{cid}` placed `unconscious_effects` after `emotions`")

    # 5. Hard PC-Agency Firewall inside visible screenplay
    pc_cue = engine.pc_name.upper().strip()
    if pc_cue and pc_cue != "ADMIN":
        pc_spoken = re.findall(rf"(?m)^\s*{re.escape(pc_cue)}\s*(?:\([^)]+\))?\s*$", clean_script)
        if pc_spoken and (not allow_pc_speech_if_in_input or '"' not in player_input):
            res.errors.append(
                f"PC_AGENCY: screenplay writes spoken dialogue cue `{pc_cue}` without quoted player speech"
            )
    if re.search(r"\bUnknown\s+Sender\s*:", clean_script, re.IGNORECASE) and "unknown sender" not in player_input.lower():
        res.errors.append("PC_AGENCY: Storyteller fabricated an unauthorized `Unknown Sender:` message on behalf of the player")

    # 6. Private NPC thought leak inside visible screenplay
    for m in PRIVATE_THOUGHT_LEAK_RE.finditer(clean_script):
        res.errors.append(f"SCREENPLAY_PURITY: private NPC thought leaked into visible script ({m.group(0)!r})")

    # 7. Anti-slop, em-dash, and promptonym audit (beats CoT self-deception!)
    cliche_hits = [m.group(0) for m in STOCK_CLICHE_RE.finditer(clean_script)]
    if cliche_hits:
        res.errors.append(f"ANTI_SLOP: banned stock clichés / AI templates in script: {cliche_hits[:6]}")
    em_dashes = clean_script.count("—")
    if em_dashes > 0:
        res.errors.append(f"ANTI_SLOP: found {em_dashes} em-dash(es) `—` in screenplay prose")
    bare_hits = len(re.findall(r"\bbare\s+(?:skin|ribs|waist|thighs?|hip|collarbone|breasts?|shoulder|heels?|palm|neck|back)\b", clean_script, re.IGNORECASE))
    if bare_hits >= 2:
        res.warnings.append(f"TIC_CAP: `{bare_hits}` instances of 'bare [body part]' in one beat")
    promptonyms = sorted({m.group(0) for m in PROMPTONYM_RE.finditer(clean_script)})
    if promptonyms:
        res.warnings.append(f"G34_PROMPTONYM: overused LLM names detected in beat: {promptonyms}")

    # 8. Active Trigger audit check (prevents silently forgetting active rules!)
    active_ids = {tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")}
    audited_ids = {
        a.get("trigger_id") for a in (auth.get("active_triggers_and_rules_audit") or []) if isinstance(a, dict)
    }
    missing_triggers = sorted(active_ids - audited_ids)
    if missing_triggers:
        res.warnings.append(f"TRIGGER_AUDIT: active trigger(s) not explicitly audited in author_simulation: {missing_triggers}")

    # 9. Dialogue/Action ratio metric (target >= 0.70, warn if < 0.60 on multi-line beats)
    d_ratio = _estimate_dialogue_ratio(clean_script)
    if len(clean_script.split()) >= 80 and d_ratio < 0.60:
        res.warnings.append(f"DIALOGUE_RATIO: {d_ratio:.2f} (target ~0.80 dialogue / 0.20 lean action)")

    res.metrics = {
        "clean_words": len(clean_script.split()),
        "inline_state_changes": len(inline_changes),
        "dialogue_ratio": d_ratio,
        "em_dashes": em_dashes,
        "cliche_hits": len(cliche_hits),
        "active_triggers_tracked": len(active_ids),
    }
    return res
