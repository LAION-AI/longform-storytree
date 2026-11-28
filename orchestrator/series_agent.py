"""Autonomous single-series / single-season StoryTree builder agent.

Executes the sliced-context stage-gated pipeline (L0 -> L0s -> L1 -> L2/L2b ->
L3 -> L4 -> L5 -> L6 -> L7 parallel prose -> L8 carryover), persists EVERY
intermediate tree node and stage trace on disk, and enforces deterministic
engine.validate (G1-G34 + M1-M8) with monotonic repair loops before advancing.
"""

from __future__ import annotations

import json
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Any

from engine import benchmark, fold as fold_mod, validate as val_mod
from .api_client import LLMClient, extract_json_object
from .diversity_matrix import SeriesSeed

REPO_ROOT = Path(__file__).resolve().parent.parent
SKILLS_DIR = REPO_ROOT / "skills"
REF_DIR = REPO_ROOT / "reference"


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def _write_json(path: Path, data: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")


class SeriesBuilderAgent:
    """Builds one complete validated season (or next season via carryover) from a SeriesSeed."""

    def __init__(
        self,
        *,
        client: LLMClient,
        series_dir: Path,
        season_id: str = "s01",
        seed: SeriesSeed | None = None,
        prose_client: LLMClient | None = None,
        max_repairs_per_stage: int = 3,
        prose_workers: int = 4,
        fleet_excluded_names: list[str] | None = None,
    ) -> None:
        self.client = client
        self.prose_client = prose_client or client
        self.series_dir = series_dir
        self.season_id = season_id
        self.sdir = series_dir / season_id
        self.trace_dir = self.sdir / "_run_trace"
        self.snap_dir = self.trace_dir / "snapshots"
        self.ledger_path = self.trace_dir / "stage_ledger.jsonl"
        self.seed = seed
        self.max_repairs = max_repairs_per_stage
        self.prose_workers = prose_workers
        self.fleet_excluded_names = fleet_excluded_names or []
        self.anti_cliche_silent = _read(REF_DIR / "anti_cliche_naming_and_tropes.md")

    def _log_trace(self, entry: dict[str, Any]) -> None:
        self.trace_dir.mkdir(parents=True, exist_ok=True)
        entry["ts_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
        with self.ledger_path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def _validate(self, stage: str) -> val_mod.Report:
        b = val_mod.load_season_bundle(self.series_dir, self.season_id)
        return val_mod.validate_season(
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
            stage=stage,
        )

    def _silent_system_prompt(self, skill_filename: str, extra_refs: list[str] | None = None) -> str:
        parts = [
            "You are an autonomous Long-Form StoryTree Architect. Follow the loaded skill exactly.",
            "Output ONLY valid JSON (or raw Fountain/Markdown for prose stages) with zero commentary.",
            "SILENT HARNESS RULE: Follow the grounded naming and anti-cliché discipline below silently. "
            "NEVER mention anti-cliché rules, validator codes, promptonyms, or benchmark labels inside Story Root or story prose.",
            self.anti_cliche_silent,
        ]
        if self.fleet_excluded_names:
            parts.append(
                "FLEET UNIQUENESS EXCLUSION (do not reuse these character/place names from sibling series): "
                + ", ".join(self.fleet_excluded_names[:120])
            )
        parts.append(_read(SKILLS_DIR / skill_filename))
        for rf in extra_refs or []:
            parts.append(_read(REF_DIR / rf))
        return "\n\n---\n\n".join(parts)

    def _call_json_with_gate(
        self,
        *,
        stage_label: str,
        val_stage: str,
        skill_file: str,
        extra_refs: list[str],
        user_prompt: str,
        save_fn,
    ) -> val_mod.Report:
        sys_prompt = self._silent_system_prompt(skill_file, extra_refs)
        resp = self.client.complete(system_prompt=sys_prompt, user_prompt=user_prompt, json_mode=True)
        obj = extract_json_object(resp.text)
        _write_json(self.snap_dir / f"{stage_label}_v0.json", obj)
        save_fn(obj)
        rep = self._validate(val_stage)
        self._log_trace({
            "stage": stage_label,
            "attempt": 0,
            "model": resp.model,
            "prompt_tokens": resp.prompt_tokens,
            "completion_tokens": resp.completion_tokens,
            "latency_sec": resp.latency_sec,
            "errors": len(rep.errors),
            "warnings": len(rep.warnings),
        })

        best_obj, best_rep = obj, rep
        for attempt in range(1, self.max_repairs + 1):
            if best_rep.ok:
                break
            repair_prompt = (
                f"Your previous JSON for stage `{stage_label}` failed deterministic validation with "
                f"{len(best_rep.errors)} error(s):\n\n{best_rep.as_text(limit=40)}\n\n"
                f"Return the COMPLETE repaired JSON fixing EVERY error while preserving creative depth.\n\n"
                f"PREVIOUS JSON:\n{json.dumps(best_obj, indent=2, ensure_ascii=False)}"
            )
            r2 = self.client.complete(system_prompt=sys_prompt, user_prompt=repair_prompt, json_mode=True)
            cand = extract_json_object(r2.text)
            _write_json(self.snap_dir / f"{stage_label}_v{attempt}.json", cand)
            save_fn(cand)
            cand_rep = self._validate(val_stage)
            accepted = len(cand_rep.errors) < len(best_rep.errors)
            if accepted:
                best_obj, best_rep = cand, cand_rep
            else:
                # Law #4: Never save a regressive repair
                save_fn(best_obj)
            self._log_trace({
                "stage": stage_label,
                "attempt": attempt,
                "accepted": accepted,
                "model": r2.model,
                "prompt_tokens": r2.prompt_tokens,
                "completion_tokens": r2.completion_tokens,
                "latency_sec": r2.latency_sec,
                "errors": len(cand_rep.errors),
                "warnings": len(cand_rep.warnings),
            })
        if not best_rep.ok:
            raise RuntimeError(f"Stage `{stage_label}` failed after {self.max_repairs} repairs:\n{best_rep.as_text(20)}")
        return best_rep

    def run_full_season(self, *, resume: bool = True) -> dict[str, Any]:
        """Run L0 -> L0s -> L1 -> L2/L2b -> L3 -> L4 -> L5 -> L6 -> L7 -> L8 with full checkpointing."""
        self.sdir.mkdir(parents=True, exist_ok=True)
        self.trace_dir.mkdir(parents=True, exist_ok=True)
        if self.seed:
            _write_json(self.trace_dir / "seed_brief.json", self.seed.to_dict())

        # Stage 0: Series Root (if missing) + Season Root
        if not (resume and (self.series_dir / "series_root.json").exists() and (self.sdir / "season_root.json").exists()):
            seed_json = json.dumps(self.seed.to_dict(), indent=2) if self.seed else "{}"
            carryover_path = self.sdir / "entities_t0_carryover.json"
            carry_note = f"Season carryover t0 snapshot exists at {carryover_path}." if carryover_path.exists() else "This is Season 1."
            prompt = (
                f"Generate BOTH `series_root` and `season_root` for `{self.season_id}` as a single JSON object "
                f"`{{\"series_root\": {{...}}, \"season_root\": {{...}}}}`.\n"
                f"Ground EVERY decision in rich `audiences`, deep 3-part `identification_value` (`admirable_strength`, "
                f"`opening_vulnerability`, `connection`), `narrative_vector`, and 3-4 genuinely two-sided "
                f"`human_experience_dilemmas`, plus `entity_roster`, `plot_briefs`, `dramatic_structure`, and `serialization`.\n"
                f"{carry_note}\n\nDIVERSITY SEED BRIEF:\n{seed_json}"
            )

            def _save_roots(obj: dict[str, Any]) -> None:
                if "series_root" in obj and not (self.series_dir / "series_root.json").exists():
                    _write_json(self.series_dir / "series_root.json", obj["series_root"])
                if "season_root" in obj:
                    _write_json(self.sdir / "season_root.json", obj["season_root"])

            self._call_json_with_gate(
                stage_label="L0_roots",
                val_stage="root",
                skill_file="01_series_and_season_root.md",
                extra_refs=["craft_sheet.md"],
                user_prompt=prompt,
                save_fn=_save_roots,
            )

        series_root = json.loads(_read(self.series_dir / "series_root.json"))
        season_root = json.loads(_read(self.sdir / "season_root.json"))
        ep_count = int(season_root["serialization"]["episode_count"])

        # Stage 1: Two-Part Exposé (Pass 1A Season Overview + Pass 1B One Episode Per Call)
        if not (resume and (self.sdir / "expose.json").exists()):
            sys_l1 = self._silent_system_prompt("02_expose_season_and_episodes.md")
            r_se = self.client.complete(
                system_prompt=sys_l1,
                user_prompt=(
                    "Pass 1A: Write `season_expose` ONLY (ending_first, jacket_copy, season_summary_short, "
                    "season_summary_long, season_synopsis) constructing directly from the target `audiences`, "
                    "`identification_value`, and `human_experience_dilemmas` in the roots below.\n\n"
                    f"SERIES ROOT:\n{json.dumps(series_root, ensure_ascii=False)}\n\n"
                    f"SEASON ROOT:\n{json.dumps(season_root, ensure_ascii=False)}"
                ),
                json_mode=True,
            )
            season_expose = extract_json_object(r_se.text)
            if "season_expose" in season_expose:
                season_expose = season_expose["season_expose"]
            episode_exposes: dict[str, Any] = {}
            for ep_num in range(1, ep_count + 1):
                ep_id = f"ep-{ep_num:02d}"
                r_ep = self.client.complete(
                    system_prompt=sys_l1,
                    user_prompt=(
                        f"Pass 1B: Write the full Episode Exposé JSON for `{ep_id}` (episode_number={ep_num} of {ep_count}) ONLY.\n"
                        f"Honor `season_root.serialization.cliffhanger_policy`, target audiences, identification value, "
                        f"and human dilemmas. Prior episodes written: {list(episode_exposes.keys())}.\n\n"
                        f"SEASON EXPOSE:\n{json.dumps(season_expose, ensure_ascii=False)}"
                    ),
                    json_mode=True,
                )
                ep_obj = extract_json_object(r_ep.text)
                ep_obj["episode_id"] = ep_id
                ep_obj["episode_number"] = ep_num
                episode_exposes[ep_id] = ep_obj
                self._log_trace({"stage": f"L1_{ep_id}", "tokens": r_ep.prompt_tokens + r_ep.completion_tokens})
            expose_doc = {
                "season_id": self.season_id,
                "season_expose": season_expose,
                "episode_exposes": episode_exposes,
            }
            _write_json(self.sdir / "expose.json", expose_doc)
            rep = self._validate("expose")
            if not rep.ok:
                self._call_json_with_gate(
                    stage_label="L1_expose_repair",
                    val_stage="expose",
                    skill_file="02_expose_season_and_episodes.md",
                    extra_refs=[],
                    user_prompt=f"Repair this expose.json to pass validation:\n{rep.as_text(30)}\n\n{json.dumps(expose_doc, ensure_ascii=False)}",
                    save_fn=lambda o: _write_json(self.sdir / "expose.json", o),
                )

        expose_doc = json.loads(_read(self.sdir / "expose.json"))

        # Stage 2: Meta + Drama Structure (plan-1.0)
        if not (resume and (self.sdir / "meta.json").exists() and (self.sdir / "drama_structure.json").exists()):
            self._call_json_with_gate(
                stage_label="L2_meta_drama",
                val_stage="meta_drama",
                skill_file="03_meta_and_drama_structure.md",
                extra_refs=["dramaturgy_cheatsheet.md"],
                user_prompt=(
                    "Generate `{ \"meta\": {...}, \"drama_structure\": {...} }` with `version: \"plan-1.0\"` (ZERO ev-/sc- IDs).\n\n"
                    f"SEASON ROOT:\n{json.dumps(season_root, ensure_ascii=False)}\n\n"
                    f"EXPOSE:\n{json.dumps(expose_doc, ensure_ascii=False)}"
                ),
                save_fn=lambda o: (
                    _write_json(self.sdir / "meta.json", o["meta"]),
                    _write_json(self.sdir / "drama_structure.json", o["drama_structure"]),
                ),
            )

        # Stage 3 + 4: Plots + Entities (t0 W/M/N)
        if not (resume and (self.sdir / "plots.json").exists()):
            self._call_json_with_gate(
                stage_label="L3_plots",
                val_stage="plots",
                skill_file="04_plots_and_entities.md",
                extra_refs=["craft_sheet.md"],
                user_prompt=(
                    "Generate `plots.json` covering every season and multi-episode storyline from `expose.json` and `meta.json`.\n\n"
                    f"META:\n{_read(self.sdir / 'meta.json')}\n\nEXPOSE:\n{json.dumps(expose_doc, ensure_ascii=False)}"
                ),
                save_fn=lambda o: _write_json(self.sdir / "plots.json", o),
            )

        if not (resume and (self.sdir / "entities.json").exists()):
            self._call_json_with_gate(
                stage_label="L4_entities",
                val_stage="entities",
                skill_file="04_plots_and_entities.md",
                extra_refs=[],
                user_prompt=(
                    "Generate complete `entities.json` (t0 W/M/N state, distinct speech_signatures, zero t0 outcome leaks) "
                    "declaring EVERY entity referenced in `plots.json` and `expose.json`.\n\n"
                    f"PLOTS:\n{_read(self.sdir / 'plots.json')}\n\nSEASON ROOT:\n{json.dumps(season_root, ensure_ascii=False)}"
                ),
                save_fn=lambda o: _write_json(self.sdir / "entities.json", o),
            )

        # Stage 5: Causal Event DAG
        if not (resume and (self.sdir / "events.json").exists()):
            self._call_json_with_gate(
                stage_label="L5_events",
                val_stage="events",
                skill_file="05_events_and_cliffhangers.md",
                extra_refs=[],
                user_prompt=(
                    "Generate `events.json` (causal DAG with multi-episode cliffhanger bridges where required).\n\n"
                    f"PLOTS:\n{_read(self.sdir / 'plots.json')}\n\nENTITIES:\n{_read(self.sdir / 'entities.json')}"
                ),
                save_fn=lambda o: _write_json(self.sdir / "events.json", o),
            )

        # Stage 6: Scenes & Concrete Beats + Full Fold Gate
        if not (resume and (self.sdir / "scenes.json").exists()):
            self._call_json_with_gate(
                stage_label="L6_scenes",
                val_stage="all",
                skill_file="06_scenes_and_beats.md",
                extra_refs=["craft_sheet.md"],
                user_prompt=(
                    "Generate `scenes.json` realizing EVERY event in `events.json` with concrete beats, sensory_access, "
                    "1st-3rd order ToM minds_delta, RFC 6902 W/M/N patches, and falsifiable dialogue specimens.\n\n"
                    f"EVENTS:\n{_read(self.sdir / 'events.json')}\n\nENTITIES:\n{_read(self.sdir / 'entities.json')}"
                ),
                save_fn=lambda o: _write_json(self.sdir / "scenes.json", o),
            )

        # Stage 7: Phase-B Embarrassingly Parallel Prose Realization + Slop-Scan Gate
        scenes_doc = json.loads(_read(self.sdir / "scenes.json"))
        entities_doc = json.loads(_read(self.sdir / "entities.json"))
        events_doc = json.loads(_read(self.sdir / "events.json"))
        fres = fold_mod.fold(entities_doc, events_doc, scenes_doc)
        prose_dir = self.sdir / "prose"
        prose_dir.mkdir(parents=True, exist_ok=True)
        ext = ".fountain" if series_root.get("medium") == "screenplay_hbo" else ".md"
        sys_prose = self._silent_system_prompt("07_prose_hbo_and_novel.md", ["prose_constraints.md"])

        def _write_scene(sid: str, sc: dict[str, Any]) -> tuple[str, int]:
            out_file = prose_dir / f"{sc['episode_id']}_{sid}{ext}"
            if resume and out_file.exists():
                return sid, len(out_file.read_text(encoding="utf-8").split())
            present_profiles = {
                eid: entities_doc["entities"][eid].get("profile", {})
                for eid in sc.get("present", [])
                if eid in entities_doc["entities"]
            }
            p_resp = self.prose_client.complete(
                system_prompt=sys_prose,
                user_prompt=(
                    f"Write the complete scene `{sid}` ({sc['episode_id']}) in `{series_root.get('medium')}` format.\n"
                    f"SCENE CARD:\n{json.dumps(sc, ensure_ascii=False)}\n\n"
                    f"SPEAKER SIGNATURES:\n{json.dumps(present_profiles, ensure_ascii=False)}"
                ),
                json_mode=False,
            )
            txt = p_resp.text.strip() + "\n"
            out_file.write_text(txt, encoding="utf-8")
            scan = benchmark.slop_scan_scene(sid, txt, is_screenplay=(ext == ".fountain"))
            self._log_trace({"stage": f"L7_{sid}", "words": scan["words"], "slop_ok": scan["ok"]})
            return sid, scan["words"]

        with ThreadPoolExecutor(max_workers=self.prose_workers) as pool:
            futs = [pool.submit(_write_scene, sid, sc) for sid, sc in scenes_doc["scenes"].items()]
            for f in as_completed(futs):
                f.result()

        # Stage 8: Assemble Clean Master + Next-Season Carryover
        next_num = int(season_root.get("season_number", 1)) + 1
        next_sid = f"s{next_num:02d}"
        carry_path = self.series_dir / next_sid / "entities_t0_carryover.json"
        _write_json(carry_path, fold_mod.export_carryover(fres, from_season=self.season_id, next_season=next_sid))
        final_rep = self._validate("all")
        return {
            "series_dir": str(self.series_dir),
            "season_id": self.season_id,
            "validation_summary": final_rep.summary(),
            "ok": final_rep.ok,
            "scenes": len(scenes_doc["scenes"]),
        }
