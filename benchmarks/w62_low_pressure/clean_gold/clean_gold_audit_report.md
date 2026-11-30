# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `w62_low_pressure` (*Low Pressure*)

- **Series:** `w62_low_pressure` — *Low Pressure* (Season 1, Episodes 1–10)
- **Audit Scope:** Full line-by-line read of `series_root.json`, `s01/expose.json`, and all 10 scripts (`ep-01.fountain` through `ep-10.fountain`, ~85.3k words)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Post-Repair Hygiene & Leakage Verification:** `0` findings from `extended_leakage_scan`, `0` em/en dashes, `0` double hyphens, `0` `PERMA` tokens, `0` `Episode N`/`Scene N`/`F01..F48` meta-leakage, `0` stray `**`/`##`/backtick markdown artifacts, `0` appended JSON blocks.

---

## Canonical Master Timeline (Established & Verified Across Ep 1–10)

All internal year arithmetic, weekday mentions, travel durations, and seasonal weather cues were reconciled to **October–November 2026** (matching 1947 + 79 = 2026, 1957 + 69 = 2026, 1966 + 60 = 2026, 2004 + 22 = 2026, and 2023 + 3 = 2026; 4×19 = 76-year four-cycle calibration peaked in 2023 with a 4-year decay tail closing in 4 winters):

- **Ep 1 (Cape Maren, OR):** Incident Tue Oct 13, 2026 (4:17 AM); claim filed Wed Oct 14; Hannah & Ruben audit Thu Oct 15, 2026.
- **Ep 2 (Saddlebow County, MT):** Incident Mon Oct 19, 2026; Hannah & Ruben arrive Wed Oct 21, 2026 (real Wednesday; Hannah mails capacitor to Helena Wed afternoon for Fri morning arrival); Penn arrives 48 hours later on Fri Oct 23, 2026.
- **Ep 3 (Alkali Flats, NV):** Incident Mon Oct 26, 2026 (9:42 AM); Osei inspects capacitor Mon twilight (5 days after Wed mailing); Penn returns silver pencil at Reno airport Tue morning Oct 27, 2026.
- **Ep 4 (Cinder Creek, WV):** Incident Tue night Nov 3, 2026; audit & 1966 Bethany Choir tape (`NOV 16 1966`, real Wednesday) Wed Nov 4, 2026; Kowalski receives Treasury OIG email Wed 9:41 PM (44 hours until Fri 5:00 PM deadline).
- **Ep 5 (Redbud Parish, LA):** Incident Wed dawn Nov 4, 2026; Hannah & Ruben arrive Fri Nov 6, 2026; Kowalski misfiles freeze to Kansas City and grants 5-business-day furlough (Fri Nov 6 – Fri Nov 13, 2026); Penn slips 1947 teletype into Hannah's right raincoat pocket.
- **Ep 6 (Silver Spring, MD & Kestrel Ridge, ND):** Port Solitude ferry dry-fog occurs Sat Nov 7; Hannah & Ruben map 41 nodes overnight into Sun morning Nov 8, drive 22 hours west; Node 14 hexagonal aperture Mon twilight Nov 9, 2026; drive ~33 hours east to Maine.
- **Ep 7 (Port Solitude, ME & Silver Spring, MD):** Port Solitude archive & Dr. Nora Lindholm Wed Nov 11, 2026; OAACRH padlocked at noon Wed Nov 11; 9-hour drive down I-95 to arrive Silver Spring past midnight (early Thu Nov 12, matching Mrs. Gable's Thursday dialysis).
- **Ep 8 (Arlington, VA & Silver Spring, MD):** Pre-dawn 5:10 AM departure & Arlington vault briefing Thu Nov 12, 2026; Pritchard offers Hannah GS-15 and orders Ruben to Nome effective Monday; 3:30 PM sidewalk split; 7:00 PM EST charter flight to Washington State.
- **Ep 9 & Ep 10 Cold Open/Act 1 (Cloudbreak Ridge, WA):** Thu night Nov 12, 2026; Node 07 fails, 1966 choir tape & VHF/storm-horn harmonic intervals lift boundary back above 45,000 ft before chaff drop.
- **Ep 10 Act 2–3 (Timberline, WA):** Fri morning Nov 13, 2026 (Pritchard's cover story; Penn defies Pritchard with Vault Drawer 4 global binder; Monday padlock removal & Nome cancellation).
- **Ep 10 Act 4 (Silver Spring, MD & Global):** Mon evening Nov 16, 2026 (three days later; OAACRH reopened at 8:00 AM Monday; Hannah's covert consultancy; Ruben's Bozeman certified-mail insurance; global barometers in Norway, Hokkaido, and Chile shift simultaneously).

---

## Defects Identified & Surgically Repaired by Axis

### 1. M2 Epistemic Fog-of-War
- **Ep 3 -> Ep 4 unspoken frequency reading:** Ep 4 referenced Osei reading `6.38 Hz` on his oscilloscope in Nevada, but Osei never stated the figure in Ep 3. Added Osei's explicit `6.38 Hz` readout and `6.4 Hz` explanation in Ep 3 so both Hannah and Ruben observably learn it before Ep 4.
- **Ep 6 Doreen landline leak:** Ruben claimed he gave Doreen Hannah's unlisted home landline "before we left Oregon" (when they had just met 24 hours earlier and Treasury wasn't watching them). Fixed to reference their payphone call to Doreen outside Redbud Parish (Ep 5).
- **Ep 6 Pritchard epistemic overreach:** Pritchard knew Doreen kept ledgers in a "county tackle box" (only Hannah and Ruben were inside Doreen's office) and that Hannah "mailed" the capacitor (cash, no federal franking slip). Tightened to "county utility clerk's paper archive" and getting a stripped capacitor to Osei.
- **Ep 7 corkboard anachronism:** Dewitt saw pushpins marking "twelve states... cleared off last week" on the OAACRH basement corkboard, although they only learned the 12 states in Louisiana (Ep 5) and mapped them on Hannah's apartment floor (Ep 6). Fixed to mark their recent four-state hazard claims.
- **Ep 8 internal Walt/Osei contradiction:** At 7:00 AM the Arlington tech asked Penn "Osei still alive?", yet 9 hours later Osei told Hannah the same tech had "called me three times this week." Fixed Osei's phone greeting to reference the locked Cape Maren choke.
- **Ep 8 teletype custody:** Clarified Ruben holds *photographs* of the 1947 teletype (since Hannah holds the original).

### 2. Identity, Names, Ages, Ranks & Kinship
- **Eliminated 7 accidental name collisions across Ep 1–10:**
  - `Trooper Dale Kincaid` (Ep 3, collided with Dr. Mara Kincaid in Ep 2 and Dale in Ep 1 & Ep 3) -> `Trooper Glenn Harlan`.
  - Trucker `Dale` (Ep 3, 3rd Dale) -> `Vern`.
  - Cafe waitress `Brenda` (Ep 3, collided with clinic receptionist Brenda in Ep 2) -> `Sharon`.
  - Retiring editor `Walter Barnes` (Ep 2) -> `Martin Barnes`; lobsterman `Walter` (Ep 7) -> `Gordon`; Arlington tech `Walt` (Ep 8) -> `Stan` (preserving `Walter Boone` as the sole Walter).
  - Walter Boone's late sister `Ruth` (Ep 4, collided with Clyde Halloway's late wife Ruth in Ep 2) -> `Clara`.
  - Port Solitude librarian `Evelyn Hatch` (Ep 7, collided with clinic patient Evelyn Aldridge in Ep 4) -> `Miriam Hatch`.
  - Deceased Idaho sawyer `Tomas Vega` (Ep 4, collided with Cape Maren dockworker Tomas in Ep 1) -> `Mateo Vega`.
- **Surname & detail drift (Ep 5 -> Ep 6):** Fixed four occurrences of `Mrs. Thibodeaux` in Ep 6 back to `Miss Therese Labbe` / `Miss Labbe`; replaced hallucinated "wet umbrella", "left pocket", and "daughter moved to Baton Rouge for nursing school" with Ep 5's actual damp wool coat, right pocket, and husband's pale-green cabin trim.
- **Age arithmetic repairs (reconciled to 2026):**
  - `Clyde Halloway` (Ep 2): `78` -> `87` (born 1939, graduated high school in 1957 at 18, married 4 years in Oct 1966).
  - `Carl Hendricks` (Ep 4): `58` -> `67` (born 1959, age 7 in Nov 1966).
  - `Raymond Dugas` (Ep 5): `54` -> `64` (born 1962, age 4 in Oct 1966).
  - `Hannah Cho` (Ep 6): "nineteen ninety-two" freshman thermodynamics seminar (when 36-year-old Hannah was a toddler) -> `two thousand and eight` (age 18).
  - `Dr. Nora Lindholm` (Ep 7, Ep 8, Ep 9): `84` -> `101` (born 1925), unifying her October 1947 age from conflicting "twenty-six" (Ep 7) and "twenty-three" (Ep 8) to `twenty-two` (1947 − 22 = 1925; 2026 − 1925 = 101).
- **Backstory unification:**
  - Reconciled Hannah's hailstorm exile (Ep 1: underwriter overstated wind-shear velocity by 38% to qualify for federal catastrophe relief vs Ep 4: carrier trying to deny county claims) so both tell the same coherent Nebraska underwriter story.
  - Reconciled Ruben's Idaho wildfire history across Ep 1–6 (11 years in wildland fire, 6 years back, Bear Creek drainage above Bitterroot, 1 deceased 27-year-old sawyer Mateo Vega, meniscus torn 2 months before report suppression).

### 3. Timeline, Calendar, Weather/Pressure Physics & Seams
- **Eliminated Ep 7 -> Ep 8 full scene replay:** Ep 8 Act One previously replayed the entire midnight kitchen confrontation from the end of Ep 7 (with conflicting Rockville passkey vs boiler-room spare key, "six server racks" vs "twin server racks", and already-revoked clearances). Rewrote Ep 8 Act One to open cleanly at 5:10 AM pre-departure without repeating Ep 7's beats.
- **Calendar, weekday, and elapsed-time alignment:** Fixed Ep 1 `November` -> `October`; Ep 2 `Tuesday morning Oct 21` -> `Wednesday afternoon Oct 21` (real 2026 weekday), `sixty-eight` -> `sixty-nine`, `two years ago` -> `three years ago`, `Wait until morning` vs 48-hour jump seam; Ep 3 `Twenty years ago` -> `Twenty-two years ago`, `last autumn` -> `three autumns ago`, `fifty-eight-year-old` -> `sixty-year-old`, mailing elapsed days; Ep 4 `NOV 14 1966` (Monday) -> `NOV 16 1966` (real Wednesday), `Thursday night` / `seventy-two hours` -> `Wednesday night` / `forty-four hours`, `6 AM` flight during black-ice closure -> `10 AM` after dawn salt trucks; Ep 5 furlough end `Wednesday` -> `Friday` (matching 5 business days & Ep 6); Ep 5 highway route `I-65` -> `I-59 and I-81`; Ep 6 `Clearwater Parish, Minnesota` -> `Clearwater County, Minnesota`; Ep 7 & Ep 9 stray `October` -> `November`; Ep 9 `at dusk` -> `after dark` (matching 7 PM EST Virginia charter arrival in WA).
- **Alaska exile destination unified:** Fixed `Fairbanks` (Ep 6, Ep 9) -> `Nome` and aligned reporting date to `Monday morning` across Ep 8, Ep 9, and Ep 10.
- **Amber bulb cascade aligned across Ep 6, Ep 8, Ep 9, Ep 10:** Fixed Ep 6's amber bulbs (3 amber: ND, MT, LA) so Node 07 (WA) genuinely switches from green to amber in Ep 8's Cold Open; fixed Ep 9's cascade from "Montana and Idaho" to "Idaho and Minnesota" (matching Ep 10's Duluth); fixed Ep 10's "while we were flying east" to "the night Cloudbreak broke."
- **Ep 9 -> Ep 10 seam repairs:** Aligned Node 07 distance/mount (`ten yards`, `cedar utility pole`), stalled boundary altitude (`11,200 feet`), Timberline population (`four thousand`), Bethany Choir cassette label (`BETHANY CHOIR - NOV 16 1966`), choir count (`sixteen`), tape transfer/splice dates (`1983`/`1991`, removing `1971` error), and Side A remaining time.
- **Physics & technical precision:**
  - Ep 2: Cape Maren workers dropped on `right knee` (matching Ep 1, not `left knee`); Hannah used `screwdriver and pliers` at `dusk` (not `tire iron` at `4 PM`); utility tariff aligned to `$6/month` (matching Ep 1's 220W & Ep 9's `$6.40/month`).
  - Ep 4: Clarified `Nyquist bandwidth at 48 kHz` for the 96 kHz capture; unified Bethany Chapel `wood sanctuary` (not basement/cellar).
  - Ep 6: Aligned Node 14 electrical draw (`220W` / `2.8 A` surging to `4.8 A`, dropping to `0.4 A`) with Ep 1; changed physically inaccurate `shatter lungs` (for a 14-mb drop) to `rupture eardrums`.
  - Ep 7: Fixed `stratus deck at 12,000 meters` (stratus clouds sit at 1–2 km; membrane sits above 13 km).
  - Ep 10: Fixed `forty miles back into the stratosphere` (45,000 ft is 8.5 miles) -> `back above forty-five thousand feet`; fixed `45,000 feet in the freezing mesosphere` -> `freezing stratosphere`; tightened VHF AM demodulation + simultaneous storm-horn routing.

### 4. Object Custody, Props & Quantitative Accounting
- **Ep 7:** Fixed `stripped oak table` -> `bare hardwood floor` (matching Ep 6) and `unsalted crackers` -> `plain salted crackers`.
- **Ep 8:** Reconciled Margaret Kowalski's trunk shoebox backups with Ep 7 (packed Friday after Treasury's freeze order, alongside originals hidden behind 1984 in the drawer).
- **Ep 10:** Fixed Osei's `pickup truck` -> `station wagon` (matching Ep 3); removed stray drafting alternative (`next to Ruben's side or squarely opposite them`); fixed `my secretary` (3-person basement office has no secretary) -> `the building lobby desk`; aligned global 1957 barometer close-ups to solid cast-iron housing internals (no invented external viewing glass).

### 5. Zero-Tolerance Hygiene
- Removed all `**` markdown bold markers (Ep 3, 5, 6, 8, 9, 10), all `##` markdown headings (Ep 3, 8), all backticks (Ep 2, 4, 6), all `Episode N` header/footer meta-leakage across Ep 1–10, and Ep 1's single `--` interruption marker.
- Confirmed `extended_leakage_scan` returns **0** findings across the full assembled 10-episode text (`85,257` words).
