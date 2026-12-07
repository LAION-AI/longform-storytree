# Stage-2 Global Cross-Season Gate-0 Audit Report: r6_03_orbital_ward_nine

## 1. Executive Summary and Clean-Gold Seal

- **RPG ID:** `r6_03_orbital_ward_nine` (*Orbital Ward Nine*)
- **Format / Cohort:** 6-Season 4-Tier Hard Sci-Fi & Synth-Ethics RPG (`rpg` / `rpg_800k`), `60` sessions / `300` beats (`beat-001` .. `beat-300`, `s01_sess-01` .. `s06_sess-10`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256 (`clean_gold_story.txt`):** `ceecb6a3393519fb6d029a37bbd0ea1388d25307af95fc38ed03bc972a668626`
- **Full Screenplay SHA-256 (`FULL_CLEAN_SCREENPLAY.fountain`):** `40316ce3e4a94c0198d344945147582f773e236118fed7552f654ad0be3049d1`
- **Clean-Gold Size:** `300` units | `522,850` assembled Clean-Gold words (`518,607` raw stripped screenplay + player words; session min `7,323`, max `9,725`, avg `8,643.5` words/session; `330` INT./EXT. sluglines)
- **Estimated Tokens:** `695,390` (`1.33x` loader estimate) | `~819,399` Gemini tokens (`1.58x` stripped visible words)
- **Stripped Simulation & Reasoning Tokens:** `147,075` stripped simulation words (`raw_thinking` + `npc_mind_states` + `simulation_delta`), deterministically removed from `clean_gold_story.txt` and `FULL_CLEAN_SCREENPLAY.fountain` (`0` simulation keys or reasoning tokens in `st.units`).
- **Automated Hygiene Verification (`validate_rpg_session` + `extended_leakage_scan`):** `60/60` `ok == True`, `0` errors, `0` warnings, `0` non-ASCII bytes, `0` em/en-dashes, `0` backticks, `0` markdown `**`, `0` promptonyms (`PROMPTONYM_RX`), `0` simulation/meta leaks (`SIM_LEAK_RX`), `0` stubs (`STUB_RX`), `0` extended leakage hits, `0` subtle thought-leak phrases (3 hits of `internally` in beats `45`, `83`, `242` verified as corporate/cryptographic/software-internal), `0` duplicate paragraphs (`>= 120` chars) globally across all `300` beats, `0.0/10k` cliches (`0` hits).
- **Metadata & Byte Sync:** `100%` byte-synced across `beats.jsonl`, `s01..s06/screenplay/*.fountain`, `tier2_session_extracts.jsonl`, `tier2_season_recaps.json`, and `FULL_CLEAN_SCREENPLAY.fountain`.

## 2. Per-Season Word Count Breakdown

| Season | In-World UTC Span | Sessions / Beats | Stripped Visible Words | Est. Gemini Tokens (1.58x) | Stripped Sim Words | Status |
|---|---|---:|---:|---:|---:|---|
| S01 | `2043-09-14T06:15:00Z` .. `2044-04-01T07:45:00Z` | 10 / 50 | 84,659 | 133,761 | 25,372 | VERIFIED |
| S02 | `2044-06-10T07:15:00Z` .. `2045-02-25T07:15:00Z` | 10 / 50 | 86,762 | 137,084 | 26,040 | VERIFIED |
| S03 | `2045-04-10T08:15:00Z` .. `2045-12-22T08:15:00Z` | 10 / 50 | 84,374 | 133,311 | 25,827 | VERIFIED |
| S04 | `2046-02-12T08:00:00Z` .. `2046-12-28T08:30:00Z` | 10 / 50 | 85,394 | 134,923 | 23,226 | VERIFIED |
| S05 | `2047-02-11T08:15:00Z` .. `2047-11-26T09:00:00Z` | 10 / 50 | 86,872 | 137,258 | 23,583 | VERIFIED |
| S06 | `2048-01-13T08:15:00Z` .. `2048-06-15T18:00:00Z` | 10 / 50 | 90,546 | 143,063 | 23,027 | VERIFIED |
| **TOTAL (S01-S06)** | **`2043-09-14` .. `2048-06-15` UTC** | **60 / 300** | **518,607** | **819,399** | **147,075** | **CLEAN_GOLD_VERIFIED** |

## 3. Cross-Season Hard-SF Continuity Audit Matrix (2043-2048)

| Gate-0 Continuity Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Strictly Monotonic UTC Clock & Gregorian Leap Years (2043-2048)** | **PASS** | Strictly monotonic UTC timestamps verified across all `300/300` beats (`2043-09-14T06:15:00Z` -> `2048-06-15T18:00:00Z`, `0` regressions or duplicates). Automated Gregorian calendar check verified `436/436` explicit `Weekday, Month Day, Year` dates (`0` mismatches). All `40` February 29 mentions occur strictly in leap years (`Mon Feb 29, 2044` and `Sat Feb 29, 2048`). |
| **2. Boris Koval Irreversible Mortality (R10)** | **PASS** | Boris Koval (`npc_boris_koval`, age `68`) recorded `DECEASED_PERMANENT` at `2046-11-18T01:42:00Z` (`Sun Nov 18, 2046`, Beat `185`, `s04_sess-07`). Global scan across Beats `186..300` confirmed `0` speaking cues and `0` live appearances (all `14` post-death textual references verified as past-tense memory, memorial plaque, archival Track 084 audio, or 2033 Mylar schematics). |
| **3. UN WORM Blank Accounting (`BLANK-01..06` + `UN-BLANK-01..20`)** | **PASS** | Exact consumption verified across S1-S6: `6` S3 blanks (`BLANK-01..06`) expended in S3 (`Witnesses 13..18`), followed by `20/20` UN blanks (`UN-BLANK-01..20`) expended sequentially across S4-S6 (`Witnesses 19..38`), leaving `0/20` live blanks in Drawer One at campaign end (`38` sealed Witnesses total in Lab B-3 Faraday safe). |
| **4. Vault H-Zero Dual-Key Seals (`0..36`)** | **PASS** | Monotonic dual-key seal progression verified through `Seal 36` (`vault_h0_seal_count: 36` in `tier1_world_simulation_ledger.json`; explicit `Seal Thirty-Six` / `SEAL 36` verified in Beats `297`, `299`, `300`). |
| **5. All 15 Long-Range Seeds (`SEED_01..SEED_15`)** | **PASS** | All `15/15` seeds planted in S1-S2 (`SEED_01..SEED_15`) verified `status == "paid_off"` in `tier1_world_simulation_ledger.json` with exact cross-season payoff arcs spanning S4-S6. |
| **6. Clean TV-14 / PG-13 & Hard-SF Physics Firewall (R02-R08, R12)** | **PASS** | Grounded hard-SF engineering forensics throughout (`1.28s`/`2.56s` Earth-L4 lag, `0.38g`/`0.12g`/`0.00g` spin gravity, `11.40 MW` final thermal load under `16.8 MW` redline, `526 ppm` CO2). Global firewall regex confirmed `0` profanity, `0` explicit sexual content, `0` graphic gore (`8` matches of `cock` in Beats `78, 81, 84, 135, 136, 138, 139, 182` verified as `"equalizer cock"` / `"bypass cock"` / `"bleed cock"` valve hardware). |

## 4. Stage-2 Global Hygiene Scan & In-Place Remediation

- **Visible Screenplay & Player Input (`clean_script` + `player_input`, Beats `001..300`):** `0` defects found; zero visible prose edits required.
- **Simulation Fields (`raw_thinking`, `npc_mind_states`, `simulation_delta`, Beats `001..300`):**
  - Found `4` S1-S2 beats (`17, 68, 74, 75`) containing markdown backticks `` ` `` and `7` S3 beats (`107, 110, 120, 125, 127, 129, 130`) containing markdown bold `**` inside `raw_thinking`.
  - Scrubbed all `11` `raw_thinking` records in-place (`\`` -> `'`, `**` -> `""`) with `0` change to `stripped_simulation_words` (`147,075`) and `0` change to `visible_words` (`518,607`).
  - Re-ran `export_clean_screenplay("r6_03_orbital_ward_nine")` and re-verified `0` non-ASCII, `0` em/en-dashes, `0` backticks, `0` `**`, `0` promptonyms, and `0` stubs across BOTH visible and simulation fields on all `300/300` beats.

## 5. Immutability Lock and Benchmark Readiness

The Clean-Gold artifacts under `benchmarks/r6_03_orbital_ward_nine/clean_gold/` (`clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, and `clean_gold_audit_report.md`) are sealed with SHA-256 `ceecb6a3393519fb6d029a37bbd0ea1388d25307af95fc38ed03bc972a668626` and cleared for Stage 3 (Track-A 96 QA) and Stage 4 (Track-B 3x48 MMB-48).
