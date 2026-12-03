"""Unit tests for the 4-Tier 800k-Token Long-Form RPG Pipeline."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from benchmark_suite.story_loader import load_story
from rpg_800k_pipeline.tier4_rpg_engine import (
    build_gm_context,
    export_clean_screenplay,
    ingest_session,
    init_rpg_workspace,
    seal_season,
    strip_reasoning_and_simulation,
    validate_rpg_session,
)


def _make_clean_beat(beat_id: int, words_per_beat: int = 1600) -> dict:
    # Build varied, clean, non-duplicate Fountain prose cleanly exceeding 1450 words
    blocks = [f"INT. HARBOR CUSTOMS OFFICE - NIGHT\n\nRain rattles the painted shutters above quay {beat_id}."]
    for i in range(words_per_beat // 20):
        blocks.append(
            f"HARBORMASTER BRENNER\nCheck manifest folio {beat_id}-{i:03d} against the Trieste dock ledger "
            f"before the morning ferry docks at berth {(i % 7) + 1} with cedar crates."
        )
    blocks.append("Brenner closes the iron ledger clasp and walks toward the damp stone quay.\n\nCUT TO:")
    return {
        "beat_id": beat_id,
        "in_world_timestamp": f"1979-10-{10 + (beat_id % 15):02d}T21:{beat_id % 60:02d}:00+01:00",
        "scene_title": f"Customs Audit Beat {beat_id}",
        "location_id": "trieste_customs_quay",
        "player_input": (
            f"I slide the wet Trieste customs manifest across the oak counter toward Inspector Conti "
            f"and ask why stamp number {beat_id} is missing from crate four."
        ),
        "raw_thinking": (
            "GM SIMULATION PRIVATE: Check Inspector Conti suspicion level and Trieste dock delay rules. "
            "Conti does not yet know Brenner photographed the Rijeka shipping bill yesterday evening. "
            "Apply M2 fog of war strictly and let Conti deflect with bureaucratic routine."
        ),
        "npc_mind_states": {
            "inspector_conti": {
                "beliefs": ["Brenner is a routine Lloyds surveyor"],
                "false_beliefs": ["No one saw the Rijeka bill of lading"],
                "hidden_intention": "Delay customs release until 04:00",
                "trust_in_pc": 0.35,
                "suspicion": 0.42,
            }
        },
        "simulation_delta": {"clock_advance_minutes": 18, "custody": {"manifest_copy": "martin_brenner"}},
        "clean_script": "\n\n".join(blocks),
    }


def test_strip_reasoning_and_simulation_removes_all_private_tokens() -> None:
    beat = _make_clean_beat(1, words_per_beat=1300)
    stripped = strip_reasoning_and_simulation(beat)
    assert "[PLAYER ACTION]" in stripped
    assert "INT. HARBOR CUSTOMS OFFICE - NIGHT" in stripped
    assert "GM SIMULATION PRIVATE" not in stripped
    assert "suspicion" not in stripped
    assert "false_beliefs" not in stripped
    assert "clock_advance_minutes" not in stripped


def test_validator_blocks_sim_leaks_promptonyms_and_dashes() -> None:
    beats = [_make_clean_beat(i, words_per_beat=1500) for i in range(1, 6)]
    ok_res = validate_rpg_session(beats, season=1, session=1)
    assert ok_res["ok"], ok_res["errors"]
    assert ok_res["metrics"]["visible_words"] >= 7200
    assert ok_res["metrics"]["stripped_simulation_words"] > 100

    # Inject a private thought leak + promptonym + em-dash into beat 3
    bad_beats = [_make_clean_beat(i, words_per_beat=1500) for i in range(1, 6)]
    bad_beats[2]["clean_script"] += "\n\nVance\nWait — inside his head he is internally calculating the odds."
    bad_res = validate_rpg_session(bad_beats, season=1, session=1)
    assert not bad_res["ok"]
    joined_err = " ".join(bad_res["errors"])
    assert "DASH" in joined_err
    assert "SIM_OR_META_LEAK" in joined_err
    assert "PROMPTONYM" in joined_err


def test_ingest_seal_export_and_story_loader_integration(tmp_path: Path) -> None:
    fake_repo = tmp_path
    rpg_root = fake_repo / "rpg_rollouts_800k"
    rid = "r6_01_glass_harbor_1979"
    rdir = init_rpg_workspace(rid, root=rpg_root)
    (rdir / "tier0_campaign_bible.json").write_text(
        json.dumps({"rpg_id": rid, "hard_world_rules": ["R01"], "seasons": []}), encoding="utf-8"
    )
    (rdir / "tier1_world_simulation_ledger.json").write_text(
        json.dumps({"npc_mind_states": {}}), encoding="utf-8"
    )

    # Ingest 10 sessions (50 beats = full Season 1) with compact min_words for test speed
    for sess in range(1, 11):
        start_bid = (sess - 1) * 5 + 1
        beats = [_make_clean_beat(start_bid + k, words_per_beat=1300) for k in range(5)]
        res = ingest_session(
            rid,
            1,
            sess,
            beats,
            {"title": f"Session {sess}", "summary": "Clean dock audit."},
            {"npc_mind_states": {"inspector_conti": {"suspicion": 0.4 + 0.02 * sess}}},
            root=rpg_root,
            min_words=6000,
        )
        assert res["validation"]["ok"]

    ctx = build_gm_context(rid, 2, 1, root=rpg_root)
    assert ctx["target_beat_range"] == [51, 55]
    assert "INT. HARBOR CUSTOMS OFFICE" in ctx["tier3_previous_session"]["screenplay"]

    sealed = seal_season(rid, 1, "Season 1 master recap in pure ASCII.", root=rpg_root)
    assert sealed["beats"] == 50
    assert sealed["visible_words"] >= 60000

    exported = export_clean_screenplay(rid, root=rpg_root)
    assert exported["beats"] == 50
    assert Path(exported["path"]).is_file()
    txt = Path(exported["path"]).read_text(encoding="utf-8")
    assert "GM SIMULATION PRIVATE" not in txt

    # Verify benchmark_suite.story_loader loads it cleanly as format="rpg", cohort="rpg_800k"
    loaded = load_story(rid, repo_root=fake_repo)
    assert loaded.story_format == "rpg"
    assert loaded.cohort == "rpg_800k"
    assert len(loaded.units) == 50
    assert "GM SIMULATION PRIVATE" not in loaded.full_text
