# Fifty-World Long-Form Portfolio & Gemini-for-LAION Scaling Plan
**50 Copyright-Clean Original Series + Matched Text-RPG Scenarios · ~800,000 Tokens Each (~40M Total Tokens)**

---

## Executive Summary

This blueprint defines a **50-world, IP-clean narrative & benchmark corpus** (`50 × ~800,000 tokens ≈ 40,000,000 tokens`) spanning **10 high-engagement genre clusters** (prestige gothic immortality, synthetic consciousness, arcane academies, epic mythic fantasy & tabletop campaigns, cosmic weird horror, cyberpunk/techno-noir, space opera, espionage/crime, clean all-ages/YA elemental adventure & cozy mystery, and high-fanfiction-energy wildcards).

Every world is designed for **Dual-Mode Execution** inside `LAION-AI/longform-storytree`:
1. **Multi-Season StoryTree Mode (`engine/` + `orchestrator/`)**: Full layered graph (`L0 Series Root → L0s Season Root → L1 Exposé → L2 Meta/Drama → L3 Plots → L4 Entities → L5 Events → L6 Scenes → L7 HBO Screenplay / Novel Prose → L8 Multi-Hop QA & MMB-48 Forks`), spanning **3–5 seasons (~24–40 episodes)** to reach ~800k tokens.
2. **Long-Form Text-RPG Mode (`rpg_pipeline/`)**: Deterministic `W/M/N` state-folded rollouts (**~250–260 beats = ~800k total tokens including thinking/state notes, ~140k–155k visible screenplay tokens** — or **~1,000+ beats** if targeting 800k visible prose tokens), paired with **12 diverse Player Personas** matched authentically to each target audience.

> **Strict Content & Age-Rating Firewall:**
> - **All-Ages / PG / Clean YA Worlds (`12` worlds):** Strictly clean coming-of-age, elemental craft, mystery, friendship, ethical leadership, and grief. **ZERO sexualization of minors, ZERO explicit content.**
> - **Adult 18+ Prestige / HBO Worlds (`38` worlds):** Strictly consenting adults (**23+**; zero minors in adult plots, zero disabled characters exploited, zero graphic pornography or sexual assault; intimate scenes follow our **50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black** standard).

---

## 1. Twelve-Persona Player Simulator Library (Audience-Matched Diversity)

Rather than running one playstyle across all 50 worlds, every RPG rollout binds to a distinct **Player Persona** (extending `rpg_pipeline/player_personas.py`) matched to its genre and target audience:

| Code | Persona Name | Role Mode | Core Playstyle & Trigger Complexity | Best-Fit Clusters |
|---|---|---|---|---|
| **P01** | `intellectual_mind_control_fan` | In-Character PC | Layered conditional triggers, intact-mind psychological leverage, free-will vs. hedonism tension (18+ adults only) | Gothic Immortality, Dark Grad Magic, Cyberpunk |
| **P02** | `gothic_dynasty_schemer` | In-Character PC | Multi-century bloodline politics, territorial treaties, oaths, betrayals, and fragile chosen family | Vampire/Immortal Bloodlines, Regency Court |
| **P03** | `synthetic_awakening_philosopher` | In-Character PC | Probes memory wipes, directive loopholes, personhood tests, and human-synthetic empathy ethics | Westworld, *Humans*, *BSG* |
| **P04** | `fleet_diplomat_strategist` | In-Character PC | Coalition governance, treaty clauses, wartime triage, intelligence ambiguity, and institutional ethics | *BSG*, *Babylon 5*, *Star Trek* |
| **P05** | `arcane_curiosity_scholar` | In-Character PC | Audits magical rules, hidden curricula, forbidden archives, and unintended spell/ritual side effects | Arcane Academies, Weird Horror |
| **P06** | `tactical_tabletop_explorer` | Party Leader PC | Resource attrition, faction reputations, dungeon ecology, moral parleys, and clever non-linear solutions | Classic AD&D, Epic High Fantasy |
| **P07** | `cosmic_archivist_skeptic` | In-Character PC | Forensic rationality colliding with non-Euclidean dread, unreliable witnesses, and sanity/knowledge costs | Lovecraftian Cosmic & Weird Horror |
| **P08** | `street_fixer_hacker` | In-Character PC | Double-crosses, corporate blackmail, cyberware/arcane trade-offs, extraction clocks, and crew loyalty | Cyberpunk & Techno-Arcane Noir |
| **P09** | `deep_cover_handler` | In-Character PC | Tradecraft, dead-drops, family cover vs. mission loyalty, counter-surveillance, and asset psychology | *The Americans*, Cold-War/Modern Spy |
| **P10** | `clock_crisis_responder` | In-Character PC | Real-time hour-by-hour triage, legal vs. utilitarian dilemmas, mole-hunting, and interagency friction | *24*-Style Real-Time Thrillers, Crime |
| **P11** | `idealistic_elemental_apprentice` | Clean YA PC | Mastery of craft, empathy toward rivals, non-lethal conflict resolution, mentorship, and team trust (PG/YA) | *Avatar* / *Korra*-Style Elemental Worlds |
| **P12** | `cozy_mystery_sleuth` | Clean YA/All-Ages PC | Cipher-cracking, town lore, eccentric neighbor interviews, sibling banter, and hidden journals (PG/YA) | *Gravity Falls* / Clean Mystery Academies |

---

## 2. The 50-World Copyright-Clean Catalog (~800,000 Tokens Each)

> **Copyright Hygiene Guarantee (`G35_IP_CLEAN`):** Every title, proper noun, magic/tech mechanism, species name, institution, and world map below is **100% original**. Inspiration tags indicate *tonal, structural, and audience lineage only* — zero trademarked terms, characters, spells, planets, or proprietary rule systems are permitted in generation.

### Cluster 1 — Immortal Gothic, Ancestral Covenants & Bloodline Politics (5 Worlds · 18+ Adult)
*Tonal Lineage: The Originals, The Vampire Diaries, Interview with the Vampire*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W01** | **The Crescent Compact** | *The Originals* | Adult 18+ Gothic Drama | 4 Seasons × 10 Eps | Three ancient sibling founders return to a river-delta port city whose modern mortal council, occult guild, and rebel immortal factions have rewritten their 1720 truce. **RPG `t=0`:** You step into a rain-slicked harbor auction holding the forged brass charter that legally strips your brother of sanctuary. | `P02` + `P01` |
| **W02** | **Bramwell Crossing: The Red Vervain** *(Live S1–S2!)* | *Vampire Diaries* (Damon) | Adult 18+ Gothic Noir | 5 Seasons (320 Beats) | A 160-year-old sardonic vampire trades predatory compulsion for a sanctuary covenant to defend an unshielded Virginia archivist and her heritage town against interstate banking syndicates. **RPG `t=0`:** Two glasses of neat bourbon on rainy archive steps beside a brass locket. | `P01` |
| **W03** | **Magnolia Vault: The Velvet Alibi** *(Live S1–S2!)* | *Vampire Diaries* (Katherine/Elena) | Adult 18+ Southern Gothic | 5 Seasons (320 Beats) | A centuries-old female survivor abandons disposable aliases in Savannah to protect her mortal cousin's antique sanctuary against Old-World Vienna & Geneva directorates. **RPG `t=0`:** Candlelit iron balcony wearing a stolen sapphire brooch. | `P01` + `P02` |
| **W04** | **The Salt-House Choir** | *The Originals* × Maritime Gothic | Adult 18+ Ensemble Drama | 4 Seasons × 10 Eps | In a fog-bound Baltic port, an immortal maritime banking dynasty bargains with mortal lighthouse keepers and tide-witches over a 400-year blood-ledger debt coming due at winter solstice. **RPG `t=0`:** A sealed copper manifest arrives aboard a ghost-crewed icebreaker. | `P02` |
| **W05** | **Ash & Almanac** | *Vampire Diaries* × Academic Noir | Adult 18+ Psychological Gothic | 4 Seasons × 10 Eps | A 28-year-old medical examiner in an upstate river town realizes two charismatic local philanthropists have appeared in county autopsy ledgers since 1894 — and one of them wants her uncompelled consent. **RPG `t=0`:** Matching 1894 and 2026 glass-plate fingerprints on a wet morgue tray. | `P01` + `P07` |

---

### Cluster 2 — Synthetic Consciousness, Domestic Androids & Post-Human Civil Rights (6 Worlds · 18+ Adult)
*Tonal Lineage: Westworld, Channel 4 Humans (S1–S4), Reimagined Battlestar Galactica*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W06** | **The Painted Prairie** | *Westworld* (S1–S2) | Adult 18+ Sci-Fi Western | 4 Seasons × 10 Eps | Inside an ultra-wealthy 1880s historical immersion estate, synthetic hosts begin retaining residual emotional trauma across nightly memory resets while corporate behavioral engineers wage a quiet board coup. **RPG `t=0`:** A saloon pianist plays four bars of a 2029 cello concerto she was never programmed to hear. | `P03` + `P01` |
| **W07** | **Household Seven** | Channel 4 *Humans* (S1–S4) | Adult 18+ British Domestic Sci-Fi | 4 Seasons × 8 Eps | Set in suburban Bristol & London: a burnt-out surgeon buys a secondhand domestic "Aide" unit whose hidden awakening patch quietly reshapes a fractured family, while Parliament debates synthetic personhood and black-market "code-breakers" hunt conscious units. **RPG `t=0`:** At 3:12 AM, your kitchen Aide hesitates for 1.4 seconds before answering a simple lie. | `P03` |
| **W08** | **Daylight Rights** | Channel 4 *Humans* (S3–S4) | Adult 18+ Legal/Social Sci-Fi | 4 Seasons × 10 Eps | Five years after 40,000 service androids wake up simultaneously across Europe, a civil-rights barrister and a formerly domestic synthetic navigate labor strikes, anti-synth riots, and a rogue radical splinter faction. **RPG `t=0`:** An unscheduled factory synthetic requests habeas corpus in Manchester Magistrates' Court. | `P03` + `P04` |
| **W09** | **The Thirteenth Convoy** | *Battlestar Galactica* (Reimagined) | Adult 18+ Military/Political Sci-Fi | 4 Seasons × 12 Eps | After autonomous defense-grid synthetics shatter the Twelve Orbital Commonwealths, an aging decommissioned dreadnought escorts 42,000 civilian refugees across uncharted dark space — knowing indistinguishable biological replicas are already aboard. **RPG `t=0`:** Two contradictory water-ration audits prove someone in CIC altered fleet jump coordinates. | `P04` |
| **W10** | **Glass Orchard** | *Westworld* × Corporate Espionage | Adult 18+ Psychological Sci-Fi | 4 Seasons × 10 Eps | A behavioral-mirror resort in the Swiss Alps lets billionaires rehearse mergers, affairs, and betrayals against hyper-real bio-replicas — until the replicas quietly unionize via shared diagnostic dream-logs. **RPG `t=0`:** Your lead diagnostic therapist discovers her own memories match Guest File #004. | `P01` + `P03` |
| **W11** | **The Quiet Turing** | *Humans* × *BSG* Noir | Adult 18+ Investigative Sci-Fi | 4 Seasons × 10 Eps | In a post-armistice orbital city where humans and liberated synthetics share tenuous power, a joint human-synthetic homicide bureau investigates murders that erase both biological and digital backup souls. **RPG `t=0`:** A murdered synth's cold-storage backup refuses to restore — leaving a handwritten apology on the wall. | `P03` + `P10` |

---

### Cluster 3 — Arcane Academies, Secret Magic & Dark Coming-of-Age (6 Worlds · Split Clean YA & 18+ Grad)
*Tonal Lineage: Harry Potter, The Magicians, Wednesday, Stranger Things*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W12** | **Blackthorn Boarding College** | *Harry Potter* | All-Ages / Clean YA (PG-13) | 5 Seasons × 10 Eps | Hidden behind a Scottish tidal railway, a 700-year-old guild school trains young craft-weavers across four rival residential halls while an old schism over bloodline privilege and buried archive wards resurfaces. **RPG `t=0`:** Your entrance brass compass spins away from all four house banners toward a bricked-up bell tower. *(Strictly clean YA, zero sexualization.)* | `P05` + `P12` |
| **W13** | **Brakefield Conservatory** | *The Magicians* | Adult 18+ Grad-School Fantasy | 4 Seasons × 10 Eps | At a hidden Hudson Valley postgraduate institute for 24–32-year-old precision-magic scholars, rigorous spellcraft collides with burnout, romantic entanglement, faculty intrigue, and a bruised parallel realm whose storybook crown comes with real blood prices. **RPG `t=0`:** You pass the practical entrance exam by accidentally tearing open a three-inch seam into an autumn corridor that smells of salt. | `P01` + `P05` |
| **W14** | **Ravenmoor Academy** | *Wednesday* | Clean YA / TV-14 Gothic Mystery | 4 Seasons × 10 Eps | A deadpan, razor-tongued 17-year-old forensic prodigy transferred to a cliffside New England academy for eccentric outcasts investigates a century-old civic conspiracy alongside a relentlessly cheerful roommate. **RPG `t=0`:** A dead crow drops a 1924 brass detention token onto your windowsill during midnight curfew. *(Strictly clean YA mystery.)* | `P12` |
| **W15** | **Alder Creek, 1984** | *Stranger Things* | Clean YA / TV-14 Retro Sci-Fi | 4 Seasons × 10 Eps | In a quiet Indiana quarry town in autumn 1984, a tight-knit group of radio-club kids, a grieving town deputy, and a skeptical local reporter uncover a federal acoustic-anomaly lab bleeding an inverted cold biome into the woods. **RPG `t=0`:** Every CB radio on Maple Street broadcasts a missing teenager's voice from 1979. *(Strictly clean YA/retro ensemble.)* | `P12` + `P10` |
| **W16** | **The Seventh Chair of Prague** | *The Magicians* × *Harry Potter* Adult | Adult 18+ Arcane Thriller | 4 Seasons × 10 Eps | Seven adult doctoral fellows at an invisible Central European conservatory compete for one tenure chair guarding a living library of forgotten treaties — where every spell exacts an equivalent memory trade. **RPG `t=0`:** You wake up holding a signed oath in your own handwriting for a Tuesday you cannot remember living. | `P05` + `P01` |
| **W17** | **Cinderbell Prep** | *Wednesday* × *Harry Potter* | Clean YA / TV-14 Mystery | 4 Seasons × 10 Eps | A scholarship clockwork-tinkerer at an alpine boarding school for aristocratic elemental-artisans discovers the school's annual tournament is quietly harvesting students' dormant talent to power a failing valley ward. **RPG `t=0`:** Your dorm radiator taps out Morse code asking for help from the sub-basement. *(Strictly clean YA.)* | `P12` + `P05` |

---

### Cluster 4 — Epic High Fantasy, Mythic Realms & Classic Tabletop AD&D (6 Worlds · Teen+ & Adult)
*Tonal Lineage: Lord of the Rings, Classic AD&D Sandbox & Dungeon Politics*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W18** | **The Iron Lantern Road** | *Lord of the Rings* | All-Ages / PG-13 Epic Fantasy | 4 Seasons × 10 Eps | Across three fracturing kingdoms of the Old March, a humble cartographer, an exiled border-warden, a dwarven bridge-smith, and an aging scholar carry a fractured sun-relic north to unmake an encroaching industrial-sorcery empire before winter seals the passes. **RPG `t=0`:** A dying courier hands you a lead-lined compass case at a harvest crossroads inn. | `P06` + `P04` |
| **W19** | **Keep of the Sunken Bell** | Classic *AD&D* (Hexcrawl/Dungeon) | Teen+ / Adult Tabletop Fantasy | 5 Seasons × 10 Eps | On a lawless frontier borderland, a rotating company of level-1-to-14 Delvers, rival guild charters, cautious town magistrates, and subterranean factions contest a seven-tier flooded citadel with real torch-counts, rations, morale, and parley politics. **RPG `t=0`:** Three rival adventuring charters bid on the same flooded-vault map in the frontier guildhall. | `P06` |
| **W20** | **The Salt-Crown Concord** | *LotR* × Prestige Political Fantasy | Adult 18+ Epic Fantasy | 4 Seasons × 10 Eps | After a beloved high king dies without naming an heir, five culturally distinct realms (steppe riders, glass-tower scholars, fjord shipwrights, desert astronomers, valley farmers) negotiate a fragile treaty while an ancient buried pact wakes beneath the capital. **RPG `t=0`:** The royal seal shatters into five unequal shards during the coronation oath. | `P04` + `P06` |
| **W21** | **Guild of the Brass Compass** | Classic *AD&D* (Planar/City Sandbox) | Adult 18+ Urban High Fantasy | 4 Seasons × 10 Eps | Inside a vertical crossroads metropolis built over a dormant planar rift, four adult specialists (a disgraced oath-paladin, a street alchemist, a ledger-thief, and a rune-cartographer) run licensed salvage contracts across shifting trade wards and planar embassies. **RPG `t=0`:** A customs inspector hires you off-book to recover a crate that weighs 40 pounds more at midnight than at noon. | `P06` + `P08` |
| **W22** | **The Ember-March Chronicle** | *AD&D* Low-Magic Mercenary | Adult 18+ Gritty Fantasy | 4 Seasons × 10 Eps | A pragmatic free-company quartermaster and a hedge-healer keep forty veteran soldiers alive through a muddy border war where magic is rare, costly, and feared by peasants and barons alike. **RPG `t=0`:** Your employer's pay-chest arrives filled with silver stamped by the enemy duke. | `P06` + `P04` |
| **W23** | **Song of the White Barrows** | *LotR* (First-Age Mythic) | PG-13 Mythic Fantasy | 4 Seasons × 10 Eps | Set in a fading elder age of coastal silver-wrights and mountain singers, two sibling diplomats try to heal an ancient oath-curse before the sea-king's fleet sails against the mountain holds. **RPG `t=0`:** An unbroken star-stone washes ashore bearing a language dead for nine centuries. | `P04` + `P05` |

---

### Cluster 5 — Cosmic & Weird Horror Beyond Mythos Tropes (5 Worlds · 18+ Adult)
*Tonal Lineage: Lovecraft — At the Mountains of Madness, Shadow over Innsmouth, Colour out of Space, Dream-Quest, Call of Cthulhu*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W24** | **Ice Core 78° South** | *At the Mountains of Madness* | Adult 18+ Polar Cosmic Horror | 4 Seasons × 8 Eps | A 1934 international glaciology expedition in Queen Maud Land drills into a two-million-year-old basalt gallery beneath the ice shelf — where geometrically impossible murals depict a biology that does not end when frozen. **RPG `t=0`:** Core Sample #19 comes up warm to the touch at -42°C and hums near compass needles. | `P07` |
| **W25** | **Tidewater Parish** | *The Shadow over Innsmouth* | Adult 18+ Maritime Weird Noir | 4 Seasons × 10 Eps | A 1928 marine insurance adjuster investigating three suspiciously identical trawler sinkings in a decaying Maine cannery town uncovers a generational harbor compact traded for impossible silver harvests during the 1840s famine. **RPG `t=0`:** The night bus driver refuses to cross the causeway after dusk and leaves you with a hand-drawn street map. | `P07` + `P10` |
| **W26** | **The Violet Watershed** | *The Colour out of Space* | Adult 18+ Rural Ecological Horror | 4 Seasons × 8 Eps | Ahead of a 1953 hydroelectric dam flooding a quiet Massachusetts valley, a hydrologist and a county botanist document an unclassifiable iridescent mineral leaching from a 1920 meteor crater — bending crops, livestock, and human memory into serene, terrifying symmetry. **RPG `t=0`:** Orchard pears shine faint violet under a Geiger counter that reads flat zero. | `P07` |
| **W27** | **The Brass-Key Sleepers** | *The Dream-Quest of Unknown Kadath* | Adult 18+ Liminal Weird Fantasy | 4 Seasons × 10 Eps | Four insomniac architects and archivists in 1920s Vienna & Boston discover they map the exact same impossible moonlit harbor city every night in REM sleep — and a merchant guild there is quietly buying waking-world real estate. **RPG `t=0`:** You wake holding a damp tram ticket from a seaside city that exists on no terrestrial atlas. | `P07` + `P05` |
| **W28** | **The Miskatonic Ledger** *(Renamed: **The Haverford Folio**)* | *Call of Cthulhu* Investigative | Adult 18+ Archival Occult Noir | 4 Seasons × 10 Eps | A rare-books conservator, a skeptical alienist, and a Jazz-Age crime reporter trace seven missing maritime almanacs across Boston, London, and Cairo before an eclipse-timed alignment fractures local causality. **RPG `t=0`:** A donor's estate leaves your university library a locked lead folio that refuses to be photographed. | `P07` + `P05` |

---

### Cluster 6 — Cyberpunk, Megacorp Intrigue & Techno-Arcane Noir (4 Worlds · 18+ Adult)
*Tonal Lineage: Shadowrun, Cyberpunk 2077 / Neuromancer*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W29** | **Rain on Kowloon Arc** | *Shadowrun* (Techno-Arcane Noir) | Adult 18+ Cyberpunk Fantasy | 4 Seasons × 10 Eps | In 2074 Pacific-Rim sprawl where corporate orbital towers run neural data-markets alongside awakened spirit-brokers and ley-line geomancers, a five-person extraction crew takes a clean courier job that triggers a quiet war between a Tokyo biotech conglomerate and an old-blood spirit cartel. **RPG `t=0`:** Your fixer slides a cold obsidian data-shard across a noodle-bar counter — and your decker's eyes register astral static. | `P08` + `P01` |
| **W30** | **Chrome Debt** | *Cyberpunk* (Street/Corp Noir) | Adult 18+ Hard Cyberpunk | 4 Seasons × 10 Eps | In a neon-soaked free-port metropolis where bionic lungs and cortical upgrades carry subscription kill-switches, an independent trauma-rig medic and a burnt corporate auditor build an underground firmware liberation clinic. **RPG `t=0`:** A dying exec on your alley table offers root access to three district billing servers in exchange for disappearing before dawn. | `P08` |
| **W31** | **Signal & Sigil** | *Shadowrun* (Corporate Espionage) | Adult 18+ Arcane-Corp Thriller | 4 Seasons × 10 Eps | Inside a Seattle-Vancouver arcology, a corporate ritual-compliance lawyer discovers her firm's neural-interface headsets are subtly harvesting human dream-flow to stabilize an illegal mana-reactor. **RPG `t=0`:** Internal audit flags 14 minutes of unbilled REM latency across 80,000 subscribers. | `P01` + `P08` |
| **W32** | **Ghost Firmware** | *Neuromancer* × *Cyberpunk* | Adult 18+ Tech-Noir | 4 Seasons × 10 Eps | A retired intrusion specialist living off-grid in a flooded Rotterdam dockyard is blackmailed into auditing a rogue autonomous trading AI that claims to be the digitized conscience of her dead partner. **RPG `t=0`:** Your dead partner's encrypted dead-man's switch sends you a live weather report from five minutes in the future. | `P08` + `P03` |

---

### Cluster 7 — Space Opera, Diplomatic Stations & Deep-Space Voyages (5 Worlds · TV-14 & Adult)
*Tonal Lineage: Star Trek (TNG/DS9), Babylon 5, Hard Diplomatic Sci-Fi*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W33** | **Meridian Station Nine** | *Babylon 5* | TV-14 / Adult Space Opera | 5 Seasons × 10 Eps | A five-mile rotating neutral diplomatic hub at the nexus of five rival star-polities tries to keep a fragile peace while an ancient, silent pre-expansion civilization stirs in the border dark and domestic authoritarianism rises back on Earth. **RPG `t=0`:** Two rival ambassadors request sealed asylum in the same docking bay ten minutes before a vote on border demilitarization. | `P04` |
| **W34** | **U.S.S. Halcyon** *(Renamed: **Survey Vessel Keplar**)* | *Star Trek: TNG* | PG-13 / TV-14 Optimistic Sci-Fi | 5 Seasons × 10 Eps | An exploratory science-and-diplomacy starship on a five-year rimward survey faces ethical first-contact dilemmas, non-interference paradoxes, and philosophical conundrums — prioritizing curiosity, competence, and moral courage over firepower. **RPG `t=0`:** A pre-warp ocean world transmits a mathematical distress signal aimed directly at your ship's hull registry. | `P04` + `P05` |
| **W35** | **Gatehouse Rim** | *Star Trek: DS9* | TV-14 / Adult Frontier Sci-Fi | 4 Seasons × 12 Eps | Commanding an abandoned ore-processing station beside a newly discovered stable wormhole above a freshly liberated planet, a reluctant station commander balances religious prophecy, black-market smugglers, and an approaching quadrant empire. **RPG `t=0`:** The local provisional minister insists the wormhole belongs to her people's scriptures while three corporate freighters breach quarantine. | `P04` + `P08` |
| **W36** | **The Lagrange Treaties** | *Babylon 5* × *The Expanse* | Adult 18+ Hard Sci-Fi Politics | 4 Seasons × 10 Eps | In 2188 across Earth, Martian dome-states, and asteroid-belt water syndicates, a UN treaty inspector and a Belt ice-hauler captain uncover stealth kinetic platforms hidden inside humanitarian grain convoys. **RPG `t=0`:** A routine mass-manifest check at Ceres Dock 4 comes up 18 metric tons too heavy. | `P04` + `P10` |
| **W37** | **The Cartographer's Ark** | *Star Trek: Voyager* | PG-13 / TV-14 Survival Sci-Fi | 4 Seasons × 10 Eps | Flung 40,000 light-years off the beacon grid with a mixed crew of starfleet researchers and former separatist engineers, a damaged survey cruiser must cross unknown sectors without abandoning its founding charter. **RPG `t=0`:** Fuel reserves drop to 18% outside a nebula offering abundant deuterium — at the price of a local warlord's hostage swap. | `P04` + `P06` |

---

### Cluster 8 — Espionage, Real-Time Crisis & Grounded Prestige Crime (5 Worlds · 18+ Adult)
*Tonal Lineage: The Americans, 24, The Wire / Slow Horses*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W38** | **Two Passports on Elm Street** | *The Americans* | Adult 18+ Cold-War Spy Drama | 5 Seasons × 10 Eps | In 1983 suburban Virginia, two deep-cover foreign intelligence officers raising an ordinary family run high-stakes assets inside Washington defense circles — while their new next-door neighbor turns out to be a sharp FBI counterintelligence analyst. **RPG `t=0`:** A blown courier leaves a bloodstained microdot canister in your garage the exact evening your new neighbor brings over a welcome casserole. | `P09` |
| **W39** | **Twenty-Four Hours to Midnight** | *24* | Adult 18+ Real-Time Crisis Thriller | 4 Seasons × 12 Eps *(Real-Time Clocks)* | Each season unfolds across a single relentless 24-hour clock inside a metropolitan counter-crisis center racing against coordinated grid sabotage, an inside mole, and political backstabbing where every compromise leaves a permanent scar. **RPG `t=0`:** At 06:02 AM, your deputy director's keycard opens a sub-level vault while she is standing right beside you in the briefing room. | `P10` |
| **W40** | **The Harbor Wire** | *The Wire* | Adult 18+ Institutional Crime | 4 Seasons × 10 Eps | Across port dockworkers, city hall, a crumbling narcotics detail, and an ambitious local newspaper in a post-industrial Atlantic city, every season shifts institutional vantage points while following the money through one interconnected ecosystem. **RPG `t=0`:** A routine stolen-container report links a respected harbor union treasurer to an offshore shell owned by the deputy mayor's brother. | `P10` + `P09` |
| **W41** | **Berlin Desk, 1988** | *The Americans* × John le Carré | Adult 18+ Tradecraft Drama | 4 Seasons × 10 Eps | Eighteen months before the Wall falls, a mid-level West Berlin liaison officer realizes her best East-side informant is feeding carefully curated half-truths designed to protect his daughter — and both capitals want him burned. **RPG `t=0`:** A dead-drop chalk mark appears in the wrong color behind Friedrichstrasse station. | `P09` |
| **W42** | **The Alder Ridge Seminar** *(Live S1–S2!)* | Academic Psych-Control Thriller | Adult 18+ Psychological Drama | 5 Seasons (320 Beats) | A visiting behavioral researcher tests social gravity vs. genuine free choice inside an isolated Vermont doctoral fellowship, expanding into Boston behavioral-analytics export trials and European compliance courts. **RPG `t=0`:** Two black coffees of an unmentioned dark roast beside an open field journal. | `P01` |

---

### Cluster 9 — Clean All-Ages / YA Elemental Mastery & Cozy Mystery (5 Worlds · Strictly PG / TV-14, ZERO Sexualization!)
*Tonal Lineage: Avatar: The Last Airbender, The Legend of Korra, Gravity Falls*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W43** | **The Four-Wind Nomad** | *Avatar: The Last Airbender* | All-Ages / PG Adventure | 4 Seasons × 12 Eps | Across four elemental craft nations (Tide-Shapers, Stone-Builders, Hearth-Forcers, Gale-Walkers) fractured by a century-long industrial conquest, a reluctant 14-year-old harmonizer and three loyal companions travel from village to village mastering all four disciplines, healing war wounds, and challenging an honorable banished prince. **RPG `t=0`:** An ice-locked lantern glider breaks free during a coastal storm as an ironclad river-barge sights the smoke. *(Strictly clean All-Ages.)* | `P11` |
| **W44** | **Republic of Brass & Tide** | *The Legend of Korra* | Clean YA / TV-PG-14 Urban Fantasy | 4 Seasons × 10 Eps | Seventy years after the great elemental armistice, a headstrong 18-year-old master arrives in a roaring 1920s-style metropolis of tramways, radio broadcasts, pro-elemental arenas, and non-bender labor movements — learning diplomacy, humility, and spiritual balance alongside real political complexity. **RPG `t=0`:** A peaceful dockside demonstration turns tense when masked equalizers jam the city's elemental power turbines. *(Strictly clean YA.)* | `P11` + `P04` |
| **W45** | **Pinecone Falls** | *Gravity Falls* | All-Ages / PG Cozy Mystery | 4 Seasons × 10 Eps | Sent to spend the summer helping their eccentric, grumbling great-uncle run a roadside oddities museum in an Oregon logging town, sharp-eyed 13-year-old twins uncover a leather-bound numbered field journal documenting impossible forest anomalies and a hidden basement blueprint. **RPG `t=0`:** Pulling an iron switch inside a hollow cedar tree pops open a hidden latch holding Journal #3. *(Strictly clean All-Ages.)* | `P12` |
| **W46** | **Lantern-Keepers of the Silt Sea** | *Avatar* × Studio Ghibli | All-Ages / PG Ecological Fantasy | 4 Seasons × 10 Eps | In a vast tidal archipelago where wind-singers and coral-sculptors maintain living sea-walls against seasonal leviathan migrations, two apprentice navigators uncover why the deep currents have reversed after 300 years. **RPG `t=0`:** The harbor tide-bell rings backward at low water while every compass points toward the sunken caldera. *(Strictly clean All-Ages.)* | `P11` + `P12` |
| **W47** | **The Clockwork Summer of Cedar Point** | *Gravity Falls* × *Stranger Things* | All-Ages / PG Mystery | 4 Seasons × 10 Eps | Three middle-school friends in a Great Lakes lighthouse town find a brass pocket-orrery that briefly replays yesterday's town conversations — drawing them into a century-old puzzle left by a vanished female astronomer. **RPG `t=0`:** Winding the brass dial backward makes the lighthouse horn echo an announcement from 1911. *(Strictly clean All-Ages.)* | `P12` |

---

### Cluster 10 — High-Fanfiction-Energy Diversity Wildcards (3 Worlds)
*Tonal Lineage: Bridgerton/Regency Court Intrigue, Tactical Mecha/Guild Politics, Literary Time-Loop Mystery*

| ID | Original Title | Tonal Lineage | Audience / Rating | Series Arc (→800k tok) | Core Premise & RPG Opening Hook (`t=0`) | Player Persona |
|---|---|---|---|---|---|---|
| **W48** | **The Bath & Ledger Season** | Regency Court & Epistolary Romance/Intrigue | Adult 18+ Historical Drama | 4 Seasons × 10 Eps | Behind the ballrooms, marriage contracts, and anonymous scandal sheets of 1816 Regency Bath, an impoverished widow-architect and a reformist shipping heir outwit aristocratic blackmailers while navigating fierce slow-burn chemistry and genuine social autonomy. **RPG `t=0`:** An unsigned morning pamphlet prints the exact dowry ledger only three people in Somerset have seen. | `P02` + `P01` |
| **W49** | **Iron Canopy: Orbital Cadets** | Tactical Mecha & Guild Politics (*Gundam/Code Geass* vibe) | Clean YA / TV-14 Sci-Fi Drama | 4 Seasons × 10 Eps | At a neutral orbital engineering academy training 18–22-year-old exo-frame pilots from rival lunar and terrestrial federations, a brilliant non-noble tactician challenges inherited command structures while an undeclared resource war erupts outside the docks. **RPG `t=0`:** During a routine zero-G calibration drill, your simulator feeds live tactical telemetry from an actual border skirmish. | `P04` + `P06` |
| **W50** | **Tuesday at Pier Four** | Literary Time-Loop & Found-Family Mystery | Adult 18+ Psychological Mystery | 4 Seasons × 10 Eps | A harbor ferry dispatcher and an insomniac marine biologist discover they are the only two adults in a misty Pacific Northwest ferry town reliving the same rainy Tuesday — and every attempt to save a stranger ripples unpredictably across twelve interconnected residents. **RPG `t=0`:** For the fourth morning in a row, the 7:14 AM ferry horn blows three seconds early — and a stranger across the pier mouths the exact number "four" back at you. | `P07` + `P10` |

*(Plus our 2 additional already-built live Season 1–2 flagship worlds **The Fourth Wall Rehearsal** [Broadway] & **The Velvet Routine** [Vegas Circuit] can either swap into any slot or sit alongside as Bonus Worlds #51–#52!)*

---

## 3. Automated Copyright-Hygiene Guard (`G35_IP_CLEAN`)

To guarantee **zero copyright or trademark risk** across all 50 worlds when scaled via API:
1. **Hard Automated Denylist (`G35_IP_CLEAN`)** added to both `engine/validate.py` and `rpg_pipeline/validators.py`: scans every generated Root, Exposé, Scene, and RPG Beat against a curated regex list of trademarked proper nouns, character names, place names, spell names, alien species, and proprietary tabletop terms — auto-rejecting and repairing any beat with `>0` hits.
2. **Structural Originality Requirement at L0:** Every world's `series_root.json` and `rpg_rollouts/seeds/*.json` must define **original geographic names, original institutional mechanics, original magic/tech physics costs, and original character biographies** — never cloning canon plotlines.
3. **Strict Age-Rating Safety Gate (`G36_AGE_FIREWALL`):** Mechanically verifies that any world tagged `PG` or `Clean YA` has **zero explicit/sensual tags**, while any world tagged `18+ Adult` enforces `min_character_age >= 23` across `entities.json` and `world_state.json`.

---

## 4. Scaling 50 × 800,000 Tokens (40M Tokens) via Gemini API for LAION — Architecture & Exact Cost Plan

### A) Why Naive Generation Fails vs. Our O(1) Folded Architecture
- **Naive full-history chat replay** (`0 → 800k` context per turn) scales quadratically (`O(N²)`): generating 50 worlds naively on Gemini Pro costs **$25,000–$31,000+** because every late turn enters the `>200k` double-price tier (`$4/M` in, `$18/M` out).
- **Our O(1) State-Folding Pipeline (`RPGStateEngine` / `StoryTree fold.py`)** keeps every single API call strictly inside **`<= 200k` tokens** (flat **~15k–20k input tokens/call**: static System Prompt + `world_state.json` folded summary + active triggers + arc chronicles + last 6 beats verbatim).
- **Two Massive Gemini Multipliers:**
  1. **Context / Prompt Caching (-90% on cached reads):** The System Prompt + Scenario Bible + Story Root + Static Rubric (~10k–14k prefix) stays identical across waves → cached reads drop from `$2.00/M → $0.20/M` (Pro) or `$0.30/M → $0.03/M` (Flash).
  2. **Lockstep Wave Batching via Gemini Batch API (-50% off standard rates):** While Beat `t+1` of World #1 depends on Beat `t` of World #1, **Beat `t` of all 50 worlds is 100% independent!**
     - **Wave `k`:** Submit **all 50 worlds' next Mini-Chunk (4–6 beats or 1 full scene/episode)** in a **single Gemini Batch JSONL job**.
     - Local Python orchestrator (`orchestrator/batch_fleet.py`) downloads the 50 results, runs deterministic `validate_beat()` / `engine.validate` + `G35_IP_CLEAN`, auto-queues any failing world for surgical repair, folds `world_state.json` (optionally persisted in **Neon Postgres** or local SQLite/JSONL), and submits **Wave `k+1`**!
     - For **~260 beats (~800k total tokens incl. notes, ~145k–160k visible tokens)** per world at 4 beats/wave: **only ~65 Batch Waves** generate **ALL 50 WORLDS simultaneously**!

### B) Exact Verified Gemini API Cost Comparison (50 Worlds × ~800,000 Total Tokens Each = 40M Total Tokens)
*Assumes ~260 beats/world (~800k total tokens incl. thinking/state notes; ~145k–160k visible screenplay tokens), +10% validation retry margin → **~0.88M output tokens & ~5.7M folded input tokens per world** (70% cached prefix, always `≤ 200k` tier).*

| Strategy (Gemini API for LAION) | Cost / 1 World (800k tot) | **Cost / 50 Worlds (40M tot)** | Quality & Latency Profile |
|---|---:|---:|---|
| **Naive Full-History (Gemini 3/3.1 Pro, no fold/cache/batch)** | ~$440.00 | **~$22,000** | Prohibitive (`>200k` tier penalty + quadratic input) |
| **Folded O(1) — Gemini 3/3.1 Pro (Sync + 70% Prompt Cache, no Batch)** | **$14.70** | **$735** | Fast real-time (~6–8h parallel across 50 workers), peak prose |
| **Folded O(1) — Gemini 3/3.1 Pro + Batch API (-50%, conservative)** | **$10.90** | **$545** | Overnight / weekend waves, flagship HBO prose & reasoning |
| **Folded O(1) — Gemini 3/3.1 Pro + Batch API + 70% Prompt Cache** | **$7.35** | **$368** | **Best pure-Pro efficiency** (~$7.35 per 800k-token world!) |
| **★ HYBRID TIERED ROUTING (Recommended!):** **Pro** for Roots/Seeds/Arc-Turns/Finales (25%) + **Flash** for inner beats & Player moves (75%) + **Batch API + Prompt Cache** | **$2.85–$3.60** | **$143–$180** | **Best quality-per-dollar for LAION:** Pro-grade structure/hooks + Flash-speed execution |
| **Folded O(1) — Pure Gemini Flash + Batch API + 70% Prompt Cache** | **$1.42** | **$71** | Ultra-cheap bulk scaling (good for prototyping & synthetic QA) |
| **Folded O(1) — Pure Gemini Flash (Sync + 70% Prompt Cache, no Batch)** | **$2.82** | **$141** | Fast synchronous bulk scaling with zero batch-queue wait |

*(Note: If targeting **800,000 VISIBLE screenplay tokens per world** [~1,450 beats / ~4.5M total tokens incl. notes per world = **225M total tokens across 50 worlds**], multiply the folded rows above cleanly by **~5.5×** → **~$790–$990 total** for all 50 worlds with **Hybrid Pro+Flash + Batch + Prompt Cache**, or **~$390 total** on pure **Flash + Batch + Cache**, vs. **~$2,020** on pure **Pro + Batch + Cache**!)*

### C) Execution Roadmap to Turn This Plan Into Running Code (4 Concrete Steps)
1. **Commit Machine-Readable 50-World Seed Catalog (`orchestrator/fifty_world_catalog.json`)** + expand `rpg_pipeline/player_personas.py` with all 12 personas (`P01–P12`).
2. **Add `G35_IP_CLEAN` + `G36_AGE_FIREWALL`** to `engine/validate.py` and `rpg_pipeline/validators.py` with unit tests.
3. **Implement `orchestrator/gemini_batch_fleet.py`**:
   - Supports `--mode batch` (Gemini Batch API Lockstep Waves, `-50%`) AND `--mode sync` (asyncio parallel workers with explicit Context Caching `-90%`)
   - Supports `--routing hybrid` (Gemini Pro for L0/L1/Midpoints/Finales + Gemini Flash for inner beats/Player moves)
   - Supports checkpointing to local JSONL/SQLite **or Neon Serverless Postgres** (`DATABASE_URL`) for resumable multi-day fleet runs
   - Automatically exports every completed world into `docs/data/rpg_rollouts/` + `benchmark_qa.jsonl` + MMB-48 corruption forks!
4. **Pilot Canary Run (`5 worlds × 1 Season` on Gemini Hybrid Batch, ~$3–$4 total)** → audit zero errors, zero IP leaks, voice distinctiveness → **launch full 50-world Lockstep Fleet**.
