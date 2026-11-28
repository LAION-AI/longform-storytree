"""Unit & end-to-end synthetic rollout tests for rpg_pipeline."""

from __future__ import annotations

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.player_personas import PERSONA_LIBRARY
from rpg_pipeline.rollout_runner import (
    estimate_token_budget,
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
from rpg_pipeline.validators import validate_beat


def _sample_seed() -> dict:
    return {
        "scenario_id": "vienna_clock_test",
        "title": "The Fourth-Floor Ledger",
        "pc_id": "pc_max",
        "pc_name": "MAX",
        "start_timestamp": "2026-11-12T20:00:00Z",
        "initial_entities": {
            "npc_clara": {"entity_id": "npc_clara", "entity_type": "person_or_agent", "state": {"emotional": "guarded", "trust_in_max": "medium"}, "history": []},
            "obj_receipt": {"entity_id": "obj_receipt", "entity_type": "object", "state": {"spatial_location": "kitchen_counter"}, "history": []},
        },
        "initial_triggers": [
            {
                "trigger_id": "trg_gag_01",
                "name": "Non-Disclosure Silence Clause",
                "targets": ["npc_clara"],
                "condition_description": "Whenever Clara tries to tell any third party about the ledger edit, her voice locks and she pivots to mundane logistics.",
                "scope_exceptions": ["Private 1-on-1 conversations with Max"],
                "hard_invariants": ["Cannot be dissolved without explicit reversal command"],
                "intensity_driver": "Spikes when feeling guilty toward Lukas",
                "cooldown_or_timer_hours": 4.0,
                "status": "active",
                "planted_at_beat": 0,
                "planted_timestamp": "2026-11-12T15:30:00Z",
            }
        ],
        "initial_knowledge": {
            "npc_clara": {
                "knows": ["Max paid the bar tab"],
                "falsely_believes": ["Lukas already left for Linz"],
                "hides": ["The photocopy of the lease"],
                "must_not_know": ["Max edited the housing registry"],
            }
        },
    }


def _sample_beat(beat_id: int, iso: str, script: str) -> dict:
    return {
        "turn_metadata": {
            "beat_id": beat_id,
            "scene_title": f"Kitchen Exchange #{beat_id}",
            "location_id": "loc_kitchen",
            "in_world_timestamp": iso,
            "in_world_day_label": "Thursday, Nov 12, 2026",
        },
        "author_simulation": {
            "time_step_duration": "60 seconds",
            "calendar_check": "Monotonic +60s",
            "why_cut_here": "Cuts right as Clara tests the gag boundary.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {"who_wants_what_from_whom": "Clara wants the receipt back from Max", "what_if_they_fail": "Lukas discovers the transfer", "why_now": "Lukas's key is in the hall lock"},
                "value_charge_flip": "control: + -> -",
                "active_opposition_and_clock": "Lukas arriving in 45 seconds",
                "someone_behaves_badly": "Clara interrupts Max mid-sentence and slides his mug aside",
            },
            "core_problem": "Clara wants to warn Lukas but her active silence clause blocks her.",
            "pressure_and_dilemma": "Stay quiet and betray Lukas, or risk breaking the clause.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_gag_01", "status": "firing", "targets": ["npc_clara"], "interaction_or_collision": "Timer elapsed (4.5h >= 4.0h); silence clause locks her text draft."}
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": ["Max holds the receipt"],
                    "falsely_believes": ["Lukas is still on the tram"],
                    "hides": ["Her draft message"],
                    "must_not_know": ["Max edited the housing registry"],
                    "nested_tom": ["Clara believes Max thinks she forgot the lease"],
                }
            },
            "cause_and_effect": "Previous turn receipt reveal -> Clara tries to warn Lukas -> Silence clause fires.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Crying and yelling at Max",
                    "original_chosen_reaction": "Lines up the salt shaker and tests a coded question about the rent schedule",
                    "new_light_reframe": "Turns panic into quiet forensic probing",
                    "voice_fingerprint_check": "Clipped legal cadence unique to Clara",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_max",
                    "entity_type": "human",
                    "unconscious_effects": "Overconfidence from earlier smooth edits",
                    "whole_life_pressure": "Missed mother's call about Sunday train",
                    "sensory_perceptions": {"sight": "Flickering stove clock", "hearing": "Hallway keys", "touch_and_kinesthetics": "Cold linoleum", "smell": "Burnt toast", "taste": "Stale coffee"},
                    "triggered_memories": ["Forgetting a library fee in first semester"],
                    "emotions": {"surface_emotion": "calm", "hidden_underlying_emotion": "alert"},
                    "needs": ["Control of the receipt"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Active silence clause locking her thumb above the send key",
                    "whole_life_pressure": "Civil procedure paper due at 09:00",
                    "sensory_perceptions": {"sight": "Blue receipt", "hearing": "Kettle hum", "touch_and_kinesthetics": "Rigid thumb", "smell": "Soap", "taste": "Dry mint"},
                    "triggered_memories": ["Failing to speak up at a moot court hearing last spring"],
                    "emotions": {"surface_emotion": "brisk politeness", "hidden_underlying_emotion": "cold panic"},
                    "needs": ["Warn Lukas without breaking the clause"],
                    "intentions": "Test whether Max notices her frozen draft",
                    "internal_monologue": "My thumb won't press send. Not fear. Something bolted the sentence shut.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script},
        "player_handoff": {"active_dilemma": "Clara realizes she cannot send the text.", "prompt": "What does Max say or do?"},
    }


class TestRPGPipeline(unittest.TestCase):
    def test_01_inline_state_extraction_and_clean_screenplay(self) -> None:
        raw = (
            'INT. KITCHEN - NIGHT\n\n'
            'CLARA\nYou left the blue slip by the kettle. '
            '{ "state_change": { "layer": "M", "entity_type": "person_or_agent", "entity_id": "npc_clara", '
            '"magnitude": 50, "changes": { "emotional": "guarded -> cold_panic" }, "cause": "Thumb locked over send key" } }\n'
            'Do we pretend Lukas forgot what day it is, or do you hand me the slip?\n'
            'Clara lines up the salt shaker with the counter seam. '
            '{ "state_change": { "layer": "W", "entity_type": "object", "entity_id": "obj_receipt", '
            '"magnitude": 25, "changes": { "spatial_location": "claras_hand" }, "cause": "Picked up slip" } }'
        )
        clean, changes, errs = extract_inline_state_changes(raw)
        self.assertEqual(errs, [])
        self.assertEqual(len(changes), 2)
        self.assertNotIn("state_change", clean)
        self.assertIn("You left the blue slip by the kettle.", clean)

    def test_02_full_rollout_fold_triggers_and_exporters(self) -> None:
        eng = RPGStateEngine(_sample_seed())
        due = eng.compute_due_triggers()
        self.assertEqual(len(due), 1)
        self.assertIn("TIMER_DUE", due[0]["alert"])

        s1 = (
            'INT. KITCHEN - NIGHT\n\n'
            'CLARA\nYou left the blue slip by the kettle. '
            '{ "state_change": { "layer": "M", "entity_type": "person_or_agent", "entity_id": "npc_clara", '
            '"magnitude": 50, "changes": { "emotional": "guarded -> cold_panic" }, "cause": "Thumb locked" } }\n'
            'Answer the question cleanly.\n'
            'Is Lukas coming up the stairs right now or not?\n'
            'Because if he walks in here and asks about the rent transfer, I cannot say a word.\n'
            'Clara sets her phone face-down beside the mug.'
        )
        b1 = _sample_beat(1, "2026-11-12T20:01:00Z", s1)
        v1 = validate_beat(b1, eng, player_input="I slide the blue receipt an inch closer to her mug.")
        self.assertTrue(v1.ok, v1.errors)
        eng.apply_beat("I slide the blue receipt an inch closer to her mug.", b1)

        s2 = (
            'INT. KITCHEN - NIGHT\n\n'
            'CLARA\nYou planned the silence clause to outlast my exam week. '
            '{ "state_change": { "layer": "M", "entity_type": "person_or_agent", "entity_id": "npc_clara", '
            '"magnitude": 75, "changes": { "emotional": "cold_panic -> icy_resolve" }, "cause": "Deduced timing" } }\n'
            'Fine. Keep the receipt.\n'
            'Just know I remember the exact date on the lease.'
        )
        b2 = _sample_beat(2, "2026-11-12T20:02:00Z", s2)
        v2 = validate_beat(b2, eng, player_input="I say nothing and sip cold coffee.")
        self.assertTrue(v2.ok, v2.errors)
        eng.apply_beat("I say nothing and sip cold coffee.", b2)

        with tempfile.TemporaryDirectory() as tmp:
            tdir = Path(tmp)
            eng.save_checkpoint(tdir)
            sp = export_human_screenplay(eng, tdir / "FULL.fountain")
            qa = export_benchmark_qa(eng, tdir / "qa.jsonl")
            pack = generate_subagent_handoff_pack(eng, "systems_trickster_admin", 2, 30, tdir / "chunk_02.md")
            self.assertEqual(sp["beats"], 2)
            self.assertGreaterEqual(qa["total_qa_items"], 4)
            self.assertTrue(pack.exists())

    def test_03_validator_catches_cliche_pc_hijack_and_thought_leak(self) -> None:
        eng = RPGStateEngine(_sample_seed())
        bad_script = (
            "INT. KITCHEN - NIGHT\n\n"
            "Her heart pounded and her jaw clenched — inside her head she thinks: I must hide.\n\n"
            "MAX\nI decide to confess everything right now.\n\n"
            "Unknown Sender: Free will is an illusion."
        )
        bad_beat = _sample_beat(1, "2026-11-12T19:00:00Z", bad_script)  # also regresses clock!
        v = validate_beat(bad_beat, eng, player_input="I wait quietly.")
        joined = "\n".join(v.errors)
        self.assertIn("CLOCK:", joined)
        self.assertIn("PC_AGENCY:", joined)
        self.assertIn("SCREENPLAY_PURITY:", joined)
        self.assertIn("ANTI_SLOP:", joined)

    def test_04_budget_and_personas(self) -> None:
        self.assertGreaterEqual(len(PERSONA_LIBRARY), 6)
        bud = estimate_token_budget(600_000)
        self.assertGreaterEqual(bud["estimated_total_tokens_with_thinking"], 900_000)


if __name__ == "__main__":
    unittest.main()
