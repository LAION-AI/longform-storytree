"""Deterministic validator for Long-Form StoryTree (G1–G33 + MMB-48 M1–M8).

Checks structural graph integrity, multi-episode cliffhanger alignment, Meta &
Drama Structure plan discipline (zero hindsight leakage), RFC 6902 W/M/N state
folding, physical continuity, and MMB-48 epistemic/governance invariants.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from . import fold as fold_mod
from . import jsonpatch
from .schemas import (
    ACCESS_LEVELS,
    ANCHORED_MAGNITUDES,
    BRANCH_TYPES,
    DRAMA_LENSES,
    ENTITY_TYPES,
    EPISTEMIC_STATUSES,
    FOCALIZATIONS,
    MEDIUMS,
    PLOT_OUTCOMES,
    PLOT_SCOPES,
    PLOT_TYPES,
    SERIALIZATION_MODES,
    STATE_DIMENSIONS,
    THROUGHLINE_TYPES,
    WMN_LAYERS,
)

SPEECH_MARKS = re.compile(r"[\"“”]|(?<![A-Za-z])'(?=[A-Z])")
PLAN_LEAK_RE = re.compile(r"\b(?:ev-\d{2,4}|sc-\d{2,4})\b")
PLOT_NAME_IN_EXPOSE_RE = re.compile(
    r"\b(?:the\s+(?:a|b|c|main|relationship|antagonist|growth)\s*[- ]?plot)\b",
    re.IGNORECASE,
)
MAX_PROFILE_STRING = 180


@dataclass
class Finding:
    rule: str
    severity: str  # "error" | "warning"
    where: str
    message: str

    def __str__(self) -> str:
        return f"[{self.severity.upper():7}] {self.rule} @ {self.where}: {self.message}"


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)
    fold: fold_mod.Fold | None = None

    def add(self, rule: str, severity: str, where: str, message: str) -> None:
        self.findings.append(Finding(rule, severity, where, message))

    def error(self, rule: str, where: str, message: str) -> None:
        self.add(rule, "error", where, message)

    def warn(self, rule: str, where: str, message: str) -> None:
        self.add(rule, "warning", where, message)

    @property
    def errors(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "error"]

    @property
    def warnings(self) -> list[Finding]:
        return [f for f in self.findings if f.severity == "warning"]

    @property
    def ok(self) -> bool:
        return not self.errors

    def summary(self) -> str:
        return f"{len(self.errors)} error(s), {len(self.warnings)} warning(s)"

    def as_text(self, limit: int | None = None) -> str:
        rows = self.errors + self.warnings
        if limit is not None:
            rows = rows[:limit]
        return "\n".join(str(f) for f in rows) or "clean"


def _words(text: str) -> int:
    return len((text or "").split())


def _has_direct_speech(text: str) -> bool:
    return bool(SPEECH_MARKS.search(text or ""))


def _walk_strings(node: Any, path: str = ""):
    if isinstance(node, str):
        yield path, node
    elif isinstance(node, dict):
        for k, v in node.items():
            yield from _walk_strings(v, f"{path}/{k}")
    elif isinstance(node, list):
        for i, v in enumerate(node):
            yield from _walk_strings(v, f"{path}/{i}")


def load_season_bundle(series_dir: Path, season_id: str) -> dict[str, Any]:
    """Load all available JSON artifacts and prose files for a season."""
    sdir = series_dir / season_id
    bundle: dict[str, Any] = {}

    def _load(p: Path):
        if p.exists():
            return json.loads(p.read_text(encoding="utf-8"))
        return None

    bundle["series_root"] = _load(series_dir / "series_root.json")
    bundle["season_root"] = _load(sdir / "season_root.json")
    bundle["expose"] = _load(sdir / "expose.json")
    bundle["meta"] = _load(sdir / "meta.json")
    bundle["drama_structure"] = _load(sdir / "drama_structure.json")
    bundle["plots"] = _load(sdir / "plots.json")
    bundle["entities"] = _load(sdir / "entities.json")
    bundle["events"] = _load(sdir / "events.json")
    bundle["scenes"] = _load(sdir / "scenes.json")

    prose: dict[str, str] = {}
    pdir = sdir / "prose"
    if pdir.is_dir():
        for f in sorted(pdir.iterdir()):
            if f.suffix in (".fountain", ".md", ".txt") and f.is_file():
                # Expected naming: ep-01_sc-001.fountain -> scene_id = sc-001
                m = re.search(r"(sc-\d{3,4})", f.stem)
                key = m.group(1) if m else f.stem
                prose[key] = f.read_text(encoding="utf-8")
    bundle["prose"] = prose
    return bundle


def validate_season(
    *,
    series_root: dict | None = None,
    season_root: dict | None = None,
    expose: dict | None = None,
    meta: dict | None = None,
    drama_structure: dict | None = None,
    plots_doc: dict | None = None,
    entities_doc: dict | None = None,
    events_doc: dict | None = None,
    scenes_doc: dict | None = None,
    prose: dict[str, str] | None = None,
    stage: str = "all",
    up_to_episode: str | None = None,
) -> Report:
    """Validate an entire season (or up to a named stage / episode)."""
    report = Report()
    episodes = (expose or {}).get("episode_exposes") or {}
    plots = {p["plot_id"]: p for p in (plots_doc or {}).get("plots", []) if "plot_id" in p}
    entities = (entities_doc or {}).get("entities", {})
    events = (events_doc or {}).get("events", {})
    scenes = (scenes_doc or {}).get("scenes", {})

    active_ep_ids: set[str] | None = None
    if up_to_episode and up_to_episode in episodes:
        cutoff = episodes[up_to_episode].get("episode_number", 999)
        active_ep_ids = {
            ep_id for ep_id, ep in episodes.items()
            if ep.get("episode_number", 999) <= cutoff
        }

    _check_roots(report, series_root, season_root)
    if stage == "root":
        return report

    _check_expose(report, season_root, expose)
    if stage == "expose":
        return report

    _check_meta_and_drama(report, expose, meta, drama_structure, episodes)
    if stage == "meta_drama":
        return report

    _check_plots(report, plots, expose, entities, events, episodes)
    if stage == "plots":
        return report

    _check_entities(report, entities_doc, entities)
    _check_t0_leakage(report, entities)
    _check_voices(report, entities)
    _check_anti_cliche(report, series_root, season_root, expose, plots, entities)
    if stage == "entities":
        return report

    _check_events(report, events, plots, entities, episodes)
    if stage == "events":
        return report

    if entities and events and scenes:
        report.fold = fold_mod.fold(entities_doc, events_doc, scenes_doc)

    _check_scenes(report, scenes, events, plots, entities, episodes, active_ep_ids=active_ep_ids)
    _check_state_continuity(report, entities_doc, events_doc, scenes_doc, entities, scenes)
    _check_declaration_vs_realization(report, events, scenes, active_ep_ids=active_ep_ids)
    _check_mmb48_invariants(report, entities, events, scenes)
    _check_continuity_facts(report, scenes)
    _check_theatre(report, scenes)
    _check_budgets(report, season_root, expose, events, scenes)
    _check_prose(report, scenes, prose or {})

    return report


# --------------------------------------------------------------------------
# G29 — Series Root & Season Root (faithful to LAION-AI/storytree Story Root)
# --------------------------------------------------------------------------

ROOT_META_LEAK_RE = re.compile(
    r"\b(?:LLM\s+promptonyms?|strict_anti_cliche|Rule\s+G34|G34|MMB-48|AI-?slop)\b",
    re.IGNORECASE,
)


def _check_ident_block(report: Report, where: str, root: dict, required: bool = True) -> None:
    iv = root.get("identification_value")
    pid = root.get("protagonist_identification")
    if isinstance(iv, dict):
        for k in ("admirable_strength", "opening_vulnerability", "connection"):
            if not (iv.get(k) or "").strip():
                report.error("G29.ident", f"{where}.identification_value.{k}", f"missing required `{k}`")
    elif isinstance(pid, dict):
        if not pid.get("admire") or not pid.get("open_the_heart"):
            report.error(
                "G29.ident",
                f"{where}.protagonist_identification",
                "protagonist must have BOTH `admire` and `open_the_heart` halves",
            )
    elif required:
        report.error(
            "G29.ident",
            where,
            "missing `identification_value` (`admirable_strength`, `opening_vulnerability`, `connection`)",
        )


def _check_audiences_block(report: Report, where: str, root: dict, required: bool = True) -> None:
    auds = root.get("audiences")
    if isinstance(auds, list) and auds:
        if len(auds) < 2:
            report.warn("G29.audiences", f"{where}.audiences", "define at least 2 distinct target audience groups")
        for i, grp in enumerate(auds):
            if not isinstance(grp, dict):
                report.error("G29.audiences", f"{where}.audiences[{i}]", "audience group must be an object")
                continue
            for req in ("group", "why_this_group", "reader_promise"):
                if not (grp.get(req) or "").strip():
                    report.error("G29.audiences", f"{where}.audiences[{i}].{req}", f"missing `{req}`")
    elif isinstance(root.get("audience"), dict) and (root["audience"].get("groups") or []):
        # Legacy structured audience dict accepted without error
        pass
    elif required:
        report.error(
            "G29.audiences",
            where,
            "missing `audiences` list (each with `group`, `why_this_group`, `reader_promise`)",
        )


def _check_dilemmas_block(report: Report, where: str, root: dict) -> None:
    dilemmas = root.get("human_experience_dilemmas")
    if isinstance(dilemmas, list):
        if len(dilemmas) < 2:
            report.warn("G29.dilemmas", f"{where}.human_experience_dilemmas", "include at least 2 fundamental human dilemmas")
        for i, d in enumerate(dilemmas):
            if not isinstance(d, dict):
                report.error("G29.dilemmas", f"{where}.human_experience_dilemmas[{i}]", "dilemma entry must be an object")
                continue
            for req in ("topic", "side_a", "side_b", "anchored_in"):
                if not (d.get(req) or "").strip():
                    report.error("G29.dilemmas", f"{where}.human_experience_dilemmas[{i}].{req}", f"missing `{req}`")


def _check_roots(report: Report, series_root: dict | None, season_root: dict | None) -> None:
    if series_root:
        if series_root.get("medium") not in MEDIUMS:
            report.error("G29.medium", "series_root.medium", f"medium must be one of {MEDIUMS}")
        if not series_root.get("series_engine"):
            report.error("G29.engine", "series_root", "missing series_engine")
        if not (series_root.get("premise") or series_root.get("overarching_premise")):
            report.error("G29.premise", "series_root", "missing premise / overarching_premise")
        _check_ident_block(report, "series_root", series_root, required=True)
        _check_audiences_block(report, "series_root", series_root, required=True)
        _check_dilemmas_block(report, "series_root", series_root)
        nv = series_root.get("narrative_vector")
        if isinstance(nv, dict):
            for req in ("goal", "motivation", "conflict", "generative_question"):
                if not (nv.get(req) or "").strip():
                    report.error("G29.vector", f"series_root.narrative_vector.{req}", f"missing `{req}`")
        for forbidden_key in ("onomastic_palette", "structural_antitheses"):
            if forbidden_key in series_root:
                report.warn(
                    "G34.root_clean",
                    f"series_root.{forbidden_key}",
                    f"anti-cliché harness metadata `{forbidden_key}` should not live inside creative Story Root; enforce silently in harness",
                )

    if season_root:
        ser = season_root.get("serialization") or {}
        if ser.get("mode") not in SERIALIZATION_MODES:
            report.error("G29.serial", "season_root.serialization.mode", f"must be one of {SERIALIZATION_MODES}")
        ep_count = ser.get("episode_count")
        if not isinstance(ep_count, int) or ep_count < 1:
            report.error("G29.ep_count", "season_root.serialization.episode_count", "must be integer >= 1")
        if "cliffhanger_policy" not in ser:
            report.error("G29.cliff", "season_root.serialization", "missing cliffhanger_policy")
        if "pacing_and_density" not in ser:
            report.error("G29.pacing", "season_root.serialization", "missing pacing_and_density")
        _check_ident_block(report, "season_root", season_root, required=False)
        _check_audiences_block(report, "season_root", season_root, required=False)
        _check_dilemmas_block(report, "season_root", season_root)
        nv = season_root.get("narrative_vector")
        if isinstance(nv, dict):
            for req in ("goal", "motivation", "conflict", "generative_question"):
                if not (nv.get(req) or "").strip():
                    report.error("G29.vector", f"season_root.narrative_vector.{req}", f"missing `{req}`")

    if series_root and season_root:
        if series_root.get("series_id") != season_root.get("series_id"):
            report.error(
                "G29.id",
                "season_root.series_id",
                f"{season_root.get('series_id')!r} != series_root.series_id {series_root.get('series_id')!r}",
            )


# --------------------------------------------------------------------------
# G29.expose — Two-Part Exposé (Season + Per-Episode)
# --------------------------------------------------------------------------

def _check_expose(report: Report, season_root: dict | None, expose: dict | None) -> None:
    if not expose:
        return
    se = expose.get("season_expose") or {}
    if not (se.get("ending_first") or {}).get("ending"):
        report.error("G29.ending", "expose.season_expose.ending_first", "ending_first.ending is required")
    for field_name in ("season_summary_short", "season_summary_long"):
        txt = se.get(field_name, "")
        if PLOT_NAME_IN_EXPOSE_RE.search(txt):
            report.error(
                "G29.plot_name",
                f"expose.season_expose.{field_name}",
                "exposé explicitly names a plot ('the B-plot' etc.) — honour plots implicitly through events",
            )
    eps = expose.get("episode_exposes") or {}
    if not eps:
        report.error("G29.episodes", "expose.episode_exposes", "must contain at least one episode exposé")
        return
    expected_n = (season_root or {}).get("serialization", {}).get("episode_count")
    if expected_n and len(eps) != expected_n:
        report.error(
            "G29.ep_match",
            "expose.episode_exposes",
            f"has {len(eps)} episode(s), season_root declares episode_count={expected_n}",
        )
    nums: list[int] = []
    for ep_key, ep in eps.items():
        if ep.get("episode_id") != ep_key:
            report.error("G8.key", f"expose.episode_exposes.{ep_key}", "episode_id does not match map key")
        n = ep.get("episode_number")
        if isinstance(n, int):
            nums.append(n)
        else:
            report.error("G29.ep_num", f"expose.episode_exposes.{ep_key}", "missing integer episode_number")
        if not ep.get("cliffhanger_or_button"):
            report.error("G29.ep_cliff", f"expose.episode_exposes.{ep_key}", "missing cliffhanger_or_button")
        if PLOT_NAME_IN_EXPOSE_RE.search(ep.get("episode_summary_long", "")):
            report.error(
                "G29.plot_name",
                f"expose.episode_exposes.{ep_key}.episode_summary_long",
                "episode summary explicitly names a plot — honour plots implicitly through events",
            )
    if nums and sorted(nums) != list(range(1, len(nums) + 1)):
        report.error("G29.ep_seq", "expose.episode_exposes", f"episode_number values must be contiguous 1..N, got {sorted(nums)}")


# --------------------------------------------------------------------------
# G30 & G32 — Meta Layer & Drama Structure Plan
# --------------------------------------------------------------------------

def _all_synopsis_keys(expose: dict | None) -> set[str]:
    if not expose:
        return set()
    keys = set((expose.get("season_expose") or {}).get("season_synopsis", {}).keys())
    for ep in (expose.get("episode_exposes") or {}).values():
        keys.update((ep.get("episode_synopsis") or {}).keys())
    return keys


def _check_meta_and_drama(
    report: Report,
    expose: dict | None,
    meta: dict | None,
    drama: dict | None,
    episodes: dict,
) -> None:
    syn_keys = _all_synopsis_keys(expose)

    if meta:
        if meta.get("version") == "plan-1.0":
            for ptr, text in _walk_strings(meta, "/meta"):
                if PLAN_LEAK_RE.search(text):
                    report.error("G32.meta", ptr, f"plan-1.0 meta leaks event/scene id in {text!r}")
        dilemma = (meta.get("themes") or {}).get("central_dilemma") or {}
        if not dilemma.get("horn_a") or not dilemma.get("horn_b"):
            report.error("G30.dilemma", "meta.themes.central_dilemma", "must specify both horn_a and horn_b")
        for p in meta.get("perspectives") or []:
            if p.get("throughline") not in THROUGHLINE_TYPES:
                report.error("G30.throughline", "meta.perspectives", f"invalid throughline {p.get('throughline')!r}")
        # Check synopsis refs
        if syn_keys:
            for ptr, val in _walk_strings(meta, "/meta"):
                if ptr.endswith("/synopsis_refs") or "/synopsis_refs/" in ptr:
                    if val not in syn_keys:
                        report.error("G30.syn", ptr, f"unknown synopsis_ref {val!r}")

    if drama:
        if drama.get("version") == "plan-1.0":
            for ptr, text in _walk_strings(drama, "/drama_structure"):
                if PLAN_LEAK_RE.search(text):
                    report.error(
                        "G32.drama",
                        ptr,
                        f"plan-1.0 drama_structure leaks event/scene id ({PLAN_LEAK_RE.findall(text)}) — "
                        f"planning artifacts must never cite ev-/sc- IDs before events exist",
                    )
        lens = (drama.get("mode") or {}).get("primary_lens")
        if lens and lens not in DRAMA_LENSES:
            report.error("G30.lens", "drama_structure.mode.primary_lens", f"unknown lens {lens!r}")
        anchors = {a["anchor_id"]: a for a in drama.get("planned_anchors") or [] if "anchor_id" in a}
        acts = drama.get("acts") or []
        if acts:
            if acts[0].get("start_anchor") != "START":
                report.error("G30.acts", "drama_structure.acts[0]", "first act must start at 'START'")
            if acts[-1].get("end_anchor") != "END":
                report.error("G30.acts", f"drama_structure.acts[{len(acts)-1}]", "last act must end at 'END'")
            for a1, a2 in zip(acts, acts[1:]):
                if a1.get("end_anchor") != a2.get("start_anchor"):
                    report.error(
                        "G30.acts_gap",
                        f"{a1.get('act_id')}->{a2.get('act_id')}",
                        f"non-contiguous acts: {a1.get('end_anchor')!r} != {a2.get('start_anchor')!r}",
                    )
            for act in acts:
                for boundary in (act.get("start_anchor"), act.get("end_anchor")):
                    if boundary not in ("START", "END") and boundary not in anchors:
                        report.error("G30.anchor", act.get("act_id", "act"), f"unknown anchor {boundary!r}")
        rhythm = drama.get("episode_rhythm") or {}
        for ep_id in episodes:
            if ep_id not in rhythm:
                report.error("G30.rhythm", f"drama_structure.episode_rhythm.{ep_id}", f"missing episode_rhythm entry for {ep_id}")


# --------------------------------------------------------------------------
# G2, G7, G8, G9 — Plots
# --------------------------------------------------------------------------

def _check_plots(
    report: Report,
    plots: dict,
    expose: dict | None,
    entities: dict,
    events: dict,
    episodes: dict,
) -> None:
    if not plots:
        return
    events_by_plot: dict[str, list[str]] = {pid: [] for pid in plots}
    bound_steps: dict[str, set[str]] = {pid: set() for pid in plots}
    for eid, ev in events.items():
        for pid in ev.get("plots", []):
            events_by_plot.setdefault(pid, []).append(eid)
        for b in ev.get("plot_bindings", []):
            bound_steps.setdefault(b.get("plot", ""), set()).add(b.get("step", ""))

    syn_keys = _all_synopsis_keys(expose)
    covered_syn: set[str] = set()

    for pid, plot in plots.items():
        if plot.get("scope") not in PLOT_SCOPES:
            report.error("G2.scope", pid, f"invalid plot scope {plot.get('scope')!r}")
        if plot.get("type") not in PLOT_TYPES:
            report.error("G2.type", pid, f"invalid plot type {plot.get('type')!r}")
        if plot.get("outcome") not in PLOT_OUTCOMES:
            report.error("G2.outcome", pid, f"invalid plot outcome {plot.get('outcome')!r}")
        for ep_id in plot.get("episode_span") or []:
            if episodes and ep_id not in episodes:
                report.error("G7.ep", pid, f"episode_span references unknown episode {ep_id!r}")
        if events and len(events_by_plot.get(pid, [])) < 2:
            report.error("G2", pid, f"plot has {len(events_by_plot.get(pid, []))} event(s); a plot needs at least 2")

        spine = plot.get("spine") or {}
        if not spine:
            report.error("G2.spine", pid, "plot has no spine")
        res = plot.get("resolution_step")
        if res and res not in spine:
            report.error("G2.res", pid, f"resolution_step {res!r} is not a spine key")

        for skey, step in spine.items():
            if events and skey not in bound_steps.get(pid, set()):
                report.error("G2.bind", f"{pid}.spine.{skey}", f"spine step {skey!r} is not discharged by any event")
            for bec in step.get("because", []):
                if ":" not in bec:
                    report.error("G2.because", f"{pid}.spine.{skey}", f"because {bec!r} must be 'pl-XX:stN'")
                    continue
                op, ost = bec.split(":", 1)
                if op not in plots:
                    report.error("G7", f"{pid}.spine.{skey}", f"because references unknown plot {op!r}")
                elif ost not in (plots[op].get("spine") or {}):
                    report.error("G7", f"{pid}.spine.{skey}", f"because references unknown step {ost!r} of {op}")

        for ref in (plot.get("agent") or []) + (plot.get("resistance") or []):
            if ref.startswith("pl-"):
                if ref not in plots:
                    report.error("G7", pid, f"resistance names unknown plot {ref!r}")
            elif entities and ref not in entities:
                report.error("G8", pid, f"names entity {ref!r}, which has no dossier in entities.json")

        for sk in plot.get("covers_synopsis") or []:
            if syn_keys and sk not in syn_keys:
                report.error("G9", pid, f"covers_synopsis names unknown synopsis key {sk!r}")
            covered_syn.add(sk)

    if syn_keys:
        for sk in sorted(syn_keys - covered_syn):
            report.warn("G9.orphan", f"expose.{sk}", "synopsis sentence is not covered by any plot")


# --------------------------------------------------------------------------
# G4, G8, G12, G13, G17, G20, G23, G25, M4 — Entities (t0 W/M/N)
# --------------------------------------------------------------------------

def _check_value_domain(report: Report, where: str, spec: dict, value: Any) -> None:
    kind = spec.get("kind")
    if kind == "scalar" and isinstance(spec.get("range"), list) and len(spec["range"]) == 2:
        lo, hi = spec["range"]
        if isinstance(value, (int, float)) and not (lo <= value <= hi):
            report.error("G20", where, f"value {value} outside declared range [{lo}, {hi}]")
    if kind == "enum" and isinstance(spec.get("domain"), list) and spec["domain"]:
        if value not in spec["domain"]:
            report.error("G20", where, f"value {value!r} outside declared domain {spec['domain']}")
    if kind == "bool" and not isinstance(value, bool):
        report.error("G20", where, f"value {value!r} is not a boolean")


def _check_sentence_decomposition(report: Report, node: Any, pointer: str) -> None:
    if isinstance(node, str):
        if len(node) > MAX_PROFILE_STRING:
            report.error(
                "G13",
                pointer,
                f"prose block of {len(node)} chars inside `profile` (max {MAX_PROFILE_STRING}) — decompose into sentence map",
            )
    elif isinstance(node, dict):
        for k, v in node.items():
            _check_sentence_decomposition(report, v, f"{pointer}/{k}")


def _check_entities(report: Report, entities_doc: dict | None, entities: dict) -> None:
    if not entities_doc:
        return
    if "control" not in entities_doc:
        report.warn("M8.ctrl", "entities.json", "missing top-level `control` block (canon_version, active_branch, admin_edits)")
    for eid, ent in entities.items():
        if ent.get("entity_id") != eid:
            report.error("G8.key", eid, f"entity_id {ent.get('entity_id')!r} != map key")
        if ent.get("type") not in ENTITY_TYPES:
            report.error("G8.type", eid, f"invalid entity type {ent.get('type')!r}")

        declared = ent.get("state_variables") or {}
        state = ent.get("state") or {}
        for name, spec in declared.items():
            if name not in state:
                report.error("G17", f"{eid}.state", f"declared variable {name!r} missing from `state`")
            elif state[name] != spec.get("init"):
                report.error("G17", f"{eid}.state.{name}", f"t0 value {state[name]!r} != declared init {spec.get('init')!r}")
            if spec.get("dimension") not in STATE_DIMENSIONS:
                report.error("G4.dim", f"{eid}.state_variables.{name}", f"unknown dimension {spec.get('dimension')!r}")
            _check_value_domain(report, f"{eid}.state.{name}", spec, state.get(name))
        for name in state:
            if name not in declared:
                report.error("G17", f"{eid}.state", f"{name!r} is in `state` but not declared in state_variables")

        # G12 — no arrays in patchable subtrees
        for subtree_name in ("profile", "relationships", "state", "mind"):
            sub = ent.get(subtree_name)
            if isinstance(sub, dict):
                for ptr in jsonpatch.assert_no_arrays(sub, f"/{eid}/{subtree_name}"):
                    report.error("G12", ptr, "disallowed array inside patchable subtree — use id-keyed object")

        # G13 — sentence-addressable backstory & profile string limit
        profile = ent.get("profile") or {}
        _check_sentence_decomposition(report, profile, f"/{eid}/profile")
        backstory = profile.get("backstory")
        if not isinstance(backstory, dict) or not backstory:
            report.error("G13.backstory", f"{eid}.profile.backstory", "backstory must be non-empty sentence map")
        else:
            for k, item in backstory.items():
                if not isinstance(item, dict) or "text" not in item:
                    report.error("G13.backstory", f"{eid}.profile.backstory.{k}", "entry must be object with `text`")

        for other in ent.get("relationships") or {}:
            if other not in entities:
                report.error("G8", f"{eid}.relationships", f"unknown entity {other!r}")

        # M4 — check mind beliefs structure on characters/creatures
        if ent.get("type") in ("character", "creature"):
            mind = ent.get("mind")
            if not isinstance(mind, dict):
                report.error("M4.mind", eid, "character/creature must carry a `mind` object (MMB-48 Layer M)")
            else:
                for bid, bel in (mind.get("beliefs") or {}).items():
                    _check_belief_record(report, f"{eid}.mind.beliefs.{bid}", eid, bel, entities)


def _check_belief_record(report: Report, where: str, owner: str, bel: Any, entities: dict) -> None:
    if not isinstance(bel, dict):
        report.error("M4.belief", where, "belief entry must be an object")
        return
    if bel.get("holder") != owner:
        report.error("M4.holder", where, f"belief.holder {bel.get('holder')!r} != owning agent {owner!r}")
    npath = bel.get("nested_path")
    if not isinstance(npath, list) or not npath or npath[0] != owner:
        report.error("M4.path", where, f"nested_path {npath!r} must be a non-empty list starting with {owner!r}")
    else:
        for agent_id in npath:
            if entities and agent_id not in entities:
                report.error("M4.agent", where, f"nested_path cites unknown agent {agent_id!r}")
    if bel.get("epistemic_status") not in EPISTEMIC_STATUSES:
        report.error("M4.status", where, f"invalid epistemic_status {bel.get('epistemic_status')!r}")


T0_LEAK_RE = re.compile(
    r"\b(?:"
    r"(?:the|story['’]?s?|season['’]?s?)\s+ending"
    r"|finale"
    r"|climax"
    r"|(?:story|season|final)\s+resolution"
    r"|will\s+(?:die|leave|betray|confess|resign|survive)"
    r"|at\s+the\s+end"
    r"|eventually\s+(?:dies|leaves|betrays|learns|discovers|confesses|falls)"
    r")\b",
    re.IGNORECASE,
)


def _check_t0_leakage(report: Report, entities: dict) -> None:
    for eid, ent in entities.items():
        for ptr, txt in _walk_strings(ent.get("profile") or {}, f"/{eid}/profile"):
            m = T0_LEAK_RE.search(txt)
            if m:
                report.warn("G23", ptr, f"t0 dossier appears to leak outcome ({m.group(0)!r})")


PROMPTONYM_RE = re.compile(
    r"\b(?:"
    r"Elara|Alara|Lyra|Lyraia|Seraphina|Kael|Kaelen|Kade|Cassian|Caspian|"
    r"Varek|Malvorn|Malakor|Silas|Elias|Orion|Zephyr|Veyra|Vespera|Vesper|"
    r"Aria|Nova|Lucien|Alastair|Corvus|Aris|Aureon|Aurelia|Aethel|Vaelen|Xandria|"
    r"Vance|Voss|Thorne|Mercer|Vane|Vale|Blackwell|Sterling|Blackwood|"
    r"Ashford|Hawthorne|Delacroix|Volkov|Ravenwood|Nightshade|Vex"
    r")\b"
)

FANTASY_SLOP_RE = re.compile(
    r"\b(?:"
    r"obsidian|iron\s+spire|duskspire|ravencrest|shadowfen|blackbriar|"
    r"ashen\s+covenant|hollow\s+crown|cinder-?pact|sunken\s+star-?empire|"
    r"ley-?cistern|whispering\s+woods|shattered\s+veil|(?:three|seven)\s+seals"
    r")\b",
    re.IGNORECASE,
)


def _check_anti_cliche(
    report: Report,
    series_root: dict | None,
    season_root: dict | None,
    expose: dict | None,
    plots: dict,
    entities: dict,
) -> None:
    """Silent harness-level G34 detector.

    Runs automatically on every series without requiring any anti-cliché fields
    inside the creative Story Root. Enforces hard errors by default (unless a
    legacy fixture explicitly opts into warn-only mode via allow_legacy_cliches).
    """
    legacy_warn = bool(((series_root or {}).get("style") or {}).get("allow_legacy_cliches", False))
    emit = report.warn if legacy_warn else report.error

    targets: list[tuple[str, Any]] = []
    if series_root:
        targets.append(("/series_root/title", series_root.get("title", "")))
        targets.append(("/series_root/setting", series_root.get("setting", {})))
        targets.append(("/series_root/entity_roster", series_root.get("entity_roster", [])))
    if season_root:
        targets.append(("/season_root/title", season_root.get("title", "")))
        targets.append(("/season_root/entity_roster", season_root.get("entity_roster", [])))
    for eid, ent in entities.items():
        targets.append((f"/{eid}/canonical_name", ent.get("canonical_name", "")))
        targets.append((f"/{eid}/aliases", ent.get("aliases", [])))
        targets.append((f"/{eid}/profile", ent.get("profile", {})))
    for pid, pl in plots.items():
        targets.append((f"/plots/{pid}/title", pl.get("title", "")))
    if expose:
        se = expose.get("season_expose") or {}
        targets.append(("/expose/season_summary_short", se.get("season_summary_short", "")))

    seen: set[tuple[str, str]] = set()
    for base_ptr, obj in targets:
        for sub_ptr, txt in _walk_strings(obj, base_ptr):
            for m in PROMPTONYM_RE.finditer(txt):
                key = (sub_ptr, m.group(0).lower())
                if key not in seen:
                    seen.add(key)
                    emit("G34.promptonym", sub_ptr, f"overused LLM cliché name {m.group(0)!r} — replace with culturally grounded original name")
            for m in FANTASY_SLOP_RE.finditer(txt):
                key = (sub_ptr, m.group(0).lower())
                if key not in seen:
                    seen.add(key)
                    emit("G34.world_slop", sub_ptr, f"overused AI fantasy-slop noun/trope {m.group(0)!r} — replace with grounded concrete material/institution")


def _check_voices(report: Report, entities: dict) -> None:
    sigs: dict[str, list[str]] = {}
    for eid, ent in entities.items():
        if ent.get("type") not in ("character", "creature"):
            continue
        sig = (ent.get("profile") or {}).get("speech_signature")
        if not sig:
            if ent.get("salience") in ("major", "supporting"):
                report.warn("G25", eid, "missing speech_signature for speaking character")
            continue
        key = " | ".join(str(sig.get(k, "")).lower()[:60] for k in ("sentence_shape", "vocabulary_domain", "verbal_tic"))
        sigs.setdefault(key, []).append(eid)
    for key, ids in sigs.items():
        if len(ids) > 1 and key.strip(" |"):
            report.warn("G25.same", ", ".join(ids), "characters share identical speech_signature")


# --------------------------------------------------------------------------
# G1, G3, G4, G10, G16, G27 — Events (with Multi-Episode Cliffhangers)
# --------------------------------------------------------------------------

def _check_events(report: Report, events: dict, plots: dict, entities: dict, episodes: dict) -> None:
    if not events:
        return
    indices: dict[int, str] = {}
    for eid, ev in events.items():
        if ev.get("event_id") != eid:
            report.error("G8.key", eid, "event_id does not match map key")

        idx = (ev.get("story_time") or {}).get("index")
        if idx in indices:
            report.error("G16", eid, f"duplicate story_time.index {idx} (used by {indices[idx]})")
        indices[idx] = eid

        # G1 — exactly one parent plot
        primary_plot = ev.get("primary_plot")
        listed_plots = ev.get("plots") or []
        if not listed_plots or primary_plot not in listed_plots:
            report.error("G1", eid, f"primary_plot {primary_plot!r} must be in plots {listed_plots}")
        for pid in listed_plots:
            if plots and pid not in plots:
                report.error("G7", eid, f"references unknown plot {pid!r}")
        for b in ev.get("plot_bindings") or []:
            pid, step = b.get("plot"), b.get("step")
            if plots and pid not in plots:
                report.error("G7", eid, f"plot_binding unknown plot {pid!r}")
            elif plots and step not in (plots[pid].get("spine") or {}):
                report.error("G7", eid, f"plot_binding unknown step {step!r} of {pid}")
            if pid not in listed_plots:
                report.error("G1.bind", eid, f"binds to plot {pid!r} absent from event.plots")

        # G27 — Episode membership & multi-episode cliffhanger bridge
        ev_eps = ev.get("episodes") or []
        prim_ep = ev.get("primary_episode")
        if not ev_eps:
            report.error("G27", eid, "event must belong to at least one episode in `episodes[]`")
        if prim_ep not in ev_eps:
            report.error("G27.primary", eid, f"primary_episode {prim_ep!r} not in episodes {ev_eps}")
        for ep_id in ev_eps:
            if episodes and ep_id not in episodes:
                report.error("G27.unknown", eid, f"references unknown episode {ep_id!r}")
        if len(ev_eps) > 1:
            cb = ev.get("cliffhanger_bridge")
            if not isinstance(cb, dict) or not cb.get("withheld_outcome"):
                report.error(
                    "G27.bridge",
                    eid,
                    f"multi-episode event spanning {ev_eps} must declare a `cliffhanger_bridge` with `withheld_outcome`",
                )

        # G8 — participants & location
        for ref in (ev.get("participants") or []) + [ev.get("location")]:
            if ref and entities and ref not in entities:
                report.error("G8", eid, f"references unknown entity {ref!r}")

        # G4 — state changes
        changes = ev.get("state_changes") or []
        if not changes:
            report.error("G4", eid, "event declares zero state_changes")
        for i, ch in enumerate(changes):
            where = f"{eid}.state_changes[{i}]"
            if ch.get("layer") not in WMN_LAYERS:
                report.error("M1.layer", where, f"layer must be one of {WMN_LAYERS}")
            if ch.get("magnitude") not in ANCHORED_MAGNITUDES:
                report.error("G4.mag", where, f"magnitude must be one of {ANCHORED_MAGNITUDES}")
            if ch.get("before") == ch.get("after"):
                report.error("G4.noop", where, "before == after (no-op change)")
            target = ch.get("entity")
            if ch.get("layer") == "W" and entities and target:
                ent = entities.get(target)
                if ent is None:
                    report.error("G8", where, f"unknown entity {target!r}")
                elif ch.get("variable") not in (ent.get("state_variables") or {}):
                    report.error("G4", where, f"variable {ch.get('variable')!r} undeclared on {target}")

        # G10 — no direct speech
        if _has_direct_speech(ev.get("action", "")):
            report.error("G10", f"{eid}.action", "contains direct quotation marks; use reported semantics")

    _check_causal_graph(report, events)


def _check_causal_graph(report: Report, events: dict) -> None:
    for eid, ev in events.items():
        for other in ev.get("causes") or []:
            if other not in events:
                report.error("G7", eid, f"causes unknown event {other!r}")
            elif eid not in (events[other].get("caused_by") or []):
                report.error("G3.sym", eid, f"causes {other}, but {other}.caused_by does not list {eid}")
        for other in ev.get("caused_by") or []:
            if other not in events:
                report.error("G7", eid, f"caused_by unknown event {other!r}")
            elif eid not in (events[other].get("causes") or []):
                report.error("G3.sym", eid, f"caused_by {other}, but {other}.causes does not list {eid}")
        if not ev.get("caused_by") and not ev.get("is_root"):
            report.error("G3.root", eid, "has empty caused_by but is_root is false")
        if not ev.get("causes") and not ev.get("is_sink"):
            report.error("G3.sink", eid, "has empty causes but is_sink is false")

        here = (ev.get("story_time") or {}).get("index", 0)
        for other in ev.get("caused_by") or []:
            if other in events:
                there = (events[other].get("story_time") or {}).get("index", 0)
                if there >= here:
                    report.error("G3.time", eid, f"caused_by {other} at story_time {there} >= {here}")

    colour: dict[str, int] = {}

    def visit(node: str, trail: list[str]) -> None:
        colour[node] = 1
        for nxt in (events.get(node, {}).get("causes") or []):
            if nxt not in events:
                continue
            if colour.get(nxt) == 1:
                report.error("G3.cycle", node, f"causal cycle involving {nxt}")
            elif colour.get(nxt, 0) == 0:
                visit(nxt, trail + [nxt])
        colour[node] = 2

    for eid in events:
        if colour.get(eid, 0) == 0:
            visit(eid, [eid])

    if len(events) > 1:
        adj: dict[str, set[str]] = {eid: set() for eid in events}
        for eid, ev in events.items():
            for o in (ev.get("causes") or []) + (ev.get("caused_by") or []):
                if o in adj:
                    adj[eid].add(o)
                    adj[o].add(eid)
        start = next(iter(events))
        seen = {start}
        stack = [start]
        while stack:
            n = stack.pop()
            for nxt in adj[n]:
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append(nxt)
        for eid in events:
            if eid not in seen:
                report.error("G3.orphan", eid, "event is disconnected from the causal graph")


# --------------------------------------------------------------------------
# G6, G7, G8, G10, G14, G16, G18, G28, G31, G33 — Scenes & Concrete Beats
# --------------------------------------------------------------------------

def _check_scenes(
    report: Report,
    scenes: dict,
    events: dict,
    plots: dict,
    entities: dict,
    episodes: dict,
    active_ep_ids: set[str] | None = None,
) -> None:
    if not scenes:
        return
    covered_events: set[str] = set()
    discourse: dict[int, str] = {}
    ep_scene_indices: dict[str, list[int]] = {}

    for sid, sc in scenes.items():
        if sc.get("scene_id") != sid:
            report.error("G8.key", sid, "scene_id does not match map key")

        idx = sc.get("discourse_index")
        if idx in discourse:
            report.error("G16", sid, f"duplicate discourse_index {idx} (used by {discourse[idx]})")
        discourse[idx] = sid

        # G28 — single parent episode aligned with primary_event.episodes
        ep_id = sc.get("episode_id")
        if not ep_id:
            report.error("G28", sid, "scene missing `episode_id`")
        elif episodes and ep_id not in episodes:
            report.error("G28.unknown", sid, f"unknown episode_id {ep_id!r}")
        ep_idx = sc.get("episode_scene_index")
        if isinstance(ep_idx, int) and ep_id:
            ep_scene_indices.setdefault(ep_id, []).append(ep_idx)
        else:
            report.error("G28.idx", sid, "missing integer episode_scene_index")

        if sc.get("branch", "canonical") not in BRANCH_TYPES:
            report.error("M7.branch", sid, f"invalid branch {sc.get('branch')!r}")
        if sc.get("focalization", "camera_objective") not in FOCALIZATIONS:
            report.error("M1.focal", sid, f"invalid focalization {sc.get('focalization')!r}")

        # G6 & G7 — primary_event and primary_plot tree
        pe = sc.get("primary_event")
        listed_ev = sc.get("events") or []
        if pe not in listed_ev:
            report.error("G6", sid, f"primary_event {pe!r} not in events {listed_ev}")
        for ev_id in listed_ev:
            if events and ev_id not in events:
                report.error("G7", sid, f"references unknown event {ev_id!r}")
            covered_events.add(ev_id)
        if events and pe in events:
            if ep_id and ep_id not in (events[pe].get("episodes") or []):
                report.error(
                    "G28.event_ep",
                    sid,
                    f"scene episode_id {ep_id!r} is not in primary_event {pe}'s episodes {events[pe].get('episodes')}",
                )
            if sc.get("primary_plot") != events[pe].get("primary_plot"):
                report.error(
                    "G7.tree",
                    sid,
                    f"primary_plot {sc.get('primary_plot')!r} != {pe}.primary_plot {events[pe].get('primary_plot')!r}",
                )

        present_set = set(sc.get("present") or [])
        for ref in (sc.get("present") or []) + (sc.get("offstage_referenced") or []) + [sc.get("location"), sc.get("pov")]:
            if ref and entities and ref not in entities:
                report.error("G8", sid, f"references unknown entity {ref!r}")

        # G31 — Specimen speaker roster compliance
        spec = sc.get("specimen_exchange") or {}
        for i, line in enumerate(spec.get("lines") or []):
            spk = line.get("speaker")
            if spk and spk not in present_set and not line.get("remote_channel"):
                report.error("G31.specimen", f"{sid}.specimen_exchange.lines[{i}]", f"speaker {spk!r} is not in scene.present")

        # G33 — non-flat trajectories (if declared on scene)
        for cid, traj in (sc.get("trajectories") or {}).items():
            if isinstance(traj, list) and len(traj) >= 2:
                states = [p.get("state") for p in traj if isinstance(p, dict)]
                if states and len(set(states)) == 1:
                    report.error("G33.flat", f"{sid}.trajectories.{cid}", f"flat trajectory: all phases held state {states[0]!r}")

        beats = sc.get("beats") or []
        if not beats:
            report.error("G18", sid, "scene has no beats")
        if not any(b.get("changes") for b in beats):
            report.error("G18", sid, "no beat changes any state; scene does not earn its place")

        last_story_idx = -1
        for beat in beats:
            bno = beat.get("beat")
            bwhere = f"{sid}#b{bno}"
            ev_id = beat.get("event_id")
            if events and ev_id not in events:
                report.error("G7", bwhere, f"beat references unknown event {ev_id!r}")
            elif ev_id not in listed_ev:
                report.error("G6.beat", bwhere, f"beat event {ev_id!r} not listed in scene.events")
            elif events:
                s_idx = (events[ev_id].get("story_time") or {}).get("index", 0)
                if s_idx < last_story_idx:
                    report.error("G14", bwhere, f"beat runs backwards in story time ({s_idx} < {last_story_idx})")
                last_story_idx = max(last_story_idx, s_idx)

            # G31 — beat participants on roster (unless remote_participants explicitly listed)
            remote = set(beat.get("remote_participants") or [])
            for p in beat.get("participants") or []:
                if p not in present_set and p not in remote:
                    report.error("G31.beat", bwhere, f"participant {p!r} is not in scene.present or remote_participants")

            if _has_direct_speech(beat.get("text", "")):
                report.error("G10", bwhere, "beat text contains direct quotation marks; report speech instead")

    for eid, ev in events.items():
        if active_ep_ids is not None and ev.get("primary_episode") not in active_ep_ids:
            continue
        if eid not in covered_events:
            report.error("G6.uncovered", eid, "event is realized by no scene")

    for ep_id, idxs in ep_scene_indices.items():
        if sorted(idxs) != list(range(1, len(idxs) + 1)):
            report.error("G16.ep_scene", ep_id, f"episode_scene_index not contiguous 1..K: {sorted(idxs)}")


# --------------------------------------------------------------------------
# G5, G11, G20, G26 — Fold Continuity & Patch Validity
# --------------------------------------------------------------------------

def _check_state_continuity(
    report: Report,
    entities_doc: dict | None,
    events_doc: dict | None,
    scenes_doc: dict | None,
    entities: dict,
    scenes: dict,
) -> None:
    if not (entities_doc and events_doc and scenes_doc and entities and scenes):
        return
    fres = report.fold or fold_mod.fold(entities_doc, events_doc, scenes_doc)
    for msg in fres.errors:
        report.error("G11", "fold", msg)

    for ref in fres.order:
        before = fres.states_before[ref.key]
        after = fres.states_after[ref.key]
        for i, ch in enumerate(ref.beat.get("changes") or []):
            where = f"{ref.scene_id}#b{ref.beat_no}.changes[{i}]"
            op = ch.get("op") or {}
            path = op.get("path", "")
            kind = op.get("op")

            if kind in ("replace", "remove", "test"):
                if not jsonpatch.exists(before, path):
                    report.error("G5.path", where, f"path {path!r} does not exist before beat")
                else:
                    actual = jsonpatch.resolve(before, path)
                    if actual != ch.get("before"):
                        report.error("G5", where, f"declares before={ch.get('before')!r} at {path}, folded state holds {actual!r}")

            if kind in ("add", "replace", "copy", "move") and jsonpatch.exists(after, path):
                actual_after = jsonpatch.resolve(after, path)
                if actual_after != ch.get("after"):
                    report.error("G5.after", where, f"declares after={ch.get('after')!r}, op wrote {actual_after!r}")

            if ch.get("before") == ch.get("after"):
                report.error("G26.noop", where, "before == after")
            if kind == "replace" and jsonpatch.exists(before, path) and jsonpatch.resolve(before, path) == op.get("value"):
                report.error("G26.identity", where, f"replaces {path} with identical value")

            if ch.get("layer") == "W":
                ent = entities.get(ch.get("entity"), {})
                spec = (ent.get("state_variables") or {}).get(ch.get("variable"))
                if spec and jsonpatch.exists(after, path):
                    _check_value_domain(report, where, spec, jsonpatch.resolve(after, path))

    # Scene entry_states and exit_states must match fold exactly
    for sid, sc in scenes.items():
        for label, declared in (
            ("entry_states", sc.get("entry_states") or {}),
            ("exit_states", sc.get("exit_states") or {}),
        ):
            snap = fres.state_entering_scene(sid) if label == "entry_states" else fres.state_leaving_scene(sid)
            actual = fold_mod.project(snap, declared)
            for eid, vars_map in declared.items():
                for vname, expected in vars_map.items():
                    got = actual.get(eid, {}).get(vname)
                    if got == "__undeclared__":
                        report.error("G4", f"{sid}.{label}.{eid}", f"{vname!r} undeclared on {eid}")
                    elif got != expected:
                        report.error("G5.scene", f"{sid}.{label}.{eid}.{vname}", f"declares {expected!r}, fold yields {got!r}")


# --------------------------------------------------------------------------
# G15 — Event Declarations vs. Beat Realizations
# --------------------------------------------------------------------------

def _check_declaration_vs_realization(
    report: Report,
    events: dict,
    scenes: dict,
    active_ep_ids: set[str] | None = None,
) -> None:
    if not (events and scenes):
        return
    realized: dict[str, set[tuple[str, str]]] = {eid: set() for eid in events}
    for sc in scenes.values():
        for beat in sc.get("beats") or []:
            ev = beat.get("event_id")
            if ev not in realized:
                continue
            for ch in beat.get("changes") or []:
                realized[ev].add((ch.get("entity", ""), ch.get("op", {}).get("path", "")))

    for eid, ev in events.items():
        declared = {(c.get("entity", ""), c.get("path", "")) for c in (ev.get("state_changes") or [])}
        ev_eps = ev.get("episodes") or []
        fully_in_scope = active_ep_ids is None or all(ep in active_ep_ids for ep in ev_eps)
        if fully_in_scope:
            for ent, path in sorted(declared - realized[eid]):
                report.error("G15.unrealized", eid, f"declared change {ent} ({path}) is realized by no beat")
        for ent, path in sorted(realized[eid] - declared):
            report.error("G15.undeclared", eid, f"beat mutates {ent} ({path}), undeclared in event.state_changes")


# --------------------------------------------------------------------------
# M1–M8 — MMB-48 Epistemic, Observability, Latency, Branch & Admin Invariants
# --------------------------------------------------------------------------

def _check_mmb48_invariants(report: Report, entities: dict, events: dict, scenes: dict) -> None:
    fres = report.fold

    for sid, sc in scenes.items():
        branch = sc.get("branch", "canonical")
        present = set(sc.get("present") or [])

        # M6 — dead actor cannot participate in canonical scene
        if branch == "canonical" and fres is not None:
            snap_in = fres.state_entering_scene(sid)
            for eid in present:
                alive = (snap_in.get(eid, {}).get("state") or {}).get("alive")
                if alive is False:
                    report.error("M6.lifecycle", sid, f"actor {eid} has alive=false on entry yet appears in canonical scene")

        for beat in sc.get("beats") or []:
            bwhere = f"{sid}#b{beat.get('beat')}"
            access = beat.get("sensory_access") or {}
            msgs = beat.get("messages_in_flight") or []
            ev_obj = events.get(beat.get("event_id", ""), {})
            ev_obs = ev_obj.get("observability") or {}

            # M3 — async message timestamp ordering (F29)
            read_recipients: set[str] = set()
            for mi, msg in enumerate(msgs):
                mwhere = f"{bwhere}.messages[{mi}]"
                order_fields = [msg.get(k) for k in ("sent_at", "deliver_at", "read_at", "uptake_at") if isinstance(msg.get(k), (int, float))]
                if order_fields != sorted(order_fields):
                    report.error("M3.latency", mwhere, f"message timestamps out of causal order: {order_fields}")
                if msg.get("stage") in ("read", "uptake") and msg.get("recipient"):
                    read_recipients.add(msg["recipient"])

            for ci, ch in enumerate(beat.get("changes") or []):
                cwhere = f"{bwhere}.changes[{ci}]"
                layer = ch.get("layer")
                path = (ch.get("op") or {}).get("path", "")
                ent = ch.get("entity", "")

                # M1 — layer/path consistency & provenance
                if layer not in WMN_LAYERS:
                    report.error("M1.layer", cwhere, f"invalid layer {layer!r}")
                elif layer == "W" and "/mind/" in path:
                    report.error("M1.path", cwhere, f"Layer W patch targets /mind/ path {path!r}")
                elif layer == "M" and "/mind/" not in path:
                    report.error("M1.path", cwhere, f"Layer M patch must target /<entity>/mind/... (got {path!r})")
                elif layer == "N" and not path.startswith("/control/"):
                    report.error("M1.path", cwhere, f"Layer N patch must target /control/... (got {path!r})")

                if layer in ("M", "N") and not ch.get("provenance"):
                    report.error("M1.prov", cwhere, f"Layer {layer} change missing `provenance`")

                # M7 — non-canonical branch isolation (F46)
                if branch in ("dream", "hypothetical", "alternate") and layer == "W":
                    report.error(
                        "M7.branch_leak",
                        cwhere,
                        f"non-canonical {branch!r} scene attempts canonical Layer-W mutation at {path!r} (MMB-48 F46)",
                    )

                # M2 — observability gate for Layer M updates (F07, F08, F13)
                if layer == "M" and ent:
                    b_acc = (access.get(ent) or {}).get("access")
                    e_acc = (ev_obs.get(ent) or {}).get("access")
                    eff_acc = b_acc or e_acc
                    prov = ch.get("provenance") or {}
                    is_admin = prov.get("source_agent") == "administrator"
                    if eff_acc == "none" and ent not in read_recipients and not is_admin:
                        report.error(
                            "M2.omniscience",
                            cwhere,
                            f"Layer-M update on {ent} ({path}) while observability is 'none' and no read message/admin edit exists (MMB-48 F07/F08/F13)",
                        )
                    if eff_acc and eff_acc not in ACCESS_LEVELS:
                        report.error("M2.enum", cwhere, f"invalid sensory_access level {eff_acc!r}")

                # M4 — belief patch integrity
                if layer == "M" and "/mind/beliefs/" in path and isinstance(ch.get("after"), dict) and path.count("/") == 4:
                    _check_belief_record(report, cwhere, ent, ch["after"], entities)

                # M8 — admin edit metadata
                if layer == "N" and "/control/admin_edits/" in path and isinstance(ch.get("after"), dict):
                    val = ch["after"]
                    for req in ("effective_time", "prospective_or_retroactive", "notify_agents"):
                        if req not in val:
                            report.error("M8.admin", cwhere, f"admin edit missing required field {req!r}")


# --------------------------------------------------------------------------
# G22, G24, G19, G21 — Physical Continuity, Theatre, Budgets, Prose
# --------------------------------------------------------------------------

def _check_continuity_facts(report: Report, scenes: dict) -> None:
    ordered = sorted(scenes, key=lambda s: scenes[s].get("discourse_index", 0))
    for sid in ordered:
        facts = scenes[sid].get("continuity_facts") or {}
        # M5 / G22.custody — exclusive object custody
        holders: dict[str, str] = {}
        for eid, fact in facts.items():
            if not isinstance(fact, dict):
                continue
            for obj in fact.get("holding") or []:
                if obj in holders:
                    report.error("M5.custody", sid, f"exclusive object {obj!r} held by both {holders[obj]} and {eid} (MMB-48 F28/F38)")
                holders[obj] = eid

    for prev_id, next_id in zip(ordered, ordered[1:]):
        prev_sc, next_sc = scenes[prev_id], scenes[next_id]
        prev_facts = prev_sc.get("continuity_facts") or {}
        entry_present = set(next_sc.get("present") or [])
        same_time = (prev_sc.get("story_time_label") or "") == (next_sc.get("story_time_label") or "")
        for eid, fact in prev_facts.items():
            if not isinstance(fact, dict):
                continue
            if same_time and fact.get("conscious") in ("asleep", "unconscious") and eid in entry_present:
                report.error("G22.wake", f"{prev_id}->{next_id}", f"{eid} is {fact['conscious']} at end of {prev_id} yet active at same time in {next_id}")


def _check_theatre(report: Report, scenes: dict) -> None:
    if not scenes:
        return
    bad = [s for s in scenes.values() if (s.get("someone_behaves_badly") or {}).get("what")]
    if len(bad) / len(scenes) < 0.2:
        report.warn("G24", "scenes", f"only {len(bad)}/{len(scenes)} scenes have someone_behaves_badly (target >=20%)")


def _check_budgets(
    report: Report,
    season_root: dict | None,
    expose: dict | None,
    events: dict,
    scenes: dict,
) -> None:
    for sid, sc in scenes.items():
        if sc.get("tension_in") == sc.get("tension_out"):
            report.warn("G19.tension", sid, "tension_in == tension_out; scene does not move tension")


def _check_prose(report: Report, scenes: dict, prose: dict[str, str]) -> None:
    if not prose:
        return
    for sid in scenes:
        if sid not in prose:
            report.warn("G21", sid, "scene has no prose leaf")
    for sid in prose:
        if sid not in scenes:
            report.error("G21", sid, "prose file exists for undefined scene_id")
