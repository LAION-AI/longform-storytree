# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `08_odd_tuesday_in_moss_creek`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `08_odd_tuesday_in_moss_creek` (*Odd Tuesday in Moss Creek: Dryer Number Seven*)
- **Format / Cohort:** Strict Clean-PG 5-Season Interactive RPG Rollout (`rpg_batch1`), Standard Single-Ledger (`is_dual_ledger: false`)
- **Scope Audited:** 100% verbatim read of all **320 beats** across **Seasons 1–5** (`FULL_SCREENPLAY.fountain`, 15,351 lines, plus `beats.jsonl` and `world_state.json`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `edd98a4782caf37fa0231d0cf2e69d18f2283bd2016492694129c67a8133b5a7`
- **Clean-Gold Size:** `320` units | `167,369` total words (`131,575` visible screenplay words; avg `411.2`, min `361`, max `490` words/beat) | `~222,601` estimated tokens
- **Tier-1 Forensic Audit (`rpg_pipeline/forensic_audit.py`):** `hard_issues=0`, `warnings=0`, `em_dashes=0`, `perma_mentions=0`, `active_trigs=[]`, `expired_triggers=26`, word counts strictly within `[180, 800]`
- **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** `0` hits
- **Unintended Defects Found & Surgically Repaired:** **20 distinct defect groups** (`269` targeted narrative/continuity patches + `18` ISO timestamp fixes + `13` meta scene-title cleanups + `133` `[LATERAL]`/`[FAST-FORWARD]` player-action meta-tag cleanups + `1,256` raw markdown `**` tokens & `10` backticks stripped across `beats.jsonl`), followed by full `FULL_SCREENPLAY.fountain` re-export and Clean-Gold sealing.

---

## 2. Six-Axis Gate-0 Audit Assessment

| Gate-0 Axis | Post-Repair Verdict | Summary |
|---|---|---|
| **1. Epistemic Fog-of-War (M2)** | **PASS** | Verified information channels across all 320 beats. Repaired every premature knowledge leak: Ollie citing `"Soapstone Way"` (Beat 6) and Mr. Pendle's `"Nine-Hundred-Year-Old"` age 8 beats early (Beat 17); unsourced street addresses (Beats 19, 31); Dot & Pendle knowing `"Captain Whiskers"` before it is spoken aloud (Beat 33); Nana Margie calling Conductor #1 `"a mystery owl"` two weeks early (Beat 65); Engine Zero detecting Ollie's UV lamp (Beat 94); Shiver's Manual Rule 12 setup (Beat 107); Franny quoting Ticket #001's unread UV text (Beats 116–117); Octavie pronoun prematurity and Harbormaster's visitor-log/umbrella cues (Beats 142–143, 154); Ollie spoiling Stamp `#1,912` on Parcel Three two beats early (Beat 180); Ollie's false S4 callbacks (Beats 215–216); Franny predicting `11:12 PM` at `11:06 PM` (Beat 234); Barnaby knowing Penny's co-captaincy (Beat 240); Penny naming Principal Pepper (Beat 246); Barnaby naming Mount Moss-Creek & sparkle-chalk at midnight (Beat 248); and S5 unread-clause/radio order leaks (Beats 275, 277, 281, 284). |
| **2. Identity, Names, Ages, Kinship, Species & Titles** | **PASS** | Unified Franny's formal name (`Francis` -> `Frances`, Beats 6, 7, 8, 12, 20, 28), Dot's surname (`Bellows` -> `Callahan`, Beat 10), Mayor Harvey Plumb's first name (`Arthur` -> `Harvey`, Beat 250), Great-Grandpa Harold's initials & kinship (`H.M.` -> `H.H.` Beat 140; `Grandpa Harold` -> `Great-Grandpa Harold` Beat 259), and renamed Head Hermit-Clerk `Barnaby-Claws` -> `Ledger-Claws` (Beat 179). Restored **Courier Flurry** consistently as a clockwork snow-hare across Season 5 (fixing mid-season bird/wing mutation in Beats 201, 291, 295, 298, 312, 315, 319–320). Resolved **Arthur Pendle** calling himself his own 1901 ancestor (`Elder Arthur Pendle`, Beats 259–260, 267–268, 271), unified Margie & Dot's 1958 birth / age-11-in-1969 / age-68-in-2026 canon (Beats 10, 20, 35, 65, 74, 101, 261, 290), standardized Clerk Feather-Flip's pronouns (`he/his`, Beats 235, 246), clarified Clara Bell-Frost's 1919 Junior Keeper timeline (Beats 107, 118), distinguished Conductor Clementine Chime's 1969 subterranean loop from Conductor Hootwell's 1919 surface Express (Beat 273), and fixed minor diner/tower/wardrobe drifts. |
| **3. Timeline, Calendar, Countdowns & Physical Continuity** | **PASS** | Verified real 2026–2027 Gregorian calendar dates, Odd Tuesday biweekly cadence (#1 Jul 14 2026 through #15 Jan 26 2027, plus Feb 2–16 2027), and historical 1924/1969 weekdays (fixed `Feb 2, 1924` Saturday -> `Feb 5, 1924` Tuesday in Beat 234). Repaired Beat 10 (`15:15` -> `15:52`), Beat 14 (`last week` -> `two weeks ago`), Beat 21 (`17:06` -> `16:59` before 5:00 PM bell), Beat 51–52 (`22->21->17m`), Beat 71, Dec 15 curfew & Bell-Jar/6-min/squall countdowns (Beats 108–122 compressed cleanly before 7:00 PM Rule Two), Beat 128 (`quiet rainy January lasted all of twenty-two days` on Jan 12), Beats 136–138 (`three nights ago` after 14-day jump), Beats 132, 143–144, 163, 175, 183, 185–188, 190 (`4:56 PM` vs `4:52 PM Bell`), Beat 192 (`spring break` on Jan 29), Beat 196 (`48`->`49` yrs), Beat 199 (`3:25`->`3:30 PM`), Beats 229, 237, 239 (`18m`->`22m` early at 11:38 PM), Beats 245–246 (`Two-Minute`->`Four-Minute` Recess Permit). Eliminated all physical teleportations (Heidi-Bell Beat 119, Car Seven Cubby Four Beat 88, Mount Moss-Creek Beat 248, Aunt Dot Vault-to-Fog-Depot Beats 273–274/305, forgotten Storm-Dome/Gondola Beats 287–289) and Caleb's Beat 190 daylight contradiction for Keeper Agnes. |
| **4. Object Custody, Counts & Mystery-Rule Consistency** | **PASS** | Repaired Beat 13 snow-globe slot count (`one`->`two`), Beat 31 ticket jump (`87->94->97`), Beats 18–19 overdue barnacle book custody, Beats 34/44 colliding 1924 Ordinance sections, Beat 51 card/flight counts, Beat 80 Track Seals custody, Beat 87 emergency coupling hitch, Beat 98 Engine Zero's missing Stamps #1–#3 (fixing `2->5` jump), Beat 108 taffy flavor, Beat 116 Ticket #001 ski-runner discovery, Beat 127 dish-soap color (`pink`->`lemon`), Beat 162 Aunt Dot's phantom turnover, Beat 174 `16*115+5 = 1,845 != 1,912` bill math (`+67` overdue ledger-dust stamps = `1,912` exact), Beat 180 Harbormaster's forged watermark blur, Beat 188 cedar umbrella shaft, Beat 196 `CONSTELLATION` letter count (`14`->`13`), Beat 201 backwards spelling (`SRETTO-GOF`, `SREVONRUT ELPPA`), Beat 232 right barometer, Beat 234 cocoa temperature, Beat 242 gear count (`6`->`5`), Beat 246 kazoo material, Season 5's 180-degree **Bog-Berry Pie** rule reversal (Beats 262–320), Percy's **1969 paper tail-kite** mutating into a sketch (Beats 289–300), **Route Switches 2/3/4** color collisions (Beats 279, 289, 296), and false S5 callbacks (Penny's volcano Beat 300, Percy's elbow vs hip Beats 290/300). |
| **5. Emotional, Social & Strict Clean-PG Plausibility** | **PASS** | **100% Strict Clean-PG compliant** across all 320 beats (zero profanity, zero violence, zero inappropriate content). Grounded the 3-day Jan 27–29 underwater mission via Nana Margie's Pier 7 parental radio check-in (Beat 151) and Mayor Plumb's Civic Maritime Field-Study Days proclamation (Beat 167), and added a Mid-Winter Break nod for Tue Feb 16 morning (Beat 318). |
| **6. Zero-Tolerance Hygiene** | **PASS** | Zero em-dashes (`—`), zero en-dashes (`–`), zero `PERMA`, zero `F01..F48`, zero `extended_leakage_scan` hits. Replaced every diegetic meta-leak (`Season One..Five`, `SEASON 4 ACT 2/3`, `Act One/Two/Three`, `THREE WHOLE ACTS`, `CHUNK TWELVE`, `Grand Series Finale`, `Five-Season`, `Four-Season`, `Lateral`, `END OF SERIES`) across `clean_script`, `player_input`, and `scene_title`; removed all `120` `[LATERAL]`/`[FAST-FORWARD...]` player-action tags; stripped all `1,256` raw `**` bold markers and `10` backticks (`0` remaining). |

---

## 3. Unintended Defects Found & Surgically Repaired (20 Groups)

1. **D01 — Season 1 M2 Epistemic Fog-of-War Leaks** — *Beats 6, 17, 19, 31, 33*
   - Beat 6: Ollie accused Nana Margie of not blinking when Franny said `"One-Fourteen-and-a-Half Soapstone Way"` although Franny only slid the `'114 1/2'` button; repaired to `"when Franny slid a One-Fourteen-and-a-Half button across your counter!"`.
   - Beat 17: Ollie called Mr. Pendle `"Nine-Hundred-Year-Old Tricksters"` 8 beats before Pendle first revealed his age in Beat 25; repaired to `"Button-Coated Clock-Menders"`.
   - Beats 19 & 31: Grounded Ollie's Door #5 address (`reading right off that brass arch plaque`) and Benny's Door #8 address (`Dot just called out Five-Sixteen and a Half Lantern Midway!`).
   - Beat 33: Dot and Mr. Pendle called the lead otter `"Captain Whiskers"` before anyone said the name aloud (Barnaby invented it in Beat 27 in their absence); had Franny shout `"go get it, Captain Whiskers!"` first in Beat 33.

2. **D02 — Season 2 M2 Epistemic Fog-of-War Leaks** — *Beats 65, 94, 107, 116–117*
   - Beat 65: Nana Margie called Conductor #1 `"a mystery owl or railroad conductor"` two weeks before anyone learned Conductor #1 is an owl (Beat 68); trimmed to `"a mystery railroad conductor?"`.
   - Beat 94: Added Engine Zero's brass quartz-sensor detection channel for Ollie's UV pocket-lamp.
   - Beat 107: Added an explicit beat of Ollie flipping open Brakeman Shiver's 1919 Manual before Franny cites Rule Twelve in Beat 108.
   - Beat 116 -> 117: Had Ollie read `'1918 LANTERN PARADE, TICKET NUMBER ONE'` aloud in Beat 116 so Franny does not quote unread microscopic text at the top of Beat 117.

3. **D03 — Season 3 M2 Epistemic Fog-of-War Leaks** — *Beats 142, 143, 154, 180*
   - Beat 180 (smoking-gun M2 leak): Ollie already knew `"AND Stamp #1,912 on Parcel Three!"` two beats before Chief Inspector Stamp-Shell revealed Parcel Three's flap stamp in Beat 182; repaired to `"AND we're somehow ONE mystery stamp short of 1,912!"`.
   - Beats 142, 143, 154: Kept Octavie's pronoun neutral (`They're`) in Beat 142 until the visored Harbormaster speaks in Beat 143; grounded the Harbormaster knowing Franny's name via Octavie's visitor log (Beat 143) and Harold's kinship via Harold's 1904 umbrella in Margie's hand (Beat 154).

4. **D04 — Season 4 M2 Epistemic Leaks, False Callbacks & Future-Timestamp Bleed** — *Beats 215, 216, 234, 240, 246, 248–249*
   - Beat 248 (M2 leak + physical teleportation): At 12:00 AM Deputy Barnaby reported `"Mount Moss-Creek didn't spill one speck of sparkle-chalk"` while Mount Moss-Creek was still atop Pine-Ridge in the Rain-Catcher Pavilion and Barnaby had never learned its name/contents; repaired to `"Ollie's clay volcano didn't spill one speck of baking soda"` and added Penny's dawn-fetch bridge in Beat 249.
   - Beat 246: 1924 Skipper Penny named `"Principal Prudence Pepper"` before ever hearing her name; repaired to `"your school principal"`.
   - Beat 240: Deputy Barnaby addressed `"Ollie and Penny"` as Table Seven partners without being told; repaired to `"Ollie"`.
   - Beat 234 (`11:06 PM`): Franny prematurely named `"11:12 PM FAKE-SUNRISE COCOA MIRACLE"` (next-beat timestamp bleed); repaired to `"MIDNIGHT FAKE-SUNRISE COCOA MIRACLE"`.
   - Beats 215 & 216: Fixed Ollie's false attributions to Janitor Gus (`Professor Spindle's 1924 Moss Creek Almanac`) and to Spindle recognizing the Sky-Prankster's handwriting.

5. **D05 — Season 5 M2 Epistemic Ordering Leaks** — *Beats 275, 277, 281, 284*
   - Beat 275: Aligned Orville's park-bench radio reply so it continues the report Franny just acknowledged rather than delivering it afterward.
   - Beats 277 & 281: Added explicit observable reading cues (`as Stamp-Shell squints through his monocle and reads Sub-Clause 4-B aloud`; `as Ollie adjusts his glasses and reads the tiny marine footnote on Form 88-Z aloud`) immediately before Franny reacts to the fine print.
   - Beat 284: Added `"Got Ollie's radio-chime on your climb up"` so Orville knows about the submarine train and four underwater brooms via an observable channel.

6. **D06 — Canonical Name & Spelling Fixes** — *Beats 6, 7, 8, 10, 12, 20, 28, 250*
   - Unified Franny's formal name from masculine `Francis` -> `Frances` across all 8 occurrences (Beats 6, 7, 8, 12, 20, 28).
   - Unified Dot's surname in Beat 10 from `Dorothy 'Dot' Bellows` -> `Dorothy 'Dot' Callahan` (matching all 12 later occurrences across Beats 34–74).
   - Repaired Beat 250 where Nana Margie accidentally called **Mayor Harvey Plumb** `"Arthur!"` (Mr. Pendle's first name) -> `"Harvey!"`.

7. **D07 — Courier Flurry's Mid-Season-5 Species Mutation (Snow-Hare -> Flying Bird)** — *Beats 201, 291, 295, 298, 312, 315, 319, 320*
   - Introduced in Beat 80 as a 2-foot silver **clockwork snow-hare** (ears, snowy paws, fluffy tail, Snow-Hare Deputy License; confirmed through Beat 282), Courier Flurry abruptly mutated into a winged bird in Beats 291–320 (`Best tiny bird hammock`, `shiny wings`, `wing-flick`, `wingtip`). Restored consistent snow-hare anatomy throughout (`riding gamely on Hoot-Puff's back`, `hopping neatly`, `tiny snow-hare hammock`, `wing-and-spring power`, `bouncing joyfully along the pier rail`, arriving on a `gleaming 1924 paper sky-glider`, `crisp snowy paw-flick`, `saluting with one snowy paw`, plus Beat 201 `bounces joyful figure-eights atop Pip's cloud-puff`).

8. **D08 — Mr. Pendle (`Arthur Pendle`) Calling Himself His Own 1901 Ancestor** — *Beats 259, 260, 267, 268, 271*
   - Season 2 canon establishes Mr. Pendle's own name as **Arthur Pendle** (Beats 68, 75, 86, 88, 91), yet Season 5 had him refer to `"my ancestor Arthur Pendle"` (1901 Founder) and attribute 1969 boilers/locks to that same 1901 ancestor. Distinguished the 1901 Founder cleanly as **`Elder Arthur Pendle`** (his great-uncle) and the 1969 hardware as the **Pendle workshop / family 1969 boilers & lock tumblers**.

9. **D09 — Nana Margie & Dot's 1958 Birth / 1969 Age & Career Alignment** — *Beats 10, 20, 35, 65, 74, 101, 261, 285, 290*
   - Reconciled all 5 seasons around Nana Margie's exact established birth year (~1958: age 8 hopscotch in 1966 [Beat 243], age 11 / 5th grade in July 1969 [Beats 22, 254], age 16 marching band in 1974 [Beat 200], age 68 in 2026–2027 [Beats 6, 132]): fixed Beat 10 (`two teenage girls` -> `two eleven-year-old girls` + `junior postal apprentice`), Beat 20 (`Fifty-seven` -> `Fifty-eight` years since 1968), Beat 35 (clarified 57 missed summers catching up warmly around Dot), Beat 65 (`thirty-eight` -> `forty winters`), Beat 74 (`fifty-seven` -> `over sixty years of best friendship`), Beat 101 (`plenty of strange postal rescues since 1969`), Beat 261 (`twelve` -> `eleven` in 1969), Beat 285 (Percy `nine and ten` in 1969), and Beat 290 (`Over forty years`).

10. **D10 — Secondary Identity, Pronoun, Kinship, Backstory & Visual Drifts** — *Beats 6, 18, 25, 33, 107, 118, 134, 139, 140, 179, 187, 188, 212, 231, 235, 246, 255, 259, 273*
    - Fixed Great-Grandpa Harold's initials (`'H.M. 1904'` -> `'H.H. 1904'`, Beat 140, aligning with `"Halvorsen postal umbrellas"` in Beat 169) and kinship (`Grandpa Harold` -> `Great-Grandpa Harold`, Beat 259).
    - Renamed Beat 179 Head Hermit-Clerk `Barnaby-Claws` -> `Ledger-Claws` (collision with Deputy Barnaby & Barnacle-Bob).
    - Standardized Clerk Feather-Flip's pronouns to `he/his` (Beats 235, 246).
    - Clarified Clara Bell-Frost's 1918–1919 Junior Seasonal Keeper aging inside the Winter Fold (Beats 107, 118), Mr. Pendle's 1912 Maritime Orientation emblem backstory (Beats 134, 139), and Conductor Clementine Chime's 1969 subterranean loop vs Conductor Hootwell's 1919 surface Northern Pacific Express (Beat 273).
    - Repaired `Cedar Spoon Diner` (Beats 212, 231), `Sky-Tower One` (Beat 255), Mr. Inkcap's `purple` arms (Beat 33), Pendle's `bowler hat` (Beat 25) and `moss-green` button (Beat 6), Barnaby's `parade boots` (Beats 179, 188), Pincharelli's `thimble-hatted` choir (Beat 187), and the 1969 mailbag-and-whistle argument (Beat 18).

11. **D11 — Calendar, Clock & Countdown Arithmetic Repairs** — *Beats 10, 14, 21, 26, 51–52, 71, 108–122, 128, 132, 136–138, 143–144, 163, 175, 183, 185–188, 190, 192, 196, 199, 229, 234, 237, 239–240, 245–246*
    - **Hard timestamp fixes:** Beat 10 (`15:15`->`15:52` before `3:58 PM`), Beat 21 (`17:06`->`16:59` before 5:00 PM bell), Beats 108–122 (compressed Dec 15 timestamps to `17:50`–`18:50` so Beat 108 falls inside Beat 107's 6-minute freeze clock, Beats 113–120 obey the 45-min Bell-Jar / 15-min boilers / 4-min squall countdowns, AND the crew finishes before Express Rule Two's 7:00 PM curfew!), Beat 199 (`15:25`->`15:30` matching Beat 198's `3:30 PM SHARP`).
    - **Calendar & year-math fixes:** Beat 14 (`last week`->`two weeks ago`), Beat 128 on Jan 12 (`quiet rainy January lasted all of twenty-two days` -> `quiet post-Solstice break lasted all of twenty-two days`), Beats 136–138 (`three nights ago` / `three-day` -> `over two weeks ago` / `seventeen-day` across the Jan 12->26 jump), Beat 183 (`April`->`March of 1912`), Beat 192 on Jan 29 (`spring break`->`January weekend`), Beat 196 (`48`->`49` years since 1978), Beat 234 (`FEB 2 1924` Saturday -> `FEB 5 1924` real Tuesday!).
    - **Countdown fixes:** Beat 26 title, Beats 51–52 (`22->21->17m`), Beat 71 (`5m` & `4:35`), Beat 132 (`13m`->`15m`), Beats 143–144 (`71h`->`just over 70h`), Beat 163, Beat 175, Beats 185–188 (aligned hoist/transit minute counts), Beat 190 (`4:56 PM` echo of `4:52 PM` Bell), Beat 229 (`60s`->`10m` / `6m` matching Beat 230), Beat 237 (`next cycle`), Beats 239–240 (`18m`->`22m` early at 11:38 PM), and Beats 245–246 (`Two-Minute`->`Four-Minute` Recess Permit so Beat 247 at 11:59 PM is inside the permit!).

12. **D12 — Physical Teleportation, Spatial Slips & Forgotten Storm-Dome Repairs** — *Beats 88, 114, 116, 119, 121, 123, 168, 185, 190, 240, 248, 273–274, 287–288, 305*
    - **Heidi-Bell teleportation (Beat 119):** Fixed Old Brass-Bells' radio report so Mr. Inkcap harmonizes Moss Creek's harbor horn *over the radio with Heidi-Bell's alpine chimes* (while Heidi-Bell stays physically at Lantern Point). Re-included vanished **Stationmaster Margeaux** across Beats 114, 116, 119, 121, 123, invoked the **Folded Aurora Shortcut** for the sister-towns' rapid arrival (Beat 114), and clarified Foghorn Bend's shadows step out voluntarily on a festive double-bell tap.
    - **Keeper Agnes daylight contradiction (Beat 190):** Replaced Caleb's `"back in daylight for the first time in a century!"` (after Agnes already visited Pier 7 in daylight on Jan 27 & Jan 28) with `"back on Pier Seven to stay!"`.
    - **Aunt Dot Vault <-> 1904 Fog Depot teleportation (Beats 273–274, 305):** Bridged Dot's exit & return cleanly via **Arch One's pedestrian pneumatic shortcut**.
    - **Forgotten Beige Storm-Dome & Gondola plan (Beats 287–288 -> 289):** Aligned Beats 287–288 so the Storm-Dome seals **Zones Three and Four ahead** (and locks the Vault's Upper Route Gauges, leaving Switch Three operational) and Penny/Hoot-Puff route straight to Platform 1969's vertical **1924 Sky-Rails** into Beat 289.
    - Fixed Beat 88 Car Seven's Cubby Four inside downtown Depot, Beat 168 eastern trench loop order, Beat 185 Board Amnesty Protocol reason for the 28-hour letter-tagging wait, and Beats 240/248 Sky-Tower One's `three redwood-crown stilts`.

13. **D13 — Season 1 Counts, Book Custody & Ordinance Consistency** — *Beats 13, 18–19, 31, 34, 44, 51*
    - Fixed Beat 13 snow-globe slot count (`one`->`two quiet slots more` so Beat 15 fills Slot #11), Beat 31 raffle counter (`94 / 100` -> `97 / 100`), Beats 18–19 second overdue barnacle book custody vs Beat 2, Beats 34 & 44 colliding 1924 Ordinance sections (`Section Nine-C` & `Section Eight-B` outside Beat 21's verbatim `4-A..7-C`), and Beat 51 index-card numbers & `FLIGHTS ONE THROUGH TEN` / `Flight Eleven` (matching all 11 mapped doors).

14. **D14 — Season 2 Stamp Count Jump, Track Seals, Coupling Hitch & Soap Color** — *Beats 80, 87, 98, 108, 116, 127*
    - **Engine Zero's 2 -> 5 Stamp Jump (Beat 98):** Added Flurry's report that Engine Zero visited Towns #1–#3 (Margeaux, Pine-Patch, Nutmeg) during the 14-day break, bringing its 1919 Ledger cleanly to **4 of 7** before Salt-Taffy Bluff becomes Page 5 in Beat 103.
    - Fixed Beat 80 Track Seals custody (`already woke the mountain switch`), Beat 87 3-spike emergency coupling hitch, Beat 108 `peanut-butter sea-salt taffy`, Beat 116 Grommet finding Ticket #001 wedged under the cabinet's dented ski-runner, and Beat 127 `pink` -> `lemon` dish-soap.

15. **D15 — Season 3 Postage Bill Math, Phantom Turnover, Watermark & Umbrella Shaft** — *Beats 162, 174, 180, 188*
    - **Postage Bill Arithmetic (Beat 174):** `16 × 115 + 5 = 1,845` was 67 stamps short of `1,912`; repaired to explicit `1,840 + 67 overdue ledger-dust stamps + 5 crease surcharge = 1,912` exact!
    - Fixed Beat 162 Aunt Dot waving a phantom apple turnover (`waterproof peanut-butter cracker sleeve`), Beat 180 Caleb's genuine receipt carrying the Harbormaster's forged `"upside-down anchor"` (`1912 Kelp-Board anchor watermark`), and Beat 188 Harold's `brass-reinforced cedar umbrella shaft`.

16. **D16 — Season 4 Letter Count, Backwards Spelling, Barometer, Cocoa, Gears & Kazoo** — *Beats 196, 201, 232, 234, 242, 246, 253*
    - Fixed Beat 196 `C-O-N-S-T-E-L-L-A-T-I-O-N` (`Fourteen`->`Thirteen letters`), Beat 201 backwards spellings (`SRETTO-GOLF`->`SRETTO-GOF` & `ELPPA SREVONRUT`->`SREVONRUT ELPPA`), Beat 232 right barometer (`Chilly Mountain Squall` before B235 heating climb), Beat 234 `piping-hot cinnamon cocoa`, Beat 242 `five spinning brass gears` (matching B243/B245), Beat 246 `neon-yellow kazoo`, and Beat 253 `Never once before today`.

17. **D17 — Season 5 Bog-Berry Pie 180° Reversal, Tail-Kite Mutation, Switch Colors & Callbacks** — *Beats 262, 266, 269, 272–275, 279, 285, 289–290, 295–296, 299–300, 304, 313–314, 317, 320*
    - **Bog-Berry Pie Rule (14 edits across Beats 262–320):** Reconciled Season 5's anti-Beige hero pies & Jamboree dessert with Seasons 1–2's sleepy-glaze rule as **`glaze-free / wild blueberry pie`**, updating Barnaby's Beat 314 line (`Mrs. Krantz kept the sleepy bog-berry glaze retired for good`).
    - **Percy's 1969 Paper Tail-Kite (Beats 289, 295, 299, 300):** Restored from mutated `"kite-sketch / kite drawing"` back to **`taped-up / mended 1969 paper tail-kite`**.
    - **Route Switches 2/3/4 (Beats 279, 289, 296):** Unified Switch 2 -> `Turquoise Switch Two`, Switch 3 -> `Star-Gold Switch Three`, Switch 4 -> `Crimson-Silver Switch Four` (fixing 3x `"Emerald Switch"` collision).
    - Fixed Beat 266 `"A rippling ripple"` -> `"A shimmering ripple"`, Beats 272 & 274 `"Route Five"` -> `"Route Four"`, Beat 285 shoelace+pie-wrapper alignment, Beats 290 & 300 Percy's `"left elbow"` dodging sixty mice & Pip (matching Beat 287), Beat 300 Penny's 1924 volcano blooper (fixing contradiction with S4's `"zero spills"`), and Beat 304 `Master Tuesday Mainspring`.

18. **D18 — Social & Guardian Grounding (Strict Clean-PG Verified)** — *Beats 151, 167, 318*
    - Added Nana Margie's Pier 7 parental radio check-in (Beat 151), Mayor Plumb's Civic Maritime Field-Study Days proclamation (Beat 167), and a Mid-Winter Break nod on Tue Feb 16 (Beat 318).

19. **D19 — Zero-Tolerance Meta-Leakage Cleanup Across All 320 Beats** — *`clean_script`, `player_input`, `scene_title`*
    - Replaced every in-world `Season One..Five`, `SEASON 4 ACT 2/3`, `Act One/Two/Three`, `THREE WHOLE ACTS`, `CHUNK TWELVE`, `Grand Series Finale`, `Five-Season`, `Four-Season`, `Lateral`, and `**END OF SERIES.**` leak with diegetic Moss Creek phrasing.
    - Cleaned all 13 meta `scene_title` values and stripped all `120` `[LATERAL]` / `[FAST-FORWARD...]` tags & meta-gaming openers from `player_input` (`133` player-action cleanups total).

20. **D20 — Raw Markdown (`**` & Backticks) Removal & Full Re-Export** — *129 script beats + 21 player-input beats*
    - Stripped all `1,256` raw `**` bold tokens and `10` backticks cleanly from `clean_script`, `beat_json.screenplay_beat.script`, and `player_input`, recomputed `visible_words` / `total_words_with_notes`, re-exported `FULL_SCREENPLAY.fountain` via `rpg_pipeline.rollout_runner.export_human_screenplay`, and verified `0` hits across `forensic_audit.py` and `extended_leakage_scan`.

---

## 4. Long-Range Continuity Triumphs Verified Verbatim (Beat 1 -> Beat 320)

- **Exact Multi-Season Odd Tuesday Calendar (`2026-07-14` -> `2027-02-16`):** Every single Odd Tuesday (#1 Jul 14 through #15 Jan 26, plus Feb 2, Feb 9, Feb 16 2027), every `+3 day` Friday postcard, Winter Solstice Monday Dec 21, 2026, historical Tuesday Oct 14, 1969, and corrected Tuesday Feb 5, 1924 align strictly to the real Gregorian calendar.
- **Exact Seaweed-Postage Amnesty Accounting (`1,912 / 1,912`):** Parcel One (`+400`) + Parcel Two (`+400`) + Moss Creek Town Stamps (`+211`) + Parcel Three (`+400`) + Stamp `#1,912` (`+1`) + *S.S. The Puffin* 1912 Ferry Bell (`+500`) = **`1,912 / 1,912`** exact, now matched dollar-for-stamp by Stamp-Shell's repaired Beat 174 formula (`16 × 115 + 67 + 5 = 1,912`).
- **Exact Season 5 48-Hour / 90-Minute Countdown (Beats 288–313):** Every single checkpoint from `48:00:00` (Sun Feb 7 16:00) through `47h 52m`, `46h 58m`, `30h 00m`, `1h 48m`, `99m`, `90m`, `78m`, `66m`, `54m`, `42m`, `31m`, `20m`, `10m`, `2m`, and `0:00` (Tue Feb 9 16:00) matches beat ISO timestamps to the exact minute.
- **Full Five-Season Found-Family Arc:** Franny (12), Ollie (10), Nana Margie (68), Aunt Dot Callahan, Deputy Barnaby, Mr. Arthur Pendle (redeemed from Sideways collector to Depot Co-Assistant), Clara Bell-Frost, Keeper Agnes Tidewell, Chief Inspector Stamp-Shell, Professor Orville Spindle, Skipper Penny Spindle (12), and reformed Harbor Kite-Master Percival P. Plummet form a warm, coherent, 100% Strict Clean-PG ensemble from Dryer Number Seven to Pier 7.
