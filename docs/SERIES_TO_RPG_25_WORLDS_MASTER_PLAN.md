# Master Plan & Cost Estimate: 25 Companion RPG Worlds (1-to-1 Paired With Every Series)

> **Status:** Planning & Cost Proposal (ZERO RPG API calls submitted yet)
> **Model & Pricing Baseline:** `gemini-4-neon` Batch API (`-50%` flat up to 1M context: `$1.50/1M` uncached input, `$0.075/1M` cached input, `$7.50/1M` output; **ZERO Prompt Folding**)
> **Current Budget Snapshot:** Wave 1 (`$36.95`) + 11x 1M RPG Audits (`~$15.05`) + Wave 2 12-Series Batch (`~$44–$48` projected, currently at `$30.89` in Wave 5c) + `w63_loss_function` (`$0.00` Subscription) = **`~$96–$100` spent / `$500.00` cap → `~$400` remaining**.

---

## 1. Scope: All 25 Unique Series Worlds -> 25 Paired 5-Season RPG Campaigns

We currently have **26 series entries** across the repository representing **25 distinct narrative worlds** (`red_milestone_nocturne` pilot and `w58_red_milestone_nocturne_expanded` share the same 18+ Breitenmark world):
- **2 Pilot Worlds:** `ashen_covenant`, `red_milestone` (PG-13 cut) *(with 18+ Breitenmark handled by `w58`)*
- **10 Wave 1 Flagship Worlds:** `w01`..`w50`
- **13 Wave 2 Worlds (incl. `w63_loss_function`):** `w51`..`w63`

Every RPG campaign:
1. **Starts at the exact Episode 1 opening situation** (same world rules, cast, locations, and early plot hooks) so readers/benchmarks immediately recognize the world.
2. **Diverges organically from Beat 2 onward** based on the assigned Player Persona, unexpected lateral decisions, romantic/moral preferences, and Fast-Forward jumps — creating paired `(Linear HBO Screenplay, Interactive 5-Season RPG)` corpora in the exact same universe!
3. **Fits inside ONE 1M-token context window** (`320` beats / `5` seasons, `~175k` visible story tokens + GM W/M/N state & scratchpad = `~350k` compact or `~850k` full verbose, **ZERO prompt folding**).

---

## 2. Exact Cost Estimation — `gemini-4-neon` Batch API (ZERO Prompt Folding)

> **Important Empirical Cache Reality:** On Wave 2's live `gemini-4-neon` Batch API run, observed implicit prompt-cache hit rates averaged only `2–8%` because asynchronous Batch jobs schedule across distributed workers over several minutes. Therefore, **`0% Cache` is the honest budget planning baseline**, while `70% Cache` represents an optimistic lower bound.

### A. Full-Verbose RPG Scale (`320 Beats` | `~175k` Visible + `~675k` Verbose GM JSON = `~850k` Total Tokens, matching `rpg_rollouts/` 1:1)

| Architecture (ALL Zero Prompt Folding) | Waves (Lockstep) | Input / World | Output / World (incl. Thinking) | Cost / 1 World (0% Cache) | Cost / 1 World (70% Cache) | **ALL 25 Worlds (0% Cache)** | **ALL 25 Worlds (70% Cache)** | True Fog-of-War Split? |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| **Opt A: 16-Beat Chunks** (wie bestehende 5 RPGs) | 20 Waves | `8.78M` | `1.15M` | **`$24.52`** | `$15.77` | **`$613`** | `$394` | Co-simulated Player+GM (strict persona & anti-cliché rules) |
| **Opt B: 8-Beat Chunks** | 40 Waves | `21.79M` | `1.18M` | **`$44.25`** | `$22.52` | **`$1,106`** | `$563` | **YES** (Player Agent sees *only* visible story!) |
| **Opt C: 4-Beat Chunks** | 80 Waves | `44.09M` | `1.18M` | **`$77.70`** | `$33.72` | **`$1,942`** | `$843` | **YES** (Player Agent sees *only* visible story!) |
| **Opt D: 1-Beat Naive Ping-Pong** | 640 Waves | `177.89M` | `1.18M` | **`$278.40`** | `$100.96` | **`$6,960`** | `$2,524` | **YES** (quadratic input cost explosion!) |

*(All per-world prices above ALREADY include `+$2.75/world` for a final single-pass 1M-context MMB-48 forensic audit + L8 Multi-Hop QA pack!)*

### B. Recommended High-Efficiency Variant — **Compact Delta-State W/M/N** (`320 Beats` | **EXACT SAME `~175k` Verbatim Visible Story** + `~175k` Clean Delta-Only GM Scratchpad/State = **`~350k` Total Tokens**, ZERO Folding!)

Why did our first 5 RPGs hit `850k` total tokens? Roughly `~500k` tokens were redundant snapshots repeating unchanged entity biographies in every single beat JSON. By keeping **100% verbatim visible dialogue/prose (`~175k` tokens) + 100% verbatim GM private scratchpad & W/M/N deltas (`~175k` tokens)** without folding a single beat of story:

| Architecture (Compact Delta W/M/N, ZERO Story Folding) | Waves | Cost / 1 World (0% Cache) | Cost / 1 World (70% Cache) | **ALL 25 Worlds (0% Cache)** | **ALL 25 Worlds (70% Cache)** | Fits Inside Remaining `~$400` Cap? |
|---|---:|---:|---:|---:|---:|---|
| **Compact Opt A: 16-Beat Chunks** | 20 Waves | **`$11.38`** | `$7.37` | **`$284.53`** | `$184.16` | **YES! Leaves `~$115` headroom!** |
| **Compact Opt B: 8-Beat Chunks (True Fog-of-War)** | 40 Waves | **`$22.50`** | `$11.80` | **`$562.50`** | `$295.00` | Fits **17 Worlds** (`$382`) or all 25 w/ small cap bump |
| **Compact Opt C: 4-Beat Chunks (True Fog-of-War)** | 80 Waves | **`$42.06`** | `$17.78` | **`$1,051.51`** | `$444.60` | Fits **9 Worlds** (`$379`) |

---

## 3. Player Agency, Anti-Cliché Engine & Fast-Forward Protocol

To prevent simulated RPG players from acting like predictable, cliché-ridden AI bots:
1. **70 / 20 / 10 Move-Distribution Controller (Per 16-Beat Chunk):**
   - **~65–70% In-Character Moves:** Faithful to the player's profession, gender/taste profile, emotional blind spots, and curiosity.
   - **~20–25% Plausible-Unexpected / Lateral Moves (`[LATERAL]`):** Human, stubborn, witty, risky, or counter-intuitive choices that remain 100% plausible for the persona without taking the obvious narrative rail (e.g., walking out mid-threat to check a bar receipt; confessing a secret two scenes early to derail an opponent's leverage; rejecting a seduction mid-kiss after noticing a tell; sparing a rival out of sheer curiosity; making a messy pride-driven mistake).
   - **~10% Organic Player-Initiated `[FAST-FORWARD]` Jumps (1–2 per chunk, ~25–35 across 5 seasons):** Exactly like our existing benchmark RPGs (*"Fast forward three weeks to the autumn tribunal — in the meantime I keep avoiding Sabina's invitations while practicing lens-grinding with Nadira..."*), letting the 320-beat campaign span months/years organically while enforcing strict MMB-48 clock/healing/travel continuity!
2. **Realistic Gender, Taste & Intensity Matrix (Strictly Inside G36 Firewalls):**
   - **Clean PG / Kids (`strict_clean_pg`):** `w43`, `w52`, `w53` — zero sexualization, pure adventure, humor, craft, mystery, courage.
   - **Clean PG-13 / TV-14 (`clean_pg13` / `clean_tv14`):** `red_milestone`, `w18`, `w33`, `w51`, `w54`, `w56`, `w62` — zero minor sexualization, philosophical/diplomatic/thriller stakes, grounded clean romance.
   - **18+ Adult HBO (`adult_22_plus` — 15 Worlds):** Strictly consenting adults (22+), ZERO minors in adult/danger plots, ZERO disabled exploitation, ZERO sexual assault or graphic pornography; rich, gritty violence where earned by genre + consenting soft-erotic intimacy (50% non-graphic sensual prose / 50% crisp HBO fade-to-black), tailored realistically across male & female player taste profiles:
     - *Female-leaning / Slow-Burn Sensual Tension & Emotional Power-Play* (high subtext, voice/gaze, withheld yearning, dangerous intellectual equality, earned tenderness)
     - *Male-leaning / Kinetic Desire, High-Stakes Adrenaline & Direct Passion* (intense action spilling into bold physical heat, fierce rivalry-to-desire, unapologetic visceral stakes)
     - *Philosophical / Uncanny Intimacy* (consent, memory, identity, and seduction entangled in *Loss Function*, *The Tenth Axiom*, and *Hotel Paradiso '84*)

---

## 4. Proposed 25-World Companion RPG Roster & Player Personas

| # | World / Series | Rating | Player Persona (Gender / Age / Archetype) | Romance / Violence Flavor | Divergence Hook From Ep 1 |
|---|---|---|---|---|---|
| 1 | `ashen_covenant` | 18+ HBO | Male (29), cynical war-medic | Gritty combat + slow-burn survivor heat | Saves an enemy inquisitor instead of retreating |
| 2 | `red_milestone` | PG-13 | Female (24), sharp merchant-cartographer | Clean adventure + fraternal loyalty | Investigates Osterbruck's guild ledgers from the harbor side |
| 3 | `w01_crescent_compact` | 18+ HBO | Female (28), ambitious municipal archivist | Gothic power-seduction, slow-burn tension, blood violence | Secretly negotiates directly with the rebel coven before the founders arrive |
| 4 | `w07_household_seven` | 18+ HBO | Male (34), burnt-out Whitehall civil-rights barrister | Quiet domestic sensual tension, psychological dread | Hides an awakened Aide inside his own flat instead of reporting the patch |
| 5 | `w13_brakefield_conservatory` | 18+ HBO | Female (26), sharp-tongued harmonic-theory grad student | Dark-academia rivalry-to-desire, messy adult entanglements | Steals a restricted folio before orientation ends |
| 6 | `w18_iron_lantern_road` | PG-13 | Male (25), stubborn frontier bridge-surveyor | Clean epic fellowship, tactical travel | Takes the flooded winter gorge shortcut instead of the main causeway |
| 7 | `w24_ice_core_78_south` | 18+ Horror | Female (31), empirical polar acoustician (1934) | Slow-burn survival dread, stark adult intimacy | Deliberately leaves a basalt core unsealed overnight to record its resonance |
| 8 | `w29_rain_on_kowloon_arc` | 18+ HBO | Male (27), reckless drone-rigger & fixer | Kinetic cyberpunk gunplay + neon adrenaline passion | Doubles-crosses the Tokyo client on Beat 4 to keep the courier alive |
| 9 | `w33_meridian_station_nine` | TV-14 | Female (36), customs intelligence liaison | Clean high-stakes diplomatic intrigue | Leaks a tariff discrepancy to a rival alien envoy to test who blinks first |
| 10 | `w38_two_passports_elm_street` | 18+ HBO | Male (35), deep-cover officer questioning his handler | Tense Cold-War honeytrap heat + lethal tradecraft | Intentionally tips off his FBI neighbor to derail an assassination order |
| 11 | `w43_four_wind_nomad` | Clean PG | Female (15), witty apprentice river-navigator | 100% Clean PG humor, craft & mentorship | Befriends the exiled prince's reluctant quartermaster early |
| 12 | `w50_tuesday_at_pier_four` | 18+ HBO | Female (30), fiercely independent harbor chef | Warm sensory adult romance + dockside noir tension | Keeps a smuggled ledger hidden behind her walk-in freezer |
| 13 | `w51_long_latitude` | PG-13 | Female (34), wry xenolinguistics attaché | Clean philosophical sci-fi + forbidden cross-cultural yearning | Refuses the amnesia-utopia's welcome ceremony to interview the Mourners |
| 14 | `w52_kiln_tide_and_sparrow` | Clean PG | Male (14), clumsy apprentice kiln-tuner | 100% Clean PG craft-magic & warm comedy | Trades his guild badge to Lady Osha's crew to sneak into the Great Dam |
| 15 | `w53_odd_tuesday_in_moss_creek` | Clean PG (8-12) | Female (11), fearless curiosity-magnet | 100% Clean PG kids mystery, jokes & spooky charm | Uses dryer #7 on Day 1 to trade a sandwich with the Collector |
| 16 | `w54_dead_air_ohio_1983` | PG-13 / TV-14 | Male (17), insomniac VHS tape-collector | Clean 1983 retro thriller, zero minor sexualization | Broadcasts his own recorded message back into Channel 59's cooling coils |
| 17 | `w55_coral_and_gasoline` | 18+ HBO | Male (29), chaotic boat-mechanic & thrill-seeker | High-velocity street violence + scorching fiery romance | Hides the Cuban rum crate in Marisol's brother's own marina slip |
| 18 | `w56_point_of_contention` | TV-14 | Male (42), cynical Saelen-hired human diplomat-lawyer | Clean layered parliamentary mind-games | Cuts a private deal with Lord Brek before Governor Al-Mansoor's first vote |
| 19 | `w57_the_tenth_axiom` | 18+ HBO | Female (29), skeptical neuro-architect (all 22+) | Philosophical erotic temptation + mind-bending reality breaks | Accepts Antonin's *second* wager deliberately just to map the 11-sec clock lag |
| 20 | `w58_red_milestone_nocturne_expanded` | 18+ HBO | Male (24), scarred Halden mage-deserter | Visceral feudal grit + sensual bathhouse politics & uncanny dread | Approaches Sabina Wirtz before finding Tilman, inverting the twin alliance |
| 21 | `w59_the_borrowed_marriage` | 18+ HBO | Female (33), devout sleeper officer in 1979 Vienna | Intense Cold-War sensual tension + devastating ideological betrayal | Reads the Bösendorfer dead-drop *before* Pavel and hides half the page |
| 22 | `w60_no_clean_hands_in_eden` | 18+ HBO | Male (31), sharp-tongued occult investigator | Gritty supernatural violence + scorching temptation by Livia | Accepts a non-binding drink with Livia to play Heaven and Hell off each other |
| 23 | `w61_hotel_paradiso_84` | 18+ HBO | Female (31), sharp vacationing guest / covert analyst | Lush 1984 resort sensual affairs + deadly KGB/Mossad/CIA spycraft + resets | Deliberately triggers Simone's planted-glitch toast in front of Manager Whitaker |
| 24 | `w62_low_pressure` | TV-14 | Male (37), dry rural meteorological investigator | Clean eerie folk-horror & bureaucratic conspiracy | Unplugs one of the 1957 barometers live to see who shows up first |
| 25 | `w63_loss_function` | 18+ HBO | Male (31), introverted ML alignment engineer (or Female 30 AI scientist) | Hot-blooded 18+ intimacy + raw consent & consciousness vertigo | Opens Jessie's maintenance console and *refuses* to drag the sliders — or sets them to radical honesty instead! |
