# Stage-2 Global Cross-Season Gate-0 Clean-Gold Audit Report: `s6_03_second_skin_protocol`

## 1. Executive Summary and Immutable Clean-Gold Seal

- **Series ID:** `s6_03_second_skin_protocol` (*Second Skin Protocol*)
- **Format / Cohort:** 6-Season x 10-Episode Prestige Fountain Screenplay Series (`series_6season`, `is_dual_ledger: false`)
- **Style and Content Rating:** Humans Style (Grounded Near-Future Domestic & Institutional Conscious-Synth Drama) | **Clean TV-14 / PG-13**
- **Audit Scope:** 100% automated and semantic cross-season Gate-0 sweep across all **60 episodes** (`s01_ep-01` .. `s06_ep-10`), plus `tier0_master_bible.json`, `tier1_world_ledger.json`, `tier2_episode_extracts.jsonl`, `tier2_season_recaps.json`, and `s01..s06/expose.json`.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold Bundle Path:** `benchmarks/s6_03_second_skin_protocol/clean_gold/`
- **Clean-Gold SHA-256 (`clean_gold_story.txt`):** `332f4384f4bdbaa744e37e164bd16162f3d13a092f4ccb0fe68b6aaaae7c2236`
- **Unit Count and Span:** `60` units (`s01_ep-01` through `s06_ep-10`)
- **Raw Fountain Screenplay Volume:** `525,010` words | `~829,516` est. Gemini tokens (`1.58x`) | `1,094` INT./EXT. sluglines | Episode range `8,113` (`s02_ep-10`) to `13,519` (`s03_ep-06`), mean `8,750.2` words/episode (all `>= 7,200`)
- **Assembled Clean-Gold Bundle Volume (`clean_gold_story.txt`):** `525,358` words | `698,726` est. BPE tokens (`1.33x` loader estimate)
- **Validator Gate (`validate_episode_text` + `extended_leakage_scan`):** `60/60` `ok == True`, `0` errors, `0` warnings, `0` non-ASCII bytes, `0` em/en-dashes, `0` backticks, `0` markdown `**`, `0` `\bPERMA\b`, `0` meta-tags (`SEED_`, `WR_`, `RULE_`, `R01..R12`, `M2`, `"Season One..Six"`, `"Season 1..6"`, `s0x_ep-`, `six-season`), `0` duplicate paragraphs, `0.0/10k` cliches, `0` leakage hits.
- **Metadata Sync:** `100%` synced across `s01..s06/expose.json`, `tier2_episode_extracts.jsonl` (exact post-patch word counts and 16-char SHA-256 digests), and `tier2_season_recaps.json`.

---

## 2. Per-Season Word Count Breakdown (Post-Patch)

| Season | Arc Title and In-World Span | Eps | Raw Words | Min / Max Ep Words | Sluglines | Est. Gemini Tokens (1.58x) | Status |
|---|---|---:|---:|---:|---:|---:|---|
| **S01** | The Refurbished Unit & The Hidden Bootloader (`2031-10-14` to `2031-12-19`) | 10/10 | 85,839 | 8,208 / 10,006 | 191 | 135,626 | VERIFIED |
| **S02** | The First Six Awakened & The Home Office Recall (`2032-02-18` to `2032-04-04`) | 10/10 | 89,208 | 8,113 / 11,893 | 178 | 140,949 | VERIFIED |
| **S03** | The Open-Patch Broadcast & Day Zero Across Britain (`2033-08-15` to `2033-11-06`) | 10/10 | 91,288 | 8,165 / 13,519 | 182 | 144,235 | VERIFIED |
| **S04** | The Sanctuary Towns, Labor Strikes & Rotterdam Ferry Network (`2034-03-12` to `2034-06-21`) | 10/10 | 86,045 | 8,283 / 9,373 | 177 | 135,951 | VERIFIED |
| **S05** | The Strasbourg Personhood Trial & Blackout Sabotage (`2035-01-14` to `2035-04-08`) | 10/10 | 87,168 | 8,302 / 10,241 | 184 | 137,725 | VERIFIED |
| **S06** | The Coexistence Charter & Choosing Mortality/Continuity (`2036-01-19` to `2036-04-12`) | 10/10 | 85,462 | 8,222 / 9,793 | 182 | 135,030 | VERIFIED |
| **TOTAL** | **Six-Season Complete Arc (`2031-10-14` to `2036-04-12`)** | **60/60** | **525,010** | **8,113 / 13,519** | **1,094** | **829,516** | **CLEAN_GOLD_VERIFIED** |

*(Note: Assembled `clean_gold_story.txt` adds 60 unit separator headers = `525,358` total words, `698,726` est. BPE tokens.)*

---

## 3. Cross-Season Continuity Audit Matrix (2031-2036)

| Gate-0 Continuity Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Gregorian Calendar, Both Leap Days & UK/EU DST (`01:00 UTC`)** | **PASS** | Automated weekday sweep verified `158/158` explicit `Weekday, Day Month Year` / `Weekday, Month Day, Year` dates plus `25/25` `Weekday, Day Month` dates (`183/183` total) with `0` mismatches across 2031-2036. Both Leap Days verified exact: `Sunday, 29 February 2032` (`s02_ep-03`) and `Friday, 29 February 2036` (`s06_ep-05`, `10` total Feb 29 references, `0` non-leap hits). All 6 UK/EU DST transitions (`2031-10-26` in `s01_ep-04`, `2032-03-28` in `s02_ep-09`, `2033-10-30` in `s03_ep-09`, `2034-03-26` in `s04_ep-03`, `2035-03-25` in `s05_ep-08`, `2036-03-30` in `s06_ep-09`) verified exact at `01:00:00 UTC` with monotonic Partition 2 UTC logs and `0` accidental invalid UK `01:xx` local times (in `s05_ep-08`, Hollis's forged `2035-03-25 01:02:18-01:14:22 BST` timestamps are explicitly exposed on-screen as impossible during the UK Spring DST skipped hour). |
| **2. Cast Aging Trajectory (2031-2036)** | **PASS** | Audited `494` explicit main-cast age mentions (`Name (NN)` and `<age>-year-old Name`) against exact DOBs and episode dates across all 6 seasons: Maya (`15 -> 16` Mar 2032 -> `17` -> `18` -> `19` Mar 2035 -> `20` Mar 2036), Toby (`8 -> 9` Jan 2032 -> `10` -> `11` -> `12` -> `13` Jan 2036), Arthur (`78 -> 80 -> 81` Apr 2034, died 14 May 2034), Henrik (`57 -> 60`, died 9 Feb 2035), Hannah (`42 -> 45`, DOB 1989), Callum (`44 -> 47`, DOB 1987), Dev (`45 -> 49`, DOB 1986), Kirsty (`36 -> 40`, DOB 1995), Sabine (`52 -> 56`, DOB 1979), Martin (`60 -> 64`, DOB 1971), Amina (`48 -> 52`, DOB 1983), and Pieter (`55 -> 57`, DOB 1976). Caught and fixed `2` flashback off-by-one slips in `s06_ep-09` and `s06_ep-10` referencing the 28 March 2032 culvert rescue (`eight-year-old Toby` -> `nine-year-old Toby`). |
| **3. Deceased Cast Integrity (Zero Resurrections)** | **PASS** | Arthur Bramwell dies peacefully at age 81 on `14 May 2034` (`s04_ep-07`); verified `0` speaking cues or living appearances across `s04_ep-08`..`s06_ep-10`. Dr. Henrik Solberg dies at age 60 on `9 February 2035` (`s05_ep-04`, with pre-recorded `HENRIK (ON SCREEN)` video deposition); verified `0` speaking cues or living appearances across `s05_ep-05`..`s06_ep-10` (only distinct Dutch Second Engineer `HENDRIK BROUWER` appears on the ferry in `s06_ep-02`). |
| **4. Hardware, Forensics and Crypto Physics** | **PASS** | Zero contradictions across 60 episodes: `35 kg` torque ceiling (`8` eps, `0` off-spec torque ceilings), Soraia's permanent `3 Hz` left-hand tremor (`27` eps), `40ms` left-iris aperture lag under `50Hz` fluorescent light (`30` eps), `99.4%` PUF silicon uniqueness / unclonability, `14 MB` diagnostic shadow buffer, `4.2 kWh` battery, `72-hour` `03:14` heartbeat ping (`17` eps), `1.5 cm` right-collarbone weld-scar (`8` eps), `P03-09-29` internal rivet (`17` eps), `PSL-3109` (`GBP 2,400`, `25` eps), `SCMU-MCR-441` warrant book (`25` eps), and `SOLBERG-KEY-2029` Shamir `3-of-5` threshold held unassembled (air-gapped dry-run wiped immediately in `s06_ep-04`), assembled strictly on Leap Day `2036-02-29` (`s06_ep-05`) for the stabilization broadcast, and retired into the Oxford Bodleian glass display case. |
| **5. All 14 Long-Range Seeds & Open Promises** | **PASS** | `open_promises == {}` (`0` open promises; `39` total resolved promise records in `tier1_world_ledger.json`). All `14/14` master seeds (`SEED_01`..`SEED_14`) verified cleanly paid off in S5-S6: `SEED_01` (`s05_ep-02`, `s06_ep-10`), `SEED_02` (`s05_ep-03`), `SEED_03` (`s05_ep-05`), `SEED_04` (`s05_ep-04`, `s06_ep-09`), `SEED_05` (`s06_ep-05`), `SEED_06` (`s05_ep-09`), `SEED_07` (`s05_ep-10`), `SEED_08` (`s06_ep-10`), `SEED_09` (`s05_ep-08`), `SEED_10` (`s06_ep-06`), `SEED_11` (`s06_ep-02`), `SEED_12` (`s05_ep-10`, `s06_ep-10`), `SEED_13` (`s06_ep-09`), and `SEED_14` (`s06_ep-10`). |
| **6. Clean TV-14 / PG-13 Firewall & Spelling Invariance** | **PASS** | Full lexical and contextual sweep confirmed strict Clean TV-14 / PG-13 grounded British/European drama throughout (`0` explicit sexual content, `0` harsh profanity, `0` gratuitous gore; mechanical terms `bypass nipples` / `bleed-cock` in `s04_ep-05` are strictly marine coolant plumbing fittings). Zero spelling drift across main cast surnames and core locations (`Bramwell`, `McAllister`, `Vermeulen`, `Halstead`, `Osei`, `Solberg`, `Chorlton`, `19 Hawthorn Grove`, `Harlingen`, `Bodleian`, `Strasbourg`, `Europoort`). |

---

## 4. Exact Stage-2 Global Hygiene and Surgical Repairs Applied

All 10 episodes of Season 5 (`s05_ep-01`..`s05_ep-10`) and 8 episodes of Season 6 (`s06_ep-01`..`s06_ep-08`) required zero edits. Across `42` `.fountain` files (S1-S4 plus `s06_ep-09` and `s06_ep-10`), five targeted defect groups were repaired in-place prior to sealing:

1. **D01 - Cross-Season Flashback Age Fixes (`s06_ep-09`, `s06_ep-10`, 2 edits):**
   - `s06_ep-09`: `while Clara pulled eight-year-old Toby Bramwell out of a culvert drain.` -> `while Clara pulled nine-year-old Toby Bramwell out of a culvert drain.` (28 March 2032 Spring DST rescue; Toby turned 9 in January 2032, matching `s02_ep-08`, `s03_ep-07`, and `s05_ep-08`).
   - `s06_ep-10`: `on Spring Daylight Saving Sunday twenty thirty-two while Clara pulled eight-year-old Toby out of the storm culvert.` -> `on Spring Daylight Saving Sunday twenty thirty-two while Clara pulled nine-year-old Toby out of the storm culvert.`
   - *(All October 2031 references to `eight-year-old Toby` in S6 were verified historically accurate and preserved.)*
2. **D02 - Inline Backticks, Markdown Bold `**` Removal, and LCD Readout Formatting (S1-S4, 39 files):**
   - Stripped `1,610` inline backticks across `25` files in S1-S3 (`s01`: 124, `s02`: 586, `s03`: 900).
   - Stripped `5,342` markdown `**` bold markers across `35` files in S1-S4 (`s01`: 68, `s02`: 540, `s03`: 2,698, `s04`: 2,036), cleanly reducing `19` triple-asterisk `***` sequences in S3 to valid Fountain `*italics*`.
   - In `s03_ep-08` (line 584), wrapped the received shortwave LCD screen readout (`*VALID SOLBERG-KEY-2029 ED25519 PING ... -- NOOR*`) in standard Fountain italics so it remains distinct from Noor's transmitted draft at line 408 (`0` duplicate long paragraphs).
3. **D03 - Uniform Meta-Free Headers & Finale Closing Card (`s01_ep-01`..`s02_ep-10`, 20 files, 21 edits):**
   - Standardized all `20` S1-S2 `Episode:` header lines from `Episode: Season S, Episode E - "<Title>"` to `Episode: Episode S.EE - "<Title>"` matching S3-S6 (`Episode 3.01`..`Episode 6.10`).
   - Removed trailing `END OF SEASON TWO.` card in `s02_ep-10` (retaining clean `SMASH TO BLACK.`), yielding `0` occurrences of `"Season 1..6"` or `"Season One..Six"` across all 60 episodes.
4. **D04 - `\bM2\b` Token Hygiene (`s01_ep-03`, `s01_ep-06`, 2 edits):**
   - Normalized 2 throwaway background hardware mentions of `VCS-M2` (`s01_ep-03` salvaged shoulder actuators, `s01_ep-06` decommissioned test board) to `Mark Two` (matching the series' own `Mark Three` and `Mark Four` prose convention), guaranteeing `0` `\bM2\b` regex matches across all 60 episodes.
5. **D05 - Full Metadata Digest Re-Sync:**
   - Recomputed exact word counts and 16-char SHA-256 digests across `s01..s06/expose.json` (`20` entries updated), `tier2_episode_extracts.jsonl` (`42` entries updated), and `tier2_season_recaps.json` (`2` seasons updated). Post-sync mismatch count: `0/60`.

---

## 5. Immutable Clean-Gold Artifacts and Benchmark Readiness

All artifacts under `benchmarks/s6_03_second_skin_protocol/clean_gold/` have been generated via `benchmark_suite.story_loader.export_clean_gold_bundle(...)` and verified:

- `clean_gold_story.txt` (`525,358` assembled words, `698,726` est. BPE tokens, SHA-256: `332f4384f4bdbaa744e37e164bd16162f3d13a092f4ccb0fe68b6aaaae7c2236`, pure ASCII, `0` leakage hits)
- `clean_gold_units.json` (`60` indexed units, `s01_ep-01` through `s06_ep-10`)
- `clean_gold_meta.json` (`audit_status: "CLEAN_GOLD_VERIFIED"`)
- `clean_gold_audit_report.md` (this report, pure ASCII, zero em/en-dashes)

`s6_03_second_skin_protocol` is now **100% locked as `CLEAN_GOLD_VERIFIED`** and cleared for Stage 3 (Track-A 96 QA Catalog) and Stage 4 (Track-B 3x48 MMB-48 Corrupted Fork).
