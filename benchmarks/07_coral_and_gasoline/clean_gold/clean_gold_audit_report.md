# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `07_coral_and_gasoline`

## 1. Executive Summary & Clean-Gold Seal

- **World ID:** `07_coral_and_gasoline` (*Coral & Gasoline: High Tide in Mariposa*)
- **Format / Cohort:** 5-Season Interactive RPG Rollout (`rpg_batch1`), Standard Single-Ledger (`is_dual_ledger: false`)
- **Scope Audited:** 100% verbatim read of all **320 beats** across **Seasons 1–5** (`FULL_SCREENPLAY.fountain`, 11,676 lines, plus `beats.jsonl` and `world_state.json`)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `8c55d5c65046f25f8d4c8f3d51aeeb827dda342f29655a17d58f9841113a4275`
- **Clean-Gold Size:** `320` units | `178,285` total words (`132,051` visible screenplay words; avg `412.7`, min `369`, max `484` words/beat) | `~237,119` estimated tokens
- **Tier-1 Forensic Audit (`rpg_pipeline/forensic_audit.py`):** `hard_issues=0`, `warnings=0`, `em_dashes=0`, `perma_mentions=0`, `active_trigs=[]`, `expired_triggers=25`, word counts strictly within `[180, 800]`
- **Extended Leakage Scan (`benchmark_suite.schema.extended_leakage_scan`):** `0` hits
- **Unintended Defects Found & Surgically Repaired:** **17 distinct defect groups** (`69` targeted narrative/continuity patches across `beats.jsonl` + `1,004` raw markdown `**` tokens stripped across `146` beats + `world_state.json` sync), followed by full `FULL_SCREENPLAY.fountain` re-export and Clean-Gold sealing.

---

## 2. Six-Axis Gate-0 Audit Assessment

| Gate-0 Axis | Post-Repair Verdict | Summary |
|---|---|---|
| **1. Epistemic Fog-of-War (M2)** | **PASS** | Verified information channels across all 5 seasons: Ty deduces Marisol's boot tell before learning it is Hale's immunity card (Beats 1–4, 11, 14–15); Evelyn's Coral Towers wire suffix, Hale's blind-trust addendum, Delgado's Zurich audio, Ray's 1999 spare-tire ledger & Speedway cassette, Tomas Vega's coat #409 counterfoil, Lucia's Nov 13 indemnity strip, and Esteban's Alexandria audio all propagate strictly through observable physical/audio/electronic channels. Repaired Rafael's Beat 278 hallucination calling Esteban "my father's killer" and aligned Alexandria meeting date/room (Beats 275–276 -> Beat 254). |
| **2. Identity, Names, Ages, Ranks & Relationships** | **PASS** | Unified Joaquín Salcedo's age (`38` -> `41`, Beat 86), Mama Elena Vega's age (`64` -> `58`, Beat 167), Sandra Briggs's gender reference (`two gentlemen` -> `two officials`, Beat 67), Diana Otero's federal agency (`navy FBI blazer` -> `navy federal blazer`, Beat 259), Lucia Rojas's kinship reference to Esteban (`my brother's name` -> `my uncle's name`, Beat 310), and removed two accidental surname collisions with Season 5 antagonist Kenneth Hollis (`Judge Hollis` -> `Judge Halstead`, Beat 152; `Old Hollis` -> `Old Aldridge`, Beats 234, 239). |
| **3. Timeline, Calendar, Travel & Physical Continuity** | **PASS** | Reconciled Ray Boone's 1999 disappearance & Ty's childhood age across all 5 seasons (`27 years`, Ty `3 years old` in 1999, `30` in 2026; fixed Beats 128, 134, 148, 155–157, 163, 172, 312, 314) and Rojas 1999 span (`35 years` -> `27 years`, Beats 305, 307, 310, 311). Fixed Alexandria conference date (`Dec 1` -> `Dec 3`, Beats 275–276), Nov `12th` -> `13th` Friday math (Beats 233–234, 239), Beat 104 `after midnight`, Beat 177 `two minutes`, Beat 218 `Tuesday` -> `Wednesday`, Beat 251 `four months`, Beats 261–262 `Twelve days` -> `Thirteen days`, Beat 320 `five months` -> `four months`, Beat 108 vessel stateroom (`Salty Pelican` -> `Iron Mullet`), Beat 112 evac capacity, Beat 181 yacht length (`90ft` -> `110ft`), and Beat 240 Cojimar-to-Miami Straits travel physics. |
| **4. Object Custody & Quantitative Accounting** | **PASS** | Verified exact wet-cash ledger (`$1,800,000` -> `-$30k` Gordy Beat 7 -> `-$30k` Nadia Beat 10 = `$1,740,000` -> `-$2k` Beat 206 -> `-$2k` Beat 210 -> `-$5k` Beat 212 = `$1,731,000` exact in `world_state.json`), `$12.8M` sovereign clearing fee (8% of `$160M`), `$64M` Colon slush fund, `$14.2M` Hollis retainer, and `$600k` (`$300k` + `$300k`) Port Board bribes. Reconciled Holloway's `$220M` clearing volume vs `$48M` personal Zurich kickbacks (Beats 102, 104, 110), Tito's wet-cash sum (`three million` -> `nearly two million`, Beat 189), port majority ownership (`one hundred percent` -> `controlling/majority`, Beats 48, 53), Hurricane Category (`Four` -> `One`, Beat 97), and Dr. Gordy Phipps's bus/shop continuity (Beats 18, 19, 41). |
| **5. Emotional, Social & Criminal Plausibility** | **PASS** | Consenting-adult romance between Ty (30) and Marisol (28) stays grounded, witty, and mutually accountable across all 5 seasons; Rafael's arc from adversary to fierce brother-in-arms, Evelyn's pragmatic civic alliance, Lucia's earned defection after discovering her scapegoat file, and Mama Elena's moral anchor remain coherent end-to-end. Smoothed Mama Elena's Beat 313 phrasing right after Ty addresses her as "Mama Elena". |
| **6. Zero-Tolerance Hygiene** | **PASS** | Zero em-dashes (`—`), zero en-dashes (`–`), zero `PERMA`, zero `F01..F48`, zero `extended_leakage_scan` hits. Replaced all 10 diegetic `Season One/Two` and `three/four/five seasons` meta-leaks across `clean_script` and `player_input` (Beats 48, 64, 80, 190, 281, 301, 302, 315, 317, 319) and stripped all `1,004` raw markdown `**` bold tokens across `146` beats. |

---

## 3. Unintended Defects Found & Surgically Repaired (17 Groups)

1. **D01 — Ray Boone's 1999 Disappearance & Ty's Age Arithmetic (`15 years / 15yo / 9yo / 28 years` -> `27 years / 3yo in 1999`)** — *Beats 128, 134, 148, 155, 156, 157, 163, 172, 312, 314*
   - In 2026, Ty is 30 (born 1996) and Ray Boone (56) vanished in November 1999 — **27 years** earlier (consistently stated across Beats 145, 158, 164, 165, 168, 172, 179, 181, 182, 186, 188, 190, 247, 249, 287). Earlier Season 3 beats erroneously mixed "fifteen years ago" / "fifteen-year-old son" / "nine-year-old Ty" with 1999, and Beats 312 & 314 slipped to "twenty-eight years". Unified all 10 beats to **1999 / twenty-seven years / three-year-old Ty**.
2. **D02 — Rojas 1999 Span Drift (`thirty-five years` -> `twenty-seven years`) & Lucia Kinship Slip (`brother` -> `uncle`)** — *Beats 305, 307, 310, 311*
   - Beats 305, 307, 310, and 311 drifted from 1999's 27-year span to "thirty-five years" (impossible for 32-year-old Lucia in Beat 311). Repaired to `twenty-seven years` (preserving Ty's 35-year supermax exposure and Mama Elena's 38-year storefront untouched). Also fixed Beat 310 where Lucia called her uncle Esteban `"my brother's name"` -> `"my uncle's name"`.
3. **D03 — Alexandria Secret Meeting Date & Room Contradiction** — *Beats 275, 276*
   - Beat 254 (Dec 3) establishes Esteban and Beatriz were transferred from Miami to Alexandria **at dawn on December 3** into **Sealed Magistrate Room Four-C** (confirmed Beat 255). Beats 275 & 276 erroneously placed their meeting with Prescott and Hollis on **December 1** in **Sealed Conference Room B** (two days before leaving Miami). Repaired to `At dawn on December third` and `Sealed Magistrate Room Four-C`.
4. **D04 — Rafael's Hallucinated Backstory Claim (`my father's killer`)** — *Beat 278*
   - Esteban Rojas murdered the 1999 Cojimar Guild treasurer (Beats 155, 163, 186); Tomas Vega was coerced by Beatriz into signing a 1999 manifest and died in 2000 (Beats 192, 194, 222). Repaired Rafael's line to `"the man who bled our docks"`.
5. **D05 — Grant Holloway's Zurich Skim Math Reconciliation (`$220M` vs `$48M`)** — *Beats 102, 104, 110*
   - Beats 102, 104, and 110 stated Holloway needed the Cayman charter to wash `$220M` (calling it "skimmed Zurich proceeds" in Beat 104), while Beats 114, 115, and 121 verified `$48M` in skimmed kickbacks in *Aurelia Maritime Clearing AG*. Reconciled Beats 102, 104, and 110 explicitly as **`$48M` in personal Zurich kickbacks buried inside `$220M` of off-book clearing volume**.
6. **D06 — Dr. Gordy Phipps Bus Escape vs Continued Presence in Sawgrass Bait Shop** — *Beats 18, 19, 41*
   - Beats 18 & 19 claimed Gordy had already fled county on a midnight bus to Pensacola, contradicting Beat 41 (catching him in Sawgrass Bait Shop packing for Tallahassee) and Beats 104, 128–131, 165–168 (still running his shop). Repaired Beats 18–19 so the storm-locked causeway bridge turned back his Pensacola bus, and Beat 41 so he only plans to lay low in Tallahassee until the storm blows over.
7. **D07 — Character Age Drifts: Joaquín Salcedo (`38` -> `41`) & Mama Elena Vega (`64` -> `58`)** — *Beats 86, 167*
   - Unified Beat 86 `JOAQUÍN SALCEDO (38)` -> `(41)` (matching Beat 65) and Beat 167 `MRS. ELENA VEGA (64)` -> `(58)` (matching Beats 193, 194, and `world_state.json`).
8. **D08 — Gender & Agency Mismatches: Sandra Briggs & Diana Otero** — *Beats 67, 259*
   - Repaired Beat 67 Evelyn calling Victor Morales and Sandra Briggs `"the exact two gentlemen"` -> `"the exact two officials"`. Repaired Beat 259 calling Maritime Customs Task Force Agent Diana Otero's jacket a `"navy FBI blazer"` -> `"navy federal blazer"`.
9. **D09 — Accidental Surname Collisions with Season 5 Antagonist Kenneth Hollis** — *Beats 152, 234, 239*
   - Renamed the one-off Coral Gables appellate judge in Beat 152 (`Judge Hollis` -> `Judge Halstead`) and the one-off Nassau notary in Beats 234 & 239 (`Old Hollis` / `Hollis's` -> `Old Aldridge` / `Aldridge's`) so only Deputy Undersecretary Kenneth Hollis carries the name.
10. **D10 — November 12/13 Calendar Day-of-Week & Day-Count Arithmetic** — *Beats 233, 234, 239*
    - On Thursday, Nov 19, 2026, `"six days ago"` / `"last Friday night"` is **Friday, November 13, 2026** (not Thursday, November 12). Repaired `November twelfth` -> `November thirteenth` across Beats 233, 234, and 239.
11. **D11 — Weekday, Clock & Day-Count Slips** — *Beats 104, 177, 218, 251, 261, 262, 320*
    - Beat 104 (`8:40 AM`, 10h after `10:45 PM`): `"Ten hours after midnight"` -> `"Ten hours after last night's storm"`.
    - Beat 177 (`11:50 PM`): `"two minutes to midnight!"` -> `"ten minutes to midnight!"` (matching Beat 178 at `11:58 PM`).
    - Beat 218 (`Wednesday, Nov 18`): `"special Tuesday service?"` -> `"special Wednesday service?"`.
    - Beat 251 (`Nov 26`, 10 weeks after Sept 18): `"First time in four months"` -> `"First time since September"`.
    - Beats 261–262 (`Dec 4`, 13 days before Dec 17): `"Twelve days"` -> `"Thirteen days"`.
    - Beat 320 (`Jan 1, 2027`, 3.5 months after Sept 18): `"beat the last five months!"` -> `"beat the last four months!"` (matching Beat 319).
12. **D12 — Vessel Location, Length & Straits Travel-Physics Continuity** — *Beats 108, 112, 181, 240*
    - Beat 108 (`Emerald Mangrove Cove`, where only *Mariposa Viper* and *Iron Mullet* are anchored; *Salty Pelican* is back at Slip Two in Beat 115): `INT. SALTY PELICAN - TEAK STATEROOM` -> `INT. IRON MULLET - LOWER TEAK STATEROOM` (and synced `location_id` + `world_state.json`).
    - Beat 112: Clarified Marisol's line on *Mariposa Viper*'s capacity so Nadia/Tito/Evelyn/Delgado's 48-minute high-speed return in Beat 115 is seamless.
    - Beat 181: Fixed Ray's `"ninety-foot warship"` -> `"hundred-ten-foot warship"` for *La Corona de Hierro* (Beats 144, 155, 160, 161, 172).
    - Beat 240: Fixed Ray's physically impossible 1-hour 90-mile crossing from Cojimar in a slow iron trawler by anchoring his departure at 8:15 AM (right after Beat 236's repo-tug retreat) aboard Rogelio's souped-up twin-turbo iron trawler riding the northbound Gulf Stream past *Gavilán Negro* mid-channel (~3h05m for 90 NM).
13. **D13 — Quantitative Cash, Port Ownership & Hurricane Category Slips** — *Beats 48, 53, 97, 189*
    - Beats 48 & 53: Aligned Tito's `"one hundred percent"` phrasing with Beat 60's legal **51% controlling majority equity**.
    - Beat 97: Aligned Marisol's `"Category Four hurricane"` -> `"Category One hurricane"` (matching Beat 32's `Category-One` 85-knot eye wall).
    - Beat 189: Aligned Tito's `"drying three million in wet twenties"` -> `"drying nearly two million in wet twenties"` (matching Season 1's `$1.8M` / `$1.74M` haul).
14. **D14 — Minor Dialogue Continuity Slip** — *Beat 313*
    - Adjusted Mama Elena's `"And stop calling me Mrs. Vega in my own shop."` (spoken immediately after Ty called her "Mama Elena") to `"And do not ever call me Mrs. Vega again in my own shop."`.
15. **D15 — Zero-Tolerance Diegetic Meta-Leakage Removal** — *Beats 48, 64, 80, 190, 281, 301, 302, 315, 317, 319*
    - Replaced all 10 in-world `"Season One"`, `"Season Two"`, `"three/four/five seasons"` meta-leaks in both `clean_script` and `player_input` with natural diegetic phrasing (`"this storm"`, `"Round two"`, `"the big leagues"`, `"two wild months"`, `"Months"`, `"a hurricane, four syndicates"`, `"all autumn"`, `"since September"`, `"Three months ago"`, `"the 1954 Cuban rum crate"`).
16. **D16 — Raw Markdown Bold (`**`) Removal Across All 320 Beats** — *146 beats (`1,004` tokens removed -> `0` remaining)*
    - Stripped all raw markdown `**` formatting cleanly from `clean_script`, `beat_json.screenplay_beat.script`, and `player_input`, leaving crisp Fountain screenplay syntax (`0` `**` in `FULL_SCREENPLAY.fountain` and `clean_gold_story.txt`).
17. **D17 — `world_state.json` & Screenplay Synchronization**
    - Synced `world_state.json` Beat 108 location history (`salty_pelican_teak_stateroom` -> `iron_mullet_lower_teak_stateroom`), updated `visible_words` across `beats.jsonl`, and re-exported `FULL_SCREENPLAY.fountain` via `rpg_pipeline.rollout_runner.export_human_screenplay`.

---

## 4. Long-Range Continuity Triumphs Verified Verbatim (Beat 1 -> Beat 320)

- **Exact Dollar-for-Dollar Cash Accounting (`$1,800,000` -> `$1,731,000`):** Starting wet haul (`$1.8M`) minus `$30k` to Gordy (Beat 7) minus `$30k` to Nadia (Beat 10) = `$1.74M` verified across Season 1 (Beats 16, 17, 60, 62), minus `$2k` committee tender (Beat 206), `$2k` Junkanoo band (Beat 210), and `$5k` Captain Cedric Bain (Beat 212) = **`$1,731,000`** exact in `world_state.json`.
- **1954 Cuban Rum Crate Full-Circle Bookend (Beat 1 -> Beat 319–320):** The salt-crusted 1954 rum crate from Palmetto Motel Room 9 returns full-circle on New Year's Day 2027 filled with legitimate Havana rum and a 7-day port proxy for Rafael.
- **Ray Boone's 1989 Metallic-Blue Stunt Coupe Lifecycle (Beat 134 -> Beat 320):** Liberated from *Taller El Relampago* Bay Four (Beat 135), crane-loaded to Cojimar (Beat 146), fitted with quarter-inch crane-steel ram armor by Lourdes (Beat 172), dropped onto *La Corona de Hierro* (Beat 177), hidden in Cedric Bain's Nassau stone barn (Beat 212), ferried home for Thanksgiving (Beat 251), upgraded with ceramic calipers and 12,000-lumen fogbars (Beats 261, 279), jumped 40 feet off Pier Nine onto *Salty Pelican* (Beat 294), braced against Beatriz's 40-ton D9 bulldozer bending its front cross-member three inches (Beat 309), and restored with that proud three-inch dent preserved beneath fresh ocean-blue lacquer for the New Year's Day drive down the Keys (Beats 314, 318–320).
- **Multi-Season Character Arcs & Payoffs:** Marisol's left-boot immunity card tell (Beats 1–4 -> 14–15 -> 62 -> 316), Rafael's gradual shift from Slip 14 antagonist to loyal brother-in-arms, Evelyn Delacroix's evolution from Coral Towers adversary to key legal/financial ally, Arthur Delgado & Diana Otero's honest federal partnership, and Tomas Vega's 1999 dry-cleaners coat #409 counterfoil clearing his name permanently.
