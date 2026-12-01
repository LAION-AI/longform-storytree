# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `16_no_clean_hands_in_eden`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `16_no_clean_hands_in_eden` (*No Clean Hands in Eden: Velvet & Collateral*, 18+ Adult HBO Occult Road-Noir, 5-Season 320-Beat Companion RPG Rollout, PC `JONAS`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic + full-verbatim deep semantic & plausibility audit across all **320 beats** (`beats.jsonl` — both `player_input` AND `clean_script` — `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/16_no_clean_hands_in_eden.json`), covering Seasons 1–5 (`Beats 1–64`, `65–128`, `129–192`, `193–256`, `257–320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `6b2fd4cf0a57add639d02d073cc26cee894e7e7287e2f105c8c2dbc4d06a7702`
- **Clean-Gold Size:** `320` units | `192,205` total words (`142,053` visible screenplay words; avg `443.9`, min `339`, max `573`) | `~255,633` estimated tokens
- **Total Repairs Applied:** **`318` atomic surgical patches** across **`176` unique beats** (`beats.jsonl` repaired in-place + `FULL_SCREENPLAY.fountain` regenerated 100% in sync)
- **Tier-1 Forensic Audit (`rpg_pipeline/forensic_audit.py`):** `hard_issues=0`, `warnings=0`, `fountain_em_dashes=0`, `fountain_en_dashes=0`, `fountain_perma_mentions=0`, `ws_active_triggers=[]`, `ws_expired_trigger_count=20`
- **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** `0` hits

---

## 2. Deterministic & Cross-Season Invariants Verified

| Check | Scope | Result |
|---|---|---|
| **ISO Clock Monotonicity & Oct 2026–Jan 2027 Weekdays** | Beats 1–320 (`2026-10-22T02:18:00Z` -> `2027-01-01T11:15:00Z`) | **PASS** (`0` backward jumps, `0` weekday errors; Beat 216 verified as intentional post-`FADE TO BLACK.` morning coda) |
| **Zero-Tolerance Hygiene & Leakage** | `player_input`, `clean_script`, `scene_title`, `FULL_SCREENPLAY.fountain` | **PASS** (`0` em-dashes `—`, `0` en-dashes `–`, `0` `\bPERMA\b`, `0` markdown `**`/`*`/`\``, `0` TV/RPG meta-leaks, `0` duplicate speaker cues) |
| **Age Firewall & Adult Consent** | Beats 1–320 | **PASS** (`0` minor sexualization; all characters strictly consenting adults aged 27–62; Talia's Nov 2024 age fixed from 29 -> 27 at B259) |
| **Core Tallies & Structural Counts** | Beats 1–320 | **PASS** (`7-of-12` living towns / 12-town roster exact; `412` co-owners of Parcel 88-B exact across B268–320; `3` Submerged Toll-Bells + `3` 1874 Shale Plumb-Weights + `4` Trial Pillars + `8` Rim Chain co-tenants + `$940` usury cash tender exact) |
| **Injury Persistence (No-Magic-Resets)** | Beats 1–320 | **PASS** (Jonas's left 6th rib, scrubbed/braided collarbone scar, sprained right wrist, eyebrow/cleat cuts; Talia's chilled->warm left wrist; Gideon's left knee brace, stitched left cheekbone, 14-suture left deltoid; Livia's stitched left ribs/forearm; Verena's shoulder/rib stitches & right palm burn — zero un-earned resets or side swaps) |
| **Supernatural & Jurisdiction Rules** | Beats 1–320 | **PASS** (Silver Pike cedar truce, Brambleford dead-zone, Mercy Desk sober-consent rule, Unowned River Sanctuary, Bilateral Stewardship Compact, Article Twelve `et coheredes legitimi` all consistent) |

---

## 3. Complete Repair Ledger by Forensic Axis (`318` Atomic Patches / `176` Unique Beats)

### A. Major Cross-Season Canon & Character-History Harmonization
1. **Livia's 300-Year Fallen Angel (`Elena Rossi`) Origin vs. 1928 Wheeling (`Livia Moretti` / `Elena Mendoza`) Identity (`Beats 61, 65, 68, 72, 74, 93, 104, 170, 189, 203, 217`):**
   - **Defect:** Season 2 Beat `104` had Livia claim she was born human in 1928 and had "only walked velvet ninety-eight years," contradicting the Seed (`pre-fall personal motive`), Beat `1` (`Three centuries`), Season 4 Beat `233`, and the entire Season 5 Pillar Three climax (`Beats 259, 260, 263, 285, 289, 293–295, 316–317`) where Livia is a **300-year Fallen Angel** who failed **Elena Rossi** under Philippa Crane in northern Italy. Meanwhile, 10 beats across Seasons 1–4 erroneously gave Livia `"five centuries"` / `"five hundred years"`.
   - **Surgical Repair:** Harmonized Beat `104` so Livia worked undercover on Wheeling Island in October 1928 as `"Livia Moretti"` (already a 300-year Mercy Desk broker), guarding Clause Four for **98 years** after Talia's great-grandmother **Elena Mendoza** nursed Livia's mortal ward **Sofia**, while withholding her older pre-fall northern Italy confession (`"partly for an older winter road centuries back that I am not ready to name tonight"`) until Beat `259`. Standardized all 10 stray Livia `"five centuries"` / `"five hundred years"` lines (`Beats 61, 65, 68, 72, 74, 93, 170, 189, 203, 217`) to **`three centuries`** / **`three hundred years`** (preserving Gideon's canonical 5-century Chancery tenure at `Beats 31, 44, 85, 89`, and tightening Verena Krell's Beat `179` line from `five` -> `four centuries` to match her `412` years at Beat `173`).
2. **Route 7 Crash Month Harmonization (`Beat 28`):**
   - **Defect:** Beat `28` read `October twenty-twenty-four` off Shelf Ten, clashing with `NOV 2024` / `November twelfth, twenty-twenty-four` across `Beats 36, 258, 262, 289, 294`.
   - **Surgical Repair:** Updated Beat `28` to `November twenty-twenty-four`, locking all 6 references across Seasons 1 and 5 to November 12, 2024.
3. **Verena Krell Pronoun & Ancestor / Title / Age / Initial Fixes (`Beats 4, 64, 119, 126, 227, 259, 309`):**
   - **Beat `4`:** Fixed `T. Alvarez` -> `P. Alvarez` (canonical ER Nurse **Pauline Alvarez**).
   - **Beat `64`:** Fixed Livia misgendering Crown Prosecutor Verena Krell (`He stripped` -> `She stripped`).
   - **Beat `119`:** Fixed Livia citing Gideon's injury (`a bad knee` -> `a stitched forearm`).
   - **Beat `126`:** Synced `player_input` `ozone-singed left wrist` -> `ozone-singed left forearm`.
   - **Beat `227`:** Fixed `Deacon Samuel Osei` -> `River-Pilots' Chairman Samuel Osei` (Eli Osei was 1928 Deacon; Samuel Osei was 1898 Guild Chairman).
   - **Beat `259`:** Fixed Livia recalling Talia in Nov 2024 as `twenty-nine-year-old` -> `twenty-seven-year-old` (she is 29 in Dec 2026).
   - **Beat `309`:** Fixed `Amos Solis` (1874 founder) -> `Clara Solis` (1928 founder, 98 years prior to 2026).

### B. Epistemic Fog-of-War (M2) Leaks Closed (`16` Leaks Repaired)
- **Beat `2`:** Removed Jonas's premature knowledge of `"Weirton Works Kiln Annex Four"` and `"'Deferred Comfort'"` before Beat `4`'s 365nm UV reveal.
- **Beat `3`:** Changed `"three hospital parcel codes"` -> `"three county sump parcel codes"` (hospital margin is UV-hidden until Beat `4`).
- **Beat `7`:** Removed leak of Bramwell's hidden seed secret (`"whoever misfiled Nurse Alvarez's February intake"`) -> grounded bluff tying Beat `2`'s Friday nurses to Beat `4`'s Wheeling ER `P. Alvarez` (`"last week's ER transfer"`).
- **Beat `8`:** Removed Bramwell knowing about Jonas's `"roadhouse check-in call"` -> `"noon coroner escrow"`.
- **Beat `17`:** Closed fourth-wall cutaway leak where Jonas quoted Gideon's offscreen Beat `16` Waystation scene (`"sealed twenty-nineteen trauma-ward binder... trade his cedar pencil for black ink"`), AND closed Bramwell prematurely naming `"Docket Nine-Nine-One-Four"` before hearing it on speakerphone in Beat `18`.
- **Beats `72, 80–81, 85, 107`:** Closed premature naming of `Pruitt` & `Garrett Doyle` (`B72`), `Marcus Penn` (`B85`), planted `Arch-Cantor Simon Aldridge`'s first name in `B80` (closing `B81`), and grounded `Deputy Recorder Martha Briggs` via Bramwell's roster in `B107` (closing `B108`).
- **Beats `131, 138, 139, 156`:** Removed Gideon citing `"lead toll-cuffs"` before `B132` (`B131`); added live collar-mic cue so Harlan/Bramwell can hear the vault talk (`B138`); explained fugitive Verena overheard Rourke's men bragging about Caldwell's Sunday-noon Parkersburg squeeze (`B139`); replaced Verena's alley X-ray sight of Rizzo seated box-left with seeing Rizzo's velvet coupe curbside (`B156`).
- **Beat `192`:** Grounded USGS geologist Dr. Miriam Halstead knowing Jonas Greer's name and secret Wheeling/Huntington ops via Hollister's stolen Borehole #1 trailer dossier.
- **Beats `199, 235, 238`:** Reattributed `B199` resonator deduction from Danny Novak to Bramwell Hollis; clarified Grant's copy of Miriam's USGS subsidence chart (`B235`); separated Dale Hollister's `B229` ammonium-nitrate affidavit from Grant's `B235` stolen blasting ledger proving `$90M` debt & crown-pillar blasting (`B238`).
- **Beat `268`:** Removed Maren Solis naming `"Samir Haddad"` a full day before Kost's Locker Row 14 roster is stolen in Beat `269` -> `"that Pittsburgh lock-tender"`.
- **Beat `298`:** Removed Jonas naming rogue Seventh House `"Captain Victor Marchetti"` before Livia identifies him mid-scene -> `"a bull-necked rogue Seventh House captain"` / `"Captain"`.

### C. Timeline, Calendar, "Solstice" Date Math & Continuous-Action Clocks
1. **Dec 17 Solstice-Approach vs. Dec 21 Winter Solstice Harmonization (`19` Beats: `B192, 196, 208, 217, 224, 225, 230, 232, 237, 240, 241, 242, 244, 245, 246, 247, 248, 250, 251, 252`):**
   - `Dec 3 + 14 days = Thu Dec 17, 2026`, four days before the true **Mon Dec 21, 2026 Winter Solstice** (correctly used in `B256–260`). Standardized all Season 4 references to Thu Dec 17 as the **`Solstice-approach breach` / `Seam Breach` / `fault-breach`**, reserving **"Winter Solstice"** strictly for Mon Dec 21.
2. **Hard In-Scene & Countdown Math Fixes:**
   - **Season 1:** `B12->14` (`16:52`, `16:58 DUSK`), `B15->16` (`18:15` exact 5-min delta), `B20` (`five` -> `seven years` since 2019), `B21/23/25` (Fri noon + 72h = `Monday noon`, reserving `Tue 1:45 AM` for `B32`'s fresh 72h mercury-scale clock), `B22` (Livia passed `ten minutes ago` after noon paper boat), `B25` (`two` -> `a few hours`), `B38` (logged Saturday 11:50 AM Maren escrow check-in), `B47` (`13:35`), `B51–54` (`17:34 -> 17:36 -> 17:39 -> 17:42`, `8h 11m` countdown), `B57` (`01:34`, `eleven minutes`), `B61` (`Good night` -> `Good morning` at 7:25 AM).
   - **Season 2:** `B72–74` (`11:50 -> 12:15`, `Eight hours later`), `B83–86` (`02:02 -> 02:05 -> 02:12 -> 02:20 LATE NIGHT FOG`), `B105` (`TUESDAY LATE NIGHT`), `B106` (`Day 8 Morning`), `B123->124` (`Eight minutes to midnight`, `eleven-fifty-five`, `B124 23:52`, closing 14 vanished bridge minutes), `B127` (`Tomorrow` -> `Wednesday` roof repair sync with `B126`).
   - **Season 3:** `B130` (`21:30`, `Nine-thirty`), `B136` (`two straight months` -> `four straight weeks`), `B139` (knuckles split `Lock Seventeen this morning`, not last Friday), `B140` (`Saturday` -> `Sunday` Lock-Gate Two deadline), `B145` (`48` -> `60 hours`), `B147` (`night-duty` -> `weekend-duty` at 1:20 PM), `B149` (`five` -> `twelve nights ago`), `B173` (`40` -> `60 hours`), `B179–182 & B186` (compressed dive timestamps `22:38 -> 22:40 -> 22:42 -> 22:44` matching `6 minutes`), `B185–187` (harmonized rest/weather/departure into `15:30` Marietta arrival), `B192` (`Four` -> `Two days ago` so Borehole #1 post-dates Nov 30 deed purchase).
   - **Season 4:** `B194` (`three-shift` -> `four-day` voucher), `B196` (clarified cedar floor's ~2h cushion to Sun 11:10 PM), `B210` (`60 min` -> `two hours ago`), `B211` (Pauline saved `two years ago` -> `six weeks ago`), `B218` (`34` -> `33 hours`), `B222` (`35` -> `75 minutes` before 23:20), `B240` (`48` -> `45 hours` sync with `B241 44h`), `B247–250` (`seven-o'clock countdown`, compressed `B248 18:40` & `B249 18:50` eliminating 55-min & 45-min mid-action freezes), `B250` (`forty` -> `fifty minutes` at 18:55), `B251` (repaired backward in-scene countdown `60s -> 5 min -> 10s` to strict chronological progression).
   - **Season 5:** `B263–266` (shifted `B264` `19:05 -> 17:15` sundown, `B265` `19:15 -> 17:16`, updated `B266` fast-forward `15h15m -> 18h14m`), `B277` (`Two` -> `Four hours ago`), `B283–284` (resolved 5h20m Huntington spillway `"twenty minutes ago"` contradiction via backup thaw-breakers tripping), `B293` (`ten` -> `fifteen minutes early`), `B299` (`23` -> `40 minutes`), `B300` (`15` -> `20 minutes`), `B303/307/308/309` (exact day-span math from Oct 22: `69` days Dec 30, `70` days Dec 31, `71` days Jan 1), `B307` (`ninety minutes` -> `two hours`).

### D. Ohio River Valley Geography, Driving Times & Jurisdictions
- **Season 1:** Anchored The Silver Pike near Bellaire (`B3`, `B4–5` `03:05/03:17`, `B22` `25 min`), fixed Wheeling <-> Marietta driving times (`B17 19:55`, `B18 21:45`, `B19 22:15`, `B20 23:25`), fixed Brambleford Route 50 distances (`B23 14:30`, `B24 17:10`), standardized `Wheeling Tri-State Bus Terminal` (`B50–51`).
- **Season 2:** Grounded Harlan's fast Bellaire arrival (`B66`), corrected East Liverpool -> Bellaire distance (`90` -> `50 miles`, `B80–82` + 45 mph fog speed), fixed Moundsville bi-state OH-WV levee (`B88, B93`), corrected New Martinsville/Sistersville highway (`Route 7` -> `WV Route 2`, `B102`), fixed Marietta -> Steubenville -> Weirton -> Marietta driving chain (`B107 13:45` + `two-o'clock` auction, `B111 16:50`, `B112 17:15` + `79 hours`), fixed Owen Gallagher's Marietta Lock 17 -> Bellaire transit (`an hour` -> `two and a half hours`, `B128`).
- **Season 3:** Fixed Parkersburg/Sistersville -> Huntington distances (`40` -> `120` / `170` river mi, `B140, B160`), fixed Belpre -> St. Marys direction (south -> north upriver, `B145`), harmonized Dead-Water freeze corridor (`220` river mi Wheeling–Huntington at `~1.8 mph`, `B160, B164`), fixed backward Point Pleasant -> Gallipolis Ferry freeze (`B164, B166`), fixed Gideon's `Two` -> `Thirty-five miles` Huntington line (`B167`), compressed Gallipolis Ferry -> Huntington drive (`16:30` -> `13:15` / `95 minutes`, `B168`), fixed Ravenswood/Marietta distances (`B165, B172, B173, B187`), split St. Marys garage landline from Route 2 van (`B166`), fixed cross-state Belmont County deed ledger -> `tri-state mineral-rights transfer index` (`B190`), fixed Brambleford WV highway (`Route 7` -> `Route 50`, `B192`).
- **Season 4:** Clarified 30-mi fault span (`B225`), fixed `11h` wait+drive phrasing (`B227`), fixed compass reversal `west` -> `east-southeast` of Salt-Well #3 (`B230`), fixed `Six miles` -> `Two hundred feet` cavern depth (`B239`) & explained 8h roof-fall shoring crawl (`B240`).
- **Season 5:** Fixed Parkersburg -> Huntington distance (`50` -> `100 miles`) & driving times (`B282–284`), standardized `Old East Trauma Wing` -> `Old Wing C` (`B295`), fixed Wheeling Mercy Hospital WV state references (`Ohio mud/steel` -> `West Virginia mud` / `hospital steel`, `B300, B302`), fixed Nadine Brooks's county (`Ohio County` -> `Belmont County`, `B311`).

### E. Object Custody, Vehicle Custody, Lore Year & Headcount Repairs
- **Season 1 Object & Vehicle Planting:** Planted Bramwell's Waystation schematics folio (`B8`), two salted-copper coils (`B27, B51`), Ruthie Varga's escrow hold on the 42 physical pre-1928 silver dollars + Dottie's 42 Belmont County probate carbons (`B43`), Tom's yellow flatbed at St. Jude (`B45`), counter-pulley rope (`B35`), and fixed `five` -> `six` headcount (`B54`).
- **Season 2 Vehicle Custody:** Replaced teleporting `dented grey sedan` (abandoned at Moundsville in `B93`) with `re-plated black Crown sedan` across `Beats 107, 110, 112, 115`; fixed `Nora's cedar hayloft` (`B104`) and `ice-pack` (`B103`).
- **Season 3 Custody & Headcounts:** Reconciled Nora's wool-hem secret pocket & `slipped` (not `sewed` while handcuffed!) 1898 affidavit (`B145, B151–152`); fixed `B173` (`9 mortals + 3 exiles = 12`) and `B184` (added Owen Gallagher & Artie Deluca -> `11` witnesses); replaced teleporting grey sedan at Marietta with Walt's white utility van (`B187`).
- **Season 4 Slag-Year Consistency:** Standardized all 6 erroneous `1919` Martins Ferry foundry slag references (`Beats 212, 217, 218, 219, 220, 223`) to canonical **`1910`** / **`nineteen-ten`**.
- **Season 5 Headcount:** Included Maren Solis in Beat `272`'s 14-ally roster behind Jonas & Talia.

### F. Meta-Leakage, Markdown & Copyedit Hygiene (`34` Instances Stripped)
- **TV/RPG Meta-Leakage Removed (`0` remaining):** `Season One` (`B64, B206, B211, B225, B262`), `Season Two` (`B80, B206, B211`), `two seasons` (`B176`), `SEASON THREE` (`B160`), `SEASON 4 MIDPOINT` / `four seasons` / `Season 4 Finale` / `Season Four` (`B224, B246, B256`), `Season 5 Act 1 Finale` (`B272`), `Episode One` (`B257, B309, B310, B316`), `Midpoint` / `(DAY X)` slugline scaffolding (`B96, B106, B115, B121, B146, B156, B158, B160`), `(336h)` / `` (`168h` exact!) `` (`B252, B254`), `magic reset` (`B271`).
- **Markdown & Formatting Stripped (`0` remaining):** `*The Kanawha Queen*` italics (`B147–150`), `` `168h` `` backticks (`B254`), `**PASSED...**` & `**BELMONT COUNTY WIRES RESTORED!**` bolding (`B277, B288, B295, B302`), consecutive duplicate speaker blocks (`B155` `TALIA`, `B249` `VERENA KRELL`), raw generation self-edit artifacts (`; Wait,` in `B242`, `; Wait;` in `B300`), typos (`myself` -> `herself` `B5`, `sleeve` -> `forearm` `B52`, `button` -> `unbutton` `B75`, `a oil-scented` -> `an oil-scented` `B168`, `stillness ,` -> `stillness,` `B315`, `cheering cheers` -> `cheering voices` `B318`), and collapsed all triple blank lines.

---

## 4. Six-Axis Gate-0 Final Verdict

| Gate-0 Axis | Verdict | Notes |
|---|---|---|
| **1. Epistemic Fog-of-War (M2)** | **PASS** | All `16` M2 leaks across Seasons 1–5 closed cleanly; zero omniscience or cutaway leakage remains. |
| **2. Timeline, Calendar & Clock Math** | **PASS** | Strict ISO monotonicity, `0` weekday errors across Oct 22, 2026–Jan 1, 2027, Dec 17 Breach vs. Dec 21 Solstice separated cleanly, all countdowns & continuous-action windows reconciled. |
| **3. Geography, Custody, Names & Math** | **PASS** | Ohio River Valley driving times, river miles, and state/county jurisdictions realistic; Livia 300-yr/1928 canon harmonized; vehicle/object custody & `7-of-12` / `412` / `3` bells / `3` weights / `4` pillars exact. |
| **4. Emotional, Physical & Rule Plausibility** | **PASS** | No-magic-resets honored across all 320 beats; adult 27–62 consent firewall spotless; supernatural rules consistent. |
| **5. Tier-1 Programmatic Integrity** | **PASS** | `hard_issues=0`, `warnings=0`, `word_count` strictly within `[339, 573]`, `0` 12-gram breakdowns, `0` ghost triggers, `FULL_SCREENPLAY.fountain` 100% synced. |
| **6. Zero-Tolerance Hygiene & Leakage** | **PASS** | `extended_leakage_scan=0`, `em_dashes=0`, `en_dashes=0`, `PERMA=0`, `markdown=0`, `meta_tv=0`, `dup_speakers=0`. |
