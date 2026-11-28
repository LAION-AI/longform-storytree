# Skill 01 — Series Root & Season Root (`L0` / `L0s`)

**When to load**: Stage 0 only, before writing any exposé, plot, entity, or scene.
**Companion reference**: `reference/craft_sheet.md` (§1–§3) and `reference/anti_cliche_naming_and_tropes.md`.
**Outputs**: `<series_dir>/series_root.json` and `<series_dir>/s01/season_root.json` (or `sNN/season_root.json`).

---

## 1. Purpose: Two-Level Root for Multi-Season & Multi-Volume Longevity

Original `storytree` used one `story_root.json` per feature film. Long-Form StoryTree separates:
1. **`series_root.json`** — **persistent across all seasons/volumes**. Holds what must NEVER drift between Season 1 and Season 4: series engine, overarching multi-season premise, medium (`screenplay_hbo` default or `novel_series`), hard world rules, institutional laws, canon version, tone, and cross-season arcs.
2. **`sNN/season_root.json`** — **per-season (or per-volume) contract**. Holds how *this* season is paced, serialized, and structured:
   - **Serialization model**: `serialized` (continuous season plot), `episodic` (standalone cases/installments), or `hybrid` (local episode engine + continuous season arc).
   - **Cliffhanger & episode-transition policy**: whether episodes end on cliffhangers, how often, what kinds (action peril, information reveal, moral reversal, split-event bridge), how fast the next episode resolves them (immediate pickup vs. delayed resolution), and whether cold opens / recaps are used.
   - **Pacing & plot density**: compressed prestige density vs. slow-burn character study; scenes per episode; A/B/C thread braiding density; target words/tokens per episode and per season.
   - **Carryover link**: for `s02+`, points to the terminal folded state of `s(NN-1)` plus explicit inter-season time-skip rules (never silently reset characters!).

---

## 2. Hard Authoring Rules (Transplant-Proof!)

1. **Genre constrains — never a single shelf word.** Not `"thriller"` or `"drama"`. Specify tradition, register, and at least one genre convention this series explicitly **refuses**.
2. **Audiences are distinct groups, not demographics.** `"Adults 18–49"` fails. Name 2–4 concrete audience groups and what each shows up for.
3. **Protagonist Identification Value requires BOTH halves** (mechanically linked!):
   - `admire`: concrete competence, code, or nerve.
   - `open_the_heart`: concrete vulnerability, privation, or wound — ideally the *cost* of the admirable trait.
4. **Style passes the Unnamed-Author Test.** Give concrete, falsifiable handles per axis: something the writing *does* and something it *never does*.
5. **World Rules are executable constraints** (feeding MMB-48 `F41` & `F39`). State laws, institutional protocols, travel times, communication latency, and access rights concretely enough that a validator can tell when a scene breaks them.
6. **Anti-Promptonym Palette & Structural Antitheses (`G34`)**: Set `"strict_anti_cliche": true` inside `style`, define an explicit `onomastic_palette` (real-world phonetic roots, occupational/topographic surnames, plain historical materials instead of *obsidian/spire/hollow/veil*), and list ≥2 `structural_antitheses` specifying overused genre/LLM tropes this series actively refuses.
7. **No `ev-` or `sc-` IDs yet.** Do not invent future event or scene numbers here.

---

## 3. Exact Schema Shapes

### `series_root.json`
```json
{
  "series_id": "marrowbridge-harbor",
  "title": "The Ledger Line",
  "medium": "screenplay_hbo",
  "language": "en",
  "canon_version": 1,
  "planned_seasons": 3,
  "logline": "<=40 words, contains the reversal/crucible, zero spoilers",
  "series_engine": "What repeatable collision generates 30+ hours of drama without running dry",
  "overarching_premise": "character element + tested conflict -> enacted consequence across the series",
  "genre_primary": "institutional noir / prestige workplace drama — refuses heroic whistle-blower catharsis",
  "genre_secondary": ["chamber political thriller", "epistemic mystery"],
  "audience": {
    "age_band": "adult",
    "reading_level": "upper",
    "groups": [
      {"group": "Prestige workplace-drama viewers (The Wire / Succession)", "hook": "Institutional incentives colliding with private loyalty"},
      {"group": "Puzzle & epistemic-mystery readers", "hook": "Multi-layer deception where every character works from incomplete evidence"}
    ],
    "content_flags": ["institutional corruption", "betrayal"],
    "reader_promise": "What the audience is owed by the final season"
  },
  "protagonist_identification": {
    "protagonist_ref": "ch-01",
    "admire": "Specific competence/code that makes the audience respect them",
    "open_the_heart": "Specific human vulnerability/cost mechanically tied to the strength"
  },
  "setting": {
    "period": "Present day (or exact year/era)",
    "places": ["Archive", "Port Authority", "Bank", "Town Hall", "Harbor"],
    "world_type": "realist",
    "rules_of_the_world": [
      "The Archive vault requires two distinct authorized signatures to open.",
      "Ferry crossings between North Pier and the Outer Reach have zero cellular coverage for 90 minutes."
    ]
  },
  "style": {
    "register": "vernacular",
    "sentence_length": "varied",
    "dialogue_ratio": 0.70,
    "figurative_density": "low",
    "chronology": "linear",
    "prose_touchstones": ["Succession dialogue tempo", "The Wire institutional specificity"],
    "does": ["Answers questions obliquely by attacking the premise underneath", "Uses workplace jargon accurately without glossing"],
    "never_does": ["Never explains feelings in speech", "Never uses literary stage directions for unfilmable thoughts"],
    "forbidden_tics": ["not just X, but Y", "mouth went dry", "voice thick with"]
  },
  "state_dimensions": [
    "physiological", "emotional", "epistemic", "psychological",
    "social", "material", "spatial", "legal", "reputational", "world", "political"
  ],
  "multi_season_arcs": [
    {"arc_id": "sa-01", "summary": "Long-horizon arc spanning s01..s03", "target_season_resolution": "s03"}
  ],
  "keep_in_mind": [
    "Every major episode turns on asymmetric knowledge — preserve character false beliefs strictly."
  ]
}
```

### `sNN/season_root.json`
```json
{
  "series_id": "marrowbridge-harbor",
  "season_id": "s01",
  "season_number": 1,
  "title": "Season 1: Two Signatures",
  "season_premise": "One controlling premise proved by Season 1's climax",
  "season_question": "The governing dramatic question settled by Season 1's finale",
  "serialization": {
    "mode": "serialized",
    "episode_autonomy": "medium — each episode resolves a local operational crisis while tightening the season vise",
    "episode_count": 10,
    "installment_label": "episode",
    "cliffhanger_policy": {
      "enabled": true,
      "frequency": "high — 7 of 10 episodes end on a cliffhanger; remaining 3 end on an ironic button",
      "allowed_types": ["reframing_reveal", "split_event_bridge", "moral_reversal", "ticking_clock_cut"],
      "resolution_window": "Next episode cold open or Act 1; never reset via cheap fake-out",
      "multi_episode_bridge_events_expected": true
    },
    "transition_style": {
      "cold_open": true,
      "recap_assumption": "none — transitions must stand cleanly on dialogue/action cues without narrator recaps",
      "inter_episode_time_gap": "hours to 3 days unless marked with a chyron/title card"
    },
    "pacing_and_density": {
      "pacing": "taut_prestige",
      "plot_density": "high — 3 braided threads (A/B/C) per episode; zero filler scenes",
      "scenes_per_episode_target": 18,
      "target_words_per_episode": 15000,
      "target_tokens_season": 220000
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
    "event_count_target": 55,
    "scene_count_target": 180,
    "target_word_count": 150000,
    "must_include": ["3rd-order ToM belief chain", "delayed maritime message", "two-signature institutional rule test"],
    "must_avoid": ["omniscience leaks", "voice homogenization", "cost-free victories"]
  },
  "mmb48_benchmark_plan": {
    "enabled": true,
    "target_clean_tokens": 600000,
    "planned_mmb48_families": ["I", "II", "III", "IV", "V", "VI", "VII", "VIII"],
    "world_motifs_for_tom": [
      "Private aliases known to subsets of the cast (F02)",
      "Delayed ferry mail & dead-zone radio channels (F10, F29)",
      "Active institutional protocol changes with effective timestamps (F04, F41, F44)"
    ]
  },
  "keep_in_mind": [
    "Default to HBO dialogue density (65-75% speech). Cut every blah-blah transition."
  ]
}
```

---

## 4. Mandatory Gate Before Moving to Stage 1

Run:
```bash
python3 -m engine validate --series <series_dir> --season s01 --stage root
```
Confirm **0 errors**, verify `series_root.series_id == season_root.series_id`, and check that `cliffhanger_policy` + `pacing_and_density` + `rules_of_the_world` are concrete and falsifiable.
