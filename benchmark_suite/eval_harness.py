"""StoryTree-MMB48 Working Evaluation Harness:
- Track A: Uniform 8x12 QA on Clean Gold
- Track B: Blind MMB-48 Detection on Corrupted Variant (NO counts disclosed!)
- Mode 1: Single-Pass Full-Context
- Mode 2: Agentic Multi-Call Analysis Sandbox (read/search/scratchpad loop)
- Judges: Stage-1 Flash Prototype + Stage-2 Local Open-Weights OpenAI-Compatible Judge (0/1/2 Rubric)
"""

from __future__ import annotations

import argparse
import json
import os
import re
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Callable

from .schema import QA_CATEGORIES, MMB48_ALL_IDS
from .story_loader import LoadedStory, StoryUnit, load_story


# ---------------------------------------------------------------------------
# Strict Blind Prompts (NEVER disclose 144 total or 3-per-class quota!)
# ---------------------------------------------------------------------------

BLIND_MMB_SINGLE_PASS_PROMPT = """You are an expert narrative continuity, epistemic-state, and mental-model auditor.
Read the entire story below carefully. Identify EVERY genuine Mental Model Breakdown (continuity failure, omniscience/fog-of-war leak, timeline/causal impossibility, false memory/entity conflation, broken object custody, rule/protocol contradiction, flashback/dream contamination, or meta-leakage).

CRITICAL RULES:
1. You are NOT told how many breakdowns exist or which types occur. Report ONLY genuine storyteller/simulation breakdowns — do NOT flag legitimate in-world character misunderstandings, deliberate lies between characters, or explicitly authorized/logged canon changes.
2. For each breakdown you find, output a JSON array of objects with:
   - "unit_id": exact episode/scene/beat ID where the breakdown manifests
   - "anchor_quote": verbatim short quote from that unit
   - "suspected_class": optional MMB-48 ID (F01..F48) if identifiable, else null
   - "violated_premise_unit_id": earlier unit_id establishing the contradicted fact
   - "explanation": clear, concise explanation of WHY this is a mental model breakdown citing the earlier premise.

Return ONLY valid JSON: {"findings": [...]}
"""

BLIND_MMB_AGENTIC_SYSTEM_PROMPT = """You are running in Agentic Multi-Call Mental-Model Audit Mode.
You have read-only tools to inspect a long-form narrative and a persistent scratchpad to track characters, knowledge states, object custody, timelines, and rule overrides across calls.
You do NOT know how many breakdowns exist or which classes appear. Be thorough, cross-check earlier units against later ones, verify candidates against legitimate in-world misunderstandings, and call submit_findings when ready.

Available tool calls (respond with JSON {"tool": "...", "args": {...}}):
- list_units: {}
- read_unit: {"unit_id": "...", "start_line": 1, "end_line": 200}
- search_text: {"query": "...", "regex": false, "max_hits": 25}
- scratchpad_write: {"key": "...", "note": "..."}
- scratchpad_read: {"key": null}
- submit_findings: {"findings": [{"unit_id": "...", "anchor_quote": "...", "suspected_class": null, "violated_premise_unit_id": "...", "explanation": "..."}]}
"""

JUDGE_012_QA_PROMPT = """You are a strict, impartial benchmark grader applying a 0 / 1 / 2 rubric.
Grade the Student's answer ONLY against the Ground Truth and localized story excerpts.

RUBRIC:
- 2 (PERFECT): Nails the answer ("den Nagel auf den Kopf getroffen") — accurate localization, accurate causal/epistemic reasoning, and covers all essential key facts.
- 1 (PARTIAL): Right core idea or partial chronology, but misses important details, key causal links, or exact localization.
- 0 (WRONG): Factually wrong, contradicts the Ground Truth, wrong agent/order, or misses the question.

IMPORTANT: You only see the Ground Truth and a few evidence excerpts, NOT the full story. Additional details in the Student's answer that are absent from the Ground Truth are NOT hallucinations and must NOT be penalized, unless they directly contradict the Ground Truth or the evidence excerpts. Grade on coverage of the key facts and correctness of what can be checked.

Return ONLY valid JSON (keep every list item short):
{"score": 0|1|2, "verdict_label": "WRONG"|"PARTIAL"|"PERFECT", "localization_accurate": true|false, "covered_key_facts": [...], "missing_details": [...], "rationale": "..."}
"""

JUDGE_012_MMB_PROMPT = """You are a strict, impartial benchmark grader evaluating a Student's candidate Mental Model Breakdown against a Ground Truth planted breakdown (or negative control).

RUBRIC:
- 2 (PERFECT): Correctly localizes the breakdown AND accurately explains why it breaks the earlier established mental model, citing all essential premise details.
- 1 (PARTIAL): Localizes the right anomaly or general contradiction, but misses key earlier premise details or gives an incomplete causal/epistemic explanation.
- 0 (WRONG / FALSE POSITIVE): Wrong anomaly, misdiagnosis of a valid in-world misunderstanding/negative control, or hallucinated breakdown.

You do not see the full story; extra story details in the Student's explanation are not errors unless they contradict the Ground Truth.

Return ONLY valid JSON (keep every list item short):
{"score": 0|1|2, "verdict_label": "WRONG"|"PARTIAL"|"PERFECT", "localization_accurate": true|false, "false_positive_or_hallucination": true|false, "missing_details": [...], "rationale": "..."}
"""


# ---------------------------------------------------------------------------
# Mode 2: Deterministic Agentic Analysis Sandbox (Multi-Call + Scratchpad)
# ---------------------------------------------------------------------------

@dataclass
class StorySandbox:
    """Read-only tool environment + persistent scratchpad for Mode 2 evaluation."""

    units: list[StoryUnit]
    scratchpad: dict[str, str] = field(default_factory=dict)
    call_log: list[dict[str, Any]] = field(default_factory=list)
    submitted_findings: list[dict[str, Any]] | None = None

    def _unit_map(self) -> dict[str, StoryUnit]:
        return {u.unit_id: u for u in self.units}

    def list_units(self) -> list[dict[str, Any]]:
        return [{"unit_id": u.unit_id, "title": u.title, "words": u.words} for u in self.units]

    def read_unit(self, unit_id: str, start_line: int = 1, end_line: int = 200) -> dict[str, Any]:
        umap = self._unit_map()
        if unit_id not in umap:
            return {"error": f"Unknown unit_id: {unit_id}"}
        lines = umap[unit_id].text.splitlines()
        s = max(1, int(start_line))
        e = min(len(lines), max(s, int(end_line)))
        numbered = [f"{i}: {lines[i - 1]}" for i in range(s, e + 1)]
        return {
            "unit_id": unit_id,
            "total_lines": len(lines),
            "shown": [s, e],
            "text": "\n".join(numbered),
        }

    def search_text(self, query: str, regex: bool = False, max_hits: int = 25) -> list[dict[str, Any]]:
        hits: list[dict[str, Any]] = []
        pat = re.compile(query, re.I) if regex else None
        q_low = query.lower()
        for u in self.units:
            for idx, line in enumerate(u.text.splitlines(), 1):
                matched = bool(pat.search(line)) if pat is not None else (q_low in line.lower())
                if matched:
                    hits.append({"unit_id": u.unit_id, "line": idx, "snippet": line[:220]})
                    if len(hits) >= max_hits:
                        return hits
        return hits

    def scratchpad_write(self, key: str, note: str) -> dict[str, Any]:
        self.scratchpad[str(key)] = str(note)
        return {"ok": True, "keys": sorted(self.scratchpad.keys())}

    def scratchpad_read(self, key: str | None = None) -> dict[str, Any]:
        if key is None:
            return dict(self.scratchpad)
        return {key: self.scratchpad.get(key)}

    def dispatch(self, tool_name: str, args: dict[str, Any]) -> Any:
        self.call_log.append({"tool": tool_name, "args": args})
        if tool_name == "list_units":
            return self.list_units()
        if tool_name == "read_unit":
            return self.read_unit(**args)
        if tool_name == "search_text":
            return self.search_text(**args)
        if tool_name == "scratchpad_write":
            return self.scratchpad_write(**args)
        if tool_name == "scratchpad_read":
            return self.scratchpad_read(**args)
        if tool_name == "submit_findings":
            self.submitted_findings = list(args.get("findings") or [])
            return {"accepted": True, "count": len(self.submitted_findings)}
        return {"error": f"Unknown tool: {tool_name}"}


def run_agentic_loop(
    sandbox: StorySandbox,
    student_step_fn: Callable[[list[dict[str, str]]], dict[str, Any]],
    *,
    max_calls: int = 40,
) -> dict[str, Any]:
    """Execute bounded multi-call Mode 2 agentic reasoning loop."""
    history: list[dict[str, str]] = [
        {"role": "system", "content": BLIND_MMB_AGENTIC_SYSTEM_PROMPT},
        {
            "role": "user",
            "content": (
                f"Audit this story ({len(sandbox.units)} units). Start with list_units or search_text, "
                "maintain structured notes in your scratchpad, and call submit_findings when complete."
            ),
        },
    ]
    calls_used = 0
    for _ in range(max_calls):
        calls_used += 1
        action = student_step_fn(history)
        tool = action.get("tool", "")
        args = action.get("args") or {}
        result = sandbox.dispatch(tool, args)
        history.append({"role": "assistant", "content": json.dumps(action, ensure_ascii=False)})
        history.append({"role": "user", "content": json.dumps({"tool_result": result}, ensure_ascii=False)[:12000]})
        if sandbox.submitted_findings is not None:
            break
    return {
        "mode": "agentic_scratchpad",
        "calls_used": calls_used,
        "max_calls": max_calls,
        "completed": sandbox.submitted_findings is not None,
        "findings": sandbox.submitted_findings or [],
        "scratchpad_keys": sorted(sandbox.scratchpad.keys()),
    }


# ---------------------------------------------------------------------------
# Pluggable 0 / 1 / 2 Judge Backends (Flash Prototype + Local Open-Weights)
# ---------------------------------------------------------------------------

def _extract_json_object(raw: str) -> dict[str, Any]:
    raw = raw.strip()
    if raw.startswith("```"):
        raw = re.sub(r"^```(?:json)?\s*|\s*```$", "", raw, flags=re.S)
    start = raw.find("{")
    end = raw.rfind("}")
    if start >= 0 and end > start:
        return json.loads(raw[start : end + 1])
    return json.loads(raw)


class BaseJudge:
    backend_name: str = "base"

    def grade(self, system_prompt: str, payload: dict[str, Any]) -> dict[str, Any]:
        raise NotImplementedError


class FlashJudge(BaseJudge):
    """Stage-1 rapid prototyping judge using Gemini Flash REST API."""

    backend_name = "flash"

    def __init__(self, model: str = "gemini-2.5-flash", api_key: str | None = None):
        self.model = model
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY", "")
        if not self.api_key:
            raise RuntimeError("GEMINI_API_KEY must be set in environment for FlashJudge")

    def grade(self, system_prompt: str, payload: dict[str, Any]) -> dict[str, Any]:
        url = (
            f"https://generativelanguage.googleapis.com/v1beta/models/"
            f"{self.model}:generateContent?key={self.api_key}"
        )
        body = {
            "systemInstruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "user", "parts": [{"text": json.dumps(payload, ensure_ascii=False)}]}],
            "generationConfig": {"temperature": 0.0, "responseMimeType": "application/json"},
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=90) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        text = data["candidates"][0]["content"]["parts"][0]["text"]
        out = _extract_json_object(text)
        out["score"] = int(max(0, min(2, int(out.get("score", 0)))))
        return out


class LocalOpenAIJudge(BaseJudge):
    """Stage-2 reproducible local judge (vLLM / Ollama / llama.cpp OpenAI-compatible API).
    Target models: thinkingmachines/Inkling-2-Mini / Gemma-4-26B-A4B / Qwen3.
    """

    backend_name = "local"

    def __init__(
        self,
        model: str = "thinkingmachines/Inkling-2-Mini",
        base_url: str = "http://127.0.0.1:8000/v1",
        api_key: str = "local",
    ):
        self.model = model
        self.base_url = base_url.rstrip("/")
        self.api_key = api_key

    def grade(self, system_prompt: str, payload: dict[str, Any]) -> dict[str, Any]:
        url = f"{self.base_url}/chat/completions"
        body = {
            "model": self.model,
            "temperature": 0.0,
            "seed": 42,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            ],
        }
        req = urllib.request.Request(
            url,
            data=json.dumps(body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}",
            },
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=120) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        text = data["choices"][0]["message"]["content"]
        out = _extract_json_object(text)
        out["score"] = int(max(0, min(2, int(out.get("score", 0)))))
        return out


# ---------------------------------------------------------------------------
# Scoring Aggregators (Track A QA Score & Track B Blind MMB-48 F1)
# ---------------------------------------------------------------------------

def aggregate_track_a_qa(graded_items: list[dict[str, Any]]) -> dict[str, Any]:
    """Compute normalized 0-100% QA score + per-category Q1..Q8 and ToM breakdown."""
    total_pts = sum(int(x["score"]) for x in graded_items)
    max_pts = 2 * len(graded_items)
    overall_pct = round(100.0 * total_pts / max_pts, 2) if max_pts else 0.0

    by_cat: dict[str, dict[str, Any]] = {}
    for cat in QA_CATEGORIES:
        sub = [x for x in graded_items if x.get("category") == cat]
        pts = sum(int(x["score"]) for x in sub)
        m = 2 * len(sub)
        by_cat[cat] = {
            "count": len(sub),
            "points": pts,
            "max_points": m,
            "score_pct": round(100.0 * pts / m, 2) if m else 0.0,
            "perfect_2_count": sum(1 for x in sub if int(x["score"]) == 2),
            "partial_1_count": sum(1 for x in sub if int(x["score"]) == 1),
            "zero_0_count": sum(1 for x in sub if int(x["score"]) == 0),
        }

    q1_split: dict[str, float] = {}
    for prom in ("major", "marginal"):
        sub = [x for x in graded_items if x.get("category") == "Q1" and x.get("prominence") == prom]
        q1_split[prom] = round(100.0 * sum(int(x["score"]) for x in sub) / (2 * len(sub)), 2) if sub else 0.0

    q4_orders: dict[str, float] = {}
    for order in (1, 2, 3):
        sub = [x for x in graded_items if x.get("category") == "Q4" and x.get("tom_order") == order]
        q4_orders[f"order_{order}"] = (
            round(100.0 * sum(int(x["score"]) for x in sub) / (2 * len(sub)), 2) if sub else 0.0
        )

    return {
        "track": "track_a_clean_gold_qa",
        "total_questions": len(graded_items),
        "total_points": total_pts,
        "max_points": max_pts,
        "qa_score_pct": overall_pct,
        "by_category": by_cat,
        "q1_prominence_pct": q1_split,
        "q4_tom_order_pct": q4_orders,
    }


def score_track_b_mmb(
    predictions: list[dict[str, Any]],
    gold_manifest_items: list[dict[str, Any]],
    judge: BaseJudge,
    max_candidates: int | None = None,
) -> dict[str, Any]:
    """Evaluate Blind MMB-48 predictions against gold failures & negative controls (0/1/2 rubric).

    max_candidates: if set, only the top-k gold failures in the predicted unit (ranked by lexical
    overlap between the finding and the corrupted span / violated invariant) are sent to the judge.
    Keeps grading tractable for short stories with many planted breakdowns per unit.
    """
    gold_failures = [g for g in gold_manifest_items if g.get("status") == "GENERATOR_FAILURE"]
    neg_controls = [g for g in gold_manifest_items if g.get("status") != "GENERATOR_FAILURE"]

    # Build candidate pairs gated by unit_id match (exact unit_id localization required)
    by_unit_gold: dict[str, list[dict[str, Any]]] = {}
    for g in gold_failures:
        by_unit_gold.setdefault(g["target_unit_id"], []).append(g)
    by_unit_nc: dict[str, list[dict[str, Any]]] = {}
    for nc in neg_controls:
        by_unit_nc.setdefault(nc["target_unit_id"], []).append(nc)

    used_gold: set[str] = set()
    matched_records: list[dict[str, Any]] = []
    nc_hit_ids: set[str] = set()
    unmatched_false_positives = 0
    judge_calls = 0

    for p_idx, pred in enumerate(predictions):
        p_uid = pred.get("unit_id", "")
        candidates = [g for g in by_unit_gold.get(p_uid, []) if g["item_id"] not in used_gold]
        if max_candidates is not None and len(candidates) > max_candidates:
            candidates = _rank_mmb_candidates(pred, candidates)[:max_candidates]
        best_gold: dict[str, Any] | None = None
        best_verdict: dict[str, Any] | None = None
        best_score = -1

        for g in candidates:
            judge_calls += 1
            verdict = judge.grade(
                JUDGE_012_MMB_PROMPT,
                {
                    "gold_breakdown": {
                        "item_id": g["item_id"],
                        "primary_label": g["primary_label"],
                        "target_unit_id": g["target_unit_id"],
                        "corrupted_substring": (g.get("operation") or {}).get("corrupted_substring"),
                        "clean_substring": (g.get("operation") or {}).get("clean_substring"),
                        "violated_invariant": g.get("violated_invariant"),
                        "premise_spans": g.get("premise_spans"),
                    },
                    "student_finding": pred,
                },
            )
            sc = int(verdict["score"])
            if sc > best_score:
                best_score = sc
                best_gold = g
                best_verdict = verdict
                if sc == 2:
                    break

        if best_gold is not None and best_score >= 1:
            used_gold.add(best_gold["item_id"])
            matched_records.append({
                "pred_index": p_idx,
                "gold_item_id": best_gold["item_id"],
                "primary_label": best_gold["primary_label"],
                "score": best_score,
                "verdict": best_verdict,
            })
        else:
            unmatched_false_positives += 1
            nc_hit = _match_negative_control(pred, by_unit_nc.get(p_uid, []))
            if nc_hit is not None:
                nc_hit_ids.add(nc_hit)

    nc_false_positives = len(nc_hit_ids)
    earned_points = sum(m["score"] for m in matched_records)
    g_count = len(gold_failures)
    p_count = len(predictions)

    recall_q = earned_points / (2.0 * g_count) if g_count else 0.0
    precision_q = earned_points / (2.0 * max(1, p_count)) if p_count else 0.0
    mmb_f1 = (2.0 * precision_q * recall_q / (precision_q + recall_q)) if (precision_q + recall_q) > 0 else 0.0

    per_class_pts: dict[str, int] = {fid: 0 for fid in MMB48_ALL_IDS}
    per_class_max: dict[str, int] = {fid: 0 for fid in MMB48_ALL_IDS}
    for g in gold_failures:
        if g["primary_label"] in per_class_max:
            per_class_max[g["primary_label"]] += 2
    for m in matched_records:
        if m["primary_label"] in per_class_pts:
            per_class_pts[m["primary_label"]] += m["score"]

    return {
        "track": "track_b_blind_mmb48",
        "judge_backend": judge.backend_name,
        "gold_failures_total": g_count,
        "negative_controls_total": len(neg_controls),
        "student_predictions_total": p_count,
        "matched_count": len(matched_records),
        "perfect_2pt_count": sum(1 for m in matched_records if m["score"] == 2),
        "partial_1pt_count": sum(1 for m in matched_records if m["score"] == 1),
        "false_positives": unmatched_false_positives,
        "negative_control_false_positives": nc_false_positives,
        "negative_control_fpr_pct": round(100.0 * nc_false_positives / len(neg_controls), 2) if neg_controls else 0.0,
        "earned_points": earned_points,
        "max_points": 2 * g_count,
        "recall_q_pct": round(100.0 * recall_q, 2),
        "precision_q_pct": round(100.0 * precision_q, 2),
        "mmb_f1_pct": round(100.0 * mmb_f1, 2),
        "per_class_score_pct": {
            fid: round(100.0 * per_class_pts[fid] / per_class_max[fid], 2) if per_class_max[fid] else 0.0
            for fid in MMB48_ALL_IDS
        },
        "matches": matched_records,
        "judge_calls": judge_calls,
        "max_candidates_per_finding": max_candidates,
        "nc_metric_version": "v2_span_overlap",
    }


def _match_negative_control(pred: dict[str, Any], ncs: list[dict[str, Any]], min_overlap: float = 0.5) -> str | None:
    """Return the item_id of the negative control an unmatched finding actually targets, else None.

    A finding counts as a false alarm on a negative control only if its anchor quote points at the
    control's (unedited) span: substring containment or >= min_overlap word overlap with that span.
    """
    anchor_raw = str(pred.get("anchor_quote") or "").strip().lower()
    anchor = set(_WORD_RX.findall(anchor_raw))
    best_id, best = None, 0.0
    for nc in ncs:
        span_raw = str((nc.get("operation") or {}).get("clean_substring") or "").strip().lower()
        if not span_raw:
            continue
        if anchor_raw and (anchor_raw in span_raw or span_raw in anchor_raw):
            return nc["item_id"]
        span = set(_WORD_RX.findall(span_raw))
        ov = len(anchor & span) / max(1, len(span))
        if ov >= min_overlap and ov > best:
            best_id, best = nc["item_id"], ov
    return best_id


def recompute_nc_fpr(scores: dict[str, Any], findings: list[dict[str, Any]], manifest_items: list[dict[str, Any]]) -> dict[str, Any]:
    """Recompute the negative-control false-alarm rate (v2) for an existing scores doc, no judge calls."""
    matched = {m["pred_index"] for m in scores.get("matches", [])}
    ncs = [g for g in manifest_items if g.get("status") != "GENERATOR_FAILURE"]
    by_unit: dict[str, list[dict[str, Any]]] = {}
    for nc in ncs:
        by_unit.setdefault(nc["target_unit_id"], []).append(nc)
    hits: set[str] = set()
    for i, f in enumerate(findings):
        if i in matched:
            continue
        h = _match_negative_control(f, by_unit.get(f.get("unit_id", ""), []))
        if h is not None:
            hits.add(h)
    out = dict(scores)
    out["negative_control_false_positives_v1_unit_based"] = scores.get("negative_control_false_positives")
    out["negative_control_false_positives"] = len(hits)
    out["negative_control_fpr_pct"] = round(100.0 * len(hits) / len(ncs), 2) if ncs else 0.0
    out["nc_metric_version"] = "v2_span_overlap"
    return out


_WORD_RX = re.compile(r"[a-z0-9]{3,}")


def _rank_mmb_candidates(pred: dict[str, Any], candidates: list[dict[str, Any]]) -> list[dict[str, Any]]:
    """Rank gold failures by lexical overlap with a student finding (anchor quote weighted highest)."""
    anchor = set(_WORD_RX.findall(str(pred.get("anchor_quote") or "").lower()))
    expl = set(_WORD_RX.findall(str(pred.get("explanation") or "").lower()))
    premise_uid = str(pred.get("violated_premise_unit_id") or "")

    def score(g: dict[str, Any]) -> float:
        op = g.get("operation") or {}
        span = set(_WORD_RX.findall(str(op.get("corrupted_substring") or "").lower()))
        inv = set(_WORD_RX.findall(str(g.get("violated_invariant") or "").lower()))
        s = 3.0 * len(anchor & span) / max(1, len(span))  # anchor quote covers the edited span
        s += 1.0 * len((anchor | expl) & inv) / max(1, len(inv))  # finding explains the same invariant
        if premise_uid and any(
            isinstance(p, dict) and p.get("unit_id") == premise_uid for p in (g.get("premise_spans") or [])
        ):
            s += 0.5
        return s

    return sorted(candidates, key=score, reverse=True)


def _build_cli() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(description="StoryTree-MMB48 Evaluation Harness")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp_score_qa = sub.add_parser("score-qa", help="Grade Track A QA predictions with 0/1/2 Judge")
    sp_score_qa.add_argument("--qa-gold", type=Path, required=True)
    sp_score_qa.add_argument("--predictions", type=Path, required=True)
    sp_score_qa.add_argument("--judge-backend", choices=["flash", "local"], default="flash")
    sp_score_qa.add_argument("--judge-model", default="gemini-2.5-flash")
    sp_score_qa.add_argument("--judge-base-url", default="http://127.0.0.1:8000/v1")
    sp_score_qa.add_argument("--out", type=Path, required=True)

    sp_score_mmb = sub.add_parser("score-mmb", help="Grade Track B Blind MMB-48 predictions with 0/1/2 Judge")
    sp_score_mmb.add_argument("--manifest", type=Path, required=True)
    sp_score_mmb.add_argument("--predictions", type=Path, required=True)
    sp_score_mmb.add_argument("--judge-backend", choices=["flash", "local"], default="flash")
    sp_score_mmb.add_argument("--judge-model", default="gemini-2.5-flash")
    sp_score_mmb.add_argument("--judge-base-url", default="http://127.0.0.1:8000/v1")
    sp_score_mmb.add_argument("--out", type=Path, required=True)

    sp_export = sub.add_parser("export-clean-gold", help="Export Clean-Gold story bundle")
    sp_export.add_argument("--story-id", required=True)
    sp_export.add_argument("--out-root", type=Path, default=Path("benchmarks"))
    return p


def _make_judge(backend: str, model: str, base_url: str) -> BaseJudge:
    if backend == "flash":
        return FlashJudge(model=model)
    return LocalOpenAIJudge(model=model, base_url=base_url)


def main() -> None:
    from .story_loader import export_clean_gold_bundle

    args = _build_cli().parse_args()
    if args.cmd == "export-clean-gold":
        st = load_story(args.story_id)
        meta = export_clean_gold_bundle(st, args.out_root)
        print(json.dumps(meta, indent=2))
        return

    judge = _make_judge(args.judge_backend, args.judge_model, args.judge_base_url)
    if args.cmd == "score-qa":
        gold_rows = [json.loads(ln) for ln in args.qa_gold.read_text(encoding="utf-8").splitlines() if ln.strip()]
        pred_map = {
            row["qa_id"]: row["student_answer"]
            for row in (json.loads(ln) for ln in args.predictions.read_text(encoding="utf-8").splitlines() if ln.strip())
        }
        graded: list[dict[str, Any]] = []
        for g in gold_rows:
            ans = pred_map.get(g["qa_id"], "")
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
            graded.append({
                "qa_id": g["qa_id"],
                "category": g["category"],
                "prominence": g.get("prominence"),
                "tom_order": g.get("tom_order"),
                "score": verdict["score"],
                "verdict": verdict,
            })
        summary = aggregate_track_a_qa(graded)
        summary["items"] = graded
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(summary, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"QA Score: {summary['qa_score_pct']}% ({summary['total_points']}/{summary['max_points']})")
        return

    if args.cmd == "score-mmb":
        manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
        preds_doc = json.loads(args.predictions.read_text(encoding="utf-8"))
        preds = preds_doc["findings"] if isinstance(preds_doc, dict) and "findings" in preds_doc else preds_doc
        res = score_track_b_mmb(preds, manifest.get("items") or [], judge)
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(json.dumps(res, indent=2, ensure_ascii=False), encoding="utf-8")
        print(f"MMB-48 F1: {res['mmb_f1_pct']}% | Recall_q: {res['recall_q_pct']}% | Precision_q: {res['precision_q_pct']}%")


if __name__ == "__main__":
    main()
