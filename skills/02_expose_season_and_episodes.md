# Skill 02 — Two-Part Exposé: Season Overview + Per-Episode Exposés (`L1`)

**When to load**: Stage 1 only (immediately after `series_root.json` and `season_root.json` pass validation).
**Outputs**: `<series_dir>/sNN/expose.json`.

---

## 1. Two-Part Structure Inside One Exposé Layer

Long-form series need BOTH macro season vision and episode-by-episode granularity BEFORE plots, entities, and events are built:

1. **Part A — `season_expose` (2–3 pages, ~900–1,500 words)**:
   - **`ending_first`**: Decide the season finale's exact ending, concrete cost, and final image *before* drafting the opening. (Prevents `"and then, and then"` drift.)
   - **`jacket_copy`**: 120–160 words in the tone of the show/book; withholds the ending.
   - **`season_summary_short`**: 180–280 words. Plain encyclopedia register, chronological, **full spoilers**.
   - **`season_summary_long`**: **900–1,500 words (2–3 pages)**. Chronological, full spoilers, broken by season movements/pods. Covers every major arc and the fate of every principal character.
   - **`season_synopsis`**: Sentence-addressable map `{ "s01": {"text": "...", "function": "...", "story_time_rank": 1, "episode_window": ["ep-01"]}, ... }` — one self-contained sentence per key so `plots.json` can cite exact synopsis claims.

2. **Part B — `episode_exposes` (1–2 pages, ~500–900 words PER episode/volume)**:
   - **Generate ONE episode exposé per focused pass!** Never cram 10 full episode exposés into a single call (budget dilution destroys episodes 6–10).
   - Keyed by stable ID: `"ep-01"`, `"ep-02"`, ... (or `"bk-01"`, `"bk-02"` for novel series).
   - Every episode exposé MUST specify:
     - `episode_id`, `episode_number`, `title`, `target_words`
     - `cold_open_or_hook`: opening disturbance/question in the first 60 seconds / 120 words
     - `episode_question`: the local governing question of this episode
     - `a_b_c_threads`: concrete summary of the episode's A, B, and (optional) C storylines and how they collide or counterpoint
     - `episode_summary_long`: **500–900 words (1–2 pages)** — plain chronological, full-spoiler narrative of the episode
     - `episode_climax`: the turning action that settles or inverts the episode's local question
     - `cliffhanger_or_button`: exact closing beat (honoring `season_root.serialization.cliffhanger_policy`: cliffhanger type or ironic button, what outcome is withheld, whether it splits a multi-episode event!)
     - `transition_to_next`: how `ep-(k+1)` picks up (immediate continuation, time jump, POV shift, thematic counterpoint, or `"season_finale"` for the last episode)
     - `episode_synopsis`: sentence-addressable map (`"ep01_s01"`, `"ep01_s02"`, ...) — one sentence per key.

---

## 2. Non-Negotiable Exposé Craft Rules (From `storytree` Author & Judge Cheatsheets)

1. **Encyclopedia Register, Not Marketing Copy.** (Except `jacket_copy`.) Neutral third person, present tense, zero rhetorical questions, zero teasing, zero withheld twists. If a reader finishes `season_summary_long` or `episode_summary_long` and does not know how it ends, it fails.
2. **NEVER Name a Plot.** Writing *"The relationship plot escalates here"* or *"The B-plot converges"* is an instant failure (caps judge dimension `X4` at 1). Honor every plot *implicitly* through concrete characters doing concrete things.
3. **Every World Fact Must Be Consumed.** Explain a law, technology, institution, or local rule ONLY when it is about to matter — and ensure a later event actually uses it. Unconsumed world lore is padding.
4. **Gloss Jargon at First Use.** Any coined term, institutional title, or codeword gets a one-clause gloss on first mention.
5. **Processing Fluency (Zero Backtracking).** Readable in one pass at reading speed: no backward-resolving pronouns, no character named before they are introduced in context, no overloaded list exceeding working memory.
6. **Construct Directly from Story Root Drivers (`audiences`, `identification_value`, `human_experience_dilemmas`).**
   - Every Episode 1 opening MUST stage both the `identification_value.opening_vulnerability` (the recognizable human wound) AND `identification_value.admirable_strength` in concrete action, showing their `connection`.
   - Every major movement across the Season Exposé and Episode Exposés MUST actively test the `human_experience_dilemmas` from *both* defensible sides (`side_a` and `side_b`) through conflicting characters rather than preaching one answer.
   - Each target group in `audiences[]` MUST receive concrete payoffs matching its `reader_promise`.
7. **Plant Asymmetries Early for Long-Context Continuity & Dramatic Irony.** Explicitly record in the episode exposés *who knows what and who does NOT know* at major turning points so dramatic irony compounds naturally across episodes.
8. **Silent Anti-Cliché Naming & Worldbuilding (`G34`).** Silently follow `reference/anti_cliche_naming_and_tropes.md` (grounded names, tactile materials, non-obvious causal plots) without referencing anti-cliché rules in the story text.

---

## 3. Exact JSON Shape (`sNN/expose.json`)

```json
{
  "season_id": "s01",
  "season_expose": {
    "ending_first": {
      "ending": "Concrete settlement of Season 1's governing question",
      "cost": "What the resolution irredeemably costs the protagonist/institution",
      "final_image": "Concrete visual/audible closing shot of the finale"
    },
    "jacket_copy": "120-160 words withholding the ending...",
    "season_summary_short": "180-280 words, plain full-spoiler summary...",
    "season_summary_long": "900-1500 words (2-3 pages), chronological, full spoilers...",
    "season_synopsis": {
      "s01": {
        "text": "One crisp chronological sentence.",
        "function": "initial_situation",
        "story_time_rank": 1,
        "episode_window": ["ep-01"]
      }
    }
  },
  "episode_exposes": {
    "ep-01": {
      "episode_id": "ep-01",
      "episode_number": 1,
      "title": "Two Keys, One Door",
      "target_words": 15000,
      "cold_open_or_hook": "Concrete opening hook...",
      "episode_question": "Concrete local governing question...",
      "a_b_c_threads": {
        "a_thread": "Primary episode action spine...",
        "b_thread": "Relational/thematic counter-thread...",
        "c_thread": "Secondary institutional/world pressure..."
      },
      "episode_summary_long": "500-900 words (1-2 pages), chronological, full spoilers...",
      "episode_climax": "Concrete culminating turn of the episode...",
      "cliffhanger_or_button": {
        "kind": "split_event_bridge",
        "description": "Exact closing beat and withheld outcome...",
        "bridges_into_episode": "ep-02"
      },
      "transition_to_next": "Immediate pickup in ep-02 cold open ten seconds later...",
      "episode_synopsis": {
        "ep01_s01": {
          "text": "One crisp sentence.",
          "function": "disturbance",
          "story_time_rank": 1
        }
      }
    }
  }
}
```

Allowed `function` enum values:
`initial_situation`, `disturbance`, `goal`, `stakes`, `obstacle`, `turn`, `climax`, `resolution`, `cost`, `subplot`, `theme`, `cliffhanger`.

---

## 4. Mandatory Gate Before Moving to Stage 2

Run:
```bash
python3 -m engine validate --series <series_dir> --season s01 --stage expose
```
Verify:
- `len(episode_exposes) == season_root.serialization.episode_count`
- Every `episode_number` is contiguous `1..N`
- No sentence in `season_synopsis` or `episode_synopsis` packs multiple sentences into one key
- Every `cliffhanger_or_button` complies with `season_root.serialization.cliffhanger_policy`
- Zero plot-naming meta-talk (`"the B-plot"`, `"the antagonist plot"`) in summaries.
