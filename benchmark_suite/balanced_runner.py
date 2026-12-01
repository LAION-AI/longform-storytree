#!/usr/bin/env python3
"""Balanced, interruption-safe, resumable StoryTree-MMB48 evaluation runner.

Design goals (results must be usable at ANY point the run is stopped):
1. Balanced: QA items are scheduled in stratified round-robin order
   (Q1, Q2, ..., Q8, Q1, ... ; Q1 alternates major/marginal, Q4 alternates ToM order 1/2/3,
   other categories alternate temporal bands) and interleaved across all (story, mode) streams.
   After k completed rounds every stream has exactly k items per category.
2. Immediately graded: every answer is graded by the 0/1/2 judge right after it is generated,
   so there is never an ungraded backlog.
3. Interpretable: after every unit, progress.json + SUMMARY.md are rewritten with per-stream
   micro score, category-balanced (macro) score, 95% CI, per-category counts and Track-B results.
4. Resumable: all predictions/grades are append-only JSONL; on restart, completed units are skipped
   and cached-but-ungraded predictions are only graded.

Track-B (blind MMB-48) units are whole-story units; they are scheduled after round
`--mmb-after-rounds` of Track A so an early Track-B estimate exists for every stream.
"""

from __future__ import annotations

import argparse
import fcntl
import json
import math
import multiprocessing as mp
import queue as pyqueue
import sys
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmark_suite.eval_harness import (  # noqa: E402
    BLIND_MMB_SINGLE_PASS_PROMPT,
    JUDGE_012_QA_PROMPT,
    StorySandbox,
    aggregate_track_a_qa,
    run_agentic_loop,
    score_track_b_mmb,
)
from benchmark_suite.inkling2_benchmark import (  # noqa: E402
    TRACK_A_SINGLE_PASS_SYSTEM,
    BaseLocalLLM,
    Inkling2LocalJudge,
    Inkling2MiniLocalLLM,
    MockLocalLLM,
    parse_corrupted_story_units,
    run_agentic_qa_question,
    safe_extract_json_object,
)
from benchmark_suite.schema import QA_CATEGORIES  # noqa: E402
from benchmark_suite.story_loader import load_story  # noqa: E402

INKLING_SNAPSHOT = (
    "/home/c4r33u19/.cache/huggingface/hub/models--thinkingmachines--Inkling-2-Mini/"
    "snapshots/c9d028302cd0f035fdf8e7e91f089a4ce94d2195"
)


# ---------------------------------------------------------------------------
# File helpers (append-only, locked)
# ---------------------------------------------------------------------------

def locked_append(path: Path, row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        fcntl.flock(f, fcntl.LOCK_EX)
        f.write(json.dumps(row, ensure_ascii=False) + "\n")
        f.flush()
        fcntl.flock(f, fcntl.LOCK_UN)


def load_jsonl_map(path: Path, key: str) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    if path.exists():
        for ln in path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                try:
                    obj = json.loads(ln)
                except json.JSONDecodeError:
                    continue  # tolerate a torn last line after a hard kill
                out[obj[key]] = obj
    return out


def qa_paths(out_dir: Path, sid: str, mode: str) -> tuple[Path, Path]:
    d = out_dir / sid
    return d / f"track_a_{mode}_predictions.jsonl", d / f"track_a_{mode}_grades.jsonl"


def mmb_paths(out_dir: Path, sid: str, mode: str) -> tuple[Path, Path]:
    d = out_dir / sid
    return d / f"track_b_{mode}_predictions.json", d / f"track_b_{mode}_scores.json"


# ---------------------------------------------------------------------------
# Story bundles & balanced scheduling
# ---------------------------------------------------------------------------

def load_bundle(sid: str) -> dict[str, Any]:
    st = load_story(sid)
    bd = REPO_ROOT / "benchmarks" / sid
    corrupted = (bd / "track_b_mmb48" / "public" / "corrupted_story.txt").read_text(encoding="utf-8")
    qa = [
        json.loads(ln)
        for ln in (bd / "track_a_qa" / "clean_gold_qa.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    return {
        "st": st,
        "clean": (bd / "clean_gold" / "clean_gold_story.txt").read_text(encoding="utf-8"),
        "corrupted": corrupted,
        "corrupted_units": parse_corrupted_story_units(corrupted, st.units),
        "qa": qa,
        "qa_map": {q["qa_id"]: q for q in qa},
        "manifest": json.loads(
            (bd / "track_b_mmb48" / "private_gold" / "mmb48_3x48_manifest.json").read_text(encoding="utf-8")
        ),
    }


def stratified_qa_order(qa: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Round-robin over categories; within a category round-robin over sub-strata."""

    def sub_key(q: dict[str, Any]) -> str:
        if q["category"] == "Q1":
            return str(q.get("prominence") or "")
        if q["category"] == "Q4":
            return str(q.get("tom_order"))
        return str(q.get("temporal_band") or "")

    per_cat: dict[str, list[dict[str, Any]]] = {}
    for cat in QA_CATEGORIES:
        groups: dict[str, list[dict[str, Any]]] = {}
        for q in sorted((x for x in qa if x["category"] == cat), key=lambda x: x["qa_id"]):
            groups.setdefault(sub_key(q), []).append(q)
        keys = sorted(groups)
        seq: list[dict[str, Any]] = []
        while any(groups[k] for k in keys):
            for k in keys:
                if groups[k]:
                    seq.append(groups[k].pop(0))
        per_cat[cat] = seq

    rounds = max((len(v) for v in per_cat.values()), default=0)
    ordered: list[dict[str, Any]] = []
    for r in range(rounds):
        for cat in QA_CATEGORIES:
            if r < len(per_cat[cat]):
                ordered.append(per_cat[cat][r])
    return ordered


def build_plan(
    stories: list[str],
    modes: list[str],
    tracks: list[str],
    token_limit: int,
    token_counter,
    mmb_after_rounds: int,
) -> dict[str, Any]:
    streams: list[dict[str, Any]] = []
    skipped: list[dict[str, Any]] = []
    orders: dict[str, list[str]] = {}
    for sid in stories:
        bd = REPO_ROOT / "benchmarks" / sid
        qa = [
            json.loads(ln)
            for ln in (bd / "track_a_qa" / "clean_gold_qa.jsonl").read_text(encoding="utf-8").splitlines()
            if ln.strip()
        ]
        orders[sid] = [q["qa_id"] for q in stratified_qa_order(qa)]
        n_tok = token_counter((bd / "clean_gold" / "clean_gold_story.txt").read_text(encoding="utf-8"))
        for mode in modes:
            if mode == "single_pass" and n_tok > token_limit:
                skipped.append({
                    "story_id": sid,
                    "mode": mode,
                    "reason": f"STORY_TOKENS_EXCEED_SINGLE_GPU_24GB_CAP ({n_tok} > {token_limit})",
                })
                continue
            streams.append({"story_id": sid, "mode": mode, "story_tokens": n_tok})

    units: list[dict[str, Any]] = []
    max_rounds = max((len(o) // len(QA_CATEGORIES) for o in orders.values()), default=0)
    for r in range(max_rounds):
        for c in range(len(QA_CATEGORIES)):
            for s in streams:
                if "track_a" not in tracks:
                    continue
                idx = r * len(QA_CATEGORIES) + c
                order = orders[s["story_id"]]
                if idx < len(order):
                    units.append({"kind": "qa", "story_id": s["story_id"], "mode": s["mode"], "qa_id": order[idx], "round": r + 1})
        if "track_b" in tracks and (r + 1 == mmb_after_rounds or (r + 1 == max_rounds and mmb_after_rounds > max_rounds)):
            for s in streams:
                units.append({"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"], "round": r + 1})
    if "track_b" in tracks and "track_a" not in tracks:
        units = [{"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"], "round": 0} for s in streams]
    return {"stories": stories, "modes": modes, "tracks": tracks, "streams": streams, "skipped": skipped, "units": units}


def unit_done(out_dir: Path, u: dict[str, Any]) -> bool:
    if u["kind"] == "qa":
        _, gpath = qa_paths(out_dir, u["story_id"], u["mode"])
        return u["qa_id"] in load_jsonl_map(gpath, "qa_id")
    _, spath = mmb_paths(out_dir, u["story_id"], u["mode"])
    if not spath.exists():
        return False
    try:
        return "mmb_f1_pct" in json.loads(spath.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return False


# ---------------------------------------------------------------------------
# Track-B agentic mode v2: sectioned streaming audit with persistent notes
# ---------------------------------------------------------------------------

MMB_SECTION_AUDIT_SYSTEM = """You are an expert narrative continuity, epistemic-state, and mental-model auditor.
You read a long story SECTION BY SECTION, in order. Identify EVERY genuine Mental Model Breakdown in the current section (continuity failure, omniscience / fog-of-war leak, timeline or causal impossibility, false memory or entity conflation, broken object custody, rule or protocol contradiction, narrator-vs-character knowledge leak, meta-leakage). Use your RUNNING NOTES from earlier sections to catch contradictions with things established long before.

RULES:
1. You are NOT told how many breakdowns exist. Report only genuine storyteller breakdowns; do NOT flag legitimate in-world misunderstandings, deliberate lies between characters, or explicitly authorized in-world changes. An empty findings list is fine.
2. Each finding: "unit_id" (the unit where it manifests, exactly as in the section headers, e.g. "beat-117" or "ep-03"), "anchor_quote" (verbatim short quote from that unit), "suspected_class" (F01..F48 or null), "violated_premise_unit_id" (earlier unit establishing the contradicted fact), "explanation".
3. "notes": rewrite your running notes (max ~300 words): characters & aliases, who knows what and how they learned it, object custody, injuries/physical states, timeline anchors, world rules. These notes are your only memory of earlier sections.

Return ONLY valid JSON: {"findings": [...], "notes": "..."}
"""


def build_audit_sections(units: list[Any], window_chars: int) -> list[dict[str, Any]]:
    """Pack consecutive units into ~window_chars sections; split oversized units by lines."""
    pieces: list[tuple[str, str]] = []  # (unit_id, labelled text)
    for u in units:
        body = f"=== [{u.unit_id}] {u.title} ===\n{u.text}"
        if len(body) <= window_chars:
            pieces.append((u.unit_id, body))
            continue
        lines = u.text.splitlines()
        parts: list[list[str]] = [[]]
        size = 0
        for ln in lines:
            if size + len(ln) + 1 > window_chars - 200 and parts[-1]:
                parts.append([])
                size = 0
            parts[-1].append(ln)
            size += len(ln) + 1
        for i, p in enumerate(parts, 1):
            pieces.append((u.unit_id, f"=== [{u.unit_id}] {u.title} (part {i}/{len(parts)}; cite unit_id {u.unit_id}) ===\n" + "\n".join(p)))
    sections: list[dict[str, Any]] = []
    cur: list[tuple[str, str]] = []
    cur_len = 0
    for uid, txt in pieces:
        if cur and cur_len + len(txt) > window_chars:
            sections.append({"unit_ids": sorted({x[0] for x in cur}, key=[p[0] for p in pieces].index), "text": "\n\n".join(x[1] for x in cur)})
            cur, cur_len = [], 0
        cur.append((uid, txt))
        cur_len += len(txt)
    if cur:
        sections.append({"unit_ids": sorted({x[0] for x in cur}, key=[p[0] for p in pieces].index), "text": "\n\n".join(x[1] for x in cur)})
    return sections


def run_sectioned_mmb_audit(units: list[Any], llm: BaseLocalLLM, partial_path: Path, window_chars: int = 22000,
                            notes_chars: int = 3000) -> dict[str, Any]:
    """Read the whole corrupted story in order, section by section, with persistent running notes.

    Guarantees full coverage of the text (unlike a tool budget) and is resumable per section.
    """
    sections = build_audit_sections(units, window_chars)
    state: dict[str, Any] = {"next_section": 0, "notes": "", "findings": [], "section_log": []}
    if partial_path.exists():
        try:
            state = json.loads(partial_path.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            pass
    seen = {(f.get("unit_id"), str(f.get("anchor_quote", ""))[:60]) for f in state["findings"]}
    t0 = time.time()
    for k in range(state["next_section"], len(sections)):
        sec = sections[k]
        user = (
            f"RUNNING NOTES FROM EARLIER SECTIONS:\n{state['notes'] or '(none yet - this is the first section)'}\n\n"
            f"SECTION {k + 1}/{len(sections)} (units {sec['unit_ids'][0]} .. {sec['unit_ids'][-1]}):\n{sec['text']}"
        )
        parsed = None
        for temp in (0.0, 0.15):
            r = llm.chat([{"role": "system", "content": MMB_SECTION_AUDIT_SYSTEM}, {"role": "user", "content": user}],
                         max_new_tokens=1200, temperature=temp)
            parsed = safe_extract_json_object(r.get("text", ""))
            if parsed is not None:
                break
        new = 0
        if parsed:
            valid_ids = set(sec["unit_ids"])
            for f in parsed.get("findings") or []:
                if not isinstance(f, dict):
                    continue
                key = (f.get("unit_id"), str(f.get("anchor_quote", ""))[:60])
                if f.get("unit_id") in valid_ids and key not in seen:
                    seen.add(key)
                    state["findings"].append(f)
                    new += 1
            if isinstance(parsed.get("notes"), str) and parsed["notes"].strip():
                state["notes"] = parsed["notes"].strip()[:notes_chars]
        state["section_log"].append({"section": k + 1, "units": [sec["unit_ids"][0], sec["unit_ids"][-1]],
                                     "parse_ok": parsed is not None, "new_findings": new})
        state["next_section"] = k + 1
        partial_path.parent.mkdir(parents=True, exist_ok=True)
        partial_path.write_text(json.dumps(state, ensure_ascii=False), encoding="utf-8")
    return {
        "method": "sectioned_streaming_audit",
        "harness_version": "agentic_v2_sectioned",
        "sections": len(sections),
        "window_chars": window_chars,
        "completed": True,
        "findings": state["findings"],
        "final_notes": state["notes"],
        "section_log": state["section_log"],
        "elapsed_s_this_session": round(time.time() - t0, 1),
    }


# ---------------------------------------------------------------------------
# Unit executors
# ---------------------------------------------------------------------------

def do_qa_unit(u: dict[str, Any], b: dict[str, Any], llm: BaseLocalLLM, judge: Inkling2LocalJudge,
               out_dir: Path, cfg: dict[str, Any]) -> None:
    sid, mode, qid = u["story_id"], u["mode"], u["qa_id"]
    g = b["qa_map"][qid]
    ppath, gpath = qa_paths(out_dir, sid, mode)
    cached = load_jsonl_map(ppath, "qa_id").get(qid)
    if cached is None or cached.get("error") or not cached.get("student_answer"):
        if mode == "single_pass":
            msgs = [
                {"role": "system", "content": TRACK_A_SINGLE_PASS_SYSTEM},
                {"role": "user", "content": (
                    f"=== FULL STORY ({sid}) ===\n{b['clean']}\n=== END STORY ===\n\n"
                    f"QUESTION ({g['category']}): {g['question']}\n\n"
                    "Answer accurately citing exact unit IDs and key facts:"
                )},
            ]
            resp = llm.chat(msgs, max_new_tokens=320, temperature=0.0)
            pred = {
                "qa_id": qid, "category": g["category"], "student_answer": resp.get("text", ""),
                "error": resp.get("error"), "input_tokens": resp.get("input_tokens", 0),
                "output_tokens": resp.get("output_tokens", 0), "elapsed_s": resp.get("elapsed_s", 0.0),
            }
        else:
            res = run_agentic_qa_question(b["st"].units, g["question"], llm,
                                          max_calls=cfg["qa_max_calls"], max_new_tokens=512)
            pred = {"qa_id": qid, "category": g["category"], **res}
        locked_append(ppath, pred)
    else:
        pred = cached

    t0 = time.time()
    verdict = judge.grade(JUDGE_012_QA_PROMPT, {
        "question": g["question"],
        "gold_answer": g["gold_answer"],
        "key_facts_for_2_points": g["key_facts_for_2_points"],
        "partial_criteria_for_1_point": g["partial_criteria_for_1_point"],
        "evidence_spans": g.get("evidence_spans", []),
        "student_answer": pred.get("student_answer", ""),
    })
    locked_append(gpath, {
        "qa_id": qid, "category": g["category"], "prominence": g.get("prominence"),
        "tom_order": g.get("tom_order"), "temporal_band": g.get("temporal_band"),
        "round": u.get("round"), "score": verdict["score"], "verdict": verdict,
        "judge_elapsed_s": round(time.time() - t0, 2), "graded_at": datetime.now(timezone.utc).isoformat(),
    })


def do_mmb_unit(u: dict[str, Any], b: dict[str, Any], llm: BaseLocalLLM, judge: Inkling2LocalJudge,
                out_dir: Path, cfg: dict[str, Any]) -> None:
    sid, mode = u["story_id"], u["mode"]
    ppath, spath = mmb_paths(out_dir, sid, mode)
    ppath.parent.mkdir(parents=True, exist_ok=True)
    if ppath.exists():
        pred_doc = json.loads(ppath.read_text(encoding="utf-8"))
    elif mode == "single_pass":
        resp = llm.chat([
            {"role": "system", "content": BLIND_MMB_SINGLE_PASS_PROMPT},
            {"role": "user", "content": b["corrupted"]},
        ], max_new_tokens=4096, temperature=0.0)
        parsed = safe_extract_json_object(resp.get("text", "")) or {}
        pred_doc = {
            "mode": mode, "story_id": sid, "input_tokens": resp.get("input_tokens", 0),
            "output_tokens": resp.get("output_tokens", 0), "elapsed_s": resp.get("elapsed_s", 0.0),
            "error": resp.get("error"),
            "findings": parsed.get("findings") if isinstance(parsed.get("findings"), list) else [],
            "raw_text_prefix": resp.get("text", "")[:1500],
        }
        ppath.write_text(json.dumps(pred_doc, indent=2, ensure_ascii=False), encoding="utf-8")
    else:
        pred_doc = run_sectioned_mmb_audit(
            b["corrupted_units"], llm, ppath.with_name(f"track_b_{mode}_partial.json"),
            window_chars=cfg.get("mmb_window_chars", 22000),
        )
        pred_doc.update({"mode": mode, "story_id": sid})
        ppath.write_text(json.dumps(pred_doc, indent=2, ensure_ascii=False), encoding="utf-8")
        ppath.with_name(f"track_b_{mode}_partial.json").unlink(missing_ok=True)

    res = score_track_b_mmb(pred_doc.get("findings") or [], b["manifest"].get("items") or [], judge, max_candidates=cfg["mmb_max_candidates"])
    res.update({"mode": mode, "story_id": sid, "graded_at": datetime.now(timezone.utc).isoformat()})
    spath.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")


# ---------------------------------------------------------------------------
# Progress summary (rewritten after every unit)
# ---------------------------------------------------------------------------

def _stream_stats(grades: list[dict[str, Any]]) -> dict[str, Any]:
    agg = aggregate_track_a_qa(grades)
    n = len(grades)
    counts = {c: agg["by_category"][c]["count"] for c in QA_CATEGORIES}
    covered = [c for c in QA_CATEGORIES if counts[c] > 0]
    macro = round(sum(agg["by_category"][c]["score_pct"] for c in covered) / len(covered), 2) if covered else None
    ci = None
    if n >= 2:
        xs = [int(g["score"]) / 2.0 for g in grades]
        mu = sum(xs) / n
        var = sum((x - mu) ** 2 for x in xs) / (n - 1)
        ci = round(100 * 1.96 * math.sqrt(var / n), 2)
    return {
        "graded": n,
        "per_category_counts": counts,
        "min_items_per_category": min(counts.values()),
        "balanced": len(set(counts.values())) == 1,
        "qa_micro_pct": agg["qa_score_pct"] if n else None,
        "qa_macro_balanced_pct": macro,
        "ci95_pct": ci,
        "by_category_pct": {c: agg["by_category"][c]["score_pct"] for c in covered},
        "q1_prominence_pct": agg["q1_prominence_pct"],
        "q4_tom_order_pct": agg["q4_tom_order_pct"],
        "judge_recovered_or_parse_errors": sum(
            1 for g in grades if g["verdict"].get("_parse_error") or g["verdict"].get("_recovered_truncated")
        ),
    }


def write_progress(out_dir: Path) -> None:
    lock = out_dir / ".summary.lock"
    with lock.open("w") as lf:
        fcntl.flock(lf, fcntl.LOCK_EX)
        plan = json.loads((out_dir / "plan.json").read_text(encoding="utf-8"))
        total_units = len(plan["units"])
        rows = []
        done_units = 0
        for s in plan["streams"]:
            sid, mode = s["story_id"], s["mode"]
            _, gpath = qa_paths(out_dir, sid, mode)
            grades = list(load_jsonl_map(gpath, "qa_id").values())
            st = _stream_stats(grades)
            done_units += st["graded"]
            _, spath = mmb_paths(out_dir, sid, mode)
            tb = None
            if spath.exists():
                try:
                    d = json.loads(spath.read_text(encoding="utf-8"))
                    tb = {k: d.get(k) for k in (
                        "mmb_f1_pct", "recall_q_pct", "precision_q_pct", "negative_control_fpr_pct",
                        "student_predictions_total", "matched_count", "perfect_2pt_count", "partial_1pt_count",
                    )}
                    done_units += 1
                except json.JSONDecodeError:
                    pass
            rows.append({"story_id": sid, "mode": mode, "story_tokens": s.get("story_tokens"), "track_a": st, "track_b": tb})

        per_mode: dict[str, Any] = {}
        for mode in plan["modes"]:
            ms = [r for r in rows if r["mode"] == mode and r["track_a"]["qa_macro_balanced_pct"] is not None]
            if ms:
                per_mode[mode] = {
                    "streams": len(ms),
                    "mean_qa_macro_balanced_pct": round(sum(r["track_a"]["qa_macro_balanced_pct"] for r in ms) / len(ms), 2),
                    "graded_items": sum(r["track_a"]["graded"] for r in ms),
                }

        doc = {
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "student_model": "thinkingmachines/Inkling-2-Mini",
            "judge_model": "thinkingmachines/Inkling-2-Mini",
            "units_done": done_units,
            "units_total": total_units,
            "streams": rows,
            "per_mode": per_mode,
            "skipped_streams": plan["skipped"],
        }
        (out_dir / "progress.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False), encoding="utf-8")

        md = [
            "# StoryTree-MMB48 Live Results (`thinkingmachines/Inkling-2-Mini`, local student + local 0/1/2 judge)",
            "",
            f"- Updated: `{doc['updated_at']}` | Units done: **{done_units} / {total_units}**",
            "- **Balanced score** = mean of the 8 category scores (each category weighted equally); "
            "scheduling is stratified round-robin, so partial results stay category-balanced.",
            "- CI = 95% normal-approx. confidence half-width on the per-item score.",
            "",
            "| Story | Mode | QA graded | Min/cat | Balanced QA % | Micro QA % | ±CI95 | " + " | ".join(QA_CATEGORIES) + " | MMB F1 % | NC-FPR % |",
            "|---|---|---:|---:|---:|---:|---:|" + "---:|" * len(QA_CATEGORIES) + "---:|---:|",
        ]
        for r in rows:
            a, t = r["track_a"], r["track_b"] or {}

            def f(x: Any) -> str:
                return "-" if x is None else f"{x:.1f}"

            md.append(
                f"| `{r['story_id']}` | {r['mode']} | {a['graded']}/96 | {a['min_items_per_category']} | "
                f"**{f(a['qa_macro_balanced_pct'])}** | {f(a['qa_micro_pct'])} | {f(a['ci95_pct'])} | "
                + " | ".join(f(a["by_category_pct"].get(c)) for c in QA_CATEGORIES)
                + f" | {f(t.get('mmb_f1_pct'))} | {f(t.get('negative_control_fpr_pct'))} |"
            )
        if per_mode:
            md += ["", "**Per-mode mean balanced QA score:** " + ", ".join(
                f"{m}: {v['mean_qa_macro_balanced_pct']:.1f}% ({v['streams']} streams, {v['graded_items']} items)"
                for m, v in per_mode.items())]
        if plan["skipped"]:
            md += ["", "**Skipped streams:** " + "; ".join(f"`{s['story_id']}` {s['mode']} ({s['reason']})" for s in plan["skipped"])]
        (out_dir / "SUMMARY.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        fcntl.flock(lf, fcntl.LOCK_UN)


# ---------------------------------------------------------------------------
# Workers & main
# ---------------------------------------------------------------------------

def worker_loop(gpu_id: int, unit_q: Any, out_dir_s: str, cfg: dict[str, Any], mock: bool) -> None:
    out_dir = Path(out_dir_s)
    llm: BaseLocalLLM = MockLocalLLM() if mock else Inkling2MiniLocalLLM(
        gpu_id=gpu_id, max_context_tokens=cfg["token_limit"] + 4096
    )
    judge = Inkling2LocalJudge(llm)
    bundles: dict[str, dict[str, Any]] = {}
    while True:
        u = unit_q.get()
        if u is None:
            break
        if unit_done(out_dir, u):
            continue
        sid = u["story_id"]
        if sid not in bundles:
            bundles[sid] = load_bundle(sid)
        t0 = time.time()
        try:
            if u["kind"] == "qa":
                do_qa_unit(u, bundles[sid], llm, judge, out_dir, cfg)
            else:
                do_mmb_unit(u, bundles[sid], llm, judge, out_dir, cfg)
            write_progress(out_dir)
            label = u.get("qa_id") or f"TRACK-B {u['mode']}"
            print(f"[GPU{gpu_id}] done {sid} {u['mode']} {label} (round {u.get('round')}) in {time.time()-t0:.0f}s", flush=True)
        except Exception as exc:  # keep the run alive; record and move on
            locked_append(out_dir / "errors.jsonl", {
                "unit": u, "error": repr(exc), "trace": traceback.format_exc()[-2000:],
                "at": datetime.now(timezone.utc).isoformat(),
            })
            print(f"[GPU{gpu_id}] ERROR on {u}: {exc!r}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="Balanced, resumable StoryTree-MMB48 runner (Inkling-2-Mini)")
    ap.add_argument("--stories", nargs="+", default=["ashen_covenant", "w63_loss_function", "06_hotel_paradiso_84"])
    ap.add_argument("--gpus", nargs="+", type=int, default=[0, 1])
    ap.add_argument("--modes", nargs="+", choices=["single_pass", "agentic_scratchpad"], default=["single_pass", "agentic_scratchpad"])
    ap.add_argument("--tracks", nargs="+", choices=["track_a", "track_b"], default=["track_a", "track_b"])
    ap.add_argument("--single-pass-token-limit", type=int, default=75000)
    ap.add_argument("--mmb-after-rounds", type=int, default=3, help="Schedule Track-B units after this many balanced QA rounds")
    ap.add_argument("--qa-max-calls", type=int, default=16)
    ap.add_argument("--mmb-max-calls", type=int, default=40)
    ap.add_argument("--mmb-max-candidates", type=int, default=3, help="Top-k lexically ranked gold candidates judged per finding")
    ap.add_argument("--out-dir", type=Path, default=REPO_ROOT / "runs" / "inkling2_mini_flagship")
    ap.add_argument("--mock", action="store_true")
    args = ap.parse_args()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    if args.mock:
        def counter(text: str) -> int:
            return int(len(text.split()) * 1.33)
    else:
        from transformers import AutoTokenizer
        tok = AutoTokenizer.from_pretrained(INKLING_SNAPSHOT)

        def counter(text: str) -> int:
            return len(tok.encode(text, add_special_tokens=False))

    plan = build_plan(args.stories, args.modes, args.tracks, args.single_pass_token_limit, counter, args.mmb_after_rounds)
    (args.out_dir / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    pending = [u for u in plan["units"] if not unit_done(args.out_dir, u)]
    print(f"PLAN: {len(plan['streams'])} streams, {len(plan['units'])} units, {len(pending)} pending, "
          f"skipped={[(s['story_id'], s['mode']) for s in plan['skipped']]}", flush=True)
    write_progress(args.out_dir)

    cfg = {"token_limit": args.single_pass_token_limit, "qa_max_calls": args.qa_max_calls, "mmb_max_calls": args.mmb_max_calls, "mmb_max_candidates": args.mmb_max_candidates}
    if args.mock or len(args.gpus) == 1:
        q: Any = pyqueue.Queue()
        for u in pending:
            q.put(u)
        q.put(None)
        worker_loop(args.gpus[0], q, str(args.out_dir), cfg, args.mock)
    else:
        ctx = mp.get_context("spawn")
        q = ctx.Queue()
        for u in pending:
            q.put(u)
        for _ in args.gpus:
            q.put(None)
        procs = [ctx.Process(target=worker_loop, args=(g, q, str(args.out_dir), cfg, False)) for g in args.gpus]
        for p in procs:
            p.start()
        for p in procs:
            p.join()

    write_progress(args.out_dir)
    print(f"ALL DONE. Live summary: {args.out_dir / 'SUMMARY.md'}", flush=True)


if __name__ == "__main__":
    main()
