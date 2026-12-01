# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `23_iron_lantern_road`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `23_iron_lantern_road` (*The Iron Lantern Road: The Weigh-House Tally*, Clean TV-14 / PG-13 1696–1697 Winter Frontier & Hydraulic Engineering Adventure, 5-Season 320-Beat Companion RPG Rollout, Female PC `BRIGID`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic scan + 100%-verbatim 5-season semantic, epistemic, physical, geographic, hydraulic, maritime, and continuity audit across all **320 beats** (`beats.jsonl` — inspecting BOTH `player_input` AND `clean_script` / `screenplay_beat.script` — `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/23_iron_lantern_road.json`), covering Seasons 1–5 (`Beats 1–64`, `65–128`, `129–192`, `193–256`, `257–320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `c393e847cdf0961b12802308725dd68811fd21dfd8ee4ada1592a3807395018f`
- **Clean-Gold Bundle Size (`clean_gold_story.txt`):** `320` units | **`186,971` total words** | **`~248,671` estimated tokens**
- **Visible Screenplay Size (`FULL_SCREENPLAY.fountain`):** **`140,239` visible words** (avg `438.2`, min `303`, max `545`) | **`~186,517` approx visible tokens** | `benchmark_qa.jsonl`: **`679` QA items**
- **Total Repairs Applied:** **`386` targeted semantic/epistemic/physics/calendar/custody repairs** + **`27` cross-season canon unifications** + **`56` raw-markdown field strips** across **`206` unique beats** (`beats.jsonl` and `world_state.json` [`5` syncs] repaired in-place; `FULL_SCREENPLAY.fountain` and `benchmark_qa.jsonl` regenerated cleanly via `RPGStateEngine.load_checkpoint` -> `export_human_screenplay` / `export_benchmark_qa`)
- **Final Tier-1 Deterministic Audit (`rpg_pipeline/forensic_audit.py`):**
  - **Hard Issues:** **`0`** (down from `1`: Beat `320` `INTRA_BEAT_REPETITION`)
  - **Warnings:** **`0`**
  - **Em-dashes (`—`) / En-dashes (`–`):** **`0`** / **`0`**
  - **`\bPERMA\b` Leaks:** **`0`**
  - **Active Triggers:** **`[]`** (`20` expired triggers)
  - **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** **`0`** (`player_input=0`, `clean_script=0`)
  - **Strict ISO Clock Monotonicity (`1696-12-09T06:50:00Z` -> `1697-02-24T18:15:00Z`):** **`320 / 320` strictly monotonic (`0` backward or duplicate timestamps)**
  - **Scene Slugline `HH:MM` & Weekday vs ISO Clock Sync:** **`0` mismatches** (repaired `B155` and `B277`)
  - **1696–1697 Calendar Weekday Verification:** **`0` mismatches** across Sunday Dec 9, 1696 – Sunday Feb 24, 1697 (exact 77 days / 11 weeks)
  - **Clean TV-14 / PG-13 Content Firewall:** **`100%` verified spotless** (zero explicit content, zero graphic gore, zero minor sexualization; all 34 benign lexical hits such as *steam-cock*, *bleed-cock*, *breast pocket*, *naked flame*, *crossbow cocked*, *hull kisses pilings*, and Beat 320's clean closing kiss manually verified; Stoker Joris bumped `19 -> 20` in `B159` & `world_state.json` for strict 100% `age 20+` canon compliance)

---

## 2. Deterministic & Tier-1 Mechanical Audit Summary

| Check | Pre-Repair | Post-Repair | Status |
| :--- | :---: | :---: | :---: |
| Beat count (`beats.jsonl` & `FULL_SCREENPLAY.fountain`) | `320` | `320` | PASS |
| Tier-1 Hard Mechanical Issues (`forensic_audit.py`) | `1` (`B320`) | `0` | **PASS** |
| Tier-1 Warnings (`forensic_audit.py`) | `0` | `0` | PASS |
| Strict ISO monotonicity (`1696-12-09` -> `1697-02-24`) | `320/320` | `320/320` | PASS |
| Slugline Day / `HH:MM` vs ISO timestamp sync | `2` (`B155`, `B277`) | `0` | **PASS** |
| Duplicate consecutive same-speaker cues | `1` (`B160` `DOSS`) | `0` | **PASS** |
| Raw markdown (`*`, `**`, `` ` ``) fields in beats | `57` (`37` beats) | `0` | **PASS** |
| Em-dashes (`—`) / En-dashes (`–`) in `beats.jsonl` & Fountain | `0` / `0` | `0` / `0` | PASS |
| `\bPERMA\b` leaks & `extended_leakage_scan` hits | `0` / `0` | `0` / `0` | PASS |
| Active triggers in `world_state.json` | `[]` (`20` expired) | `[]` (`20` expired) | PASS |
| Clean TV-14 / PG-13 content firewall (`age 20+` strict) | `1` minor age (`B159` `19`) | `0` violations | **PASS** |

---

## 3. Summary of Surgical Repairs Across All Five Seasons

### A. Cross-Season Canon, Hygiene & Tier-1 Mechanical Repairs
1. **Beat `320` Tier-1 `INTRA_BEAT_REPETITION` (`1 -> 0` Hard Issues):** Varied Tomasin's answering toast (`"To Odrin Pemble's cleared ledger, to Father's dry bronze measure, to every level arch between Pier Three and Rime-Saddle Pass..."`) to eliminate the 12-gram verbatim echo of Brigid's toast (`"fathers straight plumbline to honest weights along the iron lantern road and"`), restoring `hard_issues == 0`. Also corrected `B264`'s 12-gram echo between Haldor and Tomasin.
2. **Master Venn Custody Continuity (`S2 B119` <-> `S5 B264`):** Fixed `B264`'s contradiction claiming Master Venn `"vanished out of Siltgate before Tallow's trial"` (he testified as Crown witness and was remanded in `S2 B115–119`) -> `"broke out of Siltgate's witness-parole house weeks after testifying at Tallow's trial and fled south!"`.
3. **Brigid's Iron Hook-Wrench Custody (`S1 B61` <-> `S5 B318`):** Fixed `B318` claiming Brigid `"left [her old iron hook-wrench] on Rime-Saddle's glacier-sluice"` (Bramwell returned it in `B61` and she used it through `B278`!) -> Gretka's new Three-Realm tin-bronze wrench is balanced to the half-ounce of her `"scarred, battle-bent old iron hook-wrench"` from Rime-Saddle through Old River-Toll Pier.
4. **Pier Three Cutwater & Companion Plaques (`S2 B123/127` <-> `S5 B313–314`):** Harmonized December's Article Nine Charter plaque (south face) with February's 1697 Odrin Pemble & Bridge-Master Fenwick memorial plaque by specifying Master Oswin cut and dressed the matching **north-face memorial recess** into Pier Three's already-healed cutwater.
5. **Global Material, Spelling, Age & Markdown Hygiene:** Standardized Oskar Lind's diving-bell to **`bronze diving-bell`** across Seasons 3–5 (`B250–320`), standardized `coal-shoot` -> `coal-chute` and `guttapercha` -> `gutta-percha`, bumped Stoker Joris `nineteen-year-old` -> `twenty-year-old` (`B159` & `world_state.json`), fixed duplicate consecutive `DOSS` speaker block (`B160`), synced sluglines on `B155` (`01:50:00Z`) and `B277` (`21:15:00Z`), and stripped all `56` raw markdown fields (`**`, `*`, `` ` ``) across Seasons 4–5 (`0` remaining).

### B. Season 1 Repairs (Beats 1–64: Sun Dec 9 – Fri Dec 21, 1696)
- **Epistemic Fog-of-War (`M2`):**
  - `B32`, `B34`: Removed Doss's impossible knowledge of Gretka's private `"soft-lead"` collar patch (`"cracked/fractured brass"`).
  - `B31`, `B39`, `B49`, `B52`, `B61`: Grounded `"IRON LEDGER"` boiler side-plate stencil (`B31`), `"Chief Engineer Halver, Iron Ledger"` chart signature (`B39`), and Lead Sapper shouting `"Corporal Brunt!"` (`B52`); removed premature `"Corporal Brunt"` (`B49`) and Nessa's premature `"Lieutenant Kranz"` (`B61`).
  - `B62`: Stripped Master Hallet's omniscient optical-relay seed-bleed knowing Seraiah's exact `"third cedar plank"` hiding spot.
  - `B5`, `B7`: Softened Brigid's premature `"Kettrel customs already logged"` claim (`B5`) and Gretka's exact `"three fen-drainage charters"` seed-bleed (`B7`).
- **Calendar, Travel, Spatial & Physics Fixes:**
  - `B17`: Bridged missing Wednesday Dec 12 (`"two freezing nights, Tuesday and Wednesday, locked inside Brackenfold's lower watch-post while snow-drifts blocked the upper cedar bridge"`).
  - `B27`, `B41`: Reconciled Barrowkiln -> Timbercross march math (`"until dawn tomorrow"` rallying + `"three nights"` marching inside Mon Dec 17 -> Fri Dec 21).
  - `B51–B60`: Removed 2-hour sapper-climb freeze (`B51`), compressed locomotive approach timestamps (`B53` `15:35`, `B54` `15:42`, `B55` `15:48`, `B56` `15:54`) & fixed `400 -> 300 yd` (`B53`), aligned `16:10` dusk countdown (`B57` `6 min`, `B58` `3 min`, `B60` `60 sec`), fixed Miller's lore contradiction (`"twelve winters dark"` -> `"twelve winters unserviced"` / gimbal shear, `B59`), eliminated Bramwell's 30-second locked-gate teleport (`B60` smashing frost-seized gate latch with hatchet), and fixed ledge distances (`B56`, `B60`) & `"last twelve upper iron rungs"` (`B55–56`).
  - `B62–B64`: Eliminated Torvald's impossible 2-day uphill night climb in <3 hours (fled Barrowkiln at dawn with blueprint corner, spotted Doss's rail-car screaming south from upper Viaduct relay-ledge 3 hours prior), shifted `B63` to `20:20`, and fixed Nessa's `"three hours south"` -> `"two days' hard winter march south"` (`B64`).
- **Custody, Phantom Cues & Quantitative Polish:** Fixed `B1` (`southbound -> northbound`), `B2` (`your -> these 44 treads`), `B3` (`Master Fenwick -> Keeper Pemble`, `noon water -> morning flood-tide` at 7:08 AM), `B6` (phantom Tomasin cue & `brass -> copper` weigh-chit), `B14` (phantom Maren cousins cue), `B23` (`3 -> 4 nights`), `B35` (satchel shifted to unbroken right ribs), `B43` (Bramwell produces Folio 47 beside Odrin's confession), `B44` (`18 -> 32 in` cavalry saber), `B52`/`B61` (Brunt + `5` sappers = `6` men / `12` crampons; `Reedmere -> Viaduct`), `B56` (`broken viaduct -> broken trestle`).

### C. Season 2 Repairs (Beats 65–128: Fri Dec 21 – Mon Dec 31, 1696)
- **Anachronisms & Epistemic Fog-of-War (`M2`):**
  - `B72`, `B73`, `B75` (+ `world_state.json`): Fixed future-year anachronism **`1879` -> `1679`** (4 occurrences).
  - `B83`: Removed Nessa & Borin's indoor pre-knowledge of `"Major Garret"` and `"twelve-pound bronze mortars"` prior to Corwin's `B84` visual sighting.
  - `B100`: Removed Doss's triple Fog-of-War leak (`"thirty boots"`, `Coal-Harrow`, `"Saturday dusk"`), plus fixed `Halver -> Tomasin` blueprint attribution.
  - `B127`: Removed Doss stamping Brigid's bespoke Dec 31 `"Chief Hydraulic Assessor"` title two nights early on Dec 29.
- **Prop Custody, Architecture, Ink & Seed Invariant:**
  - `B67`: Drafted Section Twelve tally onto a clean vellum warrant sheet over Brigid's oilskin weigh-slate so she keeps her weigh-slate (`B70–105`).
  - `B118`: Eliminated duplicated lease receipt & notched brass archive key (laid Hailstone cedar sprig beside the receipt & key Master Hallet already delivered in `B66`/`B107`).
  - `B126`: Replaced `"North Star's sheared cedar spar"` (locked in Weigh-House by Pel in `B125`) with `"the blackened sulfur-slag splinter scraped from North Star's spar"`.
  - `B70`: Removed uncounted Watchman Torvald from Outer Stone-Hall to preserve Haldor's strict 6-envoy gate limit (`B68–71`).
  - `B79`: Unified Vorn's bore-progress tally ink from `"purple"` to `"green"` (matching `B81` copper-gall forensic proof).
  - `B90–93`, `B98`: Clarified kiln-vault auxiliary Sixth-Level service hatch and flipped the inverted 16-rung ladder direction (climbing **down** from 4th Level to 6th Level, and **up** back to 4th Level in `B98`), plus fixed `"wool woolens"` typo (`B92`).
  - `B116`: Restored Seed Hard Invariant (`"Four winters in your debtor gaols, the last three months waist-deep in your flooded river-cell"`).
- **Timeline, Geography, Headcounts & Staging:** Fixed `B66` (`12-year leasehold`), `B68` (`30 -> 40` Brackenfold scouts), `B70` (`last night -> two nights ago`), `B73` (`12 -> 14 days`), `B74` (`4 -> 6 days`), `B76` (`6 hours -> 2 days` off Rime-Saddle), `B77` (`3 -> 5 hours`, `Red-Ford -> south-canyon winch-shaft`), `B80` (`5 -> 3 lowland agents`), `B81–83` (horizontal vs vertical `-240`, limestone gavel, `1660` veteran hoist drum), `B90–92` (`10 -> 12` relief squad), `B95` (`7 -> 8 silent hours`), `B101–104` (south-canyon spur to lowland transfer yard, 2h sled ride, `200 mi` -> chalk peaks, `B104` porch staging), `B109` (`18 -> 19 mornings`, `3 -> 5 nights`), `B110` (`30 -> 32` northern fighters), `B112` (overnight ice-arch concealment), `B115` (`14:03 -> 14:00` matching 3m40s fusible plug), `B119` (`4 -> 9 days`).

### D. Season 3 Repairs (Beats 129–192: Tue Jan 1 – Sat Jan 19, 1697)
- **Maritime Physics, Hull Drafts & Geography:**
  - `B140`, `B170`, `B173`, `B181`, `B182`: Fixed *Ash-Vane*'s draft contradiction (`9 ft -> 6'3"`) and deepened the outer channel lead (`6-ft -> 7-ft`) so *Ash-Vane* (`6'3"`) clears it while *Sovereign Anvil* (`9'0"`) grounds cleanly.
  - `B129`: Deleted physically absurd `"forty-ton"` from *Coal-Harrow*'s twin cast-bronze steam capstans.
  - `B143`, `B171`, `B179`: Unified Brigid's folding brass draft-rod to `6 ft` (`3-ft -> 6-ft` in `B179`), added knotted hemp sounding-line for 18-ft soundings, and fixed `6 knots -> 6 feet` at dead low slack (`B143`).
  - `B170`, `B180`: Aligned drifting pontoons to `"Pontoons One and Two"` (honoring `B172` bolting Pontoon Three).
  - `B183–184`: Fixed 40-mile Western Flats -> Saltmarsh Bar teleport (`16:15 -> 21:30` = ~7h under Spring Tide), put Alva Rusk & Miller Garv aboard the convoy, changed `"grounded"` -> `"trapped"`, and had Doss sail west overnight under white canvas.
- **Epistemic Fog-of-War, Timestamps & Continuity:**
  - `B135`, `B142`, `B152`, `B164`: Closed M2 leaks (`Master Fenwick -> young bridgewright` `B135`, `eighteen-foot -> submerged basalt sill` `B142`, `12 -> 20` *Sovereign Anvil* marines `B152`, dispatch source & `40 ships -> 4 ships` `B164`).
  - `B138–140`, `B146`, `B149–152`, `B155`, `B158–159`, `B168`, `B172`: Eliminated frozen-action clock breaks (`B138–140` `09:12/09:16/09:28`, `B146` `18:55` matching 7:00 PM supper bell, `B149–152` morning recess `10:25/10:35/11:00`, `B155` `01:50` synced to slugline, `B158–159` real-time boiler crisis `16:08/16:12`, `B168` `17:18`, `B172` `08:15`).
  - `B146–147`, `B162`: Fixed S2->S3 seam `"on New Year's Eve"` -> `"on December twenty-ninth"`, `4FT-9IN -> 5FT-6IN` flood bore chalk-chit, and *North Star* bow-strake timber/assay consistency.
  - `B136`, `B141`, `B149`, `B156`, `B160`, `B164`, `B168`, `B175`, `B184–187`, `B189`, `B192`: Fixed slack-tide wording, `48 -> 52` hours title, `"bare gloved"`, Doss's sunset deadline, `48 -> 40` hours & `40-lb` hammer, `6 -> crisp Admiralty citation`, `45 -> 60` min (`B175`), Oswin's Weigh-House bond counterpart, pier timber-planked stone, Ysolde's proxy seal & Siltgate stamping order, Clause Seven recess patents, `18 -> 16` freezing days (`B189`), and `B192` (`17 days till February fifth` + `Siltgate weigh-seal`).

### E. Season 4 Repairs (Beats 193–256: Sun Jan 20 – Fri Feb 1, 1697)
- **Epistemic Fog-of-War (`M2`):** Closed all 7 leaks: `B199` (Linnet's grandfather), `B200` (Greve trained under Halver), `B208–209` (grounded apprentice Perrin), `B212/214` (grounded Donal Reade & Toby Fennel), `B239` (Brigid spoiling unopened black-wax dispatch), `B252` (`twenty miles east`), and `B256` (hood thrown back revealing coat-shoulders stripped bare of braid + scene title).
- **Hydraulics, Statics & Dimensional Physics:**
  - `B216`, `B223`, `B227–232`: Coupled 14-in iron hook-wrench onto 6-ft folding brass draft-rod to bridge the 60-in vertical grout-slot; upgraded twin compound screw-jacks to **14 tons** (`2 × 7 tons > 12-ton hydrostatic load`); fixed plug-beam buoyancy direction (floating **up** into vertical balance-shaft); standardized culvert distance (`60 yd` west of Arch Three), plug-beam depth (`28 ft`, stopping *at* not *past* plug-beam in `B210`), and camp distance (`half a mile east`, `B209`).
  - `B229`, `B240`: Fixed coping height contradiction (`29'4"` sheeting over low central spillway notch) and inverted gauge reading (`21'2"` resting calm, nearly 9 ft below coping).
- **Historical Year Math, Anachronism, Counts & Clock Pacing:**
  - `B203`, `B206`, `B210`, `B248`: Fixed century subtraction blunders (`1604` = `93-year-old` not `190-year-old`; `1648` = `50-year-old` / `half a century` not `150-year-old`) and removed 1924 anachronism `"decibel"` (`B206` -> `"above a whisper"`).
  - `B196`, `B197`, `B199`, `B200–201`, `B204`, `B206`, `B214`, `B218`, `B228`, `B231`, `B239–240`, `B248–251`, `B256`: Harmonized Jan 14 dam seizure date (`8 days` on Jan 22, `10 days` on Jan 24, `since last Monday`), Saltmarsh Bar `8 days`, `27 hours` march (`Wed dawn -> Thu 10:00`), Halver `last Tuesday` & `6 days`, Loft `6 mornings ago`, `Nearly two hours till ten o'clock` (`B228`), `65 min` (`B231`), `11 days` to Feb 6 (`B239–240`), `48 days` since Dec 9 (`B248`), black-wax heralds (`B249/251`), and `17 days` to Feb 18 (`B256`).
  - `B222–225`, `B234–235`, `B245–246`: Eliminated frozen cliffhanger & toast timestamps (`17:30/32/36/38`, `23:36/38`, `12:40/12:50`).
  - `B193`, `B197`, `B201`, `B204/207/224`, `B210/229/231/233`, `B218`, `B227`, `B232–242`, `B236`, `B242`, `B246`: Fixed `40 + 20 = 60` navvies, `3` pile-drivers, Finn's `4`-man crew, `30` elders, `"25,000 of that 30,000 silver"`, `4 × 40-lb` powder kegs, `"Mistress Nessa"`, iron-ferruled cane, rigid hook-wrench, and limestone culvert / sandstone dam parapet consistency.

### F. Season 5 Repairs (Beats 257–320: Fri Feb 1 – Sun Feb 24, 1697)
- **Epistemic Leaks, Causality & Diving-Bell Physics:**
  - `B264`, `B297`: Removed Ysolde's premature knowledge of Siltgate's lost 1604 Triplicate (`B264`) and Brigid/Gretka's premature knowledge of Fenner's exact 50-shilling bribe (`B297`).
  - `B262`, `B274–277`: Fixed diving-bell reserve air-bladder via separate armored copper backup line, corrected 18-ft hydrostatic pressure physics (`18 psig -> 8 psig`), eliminated tap-code collision (`THREE rapid -> TWO steady "HOLDING!"` taps), and aligned `B275`/`B276` countdowns.
  - `B277–280`, `B284–285`: Fixed Venn's epaulette-stripping date (`5 -> 11 days` in `B277`, `"four days after"` Jan 27 in `B278`), `15-min -> 4-min` fuse (`B278`), `13 -> 12` years/winters since Nov 1684 (`B276–285`), `B280` `21:28:30Z` (`90 sec` to 9:30 PM blast), `48 hours -> 11 days` before Assize (`B284`), and `7 minutes ago -> 5 hours ago` (`B285`).
- **Calendar, Real-Time Pacing, Assize & Finale:**
  - `B259`, `B261–262`, `B270`, `B286–290`, `B294–296`, `B297–305`: Fixed `4 -> 3` border-realm wax seals beneath Crown matrix & `"nineteenth-decade" -> "post-1680"` (`B259`), `90-min` drydock refit (`09:30`, `B261–262`), `2h30` (`B270`), council warrants (`B286`), `24 crisp winter hours` & Dunne non-bilocation (`B287`), snap vote `Sunday Feb 10` (`B288`), `B290` dialogue order, `40-ton plates -> 65-ton engines` (`B294–295`), `2 -> 3 hours` (`B296`), `"quicklime" -> "lime-water"` (`B297–305`), and Seraiah's inverted reagent observation (`B301`).
  - `B306–310`: Tightened Assize crisis real-time timestamps (`13:47`, `13:48`, `13:52`), fixed 4:00 PM dusk countdown (`90 min` at 2:30 PM, `55 min` at 3:05 PM), and grounded Willem's damp green-oak sap-shaving (`B310`).
  - `B313–320`: Resolved Beat `313`'s triple blowout (Seraiah's Tuesday express skiff, Guild Council whispers eliminating Hendry bilocation, overnight Alderford mooring for Friday 10:30 AM, `Nearly eleven weeks`), fixed `1 -> 10` silver shillings (`B315`), `10 -> 11-week road` (`B318`), and Hailstone Spire northern-azimuth horizon optics (`B319–320`).

---

## 4. Six-Axis Gate-0 Final Verdict

| Gate-0 Axis | Verdict | Notes |
|---|---|---|
| **1. Epistemic Fog-of-War (M2)** | **PASS** | All `18+` M2 omniscience leaks, ungrounded names, and seed-bleeds across Seasons 1–5 closed cleanly. |
| **2. Timeline, 1696–1697 Calendar & Pacing** | **PASS** | Strict ISO monotonicity (`1696-12-09T06:50:00Z` -> `1697-02-24T18:15:00Z`), exact 1696–1697 weekdays (77 days / 11 weeks), `0` slugline mismatches, `1604`/`1648`/`1679` year math verified, all frozen-action timestamps tightened. |
| **3. Geography, Hydraulics, Physics & Custody** | **PASS** | River/mountain/estuary transit times, vessel drafts & channel depths, 18-ft diving-bell (`8 psig`) & 14-ton jack statics, 1604 oak-gall vs copperas test, headcounts (40 sailors, 60 navvies, 18 boiler-hands, 3 locomotives), and all prop chains 100% harmonized. |
| **4. Clean TV-14 / PG-13 Firewall & Canon** | **PASS** | Strict Clean TV-14 / PG-13 firewall (`0` explicit content, `0` gore, `0` minor sexualization, 100% named characters strictly `20+`); all injuries, deaths (Odrin Pemble), paroles, and cross-season arcs strictly honored. |
| **5. Tier-1 Programmatic Integrity** | **PASS** | `hard_issues=0`, `warnings=0`, `word_count` strictly within `[303, 545]` (avg `438.2`), `0` 12-gram breakdowns, `0` ghost triggers, `active_trigs=[]`, `FULL_SCREENPLAY.fountain` (`140,239` visible words) & `benchmark_qa.jsonl` (`679` items) 100% synced. |
| **6. Zero-Tolerance Hygiene & Leakage** | **PASS** | `extended_leakage_scan=0`, `em_dashes=0`, `en_dashes=0`, `PERMA=0`, `markdown=0`, `dup_speakers=0`, `trailing_comma_dlg=0`. |
