"""Deterministic W / M / N state fold across beats, scenes, episodes, and seasons.

State at any point T is NEVER remembered by prose — it is mechanically computed:

    state(T) = apply(t0_state, concat(beat.ops for canonical beats before T))

The folded root document has structure:
    {
      "control": { "canon_version": 1, "active_branch": "canonical", "admin_edits": {} },
      "ch-01":   { ...full entity dossier including `state` (W) and `mind` (M)... },
      "ob-01":   { ... },
      ...
    }

Canonical fold order:
    (event.story_time.index, scene.discourse_index, beat.beat)

Non-canonical branch scenes (`dream`, `hypothetical`, `alternate`) do NOT fold
Layer-W canonical mutations into the canonical state (enforced by validate.py M7),
though a character's canonical *experience* of dreaming (`M` layer memory/affect)
may still fold if explicitly tagged as Layer M.
"""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import Any

from . import jsonpatch


@dataclass
class BeatRef:
    scene_id: str
    episode_id: str
    event_id: str
    beat_no: int
    discourse_index: int
    story_index: int
    branch: str
    beat: dict

    @property
    def key(self) -> str:
        return f"{self.scene_id}#b{self.beat_no}"

    @property
    def ops(self) -> list[dict]:
        return [c["op"] for c in self.beat.get("changes", []) if "op" in c]


@dataclass
class Fold:
    state_t0: dict
    order: list[BeatRef]
    states_before: dict[str, dict] = field(default_factory=dict)
    states_after: dict[str, dict] = field(default_factory=dict)
    errors: list[str] = field(default_factory=list)
    final: dict = field(default_factory=dict)

    # -- derived patch views -------------------------------------------------

    def event_patch(self, event_id: str) -> list[dict]:
        ops: list[dict] = []
        for ref in self.order:
            if ref.event_id == event_id:
                ops.extend(ref.ops)
        return ops

    def scene_patch(self, scene_id: str) -> list[dict]:
        ops: list[dict] = []
        for ref in sorted((r for r in self.order if r.scene_id == scene_id), key=lambda r: r.beat_no):
            ops.extend(ref.ops)
        return ops

    def episode_patch(self, episode_id: str) -> list[dict]:
        ops: list[dict] = []
        for ref in self.order:
            if ref.episode_id == episode_id:
                ops.extend(ref.ops)
        return ops

    # -- point-in-time queries -----------------------------------------------

    def state_before_beat(self, scene_id: str, beat_no: int) -> dict:
        return self.states_before.get(f"{scene_id}#b{beat_no}", self.state_t0)

    def state_after_beat(self, scene_id: str, beat_no: int) -> dict:
        return self.states_after.get(f"{scene_id}#b{beat_no}", self.state_t0)

    def state_entering_scene(self, scene_id: str) -> dict:
        refs = [r for r in self.order if r.scene_id == scene_id]
        if not refs:
            return self.state_t0
        first = min(refs, key=lambda r: r.beat_no)
        return self.states_before[first.key]

    def state_leaving_scene(self, scene_id: str) -> dict:
        refs = [r for r in self.order if r.scene_id == scene_id]
        if not refs:
            return self.state_t0
        last = max(refs, key=lambda r: r.beat_no)
        return self.states_after[last.key]

    def state_after_event(self, event_id: str) -> dict:
        refs = [r for r in self.order if r.event_id == event_id]
        if not refs:
            return self.state_t0
        return self.states_after[refs[-1].key]

    def state_after_episode(self, episode_id: str) -> dict:
        refs = [r for r in self.order if r.episode_id == episode_id]
        if not refs:
            return self.state_t0
        return self.states_after[refs[-1].key]

    def state_at(self, marker: str) -> dict:
        """Resolve 't0', 'end', 'ep-01', 'ev-003', 'sc-002', or 'sc-002#b1'."""
        if marker in ("t0", "start", ""):
            return self.state_t0
        if marker in ("end", "final"):
            return self.final
        if "#b" in marker:
            scene_id, beat = marker.split("#b", 1)
            return self.state_after_beat(scene_id, int(beat))
        if marker.startswith("ep-") or marker.startswith("bk-"):
            return self.state_after_episode(marker)
        if marker.startswith("ev-"):
            return self.state_after_event(marker)
        if marker.startswith("sc-"):
            return self.state_leaving_scene(marker)
        raise KeyError(f"cannot resolve time marker {marker!r}")

    def entity_history(self, entity_id: str) -> list[dict]:
        prefix = f"/{entity_id}/"
        out: list[dict] = []
        for ref in self.order:
            for ch in ref.beat.get("changes", []):
                path = ch.get("op", {}).get("path", "")
                if path.startswith(prefix):
                    out.append({
                        "episode": ref.episode_id,
                        "scene": ref.scene_id,
                        "beat": ref.beat_no,
                        "event": ref.event_id,
                        "story_index": ref.story_index,
                        "layer": ch.get("layer", "W"),
                        "path": path,
                        "variable": ch.get("variable"),
                        "dimension": ch.get("dimension"),
                        "before": ch.get("before"),
                        "after": ch.get("after"),
                        "magnitude": ch.get("magnitude"),
                        "provenance": ch.get("provenance"),
                    })
        return out


def initial_state_t0(entities_doc: dict) -> dict:
    """Build the unified foldable W/M/N root state from entities.json."""
    root = copy.deepcopy(entities_doc.get("entities", {}))
    root["control"] = copy.deepcopy(
        entities_doc.get(
            "control",
            {"canon_version": 1, "active_branch": "canonical", "admin_edits": {}},
        )
    )
    return root


def beat_order(events_doc: dict, scenes_doc: dict) -> list[BeatRef]:
    events = events_doc.get("events", {})
    scenes = scenes_doc.get("scenes", {})
    refs: list[BeatRef] = []
    for scene_id, scene in scenes.items():
        discourse = scene.get("discourse_index", 0)
        ep_id = scene.get("episode_id", "")
        branch = scene.get("branch", "canonical")
        for beat in scene.get("beats", []):
            ev_id = beat.get("event_id", "")
            ev = events.get(ev_id, {})
            story_idx = ev.get("story_time", {}).get("index", 10**6)
            refs.append(
                BeatRef(
                    scene_id=scene_id,
                    episode_id=ep_id,
                    event_id=ev_id,
                    beat_no=beat.get("beat", 0),
                    discourse_index=discourse,
                    story_index=story_idx,
                    branch=branch,
                    beat=beat,
                )
            )
    refs.sort(key=lambda r: (r.story_index, r.discourse_index, r.beat_no))
    return refs


def fold(entities_doc: dict, events_doc: dict, scenes_doc: dict) -> Fold:
    """Replay every beat over the t0 W/M/N state, checkpointing before/after each beat."""
    start = initial_state_t0(entities_doc)
    result = Fold(state_t0=copy.deepcopy(start), order=beat_order(events_doc, scenes_doc))
    current = start
    for ref in result.order:
        result.states_before[ref.key] = copy.deepcopy(current)
        try:
            current = jsonpatch.apply_patch(current, ref.ops, lenient=False)
        except jsonpatch.JsonPatchError as exc:
            result.errors.append(f"{ref.key} ({ref.event_id}): patch failed — {exc}")
        result.states_after[ref.key] = copy.deepcopy(current)
    result.final = current
    return result


def project(world: dict, declared: dict) -> dict:
    """Extract {entity_id: {var_or_dotpath: value}} from a folded W/M/N snapshot."""
    out: dict[str, dict] = {}
    for entity_id, variables in declared.items():
        entity = world.get(entity_id)
        if entity is None:
            out[entity_id] = {"__missing_entity__": True}
            continue
        row: dict[str, Any] = {}
        for name in variables:
            state = entity.get("state", {})
            if name in state:
                row[name] = state[name]
            else:
                ptr = "/" + name.replace(".", "/")
                if jsonpatch.exists(entity, ptr):
                    row[name] = jsonpatch.resolve(entity, ptr)
                else:
                    row[name] = "__undeclared__"
        out[entity_id] = row
    return out


def export_season_carryover(
    entities_doc: dict,
    events_doc: dict,
    scenes_doc: dict,
    next_season_id: str,
) -> dict:
    """Deterministically export Season N terminal W/M/N state as Season N+1 t0 entities.json.

    Updates each entity's `state_variables[*].init` to match its folded terminal
    `state[*]` so G17 holds cleanly on Season N+1 t0 while preserving full
    backstory, mind, beliefs, commitments, and control history!
    """
    folded = fold(entities_doc, events_doc, scenes_doc)
    if folded.errors:
        raise ValueError(f"cannot export carryover from invalid fold: {folded.errors[:3]}")
    final = copy.deepcopy(folded.final)
    control = final.pop("control", {"canon_version": 1, "active_branch": "canonical", "admin_edits": {}})
    for eid, ent in final.items():
        sv = ent.get("state_variables", {})
        st = ent.get("state", {})
        for var_name, spec in sv.items():
            if var_name in st:
                spec["init"] = copy.deepcopy(st[var_name])
    return {
        "season_id": next_season_id,
        "carried_over_from": entities_doc.get("season_id"),
        "control": control,
        "entities": final,
    }
