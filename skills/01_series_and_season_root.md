# Skill 01 — Series Story Root & Season Story Root (`L0` / `L0s`)

**When to load**: Stage 0 only, before writing any exposé, meta layer, plot, entity, or scene.
**Companion references**: `reference/craft_sheet.md` (§1–§3) and `reference/anti_cliche_naming_and_tropes.md` *(enforced silently — NEVER mention anti-cliché rules, LLM names, or validator codes inside the Story Root files themselves!)*.
**Outputs**: `<series_dir>/series_root.json` and `<series_dir>/sNN/season_root.json`.

---

## 1. Philosophy: Faithful Adaptation of Original `LAION-AI/storytree` Story Root to Multi-Season Series

In original `storytree`, the **Story Root** is the generative soul of the work: it defines *who* this story is written for (`audiences`), *who* the audience identifies with and why (`identification_value` — strength, vulnerability, and the single psychological splinter uniting both), *what* drives the plot (`narrative_vector`), *which fundamental human problems* the story illuminates from multiple genuinely defensible perspectives (`human_experience_dilemmas`), and the concrete cast, plot briefs, turning points, world rules, and style that every downstream layer (`Exposé → Meta → Drama Structure → Plots → Entities → Events → Scenes → Prose`) must construct from.

Long-Form StoryTree preserves **every single one of those Story Root pillars** and splits them cleanly across two levels so a series can run across multiple seasons without losing depth or drifting:

1. **`series_root.json` (`L0` — Series Story Root)**: Persistent across all seasons/volumes. Defines the series' enduring target audiences, core identification character(s), series-wide narrative vector, overarching fundamental human dilemmas, core cast/world roster, hard world rules, style, state dimensions, and multi-season arcs.
2. **`sNN/season_root.json` (`L0s` — Season Story Root)**: Full Story Root specialized for *this specific season* — adapting the target audience promises, the identification character's season crucible, the season's narrative vector, the season's fundamental human dilemmas, the season's entity roster, plot briefs, and planned dramatic turning points — **plus** the TV-series / multi-volume contract:
   - **`serialization`**: `mode` (`serialized | episodic | hybrid`), `episode_autonomy`, `episode_count`, `cliffhanger_policy`, `transition_style`, `pacing_and_density`.
   - **`carryover`**: for `s02+`, points to the terminal folded state of `s(NN-1)` plus explicit inter-season time-skip changes.

> **Pure Creative Root Rule**: `series_root.json` and `season_root.json` are pure creative/dramaturgical documents. **Never** pollute them with harness meta-chatter (`strict_anti_cliche`, `onomastic_palette`, `structural_antitheses`, `"Rule G34"`, `"LLM promptonyms"`, or benchmark specs). Follow `reference/anti_cliche_naming_and_tropes.md` silently; the engine enforces `G34` automatically in the background.

---

## 2. Hard Authoring Rules (Transplant-Proof & Series-Agnostic)

1. **Distinct Target Audiences (`audiences[]`, 2–4 groups) — never generic demographics.**
   Each group specifies:
   - `group`: Concrete taste/life cohort (not `"Adults 18–49"`).
   - `why_this_group`: Why this specific group recognizes themselves or their deep concerns in this story.
   - `reader_promise`: What concrete emotional, intellectual, and dramatic payoff the story owes them by the end.
2. **Deep Identification Character (`identification_value`) — all 3 linked paragraphs required:**
   - `admirable_strength` (150–700 chars): Concrete competence, courage, or moral nerve the audience wishes they had — and where it is tested at real cost.
   - `opening_vulnerability` (150–700 chars): Recognizable human wound, privation, or everyday trap mirroring the target audience's own fears, opening their heart immediately.
   - `connection` (150–700 chars): **Strength and wound are one unified psychological mechanism** — show how the vulnerability is the daily cost of the virtue (or vice versa).
3. **Fundamental Human Experience Dilemmas (`human_experience_dilemmas[]`, 2–4 dilemmas):**
   - Each dilemma explores a timeless human problem (`topic`) from **two genuinely defensible, humanly sympathetic sides** (`side_a` and `side_b`), each carrying real cost, and names where it is `anchored_in` the story's concrete characters and institutions — **never** a strawman vs. a sermon.
4. **Narrative Vector (`narrative_vector`):** Concrete `goal`, `motivation`, `conflict`, and one falsifiable `generative_question`.
5. **Root-Level `entity_roster[]`, `plot_briefs[]`, and `dramatic_structure`:** Give the Exposé and downstream layers concrete anchors (named characters/factions/objects, storyline briefs with `who_wants_what` / `what_resists` / `cost` / `resolution`, and planned act turning points) — with **zero `ev-` or `sc-` IDs yet** during forward planning.
6. **Executable World Rules (`rules_of_the_world[]`):** Laws, physical constraints, travel/communication latencies, institutional checks, and access boundaries concrete enough that a validator can verify compliance.
7. **Silent Anti-Cliché & Voice Craft:** Name every character, place, and institution from grounded, culturally coherent roots without promptonyms or genre clichés (`reference/anti_cliche_naming_and_tropes.md`), and define concrete `style` + `forbidden_tics`.

---

## 3. Exact Schema Shapes

### `series_root.json` (`L0`)
```json
{
  "series_id": "<slug>",
  "title": "<Series Title>",
  "medium": "screenplay_hbo",
  "language": "en",
  "canon_version": 1,
  "planned_seasons": 4,
  "logline": "<=40 words: protagonist, crucible, stakes, reversal — zero spoilers",
  "premise": "3-6 crisp sentences stating the series' central engine, human drama, and dramatic consequence.",
  "series_engine": "The repeatable human & institutional collision that powers multi-season drama without exhausting itself.",
  "genre_primary": "Specific tradition + tone + what genre cliché it refuses in practice",
  "genre_secondary": ["Secondary register 1", "Secondary register 2"],
  "audience": "One-line summary of the primary adult/YA/etc. readership or viewership",
  "audiences": [
    {
      "group": "Concrete audience cohort 1",
      "why_this_group": "Why this cohort recognizes their own emotional/intellectual hunger here",
      "reader_promise": "What concrete payoff this series owes them"
    },
    {
      "group": "Concrete audience cohort 2",
      "why_this_group": "Why this second cohort stays hooked episode after episode",
      "reader_promise": "What concrete payoff this series owes them"
    }
  ],
  "narrative_vector": {
    "goal": "What the protagonist (and/or co-leads) concretely pursue across the series",
    "motivation": "The lived wound, love, or necessity driving that pursuit",
    "conflict": "External institutional/antagonist resistance AND internal fault lines",
    "generative_question": "One sharp dramatic question the series tests over all seasons"
  },
  "identification_value": {
    "protagonist_ref": "ch-01",
    "protagonist_name": "<Lead Name>",
    "admirable_strength": "Deep paragraph: what the audience admires and where it is tested at cost",
    "opening_vulnerability": "Deep paragraph: recognizable human vulnerability/wound that opens the audience's heart",
    "connection": "Deep paragraph: why strength and vulnerability are the same single psychological mechanism"
  },
  "human_experience_dilemmas": [
    {
      "topic": "Fundamental human problem (e.g., Duty vs. Conscience, Freedom vs. Belonging)",
      "side_a": "One genuinely defensible human stance and its real cost",
      "side_b": "The opposing genuinely defensible stance and its real cost",
      "anchored_in": "Which characters, relationships, and institutions embody both sides without preaching"
    }
  ],
  "entity_roster": [
    {"name": "<Name>", "kind": "Person - Protagonist", "description": "Concrete role, visual/behavioral anchor, and dramatic function"}
  ],
  "setting": {
    "period": "Concrete era/year",
    "places": ["Place 1", "Place 2"],
    "world_type": "realist | historical | low_fantasy | dark_feudal_secondary_world | science_fiction | ...",
    "description": "Tactile, atmospheric paragraph grounding the world in physical detail",
    "rules_of_the_world": [
      "Hard executable constraint 1 (institutional law, travel time, physical limit, or secret protocol)"
    ]
  },
  "pov": {
    "person": "third_limited",
    "narrators": 1,
    "tense": "present",
    "screenplay_focalization": "camera_objective_with_ensemble_tracking"
  },
  "style": {
    "register": "grounded_vernacular",
    "sentence_length": "varied",
    "dialogue_ratio": 0.70,
    "figurative_density": "low_to_moderate",
    "chronology": "linear",
    "prose_touchstones": ["Named craft/voice touchstones"],
    "does": ["Concrete craft habit the prose/dialogue actively performs"],
    "never_does": ["Concrete craft failure the prose/dialogue refuses"],
    "forbidden_tics": ["Specific overused verbal/narrative tics to ban in prose"]
  },
  "state_dimensions": ["physiological", "emotional", "epistemic", "social", "material", "spatial", "legal", "reputational", "political"],
  "multi_season_arcs": [
    {"arc_id": "sa-01", "summary": "Cross-season dramatic arc", "target_season_resolution": "s04"}
  ],
  "constraints": ["Hard story-level discipline constraints"],
  "keep_in_mind": ["Standing creative notes every downstream layer must respect"]
}
```

### `sNN/season_root.json` (`L0s`)
```json
{
  "series_id": "<slug>",
  "season_id": "s01",
  "season_number": 1,
  "title": "Season 1: <Season Title>",
  "logline": "One-sentence season logline (<=40 words, zero spoilers)",
  "season_premise": "3-5 sentences stating Season 1's dramatic arc, crucible, and human cost",
  "season_question": "The governing dramatic question settled by this season's finale",
  "audiences": [
    {
      "group": "Same cohort from series_root (or season-specific emphasis)",
      "why_this_group": "Why Season 1 hooks them from minute one",
      "reader_promise": "What Season 1 specifically delivers by its final episode"
    }
  ],
  "narrative_vector": {
    "goal": "Season 1 concrete goal",
    "motivation": "Season 1 concrete motivation",
    "conflict": "Season 1 specific opposition & internal clash",
    "generative_question": "Season 1 dramatic question"
  },
  "identification_value": {
    "protagonist_ref": "ch-01",
    "protagonist_name": "<Lead Name>",
    "admirable_strength": "How the lead's strength is concretely tested during Season 1",
    "opening_vulnerability": "How Season 1's opening episodes expose their recognizable wound",
    "connection": "How Season 1 forces strength and vulnerability into collision at the climax"
  },
  "human_experience_dilemmas": [
    {
      "topic": "Fundamental human dilemma tested in Season 1",
      "side_a": "Defensible stance A + cost",
      "side_b": "Defensible stance B + cost",
      "anchored_in": "Where Season 1 stages this dilemma"
    }
  ],
  "entity_roster": [
    {"name": "<Name>", "kind": "Person / Institution / Location / Object", "description": "Role in Season 1"}
  ],
  "plot_briefs": [
    {
      "name": "Storyline title",
      "scope": "season_arc | multi_episode_arc | series_arc",
      "who_wants_what": "Concrete agent + objective + why",
      "what_resists": "Concrete active opposition",
      "cost": "What pursuing it irredeemably costs",
      "resolution": "How Season 1 settles or defers this storyline"
    }
  ],
  "dramatic_structure": {
    "act_count": 3,
    "turning_points": [
      {"name": "Inciting Incident — ...", "where": "Episode 1: concrete planned shift"},
      {"name": "Plot Point 1 — ...", "where": "End of Episode 2: concrete irreversible threshold"},
      {"name": "Midpoint — ...", "where": "Episode 4-5: concrete reframing or cost escalation"},
      {"name": "Plot Point 2 — ...", "where": "Episode 6-7: concrete crisis / all-is-lost"},
      {"name": "Climax — ...", "where": "Episode 8: concrete settlement + cost"}
    ]
  },
  "serialization": {
    "mode": "serialized | episodic | hybrid",
    "episode_autonomy": "How standalone vs. continuous each episode is",
    "episode_count": 8,
    "installment_label": "episode",
    "cliffhanger_policy": {
      "enabled": true,
      "frequency": "How often cliffhangers fire",
      "allowed_types": ["split_event_bridge", "reframing_reveal", "moral_reversal", "ticking_clock_cut"],
      "resolution_window": "When the next episode pays off the cliffhanger",
      "multi_episode_bridge_events_expected": true
    },
    "transition_style": {
      "cold_open": true,
      "recap_assumption": "none — dialogue/prop/action continuity only",
      "inter_episode_time_gap": "Typical elapsed time between episodes"
    },
    "pacing_and_density": {
      "pacing": "taut_prestige",
      "plot_density": "high",
      "scenes_per_episode_target": 6,
      "target_words_per_episode": 6500,
      "target_tokens_season": 75000
    }
  },
  "carryover": {
    "previous_season_id": null,
    "carryover_snapshot_path": null,
    "inter_season_time_skip": null,
    "canonical_changes_during_skip": []
  },
  "pov": {
    "person": "third_limited",
    "narrators": 1,
    "tense": "present",
    "screenplay_focalization": "camera_objective_with_ensemble_tracking"
  },
  "constraints": {
    "plot_count": 6,
    "event_count_target": 24,
    "scene_count_target": 48,
    "target_word_count": 52000,
    "must_include": ["Concrete dramatic requirements"],
    "must_avoid": ["Concrete creative pitfalls"]
  },
  "keep_in_mind": ["Standing Season 1 dramatic notes"]
}
```

---

## 4. Mandatory Gate Before Moving to Stage 1

Run:
```bash
python3 -m engine validate --series <series_dir> --season s01 --stage root
```
Confirm **0 errors and 0 warnings**, and verify that `audiences`, `identification_value` (`admirable_strength`, `opening_vulnerability`, `connection`), `narrative_vector`, `human_experience_dilemmas`, `entity_roster`, `plot_briefs`, `dramatic_structure`, and `serialization` are all rich, specific, and free of harness meta-jargon.
