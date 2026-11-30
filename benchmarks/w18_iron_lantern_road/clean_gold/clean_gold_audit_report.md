# Gate-0 Clean-Gold Plausibility & Continuity Audit Report
## Series: `w18_iron_lantern_road` — *The Iron Lantern Road* (Season 1, Episodes 1–10)

- **Audit Status:** `CLEAN_GOLD_VERIFIED`
- **Source Corpus:** `series_fleet_10/w18_iron_lantern_road/s01/prose/ep-01.fountain` .. `ep-10.fountain` (plus `series_root.json` & `s01/expose.json`)
- **Final Word Count:** 73,750 words (98,088 est. tokens across 10 episodes)
- **Clean-Gold SHA-256:** `907763dd958315f62eb3e0f762f88df6a4ea4d68bf704eaa58a5011e75b358fb`
- **Zero-Leakage Verification:** `extended_leakage_scan(st.full_text) == []` (0 leaks); strict regex hygiene scan == 0 hits (`—`/`–`, `PERMA`, `Episode N/One..Ten`, `Scene N`, `F01..F48`, `**`, `##`, `---`, backticks, JSON braces, stray double-spaces/typos).

---

## Executive Summary

All 10 episodes (~9,100 lines) were read in full alongside `series_root.json` and `s01/expose.json` and audited across all 6 Gate-0 axes. We identified and surgically repaired **46 genuine cross-episode defects** (including 3 major episode-to-episode seam replays, 8 M2 Epistemic Fog-of-War violations, 12 identity/name/age/biography collisions and drifts, a full 13-day Master Timeline and weekday reconciliation, physical survival/grade/travel-physics corrections, 15 object-custody/accounting fixes, and complete meta-leakage/hygiene cleanup).

---

## Unified Master Timeline & Calendar (Present Year: `'96`)

- **Historical Anchors:**
  - `'84` (12 years prior): Great Flood kills Tomasin (16) and Seraiah (12) Fenwick's parents; Bramwell Holt (27) and Ysolde Bracken (22) hold North Ridge against wolf-packs; Hailstone Spire's outer mountain gimbal last serviced by Barrowkiln smiths.
  - `'86` (10 years prior): Bramwell Holt (29, 9 years Cairn-Watch service) refuses lowland factor Darnell's order to burn smugglers' cottages at Red-Ford; Alderman Peder Tallow coerces Odrin Pemble (threatening his widowed sister Hester's municipal lease) to alter Supply Docket 414, Folio 47 (scraping oat weights and inking 8 casks of Reedmere barge-pitch). Bramwell is court-martialed, stripped of his cloak-pin, and serves four winters in Siltgate's debtor gaols (transferred to the flooded lower river-cell 3 months prior to Day 1).
  - `'87` (9 years prior): Tallow strikes three fen-drainage maintenance charters.
  - `'92` (4 years prior): Winter frost losses in Brackenfold while passes remain understaffed.
  - `'93` (3 years prior): Gretka Sootbraid banished from Barrowkiln Guild Council for condemning Kettrel's sulfur-rot ingots.
  - `'94` (2 years prior): Tomasin Fenwick's Alderford pilings drainage report.
- **Season 1 Thirteen-Day Arc (Sunday Day 1 → Friday Day 13, Winter Solstice / 21st of Midwinter):**
  - **Day 1 (Sunday — Ep 1):** Dawn/Morning: Kettrel blasts Siltgate's southern toll-arch; Odrin frees Bramwell with his impounded highland pack/knife/hatchet; Gretka patches the Meridian Lantern collar with soft lead (10-day limit). Dusk: quartet enters Sunken Causeway. Night: Tallow puts two plainclothes watchers on Seraiah (no arrest yet).
  - **Day 2 (Monday — Ep 2):** Morning: Arch Nine / submerged pilgrim pier. Late Afternoon/Night: Half-drowned watchtower (11 days to winter solstice dusk; 10 days on lead solder).
  - **Day 3 (Tuesday — Ep 2 end / Ep 3):** Dawn: Slen finds warm ashes, releases 4 track-hounds. Morning: Reedmere Flooded Lock crossing (9 days left on lead); Bramwell recognizes Captain Davorik Slen on the pier. Siltgate: Tallow announces guards on Seraiah's lock-house porch starting tomorrow (Day 4); Old Harl relays dock word that Tallow's missing property is the Hailstone Meridian Lantern. Late Afternoon: Corwin's Brackenfold scouts capture the quartet on the cedar foothills.
  - **Day 4 (Wednesday — offscreen march & Siltgate arrest):** Seraiah placed under house arrest; Peddler Milt departs Siltgate on the dry timber road with printed detention notices; Corwin's escort holds the quartet overnight at the lower watch-post.
  - **Day 5 (Thursday — Ep 4):** Brackenfold Timber-Hall (4 days elapsed, 6 days left on lead, 8 days to solstice); Peddler Milt arrives with fresh Siltgate mud and yesterday morning's arrest notice; Ysolde grants twilight passage at the Chalk-Pass Boundary Stone.
  - **Days 6–8:** Travel from Brackenfold chalk border into Barrowkiln's lower limestone drainage adits.
  - **Day 9 (Monday — Ep 5, Ep 6, Ep 7 Night):** Barrowkiln (8 days on lead; 48 hours left; Guild Council signed neutrality pact *last Tuesday*). Nessa supplies Grade-One quartz-flux and kiln-charcoal; Odrin reveals Article Nine invisible ink; escape through overflow sluice to the 90-foot Viaduct of Two Waters. Dusk (Ep 6): Doss arrives aboard *Iron Ledger* (4 days to solstice); Tomasin & Gretka drop the keystone, Tomasin grabs the Kettrel rail-grade elevation chart off the crane-box, and they plunge into the canyon rapids; Odrin fractures 3 left ribs. Night (Ep 7): Ruined sheep-fold confession & forgiveness; in Siltgate, Seraiah jams Alderford Locks against 3 Kettrel coal-barges (with Tallow's clerk Master Venn) and hides her spare brass valve-spanner beneath the third cedar plank of the lock-house walkway steps.
  - **Day 10 (Tuesday — Ep 7 Dawn):** Gretka permanently re-seats the quartz prism with Nessa's flux; Bramwell & Tomasin build the cedar travois and begin the 12-mile mountain haul toward Timbercross.
  - **Days 11–12:** Three-day snow haul to Timbercross; Seraiah's sabotage delays Doss, who diverts overland coal and cribs the Viaduct in two days.
  - **Day 13 (Friday, Winter Solstice — Ep 8, Ep 9, Ep 10):** Arrival at Timbercross Market (4 nights after Barrowkiln cistern sample, 3 days after Alderford lock sabotage); Three-Coin Oath sworn; Bramwell spares infiltrating Captain Slen and regains his Cairn-Watch cloak-pin; *Iron Ledger* climbs the Rime-Saddle gorge (~4h40m to solstice dusk). Late Afternoon (Ep 9): Avalanche splits column; Tomasin & Gretka scale cliff-ladders and gold-braze the cracked gimbal with Gretka's left-thumb master-smith ring; Odrin locks the iron maintenance gate behind himself and grips the frozen glacier-sluice wheel. Dusk (Ep 10): Odrin breaks the sluice and washes out Kettrel's trestle before dying peacefully; Bramwell holds the outer landing against Corporal Brunt; Hailstone Spire ignites 90 seconds before dusk; Seraiah floods Alderford basin with Old Harl to maroon Tallow. Night (Ep 10): Doss reaches Barrowkiln's deep quarry siding via fast downhill rail-car and engages the Deep Gauge steam-bore drill using Tallow's red-sealed blueprints.

---

## Defects Identified & Surgically Repaired by Axis

### Axis 1: M2 Epistemic Fog-of-War (8 Repairs)
1. **Ep 2 (lines 899–903):** Dragoon Sergeant previously reacted with surprise to Gretka's footprints (`"A dwarf? The Siltgate report only named the bridgewright, the archivist, and Holt"`) despite Tallow explicitly informing the Kettrel Herald of `"the dwarven smith"` in Ep 1 and Slen saying `"Four adults"` in Ep 2's Cold Open. Repaired so Sergeant & Slen confirm the dwarven smith from the chandlery wharf is still with them.
2. **Ep 2 (lines 205, 650) & Ep 3 (lines 170, 194, 317):** Tomasin and Bramwell previously dropped `"Captain Slen"` / `"Davorik Slen"` before ever seeing or hearing who commanded the pursuing dragoons. Replaced premature references with `"Kettrel's dragoon captain"` / `"Kettrel's dragoons"` / `"Kettrel's dragoon vanguard"`, and established Bramwell recognizing Captain Davorik Slen on sight on the Reedmere pier (Ep 3 line 317), providing a clean observable channel for all subsequent Ep 3–4 mentions.
3. **Ep 3 (lines 629–689):** Seraiah previously knew Tomasin was heading to Hailstone Spire before winter solstice dusk despite nobody telling her what he took. Added Old Harl relaying southern-wharf night-watch word that Tallow's `"missing municipal property"` is the Hailstone Meridian Lantern lifted from Kettrel's treaty-barge.
4. **Ep 4 (line 988):** Bramwell previously referenced `"Doss's main train"` before any protagonist had heard of Inspector-General Doss's armored locomotive. Repaired to `"Kettrel's main rail-column"`.
5. **Ep 5 (line 503):** Odrin previously knew Doss had `"twenty legal clerks on her rail-train"` before knowing she was traveling personally on an armored train. Repaired to `"commands twenty legal clerks in Kettrel's Rail-Ministry"`.
6. **Ep 6 (lines 304–327):** Tomasin previously addressed Doss by full title and name before she introduced herself. Had Doss introduce herself (`"Inspector-General Marenka Doss"`) upon stepping forward under the white parley lantern.
7. **Ep 6 (line 441):** Doss previously remarked Odrin's `"cough sounded rather severe in our Barrowkiln dispatch"`, even though no Kettrel agent saw or heard Odrin in Barrowkiln (only his dropped wax seal was found). Repaired to `"in Alderman Tallow's Siltgate dossier"`.
8. **Ep 6 (line 487):** Tomasin previously knew the exact hour age (`"twenty-eight-hour lime mortar"`) of the Viaduct's uncured joints. Repaired to `"day-old lime mortar"`.

### Axis 2: Identity, Names, Ages, Ranks & Kinship (12 Repairs)
1. **Alderford Locks `Harl` / `Halvard` Collision & Drift (Ep 1, Ep 3, Ep 7, Ep 10):** Unified Seraiah's loyal senior lock-keeper as **`OLD HARL (62)`** across Ep 1, Ep 3 (was `HARL (47)`), and Ep 10 (was `HALVARD (60)`). Renamed Tallow's rival lackey `CLERK HARL (32)` in Ep 7 to **`MASTER VENN (35)`** (reconnecting seamlessly with Tallow's clerk from Ep 1).
2. ***Iron Ledger* Chief Engineer Drift (Ep 6, Ep 8, Ep 9, Ep 10):** Unified `CHIEF ENGINEER HALVER (51)` (Ep 6), unnamed `CHIEF ENGINEER (40s)` (Ep 8), `ENGINEER HARSK (44)` (Ep 9), and unnamed `LOCOMOTIVE ENGINEER (48)` (Ep 10) as **`CHIEF ENGINEER HALVER (51)`**.
3. ***Iron Ledger* Signals Officer Drift (Ep 6, Ep 10):** Unified Ep 10's unnamed `TELEGRAPH CLERK (26)` with Ep 6's **`LIEUTENANT KRANZ (32)`**.
4. **Sapper Corporal Drift (Ep 9, Ep 10):** Unified Ep 10's `Corporal Halstead` / unnamed `SAPPER CORPORAL (35)` with Ep 9's **`CORPORAL BRUNT (36)`**.
5. **Four-Way `Corwin / Corvin / Korvin / Corin` Collision:** Preserved Brackenfold scout `CORWIN (36)` (Ep 3); renamed dead Siltgate tax collector `Corvin` (Ep 4) → **`Darnell`**; renamed Barrowkiln Kettrel factor `FACTOR KORVIN (48)` (Ep 5) → **`FACTOR VAREK (48)`**; renamed Ysolde's young ranger `Corin` (Ep 8) → **`Jaren`**.
6. **`Maren` Collision (Ep 3 vs Ep 7):** Preserved charcoal-burner `MAREN (46)` (Ep 3); renamed Odrin's deceased widowed sister `Maren` (Ep 7) → **`Hester`**.
7. **Near-Collision `Halvor` (Ep 9):** Renamed Brackenfold woodsman `HALVOR (34)` → **`GARREN (34)`** to avoid confusion with `Halver` / `Old Harl` / `Hallet`.
8. **Fenwick Parents' Death Year & Ages (Ep 4 vs Ep 7):** Ep 7 line 336 stated `"winter flood of eighty-two. Seraiah was six. I was ten"` contradicting Ep 2 & Ep 4 (`"flood of eighty-four"`, Tomasin 16, Seraiah 12, matching ages 28 & 24 in `'96`). Repaired Ep 7 to `"flood of eighty-four. Seraiah was twelve. I was sixteen."`
9. **Bramwell's Wolf-Pack Year & Cairn-Watch Tenure (Ep 2 & Ep 4):** Ep 4 line 507 had Bramwell fighting wolf-packs with Ysolde `"in eighty-eight"` — two years *after* his `'86` court-martial! Repaired to `"in eighty-four"`. Aligned Ep 2 line 67 (`"twelve years"`) to `"nine years"` matching Ep 4.
10. **Bramwell's Gaol Duration & Court-Martial Docket Consistency (Ep 1, Ep 2, Ep 4, Ep 7, Ep 8):** Reconciled conflicting prison durations (`3 months`, `4 winters`, `6 years`, `10 years`) to **four winters** in debtor gaols (with the last **three months** in the flooded river-cell). Reconciled Ep 7 (`"My captain ordered it"`, `"autumn grain tally"`, `"Folio forty-seven"`) with Ep 4 (`"the lowland factor"`, `"eight barrels of barge-pitch"`) and Ep 8 (`"supply docket four-fourteen"`).
11. **Gretka's Exile Duration (Ep 9):** Fixed `"five years of exile"` → `"three years of exile"` to match Ep 2 & Ep 5.
12. **Calendar Year Drift (Ep 6):** Fixed `"1418 drainage report"` → `"ninety-four drainage report"` to match the `'84/'87/'92/'96` calendar.

### Axis 3: Timeline, Calendar, Travel Physics & Seams (9 Repairs)
1. **Seam Replay #1 Eliminated (Ep 3 → Ep 4):** Ep 4 Cold Open replayed the quartet's capture at dawn by "Old Finn" and Ysolde learning Bramwell's identity a second time. Repaired Ep 4 Cold Open so Torin reports Corwin's escort (from Ep 3) arriving after holding the prisoners overnight at the lower watch-post.
2. **Seam Replay #2 Eliminated (Ep 5 → Ep 6):** Ep 6 Act One replayed crawling out of Barrowkiln's overflow sluice and replayed Odrin's invisible-ink reveal as brand-new news. Repaired Ep 6 Act One to open continuously on the Viaduct western approach right after Ep 5's whistle cliffhanger, referencing the codicil they already read in Nessa's archive.
3. **Seam Replay #3 & Roof-Hatch Contradiction Eliminated (Ep 9 → Ep 10):** Ep 9 had Brunt's sappers already prying the roof hatch while Ep 10 had them still climbing the outer stairs below Bramwell, and Ep 10 replayed Bramwell begging Odrin at the iron gate and Doss spotting Odrin a second time. Repaired Ep 9 (Brunt's squad climbing the outer stairs toward the upper landing) and Ep 10 (cutting continuously straight to Odrin turning the frozen wheel, Doss pushing full steam across the trestle, and Bramwell holding the outer landing against Brunt).
4. **Master 13-Day Solstice Countdown & Weekday Reconciliation (Ep 2, Ep 4, Ep 5, Ep 6, Ep 7, Ep 8, Ep 9, Ep 10):** Reconciled all solstice counts (Ep 2 `18→11 days`; Ep 4 `less than three weeks→8 days`, `Three+two nights→Two+two nights`, Peddler Milt's mud/warrant date aligned to Day 4 morning arrest; Ep 5 `Monday/Tuesday→last Monday/last Tuesday`; Ep 6 `six days→eight days`; Ep 7 Sunrise `Two miles→Twelve miles` to match line 50 & enable the 3-day travois haul; Ep 8 `six nights→four nights`, `Three days after→The morning after`, `three miles→twelve miles`; Ep 9 `six days→four days`; Ep 10 `Three weeks→Two weeks`, `night→morning` for Siltgate arch). Replaced `"November water"` (Ep 2) with `"winter water"`.
5. **Survivable Viaduct Fall Physics (Ep 5 & Ep 6):** Lowered Viaduct pier height from `200 ft` (Ep 5) / `300 ft` (Ep 6) to **`90 ft`**, making the 20–30 ft rope slide + 60 ft plunge into deep whitewater physically survivable and consistent with Doss's `"sixty-foot fall"`.
6. **Adhesion Rail-Grade Physics (Ep 3):** Fixed Bramwell's lower Brackenfold non-rack grade estimate from `"twelve-percent grade"` to `"four-percent grade"`, matching Tomasin's explicit 4% adhesion limit in Ep 4, Ep 6, and Ep 8.
7. **Doss Downhill Travel Physics (Ep 10):** Clarified Vorn's report (`"three hours ago. Your downhill rail-car made fast time"`) explaining Doss's arrival beneath Barrowkiln.
8. **Phantom Limp Correction (Ep 8):** Fixed Slen telling Bramwell `"Left limp healed fast"` (Odrin had the limp, not Bramwell) to `"Canyon river did not drown you, warden."`
9. **Boiler Pressure Consistency (Ep 8 & Ep 10):** Aligned *Iron Ledger*'s climbing manifold pressure (`120 psi` approaching gorge in Ep 8, `140 psi` on 12% rack grade in Ep 9 & Ep 10).

### Axis 4: Object Custody & Quantitative Accounting (15 Repairs)
1. **Bramwell's Gear Custody (Ep 1, Ep 4, Ep 9):** Established turnkey returning Bramwell's impounded highland pack, belt-knife, and belt-hatchet in Ep 1; ensured both belt-hatchet and hunting knife (plus Gretka's tool-roll/pry-bar) are confiscated and returned in Ep 4; replaced Bramwell's phantom `"sword"` / `"scabbard"` in Ep 9 with his **`belt-hatchet`**.
2. **Tomasin's Plumb-Bob Custody (Ep 3):** Clarified the brass plumb-bob worn on a waxed cord around Tomasin's neck is his father's heirloom pocket weight, distinct from his working guild plumb-bob left swinging on Arch Three in Ep 1.
3. **Stolen Kettrel Grade-Chart Custody (Ep 6 & Ep 8):** Ep 8 had Tomasin claim he took the chart off Doss's survey desk inside *Iron Ledger* (which he never entered). Added the waxed Kettrel elevation chart pinned to the Viaduct crane-box side-board in Ep 6, ripped free by Tomasin before jumping, and updated Ep 8 line 194 accordingly.
4. **Cairn-Watch Packet Wax Color (Ep 6 & Ep 7):** Unified on **green wax** (matching Ep 2 & Ep 4) instead of red wax.
5. **Gretka's Master-Smith Ring Finger (Ep 2, Ep 4, Ep 10):** Unified on her **left thumb** across Ep 1, 2, 4, 9, and 10.
6. **Gretka's Impounded Brass Weight (Ep 2):** Fixed `"thirty pounds"` → `"three hundred pounds"` to match Ep 1's four heavy oak crates.
7. **Track-Hound Count (Ep 3):** Fixed `"Six"` → `"Four"` to match Ep 2.
8. **Charcoal-Burner Headcount (Ep 3 & Ep 4):** Fixed `"sixteen extra bodies"` → `"twelve extra bodies"` (Ep 3) and `"twelve charcoal-burner families"` → `"twelve charcoal-burners"` (Ep 4).
9. **Odrin's Cracked Ribs Count (Ep 6):** Fixed `"Two ribs"` → `"Three ribs"` to match Ep 9 & Ep 10.
10. **Banner Colors & Travois Wood (Ep 7 & Ep 8):** Unified banners to **Siltgate blue, Brackenfold cedar-green, Barrowkiln chalk-white**, and travois poles to **cedar** across Ep 7 & Ep 8.
11. **Heat-Reactive Vellum Ink Consistency (Ep 8):** Added Odrin's explanation that cold mountain air fades the heat-salt back to pale ghost-script until warmed again over the Timbercross brazier.
12. **Seraiah's Hidden Brass Valve-Spanner Location (Ep 7 → Ep 10):** Moved Seraiah hiding the spanner from the gear-pit stairs to the **loose third cedar plank of the Alderford Lock-House walkway steps**, matching Ep 10's exact retrieval point.
13. **Doss's Chronometer Case (Ep 10):** Fixed `"gold case"` → `"brass case"` (two lines after calling it a brass chronometer).
14. **Barrowkiln Crossbowmen Count (Ep 10):** Fixed Nessa's `"Twenty-two of us"` → `"Twenty of us"` to match Ep 8 and Ep 10 line 377.
15. **Siltgate Escape Route & Scarf Custody (Ep 2 & Ep 6):** Fixed `"coal-chute"` → `"drainage arch"` (Ep 2) and `"spare dry scarf"` → `"that wool scarf and your belt-strap"` (Ep 6).

### Axis 5 & Axis 6: World-Rule Plausibility & Zero-Tolerance Hygiene
- Verified all world rules from `series_root.json` (Meridian survey optics as non-magical precision craft, grounded travel logistics, iron vs stone/timber, binding Three-Realm Charter, all major roles age 20+).
- Removed all `Episode N` / `Episode Six` / `END OF EPISODE ...` meta-leakage across all 10 headers, title cards, and footers.
- Stripped all stray `**` markdown tokens in `ep-08.fountain`.
- Fixed stray formatting/typos: `DOCKET ,  WINTER` (Ep 2), `rail-apron apron blocks` (Ep 6), `KETTTREL-HIRED GUARDS` (Ep 10).
- Final automated verification: `extended_leakage_scan` = **0 findings**, strict regex hygiene scan = **0 hits**, Clean-Gold bundle sealed at `benchmarks/w18_iron_lantern_road/clean_gold/`.
