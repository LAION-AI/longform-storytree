# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `17_dead_air_ohio_1983`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `17_dead_air_ohio_1983` (*Dead Air, Ohio (1983): The Ground-Wave Ledger*, Clean TV-14 / PG-13 1983–1984 Ohio, Great Lakes & St. Lawrence Analog Radio Mystery, 5-Season 320-Beat Companion RPG Rollout, Female PC `MAGGIE`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic + 100%-verbatim 5-season deep semantic & plausibility audit across all **320 beats** (`beats.jsonl` — both `player_input` AND `clean_script` / `screenplay_beat.script` — `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/17_dead_air_ohio_1983.json`), covering Seasons 1–5 (`Beats 1–64`, `65–128`, `129–192`, `193–256`, `257–320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `ae4f647574a2b84eb44c74b7cb24e55fc6cf0c98933e6d18e027944dc9e192e4`
- **Clean-Gold Size:** `320` units | `188,998` total words (`143,118` visible screenplay words; avg `447.2`, min `328`, max `645`) | `~251,367` estimated tokens
- **Total Repairs Applied:** **`417` atomic surgical patches** across **`207` unique beats** (`beats.jsonl` & `world_state.json` repaired in-place; `FULL_SCREENPLAY.fountain` and `benchmark_qa.jsonl` [798 QA items] regenerated 100% in sync)
- **Tier-1 Forensic Audit (`rpg_pipeline/forensic_audit.py`):** `hard_issues=0`, `warnings=0`, `fountain_em_dashes=0`, `fountain_en_dashes=0`, `fountain_perma_mentions=0`, `ws_active_triggers=[]`, `ws_expired_trigger_count=29`
- **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** `0` hits

---

## 2. Deterministic & Cross-Season Invariants Verified

| Check | Scope | Result |
|---|---|---|
| **ISO Clock Monotonicity & Nov 1983–Feb 29, 1984 (Leap Year) Weekdays** | Beats 1–320 (`1983-11-14T06:48:00Z` -> `1984-02-29T17:30:00Z`) | **PASS** (`0` backward jumps, `0` weekday mismatches across all 108 calendar days including Leap Day Wed Feb 29, 1984; all shifted ISO timestamps synced 100% with in-text clocks) |
| **Zero-Tolerance Hygiene & Leakage** | `player_input`, `clean_script`, `scene_title`, `FULL_SCREENPLAY.fountain` | **PASS** (`0` em-dashes `—`, `0` en-dashes `–`, `0` `\bPERMA\b`, `0` markdown `**`/`*`/`\``, `0` TV/RPG meta-leaks, `0` duplicate speaker cues, `0` bogus `(CONT'D)`, `extended_leakage_scan=0`) |
| **Clean TV-14 / PG-13 Content Firewall** | Beats 1–320 | **PASS** (`0` explicit content, `0` graphic gore, `0` minor sexualization; teens Darius Cole [16], Becca Halvorsen [16], and Simon Park [16] strictly grounded working-class allies; Quebec strong sacres `Tabarnac`/`Sacrament` replaced at `B214, B225`) |
| **RF, Physics, Frequency & Station Tallies** | Beats 1–320 | **PASS** (`741.25 MHz` NTSC Ch 59, `1420 kHz` WKLB, `59.00 / 29.50 / 14.75 Hz` octave dispersion, `58.94 / 58.86 Hz` ice drift, `118 Hz` second harmonic, `13` total continental stations `Station Zero + Stations 01–12` fixed at `B316`, `200 kW` dual-site S2 substation wattage harmonized, decimal-place, seismic, limestone-sound, and tidal-drift physics repaired) |
| **Injury & Health Persistence** | Beats 1–320 | **PASS** (Walter Krol's chronic bad left knee & S4 winter bronchial cough/recovery; Gene Barto's Nov 27 frostbite -> Dec 6 three-toe amputation -> Dec 10 crutches -> Dec 24 boot & cane [`B164`] -> Feb 29 solid boots; Dale Halvorsen's singed left eyebrow; Tommy Kowalski's scraped wrist) |
| **Object & Vehicle Custody** | Beats 1–320 | **PASS** (Kenny Donovan's Hatch B zipper-ring/wallet [`B108, B125`] vs Milepost 11 house-and-bicycle brass key ring & wool cuff [`B276–277, B315`] harmonized; Arthur Lindholm's original 1963 paper map kept locked at home per seed invariant; Darius's T-120 VHS cassette, Owen's 1961/1964 blueprints & bronze jumper, Pelletier's 1959 Pier 08 blueprint, brass vernier, FCC First-Class license, and 1974 Econoline custody all consistent) |

---

## 3. Complete Repair Ledger by Forensic Axis (`417` Atomic Patches / `207` Unique Beats)

### A. Tier-1 Hard Issues (`2 -> 0`) & Warnings (`2 -> 0`)
1. **Beat `31` (`INTRA_BEAT_REPETITION`):** Broke 12-gram overlap between belt-monitor radio pre-echo and Gail's spoken dialogue with authentic static breaks (`"BRAMPTON COUNTY DISPATCH... SLOW YOUR BREATHING, WALTER... NOBODY CLIMBS DOWN ALONE."`).
2. **Beat `36` (`INTRA_BEAT_REPETITION`):** Removed redundant narrated quote before Walter's identical spoken line (`"Walter's jaw clenches hard in the freezing wind."`).
3. **Beats `191–194` & `306–312` (`CROSS_BEAT_PHRASE_REPETITION`):** Varied consecutive identical `INT. BRENNAN & PARK RADIO REPAIR - SOUTH MAIN - MORNING/NIGHT` sluglines into distinct shop areas/times (`MAIN BENCH`, `TEST BENCH - 8:30 AM`, `FRONT COUNTER`, `RADIO BENCH`, `BRINE BENCH - 12:46 AM`, `DISPATCH BENCH - 1:52 AM`, `TEST BAY - 2:08 AM`, `PINE WORKBENCH - 2:12 AM`, `SHOP FLOOR - 2:16 AM`).

### B. Major Cross-Season Canon Harmonizations
1. **Kenny Donovan's Age & Key Ring Custody (`Beats 125, 152, 167, 276–277`):**
   - Standardized Kenny's age in Nov 1976 to canonical **22 years old** (fixing Season 3's `seventeen-year-old` drift in `B152` and Hess's sworn confession `B167`).
   - Harmonized Season 2 `B108`/`B125` (coat's **brass zipper-ring** & waxed leather wallet recovered 72 ft down Hatch B, with `K.D.` scratches pointing along the north drainage crawl-ledge) with Season 5 `B276–277`/`B315` (after scrambling out Hatch B's north drainage crawl-ledge toward Milepost 11, Kenny lost his **torn mustard wool cuff and pocket brass key ring** holding his back-porch & bicycle padlock keys on the north limestone ledge 42 ft NNW of the culvert).
2. **Arthur Dempsey's Title (`19` patches across `Beats 127, 128, 132–134, 139, 153, 162, 168, 184–186, 194–195, 210`):** Standardized **Senate Commerce Counsel Arthur Dempsey** throughout, removing every stray `"Senator Dempsey"` drift (including `B162`'s `"Senator Dempsey's counsel Arthur Dempsey"`).
3. **Institutional, Name & Title Canon:**
   - **Brampton Foundry Union Local (`Beat 124`):** Standardized `Local Three-Fourteen` -> **`Local Four-Oh-Two`** (matching `B268, B317`).
   - **Gail Donovan's Title (`Beats 129, 146, 165, 168, 185`):** Standardized all 5 stray `Mrs. Donovan` -> **`Miss Donovan`**.
   - **Nora Callahan's Newspaper (`Beats 293–294`):** Standardized `Cleveland Press` (which ceased publication June 17, 1982) -> canonical **`Lake Erie Press`**.
   - **Federal Judge Surname Collision (`Beats 262, 270, 271, 279, 302, 304, 305, 312, 313, 316`):** Renamed `Judge Callahan` -> **`Judge Gallagher`** across all Season 5 beats and `world_state.json`, eliminating the unacknowledged surname collision with reporter `Nora Callahan`.
   - **Node 07 Harmonization (`Beat 191`):** Preserved Cleveland as `Node 07` (`B119–120`) by revising `Lake Ontario's Node 07` -> `past the seven Great Lakes nodes and Lake Ontario`.
   - **Gene Barto Recovery (`Beat 164`):** Revised Dec 24 (18 days post-amputation) from `two steady boots` -> `a heavy winter boot and cane`, bridging Dec 10 crutches (`B126`) to Feb 29 solid boots (`B317`).

### C. Epistemic Fog-of-War (M2) Leaks Closed (`21` Leaks Repaired)
- **Season 1:** Closed Simon knowing Walter's June 14 date, `$1` transfer, and `110-ft` shaft (`B10`); Tommy thanking hidden Maggie instead of Simon (`B14`); Ray knowing the 48-hour lead (`B15`); grounded Walter knowing about Dale at Lou's panel (`B21`) and Becca knowing 9:30 City Hall (`B22`); closed Darius predicting `"Forty-eight seconds"` 5 hours early (`B25`) and Maggie logging `"Forty-eight seconds"` before the feed ends (`B26`); removed Simon echoing Lindholm's private 90-ft iron rungs warning (`B29`); fixed Maggie misquoting Hale's `"clean baseline"` (`B34`), Walter's Hatch B opsec slip (`B36`), and grounded the tavern rumor (`B37`).
- **Season 2:** Fixed Walter/Gail Beat `63->65` cellar/kitchen seam (`B65`); harmonized Hess's knowledge of Hale's leak (`B95`); removed fabricated `"three-finger shorthand"` callback (`B95`) and grounded Hale's mailed affidavit to the Ashtabula `Lake Erie Press` bureau desk (`B98`); closed Hess's triple M2 leak on Maggie's private 200:1 quartz divider & 0.8-ohm spec (`B118`) and Hatch B plumb-line water mirror (`B127`).
- **Season 3:** Closed Maggie naming Captain Pete Sorensen before Ray tells her & forgetting Slip 4 (`B135`); closed Hale reading opening seacocks / exact 400 tons off a scope (`B142`); removed pre-knowledge of Haldane's `"twenty miles"` (`B150–151`) and Kestrel's `"four feet of Thunder Bay ice"` before Nora's report (`B162`).
- **Season 4:** Closed visual telepathy over an audio phone (`SLSA-59-BR08` now read aloud, `B195`); bridged MacLeod's `M.P.` lookup (`B196`); grounded Deschamps knowing Maggie's Pier 08 reading via Bouchard's dispatch (`B202`); fixed Rialto amp pre-echo (`B205`); removed Maggie naming Savard's `"two-millimeter"` fracture before Savard reveals it (`B232`).
- **Season 5:** Grounded Hale knowing Kellerman's 3 PM Akron-Canton activity via FAA charter flight-plan logs (`B271`); closed Walter prematurely naming `"Grant Hollis"` a day before his Beat 294 introduction (`B293`).

### D. Timeline, Calendar, UTC, Countdown & Continuous-Action Clock Repairs
- **Season 1:** `B7` (`yesterday morning`), `B16`/`B18` (`34h` / `2h`), `B24` (`6 days before Thanksgiving`), `B32` (`01:25 AM` + `Friday morning` + Sunday sleep math + `B33` `31h`), `B42/B62/B63` (`NOV 26-30 STORM MASTER` / `NOV 1-25`), `B44` (`EXT. COUNTY ROAD 7 - FIFTEEN MINUTES LATER`), `B52` (`final closing team back into Hopkins`), `B53` (`tonight` ×2), `B64` (`07:10 AM` + `20 min` dummy dubs + `63h` horizon).
- **Season 2:** `B65` (`07:11 AM` + `63h` horizon synced with `B79`), `B72` (`13.5h`), `B78->79->80->81` (`21:54 -> 21:55 -> 21:57`, `Two minutes ago`, `Nine-fifty-five sharp`), `B85` (`10:33 AM`), `B93->94` (`35s`, `02:15:10`), `B96` (`5h after`, `4 days`), `B98` (Sunday-evening blue box -> Monday morning courier bag), `B101` (`41h`), `B106–114` (compressed realistic Hatch B shaft descent/extraction `22:45 -> 23:44`), `B116` (`Just over an hour`, `9 days`), `B121` (`02:14:36 AM` exact +21s), `B127` (`08:25 AM` exact 5 min before `B128 08:30 AM`).
- **Season 3:** `B129` (`35 min ago`), `B134` (`Wednesday afternoon`), `B136` (`earlier this afternoon`), `B139–141` (`10h` drive, `10.5h` countdown), `B144` (`20 min ago`), `B157` (`24 min` to 2:14), `B162` (`this morning`), `B171` (I-90 snow squalls delay), `B184` (`30h` through pack-ice to `B185`), `B189` (`earlier this morning`), `B190` (`Port Arthur, Ontario` pre-1970 name + date stamp), `B191` (`Ten quiet minutes` + `Two final winter ticks`).
- **Season 4:** `B194` (`48h`), `B195` (`Tuesday afternoon`), `B197` (`an hour ago` + Saturday hammer continuity), `B200` (`17:47` `NIGHT`), `B214` (`wire-authorized at 6 AM`), `B225/B230/B231` (pack-ice Montcalm arrival reconciled), `B227` (`08:55 AM`), `B229` (`Lake Erie monitor`), `B230` (`thirty years` since 1954), `B237->238` (`02:50 -> 03:03 AM` realistic fjord transit), `B244` (`07:50 AM` `MORNING`), `B252` (`by tomorrow morning`), `B254` (evening crossing into Ohio -> `B255 07:50 AM`).
- **Season 5:** `B258` (`08:33 AM` + answer Caleb before hanging up), `B265/B281/B285` (fixed 5-hour UTC errors: `18:50:04 UTC` & `18:20:02 UTC`), `B268` (`Afternoon, brother`), `B271` (`17:16`), `B272` (`36h from right now`, `twenty-eight days early`), `B286–287` (`22-year-old emeritus memo`, `20:22`), `B295` (`10:03 AM`, `Seven days from tonight`), `B307` (`00:46 AM`, `Eighty-eight minutes left`), `B308/B310` (Marshal Deluca ETA `22 min` / `2 min` locking onto `B311 02:14:28 AM`), `B312–313` (`03:45 AM` realistic 89-min winter drive), `B314` (`fifteen weeks and two days`), `B320` (`17:30` exact `five-thirty`, `warmly lit shop`, added `INT. COURTHOUSE DINER - SOUTH MAIN - EVENING`).

### E. Geography, Technical Physics, Custody & Presence Repairs
- **Geography & Transit:** Fixed `B32/B36/B61/B64/B65` (Ohio Lake Erie distances), `B124` (`driving` up Route 71), `B135` (Ashtabula Slip 4 flux discharge & Detroit River timing), `B197` (I-90 past Buffalo/Syracuse -> north on I-81 past Watertown), `B209` (`500 miles` Cornwall–Brampton, `early morning rail`), `B210–211` (`Galipeault Bridge` on Hwy 20, preserving real `Mercier Bridge` at Lachine Rapids in `B213–214`), `B230` (`135 miles` Quebec City–Tadoussac), `B249–252` (`580 miles` Quebec City–Cabot Strait; `1,300 miles` Cape Breton–Lake Erie), `B278` (`80 miles` west to Oberlin), `B285` (`Cleveland Lakefront Station`).
- **RF, Seismic & Acoustic Physics:** Fixed `B51` (`180°` phase opposition), `B83/B116/B119` (exact decimal-place counts), `B85` (`Forty-Seven-Delta-Nine` voucher prefix), `B96` (`two ten-yard` mixers = `40 tons`), `B98/102/114–121` (`paired 50-kW` = `100 kW` per town -> `200 kW` combined), `B103/B110` (`field-strength meter`), `B145–146` (`81 seconds` sound transit over 200 mi wet limestone), `B162/165/173/180` (`half-megawatt` for 450 kW), `B175` (`four feet` pack-ice), `B204` (`27 seconds` seismic lag for 160 km), `B218–219` (`kettle brine`), `B221` (`34 seconds` P-to-S lag for 180 mi), `B231` (`ten kilowatts`), `B248–250` (`1,000 yards` at `1.2 knots` = ~25 min + rotary pneumatic chopper-valve for 118 Hz), `B316` (`All thirteen continental stations`).
- **Object Custody, Presence & Metadata:** Fixed Tommy's `flannel` cuff (`B13–14`), Arthur's hand-copied 1963 coordinates (`B32/62/63/65/75`), Beat `62` evidence box handoff, Darius's T-120 VHS staying in Maggie's grounded shop tube tin (`B75`), `B112` (`HARNESS LINE`), `B114` (`Ray's pickup cab`), `B123` (dawn wire photo & 1976 docket), `B125` (brass house key & thermos), `B147` (`my laminated FCC First-Class ticket`), `B174/B183` (Simon & Gail bi-location), `B185` (Econoline relayed to Port Huron), `B240` (removed teleported scope in Baie-Sainte-Catherine hut), `B253–254` (Pelletier's `1959` Pier 08 blueprint), `B270/B278` (Owen's `1961` Bell Labs blueprint), `B273` (`federal FCC show-cause slip`), `B289/B298/B300/B303/B318` (Simon, Claire, Haldane/Deschamps Montreal flight, absent Walter, Mrs. Kowalski's kitchen Philco), and `location_id` metadata (`B58, B217, B220, B297`).

### F. Meta-Leakage, Markdown, Speaker Cues & Copyedit Polish
- Stripped `Season One's` (`B120`), all `25` markdown formatting tags (`*...*`, `**...**`, `` `...` `` across `B84, B128, B139, B148, B192, B195, B279, B283, B294, B299, B310, B314`), spaced-comma glitches (`B187, B188, B191`), typos (`B8, B84, B101, B104, B111, B185, B211, B228, B248, B254, B300`), standardized speaker cues (`NOVAK`, `WARD`), moved post-exit speeches before exits (`B2, B63`), fixed all `16` remaining bogus `(CONT'D)` cues, and merged all `21` consecutive duplicate speaker blocks.

---

## 4. Six-Axis Gate-0 Final Verdict

| Gate-0 Axis | Verdict | Notes |
|---|---|---|
| **1. Epistemic Fog-of-War (M2)** | **PASS** | All `21` M2 leaks & fabricated callbacks across Seasons 1–5 closed cleanly; zero omniscience or cutaway leakage remains. |
| **2. Timeline, Calendar & Clock Math** | **PASS** | Strict ISO monotonicity (`1983-11-14T06:48:00Z` -> `1984-02-29T17:30:00Z`), `0` weekday errors across 1984 Leap Year, UTC offsets exact, all continuous-action windows & countdowns reconciled. |
| **3. Geography, Custody, Names & Math** | **PASS** | Ohio, Lake Huron & St. Lawrence geography/transit realistic; Kenny Donovan age/key ring, Local 402, Counsel Dempsey, Lake Erie Press, Judge Gallagher, and `13` stations (`00–12`) 100% harmonized; all RF/seismic/acoustic physics sound. |
| **4. Emotional, Physical & Clean TV-14 Plausibility** | **PASS** | Strict Clean TV-14 / PG-13 firewall (`0` violations); injury & health persistence (Walter, Gene, Dale, Tommy) honored across all 320 beats. |
| **5. Tier-1 Programmatic Integrity** | **PASS** | `hard_issues=0`, `warnings=0`, `word_count` strictly within `[328, 645]`, `0` 12-gram breakdowns, `0` ghost triggers, `active_trigs=[]`, `FULL_SCREENPLAY.fountain` & `benchmark_qa.jsonl` 100% synced. |
| **6. Zero-Tolerance Hygiene & Leakage** | **PASS** | `extended_leakage_scan=0`, `em_dashes=0`, `en_dashes=0`, `PERMA=0`, `markdown=0`, `meta_tv=0`, `dup_speakers=0`, `bogus_contd=0`. |
