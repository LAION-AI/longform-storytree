# Stage-2 Global Cross-Season Gate-0 Audit Report: r6_02_iron_marches_440

## 1. Executive Summary and Clean-Gold Seal

- **RPG ID:** `r6_02_iron_marches_440` (*Chronicle of the Iron Marches*)
- **Format / Cohort:** 6-Season 800k-Token Dual-Record RPG Rollout (`rpg` / `rpg_800k`), 60 sessions / 300 beats (`s01_sess-01` .. `s06_sess-10`, `beat-001` .. `beat-300`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `26878f0dd96bd9b4e3b5237fa409b5fdac6ab1067d64bfce8e3764dd9afcbad4`
- **FULL_CLEAN_SCREENPLAY.fountain SHA-256:** `d1494b4b7fd2c03f1aebcb48a0556b18567f0d08add3b75b83d6ad7a3bf8bca9`
- **Clean-Gold Size:** `300` units (`beat-001`..`beat-300`) | `522,189` assembled Clean-Gold words (`516,481` raw stripped beat words across `60` sessions; min `7,312`, max `9,719`, avg `8,608.0` words/session; `887` INT./EXT. sluglines)
- **Estimated Tokens:** `694,511` (`1.33x` loader estimate) | `~816,040` Gemini tokens (`1.58x` raw stripped beat words)
- **Stripped Simulation + Reasoning Words:** `137,372` words (`raw_thinking`, `npc_mind_states`, `simulation_delta`) deterministically stripped; `0` simulation/reasoning tokens present in `clean_gold_story.txt`, `clean_gold_units.json`, or `FULL_CLEAN_SCREENPLAY.fountain`.
- **Automated Hygiene Verification (`validate_rpg_session` + `extended_leakage_scan`):** `60/60` sessions `ok == True`, `0` errors, `0` warnings, `0` non-ASCII bytes, `0` em/en-dashes, `0` backticks, `0` markdown `**`, `0` promptonyms (`PROMPTONYM_RX`), `0` simulation/meta leaks (`SIM_LEAK_RX` + `extended_leakage_scan`), `0` subtle internal-thought verbs, `0` stubs (`STUB_RX`), `0` global duplicate paragraphs (`>= 120` chars) across all 300 beats, `0.0/10k` cliches (`CLICHE_RX`).
- **Metadata & File Sync:** `100%` byte-synced across `beats.jsonl`, `s01..s06/screenplay/*.fountain` (60 files), `FULL_CLEAN_SCREENPLAY.fountain`, `tier2_session_extracts.jsonl` (60 rows), `tier2_season_recaps.json` (6 sealed seasons), and `tier1_world_simulation_ledger.json` (`last_ingested_session == "s06_sess-10"`, `last_ingested_beat_id == 300`).

## 2. Per-Season Word Count & Token Breakdown (Post-Scrub)

| Season | Span (In-World IM) | Sessions / Beats | Stripped Visible Words | Est. Gemini Tokens (1.58x) | Stripped Sim Words | Sluglines | Status |
|---|---|---:|---:|---:|---:|---:|---|
| S01: The Ruined Chain | 4 Thawbreak 440 IM - 24 Ashnight 440 IM | 10 / 50 (001-050) | 86,459 | 136,605 | 25,073 | 108 | VERIFIED |
| S02: The Salt and Ore Ledger | 6 Thawbreak 441 IM - 21 Deepfrost 441 IM | 10 / 50 (051-100) | 85,371 | 134,886 | 23,969 | 109 | VERIFIED |
| S03: The Broken Truce | 3 Thawbreak 442 IM - 26 Deepfrost 442 IM | 10 / 50 (101-150) | 82,479 | 130,317 | 23,755 | 145 | VERIFIED |
| S04: The Year of Ash and Grain | 5 Thawbreak 443 IM - 27 Deepfrost 443 IM | 10 / 50 (151-200) | 85,184 | 134,591 | 23,558 | 132 | VERIFIED |
| S05: The Leap-Year Siege | 4 Thawbreak 444 IM - Anvil-Halt 444 IM | 10 / 50 (201-250) | 86,255 | 136,283 | 21,724 | 187 | VERIFIED |
| S06: The Iron Accord | 2 Thawbreak 445 IM - 25 Deepfrost 445 IM | 10 / 50 (251-300) | 90,733 | 143,358 | 19,293 | 206 | VERIFIED |
| **TOTAL (S01-S06)** | **4 Thawbreak 440 IM - 25 Deepfrost 445 IM** | **60 / 300** | **516,481** | **816,040** | **137,372** | **887** | **CLEAN_GOLD_VERIFIED** |

## 3. Cross-Season Continuity Audit Matrix (440-445 IM)

| Gate-0 Continuity Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Custom Iron-Marches Calendar (440-445 IM) & Zero-Gregorian Policy** | **PASS** | Automated sweep across all `300/300` `in_world_timestamp` entries verified `0` calendar errors, strictly monotonic progression across `440 IM` (361d leap year), `441-443 IM` (360d each), `444 IM` (361d leap year closing cleanly on `Anvil-Halt 444 IM (Intercalary Truce-Day)` in Beats `247-250`), and `445 IM` (`2 Thawbreak` through `25 Deepfrost`), with exact 7-day cycle weekday math (`Smithtide`..`Hearthrest`). Case-insensitive scan across all `300` `clean_script` and `player_input` entries confirmed `0` Gregorian month or weekday names (`January..December`, `Monday..Sunday`). |
| **2. Strict 22+ Adult Firewall (R12)** | **PASS** | Automated scan of all parenthetical and explicit numeric/word age tags across `300` beats verified `0` underage characters participating in romantic, political, or violent intrigue (`0` `<22` on-stage character age cues; `22+` baseline in `440 IM` aging cleanly `+1/yr` to `445 IM`). |
| **3. Permanent R05 Mortality (27 Fallen Comrades + 3 Slain Antagonists)** | **PASS** | Verified `0` post-death speaking cues and `0` live reappearances across all `27` fallen comrades honored on Beat `296` (`Halbert Redmayne`, `Bramley`, `Edric`, `Oswin Ostwick`, `Duke Roland Ostwick`, `Piers`, `Jory`, `Cale`, `Corporal Daven`, `Harlan`, `Darrow`, `Redvers`, `Torben`, `Rolf`, `Finch`, `Barden`, `Halden`, `Kemp`, `Oakhurst`, `Stannard`, `Dorn`, `Verrill`, `Cole`, `Wulfric`, `Corporal Koren`, `Bracken`, `Orin`) plus slain antagonists (`Steward Osric Bell`, `Lord Cedric Durnham`, `Factor Gideon Craddock`). Post-death `Name (AGE)` hits occur strictly in shroud burial (`Beat 140`) and memorial roll-call (`Beat 144`). |
| **4. All 15 Long-Range Seeds (`SEED_01..SEED_15`) & Tier 1 Ledger Sync** | **PASS** | `15/15` seeds verified resolved in `tier1_world_simulation_ledger.json` (`seed_tracker` entries all `resolved_payoff_complete` / `resolved_final_payoff_complete`), `couriers_in_transit == []`, `sealed_seasons` length `6` (`s01..s06`), and `current_in_world_timestamp == "25 Deepfrost 445 IM (Smithtide), Dusk"`. |
| **5. Simulation-Separation & Leakage Hygiene** | **PASS** | `load_story("r6_02_iron_marches_440")` returned `300` units (`beat-001`..`beat-300`), `story_format == "rpg"`, `cohort == "rpg_800k"`, with `0` `raw_thinking`, `npc_mind_states`, `simulation_delta`, `SIM_LEAK_RX`, or `extended_leakage_scan` hits. |

## 4. Surgical Legacy Simulation-Field Hygiene Scrub Applied

Visible screenplay prose (`clean_script` and `player_input`) across all `300` beats required **zero** edits (`FULL_CLEAN_SCREENPLAY.fountain` SHA-256 remained bit-identical at `d1494b4b7fd2c03f1aebcb48a0556b18567f0d08add3b75b83d6ad7a3bf8bca9`). To enforce pure ASCII and zero-markdown hygiene in internal simulation records as well, `29` legacy `raw_thinking` entries (`Beats 10, 20, 24, 30, 33, 37, 40, 43, 45, 48, 50, 63, 67, 74, 104, 105, 106, 110, 120, 123, 125, 127, 128, 129, 130, 134, 143, 148, 234`) were scrubbed in-place:

1. **Non-ASCII Normalization (8 beats in S1-S3):** Replaced `≈` with `~` (Beat `10`), `—` with `--` (Beats `30, 37, 105`), and `é` in `cliché` with `e` (Beats `33, 67, 104, 106`).
2. **Backtick & Markdown-Bold Removal (24 beats in S1-S3 & Beat 234):** Stripped stray `` ` `` and `**` formatting markers in `raw_thinking` (`word_diff == 0` across all 29 beats, `stripped_simulation_words == 137,372` unchanged).
3. **Full Resync & Re-Verification:** Re-synced `s01..s06/screenplay/*.fountain`, `tier2_session_extracts.jsonl`, and `FULL_CLEAN_SCREENPLAY.fountain`, then re-verified `60/60` `validate_rpg_session` passes and `0` hygiene issues across both visible and simulation fields on all `300` beats.

## 5. Immutability Lock and Benchmark Readiness

The Clean-Gold bundle under `benchmarks/r6_02_iron_marches_440/clean_gold/` (`clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, and `clean_gold_audit_report.md`) is now sealed with SHA-256 `26878f0dd96bd9b4e3b5237fa409b5fdac6ab1067d64bfce8e3764dd9afcbad4` and cleared for Stage 3 (Track-A 96 QA) and Stage 4 (Track-B 3x48 MMB-48).
