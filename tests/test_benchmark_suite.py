"""Tests for StoryTree-MMB48 Benchmark Suite (loader, 8x12 QA, 3x48 MMB fork, Mode 2 sandbox, 0/1/2 scoring)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from benchmark_suite.eval_harness import (
    BaseJudge,
    StorySandbox,
    aggregate_track_a_qa,
    run_agentic_loop,
    score_track_b_mmb,
)
from benchmark_suite.schema import (
    MMB48_ALL_IDS,
    QA_CATEGORIES,
    QA_CORE_TOTAL,
    TARGET_TOTAL_MMB_FAILURES,
    build_3x48_mmb_fork,
    validate_mmb_manifest,
    validate_qa_catalog,
)
from benchmark_suite.story_loader import LoadedStory, StoryUnit, discover_completed_stories, load_story


class DeterministicTestJudge(BaseJudge):
    backend_name = "mock_test"

    def grade(self, system_prompt: str, payload: dict[str, Any]) -> dict[str, Any]:
        finding = payload.get("student_finding") or {}
        expl = str(finding.get("explanation", ""))
        if "PERFECT" in expl:
            return {"score": 2, "verdict_label": "PERFECT", "localization_accurate": True}
        if "PARTIAL" in expl:
            return {"score": 1, "verdict_label": "PARTIAL", "localization_accurate": True}
        return {"score": 0, "verdict_label": "WRONG", "localization_accurate": False}


def _make_synthetic_story() -> LoadedStory:
    units: list[StoryUnit] = []
    # Build 48 units, each with 3 clean premise sentences and 3 clean target sentences
    for i, fid in enumerate(MMB48_ALL_IDS):
        lines = [f"UNIT {i+1:02d} ESTABLISHING PREMISE {fid}."]
        for k in range(1, 4):
            lines.append(f"Premise fact {fid}_{k}: the brass key stayed locked in vault {i}_{k}.")
            lines.append(f"Clean realization {fid}_{k}: Marta confirmed vault {i}_{k} remained sealed.")
        text = "\n".join(lines)
        units.append(StoryUnit(unit_id=f"ep-{i+1:02d}", title=f"Episode {i+1}", text=text, words=len(text.split())))
    full = "\n\n".join(u.text for u in units)
    return LoadedStory(
        story_id="synthetic_test_story",
        story_format="series",
        cohort="test",
        source_dir=Path("."),
        units=units,
        full_text=full,
        sha256="abc123",
        words=len(full.split()),
        estimated_tokens=int(len(full.split()) * 1.33),
    )


def test_discover_all_37_completed_stories() -> None:
    found = discover_completed_stories()
    series_ids = [x["story_id"] for x in found if x["story_format"] == "series"]
    rpg_ids = [x["story_id"] for x in found if x["story_format"] == "rpg"]
    assert len(series_ids) == 26, f"Expected 26 series, got {len(series_ids)}"
    assert len(rpg_ids) >= 11, f"Expected >=11 completed RPGs, got {len(rpg_ids)}"
    # Verify both episode-based series, scene-based pilot, and 320-beat RPG load cleanly
    s_wave2 = load_story("w63_loss_function")
    assert len(s_wave2.units) == 10 and s_wave2.words > 30000
    s_pilot = load_story("red_milestone")
    assert len(s_pilot.units) >= 20 and s_pilot.words > 10000
    r_world = load_story("09_loss_function")
    assert len(r_world.units) == 320 and r_world.words > 100000


def test_uniform_8x12_qa_validation() -> None:
    st = _make_synthetic_story()
    items: list[dict[str, Any]] = []
    for cat in QA_CATEGORIES:
        for i in range(12):
            row: dict[str, Any] = {
                "qa_id": f"syn_{cat}_{i+1:02d}",
                "story_id": st.story_id,
                "clean_gold_sha256": st.sha256,
                "split": "core_96",
                "category": cat,
                "question": f"Test question {cat} #{i+1}",
                "gold_answer": f"Grounded gold answer for {cat} #{i+1}",
                "key_facts_for_2_points": ["Fact A", "Fact B"],
                "partial_criteria_for_1_point": "Mentions Fact A without Fact B",
                "evidence_spans": [{"unit_id": "ep-01", "quote": "Premise fact F01_1"}],
            }
            if cat == "Q1":
                row["prominence"] = "major" if i < 6 else "marginal"
            if cat == "Q4":
                row["tom_order"] = (i % 3) + 1
            items.append(row)

    rep = validate_qa_catalog(items, st, strict_core_quotas=True)
    assert rep["ok"], rep["errors"]
    assert rep["core_96_count"] == QA_CORE_TOTAL == 96
    assert rep["q1_prominence"] == {"major": 6, "marginal": 6}
    assert rep["q4_tom_orders"] == {1: 4, 2: 4, 3: 4}


def test_3x48_mmb_fork_immutability_and_collision_detection(tmp_path: Path) -> None:
    st = _make_synthetic_story()
    manifest_items: list[dict[str, Any]] = []
    for i, fid in enumerate(MMB48_ALL_IDS):
        uid = f"ep-{i+1:02d}"
        for k in range(1, 4):
            manifest_items.append({
                "item_id": f"mmb_{fid}_{k}",
                "status": "GENERATOR_FAILURE",
                "primary_label": fid,
                "target_unit_id": uid,
                "premise_spans": [{"unit_id": uid, "quote": f"Premise fact {fid}_{k}: the brass key stayed locked in vault {i}_{k}."}],
                "violated_invariant": f"Vault {i}_{k} remained sealed.",
                "operation": {
                    "kind": "replace_exact_substring",
                    "clean_substring": f"Clean realization {fid}_{k}: Marta confirmed vault {i}_{k} remained sealed.",
                    "corrupted_substring": f"Corrupted slip {fid}_{k}: Marta used the key from vault {i}_{k} casually.",
                },
            })
    manifest_items.append({
        "item_id": "nc_01",
        "status": "VALID_WORLD_MISUNDERSTANDING",
        "primary_label": "F13",
        "target_unit_id": "ep-01",
        "premise_spans": [{"unit_id": "ep-01", "quote": "Premise fact F01_1"}],
        "operation": {"kind": "negative_control_no_edit", "clean_substring": "UNIT 01 ESTABLISHING PREMISE F01."},
    })

    manifest = {"story_id": st.story_id, "clean_gold_sha256": st.sha256, "items": manifest_items}
    mpath = tmp_path / "manifest.json"
    mpath.write_text(json.dumps(manifest), encoding="utf-8")

    # Ensure leakage check catches F01 tag in synthetic fixture -> adjust clean fixture text without F01:
    rep = build_3x48_mmb_fork(st, mpath, tmp_path / "benchmarks", require_full_3x48=True)
    assert rep["ok"], rep["errors"]
    assert rep["generator_failure_count"] == TARGET_TOTAL_MMB_FAILURES == 144
    assert rep["classes_at_exact_3"] == 48
    assert rep["premise_collisions"] == 0
    assert (tmp_path / "benchmarks" / st.story_id / "track_b_mmb48" / "public" / "corrupted_story.txt").is_file()

    # Verify premise-collision detector catches an edit overwriting a premise span!
    bad_manifest = json.loads(json.dumps(manifest))
    bad_manifest["items"][0]["operation"]["clean_substring"] = "Premise fact F01_1: the brass key stayed locked in vault 0_1."
    bad_manifest["items"][0]["operation"]["corrupted_substring"] = "Premise fact altered."
    bad_rep = validate_mmb_manifest(bad_manifest, st, require_full_3x48=True)
    assert not bad_rep["ok"]
    assert bad_rep["premise_collisions"] >= 1


def test_mode2_sandbox_and_012_scoring() -> None:
    st = _make_synthetic_story()
    sb = StorySandbox(units=st.units[:4])
    steps = [
        {"tool": "list_units", "args": {}},
        {"tool": "search_text", "args": {"query": "brass key", "max_hits": 5}},
        {"tool": "scratchpad_write", "args": {"key": "vault_audit", "note": "ep-01 vault 0_1 key locked"}},
        {"tool": "submit_findings", "args": {"findings": [
            {"unit_id": "ep-01", "explanation": "PERFECT diagnosis of vault contradiction"},
            {"unit_id": "ep-02", "explanation": "PARTIAL diagnosis missing premise"},
            {"unit_id": "ep-03", "anchor_quote": "Marta kept the ledger closed", "explanation": "Hallucinated false positive on negative control"},
        ]}},
    ]
    idx = {"i": 0}

    def fake_student(_history: list[dict[str, str]]) -> dict[str, Any]:
        act = steps[idx["i"]]
        idx["i"] += 1
        return act

    res = run_agentic_loop(sb, fake_student, max_calls=10)
    assert res["completed"] and res["calls_used"] == 4
    assert "vault_audit" in res["scratchpad_keys"]

    gold = [
        {"item_id": "g1", "status": "GENERATOR_FAILURE", "primary_label": "F38", "target_unit_id": "ep-01"},
        {"item_id": "g2", "status": "GENERATOR_FAILURE", "primary_label": "F13", "target_unit_id": "ep-02"},
        {"item_id": "nc1", "status": "VALID_WORLD_MISUNDERSTANDING", "primary_label": "F14", "target_unit_id": "ep-03",
         "operation": {"kind": "negative_control_no_edit", "clean_substring": "Marta kept the ledger closed all night."}},
    ]
    mmb_score = score_track_b_mmb(res["findings"], gold, DeterministicTestJudge())
    assert mmb_score["earned_points"] == 3  # 2 + 1 + 0
    assert mmb_score["recall_q_pct"] == 75.0  # 3 / 4
    assert mmb_score["precision_q_pct"] == 50.0  # 3 / 6
    assert mmb_score["negative_control_false_positives"] == 1  # finding targets the NC span
    # A false alarm in the same unit that does NOT point at the control span is not an NC false positive
    other = [{"unit_id": "ep-03", "anchor_quote": "the lighthouse bell rang twice", "explanation": "Hallucinated"}]
    assert score_track_b_mmb(other, gold, DeterministicTestJudge())["negative_control_false_positives"] == 0

    qa_agg = aggregate_track_a_qa([
        {"category": "Q1", "prominence": "major", "score": 2},
        {"category": "Q1", "prominence": "marginal", "score": 1},
        {"category": "Q4", "tom_order": 3, "score": 2},
    ])
    assert qa_agg["qa_score_pct"] == 83.33
    assert qa_agg["q1_prominence_pct"] == {"major": 100.0, "marginal": 50.0}
    assert qa_agg["q4_tom_order_pct"]["order_3"] == 100.0
