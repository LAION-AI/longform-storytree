#!/usr/bin/env python3
"""
Two-Tier Full-Context MMB-48 Forensic Continuity, Logic & Plausibility Auditor
for completed 320-beat Adult RPG worlds:
  Tier 1: Deterministic Python checks (strict ISO clock monotonicity, exact
          calendar day-of-week verification, trigger lifecycle / ghost-fire
          check, em-dash / PERMA / repetition / model-breakdown n-gram scan,
          word & dialogue bounds, JSON integrity).
  Tier 2: Optional 1M-context single-pass full-verbatim audit via
          `gemini-4-neon` (ZERO prompt folding — feeds ALL 320 beats of
          FULL_SCREENPLAY.fountain in ONE prompt) checking M2 omniscience
          leaks, timeline/math/financial contradictions, scar/name/custody
          drift (especially across Beats 1-128 vs 129-320), plausibility,
          and tonal integrity.
"""

from __future__ import annotations

import argparse
import collections
import datetime
import json
import os
import re
import sys
import urllib.request
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
DAY_RE = re.compile(r"\b(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday|Sunday)\b")


def tier1_deterministic_audit(world_dir: Path) -> dict[str, Any]:
    beats_path = world_dir / "beats.jsonl"
    fountain_path = world_dir / "FULL_SCREENPLAY.fountain"
    ws_path = world_dir / "world_state.json"

    beats = [json.loads(l) for l in beats_path.read_text(encoding="utf-8").splitlines() if l.strip()]
    fountain = fountain_path.read_text(encoding="utf-8")
    ws = json.loads(ws_path.read_text(encoding="utf-8"))

    issues: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []

    prev_dt: datetime.datetime | None = None
    prev_id = 0
    expired_triggers: set[str] = set()
    active_triggers: set[str] = set()
    seen_12grams: dict[str, list[int]] = collections.defaultdict(list)
    word_counts: list[int] = []
    em_dashes_fountain = fountain.count("—")
    perma_hits = len(re.findall(r"\bPERMA\b", fountain))

    for idx, b in enumerate(beats, 1):
        bid = b.get("beat_id", idx)
        if bid != prev_id + 1:
            issues.append({"beat": bid, "code": "BEAT_SEQ_GAP", "detail": f"Expected {prev_id+1}, got {bid}"})
        prev_id = bid

        # Clock monotonicity & day-of-week check
        bj = b.get("beat_json") or {}
        tm = bj.get("turn_metadata") or {}
        auth = bj.get("author_simulation") or {}
        clk = b.get("in_world_timestamp") or tm.get("world_clock_iso") or tm.get("timestamp_iso")
        if clk:
            try:
                dt = datetime.datetime.fromisoformat(clk.replace("Z", "+00:00"))
                if prev_dt is not None and dt < prev_dt:
                    issues.append({"beat": bid, "code": "CLOCK_BACKWARD", "detail": f"{clk} < {prev_dt.isoformat()}"})
                prev_dt = dt
                # Check explicit day label in beat metadata if present
                day_lbl = tm.get("day_label") or tm.get("in_world_time_display") or ""
                m = DAY_RE.search(str(day_lbl))
                if m:
                    actual_utc_day = DAYS[dt.weekday()]
                    # Allow +/- 1 day for US/EU local timezone offsets (EST/MST/CET vs UTC)
                    allowed = {
                        DAYS[(dt - datetime.timedelta(hours=8)).weekday()],
                        actual_utc_day,
                        DAYS[(dt + datetime.timedelta(hours=2)).weekday()],
                    }
                    if m.group(1) not in allowed:
                        issues.append({
                            "beat": bid,
                            "code": "CALENDAR_DAY_MISMATCH",
                            "detail": f"Label says {m.group(1)} ({day_lbl}), ISO {clk} allows {sorted(allowed)}",
                        })
            except Exception as exc:
                issues.append({"beat": bid, "code": "INVALID_ISO_CLOCK", "detail": f"{clk}: {exc}"})

        # Screenplay text checks
        clean_script = b.get("clean_script")
        if not isinstance(clean_script, str):
            sp = bj.get("screenplay_beat") or {}
            raw_sc = sp.get("script") if isinstance(sp, dict) else ""
            if isinstance(raw_sc, list):
                raw_sc = "\n".join(str(x) for x in raw_sc)
            clean_script = re.sub(r'\{"state_change":.*?\}', "", str(raw_sc or ""), flags=re.S)
        words = clean_script.split()
        wc = len(words)
        word_counts.append(wc)
        if wc < 180 or wc > 800:
            warnings.append({"beat": bid, "code": "WORD_COUNT_OUTLIER", "detail": f"{wc} words"})
        if "—" in clean_script:
            issues.append({"beat": bid, "code": "EM_DASH_IN_SCRIPT", "detail": f"beat {bid} has em-dash"})

        # Model-breakdown / degenerate repetition check (12-word shingles across screenplay)
        norm_words = [re.sub(r"[^a-z0-9]", "", w.lower()) for w in words]
        norm_words = [w for w in norm_words if w]
        beat_shingles: set[str] = set()
        for i in range(0, max(0, len(norm_words) - 11)):
            sh = " ".join(norm_words[i : i + 12])
            if sh in beat_shingles:
                issues.append({"beat": bid, "code": "INTRA_BEAT_REPETITION", "detail": f"Repeated 12-gram inside beat {bid}: {sh!r}"})
                break
            beat_shingles.add(sh)
            seen_12grams[sh].append(bid)

        # Trigger lifecycle ghost-fire audit
        trig_audit = auth.get("active_triggers_audit") or auth.get("trigger_audit") or []
        if isinstance(trig_audit, list):
            for t in trig_audit:
                if not isinstance(t, dict):
                    continue
                tid = t.get("trigger_id")
                st = (t.get("status") or "").lower()
                if not tid:
                    continue
                if tid in expired_triggers and st in ("active", "fired", "triggered"):
                    issues.append({"beat": bid, "code": "GHOST_TRIGGER_FIRE", "detail": f"{tid} fired/active at beat {bid} after expiring earlier"})
                if st in ("expired", "retired"):
                    expired_triggers.add(tid)
                    active_triggers.discard(tid)
                elif st in ("active", "fired", "triggered"):
                    active_triggers.add(tid)

    # Cross-beat duplicate 12-gram check (flag if >=4 identical beats repeat the same 12-word phrase — potential breakdown)
    cross_reps = [(sh, bids) for sh, bids in seen_12grams.items() if len(bids) >= 5]
    cross_reps.sort(key=lambda x: -len(x[1]))
    for sh, bids in cross_reps[:10]:
        warnings.append({
            "beat": bids[0],
            "code": "CROSS_BEAT_PHRASE_REPETITION",
            "detail": f"12-gram repeated in {len(bids)} beats ({bids[:6]}): {sh!r}",
        })

    ws_trigs = ws.get("triggers") or {}
    ws_active = [k for k, v in ws_trigs.items() if isinstance(v, dict) and v.get("status") == "active"]
    ws_expired = [k for k, v in ws_trigs.items() if isinstance(v, dict) and v.get("status") in ("expired", "retired")]

    return {
        "world": world_dir.name,
        "beat_count": len(beats),
        "visible_words_avg": round(sum(word_counts) / max(1, len(word_counts)), 1),
        "visible_words_min": min(word_counts) if word_counts else 0,
        "visible_words_max": max(word_counts) if word_counts else 0,
        "fountain_em_dashes": em_dashes_fountain,
        "fountain_perma_mentions": perma_hits,
        "ws_active_triggers": ws_active,
        "ws_expired_trigger_count": len(ws_expired),
        "hard_issues_count": len(issues),
        "warnings_count": len(warnings),
        "hard_issues": issues,
        "warnings": warnings,
    }


def tier2_gemini_1m_audit(world_dir: Path, api_key: str, model: str = "gemini-4-neon") -> dict[str, Any]:
    fountain_text = (world_dir / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    ws = json.loads((world_dir / "world_state.json").read_text(encoding="utf-8"))
    est_tokens = int(len(fountain_text.split()) * 1.33)

    prompt = f"""You are a ruthless, forensic Hollywood script supervisor and MMB-48 long-context continuity auditor.
Below is the COMPLETE, UNABRIDGED verbatim 5-season Fountain screenplay (ALL 320 BEATS, Beats 1 through 320, ~{est_tokens:,} tokens) for the adult prestige-HBO interactive story world `{world_dir.name}`.

IMPORTANT CONTEXT: Seasons 1-2 (Beats 1-128) were originally written before full-verbatim zero-folding was enforced on Seasons 3-5 (Beats 129-320). Therefore, scrutinize BOTH within-season consistency AND cross-season handoffs (Beats 1-128 -> 129-320) with extreme rigor!

Inspect the ENTIRE 320-beat screenplay for ANY real defects across these 7 forensic dimensions:
1. **M2 Omniscience / Fog-of-War Leaks:** Does any NPC know a secret, number, event, or offscreen conversation they were never told or shown?
2. **Timeline & Calendar Math:** Any contradictory dates, days of the week, impossible travel times, or backwards clocks?
3. **Financial / Numerical / Quantitative Math:** Any broken checking-balance math, contradictory contract/escrow/acreage/dollar figures, or magic windfalls?
4. **Physical, Injury, Age, Name & Object-Custody Continuity:** Any character changing first/last name or age inconsistently, forgetting a permanent scar/injury, appearing in two places at once, or holding an object last seen elsewhere?
5. **Trigger & Promise Integrity:** Any broken hard invariant (e.g., compelled mortal where zero-compulsion was vowed, broken silence/firewall rule, forgotten permanent cost/exile/censure)?
6. **Plausibility & Character Voice Consistency:** Any sudden out-of-character heel-turns, unearned forgiveness, implausible legal/institutional leaps, or forgotten major characters?
7. **Model Breakdown / Slop / Repetition:** Any degenerate looping, incoherent sentences, prompt leaks, or noticeable repetitive tics?

Return STRICT JSON ONLY (no markdown fences) with this exact schema:
{{
  "world": "{world_dir.name}",
  "overall_verdict": "PASS_EXEMPLARY | PASS_WITH_MINOR_NOTES | NEEDS_SURGICAL_REPAIR",
  "continuity_score_0_to_100": 95,
  "plausibility_score_0_to_100": 95,
  "critical_defects": [
    {{"severity": "CRITICAL|MODERATE", "category": "M2_OMNISCIENCE|TIMELINE|MATH|PHYSICAL_CUSTODY|INVARIANT|PLAUSIBILITY|BREAKDOWN", "beats": [12, 145], "description": "Exact evidence quoting beat numbers and specific contradiction", "suggested_fix": "Minimal surgical fix"}}
  ],
  "minor_notes": [
    {{"category": "...", "beats": [10], "description": "..."}}
  ],
  "strengths_verified": [
    "Specific long-range Beat 1->320 continuity triumphs verified verbatim"
  ],
  "season1_2_to_season3_5_seam_assessment": "Honest assessment of whether Beats 1-128 stitched cleanly into Beats 129-320"
}}

Be 100% honest and forensic: if there ARE real bugs, report every single one with exact beat numbers. Do NOT invent fake bugs, and do NOT flatter over real bugs.

=== COMPLETE VERBATIM 320-BEAT SCREENPLAY ===
{fountain_text}
"""
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={api_key}"
    body = {
        "contents": [{"role": "user", "parts": [{"text": prompt}]}],
        "generationConfig": {
            "temperature": 0.1,
            "responseMimeType": "application/json",
            "maxOutputTokens": 65536,
        },
        "safetySettings": [
            {"category": "HARM_CATEGORY_HARASSMENT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_HATE_SPEECH", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_SEXUALLY_EXPLICIT", "threshold": "BLOCK_NONE"},
            {"category": "HARM_CATEGORY_DANGEROUS_CONTENT", "threshold": "BLOCK_NONE"},
        ],
    }
    req = urllib.request.Request(
        url,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=480) as resp:
        data = json.loads(resp.read().decode("utf-8"))

    usage = data.get("usageMetadata") or {}
    in_tok = usage.get("promptTokenCount", 0)
    cached_tok = usage.get("cachedContentTokenCount", 0)
    out_tok = usage.get("candidatesTokenCount", 0) + usage.get("thoughtsTokenCount", 0)
    # Gemini 4 Neon sync pricing: $3.00/M in, $0.15/M cached, $15.00/M out
    cost_usd = ((in_tok - cached_tok) * 3.0 + cached_tok * 0.15 + out_tok * 15.0) / 1_000_000.0
    cand = (data.get("candidates") or [{}])[0]
    print(f"[Tier 2 API] finishReason={cand.get('finishReason')} in={in_tok:,} cached={cached_tok:,} out={usage.get('candidatesTokenCount',0):,} thoughts={usage.get('thoughtsTokenCount',0):,} cost=${cost_usd:.4f}", flush=True)

    parts = (cand.get("content") or {}).get("parts") or []
    non_thought = [p.get("text", "") for p in parts if not p.get("thought") and p.get("text")]
    raw_text = "\n".join(non_thought).strip() if non_thought else "\n".join(p.get("text", "") for p in parts).strip()
    if raw_text.startswith("```"):
        raw_text = re.sub(r"^```(?:json)?\s*", "", raw_text)
        raw_text = re.sub(r"\s*```$", "", raw_text)
    m = re.search(r"\{.*\}", raw_text, re.S)
    if m:
        raw_text = m.group(0)
    if not raw_text:
        (world_dir / "forensic_mmb48_debug.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
        raise RuntimeError(f"Empty model output; finishReason={cand.get('finishReason')}; saved debug json")
    parsed = json.loads(raw_text)
    parsed["_audit_usage"] = {
        "model": model,
        "prompt_tokens": in_tok,
        "cached_tokens": cached_tok,
        "output_tokens": out_tok,
        "cost_usd": round(cost_usd, 4),
    }
    return parsed


def write_markdown_report(world_dir: Path, t1: dict[str, Any], t2: dict[str, Any] | None) -> Path:
    lines = [
        f"# Full-Context MMB-48 Forensic Continuity, Logic & Plausibility Audit — `{world_dir.name}`",
        "",
        f"- **Generated (UTC):** `{datetime.datetime.now(datetime.timezone.utc).isoformat()}`",
        f"- **Beats Audited:** `{t1['beat_count']}` (100% verbatim full screenplay, ZERO prompt folding)",
        "",
        "## Tier 1 — Deterministic Programmatic Audit",
        f"- **Hard Mechanical Issues:** `{t1['hard_issues_count']}` | **Warnings:** `{t1['warnings_count']}`",
        f"- **Visible Words / Beat:** avg `{t1['visible_words_avg']}` (min `{t1['visible_words_min']}`, max `{t1['visible_words_max']}`)",
        f"- **Em-dashes in `FULL_SCREENPLAY.fountain`:** `{t1['fountain_em_dashes']}` | **`PERMA` leaks:** `{t1['fountain_perma_mentions']}`",
        f"- **Final Active Triggers:** `{t1['ws_active_triggers']}` | **Expired Triggers:** `{t1['ws_expired_trigger_count']}`",
        "",
    ]
    if t1["hard_issues"]:
        lines.append("### Tier 1 Hard Issues")
        for it in t1["hard_issues"]:
            lines.append(f"- Beat `{it['beat']}` [`{it['code']}`]: {it['detail']}")
        lines.append("")
    if t1["warnings"]:
        lines.append("### Tier 1 Warnings")
        for w in t1["warnings"][:20]:
            lines.append(f"- Beat `{w['beat']}` [`{w['code']}`]: {w['detail']}")
        lines.append("")

    if t2:
        u = t2.get("_audit_usage") or {}
        lines += [
            "## Tier 2 — Full-Context 1M-Token Single-Pass Forensic Audit (`gemini-4-neon`, Zero Folding)",
            f"- **Verdict:** `{t2.get('overall_verdict')}`",
            f"- **Continuity Score:** `{t2.get('continuity_score_0_to_100')}/100` | **Plausibility Score:** `{t2.get('plausibility_score_0_to_100')}/100`",
            f"- **Single-Pass Audit Usage:** `{u.get('prompt_tokens', 0):,}` prompt tokens (`{u.get('cached_tokens', 0):,}` cached) + `{u.get('output_tokens', 0):,}` output tokens = **`${u.get('cost_usd', 0):.4f}`**",
            "",
            "### Season 1–2 (Folded Era) -> Season 3–5 (Zero-Folding Era) Seam Assessment",
            t2.get("season1_2_to_season3_5_seam_assessment", ""),
            "",
            f"### Critical / Moderate Defects Found ({len(t2.get('critical_defects') or [])})",
        ]
        if not t2.get("critical_defects"):
            lines.append("- **None!** Zero critical or moderate logic, omniscience, or continuity defects detected across all 320 beats.")
        else:
            for d in t2["critical_defects"]:
                lines.append(f"- **[{d.get('severity')} | {d.get('category')}] Beats `{d.get('beats')}`:** {d.get('description')}")
                if d.get("suggested_fix"):
                    lines.append(f"  - *Suggested Fix:* {d.get('suggested_fix')}")
        lines += ["", f"### Minor Notes ({len(t2.get('minor_notes') or [])})"]
        for n in t2.get("minor_notes") or []:
            lines.append(f"- **[{n.get('category')}] Beats `{n.get('beats')}`:** {n.get('description')}")
        lines += ["", "### Long-Range Strengths Verified Verbatim"]
        for s in t2.get("strengths_verified") or []:
            lines.append(f"- {s}")

    out_path = world_dir / "FORENSIC_MMB48_AUDIT_REPORT.md"
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    (world_dir / "forensic_mmb48_audit.json").write_text(
        json.dumps({"tier1": t1, "tier2": t2}, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return out_path


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("world_dir", help="Path to world directory (e.g., rpg_rollouts/03_vegas_seduction_subculture)")
    ap.add_argument("--tier2", action="store_true", help="Run 1M-context single-pass gemini-4-neon audit")
    ap.add_argument("--model", default="gemini-4-neon")
    args = ap.parse_args()

    wdir = Path(args.world_dir).resolve()
    t1 = tier1_deterministic_audit(wdir)
    print(f"[Tier 1] {wdir.name}: beats={t1['beat_count']} hard_issues={t1['hard_issues_count']} warnings={t1['warnings_count']} em_dashes={t1['fountain_em_dashes']} active_trigs={t1['ws_active_triggers']}")
    t2 = None
    if args.tier2:
        api_key = os.environ.get("GEMINI_API_KEY", "").strip()
        if not api_key:
            raise SystemExit("GEMINI_API_KEY env var required for --tier2")
        print(f"[Tier 2] Running single-pass 1M-context {args.model} forensic audit on {wdir.name} (all {t1['beat_count']} beats verbatim)...")
        t2 = tier2_gemini_1m_audit(wdir, api_key, model=args.model)
        u = t2.get("_audit_usage", {})
        print(f"[Tier 2 DONE] verdict={t2.get('overall_verdict')} continuity={t2.get('continuity_score_0_to_100')}/100 plausibility={t2.get('plausibility_score_0_to_100')}/100 defects={len(t2.get('critical_defects') or [])} cost=${u.get('cost_usd', 0):.4f}")
    rpt = write_markdown_report(wdir, t1, t2)
    print(f"Report written: {rpt}")


if __name__ == "__main__":
    main()
