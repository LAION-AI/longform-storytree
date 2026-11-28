"""Automated unit & injected-error test suite for Long-Form StoryTree."""

from __future__ import annotations

import copy
import json
import tempfile
import unittest
from pathlib import Path

from engine import benchmark, fold, jsonpatch, validate

REPO_ROOT = Path(__file__).resolve().parent.parent
PILOT_DIR = REPO_ROOT / "examples" / "mini_season_pilot"


class TestPilotAndEngine(unittest.TestCase):
    def setUp(self) -> None:
        self.bundle = validate.load_season_bundle(PILOT_DIR, "s01")

    def _run_val(self, b: dict) -> validate.Report:
        return validate.validate_season(
            series_root=b["series_root"],
            season_root=b["season_root"],
            expose=b["expose"],
            meta=b["meta"],
            drama_structure=b["drama_structure"],
            plots_doc=b["plots"],
            entities_doc=b["entities"],
            events_doc=b["events"],
            scenes_doc=b["scenes"],
            prose=b["prose"],
        )

    def test_01_pilot_validates_with_zero_errors(self) -> None:
        rep = self._run_val(self.bundle)
        self.assertTrue(rep.ok, f"Expected 0 errors on mini_season_pilot, got:\n{rep.as_text()}")

    def test_02_wmn_fold_tracks_asymmetric_beliefs_and_3rd_order_tom(self) -> None:
        fres = fold.fold(self.bundle["entities"], self.bundle["events"], self.bundle["scenes"])
        self.assertEqual(fres.errors, [])
        # End of ep-01: world has locked_cabinet, Mira STILL believes blue_crate, Felix holds 3rd-order belief!
        ep1 = fres.state_at("ep-01")
        self.assertEqual(ep1["ob-01"]["state"]["location"], "locked_cabinet")
        self.assertEqual(ep1["ch-01"]["mind"]["beliefs"]["bel-ledger"]["value"], "blue_crate")
        self.assertEqual(ep1["ch-02"]["mind"]["beliefs"]["bel-ledger"]["value"], "locked_cabinet")
        self.assertEqual(
            ep1["ch-04"]["mind"]["beliefs"]["bel-sol-thinks-lena"]["nested_path"],
            ["ch-04", "ch-03", "ch-05"],
        )
        self.assertEqual(ep1["ch-05"]["mind"]["beliefs"]["bel-gray-identity"]["epistemic_status"], "unknown")

        # End of ep-02: Mira's belief updated to locked_cabinet, trust dropped to 25, Lena STILL unknown on Felix!
        ep2 = fres.state_at("ep-02")
        self.assertEqual(ep2["ch-01"]["mind"]["beliefs"]["bel-ledger"]["value"], "locked_cabinet")
        self.assertEqual(ep2["ch-01"]["state"]["trust_in_ada"], 25)
        self.assertTrue(ep2["ch-04"]["state"]["evading_lena"])
        self.assertTrue(ep2["ch-05"]["state"]["puzzled_by_gray"])
        self.assertEqual(ep2["ch-05"]["mind"]["beliefs"]["bel-gray-identity"]["epistemic_status"], "unknown")

    def test_03_season_carryover_preserves_g17_on_s02(self) -> None:
        s02_entities = fold.export_season_carryover(
            self.bundle["entities"], self.bundle["events"], self.bundle["scenes"], "s02"
        )
        self.assertEqual(s02_entities["season_id"], "s02")
        self.assertEqual(s02_entities["entities"]["ch-01"]["state"]["trust_in_ada"], 25)
        self.assertEqual(s02_entities["entities"]["ch-01"]["state_variables"]["trust_in_ada"]["init"], 25)
        rep = validate.validate_season(entities_doc=s02_entities, stage="entities")
        self.assertTrue(rep.ok, rep.as_text())

    # -- Injected-error tests (validator MUST fire on every critical invariant!) --

    def test_04_injected_g27_multi_episode_missing_cliffhanger_bridge(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["events"]["events"]["ev-003"]["cliffhanger_bridge"] = None
        rep = self._run_val(b)
        self.assertIn("G27.bridge", {f.rule for f in rep.errors})

    def test_05_injected_g28_scene_episode_mismatch(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["scenes"]["scenes"]["sc-001"]["episode_id"] = "ep-02"
        rep = self._run_val(b)
        self.assertIn("G28.event_ep", {f.rule for f in rep.errors})

    def test_06_injected_g29_expose_names_plot(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["expose"]["season_expose"]["season_summary_short"] += " Meanwhile, the B-plot escalates."
        rep = self._run_val(b)
        self.assertIn("G29.plot_name", {f.rule for f in rep.errors})

    def test_07_injected_g31_specimen_speaker_off_roster(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["scenes"]["scenes"]["sc-001"]["specimen_exchange"]["lines"].append(
            {"speaker": "ch-05", "line": "Surprise!", "subtext": "Off roster."}
        )
        rep = self._run_val(b)
        self.assertIn("G31.specimen", {f.rule for f in rep.errors})

    def test_08_injected_g32_hindsight_event_id_leak_in_plan(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["drama_structure"]["mode"]["why_this_lens"] += " See ev-003 for proof."
        rep = self._run_val(b)
        self.assertIn("G32.drama", {f.rule for f in rep.errors})

    def test_09_injected_g33_flat_trajectory(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["scenes"]["scenes"]["sc-001"]["trajectories"]["ch-01"] = [
            {"phase": 1, "state": "guarded", "trigger": "a"},
            {"phase": 2, "state": "guarded", "trigger": "b"},
        ]
        rep = self._run_val(b)
        self.assertIn("G33.flat", {f.rule for f in rep.errors})

    def test_10_injected_m2_omniscience_leak_behind_closed_door(self) -> None:
        b = copy.deepcopy(self.bundle)
        # Inject an illegal Layer-M update on ch-01 during sc-003#b1 where ch-01 sensory_access is 'none'!
        b["scenes"]["scenes"]["sc-003"]["beats"][0]["changes"].append({
            "layer": "M",
            "entity": "ch-01",
            "variable": "mind.beliefs.bel-ledger.value",
            "dimension": "epistemic",
            "before": "blue_crate",
            "after": "locked_cabinet",
            "magnitude": 50,
            "provenance": {"origin_event": "ev-003", "source_agent": "ch-02", "acquisition_time": "Day 1, 08:12"},
            "op": {"op": "replace", "path": "/ch-01/mind/beliefs/bel-ledger/value", "value": "locked_cabinet"},
        })
        rep = self._run_val(b)
        self.assertIn("M2.omniscience", {f.rule for f in rep.errors})

    def test_11_injected_m3_message_latency_violation(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["scenes"]["scenes"]["sc-002"]["beats"][0]["messages_in_flight"].append(
            {"msg_id": "m-01", "sender": "ch-03", "recipient": "ch-04", "sent_at": 1200, "deliver_at": 1400, "read_at": 1205, "stage": "read"}
        )
        rep = self._run_val(b)
        self.assertIn("M3.latency", {f.rule for f in rep.errors})

    def test_12_injected_m5_exclusive_custody_collision(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["scenes"]["scenes"]["sc-001"]["continuity_facts"]["ch-01"]["holding"] = ["ob-01"]
        b["scenes"]["scenes"]["sc-001"]["continuity_facts"]["ch-02"]["holding"] = ["ob-01"]
        rep = self._run_val(b)
        self.assertIn("M5.custody", {f.rule for f in rep.errors})

    def test_13_injected_m7_dream_branch_world_contamination(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["scenes"]["scenes"]["sc-001"]["branch"] = "dream"
        rep = self._run_val(b)
        self.assertIn("M7.branch_leak", {f.rule for f in rep.errors})

    def test_14_slop_scan_passes_pilot_and_catches_slop(self) -> None:
        for sid, text in self.bundle["prose"].items():
            res = benchmark.slop_scan_scene(sid, text, is_screenplay=True)
            self.assertTrue(res["ok"], f"Slop scan failed on {sid}: {res}")
        bad = benchmark.slop_scan_scene(
            "bad",
            "Her mouth went dry. It wasn't anger. It was terror. He rasped, voice low.",
            is_screenplay=False,
        )
        self.assertFalse(bad["ok"])
        self.assertGreaterEqual(len(bad["banned_hits"]), 3)

    def test_15_build_mmb48_fork_zero_leakage_and_immutable_base(self) -> None:
        manifest = PILOT_DIR / "s01" / "benchmark" / "mmb48_fork_manifest.json"
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp) / "fork"
            cov = benchmark.build_mmb48_fork(PILOT_DIR, "s01", manifest, out)
            self.assertTrue(cov["ok"], cov["errors"])
            self.assertEqual(cov["clean_leaks"], [])
            self.assertEqual(cov["fork_leaks"], [])
            self.assertEqual(cov["counts_by_status"].get("GENERATOR_FAILURE"), 2)
            self.assertEqual(cov["counts_by_status"].get("VALID_WORLD_MISUNDERSTANDING"), 1)
            fork_text = (out / "public_fork_corpus.txt").read_text(encoding="utf-8")
            clean_text = (out / "public_clean_corpus.txt").read_text(encoding="utf-8")
            self.assertIn("Felix Hart, quick question", fork_text)
            self.assertNotIn("Felix Hart, quick question", clean_text)
            self.assertIn("Mr. Gray, quick question", clean_text)

    def test_16_leakage_detector_catches_planted_fid(self) -> None:
        leaks = benchmark.check_leakage("MIRA\nThis is a GENERATOR_FAILURE tagged F07: bad line.")
        self.assertGreaterEqual(len(leaks), 2)

    def test_17_injected_g34_llm_promptonym_and_fantasy_slop(self) -> None:
        b = copy.deepcopy(self.bundle)
        b["series_root"]["style"]["strict_anti_cliche"] = True
        b["series_root"]["onomastic_palette"] = {"base": "grounded occupational names"}
        b["series_root"]["structural_antitheses"] = [
            "No obsidian dark-lord caves.",
            "No glowing Three Seals countdown.",
        ]
        b["entities"]["entities"]["ch-01"]["canonical_name"] = "Elara Vance"
        b["entities"]["entities"]["lo-01"]["canonical_name"] = "The Obsidian Iron Spire"
        rep = self._run_val(b)
        rules = {f.rule for f in rep.errors}
        self.assertIn("G34.promptonym", rules)
        self.assertIn("G34.world_slop", rules)


if __name__ == "__main__":
    unittest.main()
