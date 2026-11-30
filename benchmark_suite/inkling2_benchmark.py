#!/usr/bin/env python3
"""Local End-to-End StoryTree-MMB48 Benchmark Runner for thinkingmachines/Inkling-2-Mini.

Runs thinkingmachines/Inkling-2-Mini (26.4B Looped MoE, 3.4B active, 1M context) completely
locally on 1 or 2 NVIDIA RTX 3090 GPUs ($0 API cost) in BOTH roles:
  1. Student Model:
     - Track A (Intact Clean-Gold QA: 96 uniform items/story) in Mode 1 (Single-Pass) & Mode 2 (Agentic Sandbox)
     - Track B (Blind MMB-48 Detection on corrupted_story.txt: NO count disclosure!) in Mode 1 & Mode 2
  2. Local 0 / 1 / 2 Judge (`Inkling2LocalJudge`, subclass of `eval_harness.BaseJudge`):
     - Grades Track A QA predictions -> QA Accuracy % + Q1..Q8 + Q1 major/marginal + Q4 1st/2nd/3rd ToM
     - Grades Track B Blind MMB-48 predictions -> MMB-48 F1 %, Recall_q %, Precision_q %, NC-FPR %

Uses `/mnt/nvme/emobench/hsb/inkling2_nf4_loader.py` (4-bit NF4 single-GPU loader, ~15 GB base VRAM)
with serialized CPU loading (`fcntl.flock`) so 2-GPU parallel execution stays <= 52 GB CPU RAM.
Also supports `--mock` mode for fast deterministic unit-testing without GPU weights.
"""

from __future__ import annotations

import argparse
import copy
import fcntl
import gc
import json
import multiprocessing as mp
import os
import re
import sys
import time
from pathlib import Path
from typing import Any, Callable

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from benchmark_suite.eval_harness import (
    BLIND_MMB_AGENTIC_SYSTEM_PROMPT,
    BLIND_MMB_SINGLE_PASS_PROMPT,
    JUDGE_012_MMB_PROMPT,
    JUDGE_012_QA_PROMPT,
    BaseJudge,
    StorySandbox,
    _extract_json_object,
    aggregate_track_a_qa,
    run_agentic_loop,
    score_track_b_mmb,
)
from benchmark_suite.story_loader import StoryUnit, load_story


# ---------------------------------------------------------------------------
# Strict Track-A QA Prompts (Mode 1 Single-Pass & Mode 2 Agentic Sandbox)
# ---------------------------------------------------------------------------

TRACK_A_SINGLE_PASS_SYSTEM = """You are an expert long-context narrative comprehension analyst.
Read the entire Clean-Gold story provided and answer the user's question with precision.
Requirements:
- Cite exact episodes, scenes, or beats where key transitions occur.
- Name the exact characters, objects, rules, or mental-state orders involved.
- Be thorough yet concise (3-8 sentences). Do NOT invent facts unsupported by the text."""

TRACK_A_AGENTIC_SYSTEM = """You are running in Agentic Multi-Call QA Mode over a long-form story.
Use the read-only sandbox tools to locate exact evidence across episodes/scenes/beats, keep brief notes in your scratchpad, and call submit_answer once you have verified all key facts.

Available tools (respond ONLY with JSON {"tool": "...", "args": {...}}):
- list_units: {}
- read_unit: {"unit_id": "...", "start_line": 1, "end_line": 200}
- search_text: {"query": "...", "regex": false, "max_hits": 25}
- scratchpad_write: {"key": "...", "note": "..."}
- scratchpad_read: {"key": null}
- submit_answer: {"answer": "Complete, evidence-grounded answer citing exact unit_ids, mechanisms, and key facts."}
"""


# ---------------------------------------------------------------------------
# Robust JSON Extraction & Partial-Array Recovery
# ---------------------------------------------------------------------------

def safe_extract_json_object(raw: str) -> dict[str, Any] | None:
    """Parse a JSON object from model output, tolerating code fences or trailing prose."""
    if not raw:
        return None
    try:
        obj = _extract_json_object(raw)
        if isinstance(obj, dict):
            return obj
    except Exception:
        pass
    # Attempt recovery for truncated {"findings": [{...}, {...}
    m = re.search(r'"findings"\s*:\s*\[', raw)
    if m:
        arr_text = raw[m.end() :]
        recovered: list[dict[str, Any]] = []
        depth = 0
        start = -1
        in_str = False
        esc = False
        for i, ch in enumerate(arr_text):
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
                continue
            if ch == '"':
                in_str = True
            elif ch == "{":
                if depth == 0:
                    start = i
                depth += 1
            elif ch == "}":
                depth -= 1
                if depth == 0 and start >= 0:
                    try:
                        recovered.append(json.loads(arr_text[start : i + 1]))
                    except Exception:
                        pass
                    start = -1
        if recovered:
            return {"findings": recovered, "_recovered_truncated": True}
    return None


def parse_corrupted_story_units(corrupted_text: str, clean_units: list[StoryUnit]) -> list[StoryUnit]:
    """Split public `corrupted_story.txt` back into unit-indexed StoryUnits for Mode 2 Sandbox."""
    header_rx = re.compile(r"^[=-]{10,}\s*\[([^\]]+)\]\s*(.*?)\s*[=-]{10,}$", re.M)
    matches = list(header_rx.finditer(corrupted_text))
    if not matches:
        return [
            StoryUnit(
                unit_id="full_story",
                title="Corrupted Story",
                text=corrupted_text,
                words=len(corrupted_text.split()),
            )
        ]
    units: list[StoryUnit] = []
    for i, m in enumerate(matches):
        uid = m.group(1).strip()
        title = m.group(2).strip()
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(corrupted_text)
        body = corrupted_text[start:end].strip()
        units.append(StoryUnit(unit_id=uid, title=title, text=body, words=len(body.split())))
    return units


# ---------------------------------------------------------------------------
# Inkling-2-Mini Local Inference Engine (+ Deterministic Mock for Unit Tests)
# ---------------------------------------------------------------------------

class BaseLocalLLM:
    model_name: str = "thinkingmachines/Inkling-2-Mini"

    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        max_new_tokens: int = 512,
        temperature: float = 0.0,
        reasoning_effort: str = "none",
    ) -> dict[str, Any]:
        raise NotImplementedError

    def token_count(self, text: str) -> int:
        return max(1, int(len(text.split()) * 1.33))


class MockLocalLLM(BaseLocalLLM):
    """Deterministic zero-GPU mock for testing the complete end-to-end runner."""

    model_name = "mock/Inkling-2-Mini"

    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        max_new_tokens: int = 512,
        temperature: float = 0.0,
        reasoning_effort: str = "none",
    ) -> dict[str, Any]:
        sys_msg = messages[0]["content"] if messages else ""
        user_msg = messages[-1]["content"] if messages else ""

        if "strict, impartial benchmark grader" in sys_msg:
            if "gold_breakdown" in user_msg:
                txt = json.dumps({
                    "score": 2,
                    "verdict_label": "PERFECT",
                    "localization_accurate": True,
                    "false_positive_or_hallucination": False,
                    "missing_details": [],
                    "rationale": "Mock judge matched breakdown.",
                })
            else:
                txt = json.dumps({
                    "score": 2,
                    "verdict_label": "PERFECT",
                    "localization_accurate": True,
                    "covered_key_facts": ["mock_fact"],
                    "missing_details": [],
                    "rationale": "Mock judge verified QA.",
                })
            return {"text": txt, "input_tokens": 120, "output_tokens": 35, "elapsed_s": 0.01}

        if "Agentic Multi-Call QA Mode" in sys_msg:
            if len(messages) <= 2:
                txt = json.dumps({"tool": "list_units", "args": {}})
            else:
                txt = json.dumps({
                    "tool": "submit_answer",
                    "args": {"answer": "Verified from unit_id ep-01_sc-001 with exact evidence."},
                })
            return {"text": txt, "input_tokens": 150, "output_tokens": 25, "elapsed_s": 0.01}

        if "Agentic Multi-Call Mental-Model Audit Mode" in sys_msg:
            if len(messages) <= 2:
                txt = json.dumps({"tool": "list_units", "args": {}})
            else:
                txt = json.dumps({
                    "tool": "submit_findings",
                    "args": {
                        "findings": [{
                            "unit_id": "ep-01_sc-001",
                            "anchor_quote": "mock quote",
                            "suspected_class": "F01",
                            "violated_premise_unit_id": "ep-01_sc-001",
                            "explanation": "Mock breakdown finding.",
                        }]
                    },
                })
            return {"text": txt, "input_tokens": 150, "output_tokens": 45, "elapsed_s": 0.01}

        if "Identify EVERY genuine Mental Model Breakdown" in sys_msg:
            txt = json.dumps({
                "findings": [{
                    "unit_id": "ep-01_sc-001",
                    "anchor_quote": "mock single-pass quote",
                    "suspected_class": "F01",
                    "violated_premise_unit_id": "ep-01_sc-001",
                    "explanation": "Mock single-pass finding.",
                }]
            })
            return {"text": txt, "input_tokens": 500, "output_tokens": 45, "elapsed_s": 0.01}

        return {
            "text": "In ep-01_sc-001, the character's physical and mental state shifts due to the verified evidence.",
            "input_tokens": 400,
            "output_tokens": 20,
            "elapsed_s": 0.01,
        }


class Inkling2MiniLocalLLM(BaseLocalLLM):
    """4-bit NF4 single-GPU engine for thinkingmachines/Inkling-2-Mini (26.4B Looped MoE)."""

    model_name = "thinkingmachines/Inkling-2-Mini"

    def __init__(
        self,
        gpu_id: int = 0,
        lock_file: str = "/tmp/inkling2_benchmark_load.lock",
        per_expert: bool = True,
        max_context_tokens: int = 128000,
    ):
        import torch

        hsb_parent = "/mnt/nvme/emobench"
        if hsb_parent not in sys.path:
            sys.path.insert(0, hsb_parent)
        from hsb.inkling2_nf4_loader import load_inkling2_nf4_single_gpu

        self.gpu_id = gpu_id
        self.device = torch.device(f"cuda:{gpu_id}")
        self.max_context_tokens = max_context_tokens
        torch.cuda.set_device(gpu_id)

        with open(lock_file, "w") as lf:
            fcntl.flock(lf, fcntl.LOCK_EX)
            self.model, self.tok = load_inkling2_nf4_single_gpu(
                device_idx=gpu_id,
                quantize_linear=True,
                per_expert=per_expert,
                verbose=True,
            )
            fcntl.flock(lf, fcntl.LOCK_UN)

        self.model.eval()
        self.model.config.use_cache = True
        self.eos_ids = [
            i
            for i in (self.tok.eos_token_id, self.tok.convert_tokens_to_ids("<|end_message|>"))
            if i is not None
        ]

    def _format_prompt(self, messages: list[dict[str, str]], reasoning_effort: str = "none") -> str:
        base = self.tok.apply_chat_template(
            messages,
            tokenize=False,
            add_generation_prompt=True,
            reasoning_effort=reasoning_effort,
        )
        if reasoning_effort == "none" and not base.endswith("<|message_model|><|content_text|>"):
            base = base + "<|message_model|><|content_text|>"
        return base

    def token_count(self, text: str) -> int:
        return len(self.tok.encode(text, add_special_tokens=False))

    def chat(
        self,
        messages: list[dict[str, str]],
        *,
        max_new_tokens: int = 512,
        temperature: float = 0.0,
        reasoning_effort: str = "none",
    ) -> dict[str, Any]:
        import torch

        t0 = time.time()
        prompt_str = self._format_prompt(messages, reasoning_effort=reasoning_effort)
        inp = self.tok(prompt_str, return_tensors="pt")
        in_len = int(inp["input_ids"].shape[1])

        if in_len > self.max_context_tokens:
            return {
                "text": "",
                "error": f"PROMPT_EXCEEDS_MAX_CONTEXT ({in_len} > {self.max_context_tokens})",
                "input_tokens": in_len,
                "output_tokens": 0,
                "elapsed_s": round(time.time() - t0, 3),
            }

        inp = {k: v.to(self.device) for k, v in inp.items()}
        gen_kw: dict[str, Any] = {
            "max_new_tokens": max_new_tokens,
            "eos_token_id": self.eos_ids,
            "pad_token_id": self.tok.pad_token_id,
            "use_cache": True,
        }
        if temperature <= 0.0:
            gen_kw["do_sample"] = False
        else:
            gen_kw["do_sample"] = True
            gen_kw["temperature"] = temperature
            gen_kw["top_p"] = 0.9

        try:
            with torch.no_grad():
                out_ids = self.model.generate(**inp, **gen_kw)
            new_tokens = out_ids[0, in_len:]
            out_len = int(new_tokens.shape[0])
            text = self.tok.decode(new_tokens, skip_special_tokens=True).strip()
            # Strip optional thought tags if reasoning_effort != none
            if "</thought>" in text:
                text = text.split("</thought>", 1)[-1].strip()
            del inp, out_ids
            torch.cuda.empty_cache()
            return {
                "text": text,
                "input_tokens": in_len,
                "output_tokens": out_len,
                "elapsed_s": round(time.time() - t0, 3),
            }
        except torch.cuda.OutOfMemoryError as exc:
            del inp
            gc.collect()
            torch.cuda.empty_cache()
            return {
                "text": "",
                "error": f"CUDA_OOM at {in_len} input tokens: {exc}",
                "input_tokens": in_len,
                "output_tokens": 0,
                "elapsed_s": round(time.time() - t0, 3),
            }


# ---------------------------------------------------------------------------
# Local 0 / 1 / 2 Judge Powered Directly by Inkling-2-Mini
# ---------------------------------------------------------------------------

class Inkling2LocalJudge(BaseJudge):
    """Zero-API-cost local 0/1/2 Judge backed by Inkling2MiniLocalLLM."""

    backend_name = "local_inkling2_mini"

    def __init__(self, llm: BaseLocalLLM, max_new_tokens: int = 384):
        self.llm = llm
        self.max_new_tokens = max_new_tokens

    def grade(self, system_prompt: str, payload: dict[str, Any]) -> dict[str, Any]:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
        ]
        last_raw = ""
        for temp in (0.0, 0.15):
            resp = self.llm.chat(messages, max_new_tokens=self.max_new_tokens, temperature=temp)
            last_raw = resp.get("text", "")
            parsed = safe_extract_json_object(last_raw)
            if parsed is not None and "score" in parsed:
                parsed["score"] = int(max(0, min(2, int(parsed["score"]))))
                parsed.setdefault("verdict_label", {0: "WRONG", 1: "PARTIAL", 2: "PERFECT"}[parsed["score"]])
                return parsed
        return {
            "score": 0,
            "verdict_label": "WRONG",
            "localization_accurate": False,
            "rationale": f"Judge JSON parse failure; raw prefix: {last_raw[:200]}",
            "_parse_error": True,
        }


# ---------------------------------------------------------------------------
# Mode 2 Agentic QA Loop (reuses StorySandbox with `submit_answer`)
# ---------------------------------------------------------------------------

def run_agentic_qa_question(
    units: list[StoryUnit],
    question: str,
    llm: BaseLocalLLM,
    *,
    max_calls: int = 8,
    max_new_tokens: int = 384,
) -> dict[str, Any]:
    sandbox = StorySandbox(units=units)
    history: list[dict[str, str]] = [
        {"role": "system", "content": TRACK_A_AGENTIC_SYSTEM},
        {
            "role": "user",
            "content": (
                f"Story has {len(units)} units. Answer this question with verified evidence:\n\n"
                f"QUESTION: {question}\n\n"
                "Start with search_text or list_units, then read_unit to verify details, and call submit_answer."
            ),
        },
    ]
    final_answer: str | None = None
    total_in = 0
    total_out = 0
    calls_used = 0
    t0 = time.time()

    for step in range(max_calls):
        calls_used += 1
        # Keep conversation window compact on long stories
        if len(history) > 12:
            compact = [history[0], history[1]] + history[-8:]
        else:
            compact = history
        resp = llm.chat(compact, max_new_tokens=max_new_tokens, temperature=0.0)
        total_in += resp.get("input_tokens", 0)
        total_out += resp.get("output_tokens", 0)
        raw = resp.get("text", "")
        action = safe_extract_json_object(raw)

        if not action or "tool" not in action:
            # If the model directly answered in prose on a late step, accept it gracefully
            if step >= 1 and len(raw.strip()) >= 30:
                final_answer = raw.strip()
                break
            history.append({"role": "assistant", "content": raw[:1000]})
            history.append({
                "role": "user",
                "content": 'Invalid tool JSON. Respond ONLY with {"tool": "...", "args": {...}} or call submit_answer.',
            })
            continue

        tool = str(action.get("tool", ""))
        args = action.get("args") or {}
        if tool == "submit_answer":
            final_answer = str(args.get("answer") or args.get("final_answer") or "").strip()
            break

        try:
            result = sandbox.dispatch(tool, args)
        except Exception as exc:
            result = {"error": f"Tool execution error: {exc}"}

        history.append({"role": "assistant", "content": json.dumps(action, ensure_ascii=False)})
        history.append({
            "role": "user",
            "content": json.dumps({"tool_result": result}, ensure_ascii=False)[:8000],
        })

    if final_answer is None:
        # Force final synthesis from gathered context
        force_hist = history[-8:] + [{
            "role": "user",
            "content": "Tool budget exhausted. Now provide your best concise final answer in plain text based on everything you inspected.",
        }]
        resp = llm.chat(force_hist, max_new_tokens=max_new_tokens, temperature=0.0)
        total_in += resp.get("input_tokens", 0)
        total_out += resp.get("output_tokens", 0)
        final_answer = resp.get("text", "").strip()

    return {
        "student_answer": final_answer,
        "calls_used": calls_used,
        "max_calls": max_calls,
        "input_tokens": total_in,
        "output_tokens": total_out,
        "elapsed_s": round(time.time() - t0, 3),
        "scratchpad_keys": sorted(sandbox.scratchpad.keys()),
    }


# ---------------------------------------------------------------------------
# Per-Story End-to-End Evaluation (Track A + Track B × Mode 1 + Mode 2)
# ---------------------------------------------------------------------------

def _load_jsonl_map(path: Path, key: str) -> dict[str, dict[str, Any]]:
    out: dict[str, dict[str, Any]] = {}
    if path.exists():
        for ln in path.read_text(encoding="utf-8").splitlines():
            if ln.strip():
                obj = json.loads(ln)
                out[obj[key]] = obj
    return out


def _append_jsonl(path: Path, row: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(row, ensure_ascii=False) + "\n")


def evaluate_story(
    story_id: str,
    llm: BaseLocalLLM,
    out_dir: Path,
    *,
    modes: tuple[str, ...] = ("single_pass", "agentic_scratchpad"),
    tracks: tuple[str, ...] = ("track_a", "track_b"),
    qa_limit: int | None = None,
    mmb_max_calls: int = 32,
    qa_max_calls: int = 8,
    single_pass_token_limit: int = 110000,
) -> dict[str, Any]:
    """Run complete Student + Local Judge evaluation for one story_id with resumable checkpoints."""
    st = load_story(story_id)
    bench_dir = REPO_ROOT / "benchmarks" / story_id
    clean_text = (bench_dir / "clean_gold" / "clean_gold_story.txt").read_text(encoding="utf-8")
    corrupted_text = (bench_dir / "track_b_mmb48" / "public" / "corrupted_story.txt").read_text(encoding="utf-8")
    qa_gold = [
        json.loads(ln)
        for ln in (bench_dir / "track_a_qa" / "clean_gold_qa.jsonl").read_text(encoding="utf-8").splitlines()
        if ln.strip()
    ]
    if qa_limit is not None:
        qa_gold = qa_gold[:qa_limit]
    mmb_manifest = json.loads(
        (bench_dir / "track_b_mmb48" / "private_gold" / "mmb48_3x48_manifest.json").read_text(encoding="utf-8")
    )

    story_out = out_dir / story_id
    story_out.mkdir(parents=True, exist_ok=True)
    judge = Inkling2LocalJudge(llm=llm)

    clean_toks = llm.token_count(clean_text)
    corrupted_toks = llm.token_count(corrupted_text)
    corrupted_units = parse_corrupted_story_units(corrupted_text, st.units)

    story_summary: dict[str, Any] = {
        "story_id": story_id,
        "format": st.story_format,
        "units": len(st.units),
        "clean_words": st.words,
        "clean_tokens_exact": clean_toks,
        "corrupted_tokens_exact": corrupted_toks,
        "student_model": llm.model_name,
        "judge_model": llm.model_name,
        "results": {},
    }

    # --- TRACK A: Clean-Gold QA ---
    if "track_a" in tracks:
        for mode in modes:
            tag = f"track_a_{mode}"
            preds_path = story_out / f"{tag}_predictions.jsonl"
            scores_path = story_out / f"{tag}_scores.json"
            done_map = _load_jsonl_map(preds_path, "qa_id")

            if mode == "single_pass" and clean_toks > single_pass_token_limit:
                print(
                    f"[{story_id}] {tag}: story is {clean_toks:,} tokens (> single-GPU cap {single_pass_token_limit:,}); "
                    "recording VRAM ceiling cleanly (full evaluation runs in Mode 2).",
                    flush=True,
                )
                skip_doc = {
                    "track": "track_a_clean_gold_qa",
                    "mode": mode,
                    "skipped_reason": f"STORY_TOKENS_EXCEED_SINGLE_GPU_24GB_CAP ({clean_toks} > {single_pass_token_limit})",
                    "qa_score_pct": None,
                }
                scores_path.write_text(json.dumps(skip_doc, indent=2), encoding="utf-8")
                story_summary["results"][tag] = skip_doc
                continue

            print(f"[{story_id}] Running {tag} ({len(qa_gold)} QA items, already_done={len(done_map)})...", flush=True)
            for idx, g in enumerate(qa_gold, 1):
                qid = g["qa_id"]
                if qid in done_map:
                    continue
                if mode == "single_pass":
                    msgs = [
                        {"role": "system", "content": TRACK_A_SINGLE_PASS_SYSTEM},
                        {
                            "role": "user",
                            "content": (
                                f"=== FULL STORY ({story_id}) ===\n{clean_text}\n=== END STORY ===\n\n"
                                f"QUESTION ({g['category']}): {g['question']}\n\n"
                                "Answer accurately citing exact unit IDs and key facts:"
                            ),
                        },
                    ]
                    resp = llm.chat(msgs, max_new_tokens=320, temperature=0.0)
                    row = {
                        "qa_id": qid,
                        "category": g["category"],
                        "student_answer": resp.get("text", ""),
                        "error": resp.get("error"),
                        "input_tokens": resp.get("input_tokens", 0),
                        "output_tokens": resp.get("output_tokens", 0),
                        "elapsed_s": resp.get("elapsed_s", 0.0),
                    }
                else:
                    res = run_agentic_qa_question(
                        st.units, g["question"], llm, max_calls=qa_max_calls, max_new_tokens=320
                    )
                    row = {"qa_id": qid, "category": g["category"], **res}

                _append_jsonl(preds_path, row)
                done_map[qid] = row
                if idx % 12 == 0 or idx == len(qa_gold):
                    print(f"[{story_id}] {tag} student progress: {idx}/{len(qa_gold)}", flush=True)

            # Local 0/1/2 Judge Grading (resumable per item)
            grades_path = story_out / f"{tag}_grades.jsonl"
            grade_map = _load_jsonl_map(grades_path, "qa_id")
            print(f"[{story_id}] Grading {tag} with Inkling-2-Mini 0/1/2 Judge ({len(grade_map)}/{len(qa_gold)} cached)...", flush=True)
            graded: list[dict[str, Any]] = []
            for idx, g in enumerate(qa_gold, 1):
                qid = g["qa_id"]
                if qid in grade_map:
                    graded.append(grade_map[qid])
                    continue
                ans = done_map.get(qid, {}).get("student_answer", "")
                verdict = judge.grade(
                    JUDGE_012_QA_PROMPT,
                    {
                        "question": g["question"],
                        "gold_answer": g["gold_answer"],
                        "key_facts_for_2_points": g["key_facts_for_2_points"],
                        "partial_criteria_for_1_point": g["partial_criteria_for_1_point"],
                        "evidence_spans": g.get("evidence_spans", []),
                        "student_answer": ans,
                    },
                )
                g_row = {
                    "qa_id": qid,
                    "category": g["category"],
                    "prominence": g.get("prominence"),
                    "tom_order": g.get("tom_order"),
                    "score": verdict["score"],
                    "verdict": verdict,
                }
                _append_jsonl(grades_path, g_row)
                graded.append(g_row)
                if idx % 16 == 0 or idx == len(qa_gold):
                    print(f"[{story_id}] {tag} judge progress: {idx}/{len(qa_gold)}", flush=True)

            agg = aggregate_track_a_qa(graded)
            agg["mode"] = mode
            agg["student_model"] = llm.model_name
            agg["judge_model"] = llm.model_name
            agg["items"] = graded
            scores_path.write_text(json.dumps(agg, indent=2, ensure_ascii=False), encoding="utf-8")
            print(
                f"[{story_id}] {tag} DONE -> QA Score = {agg['qa_score_pct']}% "
                f"({agg['total_points']}/{agg['max_points']})",
                flush=True,
            )
            story_summary["results"][tag] = {k: v for k, v in agg.items() if k != "items"}

    # --- TRACK B: Blind MMB-48 Detection (NO count hints!) ---
    if "track_b" in tracks:
        for mode in modes:
            tag = f"track_b_{mode}"
            preds_path = story_out / f"{tag}_predictions.json"
            scores_path = story_out / f"{tag}_scores.json"

            if mode == "single_pass" and corrupted_toks > single_pass_token_limit:
                print(
                    f"[{story_id}] {tag}: corrupted story is {corrupted_toks:,} tokens (> single-GPU cap {single_pass_token_limit:,}); "
                    "recording VRAM ceiling cleanly (full evaluation runs in Mode 2).",
                    flush=True,
                )
                skip_doc = {
                    "track": "track_b_blind_mmb48",
                    "mode": mode,
                    "skipped_reason": f"STORY_TOKENS_EXCEED_SINGLE_GPU_24GB_CAP ({corrupted_toks} > {single_pass_token_limit})",
                    "mmb_f1_pct": None,
                }
                scores_path.write_text(json.dumps(skip_doc, indent=2), encoding="utf-8")
                story_summary["results"][tag] = skip_doc
                continue

            if preds_path.exists():
                pred_doc = json.loads(preds_path.read_text(encoding="utf-8"))
                findings = pred_doc.get("findings") or []
            else:
                print(f"[{story_id}] Running {tag} (STRICT BLIND — zero count disclosure)...", flush=True)
                if mode == "single_pass":
                    msgs = [
                        {"role": "system", "content": BLIND_MMB_SINGLE_PASS_PROMPT},
                        {"role": "user", "content": corrupted_text},
                    ]
                    resp = llm.chat(msgs, max_new_tokens=4096, temperature=0.0)
                    parsed = safe_extract_json_object(resp.get("text", "")) or {}
                    findings = parsed.get("findings") if isinstance(parsed.get("findings"), list) else []
                    pred_doc = {
                        "mode": mode,
                        "story_id": story_id,
                        "input_tokens": resp.get("input_tokens", 0),
                        "output_tokens": resp.get("output_tokens", 0),
                        "elapsed_s": resp.get("elapsed_s", 0.0),
                        "error": resp.get("error"),
                        "findings": findings,
                        "raw_text_prefix": (resp.get("text", ""))[:1500],
                    }
                else:
                    sandbox = StorySandbox(units=corrupted_units)

                    def _step_fn(hist: list[dict[str, str]]) -> dict[str, Any]:
                        compact = [hist[0], hist[1]] + hist[-10:] if len(hist) > 14 else hist
                        r = llm.chat(compact, max_new_tokens=1024, temperature=0.0)
                        parsed_act = safe_extract_json_object(r.get("text", ""))
                        if parsed_act and "tool" in parsed_act:
                            return parsed_act
                        return {"tool": "scratchpad_read", "args": {"key": None}}

                    pred_doc = run_agentic_loop(sandbox, _step_fn, max_calls=mmb_max_calls)
                    findings = pred_doc.get("findings") or []
                    # If budget ran out before submit_findings, prompt once for final JSON dump from scratchpad
                    if not pred_doc.get("completed") and sandbox.scratchpad:
                        synth_msgs = [
                            {"role": "system", "content": BLIND_MMB_SINGLE_PASS_PROMPT},
                            {
                                "role": "user",
                                "content": (
                                    "Tool budget finished. Convert your verified audit scratchpad notes below "
                                    "into the required JSON {\"findings\": [...]}:\n\n"
                                    + json.dumps(sandbox.scratchpad, ensure_ascii=False)[:24000]
                                ),
                            },
                        ]
                        r_end = llm.chat(synth_msgs, max_new_tokens=3072, temperature=0.0)
                        p_end = safe_extract_json_object(r_end.get("text", "")) or {}
                        if isinstance(p_end.get("findings"), list):
                            findings = p_end["findings"]
                            pred_doc["findings"] = findings
                            pred_doc["synthesized_from_scratchpad"] = True

                preds_path.write_text(json.dumps(pred_doc, indent=2, ensure_ascii=False), encoding="utf-8")

            print(f"[{story_id}] Grading {tag} ({len(findings)} blind findings) with Inkling-2-Mini 0/1/2 Judge...", flush=True)
            mmb_res = score_track_b_mmb(findings, mmb_manifest.get("items") or [], judge)
            mmb_res["mode"] = mode
            mmb_res["student_model"] = llm.model_name
            mmb_res["judge_model"] = llm.model_name
            scores_path.write_text(json.dumps(mmb_res, indent=2, ensure_ascii=False), encoding="utf-8")
            print(
                f"[{story_id}] {tag} DONE -> MMB-48 F1 = {mmb_res['mmb_f1_pct']}% | "
                f"Recall_q = {mmb_res['recall_q_pct']}% | Precision_q = {mmb_res['precision_q_pct']}% | "
                f"NC-FPR = {mmb_res['negative_control_fpr_pct']}%",
                flush=True,
            )
            story_summary["results"][tag] = {
                k: v for k, v in mmb_res.items() if k not in ("matches", "per_class_score_pct")
            }

    (story_out / "story_summary.json").write_text(
        json.dumps(story_summary, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return story_summary


def _gpu_worker(
    gpu_id: int,
    story_ids: list[str],
    out_dir: str,
    modes: tuple[str, ...],
    tracks: tuple[str, ...],
    qa_limit: int | None,
    mmb_max_calls: int,
    qa_max_calls: int,
    single_pass_token_limit: int,
    mock: bool,
) -> None:
    llm: BaseLocalLLM = MockLocalLLM() if mock else Inkling2MiniLocalLLM(
        gpu_id=gpu_id,
        max_context_tokens=single_pass_token_limit + 4096,
    )
    for sid in story_ids:
        evaluate_story(
            sid,
            llm,
            Path(out_dir),
            modes=modes,
            tracks=tracks,
            qa_limit=qa_limit,
            mmb_max_calls=mmb_max_calls,
            qa_max_calls=qa_max_calls,
            single_pass_token_limit=single_pass_token_limit,
        )


def write_markdown_report(out_dir: Path, story_ids: list[str]) -> None:
    rows: list[dict[str, Any]] = []
    for sid in story_ids:
        p = out_dir / sid / "story_summary.json"
        if p.exists():
            rows.append(json.loads(p.read_text(encoding="utf-8")))

    md = [
        "# StoryTree-MMB48 Local Benchmark Results (`thinkingmachines/Inkling-2-Mini`)",
        "",
        f"- **Student Model:** `thinkingmachines/Inkling-2-Mini` (4-bit NF4, local RTX 3090)",
        f"- **Local Judge (`0/1/2` Rubric):** `thinkingmachines/Inkling-2-Mini` ($0 API cost)",
        f"- **Completed Worlds:** `{len(rows)} / {len(story_ids)}`",
        "",
        "| Story ID | Format | Clean Tokens | Track A (M1 QA %) | Track A (M2 QA %) | Track B (M1 F1 %) | Track B (M2 F1 %) | M2 NC-FPR % |",
        "|---|---|---:|---:|---:|---:|---:|---:|",
    ]
    for r in rows:
        res = r.get("results", {})
        def _fmt(key: str, field: str) -> str:
            d = res.get(key)
            if not d:
                return "-"
            val = d.get(field)
            if val is None:
                return "VRAM cap"
            return f"{val:.2f}%"

        md.append(
            f"| `{r['story_id']}` | {r['format']} | {r['clean_tokens_exact']:,} | "
            f"{_fmt('track_a_single_pass', 'qa_score_pct')} | {_fmt('track_a_agentic_scratchpad', 'qa_score_pct')} | "
            f"{_fmt('track_b_single_pass', 'mmb_f1_pct')} | {_fmt('track_b_agentic_scratchpad', 'mmb_f1_pct')} | "
            f"{_fmt('track_b_agentic_scratchpad', 'negative_control_fpr_pct')} |"
        )

    (out_dir / "SUMMARY.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    (out_dir / "aggregate_results.json").write_text(
        json.dumps({"stories": rows}, indent=2, ensure_ascii=False), encoding="utf-8"
    )


def main() -> None:
    ap = argparse.ArgumentParser(description="Run StoryTree-MMB48 locally with thinkingmachines/Inkling-2-Mini")
    ap.add_argument(
        "--stories",
        nargs="+",
        default=["ashen_covenant", "w63_loss_function", "06_hotel_paradiso_84"],
    )
    ap.add_argument("--gpus", nargs="+", type=int, default=[0, 1])
    ap.add_argument("--modes", nargs="+", choices=["single_pass", "agentic_scratchpad"], default=["single_pass", "agentic_scratchpad"])
    ap.add_argument("--tracks", nargs="+", choices=["track_a", "track_b"], default=["track_a", "track_b"])
    ap.add_argument("--qa-limit", type=int, default=None, help="Optional cap on QA items per story for fast smoke runs")
    ap.add_argument("--mmb-max-calls", type=int, default=32)
    ap.add_argument("--qa-max-calls", type=int, default=8)
    ap.add_argument("--single-pass-token-limit", type=int, default=110000)
    ap.add_argument("--out-dir", type=Path, default=REPO_ROOT / "runs" / "inkling2_mini_flagship")
    ap.add_argument("--mock", action="store_true", help="Run zero-GPU deterministic mock smoke test")
    args = ap.parse_args()

    args.out_dir.mkdir(parents=True, exist_ok=True)
    modes = tuple(args.modes)
    tracks = tuple(args.tracks)

    if args.mock or len(args.gpus) == 1 or len(args.stories) == 1:
        _gpu_worker(
            args.gpus[0],
            args.stories,
            str(args.out_dir),
            modes,
            tracks,
            args.qa_limit,
            args.mmb_max_calls,
            args.qa_max_calls,
            args.single_pass_token_limit,
            args.mock,
        )
    else:
        ctx = mp.get_context("spawn")
        shards: list[list[str]] = [[] for _ in args.gpus]
        for idx, sid in enumerate(args.stories):
            shards[idx % len(args.gpus)].append(sid)
        procs = []
        for gpu_id, shard in zip(args.gpus, shards):
            if not shard:
                continue
            p = ctx.Process(
                target=_gpu_worker,
                args=(
                    gpu_id,
                    shard,
                    str(args.out_dir),
                    modes,
                    tracks,
                    args.qa_limit,
                    args.mmb_max_calls,
                    args.qa_max_calls,
                    args.single_pass_token_limit,
                    False,
                ),
            )
            p.start()
            procs.append(p)
        for p in procs:
            p.join()
            if p.exitcode != 0:
                raise SystemExit(f"Worker exited with code {p.exitcode}")

    write_markdown_report(args.out_dir, args.stories)
    print(f"\nALL DONE! Summary written to: {args.out_dir / 'SUMMARY.md'}", flush=True)


if __name__ == "__main__":
    main()
