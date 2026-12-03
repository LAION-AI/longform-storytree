# Stage-2 Global Cross-Season Gate-0 Clean-Gold Audit Report: `s6_04_pinehollow_almanac`

## 1. Executive Summary & Immutable Clean-Gold Seal

- **Series ID:** `s6_04_pinehollow_almanac` (*The Pinehollow Almanac*)
- **Format / Cohort:** 6-Season x 10-Episode Television Screenplay Series (`series_6season`, `is_dual_ledger: false`)
- **Style & Content Rating:** Gravity Falls Style (Sibling Summer-Mystery Comedy-Adventure & Clockwork Folklore) | **Strict Clean PG (Ages 8-12)**
- **Scope Audited:** 100% automated and semantic cross-season Gate-0 sweep across all **60 episodes** (`s01_ep-01` through `s06_ep-10`), plus `tier0_master_bible.json`, `tier1_world_ledger.json`, `tier2_episode_extracts.jsonl`, `tier2_season_recaps.json`, and `s01..s06/expose.json`.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold Bundle Path:** `benchmarks/s6_04_pinehollow_almanac/clean_gold/`
- **Clean-Gold SHA-256 (`clean_gold_story.txt`):** `28d9b21c876354dba7985bdf8dd94423405312f876666fa14ab8320e8b7b75eb`
- **Unit Count & Span:** `60` units (`s01_ep-01` .. `s06_ep-10`)
- **Raw Fountain Screenplay Volume:** `513,144` words | `~810,768` est. Gemini tokens (`1.58x`) | `1,000` Fountain `INT.`/`EXT.` sluglines | Episode range `7,343` (`s01_ep-04`) to `11,250` (`s02_ep-06`), mean `8,552.4` words/episode
- **Assembled Clean-Gold Bundle Volume (`clean_gold_story.txt`):** `513,622` words | `683,117` est. BPE tokens (`1.33x`) | `~811,523` est. Gemini tokens (`1.58x`)
- **Validator Gate (`storytree_6season_pipeline.tier4_engine.validate_episode_text`):** `60/60` `ok == True`, `0` errors, `0` warnings
- **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** `0` hits across all 60 episodes and assembled `clean_gold_story.txt`

---

## 2. Per-Season Volume & Hygiene Metrics

| Season | Arc & In-World Span | Timezone | Eps | Raw Words | Min / Max Ep Words | Sluglines | ~BPE Tok (1.33x) | ~Gemini Tok (1.58x) | Gate-0 |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| **S01** | First Summer & Almanac Vol. II (`2024-06-17` to `2024-08-22`) | PDT | 10 | 86,459 | 7,343 / 10,757 | 164 | 114,990 | 136,605 | PASS |
| **S02** | Second Summer & Basement Orrery (`2025-06-16` to `2025-08-21`) | PDT | 10 | 84,949 | 7,717 / 11,250 | 152 | 112,982 | 134,219 | PASS |
| **S03** | Autumn Break & Cartographers' Vault (`2025-11-21` to `2025-11-30`) | PST | 10 | 83,484 | 7,499 / 10,155 | 173 | 111,034 | 131,905 | PASS |
| **S04** | Winter Solstice & Borrowed-Time Lighthouse (`2025-12-19` to `2025-12-29`) | PST | 10 | 85,067 | 7,611 / 10,570 | 165 | 113,139 | 134,406 | PASS |
| **S05** | Spring Break & Trickster-Compass Pact (`2026-03-20` to `2026-03-29`) | PDT | 10 | 85,666 | 7,426 / 10,762 | 175 | 113,936 | 135,352 | PASS |
| **S06** | Final Summer & Grand Almanac Reckoning (`2026-06-15` to `2026-08-21`) | PDT | 10 | 87,519 | 8,124 / 10,743 | 171 | 116,400 | 138,280 | PASS |
| **Total** | **Six-Season Complete Arc (2024-2026)** | **PDT/PST** | **60** | **513,144** | **7,343 / 11,250** | **1,000** | **682,482** | **810,768** | **CLEAN_GOLD** |

*(Note: Assembled `clean_gold_story.txt` adds 60 unit separator headers = `513,622` total words, `683,117` est. BPE tokens.)*

---

## 3. Global Gate-0 Audit Verification Matrix

| Audit Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Strict Hygiene & ASCII** | **PASS** | `0` non-ASCII bytes across all 60 `.fountain` files and `clean_gold_story.txt`; `0` em-dashes (`U+2014`); `0` en-dashes (`U+2013`); `0` backticks; `0` markdown `**`; `0` duplicate long paragraphs; `0.0/10k` cliches across all 60 episodes; every episode `>= 7,200` words (`min = 7,343`). |
| **2. Zero Meta-Leakage** | **PASS** | `0` `\bPERMA\b`, `0` `SEED_*`, `0` `WR_*`, `0` `R01..R12`, `0` `M2`, `0` `Season One..Six` / `Season 1..6`, `0` `s0x_ep-`, `0` `Tier 0..3`, `0` `Gate-0`, `0` `F01..F48`, `0` `extended_leakage_scan` hits. |
| **3. Strict Clean PG (Ages 8-12)** | **PASS** | Full lexical & contextual scan confirmed zero profanity, zero sexual or adult-romantic content, zero gore, and zero cruel peril across all 513,144 words. All 36 substring matches were benign family-friendly idioms (e.g., "kissing Sprout's mossy forehead", "riding shotgun", "stabilizer", "naked eye"). |
| **4. Gregorian Calendar & PDT/PST Physics** | **PASS** | Automated weekday-to-date verification across every explicit `Weekday, Month Day, Year` string in all 60 episodes yielded `0` calendar errors. US Pacific DST policy verified `100%` across Summer 2024 (PDT), Summer 2025 (PDT), Nov 2025 (PST), Dec 2025 (PST), Mar 2026 (PDT after Mar 8 DST start), and Jun-Aug 2026 (PDT), with historical `Thu, Feb 29, 2024 02:14 AM PST` accurately preserving winter PST. |
| **5. Cast Aging Trajectory (18 Cast)** | **PASS** | Checked `2,037` explicit age mentions (`NAME (NN)` and `<age>-year-old`) against exact birth dates in `tier0_master_bible.json` and exact episode dates: `0` off-by-one aging errors across Milo & Nora (`12->13->14`, dob `2011-09-10`), Clara (`13->14->15`, dob `2011-02-19`), Percy (`12->13->14`, dob `2012-06-04`), Juno (`15->16->17->18`, dob `2008-07-22`), Toby (`23->24->25`, dob `2001-05-03`), Deputy Vega (`28->29->30->31`, dob `1995-08-05`), Hal & Horatio (`62->63->64`, dob `1962-04-14`), Tinker Chester (`66->67->68`, dob `1958-01-28`), Sheriff Gus & Bram (`45->46->47`), Agent Bea (`41->42->43`), Evelyn (`56->57->58`), Kenji (`47->48->49`), Mayor Penny (`49->50->51`), Wick (`135->136->137`, forged `1889-06-17`), and Sprout (`2->3->4` active years since 2022 waking). Flashback ages (1974, 1984, 1986, 1992, 1993, 1994) also match exact birth-year math. |
| **6. Weather Balloon Numbering (`#39`..`#81`)** | **PASS** | Repaired 1 cross-season collision (`s01_ep-10`: `#50` -> `#47`), establishing strict monotonic continuity across all 6 seasons: `#39` (S1E01), `#42` (S1E03), `#45`/`#46` (S1E09), `#47` (S1E10), `#48` (May 2025 off-screen, S2E06), `#49` (Spring 2025 off-screen, S2E01/S2E03), `#50` (S2E03), `#51` (S2E04), `#52` (S2E10), `#53..#56` (S3), `#57..#60` (S4), `#61..#69` (S5, with valid sub-filings `#62-B`, `#63-A`), `#70..#81` (S6). |
| **7. Seeds, Zodiac-Gears & Almanacs Closure** | **PASS** | All `14/14` long-range seeds (`seed_01`..`seed_14`) plus `6` mid-series arc promises resolved (`20/20` resolved, `0` open promises in `tier1_world_ledger.json`). All `6/6` Zodiac-Gears slotted into their canonical clock sockets (`12:00` Pinecone/Milo, `2:00` Lantern/Nora, `4:00` Acorn/Hal, `6:00` Sawblade/Toby, `8:00` Compass-Rose/Clara, `10:00` Owl/Horatio). All `3` original Almanacs (Vols. I, II, III) plus twins' new Volume IV archived in Library Catalog Drawer `#000`, and the Gilded Wayfinder cleanly sealed into a peaceful pocket compass on the sunlit window shelf. |
| **8. Canonical Facts & Spelling Invariance** | **PASS** | `0` surname typos (`Merriweather`, `Halvorsen`, `Takahashi`, `McAllister`, `Albright`, `Okafor`, `Kestrel`), `0` address typos (`414 Cedar-Switchback Road`), `0` token code errors (`A-4`, `C-7`, `F-2`), `0` UV wavelength errors (`365nm`), `0` Basalt Crown diameter/radius errors (`9.4` / `4.7` miles), `0` stopped pocket-watch errors (`11:47`). |

---

## 4. Surgical Defects Found & Repaired in Stage 2 (4 Groups)

1. **D01 - Cross-Season Weather Balloon Numbering Collision (`s01_ep-10`):**
   - *Finding:* In `s01_ep-10` (August 22, 2024), Deputy Vega filed the 30-foot bench-juggling robot under `"Weather Balloon number fifty"`, skipping `#47` and colliding with `#48` (May 14, 2025, `s02_ep-06`), `#49` (`s02_ep-01`, `s02_ep-03`), and `#50` (June 28, 2025 Founders' Day statue, `s02_ep-03`, `s02_ep-06`, and `tier1_world_ledger.json`).
   - *Repair:* Updated `s01_ep-10.fountain` line 189 from `"Weather Balloon number fifty."` to `"Weather Balloon number forty-seven."`.
2. **D02 - Backticks & Raw Markdown Bold Cleanup (`s02_ep-01`, `s02_ep-06..s02_ep-10`, `s03_ep-01..s03_ep-10`):**
   - *Finding:* 16 episodes from S2-S3 contained `910` inline backticks (`` ` ``) and 15 episodes contained `5,230` raw markdown bold markers (`**`). (S1, S4, S5, and S6 already had `0`.)
   - *Repair:* Stripped all `910` backticks and all `5,230` `**` markers cleanly in-place (preserving valid Fountain single-asterisk italics `*...*`, including converting `***S.S. PERCH AND SPROCKET***` in `s03_ep-10` cleanly to `*S.S. PERCH AND SPROCKET*`).
3. **D03 - Uniform Meta-Free Headers & Season Finale Closing Cards (`s01_ep-01..s03_ep-10`):**
   - *Finding:* S1-S3 `Episode:` headers included `"Season X, Episode Y - "` prefixes (unlike S4-S6 which used clean `Episode: "<Title>"`), and `s01_ep-10` / `s02_ep-10` closed with `"END OF SEASON ONE."` / `"END OF SEASON TWO."`.
   - *Repair:* Standardized all 30 S1-S3 headers to `Episode: "<Title>"` and updated `s01_ep-10` and `s02_ep-10` closing cards to `END OF EPISODE.`, yielding `0` occurrences of `Season One..Six` or `Season 1..6` across the entire 60-episode corpus.
4. **D04 - Tier-2, Expose & Season Recap Full Metadata Re-Sync:**
   - *Finding:* 9 episodes from S1-S3 carried minor prior SHA-256 / word-count drift in `expose.json` and `tier2_episode_extracts.jsonl`, plus the 30 S1-S3 files patched in D01-D03 required updated counts and hashes.
   - *Repair:* Re-synced `s01/expose.json`, `s02/expose.json`, `s03/expose.json` (`30` entries updated), `tier2_episode_extracts.jsonl` (`30` entries updated for exact `words` and 16-char `sha256`), and `tier2_season_recaps.json` (`3` seasons updated for exact `words` and `est_gemini_tokens`). Post-sync mismatch count: `0/60`.

---

## 5. Immutable Clean-Gold Artifacts & SHA-256 Verification

All artifacts under `benchmarks/s6_04_pinehollow_almanac/clean_gold/` have been generated via `benchmark_suite.story_loader.export_clean_gold_bundle(...)` and verified:

- `clean_gold_story.txt` (`513,622` words, `683,117` est. BPE tokens, SHA-256: `28d9b21c876354dba7985bdf8dd94423405312f876666fa14ab8320e8b7b75eb`)
- `clean_gold_units.json` (`60` indexed units, `s01_ep-01` through `s06_ep-10`)
- `clean_gold_meta.json` (`audit_status: "CLEAN_GOLD_VERIFIED"`)
- `clean_gold_audit_report.md` (this report, pure ASCII, zero em/en-dashes)

`s6_04_pinehollow_almanac` is now **100% locked as `CLEAN_GOLD_VERIFIED`** and cleared for Stage 3 (Track-A 8x12 = 96 QA Catalog) and Stage 4 (Track-B 3x48 = 144 MMB-48 Corrupted Fork).
