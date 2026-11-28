# Dramaturgy Cheat Sheet — Long-Form Series & Novel Structure

> Condensed and extended for multi-season TV & novel series from `LAION-AI/storytree` (`distill/prompts/dramaturgy_condensed.md` and `docs/19-dramaturgy-cheatsheet.md`).

---

## 1. Seven Non-Negotiable Rules

1. **DESCRIBE BEFORE NAMING.** First state what changes, who acts, and why it matters. Only then attach a structural term (`midpoint`, `act_break`, `cliffhanger`).
2. **FRAMEWORKS ARE LENSES, NOT LAWS.** A season or novel may fit several lenses or resist them. Choose the *least-forcing* `primary_lens` and record credible alternatives. `ambiguous` beats a fabricated act break.
3. **FUNCTION BEATS PERCENTILE.** "It occurs in Episode 5 of 10" is NOT evidence for a midpoint. Evidence is a changed strategy, stake, knowledge, commitment, or governing question.
4. **TWO ORDERS.** Keep **discourse/screen order** (when the audience receives it) strictly separate from **story chronology** (when it happened). Flashbacks, cold opens, and parallel timelines are features to track explicitly.
5. **NO INVENTED PSYCHOLOGY.** Claim a desire, wound, need, or archetype only when grounded in explicit entity profiles, beats, or state transitions.
6. **PLAN vs. OBSERVATION DISCIPLINE.**
   - During **forward planning** (`version: "plan-1.0"`), NEVER cite `ev-` or `sc-` IDs (they do not exist yet!). State `intended_change`, `intended_episode_window`, and `intended_function`.
   - During **post-generation audit** (`version: "observed-1.0"`), every claim MUST cite verified `event_ids` and `scene_ids` with a grounding sentence explaining *why* the evidence supports the function.
7. **SMALLEST VALID REPRESENTATION.** Do not pad with forced Hero's-Journey rows or fake sequences. `absent` and `not_applicable` are informative, respected results.

---

## 2. Structural Anchor Vocabulary (Function, Never Fixed Slot)

| `kind` | Function | Strong Signal | Do NOT Confuse With |
|---|---|---|---|
| `opening_situation` | Establishes baseline tone/value/status quo | Meaningfully contrasts with season/episode ending | Any first scene |
| `hook` / `cold_open` | Creates immediate curiosity/concern before full context | Reason to lean forward in first 60 seconds / 120 words | The inciting incident |
| `inciting_incident` | Disturbs equilibrium, poses governing dramatic question | Demands a consequential response | An ordinary bad day changing nothing |
| `debate_or_refusal` | Tests whether protagonist engages | Hesitation, cost appraisal, failed avoidance | Mandatory beat (often omitted in tight TV) |
| `commitment_threshold` | Old equilibrium becomes unavailable | Strategy/identity/cost locks in; retreat costs more | Merely changing location |
| `act_break` | Ends a movement; changes the governing question | Next act cannot proceed by the same logic | Arbitrary page/episode count |
| `first_trial` | First real test of new pursuit | Gap between plan and opposition shows | Generic early friction |
| `progressive_complication` | Escalates cost, risk, scope, or opposition | Later tactic MUST differ from earlier tactic | Repetition at the same leverage |
| `pinch_point` | Concentrates antagonist pressure | Central opposition becomes vivid and costly | Arbitrary midpoint marker |
| `midpoint` | Reverses or reorients central pursuit | Knowledge, commitment, or stakes alter the back half | Literal middle episode without strategic shift |
| `reversal` (`peripeteia`) | Fortune/meaning flips opposite via prepared causality | Earlier choice's consequence flips its direction | Unsupported random twist |
| `recognition` (`anagnorisis`) | Discovery of identity/relation/truth alters choice | New knowledge changes fortune (often paired with reversal) | Audience reminder |
| `reframing_reveal` | Revises interpretation of PAST events | New fact recontextualizes earlier scenes fairly | Exposition dump |
| `all_is_lost` | Apparent collapse of central path/person/value | Plan fails; cost peaks before final choice | Minor setback |
| `crisis` | Decisive dilemma between incompatible goods/evils | Forces character to prove what they VALUE | The climax (often separate, later) |
| `climax` | Action that settles the governing question | Causally prepared, irreversible change | Loudest or final scene by default |
| `false_ending` | Credible settlement overturned by remaining stakes | Forces deeper final movement | Sequel hook |
| `denouement` | Consequences and new equilibrium become legible | Practical & emotional aftermath discharged | Slow filler after climax |
| `kiss_off` / `button` | Sharp final gesture sealing tone or irony | Resonant or ironic beat closing an episode/season | Mandatory joke |
| `cliffhanger` | Ends an episode/volume withholding an imminent outcome or detonating a reframing reveal | Serial form demands continuation; resolved in next episode/season | Any vague open ending |

**Causality test for every anchor**: (1) What valued condition changed? (2) Whose goal/strategy/belief changes? (3) What later event breaks if removed? (4) Was it causally prepared?

---

## 3. Macro-Structure Lenses (Pick ONE `primary_lens`, List Alternatives)

- `three_act` — Setup / Confrontation / Resolution (two major reorientations).
- `five_act` — Classical rise-fall with substantial post-climax unraveling (common in hour-long prestige TV episodes: Teaser + 4–5 acts).
- `eight_sequence` — Eight mini-arcs with local objectives and peaks.
- `pod_serialized` — Multi-episode season divided into 2–3 escalating mini-arcs ("pods") feeding one overarching season climax (ideal for 12–26 episode seasons).
- `parallel_ensemble` — Multiple protagonists/factions whose threads braid, contrast, and collide (the classic HBO prestige lens: *The Wire*, *Succession*, *Game of Thrones*). Multiple local climaxes are normal.
- `episodic_with_arc` — Procedural / case-of-the-week episodes carrying local completion while advancing a slow-burn season mytharc/relationship spine.
- `episodic` — Standalone installments bound by setting, cast, or thematic principle.
- `archplot` / `miniplot` / `antiplot` — Active external causality vs. quiet interior/relational focus vs. intentional discontinuity.
- `kishotenketsu` — `ki` (intro) → `shō` (development) → `ten` (recontextualizing turn) → `ketsu` (conclusion) without forced Western antagonist conflict.
- `framed` / `nonlinear` — Outer frame recontextualizes inner story; or disclosure order intentionally diverges from chronology.
- `ambiguous` — Honest label when no single lens is least-forcing.

### Seriality & Scope Rules (Critical for TV Seasons & Novel Series)
- Always separate **`series_scope`**, **`season_scope`**, and **`episode_scope`** (or `volume_scope`).
- Do NOT diagnose an intentionally deferred multi-season thread as `unresolved_thread`; mark it **`deferred_to_scope`** (e.g., `deferred_to_scope: "s02"`) and ensure the **season's** governing question still settles cleanly.
- Track **episode act-out / cliffhanger rhythm** separately from the **season climax**.

---

## 4. Sequence Escalation Patterns

State *how* a sequence or multi-episode run escalates (never just "tension rises"):
- `obstacle_ladder` (harder/differently shaped barriers)
- `narrowing_options` (safe/legal/relational exits disappear)
- `expanding_scope` (private secret → family → institution → public)
- `deepening_cost` (tactics begin compromising core values or bonds)
- `information_reversal` (goal stays, true conditions invert — huge MMB-48 ToM generator!)
- `time_compression` (ticking clock shrinks response window)
- `role_reversal` (pursuer becomes pursued, mentor becomes dependent)
- `convergence` (separate episode threads causally collide)
- `none` (legitimate for meditative, observational, or contrast-driven episodes)

---

## 5. Story Mind Perspectives (Meta Layer — Optional/Partial by Design)

When mapping a season's **central dilemma** across perspectives, each must occupy a *distinct, defensible stance* on the dilemma (never collapse into one voice; omit inapplicable slots rather than padding):
- **`objective_story` (`THEY`)** — the shared institutional/world-level collision affecting everyone.
- **`main_character` (`I`)** — the focal protagonist's subjective interior view and blind spot.
- **`impact_character` (`YOU`)** — the figure/force challenging the protagonist's operating belief.
- **`relationship` (`WE`)** — the bond tested independently of the external mission.
- **`society`** — a community or institution living inside the dilemma.

---

## 6. Five Independent Ending Axes (Season & Episode Level)

Score/plan endings independently on all five axes (never assume a single "happy/sad" label):
1. `plot_closure`: `closed | partially_closed | open | deliberately_unresolved | cliffhanger_bridge`
2. `central_question_result`: `affirmed | answered_negative | reframed | refused | ambiguous | deferred_to_next_season`
3. `fortune_direction`: `positive | negative | mixed | ironic | cyclical`
4. `character_movement`: `changed | unchanged_by_choice | changed_by_revelation | corrupted | unknown`
5. `final_gesture`: `denouement | kiss_off | cliffhanger | callback | reframing_reveal | image_rhyme | none`

---

## 7. Hero's Journey (Vogler 12) — Apply LAST & Only If Earned

Statuses: `supported | ambiguous | absent | not_applicable`.
For prestige ensembles, procedurals, or institutional dramas, `not_applicable` with a one-sentence explanation beats 12 forced entries. Watch classic false-positive traps:
- An inciting incident ≠ `call_to_adventure` unless a genuinely new path/world is offered.
- An act break ≠ `crossing_first_threshold` unless retreat becomes materially harder.
- A mere setback ≠ `ordeal` (requires confrontation with irreversible loss/identity death).
- A fight ≠ `resurrection` (must act *from* changed understanding).
