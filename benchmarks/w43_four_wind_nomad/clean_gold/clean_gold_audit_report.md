# Gate-0 Clean-Gold Plausibility & Continuity Audit Report: `w43_four_wind_nomad`

- **Series Title:** *The Four-Wind Nomad* (`w43_four_wind_nomad`, Season 1, Episodes 1-10)
- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Clean-Gold SHA-256:** `b5e2410c7f763faee1d6c73a2e654ce9db5078cfc1f378477b56efd8755b8d13`
- **Units / Words / Est. Tokens:** 10 episodes / 71,794 words / ~95,486 tokens
- **Extended Leakage Scan:** `0` findings (PASS)
- **Strict Hygiene & Non-ASCII Scan:** `0` findings (PASS — zero em/en dashes, zero `PERMA`, zero Cyrillic/non-ASCII homoglyphs, zero markdown `**`/`*`/`##`/`---`/backticks, zero `Episode N`/`Season N`/meta-script leakage)

---

## Summary of Audit Scope

All source bibles (`series_root.json`, `s01/expose.json`, `s01/entities.json`) and every line of all 10 screenplay episodes (`s01/prose/ep-01.fountain` through `s01/prose/ep-10.fountain`, ~8,600 lines) were read in full and audited across all six Gate-0 axes:

1. **M2 Epistemic Fog-of-War**
2. **Identity, Names, Ages, Ranks & Kinship**
3. **Timeline, Calendar, Travel Physics & Episode Seams**
4. **Object Custody & Quantitative Accounting**
5. **Emotional, Social & World-Rule Plausibility**
6. **Zero-Tolerance Hygiene**

---

## Genuine Defects Found & Surgically Repaired

### 1. M2 Epistemic Fog-of-War (7 Repairs)
- **`ep-02.fountain` (Venn's departure report):** Inspector Venn reported that Jeno's frigate slipped moorings for the eastern river estuaries even though Venn departed before Jeno gave the order. Clarified that Venn's stern lookout observed Jeno's frigate slip moorings and turn toward the eastern estuaries once the cutter cleared the headland.
- **`ep-02.fountain` (Haldor knowing the Harmonizer's age/gender):** Neither Barrow-Point's coaster report nor the High-Vane barometer surge revealed that the returned Harmonizer was currently a boy. Changed Haldor's `"Capture the wind-boy"` to `"Capture the Gale-Walker"`.
- **`ep-04.fountain` & `ep-10.fountain` (Toma's knowledge of Jeno's Cinder-Shackle / Stone-Builder granary backstory & Silt-Cross baker's cart):** In `ep-10.fountain`, Toma confronted Jeno about refusing to shell a civilian granary and claimed Master Bando spoke of it on the ferry and that Silt-Cross locals talked about an exiled prince dropping silver on a baker's cart — yet Bando was incognito on the ferry and never mentioned the granary, and nobody in Silt-Cross knew who dropped the silver pouch.
  - **Repair:** Planted a natural, observable channel in `ep-04.fountain` (Cinder-Spring dusk) where Hearth-Forger deserter Harn recognizes the cold-iron Cinder-Shackle description and explains that Prince Jeno was riveted into cold iron by Sovereign Malo for refusing to shell a civilian Stone-Builder granary. Updated Toma's `ep-10.fountain` glacier confrontation to cite his actual observable channels: Cinder-Spring's deserters, Jeno keeping his gun-covers buckled at Skarl-Bay (`ep-01`), and Jeno saving twenty strangers in the ferry boiler hold with Bram (`ep-06`).
- **`ep-06.fountain` (Incognito recognition plausibility on the fogbound ferry):** Toma and Bram had met Master Bando face-to-face on the frigate in `ep-01`, yet `ep-06` originally placed Bando unhooded in lamplight. Muffled Toma and Bram in dark wool river-shawls and gave Bando a wide damp cowl pulled low over his brow and topknot against the freezing fog (shadowing his face above the shielded wick-lamp), with Bando calmly lowering his hood at dawn alongside Jeno's falling hood.
- **`ep-08.fountain` (Bram knowing Haldor confiscated half of Jeno's crew):** Bram told northern apprentices that Haldor had `"half of Prince Jeno's best sailors"`, an event that occurred at sea in `ep-07` while the companions were inside the Glass-Salt Flats. Updated Bram's line to reference only what he actually observed from the overlook (`"twelve ironclads and picket steam-tugs stacked across the channel"`).
- **`ep-10.fountain` (Toma knowing Haldor took half of Jeno's crew at the blockade):** Toma had no channel to learn about the blockade requisition (he was inside the Glass-Salt Flats in `ep-07` and in trance/unconscious when Jeno spoke to Noora in `ep-09`). Updated Toma's line to reference Haldor starving river towns (`ep-03`) and blockading the Northern Channel (`ep-07`).

### 2. Identity, Names, Ages, Ranks & Kinship (4 Repairs)
- **`ep-01.fountain` (Mentor Name Drift):** Toma's High-Vane Spire elder was named `Master Rulo` (4 occurrences in `ep-01`) vs. `Master Kel` throughout `ep-02` and `ep-04`. Unified all occurrences to `Master Kel`.
- **`ep-02.fountain` (Creature Anatomy Drift):** Jeno's sketch described Oki as a `"four-winged crane-stag"` despite Oki having two wings throughout the series. Repaired to `"broad-winged crane-stag"`.
- **`ep-07.fountain` (Cyrillic Homoglyph):** `TOMА (14)` contained a Cyrillic capital letter `А` (`U+0410`). Replaced with ASCII `TOMA (14)`.
- **`ep-10.fountain` (Group Identity Precision):** Replaced `"coastal Skarl-Bay weavers"` at Rime-Crown's feast courtyard with `"southern coastal weavers"` (since Noora is the only weaver from Skarl-Bay village, whereas Rime-Crown's halls opened to southern coastal weavers generally).
- **Verified Consistent:** All recurring character ages (`Toma 14`, `Noora 15`, `Bram 16`, `Pipa 14`, `Jeno 17`, `Bando 58`, `Haldor 44`, `Oska 67`, `Malo 52`, `Ista 16`, `Dalo 56`, `Miri 64`) and faction/kinship titles hold across all 10 episodes.

### 3. Timeline, Calendar, Travel Physics & Seams (9 Repairs)
- **`ep-01.fountain` & `ep-02.fountain` (Skarl-Bay Raid Timing Drift):** Reconciled `ep-01` (`"ten winters back"`) with `ep-02` (`"seven winters ago"`) by unifying on `seven winters` (placing Noora at age 8 and Bram at age 9 during the coastal raid).
- **`ep-01.fountain` & `ep-02.fountain` (Compass Geography & Detour Seam):** `ep-01` directed Oki `"west"` / `"West by northwest"` toward High-Vane Spire, whereas `ep-02` placed High-Vane Spire `"east"` inland from the coastal sea-lane (and Silt-Cross northeast/east of the peaks). Aligned `ep-01`'s headings to `east` / `East by northeast` (and Jeno's compass to `northeast`) and adjusted `ep-02`'s `"burning two days flying east"` (which clashed with `"airborne since midnight"` three lines earlier) to `"burning precious days flying east"`.
- **`ep-03.fountain` (Time-of-day Seam):** Changed Auntie Mela's `"by dusk"` (spoken immediately before a `LATE AFTERNOON` slugline) to `"before sundown"`.
- **`ep-04.fountain` (Silt-Cross to Cinder-Spring Timeline):** Reconciled three conflicting elapsed-time cues (`"yesterday"` vs. `"Two days ago"` vs. `"before noon"` against `ep-03`'s late afternoon departure) to a consistent next-day timeline (`"yesterday"` / `"Barely a day ago"` / `"yesterday afternoon"`).
- **`ep-05.fountain` (Cinder-Spring/Mudslide Elapsed Time & Compress Material):** Reconciled Noora's `"hot moss two mornings ago"` (Miri used steaming mineral water and crushed mountain leaves) and Bram's `"mudslide four days ago"` (same day as Cinder-Spring) to `"steaming herbs two mornings ago"` and `"two days ago"`.
- **`ep-05.fountain` & `ep-06.fountain` (Ochre-Step to Confluence Seam & Keystone Timing):** `ep-05` originally had Pipa planning to reach the three-valley confluence `"tonight... before dawn"`, contradicting both `ep-06` (`"two nights ago"`, twice) and Jeno's physical travel from the Ochre-Step canyon ledge back to his frigate and onto the neutral ferry. Updated `ep-05`'s ending to `"Two nights of quiet ridge-hopping"` and repaired `ep-06`'s `"stayed up half the night mortaring"` to `"knelt beside you in the dust mortaring"` (matching `ep-05`'s late-afternoon scene).
- **`ep-07.fountain` & `ep-08.fountain` (Winter Spring-Tide Countdown):** Aligned Haldor's `ep-07` countdown (`"in three days"` -> `"in two days"`) and Haldor's Signal Officer in `ep-08` (`"at sundown"` -> `"at sundown yesterday"`) so the Day X (Glass-Salt Flats / Jeno skiff launch) -> Day X+1 (Rime-Crown arrival / Harbor-Ring trial / Jeno enters drainage grate / Haldor arrives at night) -> Day X+2 (`ep-09` red dawn Spring-Tide assault, `"two nights ago"` since Jeno's skiff launch) timeline is exact to the hour.
- **`ep-08.fountain` (Glass-Salt Crossing Duration):** Fixed Toma's `"after three days on the salt flats"` to `"after crossing the salt flats yesterday"` (matching `ep-07`'s single-day morning-to-dusk crossing).
- **`ep-10.fountain` (Cinder-Spire Tag Travel Physics & Season Clarity):** Clarified the scout cutter's dispatch (`"Send the fast dispatch south before nightfall!"`), added `(DAYS LATER)` to the Cinder-Spire `DISSOLVE TO:` slugline to match Bando's `"By next week"` and continental travel distance, and clarified Ista's `"before the next autumn frost settles"` (following the current Winter Spring-Tide).

### 4. Object Custody & Quantitative Accounting (11 Repairs)
- **`ep-01.fountain` (Toma's Footwear):** Resolved internal mismatch (`barefoot` at L18 vs. `person's boots` at L113, `without socks` at L177/L615, and `boots` throughout `ep-02`–`ep-10`) by setting Toma in `"thin patched wind-boots"` with bare ankles / no wool socks.
- **`ep-02.fountain` (Salted Apricot Accounting):** Aligned `ep-02` (`"three salted apricots"`, `"ate four"`, `"last apricot jar"`) with `ep-01`'s exact count (`"two dried apricots in the bottom of my coat pocket"` -> `"two salted apricots"`, `"cleaned out my whole ration pouch back in Skarl-Bay"`, `"last two apricots"`).
- **`ep-03.fountain` (Grain Barge Weight Unit):** Fixed Pipa's `"forty stone apiece"` to `"forty tons apiece"`, matching Bram's `"forty tons of grain barge"`.
- **`ep-05.fountain` (Silt-Cross Barge Headcount):** Fixed Bram's `"six winter grain barges"` to `"three winter grain barges"` (matching `ep-03`).
- **`ep-06.fountain` (Tuning Scroll Custody):** Removed the stray `"rolled linen scroll"` in Toma's sash (Bram holds the copied Tuning Scroll in his waxed canvas chart-tube in `ep-05` and `ep-06`) so Toma's sash cleanly holds Master Kel's oiled-cloth-wrapped cracked breath-flute.
- **`ep-07.fountain` (Ironclad Fleet Count):** Fixed Haldor's `"Ten ironclads"` to `"Twelve ironclads"`, matching every other count across `ep-02`, `ep-07`, `ep-08`, `ep-09`, and `ep-10` (12 ironclads + 1 Boil-Barge = 13 hulls).
- **`ep-07.fountain` (Jeno's Sailor Headcount Math):** Fixed `30 - 15 = 12` error (`"Only twelve young..."` / `"twelve apprentice hands left"`) to exact arithmetic (`15` remaining deckhands/apprentice hands).
- **`ep-07.fountain` (Ferry Passenger Count):** Fixed Jeno's `"thirty civilians"` to `"twenty civilians"`, matching Bram and Toma's `"twenty passengers"` in `ep-06`.
- **`ep-08.fountain` (Bram's Chart-Tube Origin):** Bram carried his waxed canvas chart-tube since `ep-01` in Skarl-Bay and did not purchase it in Silt-Cross. Clarified that the waxed canvas came from Skarl-Bay while he traded two cedar dowels for Ochre-Step brass end-caps when passing through the canyon (`ep-05`).
- **`ep-10.fountain` (Toma's Glider Custody on Glacier Shelf):** Tracked Toma's collapsed cedar glider explicitly from Jeno's hand (`ep-09`) to the glacier snow beside Toma (`ep-10`) to Toma snatching it before mounting Oki, bridging cleanly to his unfolding it on the harbor quay.
- **`ep-10.fountain` (Haldor's Vessel Precision):** Updated `"escort Admiral Haldor away from his silenced flagship"` to `"his silenced Boil-Barge"` to match his bridge location across `ep-09` and `ep-10`.

### 5. Zero-Tolerance Hygiene & Typos (All 10 Episodes)
- Standardized clean Fountain title headers (`Title:` / `Subtitle:`) and clean `FADE OUT.` / `SMASH TO BLACK.` endings across all 10 episodes, stripping all `Episode N` / `Episode 10X` / `Episode Ten`, `Season 1` / `Season One`, `Writers' Room`, `Staff Writer`, `Clean PG`, `Shooting Script`, `Production Script`, `One-Hour`, and `===` meta-leakage lines.
- Removed all 25 stray markdown `**` and `*` tokens in `ep-02.fountain`.
- Fixed stray mid-sentence capitalization typo (`"and Vaults"` -> `"and vaults"`) in `ep-06.fountain`.

---

## Final Verification

- `load_story("w43_four_wind_nomad")` -> 10 units, 71,794 words, `clean_gold_sha256 = b5e2410c7f763faee1d6c73a2e654ce9db5078cfc1f378477b56efd8755b8d13`.
- `extended_leakage_scan(st.full_text)` -> `[]` (0 findings).
- Clean-Gold bundle sealed at `benchmarks/w43_four_wind_nomad/clean_gold/`. Ready for Track-A 96-QA and Track-B 3x48 MMB-48 corruption.
