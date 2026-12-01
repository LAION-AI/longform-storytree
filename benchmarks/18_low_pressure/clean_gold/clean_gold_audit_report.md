# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `18_low_pressure`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `18_low_pressure` (*Low Pressure: The Unsealed Drum*, 18+ Adult HBO Atmospheric-Anomaly & Bureaucratic Thriller faithful to `w62_low_pressure`, 5-Season 320-Beat Companion RPG Rollout, Male PC `RUBEN`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic + full-verbatim 5-season semantic & plausibility audit across all **320 beats** (`beats.jsonl` — inspecting BOTH `player_input` AND `clean_script` / `screenplay_beat.script` — `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/18_low_pressure.json`), covering Seasons 1–5 (`Beats 1–64`, `65–128`, `129–192`, `193–256`, `257–320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `a56976d55e197b02bc2dd05f31a92202103c33b5443318babdfa687e04019a35`
- **Clean-Gold Bundle Size:** `320` units | **`204,859` total words** | **`~272,462` estimated tokens**
- **Visible Screenplay Size (`FULL_SCREENPLAY.fountain`):** **`145,942` visible words** (avg `456.1`, min `301`, max `627`) | **`~194,102` approx visible tokens** | `benchmark_qa.jsonl`: `419` QA items
- **Total Repairs Applied:** **`593` atomic surgical patches** across **`235` unique beats** (`beats.jsonl` repaired in-place + `FULL_SCREENPLAY.fountain` & `benchmark_qa.jsonl` regenerated 100% in sync via `RPGStateEngine.load_checkpoint`)
- **Tier-1 Forensic Audit (`rpg_pipeline/forensic_audit.py`):** `hard_issues=0`, `warnings=0`, `fountain_em_dashes=0`, `fountain_en_dashes=0`, `fountain_perma_mentions=0`, `ws_active_triggers=[]`, `ws_expired_trigger_count=18`
- **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** `0` hits

---

## 2. Deterministic & Cross-Season Invariants Verified

| Check | Scope | Result |
|---|---|---|
| **ISO Clock Monotonicity & Oct 2026–Apr 2027 Calendar + DST** | Beats 1–320 (`2026-10-16T00:20:00Z` [Thu Oct 15, 5:20 PM PDT] -> `2027-04-20T21:15:00Z` [Tue Apr 20, 2:15 PM PDT]) | **PASS** (`0` backward jumps, `0` weekday mismatches; Nov 1, 2026 US fall-back, Mar 14, 2027 US spring-forward, Mar 28, 2027 EU spring-forward, CLST UTC-3, JST UTC+9, GMT UTC+0, and SAST UTC+2 all exact) |
| **Planetary Octave Frequencies & Physics** | Beats 1–320 | **PASS** (`6.38–6.4 Hz` containment band, `7.14 Hz` -> `3.57 Hz` -> `1.785 Hz` -> `0.8925 Hz` exact octave chain; fixed `0.3%` flat drift in B011/B014, `25x voltage` in B133, `6.4-hertz` unit fix in B268–269, `3,800 m` Cascadia Axial Ridge depth across S2–S3) |
| **Cold War Severance Bunker Keys** | Season 5 (`Beats 257–320`) | **PASS** (`ALPHA-FR-02`, `ALPHA-UK-01`, `GAMMA-NO-01`, `GAMMA-US-01`, `BETA-ZA-01` 100% exact; reconciled Station Beta's hydrostatic bypass cam as its mechanical second key in B263) |
| **Core Object Custody & Continuity** | Beats 1–320 | **PASS** (Nora Lindholm's 1928 Homestake strike bar, Doreen Halvorsen's 1957 olive tackle box, Clara Boone's 1966 Bethany Choir tape, Day 1 1957 metal-can capacitor, Cedar Pole 42 brass plaque, Node 07 salvaged 1957 cast-iron housing, Penn's Vault Drawer Four courier valise, slit-open cream Stanford envelope) |
| **Injury & Laterality Persistence** | Beats 1–320 | **PASS** (Ruben's torn **left meniscus** consistent across all 5 seasons — zero right-knee flips, polar kneeling adjusted in B270/B300; Osei's burned right palm, Hannah's right thumb, and Captain Ray Delgado's cast removal at B175/B191 reconciled) |
| **Zero-Tolerance Hygiene, Age Firewall & Leakage** | `player_input`, `clean_script`, `scene_title`, `FULL_SCREENPLAY.fountain` | **PASS** (`0` em-dashes `—`, `0` en-dashes `–`, `0` backticks `` ` ``, `0` `**` bolding, `0` `\bPERMA\b`, `0` `END OF SEASON` / `Day 1` meta-leaks, `0` consecutive duplicate speakers, `0` minor sexualization — strictly consenting adults aged 31–101) |

---

## 3. Complete Repair Ledger by Forensic Axis (`593` Atomic Patches / `235` Unique Beats)

### A. Unified True-UTC Timeline, DST Alignment & Real-Time Clocks
1. **Systemic True-UTC Conversion (`Beats 1–68` + `Beats 69–76` CET Sync):**
   - **Defect:** Beats `1–68` originally stored local wall-clock time with a `Z` suffix (`2026-10-15T17:20:00Z` for 5:20 PM PDT), colliding with Season 2's switch to true UTC at Beat `69` and causing a 3-hour cross-country error at `B50->B51` (`6h 40m` instead of `10h 20m`) and a 5-hour error at `B68->B69` (`28h 10m` instead of `22h 10m`). Beats `69–76` omitted Norway's CET (`UTC+1`) offset.
   - **Repair:** Converted all `Beats 1–68` timestamps and dual `in_world_day_label` fields to exact true UTC accounting for pre/post-Nov 1, 2026 US DST (`PDT/MDT/EST/CST/PST`), shifted `Beats 69–76` by `-1 hour` so local CET matches spoken Norway clock times (`B073` `"eight-fourteen UTC"`, `B077` `"three days and seven and a half hours"`), and appended missing local JST times in `B078–B079`.
2. **Continuous-Action Compression, Flight/Transit Windows & Countdown Math:**
   - **Season 1:** Tightened `B004->B005` (`23m -> 6m`), `B008->B009` (`20m -> 50m`), `B029->B030` (`1h55m -> 15m`), `B044->B048` (6:10 AM pickup -> 6:40 AM true dawn arrival), `B049->B050` (2:30 PM -> 3:25 PM EST rush-hour Dulles window), and `B051–B057` (`22:45 -> 22:47 -> 22:50 -> 22:53 -> 22:54:40 -> 22:55:30` PST aligning the 7-minute chaff countdown and Side A's 4m12s tape math; wall altitude fixed `11,200 -> 10,800 ft` at `B055`). Moved `B020–B021` before 8:30 AM Reno flight, `B027` before 10:00 AM Charleston flight, and `B032` to `4:15 PM CST` (`5:15 PM EST`, past 5:00 PM OIG deadline). Grounded `B035` Minnesota snow-squall sleep stop and `B042` 10h I-95 drive.
   - **Season 2:** Fixed `B067` (`midnight -> four AM Oslo`), `B069` Keller arrival countdown (`38h`), `B070` (`five -> three weeks`), `B086` (`10:15 -> 11:00` departure), `B107` (`10m -> 25m`), `B108` (`two -> three days`), `B115` Midwest ice-storm ground-stop, `B125` Keller verification (`20:55:42 -> 20:54:42 UTC`, inside the 20:55 gate), `B068` (`all weekend`), `B077` (`last Tuesday`), `B089` (`this past Wednesday`), `B092` (`70h`), `B097` (`three weeks ago`), and `B104` (`seven weeks`).
   - **Season 3:** Fixed `B130` (`42m -> 72m` post-Solstice), `B145–146` & `B151` (*CS Meridian Star* Coos Bay staging stop & 190 nm AIS approach), `B160` (`Friday -> Monday` Jan 25 review), `B165` (`38h -> 46h` battery reserve), `B167–168` (fixed `-1h` CLST offset `13:40Z -> 12:40Z` = exact `9:40 AM CLST`), `B169–170` (`12 -> 13` days), `B172` (`11 -> 13` blind days), `B177` (`January twelfth -> eleventh` voltage shock), `B183` (`6:30 -> 8:40 AM PST`, exact 20m to 9:00 AM Pacific sharp!), `B189->B190` (`60s -> 5m` fantail-to-bridge transit; `46s -> 60s`), `B190` (`Saturday morning`), and `B192` (`20:30Z -> 23:15Z` = `3:15 PM PST / 6:15 PM EST` true Maine dusk!).
   - **Season 4:** Fixed `B196->B197` (`45m -> 10m`), `B198` (`Saturday dawn`), `B200->B201` (`2h45m -> 15m` & Feb 21 `00:00Z` post-S3-climax sync), `B211` (`Thursday -> Friday, March twelfth`), `B213` (`36h -> 3 days`, `dusk intervals`), `B217` (`25 -> 26 days`), `B218` (`today -> tomorrow` / `30h 20m`), `B235–B237` (fixed reversing Equinox countdown `109h -> 108h -> 99h` and compressed `25m/40m` mid-collapse freezes to `3m/3m`), `B246` (`24m -> 6m`), `B247` (`11:30 AM -> 12:05 PM MDT` past noon revocation), `B248–B249` (`5m` gap post-sunset), and `B252–B254` (aligned 20m/18m/5m varnish clock, `B253` title `The Seventh-Minute Drift`, and `B254` timestamp `15:22:00Z` = exact 2m shy of `15:24 UTC` Vernal Equinox).
   - **Season 5:** Fixed `B258–B260` 4-hour UTC-vs-EDT countdown bug (`28d 1h` -> `DAY 03 / 27D 22H` -> `27d 22h`), `B262` & `B267` transit holds, `B265` (`earlier`), `B268` (`TWENTY-ONE -> TWENTY-TWO DAYS`), `B271` (`ETA 15m`), `B274` pre-dawn Senate consent poll (reconciling B271 Hollis's `"Tomorrow"`), `B276` title (`Fourteen -> Seventeen Days`), `B277->B278` (`55m -> 2m`), `B286` & `B289` Thule weather head start, `B296–B306` real-time Station Gamma climax (`13:31Z`, `14:28Z` [7m exact on watch!], `14:31Z`, `14:32Z` [`Fifty-Three Hours`], `14:36Z`, `14:39Z`, `14:42Z`, `14:47Z`, `14:50Z`), `B301` (`4 -> 5 months`), and `B316->B317` (`9:30 PM EDT` true Silver Spring night, `13h 40m` delta).
   - **Synced All Downstream Elapsed-Time Phrases (`Pass 7`):** Re-verified and synced `B033, B049, B058, B184, B193, B202, B226, B238, B247, B248, B250, B279, B298, B307, B317` to match exact minute-level timestamp deltas.

### B. Epistemic Fog-of-War (M2) Omniscience Leaks Closed (`14` Leaks)
- **Season 1 (`6` leaks):** `B005` Kowalski (`Pole Forty-Two` -> `that bluff feeder`); `B006` Ruben (`almond glaze` -> `Tillamook bakery box`); `B007` Ruben (`page four` -> `fine print in those blue folders`); `B014` Penn (grounded Helena rental GPS + Osei lab deduction); `B027` Doreen (removed impossible knowledge of Penn's New Orleans rental -> attributed to Kowalski's travel-desk contact); `B051` Penn (`Lois's timber road` -> `old Forest Service Road Sixty-Four-Ten`).
- **Season 2 (`3` leaks):** `B072` Ingrid (grounded Astrid's boat deduction via harbor master shore-horn check); `B088` Hannah (`Elena's nephew` -> `your field survey`, closing premature leak ahead of B089); `B112` Pritchard (removed knowledge of Ole Lind's cutting torch -> `Keep Rack Four steady`).
- **Season 3 (`4` leaks):** `B132` planted Gerald Osei's Bandon repeater text (closing `B133`); `B138` grounded Okafor knowing Hollis Pritchard's identity; `B175` removed Ruben prematurely knowing `"147"` seabed-mining emails; `B192` removed Ruben knowing Hollis was on the line & `"drilling into South Dakota's granite"` before picking up.
- **Season 4–5 (`3` leaks):** `B193` Penn (`fifty-seven years of federal concrete` -> `seventy years of federal secrecy` ahead of B194's cylinder opening); `B196` Ruben (removed premature 6,500-psi Tuesday drillers' bounce-back); `B299` Albright (removed erroneous placement of Nora's 1928 Homestake strike bar in `Vault Drawer Four` -> `Arthur's Lead transcripts`).

### C. Major Chronology, Age Paradox & Canon Harmonization
1. **Alkali Flats Double-Event Fixed (`B016–B017`):** `B016` (Oct 21) revised to an initial pre-failure FAA radar variance & feeder-instability alert sending them south, reserving the 12-second upward salt rain & melted trooper radios strictly for `B017` (Oct 26, 9:42 AM).
2. **1947 Causality Inversion (`B029, B032`):** Shifted Redbud Parish filing of Project Quiet Ceiling from Oct 14 to **October 24, 1947** (`seven days after` the Oct 17, 1947 White Sands breach).
3. **Port Solitude Ferry Weekday (`B032, B039`):** Harmonized the dry-fog ferry incident to **Friday morning, Nov 6** (phoned by the Maine clerk to Doreen before Priority Express mailing).
4. **Character Age & Career Math:**
   - **Hollis Pritchard (`B041, B047`):** Age 58 in 2026 (age 6 in 1974) -> attributed the 1974 Nora split to **`Hollis's predecessor`**.
   - **Martin Barnes (`B010`):** `72 -> 76` (age 16 in 1966 yearbook darkroom).
   - **Kenneth Albright (`B259, B291–B306`):** Eliminated `68 -> 71` jump and 1974 treaty underage paradox -> standardized to **`78`** (age 25 in Oct 1974).
   - **Helene Moreau (`B262–B274`):** Fixed `21 in 1974` vs `69 in 2027` math -> standardized to **`73`** (`seventy-fifth birthday`).
   - **Rear Admiral Callaghan (`B186`):** `32 -> 38 years`; **Grant Albers (`B242`):** `40 -> 30 years`; **Nadia Benali (`B258, B277, B312`):** standardized to **`House Oversight Counsel Nadia Benali`**.
   - **Year-Span Math:** `B139` (`69 -> 68 years` since 1958), `B254–255` & `B308` (`76 -> 80 / nearly eighty years` since 1947), `B280 & B283` (`six -> nine Presidents` since 1974), `B045` (76-year truce expired in `2023`, decay tail inside four winters), `B025` (`three -> four states`), `B104` (`six -> four countries`), `B121` (`41 states -> 41 nodes`), `B278` (`six -> four continents`), `B311` (`three continents -> three oceans`), `B093–125/190` (`four hemispheres -> four continents`).
5. **Nora Lindholm's Archives (`B128, B192, B194`):** Fixed `B128` 1951 index card mentioning `"after Solstice"` & `"Gerald"` -> Nora's fresh 2026 postscript card; fixed `B192` 1951 cap engraving -> Nora's fresh steel-scribe 12-word inscription; fixed `B194` 1951 ink / 75-yr beeswax sealing 1957 AEC receipt -> 70-yr beeswax & 1957 re-seal ink.

### D. Object Custody, Injury Continuity & Physical/Geographic Grounding
- **Eliminated All Object Teleportations & State Regressions:**
  - `B024`: Walter Boone hands over Clara's **original 1966 Bethany Choir cassette** (preserving the 1991 splice in `B054–B056`).
  - `B049, B057`: Grounded Arthur Penn carrying Vault Drawer Four west inside his padlocked leather courier valise on the Reagan charter (eliminating the 2,400-mile overnight teleport).
  - `B059, B061, B063, B064`: Replaced phantom Cape Maren cast-iron housing with **Node Seven's salvaged 1957 cast-iron barometer housing** handed over in Timberline.
  - `B060`: Grounded pre-dawn dual-deck cassette dubbing at the forestry relay shack.
  - `B013, B016, B019, B126, B182`: Fixed `Ruben's leather folio`, Hannah's silver pencil drop spot (`Clyde Halloway's gravel lane`), Vern's photocopied routing slip, Hannah's brass compass (`in my palm`), and Delgado's `siphon-recorder log`.
  - `B191`: Removed Captain Ray Delgado's resurrected wrist cast (already removed Feb 9 in `B175`).
  - `B248–249, B256`: Fixed Stanford envelope state (`unopened/white` -> `slit-open cream`, matching `B217`); reconciled Stanford double-send (`B316–317` housing confirmation).
  - `B297, B310`: Added Ruben scooping Nora's 1928 strike bar off outside sandstone before entering Station Gamma (`B297`) and resting his palm on it inside his packed rucksack (`B310`).
  - `B251`: Restored canonical attribution `Clara Boone's 1966 Bethany Choir tape`.
- **Geography, Astronomy, Physics & Units:**
  - Standardized Cascadia Axial Ridge depth to **`3,800 meters`** (`B178–B189`); fixed `B183–184` Bremerton/Neah Bay distance & speed, `B150` `stern deck`, `B156` deep-ocean swell phrasing, `B144` `north-traveling` wave, `B140–142` `Highway 101` & `Monterey Regional Airport`, `B182–183` `Slip Four`, `B066` `Leknes flight`, `B088` `Route 23`, `B096–99` `4,100 m` ridge track, `B108` `Ninth Circuit` (Montana), `B120` `half a mile`, `B199` `Highway 385`, `B211` Cheyenne Mountain seismic coupling (`14s -> 4s` proportional to 392 mi vs 1,110 mi Sudbury), `B219` Gerald Osei past `Sioux Falls`, `B222–225` `Norris-Mammoth hydrothermal corridor` & true `6:30 PM / 7:55 PM MST` sunset/night, `B228/B231` `Pikes Peak`, `B230/B232` Ellsworth `50 miles / 4h`, `B241` Helios two-mile horizontal lateral casing, `B250/253/254` orbital Vernal Equinox alignment (not local solar terminator) & `Spring Equinox` (not `Spring Equator`), `B287–292` & `B305–306` Svalbard April continuous polar twilight / afternoon sun, `B300/B310` Marc Pelletier in **Sudbury** / Samuel Redhawk at **Yellowstone**, `B013/B081/B090/B093/B116/B152/B170/B173` sunrise/sunset lighting accuracy, and `B233–255` normalized Lead SD `location_id`s.
  - Fixed character/headcount slips: `B081/B086` `Judge Halvorsen -> Judge Sorensen`, `B099–100` `Ortiz -> Morales`, `B238` `12 -> 14` partners, `B240` added Gerald Osei to cage PI, `B253` `6 -> 5` cap lamps.

### E. Meta-Leakage, Formatting, Duplicate Speakers & Typos
- **Meta-Leakage & Markdown Stripped (`0` remaining):** Removed `END OF SEASON TWO.` (`B128`), `Day 1` / `Day One` meta-leaks (`B300, B317`), and raw markdown backticks `` `HOMESTAKE 4850 / OCT 1928` `` (`B194, B200`).
- **Consecutive Duplicate Speakers Eliminated (`5 -> 0`):** Resolved all 5 adjacent speaker blocks (`B075` `COLONEL MARTIN KELLER`, `B088` `HANNAH`, `B097` `PRITCHARD`, `B144` `HANNAH`, `B164` `HANNAH`) with grounded micro-action beats.
- **Copyedits & Typos Fixed:** `grayhound -> Greyhound` (`B019`), `lunged -> lunge` (`B053`), trailing-comma interruptions -> ellipses (`B046, B047, B058`), `Buenas tardes -> Buenos dias` (`B087`), `clip-board -> clipboard` (`B134`), `Directive -> Order 26-88` (`B136`), `noon red-eye -> midday` (`B145`), `white summer blues -> summer whites` (`B166`), `white -> blue clean-room suits` (`B213`), `Barefoot ... in thick wool socks -> Cross-legged` (`B248`), `three hundred-eighty-kilowatt -> three one-hundred-eighty-kilowatt` (`B256–257`), `three 180-kW banks -> totaling 180 kW` (`B268`), `gentleman! -> gentlemen!` (`B272`), `Belgian Unimog -> leased heavy snow Unimog` (`B290`), `wooden screwdriver -> wood-handled screwdriver` (`B318`).

---

## 4. Six-Axis Gate-0 Final Verdict

| Gate-0 Axis | Verdict | Notes |
|---|---|---|
| **1. Epistemic Fog-of-War (M2)** | **PASS** | All `14` M2 omniscience/premature-knowledge leaks across Seasons 1–5 closed cleanly; zero offscreen leakage remains. |
| **2. Timeline, Calendar & Clock Math** | **PASS** | Strict ISO true-UTC monotonicity across all 320 beats (`Oct 15, 2026 – Apr 20, 2027`), exact Nov 2026 & Mar 2027 DST transitions, `0` weekday errors, all countdowns & astronomical light cues verified. |
| **3. Geography, Custody, Names & Physics** | **PASS** | Pacific Northwest / Mountain West / Chile / Japan / Norway / Iceland / Svalbard / Cape Agulhas geography & transit times realistic; planetary octaves (`7.14 -> 3.57 -> 1.785 -> 0.8925 Hz`), all 5 bunker keys, and all hero props 100% continuous. |
| **4. Emotional, Physical & Rule Plausibility** | **PASS** | Left-meniscus & injury persistence honored across all 320 beats; adult 31–101 consent firewall spotless; non-anthropomorphic barometric/acoustic physics rigorously grounded. |
| **5. Tier-1 Programmatic Integrity** | **PASS** | `hard_issues=0`, `warnings=0`, `visible_words` strictly within `[301, 627]` (avg `456.1`), `0` 12-gram breakdowns, `0` ghost triggers, `active_trigs=[]`, `FULL_SCREENPLAY.fountain` & `benchmark_qa.jsonl` 100% synced. |
| **6. Zero-Tolerance Hygiene & Leakage** | **PASS** | `extended_leakage_scan=0`, `em_dashes=0`, `en_dashes=0`, `backticks=0`, `bold=0`, `PERMA=0`, `meta_tv=0`, `dup_speakers=0`. |
