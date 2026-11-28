"""Build Chunk 6 — Season 1 Finale (Beats 53-64) for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 5 checkpoint (`beat_count == 52` via
`RPGStateEngine.load_checkpoint(OUT_DIR)` -- automatically rebuilding Chunk 5
if needed), validates every new beat (Beats 53-64) with zero errors, zero
warnings, 350-500 visible screenplay words, and >=0.80 dialogue ratio, folds
world/mind/narrative state deterministically, appends a ~130-word Season 1
Finale chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (64 cumulative beats)
  - beats.jsonl (64 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 64 beats, zero em-dashes)
  - benchmark_qa.jsonl (210+ cumulative multi-hop Beat 1->64 causal/trigger/state QA items)
  - chunk_07_handoff.md (Season 2 Launchpad handoff brief with settled Season 1 ledger & 2 live hooks)
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat

OUT_DIR = REPO_ROOT / "rpg_rollouts/04_bramwell_crossing_damon"


def sc(
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    **extra: Any,
) -> str:
    """Format a guaranteed-valid inline state_change JSON object."""
    payload: dict[str, Any] = {
        "layer": layer,
        "entity_type": entity_type,
        "entity_id": entity_id,
        "magnitude": magnitude,
        "changes": changes,
        "cause": cause,
    }
    payload.update(extra)
    return json.dumps({"state_change": payload}, ensure_ascii=False)


def _build_chunk_6_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 53-56 (Midnight Vervain Siege through Friday 10:55 AM Town Hall)."""

    # =========================================================================
    # BEAT 53: Midnight in Crimson Smoke (Friday 12:02 AM)
    # =========================================================================
    move_53 = (
        "As Friday midnight strikes across the burning red-vervain mist, I step clear of Clara "
        "without reaching for a single supernatural shortcut inside Bramwell County limits, "
        "signaling Henrik quietly toward the upwind drainage ditch while keeping Martin Galloway "
        "and Clara behind the limestone gatehouse pillar with Deputy Harlan live on speakerphone. "
        "Telling Galloway evenly to hold his headlights off until I pull Ray Dillard's spotlight "
        "onto the open gravel, I vault the low stone wall into the crimson smoke to break their "
        "flank without killing a single man before eleven o'clock Town Hall."
    )
    beat_53 = {
        "turn_metadata": {
            "beat_id": 53,
            "scene_title": "Midnight in Crimson Smoke",
            "location_id": "loc_halvorsen_manor_front_gate",
            "in_world_timestamp": "2026-11-06T00:02:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 12:02 AM",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from Thursday 2026-11-05T23:55:00Z to Friday 2026-11-06T00:02:00Z (midnight crossed into Friday); continuous at Halvorsen Manor's wrought-iron front gate.",
            "why_cut_here": "Pays off Beat 52's red-vervain flare siege with real physical stakes and irreversible cost: Ray Dillard and Richmond hired guns Caleb Doyle and Toby Renfro spring the gatehouse ambush, Henrik absorbs a brutal silver-vervain buckshot graze shielding Clara and Galloway, and unarmed Galloway steps straight into Dillard's spotlight on open county phone audio.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ray Dillard wants to terrorize or abduct Clara into signing the waiver and force Damian into lethal violence or illegal compulsion; Damian, Henrik, Clara, and Galloway want to shatter the ambush cleanly without breaking Clause Four or catching a murder warrant.",
                    "what_if_they_fail": "Clara gets dragged off the drive or Damian triggers Clause Four forfeiture before Leland Pruitt ever faces cameras at 11:00 AM.",
                    "why_now": "Friday midnight just struck and Dillard's three-man crew is sweeping past the stone pillars under live red-vervain flares.",
                },
                "value_charge_flip": "perimeter_control: braced -> blooded_counterstrike",
                "active_opposition_and_clock": "Fugitive Ray Dillard plus armed Richmond specialists Caleb Doyle and Toby Renfro firing silver-salted red-vervain shot; 10h 58m to Friday 11:00 AM Town Hall; 16h 58m to 5:00 PM $40M bond default.",
                "someone_behaves_badly": "Ray Dillard laughs off Martin Galloway's suspended badge and aims a live vervain scattergun directly at the limestone pillar where unarmed Clara stands, forcing Henrik to eat a scorching silver-vervain blast across his left shoulder.",
            },
            "core_problem": "Damian refuses to use illegal compulsion inside the county seal or slaughter hired thugs in the dark, yet Dillard's men carry silver-salted red-vervain rounds that punish restraint with real blood.",
            "pressure_and_dilemma": "Holding legal discipline saves tomorrow's Town Hall and Sanctuary Charter, yet costs Henrik a searing, scarred shoulder wound while Toby Renfro bolts toward Mill Creek Bridge carrying the encrypted burner phone linking Dillard to Schedule C.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara stands unshielded behind limestone while Galloway's vervain blood and Dillard's aerosolized red-vervain smoke fill the drive; zero compulsion is attempted.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Deputy Harlan listens live on speakerphone from Mill Creek Bridge, logging every gunshot and Dillard's voice in real time while rolling up the ridge.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Even with the 15-minute lethal self-defense exception available, Damian chooses pure tactical restraint and zero compulsion.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn sits sidelined at home off-screen after Mayor Odom threw him off her porch.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four probation holds intact through the ambush because zero compulsion is exercised inside Bramwell County.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara holds Evelyn's brass portrait tin inside her coat while keeping the gate intact as lawful sanctuary custodian.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "active_latent",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "Leland Pruitt sleeps at the Bramwell Inn unaware his $1.4M Schedule C extraction crew is blowing their cover in crimson smoke.",
                },
            ],
            "who_knows_what": {
                "npc_ray_dillard": {
                    "knows": [
                        "Martin Galloway lost his Richmond badge at 11:10 PM and stands unarmed beside the limestone gatehouse",
                        "His silver-vervain scattergun just clipped Henrik Halvorsen's left shoulder cleanly",
                    ],
                    "falsely_believes": [
                        "Deputy Harlan is tied up in town and nobody can connect his cash payout back to Catherine Caldwell once Toby Renfro clears Mill Creek Bridge"
                    ],
                    "hides": [
                        "Sudden panic hearing Harlan's cruiser siren echo off Mill Creek Road far sooner than Caldwell promised"
                    ],
                    "must_not_know": [
                        "Clara already has Deputy Harlan live on open county speakerphone recording his voice"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "He intercepted Dillard's silver-salted red-vervain shot meant for Clara's pillar and took deep burning shot across his left shoulder",
                        "Toby Renfro just broke east down the timber cut clutching a blinking satellite burner phone",
                    ],
                    "falsely_believes": [
                        "He can shrug off the red-vervain burn long enough to chase Renfro himself"
                    ],
                    "hides": [
                        "Blistering pain proving this November red-vervain resin burns twice as hot as wild mountain leaf"
                    ],
                    "must_not_know": [
                        "The resin is an engineered frost-hardy cultivar grown along the James River"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Ray Dillard just fired an unlawful vervain weapon on private property in front of a sworn state witness and an active open county radio channel",
                        "Toby Renfro bolted east carrying the encrypted phone tied to Schedule C",
                    ],
                    "falsely_believes": [
                        "Dillard will surrender once the SUV high beams blind him"
                    ],
                    "hides": [
                        "Grim amazement seeing Henrik take silver shot to protect Clara rather than tear Dillard's throat out"
                    ],
                    "must_not_know": [
                        "Damian planted trg_pruitt_escrow_candor_rider on Pruitt earlier tonight"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Henrik just bled silver-vervain shot shielding her at the stone pillar",
                        "Deputy Harlan recorded every gunshot on Channel One and is two minutes from Mill Creek Bridge",
                    ],
                    "falsely_believes": [
                        "Dillard's crew is out of tricks once they retreat toward the creek"
                    ],
                    "hides": [
                        "Fierce steadiness pressing her wool scarf over Henrik's burning shoulder while tracking Renfro's flashlight toward the bridge"
                    ],
                    "must_not_know": [
                        "Dillard carries a forged private-security waiver on Arthur Penn's old council letterhead to try bluffing Harlan at the bridge"
                    ],
                },
            },
            "cause_and_effect": "Beat 52 (Three red-vervain flares lit the ridge as Galloway stood unarmed inside the gate) -> Because Damian flanks through the smoke without lethal force or compulsion while Dillard fires silver-salted vervain shot at Clara's pillar -> Henrik absorbs a permanent scarring shoulder wound shielding Clara, Galloway blinds Dillard with high beams on live Channel One audio, and Toby Renfro flees toward Mill Creek Bridge carrying the Schedule C burner phone.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Cower behind the SUV or pull a hidden magic gun.",
                    "original_chosen_reaction": "Flip the SUV's high beams straight into Dillard's optics, step onto open gravel with only his heavy steel flashlight, and announce Dillard's felony courthouse warrant number aloud onto Clara's open phone line.",
                    "new_light_reframe": "Turns lawful witness testimony into an active tactical weapon in the middle of a gothic ambush.",
                    "voice_fingerprint_check": "Dry, clipped Virginia statutory precision under fire.",
                },
                {
                    "character_id": "npc_ray_dillard",
                    "obvious_cliche_reaction": "Monologue Caldwell's entire secret master plan in the middle of a firefight.",
                    "original_chosen_reaction": "Snap two terse tactical orders to Doyle and Renfro, mock Galloway's suspended badge with bitter courthouse grudge, and break east toward the bridge the instant Harlan's siren climbs the ridge.",
                    "new_light_reframe": "Keeps Dillard pragmatic, mean, and genuinely dangerous.",
                    "voice_fingerprint_check": "Rough, clipped Virginia ex-deputy street cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor combat discipline overriding a century of lethal reflexes as acrid red-vervain smoke stings his lungs.",
                    "whole_life_pressure": "Henrik's fresh blood hitting frost-slick gravel and Renfro sprinting east with the single physical link to Caldwell's $1.4M wire.",
                    "sensory_perceptions": {
                        "sight": "Blinding white SUV headlights slicing crimson flare haze, Henrik dropping to one knee clutching a smoking wool sleeve, and Renfro's beam bobbing east through hemlocks.",
                        "hearing": "The sharp crack of a sawed-off scattergun, Doyle's cursing bootsteps, and Deputy Harlan's rising siren along Mill Creek Road.",
                        "touch_and_kinesthetics": "Freezing wet ditch clay under his boots and the bite of aerosolized vervain on his cheeks.",
                        "smell": "Cordite, scorching red-vervain resin, pine sap, and Henrik's hot iron blood.",
                        "taste": "Bitter smoke and cold copper.",
                    },
                    "triggered_memories": [
                        "Taking a lead ball near Mill Creek in 1864 while Henrik dragged him out of the treeline."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-clear tactical command",
                        "hidden_underlying_emotion": "Fierce protective fury seeing Henrik take silver-vervain shot for Clara, held firmly on a lawful leash",
                    },
                    "needs": [
                        "Intercept Toby Renfro and Ray Dillard at Mill Creek Bridge before the Schedule C burner phone hits the river",
                        "Keep zero compulsion inside Bramwell County limits",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant 160-year protective reflex putting his own frame between Clara and a live vervain barrel without hesitation.",
                    "whole_life_pressure": "The silver-salted red-vervain pellets are blistering deeper than ordinary herb, slowing his left arm cold.",
                    "sensory_perceptions": {
                        "sight": "Gray smoke curling off his torn wool shoulder and Clara's calm fingers pressing wool tightly against the burn.",
                        "hearing": "Dillard shouting at Renfro to run the creek cut and Galloway's steady baritone over the headlights.",
                        "touch_and_kinesthetics": "White-hot chemical sting radiating down his collarbone.",
                        "smell": "Charred wool, concentrated red-vervain oil, and wet limestone.",
                        "taste": "Bitter ash.",
                    },
                    "triggered_memories": [
                        "Stepping in front of Evelyn Reid outside the Mill Creek cellar doors in November 1864."
                    ],
                    "emotions": {
                        "surface_emotion": "Grim, clipped composure",
                        "hidden_underlying_emotion": "Sharp alarm at how violently this concentrated red vervain burns, paired with quiet pride that Damian kept his head",
                    },
                    "needs": ["Send Damian after Renfro's burner phone while holding the gate cleanly beside Clara and Galloway"],
                    "intentions": "Wave Clara's worry down cleanly, point Damian toward Renfro's east trail, and stay upright beside Galloway.",
                    "internal_monologue": "Damn, that resin is not wild hill vervain; it burns straight to the bone. Never mind my arm. Renfro has the satellite phone running for Mill Creek Bridge, and Damian is the only one fast enough to catch him before Harlan walks into a trap.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty years of Virginia prosecutorial iron turning anger into spotless courtroom evidence collection.",
                    "whole_life_pressure": "Unarmed without his state firearm, relying purely on high beams, Clara's open county phone, and Harlan's approaching cruiser.",
                    "sensory_perceptions": {
                        "sight": "Ray Dillard squinting behind a tactical shotgun in twin SUV beams while Doyle stumbles backward over a snapped pine limb.",
                        "hearing": "Harlan's voice confirming live dispatch recording from Clara's phone speaker.",
                        "touch_and_kinesthetics": "Cold aluminum flashlight grip steady in his palm.",
                        "smell": "Shotgun powder and bitter crimson flare haze.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": [
                        "Standing down a crooked county supervisor on a wet Shenandoah gravel lot in 2011 with nothing but a tape recorder."
                    ],
                    "emotions": {
                        "surface_emotion": "Bone-dry statutory calm",
                        "hidden_underlying_emotion": "Cold rage seeing paid thugs fire on a residential gate while Richmond sits on its hands",
                    },
                    "needs": ["Keep Dillard pinned on open audio and send Damian cleanly to back up Deputy Harlan at Mill Creek Bridge"],
                    "intentions": "Call out Dillard's felony warrant in the headlights, verify Henrik can breathe, and direct Damian to cut off Renfro's burner phone lawfully.",
                    "internal_monologue": "Look at Henrik Halvorsen bleeding silver smoke because he stepped in front of Clara Reid instead of snapping Dillard's neck. Every syllable Dillard just barked is on Channel One. Catch that runner's phone, Halvorsen, and Caldwell's Richmond armor is finished.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total unshielded lucidity channeling adrenaline straight into triage and evidence preservation.",
                    "whole_life_pressure": "Henrik's shoulder is smoking through dark wool and Deputy Harlan is alone at the bridge two hundred yards down the hill.",
                    "sensory_perceptions": {
                        "sight": "Red vervain blistering Henrik's torn sleeve and Toby Renfro's green phone screen bobbing east through dark pines.",
                        "hearing": "Deputy Harlan calling road markers over her speakerphone and the crunch of gravel as Dillard backs toward the creek.",
                        "touch_and_kinesthetics": "Warm blood soaking into her folded cashmere scarf under both palms.",
                        "smell": "Sharp metallic smoke and wet red clay.",
                        "taste": "Clean winter mist.",
                    },
                    "triggered_memories": [
                        "Helping her aunt dress a barn-wire gash in tenth grade without letting her hands shake."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, fearless focus",
                        "hidden_underlying_emotion": "Fierce gratitude toward Henrik colliding with sharp urgency for Damian to stop Renfro without crossing Clause Four",
                    },
                    "needs": ["Keep pressure on Henrik's shoulder, keep Harlan live on audio, and see Damian capture Renfro's phone cleanly"],
                    "intentions": "Confirm Harlan's bridge position aloud and tell Damian plainly to take the east ridge cleanly without a single mind trick.",
                    "internal_monologue": "Henrik took that blast for me and Damian did not break a single clause. Harlan is blocking the bridge right now. Go get that phone before it hits the creek, Damian, and come back clean.",
                },
                {
                    "character_id": "npc_ray_dillard",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered fugitive recklessness colliding with sudden fear of state felony prison.",
                    "whole_life_pressure": "Caldwell's wire only clears the second half if Clara signs or runs before dawn; sirens mean the whole contract just blew up.",
                    "sensory_perceptions": {
                        "sight": "White SUV headlights searing his retinas and a dark figure vaulting the stone wall toward Doyle's flank.",
                        "hearing": "County sirens echoing off Mill Creek Bridge and Galloway citing his courthouse warrant aloud.",
                        "touch_and_kinesthetics": "Hot shotgun barrel kicking against his gloved palm.",
                        "smell": "Burnt vervain resin and wet cedar.",
                        "taste": "Bitter panic.",
                    },
                    "triggered_memories": [
                        "Slamming out the courthouse fire exit Tuesday morning knowing Deputy Harlan had his face on radio."
                    ],
                    "emotions": {
                        "surface_emotion": "Snarling street defiance",
                        "hidden_underlying_emotion": "Cold scramble to get past the bridge before county cruisers box the ridge road",
                    },
                    "needs": ["Cover Toby Renfro's escape with the burner phone and bluff or push past Harlan's lone cruiser at Mill Creek Bridge"],
                    "intentions": "Snap a retreat order to Doyle and Renfro and bolt east through the hemlocks toward the bridge road.",
                    "internal_monologue": "Suspended badge my foot, that is a live county cruiser rolling up Mill Creek. Doyle, get off the dirt. If Renfro dumps that burner in the creek and I flash Penn's timber memo at the deputy, we still make Route 29.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR FRONT GATE - CONTINUOUS\n\n"
                "BOOM! Silver-salted red-vervain shot tears crimson mist beside the limestone pillar. HENRIK lunges across CLARA's shoulder, absorbing the blistering spray across his left wool sleeve as white SUV high beams snap on, blinding RAY DILLARD and CALEB DOYLE on the gravel. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_henrik",
                    75,
                    {
                        "location": "halvorsen_manor_front_gate",
                        "medical_injury": "silver_vervain_shoulder_graze",
                        "emotional": "grim_reluctant_guard -> blooded_steadfast_resolve",
                    },
                    "Henrik intercepts Ray Dillard's silver-salted red-vervain shotgun blast shielding Clara and Galloway, taking a searing shoulder wound",
                )
                + "\n\n"
                "RAY DILLARD\n"
                "Should have stayed in Richmond, Galloway! Your desk badge is dead until Saturday, and two thousand voters do not care what burns behind an iron gate at midnight! Doyle, pin the porch! Renfro, take the burner straight down Mill Creek Cut before the bridge closes! "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_ray_dillard",
                    50,
                    {
                        "location": "halvorsen_manor_front_gate",
                        "role": "armed_extraction_fugitive",
                        "emotional": "cornered_mercenary_aggression",
                    },
                    "Ray Dillard exposes his armed ambush on live speakerphone audio and orders Toby Renfro to flee east with the Schedule C burner phone",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY steps calmly into open headlight glare holding only his heavy steel flashlight, lifting Clara's speakerphone high.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Ray Dillard, Virginia felony warrant forty-nine-B for aggravated courthouse escape and armed trespass. You just fired a restricted weapon on private land in front of a sworn state witness while County Channel One recorded every syllable. Drop the shotgun, or spend twenty years in Red Onion Prison.\n\n"
                "DEPUTY HARLAN (V.O.)\n"
                "(crisp over Clara's speakerphone as a siren climbs the valley)\n"
                "Copy every word, Investigator! Channel One logged three shots at twelve-zero-two AM. I am blocking Old Mill Creek Bridge right now with State Police rolling off Route Twenty-Nine!\n\n"
                "Dillard curses, yanks a bruised Doyle upright as Damian vaults the low stone wall to cut off their left flank, and bolts east through dark hemlocks behind TOBY RENFRO's bobbing flashlight.\n\n"
                "CLARA\n"
                "(pressing her wool scarf hard against Henrik's smoking shoulder)\n"
                "Hold still, Henrik, it is still blistering through the wool! Damian, Renfro just took the east creek trail clutching that green satellite phone! If he drops it into Mill Creek, Catherine Caldwell walks clean out of Town Hall at eleven!\n\n"
                "HENRIK\n"
                "(grimacing once, steady as iron)\n"
                "I can hold the pillar, Damian. That resin burns twice as hot as hill vervain, yet it missed the chest. Go! Cut Renfro off before he reaches Harlan's headlights at the bridge, and keep your eyes clean inside the county seal!\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "No corpses, Mr. Halvorsen, and zero mind tricks! Hand Deputy Harlan that burner phone intact and three live defendants, and Catherine Caldwell's forty-million-dollar hammer shatters before breakfast!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Henrik took a searing silver-vervain shoulder blast shielding Clara, Galloway pinned Dillard's voice onto open County Channel One, and Dillard, Doyle, and Toby Renfro just bolted east through the dark hemlocks toward Deputy Harlan's lone cruiser at Old Mill Creek Bridge carrying the Schedule C burner phone.",
            "prompt": "Racing through the freezing creek timber to Old Mill Creek Bridge twelve minutes later at 12:14 AM without killing a soul or breaking Clause Four inside Bramwell County limits, how do you stop Toby Renfro from dumping the burner phone and back up Deputy Harlan as Dillard tries to bluff the bridge?",
        },
    }

    # =========================================================================
    # BEAT 54: Channel One at the Timber Line (Friday 12:14 AM)
    # =========================================================================
    move_54 = (
        "Twelve minutes later at twelve-fourteen Friday morning down at Old Mill Creek Bridge, "
        "I tear through the frosty willow bank on pure immortal speed without touching a single "
        "mind inside Bramwell County limits, snatching Toby Renfro's satellite burner phone clean "
        "out of his fingers an inch above the black creek rail and snapping his vervain launcher "
        "across my knee so he drops bruised and alive into Deputy Harlan's cruiser headlights. "
        "Tossing the unlocked burner phone straight into Martin Galloway's gloved hand as his SUV "
        "skids up behind the bridge rail, I step back beside Clara with both empty hands visible "
        "while Ray Dillard waves a forged private-security waiver in Deputy Harlan's face."
    )
    beat_54 = {
        "turn_metadata": {
            "beat_id": 54,
            "scene_title": "Channel One at the Timber Line",
            "location_id": "loc_old_mill_creek_bridge",
            "in_world_timestamp": "2026-11-06T00:14:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 12:14 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from 2026-11-06T00:02:00Z to 2026-11-06T00:14:00Z (Friday after midnight); relocates cleanly down Mill Creek Cut to Old Mill Creek Bridge.",
            "why_cut_here": "Pays off Deputy Cole Harlan's trg_deputy_vervain_blindspot one last glorious time as Dillard tries to flash a forged Council private-security memo at the bridge; captures the Schedule C burner phone cleanly without a single compulsion or fatality; and locks Dillard, Doyle, and Renfro in steel cuffs as State Police sirens converge.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ray Dillard wants Deputy Harlan to honor a forged Piedmont Heritage timberland security memo so he can slip past the bridge; Damian, Galloway, and Harlan want all three gunmen cuffed alive with the Schedule C burner phone intact on open dispatch.",
                    "what_if_they_fail": "If Dillard escapes or the burner phone hits the water, Caldwell walks into 11:00 AM Town Hall insisting the ambush was a fabricated Halvorsen stunt.",
                    "why_now": "12:14 AM on the stone bridge; State Police cruisers are ninety seconds out off Route 29.",
                },
                "value_charge_flip": "midnight_siege: lethal_ambush -> three_cuffed_and_burner_captured",
                "active_opposition_and_clock": "Ray Dillard waving a forged private-security override memo; 10h 46m to Friday 11:00 AM Town Hall; Henrik still bleeding back inside Galloway's SUV waiting for silver-vervain extraction.",
                "someone_behaves_badly": "Cuffed on the bridge rail beside Renfro, Ray Dillard spits blood onto the gravel and sneers at Galloway that Piedmont Heritage's lawyers hid Caldwell's name behind two Cayman nominee layers, daring them to prove who actually wired the $1.4M before five o'clock.",
            },
            "core_problem": "Capturing Dillard's crew and burner phone breaks the midnight siege cleanly, yet the Cayman wire logs show nominee LLC routing rather than Catherine Caldwell's personal signature.",
            "pressure_and_dilemma": "Even with three hired hunters in cuffs and zero Clause Four violations, breaking Caldwell's $40M default stranglehold at 11:00 AM STILL depends on Leland Pruitt cracking live on camera AND on keeping Henrik's seared shoulder stable through the night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Zero compulsion is attempted on the bridge; Clara watches unshielded beside Galloway's SUV while Harlan makes three clean lawful arrests.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "firing",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "FINAL GLORIOUS FIRING: When Dillard waves a forged off-book Council security memo and concealed vervain weapons, Harlan's public-dispatch conscience fires in perfect harmony with his genuine Virginia police pride, logging every serial number, Dillard's forged memo, and the $1.4M burner transfer ID onto Channel One.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian honors zero compulsion and zero unnecessary bloodshed right in front of Clara and Galloway.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Dillard's forged memo carries Penn's old council letterhead, adding criminal forgery exposure to Penn's imminent indictment.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four probation stays completely spotless through the midnight arrest.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara's lawful stewardship holds unshaken as State Police pull onto the bridge.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "active_latent",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "Dillard's parting taunt confirms Cayman nominee shielding on the burner wire, raising the stakes on Pruitt's 11:00 AM Town Hall disclosure.",
                },
            ],
            "who_knows_what": {
                "npc_deputy_harlan": {
                    "knows": [
                        "Ray Dillard, Caleb Doyle, and Toby Renfro are all in steel handcuffs alive on open County Channel One",
                        "Dillard tried to wave an unsigned Piedmont Heritage timberland security memo while carrying unregistered vervain launchers",
                    ],
                    "falsely_believes": [
                        "His urge to broadcast every serial number and wire tag on open dispatch is strictly textbook Virginia police academy training"
                    ],
                    "hides": [
                        "Deep pride seeing Virginia State Police back up his lone county cruiser cleanly on the bridge"
                    ],
                    "must_not_know": [
                        "Damian planted trg_deputy_vervain_blindspot on him back on Gala night (Beat 10)"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Toby Renfro's unlocked satellite burner shows a $1.4M Cayman wire dated 9:00 PM Wednesday matching Schedule C's exact figure",
                        "The sender routing stops at two Cayman nominee holding shells, leaving Catherine Caldwell's personal signature one step short of an arrest warrant unless Leland Pruitt names the beneficial owner publicly",
                    ],
                    "falsely_believes": [
                        "Leland Pruitt may still fold voluntarily under federal wire pressure at 11:00 AM without supernatural help"
                    ],
                    "hides": [
                        "Cold admiration watching Damian disarm three armed hunters without breaking a single bone or law"
                    ],
                    "must_not_know": [
                        "Damian already seated trg_pruitt_escrow_candor_rider on Pruitt east of the county line"
                    ],
                },
                "npc_ray_dillard": {
                    "knows": [
                        "He is headed straight to state custody with zero escape left",
                        "The burner wire stops at two Cayman shell codes that will not give Galloway Caldwell's name before Friday at five",
                    ],
                    "falsely_believes": [
                        "Catherine Caldwell will still crush Bramwell Crossing's water bonds at 11:00 AM and buy him a clean bail appeal"
                    ],
                    "hides": [
                        "Bitter shock at how fast Damian crossed the creek bank and snapped a steel launcher cleanly"
                    ],
                    "must_not_know": [
                        "Leland Pruitt is primed to read Caldwell's exact beneficial ownership aloud on regional television at 11:00 AM"
                    ],
                },
            },
            "cause_and_effect": "Beat 53 (Henrik took silver-vervain shot as Renfro fled toward Mill Creek Bridge with the burner phone) -> Because Damian intercepts Renfro on pure speed without compulsion while Harlan's public-dispatch protocol fires on Dillard's forged security memo -> All three hired hunters enter State Police custody alive with the $1.4M burner phone logged on Channel One, yet Cayman nominee layers mean Friday 11:00 AM Town Hall still decides everything.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Shout heroically at Dillard or hesitate over a Richmond letterhead.",
                    "original_chosen_reaction": "Key his shoulder mic with crisp rural Virginia calm, read the forged memo's blank signature block and every defaced launcher serial number straight onto Channel One, and snap steel cuffs onto Dillard without raising his voice an octave.",
                    "new_light_reframe": "Shows Harlan ready to become Bramwell County's true lawful Sheriff.",
                    "voice_fingerprint_check": "Steady, unhurried Virginia county deputy dispatch discipline.",
                },
                {
                    "character_id": "npc_ray_dillard",
                    "obvious_cliche_reaction": "Confess Caldwell's name immediately the second handcuffs click.",
                    "original_chosen_reaction": "Keep his mouth shut about Caldwell's name, mock Galloway's Cayman shell wall, and remind them coldly that forty million still falls on Bramwell's waterworks at five.",
                    "new_light_reframe": "Preserves real Act II Town Hall tension rather than handing an easy midnight confession.",
                    "voice_fingerprint_check": "Bitter, cynical hired-gun realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, unfamiliar steadiness realizing that winning cleanly without breaking a neck or bending a mind felt sharper than any century-old trick.",
                    "whole_life_pressure": "Henrik sits inside Galloway's idling SUV with burning silver-vervain pellets still lodged in his shoulder.",
                    "sensory_perceptions": {
                        "sight": "Red-and-blue State Police strobe lights flashing across wet bridge limestone, Dillard cuffed over Harlan's hood, and Galloway photographing the glowing burner phone screen.",
                        "hearing": "The crisp metallic click of three pairs of handcuffs and Harlan's calm Channel One transmission.",
                        "touch_and_kinesthetics": "Cold river mist on his knuckles and the sharp tang of crushed launcher resin on his palm.",
                        "smell": "Diesel cruiser exhaust, freezing creek water, and pungent red vervain.",
                        "taste": "Clean winter rain.",
                    },
                    "triggered_memories": [
                        "Watching Harlan log Martha's unlawful arrest warrant on this exact stone bridge four nights ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled poise",
                        "hidden_underlying_emotion": "Urgent focus on getting Henrik back to the kitchen table to dig that silver out before it scars deeper",
                    },
                    "needs": [
                        "Confirm Galloway has the burner wire evidence locked down and drive Henrik and Clara back to Halvorsen Manor immediately"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot firing seamlessly alongside his own authentic twenty-eight-year-old pride in clean county law enforcement.",
                    "whole_life_pressure": "Two State Police troopers are stepping out behind him; his arrest log has to be courtroom-bulletproof.",
                    "sensory_perceptions": {
                        "sight": "Three kneeling gunmen illuminated in crisp cruiser beams and a snapped vervain launcher resting beside Toby Renfro's boots.",
                        "hearing": "Channel One dispatch acknowledging his custody numbers cleanly.",
                        "touch_and_kinesthetics": "Cold steel handcuffs clicking snug and his shoulder mic warm beneath his thumb.",
                        "smell": "Burnt flare residue and wet creek moss.",
                        "taste": "Stale thermos coffee.",
                    },
                    "triggered_memories": [
                        "Graduating from the Virginia regional police academy with his grandfather pinning on his brass bar."
                    ],
                    "emotions": {
                        "surface_emotion": "Unflappable county authority",
                        "hidden_underlying_emotion": "Quiet relief that nobody died on his bridge tonight",
                    },
                    "needs": ["Log every weapon serial and the forged timber memo on open Channel One and hand Dillard over to State Police cleanly"],
                    "intentions": "Cuff Dillard, log the forged security memo and burner evidence onto Channel One, and send Galloway and the Halvorsens back to tend Henrik's shoulder.",
                    "internal_monologue": "Forged Council letterhead, defaced flare launchers, and a courthouse fugitive caught red-handed on my bridge. Every serial number goes straight onto Channel One so Richmond cannot bury a single line before eleven AM.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Forensic precision instantly spotting the Cayman nominee wall on Renfro's burner screen.",
                    "whole_life_pressure": "Ten hours and forty-six minutes until Town Hall, and his badge is still suspended until Saturday.",
                    "sensory_perceptions": {
                        "sight": "Green satellite wire confirmation reading '1,400,000 USD - CAYMAN TRUST 884-B - CLEARED 21:04 WED' under his flashlight.",
                        "hearing": "Dillard's harsh laugh from Harlan's cruiser hood and Clara calling quietly from the SUV passenger door.",
                        "touch_and_kinesthetics": "Cold plastic evidence sleeve sealing over the warm burner phone.",
                        "smell": "Wet gravel and cruiser exhaust.",
                        "taste": "Bitter midnight fatigue.",
                    },
                    "triggered_memories": [
                        "Watching an offshore nominee trust stall a Richmond fraud indictment for fourteen months in 2019."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp prosecutorial sobriety",
                        "hidden_underlying_emotion": "Grim certainty that tomorrow at eleven AM rests entirely on cracking Leland Pruitt's Schedule C live",
                    },
                    "needs": ["Bag the burner phone cleanly, get Henrik's shoulder treated, and prepare for Friday 11:00 AM Town Hall"],
                    "intentions": "Confirm the $1.4M wire match aloud, warn Damian and Clara about the Cayman nominee firewall, and follow them up the manor lane.",
                    "internal_monologue": "One point four million cleared Wednesday night at nine-zero-four, exact to the penny of Clara's Schedule C glimpse. Yet the sender line hides behind Cayman Trust 884-B. Unless Leland Pruitt names Catherine Caldwell live in front of Isabel's cameras at eleven, she walks.",
                },
                {
                    "character_id": "npc_ray_dillard",
                    "entity_type": "human",
                    "unconscious_effects": "Defiant professional pride masking shock at being outrun and caged without a single shot landing at the bridge.",
                    "whole_life_pressure": "Steel cuffs biting cold wrists as two State Police troopers step into view.",
                    "sensory_perceptions": {
                        "sight": "Damian standing calm with empty hands beside the bridge rail and Galloway bagging Renfro's phone.",
                        "hearing": "Harlan reciting his felony arrest rights on open county radio.",
                        "touch_and_kinesthetics": "Cold hood paint against his cheek.",
                        "smell": "Oil, wet iron, and red vervain.",
                        "taste": "Split lip copper.",
                    },
                    "triggered_memories": [
                        "Collecting his first cash envelope behind Richmond's Shockoe Slip dock."
                    ],
                    "emotions": {
                        "surface_emotion": "Sneering defiance",
                        "hidden_underlying_emotion": "Cold calculation betting Caldwell's lawyers can bury the Cayman routing",
                    },
                    "needs": ["Stay silent on Caldwell's name and rattle Galloway before State Police load him in"],
                    "intentions": "Mock the Cayman nominee routing and remind them Friday's $40M default still lands at five.",
                    "internal_monologue": "Go ahead and photograph that screen, Galloway. Two offshore shell numbers and zero Richmond signatures. Keep smiling while Bramwell Crossing's waterworks freeze at five o'clock.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. OLD MILL CREEK BRIDGE - NIGHT\n\n"
                "Red-and-blue State Police strobes wash wet stone. TOBY RENFRO groans beside his snapped vervain launcher as DEPUTY HARLAN clicks steel cuffs onto RAY DILLARD's wrists over the cruiser hood. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_ray_dillard",
                    75,
                    {
                        "location": "state_police_custody_handcuffed",
                        "emotional": "cornered_mercenary_aggression -> defiant_arrest",
                    },
                    "Damian disarms Renfro cleanly without compulsion and Deputy Harlan arrests Ray Dillard, Caleb Doyle, and Toby Renfro on Old Mill Creek Bridge",
                )
                + "\n\n"
                "RAY DILLARD\n"
                "Take those irons off, Harlan! Read that paper in my breast pocket! Private timberland security authorization under Bramwell Founders' Council letterhead, signed for emergency perimeter clearance!\n\n"
                "DEPUTY HARLAN keys his shoulder mic with unhurried precision, holding Dillard's crumpled sheet cleanly into the headlights. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "final_bridge_channel_one_logging",
                    },
                    "trg_deputy_vervain_blindspot fires cleanly alongside Harlan's lawful academy pride as he logs Dillard's forged Council memo and defaced weapon serials onto Channel One",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "Channel One dispatch, log twelve-fourteen AM at Old Mill Creek Bridge. Suspect Ray Dillard, Caleb Doyle, and Toby Renfro in lawful custody alive. Suspect Dillard presented an unsigned Founders' Council private-security timber memo alongside three defaced red-vervain thermal launchers, serial blocks filed clean off. Turning all three over to Virginia State Police right now. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    50,
                    {
                        "location": "old_mill_creek_bridge",
                        "emotional": "grit_fugitive_alert -> steady_commanding_poise",
                    },
                    "Deputy Harlan executes three clean felony arrests on open Channel One backed by arriving Virginia State Police",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY slides Renfro's glowing satellite burner into a clear evidence sleeve beside Clara's open SUV door. "
                + sc(
                    "W",
                    "object",
                    "obj_dillard_burner_phone",
                    75,
                    {
                        "ownership_possession": "npc_investigator_galloway",
                        "spatial_location": "galloway_state_evidence_sleeve",
                        "physical_condition": "unlocked_showing_1_4m_cayman_trust_884b_wire",
                    },
                    "Damian captures Toby Renfro's satellite burner intact and hands it to Galloway showing a $1.4M Cayman Trust 884-B wire",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Confirmed wire receipt, Deputy. One point four million dollars cleared Wednesday night at nine-zero-four from Cayman Trust eight-eight-four-B. Exact match to Miss Reid's Schedule C figure, captured intact with zero unlawful force.\n\n"
                "RAY DILLARD\n"
                "(spitting onto gravel as two State Troopers pull him upright)\n"
                "Cute photo, Galloway. Good luck hanging two offshore Cayman digits around anybody's neck in Richmond before Friday at five. My lawyers do not blink at shell numbers, and neither does forty million in frozen town water bonds. You caught three hired hands on a dark bridge; the signature you actually want is still sleeping clean at the Bramwell Inn.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Funny how nervous you sound for a man whose lawyers never blink, Ray. Two state felony warrants, live Channel One audio of gunfire on residential property, and a forged county letterhead in your breast pocket give federal prosecutors plenty of rope before noon. Enjoy the ride down Route Twenty-Nine.\n\n"
                "DEPUTY HARLAN\n"
                "Save the speech for the magistrate, Ray. Investigator, get Mr. Henrik Halvorsen back up to the house and dig that silver shot out of his shoulder before dawn. I will lock down the bridge evidence tape and meet you both at Town Hall doors before eleven.\n\n"
                "CLARA\n"
                "(leaning softly from the SUV cab, steady and pale-bright)\n"
                "You caught him without touching a single mind, Damian, and nobody died on this bridge. Now drive us home so I can clean Henrik's arm before Isabel brings her notebook through our kitchen door."
            )
        },
        "player_handoff": {
            "active_dilemma": "All three armed hunters are in State Police custody on open Channel One and Galloway bagged the $1.4M Schedule C burner phone intact without a single Clause Four violation, yet Cayman Trust 884-B shields Caldwell's personal name and Henrik's left shoulder is still burning with silver-vervain pellets.",
            "prompt": "Fast-forward fifty-six minutes to 1:10 AM inside Halvorsen Manor's kitchen as Clara extracts silver shot from Henrik's scarred shoulder, Martin Galloway logs the burner wire across the oak table, and a rain-soaked Isabel arrives carrying fresh proof and a blunt warning before Friday's 11:00 AM Town Hall.",
        },
    }

    # =========================================================================
    # BEAT 55: Silver in the Basin (Friday 1:10 AM)
    # =========================================================================
    move_55 = (
        "I fast-forward fifty-six minutes to one-ten Friday morning inside Halvorsen Manor's "
        "warm kitchen, setting a clean enameled basin and boiled linen beside Clara's elbow as "
        "she extracts the last smoking silver-vervain pellets from Henrik's scarred left shoulder "
        "with steady, unhurried fingers. Sliding a fresh stoneware mug of black coffee across the "
        "table to Martin Galloway beside his bagged burner phone as Isabel steps in out of the "
        "cold rain with her wet press notebook, I drop every ounce of old mockery and ask Henrik "
        "quietly whether we finally settled eighteen sixty-four's ledger, before facing Isabel's "
        "sharp gaze straight on ahead of eleven o'clock Town Hall."
    )
    beat_55 = {
        "turn_metadata": {
            "beat_id": 55,
            "scene_title": "Silver in the Basin",
            "location_id": "loc_halvorsen_manor_kitchen",
            "in_world_timestamp": "2026-11-06T01:10:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 1:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "56 minutes",
            "calendar_check": "Advances monotonically +56m from 2026-11-06T00:14:00Z to 2026-11-06T01:10:00Z (Friday early morning, 9h 50m to 11:00 AM Town Hall); relocates to Halvorsen Manor kitchen.",
            "why_cut_here": "Delivers two essential emotional reckonings before Town Hall: (1) Henrik and Damian achieve hard-won fraternal honesty over the lasting silver-vervain scar, and (2) Isabel and Clara refuse to soften the moral boundary around Damian's County-Line compulsion, with Clara explicitly reminding him she carries 'Close the ledger' live into 11:00 AM.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants Henrik's candid fraternal truce and Isabel's clear alliance for 11:00 AM; Isabel wants zero illusions that her broadcast cameras belong to anyone but Bramwell's voters; Clara wants Damian grounded before Leland Pruitt steps up to the mic.",
                    "what_if_they_fail": "If Isabel suspects Damian is staging puppet theater at Town Hall, she will expose him alongside Caldwell; if Clara cannot trust his restraint under broadcast lights, the covenant fractures.",
                    "why_now": "Nine hours and fifty minutes until Town Hall cameras go live and Cayman Trust 884-B still shields Caldwell's name.",
                },
                "value_charge_flip": "fraternal_debt: strained -> honestly_settled_with_live_civic_test",
                "active_opposition_and_clock": "9h 50m to Friday 11:00 AM Town Hall; 15h 50m to Friday 5:00 PM $40M bond default; Caldwell still unindicted behind Cayman Trust 884-B.",
                "someone_behaves_badly": "Isabel refuses the warm kitchen coffee Damian poured, drops her wet press folder straight onto the marble beside Galloway's evidence sleeve, and tells Damian flatly that if Leland Pruitt sounds half as weirdly scripted on her live feed as Arthur Penn sounded at Mayor Odom's table, she will point both cameras straight at Halvorsen Manor next.",
            },
            "core_problem": "Surviving the midnight ambush cleanly earned Henrik's deepest respect, yet Isabel's journalistic sharpness and Clara's unshielded conscience refuse to treat Damian's County-Line compulsion as harmless.",
            "pressure_and_dilemma": "At 11:00 AM, Damian needs Pruitt's Schedule C candor to break Cayman Trust 884-B, yet pushing it one inch past lawful justice risks Isabel's cameras AND Clara invoking 'Close the ledger' live in front of the town.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara works unshielded inches from fresh red-vervain shot in the enamel basin while Galloway drinks black coffee with vervain still in his blood.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen booking Dillard's crew with State Police and securing Town Hall doors for morning.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Clara explicitly re-affirms her live 'Close the ledger' authority ahead of Town Hall, keeping Damian's restraint accountable in daylight.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Isabel cites Penn's bizarre ink meltdown at Mayor Odom's table as exact proof she is watching Damian's hands tomorrow.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Probation remains clean after the midnight arrest; 15h 50m left to 5:00 PM statutory cutoff.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Henrik recalls Evelyn's 312 timber acres quietly, planting the seed for how Bramwell's waterworks debt can actually be answered without Richmond money.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "active_latent",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "Armed for 11:00 AM Town Hall; Isabel's threat and Clara's killswitch surround its exact execution window.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "Three silver-vervain pellets left a deep permanent burn trench across his left deltoid that will scar even immortal skin",
                        "Damian just saved three lives and broke a mercenary siege without touching a single mind or breaking a single neck",
                    ],
                    "falsely_believes": [
                        "Caldwell has no courtroom weapon left once Pruitt names Cayman Trust 884-B at eleven"
                    ],
                    "hides": [
                        "Quiet peace knowing his brother has genuinely outgrown the restless cruelty of 1864"
                    ],
                    "must_not_know": [
                        "Caldwell is already drafting a morning Bar ethics bomb against Clara Reid to open Town Hall"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Two regional Virginia broadcast trucks are confirmed parked outside Bramwell Town Hall at ten-thirty sharp",
                        "Galloway's bagged burner phone proves $1.4M left Cayman Trust 884-B Wednesday night, yet needs Leland Pruitt's Schedule C beneficial-owner sheet to nail Catherine Caldwell",
                    ],
                    "falsely_believes": [
                        "Damian is hoping her cameras will blindly rubber-stamp whatever trick he ran outside the county line"
                    ],
                    "hides": [
                        "Genuine respect for Clara's quiet courage dressing Henrik's wound after staring down shotguns at midnight"
                    ],
                    "must_not_know": [
                        "Exact wording of trg_pruitt_escrow_candor_rider or Clara's 'Close the ledger' killswitch"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Henrik's shoulder will scar permanently from the unusually hot red-vervain shot",
                        "Isabel will not cover for Halvorsen Manor tomorrow, which makes honest stewardship the only road left",
                    ],
                    "falsely_believes": [
                        "She may not have to use 'Close the ledger' if Pruitt simply drops the Cayman names quickly"
                    ],
                    "hides": [
                        "A bold civic idea forming around Evelyn Reid's 312 Mill Creek timber acres to permanently end Richmond's municipal leverage"
                    ],
                    "must_not_know": [
                        "Caldwell plans to hijack Pruitt's live testimony at Town Hall to accuse Damian of Clause Four coercion right in front of Magistrate Fletcher"
                    ],
                },
            },
            "cause_and_effect": "Beat 54 (Three hired hunters cuffed alive on Channel One and $1.4M Cayman burner captured) -> Because Clara cleans the permanent silver-vervain burn from Henrik's shoulder while Galloway confirms the Cayman nominee wall and Isabel sets iron journalistic terms -> Henrik settles 1864's fraternal ledger with Damian, while Clara and Isabel draw the exact moral perimeter heading into Friday 11:00 AM Town Hall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Deliver a tearful speech thanking Damian for saving his soul.",
                    "original_chosen_reaction": "Watch the last blackened pellet drop into the enamel basin with a crisp metallic clink, flex his bandaged shoulder once, and tell Damian dryly that eighteen sixty-four's ledger is even now, and that Evelyn's three hundred and twelve timber acres belong back to the town's waterworks rather than sitting in a dead Halvorsen trust.",
                    "new_light_reframe": "Grounds Henrik's redemption in concrete material restitution rather than sentiment.",
                    "voice_fingerprint_check": "Spare, exact, dry nineteenth-century understatement.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Warmly hug Damian and join Team Halvorsen after seeing Henrik hurt.",
                    "original_chosen_reaction": "Leave Damian's offered coffee untouched, verify Galloway's wire timestamps like a seasoned investigative editor, and warn Damian point-blank that her cameras serve Bramwell Crossing's taxpayers alone.",
                    "new_light_reframe": "Protects Isabel's fierce independence and keeps real dramatic tension alive into Town Hall.",
                    "voice_fingerprint_check": "Brisk newsroom flint, zero sentimentality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, grounded stillness hearing Henrik call 1864 settled without a trace of old martyrdom, tempered sharply by Isabel's unforgiving gaze.",
                    "whole_life_pressure": "Less than ten hours before regional broadcast cameras roll inside Bramwell Town Hall.",
                    "sensory_perceptions": {
                        "sight": "Three blackened silver pellets clinking in pink-tinted water inside the white enamel basin, Henrik's bandaged shoulder, and Isabel's untouched stoneware mug.",
                        "hearing": "Rain ticking steadily on kitchen glass and the dry scratch of Isabel's pen checking wire timestamps.",
                        "touch_and_kinesthetics": "Warm linen towel resting over his knuckles and Clara's calm glance beside him.",
                        "smell": "Antiseptic alcohol, strong black coffee, charred red vervain, and wet wool.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": [
                        "Henrik patching a bruised rib in a damp Virginia barn in 1865 when neither brother spoke a civil word for three months."
                    ],
                    "emotions": {
                        "surface_emotion": "Measured, wry candor",
                        "hidden_underlying_emotion": "Real brotherly peace colliding with sober respect for Isabel's refusal to let him off the hook",
                    },
                    "needs": [
                        "Respect Isabel's editorial line, back Henrik's timber-restitution idea, and walk into 11:00 AM Town Hall ready for Catherine Caldwell's last strike"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet relief shedding 162 years of fraternal suspicion alongside the stinging pain in his scarred shoulder.",
                    "whole_life_pressure": "His left deltoid will stay stiff and scarred for weeks because of the unusually concentrated red-vervain resin.",
                    "sensory_perceptions": {
                        "sight": "Clara knotting clean white gauze neatly over his collarbone and Damian standing steady without a smirk.",
                        "hearing": "The final silver pellet dropping into the enamel bowl.",
                        "touch_and_kinesthetics": "Tight dull ache beneath the fresh bandage.",
                        "smell": "Rubbing alcohol and dark coffee.",
                        "taste": "Metallic fatigue.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid signing away 312 timber acres in November 1864 so two stubborn brothers could keep breathing."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, steady calm",
                        "hidden_underlying_emotion": "Unspoken brotherly gratitude and certainty that giving the 312 acres back to Bramwell Crossing is the right end to 1864",
                    },
                    "needs": ["Acknowledge Damian's restraint aloud and offer the 312 Halvorsen timber acres cleanly for Clara's Town Hall hand"],
                    "intentions": "Tell Damian cleanly that tonight settled their century-old ledger and put the 312 timber acres squarely on the table for Clara.",
                    "internal_monologue": "That shoulder will wear a silver ridge for a long time, and it is worth every inch. He ran down armed vervain hunters without touching a single mind or taking a life. Time we handed Evelyn's three hundred and twelve acres back to the town in daylight.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Iron journalistic autonomy protecting her hard-won credibility after Wednesday's painful courtroom exposure.",
                    "whole_life_pressure": "Two Richmond regional broadcast crews expect her script outline by seven AM.",
                    "sensory_perceptions": {
                        "sight": "Galloway's evidence sleeve holding the $1.4M wire screen and Damian's untouched coffee mug steaming beside her notepad.",
                        "hearing": "Rain drumming hard against the manor sunroom panes.",
                        "touch_and_kinesthetics": "Damp wool coat cuffs chilling her wrists.",
                        "smell": "Wet newsprint, coffee, and sharp antiseptic.",
                        "taste": "Cold night air.",
                    },
                    "triggered_memories": [
                        "Arthur Penn smiling at her from the witness stand Wednesday morning while calling her Damian Halvorsen's mouthpiece."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental edge",
                        "hidden_underlying_emotion": "Fierce determination never to be anybody's chess piece again, paired with genuine loyalty to Clara",
                    },
                    "needs": ["Verify Galloway's Cayman wire timestamps and lay down her absolute editorial line before 11:00 AM"],
                    "intentions": "Confirm two live cameras for 11:00 AM, refuse Damian's hospitality cleanly, and warn him she will film the truth wherever it cuts.",
                    "internal_monologue": "Nice kitchen, brave archivist, and Henrik took real shot tonight. Still does not erase Creek Tavern. Tomorrow at eleven I point two regional lenses straight at Leland Pruitt's ledger, and if Damian Halvorsen gets cute on my broadcast, I bury him right beside Catherine Caldwell.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Cool analytical focus mapping how to bridge Cayman Trust 884-B to Caldwell's desk on live record.",
                    "whole_life_pressure": "His badge stays suspended until 11:10 PM Friday night; until then he is a civilian witness with a state notebook.",
                    "sensory_perceptions": {
                        "sight": "Black coffee swirling in stoneware beside the sealed plastic evidence sleeve.",
                        "hearing": "Isabel's crisp warning and Clara rinsing silver forceps quietly at the sink.",
                        "touch_and_kinesthetics": "Warm ceramic mug thawing stiff fingers.",
                        "smell": "Fresh dark roast and damp wool.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": [
                        "Watching an ironclad Richmond fraud case survive solely because one honest reporter kept her camera rolling."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, watchful composure",
                        "hidden_underlying_emotion": "Quiet realization that this strange household holds more decency than half of Richmond's state board",
                    },
                    "needs": ["Confirm the Cayman gap plainly and get four hours of sleep before Town Hall"],
                    "intentions": "Point out that Cayman Trust 884-B needs Pruitt's Schedule C naming Caldwell live, and note he is sending a sample of Henrik's red-vervain shot to the state forensics lab.",
                    "internal_monologue": "Something about that red-vervain burn on Henrik Halvorsen's arm does not match wild Appalachian stock; I am bagging one pellet for my friend in Richmond forensics once my badge comes back. First, eleven AM Town Hall.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed adult stewardship balancing deep love for Damian with absolute loyalty to Bramwell Crossing.",
                    "whole_life_pressure": "Her town's schoolteachers and waterworks crew wake up in five hours terrified their paychecks freeze at five PM.",
                    "sensory_perceptions": {
                        "sight": "Three blackened pellets resting in the basin and Henrik's quiet nod toward the deed box.",
                        "hearing": "Isabel's brisk voice and the steady drip of rain off copper eaves.",
                        "touch_and_kinesthetics": "Warm water rinsing her fingertips clean at the porcelain sink.",
                        "smell": "Ivory soap, coffee, and red vervain.",
                        "taste": "Clean quiet resolve.",
                    },
                    "triggered_memories": [
                        "Watching Damian flip Leland Pruitt's mind in four seconds flat inside the County-Line Tavern booth."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, grounded warmth",
                        "hidden_underlying_emotion": "Sober certainty that tomorrow's Town Hall will test every word of their Unshielded Threshold Covenant",
                    },
                    "needs": ["Anchor Henrik's timber endowment idea and remind Damian openly that 'Close the ledger' walks into Town Hall beside them"],
                    "intentions": "Thank Henrik warmly, back Isabel's editorial independence, and tell Damian plainly she is bringing 'Close the ledger' live into Town Hall.",
                    "internal_monologue": "Henrik just handed us the real answer to forty million dollars in Richmond debt: Evelyn's three hundred and twelve acres returned to the town's own trust. And if Pruitt crosses from truth into puppetry under Isabel's lights tomorrow, I will close the ledger myself.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR KITCHEN - NIGHT\n\n"
                "Clink. The third blackened silver pellet drops into the white enamel basin. CLARA ties fresh gauze smoothly across HENRIK's scarred left shoulder as ISABEL leaves Damian's offered coffee untouched beside INVESTIGATOR GALLOWAY's sealed evidence sleeve.\n\n"
                "HENRIK\n"
                "(flexing his bandaged shoulder once, dry and quiet)\n"
                "That shoulder is going to wear a silver crease for a long time, Damian, and for once I do not mind the bill. You ran down three armed hunters in red vervain without breaking a neck or touching a single mind inside this county. Eighteen sixty-four's ledger between you and me is closed. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    75,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "emotional": "blooded_steadfast_resolve -> settled_fraternal_peace",
                        "social_relational": "equal_brotherhood_reconciled",
                    },
                    "Henrik formally settles 162 years of fraternal division with Damian over the silver basin after witnessing Damian's bloodless restraint",
                )
                + "\n\n"
                "HENRIK\n"
                "And if Evelyn's third diary page demanded timber restitution, stop treating it like a future promise. Tomorrow morning, Clara, put all three hundred and twelve Halvorsen timber acres straight into Bramwell Crossing's municipal waterworks and school endowment. Let Richmond try foreclosing on a town that owns its own watershed.\n\n"
                "INVESTIGATOR GALLOWAY lifts one blackened pellet from the towel rim with gloved tweezers, dropping it into a small glass vial.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Smart civic move, Henrik. Still, Cayman Trust eight-eight-four-B shields Catherine Caldwell's personal signature behind two offshore nominee layers. Without Leland Pruitt naming the beneficial owner of Schedule C on the public record at eleven, Caldwell walks clean while your timber deed sits in probate for months. Also, I am sending this scorched vervain shot to state forensics once Richmond hands back my badge. Mountain vervain does not burn like that in November frost.\n\n"
                "ISABEL taps her grease pencil cleanly against her dry press notebook, meeting Damian's gaze without blinking. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "location": "halvorsen_manor_kitchen",
                        "emotional": "blistering_civic_command -> flinty_unbought_autonomy",
                    },
                    "Isabel refuses Damian's hospitality and locks in strict independent broadcast terms for 11:00 AM Town Hall",
                )
                + "\n\n"
                "ISABEL\n"
                "Two regional broadcast trucks park outside Town Hall at ten-thirty sharp. Hear me clearly, Damian: I am not here for your coffee, and tonight's gunshot does not erase Creek Tavern. If Leland Pruitt sounds half as weirdly scripted under my lenses as Arthur Penn sounded at Mayor Odom's table, I swing both cameras straight onto Halvorsen Manor next.\n\n"
                "CLARA dries her hands slowly on linen, resting clear, unshielded eyes squarely on Damian.\n\n"
                "CLARA\n"
                "She is right, Damian. We bring Henrik's three hundred and twelve acres to our neighbors cleanly in daylight, and I walk into that hall carrying 'Close the ledger' live in my pocket. One inch past honest truth tomorrow, and I shut it down myself, even if it costs us the gate."
            )
        },
        "player_handoff": {
            "active_dilemma": "Henrik settled 1864's fraternal ledger and placed all 312 Halvorsen timber acres on the table to permanently rescue Bramwell's waterworks and school endowment, Galloway bagged a scorched red-vervain pellet for future forensics while warning Cayman Trust 884-B still shields Caldwell, Isabel vowed to expose any visible puppetry on regional broadcast, and Clara affirmed 'Close the ledger' walks live into 11:00 AM.",
            "prompt": "Fast-forward nine hours and forty-five minutes to 10:55 AM Friday inside Bramwell Crossing's packed Town Hall under Isabel's two live regional broadcast cameras as Mayor Genevieve Odom begs Clara for the waiver and an immaculate Catherine Caldwell opens with a ruthless ambush beside Leland Pruitt.",
        },
    }

    # =========================================================================
    # BEAT 56: Two Cameras and Forty Million (Friday 10:55 AM)
    # =========================================================================
    move_56 = (
        "I fast-forward nine hours and forty-five minutes to ten-fifty-five Friday morning inside "
        "Bramwell Crossing's packed oak Town Hall, standing motionless near the rear aisle beside "
        "Henrik with his stitched left shoulder in a dark wool sling and both of my hands resting "
        "open on the wooden rail in plain sight of Magistrate Fletcher and Deputy Harlan. Watching "
        "Isabel check the tally lights on two regional Virginia broadcast cameras while Clara sits "
        "composed at the front citizen table beside unarmed witness Martin Galloway with Henrik's "
        "signed three-hundred-and-twelve-acre endowment deed tucked under her arm, I hold zero "
        "compulsion anywhere in the room as Catherine Caldwell sweeps up to the oak lectern beside "
        "Leland Pruitt and opens her final forty-million-dollar strike."
    )
    beat_56 = {
        "turn_metadata": {
            "beat_id": 56,
            "scene_title": "Two Cameras and Forty Million",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2026-11-06T10:55:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 10:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +9h 45m from Friday 2026-11-06T01:10:00Z to Friday 2026-11-06T10:55:00Z (five minutes before 11:00 AM televised Town Hall; 6h 05m to 5:00 PM $40M bond default & Clause Four probation close).",
            "why_cut_here": "Builds peak Season 1 Act II civic pressure right before trg_pruitt_escrow_candor_rider collides live with Catherine Caldwell: Caldwell ignores Dillard's midnight arrest with chilling appellate frost, brandishes a Richmond Bar complaint against Clara and Galloway's badge suspension, and hands Leland Pruitt the $40M municipal default notice right in front of Isabel's live regional cameras.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Catherine Caldwell wants Mayor Odom and two hundred terrified townspeople to pressure Clara into signing the voluntary Reid-Line Sanctuary Waiver live on television before noon; Clara wants Leland Pruitt to put his hands on the bond acceleration notice right under Isabel's cameras and Galloway's gaze.",
                    "what_if_they_fail": "If Mayor Odom folds or the town turns on Clara before Pruitt executes the notice, Caldwell locks receivership over Mill Creek by five o'clock.",
                    "why_now": "10:55 AM Friday; two regional broadcast feeds just went live and schoolteachers are packing the oak gallery.",
                },
                "value_charge_flip": "public_sympathy: balanced -> tilted_toward_caldwell_panic",
                "active_opposition_and_clock": "6h 05m to Friday 5:00 PM $40M waterworks & school payroll freeze; Magistrate Fletcher seated in the front row monitoring Clause Four probation; Caldwell wielding Richmond receivership notices live on TV.",
                "someone_behaves_badly": "Catherine Caldwell smoothly dismisses last night's Mill Creek gunfire as an unrelated rogue-contractor dispute, publicly announces Martin Galloway's badge suspension into the microphone to discredit him on live television, and pushes Leland Pruitt forward to execute the $40M default order right in front of Bramwell Elementary's teachers.",
            },
            "core_problem": "Two hundred ordinary Bramwell Crossing residents care far more about Monday's school paychecks and clean tap water than an 1864 stone house, giving Caldwell terrifying moral leverage until Pruitt's hidden Schedule C detonates.",
            "pressure_and_dilemma": "Clara cannot win a shouting match against a terrified town hall; she has to let Caldwell walk Leland Pruitt straight up to the live microphone with the acceleration order in his hand.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Caldwell and Galloway remain vervain-shielded; Clara sits unshielded in the front row; Pruitt stands completely unshielded beside the lectern.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan stands calm at the double oak doors maintaining lawful public order without interference.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian holds total restraint at the rear rail while Clara holds 'Close the ledger' live at the front table.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Arthur Penn is conspicuously absent, holed up with a criminal defense lawyer after his Thursday kitchen meltdown and Dillard's forged letterhead.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Magistrate Fletcher watches every move from row one with six hours left on Clause Four probation.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Caldwell targets Clara's sole voluntary revocation clause publicly while Clara holds Henrik's 312-acre municipal endowment deed ready.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "active_latent",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "COCKED AND IMMINENT: Caldwell just handed Leland Pruitt the $40M Mill Creek bond acceleration order ten feet from credentialed journalist Isabel and state investigator Martin Galloway.",
                },
            ],
            "who_knows_what": {
                "npc_catherine_caldwell": {
                    "knows": [
                        "Ray Dillard and his two men were arrested at Mill Creek Bridge last night, yet Cayman Trust 884-B shields her personal signature",
                        "Martin Galloway's badge is still suspended until tonight and Bramwell's teachers are terrified of Monday's payroll freeze",
                    ],
                    "falsely_believes": [
                        "Leland Pruitt will smoothly execute the $40M bond acceleration notice on live television and force Clara to sign the waiver under public outrage"
                    ],
                    "hides": [
                        "Thin razor of stress beneath her immaculate cashmere poise knowing federal wire tracing moves faster once regional television smells blood"
                    ],
                    "must_not_know": [
                        "Damian planted trg_pruitt_escrow_candor_rider on Leland Pruitt at the County-Line Tavern yesterday evening"
                    ],
                },
                "npc_mayor_odom": {
                    "knows": [
                        "Two hundred citizens and Bramwell Elementary's entire teaching staff are staring straight at her desk waiting to hear if Monday payroll clears",
                        "Arthur Penn went off the rails at her kitchen table last night, yet Piedmont Heritage's $40M default clock is still legally ticking toward five PM",
                    ],
                    "falsely_believes": [
                        "Clara is empty-handed unless she yields the waiver before noon"
                    ],
                    "hides": [
                        "Genuine disgust at Caldwell's bullying mixed with raw fear for her town's waterworks"
                    ],
                    "must_not_know": [
                        "Clara is holding a signed 312-acre municipal timber endowment deed AND Pruitt is seconds away from exploding Caldwell's Schedule C live"
                    ],
                },
                "npc_leland_pruitt": {
                    "knows": [
                        "Catherine Caldwell just placed the signed $40M Mill Creek bond acceleration notice directly into his hands",
                        "Credentialed reporter Isabel with two live red broadcast tally lights and Virginia Investigator Martin Galloway are sitting ten feet straight ahead",
                    ],
                    "falsely_believes": [
                        "The sudden icy certainty rising in his chest to dump Schedule C's beneficial owners onto live television right now is 100% his own brilliant Wall Street self-preservation instinct"
                    ],
                    "hides": [
                        "Zero loyalty left to Catherine Caldwell after hearing State Police cuffed her hired crew at midnight"
                    ],
                    "must_not_know": [
                        "His sudden Sarbanes-Oxley whistle-blower urge is trg_pruitt_escrow_candor_rider arming to fire on contact with the bond order"
                    ],
                },
            },
            "cause_and_effect": "Beat 55 (Henrik pledged the 312 timber acres, Isabel set strict broadcast terms, and Clara brought 'Close the ledger' live) -> Because Catherine Caldwell hijacks 10:55 AM Town Hall by exposing Galloway's badge suspension on TV and handing Leland Pruitt the $40M acceleration notice -> She unknowingly places the exact trigger condition of trg_pruitt_escrow_candor_rider straight into Pruitt's hands in front of Isabel's live regional cameras.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_catherine_caldwell",
                    "obvious_cliche_reaction": "Sweat nervously because Dillard got arrested.",
                    "original_chosen_reaction": "Speak in velvety, sympathetic public-finance cadence directly to the elementary schoolteachers in row two, dismiss midnight's gunfire as off-book local recklessness, and weaponize Galloway's Richmond suspension with lethal polish before handing Pruitt the mic.",
                    "new_light_reframe": "Makes her imminent downfall at Pruitt's hands ten times more devastating because she looks completely victorious at 10:59 AM.",
                    "voice_fingerprint_check": "Immaculate Richmond appellate ice dressed as civic concern.",
                },
                {
                    "character_id": "npc_mayor_odom",
                    "obvious_cliche_reaction": "Turn into a cartoon villain screaming at Clara.",
                    "original_chosen_reaction": "Speak with tired, authentic small-town anguish, refusing to flatter Caldwell while begging Clara plainly to show proof before the town's water bonds lock.",
                    "new_light_reframe": "Honors real local-government stakes so the town's relief feels deeply earned.",
                    "voice_fingerprint_check": "Plainspoken, exhausted Virginia municipal responsibility.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor-still focus reading every heartbeat in the crowded hall while keeping his own posture completely passive on the rear wooden rail.",
                    "whole_life_pressure": "Magistrate Fletcher glancing back once toward the rear aisle, checking for any hint of Clause Four misconduct.",
                    "sensory_perceptions": {
                        "sight": "Two glowing red broadcast tally lights, Catherine Caldwell's immaculate charcoal blazer at the oak lectern, and Leland Pruitt's silver cufflinks catching stage light as he takes the $40M folder.",
                        "hearing": "Anxious murmurs from two hundred townspeople, camera fans humming softly, and Caldwell's silken voice echoing through brass speakers.",
                        "touch_and_kinesthetics": "Smooth varnished oak rail under his open palms and Henrik's steady slinged shoulder two feet left.",
                        "smell": "Wool coats, wet November shoes, oak polish, and stage-light dust.",
                        "taste": "Dry anticipation.",
                    },
                    "triggered_memories": [
                        "Sitting across from Leland Pruitt six-tenths of a mile east of the granite county marker while Clara watched from the rain-wet vestibule."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful neutrality",
                        "hidden_underlying_emotion": "Sharp awareness that Caldwell just handed Pruitt the exact match beside a keg of televised powder, paired with tension over Clara's 'Close the ledger'",
                    },
                    "needs": [
                        "Stay completely motionless at the rear rail and let Pruitt, Isabel's cameras, and Clara's judgment play out cleanly"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Ruthless courtroom dominance pushing to seal the town's panic before State Police finish tracing Cayman Trust 884-B.",
                    "whole_life_pressure": "Her Richmond managing partner told her at eight AM she has until noon to force Clara's waiver or Piedmont Heritage cuts her loose.",
                    "sensory_perceptions": {
                        "sight": "Anxious teachers leaning forward in oak pews and Mayor Odom gripping a brass pencil beside the unsigned waiver.",
                        "hearing": "Her own composed voice carrying smoothly across the hall and out onto regional airwaves.",
                        "touch_and_kinesthetics": "Crisp cream bond portfolio sliding from her palm into Leland Pruitt's fingers.",
                        "smell": "Fresh wool and warm microphone mesh.",
                        "taste": "Cold triumph.",
                    },
                    "triggered_memories": [
                        "Winning a municipal bond receivership in Norfolk in fourteen minutes flat by putting teachers' pensions on page one."
                    ],
                    "emotions": {
                        "surface_emotion": "Gracious civic urgency",
                        "hidden_underlying_emotion": "Chilling gamble betting Pruitt stays on script and forces Clara to fold",
                    },
                    "needs": ["Have Leland Pruitt execute the 5:00 PM acceleration notice on live television so Mayor Odom forces Clara's hand"],
                    "intentions": "Discredit Galloway's suspended badge publicly, press Clara on the waiver, and yield the lectern to Leland Pruitt.",
                    "internal_monologue": "Galloway has no badge, Dillard's wire stops at Cayman Trust 884-B, and two hundred voters are staring at Clara Reid like she is stealing their paychecks. Step up, Leland, read the five o'clock default schedule, and finish this.",
                },
                {
                    "character_id": "npc_mayor_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Bone-deep civic exhaustion trying to keep two thousand neighbors afloat without selling her soul to Richmond.",
                    "whole_life_pressure": "The county water plant superintendent texted her ten minutes ago asking if chemical vendor checks bounce Monday.",
                    "sensory_perceptions": {
                        "sight": "Clerk Walter Hollis staring grimly from row one and Clara sitting straight-backed holding a thick linen deed envelope.",
                        "hearing": "Restless coughing and whispers rolling through the packed oak gallery.",
                        "touch_and_kinesthetics": "Cold brass microphone switch under her thumb.",
                        "smell": "Floor wax and wet overcoats.",
                        "taste": "Bitter morning tea.",
                    },
                    "triggered_memories": [
                        "Throwing Arthur Penn off her front porch last night while he shouted about 1864 timber fraud."
                    ],
                    "emotions": {
                        "surface_emotion": "Weary municipal gravity",
                        "hidden_underlying_emotion": "Desperate hope that Clara or Isabel actually brought real ammunition today",
                    },
                    "needs": ["Get hard truth on the public record before 5:00 PM freezes Bramwell Crossing's accounts"],
                    "intentions": "Call the emergency hearing to order, ask Clara plainly if she brought proof, and let Pruitt speak into the live microphones.",
                    "internal_monologue": "I hate Catherine Caldwell's smile, and I threw Arthur Penn off my porch last night. Still, hate does not keep water pumps running Monday. Please tell me you found Schedule C, Clara.",
                },
                {
                    "character_id": "npc_leland_pruitt",
                    "entity_type": "human",
                    "unconscious_effects": "trg_pruitt_escrow_candor_rider locking cleanly onto the physical weight of the Mill Creek bond acceleration order as Isabel's live camera lens pivots onto his face.",
                    "whole_life_pressure": "Three Richmond thugs funded by his Schedule C sheet are sitting in State Police custody right now.",
                    "sensory_perceptions": {
                        "sight": "Two glowing red television tally lights, Isabel's razor-bright eyes behind lens one, and Martin Galloway's open notebook ten feet away.",
                        "hearing": "Caldwell smoothly introducing him to the microphones.",
                        "touch_and_kinesthetics": "Smooth calfskin bond binder resting crisp and heavy in both hands.",
                        "smell": "Expensive leather and warm tungsten lights.",
                        "taste": "Dry scotch hangover turning into sudden crystalline clarity.",
                    },
                    "triggered_memories": [
                        "Sitting in the Blue Ridge County-Line Tavern booth yesterday evening realizing federal Sarbanes-Oxley indictments do not care about polite club loyalties."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp Wall Street poise",
                        "hidden_underlying_emotion": "Fierce, lucid determination to save his own license by putting every single beneficial owner onto live television right now",
                    },
                    "needs": ["Step up to the oak microphone and read every hidden Schedule C line aloud before regulators and press"],
                    "intentions": "Accept Caldwell's folder calmly, adjust the brass microphone, and open directly to unfiled Schedule C.",
                    "internal_monologue": "Look at those two red broadcast lights and Martin Galloway sitting right beside the rail. Catherine really thinks I am going to sign a forty-million-dollar municipal squeeze on live Virginia television while State Police sit on her one-point-four-million Cayman wire? Not a chance in hell.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - MORNING\n\n"
                "Oak rafters tower over two hundred restless townspeople. ISABEL signals two live regional camera operators as CATHERINE CALDWELL adjusts the brass lectern microphone beside MAYOR GENEVIEVE ODOM and LELAND PRUITT.\n\n"
                "CATHERINE CALDWELL\n"
                "Neighbors of Bramwell Crossing, thank you for gathering under regrettable pressure. Yesterday morning, archivist Clara Reid assumed personal stewardship over an antiquated private land charter tied to Halvorsen Manor. Meanwhile, her lone state ally in row one, Mr. Martin Galloway, sits here today with his Virginia state badge formally suspended for ethics misconduct. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_catherine_caldwell",
                    50,
                    {
                        "location": "bramwell_town_hall",
                        "emotional": "scorched_earth_bond_siege -> icy_public_command",
                    },
                    "Catherine Caldwell weaponizes Galloway's suspension and Bramwell's payroll panic live on regional television",
                )
                + "\n\n"
                "An uneasy ripple rolls across the front pews where Bramwell Elementary teachers sit clutching coats. MAGISTRATE FLETCHER watches calmly from row one.\n\n"
                "CATHERINE CALDWELL\n"
                "Last night's unfortunate dispute near Mill Creek Bridge involved rogue contractors with zero signature from my firm. What IS real is a five PM statutory deadline. Without Miss Reid's voluntary Reid-Line Sanctuary Waiver before noon, Piedmont Heritage Holdings must execute cross-default acceleration on forty million dollars in county waterworks and school payroll bonds.\n\n"
                "MAYOR ODOM\n"
                "(voice tight with honest strain, turning squarely to Clara's table)\n"
                "You hear the clock, Clara. I stood on my own porch last night and threw Arthur Penn off my steps because I am sick to death of Richmond games. Still, I have two hundred families staring at me wondering if Monday's checks bounce and whether our treatment plant buys chlorine Tuesday morning. If you brought hard proof or real money to save this town's waterworks, lay it out right now.\n\n"
                "CLERK HOLLIS\n"
                "(standing calmly in row one beside Martin Galloway)\n"
                "Thirty years at the county annex taught me one simple rule, Genevieve: never sign a waiver until the banker opens every schedule he tried hiding on Thursday afternoon. Let Mr. Pruitt read his whole folder under Isabel's lights.\n\n"
                "CLARA\n"
                "(calm, unshielded, resting one palm flat over Henrik's thick deed folio)\n"
                "I brought both, Genevieve. First, let Piedmont Heritage's senior vice president put his hands on that forty-million-dollar bond acceleration notice right under Isabel's live cameras and tell every taxpayer in this room what sits behind Schedule C.\n\n"
                "CATHERINE CALDWELL smiles thinly and slides the cream calfskin acceleration order squarely into LELAND PRUITT's hands.\n\n"
                "CATHERINE CALDWELL\n"
                "By all means, Miss Reid. Let regional television witness how fast small-town rumor folds against a signed municipal bond covenant. Mr. Pruitt, please read Piedmont Heritage's five PM municipal bond acceleration order straight into the public record."
            )
        },
        "player_handoff": {
            "active_dilemma": "Catherine Caldwell just discredited Galloway's suspended badge on live television, pressed Mayor Odom's payroll fear against Clara, and placed the $40M Mill Creek bond acceleration order straight into Leland Pruitt's hands ten feet from Isabel's live regional cameras and Martin Galloway.",
            "prompt": "Holding complete stillness at the rear rail with zero compulsion inside Bramwell County limits at 11:08 AM, watch what happens the instant Leland Pruitt opens the bond folder under Isabel's live broadcast lights and trg_pruitt_escrow_candor_rider collides head-on with Catherine Caldwell.",
        },
    }

    return [
        (move_53, beat_53),
        (move_54, beat_54),
        (move_55, beat_55),
        (move_56, beat_56),
    ]


def _build_chunk_6_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 57-60 (Live Broadcast Detonation, 'Close the Ledger', Caldwell's Arrest, 5:00 PM Clean Ledger)."""

    # =========================================================================
    # BEAT 57: Schedule C Under Broadcast Lights (Friday 11:08 AM)
    # =========================================================================
    move_57 = (
        "Eight minutes later at eleven-zero-eight Friday morning inside Bramwell Town Hall, I stay "
        "utterly motionless at the rear oak rail beside Henrik without leaning forward, speaking a "
        "word, or meeting a single eye in the room so Magistrate Fletcher sees zero trace of "
        "county-seal interference. Watching Leland Pruitt open the calfskin bond acceleration folder "
        "directly beneath Isabel's glowing red broadcast lights ten feet from Martin Galloway, I "
        "wait calmly as trg_pruitt_escrow_candor_rider collides head-on with Catherine Caldwell in "
        "front of every voter in Bramwell Crossing."
    )
    beat_57 = {
        "turn_metadata": {
            "beat_id": 57,
            "scene_title": "Schedule C Under Broadcast Lights",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2026-11-06T11:08:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 11:08 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 minutes",
            "calendar_check": "Advances monotonically +13m from 2026-11-06T10:55:00Z to 2026-11-06T11:08:00Z (Friday morning televised Town Hall); continuous inside Bramwell Town Hall.",
            "why_cut_here": "Detonates trg_pruitt_escrow_candor_rider live on regional Virginia television, ripping open Cayman Trust 884-B and Caldwell's $1.4M Schedule C wire to Ray Dillard, ONLY for Caldwell to counter immediately by weaponizing Pruitt's uncanny candor cadence right in front of Magistrate Fletcher to demand instant Clause Four forfeiture!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Leland Pruitt wants airtight Sarbanes-Oxley whistle-blower insulation on live television; Caldwell wants Magistrate Fletcher to seize on Pruitt's sudden candor as live proof of Clause Four mental coercion; Clara wants the truth out without letting Damian's county-line compulsion turn into an ugly televised spectacle.",
                    "what_if_they_fail": "If Pruitt keeps rambling unnaturally under cameras, Fletcher may declare Clause Four forfeiture right in Town Hall and Isabel will hang Halvorsen Manor beside Caldwell.",
                    "why_now": "11:08 AM live on two regional Virginia broadcast feeds.",
                },
                "value_charge_flip": "caldwell_syndicate: invincible -> exposed_yet_counterattacking_clause_four",
                "active_opposition_and_clock": "Live regional television; Magistrate Fletcher standing up in row one ready to demand answers on Clause Four; Catherine Caldwell aiming Arthur Penn's Wednesday courtroom precedent straight at Damian.",
                "someone_behaves_badly": "Even as her $40M syndicate implodes on live broadcast, Catherine Caldwell does not flinch; she pivots straight toward Magistrate Fletcher and Isabel's cameras, pointing at Damian in the rear aisle and accusing him of running the exact same mind-manipulation racket on Pruitt that Arthur Penn testified to under oath.",
            },
            "core_problem": "trg_pruitt_escrow_candor_rider detonates Caldwell's hidden $1.4M wire to Ray Dillard on live television, yet the very perfection of Pruitt's sudden whistle-blower candor hands Caldwell a razor-sharp Clause Four counterstrike right in front of Magistrate Fletcher and Isabel.",
            "pressure_and_dilemma": "Damian cannot speak or touch Pruitt inside Bramwell County without proving Caldwell right; only Clara holds the sovereign key ('Close the ledger') to stop the compulsion cleanly before it turns into a Clause Four trap.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Pruitt stands completely unshielded under stage lights while vervain-shielded Caldwell and Galloway witness the detonation from ten feet away.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan steps calmly toward the side aisle beside the doors to block Caldwell's exit if felony evidence lands.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian honors complete county-seal stillness while Clara prepares to exercise her sovereign 'Close the ledger' killswitch.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Caldwell cites Arthur Penn's Wednesday sworn courtroom account of unnatural candid outbursts directly against Damian.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION LIVE: Caldwell invokes Clause Four ('No Forced Mind Within the County Seal') directly before Magistrate Fletcher in row one.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara rises beside the oak microphone holding Evelyn's brass tin and Henrik's 312-acre endowment deed.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "firing",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "FIRES LIVE ON REGIONAL TV: Opening the Mill Creek bond acceleration order before Isabel and Galloway triggers Pruitt's Sarbanes-Oxley whistle-blower candor over Schedule C, naming Cayman Trust 884-B and Caldwell's managing trust aloud.",
                },
            ],
            "who_knows_what": {
                "npc_leland_pruitt": {
                    "knows": [
                        "He just read Piedmont Heritage's beneficial-owner table and Caldwell's $1.4M Cayman Trust 884-B payout to Ray Dillard straight into two live television microphones",
                        "Catherine Caldwell is glaring daggers at his collar while Martin Galloway copies every account digit furiously",
                    ],
                    "falsely_believes": [
                        "Reading every single private reserve line aloud right now is strictly his own razor-sharp SEC whistle-blower brilliance"
                    ],
                    "hides": [
                        "Zero loyalty left to Caldwell; he is already starting to flip to the second confidential ledger tab"
                    ],
                    "must_not_know": [
                        "Clara Reid is three seconds away from speaking 'Close the ledger' and releasing his mind cleanly"
                    ],
                },
                "npc_catherine_caldwell": {
                    "knows": [
                        "Leland Pruitt just detonated her legal shield on live Virginia television, tying her personal managing trust directly to Cayman Trust 884-B and Ray Dillard's $1.4M midnight raid",
                        "Pruitt's sudden surgical disclosure mirrors Arthur Penn's courtroom testimony so closely that accusing Damian of Clause Four coercion is her lone shot to burn Halvorsen Manor down with her",
                    ],
                    "falsely_believes": [
                        "Damian must have compelled Pruitt inside Bramwell County this morning, violating Magistrate Fletcher's 48-hour Clause Four probation"
                    ],
                    "hides": [
                        "Icy realization that Virginia State Police will arrest her within the hour if this broadcast sticks"
                    ],
                    "must_not_know": [
                        "Damian sat across from Pruitt 0.6 miles east of the granite Bramwell County marker AND Clara can shut the compulsion off live right now"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her two regional cameras just captured the story of the decade: Catherine Caldwell's managing trust wired $1.4M through Cayman Trust 884-B to armed hunters while faking a $40M municipal cross-default",
                        "Caldwell's sharp Clause Four accusation hits the exact eerie pattern Isabel noticed in Beat 51",
                    ],
                    "falsely_believes": [
                        "Damian has no clean way out if Pruitt keeps reciting figures like a metronome under her studio lights"
                    ],
                    "hides": [
                        "Electric journalistic adrenaline keeping camera one glued to Pruitt and camera two swinging cleanly to Clara Reid"
                    ],
                    "must_not_know": [
                        "Clara is about to speak 'Close the ledger' right into the live microphone"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Pruitt just put every single Cayman Trust 884-B digit and Caldwell's beneficial ownership onto live regional television, matching Galloway's captured burner phone to the cent",
                        "Pruitt is now starting to rattle past fiduciary necessity while Fletcher stands up frowning over Caldwell's Clause Four accusation",
                    ],
                    "falsely_believes": [
                        "None; she sees the exact second to end the compulsion and let human truth stand on its own legs"
                    ],
                    "hides": [
                        "Calm, bright resolve stepping straight toward the oak microphone to speak 'Close the ledger'"
                    ],
                    "must_not_know": [
                        "Whether Leland Pruitt will still hand over the physical Schedule C binder voluntarily once his mind snaps clear"
                    ],
                },
            },
            "cause_and_effect": "Beat 56 (Caldwell handed Pruitt the $40M acceleration folder under Isabel's live cameras) -> Because touching the Mill Creek acceleration order before Isabel and Galloway fires trg_pruitt_escrow_candor_rider live -> Pruitt reads Caldwell's $1.4M Cayman Trust 884-B wire to Ray Dillard and the fraudulent waterworks cross-default aloud on television, prompting Caldwell to point straight at Damian and demand immediate Clause Four forfeiture from Magistrate Fletcher.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_leland_pruitt",
                    "obvious_cliche_reaction": "Speak in a zombie monotone saying 'I must tell the truth.'",
                    "original_chosen_reaction": "Adjust his tailored cuffs with crisp Richmond banking authority, cite Sarbanes-Oxley Section 806 whistle-blower immunity straight into the lens, and read Caldwell's beneficial ownership and Cayman Trust 884-B numbers like a proud executive saving his own career.",
                    "new_light_reframe": "Honors trg_pruitt_escrow_candor_rider's exact hard invariant: 100% sharp intellect and executive pride intact.",
                    "voice_fingerprint_check": "Crisp Wall Street securities compliance jargon and aristocratic self-preservation.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "obvious_cliche_reaction": "Gasp and run out the fire door.",
                    "original_chosen_reaction": "Cut straight across Pruitt's second page with razor appellate steel, point straight down the center aisle at Damian, and invoke Magistrate Fletcher's Wednesday Clause Four probation aloud so the whole hall hears her.",
                    "new_light_reframe": "Proves Caldwell is lethal down to her very last minute of freedom.",
                    "voice_fingerprint_check": "Cold Supreme Court oral-argument strike.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total icy poise watching his six-tenths-of-a-mile gambit detonate cleanly, instantly meeting Clara's clear upward glance without trying to steer her choice by a millimeter.",
                    "whole_life_pressure": "Magistrate Fletcher standing upright in row one staring straight down the aisle at Damian.",
                    "sensory_perceptions": {
                        "sight": "Mayor Odom leaping to her feet in shock, Isabel's camera two swinging sharply toward the lectern, and Clara stepping calmly toward the citizen microphone.",
                        "hearing": "Pruitt's crisp securities cadence echoing over gasps from two hundred residents and Caldwell's sharp voice cutting across him.",
                        "touch_and_kinesthetics": "Warm polished wood beneath his open palms and Henrik's quiet stillness beside him.",
                        "smell": "Stage-light heat, wool, and damp pine.",
                        "taste": "Sharp electricity.",
                    },
                    "triggered_memories": [
                        "Standing on Halvorsen Manor's cold cedar porch yesterday dusk promising Clara she held 'Close the ledger' live."
                    ],
                    "emotions": {
                        "surface_emotion": "Impassive, open-handed stillness",
                        "hidden_underlying_emotion": "Quiet admiration seeing Clara step into the light ready to test whether truth survives without his thumb on the scale",
                    },
                    "needs": [
                        "Accept whatever Clara chooses at that microphone without flinching or intervening"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_leland_pruitt",
                    "entity_type": "human",
                    "unconscious_effects": "trg_pruitt_escrow_candor_rider firing smoothly through his authentic Sarbanes-Oxley self-preservation instinct.",
                    "whole_life_pressure": "His Richmond banking license and federal wire exposure are staring straight into two live lenses.",
                    "sensory_perceptions": {
                        "sight": "Red broadcast tally lights steady ten feet ahead and Galloway's pen flying across a yellow state pad.",
                        "hearing": "Gasps and outraged shouts swelling across the oak gallery as he reads the Cayman account digits.",
                        "touch_and_kinesthetics": "Crisp cream Schedule C sheets flipping neatly beneath his dry thumb.",
                        "smell": "Warm leather binder and hot broadcast bulbs.",
                        "taste": "Crisp, righteous corporate survival.",
                    },
                    "triggered_memories": [
                        "Watching two Richmond hedge partners take twelve years at Petersburg Federal Correctional Complex in 2017 for hiding an offshore rider."
                    ],
                    "emotions": {
                        "surface_emotion": "Polished fiduciary candor",
                        "hidden_underlying_emotion": "Cold executive satisfaction throwing Catherine Caldwell cleanly under the federal bus before she drags him down",
                    },
                    "needs": ["Get every Schedule C beneficial owner, Cayman account number, and fabricated cross-default clause onto live tape"],
                    "intentions": "Read the entire Schedule C wire table aloud clearly into Isabel's broadcast feed.",
                    "internal_monologue": "Section eight-zero-six federal whistle-blower protection requires public disclosure before execution. Listen closely, Richmond: Cayman Trust eight-eight-four-B is Catherine Caldwell's personal nominee shell, and I am not taking one day in federal prison for her midnight gunmen.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce appellate survival reflex instantly switching from financial foreclosure to scorched-earth Clause Four counterstrike.",
                    "whole_life_pressure": "Deputy Harlan just stepped smoothly in front of the double oak doors.",
                    "sensory_perceptions": {
                        "sight": "Two hundred furious faces pivoting toward her, Mayor Odom staring in horror, and Damian standing motionless at the back rail.",
                        "hearing": "Pruitt reading her personal managing trust routing aloud over live Virginia television.",
                        "touch_and_kinesthetics": "Cold brass edge of the lectern under her manicured grip.",
                        "smell": "Dust, heated brass, and wool.",
                        "taste": "Bitter iron.",
                    },
                    "triggered_memories": [
                        "Arthur Penn testifying calmly on Wednesday morning about losing control of his own mouth after locking eyes with Damian Halvorsen."
                    ],
                    "emotions": {
                        "surface_emotion": "Blistering courtroom command",
                        "hidden_underlying_emotion": "Cold fury aiming to drag Halvorsen Manor into the flames beside her",
                    },
                    "needs": ["Convince Magistrate Fletcher right now that Damian unlawfully coerced Leland Pruitt inside Bramwell County"],
                    "intentions": "Interrupt Pruitt's second sheet, point straight at Damian, and demand summary Clause Four forfeiture on the spot.",
                    "internal_monologue": "Leland just buried me on statewide television. No banker flips like that in cold blood unless Halvorsen got inside his head the exact way he got inside Arthur Penn. Magistrate Fletcher is sitting ten feet away; burn his precious Sanctuary Charter right here in front of the cameras.",
                },
                {
                    "character_id": "npc_mayor_odom",
                    "entity_type": "human",
                    "unconscious_effects": "Blazing small-town moral outrage blowing clean past her morning exhaustion.",
                    "whole_life_pressure": "Her town's teachers and water plant crew are finally hearing who actually engineered this crisis.",
                    "sensory_perceptions": {
                        "sight": "Caldwell's mask cracking for the first time all week and Galloway holding up his sealed evidence sleeve.",
                        "hearing": "Pruitt reading 'one point four million wired Wednesday night to Cayman Trust eight-eight-four-B' loud enough to shake the rafters.",
                        "touch_and_kinesthetics": "Her knuckles rapping hard once against the oak table.",
                        "smell": "Floor wax and hot microphone cords.",
                        "taste": "Vindicated fury.",
                    },
                    "triggered_memories": [
                        "Caldwell smiling across Clara's Archive desk yesterday afternoon claiming Piedmont Heritage only cared about fiscal discipline."
                    ],
                    "emotions": {
                        "surface_emotion": "Stunned, blazing outrage",
                        "hidden_underlying_emotion": "Fierce relief realizing Bramwell Crossing was never bankrupt at all",
                    },
                    "needs": ["Keep the microphones live and hear what Clara Reid and Magistrate Fletcher say next"],
                    "intentions": "Demand Caldwell explain Cayman Trust 884-B aloud and recognize Clara Reid at the citizen microphone.",
                    "internal_monologue": "She fabricated the cross-default and wired one point four million through a Cayman shell to hire armed thugs on Mill Creek Road. Look at her face trying to blame the Halvorsens now.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - CONTINUOUS\n\n"
                "LELAND PRUITT opens the calfskin folio beneath glowing red tally lights, glances once from ISABEL's lens one to INVESTIGATOR GALLOWAY's yellow pad, and smooths his tailored cuffs with icy precision. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_pruitt_escrow_candor_rider",
                    100,
                    {
                        "activation_status": "firing",
                        "intensity_level": "live_televised_schedule_c_detonation",
                    },
                    "Opening the $40M Mill Creek bond acceleration order before Isabel's cameras and Galloway fires trg_pruitt_escrow_candor_rider live on regional television",
                    trigger_id="trg_pruitt_escrow_candor_rider",
                )
                + "\n\n"
                "LELAND PRUITT\n"
                "Before executing any lien touching Mill Creek or Bramwell Crossing, federal Sarbanes-Oxley Section Eight-Zero-Six requires clean whistle-blower disclosure before state regulators and accredited Virginia press. Let both broadcast feeds record that Piedmont Heritage's five PM cross-default margin was artificially triggered solely to force foreclosure on Halvorsen Manor's three hundred and twelve timber acres. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_leland_pruitt",
                    75,
                    {
                        "location": "bramwell_town_hall",
                        "emotional": "sharp_whistleblower_cya_resolve -> clinical_televised_disclosure",
                    },
                    "Pruitt reads Piedmont Heritage's fabricated cross-default and hidden Schedule C live on regional Virginia television",
                )
                + "\n\n"
                "A stunned roar swells through the oak pews. MAYOR ODOM bolts upright from her chair.\n\n"
                "LELAND PRUITT\n"
                "Furthermore, unfiled Schedule C lists beneficial controlling owner Catherine Elizabeth Caldwell of Richmond, who authorized a one-point-four-million-dollar disbursement Wednesday night at nine-zero-four through Cayman Trust eight-eight-four-B to fund three off-book extraction contractors led by fugitive Ray Dillard. I have zero intention of serving federal wire-fraud time to protect Miss Caldwell's private timber acquisition, and now turning to confidential annex two...\n\n"
                "INVESTIGATOR GALLOWAY stands up calmly in row one holding Toby Renfro's bagged burner phone high toward lens one.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Timestamp nine-zero-four Wednesday night, Cayman Trust eight-eight-four-B, one point four million exact! Matches the satellite burner Deputy Harlan pulled off Ray Dillard's crew at Old Mill Creek Bridge ten hours ago!\n\n"
                "MAYOR ODOM\n"
                "You fabricated a waterworks default to extort my town and hired armed gunmen with our bond escrow, Miss Caldwell?!\n\n"
                "CATHERINE CALDWELL slams her flat palm hard onto the oak lectern, whirling straight toward MAGISTRATE FLETCHER in row one and pointing down the center aisle at Damian. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1864_sanctuary_reciprocity_seal",
                    75,
                    {
                        "activation_status": "firing",
                        "intensity_level": "caldwell_live_clause_four_counterstrike",
                    },
                    "Caldwell accuses Damian of unlawful Clause Four coercion live before Magistrate Fletcher to force summary forfeiture",
                    trigger_id="trg_1864_sanctuary_reciprocity_seal",
                )
                + "\n\n"
                "CATHERINE CALDWELL\n"
                "Stop the room, Magistrate Fletcher! Listen to Leland Pruitt's voice! You heard Arthur Penn swear under oath Wednesday morning about losing control of his tongue after staring into Damian Halvorsen's eyes! Look at him standing in that back aisle right now! This is textbook Clause Four coercion inside Bramwell County, and I demand immediate summary forfeiture of Halvorsen Manor!\n\n"
                "MAGISTRATE FLETCHER rises sharply beside the rail, peering hard from Pruitt's poised face down the aisle toward Damian. CLARA steps briskly up to the oak citizen microphone, completely unshielded, meeting Damian's gaze straight across the crowded hall."
            )
        },
        "player_handoff": {
            "active_dilemma": "trg_pruitt_escrow_candor_rider just detonated Catherine Caldwell's $1.4M Cayman Trust 884-B wire and fabricated $40M default live on regional television, matching Galloway's captured burner phone to the cent, yet Caldwell countered by accusing Damian of live Clause Four coercion in front of Magistrate Fletcher right as Pruitt starts spilling into annex two and Clara steps up to the oak microphone.",
            "prompt": "Meeting Clara's clear, unshielded eyes across the crowded Town Hall at 11:16 AM with zero attempt to stop her or steer her, watch what happens when she invokes her sovereign killswitch ('Close the ledger') live on regional television and lays Evelyn Reid's 312 timber acres onto Mayor Odom's table.",
        },
    }

    # =========================================================================
    # BEAT 58: Close the Ledger (Friday 11:16 AM)
    # =========================================================================
    move_58 = (
        "Meeting Clara's unshielded eyes cleanly across Bramwell Town Hall at eleven-sixteen "
        "without lifting a hand, twitching a brow, or clinging to a single ounce of control over "
        "Leland Pruitt's tongue, I give her one steady, open nod from the rear rail accepting her "
        "sovereign verdict in front of every witness and broadcast camera in the room. Let her "
        "speak 'Close the ledger' live right now, let Pruitt stand completely free in his own mind "
        "under Isabel's lights, and let Henrik's three-hundred-and-twelve-acre municipal timber "
        "deed speak louder than any vampire trick ever could."
    )
    beat_58 = {
        "turn_metadata": {
            "beat_id": 58,
            "scene_title": "Close the Ledger",
            "location_id": "loc_bramwell_town_hall",
            "in_world_timestamp": "2026-11-06T11:16:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 11:16 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8m from 2026-11-06T11:08:00Z to 2026-11-06T11:16:00Z (Friday morning Town Hall climax); continuous inside Bramwell Town Hall.",
            "why_cut_here": "Executes the defining moral, relational, and rule-engine climax of Season 1: Clara speaks 'Close the ledger' live into the microphone, instantly expiring trg_pruitt_escrow_candor_rider mid-sentence; Pruitt blinks completely free yet voluntarily hands over his Schedule C binder anyway out of pure human self-preservation; and Clara places Halvorsen Manor's 312 timber acres into an irrevocable municipal waterworks & school endowment trust, shattering Caldwell's leverage permanently at a real material cost.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to end Damian's compulsion cleanly on live television, prove zero Clause Four breach occurred inside Bramwell County, and permanently free her town from Richmond debt; Leland Pruitt wants federal cooperation credit now that his words are already on air; Caldwell wants anything left to cling to.",
                    "what_if_they_fail": "If Pruitt recants the second his mind clears, Caldwell gains appellate cover; if the town still fears Monday's payroll freeze, chaos lingers.",
                    "why_now": "Magistrate Fletcher is standing in row one deciding whether Clause Four was broken while two regional television feeds roll live.",
                },
                "value_charge_flip": "sovereignty_and_truth: coerced_leverage -> voluntary_human_truth_and_restitution",
                "active_opposition_and_clock": "Magistrate Fletcher auditing Clause Four live; Caldwell demanding proof; Virginia State Police en route to Town Hall doors.",
                "someone_behaves_badly": "Free of compulsion in the exact second Clara speaks 'Close the ledger', Leland Pruitt shoots Damian one venomous, razor-lucid glare across the aisle for cornering him past the county stone, before dryly handing his calfskin binder to Martin Galloway anyway because he is far too smart to lie on live television after Cayman Trust 884-B already aired.",
            },
            "core_problem": "Damian's County-Line compulsion opened the door, yet only ending it voluntarily in daylight and paying 1864's real 312-acre material debt can turn a clever trick into honest, enduring justice.",
            "pressure_and_dilemma": "Speaking 'Close the ledger' frees Leland Pruitt completely while cameras are rolling, risking a sudden recantation, AND deeding 312 Halvorsen timber acres irrevocably to Bramwell Crossing strips the estate of its ancestral fortune permanently.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara commands the entire Town Hall completely unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan confirms State Police troopers just pulled up outside the oak steps with a felony conspiracy warrant.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "SOVEREIGN KILLSWITCH FIRED: Clara speaks 'Close the ledger' live into the microphone, exercising her exact veto power over Damian's compulsion while Damian honors it without resistance.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Caldwell's attempt to link Penn's oath to Pruitt collapses once Pruitt hands over the physical ledger voluntarily after release.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clause Four holds spotless: zero compulsion inside Bramwell County limits, verified by Pruitt's own lucid, uncompelled handover of Schedule C.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "FULFILLED IN DAYLIGHT: Clara lays the signed irrevocable deed transferring all 312 Mill Creek timber acres into Bramwell Crossing's Municipal Waterworks & School Endowment Trust.",
                },
                {
                    "trigger_id": "trg_pruitt_escrow_candor_rider",
                    "status": "expired_explicitly",
                    "targets": ["npc_leland_pruitt"],
                    "interaction_or_collision": "SUSPENDED & EXPIRED LIVE BY KILLSWITCH: Clara speaks 'Close the ledger', instantly releasing Leland Pruitt's mind cleanly on regional television.",
                },
            ],
            "who_knows_what": {
                "npc_leland_pruitt": {
                    "knows": [
                        "The sudden compelling urgency vanished cleanly the exact second Clara Reid said 'Close the ledger', leaving his mind 100% clear with every memory of the County-Line Tavern booth intact",
                        "Cayman Trust 884-B and Caldwell's beneficial ownership already broadcast across regional Virginia television, so recanting now would only add perjury to wire fraud",
                    ],
                    "falsely_believes": [
                        "Damian Halvorsen somehow arranged a weird psychological trigger in that tavern booth that Clara just switched off"
                    ],
                    "hides": [
                        "Bitter grudging respect mixed with ice-cold determination to lock in first-mover federal witness immunity right now"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian's eyes"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Speaking 'Close the ledger' released Leland Pruitt cleanly on live camera, and Pruitt STILL handed Schedule C straight to Martin Galloway out of pure uncompelled human self-interest",
                        "Deeding the 312 Mill Creek timber acres irrevocably to Bramwell Crossing's waterworks and school endowment settles Evelyn Reid's 1864 sacrifice forever",
                    ],
                    "falsely_believes": [
                        "None; she feels the exact cost and exact clarity of the moment"
                    ],
                    "hides": [
                        "Deep quiet warmth seeing Damian nod openly from the back aisle without fighting her authority for a single second"
                    ],
                    "must_not_know": [
                        "Caldwell's arrest is about to trigger an automated thirty-day Chesapeake Preservation Registry audit"
                    ],
                },
                "npc_catherine_caldwell": {
                    "knows": [
                        "Pruitt just paused, spoke with razor-calm uncoerced clarity, and voluntarily handed her signed Schedule C binder straight to Martin Galloway on live television",
                        "Her Clause Four coercion play just collapsed in front of Magistrate Fletcher while Deputy Harlan opened the doors for Virginia State Police",
                    ],
                    "falsely_believes": [
                        "Her northern Charter Registry creditors will still strip Halvorsen Manor within thirty days once her arrest triggers their automated audit"
                    ],
                    "hides": [
                        "Cold venomous resolve saving one parting truth for Damian and Galloway inside the courthouse"
                    ],
                    "must_not_know": [
                        "Henrik and Damian just gave up 312 acres willingly without looking back"
                    ],
                },
            },
            "cause_and_effect": "Beat 57 (Pruitt detonated Schedule C live and Caldwell demanded immediate Clause Four forfeiture) -> Because Clara speaks 'Close the ledger' into the microphone expiring trg_pruitt_escrow_candor_rider immediately, Pruitt voluntarily hands Schedule C to Galloway anyway on clear human calculation, and Clara deeds all 312 Halvorsen timber acres irrevocably to Bramwell Crossing's waterworks & school endowment -> Caldwell's Clause Four trap and $40M hostage squeeze both collapse permanently as Virginia State Police arrive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_leland_pruitt",
                    "obvious_cliche_reaction": "Faint dramatically or apologize tearfully to Bramwell Crossing.",
                    "original_chosen_reaction": "Stop dead mid-syllable when Clara says 'Close the ledger', blink once with razor Wall Street clarity, shoot Damian one icy knowing glare across the aisle, and dryly slide the leather Schedule C binder across to Martin Galloway because a smart banker always claims the first federal plea chair.",
                    "new_light_reframe": "Proves free human agency survives the end of compulsion and completely demolishes Caldwell's Clause Four objection in front of Magistrate Fletcher.",
                    "voice_fingerprint_check": "Ice-dry Richmond corporate pragmatism.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Give a melodramatic speech defending Damian's noble heart.",
                    "original_chosen_reaction": "Speak three quiet, unmistakable words into the oak mic, let Pruitt prove his own free choice on live camera, and then lay the signed 312-acre municipal endowment deed flat on Mayor Odom's table with crisp archival dignity.",
                    "new_light_reframe": "Cements Clara as the true moral center and lawful custodian of Bramwell Crossing.",
                    "voice_fingerprint_check": "Measured, unadorned Virginia archival authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unexpected, deep exhale of pure relief as the invisible thread to Leland Pruitt's mind snaps cleanly away at Clara's voice and truth stands up on its own two feet.",
                    "whole_life_pressure": "Giving away 312 acres of prime Blue Ridge timber permanently shrinks the Halvorsen estate to the stone manor and creek house, yet feels lighter than a century of hoarding.",
                    "sensory_perceptions": {
                        "sight": "Pruitt stopping cleanly mid-word, glaring straight down the aisle with sharp lucid eyes, and sliding his leather binder to Galloway while Mayor Odom unfolds the 312-acre endowment deed.",
                        "hearing": "Clara's three calm words ringing through brass speakers, followed by startled silence and then thunderous applause from the teachers' pews.",
                        "touch_and_kinesthetics": "Henrik's uninjured right hand resting briefly once on his shoulder beside the rear rail.",
                        "smell": "Oak, wool, and cold fresh air rushing in as Harlan opens the front doors for State Police.",
                        "taste": "Clean daylight.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid's iron-gall ink in the cornerstone mortar: 'Three hundred and twelve acres bought clean ground; see they earn it.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, unarmored steadiness",
                        "hidden_underlying_emotion": "Fierce, humbled pride watching Clara hold every room in Bramwell Crossing by pure character and free will",
                    },
                    "needs": [
                        "Follow Magistrate Fletcher, Galloway, and Clara straight across the square to the Courthouse to seal the emergency bond injunction and permanent stewardship order"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total calm sovereign clarity putting every piece of Evelyn Reid's 1864 legacy cleanly into daylight.",
                    "whole_life_pressure": "Two hundred neighbors are watching her face right now; she wants every teacher in row two to sleep easy tonight.",
                    "sensory_perceptions": {
                        "sight": "Damian's steady, open-handed nod from the rear aisle and Mayor Odom's stunned face scanning the notarized 312-acre municipal endowment deed.",
                        "hearing": "Pruitt's crisp voluntary handover to Galloway and the heavy oak doors swinging open behind Harlan.",
                        "touch_and_kinesthetics": "Heavy vellum endowment deed resting crisp under her palms before she slides it across to Mayor Odom.",
                        "smell": "Fresh parchment ink and old oak.",
                        "taste": "Pure clear air.",
                    },
                    "triggered_memories": [
                        "Sitting in Halvorsen Manor's library five nights ago promising Damian that 'Close the ledger' was never decorative."
                    ],
                    "emotions": {
                        "surface_emotion": "Luminous civic dignity",
                        "hidden_underlying_emotion": "Deep gratitude that Damian met her eyes and let go without fighting her by an inch",
                    },
                    "needs": ["End Pruitt's compulsion live, deliver the 312-acre municipal endowment deed, and move straight to the Courthouse to seal the injunction"],
                    "intentions": "Speak 'Close the ledger' cleanly, watch Pruitt act freely, and hand Mayor Odom the signed 312-acre Bramwell Waterworks & School Endowment deed.",
                    "internal_monologue": "Look at Damian back by the rail: he did not flinch once. Close the ledger, let Leland Pruitt choose on his own two feet, and hand Bramwell Crossing back Evelyn Reid's three hundred and twelve acres in broad daylight.",
                },
                {
                    "character_id": "npc_leland_pruitt",
                    "entity_type": "human",
                    "unconscious_effects": "trg_pruitt_escrow_candor_rider dissolving cleanly in half a second, restoring 100% unprompted Wall Street calculation.",
                    "whole_life_pressure": "Every major Richmond prosecutor and Virginia bank regulator just heard Cayman Trust 884-B live on air.",
                    "sensory_perceptions": {
                        "sight": "Clara's steady gaze at the microphone, Damian's cool stillness at the rear rail, and two Virginia State Troopers walking down the aisle.",
                        "hearing": "Dead silence across the packed oak hall waiting to see whether he recants.",
                        "touch_and_kinesthetics": "Warm leather folio sliding smoothly across oak into Galloway's gloved fingers.",
                        "smell": "Dust and winter air from the open doors.",
                        "taste": "Bitter awe and razor pragmatism.",
                    },
                    "triggered_memories": [
                        "His senior compliance partner saying once: 'Once the wire number hits airwaves, the first man to hand over the binder sleeps in his own bed.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, bitter executive poise",
                        "hidden_underlying_emotion": "Chilled shock realizing whatever happened at the County-Line Tavern just turned off on three words, instantly overridden by survival math",
                    },
                    "needs": ["Hand over Schedule C voluntarily on live camera to lock in state's witness cooperation"],
                    "intentions": "Stop cleanly, hand his binder to Galloway in plain view of Magistrate Fletcher, and request his Richmond compliance counsel.",
                    "internal_monologue": "Three words from an archivist and the strange pressure behind my sternum vanished cold. Whatever Halvorsen did across that tavern table six-tenths of a mile east of the county line was terrifying, yet Cayman Trust eight-eight-four-B is already on statewide television. Hand Galloway the binder voluntarily and save my own skin.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Icy defensive composure sealing around the total collapse of her Piedmont Heritage campaign.",
                    "whole_life_pressure": "Virginia State Police troopers just stepped smoothly inside the oak doors beside Deputy Harlan.",
                    "sensory_perceptions": {
                        "sight": "Pruitt handing her signed Schedule C binder straight to Martin Galloway without a single tremor, and Mayor Odom waving the 312-acre timber deed.",
                        "hearing": "Teachers applauding as Magistrate Fletcher shakes his head coldly at her Clause Four motion.",
                        "touch_and_kinesthetics": "Cold brass lectern slipping beneath her fingertips as she straightens her wool cuffs.",
                        "smell": "Cold November air pouring through the open doors.",
                        "taste": "Ash and calculation.",
                    },
                    "triggered_memories": [
                        "Signing the Chesapeake Preservation Registry's reciprocal creditor covenant in Baltimore three years ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Marble appellate frost",
                        "hidden_underlying_emotion": "Cold venom knowing her felony arrest automatically notifies Eleanor Marsh's Chesapeake Registry within twenty-four hours",
                    },
                    "needs": ["Preserve total composure in front of regional cameras and save her parting blade for the Courthouse"],
                    "intentions": "Refuse to beg or flinch as Magistrate Fletcher orders the hearing reconvened at the Courthouse immediately.",
                    "internal_monologue": "Pruitt handed over the whole binder voluntarily with a clear head, and they just gave away three hundred and twelve acres to buy the town's applause. Fine. Cuff me in front of your cameras, Galloway. You have no idea what automated notice my felony booking just triggered in Baltimore.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. BRAMWELL TOWN HALL - CONTINUOUS\n\n"
                "Silence clamps across the oak hall. CLARA rests her unshielded fingers gently on the brass citizen microphone, meeting Damian's calm, open nod from the rear rail.\n\n"
                "CLARA\n"
                "Close the ledger. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_pruitt_escrow_candor_rider",
                    100,
                    {
                        "activation_status": "active -> expired",
                        "intensity_level": "suspended_and_closed_live_by_clara_killswitch",
                    },
                    "Clara speaks 'Close the ledger' live into the Town Hall microphone under trg_hearth_threshold_covenant, instantly suspending and permanently closing trg_pruitt_escrow_candor_rider",
                    trigger_id="trg_pruitt_escrow_candor_rider",
                )
                + "\n\n"
                "LELAND PRUITT stops dead mid-syllable. He blinks once, razor-sharp, shoots Damian one icy, wholly lucid glare down the center aisle, then glances squarely at ISABEL's glowing red camera lens and closes his calfskin binder.\n\n"
                "LELAND PRUITT\n"
                "Well. Remarkable timing, Miss Reid. Magistrate Fletcher, let the live record show my head is crystal clear, nobody inside Bramwell County ever coerced my signature, and Cayman Trust eight-eight-four-B is already broadcast across central Virginia. I am far too old and far too fond of my own bed to perjure myself on live television once wire numbers hit the air. I am handing Schedule C straight to Investigator Galloway voluntarily right now in exchange for first-mover federal witness consideration. Call my Richmond counsel. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_leland_pruitt",
                    75,
                    {
                        "location": "bramwell_town_hall",
                        "emotional": "clinical_televised_disclosure -> lucid_voluntary_states_witness",
                    },
                    "Completely free of compulsion after Clara's killswitch, Leland Pruitt voluntarily turns over Schedule C to Martin Galloway out of pure human self-preservation",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY accepts the heavy leather binder cleanly with gloved hands as CATHERINE CALDWELL goes stone-still behind the lectern. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_catherine_caldwell",
                    75,
                    {
                        "location": "bramwell_town_hall",
                        "emotional": "icy_public_command -> shattered_marble_defiance",
                    },
                    "Pruitt's lucid voluntary handover destroys Caldwell's Clause Four counterstrike live on regional television",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Every signature on Schedule C is ink-original, Magistrate Fletcher, matching the nine-zero-four Cayman wire pulled off Ray Dillard's crew last night, and delivered freely in plain sight of two hundred citizens and two regional broadcast feeds.\n\n"
                "CLARA\n"
                "(sliding a thick wax-notarized deed cleanly onto Mayor Odom's oak desk)\n"
                "And so Bramwell Crossing never again sits hostage to a Richmond bond shark, Genevieve, Halvorsen Manor hereby deeds all three hundred and twelve Mill Creek timber acres irrevocably into the Bramwell Municipal Waterworks and School Endowment Trust. Evelyn Reid paid that acreage in eighteen sixty-four to buy honest shelter; today the Halvorsens pay it back in full daylight with zero strings attached. "
                + sc(
                    "W",
                    "object",
                    "obj_312_acre_municipal_endowment_deed",
                    100,
                    {
                        "ownership_possession": "bramwell_municipal_endowment_trust",
                        "spatial_location": "bramwell_town_hall_mayor_desk",
                        "physical_condition": "notarized_irrevocable_312_acre_transfer",
                    },
                    "Clara delivers Henrik and Damian's irrevocable deed transferring all 312 Mill Creek timber acres to Bramwell Crossing's municipal waterworks and school endowment",
                )
                + "\n\n"
                "MAYOR ODOM scans the notarized seal, exhales sharply, and lifts the deed high as Bramwell's teachers erupt into stunned applause. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_mayor_odom",
                    75,
                    {
                        "location": "bramwell_town_hall",
                        "emotional": "unsettled_doubt_about_pruitt -> fierce_civic_vindication",
                    },
                    "Mayor Odom breaks permanently with Piedmont Heritage and accepts the 312-acre municipal endowment securing Monday's payroll",
                )
                + "\n\n"
                "MAYOR ODOM\n"
                "Three hundred and twelve watershed acres notarized outright to Bramwell's schools and water plant! Take your waiver back to Richmond, Miss Caldwell, because this town just bought its own future clean!\n\n"
                "MAGISTRATE FLETCHER\n"
                "Your Clause Four objection fails flat, Miss Caldwell. Not one witness here was coerced inside Bramwell County, and Mr. Pruitt handed over that binder of his own free will. Deputy Harlan, open those doors for Virginia State Police, and everyone on Docket Forty-Four reconvene inside my Courthouse Hearing Room in fifty minutes sharp!"
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara invoked 'Close the ledger' live on television, expiring trg_pruitt_escrow_candor_rider cleanly; Leland Pruitt voluntarily handed Schedule C to Martin Galloway anyway out of pure uncompelled survival; Clara permanently deeded all 312 Halvorsen timber acres to Bramwell Crossing's municipal endowment; and Magistrate Fletcher reconvened the Courthouse Hearing Room in fifty minutes as Virginia State Police arrive.",
            "prompt": "Fast-forward fifty-four minutes to 12:10 PM inside Bramwell Courthouse Hearing Room as the emergency Virginia injunction freezes Piedmont Heritage's $40M default, Virginia State Police arrest Catherine Caldwell while she delivers one chilling parting warning, Richmond calls about Galloway's badge, and Magistrate Fletcher rules on Harlan's office and the 1864 Sanctuary Charter.",
        },
    }

    # =========================================================================
    # BEAT 59: The Gavel and the Badge (Friday 12:10 PM)
    # =========================================================================
    move_59 = (
        "I fast-forward fifty-four minutes to twelve-ten Friday afternoon inside Bramwell "
        "Courthouse Hearing Room, standing quietly behind the oak spectator bar beside Henrik's "
        "slinged left arm while Clara sits composed at the custodian rail holding Evelyn Reid's "
        "1864 Sanctuary Charter and tarnished brass portrait tin. Watching Deputy Cole Harlan "
        "and two Virginia State Troopers read felony conspiracy and bond-fraud charges to an "
        "immaculate Catherine Caldwell as Martin Galloway answers an urgent phone call from his "
        "Richmond Bureau Director, I meet Caldwell's cold parting stare without a flicker of "
        "triumphal arrogance as Magistrate Fletcher lifts his brass gavel."
    )
    beat_59 = {
        "turn_metadata": {
            "beat_id": 59,
            "scene_title": "The Gavel and the Badge",
            "location_id": "loc_courthouse_hearing_room",
            "in_world_timestamp": "2026-11-06T12:10:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 12:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "54 minutes",
            "calendar_check": "Advances monotonically +54m from 2026-11-06T11:16:00Z to 2026-11-06T12:10:00Z (Friday noon); relocates from Bramwell Town Hall to Bramwell Courthouse Hearing Room.",
            "why_cut_here": "Delivers Season 1's definitive legal and institutional verdict with permanent costs and zero cheap resets: Piedmont Heritage's $40M default is enjoined by emergency Virginia SCC order, Caldwell is cuffed for felony conspiracy while dropping a chilling hint of northern Charter creditors, Galloway refuses to sweep Richmond's retaliatory suspension under the rug (filing an Inspector-General complaint that scars his own career), and Deputy Cole Harlan is sworn in as Acting Sheriff of Bramwell County.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Magistrate Fletcher wants lawful civic order restored before 5:00 PM; Richmond's Bureau Director wants Galloway to quietly take his badge back and bury the scandal; Caldwell wants Damian and Galloway to know her arrest just woke something older in Baltimore.",
                    "what_if_they_fail": "If Galloway stays silent to save his promotion, Richmond buries Caldwell's inside allies; if Caldwell's warning goes unheard, Bramwell Crossing gets blindsided next month.",
                    "why_now": "12:10 PM emergency injunction docket; four hours and fifty minutes left until the 5:00 PM statutory cutoff.",
                },
                "value_charge_flip": "institutional_rot: entrenched -> prosecuted_at_permanent_personal_cost",
                "active_opposition_and_clock": "4h 50m to Friday 5:00 PM final statutory deed stamp; Caldwell warning of an automated northern audit triggered by her felony booking.",
                "someone_behaves_badly": "Stepping past Damian in steel handcuffs with immaculate posture, Catherine Caldwell smiles thinly and murmurs that Piedmont Heritage was only the Richmond brokerage arm, and her felony booking just tripped an automated thirty-day Continental Audit from the Chesapeake Registry over the missing fourth 1864 seal.",
            },
            "core_problem": "Toppling Catherine Caldwell and saving Bramwell Crossing's waterworks closes Season 1's immediate siege cleanly, yet honest institutional cleanup leaves real scars on Galloway's career and exposes an older creditor syndicate watching from north of Virginia.",
            "pressure_and_dilemma": "Galloway can either quietly accept his restored badge and protect his Richmond pension track, or file a formal Inspector-General complaint exposing the bureau chiefs who pulled his marshals for Caldwell; he chooses the harder road.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Caldwell leaves in cuffs still wearing vervain; Sheriff Martha sits indicted across the hall; Clara holds custody completely unshielded.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is sworn in as Acting Sheriff of Bramwell County following Martha's permanent indictment, rendering Martha's old command condition obsolete ahead of 5:00 PM formal retirement.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian and Henrik stand cleanly behind the bar with zero coercion exercised.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Clerk Hollis confirms Arthur Penn's counsel just surrendered Penn's municipal seat and signed formal state indictment intake under court jurisdiction ahead of 5:00 PM.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Fletcher enters permanent Reid-line custody pending Clerk Hollis's 5:00 PM statutory stamp, cementing zero county-seal compulsion as permanent county law.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Scheduled to conclude cleanly upon Clerk Hollis's 5:00 PM permanent deed and timber-endowment recording.",
                },
            ],
            "who_knows_what": {
                "npc_catherine_caldwell": {
                    "knows": [
                        "She is under felony Virginia indictment for conspiracy to commit armed assault and municipal bond fraud, with Piedmont Heritage's $40M acceleration stayed by emergency SCC order",
                        "Her felony arrest automatically notifies the Chesapeake Preservation Registry in Baltimore, triggering a 30-day audit over the missing fourth 1864 Halvorsen seal",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh's northern registry will finish what Richmond could not"
                    ],
                    "hides": [
                        "Quiet cold satisfaction watching Henrik's gaze sharpen at the phrase 'missing fourth seal'"
                    ],
                    "must_not_know": [
                        "Galloway already bagged a scorched red-vervain pellet for state botanical forensics"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "His Richmond Bureau Director just reinstated his state badge effective immediately after seeing Isabel's broadcast",
                        "Filing a formal Inspector-General complaint against the director who pulled his marshals and badge last night permanently caps his Richmond career advancement, yet he is filing it anyway",
                    ],
                    "falsely_believes": [
                        "Caldwell's parting remark about a northern registry might be half bluff until his office checks the fax wire tomorrow"
                    ],
                    "hides": [
                        "Deep quiet pride seeing Cole Harlan sworn in as Acting Sheriff of Bramwell County"
                    ],
                    "must_not_know": [
                        "Damian planted trg_pruitt_escrow_candor_rider six-tenths of a mile east of the county line"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Magistrate Fletcher just swore him in as Acting Sheriff of Bramwell County following Sheriff Martha's formal felony indictment and removal from office",
                        "Arthur Penn resigned every county post this morning to negotiate a criminal plea",
                    ],
                    "falsely_believes": [
                        "His steady conscience through this entire week came strictly from his own academy oath"
                    ],
                    "hides": [
                        "Humbled weight feeling the county sheriff's star pinned over his breast pocket"
                    ],
                    "must_not_know": [
                        "Damian ever touched his mind on Gala night"
                    ],
                },
            },
            "cause_and_effect": "Beat 58 (Clara closed Pruitt's ledger live, Pruitt handed over Schedule C voluntarily, and the 312 timber acres secured the town) -> Because emergency state injunctions stay the $40M default, State Police arrest Caldwell, Harlan becomes Acting Sheriff, and Galloway files an IG complaint upon badge reinstatement -> Season 1's civic plot settles with permanent institutional accountability and scars while Caldwell plants the first shadow of the northern 1864 Registry.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Accept a shiny promotion and forget Richmond ever suspended him.",
                    "original_chosen_reaction": "Take his badge reinstatement coolly into his cell phone, then tell his Bureau Director flatly in front of the whole courtroom that his formal Inspector-General whistle-blower complaint lands on the Governor's desk by three PM, accepting permanent county-line exile gladly.",
                    "new_light_reframe": "Honors real institutional costs and elevates Galloway's integrity to HBO Wire-level stature.",
                    "voice_fingerprint_check": "Bone-dry, incorruptible Virginia civil servant steel.",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "obvious_cliche_reaction": "Swear melodramatic revenge while thrashing in handcuffs.",
                    "original_chosen_reaction": "Hold her chin immaculate in steel bracelets, pause one second beside the oak rail, and drop a single surgical phrase about the Chesapeake Preservation Registry and the fourth 1864 seal that makes Henrik go still.",
                    "new_light_reframe": "Gives Season 1's villain a chilling, dignified exit that opens Season 2 naturally.",
                    "voice_fingerprint_check": "Silk-smooth appellate venom.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp recognition flickering past relief when Caldwell mentions a fourth 1864 seal and Henrik stiffens half an inch beside him.",
                    "whole_life_pressure": "Four hours and fifty minutes left until Clerk Hollis stamps the 5:00 PM permanent stewardship order and closes Season 1's clock completely.",
                    "sensory_perceptions": {
                        "sight": "Steel handcuffs gleaming against Catherine Caldwell's charcoal cashmere cuffs, Cole Harlan raising his right hand under Fletcher's gavel, and Martin Galloway snapping his phone shut with dry iron calm.",
                        "hearing": "The clean bang of Fletcher's gavel staying the $40M municipal default and Caldwell's low murmur beside the spectator rail.",
                        "touch_and_kinesthetics": "Warm oak paneling beneath his sleeve and Henrik's quiet stillness at his elbow.",
                        "smell": "Mahogany polish, ink, and winter sunlight streaming through tall courthouse windows.",
                        "taste": "Crisp, sober victory tinged with winter warning.",
                    },
                    "triggered_memories": [
                        "December 1864, watching a wax-sealed packet leave Bramwell Crossing on the northbound Baltimore mail coach without ever learning who signed for it."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, measured attentiveness",
                        "hidden_underlying_emotion": "Genuine admiration for Galloway's principled stand mixed with quiet alertness over Caldwell's parting words",
                    },
                    "needs": [
                        "See the 5:00 PM statutory stamp recorded cleanly and make sure every last Season 1 compulsion thread in Bramwell Crossing is retired cleanly"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_catherine_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Cold aristocratic poise refusing to hand Bramwell Crossing a single moment of humiliation.",
                    "whole_life_pressure": "State Police transport van waiting on the east curb right beneath regional news cameras.",
                    "sensory_perceptions": {
                        "sight": "Henrik's pale stillness behind the oak rail when she names the fourth seal.",
                        "hearing": "Magistrate Fletcher entering the emergency SCC bond stay into permanent county records.",
                        "touch_and_kinesthetics": "Cold steel links resting tidy over charcoal wool cuffs.",
                        "smell": "Courthouse varnish and leather holsters.",
                        "taste": "Cold patience.",
                    },
                    "triggered_memories": [
                        "Eleanor Marsh telling her in a Baltimore boardroom never to sign a Heritage bond without an automated arrest-audit clause."
                    ],
                    "emotions": {
                        "surface_emotion": "Immaculate icy amusement",
                        "hidden_underlying_emotion": "Bitter fury eased only by knowing her arrest just unlocked a far bigger door",
                    },
                    "needs": ["Plant the Chesapeake warning cleanly in Damian and Henrik's ears before walking out to the cruiser"],
                    "intentions": "Deliver her surgical parting warning without raising her voice and walk out head high.",
                    "internal_monologue": "Look at Henrik's eyes when I say the fourth seal. Good. Enjoy your three-hundred-acre applause today, Mr. Halvorsen. Eleanor Marsh does not negotiate with small-town archivists.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Iron self-respect rejecting a cynical Richmond cover-up even at the price of his own promotion track.",
                    "whole_life_pressure": "Filing an Inspector-General whistle-blower report against his own division director guarantees he stays exiled to rural mountain circuit duty for the rest of his career.",
                    "sensory_perceptions": {
                        "sight": "His brass state shield resting back in his palm and Cole Harlan straightening his crisp uniform collar.",
                        "hearing": "His Bureau Director sputtering through the phone speaker before he ends the call cleanly.",
                        "touch_and_kinesthetics": "Heavy familiar brass badge sliding back onto his leather belt clip.",
                        "smell": "Paper, oak, and faint coffee.",
                        "taste": "Clean conscience.",
                    },
                    "triggered_memories": [
                        "His father saying a badge only weighs what you are willing to lose to keep it honest."
                    ],
                    "emotions": {
                        "surface_emotion": "Bone-dry composure",
                        "hidden_underlying_emotion": "Quiet satisfaction knowing he can look Clara Reid and Cole Harlan in the eye without flinching",
                    },
                    "needs": ["Confirm the emergency bond injunction, accept Harlan's swearing-in, and file his IG report before 5:00 PM"],
                    "intentions": "Deliver his blunt line to Richmond on speaker, congratulate Acting Sheriff Harlan, and note Caldwell's Baltimore remark carefully in his notebook.",
                    "internal_monologue": "Sorry, Director, you do not pull my marshals for a Richmond donor at midnight and hand me a quiet apology after lunch. File the IG complaint, take the rural exile, and watch whatever Eleanor Marsh sends south next.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast civic duty rising cleanly into lawful command as Sheriff Martha's old regime ends permanently.",
                    "whole_life_pressure": "Running an entire county sheriff's office with two deputies short after Martha's arrest and Dillard's indictment.",
                    "sensory_perceptions": {
                        "sight": "Magistrate Fletcher holding out the Bible and Clara smiling warmly from the custodian table.",
                        "hearing": "The crisp click of Catherine Caldwell's handcuffs heading down the corridor.",
                        "touch_and_kinesthetics": "Cold brass Acting Sheriff star pinning neatly onto wool above his heart.",
                        "smell": "Floor polish and brisk November noon sun.",
                        "taste": "Steady pride.",
                    },
                    "triggered_memories": [
                        "Swearing his very first deputy oath six years ago believing a badge meant nobody in Bramwell Crossing stood above the logbook."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, steady humility",
                        "hidden_underlying_emotion": "Fierce determination to rebuild trust in Bramwell County's sheriff office from scratch",
                    },
                    "needs": ["Take the Acting Sheriff oath cleanly and coordinate county security through the 5:00 PM statutory stamp"],
                    "intentions": "Swear the oath clearly, confirm Martha and Penn's indictments are logged, and escort Caldwell to State Police transport.",
                    "internal_monologue": "Martha indicted, Penn surrendering his council seat before lunch, and Catherine Caldwell leaving in State Police cuffs. Time to run a clean sheriff's office in Bramwell Crossing.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. COURTHOUSE HEARING ROOM - NOON\n\n"
                "Sunlight pours across oak benches. MAGISTRATE FLETCHER bangs his gavel once as two Virginia State Troopers lead CATHERINE CALDWELL in steel cuffs past the spectator bar where Damian and HENRIK stand still. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_catherine_caldwell",
                    100,
                    {
                        "location": "state_police_felony_custody",
                        "role": "indicted_richmond_litigator_in_custody",
                        "emotional": "shattered_marble_defiance -> chilling_parting_venom",
                    },
                    "Virginia State Police arrest Catherine Caldwell on felony conspiracy and bond fraud while emergency state injunctions stay the $40M default",
                )
                + "\n\n"
                "MAGISTRATE FLETCHER\n"
                "Under emergency order of the Virginia State Corporation Commission and Attorney General, Piedmont Heritage's forty-million-dollar municipal default notice is permanently stayed pending federal receivership audit. Bramwell Crossing's waterworks and school payroll clear Monday morning uninterrupted. Furthermore, Arthur Penn's counsel just surrendered his council seat under formal state indictment.\n\n"
                "CATHERINE CALDWELL pauses half a second beside the oak rail, meeting Henrik's quiet gaze and then Damian's with chilling polish.\n\n"
                "CATHERINE CALDWELL\n"
                "Enjoy the applause, gentlemen. Giving away three hundred and twelve timber acres made lovely television. Still, did neither of you wonder who underwrote the northern half of Piedmont Heritage's eighteen sixty-four registry? My felony booking just triggered an automated thirty-day Continental Audit out of Baltimore. Tell Miss Reid to keep her brass tin polished when Eleanor Marsh asks about the missing fourth seal.\n\n"
                "The corridor door clicks shut behind Caldwell. Beside the clerk's rail, INVESTIGATOR GALLOWAY lowers his cell phone calmly and clips his reinstated state shield back onto his belt. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "role": "reinstated_state_investigator_ig_whistleblower",
                        "emotional": "unbendable_principled_stand -> scarred_incorruptible_resolve",
                    },
                    "Richmond reinstates Galloway's badge early after the broadcast, yet Galloway files an IG complaint against his own division director accepting career scars",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "(speaking coolly into the phone before ending the call)\n"
                "Thank you for reinstating my shield twelve hours early, Director. No, I will not drop my written Inspector-General complaint regarding last night's marshal recall. Assign me permanent mountain-circuit exile if you like; my report hits the Governor's desk at three.\n\n"
                "MAGISTRATE FLETCHER\n"
                "Good man, Martin. Deputy Cole Harlan, step forward. With former Sheriff Martha under permanent felony indictment and stripped of county office, I hereby swear you in as Acting Sheriff of Bramwell County. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    75,
                    {
                        "location": "courthouse_hearing_room",
                        "role": "acting_sheriff_bramwell_county",
                        "emotional": "steady_commanding_poise -> humbled_lawful_command",
                    },
                    "Magistrate Fletcher swears Deputy Cole Harlan in as Acting Sheriff of Bramwell County after Martha's permanent indictment",
                )
                + "\n\n"
                "ACTING SHERIFF HARLAN raises his right hand cleanly beside CLARA's custodian table.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "I do solemnly swear to uphold the law of Bramwell County cleanly and on the open record, Your Honor.\n\n"
                "MAGISTRATE FLETCHER\n"
                "And Miss Reid, your forty-eight-hour Clause Four probation stands fully satisfied pending Clerk Hollis's five PM statutory deed stamp. Hold that Sanctuary Charter cleanly, and hold both Halvorsens to zero forced minds inside this county seal forever."
            )
        },
        "player_handoff": {
            "active_dilemma": "Piedmont Heritage's $40M default is stayed, Catherine Caldwell left in State Police cuffs dropping a chilling warning about Eleanor Marsh's automated 30-day Continental Audit over a missing fourth 1864 seal, Galloway reclaimed his badge while filing a career-scarring IG complaint against Richmond, and Cole Harlan was sworn in as Acting Sheriff ahead of the 5:00 PM final statutory stamp.",
            "prompt": "Fast-forward four hours and forty-five minutes to 4:55 PM Friday on Bramwell Courthouse's golden-dusk steps as Clerk Walter Hollis stamps the permanent 5:00 PM Municipal Endowment & Sanctuary Stewardship Decree, every lingering Season 1 compulsion thread expires cleanly, and Isabel arrives with the Friday Extra front page to set her permanent independent terms.",
        },
    }

    # =========================================================================
    # BEAT 60: Five O'Clock Without Strings (Friday 4:55 PM)
    # =========================================================================
    move_60 = (
        "I fast-forward four hours and forty-five minutes to four-fifty-five Friday afternoon on "
        "the cold stone steps outside Bramwell Courthouse as golden dusk hits the clocktower, "
        "standing openly beside Clara and Henrik while County Clerk Walter Hollis stamps the "
        "five o'clock permanent Sanctuary Stewardship Decree and the irrevocable three-hundred-"
        "and-twelve-acre municipal timber endowment deed. Letting every single Season One "
        "compulsion thread dissolve permanently as Sheriff Martha's office, Arthur Penn's seat, "
        "and Magistrate Fletcher's probation close out in full daylight, I turn squarely to face "
        "Isabel as she climbs the granite stairs holding fresh Friday Extra front pages under "
        "her arm, offering zero charm and zero excuses while she lays down her permanent terms."
    )
    beat_60 = {
        "turn_metadata": {
            "beat_id": 60,
            "scene_title": "Five O'Clock Without Strings",
            "location_id": "loc_courthouse_front_steps",
            "in_world_timestamp": "2026-11-06T16:55:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 4:55 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +4h 45m from 2026-11-06T12:10:00Z to 2026-11-06T16:55:00Z (five minutes before the Friday 5:00 PM statutory bond & probation cutoff); outside Bramwell Courthouse steps.",
            "why_cut_here": "Executes Season 1's clean Trigger Ledger Closure at the 5:00 PM statutory cutoff (explicitly expiring trg_evelyn_cornerstone_reid_veto, trg_deputy_vervain_blindspot, trg_penn_ledger_candor_vow, and trg_isabel_silver_cufflink_tell while settling trg_1864_sanctuary_reciprocity_seal into permanent county law) AND delivers Isabel's fiercely independent relational verdict refusing to forgive Beat 4 Creek Tavern while choosing her own journalistic ethics.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clerk Hollis and Clara want the 5:00 PM permanent deed and stewardship order stamped cleanly; Isabel wants Damian to understand with zero illusions why she held the supernatural rumors out of her Friday Extra and why she will never be his friend or ally.",
                    "what_if_they_fail": "If Damian tries to smooth over Beat 4 with charm, Isabel walks away permanently hostile; if any residual compulsion stays alive, Season 1 ends dishonest.",
                    "why_now": "4:55 PM Friday: the 5:00 PM statutory bell is tolling and the Friday Extra just rolled off the Chronicle press.",
                },
                "value_charge_flip": "season_one_compulsions: tangled -> completely_retired_with_honest_scars",
                "active_opposition_and_clock": "5:00 PM statutory deed bell ringing; Isabel's permanent editorial scrutiny replacing Sheriff Martha's corrupt vigilante hunting.",
                "someone_behaves_badly": "Handing Clara a warm congratulatory copy of the Friday Extra, Isabel refuses to shake Damian's hand or soften Beat 4 Creek Tavern by a single syllable, telling him bluntly she killed the gothic parlor gossip strictly to protect her Pulitzer-grade syndicate reporting and Clara's town, and she will keep her press binoculars aimed at Halvorsen Manor's gate forever.",
            },
            "core_problem": "Winning the public fight does not magically erase the ethical cost of Beat 4's Creek Tavern compulsion; real adult reconciliation requires accepting Isabel's permanent unbought scrutiny without resentment.",
            "pressure_and_dilemma": "Damian must stand completely unarmored while every remaining Season 1 psychological shortcut closes permanently and Isabel establishes herself as Bramwell Crossing's permanent sovereign watchdog.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Permanent world physics holds unchanged; Clara stands unshielded by choice as permanent custodian.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "expired_explicitly",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "EXPLICITLY RETIRED: Sheriff Martha is permanently indicted and stripped of office while Cole Harlan stands sworn as Acting Sheriff; the Martha-order condition is structurally dead and Damian releases every residual thread cleanly.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Remains live as their enduring adult boundary; Clara's 'Close the ledger' stands permanent.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "expired_explicitly",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "EXPLICITLY RETIRED: Arthur Penn resigned every county and bank seat under permanent state court-oath indictment; residual ink compulsion permanently dissolved.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "expired_explicitly",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "EXPLICITLY RETIRED: Elevated from suppressed to permanently expired as Isabel affirms sovereign, unbought journalistic authority.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "PERMANENTLY SETTLED: Clerk Hollis stamps the 5:00 PM final decree vesting permanent lawful sanctuary under Clara Reid with zero county-seal compulsion forever.",
                },
                {
                    "trigger_id": "trg_evelyn_cornerstone_reid_veto",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "EXPLICITLY RETIRED ON COMPLETION: Its 48-hour transfer probation and 312-acre timber restitution mandate are fully executed on the 5:00 PM county record.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Her Friday Extra front page ('SYNDICATE FALLS: $40M WATERWORKS DEFAULT BLOCKED; CALDWELL ARRESTED') is already picked up by Richmond and Washington wires",
                        "She deliberately left every unverified rumor about Halvorsen eyes and nineteenth-century longevity out of print on her own editorial authority, not as a favor to Damian",
                    ],
                    "falsely_believes": [
                        "Damian half-expected her to thaw out and thank him for beating Catherine Caldwell"
                    ],
                    "hides": [
                        "Quiet respect for the fact that Damian did not try to charm her or make a single excuse for Creek Tavern"
                    ],
                    "must_not_know": [
                        "Damian just formally dissolved the last suppressed echo of trg_isabel_silver_cufflink_tell"
                    ],
                },
                "npc_clerk_hollis": {
                    "knows": [
                        "The 5:00 PM permanent Sanctuary Stewardship Decree and the 312-acre Bramwell Waterworks & School Endowment Deed are stamped, sealed, and filed permanently in Vault One",
                        "Bramwell Crossing's municipal pension and Monday school payroll are completely secure",
                    ],
                    "falsely_believes": [
                        "This is the quietest, cleanest Friday dusk Bramwell Courthouse has seen in twenty years"
                    ],
                    "hides": [
                        "Real pride shaking Acting Sheriff Cole Harlan's hand on the granite steps"
                    ],
                    "must_not_know": [
                        "Caldwell's arrest just tripped an automated 30-day Chesapeake Registry audit out of Baltimore"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Every temporary Season 1 compulsion thread in Bramwell Crossing (Pruitt, Harlan, Penn, Isabel) is now cleanly expired, and the 312 timber acres belong irrevocably to the town",
                        "Isabel's refusal to forgive Creek Tavern is completely fair and makes her an honest pillar of Bramwell Crossing",
                    ],
                    "falsely_believes": [
                        "None; she feels both the weight and the quiet relief of five o'clock finally ringing clear"
                    ],
                    "hides": [
                        "Desire to go home to Halvorsen Manor's firelit library tonight and finally talk with Damian as two unarmored adults without a single clock ticking"
                    ],
                    "must_not_know": [
                        "What Martin Galloway's state botanical lab is about to find on Henrik's scorched red-vervain pellet tomorrow afternoon"
                    ],
                },
            },
            "cause_and_effect": "Beat 59 (Caldwell cuffed, Harlan sworn Acting Sheriff, and Fletcher cleared probation pending 5:00 PM) -> Because Clerk Hollis stamps the 5:00 PM permanent Sanctuary & 312-Acre Endowment Decree while every lingering Season 1 compulsion retires cleanly and Isabel lays down permanent unbought journalistic boundaries -> Season 1's civic ledger closes cleanly with zero remaining coerced minds in Bramwell Crossing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Smile warmly and say 'I guess you are not so bad after all, Damian.'",
                    "original_chosen_reaction": "Fold her fresh Friday Extra crisp beneath her elbow, congratulate Clara genuinely, and tell Damian flatly that she spiked the gothic gossip strictly to protect her own investigative accuracy and Clara's civic trust, Creek Tavern stays unforgiven, and she will keep her press eye locked on Halvorsen Manor permanently.",
                    "new_light_reframe": "Locks in authentic HBO relational cost: redemption does not buy back every person you wronged.",
                    "voice_fingerprint_check": "Razor-clean newsroom prose with zero unearned warmth.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "obvious_cliche_reaction": "Fade silently into the background as a voiceless prop.",
                    "original_chosen_reaction": "Stamp the final five o'clock county seal with crisp thirty-year pride, hand Clara her certified ribbon copy, and remark dryly that Bramwell Crossing finally owns its own waterworks free of Richmond bankers.",
                    "new_light_reframe": "Honors ordinary townspeople whose civic steadiness made victory possible.",
                    "voice_fingerprint_check": "Warm, exact county-clerk cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet lightness as the final five o'clock courthouse bell rings and not a single compelled mind remains anywhere in Bramwell Crossing.",
                    "whole_life_pressure": "Isabel's unblinking scrutiny stings cleanly in the exact place it ought to sting.",
                    "sensory_perceptions": {
                        "sight": "Red ink drying on Clerk Hollis's five o'clock brass stamp, fresh newsprint headlines snapping in gold dusk wind, and Isabel's dark, uncompromising gaze.",
                        "hearing": "Five slow bronze chimes ringing from Bramwell Courthouse's clocktower and Acting Sheriff Harlan laughing softly with Walter Hollis.",
                        "touch_and_kinesthetics": "Crisp November dusk air across his coat collar and Clara's calm shoulder beside his.",
                        "smell": "Fresh printer's ink, cedar leaves, and cold mountain dusk.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": [
                        "Sitting across from Isabel at Creek Tavern eight nights ago treating her curiosity like a toy."
                    ],
                    "emotions": {
                        "surface_emotion": "Grave, unarguing respect",
                        "hidden_underlying_emotion": "Real relief carrying zero stolen minds in this town anymore, paired with honest acceptance that Isabel's distrust is a debt he earned",
                    },
                    "needs": [
                        "Accept Isabel's terms with dignity and take Clara home to Halvorsen Manor tonight for the honest unarmored conversation they promised each other"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Total unbought journalistic sovereignty as trg_isabel_silver_cufflink_tell dissolves permanently from suppressed to expired.",
                    "whole_life_pressure": "Three Richmond wire editors are already blowing up her voicemail asking for her follow-up feature on Piedmont Heritage's northern underwriters.",
                    "sensory_perceptions": {
                        "sight": "Fresh black ink reading 'SYNDICATE FALLS' across her Friday Extra and Damian standing completely straight without a trace of his Beat 4 smirk.",
                        "hearing": "The courthouse clock striking five across Main Street.",
                        "touch_and_kinesthetics": "Warm fresh newsprint folded neatly beneath her arm.",
                        "smell": "Soy press ink and cold dusk wind.",
                        "taste": "Sharp espresso and earned triumph.",
                    },
                    "triggered_memories": [
                        "Staring across Creek Tavern's walnut bar feeling her own curiosity bent by someone else's eyes."
                    ],
                    "emotions": {
                        "surface_emotion": "Flinty editorial authority",
                        "hidden_underlying_emotion": "Fierce satisfaction owning every single word she prints and every single line she chooses to hold back",
                    },
                    "needs": ["Hand Clara her copy cleanly and set her permanent unbought boundary straight to Damian's face"],
                    "intentions": "Congratulate Clara warmly, tell Damian clearly why she kept supernatural rumors off page one, and make clear Creek Tavern is never forgotten.",
                    "internal_monologue": "Richmond wires are already picking up the Extra, and I did not owe a single paragraph to anyone. Look at him taking it straight on the chin without a slick joke. Good. Still does not buy forgiveness, Halvorsen, and I am keeping my notebook open.",
                },
                {
                    "character_id": "npc_clerk_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Pure thirty-year civic pride watching his town's pension and waterworks stand completely safe at five o'clock.",
                    "whole_life_pressure": "His wife has roast chicken waiting at five-thirty and for once he gets to walk home on time.",
                    "sensory_perceptions": {
                        "sight": "Crisp red 'RECORDED 17:00 PERMANENT' ink drying over Clara's stewardship decree and the 312-acre municipal endowment.",
                        "hearing": "The fifth bronze clocktower chime fading over Main Street.",
                        "touch_and_kinesthetics": "Heavy brass county seal settling snugly back into his leather case.",
                        "smell": "Stamp ink and crisp autumn dusk.",
                        "taste": "Quiet relief.",
                    },
                    "triggered_memories": [
                        "Watching his grandfather help pour the concrete base for Bramwell's original water tower in 1968."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, brisk dignity",
                        "hidden_underlying_emotion": "Deep gratitude that honest small-town recordkeeping actually beat forty million dollars of Richmond arrogance",
                    },
                    "needs": ["Deliver Clara's certified deed copy and head home to dinner"],
                    "intentions": "Stamp the final five o'clock county seal, hand Clara her ribbon copy, and salute Acting Sheriff Harlan cleanly.",
                    "internal_monologue": "Five o'clock stamped and entered. Three hundred and twelve timber acres in permanent town trust, water bonds clear, and my wife's roast chicken is still hot. Best Friday I have logged in thirty years.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded peace watching five o'clock chime with zero remaining coerced minds anywhere in Bramwell Crossing.",
                    "whole_life_pressure": "For the first time in eight days, no court gavel, bond clock, or hunter flare is ticking over her head tonight.",
                    "sensory_perceptions": {
                        "sight": "Golden November light washing across the courthouse columns, Isabel's crisp front-page banner, and Damian standing still beside her taking Isabel's honesty without flinching.",
                        "hearing": "Five slow clocktower chimes and Walter Hollis closing his ledger clasp.",
                        "touch_and_kinesthetics": "Warm linen deed folder resting solid against her wool coat.",
                        "smell": "Fresh ink, cold stone, and dusk woodsmoke.",
                        "taste": "Clean mountain air.",
                    },
                    "triggered_memories": [
                        "Standing on the wet Archive steps eight nights ago thinking Damian Halvorsen was just another reckless aristocrat playing parlor games."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, luminous poise",
                        "hidden_underlying_emotion": "Quiet longing to sit beside Damian in the firelit library tonight and settle the last honest truth between them",
                    },
                    "needs": ["Accept the certified five o'clock deed, honor Isabel's fierce independence, and walk home with Damian and Henrik"],
                    "intentions": "Thank Walter Hollis warmly, embrace Isabel's journalistic independence, and invite Damian home once the steps clear.",
                    "internal_monologue": "Five o'clock. Every stolen string in this county is gone, Evelyn's three hundred and twelve acres belong to Bramwell Crossing forever, and Isabel just told Damian the unvarnished truth to his face. Time to go home and finish our own ledger tonight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. COURTHOUSE FRONT STEPS - DUSK\n\n"
                "Five bronze chimes roll from the clocktower. CLERK WALTER HOLLIS brings his heavy brass seal down cleanly onto the permanent Sanctuary Stewardship Decree and the three-hundred-and-twelve-acre endowment deed, handing CLARA her ribboned copy beside ACTING SHERIFF HARLAN. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_evelyn_cornerstone_reid_veto",
                    100,
                    {
                        "activation_status": "active -> expired",
                        "intensity_level": "fulfilled_into_permanent_county_deed",
                    },
                    "Clerk Hollis stamps the Friday 5:00 PM permanent stewardship and 312-acre timber endowment deed, cleanly completing and retiring trg_evelyn_cornerstone_reid_veto",
                    trigger_id="trg_evelyn_cornerstone_reid_veto",
                )
                + " "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_1864_sanctuary_reciprocity_seal",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "permanent_reid_stewardship_zero_compulsion_seal",
                    },
                    "The 1864 Sanctuary Charter settles into permanent lawful stewardship under Clara Reid with zero county-seal compulsion forever",
                    trigger_id="trg_1864_sanctuary_reciprocity_seal",
                )
                + "\n\n"
                "CLERK HOLLIS\n"
                "Five o'clock stamped, sealed, and archived in Vault One, Clara. Three hundred and twelve timber acres in permanent town trust, waterworks clear, and not one Richmond banker left with a key to Bramwell Crossing. My wife has roast chicken waiting on the stove, and for the first time all week I can walk home knowing every pension check in this county clears Monday morning. Good evening, Acting Sheriff.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Evening, Walter. Former Sheriff Martha's indictment cleared the clerk's blotter ten minutes ago, and Arthur Penn's defense lawyer signed his permanent council resignation under court jurisdiction. Nobody in this county answers to an off-book Council order ever again. Funny thing, too: my head feels clearer on these steps than it has since Saturday night, and I intend to run this office strictly by the book from here out. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    75,
                    {
                        "activation_status": "active -> expired",
                        "intensity_level": "retired_martha_indicted_harlan_sovereign_sheriff",
                    },
                    "With Sheriff Martha permanently removed under felony indictment and Cole Harlan sworn Acting Sheriff, trg_deputy_vervain_blindspot is structurally retired and cleanly expired",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + " "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_penn_ledger_candor_vow",
                    75,
                    {
                        "activation_status": "active -> expired",
                        "intensity_level": "retired_penn_resigned_under_court_indictment",
                    },
                    "With Arthur Penn stripped of every municipal and bank office under permanent court-oath indictment, Damian dissolves the residual ink thread, expiring trg_penn_ledger_candor_vow cleanly",
                    trigger_id="trg_penn_ledger_candor_vow",
                )
                + "\n\n"
                "ISABEL climbs the granite steps carrying fresh copies of the Friday Extra, pressing one warmly into Clara's free hand before stopping squarely in front of Damian. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_isabel_silver_cufflink_tell",
                    75,
                    {
                        "activation_status": "suppressed -> expired",
                        "intensity_level": "permanently_closed_sovereign_press",
                    },
                    "Isabel stands wholly sovereign and uncompelled as trg_isabel_silver_cufflink_tell closes permanently from suppressed to expired",
                    trigger_id="trg_isabel_silver_cufflink_tell",
                )
                + "\n\n"
                "ISABEL\n"
                "'Syndicate Falls: Forty Million Waterworks Default Blocked, Caldwell Arrested.' Richmond and Washington wires already picked up the feed, Clara. You earned every inch of that banner.\n\n"
                "ISABEL shifts her dark, unblinking gaze cleanly onto Damian without extending her hand.\n\n"
                "ISABEL\n"
                "And get one thing crystal clear, Damian. I left every wild courthouse rumor about your eyes out of print strictly because unprovable gothic gossip wrecks real reporting and hurts Clara's town, not as a favor to you. Creek Tavern does not vanish because we beat Catherine Caldwell. We are not friends, I owe you nothing, and I am keeping a live notebook trained on Halvorsen Manor's gate for the rest of my career. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    75,
                    {
                        "location": "courthouse_front_steps",
                        "role": "independent_investigative_journalist",
                        "emotional": "flinty_unbought_autonomy -> permanent_sovereign_watchdog",
                        "social_relational": "unforgiving_independent_press_respects_clara",
                    },
                    "Isabel defines her permanent unbought journalistic independence, choosing what she prints and what she guards while refusing to absolve Creek Tavern",
                )
                + "\n\n"
                "CLARA\n"
                "(warm, quiet respect as Isabel turns briskly back toward Main Street)\n"
                "She is keeping both of us honest, Damian, and she earned that right the hard way. Every last borrowed string in Bramwell Crossing just closed cleanly at five o'clock. Take me back to the library tonight. No more deadlines, no more shields, and one honest conversation left between us."
            )
        },
        "player_handoff": {
            "active_dilemma": "Five o'clock rang clear: Clerk Hollis stamped the permanent Sanctuary Stewardship and 312-acre Municipal Endowment Decree, every single lingering Season 1 compulsion (Pruitt, Harlan, Penn, Isabel) is now permanently expired, Isabel established her unbought sovereign press boundary without absolving Beat 4 Creek Tavern, and Clara asked you to take her home to Halvorsen Manor's library tonight for the honest unarmored reckoning between you.",
            "prompt": "Fast-forward four hours and forty-five minutes to 9:40 PM Friday night inside Halvorsen Manor's quiet firelit library beside the untouched brass vervain locket: meet Clara's unshielded truth about Beat 50's County-Line Tavern and Beat 58's 'Close the ledger' on honest adult terms before the night turns intimate.",
        },
    }

    return [
        (move_57, beat_57),
        (move_58, beat_58),
        (move_59, beat_59),
        (move_60, beat_60),
    ]


def _build_chunk_6_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 61-64 (Unarmored Intimacy & Fade-to-Black, Dawn Reckoning, Season 2 Hooks, Final Curtain Image)."""

    # =========================================================================
    # BEAT 61: Unarmored Truth (Friday 9:40 PM — Consensual Adult Sensual + Fade-to-Black)
    # =========================================================================
    move_61 = (
        "I fast-forward four hours and forty-five minutes to nine-forty Friday night inside "
        "Halvorsen Manor's quiet firelit library, setting my coat aside with Henrik already turned "
        "in upstairs after leaving two neat glasses of bourbon beside the hearth. Stepping up to "
        "the oak reading table where Clara's grandmother's brass vervain locket sits untouched "
        "beside her ribboned permanent stewardship decree, I lay both hands flat and open on the "
        "wood without a single sarcastic joke left in me, telling her quietly that watching her "
        "speak 'Close the ledger' on live television proved she will never let me hide behind "
        "clever shortcuts again, and that choosing her uncompelled mind is worth every acre and "
        "every trick I just left behind."
    )
    beat_61 = {
        "turn_metadata": {
            "beat_id": 61,
            "scene_title": "Unarmored Truth",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-06T21:40:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +4h 45m from 2026-11-06T16:55:00Z to 2026-11-06T21:40:00Z (Friday night after 5:00 PM closure); relocates cleanly to Halvorsen Manor library.",
            "why_cut_here": "Delivers Season 1's honest adult relational reckoning between Damian and unshielded Clara (confronting the chill of Beat 50 and cementing 'Close the ledger' forever) transitioning organically into a deeply earned consensual adult gothic sensual sequence honoring 50% non-graphic soft-erotic prose (kissing, caressing, collarbone/neck warmth, steady breath, chosen restraint) and 50% crisp HBO fade-to-black.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants unvarnished honesty from Damian about whether giving up effortless loopholes and 312 timber acres leaves him restless or truly anchored; Damian wants Clara to know he chose her sovereign mind permanently, not merely for one crisis week.",
                    "what_if_they_fail": "Unspoken fear about Beat 50's County-Line Tavern chill would quietly corrode their trust the next time winter trouble hits.",
                    "why_now": "For the first time since Beat 1, every Season 1 compulsion is retired, the 5:00 PM bell has passed, and the firelit library belongs wholly to them.",
                },
                "value_charge_flip": "relational_vulnerability: bruised_from_county_line -> fully_chosen_adult_intimacy",
                "active_opposition_and_clock": "Quiet hearth pause between Season 1's settled siege and whatever Baltimore/red-vervain winter brings tomorrow.",
                "someone_behaves_badly": "None; Clara tests Damian with clear, unflinching adult candor about Beat 50 before closing the distance herself.",
            },
            "core_problem": "Love built across an extraordinary crisis only endures in ordinary quiet if both adults speak the exact discomfort of Beat 50 aloud rather than painting over it with victory.",
            "pressure_and_dilemma": "Damian must surrender the last illusion that cleverness can substitute for presence, while Clara chooses to stay completely unshielded beside an immortal whose eyes she saw turn a banker inside out yesterday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass vervain locket rests untouched on the oak desk beside the permanent stewardship decree; her blood is completely clear by free choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "MATURED INTO PERMANENT ADULT COVENANT: Both partners affirm 'Close the ledger' stays permanently alive between them with zero resentment and total chosen vulnerability.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Permanent county sanctuary stands sealed on Vault One records; zero compulsion exists anywhere in the house or town.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian honored 'Close the ledger' live on television without flinching, retired every last Season 1 compulsion thread by five o'clock, and surrendered 312 timber acres cleanly",
                        "She is 25, completely unshielded, sovereign custodian of the Sanctuary Charter, and choosing this closeness with her eyes wide open",
                    ],
                    "falsely_believes": [
                        "None; her illusions are gone and her trust is fully informed"
                    ],
                    "hides": [
                        "Deep quiet ache of relief feeling his unhurried restraint hold steady even when she draws his palms straight onto her waist and throat"
                    ],
                    "must_not_know": [
                        "Galloway's state lab forensics report arriving tomorrow afternoon"
                    ],
                },
            },
            "cause_and_effect": "Beat 60 (Five o'clock closed every Season 1 compulsion and Clara invited Damian home for an honest talk) -> Because Clara names the exact chill of Beat 50 aloud and Damian meets her without armor or shortcuts -> She closes the distance freely into unhurried, consensual gothic intimacy that fades cleanly to black toward Saturday dawn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Forget Beat 50 completely and throw herself melodramatically into his arms.",
                    "original_chosen_reaction": "Name the exact chill she felt at the County-Line Tavern first, verify that 'Close the ledger' stays permanent between them, and then initiate warm, deliberate, unhurried physical closeness with clear-eyed adult desire and amused tenderness before the scene cuts cleanly to black.",
                    "new_light_reframe": "Makes the sensual sequence feel earned, adult, deeply romantic, and fully faithful to HBO prestige restraint.",
                    "voice_fingerprint_check": "Warm, direct, incisive Virginia poise softened into hushed intimacy.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century of restless predatory armor finally resting quiet beside the hearth as Clara steps inside his reach wholly uncompelled.",
                    "whole_life_pressure": "Henrik left two neat glasses of bourbon on the mantel and turned in upstairs so the library holds nothing but firelight and quiet rain.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming Clara's dark hair, the untouched brass locket resting beside the ribboned county decree, and the slow, unhurried smile curving her mouth as she steps close.",
                        "hearing": "Soft cedar crackling in the stone fireplace, the quiet brush of knit wool slipping off her shoulder, and her steady calm voice inches from his ear.",
                        "touch_and_kinesthetics": "Warm fingertips tracing the line of his jaw, soft skin along her collarbone beneath his careful mouth, and her pulse beating warm and unhurried against his lips.",
                        "smell": "Woodsmoke, neat single-barrel bourbon, clean lavender soap, and warm rain-cooled skin.",
                        "taste": "Soft warmth on her lips and a faint trace of bourbon.",
                    },
                    "triggered_memories": [
                        "Realizing for the first time in 162 years that being truly known without a single shortcut feels infinitely sharper than ruling a room."
                    ],
                    "emotions": {
                        "surface_emotion": "Unhurried, devoted stillness",
                        "hidden_underlying_emotion": "Quiet awe at the completeness of her unshielded trust",
                    },
                    "needs": [
                        "Meet her candor and her touch with total unhurried presence"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded sovereign desire freed completely from fear or vigilance once she speaks her Beat 50 truth aloud.",
                    "whole_life_pressure": "Zero alarms set for Saturday morning for the first time in eight relentless days.",
                    "sensory_perceptions": {
                        "sight": "Firelight across Damian's dark eyes, completely clear of parlor-trick bravado, and his open hands resting flat on the oak table.",
                        "hearing": "The low murmur of hearth logs settling and the gentle hush of his exhale against her throat.",
                        "touch_and_kinesthetics": "The surprising warmth of his palms sliding smoothly up her waist, his lips brushing slowly from her mouth down the curve of her neck and collarbone, and her own fingers tangling gently at the nape of his collar.",
                        "smell": "Cedar fire, warm wool, bourbon oak, and winter night.",
                        "taste": "Warm bourbon and quiet skin.",
                    },
                    "triggered_memories": [
                        "Closing the brass padlock on the Archive steps eight nights ago thinking she would never let a Halvorsen inside arm's reach."
                    ],
                    "emotions": {
                        "surface_emotion": "Clear-eyed, warm candor",
                        "hidden_underlying_emotion": "Tender, unafraid adult longing choosing closeness completely on her own terms",
                    },
                    "needs": ["Settle Beat 50 honestly and close the distance with Damian unhurriedly in firelight"],
                    "intentions": "Speak her exact adult terms clearly, draw him close by his coat lapels, and welcome the night unarmored.",
                    "internal_monologue": "He did not flinch when I closed the ledger on live television, and he did not reach for a single shortcut tonight. Look at his hands resting open beside my grandmother's locket. Enough clocks, enough fences. Come here, Damian.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Firelight warms tall bookshelves. CLARA sets her ribboned permanent stewardship decree gently beside the untouched brass vervain locket on the oak desk, studying Damian's open palms.\n\n"
                "CLARA\n"
                "I meant what I told you after the County-Line Tavern, Damian. Watching you turn Leland Pruitt inside out in four seconds chilled me straight through, even when it saved two thousand paychecks. I needed to know today whether you would actually stop when I spoke those three words in front of the whole county.\n\n"
                "CLARA steps inside arm's reach, her voice dropping warm and utterly clear.\n\n"
                "CLARA\n"
                "You did not fight me by a millimeter. You stood there with empty hands, watched Henrik give away three hundred and twelve acres of your own family timber, and let five o'clock close every last string in Bramwell Crossing. Tell me honestly: without the loopholes and without the parlor games, are you going to grow bored of an ordinary mortal archivist who keeps 'Close the ledger' live forever? "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    75,
                    {
                        "activation_status": "active",
                        "intensity_level": "matured_permanent_mutual_sovereignty",
                    },
                    "Clara and Damian settle Beat 50's chill openly, maturing trg_hearth_threshold_covenant into a permanent, unarmored adult bond",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + "\n\n"
                "She lifts both warm palms to trace the line of his jaw slowly, smiling softly at his quiet stillness before brushing her lips against his mouth. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "grounded_civic_resolve -> unhurried_sovereign_intimacy",
                        "social_relational": "permanent_unshielded_chosen_partner",
                    },
                    "Clara initiates consensual, unhurried intimacy completely unshielded beside the untouched brass locket",
                )
                + "\n\n"
                "CLARA\n"
                "(murmuring warmly against his lips as his hands settle steadily at her waist)\n"
                "Good. Because I am not reaching for that brass locket upstairs, and I am not setting a single alarm before sunrise.\n\n"
                "Firelight glides over knit wool slipping cleanly off her shoulder. Damian's mouth moves unhurriedly from her lips along the warm curve of her jaw to the hollow above her collarbone, every caress unforced, slow, and held in steady restraint while her fingers curl gently into the dark hair at his nape. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    75,
                    {
                        "location": "halvorsen_manor_library",
                        "emotional": "unarmored_devoted_stillness -> anchored_chosen_belonging",
                    },
                    "Damian meets Clara's unshielded closeness with unhurried restraint and complete chosen presence",
                )
                + "\n\n"
                "CLARA\n"
                "(soft, breathless warmth beside his ear as he draws her gently toward the velvet sofa)\n"
                "Right here, Damian. Slow. No ghosts in this room tonight, no eighteen sixty-four debts, no Richmond deadlines. Just warm firelight, two stubborn adults who finally stopped keeping score, and all the hours left until morning.\n\n"
                "Her lips find his again, unhurried and warm, skin glowing softly in amber hearthlight as his palm curves gently beneath her throat and holds her close.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "After settling the exact chill of Beat 50 openly beside the untouched brass locket, Clara and Damian met in unhurried, consensual firelit intimacy before a crisp HBO fade-to-black.",
            "prompt": "Fast-forward ten hours and thirty-five minutes across the fade-to-black to 8:15 AM Saturday dawn on Halvorsen Manor's sunlit cedar porch as Clara brings out fresh coffee unshielded and Henrik steps onto the boards with his stitched shoulder in a neat canvas sling holding carpenter's plans for the manor's west portico.",
        },
    }

    # =========================================================================
    # BEAT 62: The Morning Without a Clock (Saturday 8:15 AM)
    # =========================================================================
    move_62 = (
        "I fast-forward ten hours and thirty-five minutes across the fade-to-black to eight-fifteen "
        "Saturday morning on Halvorsen Manor's frost-cleared cedar porch, leaning comfortably beside "
        "Clara in bright November sunlight as she hands me a steaming stoneware mug of real dark "
        "coffee in a soft cream cardigan with zero vervain locket at her throat. Watching Henrik "
        "step out through the French doors with his scarred left shoulder resting in a neat canvas "
        "sling and a rolled set of cedar portico blueprints tucked under his good arm, I raise my "
        "mug toward my brother with dry, unfeigned warmth and ask whether rebuilding a hundred-"
        "and-sixty-year-old porch rail counts as his idea of retirement now that the timber acres "
        "belong to Bramwell Crossing."
    )
    beat_62 = {
        "turn_metadata": {
            "beat_id": 62,
            "scene_title": "The Morning Without a Clock",
            "location_id": "loc_halvorsen_manor_porch",
            "in_world_timestamp": "2026-11-07T08:15:00Z",
            "in_world_day_label": "Saturday, Nov 07, 2026 | 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 35 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +10h 35m across the Beat 61 fade-to-black from Friday 2026-11-06T21:40:00Z to Saturday 2026-11-07T08:15:00Z (Saturday morning aftermath); relocates to Halvorsen Manor front porch.",
            "why_cut_here": "Pays off the HBO fade-to-black directly into an earned dawn reckoning: shows Henrik's permanent visible siege scar in a canvas sling alongside his Beat 1 whole-life-pressure callback (rebuilding the rotting west portico!), seals Damian's irreversible thematic turn from reckless compulsion to grounded craft and chosen sanctuary belonging, and receives Martin Galloway's crisp Saturday summons to the Founders' Archive.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian, Clara, and Henrik want to taste one honest Saturday morning built on chosen craft, brotherhood, and belonging after surrendering the 312 timber acres; Martin Galloway wants them down at the Archive at 2:30 PM because Richmond forensics and Baltimore just answered back.",
                    "what_if_they_fail": "Complacency after Season 1's victory would leave them blind to whoever supplied frost-hardy red vervain.",
                    "why_now": "Saturday 8:15 AM: first morning in nine days without a ticking Season 1 deadline, interrupted cleanly by Galloway's afternoon summons.",
                },
                "value_charge_flip": "morning_peace: earned_and_warm -> quietly_summoned_to_winter_truth",
                "active_opposition_and_clock": "Martin Galloway requesting a 2:30 PM Archive briefing with Isabel and Acting Sheriff Harlan over two new forensic/registry files.",
                "someone_behaves_badly": "Henrik deadpan teases Damian that since they gave away 312 acres of timber, Damian gets to haul his own white-oak beams up the west portico steps starting Monday morning.",
            },
            "core_problem": "After 162 years of running either toward hollow distraction or guilty isolation, both Halvorsen brothers finally discover how much steadier real morning work, honest love, and civic belonging feel.",
            "pressure_and_dilemma": "Even earned peace in Bramwell Crossing carries permanent scars (Henrik's silver-vervain sling, the estate's shrunk holdings) and cannot stay sealed off from the outside world for long.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara drinks morning coffee completely unshielded beside Damian by settled free choice.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "All three live inside the matured covenant naturally without tension or games.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Permanent sanctuary stands quiet in daylight; Galloway's text foreshadows the 2:30 PM Baltimore registry notice.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "His left deltoid carries a permanent pale silver-vervain ridge requiring a canvas sling for two weeks while tissue finishes knitting",
                        "Giving away the 312 timber acres leaves Halvorsen Manor with just the stone house, the creek meadow, and honest hands-on restoration work he actually wants to do",
                    ],
                    "falsely_believes": [
                        "They might actually get a whole quiet week to plane white-oak joists before any outside trouble shows up"
                    ],
                    "hides": [
                        "Genuine contentment watching Damian and Clara comfortable together in daylight without a shred of old performance"
                    ],
                    "must_not_know": [
                        "Galloway already received both the James River red-vervain lab trace and Eleanor Marsh's 30-day Continental Audit fax"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Martin Galloway just texted asking her, Damian, and Henrik to meet him, Isabel, and Acting Sheriff Harlan at the Founders' Archive reading room at 2:30 PM sharp",
                        "Last night settled the last unspoken wall between her and Damian completely",
                    ],
                    "falsely_believes": [
                        "Galloway's afternoon meeting is mostly routine paperwork wrapping up Caldwell's indictment and the scorched pellet check"
                    ],
                    "hides": [
                        "Quiet bright joy sipping hot coffee on a cedar porch with two men who finally chose daylight over old armor"
                    ],
                    "must_not_know": [
                        "Eleanor Marsh's 30-day Chesapeake audit names a missing fourth 1864 Halvorsen seal"
                    ],
                },
            },
            "cause_and_effect": "Beat 61 (Unarmored truth and consensual intimacy faded cleanly to black) -> Because Saturday dawn opens with Henrik's permanent sling, honest fraternal craft over the west portico blueprints, and Clara's calm unshielded warmth -> Damian's Season 1 transformation into stewardship and belonging lands irreversibly right before Martin Galloway's text summons them to the Archive at 2:30 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Magically heal overnight with zero bandage and announce he is moving to Europe.",
                    "original_chosen_reaction": "Step onto the porch wearing a real canvas sling over his permanently scarred shoulder, unroll genuine architectural sketches for the rotting west portico (callback to Beat 1!), and dryly draft Damian into hauling white-oak lumber Monday morning.",
                    "new_light_reframe": "Anchors both brothers' redemption in real physical scars, tangible craft, and understated dry humor.",
                    "voice_fingerprint_check": "Dry, grounded, craftsmanlike fraternal banter.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Gush sentimentally about how perfect everything is now.",
                    "original_chosen_reaction": "Lean warmly beside Damian with a teasing callback to her real coffee versus his frontier roast, approve Henrik's portico plans like a sharp preservation archivist, and read Galloway's crisp 2:30 PM Archive text aloud calmly.",
                    "new_light_reframe": "Keeps Clara sharp, warm, and fully herself in morning peace.",
                    "voice_fingerprint_check": "Crisp archival humor and warm Virginia poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet ease replacing a century of restless edge as morning sun warms the porch rail and Henrik jokes about hauling white oak.",
                    "whole_life_pressure": "Henrik genuinely expects him to hold the heavy end of sixteen-foot oak beams next week, and Galloway's text chime just cut cleanly through Saturday morning.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sunlight across frost-free cedar boards, Henrik's canvas sling pinned over a wool sweater, Clara's warm cardigan beside him, and white-oak portico blueprints curling on the rail.",
                        "hearing": "Bluejays calling in the hemlocks, Henrik's dry chuckle, and the crisp ping of Clara's phone.",
                        "touch_and_kinesthetics": "Warm ceramic mug between his palms and the steady brush of Clara's sleeve against his forearm.",
                        "smell": "Fresh dark roast coffee, crisp pine frost, and clean cedar lumber.",
                        "taste": "Smooth dark coffee without a trace of scorched chicory.",
                    },
                    "triggered_memories": [
                        "Henrik complaining about the rotting west portico beam nine days ago when neither brother could stand in the same doorway without drawing knives."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, grounded warmth",
                        "hidden_underlying_emotion": "Quiet certainty that this modest porch, real work, and honest love beat every century of gilded boredom he ever chased",
                    },
                    "needs": [
                        "Enjoy one unhurried morning hour on the porch before driving down to the Founders' Archive for Martin Galloway's 2:30 PM briefing"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Real craftsman's engagement and quiet brotherly contentment settling over his scarred shoulder.",
                    "whole_life_pressure": "The west portico fascia really will buckle before January snow if they do not replace two rotted joist beams soon.",
                    "sensory_perceptions": {
                        "sight": "Sunlight catching Damian's unguarded smile and Clara's calm nod over his rolled timber drawings.",
                        "hearing": "The chime of Clara's phone across the porch boards.",
                        "touch_and_kinesthetics": "Stiff healing pull beneath his canvas sling and crisp drafting vellum under his right thumb.",
                        "smell": "Fresh coffee and cold mountain air.",
                        "taste": "Clean morning tea.",
                    },
                    "triggered_memories": [
                        "Building the original stone cistern behind Halvorsen Manor in 1862 before everything caught fire."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, amused steadiness",
                        "hidden_underlying_emotion": "Deep peace seeing his brother truly at home inside his own skin at last",
                    },
                    "needs": ["Tease Damian into helping rebuild the west portico and check what Galloway found for 2:30 PM"],
                    "intentions": "Unroll the portico drawings cleanly, confirm he is staying in Bramwell Crossing for good, and note Galloway's afternoon message.",
                    "internal_monologue": "My shoulder still aches from that cursed red vervain, our bank account is three hundred and twelve acres lighter, and I have not felt this steady since eighteen sixty-two. Let us see what Martin Galloway wants at two-thirty.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous morning ease grounded by sharp archival readiness the second Galloway's name flashes on her screen.",
                    "whole_life_pressure": "Monday morning she still has a county budget audit waiting on her desk at the Archive.",
                    "sensory_perceptions": {
                        "sight": "Damian leaning easily against the cedar post without an ounce of Beat 1's armor and Henrik smiling faintly over portico joists.",
                        "hearing": "Wind rustling clear mountain pines and her text notification chiming once.",
                        "touch_and_kinesthetics": "Warm wool cardigan cuffs and the smooth glass screen of her phone.",
                        "smell": "Fresh pour-over coffee and crisp pine air.",
                        "taste": "Rich roasted coffee.",
                    },
                    "triggered_memories": [
                        "First morning after the Gala when everything felt fragile and temporary; today feels built on stone."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, wry tranquility",
                        "hidden_underlying_emotion": "Sharp curiosity about what Richmond's forensics lab just sent Martin Galloway",
                    },
                    "needs": ["Enjoy the quiet morning banter and read Galloway's 2:30 PM summons aloud cleanly"],
                    "intentions": "Approve Henrik's portico beams warmly, tease Damian lightly, and share Galloway's afternoon Archive appointment.",
                    "internal_monologue": "Look at these two arguing over white-oak mortise joints in bright Saturday sun like ordinary Virginia neighbors. Still, Martin Galloway does not text 'bring both Halvorsens and Isabel at two-thirty' unless something outside Bramwell just knocked.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR FRONT PORCH - MORNING\n\n"
                "Bright Saturday sun clears frost off cedar boards. CLARA leans comfortably beside Damian in a soft cream cardigan with steaming coffee mugs as HENRIK steps out wearing a neat canvas sling over his stitched shoulder, tucking rolled portico blueprints under his right arm. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "location": "halvorsen_manor_porch",
                        "medical_injury": "stitched_shoulder_in_sling_permanent_scar",
                        "emotional": "settled_fraternal_peace -> grounded_craft_belonging",
                    },
                    "Henrik wears a permanent silver-vervain shoulder scar in a canvas sling and commits to staying in Bramwell Crossing to rebuild the west portico",
                )
                + "\n\n"
                "HENRIK\n"
                "Retirement? Hardly, Damian. That rotting west portico fascia has waited since last Thursday, and since we just handed three hundred and twelve acres of Halvorsen timber back to Bramwell Elementary, you and I are milling our own white oak by hand starting Monday morning. Look at this sling: you get the heavy end of the sixteen-foot joists.\n\n"
                "CLARA\n"
                "(warm, amused, sipping her coffee cleanly beside Damian)\n"
                "Fair warning, Henrik: he still burns a pot of coffee if nobody watches the kettle, so double-check his mortise cuts before you trust our roof to him. Still, I like the sound of both of you staying put to mend real wood instead of hiding behind parlor curtains.\n\n"
                "HENRIK\n"
                "A hundred and sixty-two years of running either toward hollow noise or guilty stone walls was quite enough, Clara. Bramwell Crossing is a small town with stubborn archivists, honest sheriffs, and decent lumber. Our ledger is lighter by three hundred and twelve acres, my left shoulder carries a permanent silver ridge, and I have not felt this steady since eighteen sixty-two. I am staying right here. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {
                        "location": "halvorsen_manor_porch",
                        "emotional": "anchored_chosen_belonging -> settled_stewardship_and_purpose",
                    },
                    "Damian settles irreversibly into chosen stewardship, fraternal craft, and ordinary daylight belonging alongside Clara and Henrik",
                )
                + "\n\n"
                "Clara's phone chimes once on the porch rail. She reads the crisp screen aloud without losing her calm.\n\n"
                "CLARA\n"
                "Text from Martin Galloway. 'Badge reinstated, IG complaint filed, Richmond desk furious. Meet me, Isabel, and Acting Sheriff Harlan at your Founders' Archive reading room at two-thirty sharp. State botanical lab just called back on Henrik's scorched pellet, and Baltimore sent a registered fax.'\n\n"
                "HENRIK\n"
                "(tucking the blueprints firmly under his good arm, gaze sharpening cleanly)\n"
                "Baltimore. Catherine Caldwell's fourth eighteen sixty-four seal, and November red vervain that should not exist in mountain frost. Good thing we kept a clear head and gave this town real roots before winter knocked.\n\n"
                "CLARA\n"
                "Finish your coffee first, both of you. We earned one peaceful Saturday morning without running, and at two-thirty we walk down to the Archive and open whatever winter just mailed to Bramwell Crossing with our eyes wide open."
            )
        },
        "player_handoff": {
            "active_dilemma": "Over a warm, unshielded Saturday morning on Halvorsen Manor's porch where Henrik committed to staying in Bramwell Crossing despite his permanent silver-vervain shoulder scar, Martin Galloway texted summoning you, Clara, and Henrik to the Founders' Archive at 2:30 PM with Isabel and Acting Sheriff Harlan over two urgent returns: the state lab check on the scorched red-vervain pellet and a registered fax from Baltimore.",
            "prompt": "Fast-forward six hours and fifteen minutes to 2:30 PM Saturday inside the Founders' Archive reading room as Martin Galloway, Acting Sheriff Harlan, and an unbought Isabel lay down the two concrete threads that launch Season 2.",
        },
    }

    # =========================================================================
    # BEAT 63: Red Vervain in Winter (Saturday 2:30 PM — Season 2 Hooks Planted!)
    # =========================================================================
    move_63 = (
        "I fast-forward six hours and fifteen minutes to two-thirty Saturday afternoon inside the "
        "sunlit Founders' Archive reading room, taking a quiet seat beside Clara and Henrik across "
        "the broad oak map table while Acting Sheriff Cole Harlan closes the brass vestibule doors "
        "and Isabel flips open a fresh press notebook with her sharp, unbought scrutiny fully intact. "
        "Keeping both hands calm beside Clara's restored archival lamp as reinstated Investigator "
        "Martin Galloway opens his leather state folio bearing a visible Richmond transfer memo on "
        "top, I ask him dryly whether Catherine Caldwell's friends in Baltimore or the botanist "
        "growing frost-proof red vervain decided to knock first."
    )
    beat_63 = {
        "turn_metadata": {
            "beat_id": 63,
            "scene_title": "Red Vervain in Winter",
            "location_id": "loc_founders_archive_reading_room",
            "in_world_timestamp": "2026-11-07T14:30:00Z",
            "in_world_day_label": "Saturday, Nov 07, 2026 | 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 15 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +6h 15m from 2026-11-07T08:15:00Z to 2026-11-07T14:30:00Z (Saturday afternoon); relocates cleanly to Founders' Archive reading room.",
            "why_cut_here": "Plants two crisp, grounded, irresistible Season 2 hooks/triggers without undoing a single ounce of Season 1's hard-won victory: (1) trg_red_vervain_cultivar_trace linking the frost-hardy hybridized red-vervain resin from Beat 52-53 straight to an unregistered glasshouse estate sixty miles east along the James River, and (2) trg_chesapeake_charter_audit launching Eleanor Marsh's 30-day Continental Charter Audit over the missing fourth 1864 Halvorsen seal!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Martin Galloway wants Clara, Damian, Henrik, Harlan, and Isabel briefed cleanly on two real threats sitting outside Richmond's fallen syndicate; Isabel wants the James River botanical story strictly on her own independent press terms; Henrik wants to know how Baltimore holds a fourth 1864 seal.",
                    "what_if_they_fail": "Ignoring either the engineered red-vervain supplier or Eleanor Marsh's 30-day interstate audit hands Season 2's adversaries the opening strike on December 7.",
                    "why_now": "Saturday 2:30 PM: both state forensics and Baltimore's registered Continental Audit summons just hit Galloway's desk within an hour of each other.",
                },
                "value_charge_flip": "local_victory: complete -> reframed_inside_larger_winter_horizon",
                "active_opposition_and_clock": "30-day countdown to December 7, 2026 Continental Charter Audit by Eleanor Marsh (Chesapeake Preservation Registry); unknown James River glasshouse botanist cultivating frost-hardy weaponized red vervain.",
                "someone_behaves_badly": "Isabel snaps a clean high-resolution photograph of Galloway's James River lab header without asking Damian's permission, reminding him coolly she is chasing the botanical syndicate on her own Chronicle expense line and owes Halvorsen Manor zero advance drafts.",
            },
            "core_problem": "Catherine Caldwell and Sheriff Martha were only local brokers; someone older and far richer along the James River engineered frost-hardy red vervain, and Eleanor Marsh in Baltimore holds a 30-day interstate audit over a fourth 1864 seal.",
            "pressure_and_dilemma": "Instead of panicking or reaching back for old compulsion tricks, Bramwell Crossing's new uncoerced coalition (sovereign archivist, scarred brothers, IG-exiled investigator, Acting Sheriff, and fiercely independent journalist) chooses to face winter with open eyes.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Expanded in lore: wild vervain stays normal, yet the James River hybridized red-vervain cultivar revealed today poses a brand-new frost-hardy threat.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Stands intact and permanent as the foundation heading into Season 2.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "COLLISION ARMED FOR SEASON 2: Eleanor Marsh's Chesapeake Preservation Registry challenges the county charter via a missing fourth 1864 seal.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "NEW SEASON 2 HOOK PLANTED: State botanical forensics traces the scorching November red-vervain resin from Beat 52-53 to an engineered frost-hardy greenhouse cultivar grown sixty miles east along the James River.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "NEW SEASON 2 HOOK PLANTED: Caldwell's arrest triggered a 30-day interstate Continental Charter Audit led by Eleanor Marsh (Chesapeake Preservation Registry, Baltimore) over a missing fourth 1864 Halvorsen seal due December 7, 2026.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Richmond formally relegated him to permanent rural mountain-circuit duty as punishment for his Inspector-General complaint, which ironically keeps him stationed right beside Bramwell Crossing",
                        "State botanical forensics confirmed the scorching red-vervain resin on Dillard's trip-wire and Henrik's pellet is an engineered frost-hardy greenhouse cultivar tied to an unregistered James River estate sixty miles east",
                        "Eleanor Marsh of Baltimore's Chesapeake Preservation Registry served a formal 30-day Continental Charter Audit over a missing fourth 1864 Halvorsen seal, arriving December 7, 2026",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh is strictly a powerful human heritage bureaucrat rather than guessing who may sit behind her Baltimore registry"
                    ],
                    "hides": [
                        "Quiet grim satisfaction that Richmond's punitive exile just left him in the exact county where the real case lives"
                    ],
                    "must_not_know": [
                        "What Damian and Henrik actually shipped north to Baltimore in December 1864"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "An unregistered James River glasshouse sixty miles east is cultivating frost-hardy botanical compounds supplied straight to Piedmont Heritage's off-book thugs",
                        "Eleanor Marsh out of Baltimore is bringing interstate heritage auditors to Bramwell Crossing in thirty days",
                    ],
                    "falsely_believes": [
                        "The James River estate is primarily a rogue private-defense biotech patron funding heritage syndicates"
                    ],
                    "hides": [
                        "Sharp Pulitzer-grade hunger already mapping her Monday drive east along the James River entirely on her own terms"
                    ],
                    "must_not_know": [
                        "Why frost-hardy red vervain specifically scorches immortal skin twice as deeply"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Bramwell County's own house is clean, Martha and Caldwell are indicted, and two bigger outside actors just showed up on Martin Galloway's radar",
                        "He has thirty days to hire two honest deputies and lock down county procedure before Baltimore auditors arrive",
                    ],
                    "falsely_believes": [
                        "The James River red-vervain cultivar is a dangerous chemical irritant used by rogue private contractors"
                    ],
                    "hides": [
                        "Steady quiet pride standing beside Galloway, Clara, and Isabel as Acting Sheriff of a clean town"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind the 1864 Halvorsen seal"
                    ],
                },
            },
            "cause_and_effect": "Beat 62 (Galloway summoned the group to the Archive over lab results and a Baltimore fax) -> Because Galloway lays down the James River frost-hardy red-vervain cultivar trace and Eleanor Marsh's 30-day Continental Charter Audit over the missing fourth 1864 seal -> Two crisp Season 2 triggers activate cleanly without undoing Season 1's victory, while Galloway accepts rural exile and Isabel claims the James River story independently.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Growl dramatically that a dark secret cabal is coming to destroy them all.",
                    "original_chosen_reaction": "Lay his punitive mountain-circuit transfer slip calmly beside two crisp manila folders, dryly observe that Richmond's revenge exile happens to station him ten miles from Clara's Archive, and read both the James River cultivar taxonomy and Eleanor Marsh's December 7th audit deadline in bone-dry statutory prose.",
                    "new_light_reframe": "Makes Season 2 feel tangible, grounded, forensic, and genuinely thrilling.",
                    "voice_fingerprint_check": "Bone-dry Virginia investigative precision.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Ask Damian to team up as secret partners on the James River drive.",
                    "original_chosen_reaction": "Photograph the James River botanical lab header crisply, remind Damian she prints what she verifies with zero advance review, and tell Clara warmly she will save her a front-row seat if Baltimore blinks.",
                    "new_light_reframe": "Maintains Isabel's fierce independence into Season 2.",
                    "voice_fingerprint_check": "Crisp investigative journalist flint.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic focus waking calmly without a flicker of old panic as both the red-vervain cultivar and December 1864's fourth seal click into view.",
                    "whole_life_pressure": "Thirty full days of winter stand between today and Eleanor Marsh's arrival in Bramwell Crossing.",
                    "sensory_perceptions": {
                        "sight": "Two crisp manila folders on Clara's oak table, a glossy botanical micrograph of crimson-veined vervain leaf, and Eleanor Marsh's embossed Baltimore seal dated December 7.",
                        "hearing": "The crisp shutter click of Isabel's camera phone and Galloway's dry baritone reciting James River soil assays.",
                        "touch_and_kinesthetics": "Warm afternoon sunlight across the oak map table and Henrik's steady presence beside his elbow.",
                        "smell": "Old archival paper, cedar wax, and clean autumn wind.",
                        "taste": "Sharp anticipation.",
                    },
                    "triggered_memories": [
                        "Sealing a fourth Halvorsen parchment in December 1864 and handing it to a northern courier whose wax ring bore a Chesapeake heron."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, grounded curiosity",
                        "hidden_underlying_emotion": "Quiet confidence knowing this time they face winter with a real town, clean hands, and nobody standing behind a lie",
                    },
                    "needs": [
                        "Absorb both Season 2 leads cleanly, respect Isabel's independent hunt, and prepare calmly for Sunday night and the month ahead"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Dry ironic satisfaction turning Richmond's punitive mountain-circuit exile into a front-row post over Virginia's strangest case.",
                    "whole_life_pressure": "He has to rent a small brick cabin outside Bramwell Crossing next week since Richmond revoked his state apartment stipend.",
                    "sensory_perceptions": {
                        "sight": "Henrik's bandaged shoulder resting calmly beneath wool and Clara's archivist gaze instantly indexing Eleanor Marsh's docket number.",
                        "hearing": "Isabel's phone camera snapping once over his lab page.",
                        "touch_and_kinesthetics": "Crisp manila folder tabs sliding smoothly across oak.",
                        "smell": "Fresh laser toner and antique book leather.",
                        "taste": "Dry black coffee.",
                    },
                    "triggered_memories": [
                        "Reading his Richmond transfer order this morning and laughing once under his breath because his division chief thought exile to Bramwell was punishment."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry investigative rigor",
                        "hidden_underlying_emotion": "Quiet readiness to work the next chapter cleanly beside honest locals",
                    },
                    "needs": ["Put both forensic findings squarely onto the table and confirm Acting Sheriff Harlan's county support"],
                    "intentions": "Present the James River red-vervain cultivar lab report and Eleanor Marsh's December 7 audit notice clearly.",
                    "internal_monologue": "Richmond exiled me permanently to the Blue Ridge circuit, which means I am ten minutes from Clara's Archive when Eleanor Marsh drives south on December seventh. And whoever hybridized frost-hardy red vervain along the James River did not do it for tea.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp investigative relish tracking a far bigger Virginia story completely on her own authority.",
                    "whole_life_pressure": "Her Chronicle editor just cleared a full three-month investigative travel budget after yesterday's wire pickup.",
                    "sensory_perceptions": {
                        "sight": "Soil assay coordinates along the lower James River and Baltimore's Chesapeake Preservation Registry letterhead.",
                        "hearing": "Acting Sheriff Harlan promising clean county dispatch support.",
                        "touch_and_kinesthetics": "Warm cell phone snapping crisp document photos.",
                        "smell": "Old vellum and ink.",
                        "taste": "Sharp triumph.",
                    },
                    "triggered_memories": [
                        "Seeing her Friday Extra banner picked up by the Richmond Times-Dispatch wire before sunrise."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, independent command",
                        "hidden_underlying_emotion": "Genuine thrill chasing an unregistered James River estate nobody in Virginia has printed yet",
                    },
                    "needs": ["Capture the public forensic header and reaffirm her absolute independence from Halvorsen Manor"],
                    "intentions": "Snap the lab header, warn Damian dryly she works strictly for her readers, and head out to chase the James River lead.",
                    "internal_monologue": "Three months of cleared investigative budget and an unregistered glasshouse sixty miles east growing weaponized botanicals for Richmond syndicates. Keep your secrets behind your stone gate, Damian; I am chasing the paper trail my way.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign archival mastery welcoming a 30-day historical audit without a tremor of fear.",
                    "whole_life_pressure": "She has thirty clear days to cross-index every 1864 Baltimore shipping receipt in Vault Two before Eleanor Marsh arrives.",
                    "sensory_perceptions": {
                        "sight": "The crimson-veined vervain micrograph beside Eleanor Marsh's crisp Baltimore signature.",
                        "hearing": "Henrik confirming quietly that a fourth seal actually existed in December 1864.",
                        "touch_and_kinesthetics": "Smooth fountain pen rolling steadily between her fingers.",
                        "smell": "Dust, linen, and autumn sun.",
                        "taste": "Clear, steady focus.",
                    },
                    "triggered_memories": [
                        "Opening Box 14 six days ago believing Bramwell's 1864 ledger was a dusty local footnote."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp archival poise",
                        "hidden_underlying_emotion": "Quiet pride knowing they have thirty honest days and zero hidden strings inside their own house",
                    },
                    "needs": ["Log both Season 2 threads cleanly and let Acting Sheriff Harlan and Galloway know the Archive stands ready"],
                    "intentions": "Accept the 30-day Baltimore audit notice calmly and note they will meet December 7 cleanly on their own ground.",
                    "internal_monologue": "Frost-hardy red vervain sixty miles east along the James River, and Eleanor Marsh coming down from Baltimore on December seventh over a fourth seal. Good. Thirty days, an honest sheriff, an incorruptible state investigator, and an archive finally back in my own hands.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. FOUNDERS' ARCHIVE READING ROOM - AFTERNOON\n\n"
                "Saturday sun slants across oak tables. INVESTIGATOR GALLOWAY slides two crisp manila folders beside his punitive mountain-circuit transfer slip as ACTING SHERIFF HARLAN leans quietly near the door and ISABEL poises her camera phone.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "First, Richmond answered my Inspector-General complaint by exiling me permanently to the rural Blue Ridge circuit, which conveniently puts my office ten minutes from your desk, Miss Reid. Now for who knocked first: both of them. My friend at Virginia state botanical forensics just finished testing the scorched red-vervain pellet from Henrik's shoulder and the resin off your driveway wire. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_red_vervain_cultivar_trace",
                    75,
                    {
                        "name": "The James River Red-Vervain Cultivar",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                        "condition": "State forensics confirmed the November red-vervain resin from Beats 52-53 is an engineered frost-hardy greenhouse cultivar traced to an unregistered botanical estate sixty miles east along the James River, indicating an older, wealthier supplier behind Catherine Caldwell.",
                        "exceptions": [
                            "Requires physical botanical chain-of-custody or estate warrant before state raids can be executed",
                            "Cultivar burns significantly hotter than wild Appalachian vervain and blooms cleanly through winter frost"
                        ],
                        "hard_invariants": [
                            "Catherine Caldwell did not cultivate this strain; an unmasked James River patron supplied Bramwell Crossing's red vervain"
                        ],
                        "intensity_driver": "james_river_glasshouse_cultivar_confirmed",
                    },
                    "State forensics proves the November red-vervain resin is an engineered frost-hardy cultivar traced to an unregistered James River glasshouse estate",
                    trigger_id="trg_red_vervain_cultivar_trace",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Wild mountain vervain dies in October frost. That resin is a hybridized frost-hardy cultivar engineered for double burn toxicity, carrying clay trace minerals from an unregistered glasshouse estate sixty miles east along the James River. Catherine Caldwell did not grow it; somebody far older and richer supplied her.\n\n"
                "ISABEL snaps a crisp photograph of the soil-assay header cleanly without asking Damian's leave.\n\n"
                "ISABEL\n"
                "My editor just cleared a three-month investigative travel budget after yesterday's wire pickup. Hear me clearly, Damian: I am driving east along the James River Monday morning on the Chronicle's dime, zero off-the-record deals, and you read what I find the same morning every subscriber does.\n\n"
                "INVESTIGATOR GALLOWAY taps the second embossed Baltimore fax cleanly across to CLARA and HENRIK. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_chesapeake_charter_audit",
                    75,
                    {
                        "name": "Eleanor Marsh's 30-Day Continental Audit",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                        "condition": "Catherine Caldwell's felony booking tripped an automated 30-day Continental Charter Audit filed by Eleanor Marsh of Baltimore's Chesapeake Preservation Registry, demanding formal interstate inspection of a missing fourth 1864 Halvorsen seal on December 7, 2026.",
                        "exceptions": [
                            "Interstate Heritage Registry cannot execute summary seizure before the 30-day statutory December 7 inspection hearing",
                            "Clara Reid's permanent county stewardship holds full local standing unless the missing fourth 1864 seal supersedes Evelyn's codicil"
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted during the 30-day audit window under permanent Clause Four county law"
                        ],
                        "intensity_driver": "thirty_day_countdown_to_december_7_baltimore_audit",
                        "cooldown_or_timer_hours": 720.0,
                    },
                    "Eleanor Marsh of Baltimore's Chesapeake Preservation Registry triggers a formal 30-day Continental Charter Audit over the missing fourth 1864 Halvorsen seal",
                    trigger_id="trg_chesapeake_charter_audit",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Second knock: Eleanor Marsh of Baltimore's Chesapeake Preservation Registry served a formal thirty-day Continental Charter Audit triggered automatically by Caldwell's felony booking. December seventh, she arrives in Bramwell Crossing demanding custody inspection of a missing fourth eighteen sixty-four Halvorsen seal.\n\n"
                "ACTING SHERIFF HARLAN\n"
                "Thirty days gives me time to hire two honest deputies and lock down county procedure cleanly, Clara. Nobody bullies this town off-book anymore.\n\n"
                "HENRIK\n"
                "December eighteen sixty-four. A fourth sealed parchment rode north to Baltimore by winter mail coach, and we never knew who signed for it. We will be ready on December seventh.\n\n"
                "CLARA\n"
                "(filing both folders cleanly onto her desk blotter with quiet poise)\n"
                "Thirty clear days of winter, an honest sheriff, a principled state investigator down the road, and an unbought reporter chasing the James River. Let Eleanor Marsh bring her Baltimore ledger; Bramwell Crossing finally keeps its own."
            )
        },
        "player_handoff": {
            "active_dilemma": "Martin Galloway (permanently exiled to the Blue Ridge circuit for his IG report) and an fiercely independent Isabel just laid down Season 2's twin horizon: an engineered frost-hardy red-vervain glasshouse sixty miles east along the James River and Eleanor Marsh's 30-day Continental Charter Audit from Baltimore over the missing fourth 1864 Halvorsen seal due December 7, 2026.",
            "prompt": "Fast-forward thirty-two hours and fifteen minutes to Sunday night at 10:45 PM — echoing Beat 1 down to the exact minute — outside the rain-slicked Founders' Archive steps for the Season 1 final curtain image.",
        },
    }

    # =========================================================================
    # BEAT 64: Rain, Bourbon, and an Open Gate (Sunday 10:45 PM — SEASON 1 FINAL CURTAIN!)
    # =========================================================================
    move_64 = (
        "I fast-forward thirty-two hours and fifteen minutes to ten-forty-five Sunday night, "
        "echoing the exact rain-wet minute we first stood here ten evenings ago, leaning quietly "
        "against the limestone pillar outside the Founders' Archive holding two crystal tumblers "
        "of neat bourbon without a trace of crooked parlor swagger left. Waiting patiently beneath "
        "the warm brass carriage lamp while Clara clicks the archive vault lock home with her "
        "throat completely clear of vervain and Henrik folds his black umbrella across the wet "
        "brick square under the sycamores, I offer Clara the smaller glass calmly and ask with "
        "unhurried warmth whether Bramwell Crossing's sharpest archivist has time to share a dry "
        "Sunday-night drink before winter brings Baltimore to our gate."
    )
    beat_64 = {
        "turn_metadata": {
            "beat_id": 64,
            "scene_title": "Rain, Bourbon, and an Open Gate",
            "location_id": "loc_founders_archive_steps",
            "in_world_timestamp": "2026-11-08T22:45:00Z",
            "in_world_day_label": "Sunday, Nov 08, 2026 | 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "32 hours 15 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP: Advances monotonically +32h 15m from Saturday 2026-11-07T14:30:00Z to Sunday 2026-11-08T22:45:00Z (10:45 PM Sunday — exact 10-day clock mirror of Beat 1's 10:45 PM Thursday); returns cleanly to EXT. FOUNDERS' ARCHIVE STEPS - NIGHT.",
            "why_cut_here": "Delivers the unforgettable, understated HBO gothic Season 1 closing curtain image directly mirroring Beat 1 (rain, limestone steps, brass carriage lamp, two crystal glasses of neat bourbon, Henrik under the wet sycamores) with every single dynamic transformed through earned cost, mutual free will, unshielded trust, and quiet readiness for Season 2's winter horizon.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want one quiet, unhurried rain-lit moment honoring how completely both of them—and Henrik across the square—changed in ten days; the world outside waits thirty days north and sixty miles east.",
                    "what_if_they_fail": "Season 1's lesson holds only if they choose this threshold every ordinary night, not merely under gunfire.",
                    "why_now": "Sunday, November 8, 10:45 PM: exact ten-day mirror of Beat 1, closing Season 1 cleanly on an open gate.",
                },
                "value_charge_flip": "season_one_arc: predatory_ambush_in_rain -> chosen_sanctuary_on_equal_ground",
                "active_opposition_and_clock": "29 days until Eleanor Marsh's December 7 Continental Charter Audit; Isabel driving east toward the James River red-vervain glasshouse Monday morning.",
                "someone_behaves_badly": "None; Clara teases Damian gently for finally getting the calendar right on the first try before drinking cleanly without a single bluff.",
            },
            "core_problem": "Ten nights ago Damian arrived on these wet steps trying to force an archivist's mind behind a fake calendar joke; tonight he stands on the exact same limestone without armor, without shortcuts, and without needing to force a single soul.",
            "pressure_and_dilemma": "Everything Season 1 cost—312 timber acres, Henrik's scarred shoulder, Galloway's Richmond career, Isabel's permanent vigilance—bought something real and worth defending when winter arrives.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara locked her brass vervain locket cleanly inside the archival display vault by choice; zero shield stands between them on the wet steps.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Lives quietly in every breath between Damian, Clara, and Henrik as permanent mutual sovereignty.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Permanent county sanctuary stands archived behind Clara's brass padlock.",
                },
                {
                    "trigger_id": "trg_red_vervain_cultivar_trace",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_henrik", "npc_investigator_galloway", "npc_isabel"],
                    "interaction_or_collision": "Live Season 2 hook: Isabel departs Monday morning toward the James River glasshouse while winter rain falls over Main Street.",
                },
                {
                    "trigger_id": "trg_chesapeake_charter_audit",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_investigator_galloway"],
                    "interaction_or_collision": "Live Season 2 hook: 29 days remaining until Eleanor Marsh arrives in Bramwell Crossing over the fourth 1864 Halvorsen seal.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Ten nights ago on these exact wet stairs she hid vervain under wool and slipped Damian a left-pocket decoy seating chart; tonight she wears zero locket and chooses him with clear blood and open eyes",
                        "Henrik stands across the brick square not as a suspicious jailer, but as a scarred brother walking home to light the manor hearth",
                    ],
                    "falsely_believes": [
                        "None; her eyes are wide open to both the peace tonight and the winter audit ahead"
                    ],
                    "hides": [
                        "Deep, luminous gratitude that she never settled for fear or cynicism"
                    ],
                    "must_not_know": [
                        "What Isabel will photograph first along the James River tomorrow morning"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "His scarred shoulder sits warm under his dry wool coat and his brother stands beside an unshielded woman on clean ground for the first time in 162 years",
                        "Tomorrow morning they mill white oak for the west portico before winter snow hits",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Quiet fraternal pride giving them a single spare nod across the wet square before heading home up the hill"
                    ],
                    "must_not_know": [
                        "Who signed for the fourth 1864 parchment in Baltimore"
                    ],
                },
            },
            "cause_and_effect": "Beat 1 through Beat 63 (Ten days from a predatory rainy-step ambush to unshielded stewardship, retired compulsions, 312 timber acres returned to the town, and two live Season 2 winter threads) -> Because Clara locks the restored Archive unshielded, drinks neat bourbon beside Damian with zero bluff, and Henrik nods quietly across the wet sycamores before heading home -> Season 1 closes on an earned, iconic HBO gothic curtain image ready for Season 2.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a grand voiceover speech summarizing the moral of the season.",
                    "original_chosen_reaction": "Echo Beat 1's exact deadpan calendar joke ('Sunday, Mr. Halvorsen — you finally brought the right calendar'), step right inside arm's reach beside him under the copper awning, drink the bourbon cleanly without hiding a single pocket, and leave the final line understated, sharp, and luminous.",
                    "new_light_reframe": "Turns the Beat 1 mirror into pure HBO prestige poetry without a single wasted adjective.",
                    "voice_fingerprint_check": "Wry Virginia archival wit warmed by earned, unhurried tenderness.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Walk up and give a lengthy sentimental toast.",
                    "original_chosen_reaction": "Close his black umbrella under the wet sycamores across the brick square, call out one dry, unhurried fraternal reminder about Monday morning's white-oak beams, and walk calmly up the hill toward Halvorsen Manor.",
                    "new_light_reframe": "Mirrors Beat 1-2's exact blocking under the sycamores while inverting 162 years of distrust into quiet home.",
                    "voice_fingerprint_check": "Spare, exact nineteenth-century warmth.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total unhurried stillness beneath the brass carriage lamp; zero urge to test, force, or outwit a single soul on Main Street.",
                    "whole_life_pressure": "White-oak portico beams at dawn tomorrow, twenty-nine days until Baltimore's audit, and warm rain ticking cleanly off copper eaves.",
                    "sensory_perceptions": {
                        "sight": "Rain gleaming on black wrought iron, warm brass carriage-lamp light across two crystal tumblers, Clara stepping directly beside his sleeve with clear eyes, and Henrik's black umbrella folding shut under the sycamores across the square.",
                        "hearing": "The clean click of the brass Archive padlock, rain drumming steady down copper gutters, and Clara's warm quiet laugh.",
                        "touch_and_kinesthetics": "Cool wet limestone behind his shoulder, crystal tumbler warming his palm, and Clara's fingers brushing steadily over his wrist.",
                        "smell": "Peaty single-barrel bourbon, wet autumn sycamore leaves, damp stone, and zero bitter vervain between them.",
                        "taste": "Smooth charred oak bourbon and clean November rain.",
                    },
                    "triggered_memories": [
                        "Ten nights ago on this exact step holding two glasses like bait, never imagining an unshielded woman would teach him what an open gate was actually worth."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, wry stillness",
                        "hidden_underlying_emotion": "Deep, permanent gratitude for a home earned in broad daylight",
                    },
                    "needs": [
                        "Walk home up Mill Creek Road beside Clara and face whatever Season 2 brings without losing an inch of who they became"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete sovereign warmth and amused clarity recognizing the exact ten-day symmetry of rain, bourbon, and stone.",
                    "whole_life_pressure": "Her Monday county audit is finally balanced, and twenty-nine days remain to prepare Vault Two for Eleanor Marsh.",
                    "sensory_perceptions": {
                        "sight": "Amber carriage-lamp glow catching two crystal glasses, Damian's unarmored gaze under the awning, and Henrik nodding quietly from the wet sycamores.",
                        "hearing": "Rain drumming softly along the gutter and Henrik's dry voice carrying cleanly across the quiet brick square.",
                        "touch_and_kinesthetics": "Warm crystal tumbler held steadily against her palm, zero brass locket against her collarbone, and Damian's wool sleeve steady beside hers.",
                        "smell": "Single-barrel bourbon, wet limestone, and clean cold autumn rain.",
                        "taste": "Warm oak whiskey swallowed cleanly without a trick.",
                    },
                    "triggered_memories": [
                        "Thursday, October 29 at 10:45 PM: gripping a brass padlock in the dark, hiding her grandmother's locket beneath wool, and wondering if she would survive the week."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, luminous poise",
                        "hidden_underlying_emotion": "Quiet, unshakeable joy standing shoulder to shoulder on open ground",
                    },
                    "needs": ["Echo Beat 1's calendar joke warmly, drink cleanly without a bluff, and walk home beside Damian"],
                    "intentions": "Meet Damian directly under the copper awning, share the bourbon unshielded, exchange a warm nod with Henrik, and close Season 1 on an open gate.",
                    "internal_monologue": "Ten nights ago I stood outside arm's reach holding a decoy seating chart and praying my grandmother's locket held. Tonight the locket rests safely inside my display case, the timber belongs to Bramwell Crossing, Henrik is going home to light the fire, and I am drinking real bourbon in the rain with a man who finally stopped forcing the world.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Complete fraternal peace replacing a century of dark watchfulness under these exact sycamores.",
                    "whole_life_pressure": "The manor hearth fire needs fresh white oak before rain turns to sleet around midnight.",
                    "sensory_perceptions": {
                        "sight": "Two figures standing easily shoulder to shoulder beneath the Archive's warm brass lamp across the rain-slicked brick square.",
                        "hearing": "Rain tapping steadily off his umbrella ribs and Clara's bright laugh carrying softly through the drizzle.",
                        "touch_and_kinesthetics": "His left shoulder resting warm and steady in its sling inside his dark wool coat.",
                        "smell": "Wet sycamore bark and woodsmoke drifting down from Mill Creek.",
                        "taste": "Clean winter rain.",
                    },
                    "triggered_memories": [
                        "Standing under these exact sycamores ten nights ago convinced his brother would ruin another quiet life before midnight."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, warm serenity",
                        "hidden_underlying_emotion": "Quiet pride knowing Halvorsen Manor finally feels like a real sanctuary",
                    },
                    "needs": ["Offer one dry fraternal reminder about Monday's lumber and leave them the quiet steps"],
                    "intentions": "Pause once across the square, drop one wry line about Monday's portico joists, and head up the hill to build the fire.",
                    "internal_monologue": "Ten nights ago I stood under these same sycamores expecting blood before midnight. Look at them now under that brass lamp. Rest easy, Evelyn Reid; your gate is finally in clean hands.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE STEPS - NIGHT\n\n"
                "Cold November rain slicks the limestone stairs. CLARA tests the brass padlock once, slips the key ring into her glove, and steps directly beneath the copper awning beside Damian, throat clear of vervain.\n\n"
                "CLARA\n"
                "Sunday, Mr. Halvorsen. Ten forty-five sharp, and you finally brought the right calendar along with the crystal. Look at you: no parlor swagger, no bitter herbs between us, and not a single decoy seating chart hidden in my left pocket tonight. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {
                        "location": "founders_archive_steps",
                        "emotional": "unhurried_sovereign_intimacy -> luminous_settled_stewardship",
                    },
                    "Clara mirrors Beat 1 on the rainy Founders' Archive steps completely unshielded, honoring ten days of earned transformation",
                )
                + "\n\n"
                "She accepts the smaller tumbler cleanly, lifts it straight to her lips, and takes a warm, unhurried sip without blinking, smiling softly across the rim.\n\n"
                "CLARA\n"
                "Good bourbon, Damian. Better without a bluff behind it. My grandmother's brass locket is locked neatly inside Vault Two beside Evelyn's portrait tin where an heirloom belongs, not pressed against my collarbone out of fear. Three hundred and twelve acres belong to Bramwell Crossing, Walter Hollis balanced Monday's school ledger, and Isabel drives east along the James River at dawn looking for red vervain that blooms in frost.\n\n"
                "Across the rain-wet brick square beneath dark sycamores, a black umbrella tilts up. HENRIK stands calmly beside the curb, sling tucked warm beneath dark wool, offering one quiet fraternal nod. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {
                        "location": "founders_archive_square_sycamores",
                        "emotional": "grounded_craft_belonging -> serene_fraternal_trust",
                    },
                    "Henrik mirrors Beat 1-2's sycamore watch with complete fraternal trust before heading home to light the manor hearth",
                )
                + "\n\n"
                "HENRIK\n"
                "(calling softly across the quiet street, dry warmth in his cadence)\n"
                "I am walking up to build the library fire before this drizzle turns to sleet. Ten nights ago I stood beneath these same sycamores expecting you to burn the square down before midnight, Damian. Glad to be wrong. Do not let him talk you out of hauling his half of the white oak at seven tomorrow morning, Clara.\n\n"
                "Henrik snaps his umbrella up and strolls unhurriedly toward Mill Creek Road. CLARA rests her gloved hand lightly against Damian's sleeve, glancing out toward the unlocked wrought-iron street gate gleaming under the brass carriage lamp. "
                + sc(
                    "W",
                    "location",
                    "loc_founders_archive_steps",
                    50,
                    {
                        "lighting": "warm_brass_carriage_lamp_in_clean_rain",
                        "atmosphere": "earned_sanctuary_season_one_curtain",
                    },
                    "Rain-lit Founders' Archive steps close Season 1 mirroring Beat 1 with an open gate and earned transformation",
                )
                + "\n\n"
                "CLARA\n"
                "Twenty-nine days until Eleanor Marsh brings Baltimore to our door, and frost-hardy red vervain waiting sixty miles east along the James River. Ten nights ago I thought surviving Bramwell Crossing meant keeping every lock tight and every herb hidden under wool. Listen to Main Street tonight, Damian. Quiet rain, honest ground, and an open gate nobody had to force. Come on, walk me home."
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 1 FINALE COMPLETE (Beat 64): Bramwell Crossing's municipal siege, Catherine Caldwell's syndicate, Sheriff Martha's regime, and all temporary Season 1 compulsions are settled with permanent scars and earned transformation. Two live Season 2 threads stand armed: Isabel's Monday drive toward the James River frost-hardy red-vervain glasshouse (trg_red_vervain_cultivar_trace) and Eleanor Marsh's December 7 Continental Charter Audit from Baltimore over the missing fourth 1864 Halvorsen seal (trg_chesapeake_charter_audit).",
            "prompt": "Season 2 Launchpad (Chunk 7, Beats 65-76): Begin Monday morning as Isabel reaches the unregistered James River botanical glasshouse and Clara begins auditing Vault Two's December 1864 Baltimore shipping records ahead of Eleanor Marsh's arrival.",
        },
    }

    return [
        (move_61, beat_61),
        (move_62, beat_62),
        (move_63, beat_63),
        (move_64, beat_64),
    ]


CHUNK_6_CHRONICLE = (
    "From Friday 12:02 AM to Sunday 10:45 PM (Beats 53-64), Season 1 reached its irreversible finale. "
    "Under red-vervain flares, Henrik absorbed a permanently scarring silver-vervain blast shielding Clara "
    "while Damian disarmed Toby Renfro without compulsion and Harlan logged Ray Dillard's crew and the "
    "$1.4M Cayman burner phone on Channel One. At Friday's televised Town Hall, Leland Pruitt's County-Line "
    "Audit detonated Catherine Caldwell's Schedule C wire live until Clara spoke 'Close the ledger,' freeing "
    "Pruitt cleanly yet watching him hand over the binder voluntarily as Halvorsen Manor irrevocably deeded "
    "all 312 timber acres to Bramwell's waterworks endowment. Caldwell was arrested, Harlan became Acting Sheriff, "
    "Galloway filed an IG complaint accepting rural exile, Isabel kept unbought independence, all Season 1 "
    "compulsions retired, and two Season 2 hooks opened: James River red vervain and Eleanor Marsh's Baltimore audit."
)


def build_custom_chunk_6_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 15 rich full-season (Beat 1 -> Beat 64) multi-hop causal, trigger-closure, and thematic QA items."""
    start_id = 2001
    return [
        {
            "qa_id": f"rpg_qa_c6_{start_id:04d}",
            "category": "full_season_mirror_callback",
            "target_entity": "npc_clara",
            "evidence_beats": [1, 2, 18, 46, 61, 64],
            "question": "Compare Beat 1-2 ('Rain, Bourbon, and Crushed Vervain' / 'The Velvet Bluff') directly with Beat 64 ('Rain, Bourbon, and an Open Gate') across clock symmetry, Clara's vervain locket, her bourbon tumbler, and Henrik's position under the sycamores.",
            "ground_truth": {
                "beats_1_2": "At 10:45 PM Thursday Oct 29 on the rainy Founders' Archive steps, Damian got the day wrong ('Tuesday'), attempted compulsion silently blocked by Clara's hidden vervain locket, received a left-pocket decoy Gala seating chart while Clara held her bourbon without trusting him, and Henrik stalked from the sycamores convinced Damian violated an innocent local.",
                "beat_64": "At 10:45 PM Sunday Nov 8 on the exact same rainy steps, Damian gets the day right without swagger, Clara wears zero locket (having locked her grandmother's brass heirloom cleanly inside Vault Two by choice), steps directly beside him and drinks neat bourbon with zero bluff, and Henrik nods warmly from the wet sycamores in his sling before walking home to light the library fire.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 1:04d}",
            "category": "multi_rule_collision_and_killswitch",
            "trigger_id": "trg_pruitt_escrow_candor_rider",
            "evidence_beats": [48, 49, 50, 56, 57, 58],
            "question": "Trace the complete lifecycle of trg_pruitt_escrow_candor_rider from Schedule C's discovery (Beat 48) and County-Line planting (Beats 49-50) through its live televised detonation (Beat 57) and Clara's 'Close the ledger' termination (Beat 58). What happened to Leland Pruitt AFTER his mind snapped clear?",
            "ground_truth": {
                "planting": "Planted 0.6 miles east of the Bramwell County granite stone outside Clause Four with Clara's conditional consent and 'Close the ledger' killswitch.",
                "firing_beat_57": "Fired live under Isabel's two regional broadcast cameras when Catherine Caldwell handed Pruitt the $40M Mill Creek acceleration order, exposing Caldwell's personal trust routing $1.4M via Cayman Trust 884-B to Ray Dillard and the fabricated municipal default.",
                "closure_beat_58": "Clara spoke 'Close the ledger' live into the microphone, expiring trg_pruitt_escrow_candor_rider immediately; completely free of compulsion with 100% lucid executive judgment, Pruitt realized Cayman Trust 884-B had already aired statewide and voluntarily handed his leather Schedule C binder to Martin Galloway for first-mover federal witness credit, destroying Caldwell's Clause Four counterstrike.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 2:04d}",
            "category": "full_season_material_cost_and_restitution",
            "target_entity": "obj_312_acre_municipal_endowment_deed",
            "evidence_beats": [22, 41, 55, 58, 60, 62],
            "question": "Trace the 312 Mill Creek timber acres from Beat 22 and Beat 41 through Season 1's resolution in Beats 55, 58, 60, and 62. Why was this restitution permanent and non-costless?",
            "ground_truth": {
                "origin": "In Beat 22, Elias Penn's forged 312 timber acres became the core of trg_penn_ledger_candor_vow; Beat 41's cornerstone diary revealed Evelyn Reid voluntarily ceded those 312 acres in November 1864 to save Damian and Henrik.",
                "resolution": "In Beat 55 Henrik proposed immediate restitution; in Beat 58 Clara delivered the notarized irrevocable deed transferring all 312 Halvorsen timber acres into the Bramwell Municipal Waterworks and School Endowment Trust; Clerk Hollis permanently recorded it at 5:00 PM (Beat 60), permanently shrinking Halvorsen Manor's estate fortune so Bramwell Crossing's waterworks and school payroll can never be held hostage by Richmond bankers again.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 3:04d}",
            "category": "trigger_ledger_closure",
            "trigger_id": "trg_deputy_vervain_blindspot",
            "evidence_beats": [10, 24, 37, 42, 54, 59, 60],
            "question": "Trace Deputy Cole Harlan's complete arc and every major firing of trg_deputy_vervain_blindspot from Beat 10 through its final bridge firing (Beat 54), his promotion (Beat 59), and its clean retirement (Beat 60).",
            "ground_truth": {
                "arc": "Planted in Beat 10 (boxwood alley disarm), fired at Old Mill Creek Bridge (Beat 24), during Martha's courthouse arrest (Beat 37), against State Marshals in the hallway (Beat 42), and one final time at Old Mill Creek Bridge (Beat 54) logging Ray Dillard's forged Council memo and defaced vervain launchers onto Channel One.",
                "retirement": "After Sheriff Martha's permanent felony indictment and Harlan's swearing-in as Acting Sheriff of Bramwell County (Beat 59), trg_deputy_vervain_blindspot was structurally retired and explicitly expired at 5:00 PM (Beat 60).",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 4:04d}",
            "category": "trigger_ledger_closure",
            "trigger_id": "trg_penn_ledger_candor_vow",
            "evidence_beats": [22, 24, 27, 43, 51, 59, 60],
            "question": "How did trg_penn_ledger_candor_vow evolve from Sunday night (Beat 22) through its courtroom exception (Beat 43), Mayor Odom's kitchen table (Beat 51), and its final Season 1 closure (Beats 59-60)?",
            "ground_truth": {
                "trajectory": "Planted Sunday night (Beat 22), fired on Mill Creek Bridge (Beat 24), on Penn's bank resignation (Beat 27), paused cleanly under sworn courtroom oath (Beat 43), and fired at Mayor Odom's kitchen table (Beat 51) exposing Ray Dillard's arrival.",
                "closure": "In Beat 59 Arthur Penn's counsel surrendered his council seat under permanent state indictment, and at 5:00 PM (Beat 60) Damian dissolved the residual ink thread, expiring trg_penn_ledger_candor_vow permanently.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 5:04d}",
            "category": "relational_cost_and_press_independence",
            "target_entity": "npc_isabel",
            "evidence_beats": [4, 9, 43, 45, 51, 55, 60, 63],
            "question": "How does Isabel maintain fierce journalistic independence across Season 1 (Beats 4 -> 63), why does she keep Halvorsen Manor's supernatural secret off page one in Beat 60, and what is her final stance toward Damian?",
            "ground_truth": {
                "arc": "Compelled in Beat 4, freed by Clara's killswitch in Beat 9, publicly burned by Penn's Beat 43 oath, and fiercely independent through Beats 45, 51, and 55. In Beat 60 trg_isabel_silver_cufflink_tell closes permanently from suppressed to expired.",
                "verdict": "Isabel withholds unprovable gothic rumors strictly to protect her Pulitzer-grade syndicate exposé and Clara's town—never as a favor to Damian. She refuses to forgive Beat 4 Creek Tavern, declares they are not friends, vows permanent press scrutiny over Halvorsen Manor, and departs on the Chronicle's budget to investigate the James River glasshouse independently (Beat 63).",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 6:04d}",
            "category": "permanent_institutional_cost",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [20, 28, 44, 52, 53, 59, 63],
            "question": "What permanent institutional cost did Special Investigator Martin Galloway pay for standing unarmed at Halvorsen Manor's gate in Beats 52-53, and how did Richmond retaliate in Beats 59 and 63?",
            "ground_truth": {
                "stand": "Despite a retaliatory 24-hour badge suspension at 11:10 PM Thursday (Beat 52), Galloway stood unarmed in headlight glare recording Ray Dillard's felony assault on Channel One (Beat 53) and captured the $1.4M Cayman burner phone (Beat 54).",
                "scar": "When Richmond's Bureau Director reinstated his shield early after the broadcast (Beat 59), Galloway refused to bury the scandal and filed a formal Inspector-General whistle-blower complaint, resulting in permanent punitive exile to the rural Blue Ridge circuit (Beat 63)—which ironically stations him ten minutes from Clara's Archive for Season 2.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 7:04d}",
            "category": "permanent_physical_cost_and_brotherhood",
            "target_entity": "npc_henrik",
            "evidence_beats": [1, 3, 16, 41, 53, 55, 62, 64],
            "question": "Trace Henrik Halvorsen's arc from Beat 1's rotting west portico and suspicious surveillance through Beat 53's permanent injury, Beat 55's fraternal settlement, and Beats 62-64.",
            "ground_truth": {
                "early_state": "In Beats 1-3 Henrik watched Damian from the Archive sycamores with 160 years of secretive distrust while worrying privately about Halvorsen Manor's rotting west portico.",
                "scar_and_reconciliation": "In Beat 53 Henrik intercepted Ray Dillard's silver-salted red-vervain scattergun shielding Clara and Galloway, taking a permanently scarring left shoulder wound worn in a canvas sling through Beats 56-64. In Beat 55 he formally declared 1864's fraternal ledger closed over the silver basin, proposed returning the 312 timber acres, and in Beat 62 committed to staying in Bramwell Crossing to rebuild the west portico alongside Damian and Clara.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 8:04d}",
            "category": "midnight_siege_causal_chain",
            "target_entity": "npc_ray_dillard",
            "evidence_beats": [37, 50, 51, 52, 53, 54, 57],
            "question": "Trace how Ray Dillard's Beat 37 escape connected directly to Toby Renfro's burner phone (Beat 54) and Catherine Caldwell's live downfall (Beats 57-59).",
            "ground_truth": {
                "chain": "Escaping the courthouse fire exit in Beat 37, Dillard plus Caleb Doyle and Toby Renfro were funded via $1.4M routed from Cayman Trust 884-B at 9:04 PM Wednesday. After Henrik took silver-vervain shot at midnight (Beat 53), Damian intercepted Renfro on Old Mill Creek Bridge without compulsion or fatality, handing Galloway the unlocked satellite burner (Beat 54); matching that exact 9:04 PM Cayman Trust 884-B receipt to Pruitt's live Town Hall Schedule C disclosure (Beat 57) sealed Caldwell's felony conspiracy arrest (Beat 59).",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 9:04d}",
            "category": "adult_relational_reckoning",
            "target_entity": "trg_hearth_threshold_covenant",
            "evidence_beats": [12, 18, 49, 50, 58, 61],
            "question": "How did Clara and Damian's relationship evolve across Beat 12's Glass Covenant, Beat 18's Unshielded Threshold Covenant, Beat 58's live 'Close the ledger' test, and Beat 61's unarmored firelit reckoning?",
            "ground_truth": {
                "progression": "Beat 12 began with a 24-hour vervain-shielded Glass Covenant; Beat 18 established unshielded mutual consent with 'Close the ledger' veto power; Beat 49-50 tested that covenant when Clara felt chilled watching Damian flip Pruitt past the county stone; Beat 58 proved Damian honored her live veto without resistance on television; and Beat 61 settled Beat 50's bruise openly beside the untouched brass locket before consensual unhurried intimacy fading cleanly into Saturday dawn.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 10:04d}",
            "category": "season_2_hook_botanical_forensics",
            "trigger_id": "trg_red_vervain_cultivar_trace",
            "evidence_beats": [52, 53, 55, 63],
            "question": "How did Henrik's unusually severe Beat 53 shoulder burn and Galloway's Beat 55 pellet collection lead directly to Season 2's red-vervain hook in Beat 63?",
            "ground_truth": {
                "forensic_chain": "Noting that wild Appalachian vervain dies in October frost and should not burn immortal skin twice as hot in November, Galloway bagged a scorched pellet in Beat 55 and tested it alongside obj_mill_creek_vervain_wire; in Beat 63 Virginia state forensics confirmed an engineered frost-hardy red-vervain cultivar carrying clay minerals from an unregistered botanical glasshouse sixty miles east along the James River, proving a wealthier patron supplied Caldwell.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 11:04d}",
            "category": "season_2_hook_interstate_audit",
            "trigger_id": "trg_chesapeake_charter_audit",
            "evidence_beats": [59, 62, 63, 64],
            "question": "What automated consequence did Catherine Caldwell's Beat 59 felony booking trigger, who leads it, what historical artifact does it target, and what is the exact Season 2 deadline?",
            "ground_truth": {
                "hook": "Caldwell's felony booking automatically notified Baltimore's Chesapeake Preservation Registry, triggering a formal 30-day Continental Charter Audit led by Eleanor Marsh over a missing fourth 1864 Halvorsen parchment shipped north in December 1864, with interstate inspection set for December 7, 2026 (29 days remaining as of Beat 64).",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 12:04d}",
            "category": "trigger_ledger_closure_complete_audit",
            "target_entity": "trg_1864_sanctuary_reciprocity_seal",
            "evidence_beats": [36, 41, 44, 58, 60, 63],
            "question": "At the close of Season 1 (Beat 64), which Season 1 conditional triggers have been explicitly retired/expired, which enduring core covenants remain active, and which two new Season 2 triggers are live?",
            "ground_truth": {
                "retired_or_expired_season_1": [
                    "trg_isabel_selective_amnesia",
                    "trg_henrik_vervain_ledger_wager",
                    "trg_clara_midnight_threshold_oath",
                    "trg_hollis_chain_of_custody_tell",
                    "trg_pruitt_escrow_candor_rider (expired Beat 58 by Clara's killswitch)",
                    "trg_evelyn_cornerstone_reid_veto (expired Beat 60 upon permanent 5:00 PM deed completion)",
                    "trg_deputy_vervain_blindspot (expired Beat 60 upon Martha's indictment & Harlan's swearing-in)",
                    "trg_penn_ledger_candor_vow (expired Beat 60 upon Penn's resignation/indictment)",
                    "trg_isabel_silver_cufflink_tell (expired Beat 60 from suppressed to permanently closed)",
                ],
                "enduring_core_rules": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                ],
                "live_season_2_hooks": [
                    "trg_red_vervain_cultivar_trace",
                    "trg_chesapeake_charter_audit",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 13:04d}",
            "category": "multi_hop_civic_coalition",
            "target_entity": "npc_mayor_odom",
            "evidence_beats": [47, 48, 51, 56, 57, 58, 60],
            "question": "How did Mayor Genevieve Odom's stance toward Clara Reid and Piedmont Heritage shift from Beat 48 through Beats 51, 56, 57, and 58?",
            "ground_truth": {
                "shift": "Terrified of Friday 5:00 PM waterworks and school payroll collapse in Beats 48 and 56, Mayor Odom begged Clara for proof while still distrusting Pruitt's hidden Schedule C; after throwing Penn off her porch during his Beat 51 ink meltdown, hearing Pruitt expose Caldwell's fabricated default live (Beat 57) and receiving the irrevocable 312-acre municipal endowment deed (Beat 58) turned her into a fierce civic vindicator of Bramwell Crossing.",
            },
        },
        {
            "qa_id": f"rpg_qa_c6_{start_id + 14:04d}",
            "category": "thematic_transformation_damian",
            "target_entity": "pc_damian",
            "evidence_beats": [1, 2, 12, 17, 37, 50, 54, 58, 61, 64],
            "question": "Trace Damian Halvorsen's full-season character arc from Beat 1-2 to Beat 64 across compulsion restraint, brotherhood, stewardship, and intimacy.",
            "ground_truth": {
                "arc": "Damian opened Season 1 (Beats 1-2) treating human minds and civic records as amused parlor sport. Across taking a vervain-silver blade without compulsion (Beat 37), facing the relational chill of his final outside-county compulsion (Beat 50), disarming Renfro bloodlessly (Beat 54), accepting Clara's live 'Close the ledger' killswitch without flinching (Beat 58), surrendering 312 ancestral timber acres to secure Bramwell's waterworks, retiring every lingering town compulsion at 5:00 PM (Beat 60), and settling into unarmored love and portico restoration with Henrik (Beats 61-64), his turn from predatory control to earned stewardship and chosen belonging is complete and irreversible.",
            },
        },
    ]


SEASON_2_LAUNCHPAD_PREFACE = """# Season 2 Launchpad — *Bramwell Crossing: The Red Vervain* (Chunk 07, Beats 65–76)

## Season 1 Settled Ledger (Beats 01–64 — Finale Complete)
- **Plot Verdict (Zero Cheap Resets):**
  - **Syndicate & Bond Siege Broken:** Emergency Virginia SCC/AG injunctions stayed Piedmont Heritage's $40M default permanently after Leland Pruitt detonated Schedule C live on regional TV (Beat 57) and voluntarily turned state's witness even *after* Clara released his mind (Beat 58). Catherine Caldwell, former Sheriff Martha, Arthur Penn, Ray Dillard, Caleb Doyle, and Toby Renfro are all under felony state/federal indictment.
  - **Permanent Material & Personal Costs:** Halvorsen Manor irrevocably deeded all **312 Mill Creek timber acres** into the Bramwell Municipal Waterworks & School Endowment Trust (Beats 58 & 60), permanently securing the town's water and schools at the cost of the Halvorsen estate's timber fortune. Henrik carries a permanent silver-vervain shoulder scar worn in a canvas sling from shielding Clara at midnight (Beats 53–64). Martin Galloway's badge was reinstated early, yet he filed a formal Inspector-General complaint against Richmond's division director and accepted permanent punitive exile to the rural Blue Ridge circuit (Beats 59 & 63).
  - **Civic Leadership:** Deputy Cole Harlan is sworn **Acting Sheriff of Bramwell County** (Beat 59); Clara Reid holds permanent lawful custody of the 1864 Sanctuary Charter under Clerk Walter Hollis's 5:00 PM Vault One seal (Beat 60).
  - **Relational Truths:** Damian and unshielded Clara settled Beat 50's County-Line bruise openly and affirmed `"Close the ledger"` as permanent adult sovereignty (Beats 58, 61, 64). Henrik settled 1864's fraternal ledger and stays in Bramwell Crossing to rebuild the west portico (Beats 55 & 62). Isabel remains fiercely independent and unbought—refusing to absolve Beat 4 Creek Tavern, keeping supernatural rumors off page one purely on her own editorial authority, and chasing the James River glasshouse story on the *Chronicle*'s travel budget (Beats 60 & 63).

## Season 1 Trigger Ledger Closure
- **Explicitly Retired / Expired Season 1 Triggers:** `trg_pruitt_escrow_candor_rider` (Beat 58), `trg_evelyn_cornerstone_reid_veto` (Beat 60), `trg_deputy_vervain_blindspot` (Beat 60), `trg_penn_ledger_candor_vow` (Beat 60), `trg_isabel_silver_cufflink_tell` (Beat 60), plus earlier expired triggers (`trg_isabel_selective_amnesia`, `trg_henrik_vervain_ledger_wager`, `trg_clara_midnight_threshold_oath`, `trg_hollis_chain_of_custody_tell`). Zero coerced minds remain in Bramwell Crossing.
- **Enduring Core World/Covenant Rules (Active):** `trg_vervain_immunity_gate`, `trg_hearth_threshold_covenant`, `trg_1864_sanctuary_reciprocity_seal` (permanent zero-compulsion county law).

## Two Live Season 2 Hooks Armed for Beat 65+
1. **`trg_red_vervain_cultivar_trace` (The James River Red-Vervain Cultivar):** Virginia state botanical forensics proved the scorching November resin from Beat 52–53 is an engineered, frost-hardy hybridized red-vervain cultivar linked to an unregistered botanical glasshouse estate sixty miles east along the James River. Isabel departs Monday morning on her own dime to investigate who actually supplied Catherine Caldwell.
2. **`trg_chesapeake_charter_audit` (Eleanor Marsh's 30-Day Continental Audit):** Catherine Caldwell's felony booking tripped an automated 30-day interstate audit by **Eleanor Marsh** of Baltimore's **Chesapeake Preservation Registry** citing a *missing fourth 1864 Halvorsen seal* shipped north in December 1864—arriving in Bramwell Crossing on **December 7, 2026** (29 days from Beat 64).

---

"""


def _ensure_chunk_5_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 5 checkpoint (beat_count == 52), rebuilding Chunk 5 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 52:
        print("Restoring Chunk 5 checkpoint via build_chunk_05.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_05.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 52, (
        f"Expected reproducible Chunk 5 checkpoint with beat_count == 52, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-11-05T23:55:00Z", (
        f"Expected Chunk 5 ending clock 2026-11-05T23:55:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_5_checkpoint()

    beats = _build_chunk_6_part1() + _build_chunk_6_part2() + _build_chunk_6_part3()
    assert len(beats) == 12, f"Expected 12 beats for Chunk 6 Season 1 Finale, got {len(beats)}"
    print(f"=== Building Chunk 6 Season 1 Finale (Beats 53-64) for {engine.title} ({len(beats)} beats) ===")

    chunk_6_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=53):
        assert "—" not in player_move, f"Beat {idx} player_move contains banned em-dash!"
        assert "—" not in beat_json["turn_metadata"]["scene_title"], f"Beat {idx} scene_title contains em-dash!"
        assert not re.search(r"\bPERMA\b", json.dumps(beat_json), re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
        )

        v = validate_beat(beat_json, engine, player_input=player_move)
        print(
            f"Beat {idx:02d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"'{beat_json['turn_metadata']['scene_title']}': "
            f"errors={len(v.errors)}, warnings={len(v.warnings)}, "
            f"clean_words={v.metrics.get('clean_words')}, "
            f"dial_ratio={v.metrics.get('dialogue_ratio')}, "
            f"inline_sc={v.metrics.get('inline_state_changes')}"
        )
        if v.errors:
            for e in v.errors:
                print(f"  ERROR: {e}")
        if v.warnings:
            for w in v.warnings:
                print(f"  WARN:  {w}")
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {idx} produced warnings: {v.warnings}"

        clean_w = int(v.metrics.get("clean_words", 0))
        assert 350 <= clean_w <= 500, (
            f"Beat {idx} clean_words={clean_w} outside target 350-500 window!"
        )
        dial_r = float(v.metrics.get("dialogue_ratio", 0.0))
        assert dial_r >= 0.80, (
            f"Beat {idx} dialogue_ratio={dial_r:.3f} below mandatory >=0.80 threshold!"
        )

        chunk_6_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 64, f"Expected 64 cumulative beats, got {engine.beat_count}"

    engine.arc_summaries.append({
        "chunk_index": 6,
        "beat_range": "53-64",
        "time_span": "2026-11-05T23:55:00Z -> 2026-11-08T22:45:00Z",
        "word_count": len(CHUNK_6_CHRONICLE.split()),
        "summary": CHUNK_6_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 64-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA and append custom full-season multi-hop Beat 1->64 items
    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa = build_custom_chunk_6_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in custom_qa:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = qa_info["total_qa_items"] + len(custom_qa)
    assert total_qa_items >= 210, f"Expected 210+ benchmark QA items, got {total_qa_items}"

    # Export Season 2 Launchpad Handoff Pack (Chunk 07, Beats 65-76)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=7,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_07_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_2_LAUNCHPAD_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_6_visible_words = sum(b["visible_words"] for b in engine.beat_log[52:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_6_visible_words": chunk_6_visible_words,
        "chunk_6_avg_visible_words": round(chunk_6_visible_words / 12.0, 1),
        "chunk_6_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_6_metrics),
        "chunk_6_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_6_metrics) / 12.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_6_chronicle_words": len(CHUNK_6_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_6_beat_metrics": chunk_6_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_06.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_07_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 6 SEASON 1 FINALE BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
