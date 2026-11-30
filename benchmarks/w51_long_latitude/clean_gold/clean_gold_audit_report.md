# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `w51_long_latitude` (*Long Latitude*)

- **Series ID:** `w51_long_latitude`
- **Title:** *Long Latitude* (Season 1, Episodes 1–10)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Word Count (Post-Repair):** 88,231 words (~117,347 estimated tokens) across 10 units (`ep-01.fountain` .. `ep-10.fountain`)
- **Clean-Gold SHA-256:** `d55bc8c37a4bc2e24732a099bf59a637ffc024c6c13941d6e714e4b5dfb1465d`
- **Zero-Tolerance Hygiene Verification:**
  - `extended_leakage_scan(st.full_text)`: **PASS (0 hits)**
  - Em-dash (`—`) count: **0**
  - En-dash (`–`) count: **0**
  - `PERMA` leakage count: **0**
  - Meta/episode/prompt leakage: **0** (1 stray `"Episode 7"` reference in `ep-10.fountain` repaired)
  - Truncated lines / trailing commas: **0** (4 repaired across `ep-03` and `ep-08`)
  - Rating compliance: **Strictly PG-13**

---

## Executive Summary

All 10 episodes of *Long Latitude* (`s01/prose/ep-01.fountain` through `ep-10.fountain`), along with `series_root.json`, `s01/expose.json`, and `s01/entities.json`, were audited in full line-by-line across all six Gate-0 plausibility and continuity axes.

The underlying narrative architecture, moral symmetry, linguistic worldbuilding, and slip-current transit skeleton (`Day 0 -> 3.4 -> 7.5 -> 13.0 -> 19.2 -> 22.0 -> 25.4 -> 27.3 -> 27.9 -> 28.9`) are exceptionally strong. However, full cross-episode auditing uncovered **64 genuine defects across all 10 episodes**, including:
- **1 critical meta-leakage** (`"Episode 7"` in `ep-10.fountain` action prose).
- **1 physical teleportation / Ep 9–10 seam contradiction** (Tamsin-4 physically standing on Pelagic's bridge at the end of Ep 9 and instantaneously standing inside Nai-Keth Clinic Dome Three at the start of Ep 10; plus duplicate manual helm key handoff and overlapping 90-second countdown clocks).
- **6 M2 Epistemic Fog-of-War leaks** (characters knowing private numbers, transcripts, secret waivers, or offstage events before learning them).
- **18 timeline, slip-current transit, and ballistic drift math errors** (including Mateo claiming Pelagic is "6.2 days out from Korr-Dal" while sitting inside Korr-Dal, "four days ago" repeated across Ep 4 for events 10 and 6 days earlier, Ep 7's 48-hour ultimatum vs Ep 8's 14h22m remaining clock after 1.9d transit, Ep 8's 3-minute conversation inside a 40-second breaker drop, Ep 9's "10 days shaved" vs actual 4 days shaved, and Ep 9–10 "two/three hours ago" for events 14–15 hours earlier).
- **16 object custody, hardware, and quantitative accounting mismatches** (slip-lane numbers `Lanes 1–3 / Gate Three` in Ep 6 vs `Lanes 4, 7, 9` in Ep 5; 4 dead sailors' clan origins & Taroq's age `19` vs `21` across Ep 8–10; `Clinic Dome Four` vs `Clinic Dome Three`; port vs starboard ballast; Solberg's latency numbers `390/400/1.1s` across Ep 3, 4, 9; Mateo's manifest date slip `30` vs `51` years; Torren's wife's death `11` vs `4` years ago; guild copper foils vs Mateo's uncatalogued foil; Tamsin's brass data-seal vs Oskar's micro-prism).
- **7 kinship, rank, and character-continuity contradictions** (Scholar Torren calling Proctor Savraq `"My sister-in-law"` in Ep 7; Daroq dropping `"Doctor"` for the "first time" in both Ep 2 and Ep 3; Mateo telling Solberg `"You never mentioned [partial stabilization] before"` in Ep 9 after discussing it in Ep 3, 4, and 7; Daroq calling Auditor Deschamps `"Dr. Deschamps"` in Ep 8; Serafim's `"great-grandfather"` vs `"grandfather"` and `"first"` vs `"second"` Winnowing in Ep 1; Sola-Nai's uncle's shawl wrist-flick `left` vs `right` wrist and `40 years` vs `7 years`).

Every genuine defect has been surgically repaired directly in `s01/prose/ep-01.fountain` through `ep-10.fountain`, verified by re-scan, and sealed into the immutable Clean-Gold bundle.

---

## Axis-by-Axis Audit & Repair Ledger

### 1. M2 Epistemic Fog-of-War
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-02.fountain` | L778 vs L605, L783 | Solberg asks Tamsin-4 `"Your baffles dropped twelve degrees?"` in the tea salon even though she only spoke `"twelve degrees Celsius"` privately to Sola-Nai in the Diagnostic Loom Chamber. | Updated Tamsin-4's L778 dialogue to explicitly state `"my internal core dropped twelve degrees"` before Solberg reacts. |
| `ep-03.fountain` | L570 vs L171 | Solberg quotes Mateo's `"safe inside a locked cupboard"` line from the Tidal-Dome Pump Chamber even though Solberg returned to Pelagic at L171 before the hearing began. | Grounded Solberg's knowledge cleanly: `"Mireille uploaded your pump-chamber ruling transcript to the ship's docket while you were clearing the storm-lock. I read it waiting for you."` |
| `ep-04.fountain` | L609 vs L591, L691 | Yael tells Daroq she heard Oskar's recording from Tamsin-4 `"ten minutes ago"`, contradicting L609 describing the relay coming online at that exact moment while Tamsin-4 was still on the buoy. | Revised L609 so the boosted static cuts across from Nkechi's `"newly restored relay buoy"`, giving Tamsin-4 full transit time back aboard to share the recording first. |
| `ep-05.fountain` | L1056 vs L1060 | Nkechi remarks over comms about `"high-ranking envoys"` at Buoy Four even though Mateo never mentioned Envoy Osei on the intercom. | Added `"we have a senior Compact envoy waiting on us at the buoy"` to Mateo's intercom order at L1056. |
| `ep-07.fountain` | L1137 vs L872 | Renjiro volunteers `"Dual verification ready"` despite Solberg's `RECOMMENDED DUAL HELM VERIFICATION` conditional waiver being strictly encrypted and secret from Renjiro until Ep 9. | Changed Renjiro's line to routine astrogation phrasing (`"Manual helm backup ready whenever you call it."`). |
| `ep-09.fountain` | L368–375 | Mateo says `"You never mentioned it before"` when Solberg brings up partial stabilization, contradicting three prior conversations (`ep-03:604`, `ep-04:443`, `ep-07:838`). | Rewrote the exchange so Solberg announces his map is finished and Mateo recalls `"You told me it was only borrowed time."` (Also aligned `"two-hour"` -> `"four-hour"` procedure with `ep-07:840`.) |

### 2. Timeline, Orbital/Transit Physics & Physical Continuity
- **Verified Master Cumulative Clock:** Day 0 (Terebinth, Ep 1) -> Day 3.4 (+3.4d, Nai-Keth, Ep 2) -> Day 7.5 (+4.1d, Shoal-Port Nine, Ep 3) -> Day 13.0 (+5.5d, Sector 14-Null Buoy, Ep 4) -> Day 19.2 (+6.2d, Bastion Korr-Dal, Ep 5) -> Day 22.0 (+2.8d, Neutral Buoy Four, Ep 6) -> Day 25.4 (+3.4d, Nai-Keth Cordon, Ep 7) -> Day 27.3 (+1.9d, Neutral Buoy Four-West, Ep 8) -> Day 27.9 (+0.6d, Nai-Keth Debris Perimeter, Ep 9 & Ep 10 Act 1–2) -> Day 28.9 (+24h post-op, Ep 10 Act 3–4).
- **Verified Refugee Convoy Ballistic Countdown:** 18d 4h (Ep 6, Day 22.0) -> 14.6d (Ep 7, Day 25.4) -> 12.7d (Ep 8, Day 27.3) -> 12.1d minus 4.0d from blown tether seals = 8d 2h (Ep 9, Day 27.9) -> 6d 4h 19m after +1d elapsed & companion-star gravity bend (Ep 10 Act 4, Day 28.9).

| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-01.fountain` | L575 | Serafim tells Drobny he took `"the first Winnowing twenty years ago"`, contradicting L524 (`"the first Winnowing forty years ago"`). | Changed to `"the second Winnowing twenty years ago"`. |
| `ep-02.fountain` | L119 | Stray weekday `"since Tuesday"` inconsistent with Ep 5/6/8 calendar. | Changed to `"since Terebinth"`. |
| `ep-04.fountain` | L52 | Renjiro says `"Whoever signed the administrative scrub back at Shoal-Port Nine"` (it was signed by Founders 80 years ago, merely uncovered at Shoal-Port Nine). | Changed to `"whoever signed the administrative scrub we uncovered at Shoal-Port Nine"`. |
| `ep-04.fountain` | L192 | Oskar says his last visitor came in `"year fifty-one"` of the 80-year scrub yet says `"Eleven years since my last visitor"` (`80 - 51 = 29`, not `11`). | Corrected `"year fifty-one"` -> `"year sixty-nine"` (`80 - 69 = 11`, squarely within Oskar's 39-year watch). |
| `ep-04.fountain` | L310, L489, L631, L824 | Four separate references called Nai-Keth (9.6d ago) and Shoal-Port Nine (5.5d + 14h tide-lock = ~6d ago) `"four days ago"`. | Corrected Nai-Keth references (L310, L631, L824) to `"ten days ago"` and Shoal-Port Nine (L489) to `"six days ago"`. |
| `ep-05.fountain` | L60, L147, L233, L510, L801 | Day 19.2 cumulative misstated as `"six weeks"` (L147, L510), Nai-Keth (15.8d ago) called `"Three weeks ago"` (L233), awkward `"Until three weeks ago"` (L801), stray `"Tuesday"` (L60). | Harmonized to `"three weeks"` (L147, L510, L801), `"Sixteen days ago"` (L233), and `"weekly check"` (L60). |
| `ep-05.fountain` | L577 | Sitting inside Bastion Korr-Dal, Mateo says `"Pelagic is six point two days out from Korr-Dal"`. | Fixed to `"Pelagic just burned six point two days getting here to Korr-Dal, and Nai-Keth is still three point four days away along the inner slip-lane."` |
| `ep-06.fountain` | L199 | Osei claims Terebinth had no sectarian child deaths `"in four generations"` (taper-enzyme is 42 years old, ~2 generations). | Changed to `"in forty-two years"`. |
| `ep-07.fountain` | L424 | On Day 25.4, Mireille calls Terebinth `"Two weeks ago"`. | Changed to `"Twenty-five days ago"`. |
| `ep-08.fountain` | L33, L242, L354 | Ep 7's 48h ultimatum minus 45.6h transit left 2h20m, yet Ep 8 opens after 7+ hours of court with `14h22m` remaining. | Reconciled explicitly: Proctor Savraq granted a one-time `"twenty-four-hour court extension"` (L33), Osei hopes Vessar agreed `"to extend the ultimatum clock again"` (L354), and Solberg's `"fourteen hours"` -> `"ten hours"` (L242). |
| `ep-08.fountain` | L149, L266, L328, L365 | Ep 6 Buoy Four (5.3d ago) called `"two days ago"` (L149, L328) and `"last Tuesday"` (L365); Ep 7 Nai-Keth called `"Tuesday"` (L266). | Updated to `"five days ago"` (L149, L328), `"at Neutral Buoy Four"` (L365), and `"No wider than Nai-Keth"` (L266). |
| `ep-08.fountain` | L633, L749 | Mateo and Tamsin-4 hold a ~3-minute dialogue inside a `"forty-second"` breaker drop before the white grow-lights snap back on. | Clarified that the outer neutral relay resets in 40 seconds (`DURATION 00:00:40`) while conservatory lighting stays on amber emergency draw during the `"three-minute ballast bleed cycle"`. |
| `ep-09.fountain` | L45, L175, L427, L559, L702, L784 | Radio lag `"6.4 seconds"` vs Ep 8 `"4.2 seconds"` (L45); waiver `"48 hours ago"` vs `60 hours` (L175); Buoy Four `"4 days ago"` vs `6 days` (L427); Korr-Three & ballast vent `"1–2 hours ago"` vs `14 hours` (L559, L784); blown seals `"shaved ten days"` vs actual `4 days` (L702). | Corrected all six numerical/temporal mismatches (`4.2s`, `60h`, `6 days`, `14 hours`, `four full days`). |
| `ep-09.fountain` & `ep-10.fountain` | Ep 9 L1180–1246; Ep 10 L58–326 | **Physical teleportation & Ep 9/10 seam contradiction:** Tamsin-4 stood on Pelagic's bridge at `01:18` in Ep 9 and physically inside Clinic Dome Four at `00:38` in Ep 10; Ep 9 ended with Pelagic already broadside and Sola-Nai mid-speech while Ep 10 rewound to `01:26` with a second manual helm handoff. | Aligned Ep 9 ending so Pelagic accelerates out of debris shadow as Sola-Nai's opening chord rises (`01:16`); placed Tamsin-4 on Pelagic's bridge in Ep 10 connected to Clinic Dome Three via unlagged tightbeam holo-link (`TAMSIN-4 (ON HOLO)`); framed Ep 10 L85 as upgrading Renjiro from verification toggle to `"Primary manual helm authority"`. |
| `ep-10.fountain` | L194, L323, L357, L614 | Korr-Three incident called `"three hours ago"` (L194) and `"two days ago"` (L323, L357) vs actual `15 hours` / `"yesterday"`; Ep 7 waiver called `"last week"` (L614) vs `"four days ago"`. | Fixed all four timestamps (`"fifteen hours ago"`, `"yesterday"`, `"four days ago"`). |

### 3. Object Custody & Quantitative Accounting
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-01.fountain` | L164 | Checksum delay `"eleven days past the grace margin"` conflicted with Ep 2 `"fourth quarterly"` & Ep 3 `"three consecutive... over nine months"`. | Clarified `"You have dodged three consecutive quarters and you are eleven days past the final grace margin."` |
| `ep-02.fountain` | L20, L25, L59 | Tamsin-4 bumped a `"chipped terracotta saucer"` aged 40 years, creating confusion with Ep 1's 382-year-old terracotta saucer from Soren-Three. | Distinguished Ep 2's artifact as `"a small salt-glazed clay dish"` (matching L33 `"salt-glaze ratio"`). |
| `ep-02`, `ep-04`, `ep-06`, `ep-08` | Ep 2 L1023; Ep 4 L550; Ep 6 L532; Ep 8 L495 | Tamsin-4's catalogued Mourner guild foils were ambiguously labeled `"Ilya Drobny's smuggled foil"` / `"uncatalogued"`, risking confusion with the single uncatalogued foil Mateo privately pocketed in Ep 1. | Clarified Tamsin's foils as `"the Mourner guild's"` / `"Terebinth"` foils, reserving the uncatalogued personal foil exclusively for Mateo's custody. |
| `ep-03.fountain` | L60, L66 | Nkechi claimed Mateo `"gave away two clean atmospheric scrubbers"` (they were rusty freight claims he split) and Mireille said he misdated the manifest by `"thirty years"` (Ep 1 L119: `"fifty-one years"`). | Repaired to `"ruled soft on two rusty atmospheric scrubbers"` and `"Your revision log also misdated the manifest by fifty-one years"`. |
| `ep-04.fountain` | L393, L396, L407, L440 | Solberg cited Shoal-Port Nine latency as `390 ms` (delta `22 ms`) vs Ep 3 L470 `400 ms`, and conflated Shoal-Port coriander with Terebinth's manifest. | Harmonized to `400 ms` (delta `12 ms`) and `"tripped your tongue on the quay at Shoal-Port Nine"`. |
| `ep-06.fountain` | L9, L23, L27, L65, L77, L163, L239, L389, L392, L873 | Sealed Sovari lanes changed from Ep 5's `Lanes Four, Seven, and Nine` to `Lanes One through Three` / `Gate Three`; L23 said `412 displaced shaft families` aboard Kestrel-Four alone vs `412 displaced miners and dependents` across 3 hulls. | Harmonized all occurrences to `Lanes Four, Seven, and Nine` / `Gate Nine` and aligned L23 to `three-hull convoy... 412 displaced miners and dependents`. |
| `ep-06.fountain` | L50 | Mateo's thermos lids described as `"plastic"` vs `"enamel"` in all other episodes. | Changed to `"enamel"`. |
| `ep-08.fountain` | L108, L659, L729–732, L889 | Torren's `"acoustic tapes"` vs Ep 5 `"brass wire"`; `"starboard brine"` vs L557 `PORT BALLAST`; Tamsin's loom link `"ten seconds"` vs Ep 2 `"three minutes"`; `"Statute Fourteen"` vs Ep 9 `"Statute Forty-Four"`. | Harmonized to `"brass wire recordings"`, `"port ballast brine"`, `"three minutes"`, and `"Emergency Statute Forty-Four"`. |
| `ep-09.fountain` | L57, L151, L187, L893, L929 | Dead sailors' origins swapped (`Maren of the Kiln` vs Ep 8 `Maren of Iron-Well`, `Kess of the Lower Kiln`, `Vor of Salt-Bench`); `"starboard ballast"` vs `"port ballast"`; Osei's latency chart contradicted Ep 3/4/7 numbers; Yael called Tamsin's brass data-seal a `"brass prism"` (confusable with Oskar's Nesh-Bight prism). | Harmonized all four sailor names/origins, `"port ballast line"`, exact Ep 3/4/7 baseline latency progression (`400ms -> 2.3s auditory recall -> 40% spike to 3.8s`), and `"brass data-seal"`. |
| `ep-10.fountain` | L65, L139, L144, L194, L208, L300 | `Clinic Dome Four` conflicted with Ep 5/7 `Clinic Dome Three`; Sola-Nai misstated `Maren of the Iron Terrace` and `Taroq, twenty-one winters` (vs Ep 8 `Iron-Well` and Ep 9 `nineteen years old`). | Harmonized to `Clinic Dome Three`, `Maren of Iron-Well`, `Vor of Salt-Bench, son of Dral`, and `nineteen winters`. |

### 4. Psychological, Cultural, Kinship & Diplomatic Plausibility
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-01.fountain` | L675 vs L498 | Serafim changed `"great-grandfather"` (L498) to `"grandfather"` (L675) in the same scene. | Harmonized L675 to `"great-grandfather"`. |
| `ep-02.fountain` | L975–977 vs `ep-03` L812–818 | Daroq used Yael's given name on Nai-Keth's gantry (`"first time he has used her given name aloud"`), contradicting Ep 3's entire salon exchange where Yael says `"That is the first time you dropped the 'Doctor.' You called me 'Doctor Ben-Ami' on an observation gantry"`. | Kept Daroq formal (`"Dr. Ben-Ami"`) at Ep 2 L975 so Ep 3's first-name milestone lands with complete continuity. |
| `ep-04.fountain` | L846 vs `ep-05` L278, `ep-07` L264 | Daroq said Torren was widowed `"eleven years ago"`, contradicting Torren's own letters/testimony (`"four winters ago"`). | Fixed Ep 4 L846 to `"widowed four years ago"`. |
| `ep-07.fountain` | L236, L252, L595 | Scholar Torren called Proctor Savraq `"My sister-in-law"` (hallucinated kinship); Sola-Nai's shawl-flick uncle called `"architect"` / `"forty years ago"` vs Ep 2 `"tending kelp nets... seven years ago"`. | Fixed to `"Proctor Savraq's pickets"`, `"My late grandfather was an architect"`, and `"tending kelp nets seven years ago"`. |
| `ep-08.fountain` | L443 | Daroq called Auditor Mireille Deschamps `"Dr. Deschamps"`. | Corrected to `"Auditor Deschamps"`. |
| `ep-09` & `ep-10` | Ep 9 L561; Ep 10 L148 | Sola-Nai's inherited shawl-flick attributed to her `"left wrist"` vs Ep 2/7 `"right wrist"`. | Harmonized both to `"right wrist"`. |

### 5. World Rules, Protocols & Override Consistency
- **Slip-Current Astrogation & Radio Lag:** Verified across all 10 episodes; no FTL instant jumps or instant comms; 4.2s optical/radio lag at Neutral Buoy corridor and 18-minute round-trip lag Korr-Dal <-> Nai-Keth consistent.
- **High Sovari Grammar & Uncut Debt:** Consistent throughout — no unilateral forgiveness tense; Witness-Scar Truce cleanly satisfies `Ledger of Living Witness` / `shav-korren` without violating Sovari linguistic ontology; Daroq's invented volitional subjunctive suffix (`Korr-vel-esh`) properly deferred to S02–S03.
- **Oru-Nai Braiding:** Consistently biological, strictly voluntary, medically verifiable, irreversible without host death (not digital immortality).
- **Neuro-Editorial Medicine & Synthetic Archive Thermodynamics:** Mateo's partial stabilization weld preserves Renata's associative cluster for 12–24 months before stronger relapse; Tamsin-4's emotional-contextual heat load obeys thermodynamic dissipation into port ballast brine.
- **Civilian Reparations Charter:** CSV Pelagic remains strictly unarmed (point-grid shields and maritime grapple arrays only); Mireille's White-Lamp Parley Charter Article 9C properly blocks Osei's Statute 44 seizure without Admiralty war-warrant.

### 6. Zero-Tolerance Hygiene
| Episode | Line(s) | Defect Found | Surgical Repair |
|---|---|---|---|
| `ep-03.fountain` | L980 | Trailing comma on interrupted dialogue (`sector relay, `). | Repaired to `sector relay...`. |
| `ep-05.fountain` | L1028 | Oxymoron (`"active passive sweep"`). | Repaired to `"continuous passive sweep"`. |
| `ep-08.fountain` | L753, L848, L977 | Three unfinished lines ending with trailing commas. | Repaired to `Simultaneously:`, `Halcyon...`, and `life...`. |
| `ep-09.fountain` | L231 | Double hyphen `--` in klaxon cue. | Cleaned to `PROXIMITY KLAXON: BARK! BARK! BARK!`. |
| `ep-10.fountain` | L625 | **Critical meta-leakage:** `"the encrypted Episode 7 conditional waiver file"`. | Repaired to `"the encrypted Nai-Keth conditional waiver file"`. |
| `ep-10.fountain` | L684 | Stray markdown bolding `**Border Camp Veridian**` inside spoken dialogue. | Cleaned to `Border Camp Veridian`. |

---

## Final Seal Confirmation

- **Bundle Path:** `/mnt/nvme/emobench/humaneness-long/longform-storytree/benchmarks/w51_long_latitude/clean_gold/`
- **Files Sealed:** `clean_gold_story.txt`, `clean_gold_units.json`, `clean_gold_meta.json`, `clean_gold_audit_report.md`
- **Clean-Gold SHA-256:** `d55bc8c37a4bc2e24732a099bf59a637ffc024c6c13941d6e714e4b5dfb1465d`
- **Gate-0 Verdict:** **100% CLEAN-GOLD VERIFIED** — cleared for Track-A 96-QA and Track-B 3x48 corruption.
