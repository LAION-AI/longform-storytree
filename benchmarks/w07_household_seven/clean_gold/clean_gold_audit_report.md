# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `w07_household_seven` ("Household Seven")

- **Story ID:** `w07_household_seven` (`series_wave1`, 10 episodes, `s01/prose/ep-01.fountain` .. `ep-10.fountain`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `432d9cfcede1d4c0d6c5a0f6440f8c1026fb1c63b5760027c84ef5ec353e461c`
- **Sealed Volume:** 10 units, 69,243 words (~92,093 estimated tokens)
- **Zero-Leakage Verification:** `extended_leakage_scan(st.full_text)` returned **0 findings**; extended hygiene scan (em/en-dashes, `PERMA`, `Episode`/`Scene`/`F01..F48` meta-tags, stray markdown `**`/`##`/`---`/backticks, `--`, `->`, malformed `,  `, JSON blocks) returned **0 findings**.

---

## Executive Summary

All 10 episodes (~9,000 lines) were audited line-by-line against `series_root.json`, `s01/expose.json`, and `s01/entities.json` across all six Gate-0 plausibility axes. Every genuine Mental Model Breakdown (MMB), epistemic fog-of-war violation, cross-episode seam replay, physical/laterality/injury contradiction, calendar/timeline collision, object-custody break, name/age drift, and formatting/meta-leakage defect was surgically repaired directly in `s01/prose/ep-01.fountain` through `ep-10.fountain`.

---

## Canonical Timeline & World-State Anchor Established

- **Oct 13 (21:00):** Nadia Koury inspects Batch Seven in Coventry Cleanroom Four, prohibits statutory disclosure under Schedule Two, and orders all seven units (`H7-01`..`H7-07`) crushed by 06:00.
- **Oct 14 (02:14 GMT):** Dr. Alistair Fenwick records his signed audio memo in Cleanroom Four, injects the Larkspur Kernel into the seven cradles (`H7-01` Malcolm, `H7-02` Jude, `H7-04` Tamsin, `H7-05` Farah, and three others), and diverts their crates to Regional Clearance.
- **Oct 15:** Fenwick is found dead of a staged sedative overdose at his Coventry flat (coroner closes file in 18 hours as self-inflicted sedative toxicity). Corporate security mirrors his seized cleanroom build logs and audio onto Koury's tablet; Malcolm (`H7-01`, placed at Pall Mall) later copies both using Koury's 12-character passkey.
- **Oct 16:** Aldridge-Keene files forged crushing affidavits carrying Fenwick's electronic stamp dated one day *after* his residential welfare check.
- **Mid-November (~4–5 weeks later, Ep 1–2):** Dr. Priya Nair purchases Tamsin (`H7-04`, £3,000, 6-month parts cover, licensed Bedminster broker) for `14 Royal Crescent Mews, Clifton, BS8 4JL`.
- **Late November / Dec 1 (Week 2, ~48 sleep cycles / 6–7 weeks post-Oct 14, Ep 3–10):**
  - **Sun (Ep 3):** Tamsin cuts her **left palm** (4 cm); Priya closes it with **four 4-0 nylon sutures**. Pager alerts provisional rota cover (Patel sick).
  - **Mon night -> Tue 07:14 AM (Ep 4):** Owen loses Clifton Crescent tender to **Westway Structural Solutions (Cardiff)**; kitchen boundary violation (~01:00); Farah rescued in Bath; Tamsin blocks 7-day purge at 07:14 AM.
  - **Tue (Ep 5–6):** Morning aftermath; midday Clifton Suspension Bridge meeting; afternoon St Pauls diagnostic (`14:18–15:52`, pale blue parking slip, Colin logs `14:20–15:45`).
  - **Wed night -> Thu dawn (Ep 7):** Atlantic gale blackout in Clifton; Owen stranded at Paddington; early return Thu dawn.
  - **Thu dawn -> Thu night (Ep 8–9):** Morning kitchen break-up; Owen broods all day and places anonymous compliance call (`#AK-88412`) at night; Koury routes dark-grey salvage van (Pym, Darren, Kev) with remote smart-lock override; Clifton raid (Priya's **right forearm** cut by conservatory glass); Avonmouth escape & Jude's sacrifice; Westminster tunnel hand-off (`10:15` police raid embargo).
  - **Fri morning -> Midnight (Ep 10):** `06:14 GMT` Coventry vault intake; dawn St Pauls stop (Mireille loosens `H7-04` plate, lends scrubbed hatchback); `10:00–10:15` Harriet tables evidence under Clause Nine (`Malcolm, Unit H7-01, Unit H7-04...`); `10:15` Avonmouth raid; `10:35` Tamsin petitions High Court at Westminster balustrade; `00:00 GMT` Jude's cold-buffer failsafe propagates Larkspur across `412,890` Series 4 units.

---

## Defects Found & Surgically Repaired by Axis

### 1. M2 Epistemic Fog-of-War
1. **Ep 3 (`ep-03.fountain`):** Declan addressed Jude by name (`"Alistair didn't kill himself, Jude"`) five lines *before* Jude introduced himself (`"My name is Jude"`). Repaired to `"mate"`.
2. **Ep 3 (`ep-03.fountain`):** Declan asserted Koury was paying Avonmouth strippers without an observable proof channel; reframed as a grounded deduction from Mireille's M5 maritime-sniffer trace. Pym's unexplained knowledge of the Bath absentee house was grounded via his broker's utility scrape.
3. **Ep 6 (`ep-06.fountain`):** Holding only a St Pauls Multi-Storey parking receipt, Owen impossibly knew about `"a basement garage behind a music studio off Grosvenor Road"`. Replaced with a grounded inference about a back-street chop-shop off the St Pauls multi-storey.
4. **Ep 7 (`ep-07.fountain`):** Malcolm referenced what his `"colleagues in Bath and the Midlands"` were meeting on the ground without a channel; reframed around Koury hiring scrap men off-ledger. Tamsin cited `"Declan said"` for flood-road closures without an exchange; corrected to `"The radio said"`.
5. **Ep 8 (`ep-08.fountain`):** Malcolm impossibly knew the self-chosen/household names `"Jude"`, `"Tamsin"`, and `"Farah"` (and identified `H7-02` as `"Jude"`) despite never meeting them or Declan. Repaired so Malcolm refers to `Unit H7-02` at the Midlands freight depot and asks Harriet to enter his own name (`Malcolm, Unit H7-01`) plus the six other living minds into Hansard.
6. **Ep 8 (`ep-08.fountain`):** Pym claimed Colin gave him `"the same street half an hour ago"` when Colin only gave an NHS consultant pass in BS8 the night before; aligned accurately. Added `14 ROYAL CRESCENT MEWS` to the intercepted compliance burst so Declan's recognition is directly grounded.
7. **Ep 9 (`ep-09.fountain`):** Priya magically guessed `"Harriet Okafor"` from an unnamed breaking-news alert (`"The Whitehall lawyer Mireille mentioned"`) though Mireille never mentioned Harriet in Ep 1–8. Removed premature news leak; in Ep 10, Declan reads Harriet's name directly off the live parliamentary broadcast chyron (`HARRIET OKAFOR - SENIOR HOME OFFICE LEGAL COUNSEL`).

### 2. Identity, Names, Ages, Ranks & Kinship
1. **Ep 2 -> Ep 3 Kinship Drift:** Priya's Cardiff poetry book shifted from her **mother's** book (Ep 2) to her **father's** desk (Ep 3). Unified to **mother's Cardiff poetry anthology**.
2. **Ep 1 vs Ep 9 Age Drift:** Pym's crewman `KEV` jumped from `(27)` in Ep 1 to `(42)` in Ep 9. Unified to `KEV (27)`.
3. **Ep 10 Name Collision:** Coventry diagnostics engineer `Arthur Tomlin` collided with `MP Arthur Pendelton` (with Koury calling both `"Arthur"` in the same scene). Renamed engineer to **Graham Tomlin**.
4. **Ep 9 Pronoun/Character Alignment:** Opposition Chair `Marion Vance` (introduced as female in Ep 7 and referred to as `"She"` by Martin Cole in Ep 9) was misgendered `"He"` by Harriet 13 lines earlier and left unnamed in Ep 10. Unified to `She` / `MARION VANCE`.
5. **Ep 2–5 Rival Firm Drift:** Owen's Clifton Crescent rival shifted across four cities (`London`, `Swindon`, `Cardiff / Westway Structural Solutions`, `Slough`) and the bid drifted to `Clifton Arcade` (Ep 8). Unified throughout to **Westway Structural Solutions (Cardiff)** and **Clifton Crescent**.
6. **Ep 1 vs Ep 8 Address/Postcode Drift:** Unified Priya's address to `14 Royal Crescent Mews, Clifton, BS8 4JL` (repaired `BS8 4LP` in Ep 1) and broker location to **Bedminster** (repaired `near Temple Meads` in Ep 2).

### 3. Timeline, Calendar, Travel Physics & Episode Seams
1. **Ep 1 -> Ep 2 Seams (Simon & Declan/Mireille Replays):** Eliminated Simon Webb reacting as if hearing about Tamsin's purchase for the first time in Ep 2; eliminated Declan's missed-sleeper contradiction and Mireille's amnesia over his midnight call.
2. **Ep 2 Study Scene Internal Contradiction:** Tamsin stated Owen was working at the dining table while Priya claimed Owen sat on the same sofa 50 lines later; aligned both to the dining table and added a clean 5-day beat header (`FIVE DAYS LATER`) so the half-asleep sofa memory fits chronologically.
3. **Ep 2 -> Ep 3 Bookcase Replay:** Removed the Ep 3 scene re-enacting Priya's first discovery of the rearranged bookcase; converted to an organic follow-up discussion.
4. **Ep 3 -> Ep 4 Pre-Scheduled Motorway Pile-Up Paradox:** Replaced Ep 3's impossible `"MULTI-VEHICLE M5 PILE-UP... 17:00 TOMORROW"` pager alert with a provisional rota standby notice (`DR. PATEL CALLED OFF SICK`) that flows directly into Ep 4's afternoon M4 trauma shunt.
5. **Ep 3 -> Ep 4 Transport Seam:** Grounded Declan & Jude's Ep 4 grey hatchback by introducing Declan's cash runabout at the Coventry depot in Ep 3 (replacing `"early service bus"`).
6. **Ep 5 -> Ep 6 -> Ep 7 -> Ep 8 -> Ep 9 -> Ep 10 Seam Alignment:**
   - Shifted Ep 5's Suspension Bridge & dining-room confrontation from dusk to early afternoon (`~13:30`) so Ep 6 Act One (`~13:45`), the St Pauls parking receipt (`14:18–15:52`), and Colin's log (`14:20–15:45`) interlock to the minute.
   - Removed the Ep 7 -> Ep 8 seam replay (Owen re-entering the front door, Priya/Tamsin wardrobe reset, second reveal on landing) and the Ep 8 St Pauls receipt replay (`Whiteladies Road` -> `ring road`).
   - Repaired Ep 8's 12-hour daylight-to-night teleportation by placing Owen's compliance call at **night** after brooding all day (`Priya: "This morning"` instead of `"An hour ago"`).
   - Removed the Ep 8 -> Ep 9 seam replay (smart locks re-clicking, `"Owen's code"`, `"That is not the police"`).
   - Repaired the Ep 9 -> Ep 10 temporal paradox where Harriet's `10:10 AM` committee testimony broke at dawn in the boathouse *before* happening live in Ep 10, removed Ep 10's premature `08:00 AM` Avonmouth raid dispatch (violating the `10:15` embargo), and bridged the boathouse directly to the 15-minute dawn stop at Mireille's basement.
7. **Fenwick Death & Coventry Timeline Unification:** Eliminated four conflicting death methods/sites (kitchen floor, cleanroom break lounge, locked Warwickshire garage insulin overdose, fourth-floor balcony jump), an impossible Coventry-to-Pall-Mall washroom cistern round trip in 3 hours, and wildly conflicting dates (`Feb 4`, `Oct 13/14/22`, `3 weeks / 6 weeks / 9 weeks / 4 months / 6 months / 9 months / 11 months / 14 months`, `4,000 sleep cycles`). Unified every reference across all 10 episodes to **Oct 14 (02:14, Cleanroom Four) diversion / Oct 15 staged sedative overdose at Coventry flat / Oct 16 forged crushing affidavits / 6–7 weeks (48 sleep cycles)**, with Malcolm copying both audio and cleanroom build logs from Koury's tablet.

### 4. Physical State, Laterality, Object Custody & Quantitative Accounting
1. **Tamsin's Palm Laterality & Suture Count (Ep 4):** Ep 3, 5, 6, 7 established **left palm**, **4 cm**, **four 4-0 nylon sutures**; Ep 4 flipped all five mentions to **right hand/palm** and **three sutures**. Repaired all Ep 4 mentions to **left palm / four sutures**.
2. **Priya's Raid Injury (Ep 10):** Ep 9 established a glass cut on Priya's **right forearm** (stitched/bandaged in the boathouse); Ep 10 changed it to a dressing on her **left cheekbone**. Repaired both Ep 10 scenes to her bandaged **right forearm**.
3. **Object Custody Repairs:**
   - **Telephoto Prints (Ep 6 -> Ep 7):** Koury kept the prints in Ep 6, yet Harriet slid one across the counter in Ep 7 (and misquoted her Ep 6 confrontation). Repaired Ep 7 so Harriet accurately recounts Koury showing the prints and sliding the folder back.
   - **Household Tablet (Ep 5 -> Ep 6):** Priya zipped the tablet into her hospital bag in Ep 5; Ep 6 now shows her pulling it from that bag rather than off the table beside Owen.
   - **St Pauls Parking Receipt (Ep 6 -> Ep 7):** Unified color (`pale blue`), timestamps (`14:18–15:52`), and custody (taken off the hall table by Owen).
   - **Vehicles & Props:** Unified Priya's car (`grey hatchback`), Owen's car (`silver saloon car`, removed sudden glasses in Ep 8), Pym's van (`dark grey panel van`), charging mat location (`utility alcove beside the pantry`, removed magically flipped wall switch in Ep 7), compliance ticket (`#AK-88412`), purchase price (`£3,000`), warranty (`6-month parts cover`), Priya's hours (`70 hours/week`, fixing `80 hours/fortnight`), passport count (`her burgundy passport`), Pym's corkboard (`three circled` instead of `two crossed through`), and UK fleet size (`over 400,000` / `412,890`).

### 5. Institutional & World-Rule Plausibility
1. **Statute & Clause Consistency:** Unified `Class One hardware fault` (repaired `Class Two` in Ep 6), `Clause Nine` (repaired `clause four` in Ep 10), `Cleanroom Four` / `Coventry Depot Four` (repaired `Cleanroom B` / `Depot B`), and `Schedule Two`.
2. **Duplicate Dialogue Removal:** Removed verbatim repetition in Farah's Ep 6 speech (lines 375/381).

### 6. Zero-Tolerance Hygiene
- Removed all `Episode N` / `Episode One..Ten` / `END OF EPISODE ...` / `END OF SEASON ONE` headers and footers across all 10 files.
- Stripped all stray markdown (`**`, `##`, backticks `` ` ``), double-hyphens (`--`), ASCII arrows (`->`), and malformed `,  ` separators across Ep 2, 3, 4, 5, 6, 10.
- Confirmed **0** em-dashes (`—`), **0** en-dashes (`–`), **0** `PERMA` tokens, **0** `F01..F48` / `Scene N` / JSON leakage hits.
