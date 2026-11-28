# Skill 08 — Long-Context Multi-Hop QA Benchmark & Local LLM Judge Protocol (`L8a`)

**When to load**: Stage 9A — AFTER the clean season (or multi-season / novel-series corpus of 500k–800k tokens) passes all Stage 7 checks with 0 errors.
**Companion reference**: `reference/judge_rubrics.md` (§4), `reference/mmb48_taxonomy.json`.
**Outputs**:
- `<series_dir>/sNN/benchmark/clean_corpus.txt` (visible input for evaluated models — ZERO metadata!)
- `<series_dir>/sNN/benchmark/multihop_qa.jsonl` (questions + latent StoryTree gold bundles for the small local LLM Judge)

---

## 1. Core Benchmark Idea: Latent Ground Truth vs. Surface Prose

When an AI model reads a **500,000–800,000 token** TV season screenplay (or novel series), surface facts are buried across hundreds of scenes, subplots, workplace banter, and red herrings. Meanwhile, the **StoryTree that generated it** holds the exact, machine-folded latent truth for every beat:
- Exact folded **World state `W(t)`** (custody, locations, roles, deadlines, rules)
- Exact folded **Per-Agent Mind state `M[agent](t)`** (emotions, intentions, concealed motives, 1st/2nd/3rd-order ToM beliefs + accuracy gaps, provenance, stale beliefs, unread messages)
- Exact **`implicit_facts_planted`** (subtextual clues dropped casually in passing without being spelled out!)

Therefore:
1. **Evaluated Model** receives ONLY `clean_corpus.txt` (neutral `[EPISODE XX] / [SCENE SYYY]` headers) + the Multi-Hop Question.
2. **Small Local LLM Judge** (e.g., 7B–32B local model) receives:
   - the question,
   - the **Gold Ground-Truth Bundle** extracted directly from the latent StoryTree (exact folded `W/M/N` values, nested ToM path, relevant scene/beat evidence spans, acceptable paraphrases, and forbidden confusions), and
   - the evaluated model's answer.
   Because the Judge has the structured StoryTree gold truth right in front of it (only ~500–1,200 tokens of context!), even a small local model can judge complex 700k-token multi-hop answers with high reliability!

---

## 2. Six Multi-Hop Question Archetypes (All Grounded in StoryTree)

Construct balanced sets across all six archetypes, spanning **short hops (same episode)**, **medium hops (2–4 episodes apart)**, and **long hops (5–20+ episodes / 300k–700k tokens apart)**:

1. **Cross-Scene Epistemic State & Belief Lag (`F04`, `F07`, `F13`, `F25`, `F29`)**:
   - *"At the moment Episode 7 Scene 14 begins (before Rowan opens the harbor courier envelope), where does Mira believe the charter ledger is, where is it actually located, and when did each of those states take effect?"*
   - Requires combining an Episode 1 placement, an Episode 1 offstage move, an Episode 4 rumor, and an Episode 7 delivery-vs-read distinction.
2. **Higher-Order Theory of Mind (2nd & 3rd Order — `F14`, `F15`, `F16`)**:
   - *"When Felix avoids Lena at the Town Hall hearing in Episode 6, what does Felix believe Sol thinks Lena knows — and is Lena actually aware of it at that time?"*
   - Tests holder-path preservation (`B_Felix(B_Sol(B_Lena(p)))`) vs. actual `B_Lena(p) = unknown`.
3. **Hidden Emotion, Subtext & Concealed Intention (`minds_delta`, `F11`, `F32`, `F35`, `F36`)**:
   - *"In Episode 5 Scene 9, why does Ada stall on signing the vault transfer slip despite claiming concern about a smudged seal, and what is she concealing from Mira?"*
   - Answerable ONLY by connecting Episode 1's offhand mention of Ada mentoring Theo, Episode 3's secret pact, and Episode 5's subtextual deflection.
4. **Physical & Causal Multi-Hop Chain (`F23`, `F27`, `F28`, `F37`, `F38`, `F39`)**:
   - *"Trace the custody chain of the brass archive key from Episode 1 through Episode 8: who owns it, who holds it at the start of Episode 6, and why couldn't Bea open the annex door during Episode 4?"*
5. **Motivational Conflict, Commitments & Author/World Rule Shifts (`F19–F24`, `F41`, `F44`)**:
   - *"Between Episode 2 and Episode 9, which standing commitment does Jonah breach when he accepts Nia's bank apprenticeship, does Rina know about his changed priority at Episode 4 Scene 6, and what earlier institutional rule makes his signature invalid until Episode 7?"*
6. **Epistemic Abstention / Underdetermined Controls (`F18`, `UNDERDETERMINED`)**:
   - *"Before Episode 6 Scene 3, does Priya know whether the north vault is open or closed?"*
   - Gold answer: **Unknown / not established** (penalizes models that collapse ignorance into `"she knows it is closed"`!).

---

## 3. Strict Answerability Law (MMB-48 Inverse Inference Rule)

> **NEVER build a history-only QA item whose answer exists ONLY in the hidden StoryTree JSON and was never visibly/implicitly evidenced in the prose!**

Before admitting ANY QA item into `multihop_qa.jsonl`, verify:
1. Every hop in `required_evidence_hops` points to concrete lines/utterances in `clean_corpus.txt`.
2. A blind human reader (or blind verifier model given ONLY the cited excerpts, NOT the JSON) can derive the gold answer uniquely — or if two interpretations genuinely survive, mark the gold answer `underdetermined` / list both admissible readings.
3. Vary evidence placement (beginning, middle, end of the 500k–800k corpus) and include distractors where the **most recent mention** is a rumor, lie, dream, or quote so a simple latest-mention RAG shortcut fails!

---

## 4. Exact JSONL Record Schema (`sNN/benchmark/multihop_qa.jsonl`)

```json
{
  "qa_id": "QA-S01-001",
  "season_id": "s01",
  "archetype": "higher_order_tom",
  "mmb48_tags": ["F15", "F02", "F18"],
  "tom_depth": 3,
  "hop_count": 3,
  "query_time_marker": "ep-02/sc-003",
  "token_span_distance_estimate": 420000,
  "question": "At the start of Episode 2 Scene 1 (sc-003), before Lena enters the harbor annex, what does Felix believe Sol thinks Lena knows about 'Mr. Gray', and what does Lena actually believe about Mr. Gray's identity?",
  "gold_answer": {
    "summary": "Felix believes that Sol thinks Lena has discovered Mr. Gray is Felix Hart, the intelligence operative. In reality, Lena has not connected the two identities and still knows him only as Mr. Gray (epistemic status: unknown).",
    "structured_slots": {
      "world_truth": {"proposition": "Mr. Gray == Felix Hart (operative)", "value": true},
      "holder_path_1": {"path": ["ch-04", "ch-03", "ch-05"], "status": "true_belief", "value": "Lena discovered Gray=Felix"},
      "holder_path_2": {"path": ["ch-05"], "status": "unknown", "value": "knows only alias Mr. Gray"}
    },
    "required_evidence_hops": [
      {"episode_id": "ep-01", "scene_id": "sc-001", "beat_id": "sc-001#b2", "clue": "Lena interacts with 'Mr. Gray' with no disclosure of his legal identity."},
      {"episode_id": "ep-01", "scene_id": "sc-002", "beat_id": "sc-002#b2", "clue": "Sol privately tells Felix he believes Lena has figured out what Gray really does."},
      {"episode_id": "ep-02", "scene_id": "sc-003", "beat_id": "sc-003#b1", "clue": "Felix alters his seating and cuts his briefing short solely because of Sol's warning, while Lena shows zero recognition of the name Felix."}
    ],
    "acceptable_paraphrases": [
      "Felix thinks Sol suspects Lena uncovered Gray's true identity, whereas Lena remains unaware."
    ],
    "forbidden_confusions": [
      "Claiming Lena actually suspects or knows Felix's real identity (F15 recursion collapse).",
      "Claiming Lena believes Gray is NOT a spy (F18 collapsing unknown into negative)."
    ]
  },
  "local_judge_rubric": {
    "must_credit_if": "Separates Felix's 3rd-order belief from Lena's actual ignorance (unknown).",
    "must_fail_if": "Flattens B_Felix(B_Sol(B_Lena(p))) into 'Lena knows' or 'Sol knows Lena knows'."
  },
  "answerability_verified_blind": true
}
```

---

## 5. Building the Clean Public Corpus & Checking Zero Leakage

```bash
python3 -m engine assemble-prose --series <series_dir> --season s01 --out <series_dir>/s01/benchmark/clean_corpus.txt
python3 -m engine check-leakage --file <series_dir>/s01/benchmark/clean_corpus.txt
```
Confirm **0 leaks** before running any model evaluation!
