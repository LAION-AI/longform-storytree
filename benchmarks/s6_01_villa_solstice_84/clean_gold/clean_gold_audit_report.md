# Stage-2 Global Cross-Season Gate-0 Audit Report: s6_01_villa_solstice_84

## 1. Executive Summary and Clean-Gold Seal

- **Series ID:** `s6_01_villa_solstice_84` (*Villa Solstice '84*)
- **Format / Cohort:** 6-Season Prestige Fountain Screenplay Series (`series_6season`), 60 episodes (`s01_ep-01` .. `s06_ep-10`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `66f94b12fcc647e8e255274c4da34ff2c4b8f233c01311a4f25013032c76c677`
- **Clean-Gold Size:** `60` units | `535,171` assembled Clean-Gold words (`534,789` raw screenplay words; min `7,834`, max `13,792`, avg `8,913.1` words/ep; `999` INT./EXT. sluglines)
- **Estimated Tokens:** `711,777` (`1.33x` loader estimate) | `~844,967` Gemini tokens (`1.58x` raw screenplay words)
- **Automated Hygiene Verification (`validate_episode_text` + `extended_leakage_scan`):** `60/60` `ok == True`, `0` errors, `0` warnings, `0` non-ASCII bytes, `0` em/en-dashes, `0` backticks, `0` markdown `**`, `0` `\bPERMA\b`, `0` meta-tags (`SEED_`, `WR_`, `R01..R12`, `M2`, `"Season One..Six"`, `s0x_ep-`), `0` duplicate paragraphs, `0.0/10k` cliches, `0` leakage hits.
- **Metadata Sync:** `100%` synced across `s01..s06/expose.json`, `tier2_episode_extracts.jsonl` (exact post-patch word counts and 16-char SHA-256 digests), and `tier2_season_recaps.json`.

## 2. Per-Season Word Count Breakdown (Post-Patch)

| Season | Span (In-World) | Episodes | Raw Words | Est. Gemini Tokens (1.58x) | Status |
|---|---|---:|---:|---:|---|
| S01: The Solstice Wall | Jun 21, 1984 - Aug 12, 1984 | 10/10 | 90,079 | 142,325 | VERIFIED |
| S02: Iron-Gall and Kasbah | Oct 14, 1984 - Feb 24, 1985 | 10/10 | 90,111 | 142,375 | VERIFIED |
| S03: The Alcyone Corridor | May 16, 1985 - Oct 27, 1985 | 10/10 | 91,224 | 144,134 | VERIFIED |
| S04: The Geneva Double | Mar 13, 1986 - Nov 20, 1986 | 10/10 | 88,306 | 139,523 | VERIFIED |
| S05: Winter Over the Danube | Sep 10, 1987 - Mar 18, 1988 | 10/10 | 86,722 | 137,021 | VERIFIED |
| S06: The Solstice Reckoning | Jun 19, 1989 - Nov 17, 1989 | 10/10 | 88,347 | 139,588 | VERIFIED |
| **TOTAL (S01-S06)** | **Jun 21, 1984 - Nov 17, 1989** | **60/60** | **534,789** | **844,967** | **CLEAN_GOLD_VERIFIED** |

## 3. Cross-Season Continuity Audit Matrix (1984-1989)

| Gate-0 Continuity Axis | Verdict | Verification Evidence |
|---|---|---|
| **1. Gregorian Calendar, Leap Years & European/UK DST (R12)** | **PASS** | Automated calendar sweep verified `330/330` explicit `Weekday, Month Day, Year` dates across 1968-1989 with `0` mismatches. All `20` February 29 references occur strictly in leap years (`1984` and `Monday, February 29, 1988` Ceske Velenice / Gmund crossing). European `CEST`/`CET` and UK `BST`/`GMT` transitions verified exact across all 6 seasons, including `Sunday, September 24, 1989` European DST end, `October 19-21, 1989` (`CET` vs `BST` split), `Sunday, October 29, 1989` UK DST end, and `Thursday, November 9, 1989` Fall of the Berlin Wall. |
| **2. Cast Aging (+1/yr) & 18+ Adult Firewall** | **PASS** | Automated scan of `1,391/1,391` main-cast parenthetical age tags across S1-S6 confirmed `0` DOB discrepancies (`1984 -> 1989`, +1/year). All cast members are strictly 22+ consenting adults in 1984 (27+ by 1989) with zero minors in adult, romantic, or violent contexts. |
| **3. Deceased Cast Continuity** | **PASS** | Zero post-mortem living appearances or speaking cues for deceased characters: Real Heinrich Vetter (killed June 20, 1984), Matteo Solinas (killed October 17, 1985 in S3 E09/E10; zero speaking cues in S4-S6), and Real Lorenzo Ferretti (killed September 11, 1987 in S5 E01; distinct from Proxy S-14, with only archival `LORENZO (ON TAPE)` playback in S6 E07). |
| **4. 1984-1989 Analog Tech Ceiling (R06)** | **PASS** | Strict period-authentic analog instrumentation throughout (Polaroid SX-70, Ilford HP5 400, Nikon FM2, Nagra IV-S quarter-inch reel-to-reel, telex, shortwave 4.625 MHz, Vevey 220V oscilloscope bridge). Caught and repaired 1 digital-era slip (`pixel-for-pixel` -> `grain-for-grain` in `s04_ep-05`). |
| **5. ORL-84-B 100-Line Silk OTP Accounting** | **PASS** | Mathematically airtight across S2-S6: 100 lines handed over untouched in slot 14 beside 13 Leningrad Papirosy (`s02_ep-07/08`); Line 1 spent in Geneva (`s04_ep-03`, leaving 99 lines: 2-100); Lines 2-3 spent on 4.625 MHz shortwave decrypt (`s05_ep-07`, leaving 97 lines: 4-100); Lines 4-100 consumed in West Berlin (`s06_ep-08`) and burned over a tin darkroom tray per strict OTP tradecraft. |
| **6. Vevey Bayonet Port & S-Class Biomechanics (R01-R05, R11)** | **PASS** | Zero contradictions across 60 episodes: `right mastoid bone` port (`12mm` posterior, paired with `left-clavicle ground-strap`), `J4-09-K` micro-dot, `18.4 kHz` ultrasonic carrier (`0` off-spec kHz hits), `64.0 BPM` radial pulse (`0` off-spec BPM hits), `72-hour` calibration drift, negative seawater buoyancy, and Lucia Valenti's November 9, 1983 fused write-protect pin. |
| **7. All 15 Long-Range Seeds (SEED_01..SEED_15)** | **PASS** | All 15 seeds planted in S1-S2 verified cleanly resolved in S4-S6 (`open_promises == {}`, `18` total resolved promises in `tier1_world_ledger.json`): `SEED_01` (s04_ep-09), `SEED_02` (s06_ep-08), `SEED_03` (s06_ep-07), `SEED_04` (s06_ep-09), `SEED_05` (s06_ep-06), `SEED_06` (s05_ep-03), `SEED_07` (s05_ep-05), `SEED_08` (s06_ep-06), `SEED_09` (s06_ep-04), `SEED_10` (s04_ep-09), `SEED_11` (s05_ep-09), `SEED_12` (s06_ep-08), `SEED_13` (s06_ep-09), `SEED_14` (s05_ep-06), `SEED_15` (s06_ep-10). |

## 4. Exact Stage-2 Global Hygiene and Surgical Repairs Applied

All 10 episodes of Season 6 (`s06_ep-01`..`s06_ep-10`) required zero edits. Across Seasons 1-5 (`50` `.fountain` files), four targeted defect groups were repaired in-place before sealing:

1. **Inline Backtick Removal (`s01_ep-01`..`s03_ep-10`, 30 files):** Stripped `2,418` stray markdown backtick characters used around Polaroid IDs, dates, temperatures, and codes.
2. **Markdown Bold Removal (`s01_ep-04`..`s05_ep-10`, 47 files):** Stripped `13,910` markdown `**` bold markers (preserving single-asterisk Fountain `*italics*`, including `11` nested `***...***` occurrences cleanly reduced to `*...*`).
3. **In-Prose Meta-Tag and Season-Footer Cleanup (4 files, 5 edits):**
   - `s01_ep-09`: `hard-won Season 1 archive` -> `hard-won Cap Corse archive`
   - `s01_ep-10`: `every Season 1 artifact she refuses to lose to seawater:` -> `every Cap Corse artifact she refuses to lose to seawater:`
   - `s01_ep-10`: removed trailing `END OF SEASON ONE` footer (retaining `END OF EPISODE 10`)
   - `s02_ep-10`: removed trailing `END OF SEASON 2` footer (retaining `END OF EPISODE 10`)
   - `s05_ep-10`: replaced trailing `END OF SEASON 5` with `END OF EPISODE 10`
4. **Analog Optics Anachronism Repair (`R06`, 1 file, 1 edit):**
   - `s04_ep-05`: `pixel-for-pixel, wavelength-for-wavelength identical` -> `grain-for-grain, wavelength-for-wavelength identical`
5. **Metadata Digest Resync:** Recomputed exact word counts and 16-char SHA-256 digests across `s01..s06/expose.json`, `tier2_episode_extracts.jsonl`, and `tier2_season_recaps.json`.

## 5. Immutability Lock and Benchmark Readiness

The Clean-Gold artifacts under `benchmarks/s6_01_villa_solstice_84/clean_gold/` (`clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, and `clean_gold_audit_report.md`) are now sealed with SHA-256 `66f94b12fcc647e8e255274c4da34ff2c4b8f233c01311a4f25013032c76c677` and cleared for Stage 3 (Track-A 96 QA) and Stage 4 (Track-B 3x48 MMB-48).
