# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `w13_brakefield_conservatory` (*Brakefield Conservatory*)

- **Series ID:** `w13_brakefield_conservatory`
- **Title:** *Brakefield Conservatory* (Season 1, Episodes 1-10)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Word Count (Post-Repair):** 76,120 words (~101,240 estimated tokens) across 10 units (`ep-01.fountain` .. `ep-10.fountain`)
- **Clean-Gold SHA-256:** `aa0bdcf99b1c6fb89bd5a530b665c02b75830ba8051f8cd9e7bec4c147167369`
- **Zero-Tolerance Hygiene Verification:**
  - `extended_leakage_scan(st.full_text)`: **PASS (0 hits)**
  - Em-dash / En-dash count: **0**
  - `PERMA` leakage count: **0**
  - Meta/episode/prompt leakage (`Episode N`, `Episode One..Ten`, `Scene N`, `F01..F48`, stray `**`/`##`/`---`, backticks, JSON braces): **0** (repaired `from Episode 01` in `ep-02`, `EPISODE EIGHT` card in `ep-08`, 7 stray `**` act/end bold wrappers in `ep-09`, non-standard episode headers/footers across `ep-01`..`ep-10`, and ` ,  ` spacing glitch in `ep-02:547`)
  - Non-ASCII characters: **0**

---

## Executive Summary

All 10 episodes of *Brakefield Conservatory* (`s01/prose/ep-01.fountain` through `ep-10.fountain`), along with `series_root.json` and `s01/expose.json`, were read in full line-by-line and audited across all six Gate-0 plausibility and continuity axes.

The series' core harmonic-prosody physics, postgraduate class friction, Marginate underground, and Brinegate sovereign-debt architecture are tightly plotted and dramatically sharp. Full cross-episode auditing uncovered **58 genuine defects across all 10 episodes**, including:
- **11 Identity, Name, Rank & Pronoun Continuity Defects** (4-way name drift of Desmond's vanished mentor `Eli` / `Martin Voss` / `Martin Vance` / `Julian Vance`; dead lab proctor `Dr. Ellis` vs `Proctor Lindqvist`; infirmary physician `Dr. Hale` vs `Dr. Halvorsen`; 1912 author initials/name collision `A.V.H.` vs `Henry Aldridge` colliding with living `Professor Aldridge`; `Mr. Vance-Hollis` colliding with `Proctor Vance`; Harbor-Warden `Henrik` colliding with Foreman `Henrik Dal`; Junior Proctor `Martin` colliding with `Martin Voss`; `Proctor Vance` age `38` vs `40s`; `Pendelton` age `58` vs `sixty-year-old`; `Callum/Rohan` called "roommate" despite separate dorm rooms; Desmond referring to Jules as `"He"` in `ep-09:140`).
- **13 M2 Epistemic Fog-of-War & Memory Continuity Leaks** (Nadia knowing `Tobias Wren` in `ep-05` and `ep-07` before learning his name; Callum knowing `Maren Lindholm` and `Hector's confiscation notes` on sight in `ep-08`; Wren knowing `Nadia Kostova`'s surname in `ep-10` before hearing it and knowing Tamsin burned papers `"on a Rhinebeck dashboard"` hours earlier across a dimensional veil; Nadia knowing Jules's, Rohan's, and Tamsin's unmentioned names in `ep-10`; Hector knowing Nadia's surname `Ms. Kostova` from Kowalski despite Nadia never giving Kowalski her name; Mirabel & Pendelton forgetting they personally witnessed the Ep 1 bell-jar split, Kessel's blotter query, and Nadia's Brooklyn attenuation; Tamsin acting shocked in Ep 2 that Rohan saw her reading lock serials after he confronted her directly in Ep 1; Jules knowing Pendelton's 6 PM meeting involved `"archival film"` in Ep 7 before the reel is revealed; Hector/Nadia knowing Pendelton lost an eye & a proctor died before seeing him or receiving intelligence; Pendelton recognizing Nadia in Ep 8 after failing to recognize her in Ep 5; Callum knowing Hector's loft blew out in Ep 8 without an observable channel).
- **16 Timeline, Calendar, Seam Replay & Physical Continuity Defects** (reconciled entire Season 1 onto the real **October-November 2026** calendar matching `1912 + 114 = 2026`, `2014 + 12 = 2026`, and `2023 + 3 = 2026`; eliminated the **Ep 9 -> Ep 10 seam replay & clock rewind** from `6 min` back to `12 min` with duplicate door-shutting and re-introduction; harmonized the **Ep 8 -> Ep 9 -> Ep 10 sheriff cruiser progression**; fixed Gideon Park's oncology deadline across Ep 3, 5, 7, 8 to **Friday, Nov 13, 2026**; fixed Ep 8's 7-year internal clash placing Martin Voss's 2023 survey `"two weeks after"` Wren's 2016 seizure; fixed Nadia's burned palm switching from **right palm** in Ep 9 to **left palm** in Ep 10; fixed Nadia driving Hector's sedan in Ep 5 to match Ep 4's agreement and Ep 5's `"your driver"`).
- **14 Object Custody, Location & Quantitative Accounting Mismatches** (Ep 1 vs Ep 2 notation-card watermark; Ep 1/2/3 paperback/hardcover/clothbound 1912 edition; Ep 3 vs Ep 6 wax impression color & metal tin vs red sealing wax in paper; Ep 4 Wren's cufflink teleporting from inside the lab to the corridor; Ep 5 vs Ep 6 Jules's `camel trench coat` vs `navy wool`; Ep 7 `Section Nine` vs Ep 8-10 `Article Seven`; Ep 2 `418 Greenwich` vs Ep 7 `West Broadway`; Ep 5 `eight inches` vs Ep 7 `six-inch` tuning-key; Ep 6 `1922` vs Ep 7 `1919` folio; Ep 6 `lead-lined walnut cabinet` vs Ep 7 `lead booth`; Ep 9 `three-step` vs Ep 10 `seven-step` dais; Ep 9 `C-sharp` vs Ep 10 `B-flat` override; Ep 10 Desmond's `"good cufflinks"` vs Ep 9 acoustic charts; estate acreage, scholar population, seawall mileage, ferry years, prep-tutoring months, and Rhinebeck Accord duration).
- **4 Hygiene, Formatting & Typo Repairs** (`from Episode 01` meta-leakage, `EPISODE EIGHT` card, stray `**` bold wrappers, non-standard episode headers/footers, ` ,  ` spacing glitch, `uncapps`, `Verdrigris`, `gutteral`).

Every genuine defect was surgically repaired directly in `s01/prose/ep-01.fountain` through `ep-10.fountain`, verified via automated zero-leakage and regression scans, and sealed into the immutable Clean-Gold bundle.

---

## Verified Master Calendar (Real October-November 2026)

Consistent with `1912 + 114 years = 2026` (`ep-08`, `ep-10`), `2014 + 12 years = 2026` (Wren's expulsion), `2016 + 10 years = 2026` (Wren's Salt-Chair seizure), and `2023 + 3 years = 2026` (Martin Voss's survey):

- **Tue, Oct 13, 2026:** Callum & Nadia visit rare-book appraiser Walter Kessel in Morningside Heights (`ep-01`, `ep-02`).
- **Wed, Oct 14, 2026:** Nadia emails Kessel (unanswered); Kessel dies late Wednesday night (`ep-01` Cold Open).
- **Thu, Oct 15, 2026 (Ep 1):** Brakefield off-cycle audit; Callum admitted; Nadia fails by 1 micro-tone, bites cheek, steals 1918 Valkenburg notation card, dropped at Brooklyn studio; bell-jar splits Thursday night.
- **Fri, Oct 16, 2026 (Ep 2):** 5:45 AM dawn drill (Eliott Hollis splits marble bench); Transit Theory lecture; Nadia traces Valkenburg watermark via Halpern & Kowalski to Hector Salgado (`418 Greenwich Street`); Callum's midnight salon; boiler-room pact (Tamsin & Rohan).
- **Sat, Oct 24, 2026 (Ep 3 Acts 1-2):** Tamsin meets Gideon Park in Lower Manhattan (Nov 13 oncology restructuring deadline); Nadia's first Marginate streetlamp bend with Ingrid; Tamsin presses amber wax key impression & sleeps with Rohan.
- **Sun, Oct 25, 2026 (Ep 3 Dawn):** Late-October frost dawn in Rohan's dorm room.
- **Mon, Oct 26, 2026 (Ep 3 Acts 3-4):** Monday afternoon Jurisprudence lecture (minor sixth basalt cadence); Senior Salon; Nadia/Hector parallel.
- **Tue, Oct 27, 2026, 2:00 AM (Ep 3 Cliffhanger):** Callum & Desmond raid Restricted Archives; discover 1912 galley proofs (`A.V.H.`) and Chen-Okafor's arrears note.
- **Thu, Oct 29, 2026, 4:18 PM (Ep 4):** 48 hours post-archive raid; Callum pulls humidity pins on C-sharp 1912 cadence; Tobias Wren breaches lab, kills Dr. Ellis, blinds Pendelton's left eye; Rohan snaps breach shut; Hector's seismograph logs spike.
- **Fri, Oct 30, 2026 (Ep 5):** 5:14 AM salt-lye cleanup; Jules & Desmond discover greenhouse sub-vault siphon; Tamsin confesses Gideon debt to Rohan; 9:00 PM Rhinebeck Accord boathouse truce (Nadia drives Hector's sedan; confronts Callum in rain; sees tide-lock key photo).
- **Tue night Nov 3 - Fri morning Nov 6, 2026 (Ep 6):** 48-hour Mid-Term Qualifying Jury in Echo Cistern; Desmond exposes `M.V. 2023` chalk marks; Pendelton receives Wren's pneumatic demand notice; Nadia spots 14-degree inversion flaw in Tribeca (`array fires Thursday night at 11`); cohort exits cistern Fri morning Nov 6 as Rohan coughs up live kelp.
- **Thu night Nov 5, 11:00 PM -> Fri, Nov 6, 12:12 AM & 4:00 AM (Ep 7 Tribeca/Queens):** Hector's flawed array detonates on Greenwich Street, deafening Ingrid; Nadia pins Hector, steals brass tuning-key & Maren's provenance sheet (naming Maren Lindholm & Brass Assessor Tobias Wren), meets Maren in Sunnyside laundromat at 4:00 AM (`Three hours ago`).
- **Fri night Nov 6 -> Sat pre-dawn Nov 7, ~3:00 AM (Ep 7 Cold Open & Act 1):** Rohan involuntarily transits to Brinegate for 6 hours, tears surveying-corps signet `#419` off drowned envoy, wrenches back to infirmary.
- **Sat, Nov 7, 2026 (Ep 7 Acts 2-3 & Ep 8):** Mid-morning confrontation in Chen-Okafor's office; 6:00 PM 1912 sepia film screening in Pendelton's study; 7:00 PM Tamsin burns Gideon's binder on his dashboard in Rhinebeck; ~9:00 PM Callum confronts Nadia & Maren on Ludlow Street (`26 hours to low water`); ~10:00 PM Wren severs 40 perimeter towers; first sheriff cruiser arrives; Callum sprints to Grand Central.
- **Sun, Nov 8, 2026, 11:00 PM - Midnight (Ep 9 & Ep 10):** 24 hours after tower severance; faculty hold rooftop manual baffles; cohort crosses 1912 Cistern array at 11:20 PM (`34 min` to midnight); Nadia burns Brooklyn anchor in Queens (scarring left palm & temple), enters vault corridor; cohort enters Tidal Exchange at 11:45 PM -> doors bolt at `12 min` (Ep 9 end) -> `11 min` -> `8 min` -> `6 min` -> `40s` -> `30s` -> `10s` -> **MIDNIGHT** (Ep 10): Wren's brass forearm shattered, Nadia invokes Article Seven forfeiture, binds Salt-Chair, reverses Brakefield siphon polarity, and locks northern doors.

---

## Axis-by-Axis Audit & Repair Ledger

### 1. Identity, Names, Ages, Ranks & Kinship
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-02.fountain` | L44 | Student Eliott called `Mr. Vance-Hollis`, colliding with `Proctor Vance` two sentences later (`L72`) and drifting to `Mr. Hollis`. | Standardized to `Mr. Hollis`. |
| `ep-04.fountain` | L645 | Junior Proctor One named `Martin`, colliding with Desmond's vanished mentor `Martin Voss`. | Renamed to `Garrett`. |
| `ep-04.fountain` | L651, L767, L773 | Infirmary physician named `Dr. Hale`, drifting to `Dr. Halvorsen` across Ep 5-6. | Standardized to `Dr. Halvorsen` / `Halvorsen`. |
| `ep-05.fountain` | L22, L36, L492 | Dead lab proctor from Ep 4 (`Dr. Ellis`) called `Proctor Lindqvist`. | Standardized to `Dr. Ellis` / `Ellis`. |
| `ep-05.fountain` | L156, L162, L214 | Desmond's vanished mentor called `Eli` (vs `Martin Voss` in Ep 6, `Martin Vance` in Ep 7, `Julian Vance` in Ep 8/10). | Standardized to `Martin Voss` / `Martin` and harmonized cover story (Zurich sabbatical memo + sealed sump-collapse waiver for 4-man survey). |
| `ep-05.fountain` | L595 | `PROCTOR VANCE (40s)` drifted from `ep-02:76` (`PROCTOR VANCE (38)`). | Standardized to `PROCTOR VANCE (38)`. |
| `ep-06.fountain` | L885 | Rohan called Callum's `roommate` despite separate West Dormitory rooms (`ep-01`, `ep-03`). | Changed to `Rohan's skull`. |
| `ep-07.fountain` | L40 | Second Harbor-Warden named `Henrik`, colliding with Foreman `Henrik Dal` (`ep-04`). | Renamed to `Soren`. |
| `ep-07.fountain` | L496, L590, L624, L655 | Mentor called `Martin Vance` (colliding with `Proctor Vance`) and L655 assigned the gibbet signet directly to Martin despite Ep 10 L131 revealing Wren buried Martin and hung Arthur's second envoy. | Standardized to `Martin Voss` / `Voss`, harmonized 4-man survey cover story, and changed L655 to `the corroded surveying-corps signet`. |
| `ep-08.fountain` | L90, L717 | 1912 author called `Henry Aldridge`, colliding with living `Professor Aldridge` (`ep-02`) and mismatching the `A.V.H., Senior Fellow in Transit, 1912` signature in `ep-03:920`. | Renamed to `Alistair Van Horn` (`Senior Fellow in Transit and First Chair of Cartography`), matching `A.V.H.` exactly. |
| `ep-08.fountain` | L175, L185 | Mentor called `Julian Vance` / `Julian`. | Standardized to `Martin Voss` / `Martin`. |
| `ep-08.fountain` | L587 | Ingrid Solberg's background drifted to `Buffalo Philharmonic` vs `ep-03:215` (`former principal violist`) and `ep-06:691` (`hands locked up at Juilliard`). | Harmonized to `a Juilliard-trained principal violist before her hands locked up and Brakefield failed her on an intake audit`. |
| `ep-09.fountain` | L140 | Desmond says `He is right about the stairwell acoustics` referring to Jules (female). | Corrected pronoun to `She is right`. |
| `ep-09.fountain` | L724 | Jules calls Pendelton (58) `a sixty-year-old man`. | Tightened to `a fifty-eight-year-old man`. |
| `ep-10.fountain` | L123 | Wren calls signet `Julian Vance's signet`. | Standardized to `Martin Voss's surveying signet`. |
| `ep-10.fountain` | L715 | Nadia refers to Maren Lindholm as `Master Lindholm`. | Clarified to `Maren Lindholm's harbor physician`. |

### 2. M2 Epistemic Fog-of-War
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-02.fountain` | L331-349 | Pendelton explains the Ep 1 bell-jar split to Mirabel as if she were absent, contradicting `ep-01:871-917` where both witnessed it together. | Reframed around Mirabel's lab spectrometer reading of the bell-jar they both watched split last night. |
| `ep-02.fountain` | L359-369 | Pendelton acts surprised Callum knows *The Tides of Osterholm*, contradicting `ep-01:73-85` where Kessel's blotter query was the reason they summoned him. | Reframed so Pendelton reacts to Callum quoting tidal cadences during dawn drills despite their knowing from Kessel's blotter he hunted 1912 editions. |
| `ep-02.fountain` | L372-378 | Mirabel tells Pendelton `Proctor Vance logged full anise protocol... before returning her to the Rhinecliff station`, contradicting `ep-01:719-874` (Arthur & Mirabel ran it; driver dropped Nadia at her Brooklyn studio). | Aligned to Arthur & Mirabel's own silver-rod protocol logged by Vance and morning street check confirming Nadia returned to her Brooklyn drafting desk. |
| `ep-02.fountain` | L396, L744-775 | Kowalski sees a bite mark *inside* Nadia's closed cheek, and Hector greets her as `Ms. Kostova` citing Kowalski's text even though Nadia never told Kowalski her name. | Grounded Kowalski's cue in a visible bruised lower lip / guarded jaw; removed Hector's premature use of `Ms. Kostova`; Nadia states her name (`Nadia Kostova`) at L774 before Hector calls her `Nadia` at L854. |
| `ep-02.fountain` | L502-510 | Tamsin freezes and asks `You saw that?` when Rohan mentions her reading the East Archive lock stamps, despite Rohan confronting her directly in `ep-01:539, 640`. | Rewrote exchange to explicitly build on Rohan calling her out on orientation day. |
| `ep-05.fountain` | L544-555, L678 | Hector and Nadia know Pendelton lost an eye and a proctor died before reaching the boathouse despite Brakefield's silent lockdown. | Grounded via Hector's Rhinecliff depot informant who caught Brakefield's mortuary courier at 4:00 AM reporting a dead senior proctor and Pendelton fitted for an eyepatch. |
| `ep-05.fountain` | L826 | Nadia names `Tobias Wren` to Hector before any character in her storyline has ever mentioned Wren's name. | Changed to `long before whatever climbed through Brakefield's wall touched Pendelton`. |
| `ep-07.fountain` | L374, L852 | Nadia names `Tobias Wren` to Maren at L852 despite never hearing his name in Ep 4-6. | Grounded `Brass Assessor TOBIAS WREN` directly on Maren's folded Brinegate provenance ledger sheet Nadia retrieves from Hector's cedar chest at L374. |
| `ep-07.fountain` | L702 | Jules mentions `to watch archival film` before anyone knows Pendelton owns the secret 1912 film reel in his wall safe. | Changed to `to read sealed 1912 ledgers`. |
| `ep-08.fountain` | L252-255 | Pendelton identifies Nadia on Hector's dock despite failing to recognize her in `ep-05:735-778`; Callum knows Hector's loft blew out without a clear source. | Grounded Pendelton via Proctor Vance's report & Mirabel's file match; grounded Callum via the morning wire report of four stories of glass blowing out on Greenwich Street plus his own bedrock jolt. |
| `ep-08.fountain` | L702 | Callum greets Maren Lindholm by full name and role (`from Hector's confiscation notes`) despite never meeting her, hearing her name, or seeing Hector's loft. | Callum infers `You are the Brinegate clerk she has been working with`, and Maren introduces herself (`Maren Lindholm`). |
| `ep-09.fountain` & `ep-10.fountain` | Ep 9 L743; Ep 10 L56, L181 | Wren claims to have read Kessel's Morningside Heights log (which Arthur pocketed) and knows Tamsin burned papers `"on a Rhinebeck dashboard"` three hours earlier across a dimensional veil. | Grounded Kessel knowledge via Wren's Manhattan agent; grounded Tamsin's debt & burn via Broadway broker gossip + visible fresh thermal blisters on her right palm. |
| `ep-10.fountain` | L425, L715, L722, L746 | Wren calls Nadia `Miss Kostova` (L491, L697) though nobody spoke her surname in the Exchange; Nadia uses Rohan's/Tamsin's/Jules's unmentioned names (`Mister Deshmukh`, `Miss Gallagher`, `Julianne`). | Nadia formally states `I, Nadia Kostova` in her Article Seven legal declaration (L425); replaced ungrounded names in Nadia's dialogue (`Rohan`, omitted `Miss Gallagher` and `Julianne`). |

### 3. Timeline, Calendar, Physical & Seam Continuity
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-02.fountain` | L263, L410, L685, L690, L765 | Weekday/elapsed clashes on Friday Oct 16 (`until Friday`, `Two days ago`, `audit on Tuesday`, `yesterday`, `lost a Tuesday`). | Harmonized to `until Monday`, `Last night`, `audit on Thursday`, `this morning`, `lost a Thursday`. |
| `ep-03.fountain` | L26, L66-79, L138, L234, L480, L496, L530 | Gideon's `November first` deadline conflicted with Ep 7-8 (`next Friday` / `resets Friday`); Ep 1-2 events misdated to `Tuesday`; Oct 25 dawn called `pale November sunrise`. | Harmonized Gideon's deadline to `November thirteenth` / `mid-month` (`November twenty-seventh` extension); aligned Ep 1-2 references (`last Thursday night`, `last week`, `Last Friday afternoon`); changed L530 to `pale late-October sunrise`. |
| `ep-04.fountain` | L161, L205, L407, L429, L548, L708 | Archive raid (2 AM Tue) called `Tuesday night`; Mon afternoon lecture called `Monday morning`; Sat alley cast called `Thursday night`; 2-week gap called `three weeks`. | Harmonized to `Tuesday morning`, `Monday afternoon`, `Saturday night`/`on Saturday`, and `two weeks`. |
| `ep-05.fountain` | L417, L525-576, L553, L629, L678, L686, L778, L826 | Hector drove sedan despite Ep 4 agreement (`I drive the car`) and L759 (`your driver... her headlights`); Nadia called yesterday's lab breach `three days ago`/`Tuesday afternoon` and 2-week gap `Three weeks`. | Put Nadia behind the wheel in L525-573; harmonized lab breach to `yesterday`/`yesterday afternoon`, elapsed time to `Two weeks`, and Gideon deadline to `November thirteenth`. |
| `ep-06.fountain` | L282, L778 | Cistern exit (Fri Nov 6, directly preceding Ep 7 `Pale November dawn`) called `late-autumn October daylight`. | Changed to `early-November daylight` (and `in autumn` at L282). |
| `ep-07.fountain` | L247, L830, L866 | Elapsed gaps `four weeks` (3 weeks), `Two hours ago` (12:12 AM -> 4:00 AM), and Wren's Chair tenure `twelve years ago` (2016 = 10 years ago). | Harmonized to `three weeks ago`, `Three hours ago`, and `ten years ago`. |
| `ep-08.fountain` | L185 | Internal 7-year clash: Martin Voss's 2023 survey (`Three years ago`) placed `two weeks after Wren consolidated the Salt-Chair` (`By 2016`, L161). | Changed to `two weeks after Wren choked off our north lock intake`. |
| `ep-08.fountain` | L231, L252, L655, L697, L827 | Elapsed times (`three weeks`, `two weeks`, `seventy-two hours`, `Twenty-two hours`) and `Midnight settlement is live` clashed with `tomorrow night` (L598) and Ep 9 (`last night in a Lower East Side sublet`). | Harmonized to `ten days ago`, `last week`, `forty hours`, `Twenty-six hours to low water`, and `Twenty-six hours until midnight settlement`. |
| `ep-09.fountain` | L13, L96, L388, L582 | `twelve hours ago`, `forty-eight hours of archival film`, `months ago`, `three weeks` mismatched the Sat Nov 7 -> Sun Nov 8 progression. | Harmonized to `twenty-four hours ago`, `twenty-four hours`, `weeks ago`, `ten days`. |
| `ep-09.fountain` | L419-468 | **Anatomical contradiction:** Nadia burned her **right palm** on the key in Ep 9, but Ep 10 repeatedly shows her **left palm** charred raw while her right hand holds the key. | Harmonized Ep 9 L419-468 to her **left palm / left arm** (matching her left temple silver streak and Ep 10's charred left palm). |
| `ep-09.fountain` & `ep-10.fountain` | Ep 9 L621, L630, L776, L787; Ep 10 L15-56 | **Ep 9 -> Ep 10 seam replay & clock rewind:** Ep 9 ended inside the Exchange with doors bolted at `6 min` to midnight, then Ep 10 rewound to `12 min`, re-closed the doors behind them, and had Callum ask `You know my name.` | Set Ep 9's arrival to `11:45` (`15 min`) and closing bolt to `12 min`; Ep 10 picks up continuously at `11 min` with doors already bolted, Wren standing beside the Chair, and Callum saying `You have done your homework on all of us.` |
| `ep-10.fountain` | L515, L525 | Single sheriff cruiser approached anew at 11:59 PM despite two cruisers reaching the portico an hour earlier in `ep-09:17-43`. | Clarified as a `reinforcement` / `returning` sheriff cruiser arriving after proctors stalled the earlier patrol at the gate. |
| `ep-09.fountain` & `ep-10.fountain` | Ep 9 L397; Ep 10 L596-600 | Pneumatic canister with Nadia's signed quarterly debit slip dropped into Pendelton's study seconds after midnight while Nadia was still standing on the dais. | Grounded Nadia's pre-signed quarterly debit schedule in Ep 9 L397 and clarified Ep 10 L596-600 as dispatched off Brinegate's automated midnight settlement rail. |

### 4. Object Custody, Locations & Quantitative Accounting
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-01.fountain` | L855 | Torn card watermark described as `split compass needle crossing a salt-wave crescent` vs Ep 2's Valkenburg `vertical tuning fork bisecting a winding river bend` + `1918`. | Harmonized Ep 1 L855 to match Ep 2's 1918 Valkenburg watermark. |
| `ep-01.fountain` & `ep-02.fountain` | Ep 1 L139, L655-679; Ep 2 L106 | Callum's copy of *The Tides of Osterholm* drifted across `paperback` (Ep 1), `hardcover` (Ep 2), and `clothbound 1912 edition` (Ep 3). | Standardized to `worn clothbound 1912` volume across Ep 1-3. |
| `ep-01.fountain` & `ep-05.fountain` | Ep 1 L542; Ep 5 L411 | Tamsin's father's ferry service (`forty years` vs `thirty years` in Ep 2); Gideon's prep tutoring (`six months` vs `three months` in Ep 3). | Standardized to `thirty years` and `three months`. |
| `ep-04.fountain` | L337, L663 | Wren's dropped cufflink rolled under a stool by Plinth Two inside the lab, then teleported to the corridor outside the infirmary. | Brine surge carries the cufflink past the blown-open double lab doors (L337), where Desmond recovers it from the brine puddle outside the lab threshold (L663). |
| `ep-05.fountain` & `ep-06.fountain` | Ep 5 L119; Ep 6 L279 | Jules wore a `belted camel trench coat` above the grate in Ep 5, yet Pendelton finds `navy wool` snagged on `subterranean conduit valves` in Ep 6. | Changed Ep 5 L119 to `belted navy wool coat` and Ep 6 L279 to `the greenhouse sub-vault grate`. |
| `ep-05.fountain` & `ep-06.fountain` | Ep 5 L794; Ep 6 L89, L119 | Tuning-key length `eight inches` vs Ep 7 `six-inch`; Hector's folio `1922` vs Ep 7 `1919`; Rhinebeck truce `a month` vs Ep 5 `ninety days`. | Standardized to `six inches`, `1919 folio fragment`, and `ninety days`. |
| `ep-06.fountain` | L744-756 | Tamsin's key impression became `red sealing wax` in `waxed paper` vs Ep 3's `amber molding wax` in a `small metal tin`. | Harmonized to `small, flat metal tin` and `amber molding wax`. |
| `ep-07.fountain` | L201, L209, L243, L389, L830 | Salgado Rare Folios moved from `418 Greenwich` (`ep-02`) to `West Broadway`; Hector's `lead-lined walnut cabinet` (`ep-06`) became a standalone booth. | Standardized to `Greenwich Street` and explicitly anchored Hector's bolted lead booth behind the `lead-lined walnut cabinet`. |
| `ep-07.fountain` | L873, L884 | Compact forfeiture clause called `Section Nine` vs `Article Seven` across Ep 8, 9, and 10. | Standardized to `Article Seven`. |
| `ep-05`..`ep-10` | Ep 5 L821; Ep 7 L532, L624, L635, L857; Ep 8 L217, L798, L863; Ep 10 L115 | Quantitative drift across estate acreage (`60`/`300`/`400 square acres`/`40`), resident fellows (`40`/`80`/`400`), Brinegate dykes (`400 miles`/`50 miles`), and Hudson distance (`50`/`90 miles`). | Harmonized to `three hundred acres` estate, `eighty` resident fellows (`four hundred fellows and alumni`), `fifty miles` of basalt dykes, and `Ninety miles north`. |
| `ep-09.fountain` & `ep-10.fountain` | Ep 9 L688; Ep 10 L56, L665, L743 | Tidal Exchange dais `three-step` vs `seven-step`; Callum's override `B-flat` vs `C-sharp`; Desmond claiming he gave the Lead Warden `my good cufflinks` vs Ep 9 acoustic charts; Jules saying `half your hair turned white` vs `a streak`. | Harmonized to `seven-step`, `C-sharp override`, `my best acoustic charts`, and `a streak of your hair turned white`. |

### 5. Zero-Tolerance Hygiene & Copyediting
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-01`..`ep-10` | Headers / Footers | Non-standard headers (`Credit: Episode 102`, `Episode: Episode 08`, `Draft date: Season 1, Episode 06`) and `END OF EPISODE ...` footers matching meta-leakage regexes. | Normalized headers to clean Fountain `Episode: 101`..`110` format and footers to `FADE OUT.` (preserving `END OF SEASON ONE.` on Ep 10). |
| `ep-02.fountain` | L188, L547 | Meta-leakage `from Episode 01` in action prose; punctuation spacing glitch `FORECLOSURE ,  HARKER`. | Replaced with `she smuggled out of the stone chamber` and `FORECLOSURE: HARKER`. |
| `ep-03`, `ep-07`, `ep-09` | Ep 3 L39; Ep 7 L579; Ep 9 L423 | Typos: `uncapps`, `Verdrigris-stained`, `gutteral`. | Corrected to `uncaps`, `Verdigris-stained`, `guttural`. |
| `ep-08.fountain` | L112 | Meta-leakage title card `EPISODE EIGHT: "TERMS OF THE COMPACT"`. | Removed, retaining clean `TITLE CARD: BRAKEFIELD CONSERVATORY`. |
| `ep-09.fountain` | L7, L55, L57, L333, L470, L670, L793 | 7 lines wrapped in stray Markdown bold `**...**`. | Stripped all `**` wrappers to clean Fountain act headers and `FADE OUT.`. |

---

## Final Seal Verification

- **Bundle Location:** `benchmarks/w13_brakefield_conservatory/clean_gold/`
- **Files Sealed:** `clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, `clean_gold_audit_report.md`
- **Leakage Scan:** `extended_leakage_scan(st.full_text) == []` (0 hits)
- **Strict Hygiene Scan:** 0 hits across all 10 episodes
- **Clean-Gold SHA-256:** `aa0bdcf99b1c6fb89bd5a530b665c02b75830ba8051f8cd9e7bec4c147167369`
- **Verdict:** Ready for immutable Track-A 96-QA and Track-B 3x48 MMB-48 generation.
