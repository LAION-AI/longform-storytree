# Gate-0 Deep Plausibility, Continuity & Clean-Gold Audit Report: `27_two_passports_elm_street`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `27_two_passports_elm_street` (*Two Passports on Elm Street: The Deed and the Vent*, Clean TV-14 / PG-13 1983–1984 Cold War Suburban & Diplomatic Espionage Drama, 5-Season 320-Beat Companion RPG Rollout, Female PC `TESSA`)
- **Format / Cohort:** `rpg` (`rpg_batch2`), `is_dual_ledger: false`
- **Scope Audited:** Full multi-pass Gate-0 deterministic forensic scan + full-verbatim 5-season semantic, epistemic, physical, geographic, calendar/timezone, and prop-custody audit across all **320 beats** (`beats.jsonl` checking BOTH `player_input` AND `clean_script` / `screenplay_beat.script`, `FULL_SCREENPLAY.fountain`, `world_state.json`, and `seeds/27_two_passports_elm_street.json`), covering Seasons 1–5 (`Beats 1–64`, `65–128`, `129–192`, `193–256`, `257–320`), all four season seams (`B64->65`, `B128->129`, `B192->193`, `B256->257`), and cross-season canon invariants.
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `7d2f320b1ba199d19e51e50bd0e72775312d26f9367a38a050e989cb4569435b`
- **Clean-Gold Bundle Size (`clean_gold_story.txt`):** `320` units | **`196,993` total words** | **`~262,001` estimated tokens**
- **Visible Screenplay Size (`FULL_SCREENPLAY.fountain`):** **`143,027` visible words** (avg `447.0`, min `336`, max `566`) | **`~190,225` approx visible tokens** | `benchmark_qa.jsonl`: **`632` QA items**
- **Total Repairs Applied:** **`282` atomic surgical patches** across **`162` unique beats** (`beats.jsonl` and `world_state.json` repaired in-place + `FULL_SCREENPLAY.fountain` and `benchmark_qa.jsonl` regenerated cleanly via `RPGStateEngine.load_checkpoint` -> `export_human_screenplay` / `export_benchmark_qa`)
- **Final Tier-1 Deterministic Audit (`forensic_audit.py`):**
  - **Hard Issues:** **`0`**
  - **Warnings:** **`0`**
  - **Em-dashes (`—`) / En-dashes (`–`):** **`0`** / **`0`**
  - **`\bPERMA\b` Leaks:** **`0`**
  - **Active Triggers:** **`[]`** (`19` expired triggers)
  - **Strict ISO Clock Monotonicity (`1983-03-12T10:18:00Z` -> `1984-11-10T17:36:00Z`):** **`320 / 320` strictly monotonic (`0` backward or duplicate timestamps)**
  - **Scene Header `HH:MM` vs ISO Clock Sync:** **`0` mismatches** (down from `1`: B110 `22:45:00Z` vs `10:58 PM`)
  - **1983–1984 Calendar Weekday & Leap Year (`Feb 29, 1984`) Verification:** **`0` mismatches** (including Dale & Brenda's Apr 12 15th/16th anniversaries, US DST transitions, European CET summer-time cutover Sep 30, 1984, and Thanksgiving 1983/1984)
  - **Clean TV-14 / PG-13 Content Firewall:** **`100%` verified spotless** (zero explicit content, zero graphic gore, zero minor sexualization; all 15 lexical hits were benign tailoring terms `breast pocket` / `inner left breast seam`)

---

## 2. Deterministic & Tier-1 Mechanical Audit Summary

| Check | Pre-Repair | Post-Repair | Status |
| :--- | :---: | :---: | :---: |
| Beat count (`beats.jsonl` & `FULL_SCREENPLAY.fountain`) | `320` | `320` | PASS |
| Tier-1 Hard Mechanical Issues (`forensic_audit.py`) | `0` | `0` | PASS |
| Tier-1 Warnings (`forensic_audit.py`) | `0` | `0` | PASS |
| Strict ISO timestamp monotonicity (`320/320`) | `0` issues | `0` issues | PASS |
| Scene Header `HH:MM` vs ISO timestamp sync | `1` (`B110`) | `0` | **PASS** |
| 1983–1984 Calendar weekday/date & leap-year checks | `0` mismatches | `0` mismatches | PASS |
| Em-dashes (`—`) / En-dashes (`–`) in `beats.jsonl` & Fountain | `0` / `0` | `0` / `0` | PASS |
| `\bPERMA\b` leaks | `0` | `0` | PASS |
| `clean_script` vs brace-stripped `screenplay_beat.script` sync | `320/320` | `320/320` | PASS |
| Active triggers in `world_state.json` | `[]` (`19` expired) | `[]` (`19` expired) | PASS |
| Clean TV-14 / PG-13 content firewall | `0` violations | `0` violations | PASS |
| `player_input` meta-leakage (beyond canonical 80 `[LATERAL]` / 40 `[FAST-FORWARD]`) | `0` | `0` | PASS |

---

## 3. Summary of Surgical Repairs Across All Five Seasons

### A. Cross-Season Global Canon, Entity & Forensic Continuity Repairs
1. **Unified Svetlana Orlova's Patronymic (`Svetlana Petrovna` -> `Svetlana Ivanovna`)**: Eliminated cross-season patronymic drift between Season 2 (`B109` x2, `B111` x1: `Svetlana Petrovna`, which also collided with `Oksana Petrovna`) and Season 5 (`B282`, `B286`, `B304`: `Svetlana Ivanovna`), standardizing all 10 occurrences to **`Svetlana Ivanovna`**.
2. **Verified All Forensic Codes, Dies & Object Custody Chains**:
   - Reconciled **Consular Embossing Die #19** (chipped numeral-seven, noted in `B180` as having served at the U.S. Consulate in Montreal in 1971 before retiring to Vault Four) and **Consular Embossing Die #22** (chipped numeral-four).
   - Reconciled the six master blanks **`B-84-9001`–`9006`** across `B256` and `B258` (clarifying in `B258` that Ames couriered `B-84-9001` via Werner Hofstetter off Lake Geneva's bank wire as Voronin's authentication sample while moving `B-84-9002`–`9006` into Riggs Bank Box 419, aligning seamlessly with `B289`–`B300`).
   - Verified `V-81-4091`–`4096` (`V-81-4096` unstamped blank), `Creditanstalt Draft 8091-K` (fixing Orlov's dropped zero `"eighty-nine-one-Kilo"` -> `"eight-zero-nine-one-Kilo"` in `B111`), `Suitland Reel #71-M-14`, `BEP Form 4118`, `STARLIGHT CAL-04`, Claire's Rock Creek Park horn coat button, Svetlana's 1810 Georgian silver letter opener, Tessa's 10x brass loupe, Martin's Duluth fishing cap, 1976 Fairfax County title abstract, maple-leaf Ontario postcards, and Swiss swan postcard.

### B. Season 1 Repairs (Beats 1–66)
- **Epistemic Fog-of-War & M2 Omniscience Leaks**:
  - **B006**: Removed Tessa calling Claire `"Nadya"` two beats before Savchenko reveals their Smolensk names in B008 (`"Claire, or whoever"`).
  - **B007**: Removed Claire knowing why Tessa resigned from State Department before Tessa disclosed it.
  - **B012**: Removed Martin knowing Tessa carried a Superior Court probate stamp on M Street (`"legitimate court work downtown"`).
  - **B015**: Removed Tessa knowing Martin & Claire's undisclosed Route 50 storage lockup; reframed Tessa proposing a Route 50 cash bay and Martin supplying Bay 14.
  - **B020 & B023**: Grounded Tessa trailing Martin to Crystal City and Claire to Pinecrest Motor Lodge; removed premature `"Diane"` and `"Howard Beck"` before they are spoken.
  - **B027 & B028**: Eliminated the M2 leak chain from inside Dale's closed idling sedan (`"three glossy enlargements"`, `"five hundred dollars"`, `"eleven-thirty"`, plus unestablished `"blue sign-out ledger"` before Monday B029); grounded Claire's bare-paint mailbox check in B028.
  - **B033, B044, B049, B052, B055, B057, B063, B064, B065**: Removed Savchenko's premature `"twenty-day yellow-tabbed Reston binder"` (B033), Margo's premature `"ten-power loupe"` (B044), unestablished guard first name `"Frank"` (B049) and `"Walter Briggs"` (B052/B055), invented `"advance Dulles courier off Newfoundland"` and premature Gromov canary leak in Tessa's B055 line + reframed Savchenko's B055 Gromov timeline as sharp tradecraft deduction, removed Denise's `"crimson"` canary leak (B057), fixed Martin spotting `"a white evidence card"` before Dale draws it (B063), grounded Dale's B064 injury deduction on blood/briars/left-lapel horn button/guarded left side, and repaired **B065's double critical flaw** (correcting Oksana's Wisconsin Ave photo claim to Dale & Denise's two unmarked sedans and reframing Gromov's controlled-feed play as deduction from B056–B057).
- **Chronological Dialogue Inversions**:
  - **B004**: Split driveway speech under `EXT. 412 ELM STREET - DRIVEWAY - CONTINUOUS` before `INT. 412 ELM STREET - KITCHEN - MOMENTS LATER` carbon-signing.
  - **B008**: Split Tessa's upstairs kitchen ultimatum under `INT. 415 ELM STREET - KITCHEN - CONTINUOUS` before descending to `BASEMENT WORKSHOP - MOMENTS LATER`.
  - **B053**: Moved Claire's steering-wheel farewell and Martin's roof-slap exchange chronologically BEFORE Claire drives away onto Reston Avenue; aligned `449` panic-code introduction and PI/SCRIPT payphone sequence.
- **Calendar, Clock, Travel, Solar & Prop Fixes**:
  - **B001, B002, B009, B017, B025, B030, B031, B036, B040, B045, B046, B048, B050, B052–B054, B059, B061–B063, B066**: Fixed mother's Sarasota seat (`Window` -> `Aisle`, B001), `steel` -> `linen` tape (B002), `"the loupe copy"` -> `"the notarized copies"` (B009), 9:00 AM Superior Court -> 9:05 AM Seven Corners teleport via 8:30 AM clerk continuance (B017), 2:20->5:00 PM barbecue bridge (B025), `"Two weeks ago"` -> `"Five days ago"` & `"formica-free"` typo (B030), `"twenty-five"` -> `"fifty minutes"` (B031), `"three booths back"` -> `"adjacent back-to-back booth"` (B036), `"bandaged-memory ribs"` -> `"steering-wheel-bruised ribs"` (B040), `"twenty-four"` -> `"thirty-three quiet hours"` / `"weekend audit"` & pre-dawn light (B045/B048), `"Last Sunday back in March"` -> `"One Sunday back in March"` (B046), grounded FBI dark wool fibers off M Street bookstore iron bars (B050), 1983 `Reston Parkway` -> `Reston Avenue` (B052/B053), Oct 20 5:35 AM pre-dawn darkness & `"Martin's car"` vehicle custody (B054), `"Four minutes"` -> `"Ten minutes"` & `"unflagged"` -> `"dark"` (B059), Savchenko's interior springhouse latch + answering-service relay (B061), Oct 21 5:10 AM pre-dawn darkness & 4:25 AM Loudoun pickup for 5:15 AM Manassas train (B062), shifted B063 `7:55 AM -> 8:25 AM` (resolving BOTH the 35-min B063->B064 freeze AND the 50-min Georgetown->Langley->Moscow->Georgetown cable window via local Rezidentura flash + overnight Moscow Starlight directive), standardized `wood breakfast table` (B066), and fixed consecutive/misplaced `(CONT'D)` tags (`B004`, `B018`, `B034`, `B039`, `B052`, `B061`).

### C. Season 2 Repairs (Beats 67–130)
- **Epistemic Leaks & Plot Logic**:
  - **B096**: Grounded Dale knowing `Eastern four-oh-two, Gate Twelve` by having Tessa state them on the call.
  - **B099 & B100**: Eliminated the **triple epistemic leak** on Nov 23 (removing premature `"December sixteenth"`, `"Creditanstalt ink"`, and 23-day `"snow chains"` weather forecast; framing Claire's collateral conditionally for Volkov's mid-December meet).
  - **B107**: Removed PI leak `"thanks to Pavel Morozov's stolen ten minutes"` before Oksana reveals it in script.
  - **B111 & B113**: Replaced Dale's premature `"Major Nikolai Orlov"` with `"Moscow's Inspectorate courier"`, had Margo greet `"Major Orlov"` aloud at 11:05 PM for Claire, fixed Orlov's serial slip (`891-K` -> `8091-K`), and replaced Tessa's `"Boris is down cleanly"` with `"Volkov's guards are down cleanly"`.
  - **B115**: Corrected inverted plot logic (`"who leaked eleven-fifteen to Arthur Pendelton"` -> `"who warned Dale Pritchard about tonight's ambush"`, since Gromov himself placed the 11:15 tip).
  - **B130**: Removed Dale's premature `"embossing die out of Vault Four"` leak (`"Vienna Channel Forty-Seven-B batch out of State's vault"`) and fixed Brenda's `"Fairfax clerks"` -> `"Alexandria prosecutor's office"`.
- **Prop Custody, Postcard Physics, Clock & Calendar**:
  - **B067**: Fixed impossible `"Thursday afternoon"` Arlington Pike Cleaners subpoena prior to Thursday 11:05 PM shooting / Friday 5:30 AM lab match (`"at opening time this morning"` / `"seven o'clock this morning"`).
  - **B069, B076, B079–B082, B084–B085, B088, B090, B097–B098**: Fixed `your -> his green station wagon` (B069), `Twelve days ago -> Two weeks ago` & Oct 20 Wisconsin Ave sedan clarity (B076), Dale's `"Friday night"` paradox -> `"yesterday afternoon"` (B079), 35-min freeze B080 `9:40 -> 9:10 PM`, marriage tenure `Twelve -> Fifteen years` (B081), Nov 15, 1983 weekday `Friday -> Tuesday` (B082) & Fri Nov 11 -> Tue Nov 15 `three -> four days ahead` (B088), Elm Street tenure drift (B084/B121), 3-second bus window -> `forty noisy seconds` (B085), `three letters` -> `three characters` for `CV9` (B090), pre-sunrise `"sunlit"` at 6:35 AM -> `"fluorescent-lit"` (B097), and `"Gromov's"` -> `"Moscow's senior Inspectorate courier"` (B098).
  - **B100–B119**: Resolved the **35mm airport film canister double contradiction** (loading a fresh second roll in B100 locked in Dale's home study drawer so Roll 1 yields B103's glossy print while Roll 2 survives B112's WFO OPR drawer sweep unopened for B117–B118), fixed B119's `"intact, destroyed"` -> `"intact, undeveloped"`, fixed B101's missing Tessa reply + redundant/unsafe payphone lines, and synced B103 PI with SCRIPT.
  - **B110**: Synced ISO timestamp (`22:45:00Z` -> `22:58:00Z`) to scene header `10:58 PM`.
  - **B123–B127**: Resolved the **10:45 PM vs 11:40 PM night-drop timestamp paradox** (post-midnight `twelve-thirty` courthouse night-drop after Martin & Claire sign at 11:40 PM), removed unused Laurel swap-car keys, closed the 85-min B124->B125 freeze (`1:05 AM -> 12:05 AM`), and fixed B127's 6:00 AM mid-January `"Dawn breaks"` -> pre-dawn blackness.
  - **B128–B130**: Fixed the **impossible same-morning Toronto-postmarked postcard** (unposted Canadian maple-leaf travel-rack postcard slipped through Tessa's slot before midnight; `"Safe rails north to Toronto"`), removed stray space in `47-B , DEPUTY`, and shifted B130 `5:15 PM -> 6:30 PM` (`Dark January evening`) to eliminate the 15-minute 3-course roast-chicken dinner impossibility.

### D. Season 3 Repairs (Beats 131–194)
- **Epistemic, Institutional & Causal Fixes**:
  - **B131 & B142**: Fixed the 1981 resignation causal/timeline paradox (Miriam urged Tessa to resign Oct 16, 1981 to keep her out of Halstead's sights, three weeks *before* Brenner's Danube drowning).
  - **B132 & B141**: Fixed institutional absurdity of Halstead calling `"Fairfax County clerk's office"` for a federal State Dept file -> `"your Alexandria office"` / `"Alexandria prosecutor's office"`, plus B141 `"suspended"` -> `"sidelined"`.
  - **B134, B138 & B160**: Grounded Rudenko's alias `Heinrich Krenn` in Margo's B134 introduction and grounded Pendelton's B160 RCMP border watch alert.
  - **B143**: Grounded Pendelton knowing `V-81-4096` is the unstamped blank (`underlining V-81-4096 as the unstamped blank`) and fixed `"mailed"` -> `"pointed ... to"`.
  - **B155 & B168**: Added Dr. Lindner's duplicate crimson-waxed extract in B155 to ground Tessa's B165–B166 custody; removed Tessa's premature `"Munich"` leak in B168; fixed Priority Flash cable carrying physical wax (`followed two days later by his diplomatic pouch`) and `"yesterday noon"` -> `"last Wednesday noon"` (Wed Mar 28).
  - **B178**: Resolved chronological paradox on Denise's dummy 8:05 AM motor-pool slip (`"wrote it Wednesday"` -> `"filed it Monday"`, matching Mon Apr 16 B171).
- **1984 Leap-Year, Transatlantic Flight, Clock & Gordon Pike Escape Suite**:
  - **B139, B140, B142, B144, B145, B146–B147, B152, B157, B160, B166, B175–B177, B187**: Fixed B139 `thirty minutes -> just over an hour ago`, B140 1984 anachronism `classified byte(s) -> sheet(s)`, leap-year 1984 countdowns (`48h -> 3.5 days` in B142, `24h -> 40 hours` in B144), B145 `Richmond -> Fairfax bank vault`, B146–B147 transatlantic arrival (`10 AM -> right after lunch / Friday afternoon`) + Hotel Sacher concierge idiom, B152 `4:35 -> 4:15 PM`, B157 `7:50 -> 7:32 PM`, B160 PI mid-flight Montreal routing phrasing, B166 `Geneva -> Zurich disbursement digits`, B175–B176 75-min alley arrest freeze & `oiled brass lock`, B177 7:45 AM van staging + ungrounded `$5,000`, and B187 `coffee cake -> poppy-seed cake`.
  - **B191–B194 (5-Fold Gordon Pike Escape Repair)**: Aligned Friday East Wing automated cross-audit ping to `2:00 PM` (B191–B193), reconciled Halloway's B192 4:30 PM discovery with Pike's 2:00 PM annex log-in, fixed `Rayburn commuter garage` (House) -> **`Senate underground garage`**, replaced impossible 3:00 PM DC->JFK Metroliner with the **`3:00 PM Eastern Air-Shuttle out of National`** (reaching JFK Gate 4 cleanly by 6:05 PM), replaced non-existent outbound `"Pan Am customs"` with `"Pan Am international check-in"`, fixed B193 weather `"rain-fresh"` -> `"freshly slit"`, and fixed B194 `"West Berlin Tempelhof"` -> **`"West Berlin Tegel"`** + JFK->DC long-distance `"single dime"` -> `"four quarters"`.

### E. Season 4 Repairs (Beats 195–258)
- **Structural, Chronological & Geography Fixes**:
  - **B209**: Split corrupted merged stage direction (`SC-Zero-One.Brandt melts calmly...`) out of Tessa's dialogue and removed the duplicated Brandt exit sentence.
  - **B229**: Reordered the Checkpoint Charlie exit turnstile chronologically BEFORE Tessa speaks with the East Berlin street newsvendor, and corrected `"three blocks"` -> `"ten minutes straight north"`.
  - **B230**: Repaired East Berlin geography collapse (Unter den Linden 38 vs Alexanderplatz/Cafe Moskau in 5 min -> `Friedrichstrasse tram stop` + `THIRTY-FIVE MINUTES LATER` matching B231 3:15 PM) and removed tobacconist Krause's epistemic leak (`"pretty Virginia shoes"` -> `"pretty Western shoes"`).
  - **B247**: Fixed **1984 Four-Power West Berlin aviation ban** (`yellow-and-blue Lufthansa 704` -> **`blue-and-white Pan Am 642`** IGS flight to Munich) and reconciled Dr. Heinrich Falk's status (`"open Heinrich's legal exit file"` -> `"finalize Heinrich's West German resettlement and family reunification"`).
  - **B251**: Fixed 1984 **numeric pager displaying text** (`449 - FREIGHT BAY B` -> **`449-02`**, numeric abort code for Freight Bay B).
- **Timezone, Flight, Clock, Age & Epistemic Fixes**:
  - **B197, B199–B201, B205, B210, B214, B216–B217, B219–B220, B223, B227, B234–B235, B238, B240, B243, B246, B250, B253–B256, B258**: Fixed B197 `pocket -> canvas bag`; shifted B199–B201 to `12:30 / 1:15 / 1:35 PM` (fixing transatlantic elapsed time + Clayallee gate-exit gap), fixed Ernst's age (`40 -> 24`, B201) & `Saturday morning`; removed Tessa's premature `250,000 DM` brokerage leak (B205); fixed B210 `"before sunrise"` -> `"before Monday"`, B214 `"damp Kurfurstendamm"` -> `"water-stained"`, B216/B217 day counts, B219 chauffeur name collision (`Dieter -> Karl`), B220 PI `"photograph"` -> `"description"`; shifted **B223 `11:30 AM -> 2:00 PM` Berlin** (resolving the 5:30 AM EDT vs 6:00 AM EDT cable signature paradox!) + replaced `SC-Zero-One barcodes` with `postage-meter stamps` (B223/B227); fixed B234 intra-beat `11 PM -> 10 PM Berlin`, B235 `26h -> 33h`, B238/B240 transatlantic sleep blunders, B240 PI Karlshorst code-phrase leak, Account `#44-908-CH` freeze dates (`Aug 4` -> `nearly two weeks` / `two weeks ago`, B240/B243/B246), B250 `16h -> 10h`, B253 Cafe Moskau Xerox hand custody, B254 `metadata -> exhibit file` & `Smolensk-Washington`, B255/B258 Fairfax distance (`20 mi south -> 7 mi west`), B256 `7:45 -> 7:31 PM` ringing-phone freeze + `Franziska` in PI + unzipped pouch, and **B258** (`Walter Ames` age `61 -> 64`, removed Duggan's Dulles-pouch & Halloway-safe omniscience leak, reconciled `B-84-9001`, added `AMES (CONT'D)`).

### F. Season 5 Repairs (Beats 259–320)
- **Epistemic Fog-of-War & Swiss Geography**:
  - **B262 & B288**: Removed Savchenko knowing `Walter Ames`'s name without ever learning it (`"that Washington buyer's people"` / `"Washington's buyer"`), plus fixed B262 doubled word (`Carson Street address`), postcard word-count slips, and B288 `twenty -> nineteen months` / `coded`.
  - **B267**: Removed Tessa's lateral-POV omniscience leak (`"found his grandfather's pocket watch"` -> `"found bare steel"`).
  - **B273**: Removed Tessa naming `Reel Seventy-One-M-Fourteen` before archivist Grogan supplies it (`"State's nineteen-seventy-one Montreal border reel"`).
  - **B277 & B279**: Fixed **Swiss geography blunder** (`Zurich banking house on Rue du Rhone` -> **`Geneva banking house on Rue du Rhone`** in both `beats.jsonl` and `world_state.json`), and fixed `fourteen -> thirteen years` since May 1971 (B277 & B304).
  - **B292 & B293**: Removed Tessa's M2 omniscience leak of **`Georgetown Inn Room 408`** (revealed only in lateral POV B290 and falsely attributed to Pavel Morozov; reframed around Morozov calling the Georgetown Inn and Dale's lobby check pinning Room 408), fixed Denise's car (`hatchback -> tan sedan`), PI cab count, and homophone typo **`shears -> sheers`**.
  - **B312**: Removed Morozov/Yelena's leak of Oksana's private Pittsburgh `"front-oven bakery keys"` phrasing and invented B286 message to Yelena.
- **Timezone, Solar, Clock, Geometry & Finale Polish**:
  - **B259, B265–B266, B269–B271, B275, B281, B283, B286–B287, B296, B298–B299, B301, B303, B310, B317, B319–B320**: Fixed B259 1984 anachronism (`port-of-entry scanners -> watch desks`); closed B265–B266 35-min Andrews ramp freeze (`6:45/7:20 -> 6:55/7:02 PM`); unified executive stay wording (`through -> until Tuesday October second`, B269–B271/B275); aligned B271 Suitland/Kincaid times (`11:00` / `1:00 PM`) with B273; aligned B281 `9:20 -> 9:18 AM` and B296 `9:32 -> 9:30 AM` + `nine -> ten hours`; fixed B283 `"Forty minutes to sunset"` -> `"Ninety minutes until Potomac Overlook"`; shifted B286 `6:40 -> 6:27 PM`, replaced pre-sunset stars with copper sunset/twilight, fixed alley-mouth widths (`6 ft / 7 ft`) vs `ten-foot walls`, and corrected Morozov's title (`security attache`); fixed B287 `"sunlit-warm"` -> `"lamp-warm"`; closed B298 `7:22 -> 7:31 PM` freeze + `"a -> an unmistakable"`; fixed B299 `twenty -> nineteen months` & `cream -> burgundy-waxed`; aligned B301 arraignment (`9:00 AM -> 11:30 AM` matching B305–B306); fixed **B303 Geneva CET->Washington EDT timezone math** (`"Four hours ago"` -> **`"Five and a half hours ago"`**); fixed B310 `"Ninety-four to zero"` -> `"Ninety-four pledged expulsion votes"`; replaced B317 pre-sunset 4:30 PM Nov 10 stars with `"an ordinary November sunset settling"`; and fixed B319->B320 open hatchback door becoming locked door (`B320` `5:45 -> 5:36 PM`).

---

## 4. Clean-Gold Bundle Artifacts

All immutable Clean-Gold artifacts are sealed under `/mnt/nvme/emobench/humaneness-long/longform-storytree/benchmarks/27_two_passports_elm_street/clean_gold/`:
- `clean_gold_story.txt` (`196,993` words | `~262,001` tokens | SHA-256 `7d2f320b1ba199d19e51e50bd0e72775312d26f9367a38a050e989cb4569435b`)
- `clean_gold_units.json` (`320` indexed beat units)
- `clean_gold_meta.json` (`audit_status: "CLEAN_GOLD_VERIFIED"`)
- `clean_gold_audit_report.md` (this report)
