# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `30_ashen_covenant`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `30_ashen_covenant` (*The Ashen Covenant: The Lead Assay*, 18+ Adult HBO Prestige Dark Fantasy / Political Occult Drama, 5-Season 320-Beat Companion RPG Rollout, Male PC `MATTHIAS`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic scan + 100% verbatim 5-season semantic, epistemic, physical, geographic, and continuity audit across all **320 beats** (`beats.jsonl` — inspecting BOTH `player_input` AND `clean_script` / `screenplay_beat.script` — `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/30_ashen_covenant.json`), covering Seasons 1–5 (`Beats 1–64`, `65–128`, `129–192`, `193–256`, `257–320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `329a859abc4b7e3f315efd29608cf21f99210f5d96726d96c1f447d1ce8e6726`
- **Clean-Gold Bundle Size (`clean_gold_story.txt`):** `320` units | **`211,132` total words** | **`~280,806` estimated tokens**
- **Visible Screenplay Size (`FULL_SCREENPLAY.fountain`):** **`147,145` visible words** (avg `459.8`, min `311`, max `762`) | **`~195,702` approx visible tokens** | `benchmark_qa.jsonl`: **`477` QA items**
- **Total Repairs Applied:** **`290` atomic surgical patches** across **`155` unique beats** (`beats.jsonl` and `world_state.json` repaired in-place + `FULL_SCREENPLAY.fountain` and `benchmark_qa.jsonl` regenerated cleanly via `RPGStateEngine.load_checkpoint` -> `export_human_screenplay` / `export_benchmark_qa`)
- **Final Tier-1 Deterministic Audit (`forensic_audit.py`):**
  - **Hard Issues:** **`0`** (down from `1`: Beat 239 `INTRA_BEAT_REPETITION`)
  - **Warnings:** **`0`**
  - **Em-dashes (`—`) / En-dashes (`–`):** **`0`** / **`0`**
  - **`\bPERMA\b` Leaks:** **`0`**
  - **Active Triggers:** **`[]`** (`12` expired triggers)
  - **Strict ISO Clock Monotonicity (`1142-10-22T17:14:00Z` -> `1143-03-20T17:10:00Z`):** **`320 / 320` strictly monotonic (`0` backward or duplicate timestamps)**
  - **Scene Header `HH:MM` vs ISO Clock Sync:** **`0` mismatches** (down from `1`: Beat 290 `5:28 PM` vs `EXACT 5:30 PM`)
  - **Oct 22, 1142 – Mar 20, 1143 Calendar Weekday Verification:** **`0` mismatches** (exact 5-month full circle; non-leap Feb 1143 = 28 days verified)
  - **Adult 22+ / Zero Minor Sexualization Firewall:** **`100%` verified spotless** (all on-screen characters are strictly consenting adults aged 22–62; Bramwell's young apprentice Pip stays sheltered safely off-screen in Brother Anselm's upper hospice sanctuary; Apprentice Wharf-Assayer Tobin in B319 is explicitly 23; King Edric IV is consistently 22 across all 11 references; all backstory age references such as Yvaine at 14 in Year 1120 and Veyra at 15 twelve winters ago are strictly non-sexual historical arithmetic)

---

## 2. Deterministic & Tier-1 Mechanical Audit Summary

| Check | Pre-Repair | Post-Repair | Status |
| :--- | :---: | :---: | :---: |
| Beat count (`beats.jsonl` & `FULL_SCREENPLAY.fountain`) | `320` | `320` | PASS |
| Tier-1 Hard Mechanical Issues (`forensic_audit.py`) | `1` (`B239`) | `0` | **PASS** |
| Tier-1 Warnings (`forensic_audit.py`) | `0` | `0` | PASS |
| Strict ISO clock monotonicity (`Oct 22, 1142 -> Mar 20, 1143`) | `320/320` | `320/320` | PASS |
| Scene Header `HH:MM` vs ISO timestamp sync | `1` mismatch (`B290`) | `0` | **PASS** |
| Calendar weekday/date mismatches (1142–1143 proleptic Gregorian) | `0` | `0` | PASS |
| Em-dashes (`—`) / En-dashes (`–`) in `beats.jsonl` & Fountain | `0` / `0` | `0` / `0` | PASS |
| `\bPERMA\b` / meta-leakage in `player_input` & Fountain | `0` | `0` | PASS |
| Brace-aware `clean_script` vs stripped `screenplay_beat.script` sync | `320/320` | `320/320` | PASS |
| Active triggers in `world_state.json` | `[]` (`12` expired) | `[]` (`12` expired) | PASS |
| Adult 22+ / Zero minor sexualization firewall | `0` violations | `0` violations | PASS |

---

## 3. Summary of Surgical Repairs Across All Five Seasons

### A. Cross-Season Global Entity, Geography & Prop Canon Repairs
1. **Standardized Lady Yvaine's Eye Color (`grey` -> `emerald`):** Reconciled the 5 scattered `grey` / `slate-grey` eye mentions (`B13`, `B14`, `B22` x2, `B316`) with the 19 canonical `emerald` eye/gaze mentions across Seasons 2–3 (`B95–B192`), preserving `slate-grey wool` exclusively for her clothing and keeping Hargrave's `steel-grey` vs. Yvaine's `emerald` contrast intact in `B130`.
2. **Standardized Varnhold–Cragmoor Geographic Scale (`300 miles` -> `140 miles`):** Replaced all 7 `three hundred miles` references (`B40`, `B49`, `B63`, `B65`, `B83`, `B89`, `B106`) with `a hundred and forty miles` and adjusted High Blackbriar Ridge-to-Cragmoor (`B32`) from `Thirty miles` to `Fifty miles`, reconciling the ~134-mile summed Season 2 road segments, the 3-day winter mountain horse-ride rule, and the 46.5-hour forced relay sprint south.
3. **Standardized Matthias's Varnhold Wharf-Assayer Tenure (`nine winters` -> `six winters`):** Aligned `B1` (`player_input`, `MATTHIAS`, `CASS`), `B88`, and `B215` with Matthias's canonical Iron Spire buyout **six winters ago (1136)** (`B5`, `B8`).
4. **Bridged Matthias's Lead Assay Chest Across the S2->S3 Seam (`B126`):** Because Matthias's original 20-lb lead assay box melted capping Seal Three at Cragmoor (`B57`, reaffirmed `B106`), added Guildhall issuance of a fresh replacement lead-lined assay chest alongside his restored Chief Assayer badge in `B126`, seamlessly anchoring `B129–B320`.

### B. Season 1 Repairs (Beats 1–64)
- **Epistemic Fog-of-War & Canon Factual Fixes:**
  - **B1, B8, B14:** Fixed Culmineo's exam phrasing (`six winters ago, before I even sat my third examination`, `B1`); fixed Veyra's `"on his own porch"` -> `"on Anselm's porch"` and changed Matthias's spare pine splinter from `"one single"` to `"two"` so the second splinter tested in `B42` exists (`B8`); fixed `"wearing your private brass token"` -> `"hunting your private brass token"` (`B14`).
  - **B26, B54, B58:** Removed Matthias's premature knowledge that Bramwell's unopened Route-Journal maps a `"mountain conduit"` (`B26`); removed Malvorn's impossible knowledge of Bramwell's private `"eighty-eight crowns"` gap inside the intercepted ledger -> `"four hundred silver crowns"` (`B54`); removed Matthias's premature knowledge of `"Two of Malvorn's outer pickets"` and fixed the Tunnel Four spatial/dialogue inversion (`B58`).
- **Timeline, Calendar & Travel Physics:**
  - **B13, B23, B32, B37, B44:** Fixed `"after midnight"` -> `"past eleven"` at `23:15` (`B13`); `"sixth bell"` -> `"seventh bell"` at `06:34 AM` (`B23`); attributed the First Seal rupture to `"Malvorn's first two crates"` rather than Kedric's physically impossible 49-hour crossing (`B32`); fixed `05:30 -> 13:15` travel elapsed time `"four hard hours"` -> `"nearly eight hard hours"` (`B37`); fixed Blackbriar wain raid `"Two days ago"` -> `"Four nights ago"` on Monday Oct 26 (`B44`).
  - **B46–B49:** Tightened the 3h55m continuous-chase ISO timestamp inflation (`20:20 -> 00:15`) to `23:35 -> 23:42 -> 23:50 -> 00:05`, making Ulric's `"an hour ago"` at `00:44` (`B51`) exact; removed B49's duplicate `"twenty minutes ago"` 6-acolyte march; restored `MATTHIAS`'s omitted spoken dialogue block in `B46`.
  - **B61–B64:** Resolved the Friday-to-Saturday vault-robbery/quorum collapse and `86h` vs. `"Exact seventy-two hours"` math (anchoring High-Tower legates' dispatch to **Saturday evening** -> Tuesday evening = exact `72 hours`, keeping Yvaine's Saturday morning arrest after Friday's quorum); aligned Malvorn's Tuesday departure (`Past second morning bell` -> exact 12-hour head-start at 8:40 PM); formatted Veyra's inline speech in `B64` as a proper `VEYRA` dialogue block.
- **Object Custody, Headcounts & Intra-Beat Blocking:**
  - **B27:** Moved the hearth-salt application chronologically *after* Matthias's speech right before the captive convulses.
  - **B29, B30, B34, B37, B52–B54:** Fixed outlaw/party counts (`five` -> `six` outlaws, `nine` -> `ten` total in `B29/30/37`); twins' estrangement (`nine` -> `thirteen years` in `B34`); accounted for Serina's four hill-scouts on the upper hoist-steps (`B52`); aligned balcony acolyte count (`4 -> 2` dropped by Serina in `B53`, leaving `2` in `B54` matching `B56`'s `"last two"`).
  - **B38, B39, B51, B60:** Added Serina tossing Garren Breck's brass Vulkar mine-tag to Matthias (`B38`) and removed `B60`'s duplicate custody (`pinned to Ulric's chest`); had Ulric tell Matthias to keep his heavy Guild lead scale-box with him at Cragmoor gate (`B39`); fixed `B51`'s `"open lead box"` -> `"closed lead box"`.

### C. Season 2 Repairs (Beats 65–128)
- **Epistemic Fog-of-War & Intra-Beat Structural Fixes:**
  - **B81–B82:** Fixed both intra-beat spatial/chronological inversions (opened `B81` in Orenth's back alley before cutting to Canal Street rooftop; moved `B82` rooftop commands ahead of `CRACK-WHOOSH!` cellar smash and tightened `B82`'s ISO clock from `22:48` to `22:14` matching the 3-second wait).
  - **B93–B94:** Removed Lady Yvaine's M2 omniscience leak about Rafe Dunstan's private bilge confession while locked in irons; moved Master-Sapper Orlin's wedge-snap chronologically *above* Matthias's speech and replaced premature `"Orlin"` naming with `"the head sapper"` / `"those sappers"` across `B93–B94`.
  - **B113 & B128:** Anchored Stoll's knowledge of Year 1120 (`Captain Dren told me`, `B113`) and Matthias's knowledge of Culmineo's noon Breakwater dive (`Bramwell told me`, `B128`).
- **Physical, Custody, Transit & Troop-Count Fixes:**
  - **B66–B68, B78, B88:** Fixed Holdt's impossible Malvorn-at-Red-Alder-before-dusk line (`B66`); had Matthias hand Baron Haldrick's iron-ram letter to Old Bramwell for South Gate delivery, had Holdt note Sergeant Borin Stoll rode the eastern ridge courier track at Tuesday noon to rally Varnhold's Iron Spire gatehouse wardens (eliminating `B97`'s Stoll teleportation), and had Bramwell plan a Nereth salt-lighter river transfer below Miller's Ford (`B67`, reflected in `B88`); fixed Corporal Tove's 31-hour dying paradox (`Before dawn... Tuesday` -> `Tuesday dusk`, `B68`); explained Captain Serina's Varnhold arrival via fast overnight Nereth river-skiffs (`B78`).
  - **B72–B77, B89, B96, B100, B108–B110, B115, B119, B121, B124, B127:** Tightened `B72–B73` (`20:25`, `20:38`) after `B71`'s `"Three minutes later"`; fixed horse count (`five bays` -> `four stolen bays and Holdt's grey` / `five mounts`, `B73–B77`); fixed `B89` `four -> three hours`, `B96` `Tuesday night -> before dawn Tuesday`, `B100` `nine -> eight nights`, `B108` `two -> seven hours ago`, `B108–B110` eighth-bell low-tide countdowns, `B109` High Inquisitor arithmetic (`18 - 5 = 13` surviving, not `20`), `B115` dropped impossible `six-hundred-pound` hand-carried shroud label, `B119` `second -> spare` flash-salt flask, **`B121` fixed one-armed Holdt physics** (`Driving his braced left shoulder hard into Malvorn's chest` while driving his 6-ft ashwood ward-staff one-handed), `B124` gulls (`three days -> since Friday`), and `B127` elapsed days (`Eleven -> Ten days`).

### D. Season 3 Repairs (Beats 129–192)
- **Seam, Spatial, Epistemic & Mechanical Fixes:**
  - **B129–B131:** Fixed Veyra's 4-ship phrasing (`Both troop galleys... while that third hull`, `B129`); corrected Pier Three (Captain Dren + escorts) vs. Warehouse Four (16 sworn wardens) witness accounts and rescue-boat body recovery (`B129–B130`); fixed Captain Tamsin Rook calling Captain Joryn's *Crimson Lion* `"my ship"` and 6 × 400-lb crates `"Four hundredweight"` -> `"Over a ton... behind Captain Joryn's biscuit-wall... a ship in my squadron"` (`B131`).
  - **B134, B138, B146, B150, B153:** Fixed impossible 6m 57s interval inside a 30-second window (clocking two consecutive pulses, `B134`); fixed 60-lb salt-cask volume (`forty gallons -> six gallons`, `B138`, `B146`); fixed Yvaine's `"Ten days ago"` -> `"Nearly three weeks ago"` and `"blind"` -> `"one-eyed"` Gideon Pym (`B150`); fixed Belden's Regency duration (`sixteen -> twenty-two winters`, `B153`).
  - **B157, B159, B162–B163, B174–B175:** Tightened continuous-action ISO/slugline timestamps to honor explicit in-dialogue deadlines (`B157` `14:35` within 25-min Mint stall; `B159` `18:54` continuous combat; `B162–163` `21:14/21:22` within 25-min tide window; `B174–175` `23:25/23:33` aligned with Stoll's 10-min drawbridge sprint to `23:45`).
  - **B158, B161, B163–B164, B166–B167, B170–B183, B187, B192:** Removed Kestrel's `"since Varnhold's dock"` (`B158`); aligned `B161` single customs-barge; standardized Stoll's `"spare iron-shod ashwood stave"` (`B163`); fixed impossible 800-mile round-trip sloop math (`reached Varnhold by the fifteenth`, `B164`); fixed northern contingent (`80 -> 42`, `B166`), strike team (`8 -> 7 plus two oarsmen`, `B170–171`), and combined force (`Crown Marines -> Crown blades`, `B176`); fixed `"last Wednesday"` -> `"two Wednesdays ago"` and speaker typo `BEL-LIEUTENANT` -> `WATCH LIEUTENANT` (`B167`); reconciled Veyra's flash-salt flask count (`4` total: 1st `B173`, 2nd `B177`, 3rd `B180`, 4th `B182`) and fixed `"CONSECUTIVE"` -> `"CONSECRATED"` (`B180`, `B182`); removed Belden's 52-hour/M2 pistol error (`B174`), Cass's verbatim `B176` echo (`B177`), brine-keg custody (`B178`), Old Bramwell's rim teleportation (`B183`), added salvage clause for Veyra's mother's brass assay-weights + `rib-bandaged` sync (`B187`), and fixed `stark stark white` typo (`B192`).

### E. Season 4 Repairs (Beats 193–256)
- **Tier-1 Hard Issue & Structural Polish:**
  - **B239 (Tier-1 Hard Issue Resolved):** Rewrote the action-line duplicate 12-gram (`All six of Grand Vizier Qasim's unmanned frost-hulks plow bow-first straight into the brine-drenched barrier mid-channel`), dropping Tier-1 `INTRA_BEAT_REPETITION` to **`0`**.
  - **B199, B200, B203, B208, B229, B232:** Repaired all 6 stripped-dash punctuation breaks using clean ellipses (`...`) or periods (maintaining **`0`** em-dashes and **`0`** en-dashes).
  - **B234, B247, B252:** Fixed Jan 11 -> Feb 2 refit count (`21 -> 22 days`), varied the verbatim 8-word credit-draft echo, and removed premature `"Grand Admiral"` before Tariq pins Zayd's star (`B234`); fixed Culmineo's `Sledge Two -> Sledge Three` swap and eliminated Najma/Veyra's near-verbatim lens boast and Sledge Three/Four clash (`B247`); fixed `"twin copper Counter-Ledger"` -> `"copper Counter-Ledger"` (`B252`).
- **M2 Omniscience, Sailing Speeds, Distances & Calendar Arithmetic:**
  - **B194, B202, B214, B217, B224:** Removed Matthias's premature naming of `*Night-Heron*` (`B194`), sight-identification of Qasim al-Marwan & Samira al-Zahir on arrival (`B202`), specific unseen kiln-shelf/lava-tube details (`B217`), and knowledge that Samira `"dredged a Fourth Pre-Shattering Key twelve winters ago"` (`B224`); fixed Najma claiming she `"sent Farid across three hundred leagues"` -> `"had Farid slip my cylinder aboard Zayd's dhow"` (`B214`).
  - **B228, B233, B235, B237–B238, B240, B243–B244, B249, B254–B256:** Fixed northern dispatch skiff transit (`20 -> 16 days flat`, Dec 22 `past tenth bell`, noting Pym's casting initiative, `B228`); reconciled Black Fleet `12 -> 10` hulls (`The Eclipse` leading 12 in `B233`, 2 detached patrolling outer approaches in `B240`); standardized Port Qadira -> Abyssal Trench distance (`30 -> 40 leagues`, `B235`) and Aureon -> Qadira anchor (`Aureon's sea-wall`, `B254`); fixed Oct 22 elapsed days (`94 -> 103` on Feb 2 `B237`, `94 -> 104` on Feb 3 `B238`); fixed Tariq's Reinforcement Squadron departure (`clear Port Qadira's straits on February twelfth` reaching Feb 14, `B240`, `B243`); replaced Najma's impossible `"drowned astrolabe shelf"` at Terrace One with `"that submerged eastern basalt shelf"` and fixed Culmineo's 15-min slip (`B244`); clarified the leading noon bore-wave arriving ahead of 12:00 PM crest (`B249`); reconciled `"Thursday's eleventh bell"` / `48 hours` and `B256` slugline `BLAZING LATE MORNING` at `11:00 AM` (`B255–B256`).

### F. Season 5 Repairs (Beats 257–320)
- **M2 Omniscience, Compass Direction & Object Custody:**
  - **B269, B275, B276:** Removed premature `"copper fraud"` / `"copper core"` before the counterweight is cracked open in `B280` -> `"bullion fraud"` / `"hollow core"`.
  - **B315:** Removed Brother Anselm's psychic prediction of `"at least three pennies onto Page Forty-Two"` -> `"a few cheeky tariff-pennies into the back margins"`.
  - **B309–B310:** Fixed Preceptor Holdt's brass sighting-compass custody (Matthias lifts the now-demagnetized compass off the permanently sealed Standard and stows it inside his battered Varnhold lead chest before racing down the East Water-Lock Chute, bridging seamlessly into Borin Stoll holding it in `B311` and Varnhold mounting in `B314–B315`).
  - **B313:** Fixed King Edric's homeward compass heading from Mid-Channel to Aureon (`southeast` -> **`northeast`**).
- **Ash-Bell Schedule, Clocks, Leap-Year Math, Fleet & Climber Headcounts:**
  - **B257, B259–B312, B262, B268, B271:** Eliminated the `B256 -> B257` double-latching seam action; reconciled the combined fleet count from `41` to **`42`** (`28` Qadira + `12` Khorven + *The Grey Mule* + *The Grey Tern*, updating `B259` to `twenty-five clean Qadira dhows`); fixed Mid-Channel distance (`300 -> 150 leagues`, `B262`) and included *Salt-Kite* among the 5 lead-shod hulls (`B262`); fixed *Salt-Kite* lead weight (`Four tons -> Four hundred pounds`, `B268`); fixed `Salt-Kite steaming -> surging` (`B271`).
  - **B275–B277:** Removed the phantom Saturday `11:30 PM` Ash-Bell toll so the 12-hour Ash-Bell schedule stays cleanly locked (`Sat 5:30 PM B272 -> Sun 5:30 AM B282 -> Sun 5:30 PM B290`).
  - **B283, B286–B287, B289–B290, B295, B301, B303, B305, B307–B308, B319:** Removed `B283`'s pre-climb sentences after the climb already finished; fixed Najma's `"six days later"` -> `"ten days later"` (`B286`); fixed `B287` countdown (`65 -> 105 minutes`); fixed gargoyle kill count (`3 -> 2` remaining, `B289–B290`) and advanced `B290` ISO/slugline to exact `17:30:00Z / 5:30 PM`; fixed `B295` `"five -> twenty minutes ago"`; fixed `B301` non-leap-year calendar (`Four months and nine -> eight days`) and climber headcount (`21` royal guards + `14` named climbers = `35` climbers while Captain Farid returns to hold *The Salt-Kite* below, synced in `B305`); fixed `B303` countdown (`85 -> 80 minutes`); aligned `B307` (`23:58:00Z`, `Two exact minutes to Midnight!`) and `B308` (`1143-03-03T00:00:00Z`, `12:00 AM` exact Midnight); inserted a brief action beat separating consecutive `APPRENTICE WHARF-ASSAYER TOBIN (CONT'D)` blocks (`B319`).

---

## 4. Clean-Gold Bundle Artifacts

All immutable Clean-Gold artifacts are sealed under `/mnt/nvme/emobench/humaneness-long/longform-storytree/benchmarks/30_ashen_covenant/clean_gold/`:
- `clean_gold_story.txt` (`211,132` words | `~280,806` estimated tokens | SHA-256 `329a859abc4b7e3f315efd29608cf21f99210f5d96726d96c1f447d1ce8e6726`)
- `clean_gold_units.json` (`320` indexed beat units)
- `clean_gold_meta.json` (`audit_status: "CLEAN_GOLD_VERIFIED"`)
- `clean_gold_audit_report.md` (this report)
