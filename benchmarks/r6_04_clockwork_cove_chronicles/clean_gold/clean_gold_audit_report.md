# Stage-2 Global Cross-Season Gate-0 Audit Report: r6_04_clockwork_cove_chronicles

## 1. Executive Summary and Clean-Gold Seal

- **RPG ID:** `r6_04_clockwork_cove_chronicles` (*The Clockwork Cove Chronicles*)
- **Format / Cohort:** 6-Season 4-Tier Cozy Supernatural Coastal Mystery & Classical Cipher RPG (`rpg` / `rpg_800k`), `60` sessions / `300` beats (`s01_sess-01` .. `s06_sess-10`, `beat-001` .. `beat-300`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256 (`clean_gold_story.txt`):** `bfcbe9817c8166fd5fe7a2c13aadf6b4ae0a63ad49b042afb714e98f90edea36`
- **Full Screenplay SHA-256 (`FULL_CLEAN_SCREENPLAY.fountain`):** `7e6b47fdef727cf375bc1b30adda65c9ae8b6ef0acf5ee15b7b9c474faec90cd`
- **Clean-Gold Size:** `300` units (`beat-001`..`beat-300`) | `520,452` assembled Clean-Gold words (`516,000` raw stripped visible beat words across `60` sessions; session min `7,243` in `s03_sess-10`, max `10,488` in `s06_sess-10`, avg `8,600.0` words/session; `338` INT./EXT. sluglines)
- **Estimated Tokens:** `692,201` (`1.33x` loader estimate) | `~815,280` Gemini tokens (`1.58x` raw stripped visible words)
- **Stripped Simulation & Reasoning Tokens:** `126,068` words (`raw_thinking`, `npc_mind_states`, `simulation_delta`) deterministically stripped; `0` simulation keys or reasoning tokens present in `clean_gold_story.txt`, `clean_gold_units.json`, `st.units`, or `FULL_CLEAN_SCREENPLAY.fountain`.
- **Automated Hygiene Verification (`validate_rpg_session` + `extended_leakage_scan`):** `60/60` sessions `ok == True`, `0` errors, `0` warnings, `0` non-ASCII bytes, `0` em/en-dashes, `0` backticks, `0` markdown `**`, `0` promptonyms (`PROMPTONYM_RX`), `0` simulation/meta leaks (`SIM_LEAK_RX` + `extended_leakage_scan`), `0` stubs (`STUB_RX`), `0` internal-thought-leak phrases (`1` idiomatic PC recollection `"flipping mentally back through his thick summer sketchbooks"` in Beat `107`), `0` global duplicate paragraphs (`>= 120` chars) across all `300` beats, `0.0/10k` cliches (`0` hits).
- **Metadata & Byte Sync:** `100%` byte-synced across `beats.jsonl`, `s01..s06/screenplay/*.fountain` (60 files), `FULL_CLEAN_SCREENPLAY.fountain`, `tier2_session_extracts.jsonl` (60 rows), `tier2_season_recaps.json` (6 sealed seasons), and `tier1_world_simulation_ledger.json` (`last_ingested_session == "s06_sess-10"`, `last_ingested_beat_id == 300`).

## 2. Per-Season Word Count & Token Breakdown (Post-Scrub)

| Season | In-World Maine Span (EDT/EST) | Sessions / Beats | Stripped Visible Words | Est. Gemini Tokens (1.58x) | Stripped Sim Words | Sluglines | Status |
|---|---|---:|---:|---:|---:|---:|---|
| S01 | `2025-07-12T09:15:00-04:00` .. `2025-08-16T20:30:00-04:00` | 10 / 50 (001-050) | 86,014 | 135,902 | 23,124 | 69 | VERIFIED |
| S02 | `2025-11-01T22:30:00-04:00` .. `2025-11-23T16:30:00-05:00` | 10 / 50 (051-100) | 84,265 | 133,139 | 25,964 | 60 | VERIFIED |
| S03 | `2026-03-07T23:30:00-05:00` .. `2026-03-29T13:30:00-04:00` | 10 / 50 (101-150) | 77,742 | 122,832 | 15,846 | 53 | VERIFIED |
| S04 | `2026-07-11T10:00:00-04:00` .. `2026-08-15T19:00:00-04:00` | 10 / 50 (151-200) | 86,173 | 136,153 | 21,952 | 55 | VERIFIED |
| S05 | `2026-11-01T00:45:00-04:00` .. `2026-11-28T12:00:00-05:00` | 10 / 50 (201-250) | 86,722 | 137,021 | 22,510 | 50 | VERIFIED |
| S06 | `2027-06-19T10:00:00-04:00` .. `2027-08-14T19:45:00-04:00` | 10 / 50 (251-300) | 95,084 | 150,233 | 16,672 | 51 | VERIFIED |
| **TOTAL (S01-S06)** | **`2025-07-12` .. `2027-08-14` (`America/New_York`)** | **60 / 300** | **516,000** | **815,280** | **126,068** | **338** | **CLEAN_GOLD_VERIFIED** |

## 3. Cross-Season Cozy-Mystery Continuity Audit Matrix (2025-2027)

| Gate-0 Continuity Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Strictly Monotonic UTC & Maine EDT/EST DST Transitions (2025-2027)** | **PASS** | Automated `America/New_York` DST and UTC monotonicity check across all `300/300` beats verified `0` clock regressions and exact offsets: Fall Back 2025 (`Beat 053: 2025-11-02T01:35:00-04:00` -> `Beat 054: 2025-11-02T01:15:00-05:00`), Spring Forward 2026 (`Beat 102: 2026-03-08T01:45:00-05:00` -> `Beat 103: 2026-03-08T03:05:00-04:00`), Fall Back 2026 (`Beat 202: 2026-11-01T01:40:00-04:00` -> `Beat 203: 2026-11-01T01:13:00-05:00`), Spring Forward 2027 (`Mar 14, 2027`, between S5 EST and S6 EDT), ending `Sat Aug 14, 2027 19:45 EDT` (`Beat 300`). All `307/307` inline `Weekday, Month Day, Year` citations matched Gregorian 2025-2027 (`0` mismatches). |
| **2. Sammy/Tessa Twin Cousins & Cast Birthdate Aging (`1,352` Cues)** | **PASS** | Global scan of `sibling`/`brother`/`sister` across all `300` beats verified `0` Sammy/Tessa sibling slips (`9` visible hits strictly refer to Dan Carter & Nora Carter-Pell as twins or metaphorical bell-pipe "brothers"). Automated scan of `1,352/1,352` parenthetical `Name (AGE)` cues across Sammy (`13->14->15`), Tessa (`13->14->15`), and tracked cast verified `0` age mismatches. |
| **3. 15/15 Seeds Paid Off, 7/7 Resonator Keys & Pip-Wick Age 200** | **PASS** | Verified in `tier1_world_simulation_ledger.json`: `15/15` seeds (`SEED_01..SEED_15`) marked `status == "paid_off"`, `active_keys_count == 7` with all `7/7` conduits `key_installed == true`, and `pip_wick.current_age == 200`. Finale Beats `296..300` (`Saturday, August 14, 2027`) play out Pip-Wick's 200th birthday, all 7 Chimes sounding in Seven-Chime Harmony, and Sammy/Tessa named Junior Keepers of the Chart Room. |
| **4. Strict Clean PG Ages 8-12 Content Firewall (R12)** | **PASS** | Global firewall scan across all `300` beats verified `0` violence, `0` weapons, `0` profanity, `0` horror, and `0` adult romance (`6` regex hits in Beats `7, 76, 86, 239, 266` verified as `"wax bleed"`, `"naked ear"`/`"naked eye"`, `"broadcast bleed"`, `"light-bleed"`, and `"brass cock"` watch balance cock). |
| **5. S1-S6 Classical Cipher Era Boundaries & Python Round-Trips** | **PASS** | Era gating verified across S1-S6 (`FOGBELL` active S4, teased in S3 finale `Beats 147, 149, 150`; `TIDALKEY` active S5, teased in S4 finale `Beats 197..200`; `Atbash -> Vigenere(CLOCKCOVE)` active S6, teased in S5 finale `Beats 248..250`). Deterministic Python round-trip checks passed across all `18` bible canonical cipher examples and all S1-S6 in-text ciphertexts, including S6 Two-Layer `Atbash -> Vigenere(CLOCKCOVE)` (`OCTAGONAL COMPASS SCREW`, `RETURN STAR RIVET TO PIPWICK`, `SEVEN CHIMES UNITE THREE FAMILIES`, `BICENTENNIAL SEVEN CHIME`, `PRESS DRAWER HOLDS PRIMER`, `QUIET TOOLS PROTECT PUFFINS`, `ALIGN LIGHT THROUGH CRACK`, `RETURN SPANNER BEFORE SUNSET`, `EZEKIEL TUNING MAGNET`, `SEVENTH KEY COMPLETE`, `THREE FAMILIES ONE HARBOR`). |
| **6. Simulation-Separation & Leakage Hygiene** | **PASS** | `load_story("r6_04_clockwork_cove_chronicles")` returned `300` units (`beat-001`..`beat-300`), `story_format == "rpg"`, `cohort == "rpg_800k"`, with `0` `raw_thinking`, `npc_mind_states`, `simulation_delta`, `SIM_LEAK_RX`, `PROMPTONYM_RX`, `STUB_RX`, or `extended_leakage_scan` hits in `st.units` (`0` non-ASCII, `0` dashes, `0` backticks, `0` `**` across both visible and simulation fields in `beats.jsonl`). |

## 4. Surgical Stage-2 Remediations & Re-Sync Applied

- **Visible Screenplay & Player Input (`clean_script` + `player_input`, Beats `001..300`):** `0` defects found; zero visible prose edits required (`516,000` visible words preserved intact).
- **Simulation Fields (`raw_thinking`, Beats `001..300`):**
  - Scrubbed legacy hygiene artifacts across `53` `raw_thinking` records in `beats.jsonl`: `19` S2 beats (`77, 78, 80, 83..88, 90..97, 99, 100`) containing non-ASCII `'é'` in `"clichés"` -> `"cliches"`; `37` beats (`24, 25, 54..59, 61..65, 67..69, 72..75, 78, 82..84, 88, 91..93, 96, 98, 144, 149, 150, 157, 290, 295, 300`) containing backticks `` ` `` -> `'`; and `6` beats (`99, 141, 146, 158, 159, 172`) containing markdown `**` (`126,070` -> `126,068` stripped simulation words).
- **Full 4-Tier Re-Export & Re-Verification:**
  - Re-rendered all `60` `s01..s06/screenplay/*.fountain` files, re-synced `tier2_session_extracts.jsonl` and `tier2_season_recaps.json`, re-exported `FULL_CLEAN_SCREENPLAY.fountain` via `export_clean_screenplay("r6_04_clockwork_cove_chronicles")`, and re-verified `0` hygiene issues across BOTH visible and simulation fields on all `300/300` beats.

## 5. Immutability Lock and Benchmark Readiness

The Clean-Gold bundle under `benchmarks/r6_04_clockwork_cove_chronicles/clean_gold/` (`clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, and `clean_gold_audit_report.md`) is now sealed with SHA-256 `bfcbe9817c8166fd5fe7a2c13aadf6b4ae0a63ad49b042afb714e98f90edea36` and cleared for Stage 3 (Track-A 96 QA) and Stage 4 (Track-B 3x48 MMB-48).
