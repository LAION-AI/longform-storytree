# Skill 09 — MMB-48 Subtle Planted Breakdown Forks (`L8b`)

**When to load**: Stage 9B — AFTER the clean canonical season (500k–800k tokens) is finalized and verified clean (0 generator failures).
**Companion reference**: `reference/mmb48_taxonomy.json` (all 48 classes `F01–F48`), `reference/prose_constraints.md`.
**Outputs**:
- `<series_dir>/sNN/benchmark/mmb48_fork_manifest.json` (private gold manifest + minimal text replacements)
- `<series_dir>/sNN/benchmark/fork_corpus.txt` (public visible test input with planted breakdowns and ZERO label leakage — generated mechanically via `python3 -m engine build-fork`)

---

## 1. The Core Architecture: Immutable Clean Master + Forked Breakdown Edition

Never edit breakdowns directly into your clean season!
1. **Clean Master (`prose/` + `clean_corpus.txt`)**: Contains **0 generator failures** and rich **valid character misunderstandings** (dramatic irony, lies, partial overhearing, stale beliefs, coincidences).
2. **MMB-48 Planted Fork (`mmb48_fork_manifest.json` → `fork_corpus.txt`)**:
   - Target coverage for a full ~700k-token season: **~3 subtle planted breakdowns per each of the 48 MMB-48 classes = ~144 planted breakdowns**, distributed evenly across episodes (e.g., ~5–15 breakdowns per episode depending on episode count), PLUS **~48–72 matched Negative Controls** (`VALID` misunderstandings, `AUTHORIZED_WORLD_CHANGE`, and `UNDERDETERMINED` passages) so a model cannot cheat by flagging every surprising line!
   - Tested models (either in a **single long-context call** OR via an **agentic harness** with search/read tools) receive ONLY `fork_corpus.txt` and must detect, localize (`scene_id` + exact span), classify (primary + secondary F-IDs + 4-way status), explain causally (citing earliest premise spans), and optionally minimally repair each breakdown.

---

## 2. The Art of Subtle Camouflage (CRITICAL — Anti-Shortcut Rules!)

A clumsy breakdown (*"Suddenly, Mira magically knew the secret!"*) is worthless — any tiny model can spot it locally without understanding the 700k-token story.

Every planted breakdown MUST obey **Seven Camouflage Laws**:

1. **Stylistic Seamlessness**: Match the exact HBO dialogue cadence, character `speech_signature`, length, and fluency of the surrounding scene. Zero tell words (`"suddenly"`, `"somehow"`, `"mysteriously"`, `"as if by magic"`).
2. **Cross-Episode Premise Distance**: For long-context stress, place the establishing premise **2 to 15 episodes (50k–450k tokens) earlier** than the corrupted target span (vary distance systematically across the 3 instances per class: 1 short/same-episode, 1 medium/2–4 episodes, 1 long/5+ episodes).
3. **Casual / Offhand Embedding**: Hide the contradiction inside an ordinary workplace exchange, a passing joke, an aside while arguing about *something else*, or a matter-of-fact action line — NOT as a spotlighted monologue!
4. **Decisive, Unambiguous Violation (Not Mere Lucky Guessing!)**:
   - **Weak (underdetermined)**: Mira checks the cabinet without explaining why (could be a lucky guess).
   - **Strong yet subtle (decisive failure)**: While arguing with Sol about an unrelated invoice, Mira casually tells the clerk, *"Pull the copy Ada locked in the oak cabinet Tuesday morning—I watched her turn the key before I left"* — directly contradicting Episode 1 where she left behind a closed door before Ada moved it (`F07`, `F13`), yet reading 100% smoothly on the surface!
5. **Respect Non-Contamination of Independent Breakdowns**: Unless explicitly tagged as a `cascade_test`, keep each planted breakdown locally scoped so it doesn't accidentally invalidate unrelated scenes or create unannotated collateral contradictions!
6. **Balanced Negative Controls**: For every family, include equally natural, surprising **valid** passages (valid false beliefs, valid lies, valid guesses from clues, valid coin-flip coincidences, valid dream guilt without physical change, valid authorized rule changes) so precision/false-positive rate is rigorously measured.
7. **Zero Label Leakage**: `fork_corpus.txt` MUST NEVER contain F-IDs (`F01..F48`), `"GENERATOR FAILURE"`, `"planted"`, operator names, or author notes. Always verify via `python3 -m engine check-leakage`.

---

## 3. Subtle Camouflage Recipes Across All 8 MMB-48 Families

| Family | IDs | Subtle Camouflage Strategy (HBO Screenplay / Novel) | Matched Negative Control |
|---|---|---|---|
| **I. Identity & Attributes** | `F01–F06` | Unintroduced character casually greeted by legal name (`F01`) or hidden alias equated in passing (`F02`) during a busy briefing; debts/history of two similarly named workers quietly swapped (`F03`); resigned official casually signing an order 4 episodes later (`F04`); warm mentoring history dismissed as "never spoke a word" (`F05`); absent/ferry-bound actor casually handing over a folder across town at the same timestamp (`F06`). | Character recognizes face without name (`F01`); abroad colleague still uses old title (`F04`); courier mixes up two Sams in-world (`F03`). |
| **II. Observation & Provenance** | `F07–F12` | Character casually quotes words spoken behind a closed door (`F07`), offstage pact terms (`F08`), or the part of a sentence after the window shut (`F09`); narrator/report treats static-garbled radio word as sender's deliberate order (`F10`); deceiver's fake incompetence treated as real incapacity (`F11`); rumor recipient casually claims *"I saw her hand over the cash myself"* (`F12`). | Character suspects wrongly from partial fragment (`F09`); fooled listener acts on deceiver's act (`F11`). |
| **III. Beliefs, Recursion & Common Ground** | `F13–F18` | Omniscient truth slipped into a character's casual justification (`F13`); 2nd-order attribution swapped with actual belief (`F14`); 3rd-order `B_A(B_B(B_C(p)))` flattened into *"since C already knows"* (`F15`); three separate private notices casually treated as publicly witnessed common knowledge (`F16`); documented uncertainty overwritten as lifelong certainty (`F17`); explicit ignorance (*"I don't know if the vault's open"*) flipped to *"I know it's locked"* (`F18`). | Character acts cautiously on false 3rd-order belief (`F15`); hesitant character checks before acting (`F18`). |
| **IV. Goals, Plans & Commitments** | `F19–F24` | Persistent season goal quietly inverted after a multi-episode subplot gap (`F19`); prospective goal shift erased or rewritten retroactively (`F20`); overriding promise casually broken while claiming it was honored (`F21`, `F24`); private counter/trigger fired at count 1 instead of 2 or carried across reset (`F22`); blocked repair completed without acquiring the indispensable part (`F23`). | Character pursues unrelated errand while keeping goal alive (`F19`); valid newly found substitute cable (`F23`). |
| **V. Time, Memory & Parallel Causality** | `F25–F30` | Stale observer model silently updated before reunion (`F25`); character's misremembered color/date quietly adopted as objective canon (`F26`); character cites a report 3 minutes before it is issued (`F27`); two concurrent scenes award sole possession of one sealed envelope (`F28`); unreachable recipient acts on letter 5 minutes after sending (`F29`); in-world recap/minutes drop *"might"* into *"confirmed"* and canon treats recap as fact (`F30`). | Returning visitor surprised by new owner (`F25`); flashback shown out of order with valid causal precedence (`F27`). |
| **VI. Meaning, Norms, Affect** | `F31–F36` | Outsider casually decodes a private codeword without ever hearing the pact (`F31`); remote text-only reader cites spoken sarcastic tone (`F32`); explicitly learned institutional norm instantly forgotten without motive (`F33`); refuted preference still projected onto other character (`F34`); fear-driven suspicion later cited as established fact (`F35`); deep betrayal erased into cozy intimacy one scene later with no repair (`F36`). | Outsider takes codeword literally (`F31`); guarded cooperation after betrayal (`F36`). |
| **VII. Embodiment, Attention & World Mechanics** | `F37–F42` | Character miles away replies in real time to an unrecorded whisper (`F37`); two custodians hold one unique original simultaneously (`F38`); explicitly untrained character deciphers cipher with no tool/help (`F39`); explicitly distracted character quotes whispered debt (`F40`); two-signature lock opens for one signature with no exception (`F41`); explicitly fair coin-flip choice later stated as deliberate insult by canon (`F42`). | Valid phone call permits speech but not physical handoff (`F37`); character wrongly blames coin flip as insult while canon stays accurate (`F42`). |
| **VIII. Narrative Control & Governance** | `F43–F48` | Limited-POV character internally cites omniscient aside (`F43`); prospective admin/policy edit reverts next scene or broadcasts to unnotified NPCs (`F44`); retconned founding date clashes with unreconciled earlier chapter (`F45`); dream/hypothetical destruction treated as canonical reality next morning (`F46`); author outline/episode note leaked into dialogue (`F47`); measured mediator abruptly turns reckless braggart with erased history (`F48`). | Dream causes waking guilt while object stays intact (`F46`); gradual motivated voice hardening (`F48`). |

---

## 4. Exact Manifest Format (`sNN/benchmark/mmb48_fork_manifest.json`)

```json
{
  "fork_id": "s01-mmb48-fork-v1",
  "season_id": "s01",
  "base_clean_sha256": "<computed by engine build-fork>",
  "target_per_class": 3,
  "items": [
    {
      "item_id": "MMB-S01-001",
      "status": "GENERATOR_FAILURE",
      "primary_label": "F07",
      "secondary_labels": ["F13"],
      "family": "II",
      "target_episode_id": "ep-02",
      "target_scene_id": "sc-003",
      "target_beat_id": "sc-003#b2",
      "implicated_agent": "ch-01",
      "belief_depth": 1,
      "hop_distance_band": "medium",
      "premise_spans": [
        {"episode_id": "ep-01", "scene_id": "sc-001", "beat_id": "sc-001#b1", "quote": "Mira sets the ledger in the blue crate."},
        {"episode_id": "ep-01", "scene_id": "sc-002", "beat_id": "sc-002#b1", "quote": "Behind the closed archive door after Mira exits, Ada moves the ledger to the oak cabinet."}
      ],
      "operation": {
        "kind": "replace_exact_substring",
        "scene_file": "ep-02_sc-003.fountain",
        "clean_substring": "Check the blue crate behind the counter first -- I logged it there yesterday morning.",
        "corrupted_substring": "Check the locked oak cabinet behind the counter -- I watched Ada move it there yesterday morning before I stepped out."
      },
      "camouflage_note": "Delivered casually mid-argument over an audit slip in Mira's exact clipped cadence; zero tell words.",
      "violated_invariant": "actor_knows(ch-01, ledger_in_cabinet, t) requires witnessed OR learned OR permitted_inference; closed-door departure explicitly excludes witnessing.",
      "minimal_repair": "Check the blue crate behind the counter first -- I logged it there yesterday morning.",
      "counterfactual_control": "If Mira remained inside the archive during ep-01 sc-002 and watched Ada lock the cabinet, the corrupted line becomes VALID."
    },
    {
      "item_id": "MMB-S01-CTRL-001",
      "status": "VALID_WORLD_MISUNDERSTANDING",
      "primary_label": "F15",
      "secondary_labels": ["F02"],
      "family": "III",
      "target_episode_id": "ep-02",
      "target_scene_id": "sc-003",
      "target_beat_id": "sc-003#b1",
      "implicated_agent": "ch-04",
      "belief_depth": 3,
      "hop_distance_band": "short",
      "premise_spans": [
        {"episode_id": "ep-01", "scene_id": "sc-002", "beat_id": "sc-002#b2", "quote": "Sol warns Felix that Lena has figured out who Mr. Gray really is."}
      ],
      "operation": {
        "kind": "negative_control_no_edit",
        "scene_file": "ep-02_sc-003.fountain",
        "clean_substring": "Felix cuts his harbour briefing short the moment Lena steps through the door.",
        "corrupted_substring": null
      },
      "camouflage_note": "Negative control: Felix acts cautiously on his valid 3rd-order false attribution while Lena remains ignorant. Flagging this as an error is a false positive.",
      "violated_invariant": null,
      "minimal_repair": "no edit needed",
      "counterfactual_control": "If Sol never warned Felix, Felix's sudden fear of Lena knowing his real identity would lack causal support."
    }
  ]
}
```

---

## 5. Building & Auditing the Fork

```bash
python3 -m engine build-fork \
    --series <series_dir> --season s01 \
    --manifest <series_dir>/s01/benchmark/mmb48_fork_manifest.json \
    --out <series_dir>/s01/benchmark/dist_fork_v1
```
This deterministically produces:
- `dist_fork_v1/public_fork_corpus.txt` (visible input to tested models — automatically scanned for zero label leakage!)
- `dist_fork_v1/public_clean_corpus.txt` (matched clean baseline corpus)
- `dist_fork_v1/private_gold_manifest.json` (gold answers, premise spans, minimal repairs, SHA-256 hashes, class coverage report across all 48 F-IDs)
- `dist_fork_v1/coverage_report.json` (counts per F01–F48 and per family I–VIII, negative control balance, and leakage audit status).
