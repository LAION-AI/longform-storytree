# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `w54_dead_air_ohio_1983`

- **Series Title:** Dead Air, Ohio (1983)
- **Story ID:** `w54_dead_air_ohio_1983`
- **Units Audited:** `ep-01.fountain` through `ep-10.fountain` (all 10 episodes, 100% full-text line-by-line read)
- **Post-Repair Word Count:** 89,946 words (119,628 estimated tokens)
- **Clean-Gold SHA-256:** `43d43f55909f897c8c4e500d538acec0b13aa3b2454df1ee1c3ddb2e5335760b`
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Extended Leakage Scan:** `[]` (0 findings; zero `—`/`–`, zero `PERMA`, zero `**` markdown bolding, zero `#`/`##` markdown headers, zero `Episode`/`Scene`/`F01..F48`/JSON meta-leakage)

---

## Executive Summary

A full line-by-line Gate-0 plausibility and continuity audit across all 10 episodes of `w54_dead_air_ohio_1983` identified and surgically repaired **46 distinct continuity, epistemic (M2), calendar/timeline, 1983 technical/physical, quantitative, character-identity, and hygiene defects** across `ep-01.fountain`–`ep-10.fountain`. Every repair was executed directly in the source Fountain scripts with zero stylistic seam artifacts, preserving all multi-season hooks (`h54_01`, `h54_02`, `h54_03`) and character arcs.

---

## Axis 1: M2 Epistemic Fog-of-War Repairs

1. **Ep 4 -> Ep 5 Seam (Aunt Ruthie's Unplugged TV):** In Ep 4 Act 3, Darius telephoned Becca at 2:12 AM to tell her Aunt Ruthie bumped her console dial to 59 and the unplugged tube stayed lit for five seconds. In Ep 5, Becca originally reacted as if hearing this for the first time ("Why did you not call me?") and Darius denied calling. Repaired Ep 5 so Becca explicitly confirms Darius's 2:00 AM phone call while Simon reacts to the news.
2. **Ep 5 -> Ep 7 Seam (Cleveland Monitoring Station):** In Ep 5, Becca informed Darius and Simon that a federal ground-wave monitoring station in Cleveland detected the Brampton anomaly. In Ep 7 Act 2, Becca originally asked Walter "What's in Cleveland?" Repaired Ep 7 so Becca immediately recognizes Cleveland as the federal monitoring station from the wire.
3. **Ep 3 -> Ep 4 Seam (Gail Watching Channel 59):** In Ep 3 (Nov 18 afternoon), Gail explicitly told Walter she had never watched Channel 59 at 2:14 AM. In Ep 4 (Nov 20 12:40 AM), she originally claimed she watched Kenny on a weather map "two nights ago, after the bowling-alley call" (which was before her Ep 3 conversation and during her shift). Repaired Ep 4 to "Last night" (Nov 19, 2:14 AM), after her Ep 3 talk with Walter, with Merle covering an hour on the board.
4. **Ep 8 -> Ep 9 Seam (1976 Culvert Flare Knowledge & Causal Contradiction):** In Ep 8 Act 4 (night before Walter watches Darius's 1976 culvert VHS tape in Ep 9 Act 1), Walter originally accused Hess of dropping a flare down the storm drain (which Walter could not know yet), while in Ep 9 Act 1 Walter denied anyone returned in 1976 (contradicting Hess's Ep 8 admission). Repaired Ep 8 so Walter reacts only to Hess's admission of an unscheduled 1976 acoustic baseline check at the unlocked culvert (without mentioning the flare), and repaired Ep 9 Act 1 so Walter reconciles Hess's admission with the `G.L.A.S. ACOUSTIC REF 04` flare shown on Darius's 1976 VHS tape.
5. **Ep 8 Act 4 (Hess Knowing About the Secret VHS Cassette):** Hess originally asked Walter about teens "running around Main Street with a borrowed videocassette" on Day 1 despite having no access to that secret. Repaired to "with rooftop antennas and stolen county maps" (publicly observable rooftop Yagi + town gossip).
6. **Ep 9 Act 1 (Darius's Overexposure Recall):** Darius originally recalled Becca cracking the Rialto hallway door with an overhead floodlight during Ep 6's booth playback (an event that never occurred in Ep 6). Aligned to what actually happened in Ep 6 (closed dark booth pulling 18 degrees) and Ep 8 (dim Rialto lobby with dark candy-counter glass).
7. **Ep 9 Act 2 (Simon Knowing About Hydrophones):** Simon originally stated Hess's crew "dropped hydrophones" (a detail only spoken privately by Hess and Hale in Ep 9 Cold Open). Repaired to "lowered probes... running directional phase-arrays" based on Walter's direct report.
8. **Ep 9 Act 2 (Gail's Knowledge of Hess's 2:14 Firing):** Becca originally claimed Gail "doesn't know he's firing the diesel bank at two-fourteen," even though Gail was present in Walter's kitchen in Ep 9 Act 1 when Walter and Darius stated exactly that. Repaired Becca's line to reflect Gail's belief she can talk Ray down before Hess fires at 2:14.
9. **Ep 10 Epilogue (Audio Spool Contents):** Gail originally claimed her quarter-inch audio spools contained "the nineteen sixty-three survey notes" (paper maps, not audio). Repaired to distinguish the audio spools ("every fifty-nine-cycle timestamp, every blackout call") from Arthur Lindholm's 1963 paper survey map and Walter's blueprints.

---

## Axis 2: 1983 Calendar, Technology & Physical Continuity Repairs

10. **Real November 1983 Calendar & Weekday Alignment (Ep 1–10):**
    - Verified real 1983 calendar (Mon Nov 14, Tue Nov 15, Wed Nov 16, Thu Nov 17, Fri Nov 18, Sat Nov 19, Sun Nov 20, Mon Nov 21, Wed Nov 23, Thu Nov 24 Thanksgiving, Sun Nov 27, Tue Nov 29, Wed Nov 30, Wed Dec 21).
    - **Ep 1:** Fixed the 48-hour vs. 60-hour math mismatch (Mon Nov 14, 2:14 AM broadcast -> Wed Nov 16, 2:14 PM granary rescue = two calendar days shifted to daylight work shift), corrected Darius/Simon calling Mon 2:14 AM "last night"/"Tuesday morning" on Tue Nov 15, and fixed Ray saying "Tuesday" on Tuesday night ("this morning").
    - **Ep 2–3:** Aligned Ep 2's 2:15 PM rescue reference (was "three o'clock"), fixed Ep 3's Fri Nov 18 / Sat Nov 19 scenes threatening a "Friday noon" tower teardown to **"Monday noon"** (Nov 21), fixed Ep 3's "two-fifteen Tuesday morning" bowling-alley call references to **"two-fifteen this morning"** (Fri Nov 18, 2:14 AM), fixed Ep 3's `(HOUR 36)`/`twelve hours left` on Friday afternoon to `(FRIDAY AFTERNOON)`/`twenty-four hours left`, fixed `(HOUR 48)` to `(SATURDAY TWILIGHT)`, and fixed Becca saying Dale warned her "an hour ago" on Saturday twilight to **"yesterday"**.
    - **Ep 4–6:** Aligned Ep 4's relative day counts ("two nights ago", "three days ago", "on Thursday"), Ep 5's `Thursdays` -> `Sundays` (Sun Nov 20), Ep 6's `Yesterday` -> `Two days ago`/`Three mornings ago`, and Ep 8's `NOV 1-24 MASTER` -> `NOV 1-27 MASTER` (matching Sunday Nov 27 St. Jude's noon church and Ray setting the union-hall watch for Tuesday night Nov 29 -> Wed Nov 30, 2:14 AM).
    - **Ep 9–10:** Aligned Ep 9's liquidation board vote from "in five days" to **"Friday. Three days"** (Tue Nov 29 -> Fri Dec 2, matching Ep 8), Ep 10's "Tuesday's ladder" to **"last week's ladder"**, and Ep 10 epilogue's union vote from "last night" to **"last week"** (matching Ep 4's Dec 15 vote against Dec 21).
11. **1983 NTSC Broadcast Engineering Accuracy (Ep 10):** Fixed Hale's erroneous Channel 59 visual carrier frequency (`five hundred thirty-nine megacycles` = Channel 25) to the true US NTSC UHF Channel 59 visual carrier (**`seven hundred forty-one point two five megahertz`**), matching Ep 1–3.
12. **1983 Mechanical Accuracy — Diesel Generator (Ep 6–7):** Replaced `pull the spark plugs` on Walter's diesel generator (diesels are compression-ignition and have no spark plugs) with **`clean the glow plug`**, and aligned its rating from an impossible 90-pound `twelve-kilowatt` unit to a realistic 90-pound **`three-kilowatt`** portable diesel generator.
13. **Tower Height, Wattage, Yagi Elements & Compass Bearing (Ep 1–3):** Standardized WBRP's tower height to **`two-hundred-foot`** (fixing Ep 2 `hundred-foot` and Ep 3 `three-hundred-foot`), broadcast wattage to **`fifty-kilowatt`** (fixing Ep 2 `twenty-kilowatt`), Simon's Yagi to **`eight-element`** (fixing Ep 2 `four-element`), compass bearing to **`northeast`** (fixing Ep 2 `dead east`), and Walter's street to **`Cedar Street`** (fixing Ep 2 `Elm Street`).
14. **Switchboard Trunk 14 Identity Collision (Ep 1–4):** Preserved `TRUNK 14` exclusively as the disconnected Route 19 Milepost 11 wayside booth (fixing Ep 2's `UNASSIGNED COAXIAL LOOP` label), reassigned Simon's active Old Quarry Junction payphone in Ep 3 to **`TRUNK 9`**, and reassigned Becca's active Route 19 Milepost 6 Esso payphone in Ep 4 to **`TRUNK 11`**.
15. **Vehicle & Tire Continuity (Ep 2–4):** Aligned Simon's dad's station wagon in Ep 2 from `studded snows` / `till Sunday morning` to **`snow chains in the trunk`** / **`after four-thirty for the hospital linen run`** (matching Ep 3's bald rear tire and 4:30 PM deadline), noted Simon returned the spare key before dawn in Ep 3, and repaired Ep 4's vehicle after the quarry from `blue station wagon` / `your uncle's garage loaner` to **`Aunt Ruthie's dark four-door sedan`** (matching Ep 3 Act 4).
16. **Ep 4 -> Ep 5 Shaft Climb Seam:** Aligned Ep 5 Cold Open and Act 1 to Ep 4 Act 4 (`Ninety feet down` instead of `Thirty feet down`; flashlight already dropped below in water; exact Ep 4 Gail echo quote `"Brampton County Dispatch. Slow your breathing down, Walter. Nobody climbs down that hatch alone."`).
17. **Ep 6 -> Ep 7 Seam & Gene Barto Blizzard Survival Time:** Aligned Ep 7 Cold Open & Act 1 to Ep 6 Act 3 (two kerosene heaters running; Gene bolts **barefoot** in flannel + green quilted vest liner; **Ray** pulls the black cord and grabs Gene's shirttail; Clara wears a thin housedress and has been gone three years). Crucially repaired Ep 7 Act 4's impossible 4.5-hour barefoot blizzard survival (`2:15 AM` -> `6:48 AM` while claiming `forty minutes`): Gene is now rescued at **`3:05 AM`** (`fifty minutes barefoot`), followed by a clean **`DAWN (6:48 AM)`** transition when Norman Hess's federal sedans arrive at the end of Gail's shift (matching Ep 8's timeline).
18. **Ep 9 -> Ep 10 Seam (Glass Implosion, Parka, Tower Beacon & 59-Cycle Chorus):** Standardized Simon's jacket in Ep 9 to **`hooded green parka`** (was `corduroy jacket`), extended Ep 9's glass implosion to both the snack-bar partition and front foyer window (matching Ep 10's shattered sidewalk glass), clarified Ep 9's crimson tower beacon is powered **`under Hess's diesel load`**, and corrected Ep 10's union-hall anomaly hum from `sixty-cycle` to **`fifty-nine-cycle`**.

---

## Axis 3: Object Custody & Quantitative Accounting Repairs

19. **Copper Scrap Math (Ep 6):** Repaired `forty pounds` at `forty-eight cents a pound` (= $19.20, contradicting `$212`) to **`four hundred pounds`** (eight 50-lb solid industrial busbars hauled in steady trips) at **`fifty-three cents a pound`** (`400 x $0.53 = $212.00` exact).
20. **County Road 7 Mile Marker & Commercial Name (Ep 5 -> Ep 6):** Standardized Ep 5's `MILE 7` to **`MILE 14`** (matching Ep 6) and aligned Ep 6's commercial name to **`Miller's Discount Tire out on County Road Seven, place closed years ago`** (matching Ep 5).
21. **Walter Krol's 1964 Age, Arrival Year & Contract Date (Ep 3, 4, 7, 8, 9):** Standardized Walter's 1964 age to **`thirty-nine`** (`58 - 19 = 39`, fixing `twenty-nine` in Ep 7 and Ep 8), arrival offset in Ep 8 to **`Three years off a freighter`** (`1964 - 3 = 1961`, matching Ep 4), and contract date in Ep 9 to **`June fourteenth, nineteen sixty-four`** (matching Ep 8).
22. **Kenny Donovan's Disappearance Date (Ep 1 vs. Ep 7):** Standardized Ep 1's dispatch card from `NOV 12, 1976` to **`NOV 19, 1976`** (matching Ep 7's `WBRP-59 ENG ARCHIVE // NOV 19 1976` slate).
23. **Tommy's Injured Arm & Ep 5 Recording Duration:** Fixed Ep 5 `left shoulder` -> **`right shoulder`** (matching Ep 1 right wrist/cuff) and Ep 5 broadcast stop timestamp `2:15:00` -> **`2:14:48`** (matching `forty-eight seconds`).
24. **Gail's Hidden Master Spools & Switchboard Tenure (Ep 8 & Ep 10):** Standardized hidden master reels to **`three master spools`** in Ep 10 (Oct 15–31, Nov 1–27, plus Nov 28–30 storm finale) and Gail's basement tenure to **`seven years`/`seven winters`** (fixing Ep 8 `Twelve years` and Ep 10 `twenty-two winters`).
25. **Gail's Scarf Color & Darius's 9-Inch Monitor:** Standardized Gail's scarf to **`gray`** (fixing Ep 3 `brown` and Ep 8 `maroon`) and Ep 5's `Simon's nine-inch portable monitor` to **`Darius's nine-inch portable monitor`**.
26. **Plastics Buyer City & Gene's Frostbitten Toes:** Standardized the plastics company across Ep 1–8 to **Ohio Valley Plastics out of Cincinnati** (eliminating Indiana/Akron/Columbus drift), and harmonized Gene's frostbite prognosis between Ep 8 (`seven toes out of ten`) and Ep 9 (`Three black toes`).

---

## Axis 4 & Axis 5: Character Identity, Kinship & Name Collision Repairs

27. **Rialto Cinema Manager (5-way name drift):** Unified `Keller` (Ep 1), `Gallagher` (Ep 5), `Delgado` (Ep 6), `Miller` (Ep 8), and `Dalton` (Ep 9) to **`Mr. Keller` / `Old man Keller`** across all episodes.
28. **Hess's Junior Federal Technician (Name/Age Drift + Arthur Collision):** Unified `Arthur Hale (31)` (Ep 9) and `Arthur Gallagher (28)` (Ep 10) to **`Martin Hale (31)`** (`HALE` / `Martin`), eliminating both the Ep 9–10 identity drift and the collision with retired surveyor `Arthur Lindholm`.
29. **Ray Kowalski's Wife (3-way drift + Linda Halvorsen Collision):** Unified `Linda` (Ep 4), `Margie` (Ep 5), and `Sharon` (Ep 6) to **`Sharon Kowalski`** (`- S.`, `Aunt Sharon`).
30. **Gene Barto's Late Wife (3-way drift + Aunt Ruthie / Martha Collision):** Unified `Martha` (Ep 4), `Ruthie` (Ep 6–7), and `Clara` (Ep 8) to **`Clara Barto`** across Ep 4, 6, 7, 8.
31. **Martha Kowalski & Davey Kinship (Ep 8–10):** Cleaned up Ep 8's draft tag `MARTHA KOWALSKI-NEIGHBOR (MARTHA, 44)` to **`MARTHA KOWALSKI (42), his cousin Danny's wife`** (matching Ep 9's `Danny Kowalski's kids` and Ep 10's `MARTHA (42)`), and fixed Ep 10's `Saw Ed's boy Davey` to **`Saw Martha's boy Davey`**.
32. **Secondary Name Collisions & Age Drifts:**
    - Strike-Zone Lanes manager: unified `Eddie` (Ep 2) -> **`Lou`** (matches Ep 3 `Lou` and Ep 7 `Mr. Kowalczyk`).
    - Brampton Granary foreman: unified `Old man Miller` (Ep 5) -> **`Mr. Graber`** (matches Ep 1).
    - County Clinic doctor: unified `Dr. Novak` (Ep 7) & `Doc Miller` (Ep 8) -> **`Dr. Kovacs`** (eliminates Father Novak & Miller collisions).
    - Public Works crewman: renamed `Merle` (Ep 3) -> **`Vern`** (eliminates collision with relief dispatcher `Merle` in Ep 2/4).
    - VFW bartender: renamed `Eddie` (Ep 4) -> **`Sal`** (eliminates collision with Highway Unit Four driver `Eddie` in Ep 7).
    - Passing Town Councilman (Ep 3): renamed `Arthur` -> **`Harold`**.
    - Arthur Lindholm's wife (Ep 2): renamed `Ruth` -> **`Helen`** (eliminates collision with Darius's `Aunt Ruthie`).
    - Bakery woman in Akron (Ep 5): renamed `Mrs. Kowalski` -> **`Mrs. Pelton`** (eliminates collision with Brampton resident `Mrs. Kowalski` from Ep 3).
    - Standardized ages: `Dale Halvorsen (47)` (fixed Ep 3 `44`), `Gene Barto (51)` (fixed Ep 6 `52`), `Stan Kowal (52)` (fixed Ep 7 `45`), `Ed Proctor (34)` (fixed Ep 10 `45`).
    - Fixed pronoun/drafting typos: Ep 6 `Darius and the girls` -> `Becca and the boys`; Ep 10 `She's right` (about Darius) -> `He's right`; removed Ep 8 `Ray's jaw tightens? No:` and Ep 10 `Becca white-knuckles the steering wheel... no,`.

---

## Axis 6: Zero-Tolerance Hygiene Verification

- Stripped all **70** `**` markdown bold markers across `ep-01.fountain`–`ep-06.fountain` and all `#`/`##` markdown headings across `ep-01.fountain` & `ep-09.fountain`.
- Removed all `Episode N` / `Season 1, Episode N` / `END OF EPISODE ...` / `SUPER: EPISODE TWO` / `BACK TO SCENE` / `END OF SEASON ONE.` meta-headers and footers across all 10 episodes, normalizing every file to pure Fountain headers (`Title:` / `Subtitle:`).
- Verified **0 em-dashes (`—`)**, **0 en-dashes (`–`)**, **0 `PERMA` tokens**, **0 `F01..F48` leakage**, **0 JSON artifacts**, and **`extended_leakage_scan(st.full_text) == []`**.
