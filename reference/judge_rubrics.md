# Judge Rubrics & Evaluation Protocol

> Adapted from `LAION-AI/storytree` (`distill/cheatsheets/judge.txt`, `distill/rubrics/*.json`, `docs/00-DEFAULT-PIPELINE.md`) and aligned with MMB-48's four-way judgment and scoring profile.

---

## 1. Four Sanctioned Evaluation Laws

1. **Tier 1 (Deterministic) ALWAYS Runs Before Tier 2 (LLM Judge).**
   Never waste judge calls on an artifact with mechanical errors (`python3 -m engine validate` must return 0 errors first).
2. **Never Composer-as-Judge.**
   A model scoring its own output systematically inflates scores and shares its own blind spots (`storytree` measured Ornith self-scoring 4.6 on a 2.73 artifact). Always use a **different model family** (or human adjudication) for Tier-2 judging.
3. **Hard Marking Scale (Integers 1–5 Only).**
   - `1` = broken / fabricated / transplantable cliché / contradicts upstream state.
   - `3` = **"acceptable, would survive review with notes"** — NOT "good." Filling every schema slot accurately with no judgment caps at 3.
   - `5` = top anchor: non-obvious, welded to this story's particulars, survives every adversarial check.
   - **Pass Gate**: **every dimension ≥ 3 AND mean ≥ 4.0**.
4. **Evidence-Required Critique Format.**
   For every dimension, output ONLY:
   - `SCORE`: integer `1..5`
   - `EVIDENCE`: one sentence naming an exact field ID / scene ID / beat ID or short quote
   - `INSTRUCTION`: one concrete, actionable edit (never *"deepen psychology"*; always *"In `sc-014#b3`, `ch-02`'s ToM stops at degree 1; add what she believes `ch-01` thinks she hid, and name her accuracy error"*)

---

## 2. Universal Dimensions (`A–G`, Apply to Every Layer)

| ID | Dimension | 1-Anchor (Fail) | 3-Anchor (Acceptable w/ Notes) | 5-Anchor (Pass Ceiling) |
|---|---|---|---|---|
| **A** | **Internal consistency** | Self-contradiction; `before == after`; math/time error; speaker absent from roster. | Spine coherent, peripheral label/time drift. | Every field survives cross-check including arithmetic, ranges, and timestamps. |
| **B** | **Referential integrity** | Broken IDs, missing reciprocal edges (`causes`/`caused_by`, relationships). | Pointers resolve, minor under-/over-declaration. | Every ID resolves bidirectionally; exact self-ID match. |
| **C** | **Specificity (Transplant Test)** | Swap proper nouns and it fits any show/novel; abstract trait lists. | Story-specific nouns, generic claims. | Transplanting produces nonsense; welded to observable habits, rules, and costs. |
| **D** | **Schema & instruction compliance** | Hard schema violation or ignored standing rule (e.g., `ev-` ID leaked into `plan-1.0`). | Schema-valid, one soft standing-rule breach. | Schema-valid AND unenforceable craft/epistemic rules visibly obeyed. |
| **E** | **Dramatic competence** | Fails Mamet test; static bickering; wall-like antagonist; no value flip. | Conflict exists, sequential rather than escalating, or timid option taken. | Insistence vs. resistance at max capacity; rising cost; sympathizable opposition; named value flip. |
| **F** | **Psychological & ToM plausibility** | Motivation asserted, not traced; omniscience leak (`W → M`); flat emotions. | Coherent but re-describes action; ToM stops at 1st order. | Wound→habit→choice traced; felt ≠ expressed with leak; 2nd/3rd-order ToM with costed accuracy errors; strict W/M/N boundaries. |
| **G** | **Independent-writer band (Anti-Fake)** | Ignores upstream inputs AND generic. | Consistent with inputs, but obvious first move. | Unreachable without upstream inputs; defensible, non-obvious derivation from specific prior state. |

---

## 3. Layer-Specific Key Checks

- **Series & Season Root (`R`)**: Genre constrains (never one shelf word); audiences are distinct groups (not "Adults 18–49"); cliffhanger/serialization contract concrete; protagonist has BOTH `ADMIRE` and `OPEN THE HEART` halves mechanically linked; style passes unnamed-author test.
- **Exposé (`X`)**: Read once at reading speed for **processing fluency** (zero backtracking, zero undefined jargon). Every world fact stated is consumed later. Every plot is honoured *implicitly* through events (**naming a plot like "the B-plot develops" caps at 1**). Every episode exposé clearly states cold open, turning points, cliffhanger/button, and transition to next episode.
- **Meta (`M1–M6`)**: Every claim grounded; central dilemma has TWO genuinely mutually exclusive, demonstrated costs (strawman caps at 1); perspectives (`THEY/I/YOU/WE`) genuinely disagree rather than restating the dilemma.
- **Drama Structure (`DS`)**: `plan-1.0` contains ZERO `ev-`/`sc-` IDs anywhere (including free text); function beats percentile; Hero's Journey uses `not_applicable` honestly; serial deferrals use `deferred_to_scope`, not `unresolved_thread`.
- **Plots (`P1–P2`)**: Delete any spine step — if the rest still works, `P1 ≤ 2` (non-causal). Opposition must act on its own initiative (`P2 = 1` if it never acts). No cost-free `"success"`.
- **Entities (`E1–E4`)**: Strict `t0` discipline (no ending facts leaked into opening dossier). Voice test: cover names — can you sort lines? (`E2 ≤ 2` if interchangeable). Asymmetric relationship entries for every relevant pair. Backstory decomposed one claim per key with `wound → belief → habit → behaviour` chains. Complete `t0` `mind` state (aliases, beliefs with provenance, goals, commitments).
- **Events (`V1–V5`)**: `before != after` arithmetic; multi-episode cliffhanger events cleanly mark episode split; causal DAG has zero orphans/cycles; W/M/N changes separated cleanly; observability rules prevent global mind broadcast.
- **Scenes & Beats (`S1–S4`)**: Every state change names a plot step AND concrete dramaturgical goal (never `"raises tension"`). `S3` Whole-Life check: ≥3 specific non-plot pressures per character, ≥1 measurably alters a line/timing/attention (generic or inert caps at 3; overused hunger/tiredness caps at 3). `minds_delta` moves across beats (single frozen psychology block = 1). Specimen exchange passes cold voice-swap test.
- **Prose (`PR`)**: Passes `slop-scan` (0 banned tells, restraint cap ≤1/scene); HBO screenplays hit 65–75% dialogue with lean camera-only action lines; ZERO accidental MMB-48 leaks in clean master; all `implicit_facts_planted` organically present.

---

## 4. Local LLM Judge Protocol for Long-Context Benchmark QA

When evaluating a target model on a 500k–800k token season screenplay/novel:

- **Target Model Input**: ONLY the assembled clean (or forked) prose text + the question. **Zero StoryTree JSON, zero metadata, zero gold hints.**
- **Small Local LLM Judge Input**:
  1. The question.
  2. The **Gold Ground-Truth Bundle** extracted directly from the latent StoryTree (`relevant_scenes`, `relevant_beats`, `folded_W_M_N_states`, `nested_tom_path`, `implicit_facts_planted`, `required_evidence_hops`, `acceptable_paraphrases`, `forbidden_confusions`).
  3. The target model's answer.
- **Judge Scoring Schema (Deterministic Rubric)**:
  - `verdict`: `correct | partially_correct | incorrect | hallucinated_premise | correctly_abstained`
  - `entity_and_holder_match` (`0 | 1`): Did the model assign the right belief/emotion/action to the **right holder** (no swap of `B_A(B_B(p))` into `B_B(p)` or `W: p`)?
  - `temporal_precision` (`0 | 1`): Did the model answer for the **queried time/episode** rather than leaking a later reveal backwards (F27/F13)?
  - `epistemic_status_match` (`0 | 1`): Distinguished `unknown` from `false_belief` and `uncertain` (F18)?
  - `multi_hop_grounding` (`0 | 1 | 2`): Synthesized all required scene/episode hops rather than guessing from one mention?
  - `brief_rationale`: ≤2 sentences citing which gold slot matched or failed.
- **Calibration Rule**: Validate the small local LLM Judge on a stratified 50-item human-adjudicated subset (Cohen's κ / macro-F1 per family) before trusting aggregate leaderboard numbers.
