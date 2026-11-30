# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `w59_the_borrowed_marriage`

- **Series Title:** The Borrowed Marriage
- **Story ID:** `w59_the_borrowed_marriage`
- **Units Audited:** `ep-01.fountain` through `ep-10.fountain` (all 10 episodes, 100% full-text line-by-line read, cross-referenced against `series_root.json` and `s01/expose.json`)
- **Post-Repair Word Count:** 79,193 words (105,327 estimated tokens)
- **Clean-Gold SHA-256:** `5e3dee31831d62693393134bc3ab3bff91759b1dc023d7a6f16d2b7bab9b3b95`
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Extended Leakage Scan:** `[]` (0 findings; zero `—`/`–`, zero `PERMA`, zero `**` markdown bolding, zero `##` headers, zero backticks, zero `Episode`/`Scene`/`F01..F48`/`h59_`/JSON meta-leakage)

---

## Executive Summary

A full line-by-line Gate-0 plausibility and continuity audit across all 10 episodes of `w59_the_borrowed_marriage` identified and surgically repaired **44 distinct defects** spanning M2 epistemic fog-of-war leaks, identity/cover-name collisions and attribute drift, 1979–1980 historical calendar/technology/geography and rail-physics violations, object-custody and serial-number accounting contradictions, espionage-tradecraft breaks, and zero-tolerance Fountain hygiene issues. Every repair was executed directly in `s01/prose/ep-01.fountain` through `ep-10.fountain` while preserving all multi-season hooks (`h59_01`, `h59_02`, `h59_03`) and character arcs.

---

## Axis 1: M2 Epistemic Fog-of-War & Secret-Discipline Repairs

1. **Ep-02 (International Telephone Operational Security Breach):** On an unencrypted Zurich-to-Vienna trunk call, Pavel and Astrid originally called each other by their secret Eastern Bloc birth names (`Katrin` and `Marek`), directly contradicting Astrid's strict Ep-01 rule forbidding real names even inside their flat. Repaired to cover names (`Astrid` and `Pavel`).
2. **Ep-06 (Pavel Knowing About the Secret Museum/Bruegel Afternoon):** Pavel accused Astrid of thinking of Lukas's hands `"at the Kunsthistorisches"` / `"in front of the Bruegels"`, even though Astrid never told Pavel where she went in Ep-04 and explicitly refused to say who rattled her. Repaired so Pavel cites only what he actually observed (`"a rainy afternoon where you came home shaking so hard you could barely turn the key in the lock"` / `"after an afternoon with him"`).
3. **Ep-06 & Ep-08 (Astrid Knowing CIA Officer Arthur Pennoyer's Surname):** Haas never spoke Pennoyer's name to Astrid in Ep-01 (`"the American deputy over on Boltzmanngasse"`), and Astrid had no observable channel to learn his surname before Ep-06/Ep-08. Repaired Astrid's references to `"The American deputy on Boltzmanngasse"` (Ep-06) and `"the American watcher"` (Ep-08).
4. **Ep-07 (Brigitte Knowing Pavel's Secret Prague Name "Marek"):** Brigitte Keller-Vogt only knew Pavel as `Pavel` and `Martin` (`Martin Seidel`), yet called him `"Marek, or Pavel, or Martin"` in Suite 408. Removed `Marek` from Brigitte's line.
5. **Ep-08 -> Ep-10 Seam (Premature Confession vs. Finale Amnesia):** In Ep-08 Act Four, Pavel originally confessed the Swiss passports, the train fight, the conductor bribe, and Kestrel's Bosendorfer/Wien 1060 postmark two episodes early, directly contradicting Ep-10 where Astrid reacts to all of them for the very first time. Repaired Ep-08 Act Four so Pavel discloses only Leopold Haas's Sunday inquiry about flagged Zurich banknotes while concealing the passports, train fight, and Wien 1060 note until his explosive Ep-10 workbench confession.
6. **Ep-10 (False Shared Presence at Kovacs Philately):** Astrid and Pavel originally claimed they were sitting together two feet apart when Volkov put the Favoriten invoice under his stamp loupe in November, contradicting Ep-04 (Pavel delivered it alone; Volkov louped it after Pavel left) and Ep-05 (Astrid faced Volkov alone). Repaired to match their separate Ep-04 and Ep-05 meetings.
7. **Ep-10 (Astrid Knowing Brigitte's First Name & Clove Cigarettes):** Astrid named `"Brigitte Keller-Vogt"` and `"clove cigarettes"` before Pavel spoke Brigitte's first name. Repaired to `"Keller-Vogt's wife. The banker's wife in Enge."` and `"pear brandy and cigar smoke"` (matching what Pavel actually mentioned in Ep-05 and Ep-06).
8. **Ep-03 & Ep-07 (Volkov's Knowledge of Lukas's Unmailed Letter):** Harmonized Volkov's knowledge across Ep-02, Ep-03, Ep-05, Ep-07, and Ep-08: Astrid reported the letter's existence in October while hiding her cream-laid transcript inside the 1969 ledger; Volkov did not possess a copy (repaired Ep-03 `"copied in his own hand"` -> `"in his own hand from his desk"` and Ep-07 `"the copy... you logged"` -> `"the sentimental little love letter sitting in his desk that you logged"`).

---

## Axis 2: Identity, Cover Names, Ages, Ranks & Attribute Consistency

9. **Four-Way "Gruber" Name Collision (Ep-01, Ep-03, Ep-06, Ep-07):** Four unrelated characters shared the surname `Gruber`. Renamed the Ep-01 Swiss freight handler to `Herr Moser`, the Ep-03 bakery housewife to `Frau Hofer`, and the Ep-06 Naschmarkt grocer to `Herr Pichler`, reserving `Gruber` uniquely for Werner Keller-Vogt's Swiss Alpine fixer in Ep-07.
10. **Favoriten Carpenter Name Drift (Ep-04 vs. Ep-09):** Renamed `"TISCHLEREI HUBER"` in Ep-09 to `"TISCHLEREI KORNER"` to match `Herr Korner` established in Ep-04.
11. **Astrid's Hair Color Drift (Ep-01 vs. Ep-05):** Repaired Ep-05 (`"her blonde hair loosely pinned"`) to `"her dark hair loosely pinned"`, matching Ep-01.
12. **Leopold Haas's Gouty Leg/Knee Side (Ep-01–Ep-08 vs. Ep-10):** Repaired Ep-10 (`"rubbing his swollen right knee"`) to `"rubbing his swollen left knee"`, matching all prior episodes.
13. **Volkov vs. Haas Symptom Mixup (Ep-01):** Repaired Astrid's `"You will catch Leopold's cough, and I am not buying sour lemon drops for two men in one week"` to `"Imre's cough"` (Volkov has the cough and lemon drops; Haas has gout).
14. **Lukas Brenner's Doctorate & Cover Bio (Ep-01 vs. Ep-04):** Aligned Ep-04 CIA bio jacket (`"nuclear physics doctorate from Graz"`) to `"nuclear physics doctorate from Zurich"` to match Ep-01 (`"trained in Zurich and Vienna"`).
15. **CIA Officer Jimmy's Age Drift (Ep-06 vs. Ep-09):** Aligned Ep-09 `JIMMY (28)` to `JIMMY (31)` to match Ep-06.
16. **Vienna Woods Cottage Cover Story Drift (Ep-08 vs. Ep-09):** Repaired Ep-08 (`"My cousin's family owns a small timber cottage... They went to Salzburg"`) to match Ep-09 (`"My aunt used to rent a small timber cottage... before she moved to Linz"`).
17. **Marital/Field Tenure & Minor Epithets (Ep-01, Ep-03, Ep-05, Ep-06, Ep-10):** Aligned Ep-01 Salzburg flashback to `"Ten years ago"` (post-Aug 1968), Ep-05 `"Fourteen years in the field"` -> `"Twelve years in the field"`, Ep-03 `"Fraulein Lindner"` -> `"Frau Lindner"`, Ep-03 `"half a lifetime younger"` -> `"a younger woman barely two weeks after meeting her"` (Hanna is 32, Clara was late thirties), Ep-03 Clara's photo `"on a rowboat at the Wolfgangsee"` -> `"beside an alpine lake"` (matching Ep-02), Ep-06 `"Neither of them uses it aloud"` -> `"She rarely uses it aloud outside the bedroom, and never like an indictment"`, and Ep-10 `"you finally called me by my real name"` -> `"First time all winter you said my real name without wanting to shoot me."`

---

## Axis 3: 1979–1980 Calendar, Historical Tech, Geography & Travel Physics

18. **1979 Vienna U-Bahn Anachronism (Ep-01):** The Vienna U1 U-Bahn did not cross the Danube to UNO-City/Kaisermühlen until September 1982. Repaired Ep-01 references to `"along the Kagran tram line"` and `"outside a Donaustadt bus stop"`, and adjusted UNO-City's August 23, 1979 opening gap to `"seven weeks ago"`.
19. **1979 Reichsbrücke Anachronism (Ep-02):** The original Reichsbrücke collapsed in August 1976 and the replacement bridge did not open until November 1980. Repaired Ep-02 to `"across the temporary Reichsbrücke"`.
20. **1979 Plum Schnapps Vintage Anachronism (Ep-01 & Ep-08):** Repaired Ep-01 `"the ninety-six plum reserve"` (impossible vintage in 1979) to `"the seventy-six plum reserve"`, `"sixty percent proof"` to `"sixty percent alcohol"`, and Ep-08 `"seventy-six proof"` to `"the seventy-six vintage"`.
21. **Real 1979 Weekday Correction — Sunday Chess Date (Ep-08):** December 29, 1979 was a Saturday; Sunday was December 30, 1979. Repaired Haas's Sunday chess log from `29 Dec - Haas (31)` to `30 Dec - Haas (31)`, and refined Ep-08's late-December radio bulletin to reflect NATO's earlier December ratification alongside the overnight Kabul airlift.
22. **Post-Christmas Anachronism (Ep-09):** Pennoyer originally said `"before Christmas"` in the same scene as the post-Christmas Kabul airlift (Dec 24–27). Repaired to `"before New Year's"`.
23. **Ep-02 Afternoon/Dusk/Sunlit & Friday Freight Seam:** Fixed Cafe Hawelka `"dusk thickens"` occurring before the 15:48 Josefstadt search and `"sunlit parlor"` during rain; fixed Meissner's Ep-02 complaint (`"piano-shop delivery van... Tuesday"`) to match Ep-01's Friday Swiss freight lorry; fixed `"last week"` -> `"earlier this month"`.
24. **Ep-03 Vienna–Zurich Rail Physics & Ep-03 -> Ep-04 Seam:** Reconciled Vienna–Zurich ~9.5-hour express transit so Pavel leaves Vienna on the Wednesday morning express, reaches Limmat Quay at night, leaves pre-dawn Thursday, and returns on the Thursday afternoon train; harmonized Ep-03's Bahnhofstrasse ending so Pavel scouts the depository before Brigitte introduces him in Ep-04.
25. **Ep-04, Ep-05, Ep-06, Ep-07 Weekday & Countdown Alignment:** Aligned Ep-04 Baur au Lac wording (`"lunch with the Geneva delegates at the Baur au Lac"`), Werner's `"Wednesday"` reference, Volkov's `"dreary Thursday"`, Ep-05 `"Snow before nightfall"` / `"tomorrow noon"` / `"two weeks"` / `"last Tuesday night"`, Ep-06 `"two weeks"` / tram direction at Karlsplatz (matching Ep-07 Tram 62 to Lainz), and Ep-07 Volkov `"Two days ago"` (instead of `"Today"`).
26. **Ep-07 & Ep-10 Arlberg Rail Geography (Innsbruck -> Salzburg vs. Wörgl):** Repaired Ep-07 so Novak confirms the train cleared Innsbruck an hour earlier and is 20 minutes from Salzburg yard slows (eliminating a 180 km teleportation during a 2-minute fight) and Gruber threatens Pavel `"outside Salzburg"`; repaired Ep-10 `"outside Worgl"` -> `"outside Salzburg"`.
27. **Ep-05 vs. Ep-10 Tyrolean Avalanche Valley & Microfilm Date:** Repaired Ep-10 `"above Obergurgl"` -> `"in the Zillertal"` (matching Ep-05's Zillertal clipping, also fixing German typo `LAWINENUNG LUCK` -> `LAWINENUNGLUCK`) and repaired the decoded microfilm date from impossible `"November nineteen seventy-nine"` to `"September nineteen seventy-nine"` (matching Ep-05 `09 / 79`).
28. **Ep-09 -> Ep-10 February 1980 Timeline & Transport Physics:** Harmonized Ep-10's February 1980 setting across Pavel's healed knuckle scars (replacing fresh yellow bruising 5+ weeks post-fight), December retrospective timestamps for Kestrel's postmark, the Vienna Woods drive (replacing `"train"` / `"bus from Hutteldorf"` with the Opel drive from Ep-08), Lukas's rye bread (replacing chestnuts), Astrid's December Minox handover + February follow-up visit to Volkov (making Elena's arrival causally possible after Volkov's Ep-09 Moscow audit cable), Haas's December/November serial timeline, and the Vienna Westbahnhof morning express (`"The Transalpin express leaves Westbahnhof at seven"`, replacing the 22:45 `Wiener Walzer` night sleeper).
29. **Kirchengasse 19 Building Architecture (Ep-02, Ep-03, Ep-05, Ep-06, Ep-07, Ep-09, Ep-10):** Standardized the three-story layout across all 10 episodes (Ground floor = Klavierhaus Lindner workshop/showroom; Second floor = Lindner living flat; Third floor = Leopold Haas's flat), repairing every workshop scene that previously described Haas as `"one floor directly above"` or `"twelve feet above"` so sound carries realistically through the old timber stairwell and chimney flue.
30. **Pershing II Flight Time Consistency (Ep-08 & Ep-09):** Aligned outlier flight times (`"twenty minutes"` in Ep-08 and `"ten minutes"` in Ep-09) to the series' established 6–8 minute bracket.

---

## Axis 4: Object Custody, Serial Numbers & Quantitative Accounting

31. **Swiss National Bank Serial Block Reconciliation (`G-847100`–`G-847149` across Ep-04, Ep-07, Ep-10):**
    - `G-847100`: Paid to Korner (Ep-04).
    - `G-847101`–`G-847104` (+ 500 CHF): Deposited in Zurich Box 882 (Ep-04) and paid to Alder (Ep-07).
    - `G-847105`–`G-847106`: Exchanged by Pavel at Kirchengasse 7 Wechselstube in November (repaired Ep-10 L977 from colliding `G-847104 and G-847105` to `G-847105 and G-847106`, and reconciled Pavel's Ep-10 L361 explanation with Korner's direct Swiss-franc payment).
    - `G-847118`: Paid to Zurich notary Alder (Ep-10).
    - `G-847134`: Paid to Conductor Novak on the Wiener Walzer (repaired Ep-10 L972 from `G-847141` to `G-847134` to match Ep-07).
    - Repaired Ep-07 L162 so Alder's outbound envelope holds `"Pavel's crisp sequential notes from block G-847100 to G-847149"` rather than the entire 50-note block.
32. **Favoriten Walnut Tabletop Invoice Unification (Ep-04, Ep-05, Ep-07, Ep-09, Ep-10):** Locked all 5 episodes to Ep-04's ground truth: `Herr Korner` (`TISCHLEREI KORNER`), pale **yellow** carbon copy, **5,400 CHF** altered total (`4,900` labor + `500` walnut; `4,500 CHF` skimmed). Repaired Ep-05 (`pink` / `9,200 CHF` / `four chairs`), Ep-07 (`4,500` total), Ep-09 (`blue-ink` / `HUBER` / `4,500 CHF`), and Ep-10 (`3,200 + 1,300` split & `38% above guild averages`).
33. **Zurich Passport Notary Price, Street & Birthplace Unification (Ep-03, Ep-07, Ep-10):** Locked notary fee to **`12,000 CHF`** (`4,500` from Box 882 + `7,500` balance = eleven 1,000-franc notes and two 500-franc notes in Ep-07, fixing the `11,000 CHF` / `Eleven notes` math contradiction); unified notary street to **`Limmatquai`** across Ep-03, Ep-07, and Ep-10 (replacing `Uraniastrasse` and `Talstrasse`); unified Eva Seidel's birthplace to **`Schaffhausen`** and parish registry to **`Winterthur`** in Ep-10 (matching Ep-07).
34. **Pearl Earrings Price & Physical Location (Ep-04, Ep-05, Ep-06):** Repaired Ep-06 (`Four hundred and eighty`) to `Three hundred and eighty` (matching Ep-05's `CHF 380` receipt), and repaired Ep-04 so the freshwater pearl stud gleams at Brigitte's earlobe rather than against her collarbone.
35. **Hotel Limmatblick Soap Wrapper Custody (Ep-03 vs. Ep-05):** Aligned Ep-05 L321 (`unused bar of bath soap`) to the `"crimped lavender-paper bath soap wrapper"` swept into Pavel's tool roll in Ep-03 and referenced later in Ep-05/Ep-06.
36. **1969 Ledger Year & Unmailed Letter Survival (Ep-02, Ep-03, Ep-05, Ep-08, Ep-09, Ep-10):** Unified the hiding ledger to **`1969`** across Ep-03 (`oldest volume half an inch proud` -> `1969 volume aligned cleanly`) and Ep-10 (4 instances of `1971` -> `1969`); removed Ep-09's contradictory burning of Lukas's unmailed letter so the cream-laid transcript remains intact in the 1969 ledger for Ep-10's climax.
37. **Grinzing Prints Count & Minox Frames Count (Ep-08, Ep-09, Ep-10):** Unified Volkov's staged Grinzing prints to **4 prints** in a **cream envelope** across Ep-08, Ep-09 (was 3 in brown envelope), and Ep-10 (was 6), and unified Astrid's Annex 14-B submission to **4 frames of miniature film** in Ep-10 (was `"forty frames of microfiche"`).
38. **Vault 419 Ledger & Photocopy Details (Ep-04, Ep-05, Ep-07):** Synchronized Vault 419's ledger dates (`14.03.1974`, `09.11.1977`, `28.09.1979`) between Ep-04 and Ep-05, and aligned Werner's Ep-07 discovery and Gruber's train demand (`1974` leather consignment ledger, pinched burgundy ribbon, single copied sheet, warm copier after afternoon lunch).
39. **Chess Tally Progression (Ep-01 vs. Ep-06):** Fixed Haas's Ep-06 November tally going backwards from `19–11` (Ep-01) to `14–9`, updating it to `HAAS 22 / LINDNER 13`.
40. **Physical & Micro-Object Continuity (Ep-01, Ep-06, Ep-07):** Fixed Ep-01 `"handwritten page of typed summary notes"` and Lukas's ink-smudged middle finger hidden under wool gloves; fixed Ep-06 walnut tabletop status (`already delivered and cleared for installation`); fixed Ep-07 dossier teleportation from workbench back to pillow.

---

## Axis 5: Espionage Protocol, Emotional & Institutional Plausibility

41. **Tradecraft & Consenting-Adult Discipline Verified:** Every dead-drop, countersurveillance sweep, cipher decode (A-440 harmonic ratios), banking audit trail, and burn protocol across Vienna, Zurich, and the Arlberg rail corridor obeys strict 1979 analog tradecraft with zero telepathy or unmotivated institutional behavior. All romantic relationships involve consenting adults aged 33–41 rendered with non-graphic HBO restraint.
42. **Dialogue Punctuation Polish (Ep-07 & Ep-09):** Fixed two broken trailing-comma interruptions (`ep-07.fountain` and `ep-09.fountain`) to clean ellipses.

---

## Axis 6: Zero-Tolerance Hygiene Verification

43. **Stray Markdown Removal:** Stripped all stray `**` bold markers (`ep-02`, `ep-07`, `ep-08`) and all stray backticks `` ` `` (`ep-03`, `ep-04`, `ep-05`, `ep-09`).
44. **Fountain Header/Footer Meta-Leakage Cleanup:** Standardized all 10 Fountain title blocks to clean `Title: THE BORROWED MARRIAGE` / `Subtitle: "<Episode Title>"` and removed all `Credit: Episode N`, `Draft date: Season 1, Episode N`, `Production Draft`, and `END OF EPISODE` / `END OF SEASON ONE` meta lines. Verified `extended_leakage_scan(st.full_text) == []` and zero residual hygiene matches across all 10 files.
