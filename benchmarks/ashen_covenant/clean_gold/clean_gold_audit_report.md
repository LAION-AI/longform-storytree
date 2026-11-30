# Gate-0 Clean-Gold Plausibility & Continuity Audit Report
**Series:** `ashen_covenant` (*The Ashen Covenant*, Season 1 Pilot, Episode 01)
**Format:** Adult Dark Feudal-Political Fantasy Screenplay (~4.7k words, 6 `.fountain` scenes)
**Audit Status:** `CLEAN_GOLD_VERIFIED`
**Clean-Gold SHA-256:** `d7b57310a4058de12fcbe36f5cf0217d7f4b2825b66ae704dfc8c7f909163baf`
**Word Count / Est. Tokens:** 4,654 words / 6,190 tokens
**Audit Scope:** Full line-by-line read of `series_root.json`, `WORLD_BIBLE_PANTHEON.md`, `s01/expose.json`, and all 6 prose scenes (`s01/prose/ep-01_sc-001.fountain` .. `ep-01_sc-006.fountain`) across all 6 Gate-0 axes.

---

## Executive Summary
All 6 scenes of the `ashen_covenant` pilot were read in full and audited across M2 Epistemic Fog-of-War, Identity/Names/Ages/Kinship & Titles, Timeline/Geography/Travel Physics & Scene Seams, Object Custody & Quantitative Accounting, Emotional/Social & World-Rule Plausibility, and Zero-Tolerance Hygiene.

A total of **14 concrete continuity, epistemic, spatial, object-custody, quantitative, world-rule, and hygiene defects** were identified and surgically repaired directly in `s01/prose/ep-01_sc-001.fountain` through `ep-01_sc-006.fountain`. Post-repair verification confirms **zero leakage** (`extended_leakage_scan == []`), zero `—`/`–`, zero `PERMA` tokens, zero meta-tokens (`END OF EPISODE ONE`, etc.), and full cross-scene mental-model integrity.

---

## Audit Findings & Surgical Repairs by Axis

### 1. M2 Epistemic Fog-of-War & Perception Repairs
- **`ep-01_sc-001.fountain` & `ep-01_sc-005.fountain` (Pip's observation of soot-veined thumbs):** In `sc-001`, only the lone Hooded Courier has faint soot-black veins beneath his *left* thumbnail (and the Dock Lookout is unhooded and uncorrupted), yet in `sc-005` Pip claimed `"hoods pulled low, black dirt under their thumbs"` from twenty feet away in dim fog. Brought the crate beneath a sputtering wall-torch ten feet from Pip's hiding spot in `sc-001` and corrected Pip's testimony in `sc-005` to singular (`"the tall one had his hood pulled low, dark soot-streaks crawling under his left thumbnail"`).
- **`ep-01_sc-005.fountain` (Watchman encounter chronology):** Pip told the twins the river watchman caught the raiders `"prying the iron box"`, contradicting `sc-001` where the watchman was already killed and sunk before the courier cracked the lead seam. Corrected to `"hauling the iron box"`.
- **`ep-01_sc-003.fountain` (Yvaine's premature wax-seal disappearance):** At Late Afternoon (`sc-003`), Lady Yvaine ordered Veyra to `"Find whoever walked off with the wax seals"` even though the half-melted crimson wax shipping seal remained lying on the floor of Warehouse Four until Dusk (`sc-004`). Repaired to `"Find whoever took the cargo and broke my council wax."`

### 2. Identity, Ages & Quantitative Accounting Repairs
- **`ep-01_sc-002.fountain` (Hearth chair count & annual duration math):** Corrected `"the fourth empty chair beside the hearth -- the chair Bramwell has paid for every autumn for eleven years"` to `"the third chair beside the hearth -- the empty seat Bramwell has paid for every autumn for thirteen years"`, aligning with the three-person family (Culmineo, Cassian, Bramwell) and Culmineo's line `"since we were ten"` (twins are 23 -> 13 years).
- **`ep-01_sc-002.fountain` (Cassian's hand injury consistency):** Changed `"bruised left thumb"` to `"calloused left thumb"` to avoid colliding with his established split right knuckles (`sc-002` L26, L40).
- **`ep-01_sc-005.fountain` (Boot-count math):** Corrected `"six iron-shod boots"` (which would be 3 people) to `"iron-shod wardens"` matching the six Aureon wardens + Preceptor Varek who storm the cellar in `sc-006`.
- **`ep-01_sc-006.fountain` (Recall Bond phrasing):** Tightened `"four hundred silver crowns overdue"` to `"four hundred silver crowns still owed"` to align with the active 7-year Iron Spire Recall Bond rule (`series_root.json`).

### 3. Spatial Continuity & Object Custody Repairs
- **`ep-01_sc-001.fountain`, `ep-01_sc-002.fountain`, `ep-01_sc-004.fountain` (Bramwell's cart type & location):** Unified `"splintered handcart"` (`sc-001`), `"two-wheel mule-cart abandoned behind Warehouse Four"` (`sc-002`), and `"empty two-wheel handcart"` (`sc-004`) to a consistent **`two-wheel mule-cart`** parked **inside Warehouse Four** (matching Bramwell's oak yoke-brand and mule-ring on the shaft).
- **`ep-01_sc-001.fountain` -> `ep-01_sc-004.fountain` (Talisman origin & blood-pool separation):** In `sc-001`, Bramwell's neck talisman previously tumbled *out of* the sealed crate's burlap packing and landed right beside the wax seal by the axle, contradicting both the sealed crate and `sc-004` where Culmineo finds the wax seal by the axle and Cassian finds the blood pool + talisman five paces toward the river door. Repaired `sc-001` so the snapped talisman shakes loose from the crate's *outer burlap lashing* and skitters into the watchman's blood pool five paces toward the river door while the wax seal rolls near the cart axle.
- **`ep-01_sc-005.fountain` -> `ep-01_sc-006.fountain` (Stone salt-crock custody & cellar lighting):** Brother Anselm previously left his cracked stone salt-crock upstairs (`sc-005`) yet held it in the cellar (`sc-006`), and Varek examined the wax seal `"to the lantern light"` after Cassian ordered the lone cellar candle killed. Added Anselm tucking the stone crock under his arm to refill below (`sc-005`) and gave the raiding wardens flaring storm-lanterns (`sc-006`).

### 4. World-Rule Plausibility Repairs
- **`ep-01_sc-006.fountain` (Wax seal luminescence):** Replaced `"glowing crimson wax seal"` with `"cracked crimson wax seal"`, preserving the grounded low-to-mid magic rule where Ozymar star-script only glimmers faintly during active astral-sight cadence (`sc-004`).

### 5. Zero-Tolerance Hygiene & Prose Polish
- **`ep-01_sc-006.fountain`:** Stripped out-of-world meta-footer `END OF EPISODE ONE`.
- **`ep-01_sc-004.fountain` & `ep-01_sc-005.fountain`:** Fixed typo `"pocketting"` -> `"pocketing"` and tense drift `"coaxed"` -> `"coaxes"`.
- **Automated Verification:**
  - `extended_leakage_scan(st.full_text)`: **0 findings**
  - Em-dashes (`—`), en-dashes (`–`), `PERMA`, stray markdown (`**`, `##`, `---`, `` ` ``), JSON blocks, meta-tokens: **0**
