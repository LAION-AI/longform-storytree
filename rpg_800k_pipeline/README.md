# StoryTree 4-Tier 800k-Token Long-Form RPG Pipeline

Hierarchical 4-tier architecture for generating **~800,000-token pure Fountain screenplay RPG rollouts AFTER stripping all GM reasoning, latent NPC mind-states, and simulation tokens** (`6 Seasons x 10 Sessions x 5 Beats = 300 Interactive Beats` per game; `~515k-540k` stripped visible words / `~815k-855k` est. Gemini tokens).

## Core Separation Invariant (Reasoning + Simulation vs. Pure Screenplay)
Every beat in `beats.jsonl` records:
1. `player_input`: Authentic first-person player turn.
2. `raw_thinking`: Private GM causal/physics/consequence simulation (**STRIPPED** from screenplay).
3. `npc_mind_states`: Compressed latent NPC beliefs, false beliefs, hidden intentions, trust/suspicion vectors (**STRIPPED** from screenplay and merged into `tier1_world_simulation_ledger.json`).
4. `simulation_delta`: Structured world/clock/custody state deltas (**STRIPPED** from screenplay).
5. `clean_script`: Pure Fountain screenplay response (`~1,700-1,800` words/beat, `0` reasoning/simulation tokens, `0` promptonyms, `0` private-thought leaks, `0.0/10k` clichés, pure ASCII).

Running `strip_reasoning_and_simulation(beat)` or `export_clean_screenplay(rpg_id)` deterministically removes all reasoning and simulation tokens, guaranteeing that both `FULL_CLEAN_SCREENPLAY.fountain` and `benchmarks/<rpg_id>/clean_gold/clean_gold_story.txt` contain **pure screenplay text (`>800k` Gemini tokens)** ready for long-context evaluation (Track-A `96` QA + Track-B `3x48 = 144` MMB-48 + `20` Negative Controls).

## The 5 Flagship 800k-Token RPG Campaigns (`rpg_rollouts_800k/`)
1. `r6_01_glass_harbor_1979` — *Glass Harbor 1979* (Cold War Spy-Noir Diplomatic RPG, 18+ HBO 22+, 1979–1984)
2. `r6_02_iron_marches_440` — *Chronicle of the Iron Marches* (Low-Fantasy Dynastic War & Border-Keep Intrigue RPG, 18+ HBO 22+, 440–445 IM)
3. `r6_03_orbital_ward_nine` — *Orbital Ward Nine* (Hard Sci-Fi & Synth-Ethics Space-Habitat RPG, Clean TV-14, 2043–2048)
4. `r6_04_clockwork_cove_chronicles` — *The Clockwork Cove Chronicles* (Cozy Supernatural Coastal Mystery & Cipher RPG, Strict Clean PG 8–12, 2025–2027)
5. `r6_05_sky_monastery_accord` — *The Sky-Monastery Accord* (Elemental Martial-Arts & Geopolitical Journey RPG, Clean PG-13, Y112–Y115 SA)
