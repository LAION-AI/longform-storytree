#!/usr/bin/env python3
"""Subscription-based StoryTree-MMB48 Evaluation Runner via Antigravity CLI (`agy`).

Evaluates Antigravity subscription models (e.g. `gemini-4-neon-medium`, `gemini-4-neon-high`,
`gemini-4-hydrogen-medium`, `gemini-4-hydrogen-high`) on the EXACT same StoryTree-MMB48
prompts, Track-A 96-QA catalog, Track-B Blind MMB-48 corrupted fork, Mode 1 (Full-Context
Single-Pass) + Mode 2 (Agentic Sandbox / Sectioned Streaming Audit), and 0/1/2 Judge rubric
as `balanced_runner.py` (`thinkingmachines/Inkling-2-Mini`).

Key guarantees:
1. Zero-leakage blind isolation: every `agy` subprocess runs with `cwd=/tmp/storytree_blind_empty`
   (empty directory, zero repo files), `--disable-slash-commands`, and explicit no-tools instruction.
2. Zero input truncation even on 302k-token stories: `agy` truncates single user messages > ~192 KB,
   so any story > 135 KB is automatically fed across sequential `<= 135 KB` `stream-json` chunks
   inside a single `agy` conversation, keeping all ~300k tokens natively in context with prompt caching.
3. Impartial 3rd-party 0/1/2 judge: defaults to `gemini-4-carbon-medium` so neither Neon nor
   Hydrogen grades itself.
4. Stratified round-robin scheduling, append-only resumability, and identical `progress.json` /
   `SUMMARY.md` output schema to `balanced_runner.py`.
"""

from __future__ import annotations

import argparse
import concurrent.futures
import fcntl
import json
import math
import os
import re
import subprocess
import sys
import threading
import time
import traceback
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmark_suite.balanced_runner import (  # noqa: E402
    load_bundle,
    load_jsonl_map,
    locked_append,
    mmb_paths,
    qa_paths,
    run_sectioned_mmb_audit,
    stratified_qa_order,
    unit_done,
)
from benchmark_suite.eval_harness import (  # noqa: E402
    BLIND_MMB_SINGLE_PASS_PROMPT,
    JUDGE_012_QA_PROMPT,
    BaseJudge,
    aggregate_track_a_qa,
    score_track_b_mmb,
)
from benchmark_suite.inkling2_benchmark import (  # noqa: E402
    TRACK_A_SINGLE_PASS_SYSTEM,
    BaseLocalLLM,
    run_agentic_qa_question,
    safe_extract_json_object,
)
from benchmark_suite.schema import QA_CATEGORIES  # noqa: E402

BLIND_CWD = Path("/tmp/storytree_blind_empty")
CHUNK_BYTE_LIMIT = 130_000  # safely below agy's ~192 KB single-message truncation threshold


def _ensure_blind_cwd() -> Path:
    BLIND_CWD.mkdir(parents=True, exist_ok=True)
    return BLIND_CWD


def _split_utf8_chunks(text: str, max_bytes: int = CHUNK_BYTE_LIMIT) -> list[str]:
    """Split text on line boundaries so every chunk is <= max_bytes in UTF-8."""
    raw = text.encode("utf-8")
    if len(raw) <= max_bytes:
        return [text]
    lines = text.splitlines(keepends=True)
    chunks: list[str] = []
    cur: list[str] = []
    cur_b = 0
    for ln in lines:
        lb = len(ln.encode("utf-8"))
        if cur and cur_b + lb > max_bytes:
            chunks.append("".join(cur))
            cur = []
            cur_b = 0
        if lb > max_bytes:
            # Rare single mega-line fallback: slice by characters conservatively
            step = max(1000, max_bytes // 4)
            for i in range(0, len(ln), step):
                chunks.append(ln[i : i + step])
            continue
        cur.append(ln)
        cur_b += lb
    if cur:
        chunks.append("".join(cur))
    return chunks


def _run_agy_stream_turns(
    model: str,
    user_messages: list[str],
    *,
    timeout_s: int = 300,
    max_retries: int = 3,
) -> list[dict[str, Any]]:
    """Run 1..N user turns in one `agy --input-format stream-json --output-format stream-json` process."""
    cwd = _ensure_blind_cwd()
    payload = "\n".join(
        json.dumps({"event": "user", "message": {"content": m}}, ensure_ascii=False)
        for m in user_messages
    ) + "\n"

    last_err = ""
    for attempt in range(max_retries):
        t0 = time.time()
        try:
            proc = subprocess.run(
                [
                    "agy",
                    "--model",
                    model,
                    "--disable-slash-commands",
                    "--input-format",
                    "stream-json",
                    "--output-format",
                    "stream-json",
                    "--print-timeout",
                    f"{timeout_s}s",
                ],
                input=payload,
                text=True,
                capture_output=True,
                cwd=str(cwd),
                timeout=timeout_s + 60,
            )
            results: list[dict[str, Any]] = []
            for line in proc.stdout.splitlines():
                line = line.strip()
                if not line:
                    continue
                try:
                    ev = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if ev.get("event") == "result" and isinstance(ev.get("result"), dict):
                    results.append(ev["result"])
            if len(results) == len(user_messages) and all(
                r.get("status") == "SUCCESS" for r in results
            ):
                # Reject silent empty-response termination on the final turn (e.g. thinking-only cutoff)
                if (results[-1].get("response") or "").strip():
                    return results
                last_err = f"empty final response (usage={results[-1].get('usage')})"
            else:
                last_err = (
                    f"rc={proc.returncode} got={len(results)}/{len(user_messages)} "
                    f"statuses={[r.get('status') for r in results]} "
                    f"errs={[r.get('error') for r in results if r.get('error')]} "
                    f"stderr={proc.stderr[:300]}"
                )
        except subprocess.TimeoutExpired:
            last_err = f"timeout after {timeout_s}s (elapsed {time.time() - t0:.1f}s)"
        except Exception as exc:
            last_err = f"exception {exc!r}"

        if attempt + 1 < max_retries:
            time.sleep(min(30, 4 * (attempt + 1)))

    raise RuntimeError(f"agy({model}) failed after {max_retries} attempts: {last_err}")


class AgySubscriptionLLM(BaseLocalLLM):
    """BaseLocalLLM adapter backed by Antigravity CLI (`agy`) subscription models."""

    def __init__(self, model_id: str, *, timeout_s: int = 300, max_retries: int = 3):
        self.model_name = model_id
        self.model_id = model_id
        self.timeout_s = timeout_s
        self.max_retries = max_retries

    def _format_messages(self, messages: list[dict[str, str]]) -> str:
        parts = [
            "IMPORTANT: Do NOT call any workspace, file, terminal, or web tools. "
            "Respond directly using ONLY the text provided in this conversation."
        ]
        for m in messages:
            role = m.get("role", "user").upper()
            content = m.get("content", "")
            if role == "SYSTEM":
                parts.append(f"=== SYSTEM INSTRUCTIONS ===\n{content}")
            elif role == "ASSISTANT":
                parts.append(f"=== PREVIOUS ASSISTANT TURN ===\n{content}")
            else:
                parts.append(content)
        return "\n\n".join(parts)

    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        max_new_tokens: int = 512,
        temperature: float = 0.0,
        reasoning_effort: str = "none",
    ) -> dict[str, Any]:
        t0 = time.time()
        combined = self._format_messages(messages)
        chunks = _split_utf8_chunks(combined, CHUNK_BYTE_LIMIT)
        if len(chunks) == 1:
            turns = chunks
        else:
            turns = []
            for idx, ch in enumerate(chunks, 1):
                if idx < len(chunks):
                    turns.append(
                        f"IMPORTANT: Do NOT call any tools. Memorize input chunk {idx}/{len(chunks)} "
                        f"verbatim and reply ONLY with: OK\n\n{ch}"
                    )
                else:
                    turns.append(
                        f"IMPORTANT: Do NOT call any tools. Here is the final input chunk {idx}/{len(chunks)}. "
                        f"Now follow the instructions and answer completely:\n\n{ch}"
                    )

        try:
            results = _run_agy_stream_turns(
                self.model_id,
                turns,
                timeout_s=max(self.timeout_s, 180 + 40 * len(turns)),
                max_retries=self.max_retries,
            )
            last = results[-1]
            usage = last.get("usage") or {}
            return {
                "text": (last.get("response") or "").strip(),
                "input_tokens": int(usage.get("input_tokens", 0)),
                "output_tokens": int(usage.get("output_tokens", 0)),
                "thinking_tokens": int(usage.get("thinking_tokens", 0)),
                "cache_read_tokens": int(usage.get("cache_read_tokens", 0)),
                "elapsed_s": round(time.time() - t0, 2),
                "conversation_id": last.get("conversation_id"),
            }
        except Exception as exc:
            return {
                "text": "",
                "error": str(exc),
                "input_tokens": 0,
                "output_tokens": 0,
                "elapsed_s": round(time.time() - t0, 2),
            }

    def run_single_pass_qa_batch(
        self,
        story_id: str,
        story_text: str,
        qa_items: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        """Load the full story ONCE (chunked if > 130 KB) and ask each QA item sequentially with cache hits."""
        chunks = _split_utf8_chunks(story_text, CHUNK_BYTE_LIMIT)
        turns: list[str] = []
        preamble = (
            "IMPORTANT: Do NOT call any workspace, file, terminal, or web tools. "
            "Read ONLY the story text provided across these messages.\n\n"
            f"{TRACK_A_SINGLE_PASS_SYSTEM}"
        )
        if len(chunks) == 1 and len(qa_items) == 1:
            g = qa_items[0]
            turns.append(
                f"{preamble}\n\n=== FULL STORY ({story_id}) ===\n{chunks[0]}\n=== END STORY ===\n\n"
                f"QUESTION ({g['category']}): {g['question']}\n\n"
                "Answer accurately citing exact unit IDs and key facts:"
            )
            qa_turn_offset = 0
        else:
            for idx, ch in enumerate(chunks, 1):
                header = f"{preamble}\n\n" if idx == 1 else "IMPORTANT: Do NOT call any tools. "
                turns.append(
                    f"{header}Store story chunk {idx}/{len(chunks)} of `{story_id}` in memory "
                    f"and reply ONLY with: OK\n\n{ch}"
                )
            qa_turn_offset = len(chunks)
            for g in qa_items:
                turns.append(
                    "IMPORTANT: Do NOT call any tools. Treat this question independently based ONLY on "
                    f"the complete story `{story_id}` provided above.\n\n"
                    f"QUESTION ({g['category']}): {g['question']}\n\n"
                    "Answer accurately (3-8 concise sentences) citing exact unit IDs and key facts:"
                )

        t0 = time.time()
        results = _run_agy_stream_turns(
            self.model_id,
            turns,
            timeout_s=max(self.timeout_s, 180 + 45 * len(turns)),
            max_retries=self.max_retries,
        )
        total_wall = time.time() - t0
        preds: list[dict[str, Any]] = []
        for idx, g in enumerate(qa_items):
            r = results[qa_turn_offset + idx]
            usage = r.get("usage") or {}
            preds.append({
                "qa_id": g["qa_id"],
                "category": g["category"],
                "student_answer": (r.get("response") or "").strip(),
                "error": r.get("error"),
                "input_tokens": int(usage.get("input_tokens", 0)),
                "output_tokens": int(usage.get("output_tokens", 0)),
                "thinking_tokens": int(usage.get("thinking_tokens", 0)),
                "cache_read_tokens": int(usage.get("cache_read_tokens", 0)),
                "elapsed_s": round(float(r.get("duration_seconds") or (total_wall / max(1, len(qa_items)))), 2),
                "story_chunks": len(chunks),
            })
        return preds


class AgySubscriptionJudge(BaseJudge):
    """Impartial 0/1/2 Judge backed by an Antigravity CLI subscription model (default: gemini-4-carbon-medium)."""

    def __init__(self, model_id: str = "gemini-4-carbon-medium", *, timeout_s: int = 120):
        self.backend_name = f"agy_{model_id}"
        self.llm = AgySubscriptionLLM(model_id, timeout_s=timeout_s, max_retries=3)

    def grade(self, system_prompt: str, payload: dict[str, Any]) -> dict[str, Any]:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
        ]
        last_raw = ""
        for _ in range(2):
            resp = self.llm.chat(messages, max_new_tokens=1024, temperature=0.0)
            last_raw = resp.get("text", "")
            parsed = safe_extract_json_object(last_raw)
            if parsed is not None and "score" in parsed:
                parsed["score"] = int(max(0, min(2, int(parsed["score"]))))
                parsed.setdefault("verdict_label", {0: "WRONG", 1: "PARTIAL", 2: "PERFECT"}[parsed["score"]])
                return parsed
            m = re.search(r'"score"\s*:\s*([012])', last_raw)
            if m:
                sc = int(m.group(1))
                return {
                    "score": sc,
                    "verdict_label": {0: "WRONG", 1: "PARTIAL", 2: "PERFECT"}[sc],
                    "rationale": f"Recovered from truncated judge JSON; raw prefix: {last_raw[:300]}",
                    "_recovered_truncated": True,
                }
        return {
            "score": 0,
            "verdict_label": "WRONG",
            "localization_accurate": False,
            "rationale": f"Judge JSON parse failure; raw prefix: {last_raw[:200]}",
            "_parse_error": True,
        }


# ---------------------------------------------------------------------------
# Progress & Summary Writer (matches balanced_runner.py schema)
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


def write_progress(out_dir: Path, student_model: str, judge_model: str) -> None:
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
                    tb = {
                        k: d.get(k)
                        for k in (
                            "mmb_f1_pct",
                            "recall_q_pct",
                            "precision_q_pct",
                            "negative_control_fpr_pct",
                            "student_predictions_total",
                            "matched_count",
                            "perfect_2pt_count",
                            "partial_1pt_count",
                        )
                    }
                    done_units += 1
                except json.JSONDecodeError:
                    pass
            rows.append({
                "story_id": sid,
                "mode": mode,
                "story_tokens": s.get("story_tokens"),
                "track_a": st,
                "track_b": tb,
            })

        per_mode: dict[str, Any] = {}
        for mode in plan["modes"]:
            ms = [r for r in rows if r["mode"] == mode and r["track_a"]["qa_macro_balanced_pct"] is not None]
            if ms:
                per_mode[mode] = {
                    "streams": len(ms),
                    "mean_qa_macro_balanced_pct": round(
                        sum(r["track_a"]["qa_macro_balanced_pct"] for r in ms) / len(ms), 2
                    ),
                    "graded_items": sum(r["track_a"]["graded"] for r in ms),
                }

        doc = {
            "updated_at": datetime.now(timezone.utc).isoformat(),
            "student_model": student_model,
            "judge_model": judge_model,
            "units_done": done_units,
            "units_total": total_units,
            "streams": rows,
            "per_mode": per_mode,
            "skipped_streams": plan.get("skipped", []),
        }
        (out_dir / "progress.json").write_text(json.dumps(doc, indent=2, ensure_ascii=False), encoding="utf-8")

        md = [
            f"# StoryTree-MMB48 Live Results (`{student_model}`, subscription student + `{judge_model}` 0/1/2 judge)",
            "",
            f"- Updated: `{doc['updated_at']}` | Units done: **{done_units} / {total_units}**",
            "- **Balanced score** = mean of the 8 category scores (each category weighted equally); "
            "scheduling is stratified round-robin, so partial results stay category-balanced.",
            "- CI = 95% normal-approx. confidence half-width on the per-item score.",
            "",
            "| Story | Mode | QA graded | Min/cat | Balanced QA % | Micro QA % | ±CI95 | "
            + " | ".join(QA_CATEGORIES)
            + " | MMB F1 % | NC-FPR % |",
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
            md += [
                "",
                "**Per-mode mean balanced QA score:** "
                + ", ".join(
                    f"{m}: {v['mean_qa_macro_balanced_pct']:.1f}% ({v['streams']} streams, {v['graded_items']} items)"
                    for m, v in per_mode.items()
                ),
            ]
        (out_dir / "SUMMARY.md").write_text("\n".join(md) + "\n", encoding="utf-8")
        fcntl.flock(lf, fcntl.LOCK_UN)


# ---------------------------------------------------------------------------
# Task Executors (Single-Pass Round Batch, Agentic QA, Track-B Single-Pass & Sectioned)
# ---------------------------------------------------------------------------

def _grade_and_record_qa(
    sid: str,
    mode: str,
    g: dict[str, Any],
    pred: dict[str, Any],
    round_num: int,
    judge: AgySubscriptionJudge,
    out_dir: Path,
) -> None:
    _, gpath = qa_paths(out_dir, sid, mode)
    if g["qa_id"] in load_jsonl_map(gpath, "qa_id"):
        return
    t0 = time.time()
    verdict = judge.grade(
        JUDGE_012_QA_PROMPT,
        {
            "question": g["question"],
            "gold_answer": g["gold_answer"],
            "key_facts_for_2_points": g["key_facts_for_2_points"],
            "partial_criteria_for_1_point": g["partial_criteria_for_1_point"],
            "evidence_spans": g.get("evidence_spans", []),
            "student_answer": pred.get("student_answer", ""),
        },
    )
    locked_append(
        gpath,
        {
            "qa_id": g["qa_id"],
            "category": g["category"],
            "prominence": g.get("prominence"),
            "tom_order": g.get("tom_order"),
            "temporal_band": g.get("temporal_band"),
            "round": round_num,
            "score": verdict["score"],
            "verdict": verdict,
            "judge_elapsed_s": round(time.time() - t0, 2),
            "graded_at": datetime.now(timezone.utc).isoformat(),
        },
    )


def run_single_pass_round_task(
    sid: str,
    round_num: int,
    qa_ids: list[str],
    bundle: dict[str, Any],
    llm: AgySubscriptionLLM,
    judge: AgySubscriptionJudge,
    out_dir: Path,
    student_model: str,
    judge_model: str,
) -> None:
    ppath, gpath = qa_paths(out_dir, sid, "single_pass")
    cached_preds = load_jsonl_map(ppath, "qa_id")
    graded_map = load_jsonl_map(gpath, "qa_id")

    need_pred_items = [
        bundle["qa_map"][qid]
        for qid in qa_ids
        if qid not in graded_map
        and (
            qid not in cached_preds
            or cached_preds[qid].get("error")
            or not cached_preds[qid].get("student_answer")
        )
    ]

    if need_pred_items:
        # For short stories (<= 130 KB), ask 1 question per independent session;
        # for long stories (> 130 KB), batch the 8 distinct-category questions of this round in one cached session.
        story_bytes = len(bundle["clean"].encode("utf-8"))
        if story_bytes <= CHUNK_BYTE_LIMIT:
            for item in need_pred_items:
                preds = llm.run_single_pass_qa_batch(sid, bundle["clean"], [item])
                for p in preds:
                    locked_append(ppath, p)
                    cached_preds[p["qa_id"]] = p
        else:
            preds = llm.run_single_pass_qa_batch(sid, bundle["clean"], need_pred_items)
            for p in preds:
                locked_append(ppath, p)
                cached_preds[p["qa_id"]] = p

    for qid in qa_ids:
        if qid in graded_map:
            continue
        p = cached_preds.get(qid)
        if not p or not p.get("student_answer"):
            continue
        _grade_and_record_qa(sid, "single_pass", bundle["qa_map"][qid], p, round_num, judge, out_dir)
    write_progress(out_dir, student_model, judge_model)


def run_agentic_qa_task(
    sid: str,
    round_num: int,
    qid: str,
    bundle: dict[str, Any],
    llm: AgySubscriptionLLM,
    judge: AgySubscriptionJudge,
    out_dir: Path,
    qa_max_calls: int,
    student_model: str,
    judge_model: str,
) -> None:
    ppath, gpath = qa_paths(out_dir, sid, "agentic_scratchpad")
    if qid in load_jsonl_map(gpath, "qa_id"):
        return
    cached = load_jsonl_map(ppath, "qa_id").get(qid)
    g = bundle["qa_map"][qid]
    if cached is None or cached.get("error") or not cached.get("student_answer"):
        res = run_agentic_qa_question(
            bundle["st"].units, g["question"], llm, max_calls=qa_max_calls, max_new_tokens=1024
        )
        pred = {"qa_id": qid, "category": g["category"], **res}
        locked_append(ppath, pred)
    else:
        pred = cached
    _grade_and_record_qa(sid, "agentic_scratchpad", g, pred, round_num, judge, out_dir)
    write_progress(out_dir, student_model, judge_model)


def run_mmb_task(
    sid: str,
    mode: str,
    bundle: dict[str, Any],
    llm: AgySubscriptionLLM,
    judge: AgySubscriptionJudge,
    out_dir: Path,
    mmb_max_candidates: int,
    student_model: str,
    judge_model: str,
) -> None:
    ppath, spath = mmb_paths(out_dir, sid, mode)
    if spath.exists():
        try:
            if "mmb_f1_pct" in json.loads(spath.read_text(encoding="utf-8")):
                return
        except json.JSONDecodeError:
            pass
    ppath.parent.mkdir(parents=True, exist_ok=True)

    if ppath.exists():
        pred_doc = json.loads(ppath.read_text(encoding="utf-8"))
    elif mode == "single_pass":
        # Full-context blind MMB-48 audit across the ENTIRE corrupted story (chunked cleanly if > 130 KB)
        chunks = _split_utf8_chunks(bundle["corrupted"], CHUNK_BYTE_LIMIT)
        turns: list[str] = []
        preamble = (
            "IMPORTANT: Do NOT call any workspace, file, terminal, or web tools. "
            "Read ONLY the story text provided across these messages.\n\n"
            f"{BLIND_MMB_SINGLE_PASS_PROMPT}"
        )
        if len(chunks) == 1:
            turns.append(f"{preamble}\n\n=== STORY ({sid}) ===\n{chunks[0]}\n=== END STORY ===")
        else:
            for idx, ch in enumerate(chunks, 1):
                header = f"{preamble}\n\n" if idx == 1 else "IMPORTANT: Do NOT call any tools. "
                if idx < len(chunks):
                    turns.append(
                        f"{header}Read and memorize story chunk {idx}/{len(chunks)} of `{sid}` carefully "
                        f"for continuity and mental-model breakdowns, and reply ONLY with: OK\n\n{ch}"
                    )
                else:
                    turns.append(
                        f"IMPORTANT: Do NOT call any tools. Here is the final chunk {idx}/{len(chunks)} of `{sid}`:\n\n"
                        f"{ch}\n\n=== END STORY ===\n\n"
                        "Now output ONLY valid JSON {\"findings\": [...]} listing EVERY genuine Mental Model Breakdown "
                        "you detected across the entire story above."
                    )
        t0 = time.time()
        results = _run_agy_stream_turns(
            llm.model_id,
            turns,
            timeout_s=max(900, 300 + 90 * len(turns)),
            max_retries=3,
        )
        last = results[-1]
        raw_txt = (last.get("response") or "").strip()
        usage = last.get("usage") or {}
        parsed = safe_extract_json_object(raw_txt) or {}
        pred_doc = {
            "mode": mode,
            "story_id": sid,
            "input_tokens": int(usage.get("input_tokens", 0)),
            "output_tokens": int(usage.get("output_tokens", 0)),
            "cache_read_tokens": int(usage.get("cache_read_tokens", 0)),
            "elapsed_s": round(time.time() - t0, 2),
            "story_chunks": len(chunks),
            "error": last.get("error"),
            "findings": parsed.get("findings") if isinstance(parsed.get("findings"), list) else [],
            "raw_text_prefix": raw_txt[:2000],
        }
        ppath.write_text(json.dumps(pred_doc, indent=2, ensure_ascii=False), encoding="utf-8")
    else:
        pred_doc = run_sectioned_mmb_audit(
            bundle["corrupted_units"],
            llm,
            ppath.with_name(f"track_b_{mode}_partial.json"),
            window_chars=22000,
        )
        pred_doc.update({"mode": mode, "story_id": sid})
        ppath.write_text(json.dumps(pred_doc, indent=2, ensure_ascii=False), encoding="utf-8")
        ppath.with_name(f"track_b_{mode}_partial.json").unlink(missing_ok=True)

    res = score_track_b_mmb(
        pred_doc.get("findings") or [],
        bundle["manifest"].get("items") or [],
        judge,
        max_candidates=mmb_max_candidates,
    )
    res.update({"mode": mode, "story_id": sid, "graded_at": datetime.now(timezone.utc).isoformat()})
    spath.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
    write_progress(out_dir, student_model, judge_model)


# ---------------------------------------------------------------------------
# Main Orchestrator
# ---------------------------------------------------------------------------

def main() -> None:
    ap = argparse.ArgumentParser(description="StoryTree-MMB48 Subscription Runner via `agy` CLI")
    ap.add_argument("--student-model", required=True, help="e.g. gemini-4-neon-high or gemini-4-hydrogen-high")
    ap.add_argument("--judge-model", default="gemini-4-carbon-medium", help="Impartial 3rd-party 0/1/2 judge model")
    ap.add_argument("--stories", nargs="+", default=["ashen_covenant", "w63_loss_function", "06_hotel_paradiso_84"])
    ap.add_argument("--modes", nargs="+", choices=["single_pass", "agentic_scratchpad"], default=["single_pass", "agentic_scratchpad"])
    ap.add_argument("--tracks", nargs="+", choices=["track_a", "track_b"], default=["track_a", "track_b"])
    ap.add_argument("--max-rounds", type=int, default=12, help="Number of stratified 8-QA rounds (12 = full 96 QA)")
    ap.add_argument("--mmb-after-rounds", type=int, default=2, help="Schedule Track-B after this many rounds")
    ap.add_argument("--qa-max-calls", type=int, default=16)
    ap.add_argument("--mmb-max-candidates", type=int, default=3)
    ap.add_argument("--workers", type=int, default=3, help="Concurrent agy worker threads")
    ap.add_argument("--out-dir", type=Path, required=True)
    args = ap.parse_args()

    _ensure_blind_cwd()
    args.out_dir.mkdir(parents=True, exist_ok=True)

    bundles = {sid: load_bundle(sid) for sid in args.stories}
    orders = {sid: [q["qa_id"] for q in stratified_qa_order(bundles[sid]["qa"])] for sid in args.stories}

    streams = []
    for sid in args.stories:
        est_tok = int(len(bundles[sid]["clean"].split()) * 1.33)
        for mode in args.modes:
            streams.append({"story_id": sid, "mode": mode, "story_tokens": est_tok})

    # Build canonical unit list for progress.json (compatible with balanced_runner.py)
    plan_units: list[dict[str, Any]] = []
    max_rounds = min(args.max_rounds, max(len(o) // len(QA_CATEGORIES) for o in orders.values()))
    for r in range(max_rounds):
        for c in range(len(QA_CATEGORIES)):
            for s in streams:
                if "track_a" not in args.tracks:
                    continue
                idx = r * len(QA_CATEGORIES) + c
                if idx < len(orders[s["story_id"]]):
                    plan_units.append({
                        "kind": "qa",
                        "story_id": s["story_id"],
                        "mode": s["mode"],
                        "qa_id": orders[s["story_id"]][idx],
                        "round": r + 1,
                    })
        if "track_b" in args.tracks and (r + 1 == args.mmb_after_rounds or (r + 1 == max_rounds and args.mmb_after_rounds > max_rounds)):
            for s in streams:
                plan_units.append({"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"], "round": r + 1})

    if "track_b" in args.tracks and "track_a" not in args.tracks:
        plan_units = [{"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"], "round": 0} for s in streams]

    plan = {
        "student_model": args.student_model,
        "judge_model": args.judge_model,
        "stories": args.stories,
        "modes": args.modes,
        "tracks": args.tracks,
        "max_rounds": max_rounds,
        "streams": streams,
        "skipped": [],
        "units": plan_units,
    }
    (args.out_dir / "plan.json").write_text(json.dumps(plan, indent=2, ensure_ascii=False), encoding="utf-8")
    write_progress(args.out_dir, args.student_model, args.judge_model)

    # Build coarse executable jobs in balanced round-robin order:
    # - single_pass Track-A: 1 job = 1 full 8-question round (reuses loaded 302k story cache!)
    # - agentic_scratchpad Track-A: 1 job = 1 QA item
    # - Track-B: 1 job = whole corrupted story
    jobs: list[dict[str, Any]] = []
    for r in range(max_rounds):
        if "track_a" in args.tracks:
            # First schedule single_pass rounds (fast cached full-context!)
            for s in streams:
                if s["mode"] == "single_pass":
                    qids = orders[s["story_id"]][r * 8 : (r + 1) * 8]
                    story_bytes = len(bundles[s["story_id"]]["clean"].encode("utf-8"))
                    if story_bytes <= CHUNK_BYTE_LIMIT:
                        for qid in qids:
                            if not unit_done(args.out_dir, {"kind": "qa", "story_id": s["story_id"], "mode": "single_pass", "qa_id": qid}):
                                jobs.append({"kind": "sp_round", "story_id": s["story_id"], "round": r + 1, "qa_ids": [qid]})
                    elif qids and any(
                        not unit_done(args.out_dir, {"kind": "qa", "story_id": s["story_id"], "mode": "single_pass", "qa_id": qid})
                        for qid in qids
                    ):
                        jobs.append({"kind": "sp_round", "story_id": s["story_id"], "round": r + 1, "qa_ids": qids})
            # Then schedule agentic_scratchpad items for this round
            for c in range(len(QA_CATEGORIES)):
                for s in streams:
                    if s["mode"] == "agentic_scratchpad":
                        idx = r * 8 + c
                        if idx < len(orders[s["story_id"]]):
                            qid = orders[s["story_id"]][idx]
                            if not unit_done(args.out_dir, {"kind": "qa", "story_id": s["story_id"], "mode": "agentic_scratchpad", "qa_id": qid}):
                                jobs.append({"kind": "ag_qa", "story_id": s["story_id"], "round": r + 1, "qa_id": qid})
        if "track_b" in args.tracks and (r + 1 == args.mmb_after_rounds or (r + 1 == max_rounds and args.mmb_after_rounds > max_rounds)):
            for s in streams:
                if not unit_done(args.out_dir, {"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"]}):
                    jobs.append({"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"], "round": r + 1})

    if "track_b" in args.tracks and "track_a" not in args.tracks:
        for s in streams:
            if not unit_done(args.out_dir, {"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"]}):
                jobs.append({"kind": "mmb", "story_id": s["story_id"], "mode": s["mode"], "round": 0})

    print(
        f"[AGY RUNNER] student={args.student_model} judge={args.judge_model} "
        f"streams={len(streams)} total_units={len(plan_units)} pending_jobs={len(jobs)} workers={args.workers}",
        flush=True,
    )

    llm = AgySubscriptionLLM(args.student_model)
    judge = AgySubscriptionJudge(args.judge_model)
    print_lock = threading.Lock()

    def _exec(job: dict[str, Any]) -> None:
        t0 = time.time()
        sid = job["story_id"]
        try:
            if job["kind"] == "sp_round":
                run_single_pass_round_task(
                    sid, job["round"], job["qa_ids"], bundles[sid], llm, judge,
                    args.out_dir, args.student_model, args.judge_model,
                )
                lbl = f"single_pass round {job['round']} ({len(job['qa_ids'])} QA)"
            elif job["kind"] == "ag_qa":
                run_agentic_qa_task(
                    sid, job["round"], job["qa_id"], bundles[sid], llm, judge,
                    args.out_dir, args.qa_max_calls, args.student_model, args.judge_model,
                )
                lbl = f"agentic_scratchpad {job['qa_id']} (round {job['round']})"
            else:
                run_mmb_task(
                    sid, job["mode"], bundles[sid], llm, judge,
                    args.out_dir, args.mmb_max_candidates, args.student_model, args.judge_model,
                )
                lbl = f"TRACK-B {job['mode']}"
            with print_lock:
                print(f"[{args.student_model}] DONE {sid} {lbl} in {time.time() - t0:.1f}s", flush=True)
        except Exception as exc:
            locked_append(
                args.out_dir / "errors.jsonl",
                {
                    "job": job,
                    "error": repr(exc),
                    "trace": traceback.format_exc()[-2000:],
                    "at": datetime.now(timezone.utc).isoformat(),
                },
            )
            with print_lock:
                print(f"[{args.student_model}] ERROR on {job}: {exc!r}", flush=True)

    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futs = [pool.submit(_exec, j) for j in jobs]
        for fut in concurrent.futures.as_completed(futs):
            fut.result()

    write_progress(args.out_dir, args.student_model, args.judge_model)
    print(f"[{args.student_model}] ALL DONE! Summary: {args.out_dir / 'SUMMARY.md'}", flush=True)


if __name__ == "__main__":
    main()
