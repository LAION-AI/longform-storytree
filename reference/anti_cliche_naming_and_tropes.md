# Anti-Cliché Naming, Worldbuilding & Antithesis Guide

> Research-backed guardrails preventing LLM / Gemini / GPT / Claude "promptonyms," generic dark-fantasy compound nouns, and predictable AI plot templates. Mechanically enforced by `engine/validate.py` (**Rule `G34`**) and `engine/benchmark.py`.

---

## 1. Why Negative Prompts Alone Fail

Empirical analyses of Gemini, Claude, and GPT creative-writing outputs show that LLMs collapse onto a narrow cluster of statistically probable **"promptonyms"** (*Elara, Vance, Thorne, Mercer, Kael, Lyra, Varek, Corvus, Malakor*) and pseudo-epic dark-fantasy nouns (*obsidian, spire, hollow, veil, whisper, cinder, ashen, shadowfen, blackbriar*).

Simply telling a model *"avoid Elara"* causes it to slide to the nearest statistical neighbor (*Alara, Elena, Lyra*). Escaping AI-slop naming requires **both**:
1. **Silent Constructive Onomastic Grounding (In the Harness, NEVER Inside Story Root)** — internally anchoring concrete real-world phonetic palettes, occupational/topographic surnames, and plain historical materials *before* naming characters or places, without ever polluting `series_root.json` or `season_root.json` with anti-cliché meta-chatter.
2. **Silent Mechanical Validator Enforcement (`G34`)** — failing automatically in the engine whenever a promptonym or fantasy-slop noun sneaks into `series_root`, `season_root`, `expose`, `entities`, `plots`, or prose, without needing any anti-cliché flag inside the Story Root.

---

## 2. Mechanically Flagged LLM Promptonym & Slop Banlist (`G34`)

### A. Banned Overused First Names (All Major LLMs / Gemini Hall of Fame)
`Elara`, `Alara`, `Lyra`, `Lyraia`, `Seraphina`, `Kael`, `Kaelen`, `Kade`, `Cassian`, `Caspian`, `Varek`, `Malvorn`, `Malakor`, `Silas`, `Elias`, `Orion`, `Zephyr`, `Veyra`, `Vespera`, `Vesper`, `Aria`, `Nova`, `Lucien`, `Alastair`, `Corvus`, `Aris`, `Aureon`, `Aurelia`, `Aethel`, `Vaelen`, `Xandria`, `Kaelith`, `Soren`, `Nyx`, `Sylas`, `Thalia`, `Caelum`.

### B. Banned Overused Surnames
`Vance`, `Voss`, `Thorne`, `Mercer`, `Vane`, `Vale`, `Blackwell`, `Sterling`, `Blackwood`, `Ashford`, `Hawthorne`, `Delacroix`, `Volkov`, `Ravenwood`, `Nightshade`, `Vex`, `Cross`, `Graves`, `Frost`, `Shadow`, `Stormborn`.

### C. Banned AI Fantasy-Slop Worldbuilding Nouns & Lazy Compounds
- **Materials & Architecture:** `obsidian` (as default evil/ancient stone), `iron spire`, `duskspire`, `ravencrest`, `shadowfen`, `blackbriar`, `ashen covenant`, `hollow crown`, `cinder-pact`, `sunken star-empire`, `ley-cistern`, `whispering woods`, `shattered veil`, `blood-moon`.
- **Lazy MacGuffin & Villain Clichés:** generic `"Three Seals"` / `"Seven Seals"` countdowns, `"cackling robed cultists in obsidian caves"`, `"ancient star-empire"`, `"tear the veil"`, `"air crackled with ozone"`.

---

## 3. Silent Constructive Naming & Antithesis Protocol (Harness-Only Discipline)

Apply these rules **silently** during generation — NEVER write `onomastic_palette`, `structural_antitheses`, or `G34` boilerplate inside `series_root.json` or `season_root.json`:

1. **Anchor Every Culture in Distinct Real-World Phonology (Never Generic "Fantasy-ese"):**
   - *Central Feudal / River-Trade Realm:* Grounded Germanic/Alpine/Low-Country cadence — `Jakob, Tilman, Konrat, Dietmar, Otto, Jost, Hanno, Gero, Balthas, Lukas, Marta, Sabina, Hedwig, Greta, Gesine, Fenja`.
   - *Occupational & Topographic Surnames (How Real Feudal People Were Named):* `Riemer` (saddler), `Kolb` (club/mace-maker), `Brenner` (charcoal-burner/distiller), `Wirtz` (innkeeper), `Krenn` (horseradish-grower), `Hafner` (potter), `Kessel` (tinker), `Bruckner` (bridge-keeper), `Sattler`, `Tischler`.
   - *Eastern / Caravan-Route Culture:* Grounded Levantine/Persian/Andalusian phonology — `Nadira, Tariq, Salim, Shirin, Farid, Roshan, Zaynab, Harunabad, Al-Qamar` — never cartoon Orientalist gibberish.
2. **Build Places Out of Plain, Tactile Historical Materials:**
   - Not *"Obsidian Spire of Shadow"* → **`Red-Brick War-College of St. Branok`**, **`Osterbruck Salt-Quay`**, **`Kaltenbrück Limestone Hall`**, **`Tarmesh Flooded Copper-Works`**, **`The Copper Kettle Tavern`**, **`The Sunken Forest`**.
   - Real towns take names from bridges (`-bruck`), fords (`-furt`), mills (`-mühl`), clearings (`-rode`), salt-pans (`-salz`), or old saints — not `[Dark Word] + [Spire/Hollow/Crest]`.
3. **Phonetic Diversity Audit:**
   - No two major characters in the same episode may share the same opening syllable or ending rhythm.
   - Mix syllable counts naturally (1-syllable `Jost`, 2-syllable `Tilman`, `Marta`, `Jakob`, 3-syllable `Culmineo`, `Sabina`, `Nadira`).
4. **Structural Antitheses (Kill Predictable AI Plots Before Writing L1!):**
   - Explicitly list **≥3 genre/LLM plot clichés your series refuses**, paired with what replaces them:
     - *Refuse:* Spiky-robed black mage preaching evil from an obsidian cave. → *Antithesis:* Plain-spoken former university dean in grey wool who fixes a starving valley's collapsed irrigation sluices and cancels their feudal grain-debts while quietly binding their children into a soul-tithe contract.
     - *Refuse:* Generic "collect/break the Three Glowing Seals." → *Antithesis:* Real economic-ritual infrastructure — copper sluice-gates, signed parish debt-ledgers, and blood-ink land charters that legally and magically transfer an entire barony's agency.
     - *Refuse:* Instant villain-monologue exposition. → *Antithesis:* Characters discover truth piecemeal through concrete sensory discrepancies (a cultist gagging on sweet apple because soul-debt makes food taste like wet copper pennies; a priest casually mentioning their father's six years of free lentils).
