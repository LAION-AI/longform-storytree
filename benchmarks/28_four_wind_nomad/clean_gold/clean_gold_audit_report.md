# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `28_four_wind_nomad`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `28_four_wind_nomad` (*The Four-Wind Nomad: The Salt-Spar Passage*, Clean TV-14 / PG-13 Overland & Maritime Four-Wind Adventure Drama, 5-Season 320-Beat Companion RPG Rollout, Male PC `OREN`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic scan + full-verbatim 5-season semantic, epistemic, physical, geographic, calendar, prop-custody, and dialogue-chronology audit across all **320 beats** (`beats.jsonl` -- inspecting BOTH `player_input` AND `clean_script` / `screenplay_beat.script` -- `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/28_four_wind_nomad.json`), covering Seasons 1-5 (`Beats 1-64`, `65-128`, `129-192`, `193-256`, `257-320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `b4e9092b6d5b99d847d8756dbc47e0550e07a6b02468050d113faf12d3e4aafe`
- **Clean-Gold Bundle Size (`clean_gold_story.txt`):** `320` units | **`195,645` total words** | **`~260,208` estimated tokens**
- **Visible Screenplay Size (`FULL_SCREENPLAY.fountain`):** **`149,670` visible words** (avg `467.7`, min `328`, max `573`) | **`~199,061` approx visible tokens** | `benchmark_qa.jsonl`: **`743` QA items**
- **Total Repairs Applied:** **`486` atomic surgical patches** across **`237` unique beats** (`beats.jsonl` and `world_state.json` repaired in-place + `FULL_SCREENPLAY.fountain` and `benchmark_qa.jsonl` regenerated cleanly via `RPGStateEngine.load_checkpoint` -> `export_human_screenplay` / `export_benchmark_qa`)
- **Final Tier-1 Deterministic Audit (`forensic_audit.py`):**
  - **Hard Issues:** **`0`**
  - **Warnings:** **`0`**
  - **Em-dashes (`—`) / En-dashes (`–`):** **`0`** / **`0`**
  - **`\bPERMA\b` Leaks:** **`0`**
  - **Active Triggers:** **`[]`** (`14` expired triggers)
  - **Strict ISO Clock Monotonicity (`1742-11-08T14:24:00Z` -> `1743-11-08T17:15:00Z`):** **`320 / 320` strictly monotonic (`0` backward or duplicate timestamps)**
  - **Exact 1-Year Calendar Circle (`Thu Nov 8, 1742` -> `Fri Nov 8, 1743`, non-leap 1743):** **`0` weekday or date mismatches**
  - **Clean TV-14 / PG-13 Content Firewall:** **`100%` verified spotless** (zero explicit content, zero graphic gore, zero minor sexualization; all 7 benign boiler-valve lexical hits such as `top cock`, `high-pressure cock`, `relief-cock`, `bleed-cock`, and `climax of Princess Ista's Throne Hall coup` manually reviewed and cleared)

---

## 2. Deterministic & Tier-1 Mechanical Audit Summary

| Check | Pre-Repair | Post-Repair | Status |
| :--- | :---: | :---: | :---: |
| Beat count (`beats.jsonl` & `FULL_SCREENPLAY.fountain`) | `320` | `320` | PASS |
| Tier-1 Hard Mechanical Issues (`forensic_audit.py`) | `0` | `0` | PASS |
| Tier-1 Warnings (`forensic_audit.py`) | `0` | `0` | PASS |
| ISO timestamp monotonicity (`Nov 8, 1742` -> `Nov 8, 1743`) | `320/320` | `320/320` | PASS |
| Gregorian 1742-1743 calendar weekday & header daypart sync | `3` daypart slips (`B88`, `B246`, `B272`) | `0` | **PASS** |
| Em-dashes (`—`) / En-dashes (`–`) in `beats.jsonl` & Fountain | `0` / `0` | `0` / `0` | PASS |
| `\bPERMA\b` leaks & `player_input` meta-leakage | `0` | `0` | PASS |
| Clipped/truncated parentheticals (`B296-B320`) | `67` | `0` | **PASS** |
| Consecutive identical speaker blocks (`B317 BANDO`) | `1` | `0` | **PASS** |
| Cross-season name collision (`Captain Varo` S3 vs `Lt. Varo` S4) | `1` | `0` | **PASS** |
| Active triggers in `world_state.json` | `[]` (`14` expired) | `[]` (`14` expired) | PASS |
| Clean TV-14 / PG-13 content firewall | `0` violations | `0` violations | PASS |

---

## 3. Summary of Surgical Repairs Across All Five Seasons

### A. Cross-Season Global Canon, Custody & Naming Repairs
1. **Eliminated Cross-Season Name Collision (`Captain Varo` -> `Captain Daro`)**: Renamed Princess Ista's Season 3 Vesper-Cay steam-cutter commander (`B141-B144` and `world_state.json`) to **`Captain Daro`**, keeping **`Lieutenant Varo`** exclusively for Factor-Captain Radek's Season 4 Bell-Reach subordinate (`B205-B248`).
2. **Seeded Oska's Rime-Crown Tidal Well Vial (`B59`)**: Added Grand-Weaver Oska tucking the wax-sealed glass vial of living Tidal Well water into Noora's belt-pouch during her Journeyman Tide-Shaper investiture in `B59`, fully earning its lifesaving use on lightning-struck Toma in Season 2 (`B117`, `B120`, `B121`).
3. **Removed 1743 Anachronisms & Physics Slips**: Replaced all `ozone` barometer readings (`B74`, `B96` -- ozone wasn't named until 1839 and barometers measure pressure, not gas) with pressure drops plus hot metallic static tang; replaced `zipped` / `zip-line` (`B97`, `B99`, `B129`) with `drop-line` / `tucked`; fixed all 3 `grining` typos (`B301`, `B305`, `B313`).
4. **Aligned Exact 1-Year Circle Elapsed-Winter Math (`B314`, `B317`)**: Updated Nov 8, 1743 Skarl-Bay callbacks from `seven winters` / `Four winters` (valid on Nov 8, 1742) to **`eight winters`** (since the 1735 raid) and **`Five winters`** (since the Nov 1738 loss of Oren's older brother's merchant ketch).

### B. Season 1 Repairs (Beats 1-64, 55 Atomic Patches across 38 Beats)
- **Epistemic Fog-of-War (`B1`, `B2`, `B11`, `B14`)**:
  - **`B1`**: Inserted Oren's missing west sea-cave offer in `clean_script` so Toma's immediate reference to `Salt-Spar` in the west sea-cave is earned.
  - **`B2`**: Removed Oren calling Toma's glider `"century-old"` straight to Toma's face (`"an outlawed Gale-Walker brass glider"`) preserving `npc_toma.must_not_know` until `B6`; updated stale `"four leagues south"` -> `"closing from the south"`.
  - **`B11` & `B14`**: Removed premature naming of `"Prince Jeno"` and `"Master Bando"` in `B11 player_input` prior to Inspector Venn's reveal, and `"Admiral Haldor's tax-officers"` in `B14` prior to Auntie Mela's `B16` reveal.
- **Calendar, Clock & Transit Physics (`B4`, `B8`, `B12-13`, `B19-20`, `B23`, `B25`, `B28`, `B30`, `B35-36`, `B39-40`, `B45`, `B47`, `B51-58`, `B61`, `B63-64`)**:
  - **Season 1->2 Seam (`B61`, `B63`, `B64`)**: Resolved the impossible 171-mph Rime-Crown->Chalk-Pass crane-stag jump by setting liftoff for Wednesday sunrise (`Nov 21`, `B61`), framing `B63` (`Nov 22 08:30Z`) after a full day and overnight ridge-camp south, fixing `B64`'s `CONTINUOUS` Cinder-Spire cutaway paradox to **`TWO NIGHTS EARLIER (TUESDAY NIGHT)`**, and replacing `"before the next autumn frost"` with `"before deep winter frost"`.
  - **Calendar Arithmetic**: Fixed `B13` `"two days on these peaks"` -> `"a full day detouring"`, `B25` `"Two nights ago in Skarl-Bay"` -> `"Three nights ago"`, `B28` Silt-Cross `"yesterday"` -> `"three days ago"` (dropping `"forty miles"`), and `B45` `"two days"` at Ochre-Step -> `"an afternoon"`.
  - **Clock Tightening**: Aligned `B4` (`16:02Z`), `B8` (`06:42Z`), `B12` (`11:55Z` ahead of noon bell), `B19` (`14:00Z` on two-o'clock bell) + `B20` alley evasion bridge, `B23` (`13:30Z` matching 15-min mud-dam deadline to `B24 13:45Z`), `B30` (`13:25Z`), `B35-36` (`21:12Z`/`21:25Z` for 3-min boiler emergency + south-bank fog hold), `B45` three-way clock collision (`"right after midday meal"`), `B47` (`21:30Z` matching `B48` `"twenty minutes ago"`), and Rime-Crown climax real-time pacing (`B51-B58` `06:46Z -> 09:10Z`).
  - **Glass-Salt Flats & Fleet/Weight Physics**: Scaled Glass-Salt Flats from `3 mi / 1 mi` at `20 knots` to **`15 mi / 6 mi`** at **`10 knots`** (`B39-40`); kept strict 13-hull armada count (`picket launches` in `B38/44/45`); aligned 6 wind-kites at `"half a ton"` each (`B49`, matching `B56`'s `3 tons`).
- **Dialogue Chronology, Relationships & Headcounts (`B15`, `B32`, `B35`, `B50-51`, `B55`, `B58`)**: Fixed `B15` Oren-to-Pipa murmur ordering before Lead Inspector's question; `B32/51` `"dove over a five-hundred-foot gorge"`; `B35` `"sitting"` vs `"asleep"`; `B50` `"carpenter's brother"` -> `"your brother the carpenter"`; `B55` `"Two hundred families"`; `B58` `"four young travelers"`.

### C. Season 2 Repairs (Beats 65-128, 87 Atomic Patches across 48 Beats)
- **Major Causal Paradoxes, Geography & Seam Fixes (`B65-66`, `B69`, `B94`, `B123-125`, `B128`)**:
  - **`B123-125` Bando Prisoner-Barge Paradox**: Changed `B123`'s Quarry-Ring cutaway from `CONTINUOUS` to **`EARLIER (DECEMBER 23)`**, updated `B124` `"Two nights ago"` -> `"Last night"`, and changed `B125` Halverson's dispatch from past-tense Cinder-Spire arrival to intercepted river-lock orders confirming Bando's barge is heading south (aligning with `B128`'s Jan 3 arrival!).
  - **`B65-66`, `B69`, `B94`, `B128`**: Replaced invented `"northern Guild banner"` with `"pale blue Journeyman sash"` and fixed `"Twelve-inch"` -> `"Twelve-foot"` track gauge (`B65`); fixed `"north of the salt-flats"` -> `"southern volcanic ash-flats"`, `"ten minutes ago"` -> `"an hour ago"`, and added Kest's opening bark (`B66`); anchored `B69` courier-carriage to `"southern Furnace railhead"` and Ban/Jor's river-barge passage south; clarified Iron Spine's eastern gorge bypass hitting Quarry-Ring's South Aqueduct (`B94`); fixed `B128`'s double sunrise (`GOLDEN DAWN` at `08:45Z` -> `GOLDEN MORNING`), duplicate bronze seal (`captured bronze Throne-Hall Charter Seal`), and premature `"Volcanic outer skerries"` -> `"Open southern sea-lanes"`.
- **Epistemic Fog-of-War & Memory (`B76-78`, `B80`, `B89`, `B101`, `B103`, `B105`, `B107`, `B109`, `B126`)**: Removed premature `Sera`/`Mina` names (`B76-77`, `B101`); fixed `B78` feather-molt memory & `B80` `"winter seepage"` North Gate recall; seeded how Jeno tracked Veld's net-wagon to Milo's barn (`B89`); fixed `B103` `"what you overheard"`; removed premature `"Crystal Vault"` (`B105`); seeded high mist-valves (`B107`) and two-tap pantry-chute signal (`B109`); changed unconscious Toma's visual memory (`B126`) to sensory heat/wind impressions.
- **Calendar, Clock, Headcounts & Custody (`B70-72`, `B74-78`, `B83`, `B85`, `B87-89`, `B93`, `B96`, `B103-109`, `B111-123`, `B127`)**:
  - Fixed `B83/85` `Four -> Five days ago`, `B93` `three -> eight nights ago` & `Twelve -> Seventeen days ago`, `B106` `five -> ten days ago`.
  - Tightened `B70-71`, `B74-77`, `B103-104`, `B111` (`19:45Z -> 23:35Z` eliminating 3h55m freeze), and `B113-121` (`00:05Z -> 01:00Z`) while updating `B72`, `B78`, `B122` fast-forward hour counts to stay exact to the minute; fixed `B88/121` `PRE-DAWN -> NIGHT` and bridged `B88->89` street-sweep wait.
  - Standardized Ochre-Step scrolls to `four` (`B87`, `B93`), `forty elite Palace Slate-Clerks` (`B112`, `B123`), `Foundry Captain's ten loyal masons` (`B105`), population counts (`B107-108`), `six pairs of boots` (`B105`, `B109`), `three young friends` (`B117`), `ten thousand feet` (`B121`), `rising updraft` (`B88`), Bram's bone hook-blade recovery (`B77`), `B96` orphan dialogue attribution (`OREN`), and `B127` red cloak over saffron.

### D. Season 3 Repairs (Beats 129-192, 112 Atomic Patches across 54 Beats)
- **Seam & Voyage Physics (`B129-131`, `B144`, `B148`, `B150`, `B152`, `B174-177`, `B187`, `B191-192`)**:
  - **`B129-131` Skarl-Bay -> Furnace Sea**: Inserted a 6-day fast-forward (`Jan 3 -> Jan 9 Wed`) matching `"six days out"`, adjusted `B130-131` to `"two brisk days"` down to Ashen-Cove on `Jan 11`, and fixed `B142` `"ten days"` -> `"twelve days back"`.
  - **`B174-177` Bow-Ram & Wind-Arch Cay Optics**: Shifted `B174` 10 days forward to **`Fri Mar 15, 1743`** so Bram's 10-day volcanic-iron bow-ram fabrication actually takes 10 days; updated `B174` Bando (`Seven weeks back`) & Kest (`Two weeks left`) and `B175` (`Eight days later`); anchored Wind-Arch Cay 14 leagues west of Cinder-Spire (within high-summit optical horizon!), tightened `B176` to `Sat Mar 23 08:15Z`, framed `B177` as 13 days of careful outer-shallows staging for Sera's April 5 slack-tide window, and put `Salt-Spar` a quarter-mile off the sea-gate.
  - **`B187` Skarl-Bay Transit**: Placed Halverson's supply coaster with Elder Kova, Tark, Garo, and Tessa trailing the allied fleet out of Wind-Arch Cay so arriving by April 15 is physically seamless.
- **Epistemic Fog-of-War & Cutaway Leaks (`B138`, `B141`, `B144`, `B146`, `B149-151`, `B153`, `B160`, `B164-165`, `B167`, `B169`, `B171`, `B173`)**:
  - Removed Oren pre-knowing `"Boiling-Crag"` and `"Old-Hearth Keepers"` (`B138`), Pipa naming `"Captain Daro's cutter"` (`B141`), Jeno's note naming `"Caldera-Step"` (`B144`), Dena naming `"Captain Sund"` (`B146`), Oren quoting `"solitary kiln-box warrant"` (`B149`), Luka knowing `"Keeper Dena's Sun-Crater"` (`B150`), Halverson delivering to secret Caldera-Step (now Oki retrieves from pre-arranged outer trade-lane dead-drop, `B150-151`), Noora knowing `"forty ironclads"` (`B151`), Bando knowing Oren has his drafting-compass (`B164`) or that Sera/Mina will defect (`B165`), and Bando withholding April's launch for 16 days (`B169`).
  - Seeded Air-Barge Three's detachable bellows-core in `B171`; fixed `B153` and `B173` chronological handoff order + `B173` dangling comma; replaced `B182`'s 35-word `"brass speaking-mirror flash"` micromanagement with a crisp pre-arranged two-blink mirror signal.
- **Clock, Geography, Headcounts & Custody (`B130`, `B132`, `B134`, `B137`, `B139-143`, `B150`, `B152-158`, `B160-168`, `B170`, `B172`, `B178-186`, `B189`, `B191-192`)**:
  - Tightened `B137`, `B139` (6h10m fireball freeze!), `B141-143`, `B150`, `B152-153` (6h30m beach freeze!), `B156`, `B161-168`, `B172`, and `B178-186` (ending `11:50Z` matching `"it is noon"`).
  - Fixed `B130/132` `"young kin"`, `B134` overnight flood-tide, `B138` Garo's 10-vs-20-year firing timeline, `B148/150` Caldera-Step 30/40-league distances, `B154` calendar (`Twelve nights` / `nearly two weeks`), `B155` `300 ft` bridge altitude, `B157` `soot-dyed coastal wool`, `B170` Tarek `"told us at Skarl-Bay"`, `B179` `"broad reinforced war-saddle"` & `"Master-Mason Dalo's"`, `B180` `1,200 ft`, `B183` low vow vs 400-yd shout, `B189` `"six weeks carrying this folded log-page"`, `B191` `"four teenage stowaways"` / `"five packed canvas sea-bags"` / Apr 18 ebb reason, and `B192` Bram borrowing Garo's caliper back from Pipa's belt.

### E. Season 4 Repairs (Beats 193-256, 92 Atomic Patches across 47 Beats)
- **Critical Epistemic, Oceanographic & Instrument Fixes (`B193`, `B196`, `B202`, `B211`, `B220`, `B223-224`, `B255-256`)**:
  - **`B255` June 7 Dispatch**: Removed Rime-Crown's impossible knowledge of uncharted `"Veren-Atoll"` and 100-knot 2,400-nm water current (`"a sudden, unexplained warm western trade-draft and barometric reversal"`), letting Noora deduce on deck that Veren-Atoll's exhale triggered it.
  - **`B255-256` Barometer vs. Compass**: Separated Oren's pocket barometer (measuring pressure/harmonic balance at zero) from **Halka's Polar-Crown brass compass** holding unwavering `NORTH-BY-NORTHWEST`.
  - **`B193`, `B196`, `B202`, `B211`, `B220`, `B223-224`**: Removed Oren pre-knowing cold upwelling & submerged bells (`B193`), `"three-hundred-year-old bronze tower"` (`B196`), `"the Fifth Hand"` before Halka (`B202`), Noora's premature `"June twelfth"` (`B211`), Noora quoting Radek from under floorboards (`B220`), Mina knowing `"three copper bell-towers"` (`B223`), and Oren naming *Iron-Chord* before getting the spyglass (`B224`).
- **Severe Staging / Precognition Inversions (`B217`, `B230`)**:
  - **`B217`**: Split Oren's speech chronologically so he observes Radek's double-silver offer and Kolo's 15-minute stall *after* they actually speak, and fixed Radek's `"Five days ago"` -> **`"Sixteen days ago"`**.
  - **`B230`**: Moved Oren's bilge-hatch escape and plank-four ambush briefing strictly **`INT. MAREN'S FLOATING SURVEY-HUT`** *before* unbolting the door to face Radek, Varo, and six guards on the open catwalk.
- **Lady Sola Timeline, Tovin Logistics, Geography & Climax Physics (`B200`, `B204-207`, `B215-216`, `B220-221`, `B228`, `B234`, `B237`, `B239-246`, `B248-253`, `B255-256`)**:
  - Fixed Sola's `10 -> 7` winters at Kestrel-Atoll (`B211`, `B248`, matching 3 at Vane-Reach + 7 at Kestrel-Atoll = 10 total) and drift-capsules cast `"Two years ago"` (`B253`).
  - Reconciled Tovin sailing ahead east from Veren-Atoll (`B246`), sending a fishing courier (`B248`), and seeing fresh dust-rings back at Vane-Reach (`B249-250`); aligned `Jun 12 dawn -> Jun 18 morning` to **`Six fair-wind days`** (`B249-250`) and Orlan-Shoal distance to `150 leagues` (`B246`); seeded Toma carrying Halka's loaned Archive chime (`B253`).
  - Fixed `B204/206` orphaned *Plumb-Line* -> *Plumb-Sovereign* & `B205` Tovin mirror cue; `B207` `40 fishing villages`; `B215` `four` felt ear-caps; `B216` `cedar loft-floorboards`; `B220-221` 5-day wide reef-sweeps from hidden Tern-Rock; `B228` `Segment Five` / `first four segments`; `B234` `four fast village fishing dories`; `B237` Mina spotting on Oki's saddle; `B239` quick-clip copper-braid tether; `B240` `green-shuttered lantern flashes`; `B243` `iron winch-key`; `B244-245` Noora on north pier-head & `50 tons` remaining; `B246` `LATE NIGHT`, `bronze seal`, and `Null-Reed` deck return; `B250` `kelp water-flask`; `B255-256` Toma's awakening (`"Seven months ago I woke out of a hundred years"`).
  - Tightened all continuous-action clock freezes (`B194-197`, `B201`, `B205-206`, `B210-211`, `B214`, `B217-219`, `B224-225`, `B230-233`, `B240-245`, `B252`).

### F. Season 5 Repairs (Beats 257-320, 140 Atomic Patches across 50 Beats)
- **Critical Time Paradoxes, Epistemic Leaks & Astronomy (`B257-261`, `B268`, `B272`, `B274-276`, `B281`, `B284`, `B289`, `B292`, `B294`)**:
  - ***Cloud-Reed* Rail & Black Cutters Timeline (`B258`, `B268`, `B272`, `B274`)**: Reconciled Halverson's June 28 sighting as a second dark supply pass (`"cloud-blackened sea-fog"` instead of impossible `"dead moon"`), distinguished *Cloud-Reed*'s late-June rail-graze (drifting to Rime-Crown by July 1) from Monday July 22's cairn-shelling, added Oren propping the splintered rail on *Salt-Spar*'s forehatch in `B272`, and fixed Polar Crown's isolated history (`"iron-ribbed coal-cutter"` + warnings from the last fleeing wind-monks before the shelf froze).
  - **Nautical Scale & Barometer-as-Compass (`B257`, `B276`, `B307-308`)**: Fixed `B257` `60 -> 800 leagues` to Rime-Crown (`600 leagues` north of Rime-Crown), kept the barometer at zero-balance while Halka's compass holds `NNW`, and scaled `B276` *Cloud-Reed* slipstream speed to `8 knots`.
  - **Astronomy & Relief Timing**: Fixed `B281` backward sun (`eastern -> western glacier rim`), `B268` `evening glacier chill`, `B275-276` polar midnight twilight vs `THURSDAY BRIGHT MORNING`, `B289` `late-summer twilight before mid-September`, `B284/292` Oska's relief flotilla departing dawn the *next* morning (fighting 3 weeks of September headwinds + accounting for the 12 senior masters crewing decoy ships) + *Soot-Wedge*'s calving-ice delay, and `B294` Tarek's epistemic leak (cannot know Pipa's Aug 22 reading from Oki's Aug 21 flight).
- **Teleportations, Vanished Ship, Custody & Finale Polish (`B260-264`, `B270-271`, `B274-275`, `B277`, `B279`, `B282-283`, `B287-288`, `B296-320`)**:
  - Fixed `B262/264` phantom 3rd bronze rudder-pintle (Keld gives **three**: 2 fitted on *Salt-Spar*, 1 stowed spare for `B275` *Cloud-Reed*); `B271` Noora's deep melt-lead past muffled Buoy Three for 8-ft *Clear-Ash*; `B274` `copper kettle`; `B275` Noora water-pocket addressee & *Cloud-Reed* 300-year flight phrasing; `B277` Bosun Luka staying on anchor-watch; `B279` Hanna (41) drop `"young"` & `"twelve days back"`; `B282` removed meta-narrator phrasing; `B283` `west rib of Arch Four` / `double brass strand`.
  - Fixed `B298/301` Captain Rask & Halverson/Nima teleportations; accounted for Varn sailing *Cinder-Prow* alongside Bolen's newly refloated *Soot-Wedge* (**8 peaceful hulls**, `B307-308`, removing premature white paint); fixed `B303` POV slip, `B304` Jeno surprise visit geography, `B305` `ELDER NIMA -> NIMA`, `B312` `BONE TILE`, `B314` `courier-gull` & `eight winters`, `B316` Toma's `"thin patched boots without socks"`, and tightened all mid-action clock freezes (`B263`, `B270-271`, `B287-288`, `B297-301`, `B310`, `B314`).
  - **Restored All 67 Clipped Parentheticals (`B296-B320`)**: Completed every truncated generation-artifact parenthetical across 21 consecutive beats into natural, grammatical Fountain prose.
  - **Finale Craft (`B317`, `B318`, `B320`)**: Merged `B317`'s consecutive `BANDO` blocks and triple supper invitation while fixing `Five winters` and `northern cedar-scrap`; delivered Bram's promised custom oiled walnut chime-case to Pipa beside Elder Kova's hearth (`B318`, closing `B309`); moved Sola/Sera/Kova's toasts before Toma's final silent four-beat twilight flute note in `B320` so the series ends on its true poetic closing chord.

---

## 4. Clean-Gold Bundle Artifacts

All immutable Clean-Gold artifacts are sealed under `/mnt/nvme/emobench/humaneness-long/longform-storytree/benchmarks/28_four_wind_nomad/clean_gold/`:
- `clean_gold_story.txt` (`195,645` words | `~260,208` tokens | SHA-256 `b4e9092b6d5b99d847d8756dbc47e0550e07a6b02468050d113faf12d3e4aafe`)
- `clean_gold_units.json` (`320` indexed beat units)
- `clean_gold_meta.json` (`audit_status: "CLEAN_GOLD_VERIFIED"`)
- `clean_gold_audit_report.md` (this report)
