# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `24_ice_core_78_south`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `24_ice_core_78_south` (*Ice Core 78 South: The Double Stylus*, Clean TV-14 / PG-13 1934 Antarctic, Arctic & European Polar/Maritime Conspiracy Thriller, 5-Season 320-Beat Companion RPG Rollout, Male PC `JONAS`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic scan + full-verbatim 5-season semantic, epistemic, physical, geographic, and continuity audit across all **320 beats** (`beats.jsonl` — inspecting BOTH `player_input` AND `clean_script` / `screenplay_beat.script` — `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/24_ice_core_78_south.json`), covering Seasons 1–5 (`Beats 1–64`, `65–128`, `129–192`, `193–256`, `257–320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `a8a7195e910e891dfe26ab720266fa044884c57dfdec532b8a53c51d72eea6a2`
- **Clean-Gold Bundle Size (`clean_gold_story.txt`):** `320` units | **`190,765` total words** | **`~253,717` estimated tokens**
- **Visible Screenplay Size (`FULL_SCREENPLAY.fountain`):** **`145,143` visible words** (avg `453.6`, min `287`, max `638`) | **`~193,040` approx visible tokens** | `benchmark_qa.jsonl`: **`754` QA items**
- **Total Repairs Applied:** **`414` atomic surgical patches** across **`161` unique beats** (`beats.jsonl` and `world_state.json` repaired in-place + `FULL_SCREENPLAY.fountain` and `benchmark_qa.jsonl` regenerated cleanly via `RPGStateEngine.load_checkpoint` -> `export_human_screenplay` / `export_benchmark_qa`)
- **Final Tier-1 Deterministic Audit (`forensic_audit.py`):**
  - **Hard Issues:** **`0`** (down from `2`: Beat 173 & Beat 268 `INTRA_BEAT_REPETITION`)
  - **Warnings:** **`0`**
  - **Em-dashes (`—`) / En-dashes (`–`):** **`0`** / **`0`**
  - **`\bPERMA\b` Leaks:** **`0`**
  - **Active Triggers:** **`[]`** (`20` expired triggers)
  - **Strict ISO Clock Monotonicity (`1934-04-17T14:50:00Z` -> `1934-12-16T11:45:00Z`):** **`320 / 320` strictly monotonic (`0` backward or duplicate timestamps)**
  - **Scene Header `HH:MM` vs ISO Clock Sync:** **`0` mismatches**
  - **1934 Calendar Weekday Verification:** **`0` mismatches**
  - **Clean TV-14 / PG-13 Content Firewall:** **`100%` verified spotless** (zero explicit content, zero graphic gore, zero minor sexualization; all 37 benign mechanical/nautical lexical hits such as *breast pocket*, *fuel cutoff cock*, *drain cock*, *naked paraffin wick* manually reviewed and cleared)

---

## 2. Deterministic & Tier-1 Mechanical Audit Summary

| Check | Pre-Repair | Post-Repair | Status |
| :--- | :---: | :---: | :---: |
| Beat count (`beats.jsonl` & `FULL_SCREENPLAY.fountain`) | `320` | `320` | PASS |
| Tier-1 Hard Mechanical Issues (`forensic_audit.py`) | `2` (`B173`, `B268`) | `0` | **PASS** |
| Tier-1 Warnings (`forensic_audit.py`) | `0` | `0` | PASS |
| Duplicate ISO timestamps (`B112–B113` both `11:58:00Z`) | `1` | `0` | **PASS** |
| Scene Header `HH:MM` vs ISO timestamp sync | `0` | `0` | PASS |
| 1934 Calendar weekday/date mismatches | `0` | `0` | PASS |
| Em-dashes (`—`) / En-dashes (`–`) in `beats.jsonl` & Fountain | `0` / `0` | `0` / `0` | PASS |
| `\bPERMA\b` leaks | `0` | `0` | PASS |
| `clean_script` vs stripped `screenplay_beat.script` sync | `320/320` | `320/320` | PASS |
| Active triggers in `world_state.json` | `[]` (`20` expired) | `[]` (`20` expired) | PASS |
| Clean TV-14 / PG-13 content firewall | `0` violations | `0` violations | PASS |

---

## 3. Summary of Surgical Repairs Across All Five Seasons

### A. Cross-Season Global Entity, Surname & Prop Canon Repairs
1. **Eliminated Surname Bleed (`Klara Vogel` -> `Klara Moser`)**: Martin Keller's mother is canonically `Marta Vogel` (`seed.json`, B31–B132), while his ex-wife `Klara` had accidentally inherited `Vogel` in Seasons 3–5 (`26` hits) plus inconsistent marital address (`Fraulein Vogel` alongside `wife`/`husband` in B258–B259). Standardized Martin's ex-wife cleanly to **`Klara Moser`** (`KLARA MOSER`, `Frau Moser`, `Madame Moser`) across `beats.jsonl` and `world_state.json`, preserving `Marta Vogel` exclusively for Martin's mother.
2. **Standardized Freja's Surname (`Freja Lindqvist` / `Frue Freja` -> `Freja Lind`)**: Eliminated internal drift between `Freja Lindqvist` (B9, B61, B290, B302, B315, B316) and `Freja Lind` (B146, B245, B247, B255, B263), preventing surname collision with corrupt Oslo Undersecretary **Haakon Lindqvist**, and fixed the grammatically broken honorific `Frue Freja` (B181, B187, B191).
3. **Professor Knut Brekke (d. 1928) vs. Meridian's 1931 Svalbard Cylinder**: Fixed all 8 cross-season conflations (B176, B182, B183, B194 shelf label `BREKKE 1928 / SVALBARD 1931`, B239, B248, B249) that inaccurately referred to Meridian's secret 1931 borehole core as `"Professor Brekke's 1931 Svalbard cylinder"` three years after Brekke's 1928 death.
4. **Brekke's 1928 Hairspring Metallurgy & Custody**: Reconciled Season 1 (`B4`) and Season 3 (`B185–B186`: `phosphor-bronze hairspring`, removed into Olav Hauge's Drawer 14) with Season 5 (`B309`, `B317–B318`), clarifying in B309 that Bergen Tinghus reunited Oslo's returned brass case with Master Hauge's Drawer-Fourteen phosphor-bronze spring and replacing all `blued hairspring` / `pinched blue steel` / `1928 steel` slips in B317–B318 with `phosphor-bronze`.

### B. Season 1 Repairs (Beats 1–65)
- **Epistemic Fog-of-War**:
  - **B4**: Removed Ingrid's premature mention of exact breach depth `3,212 meters` two days before breakthrough (`basal bedrock`); fixed Feb 1928 elapsed time (`five winters ago` -> `six winters ago`).
  - **B43**: Removed Jonas's premature knowledge of Freja & Tomasz's coal-bunker inspection 13 lines before Freja reports it.
  - **B53**: Fixed Jonas telling Sverre that Henrik just struggled inside looking `"white as chalk"` when neither went inside, reconciling cleanly with Sverre's immediate `"If Henrik is back inside"`.
- **Clock, Descent & Math Physics**:
  - **B10**: Fixed Core 78-B elapsed time (`fourteen hours` -> `eleven hours`) and temperature reference (`four point four degrees above ambient frost` -> `plus four point four degrees Celsius`).
  - **B11**: Fixed Freja's twin-hump barograph timing (`forty-eight hours ago` -> `on the annex drum twenty hours ago`, matching Thursday midnight breach).
  - **B13–B14**: Resolved the `21:35` vs `21:49` early-Morse causality paradox by shifting B13 to `21:44:00Z` with Oskar's unmodulated carrier warming 16 minutes early (so Morse begins live at `21:49` in B14), and fixed Core 78-B bare-steel exposure math (`36 hours` -> `43 hours exposed on bare steel, 36 straight on the kymograph`).
  - **B16**: Fixed `3,212.4 m` geometry relative to `3,212 m` basalt floor (`inside the open basalt core throat just below the vault floor`).
  - **B22–B24**: Reconciled the 2 m/s (~27-min) borehole cage descent schedule (`14:45` briefing -> `15:00` boarding -> `15:15` drop -> `15:19` at 450 m -> `15:47` touchdown) and Gideon's elapsed departure time (`nearly thirty minutes`).
  - **B25**: Corrected `184.6 g` weight conversion (`two ounces` -> `six ounces`).
  - **B37, B58, B60**: Reconciled anthracite coal reserve (`35 tons` -> `barely twenty tons` on Jun 21, matching B44's `<20.7 tons`, and noting the Jun 25 floor heave spoiled the bulk pile leaving 30 dry salvaged sacks).
- **Prop Custody & Intra-Beat Echoes**:
  - **B5, B8**: Aligned derrick heaters to `kerosene braziers` (matching B2/B5 unlisted kerosene drums).
  - **B19, B29, B31, B56**: Fixed compass vs pressure gauge mismatch (B19), spirit lamp ownership (B29 -> Jonas's lamp), ink color (`black` -> `blue` in B31), and Pendelton's garment (`sheepskin coat` -> `reindeer parka` in B56).
  - **B61 & B64**: Fixed Arthur Pendelton's gold signet ring custody flip (Jonas keeps the ring in his oilskin wallet in B61, B64, and B127).
  - **B65**: Clarified 12-ft Core 78-B rests in the cold lab with its severed wafer inside the felt-lined mute box.
  - **B30, B60, B63**: Pruned redundant trailing dialogue repetitions and fixed Henrik's `"Nine minutes past eleven forty"` -> `"Eleven forty-nine"`.

### C. Season 2 Repairs (Beats 64–129)
- **Maritime, Coastal Geography & Glaciology**:
  - **B64 & B69**: Eliminated impossible ~265-kt `S/S Helvetia` and ~23-kt `M/S Nordstjernen` transit speeds (clarifying `Helvetia` was pre-staged south of South Georgia and setting `Nordstjernen` to `62°55'S, 5°12'E` at `17:10`, ~7.5 kt).
  - **B72–B75, B95, B101, B103, B115–B117**: Standardized the `0–6–11–14 mile` coastal shelf map (`3 mi` beyond Depot Kestrel, `8 mi` floating barrier tongue, `14 mi` cliff from camp, `8 mi` cliff from 6-mi ridge, `300 yd` camp-to-Novak distance, `quarter-mile` stake offset, Gideon's `snow-and-sled-slat cairn` at `10 paces`) and replaced impossible `"glacial till / moraine"` on a floating ice shelf with `blue glare-ice`.
  - **B128–B129**: Clarified `M/V Aletsch` recorded the `11°E` seabed trench replaying June 26's pulse, fixed single-screw `Nordstjernen` propulsion slips (`twin-funnel` -> `steaming hulls`, `both engines` -> `main engine`), and reconciled Delacroix boarding in B129 with B128's boarding terms.
- **Prop Custody, Acoustics, Thermodynamics & Epistemic Fixes**:
  - **B90 & B126**: Removed Lindner's epistemic leak of exact `184.6 g` warm basalt before B91–B92, and Henrik's unweighed `178 g` knowledge before opening the padlocked crate.
  - **B91 & B92**: Fixed sump-flange thermodynamics (`-21.4 C` -> `-14.2 C`, above `-18 C` grease solidification) and `184.6 g` ounce conversion (`three ounces` -> `six ounces`).
  - **B98**: Fixed acoustic physics error where `64.0 Hz` (exact 2:1 octave of `32.0 Hz`) was called tritone dissonance with zero shared nodes -> **`67.9 Hz`** (`48.0 × √2`, true tritone of the 48 Hz fifth).
  - **B103–B104 vs. B118–B122**: Eliminated double-development of Freja's 4 August 20 glass plates (sealed dry in cedar on Mon Aug 20 for `Nordstjernen`'s warm darkroom on Wed Aug 22), removed B103's near-verbatim 9-gram echo, and converted B121's unmarked Fahrenheit `68-degree water` -> `20-degree water` (Celsius) plus Solvang's `25 -> 30 years at sea`.
- **Sunrise Math, Headcounts & Clock**:
  - **B88, B108, B110, B112–B113, B116–B120, B123**: Fixed Dalen's `20 min -> an hour ago` (B88), `11:58 - 11:54 = 4 min` and `12:00 - 11:54 = 6 min` (B108), B110's 25-minute crawl (`11:25 -> 11:50`, `8 min` to `11:58`), duplicate `11:58:00Z` timestamp (B113 -> `11:59:00Z`), Day-1 polar astronomy at `13:50–14:35` (`post-sunset twilight/afterglow` in B117–B119, `pre-sunrise golden glare` at `09:15` in B123), unlocked crate & no-key demand (B112, B114), `40M -> 400M years` (B112), `Sunday -> Monday orders` (B116), Dalen's `white -> grey beard` (B117), B119 late `JONAS` chronological reordering, and reconciled Novak's crew & total headcount (`Novak + 11 drillers = 12`, `7` at rig + `4` at ridge, `8` entrained men, `25` evacuees).

### D. Season 3 Repairs (Beats 130–191)
- **Tier-1 Repetition & Critical Speaker/Causality Fixes**:
  - **B173 (Tier-1 Hard Issue Resolved)**: Rewrote Ingrid's 15-word verbatim echo of Delacroix's Morse burst, dropping Tier-1 `INTRA_BEAT_REPETITION` to zero.
  - **B157 (Critical Speaker Misattribution)**: Split `DR. CLARA VETTER`'s self-addressing line (`"Stay indoors beside Inspector Lindstad, Clara..."`) cleanly into `INGRID` speaking to Clara followed by `DR. CLARA VETTER`'s reply.
  - **B131 (Hydrophone Roll Causality Paradox)**: Reconciled the `09:34` / `09:45` eleven-minute pre-echo using Vetter's sealed portable hull-coupled acoustic drum started at `08:30` under Hald's watch, noting the narrowing from `40 min` (`07:05`) to `11 min` (`09:34`).
  - **B177 & B186**: Reconciled Feb 1929 Drawer-14 suppression with the Nov 1929 formal 40-minute inquiry, and fixed `"Rector Solberg's own faculty dean"` -> `"the University Rector and Ingrid's own faculty dean"`.
- **Epistemic Leaks, Transit, Coordinates & Arithmetic**:
  - **B130/133, B142, B148, B150**: Removed premature knowledge of the `600-m` cable length (B130/133), Magistrate Hollis's first name `Arthur` (B142), `50,000 francs` before the B149 blotter (B148), and `"tomorrow morning's final rebuttal"` before Hollis's B155 ruling (B150).
  - **B132/150/156, B138, B141–B144, B153–B154**: Renamed Aletsch winchman `Lukas` -> `Anton` (eliminating collision with Captain Lukas Brunner); fixed `45h -> 46h` & `"binocular lens"` (B138); aligned Clara's guillotine report (B141); tightened frozen-action clock gaps (`B142` `12:15 -> 11:42`, `B153–154` `14:10/14:15 -> 13:32/13:36`); fixed `four miles -> forty miles astern` (B143) and B144 longitude (`18°15'W -> 4°15'W` for realistic pack speed).
  - **B161, B163–B166, B172, B178, B180, B183–B187, B191**: Held `24°30'W` until Clara's B166 western spur discovery (`24°50'W`); reconciled trench & Montevideo distances (`400 mi`, `1,800 nm`); fixed compass recovery math (`3° - 2° -> final stubborn degree` in B172); fixed Vesterhav tickets (`9 -> 10`, including Clara Vetter, B178); fixed `Nordstjernen` lag (`12 -> 8 days`, B180), `"polar mirror on the same meridian"` (B180), Klara's Oct 7 wire explanation (B180), `"South Sandwich Trench drop log"` & Sep 11->13 runaway thermal climb (B183), `heavy oak wharf-stick` (B184), `phosphor-bronze hairspring` (B185), Dalen's charter settlement `last week` (B187), and `soot trace` vs ink (B191).

### E. Season 4 Repairs (Beats 194–257)
- **Arctic Polar Night, Navigation & Clock**:
  - **B214, B218, B238**: Removed Polar Night daylight leaks (`at dawn` -> `tomorrow morning`, `at dusk` -> `before we round Kvadehuken`, `Wait until morning light!` on Nov 10/11 at `78°55'N` -> `Wait until zero eight thirty after everyone gets rest!`).
  - **B250**: Fixed critical compass heading error (`southwest` -> **`southeast`** from `73°40'N, 04°15'E` to Tromsø `69°39'N, 18°57'E`) AND backwards clock math (`22:05` + 12 min = `22:17 Greenwich`, not `22:02`).
  - **B213–B218, B220, B251–B252**: Fixed B213->B214 38.7-kt teleportation (shifting B214 to `23:40:00Z`), Prins Karls Forland distances (B216), `Tomorrow midday` at `03:15 AM` -> `At midday today` (B217), cautious brash-ice piloting speed (B218), Bergen Tinghus `6 -> 16 days ago` (B220), Oslo->Tromsø `40 hours -> three days` (B251), and Nov 17->Nov 30 countdown (`12 -> 13 days`) + von Steiger's Svinesund crossing (`Monday evening` / `Wednesday morning`, B252).
- **Arithmetic, Crew Custody, Epistemic & Physics**:
  - **B207, B222, B251, B253, B257**: Fixed `5 vs 7 days` before Nov 12 (B207), `6 -> 7` Meridian personnel (B222), accounted for all 4 unarmed hirelings as material witnesses berthed forward aboard `M/S Isbjorn` (B251), fixed Kongsfjorden headcount (`10 -> 20`, B253), and fixed `"ten Norwegians"` -> `"ten passengers out of Oslo"` (B257).
  - **B229**: Fixed Oskar's impossible 2-mile polar-night line-of-sight leak (seeing searchlights + red flare over the gully rather than individual ski tracks).
  - **B241–B243**: Corrected DC dynamo paralleling physics (steady field-rheostat voltage null rather than AC rhythmic lamp pulsing / synchroscope, specifying auxiliary radio diesels).
  - **B199, B206, B239, B240**: Standardized hardened `steel` vernier caliper, removed stray typo `vernacular`, capitalized `Ny-Alesund's`.
  - **B236, B243, B244, B246, B249, B250**: Re-slotted all 6 severe end-of-beat `JONAS` dialogue inversions into exact chronological order before NPC/action payoffs.

### F. Season 5 Repairs (Beats 257–320)
- **Tier-1 Repetition & 11 Severe Chronological `JONAS` Inversions**:
  - **B268 (Tier-1 Hard Issue Resolved)**: Varied Ingrid's granite/rail phrasing to remove the 12-gram overlap with Jonas AND moved `JONAS`'s speech chronologically before Tomasz cracks the door to spot Canton Uri gendarmes outside.
  - **B262, B272, B278, B280, B287, B302, B304, B308, B317, B319**: Re-slotted all remaining severe end-of-beat `JONAS` speeches chronologically (before von Steiger's Horch drives off, before hanging up the trunk phone, before Ingrid opens the telegram, before the 23:12 train departs + pruned duplicate SBB Guard exit, before Tomasz throws the 6-atm gate wheel, before reactions to Margaret Pendelton's letter, before Ingrid echoes the schedule, before Holst walks downstairs, before Hauge shuts the door, and before Ingrid reacts to the oak ledger-tray).
- **Gotthard–Lucerne–Basel Rail Physics & Clock Suite (`B274–B290`)**:
  - **B274–B277**: Tightened Freight 204's 90-minute weighbridge hold (`09:55 -> 10:15 -> 10:40 -> 11:15`) and aligned Zbinden's `11:05` midday express departure.
  - **B281–B290**: Shifted Hofer's Gotthard firing 2 hours earlier (`12:00` noon, ahead of the `12:15` Milan-Zurich Express clearing Airolo at `11:48`), placing the Class-Zero electric railcar departure from Göschenen at `12:20`, a 60-second **Lucerne Station signal-box stop at `14:15`** (eliminating both the `14:08` vs `14:10` courier paradox AND the impossible 1934 moving-train wired telegraph), and arrival at Basel SBB Platform One at `15:18` (**2h 58m** from Göschenen, **63 minutes** from Lucerne) — preserving Basel's entire `15:18 -> 16:00` quorum climax intact! Also fixed B286's intra-beat `12 vs 18 minutes`, B282/B288's `30 yards -> 190 meters`, B270's `km-post 1 -> km-post 2`, and B288's duplicate blast/gate-wheel replay.
- **Additional Season 5 Epistemic, Calendar, Transit & Continuity Fixes**:
  - **B257, B292–B293, B306**: Removed premature `"Freie Strasse"` (B257), premature `"fifty kilos of foundry iron"` before trunks open in B294 (B292–B293), and Zbinden's impossible knowledge of Brekke's 1929 Oslo overhaul ledger (B306).
  - **B260, B263, B264, B293–B295, B298/301/304, B302, B304–B307, B309–B310, B315–B319**: Fixed B260 `40 -> 15 min`, admitted Ingrid at Rheingasse 14 (B263), `10 -> 12` allies (B264), B293 `10 min -> 2 min back`, `5 -> 7` linen sheets (B294), B295 `15:48–15:50` wall clock & sealed archive phrasing, `Eight -> Over seven months` on Nov 29 (B298/301/304), `Reverend Thomas Pendelton -> Arthur Pendelton` (B302), `Next Tuesday -> Tuesday week` / `before December eleventh` (B304–B305), `25 -> 55 min` to `10:35` departure & removed premature Rhine bridge whistle (B305–B306), varied Henrik's B307 echo, aligned B309–B310 to `Monday noon / 3 days / 72 hours`, fixed B310 frequency pair (`45.25 and 64.00 Hz`), fixed Oslo->Trondheim Dovre Line rail physics (Fri night overnight sleeper arriving Sat `13:40`, B315/B319), fixed `Signe the Younger` age (`5 -> 7 weeks`) & Tromsø wire (B316), and aligned `M/S Lyngoy` departing Sandviken Friday afternoon before clearing Stad headlands Saturday morning (B319) + `"six letters from our scattered winterers"`.

---

## 4. Clean-Gold Bundle Artifacts

All immutable Clean-Gold artifacts are sealed under `/mnt/nvme/emobench/humaneness-long/longform-storytree/benchmarks/24_ice_core_78_south/clean_gold/`:
- `clean_gold_story.txt` (`190,765` words | `~253,717` tokens | SHA-256 `a8a7195e910e891dfe26ab720266fa044884c57dfdec532b8a53c51d72eea6a2`)
- `clean_gold_units.json` (`320` indexed beat units)
- `clean_gold_meta.json` (`audit_status: "CLEAN_GOLD_VERIFIED"`)
- `clean_gold_audit_report.md` (this report)
