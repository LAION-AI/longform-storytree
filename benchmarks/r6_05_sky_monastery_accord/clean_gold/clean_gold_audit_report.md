# Stage-2 Global Cross-Season Gate-0 Audit Report: r6_05_sky_monastery_accord

## 1. Executive Summary and Clean-Gold Seal

- **RPG ID:** `r6_05_sky_monastery_accord` (*The Sky-Monastery Accord*)
- **Format / Cohort:** 6-Season 4-Tier Elemental Martial-Arts & Geopolitical Journey RPG (`rpg` / `rpg_800k`), `60` sessions / `300` beats (`s01_sess-01` .. `s06_sess-10`, `beat-001` .. `beat-300`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256 (`clean_gold_story.txt`):** `ba00efb86ac17a320f77cf332790c34b2d6958892de2da3aa9d93112cff3bcde`
- **Full Screenplay SHA-256 (`FULL_CLEAN_SCREENPLAY.fountain`):** `7f1fa37f3a5e08a67b62e5676fac6a9c6e8b3c1360b7a711adcc3f73518bd81a`
- **Clean-Gold Size:** `300` units (`beat-001`..`beat-300`) | `525,644` assembled Clean-Gold words (`519,392` raw stripped visible beat words across `60` sessions; session min `7,274`, max `9,631`, avg `8,656.5` words/session; `479` INT./EXT. sluglines)
- **Estimated Tokens:** `699,107` (`1.33x` loader estimate) | `~820,639` Gemini tokens (`1.58x` raw stripped visible words)
- **Stripped Simulation & Reasoning Tokens:** `140,312` words (`raw_thinking`, `npc_mind_states`, `simulation_delta`) deterministically stripped; `0` simulation keys or reasoning tokens present in `clean_gold_story.txt`, `clean_gold_units.json`, `st.units`, or `FULL_CLEAN_SCREENPLAY.fountain`.
- **Automated Hygiene Verification (`validate_rpg_session` + `extended_leakage_scan`):** `60/60` sessions `ok == True`, `0` errors, `0` warnings, `0` non-ASCII bytes, `0` em/en-dashes, `0` backticks, `0` markdown `**`, `0` promptonyms (`PROMPTONYM_RX`), `0` simulation/meta leaks (`SIM_LEAK_RX` + `extended_leakage_scan`), `0` stubs (`STUB_RX`), `0` internal-thought-leak phrases (`1` idiomatic external match `"when he thought nobody was looking"` in Beat `32`), `0` global duplicate paragraphs (`>= 120` chars) across all `300` beats, `0.0/10k` cliches (`0` hits).
- **Metadata & Byte Sync:** `100%` byte-synced across `beats.jsonl` (post-fix of 6 stale S5 beat metadata entries), `s01..s06/screenplay/*.fountain` (60 files), `FULL_CLEAN_SCREENPLAY.fountain`, `tier2_session_extracts.jsonl` (60 rows), `tier2_season_recaps.json` (6 sealed seasons), and `tier1_world_simulation_ledger.json` (`last_ingested_session == "s06_sess-10"`, `last_ingested_beat_id == 300`).

## 2. Per-Season Word Count & Token Breakdown (Post-Scrub)

| Season | Span (In-World SA) | Sessions / Beats | Stripped Visible Words | Est. Gemini Tokens (1.58x) | Stripped Sim Words | Sluglines | Status |
|---|---|---:|---:|---:|---:|---:|---|
| S01: Book 1: The Barometer of Fractured Winds | `Y112 SA, 04 Galewake` .. `28 Raincrest` | 10 / 50 (001-050) | 86,137 | 136,096 | 15,285 | 66 | VERIFIED |
| S02: Book 2: Canals of Silt and Cinder | `Y112 SA, 03 Suncrest` .. `26 Amberwind` | 10 / 50 (051-100) | 87,963 | 138,982 | 31,782 | 59 | VERIFIED |
| S03: Book 3: The Lunar-Tide Eclipse | `Y112 SA, 05 Cinderleaf` .. `Y113 SA, 22 Suncrest` | 10 / 50 (101-150) | 82,643 | 130,576 | 25,701 | 91 | VERIFIED |
| S04: Book 4: Tribunal of the Quarry-Senate | `Y113 SA, 02 Hearthhigh` .. `Y114 SA, 10 Galewake` | 10 / 50 (151-200) | 85,717 | 135,433 | 23,953 | 99 | VERIFIED |
| S05: Book 5: The Ash-Eclipse and the Crucible | `Y114 SA, 18 Galewake` .. `18 Siltfall` | 10 / 50 (201-250) | 86,706 | 136,995 | 22,980 | 82 | VERIFIED |
| S06: Book 6: The Sky-Monastery Accord | `Y114 SA, 15 Amberwind` .. `Y115 SA, 24 Galewake` | 10 / 50 (251-300) | 90,226 | 142,557 | 20,611 | 82 | VERIFIED |
| **TOTAL (S01-S06)** | **`Y112 SA, 04 Galewake` .. `Y115 SA, 24 Galewake`** | **60 / 300** | **519,392** | **820,639** | **140,312** | **479** | **CLEAN_GOLD_VERIFIED** |

## 3. Cross-Season Continuity Audit Matrix (Y112-Y115 SA)

| Gate-0 Continuity Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Sky-Accord Calendar (`Y112-Y115 SA`), Hexad `(day-1)%6` & Zero-Gregorian Policy (R01)** | **PASS** | Automated sweep across all `300/300` `in_world_timestamp` entries and all inline `DD Month (Hexad)` citations verified strictly monotonic progression (`Y112 SA, 04 Galewake (Kilnday), First Bell` -> `Y115 SA, 24 Galewake (Restday), First Bell`) with `0` hexad `(day-1)%6` mismatches (`Windday..Restday`) and `0` clock regressions. Zero Gregorian month or weekday names across all `300` beats (`2` hits of capitalized `"May"` in Beats `148` and `150` verified as English modal optative `"May your footsteps..."` / `"May four elements..."`; `0` date-context lowercase `"may"` hits). |
| **2. Exact Birthdate Cast Aging Across 19 Cast (`R02`)** | **PASS** | Automated scan of `334/334` parenthetical `Name (AGE)` cues across all `19` tracked cast members (`Taro Windward` + `18` NPCs) plus written-out age references verified exact birthday aging across `Y112-Y115 SA` (`0` mismatches after repairing `1` off-by-one slip in Beat `187`: `Daria Kilnspark (17)` -> `(18)` following her `11 Frostveil` birthday in Beat `186`). |
| **3. Blind Seismic-Sensing Purity for Mina Stonehand (`R05`)** | **PASS** | Targeted sentence-level, addressee-level, and Mina-dialogue visual/color audit across `001..300` verified zero visual perception leaks after patching `6` subtle early S1-S2 slips (Beats `26, 30, 31, 48, 88`: tactile/acoustic replacements for `"dark cliff / pale repair"`, `"our eyes and ears"`, `"look with Taro and Mina"`, `"green river"`, `"pale repatched blocks"`, and `"yellow sulfur"`). |
| **4. Pre-Industrial Elemental-Artisan Tech Ceiling (`R09`)** | **PASS** | Full vocabulary sweep across `001..300` verified zero industrial wire-signaling, broadcast transmitters, electrical circuits, or rifled firearms (`3` remaining `"cannon"` matches in Beats `256, 260, 262` verified as authentic bellfounding `"crown-cannon"` suspension loops) after scrubbing `14` S1-S6 anachronistic slips (`"two o'clock"`, `"around the clock"`, `"clock-spring"`, `"Convergence clock"`, `"thirty-day clock"`, `"council clock"`, `"clock-oil"`, `"clockwork"`, `"cannon-bronze"`, `"stopwatch"`, and `"electric"`). |
| **5. `Ash-Sovereign Circle` M2 Seal (`Beats 001..291`) & `15/15` Seeds (`R10`)** | **PASS** | Automated M2 leak scan confirmed `0` appearances of `"Ash-Sovereign"` / `"Ash-Sovereign Circle"` across `Beats 001..291` (`10` occurrences strictly in `Beats 292..300` upon unmasking). All `15/15` long-range seeds (`SEED_01..SEED_15`) verified `status == "PAID_OFF"` in `tier1_world_simulation_ledger.json`. |
| **6. Simulation-Separation & Leakage Hygiene** | **PASS** | `load_story("r6_05_sky_monastery_accord")` returned `300` units (`beat-001`..`beat-300`), `story_format == "rpg"`, `cohort == "rpg_800k"`, with `0` `raw_thinking`, `npc_mind_states`, `simulation_delta`, `SIM_LEAK_RX`, `PROMPTONYM_RX`, or `extended_leakage_scan` hits in `st.units` (`0` non-ASCII, `0` dashes, `0` backticks, `0` `**` across both visible and simulation fields in `beats.jsonl`). |

## 4. Surgical Stage-2 Remediations & Metadata Sync Applied

1. **S5 `beats.jsonl` Metadata Resync (`519,139` -> `519,393` pre-scrub -> `519,392` post-scrub):**
   - Identified the exact `+254`-word gap between `status_dashboard.py` (`519,139`) and `tier2_season_recaps.json` (`519,393`): `6` S5 beats (`211, 215, 235, 245, 249, 250`) carried stale `visible_words` values in `beats.jsonl` (`86,452` vs actual `86,706`), while `.fountain`, `tier2_session_extracts.jsonl`, and `tier2_season_recaps.json` held the true counts. Recomputed and synced `visible_words` and `stripped_simulation_words` on every beat in `beats.jsonl`.
2. **Visible Screenplay Continuity & Tech Scrub (`19` beats, `21` edits):**
   - **R05 Blind-Mina Purity (`5` beats, `6` edits):** Beats `26, 30, 31 (x2), 48, 88`.
   - **R09 Pre-Industrial Purity (`14` beats, `14` edits):** Beats `16, 31, 33, 40, 43, 64, 98, 143, 217, 219, 247, 263, 282, 294`.
   - **R02 Cast Aging (`1` beat, `1` edit):** Beat `187` (`Daria Kilnspark (17)` -> `(18)`).
3. **Simulation-Field Hygiene Scrub (`28` beats in `beats.jsonl`):**
   - Scrubbed all `` ` `` backticks (`21` `raw_thinking` beats + Beat `148` `npc_mind_states`), markdown `**` (`6` `raw_thinking` beats: `92, 95, 148, 150, 281, 282`), and `Kaelen` self-correction meta-notes (`3` `raw_thinking` beats: `279, 284, 285`).
4. **Full 4-Tier Re-Export & Re-Verification:**
   - Re-rendered all `60` `s01..s06/screenplay/*.fountain` files, re-synced `tier2_session_extracts.jsonl`, `tier2_season_recaps.json`, and `tier1_world_simulation_ledger.json`, re-exported `FULL_CLEAN_SCREENPLAY.fountain` via `export_clean_screenplay("r6_05_sky_monastery_accord")`, and re-verified `0` issues across all `300` beats (`visible` + `simulation`).

## 5. Immutability Lock and Benchmark Readiness

The Clean-Gold bundle under `benchmarks/r6_05_sky_monastery_accord/clean_gold/` (`clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, and `clean_gold_audit_report.md`) is now sealed with SHA-256 `ba00efb86ac17a320f77cf332790c34b2d6958892de2da3aa9d93112cff3bcde` and cleared for Stage 3 (Track-A 96/192 QA) and Stage 4 (Track-B 3x48/5x48 MMB-48).
