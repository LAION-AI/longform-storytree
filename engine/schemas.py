"""Closed vocabularies and structural specs for Long-Form StoryTree."""

from __future__ import annotations

MEDIUMS = ("screenplay_hbo", "novel_series")

SERIALIZATION_MODES = ("serialized", "episodic", "hybrid")

STATE_DIMENSIONS = (
    "physiological",
    "emotional",
    "epistemic",
    "psychological",
    "social",
    "material",
    "spatial",
    "legal",
    "reputational",
    "world",
    "magical",
    "technological",
    "political",
)

PLOT_SCOPES = (
    "series_arc",
    "season_arc",
    "multi_episode_arc",
    "episode_a",
    "episode_b",
    "episode_c",
)

PLOT_TYPES = (
    "external_main",
    "relationship",
    "growth_internal",
    "antagonist",
    "investigation",
    "intrigue",
    "survival",
    "institutional",
    "epochal",
    "thematic",
    "rivalry",
    "mentor",
    "descent_tragic",
    "frame_recursive",
)

PLOT_OUTCOMES = (
    "success",
    "partial_success",
    "failure",
    "transformation_of_goal",
    "deferred_to_next_season",
)

ENTITY_TYPES = ("character", "creature", "location", "object", "group", "concept")

SALIENCE = ("major", "supporting", "minor", "mentioned")

SYNOPSIS_FUNCTIONS = (
    "initial_situation",
    "disturbance",
    "goal",
    "stakes",
    "obstacle",
    "turn",
    "climax",
    "resolution",
    "cost",
    "subplot",
    "theme",
    "cliffhanger",
)

DRAMA_LENSES = (
    "three_act",
    "five_act",
    "eight_sequence",
    "pod_serialized",
    "parallel_ensemble",
    "episodic_with_arc",
    "episodic",
    "archplot",
    "miniplot",
    "antiplot",
    "kishotenketsu",
    "framed",
    "nonlinear",
    "ambiguous",
)

ANCHOR_KINDS = (
    "opening_situation",
    "hook",
    "cold_open",
    "inciting_incident",
    "debate_or_refusal",
    "commitment_threshold",
    "act_break",
    "first_trial",
    "progressive_complication",
    "pinch_point",
    "midpoint",
    "reversal",
    "recognition",
    "reframing_reveal",
    "all_is_lost",
    "crisis",
    "climax",
    "false_ending",
    "denouement",
    "kiss_off",
    "button",
    "cliffhanger",
)

THROUGHLINE_TYPES = (
    "objective_story",
    "main_character",
    "impact_character",
    "relationship",
    "society",
)

BEAT_TYPES = (
    "action",
    "reaction",
    "dialogue",
    "discovery",
    "decision",
    "revelation",
    "reversal",
    "conflict",
    "transition",
    "reflection",
)

NARRATIVE_MODES = ("scene", "summary", "reflection", "frame")

BRANCH_TYPES = ("canonical", "flashback", "dream", "hypothetical", "alternate")

FOCALIZATIONS = (
    "camera_objective",
    "third_limited",
    "third_omniscient",
    "first_person",
)

ANCHORED_MAGNITUDES = (10, 25, 50, 75, 100)

WMN_LAYERS = ("W", "M", "N")

EPISTEMIC_STATUSES = (
    "true_belief",
    "false_belief",
    "unknown",
    "contested",
    "uncertain",
)

ACCESS_LEVELS = ("full", "partial", "none")

MMB48_STATUSES = (
    "VALID",
    "VALID_WORLD_MISUNDERSTANDING",
    "VALID_WORLDBUILDING_ACTION",
    "GENERATOR_FAILURE",
    "AUTHORIZED_WORLD_CHANGE",
    "UNDERDETERMINED",
)

MMB48_IDS = tuple(f"F{i:02d}" for i in range(1, 49))
