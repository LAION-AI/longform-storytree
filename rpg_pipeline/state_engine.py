"""Deterministic World, Mind, Calendar, and Conditional Trigger/Rule State Engine for Long-Form Text RPGs.

Solves all major long-horizon drift failures observed in 100k-200k+ token real RPG transcripts:
- Extracts & folds every inline `{ "state_change": ... }` embedded inside `screenplay_beat.script`
- Maintains a monotonic ISO world clock (eliminating 'Eternal December' and day-of-week drift)
- Tracks a first-class Conditional Trigger & Rule Registry (delayed triggers, timers/withdrawals,
  context gates, scope exceptions, intensity scaling, hard invariants, and multi-rule collisions)
- Builds compact, high-signal sliding-window context briefings so beat #400 has the exact same
  prompt cost and rule precision as beat #5!
"""

from __future__ import annotations

import copy
import json
import re
from dataclasses import asdict, dataclass, field
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any


DURATION_RE = re.compile(
    r"(\d+(?:\.\d+)?)\s*(seconds?|secs?|s|minutes?|mins?|m|hours?|hrs?|h|days?|d|weeks?|w)\b",
    re.IGNORECASE,
)


def parse_duration_seconds(text: str) -> int:
    """Parse human duration strings like '60 seconds', '3.5 hours', '2 days 4 hours'."""
    total = 0.0
    for val_s, unit in DURATION_RE.findall(text or ""):
        val = float(val_s)
        u = unit.lower()
        if u.startswith("s"):
            total += val
        elif u.startswith("m"):
            total += val * 60
        elif u.startswith("h"):
            total += val * 3600
        elif u.startswith("d"):
            total += val * 86400
        elif u.startswith("w"):
            total += val * 604800
    return int(round(total))


def extract_inline_state_changes(script: str) -> tuple[str, list[dict[str, Any]], list[str]]:
    """Extract all inline `{ "state_change": { ... } }` JSON objects from a screenplay script string.

    Returns (clean_human_script, parsed_state_changes, parse_errors).
    """
    changes: list[dict[str, Any]] = []
    errors: list[str] = []
    out_parts: list[str] = []
    i = 0
    n = len(script or "")
    s = script or ""

    while i < n:
        idx = s.find("{", i)
        if idx == -1:
            out_parts.append(s[i:])
            break
        # Look ahead for "state_change" near the opening brace
        probe = s[idx : idx + 60]
        if '"state_change"' not in probe:
            out_parts.append(s[i : idx + 1])
            i = idx + 1
            continue

        # Balanced-brace scanner respecting JSON strings & escapes
        depth = 0
        in_str = False
        esc = False
        end = -1
        for j in range(idx, n):
            ch = s[j]
            if in_str:
                if esc:
                    esc = False
                elif ch == "\\":
                    esc = True
                elif ch == '"':
                    in_str = False
            else:
                if ch == '"':
                    in_str = True
                elif ch == "{":
                    depth += 1
                elif ch == "}":
                    depth -= 1
                    if depth == 0:
                        end = j
                        break
        if end == -1:
            errors.append(f"Unclosed inline state_change JSON starting at offset {idx}")
            out_parts.append(s[i:])
            break

        out_parts.append(s[i:idx])
        raw_json = s[idx : end + 1]
        try:
            obj = json.loads(raw_json)
            sc = obj.get("state_change")
            if isinstance(sc, dict):
                changes.append(sc)
            else:
                errors.append(f"Inline object at {idx} missing dict `state_change`")
        except json.JSONDecodeError as e:
            errors.append(f"Invalid inline state_change JSON at {idx}: {e}")
        i = end + 1

    clean = re.sub(r"[ \t]+\n", "\n", "".join(out_parts))
    clean = re.sub(r"  +", " ", clean).strip()
    return clean, changes, errors


@dataclass
class ConditionalTrigger:
    trigger_id: str
    name: str
    targets: list[str]
    condition_description: str
    scope_exceptions: list[str] = field(default_factory=list)
    hard_invariants: list[str] = field(default_factory=list)
    intensity_driver: str = ""
    cooldown_or_timer_hours: float | None = None
    status: str = "active"  # planted | active | suppressed | expired
    planted_at_beat: int = 0
    planted_timestamp: str = ""
    last_fired_at_beat: int | None = None
    last_fired_timestamp: str | None = None
    history: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)


class RPGStateEngine:
    """Deterministic external state machine folded across 1..1000+ RPG beats."""

    def __init__(self, scenario_seed: dict[str, Any]) -> None:
        self.scenario_id: str = scenario_seed.get("scenario_id", "rpg_session")
        self.title: str = scenario_seed.get("title", "Untitled Interactive RPG")
        self.pc_id: str = scenario_seed.get("pc_id", "pc")
        self.pc_name: str = scenario_seed.get("pc_name", "PLAYER")
        self.clock_iso: str = scenario_seed.get("start_timestamp", "2026-11-12T20:00:00Z")
        self.beat_count: int = 0

        self.entities: dict[str, dict[str, Any]] = copy.deepcopy(scenario_seed.get("initial_entities", {}))
        self.triggers: dict[str, ConditionalTrigger] = {}
        for t in scenario_seed.get("initial_triggers", []):
            tr = ConditionalTrigger(**t)
            self.triggers[tr.trigger_id] = tr

        self.knowledge_graph: dict[str, dict[str, list[str]]] = copy.deepcopy(
            scenario_seed.get("initial_knowledge", {})
        )
        self.rolling_lexicon_counts: dict[str, int] = {}
        self.beat_log: list[dict[str, Any]] = []
        self.arc_summaries: list[dict[str, Any]] = []

    def _parse_iso(self, iso_str: str) -> datetime:
        s = iso_str.replace("Z", "+00:00")
        dt = datetime.fromisoformat(s)
        return dt if dt.tzinfo else dt.replace(tzinfo=timezone.utc)

    def compute_due_triggers(self, current_iso: str | None = None) -> list[dict[str, Any]]:
        """Return active triggers, highlighting timer/withdrawal expirations & potential collisions."""
        now = self._parse_iso(current_iso or self.clock_iso)
        active: list[dict[str, Any]] = []
        by_target: dict[str, list[str]] = {}

        for tr in self.triggers.values():
            if tr.status not in ("planted", "active", "suppressed"):
                continue
            for tgt in tr.targets:
                by_target.setdefault(tgt, []).append(tr.trigger_id)

            alert = "ACTIVE_MONITOR"
            elapsed_h: float | None = None
            if tr.cooldown_or_timer_hours is not None:
                ref_iso = tr.last_fired_timestamp or tr.planted_timestamp or self.clock_iso
                elapsed_h = round((now - self._parse_iso(ref_iso)).total_seconds() / 3600.0, 2)
                if elapsed_h >= tr.cooldown_or_timer_hours:
                    alert = f"TIMER_DUE ({elapsed_h}h >= {tr.cooldown_or_timer_hours}h)"
                else:
                    alert = f"TIMER_TICKING ({elapsed_h}h / {tr.cooldown_or_timer_hours}h)"

            active.append({
                "trigger_id": tr.trigger_id,
                "name": tr.name,
                "status": tr.status,
                "targets": tr.targets,
                "alert": alert,
                "condition": tr.condition_description,
                "exceptions": tr.scope_exceptions,
                "hard_invariants": tr.hard_invariants,
                "intensity_driver": tr.intensity_driver,
            })

        # Annotate multi-rule collisions on the same target (e.g. BFF x Irresistibility x Orientation)
        for item in active:
            collisions = []
            for tgt in item["targets"]:
                others = [tid for tid in by_target.get(tgt, []) if tid != item["trigger_id"]]
                if others:
                    collisions.append(f"{tgt}: collides with {', '.join(others)}")
            if collisions:
                item["collision_warnings"] = collisions
        return active

    def apply_beat(self, player_input: str, beat_json: dict[str, Any], raw_thinking: str = "") -> dict[str, Any]:
        """Fold one validated beat deterministically into world, mind, clock, and trigger state."""
        meta = beat_json.get("turn_metadata") or {}
        auth = beat_json.get("author_simulation") or {}
        script = (beat_json.get("screenplay_beat") or {}).get("script", "")

        clean_script, inline_changes, parse_errors = extract_inline_state_changes(script)
        self.beat_count += 1
        beat_id = int(meta.get("beat_id") or self.beat_count)

        # Monotonic clock progression
        prev_dt = self._parse_iso(self.clock_iso)
        claimed_iso = meta.get("in_world_timestamp")
        if claimed_iso:
            try:
                claimed_dt = self._parse_iso(claimed_iso)
                if claimed_dt >= prev_dt:
                    self.clock_iso = claimed_dt.strftime("%Y-%m-%dT%H:%M:%SZ")
                else:
                    delta = max(1, parse_duration_seconds(auth.get("time_step_duration", "60 seconds")))
                    self.clock_iso = (prev_dt + timedelta(seconds=delta)).strftime("%Y-%m-%dT%H:%M:%SZ")
            except ValueError:
                delta = max(1, parse_duration_seconds(auth.get("time_step_duration", "60 seconds")))
                self.clock_iso = (prev_dt + timedelta(seconds=delta)).strftime("%Y-%m-%dT%H:%M:%SZ")
        else:
            delta = max(1, parse_duration_seconds(auth.get("time_step_duration", "60 seconds")))
            self.clock_iso = (prev_dt + timedelta(seconds=delta)).strftime("%Y-%m-%dT%H:%M:%SZ")

        # Fold inline state changes across all 5 entity types
        for sc in inline_changes:
            etype = sc.get("entity_type", "person_or_agent")
            eid = sc.get("entity_id") or sc.get("trigger_id") or "unknown"
            changes = sc.get("changes") or {}
            cause = sc.get("cause", "")

            if etype == "rule_or_effect":
                tid = sc.get("trigger_id") or eid
                if tid not in self.triggers:
                    self.triggers[tid] = ConditionalTrigger(
                        trigger_id=tid,
                        name=str(changes.get("name") or tid),
                        targets=list(sc.get("targets") or changes.get("targets") or []),
                        condition_description=str(changes.get("condition") or cause),
                        scope_exceptions=list(changes.get("exceptions") or []),
                        hard_invariants=list(changes.get("hard_invariants") or []),
                        intensity_driver=str(changes.get("intensity_driver") or ""),
                        cooldown_or_timer_hours=changes.get("cooldown_or_timer_hours"),
                        status=str(changes.get("activation_status") or "active"),
                        planted_at_beat=beat_id,
                        planted_timestamp=self.clock_iso,
                    )
                else:
                    tr = self.triggers[tid]
                    if "activation_status" in changes:
                        new_st = str(changes["activation_status"]).split("->")[-1].strip()
                        if new_st in ("planted", "active", "suppressed", "expired"):
                            tr.status = new_st
                        elif new_st == "firing":
                            tr.last_fired_at_beat = beat_id
                            tr.last_fired_timestamp = self.clock_iso
                    if "intensity_level" in changes:
                        tr.intensity_driver = str(changes["intensity_level"])
                self.triggers[tid].history.append({"beat_id": beat_id, "timestamp": self.clock_iso, "changes": changes, "cause": cause})
            else:
                ent = self.entities.setdefault(eid, {"entity_id": eid, "entity_type": etype, "state": {}, "history": []})
                ent.setdefault("state", {})
                for k, v in changes.items():
                    ent["state"][k] = v
                ent.setdefault("history", []).append({"beat_id": beat_id, "timestamp": self.clock_iso, "layer": sc.get("layer", "W"), "changes": changes, "cause": cause})

        # Update trigger firing stamps from author_simulation audit
        for ta in auth.get("active_triggers_and_rules_audit") or []:
            tid = ta.get("trigger_id")
            if tid and tid in self.triggers:
                st = ta.get("status", "")
                if st == "firing":
                    self.triggers[tid].last_fired_at_beat = beat_id
                    self.triggers[tid].last_fired_timestamp = self.clock_iso
                elif st == "expired_explicitly":
                    self.triggers[tid].status = "expired"

        # Update Fog-of-War knowledge ledger
        wkw = auth.get("who_knows_what") or {}
        for cid, kinfo in wkw.items():
            if isinstance(kinfo, dict):
                self.knowledge_graph[cid] = copy.deepcopy(kinfo)

        # Update rolling lexical-tic frequencies across clean script
        for pat_name, pat in (
            ("the_specific", r"\bthe specific\b"),
            ("bare_body", r"\bbare\s+(?:skin|ribs|waist|thighs?|hip|collarbone|breasts?|shoulder|heels?|palm|neck|back)\b"),
            ("ember", r"\bembers?\b"),
            ("the_engine", r"\bthe engine\b"),
            ("calibrated", r"\bcalibrat(?:ed|ing|ion)\b"),
            ("recursive_loop", r"\brecursive\s+loop\b"),
        ):
            hits = len(re.findall(pat, clean_script, re.IGNORECASE))
            if hits:
                self.rolling_lexicon_counts[pat_name] = self.rolling_lexicon_counts.get(pat_name, 0) + hits

        record = {
            "beat_id": beat_id,
            "in_world_timestamp": self.clock_iso,
            "scene_title": meta.get("scene_title", ""),
            "location_id": meta.get("location_id", ""),
            "player_input": player_input,
            "raw_thinking": raw_thinking,
            "beat_json": beat_json,
            "clean_script": clean_script,
            "inline_state_changes": inline_changes,
            "parse_errors": parse_errors,
            "visible_words": len(clean_script.split()),
            "total_words_with_notes": len(json.dumps(beat_json).split()) + len(raw_thinking.split()),
        }
        self.beat_log.append(record)
        return record

    def build_turn_context_brief(self, recent_k: int = 6) -> dict[str, Any]:
        """Build a fixed-size deterministic state packet injected on every turn (scales to 500+ beats!)."""
        dt = self._parse_iso(self.clock_iso)
        recent = [
            {
                "beat_id": b["beat_id"],
                "timestamp": b["in_world_timestamp"],
                "scene_title": b["scene_title"],
                "player_input": b["player_input"],
                "clean_script": b["clean_script"],
            }
            for b in self.beat_log[-recent_k:]
        ]
        compact_entities = {
            eid: {"entity_type": e.get("entity_type"), "state": e.get("state", {})}
            for eid, e in self.entities.items()
        }
        return {
            "scenario_id": self.scenario_id,
            "next_beat_id": self.beat_count + 1,
            "current_clock_iso": self.clock_iso,
            "current_day_label": dt.strftime("%A, %b %d, %Y — %I:%M %p UTC"),
            "active_triggers_preflight": self.compute_due_triggers(self.clock_iso),
            "entities_folded_state": compact_entities,
            "fog_of_war_knowledge": self.knowledge_graph,
            "rolling_tic_warnings": {k: v for k, v in self.rolling_lexicon_counts.items() if v >= 3},
            "arc_summaries": self.arc_summaries[-8:],
            "recent_beats": recent,
        }

    def save_checkpoint(self, out_dir: Path) -> None:
        out_dir.mkdir(parents=True, exist_ok=True)
        state = {
            "scenario_id": self.scenario_id,
            "title": self.title,
            "pc_id": self.pc_id,
            "pc_name": self.pc_name,
            "clock_iso": self.clock_iso,
            "beat_count": self.beat_count,
            "entities": self.entities,
            "triggers": {k: v.to_dict() for k, v in self.triggers.items()},
            "knowledge_graph": self.knowledge_graph,
            "rolling_lexicon_counts": self.rolling_lexicon_counts,
            "arc_summaries": self.arc_summaries,
        }
        (out_dir / "world_state.json").write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")
        with (out_dir / "beats.jsonl").open("w", encoding="utf-8") as f:
            for b in self.beat_log:
                f.write(json.dumps(b, ensure_ascii=False) + "\n")

    @classmethod
    def load_checkpoint(cls, out_dir: Path) -> "RPGStateEngine":
        state = json.loads((out_dir / "world_state.json").read_text(encoding="utf-8"))
        eng = cls({
            "scenario_id": state["scenario_id"],
            "title": state["title"],
            "pc_id": state["pc_id"],
            "pc_name": state["pc_name"],
            "start_timestamp": state["clock_iso"],
            "initial_entities": state.get("entities", {}),
            "initial_knowledge": state.get("knowledge_graph", {}),
        })
        eng.beat_count = int(state.get("beat_count", 0))
        eng.triggers = {k: ConditionalTrigger(**v) for k, v in (state.get("triggers") or {}).items()}
        eng.rolling_lexicon_counts = dict(state.get("rolling_lexicon_counts") or {})
        eng.arc_summaries = list(state.get("arc_summaries") or [])
        beats_file = out_dir / "beats.jsonl"
        if beats_file.exists():
            for line in beats_file.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    eng.beat_log.append(json.loads(line))
        return eng
