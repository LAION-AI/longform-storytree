# Stage-2 Global Cross-Season Gate-0 Audit Report: s6_02_crown_of_salt_and_ash

## 1. Executive Summary and Clean-Gold Seal

- **Series ID:** `s6_02_crown_of_salt_and_ash` (*Crown of Salt and Ash*)
- **Format / Cohort:** 6-Season Prestige Fountain Screenplay Series (`series_6season`), 60 episodes (`s01_ep-01` .. `s06_ep-10`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `821df1a478d2074b75651b7656b924144fa39904841782c48f09a470a8972f1f`
- **Clean-Gold Size:** `60` units | `529,411` assembled Clean-Gold words (`529,024` raw screenplay words; min `8,030`, max `11,205`, avg `8,817.1` words/ep; `980` INT./EXT. sluglines)
- **Estimated Tokens:** `704,117` (`1.33x` loader estimate) | `~835,858` Gemini tokens (`1.58x` raw screenplay words)
- **Automated Hygiene Verification (`validate_episode_text` + `extended_leakage_scan`):** `60/60` `ok == True`, `0` errors, `0` warnings, `0` non-ASCII bytes, `0` em/en-dashes, `0` backticks, `0` markdown `**`, `0` `\bPERMA\b`, `0` Gregorian months/weekdays, `0` meta-tags (`SEED_`, `WR_`, `R0x`, `M2`, `"Season One..Six"`, `"Season 1..6"`, `s0x_ep-`, `six-season`), `0` duplicate paragraphs, `0.0/10k` cliches, `0` leakage hits.
- **Metadata Sync:** `100%` synced across `s01..s06/expose.json`, `tier2_episode_extracts.jsonl` (exact post-patch word counts and 16-char SHA-256 digests), and `tier2_season_recaps.json`.

## 2. Per-Season Word Count Breakdown (Post-Patch)

| Season | Span (In-World) | Episodes | Raw Words | Est. Gemini Tokens (1.58x) | Status |
|---|---|---:|---:|---:|---|
| S01: The Salt Succession | 12 Reapfall 412 SC - 21 Deepwinter 412 SC | 10/10 | 88,310 | 139,530 | VERIFIED |
| S02: The War of Three Charters | 15 Frostmelt 413 SC - 15 Deepwinter 413 SC | 10/10 | 87,791 | 138,710 | VERIFIED |
| S03: The Red Equinox | 13 Tidebreak 414 SC - 04 Ashfrost 414 SC | 10/10 | 90,191 | 142,502 | VERIFIED |
| S04: The Iron Winter | 20 Frostmelt 415 SC - 21 Deepwinter 415 SC | 10/10 | 88,298 | 139,511 | VERIFIED |
| S05: The Breaking of the Ash-Seals | 14 Frostmelt 416 SC - 19 Deepwinter 416 SC | 10/10 | 86,546 | 136,743 | VERIFIED |
| S06: The White Causeway | 16 Frostmelt 417 SC - 21 Highwake 417 SC | 10/10 | 87,888 | 138,863 | VERIFIED |
| **TOTAL (S01-S06)** | **12 Reapfall 412 SC - 21 Highwake 417 SC** | **60/60** | **529,024** | **835,858** | **CLEAN_GOLD_VERIFIED** |

## 3. Cross-Season Continuity Audit Matrix (412-417 SC)

| Gate-0 Continuity Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Salt-Crown Calendar Monotonicity & Zero Gregorian Leaks** | **PASS** | Strict monotonic progression across all 60 episodes from `12 Reapfall 412 SC` through `21 Highwake 417 SC` across all 12 Salt-Crown months (`Frostmelt`, `Siltmoon`, `Tidebreak`, `Ryeward`, `Brinesun`, `Highwake`, `Cindermoon`, `Reapfall`, `Redequinox`, `Galewane`, `Ashfrost`, `Deepwinter`). Verified `0` out-of-range dates, exact leap-year intercalary `29 Siltmoon 416 SC` (`Salt-Tide Vigil` in `s05_ep-02`), exact Vernal Equinox king-tide (`20 Tidebreak 417 SC` in `s06_ep-07`), and `0` Gregorian months or weekdays across all 529,024 words. |
| **2. Cast Aging (+1/yr), 18+ Adult Firewall & Kinship** | **PASS** | Automated sweep verified `1,849/1,849` main-cast parenthetical age tags across S1-S6 with `0` DOB discrepancies (`412 -> 417 SC`, `+1/year`). Strict 18+ consenting adult firewall confirmed (`0` human age tags under 22). Aligned `19` recurring supporting-cast age tags across `15` characters (`Aldus`, `Brann`, `Brogan`, `Corlen Verrik`, `Dorn`, `Gerrin`, `Halrik`, `Halvar`, `Jorin`, `Kelp`, `Korr`, `Torv`, `Tovin`, `Varyn`, `Voren`) and repaired `19` Orlan/Vespera/Elara kinship slips so House Morvayne kinship is 100% uniform (`Orlan` is Vespera's cousin; `Elara` was Orlan's disowned younger sister and Vespera's cousin; `Kellan` is Elara's lawful son). |
| **3. Deceased Cast Post-Mortem Continuity (12/12)** | **PASS** | Zero living post-mortem appearances, age tags, or speaking cues after death for all 12 deceased named characters: Corvus Valcor (`s01_ep-02`), Brine-Cantor Oswin (`s01_ep-05`), Torin Brevorn (`s03_ep-07`), Ser Dain (`s03_ep-07`), Second Mate Orrin (`s05_ep-02`), Senior Physic Dorren (`s05_ep-07`), Haldric Voss (`s05_ep-08`), Steward Jorin (`s05_ep-09`), Orlan Morvayne (`s06_ep-04`), Tomas Valcor (`s06_ep-07`), Balthor Durn (`s06_ep-08`), and Cassian Verrik (`s06_ep-08`). |
| **4. Silver Assay Metallurgy (WR_03 / WR_10)** | **PASS** | Zero contradictions across 60 episodes: lawful Concord Crowns at `92.0%` pure silver (`4.80g` per coin / `48.00g` per 10; `0.38g` light when debased), Port Orvessa Article 14 counter-assay threshold at `85%`, Cassian Verrik's debased 412-415 SC mintings at `74%` silver (`22%` tin, `4%` lead), late-war 415/416 SC further debasement at `72%` silver (`28%` base metal), and Seven-Seat Compact statutory forfeiture floor at `90%` (`s06_ep-09`). |
| **5. Troop Counts & Naval Logistics** | **PASS** | Consistent across S5-S6: House Durn's `3,000` heavy iron foot, House Brevorn's `2,200` highland spears, and the combined `~6,000-6,350` Grand Coalition force marching to the White Causeway alongside the united Galewatch/Morvayne/Orvessa naval blockade. |
| **6. Long-Range Seeds & Promises (14/14 Resolved)** | **PASS** | `open_promises == {}` in `tier1_world_ledger.json` with `20` resolved promises covering all `14` master seeds (`SEED_01` in `s06_ep-03`, `SEED_02` in `s06_ep-08`, `SEED_03` in `s05_ep-03`, `SEED_04` in `s05_ep-01`, `SEED_05` in `s06_ep-07`, `SEED_06` in `s06_ep-09`, `SEED_07` in `s06_ep-06`, `SEED_08` in `s06_ep-07`, `SEED_09` in `s06_ep-08`, `SEED_10` in `s05_ep-09`, `SEED_11` in `s05_ep-04`, `SEED_12` in `s05_ep-06`, `SEED_13` in `s05_ep-05`, `SEED_14` in `s06_ep-07`) plus all `6` Tier-0 initial arcs. |

## 4. Exact Stage-2 Global Hygiene and Surgical Repairs Applied

Across all 60 `.fountain` files (`51` files modified; `9` files untouched), four targeted repair groups were executed in-place prior to Clean-Gold export:

1. **Markdown Bold Removal (`s01_ep-06`..`s05_ep-10`, 45 files):** Stripped `24,018` markdown `**` bold markers (preserving single-asterisk Fountain `*italics*`, cleanly reducing `173` nested `***...***` occurrences to `*...*`).
2. **Orlan / Vespera / Elara Kinship Alignment (6 files, 19 edits):** Standardized House Morvayne kinship across `s02_ep-06` (1 edit: `late aunt Elara` -> `late cousin Elara`), `s03_ep-08` (1 edit: `her father` -> `her cousin`), `s03_ep-09` (8 edits: `father`/`daughter` -> `cousin`), `s03_ep-10` (1 edit: `Her own father Orlan` -> `Her own cousin Orlan`), `s04_ep-07` (7 edits: `brother`/`sister`/`sibling blood` -> `cousin`/`kinship blood`), and `s06_ep-09` (1 edit: `My own aunt's daughter -- my blood cousin --` -> `My own cousin Elara's son -- my blood kin --`).
3. **Recurring Supporting-Cast Aging Alignment (15 files, 19 edits across 15 characters):** Aligned `Master Voren` (`s01_ep-01`, `s01_ep-07`: `49 -> 43`), `Master Aldus` (`s01_ep-02`: `52 -> 45`), `Master Tovin` (`s01_ep-03`: `56 -> 54`; `s01_ep-09`: `52 -> 54` x2), `Vault-Steward Corlen Verrik` (`s01_ep-04`: `58 -> 51`), `Bosun Gerrin` (`s01_ep-08`: `OLD GERRIN (51)` -> `BOSUN GERRIN (35)`), `Steward Jorin` (`s01_ep-09`: `41 -> 46`), `Granary-Keeper Old Halrik` (`s02_ep-01`: `63 -> 64`), `Master Korr` (`s02_ep-03`: `48 -> 46`), `Master Halvar` (`s02_ep-04`: `49 -> 48`), `Captain Dorn` (`s02_ep-06`: `44 -> 43`), `Highland Sergeant Torv` (`s02_ep-06`: `38 -> 41`), `Mint-Master Brann` (`s02_ep-07`: `51 -> 49`), `Sergeant Brogan` (`s03_ep-04`: `37 -> 39`), `Master Kelp` (`s04_ep-03`: `49 -> 44`), and `Captain Varyn` (`s06_ep-09`, `s06_ep-10`: `45 -> 48`).
4. **Prose Hygiene & Chronology Polish (`s06_ep-09`, 2 edits):** Replaced `absorbs the six-season revelation FRESH IN REAL TIME!` with `absorbs the long-buried revelation in stunned, real-time silence!` and aligned `Four winters ago on the fourteenth of Galewane 412` to `Five winters ago on the fourteenth of Galewane 412`.
5. **Metadata Digest Resync:** Recomputed exact word counts and 16-char SHA-256 digests across `s01..s06/expose.json`, `tier2_episode_extracts.jsonl`, and `tier2_season_recaps.json`.

## 5. Immutability Lock and Benchmark Readiness

The Clean-Gold artifacts under `benchmarks/s6_02_crown_of_salt_and_ash/clean_gold/` (`clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, and `clean_gold_audit_report.md`) are now sealed with SHA-256 `821df1a478d2074b75651b7656b924144fa39904841782c48f09a470a8972f1f` and cleared for Stage 3 (Track-A 96 QA) and Stage 4 (Track-B 3x48 MMB-48).
