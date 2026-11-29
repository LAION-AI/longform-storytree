"""Build Chunk 12 -- Season 3 Act II: The Three-Mile Line & Nassau Admiralty Court (Beats 145-160)
for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 11 Season 3 Act I checkpoint
(`beat_count == 144` via `RPGStateEngine.load_checkpoint(OUT_DIR)` --
automatically rebuilding Chunk 11 if needed), advances 16 sequential beats
(Beats 145-160) from Saturday, Dec 26, 2026 (7:19 PM) through Thursday, Dec 31, 2026 (8:15 PM),
validates every beat with zero errors, zero warnings, 350-500 visible screenplay words,
and >=0.80 dialogue ratio, folds world/mind/narrative state deterministically, resolves
Charleston's Wharf 14 lockout cleanly while planting 2 new intricate Nassau admiralty/collateral
triggers and colliding active triggers live, appends a ~140-word Chunk 12 chronicle summary to
`engine.arc_summaries`, and exports:
  - world_state.json (160 cumulative beats)
  - beats.jsonl (160 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 160 beats, zero em-dashes)
  - benchmark_qa.jsonl (cumulative auto + Chunk 6/7/8/9/10/11/12 cross-season QA items)
  - chunk_13_handoff.md (Season 3 Act III handoff brief for Beats 161-176)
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


def _build_chunk_12_part1() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 145-148 (Six Minutes to Fort Sumter, Past the Three-Mile Buoy, Eight O'Clock on the Battery, The Bahamian Docket)."""

    # =========================================================================
    # BEAT 145: Six Minutes to Fort Sumter (Saturday, Dec 26, 2026 | 7:19 PM)
    # =========================================================================
    move_145 = (
        "Four minutes after Wharf Fourteen's vault opened onto wet sea-grape and a fractured "
        "brass shard, I brace calmly beside unshielded Clara near the steel bow rail of Port "
        "Authority Pilot Cutter Ashley as veteran Charleston harbor pilot Captain Devon Kemp "
        "pushes twin diesels hard through winter fog beside Graham Pinckney, Simone Duval, and "
        "the Charleston County Deputy Marshal. Keeping both hands open on the wet iron rail with "
        "zero compulsion as Coast Guard searchlights cut across Bayshore's dark Bahamian launch "
        "four hundred yards shy of Fort Sumter's three-mile federal admiralty buoy, I watch "
        "Celeste Bain lift a crimson-taped diplomatic courier pouch straight into the floodbeam "
        "while Owen Gallagher hesitates beside her cabin hatch."
    )
    beat_145 = {
        "turn_metadata": {
            "beat_id": 145,
            "scene_title": "Six Minutes to Fort Sumter",
            "location_id": "loc_charleston_pilot_cutter_deck",
            "in_world_timestamp": "2026-12-26T19:19:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 | 7:19 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4m from Saturday 2026-12-26T19:15:00Z (Beat 144) to 2026-12-26T19:19:00Z; grounded aboard Port Authority Pilot Cutter Ashley in Charleston outer channel.",
            "why_cut_here": "Pays off Beat 144's ten-minute maritime cliffhanger immediately without cheap action-movie rescue: Celeste Bain counters Simone Duval's Coast Guard intercept with an airtight Bahamian diplomatic courier seal 400 yards before the three-mile line, while Clara plants the first sharp crack in St. Michaels custodian Owen Gallagher's resolve.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Pinckney, Clara, and Simone Duval want Coast Guard Harbor Control to board Bayshore's launch before it clears the three-mile admiralty buoy; Celeste Bain wants unimpeded sovereign passage carrying the authentic 1864 Redemption Ledger and Sixth Seal to Nassau.",
                    "what_if_they_fail": "Once Bayshore clears the three-mile buoy into international waters, U.S. county marshals lose physical seizure power and the entire fight shifts onto Bayshore's home court in Nassau.",
                    "why_now": "Four hundred yards and six minutes remain before the blinking red three-mile buoy past Fort Sumter.",
                },
                "value_charge_flip": "harbor_intercept_leverage: urgent_pursuit -> legally_blocked_at_channel_edge",
                "active_opposition_and_clock": "Celeste Bain's Bahamian diplomatic courier pouch blocking Coast Guard boarding; 6 minutes to the three-mile line; 41 minutes to Delacroix's 8:00 PM schism ballot.",
                "someone_behaves_badly": "Victor Delacroix leans out over Bayshore's stern rail with smug Lowcountry cruelty, mocking Graham Pinckney's deputy marshal and reminding Simone Duval she cannot touch a foreign diplomatic flag.",
            },
            "core_problem": "Physical proximity is useless against international maritime law when Bain anticipated Coast Guard hailing and brought Bahamian diplomatic courier seals.",
            "pressure_and_dilemma": "Damian could leap twenty feet across black swell onto Bain's deck and rip the box away by immortal speed, shattering Clause Four, Coast Guard witness logs, and every ounce of daylight legitimacy; staying lawful means watching the genuine 1864 proof cross the three-mile line.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Bain, Delacroix, Gallagher, and Pinckney are all vervain-steeped while Clara and Simone Duval stand unshielded on open deck.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian keeps both hands flat on the wet iron rail with zero compulsion on Captain Kemp, Simone Duval, or Coast Guard officers.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bramwell's permanent charter and Virginia daylight standing depend on keeping this maritime pursuit strictly lawful.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix flaunts his defection openly while St. Michaels's Owen Gallagher visibly wavers hearing Clara cite St. Michaels's 1864 Maryland charter.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "The authentic Nov 1864 Alloy Pour III Sixth Seal sits locked inside Bain's crimson-taped Bahamian diplomatic dispatch box.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Bain uses diplomatic sovereign transit to lock the genuine 1864 satisfaction wax away before the Jan 5 recoupment deadline.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Simone Duval's Port Authority felony intercept forces Coast Guard Channel 16 onto the hull, creating an official federal maritime log even without boarding.",
                },
            ],
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Her crimson Bahamian Ministry of Maritime Affairs Diplomatic Pouch Seal forbids forcible Coast Guard search absent a U.S. State Department waiver",
                        "She is four hundred yards and under six minutes from clearing the three-mile federal admiralty buoy aboard Coral Sovereign",
                    ],
                    "falsely_believes": [
                        "Owen Gallagher is wholly committed to Bayshore's offshore sanctuary"
                    ],
                    "hides": [
                        "Cool vigilance noting Julian Brooks's name never left Pinckney's radio -- she suspects Brooks already found the vault-floor wax shard"
                    ],
                    "must_not_know": [
                        "That Julian Brooks already proved her Mills House parlor medallion carries 0.4% modern electrolytic copper"
                    ],
                    "nested_tom": [
                        "Bain believes Pinckney thinks Coast Guard Channel 16 can still physically seize the dispatch box before Fort Sumter's outer buoy"
                    ],
                },
                "npc_owen_gallagher": {
                    "knows": [
                        "Bayshore holds St. Michaels's defaulted 1998 seawall reconstruction bonds, which is why he stepped onto this launch",
                        "He was told Wharf 14's ledger merely confirmed Bayshore's lawful 1864 title, NOT that Delacroix sliced a stolen heritage vault sixty minutes ahead of a Deputy Marshal",
                    ],
                    "falsely_believes": [
                        "Celeste Bain's Mills House medallion is the authentic 1864 Sixth Seal"
                    ],
                    "hides": [
                        "Sudden cold regret hearing Clara shout across the dark water that Delacroix left a felony crime scene behind"
                    ],
                    "must_not_know": [
                        "That Bayshore's parlor medallion is a 1920s counterfeit and Bottomry Bond VI was paid off in 1864"
                    ],
                },
                "npc_simone_duval": {
                    "knows": [
                        "Coast Guard Sector Charleston logged her Port Authority felony theft alert on Channel 16, yet cannot board a Bahamian diplomatic courier pouch without State Department clearance",
                        "Captain Devon Kemp is keeping the pilot cutter cleanly inside federal safety spacing",
                    ],
                    "falsely_believes": [
                        "Damian is holding back purely out of respect for Coast Guard jurisdiction"
                    ],
                    "hides": [
                        "Fierce pride staring straight back at Delacroix's taunts without flinching"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian Halvorsen"
                    ],
                },
            },
            "cause_and_effect": "Beat 144 (Pinckney ordered Simone Duval onto Coast Guard Channel 16 as Bain's launch eased off Wharf 14) -> Because Port Pilot Cutter Ashley closes within forty feet before Fort Sumter's outer buoy and Bain blocks physical boarding with a Bahamian diplomatic courier seal -> Coast Guard stands down under international protocol while Clara's direct challenge shakes Owen Gallagher and forces Bain's vessel registry onto official federal record.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Order armed mercenaries to shoot at the pilot cutter.",
                    "original_chosen_reaction": "Calmly lift a crimson-sealed Bahamian diplomatic courier pouch into the Coast Guard floodlight and quote Article 27 maritime courier immunity verbatim so federal officers must hold fire by law.",
                    "new_light_reframe": "Elevates Bain into a chilling sovereign-law strategist who beats Coast Guard guns with treaty ink.",
                    "voice_fingerprint_check": "Unruffled Bahamian-Oxford admiralty counsel precision.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Act like a cartoon henchman cheering Delacroix on.",
                    "original_chosen_reaction": "Step half a pace out of the cabin hatch looking visibly jarred when Pinckney names a Charleston Deputy Marshal and Clara cites St. Michaels's 1864 honor, before Bain calmly nudges him back behind teak doors.",
                    "new_light_reframe": "Plants Gallagher's human conscience and vulnerability immediately for Nassau Act II.",
                    "voice_fingerprint_check": "Tight, conflicted Chesapeake maritime-town custodian cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Predatory reflex measuring the forty-foot black swell between decks with effortless certainty, countered cleanly by chosen restraint beside unshielded Clara.",
                    "whole_life_pressure": "Cold salt spray soaking his wool coat sleeves as six minutes tick down toward international waters.",
                    "sensory_perceptions": {
                        "sight": "Harsh halogen floodbeam cutting thick gray fog onto Celeste Bain's crimson-taped Bahamian diplomatic pouch and Owen Gallagher's pale face beside the teak cabin door.",
                        "hearing": "Twin marine diesels hammering deep, VHF Channel 16 crackling crisp from the wheelhouse, and Delacroix's amplified voice echoing off wet steel.",
                        "touch_and_kinesthetics": "Pitching steel deck solid beneath his boots and freezing spray stinging his open hands.",
                        "smell": "Marine diesel exhaust, cold Atlantic brine, and wet iron.",
                        "taste": "Sharp ocean salt.",
                    },
                    "triggered_memories": [
                        "Choosing restraint on the wet Charleston pier alley two days ago when unshielded Simone Duval stood two feet away."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-still maritime focus",
                        "hidden_underlying_emotion": "Controlled admiration for Bain's diplomatic shield paired with sharp tactical notice of Owen Gallagher's hesitation",
                    },
                    "needs": ["Keep the intercept strictly inside federal daylight law while locking down every piece of identification before Bain clears the three-mile line"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Iron diplomatic poise holding steady as the cutter surges forty feet off her port quarter.",
                    "whole_life_pressure": "Keeping Owen Gallagher quiet inside the cabin until Coral Sovereign crosses the three-mile buoy.",
                    "sensory_perceptions": {
                        "sight": "Floodlights glaring off wet deck brass and Damian's motionless hands resting visibly on the cutter's rail.",
                        "hearing": "Coast Guard Sector Charleston acknowledging her diplomatic pouch serial over Channel 16.",
                        "touch_and_kinesthetics": "Cold brass dispatch handle firm inside her gloved hand.",
                        "smell": "Diesel fumes, salt spray, and dried vervain.",
                        "taste": "Cold brine.",
                    },
                    "triggered_memories": ["Briefing Hugh Albury in Nassau before boarding her Tuesday Dulles flight."],
                    "emotions": {
                        "surface_emotion": "Polished sovereign composure",
                        "hidden_underlying_emotion": "Sharp irritation catching Owen Gallagher flinch at Clara's voice",
                    },
                    "needs": ["Keep Coast Guard boarding halted by treaty protocol for five more minutes until clearing the outer buoy"],
                    "intentions": "Invoke Bahamian diplomatic courier immunity cleanly on Channel 16 and pull Gallagher back inside the cabin.",
                    "internal_monologue": "Damian Halvorsen did not leap the rail; Grant Whitaker really was right about their restraint. Good, because diplomatic immunity holds the Coast Guard for five more minutes, and Gallagher needs to stay away from that archivist's voice right now.",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Blazing Charleston pride colliding head-on with federal maritime jurisdiction limits.",
                    "whole_life_pressure": "Less than forty minutes left to convene his Battery quorum before Delacroix's 8:00 PM schism clock.",
                    "sensory_perceptions": {
                        "sight": "Victor Delacroix leaning smugly over a Bahamian stern rail holding Charleston's stolen vault heritage.",
                        "hearing": "Captain Devon Kemp throttling back under Coast Guard stand-down orders.",
                        "touch_and_kinesthetics": "Gloved knuckles gripping the wet bridge stanchion.",
                        "smell": "Cold harbor fog and diesel.",
                        "taste": "Salt mist.",
                    },
                    "triggered_memories": ["Signing his Section Seven writ cleanly on Christmas afternoon."],
                    "emotions": {
                        "surface_emotion": "Steely Lowcountry fury",
                        "hidden_underlying_emotion": "Bitter sting realizing Delacroix prepared an offshore diplomatic exit days ago",
                    },
                    "needs": ["Force every hull serial and witness identification onto federal Coast Guard Channel 16 record"],
                    "intentions": "Demand Captain Kemp hold alongside until the Deputy Marshal logs Coral Sovereign's diplomatic claim verbatim.",
                    "internal_monologue": "A Bahamian diplomatic pouch on my own harbor channel! Victor sold Charleston's vault straight under a foreign flag. Fine, log every serial number on Channel Sixteen, Devon, because Victor Delacroix never sets foot on the Battery again.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Razor observational instinct spotting the exact human fault line aboard Bain's launch.",
                    "whole_life_pressure": "Keeping Brooks's sealed 1864 brass wax shard bone-dry inside her inner coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher stepping half-visible into the halogen glare, staring shocked at Pinckney's Deputy Marshal badge.",
                        "hearing": "Coast Guard dispatch ordering Captain Kemp to maintain twenty-yard non-boarding clearance.",
                        "touch_and_kinesthetics": "Freezing harbor mist slicking her unshielded collar while Damian stands rock-steady beside her shoulder.",
                        "smell": "Salt spray, wet wool, and diesel.",
                        "taste": "Cold brine.",
                    },
                    "triggered_memories": ["Watching Margaret Fenwick break from Grant Whitaker once she saw the real 1864 record in Bramwell."],
                    "emotions": {
                        "surface_emotion": "Clear-voiced, unflinching command",
                        "hidden_underlying_emotion": "Electric tactical spark realizing Owen Gallagher did not know Wharf 14 was looted under felony theft",
                    },
                    "needs": ["Plant unmistakable daylight doubt straight into Owen Gallagher before the launch clears the buoy"],
                    "intentions": "Call out directly to Owen Gallagher across the fog naming the Deputy Marshal, the 1920s reproduction medallion, and St. Michaels's 1864 honor.",
                    "internal_monologue": "Look at Owen Gallagher's face in that floodbeam; he had no idea Victor sliced a vault sixty minutes ahead of a county marshal. Bain can hold off the Coast Guard with treaty tape, yet she cannot stop Gallagher from hearing one clean truth before Nassau.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless investigative adrenaline working a stabilized telephoto lens off Wharf 14's crane pier.",
                    "whole_life_pressure": "Battery indicator blinking red in damp salt fog while capturing clean court-grade stills.",
                    "sensory_perceptions": {
                        "sight": "Halogen searchlights illuminating Coral Sovereign's stern nameplate and Owen Gallagher's face through her 400mm glass.",
                        "hearing": "Harbor VHF crackle clipped to her collar.",
                        "touch_and_kinesthetics": "Cold magnesium camera body steady on the pier bollard.",
                        "smell": "Wet creosote pilings and salt fog.",
                        "taste": "Cold harbor mist.",
                    },
                    "triggered_memories": ["Shooting Dean Carver's bridge surrender and Hannah Greer's subpoena."],
                    "emotions": {
                        "surface_emotion": "Razor bureau focus",
                        "hidden_underlying_emotion": "Fierce satisfaction capturing hard photographic proof no diplomat can erase",
                    },
                    "needs": ["Lock high-resolution frames of the hull registry, diplomatic pouch serial, and Gallagher's face"],
                    "intentions": "Transmit verified stills straight to her four-paper Atlantic bureau cloud server and radio Pinckney.",
                    "internal_monologue": "Got the hull nameplate Coral Sovereign, got Delacroix grinning beside a stolen ledger, and got St. Michaels's Owen Gallagher crisp under Coast Guard lights. Let Nassau try denying this tomorrow.",
                    "offscreen_activity": "Photographs Coral Sovereign's Bahamian hull registration, diplomatic pouch markings, and Owen Gallagher's face under Coast Guard floodlights from Wharf 14's crane apron.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. CHARLESTON HARBOR PILOT CUTTER - NIGHT\n\n"
                "Cold spray whips across Pilot Cutter Ashley as CAPTAIN DEVON KEMP holds forty feet off Bayshore's dark launch Coral Sovereign under blinding Coast Guard searchlights. Four hundred yards ahead, the red three-mile admiralty buoy blinks through winter fog. On Bayshore's stern, CELESTE BAIN raises a crimson-taped Bahamian courier seal beside VICTOR DELACROIX while St. Michaels's OWEN GALLAGHER peers startled from the teak cabin hatch. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_owen_gallagher",
                    50,
                    {
                        "location": "bayshore_motor_launch_charleston_harbor",
                        "age": 54,
                        "role": "st_michaels_sanctuary_custodian",
                        "vervain_protected": True,
                        "emotional": "startled_unease_seeing_charleston_deputy_marshal",
                    },
                    "St. Michaels custodian Owen Gallagher steps into Coast Guard floodlights visibly jarred to see Charleston's Deputy Marshal pursuing a stolen vault ledger",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "(over VHF bullhorn, crisp and dry)\n"
                "Coast Guard Sector Charleston, vessel Coral Sovereign declares Bahamian Ministry of Maritime Affairs Diplomatic Courier Pouch four-zero-seven under Vienna and bilateral maritime protocol. Forcible boarding absent a signed U.S. State Department waiver violates sovereign transit. Confirm your stand-down on Channel Sixteen.\n\n"
                "Wheelhouse radio crackles harsh beside SIMONE DUVAL and GRAHAM PINCKNEY.\n\n"
                "COAST GUARD DISPATCH (V.O.)\n"
                "Pilot Cutter Ashley, Sector Charleston confirms Bahamian diplomatic registry active. Maintain twenty-yard non-boarding clearance until State Department legal responds. Log hull serial and witness report.\n\n"
                "CAPTAIN DEVON KEMP\n"
                "Heard clear, Sector Charleston; throttling down twenty yards out. Sorry, Mr. Pinckney, I am not ramming a diplomatic flag under Coast Guard lights!\n\n"
                "VICTOR DELACROIX leans smoothly across Bayshore's wet rail, smirking straight across dark swell at Pinckney and Duval.\n\n"
                "VICTOR DELACROIX\n"
                "Lovely winter cruise, Graham! Tell Miss Duval her little port badge stops dead at the foam line, and thank your Virginia houseguests for showing me how fast Nassau clears a fourteen-million-dollar note!\n\n"
                "Unshielded CLARA steps cleanly beside Damian's motionless hands on the wet bow rail, cupping both palms around her mouth and aiming her clear voice straight past Delacroix at the pale man beside the hatch.\n\n"
                "CLARA\n"
                "Owen Gallagher! Did Victor tell you he sliced Charleston's eighteen sixty-four iron vault sixty minutes ahead of a County Deputy Marshal, or that Julian Brooks proved Celeste Bain's Brass Medallion is a nineteen-twenties electrolytic-copper counterfeit? Look at the marshal's badge on our deck before that buoy passes!\n\n"
                "Gallagher freezes dead on the cabin threshold, staring sharp at Bain's gloved hand. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_owen_gallagher",
                    50,
                    {
                        "knowledge_gained": "heard_clara_claim_wharf_14_was_sliced_illegally_and_bain_medallion_is_1920s_copy",
                        "emotional": "startled_unease_seeing_charleston_deputy_marshal -> shaken_suspicion",
                    },
                    "Clara exposes Wharf 14's felony vault breach and Bain's counterfeit medallion directly to Owen Gallagher across the channel",
                )
                + "\n\n"
                "OWEN GALLAGHER\n"
                "Wait a second, Counselor! You told me Victor held clear South Carolina trustee title to pull that ledger, and you swore your Sixth Seal was Thomas Hargrave's eighteen sixty-four melt!\n\n"
                "CELESTE BAIN smoothly steps between Gallagher and the floodbeam, guiding him coolly back inside the lit cabin.\n\n"
                "CELESTE BAIN\n"
                "Inside out of the spray, Mr. Gallagher; provincial archivists shout anything when they lose a harbor. Three hundred yards to the buoy, Captain; take us cleanly into open Atlantic water."
            )
        },
        "player_handoff": {
            "active_dilemma": "Celeste Bain's Bahamian diplomatic courier seal just forced Coast Guard Sector Charleston to halt physical boarding 300 yards shy of the three-mile buoy, yet Clara's direct challenge visibly rattled St. Michaels's Owen Gallagher.",
            "prompt": "Advance seven minutes to 7:26 PM as Coral Sovereign clears the blinking red three-mile buoy into international waters, locking down every federal log and Isabel's pier surveillance before racing back for Graham Pinckney's 8:00 PM Battery vote.",
        },
    }

    # =========================================================================
    # BEAT 146: Past the Three-Mile Buoy (Saturday, Dec 26, 2026 | 7:26 PM)
    # =========================================================================
    move_146 = (
        "Seven minutes later at seven-twenty-six Saturday night as Coral Sovereign's twin stern "
        "lights vanish past the blinking red three-mile federal admiralty buoy into deep Atlantic "
        "fog, I remain steady beside unshielded Clara on Pilot Cutter Ashley's spray-wet aft deck "
        "with hands empty and zero compulsion while Captain Devon Kemp swings our bow back toward "
        "Charleston's skyline. Watching Graham Pinckney's County Deputy Marshal seal Julian "
        "Brooks's genuine eighteen sixty-four Alloy Pour Three wax shard beside Coast Guard "
        "Channel Sixteen's diplomatic intercept log, I listen calmly as Isabel's radio bursts "
        "sharp from Wharf Fourteen's crane pier."
    )
    beat_146 = {
        "turn_metadata": {
            "beat_id": 146,
            "scene_title": "Past the Three-Mile Buoy",
            "location_id": "loc_charleston_pilot_cutter_deck",
            "in_world_timestamp": "2026-12-26T19:26:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 | 7:26 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from 2026-12-26T19:19:00Z to 2026-12-26T19:26:00Z; grounded aboard Pilot Cutter Ashley turning back past Fort Sumter.",
            "why_cut_here": "Pays off the real cost of staying lawful (Bain escapes into international waters with the authentic 1864 Redemption Ledger and true Sixth Seal) while rewarding daylight discipline with hard admissible weapons: federal Channel 16 diplomatic transit logs, Deputy Marshal wax-shard custody, and Isabel's crisp telephoto proof of Gallagher and Pouch 407.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Pinckney and Clara want an airtight interstate felony conversion packet before Charleston's 8:00 PM Battery vote; Pinckney's bruised pride clashes with Baltimore's oversight as he demands why St. Michaels slipped.",
                    "what_if_they_fail": "Without hard federal registry numbers and Isabel's pier frames, Nassau can claim Wharf 14's ledger moved abroad voluntarily.",
                    "why_now": "Thirty-four minutes remain until Delacroix's 8:00 PM Southern Seaboard Schism deadline.",
                },
                "value_charge_flip": "tactical_loss: escaped_vessel -> documented_felony_trail_for_nassau",
                "active_opposition_and_clock": "Coral Sovereign cleared into international waters heading for Nassau; 34 minutes to 8:00 PM Battery vote; 10 days to Jan 5.",
                "someone_behaves_badly": "Graham Pinckney snaps sharply at Eleanor Marsh over VHF, blaming Baltimore's northern committee for ignoring St. Michaels's Owen Gallagher until he walked onto a Bahamian launch.",
            },
            "core_problem": "Bayshore physically holds the sole 1864 proof redeeming all seven charters outside U.S. territorial water, forcing Bramwell and Baltimore to pursue them onto foreign legal ground.",
            "pressure_and_dilemma": "Concede Charleston's schism panic at 8:00 PM OR lock Charleston solid tonight and fly straight into Bayshore's home court in Nassau.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Pinckney stays vervain-shielded while unshielded Clara and Simone Duval execute official harbor documentation.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion used on Captain Kemp, the Deputy Marshal, or Simone Duval even as Bain escaped.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clean daylight witness logs preserve Bramwell's spotless Season 2-3 standing.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix's flight over the three-mile line detonates any shred of legitimacy left in his 8:00 PM schism ballot.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Deputy Marshal evidence bag formally links the authentic Alloy Pour III brass shard to Bahamian Diplomatic Pouch 407.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Bain's offshore flight leaves ten days before January 5 to contest Bottomry Bond VI inside Nassau itself.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "Final 34 minutes before Pinckney's Battery Quorum convenes at 8:00 PM to permanently expel Delacroix and settle Wharf 14.",
                },
            ],
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Coral Sovereign cleared the three-mile line under Bahamian Diplomatic Pouch 407",
                        "His Charleston County Deputy Marshal officially logged Brooks's 1864 Pour Three wax shard and witnessed Delacroix's boast over bullhorn",
                    ],
                    "falsely_believes": [
                        "Eleanor Marsh neglected St. Michaels's finances out of northern complacency"
                    ],
                    "hides": [
                        "Grudging, stone-faced respect realizing Damian Halvorsen did not pull one reckless trick on his cutter even when Bain taunted him"
                    ],
                    "must_not_know": [
                        "That Bayshore privately bought St. Michaels's 1998 seawall bonds three months ago"
                    ],
                },
                "npc_simone_duval": {
                    "knows": [
                        "Coast Guard Sector Charleston issued Incident Reference CHS-1226-407 locking Coral Sovereign's departure time, hull registry, and diplomatic pouch declaration onto federal files",
                        "Her job and reputation are fully insulated by Isabel's retraction and the Bramwell-Tidewater conservation contract",
                    ],
                    "falsely_believes": [
                        "Her role finishes cleanly once she files her surveyor supplement at Pinckney's 8:00 PM meeting"
                    ],
                    "hides": [
                        "Fierce quiet relief standing dry-eyed beside Clara after watching Delacroix flee his own city"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian Halvorsen"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her 400mm camera captured Coral Sovereign's hull registration, Bahamian Diplomatic Pouch 407, Delacroix's face, and St. Michaels custodian Owen Gallagher standing right beside the sliced 1864 ledger",
                        "Her four-paper Atlantic bureau is already verifying Bahamian corporate directors behind Bayshore Maritime Holdings tonight",
                    ],
                    "falsely_believes": [
                        "Celeste Bain is the sole operational mastermind behind Bayshore's Charleston play"
                    ],
                    "hides": [
                        "Electric reporter's anticipation already checking morning flights out of Savannah and Charleston into Nassau"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 145 (Bain's Bahamian diplomatic pouch halted Coast Guard boarding 300 yards before the three-mile buoy) -> Because Coral Sovereign escapes into international water while Coast Guard logs Incident CHS-1226-407 and Isabel captures telephoto frames of Pouch 407 and Owen Gallagher -> Pinckney speeds back to Charleston's Battery with unbreakable felony conversion proof for the 8:00 PM trustee vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Dramatically swear eternal friendship to Damian and Eleanor Marsh.",
                    "original_chosen_reaction": "Bark sharp Lowcountry irritation at Eleanor Marsh over the radio for missing St. Michaels's drift, then pivot with unsentimental lawyerly steel straight into assembling felony conversion warrants before 8:00 PM.",
                    "new_light_reframe": "Keeps Pinckney prickly, authentic, and fiercely protective of Charleston's autonomy.",
                    "voice_fingerprint_check": "Crisp, patrician Charleston maritime trustee cadence.",
                },
                {
                    "character_id": "npc_simone_duval",
                    "obvious_cliche_reaction": "Tremble in relief now that the chase is over.",
                    "original_chosen_reaction": "Dictate federal Coast Guard Incident CHS-1226-407 into her waterproof field notebook with crisp surveyor precision, then hand Clara the duplicate carbon without asking permission.",
                    "new_light_reframe": "Shows Duval growing into her full uncoerced institutional strength.",
                    "voice_fingerprint_check": "Exact, practical South Carolina port-surveyor tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic focus already mapping Nassau's harbor courts ten steps past Fort Sumter's fog.",
                    "whole_life_pressure": "Saltwater dripping off his coat hem as thirty-four minutes tick toward Pinckney's 8:00 PM vote.",
                    "sensory_perceptions": {
                        "sight": "Red blinking three-mile buoy fading behind gray mist while Charleston's warm church steeples glow faintly ahead.",
                        "hearing": "Isabel's triumphant crisp voice cracking over Pinckney's handheld VHF and Captain Kemp's diesel pitch rising.",
                        "touch_and_kinesthetics": "Warm steady press of Clara's wool sleeve against his forearm on the rolling deck.",
                        "smell": "Diesel exhaust, wet canvas, and Atlantic salt.",
                        "taste": "Briny winter spray.",
                    },
                    "triggered_memories": [
                        "Watching Grant Whitaker's smug grin in Season 2 Hearing Room One just before County Asset Tag 409 flipped the board."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, measured composure",
                        "hidden_underlying_emotion": "Quiet tactical resolve knowing Owen Gallagher's hesitation on that stern deck just handed them a crack into Nassau",
                    },
                    "needs": ["Lock Charleston solid at 8:00 PM and verify every document before pursuing Bayshore to Nassau"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded Charleston honor fueling relentless legal counter-mobilization.",
                    "whole_life_pressure": "Three Battery trustees already waiting inside his drawing room ahead of the 8:00 PM gavel.",
                    "sensory_perceptions": {
                        "sight": "Empty dark Atlantic swell beyond the blinking red buoy.",
                        "hearing": "Eleanor Marsh responding crisp and cool over VHF from Wharf 14.",
                        "touch_and_kinesthetics": "Cold brass radio bezel tight in his gloved fist.",
                        "smell": "Salt mist and damp wool.",
                        "taste": "Harbor fog.",
                    },
                    "triggered_memories": ["Signing Section Seven believing the vault would open cleanly at seven."],
                    "emotions": {
                        "surface_emotion": "Acid, impatient command",
                        "hidden_underlying_emotion": "Grudging respect for how calmly Damian and Clara held their nerve on deck",
                    },
                    "needs": ["Convene his Battery trustees at 8:00 PM sharp and lock South Carolina felony warrants onto Delacroix"],
                    "intentions": "Snap at Marsh over St. Michaels, then secure Simone Duval's Coast Guard incident number and Isabel's frames.",
                    "internal_monologue": "Lost the launch by four hundred yards, yet we have Coast Guard Incident CHS-twelve-twenty-six-four-oh-seven, a County Deputy Marshal witness, and Miss Morales's camera frames. Victor Delacroix just burned every bridge he owns in South Carolina.",
                },
                {
                    "character_id": "npc_simone_duval",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years of maritime survey pride burning bright now that Brenton Hayes's leash snapped.",
                    "whole_life_pressure": "Getting her waterproof carbon filed cleanly before the Port Authority night clerk locks the annex.",
                    "sensory_perceptions": {
                        "sight": "Blue Coast Guard incident code inked crisp on her dry surveyor pad.",
                        "hearing": "Captain Kemp calling ten minutes to Wharf 14 slip.",
                        "touch_and_kinesthetics": "Steady deck vibration under rubber deck boots.",
                        "smell": "Marine fuel and sea brine.",
                        "taste": "Cold salt air.",
                    },
                    "triggered_memories": ["Delacroix's lawyer dropping a suspension warning onto her cedar desk two mornings ago."],
                    "emotions": {
                        "surface_emotion": "Crisp professional steadiness",
                        "hidden_underlying_emotion": "Quiet exhilaration watching truth outrun intimidation",
                    },
                    "needs": ["Hand Clara the certified Coast Guard log carbon and sign Pinckney's 8:00 PM Battery record"],
                    "intentions": "Deliver the exact federal incident reference and confirm Coral Sovereign's Bahamian registry number.",
                    "internal_monologue": "Incident CHS-twelve-twenty-six-four-oh-seven is stamped in federal harbor archives before Victor even clears the jetty. Nobody can claim that eighteen sixty-four ledger left Charleston legally.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archivist precision turning a tactical miss into an airtight international evidentiary chain.",
                    "whole_life_pressure": "Keeping the Deputy Marshal's sealed wax shard intact while mapping how to reach Owen Gallagher.",
                    "sensory_perceptions": {
                        "sight": "Red buoy fading into cold winter mist behind the cutter's white wake.",
                        "hearing": "Isabel's crisp triumphant voice echoing off the wheelhouse speaker.",
                        "touch_and_kinesthetics": "Warm wool shoulder leaning briefly into Damian's dry steadiness.",
                        "smell": "Cold salt spray and diesel.",
                        "taste": "Harbor mist.",
                    },
                    "triggered_memories": ["Seeing Owen Gallagher freeze dead in the floodbeam the second she named Brooks's 1920s copper assay."],
                    "emotions": {
                        "surface_emotion": "Alert, clear-eyed resolve",
                        "hidden_underlying_emotion": "Deep quiet gratitude that Damian chose daylight restraint over leaping forty feet across black water",
                    },
                    "needs": ["Anchor Charleston cleanly at 8:00 PM and build the Nassau evidentiary dossier tonight"],
                    "intentions": "Log Isabel's telephoto proof and point out Owen Gallagher's shock as Bayshore's sharpest weak link.",
                    "internal_monologue": "We lost the boat by three hundred yards, yet we stayed completely clean under Coast Guard floodlights and we watched Owen Gallagher crack the second he heard our chemist's name. Lock Charleston at eight, then follow Pouch Four-Oh-Seven straight to Nassau.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Glacial Baltimore discipline absorbing Pinckney's radio jab without losing focus for one second.",
                    "whole_life_pressure": "Connecting Margaret Fenwick in Annapolis and Thomas Okafor in Cape May for the 8:00 PM interstate conference.",
                    "sensory_perceptions": {
                        "sight": "Wharf 14's opened iron vault box sitting empty beneath amber dock lights beside Vivienne and Henrik.",
                        "hearing": "Pinckney's barbed radio voice cracking from the harbor.",
                        "touch_and_kinesthetics": "Cold VHF handset pressed firm against her gloved palm.",
                        "smell": "Wet brick, iron rust, and harbor fog.",
                        "taste": "Cold coastal mist.",
                    },
                    "triggered_memories": ["Grant Whitaker warning her in steel cuffs about who holds the Sixth Seal offshore."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental poise",
                        "hidden_underlying_emotion": "Sharp private dismay realizing St. Michaels's Owen Gallagher slipped past Baltimore's notice",
                    },
                    "needs": ["Hold Charleston and Savannah solidly inside the Registry at 8:00 PM and verify Nassau's admiralty filing rules"],
                    "intentions": "Answer Pinckney dryly on VHF and prepare his Battery townhouse table for 8:00 PM sharp.",
                    "internal_monologue": "Pinckney is right to sting me over St. Michaels; Baltimore missed whatever hook Bayshore sank into Owen Gallagher. Take the hit cleanly, lock Charleston at eight, and prepare for Bahamian admiralty court.",
                    "offscreen_activity": "Secures Wharf 14's opened iron box with Vivienne Hargrave, Julian Brooks, and Henrik while linking Annapolis and Cape May for Pinckney's 8:00 PM quorum.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. CHARLESTON OUTER CHANNEL - NIGHT\n\n"
                "Coral Sovereign's stern lamps vanish past the blinking red three-mile buoy into deep Atlantic fog. CAPTAIN DEVON KEMP swings Pilot Cutter Ashley cleanly back toward Charleston's spires as SIMONE DUVAL hands unshielded CLARA a blue carbon slip beside Damian and GRAHAM PINCKNEY.\n\n"
                "SIMONE DUVAL\n"
                "Coast Guard Incident Reference C-H-S twelve-twenty-six-four-oh-seven, stamped on federal Channel Sixteen, Miss Reid. Vessel Coral Sovereign, Bahamian Diplomatic Courier Pouch four-oh-seven, and the County Deputy Marshal's witnessed theft report of our eighteen sixty-four iron vault. Celeste Bain kept us off her deck, yet she cannot scrub a federal Coast Guard timestamp.\n\n"
                "Pinckney keys his handheld VHF sharply toward Wharf 14.\n\n"
                "GRAHAM PINCKNEY\n"
                "Eleanor, Coral Sovereign just cleared the three-mile buoy into international water under Bahamian diplomatic seal. And while your northern Registry spent November auditing Virginia, St. Michaels's Owen Gallagher climbed straight onto a Bay Street boat! You owe this coast a straight explanation at my house at eight sharp.\n\n"
                "ELEANOR MARSH (V.O.)\n"
                "(crisp over static)\n"
                "Fair hit, Graham; Baltimore missed whatever pressure Bayshore applied to Maryland, and I will own that cleanly in front of your trustees in thirty minutes. Your fellow Battery members, Lydia Brennan, Vivienne, Henrik, and Julian are already walking up your steps.\n\n"
                "ISABEL's brisk voice breaks cleanly onto Channel Nine from the crane pier. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {
                        "knowledge_gained": "captured_400mm_court_grade_frames_of_coral_sovereign_pouch_407_delacroix_and_gallagher",
                        "emotional": "fierce_unbought_regional_command -> razor_investigative_momentum",
                    },
                    "Isabel confirms high-resolution photographic proof of Coral Sovereign, Diplomatic Pouch 407, Delacroix, and Owen Gallagher under Coast Guard floodlights",
                )
                + "\n\n"
                "ISABEL (V.O.)\n"
                "Before anybody mourns the three-mile buoy, Clara, my four-hundred-millimeter lens caught crystal-clear frames under Coast Guard floodlights: Coral Sovereign's hull numbers, Diplomatic Pouch four-oh-seven, Victor Delacroix grinning beside the sliced ledger, AND St. Michaels custodian Owen Gallagher staring shocked straight at the Deputy Marshal. Every frame is already backed up on my four-paper bureau server.\n\n"
                "CAPTAIN DEVON KEMP\n"
                "Eight minutes to Wharf Fourteen slip, folks; hold the rail through this harbor chop.\n\n"
                "CLARA tucks Simone Duval's federal carbon neatly beside Julian Brooks's sealed 1864 brass wax shard, glancing once at Damian's dry, empty hands with quiet fierce parity.\n\n"
                "CLARA\n"
                "Zero shortcuts under Coast Guard floodlights, federal Channel Sixteen proof in my pocket, and did you see Owen Gallagher's face when I called out Julian's nineteen-twenties copper assay? Victor Delacroix sold Charleston for fourteen million dollars; Owen Gallagher walked onto that launch blind. Let us seal Pinckney's Battery vote at eight o'clock, then follow Pouch Four-Oh-Seven straight to Nassau."
            )
        },
        "player_handoff": {
            "active_dilemma": "Bayshore's launch cleared the three-mile federal line carrying the genuine 1864 Redemption Ledger and Sixth Seal, leaving thirty-four minutes before Delacroix's 8:00 PM schism deadline to lock Charleston cleanly inside Baltimore's Registry.",
            "prompt": "Advance thirty-nine minutes to 8:05 PM inside Graham Pinckney's Charleston Battery townhouse as Charleston's Battery trustees, Savannah, Annapolis, and Cape May render their formal 8:00 PM verdict on Victor Delacroix and Wharf 14.",
        },
    }

    # =========================================================================
    # BEAT 147: Eight O'Clock on the Battery (Saturday, Dec 26, 2026 | 8:05 PM)
    # =========================================================================
    move_147 = (
        "Thirty-nine minutes later at eight-oh-five Saturday night, five minutes past Victor "
        "Delacroix's scheduled Southern Seaboard Schism deadline, I stand quietly near the tall "
        "hearth inside Graham Pinckney's Charleston Battery townhouse beside Henrik with both hands "
        "visible and zero compulsion while unshielded Clara, Eleanor Marsh, Savannah's Lydia "
        "Brennan, Vivienne Hargrave, Julian Brooks, uncoerced Port Surveyor Simone Duval, and "
        "Isabel Morales surround the long mahogany library table. Listening calmly as Annapolis's "
        "Margaret Fenwick and Cape May's Thomas Okafor come live on speakerphone alongside "
        "Charleston's Battery trustees, I watch Graham Pinckney set his silver gavel down squarely "
        "over Delacroix's seventy-two-hour secession ballot."
    )
    beat_147 = {
        "turn_metadata": {
            "beat_id": 147,
            "scene_title": "Eight O'Clock on the Battery",
            "location_id": "loc_charleston_pinckney_townhouse",
            "in_world_timestamp": "2026-12-26T20:05:00Z",
            "in_world_day_label": "Saturday, Dec 26, 2026 | 8:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "39 minutes",
            "calendar_check": "Advances monotonically +39m from 2026-12-26T19:26:00Z to 2026-12-26T20:05:00Z; grounded inside Graham Pinckney's Charleston Battery townhouse five minutes past the 8:00 PM ballot deadline.",
            "why_cut_here": "Cleanly resolves Charleston's 72-hour schism trigger (`trg_charleston_wharf14_harbor_quarantine` expires explicitly!) as Charleston expels Victor Delacroix unanimously, locks Savannah/Annapolis/Cape May/Charleston/Bramwell together 5-to-1, and pivots the entire Atlantic board toward Nassau before January 5.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Pinckney and Eleanor Marsh want unanimous coastal ratification expelling Delacroix and authorizing felony conversion pursuit to Nassau; Margaret Fenwick wants hard assurance that Bayshore's Jan 5 lien cannot strip Annapolis or Charleston before the 1864 wax is recovered.",
                    "what_if_they_fail": "Any splintering among the five remaining coastal houses hands Bayshore an uncontested default on Tuesday, January 5.",
                    "why_now": "8:00 PM Saturday ballot clock just expired; nine days remain until January 5.",
                },
                "value_charge_flip": "charleston_schism_threat: acute_seaboard_split -> defeated_and_pivoted_offshore_to_nassau",
                "active_opposition_and_clock": "Bayshore carrying the authentic 1864 Redemption Ledger & Sixth Seal plus Owen Gallagher toward Nassau; 9 days left until Jan 5.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Charleston's domestic schism is defeated cleanly without a single forced mind, yet the sole physical 1864 proof protecting all seven charters is now heading across international water to Bay Street.",
            "pressure_and_dilemma": "Stay defensive inside U.S. courts waiting for January 5 default OR cross into Bahamian admiralty jurisdiction where Virginia's statutes cannot shield them.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "All Battery trustees, Marsh, Brennan, Fenwick, and Okafor remain vervain-steeped while Clara and Duval participate wholly unshielded.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised across the entire Charleston campaign; Pinckney explicitly notes Bramwell's spotless conduct.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bramwell's ratified Virginia charter, 312 acres, and $450,000 public endowment anchor Seaboard solidarity.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix's Southern Seaboard schism collapses inside Charleston and Savannah, leaving St. Michaels's Owen Gallagher as Bayshore's sole coastal hostage.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Brooks's verified 0.4% electrolytic-copper assay plus Wharf 14's wax shard form the core forensic challenge heading to Nassau.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Nine days remain until Jan 5 recoupment deadline unless Wharf 14's stolen 1864 Redemption Wax is recovered under admiralty seal.",
                },
                {
                    "trigger_id": "trg_charleston_wharf14_harbor_quarantine",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara", "npc_graham_pinckney", "npc_victor_delacroix", "npc_lydia_brennan", "npc_simone_duval"],
                    "interaction_or_collision": "8:00 PM Saturday deadline passes cleanly as Graham Pinckney's Battery Trustees vote unanimously to expel Victor Delacroix, ratify Charleston inside Baltimore's Registry under local autonomy, and file South Carolina felony theft warrants.",
                },
            ],
            "who_knows_what": {
                "npc_graham_pinckney": {
                    "knows": [
                        "Charleston's Battery Board voted unanimously at 8:00 PM to strip Victor Delacroix permanently and keep Charleston inside Eleanor Marsh's Chesapeake Registry under local Wharf 14 autonomy",
                        "South Carolina prosecutors are drafting felony heritage-conversion warrants targeting Delacroix and his dock counsel Brenton Hayes",
                    ],
                    "falsely_believes": [
                        "Federal felony warrants alone may pressure Delacroix fast enough from shore"
                    ],
                    "hides": [
                        "Dry, hard-won admiration finally offering Damian one brisk, unsentimental nod across the parlor"
                    ],
                    "must_not_know": [
                        "That Celeste Bain will file an In Rem Admiralty Escrow Order in Nassau at dawn tomorrow"
                    ],
                },
                "npc_margaret_fenwick": {
                    "knows": [
                        "Five coastal houses (Annapolis, Cape May, Bramwell, Savannah, and Charleston under Pinckney) now stand united against Bayshore",
                        "St. Michaels's Owen Gallagher left Charleston aboard Bayshore's launch, and she intends to alert St. Michaels's Maryland local trustees first thing Sunday morning",
                    ],
                    "falsely_believes": [
                        "Owen Gallagher defected purely out of greed like Delacroix"
                    ],
                    "hides": [
                        "Steel-cold Maryland anger at Gallagher embarrassing the northern bay"
                    ],
                    "must_not_know": [
                        "That Bayshore secretly bought St. Michaels's defaulted 1998 seawall bonds"
                    ],
                },
                "npc_vivienne_hargrave": {
                    "knows": [
                        "Her grandfather Thomas Hargrave's Nov 1864 Alloy Pour III Sixth Seal is now en route to Nassau alongside the stolen Cotton-Sterling Redemption Ledger",
                        "She is taking Thomas Hargrave's pour-book straight across the water with Clara and Julian Brooks so Bayshore cannot hide behind offshore brass",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Fierce quiet satisfaction seeing five coastal houses choose uncoerced solidarity"
                    ],
                    "must_not_know": [
                        "That Hugh Albury will counter-strike in Nassau using St. Michaels's original charter"
                    ],
                },
            },
            "cause_and_effect": "Beat 146 (Coast Guard logged Coral Sovereign's diplomatic transit and Isabel captured telephoto proof of Delacroix and Gallagher) -> Because Graham Pinckney's 8:00 PM Battery Quorum unanimously expels Delacroix, expires Wharf 14's lockout trigger cleanly, and unites five seaboard houses behind South Carolina felony warrants -> The domestic schism closes permanently and the coalition prepares to pursue Bayshore to Nassau.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_graham_pinckney",
                    "obvious_cliche_reaction": "Give a teary speech welcoming Damian as a brother.",
                    "original_chosen_reaction": "Strike the silver gavel cleanly once, announce Delacroix's unanimous expulsion and felony referral, and give Damian one brief, unsentimental Lowcountry nod acknowledging he kept every word without asking for affection.",
                    "new_light_reframe": "Feels earned, adult, and true to *The Wire*/*Succession* institutional alliances.",
                    "voice_fingerprint_check": "Commanding, economical Battery patrician cadence.",
                },
                {
                    "character_id": "npc_margaret_fenwick",
                    "obvious_cliche_reaction": "Panic about January 5.",
                    "original_chosen_reaction": "Cut through the speakerphone with crisp former-senator fire, pledging to put St. Michaels's local Maryland trustees on notice by sunrise so Owen Gallagher discovers his home dock does not belong to Bay Street.",
                    "new_light_reframe": "Activates Annapolis directly into the St. Michaels thread for Act II-III.",
                    "voice_fingerprint_check": "Razor-crisp former Maryland state senator voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet grounded equilibrium taking Pinckney's unsentimental nod as far higher currency than coerced applause.",
                    "whole_life_pressure": "Henrik rolling his damp scarred shoulder faintly beside the warm hearth after four cold days in coastal fog.",
                    "sensory_perceptions": {
                        "sight": "Silver gavel resting flat across the signed unanimous Charleston expulsion resolution while Simone Duval's federal Coast Guard log gleams under mahogany lamplight.",
                        "hearing": "Margaret Fenwick's razor Maryland voice crisp through the conference speaker beside Thomas Okafor's steady baritone.",
                        "touch_and_kinesthetics": "Warm oak hearth glow drying the cold salt off his sleeves.",
                        "smell": "Cedar fire smoke, dry parchment, and bitter Battery tea.",
                        "taste": "Clean warm air.",
                    },
                    "triggered_memories": [
                        "Thomas Okafor stamping Cape May's crest onto Beat 121's permanent charter after Bramwell held zero compulsion."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful poise",
                        "hidden_underlying_emotion": "Quiet earned pride watching Charleston expel Delacroix by its own free hand",
                    },
                    "needs": ["Hear how Baltimore and Charleston structure the legal jump to Nassau before January 5"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_graham_pinckney",
                    "entity_type": "human",
                    "unconscious_effects": "Relief and Lowcountry iron locking smoothly into place as Delacroix's vote dies.",
                    "whole_life_pressure": "Drafting South Carolina circuit felony affidavits with Charleston's solicitor before midnight.",
                    "sensory_perceptions": {
                        "sight": "Four local Battery trustees signing unanimous expulsion across cream rag paper.",
                        "hearing": "Lydia Brennan confirming Savannah's permanent signature.",
                        "touch_and_kinesthetics": "Heavy silver gavel cool in his dry palm.",
                        "smell": "Woodsmoke and fountain-pen ink.",
                        "taste": "Dry sherry he has not touched yet.",
                    },
                    "triggered_memories": ["Delacroix sneering over Bayshore's wet stern rail forty minutes ago."],
                    "emotions": {
                        "surface_emotion": "Crisp, unsentimental authority",
                        "hidden_underlying_emotion": "Grim satisfaction proving Charleston cleans its own wharf without northern force",
                    },
                    "needs": ["Enter Charleston's permanent expulsion of Delacroix and send felony conversion packets after Coral Sovereign"],
                    "intentions": "Declare the 72-hour schism ballot dead, formally close Wharf 14's lockout, and back Baltimore's Nassau pursuit.",
                    "internal_monologue": "Unanimous expulsion at eight sharp, zero northern compulsion, and Victor Delacroix's dock counsel Brenton Hayes faces state felony conspiracy Monday morning. Now let Nassau explain why diplomatic tape is guarding Charleston's stolen vault.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Steely institutional leadership locking five coastal houses into one front.",
                    "whole_life_pressure": "Waiting on Bahamian maritime counsel to check where Coral Sovereign docks at dawn.",
                    "sensory_perceptions": {
                        "sight": "Pinckney's signed resolution lying beside Brooks's spectral copper printout and Isabel's pier photographs.",
                        "hearing": "Margaret Fenwick pledging Maryland pressure on St. Michaels's local board.",
                        "touch_and_kinesthetics": "Crisp linen Registry seal steady under her fingers.",
                        "smell": "Cedar hearth warmth and wet wool.",
                        "taste": "Black tea.",
                    },
                    "triggered_memories": ["Season 2's six-custodian Quorum standing 4-2 against Grant Whitaker."],
                    "emotions": {
                        "surface_emotion": "Collected Baltimore command",
                        "hidden_underlying_emotion": "Fierce resolve to retrieve Wharf 14's 1864 Redemption Wax from Nassau before January 5",
                    },
                    "needs": ["Coordinate Charleston, Annapolis, Savannah, and Bramwell for tomorrow's Nassau legal notice"],
                    "intentions": "Enter Pinckney's permanent Charleston ratification and task everyone to meet at the Old Custom House annex tomorrow morning.",
                    "internal_monologue": "Five houses holding solid, Delacroix permanently stripped, and Julian's nineteen-twenties copper assay ready for open admiralty court. Wherever Celeste Bain lands at sunrise, Baltimore lands right behind her.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshielded focus tying every coastal proof into one clean timeline.",
                    "whole_life_pressure": "Checking in with Sheriff Cole Harlan and Clerk Walter Hollis in Virginia before crossing international borders.",
                    "sensory_perceptions": {
                        "sight": "Pinckney's brisk approving nod crossing the lamplit room straight to Damian.",
                        "hearing": "Thomas Okafor praising Bramwell's eighty-three-beat zero-compulsion streak through the speaker.",
                        "touch_and_kinesthetics": "Warm cedar heat soaking back into chilled fingers.",
                        "smell": "Hearth cedar and ink.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Beat 120 when Charleston's empty chair first signaled Delacroix's flight."],
                    "emotions": {
                        "surface_emotion": "Grounded, clear-eyed poise",
                        "hidden_underlying_emotion": "Quiet fierce determination knowing Nassau is the true crucible of Season 3",
                    },
                    "needs": ["Ensure Vault One stays locked tight in Virginia while preparing the full evidentiary packet for Nassau"],
                    "intentions": "Confirm Vault One's Virginia custody and remind Fenwick to approach St. Michaels's board carefully because Gallagher looked coerced, not eager.",
                    "internal_monologue": "Charleston's schism is dead at eight-oh-five without one forced mind. Now make sure Margaret does not burn Owen Gallagher before we find out what leash Bayshore put around St. Michaels.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. GRAHAM PINCKNEY'S BATTERY TOWNHOUSE - NIGHT\n\n"
                "Five minutes past eight, GRAHAM PINCKNEY strikes his silver gavel once across a signed parchment resolution surrounded by ELEANOR MARSH, LYDIA BRENNAN, VIVIENNE HARGRAVE, JULIAN BROOKS, SIMONE DUVAL, ISABEL, unshielded CLARA, HENRIK, and Damian, while MARGARET FENWICK and THOMAS OKAFOR crackle clear on the library speakerphone. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_charleston_wharf14_harbor_quarantine",
                    75,
                    {
                        "activation_status": "expired",
                        "intensity_level": "delacroix_expelled_unanimously_wharf_14_returned_to_charleston_battery",
                    },
                    "Pinckney's 8:00 PM Battery Quorum unanimously expels Victor Delacroix, lifts Wharf 14's lockout permanently, and ratifies Charleston inside Baltimore's Registry under local autonomy",
                )
                + "\n\n"
                "GRAHAM PINCKNEY\n"
                "Eight-oh-five, and Victor Delacroix's seventy-two-hour schism ballot is officially dead. By unanimous Charleston Battery vote, Delacroix is permanently stripped of custody, Wharf Fourteen's lockout is terminated under local Charleston autonomy, and our solicitor files South Carolina felony heritage-conversion warrants against Delacroix and Brenton Hayes Monday morning. One nod only, Mr. Halvorsen: you stood forty feet off a fleeing thief under Coast Guard lights and kept your word clean. Charleston remembers.\n\n"
                "LYDIA BRENNAN\n"
                "Savannah's signature stands beside yours, Graham. Five houses locked together without a single coerced witness from Virginia to the Battery.\n\n"
                "MARGARET FENWICK (V.O.)\n"
                "Annapolis seconds unanimously, Eleanor, and Cape May is sitting right beside my speakerphone. As for St. Michaels's Owen Gallagher climbing onto a Bahamian launch, I am putting St. Michaels's Maryland local board on notice at dawn so Gallagher discovers he cannot mortgage Chesapeake stone to Bay Street.\n\n"
                "CLARA leans forward toward the brass conference phone, crisp and measured.\n\n"
                "CLARA\n"
                "Hold one half-step before branding Owen Gallagher another Victor Delacroix, Senator. On that cutter deck seven minutes ago, Gallagher went white the instant he heard a County Deputy Marshal was chasing a sliced vault and Julian's nineteen-twenties copper assay. Find out what commercial debt Bayshore holds over St. Michaels before we close his door.\n\n"
                "THOMAS OKAFOR (V.O.)\n"
                "Sharp eyes as always, Miss Reid. Check Maryland municipal bond rolls by sunrise, Margaret.\n\n"
                "VIVIENNE HARGRAVE lays Thomas Hargrave's scorched 1864 pour-book neatly beside Brooks's copper reflectance printout.\n\n"
                "VIVIENNE HARGRAVE\n"
                "And wherever Coral Sovereign docks in Nassau by sunrise, my grandfather's Alloy Pour Three ledger goes straight onto their court bench beside Julian's assay. Nine days until January fifth, Eleanor.\n\n"
                "ELEANOR MARSH\n"
                "Agreed cleanly, Dr. Hargrave. Meet at the Old Custom House annex at eleven-twenty tomorrow morning once Bahamian admiralty dockets open. And Miss Morales, I assume your four-paper bureau is already pricing its own ticket south.\n\n"
                "ISABEL snaps her notebook shut with razor independence.\n\n"
                "ISABEL\n"
                "Booked on a separate airline strictly on my bureau card, Registrar; zero favors, and my Tuesday morning front page already carries Coral Sovereign's hull number."
            )
        },
        "player_handoff": {
            "active_dilemma": "Charleston's domestic schism is permanently defeated and `trg_charleston_wharf14_harbor_quarantine` has expired cleanly, yet Bayshore is carrying the genuine 1864 Redemption Ledger, authentic Sixth Seal, and shaken Owen Gallagher into Nassau with nine days until January 5.",
            "prompt": "Advance fifteen hours and fifteen minutes to Sunday, December 27 at 11:20 AM inside Charleston's sunlit Old Custom House annex as Bahamian Admiralty Court serves an overnight In Rem Escrow & Diplomatic Safe-Conduct Order from Nassau while Virginia checks in cleanly.",
        },
    }

    # =========================================================================
    # BEAT 148: The Bahamian Docket (Sunday, Dec 27, 2026 | 11:20 AM)
    # =========================================================================
    move_148 = (
        "Fifteen hours and fifteen minutes later at eleven-twenty crisp Sunday morning inside "
        "Charleston's sunlit Old Custom House maritime annex, I stand quietly beside Henrik near "
        "the tall harbor windows while unshielded Clara takes a brisk morning check-in call from "
        "Sheriff Cole Harlan and Clerk Walter Hollis confirming Vault One, Vault Two's retired "
        "locket, County Asset Tag four-oh-nine, and Bramwell's three hundred twelve staked timber "
        "acres sit locked tight in Virginia snow. Turning evenly when Eleanor Marsh unrolls a "
        "coral-stamped diplomatic cable freshly received off Nassau's Supreme Court Admiralty wire, "
        "I study Celeste Bain's overnight legal move alongside Vivienne Hargrave, Julian Brooks, "
        "Graham Pinckney, and Simone Duval."
    )
    beat_148 = {
        "turn_metadata": {
            "beat_id": 148,
            "scene_title": "The Bahamian Docket",
            "location_id": "loc_charleston_old_custom_house",
            "in_world_timestamp": "2026-12-27T11:20:00Z",
            "in_world_day_label": "Sunday, Dec 27, 2026 | 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 hours 15 minutes",
            "calendar_check": "Advances monotonically +15h 15m from Saturday 2026-12-26T20:05:00Z to Sunday 2026-12-27T11:20:00Z; grounded inside Charleston's Old Custom House maritime annex.",
            "why_cut_here": "Plants Chunk 12's FIRST new intricate conditional trigger (`trg_nassau_admiralty_escrow_injunction`) while executing a tight Season 1-2 Virginia callback (Harlan, Hollis, Vault One, Vault Two's locket & dormant seed vial, County Asset Tag 409, 312 acres): Bain did NOT hide the stolen ledger in a secret basement -- she deposited it straight into Nassau Supreme Court Admiralty Registry Locker 14 under a 7-day Safe-Conduct Escrow Order, daring Bramwell and Baltimore to step into Commonwealth court on Bay Street!",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain (via Nassau Admiralty Court cable) wants to pull Bramwell and Baltimore onto Bay Street's home admiralty docket under strict Bahamian evidentiary rules; Clara, Marsh, and Vivienne want to keep Vault One locked inside Virginia while flying to Nassau to beat Bain with Brooks's assay and 1864 customs proof.",
                    "what_if_they_fail": "Refusing to enter formal appearance in Nassau before January 4 triggers default sovereign recoupment across all seven charters on January 5.",
                    "why_now": "Justice Malcolm Rolle's provisional Nassau escrow docket opens tomorrow morning, Monday Dec 28 at 10:15 AM.",
                },
                "value_charge_flip": "nassau_pursuit: chasing_smugglers -> summoned_into_sovereign_admiralty_court",
                "active_opposition_and_clock": "NEW `trg_nassau_admiralty_escrow_injunction` (168h / 7-day window expiring Jan 4, 2027); 9 days to Jan 5 recoupment deadline.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Bain neutralized any American theft narrative by placing both 1864 artifacts directly under Bahamian Supreme Court Locker 14 custody, turning a dark-harbor heist into a high-stakes international admiralty courtroom duel.",
            "pressure_and_dilemma": "Stay safely on American soil and suffer January 5 default, OR fly 800 miles offshore into Bahamian jurisdiction where Virginia's Clause Four seal does not protect them and any misstep forfeits diplomatic standing instantly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Vault Two keeps Clara's brass locket sealed safely in Virginia while she prepares to enter Bahamian jurisdiction unshielded.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian's voluntary free-will vow travels 800 miles offshore straight into Nassau's Supreme Court.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Sheriff Harlan and Clerk Hollis confirm Vault One and the 312 municipal waterworks acres remain untouchable under Virginia seal.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Charleston is secured under Pinckney, leaving Owen Gallagher in Nassau as the remaining schism fault line.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Locker 14 in Nassau now physically holds the genuine Alloy Pour III Sixth Seal awaiting side-by-side judicial comparison.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Now formally docketed before Justice Malcolm Rolle's Bahamian Admiralty Bench ahead of the January 5 window.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "NEWLY PLANTED: Bahamian Supreme Court Admiralty Locker 14 Escrow & 7-Day Safe-Conduct Order binds all parties to Commonwealth maritime proof while forfeiting standing immediately upon any unauthorized vault breach or coerced witness.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Celeste Bain docked Coral Sovereign in Nassau at 6:40 AM and immediately deposited the sliced 1864 Redemption Ledger and genuine Sixth Seal into Nassau Supreme Court Admiralty Locker 14 under Justice Malcolm Rolle",
                        "Justice Rolle issued a 7-day Diplomatic Safe-Conduct & In Rem Escrow Order granting Bramwell and Baltimore standing until Jan 4, provided zero Bahamian vaults are breached and zero witnesses coerced",
                    ],
                    "falsely_believes": [
                        "Celeste Bain is acting as Bayshore's top decision-maker in Nassau"
                    ],
                    "hides": [
                        "Chilly respect for how smartly Bain turned a dockside heist into an official Commonwealth escrow docket"
                    ],
                    "must_not_know": [
                        "That Bayshore's Senior Managing Director Hugh Albury is waiting in Nassau with a St. Michaels cross-collateral trap"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Bramwell Crossing sits quiet under crisp Virginia snow; Vault One's Fourth Seal box, Vault Two's locket and dormant seed vial, County Asset Tag 409, and the 312 staked acres are all untouched",
                        "Martin Galloway is digging through Hannah Greer's Richmond federal proffer back-boxes for any older Bayshore trail",
                    ],
                    "falsely_believes": [
                        "Clara and Damian are simply attending a routine historic maritime escrow conference in the Bahamas"
                    ],
                    "hides": [
                        "Quiet steady pride keeping Main Street rock-solid while Clara travels offshore"
                    ],
                    "must_not_know": [
                        "Supernatural elements behind Halvorsen Manor or coastal vervain protocols"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Because Locker 14 holds the authentic 1864 Alloy Pour III Sixth Seal under Commonwealth judicial custody, Justice Rolle can legally compel side-by-side metallurgical inspection against Bain's 1920s reproduction",
                        "He is packing his calibrated portable XRF unit plus his verified Vault Two locket baseline printouts onto tonight's Nassau charter",
                    ],
                    "falsely_believes": [
                        "Proving Bain's medallion is a 1920s copy will end Bayshore's case cleanly inside Justice Rolle's courtroom"
                    ],
                    "hides": [
                        "Sharp scientist's excitement preparing to test Thomas Hargrave's real Sixth Seal under judicial supervision"
                    ],
                    "must_not_know": [
                        "That Hugh Albury already prepared a 1924 'boardroom duplicate' cover certificate"
                    ],
                },
            },
            "cause_and_effect": "Beat 147 (Charleston expelled Delacroix and united five houses behind felony warrants) -> Because Celeste Bain docks at dawn in Nassau and places both 1864 artifacts inside Supreme Court Admiralty Locker 14 under a 7-day Safe-Conduct Escrow Order (`trg_nassau_admiralty_escrow_injunction`) -> With Vault One confirmed double-bolted in Virginia by Sheriff Harlan and Clerk Hollis, Damian, Clara, Henrik, Marsh, Vivienne, and Brooks prepare to board for Nassau tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Call Bain a coward for hiding behind Bahamian judges.",
                    "original_chosen_reaction": "Acknowledge Bain's brilliance with glacial candor -- locking stolen paper inside a Commonwealth Supreme Court vault forces Baltimore onto Bay Street's rules -- then immediately point out that judicial custody also traps the authentic Sixth Seal where Julian Brooks's XRF unit can finally touch it.",
                    "new_light_reframe": "Shows prestige-TV legal chess where every move opens a counter-move.",
                    "voice_fingerprint_check": "Crisp, analytical Baltimore Chief Registrar cadence.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Beg Clara not to fly to the Bahamas.",
                    "original_chosen_reaction": "Report Vault One, Vault Two, County Asset Tag 409, and the 312 staked waterworks acres spotless in two plain Virginia sentences, remind Clara not to lose her warm coat before coming home, and pass Martin Galloway's note smoothly.",
                    "new_light_reframe": "Anchors the international escalation in grounded Bramwell Crossing home-front warmth.",
                    "voice_fingerprint_check": "Steady, plainspoken permanent Bramwell Sheriff voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant respect for Bain's legal pivot: putting stolen 1864 proof straight into Supreme Court Locker 14 neutralizes physical stealth and turns the whole board into pure intellect and free will.",
                    "whole_life_pressure": "Flying 800 miles offshore tonight leaving Henrik to watch their flank in unfamiliar tropical water.",
                    "sensory_perceptions": {
                        "sight": "Bright Sunday sun glinting off Charleston Harbor cranes and coral-stamped Bahamian diplomatic paper spread flat across Simone Duval's cedar drafting table.",
                        "hearing": "Sheriff Harlan's calm Virginia drawl warm through Clara's speakerphone.",
                        "touch_and_kinesthetics": "Warm sunlit cedar rail steady beneath his fingertips.",
                        "smell": "Aged rag paper, harbor air, and faint coffee.",
                        "taste": "Clean coastal morning air.",
                    },
                    "triggered_memories": [
                        "Watching Clerk Hollis wheel County Asset Tag 409 into Bramwell Courthouse just before Season 2's verdict."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, sharpened composure",
                        "hidden_underlying_emotion": "Quiet anticipation realizing Bain just put the genuine Alloy Pour III Sixth Seal under a Commonwealth judge's lamp",
                    },
                    "needs": ["Confirm Vault One stays untouched in Virginia and review every constraint of Justice Rolle's 7-day escrow order"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional chess instinct turning Bain's home-court summons into a forensic opening.",
                    "whole_life_pressure": "Booking six evening seats out of Charleston into Lynden Pindling International before holiday flights fill.",
                    "sensory_perceptions": {
                        "sight": "Embossed Bahamian Supreme Court Admiralty seal sharp on heavy cream paper.",
                        "hearing": "Julian Brooks clicking his aluminum XRF transit latches shut.",
                        "touch_and_kinesthetics": "Crisp diplomatic cable edges straight between her fingers.",
                        "smell": "Cedar table oil and crisp winter harbor air.",
                        "taste": "Plain hot tea.",
                    },
                    "triggered_memories": ["Standing before Senior Judge Halstead's three-judge federal panel three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Glacial strategic focus",
                        "hidden_underlying_emotion": "Cool admiration for Justice Malcolm Rolle's clean evidentiary order",
                    },
                    "needs": ["Lay out every rule of Nassau's 7-day escrow order so nobody violates Bahamian standing"],
                    "intentions": "Read Justice Rolle's Locker 14 Safe-Conduct terms verbatim and launch tonight's flight to Nassau.",
                    "internal_monologue": "Clever play, Miss Bain: placing stolen wharf wax straight into Justice Malcolm Rolle's Locker Fourteen forces us onto Bay Street under a seven-day clock. Yet Justice Rolle is notoriously incorruptible, which means Julian's assay gets a real bench.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Steady home-front reassurance blending smoothly with razor international focus.",
                    "whole_life_pressure": "Making sure Vault One never leaves Bramwell Crossing no matter what Nassau demands.",
                    "sensory_perceptions": {
                        "sight": "Harlan's caller ID glowing warm beside Simone Duval's certified 1864 carbon book.",
                        "hearing": "Clerk Hollis chirping crisp in the background behind Sheriff Harlan.",
                        "touch_and_kinesthetics": "Smooth brass phone edge warm in her ungloved hand.",
                        "smell": "Cedar wood and clean winter salt breeze.",
                        "taste": "Morning black coffee.",
                    },
                    "triggered_memories": ["Locking her brass locket and Vivienne's dormant seed vial cleanly inside Vault Two before Christmas."],
                    "emotions": {
                        "surface_emotion": "Anchored, luminous steadiness",
                        "hidden_underlying_emotion": "Fierce quiet pride hearing Bramwell Crossing humming peacefully in snow while they fight offshore",
                    },
                    "needs": ["Verify Virginia home custody cleanly and establish what primary 1864 Bahamian records Justice Rolle will require"],
                    "intentions": "Thank Harlan and Hollis, then lock onto Bahamian Public Maritime Archives as their first Nassau target tomorrow.",
                    "internal_monologue": "Vault One is double-bolted, the three hundred twelve acres are quiet under snow, and Celeste Bain just locked the genuine Sixth Seal inside a Supreme Court box. If Justice Rolle wants primary Bahamian proof, we start at Nassau's Public Maritime Archives tomorrow afternoon.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Chief Conservation Chemist precision firing on all cylinders.",
                    "whole_life_pressure": "Getting customs clearance forms stamped for his portable XRF analyzer before tonight's Nassau flight.",
                    "sensory_perceptions": {
                        "sight": "Brushed aluminum XRF transit case sitting ready beside Vivienne's scorched calfskin pour-book.",
                        "hearing": "Marsh reading Locker 14's exact custody serial aloud.",
                        "touch_and_kinesthetics": "Cool calibration card crisp between his fingers.",
                        "smell": "Old cedar and faint lab foam.",
                        "taste": "Diner coffee.",
                    },
                    "triggered_memories": ["Flipping the mahogany Fourth Seal box under County Asset Tag 409."],
                    "emotions": {
                        "surface_emotion": "Disciplined forensic eagerness",
                        "hidden_underlying_emotion": "Quiet determination to expose Bayshore's 1920s electrolytic copper in front of a Commonwealth bench",
                    },
                    "needs": ["Obtain judicial permission in Nassau to assay both Locker 14's Sixth Seal and Bain's parlor medallion side by side"],
                    "intentions": "Confirm his XRF customs forms are cleared and his Vault Two locket baseline prints are sealed for Justice Rolle.",
                    "internal_monologue": "Locker Fourteen puts the genuine Alloy Pour Three Sixth Seal within arm's reach of my XRF lens under a Commonwealth judge's eye. Let Celeste Bain explain zero-point-four percent modern electrolytic copper to Justice Malcolm Rolle.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. CHARLESTON OLD CUSTOM HOUSE ANNEX - MORNING\n\n"
                "Crisp Sunday sun floods cedar drafting tables. Unshielded CLARA holds her phone on speaker beside Damian, HENRIK, VIVIENNE HARGRAVE, JULIAN BROOKS, GRAHAM PINCKNEY, and SIMONE DUVAL while ELEANOR MARSH flattens a coral-stamped Bahamian court cable.\n\n"
                "SHERIFF COLE HARLAN (V.O.)\n"
                "Morning from snow-quiet Main Street, Clara. Clerk Hollis just logged our Sunday check clean: Vault One's Fourth Seal box and permanent charter are double-bolted, Vault Two holds your brass locket and Dr. Hargrave's dormant seed vial, County Asset Tag four-oh-nine is oiled clean, and the three hundred twelve staked timber acres are peaceful. Martin Galloway says he is pulling Hannah Greer's older Richmond proffer boxes tonight for any earlier Bayshore cables. Keep your boots dry down south.\n\n"
                "CLARA\n"
                "Thank you, Cole, and thank Walter for watching Vault One. Nobody ships Virginia's Fourth Seal box off our stone while we are gone. Read Nassau's cable aloud, Eleanor.\n\n"
                "ELEANOR MARSH taps the embossed Bahamian crest cleanly onto Simone Duval's table. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_nassau_admiralty_escrow_injunction",
                    75,
                    {
                        "name": "Nassau Supreme Court Admiralty Escrow & Bay Street Diplomatic Safe-Conduct",
                        "activation_status": "active",
                        "condition": "Triggered when Celeste Bain deposits Wharf 14's sliced 1864 Cotton-Sterling Redemption Ledger and genuine Alloy Pour III Sixth Seal into Nassau Supreme Court Admiralty Locker 14 under Justice Malcolm Rolle: grants Bramwell and Baltimore 7 days (168h, until Jan 4, 2027) of diplomatic safe-conduct standing inside Nassau Admiralty Court to prove either unlawful maritime conversion or 1864 sterling satisfaction, while forfeiting standing immediately upon any unauthorized breach of Bay Street vaults or coerced testimony on Bahamian soil.",
                        "exceptions": [
                            "Cannot touch Bramwell Crossing's permanently deeded 312 municipal waterworks acres or Halvorsen Manor's irreversible $450,000 public conservation endowment",
                            "Exempts independent press reporting by Isabel Morales's four-paper Atlantic bureau outside Bahamian court sub judice chambers",
                        ],
                        "hard_invariants": [
                            "Justice Malcolm Rolle and Bahamian Admiralty Court Marshals enforce strict Commonwealth maritime evidence rules while Celeste Bain and Bayshore's senior officers remain vervain-shielded",
                            "Zero Halvorsen compulsion permitted on any Bahamian clerk, witness, pilot, or unshielded archivist Nadia Bethel under permanent Clause Four and trg_hearth_threshold_covenant discipline",
                        ],
                        "intensity_driver": "bain_locked_stolen_1864_ledger_inside_nassau_supreme_court_locker_14",
                        "cooldown_or_timer_hours": 168.0,
                        "targets": [
                            "pc_damian",
                            "npc_clara",
                            "npc_eleanor_marsh",
                            "npc_celeste_bain",
                            "npc_owen_gallagher",
                            "npc_nadia_bethel",
                        ],
                    },
                    "Bahamian Supreme Court Admiralty Bench issues 7-day Locker 14 Escrow and Diplomatic Safe-Conduct Order summoning Bramwell and Baltimore to Nassau",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "Brilliant, infuriating move by Celeste Bain. Coral Sovereign docked at Nassau at six-forty AM, and instead of hiding Wharf Fourteen's ledger in a private safe, Bain deposited both the genuine eighteen sixty-four Redemption Ledger AND the true Alloy Pour Three Sixth Seal straight into Supreme Court Admiralty Locker Fourteen under Senior Justice Malcolm Rolle. His seven-day Safe-Conduct Escrow Order expires Monday, January fourth: zero vault break-ins, zero coerced witnesses on Bahamian soil, or default recoupment triggers across all seven charters on January fifth.\n\n"
                "GRAHAM PINCKNEY\n"
                "Smart devil. She turned Charleston's felony theft into a Commonwealth escrow hearing on her own island. Still, my felony affidavit and Miss Duval's federal Coast Guard log fly with you tonight, Eleanor, and I stay here squeezing Delacroix's dock lawyer Brenton Hayes until he cracks.\n\n"
                "JULIAN BROOKS pats his aluminum XRF transit case with quiet scholarly steel.\n\n"
                "JULIAN BROOKS\n"
                "Better still: by putting the real Sixth Seal inside Justice Rolle's Locker Fourteen, Bain just handed a famously unbought Commonwealth judge authority to assay her nineteen-twenties copper reproduction right beside Thomas Hargrave's real eighteen sixty-four casting.\n\n"
                "HENRIK shifts his travel satchel cleanly off his scarred left shoulder, steady and calm.\n\n"
                "HENRIK\n"
                "Six seats cleared for Nassau tonight, Eleanor, and Isabel already booked her own bureau flight two hours ahead of us. Pack light wool, Clara; tomorrow morning at ten-fifteen we step onto coral stone."
            )
        },
        "player_handoff": {
            "active_dilemma": "Celeste Bain locked Wharf 14's genuine 1864 Redemption Ledger and true Alloy Pour III Sixth Seal inside Nassau Supreme Court Admiralty Locker 14 under a 7-day Safe-Conduct Escrow Order (`trg_nassau_admiralty_escrow_injunction`), summoning Bramwell and Baltimore onto Bay Street tomorrow morning.",
            "prompt": "Advance twenty-two hours and fifty-five minutes across the flight south to Monday, December 28 at 10:15 AM on Nassau's sunlit coral-limestone Supreme Court Admiralty Quay where Celeste Bain and a sheltered Victor Delacroix await your formal appearance.",
        },
    }

    return [
        (move_145, beat_145),
        (move_146, beat_146),
        (move_147, beat_147),
        (move_148, beat_148),
    ]


def _build_chunk_12_part2() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 149-152 (Coral Stone and Vervain Tea, Eight Hundred Miles From Bramwell, Trade Winds and Open Shutters, Morning Coffee on Bay Street)."""

    # =========================================================================
    # BEAT 149: Coral Stone and Vervain Tea (Monday, Dec 28, 2026 | 10:15 AM)
    # =========================================================================
    move_149 = (
        "Twenty-two hours and fifty-five minutes later at ten-fifteen bright Monday morning in "
        "warm Bahamian trade winds off turquoise Nassau harbor, I step calmly onto the coral-stone "
        "steps of Nassau's Supreme Court Admiralty Quay beside unshielded Clara, Eleanor Marsh, "
        "Vivienne Hargrave, and Julian Brooks while Henrik secures our nearby harbor-side guest "
        "suite and quietly maps Bay Street's exits. Keeping my dark linen jacket unbuttoned and "
        "both hands visible with zero compulsion as Celeste Bain greets us beside Justice Malcolm "
        "Rolle's white-wigged clerk and a smug Victor Delacroix sheltered under Bahamian civil "
        "stay, I meet Bain's cool gaze levelly and ask whether Bay Street still plans on showing "
        "its shiny Charleston parlor medallion tomorrow morning."
    )
    beat_149 = {
        "turn_metadata": {
            "beat_id": 149,
            "scene_title": "Coral Stone and Vervain Tea",
            "location_id": "loc_nassau_admiralty_courtyard",
            "in_world_timestamp": "2026-12-28T10:15:00Z",
            "in_world_day_label": "Monday, Dec 28, 2026 | 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 55 minutes",
            "calendar_check": "Advances monotonically +22h 55m from Sunday 2026-12-27T11:20:00Z to Monday 2026-12-28T10:15:00Z; grounded on Nassau Supreme Court Admiralty Quay under tropical December sun.",
            "why_cut_here": "Establishes the sharp visual and legal shift from snowy Virginia/foggy Charleston to sunlit coral-limestone Nassau, surfaces fresh friction between Vivienne and sheltered Victor Delacroix, and sets the afternoon's exact objective: Bahamian primary 1864 customs counter-stubs before Justice Malcolm Rolle opens Locker 14 tomorrow at 10:00 AM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain wants to rattle Damian and Eleanor Marsh by noting Virginia statutes stop at the Atlantic surf while locking tomorrow's Locker 14 hearing to Commonwealth primary records; Marsh and Clara want full court-ordered inspection of Locker 14's contents plus Bahamian primary customs stubs.",
                    "what_if_they_fail": "Without primary Bahamian 1864 port records corroborating Simone Duval's Charleston index, Justice Rolle can treat Duval's carbon as unverified foreign hearsay.",
                    "why_now": "Twenty-four hours until Justice Malcolm Rolle opens Admiralty Locker 14 at 10:00 AM Tuesday.",
                },
                "value_charge_flip": "arrival_footing: determined_entry -> challenged_on_foreign_evidentiary_turf",
                "active_opposition_and_clock": "Celeste Bain & sheltered Victor Delacroix on Bay Street; 24 hours to Tuesday 10:00 AM Locker 14 opening; 7 days on `trg_nassau_admiralty_escrow_injunction`.",
                "someone_behaves_badly": "Vivienne Hargrave slices straight through Victor Delacroix's polite harbor greeting in front of court clerks, asking loudly how much of his fourteen-million-dollar extinguishment covers South Carolina felony extradition bail.",
            },
            "core_problem": "On Nassau's coral stone, U.S. county records carry limited evidentiary weight unless corroborated by Bahamian colonial port registers.",
            "pressure_and_dilemma": "Rely solely on Charleston's felony affidavits and risk Commonwealth hearsay dismissal, OR enter Nassau's Public Maritime Archives this afternoon where Bayshore's Bay Street solicitors hold deep local sway.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Bain, Delacroix, Marsh, and Vivienne all carry vervain shields while Clara walks Nassau's sunlit stone completely unshielded.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Bain deliberately reminds Damian he is 800 miles past Virginia's Clause Four stone; Damian keeps his hands empty and gaze clean.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One remains double-bolted in Virginia while Bramwell contests offshore jurisdiction cleanly.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Expelled Victor Delacroix hides behind Bahamian civil stay while St. Michaels's Owen Gallagher stays secluded inside Bayshore's Bay Street wing.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Damian's dry mention of Bain's shiny parlor medallion catches Bain's attention a razor beat before she masks it.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "8 days remain until January 5; tomorrow's 10:00 AM hearing tests Bottomry Bond VI live.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Formal notice of appearance is signed cleanly on Nassau's steps, locking Justice Rolle's 10:00 AM Tuesday Locker 14 unsealing.",
                },
            ],
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Justice Malcolm Rolle scheduled Locker 14's formal unsealing for tomorrow, Tuesday Dec 29 at 10:00 AM",
                        "Her Senior Managing Director Hugh Albury arrived back from London this morning and is quietly pressing Owen Gallagher over St. Michaels's defaulted 1998 bonds",
                    ],
                    "falsely_believes": [
                        "Bramwell still lacks primary Bahamian port records from 1864"
                    ],
                    "hides": [
                        "A sharp flicker of caution hearing Damian point straight at her Charleston parlor medallion"
                    ],
                    "must_not_know": [
                        "That Deputy Archivist Nadia Bethel already indexed the 1864 Brigantine Redwing outbound ledger inside Nassau Public Maritime Archives"
                    ],
                },
                "npc_victor_delacroix": {
                    "knows": [
                        "Pinckney's Battery trustees expelled him unanimously and South Carolina prosecutors opened felony conversion files against him and Brenton Hayes",
                        "Under Bahamian civil stay pending admiralty proceedings, he cannot be summarily removed before January 5",
                    ],
                    "falsely_believes": [
                        "Bayshore's offshore umbrella shields his Charleston real estate and Brenton Hayes indefinitely"
                    ],
                    "hides": [
                        "Stung aristocratic fury beneath his tropical linen suit whenever Vivienne Hargrave needles him in public"
                    ],
                    "must_not_know": [
                        "That Isabel's bureau is feeding Charleston federal prosecutors his offshore wire tree"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "Justice Malcolm Rolle enforces strict Commonwealth evidentiary discipline: American affidavits alone will not beat an offshore bottomry claim without primary Bahamian colonial port registers",
                        "Nassau's Public Maritime Archives holds 1864 colonial customs ledgers three blocks up Parliament Street",
                    ],
                    "falsely_believes": [
                        "Celeste Bain is running Bayshore's courtroom strategy solo"
                    ],
                    "hides": [
                        "Quiet respect noting Bain's razor reaction when Damian mentioned her Charleston medallion"
                    ],
                    "must_not_know": [
                        "That Hugh Albury is preparing a St. Michaels cross-collateral strike behind closed doors"
                    ],
                },
            },
            "cause_and_effect": "Beat 148 (Justice Rolle's Locker 14 Safe-Conduct Escrow Order summoned Bramwell and Baltimore to Nassau) -> Because Eleanor Marsh signs formal appearance on Nassau's quay while Bain warns Commonwealth courts require primary Bahamian records -> Clara, Vivienne, and Damian pivot straight to Nassau's Public Maritime Archives at 3:30 PM to secure the 1864 Brigantine Redwing counter-stub before Tuesday's 10:00 AM gavel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_vivienne_hargrave",
                    "obvious_cliche_reaction": "Ignore Delacroix politely to avoid a scene outside court.",
                    "original_chosen_reaction": "Slice cleanly through Delacroix's silky tropical greeting in front of court clerks, asking loudly how much of his fourteen-million-dollar extinguishment covers South Carolina felony bail before reminding Bain that Thomas Hargrave's pour-book landed on the exact same plane.",
                    "new_light_reframe": "Delivers razor adult friction without tipping into melodrama.",
                    "voice_fingerprint_check": "Incisive, dry-eyed Tidewater botanist/heir voice.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Snap defensively when Damian mentions her parlor medallion.",
                    "original_chosen_reaction": "Answer Damian's question with velvet Bahamian poise, complimenting his unforced manners 800 miles past Virginia's county line while quietly flagging inside her own mind that Brooks must have spotted the alloy mismatch.",
                    "new_light_reframe": "Maintains Bain's lethal *Succession*-grade urbanity.",
                    "voice_fingerprint_check": "Polished Bahamian-Oxford admiralty counsel tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant sensory adjustment from Blue Ridge sleet to bright salt glare off whitewashed coral limestone, catching Bain's crisp vervain pastille oil and faint cigar smoke off Delacroix's sleeve.",
                    "whole_life_pressure": "Twenty-four hours until Justice Rolle opens Locker 14 and eight days until January 5.",
                    "sensory_perceptions": {
                        "sight": "Turquoise harbor chop shimmering behind whitewashed limestone colonnades, Celeste Bain in pale tropical silk holding her brass pastille tin, and Victor Delacroix adjusting Panama sunglasses.",
                        "hearing": "Harbor ferries humming low, palms rustling in warm trade wind, and Vivienne's crisp dry barb slicing straight across Delacroix.",
                        "touch_and_kinesthetics": "Warm tropical sunlight heating dark linen across his shoulders.",
                        "smell": "Coral sea salt, blooming hibiscus, bitter dried vervain, and faint lime cologne.",
                        "taste": "Warm humid salt air.",
                    },
                    "triggered_memories": [
                        "Celeste Bain stepping onto Beat 1's sleet-slick Founders' Archive steps six days ago tapping that exact same brushed brass tin."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unhurried amusement",
                        "hidden_underlying_emotion": "Razor satisfaction catching that micro-pause in Bain's smile when he named her shiny parlor medallion",
                    },
                    "needs": ["Secure primary Bahamian 1864 port records this afternoon without breaching Justice Rolle's safe-conduct rules"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Immaculate home-island confidence briefly pricked by Damian naming her parlor medallion.",
                    "whole_life_pressure": "Senior Managing Director Hugh Albury demanding daily updates from his Bay Street boardroom while keeping Owen Gallagher isolated.",
                    "sensory_perceptions": {
                        "sight": "Unshielded Clara standing steady in bright coral sun beside Damian's calm open hands, and Vivienne holding Thomas Hargrave's worn calfskin pour-book.",
                        "hearing": "Court clerk stamping Eleanor Marsh's formal Notice of Appearance.",
                        "touch_and_kinesthetics": "Warm brass pastille tin smooth inside her silk pocket.",
                        "smell": "Warm hibiscus, salt breeze, and vervain oil.",
                        "taste": "Bergamot tea.",
                    },
                    "triggered_memories": ["Vivienne leaning silently over her Mills House medallion on Christmas Eve."],
                    "emotions": {
                        "surface_emotion": "Velvet Bahamian hospitality",
                        "hidden_underlying_emotion": "Sharp private alert realizing Julian Brooks must have flagged the 1924 replacement brass",
                    },
                    "needs": ["Keep them locked strictly inside Commonwealth evidentiary burdens until Hugh Albury completes Owen Gallagher's pledge"],
                    "intentions": "Serve tomorrow's 10:00 AM Locker 14 summons cleanly and remind them American carbon indexes are not Bahamian primary proof.",
                    "internal_monologue": "He asked directly about my Charleston parlor medallion, which means Brooks ran reflectance off Dr. Hargrave's photographs. Good thing Hugh already drafted the nineteen-twenty-four replacement certificate -- and better still if Pratt keeps them out of Parliament Street's archives this afternoon.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce Tidewater contempt boiling cleanly toward Victor Delacroix the instant he flashes a smug smile on Nassau stone.",
                    "whole_life_pressure": "Thinking of Alderbrook's newly cured east glasshouse footings sitting unmanned under Virginia frost while she fights offshore.",
                    "sensory_perceptions": {
                        "sight": "Victor Delacroix wearing crisp cream linen paid for by looting Charleston's 1864 vault.",
                        "hearing": "Palms slapping softly above the colonial archway.",
                        "touch_and_kinesthetics": "Scorched calfskin edges of Thomas Hargrave's 1864 pour-book solid under her arm.",
                        "smell": "Humid sea salt and warm limestone dust.",
                        "taste": "Dry warm air.",
                    },
                    "triggered_memories": ["Clearing twisted charred glasshouse ribs in Goochland frost while bankers hid behind paper."],
                    "emotions": {
                        "surface_emotion": "Razor-edged Tidewater scorn",
                        "hidden_underlying_emotion": "Steady pride standing shoulder-to-shoulder with Clara on foreign stone",
                    },
                    "needs": ["Put Thomas Hargrave's Alloy Pour Three proof straight before Justice Rolle tomorrow morning"],
                    "intentions": "Puncturing Delacroix's smug greeting and confirming the pour-book is ready for Commonwealth court.",
                    "internal_monologue": "Look at Victor Delacroix posing in cream linen as if he did not sell his own city's vault for fourteen million dollars. Let him enjoy the trade wind today; tomorrow my grandfather's foundry ledger strips both of them bare.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archivist precision focusing immediately on the exact primary record Commonwealth admiralty law demands.",
                    "whole_life_pressure": "Eight hundred miles past Virginia with zero vervain and Justice Rolle's seven-day clock running.",
                    "sensory_perceptions": {
                        "sight": "Coral-pink colonial courthouse façade bright against cobalt December sky and Bain's smooth poise faltering half a second at Damian's medallion remark.",
                        "hearing": "Eleanor Marsh signing the clerk's leather appearance roll.",
                        "touch_and_kinesthetics": "Warm Bahamian breeze lifting loose strands along her unshielded collar.",
                        "smell": "Salt harbor air and sunlit stone.",
                        "taste": "Clean humid breeze.",
                    },
                    "triggered_memories": ["Simone Duval pointing out the Dec 21, 1864 Brigantine Redwing entry in Charleston's Old Custom House."],
                    "emotions": {
                        "surface_emotion": "Crisp, sunlit steadiness",
                        "hidden_underlying_emotion": "Sharp tactical focus targeting Nassau's Public Maritime Archives before Bain can bury the 1864 port rolls",
                    },
                    "needs": ["Pull Nassau's original 1864 outbound customs clearance for Brigantine Redwing this afternoon"],
                    "intentions": "Confirm their 3:30 PM appointment at Nassau Public Maritime Archives with Deputy Archivist Nadia Bethel.",
                    "internal_monologue": "Bain blinked half a second when Damian mentioned her parlor medallion, and she knows Charleston's carbon index needs a Bahamian primary twin. Three-thirty at Parliament Street's Public Maritime Archives: find Brigantine Redwing's December sixty-four clearance before tomorrow's gavel.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet protective vigilance easing his stiff scarred left shoulder in warm tropical sun while scouting Bay Street.",
                    "whole_life_pressure": "Watching Bayshore Maritime Holdings' limestone annex across the harbor without breaking Justice Rolle's strict no-trespass order.",
                    "sensory_perceptions": {
                        "sight": "Two heavy-set Bahamian security guards escorting a gray-faced Owen Gallagher into a Bay Street hotel cafe.",
                        "hearing": "Harbor gulls and steel-drum rehearsal echoing faintly from Rawson Square.",
                        "touch_and_kinesthetics": "Warm sunlight easing the deep cold ache out of his scarred left shoulder.",
                        "smell": "Roasted coffee, sea salt, and warm coral dust.",
                        "taste": "Strong island espresso.",
                    },
                    "triggered_memories": ["Watching Charleston's harbor docks a hundred and sixty years ago."],
                    "emotions": {
                        "surface_emotion": "Calm, observant ease",
                        "hidden_underlying_emotion": "Quiet sympathy realizing Owen Gallagher is being guarded more like a prisoner than an ally",
                    },
                    "needs": ["Track Gallagher's public movements lawfully from public sidewalks and report back tonight"],
                    "intentions": "Note Gallagher's hotel and Bayshore escort pattern cleanly without stepping onto private Bayshore property.",
                    "internal_monologue": "Warm sea air is the best thing my shoulder has felt since November, and look across Bay Street: two guards sitting right outside Owen Gallagher's cafe table. That man is not celebrating a fourteen-million-dollar payout like Delacroix; he is being kept on a short chain.",
                    "offscreen_activity": "Secures the harbor veranda suite and observes Bayshore guards quietly boxing in St. Michaels custodian Owen Gallagher at a public Bay Street cafe from across the street.",
                }
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU SUPREME COURT ADMIRALTY QUAY - MORNING\n\n"
                "Warm trade wind stirs palms over whitewashed coral steps bright against turquoise water. ELEANOR MARSH signs the white-wigged clerk's leather appearance roll beside unshielded CLARA, VIVIENNE HARGRAVE, JULIAN BROOKS, and Damian opposite CELESTE BAIN and a linen-suited VICTOR DELACROIX. Bain's smooth smile pauses one crisp fraction at Damian's dry mention of her Charleston medallion. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_celeste_bain",
                    25,
                    {
                        "location": "nassau_admiralty_courtyard",
                        "emotional": "cold_operational_pivot -> alert_velvet_guard",
                        "knowledge_gained": "damian_pointedly_named_her_mills_house_parlor_medallion_signaling_forensic_challenge",
                    },
                    "Celeste Bain clocks Damian's pointed reference to her Charleston medallion on Nassau's Admiralty steps",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "Welcome to Nassau, Mr. Halvorsen, Miss Reid, and my compliments on your spotless restraint eight hundred miles past Virginia's county stone. Do not trouble yourself over my travel keepsake; Justice Malcolm Rolle unseals Locker Fourteen tomorrow at ten AM sharp. Just remember Commonwealth admiralty procedure: South Carolina carbon notebooks carry polite curiosity here, never primary Bahamian maritime proof.\n\n"
                "VICTOR DELACROIX lowers his tortoiseshell sunglasses with silky Lowcountry smugness.\n\n"
                "VICTOR DELACROIX\n"
                "Do enjoy the sunshine, Dr. Hargrave. A pity Charleston's frosty little committee missed how civilly Bay Street treats civilized counterparties.\n\n"
                "VIVIENNE HARGRAVE steps half a pace closer, clutching Thomas Hargrave's scorched 1864 pour-book with ice-clear Tidewater scorn.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Enjoy your borrowed linen while civil stay holds, Victor. I wonder how much of Bayshore's fourteen million dollars covers South Carolina felony heritage-theft bail once Brenton Hayes starts trading names to save his law license. And Counselor Bain, my grandfather's November eighteen sixty-four foundry pour-book landed on the exact same plane as Mr. Brooks's spectrometer.\n\n"
                "Delacroix's polished jaw stiffens cleanly beneath his tan before Bain taps her brushed brass vervain tin once and guides him smoothly toward the limestone portico.\n\n"
                "CELESTE BAIN\n"
                "Ten AM sharp in Justice Rolle's courtroom tomorrow, Registrar Marsh. Mind the safe-conduct terms strictly; Bay Street takes uninvited evening visitors rather poorly.\n\n"
                "Bain and Delacroix vanish inside the shaded colonnade. ELEANOR MARSH snaps her docket folio shut, turning briskly to Clara and Brooks.\n\n"
                "ELEANOR MARSH\n"
                "She flinched half a beat when Damian named her medallion, Julian, yet she is dead right on one legal point: Justice Rolle demands primary Bahamian colonial customs records corroborating Simone Duval's Charleston index.\n\n"
                "CLARA lifts her sunlit archival folder cleanly beside Damian.\n\n"
                "CLARA\n"
                "Already ahead of her, Eleanor. Three-thirty sharp at Nassau's Public Maritime Archives up Parliament Street: Deputy Archivist Nadia Bethel holds the eighteen sixty-four outbound port ledger for Brigantine Redwing, and we get our certified Bahamian primary copy before sunset."
            )
        },
        "player_handoff": {
            "active_dilemma": "Justice Malcolm Rolle unseals Admiralty Locker 14 tomorrow at 10:00 AM, requiring primary Bahamian 1864 port records corroborating Simone Duval's Charleston index while Celeste Bain watches closely.",
            "prompt": "Advance five hours and fifteen minutes to 3:30 PM inside Nassau's quiet coral-stone Public Maritime Archives where wholly unshielded Bahamian Deputy Archivist Nadia Bethel opens the 1864 Brigantine Redwing ledger right as Bayshore's Bay Street solicitor walks down the stairs.",
        },
    }

    # =========================================================================
    # BEAT 150: Eight Hundred Miles From Bramwell (Monday, Dec 28, 2026 | 3:30 PM)
    # =========================================================================
    move_150 = (
        "Five hours and fifteen minutes later at three-thirty Monday afternoon inside the cool "
        "coral-stone basement of Nassau's Public Maritime Archives up Parliament Street, I stand "
        "three feet from wholly unshielded Deputy Archivist Nadia Bethel with both hands tucked "
        "empty behind my back eight hundred miles outside Bramwell County's statutory Clause Four "
        "seal, where a single three-second gaze would hand us her certified eighteen sixty-four "
        "port counter-stub silently without a soul in Virginia or Baltimore ever knowing. Dropping "
        "my eyes cleanly to the scarred cedar reading table in unbroken fidelity to Clara's "
        "covenant the moment Bayshore's Bay Street solicitor Gavin Pratt threatens Nadia's harbor "
        "pension and her sister's nursing contract, I step aside so Clara, Vivienne, and an "
        "unannounced Isabel Morales can meet Pratt's intimidation strictly in daylight."
    )
    beat_150 = {
        "turn_metadata": {
            "beat_id": 150,
            "scene_title": "Eight Hundred Miles From Bramwell",
            "location_id": "loc_nassau_public_archives",
            "in_world_timestamp": "2026-12-28T15:30:00Z",
            "in_world_day_label": "Monday, Dec 28, 2026 | 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m from 2026-12-28T10:15:00Z to 2026-12-28T15:30:00Z; grounded inside Nassau Public Maritime Archives basement.",
            "why_cut_here": "Delivers Chunk 12's signature out-of-country free-will crucible (directly echoing Season 1 Beat 50 County-Line Tavern AND Season 3 Beat 139 Simone Duval in Charleston!): 800 miles offshore outside U.S. law, Damian refuses an undetectable 3-second compulsion on unshielded Bahamian archivist Nadia Bethel, allowing Clara, Vivienne, and independent bureau chief Isabel Morales (armed with a Nassau Tribune co-publication freedom-of-registers filing!) to win the certified 1864 Redwing SATISFIED IN STERLING counter-stub AND uncover a lethal 1924 anomaly.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara and Vivienne want Nadia Bethel's certified Bahamian copy of the Dec 1864 Brigantine Redwing outbound ledger; Bayshore Bay Street solicitor Gavin Pratt wants Bethel to lock the colonial folio under 'administrative review' until after Tuesday's hearing.",
                    "what_if_they_fail": "Walking into Justice Rolle's courtroom tomorrow without primary Bahamian port proof lets Bayshore dismiss Charleston's index as foreign hearsay.",
                    "why_now": "Eighteen hours before Justice Rolle opens Locker 14 at 10:00 AM Tuesday.",
                },
                "value_charge_flip": "archival_access: choked_by_bay_street_patronage -> flipped_open_with_1924_clue",
                "active_opposition_and_clock": "Bayshore solicitor Gavin Pratt intimidating unshielded Nadia Bethel; `trg_nassau_admiralty_escrow_injunction` banning coerced testimony; 18 hours to court.",
                "someone_behaves_badly": "Bay Street solicitor Gavin Pratt smoothly drops Nadia Bethel's sister's Nassau Harbor Board nursing contract renewal date straight onto the colonial ledger to freeze her hands.",
            },
            "core_problem": "Bayshore runs Nassau's patronage network quietly through ordinary livelihoods -- threatening an unshielded civil servant 800 miles outside U.S. law where compulsion would look effortless and invisible.",
            "pressure_and_dilemma": "Use one silent three-second compulsion to make Nadia Bethel hand over the certified ledger and walk out clean (shattering Damian's 86-beat free-will covenant and `trg_nassau_admiralty_escrow_injunction`), OR hold restraint and win her uncoerced daylight alliance.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Nadia Bethel (39) wears zero vervain and stands three feet from Damian completely unshielded, making restraint 100% chosen rather than forced by herbs.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Direct collision with `trg_nassau_admiralty_escrow_injunction`: Damian drops his gaze to cedar wood cleanly 800 miles past Bramwell County without Clara ever needing to speak 'Close the ledger'.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Proves Clause Four's ethic is now Damian's genuine character, not a Virginia geographic technicality like Beat 50.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Brigantine Redwing's Dec 1864 Nassau outbound clearance matches Charleston Wharf 14's ledger line for line.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Nadia Bethel reveals an unexpected trail: someone from Bayshore pulled the 1924 Bayshore Re-Registration Folio three days ago -- tying straight to Brooks's 1920s copper assay!",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Primary Bahamian colonial stamp reading 'SATISFIED IN STERLING' undercuts Bayshore's Jan 5 lien directly.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Strictly respected: zero coercion on Nadia Bethel, and Isabel's independent press filing operates squarely inside the trigger's press exception.",
                },
            ],
            "who_knows_what": {
                "npc_nadia_bethel": {
                    "knows": [
                        "Nassau's 1864 Colonial Outbound Register logs Brigantine Redwing's December shipment of Hargrave Foundry Alloy Pour III Sixth Medallion AND bears a British Colonial Treasury stamp marked 'SATISFIED IN STERLING'",
                        "Isabel Morales's four-paper Atlantic syndicate partnered with Nassau Tribune legal counsel to file a public Commonwealth Freedom-of-Registers docket ten minutes ago, making Gavin Pratt's retaliation threat toxic front-page scandal",
                        "Three days ago, a Bayshore clerk quietly checked out the 1924 Bayshore Asset Re-Registration Folio and has not returned it",
                    ],
                    "falsely_believes": [
                        "Damian Halvorsen is simply Clara's quiet Virginia partner stepping back politely out of respect for Bahamian clerks"
                    ],
                    "hides": [
                        "Fierce Bahamian archival pride refusing to let Bay Street solicitors bully public registers once daylight press shields her family"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian Halvorsen"
                    ],
                },
                "npc_gavin_pratt": {
                    "knows": [
                        "Bayshore hired him to delay release of the 1864 Redwing folio until Wednesday under routine colonial-preservation review",
                        "Isabel Morales just put his exact name and Nadia's sister's Harbor Board contract onto a live Nassau Tribune press inquiry",
                    ],
                    "falsely_believes": [
                        "Celeste Bain can still control tomorrow's courtroom regardless of one colonial customs stamp"
                    ],
                    "hides": [
                        "Sharp cold retreat backing cleanly up the coral stairs before a Bahamian newspaper prints patronage blackmail"
                    ],
                    "must_not_know": [
                        "That Nadia Bethel just flagged the missing 1924 Bayshore re-registration folio to Clara"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Partnering her four-paper Atlantic bureau with a Nassau Tribune investigative desk cracked Bay Street's local patronage shield in twenty minutes flat",
                        "Zero favors owed to Damian Halvorsen -- she is chasing an international 1864-to-2026 maritime banking fraud story",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Sharp journalistic thrill hearing Nadia Bethel mention a missing 1924 Bayshore folio"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 149 (Marsh established Justice Rolle requires primary Bahamian 1864 port records) -> Because Damian honors zero compulsion 800 miles outside Virginia when Gavin Pratt threatens unshielded Nadia Bethel, while Isabel's Nassau Tribune public-registers filing breaks Pratt's intimidation cleanly -> Bethel certifies the 1864 Brigantine Redwing 'SATISFIED IN STERLING' counter-stub and exposes Bayshore's missing 1924 re-registration folio.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nadia_bethel",
                    "obvious_cliche_reaction": "Burst into tears and beg Pratt for mercy.",
                    "original_chosen_reaction": "Go cold-still when Pratt names her sister's Harbor Board nursing contract, then the exact instant Isabel's Nassau Tribune filing neutralizes Pratt, stamp Clara's certified 1864 copy with crisp Bahamian authority and quietly flag the missing 1924 folio as professional retribution.",
                    "new_light_reframe": "Turns Bethel into a sharp, dignified Commonwealth archivist mirroring Clara's own grit.",
                    "voice_fingerprint_check": "Measured, educated Bahamian civil-service archivist cadence.",
                },
                {
                    "character_id": "npc_gavin_pratt",
                    "obvious_cliche_reaction": "Yell and try to grab the ledger physically.",
                    "original_chosen_reaction": "Freeze smoothly at the words 'Nassau Tribune legal desk', pivot immediately into spotless corporate politeness wishing Miss Bethel a pleasant afternoon, and retreat up the coral stairs without leaving a fingerprint.",
                    "new_light_reframe": "Grounded, realistic Bay Street legal operator rather than cartoon thug.",
                    "voice_fingerprint_check": "Silky, risk-averse offshore corporate solicitor voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1864 predatory instinct whispering how effortless one three-second whisper on Pratt or Bethel would be 800 miles from Virginia -- answered cleanly by dropping his gaze to cedar wood with zero hesitation.",
                    "whole_life_pressure": "Knowing Beat 50's County-Line Tavern shortcut used to feel clever, and feeling quiet certainty now that real free will wins deeper ground.",
                    "sensory_perceptions": {
                        "sight": "Unshielded Nadia Bethel's steady hands hovering over yellowed 1864 colonial folio paper while Gavin Pratt's polished loafer taps coral tile.",
                        "hearing": "Isabel's crisp sandals clapping down the stone stairs followed by the brisk thump of Nadia's brass certification stamp.",
                        "touch_and_kinesthetics": "Cool cedar reading table steady under his fingertips.",
                        "smell": "Aged rag paper, limestone damp, cedar oil, and zero vervain anywhere in the basement.",
                        "taste": "Dry archive dust.",
                    },
                    "triggered_memories": [
                        "Stepping six-tenths of a mile past Bramwell's county stone at County-Line Tavern in Beat 50, contrasted with standing clean beside Simone Duval in Beat 139."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, unhurried stillness",
                        "hidden_underlying_emotion": "Deep anchored peace watching Clara, Vivienne, and Isabel win Nadia Bethel's free alliance in plain daylight",
                    },
                    "needs": ["Keep Nadia Bethel's certified 1864 Redwing proof safe for tomorrow's 10:00 AM hearing and check what 1924 folio Bayshore pulled"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nadia_bethel",
                    "entity_type": "human",
                    "unconscious_effects": "Twelve years guarding Nassau's colonial maritime rolls clashing with realistic dread over Bay Street patronage.",
                    "whole_life_pressure": "Her younger sister's Princess Margaret Hospital / Harbor Board nursing contract comes up for renewal next Friday.",
                    "sensory_perceptions": {
                        "sight": "Stamped Nassau Tribune public-registers docket crisp in Isabel's hand and Gavin Pratt's silky smile draining pale.",
                        "hearing": "Pratt's swift retreating heels clicking up the limestone staircase.",
                        "touch_and_kinesthetics": "Heavy brass Commonwealth seal solid and reassuring in her right palm.",
                        "smell": "Old vellum, cedar shelving, and stamp ink.",
                        "taste": "Peppermint lozenge.",
                    },
                    "triggered_memories": ["Watching Bayshore's junior clerk nervously sign out the 1924 re-registration ledger three days ago."],
                    "emotions": {
                        "surface_emotion": "Crisp, dignified composure",
                        "hidden_underlying_emotion": "Fierce satisfaction turning Pratt's veiled threat straight back onto Bay Street",
                    },
                    "needs": ["Certify Clara's 1864 Redwing folio lawfully and tip her toward the suspicious 1924 checkout"],
                    "intentions": "Stamp the certified copy cleanly, read the 'SATISFIED IN STERLING' duty mark aloud, and quietly flag the missing 1924 Bayshore folio.",
                    "internal_monologue": "Gavin Pratt dared bring my sister's nursing contract down into my reading room. Thank God for that American reporter and the Nassau Tribune; take your certified eighteen sixty-four Redwing ledger, Miss Reid, and ask Justice Rolle why Bayshore pulled its nineteen-twenty-four re-registration folio three days ago.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought investigative instinct firing razor-bright on foreign soil.",
                    "whole_life_pressure": "Filing her Tuesday Atlantic syndicate dispatch while building local Nassau Tribune verification sources.",
                    "sensory_perceptions": {
                        "sight": "Gavin Pratt backing cleanly out of the vault door at the sound of local press counsel.",
                        "hearing": "The clean metallic thud of Nadia Bethel's official Commonwealth seal.",
                        "touch_and_kinesthetics": "Crisp yellow legal pad steady against her palm.",
                        "smell": "Cedar archive dust and warm humidity drifting down the stairwell.",
                        "taste": "Iced black coffee.",
                    },
                    "triggered_memories": ["Forcing Charleston Port Authority counsel to disavow Brenton Hayes's threat on Christmas Eve."],
                    "emotions": {
                        "surface_emotion": "Razor-bright, unsentimental briskness",
                        "hidden_underlying_emotion": "Electric journalistic fire hearing '1924 Bayshore re-registration folio' match Julian Brooks's 1920s copper assay",
                    },
                    "needs": ["Protect her independence cleanly while checking Martin Galloway's Richmond boxes for 1924 Dominion-Bayshore cables"],
                    "intentions": "Send Pratt packing, verify the 1864 sterling stamp, and remind Clara she owes Halvorsen Manor zero favors.",
                    "internal_monologue": "Nineteen twenty-four! Right in the middle of Julian Brooks's nineteen-twenties electrolytic-copper window! Martin Galloway is digging through Hannah Greer's old Richmond clearing boxes tonight -- I am calling his rural landline the minute I hit sunlight.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet recognition watching Damian drop his gaze cleanly 800 miles past Virginia's county stone.",
                    "whole_life_pressure": "Getting the certified 1864 Redwing counter-stub straight onto Eleanor Marsh's hearing binder tonight.",
                    "sensory_perceptions": {
                        "sight": "Crisp crimson Colonial Treasury stamp 'SATISFIED IN STERLING' gleaming beside Thomas Hargrave's Alloy Pour III invoice.",
                        "hearing": "Nadia Bethel quietly naming the missing 1924 Bayshore folio once Pratt clears the stairs.",
                        "touch_and_kinesthetics": "Warm cedar dust on her ungloved fingertips and Damian's calm presence three feet behind her.",
                        "smell": "Aged cotton-rag ink and cool coral stone.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 139's rainy Charleston pier alley when Damian passed the exact same test beside Simone Duval."],
                    "emotions": {
                        "surface_emotion": "Luminous, focused professionalism",
                        "hidden_underlying_emotion": "Profound gratitude and warmth knowing Damian chose free will eight hundred miles offshore without a flicker of hesitation",
                    },
                    "needs": ["Secure Bethel's certified Bahamian primary copy and connect the missing 1924 folio to Brooks's assay"],
                    "intentions": "Thank Nadia Bethel archivist-to-archivist and ask for the exact archive call number of that missing 1924 folio.",
                    "internal_monologue": "Eight hundred miles from Bramwell's stone, unshielded archivist three feet away, and Damian never even lifted his eyes. Now we walk into Justice Rolle's court tomorrow with primary Bahamian proof marked 'SATISFIED IN STERLING' AND a nineteen-twenty-four trail.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU PUBLIC MARITIME ARCHIVES - AFTERNOON\n\n"
                "Cool coral stone shelves surround cedar tables. Wholly unshielded DEPUTY ARCHIVIST NADIA BETHEL, thirty-nine, pauses above an open 1864 colonial port folio as Bayshore solicitor GAVIN PRATT, forty-four, taps the margin smoothly. Three feet away, Damian drops his gaze cleanly to cedar wood with empty hands beside unshielded CLARA and VIVIENNE HARGRAVE. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_nadia_bethel",
                    50,
                    {
                        "location": "nassau_public_archives",
                        "age": 39,
                        "role": "deputy_archivist_bahamian_public_maritime_archives",
                        "vervain_protected": False,
                        "emotional": "taut_civic_dread_under_patronage_threat",
                    },
                    "Unshielded Bahamian Deputy Archivist Nadia Bethel faces quiet Bay Street patronage intimidation from Bayshore solicitor Gavin Pratt",
                )
                + "\n\n"
                "GAVIN PRATT\n"
                "Careful, Miss Bethel. Eighteen sixty-four colonial customs ledgers require ministerial sign-off before foreign copying. Your sister Denise's Harbor Board nursing contract renews next Friday, does it not? Best lock that folio under routine administrative review until Wednesday.\n\n"
                "Brisk sandals clap down the coral steps. ISABEL strides straight to the table slapping a stamped Nassau Tribune press filing cleanly beside Pratt's manicured palm.\n\n"
                "ISABEL\n"
                "Keep smiling for the record, Mr. Pratt. Isabel Morales, Atlantic Investigative Bureau, co-filing with Nassau Tribune legal counsel under the Commonwealth Public Registers Act. Ten minutes ago we asked the Harbor Board on the record why Bayshore's private solicitor is citing a civil servant's sister's nursing contract to block public eighteen sixty-four customs records. Care to comment for tomorrow's front page?\n\n"
                "Pratt's smooth expression freezes half a beat before flipping instantly into spotless corporate courtesy as he retreats up the stairs.\n\n"
                "GAVIN PRATT\n"
                "A simple scheduling misunderstanding, Miss Morales. Copy every public page you like, Miss Bethel; good afternoon.\n\n"
                "Pratt vanishes above. NADIA BETHEL exhales once, straightens with crisp Bahamian dignity, and presses her heavy brass Commonwealth certification stamp hard onto Clara's duplicate sheet. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_nadia_bethel",
                    50,
                    {
                        "emotional": "taut_civic_dread_under_patronage_threat -> dignified_uncoerced_alliance",
                        "knowledge_gained": "certified_1864_redwing_sterling_satisfaction_copy_and_flagged_missing_1924_bayshore_folio",
                    },
                    "Uncompelled Nadia Bethel certifies the 1864 Brigantine Redwing sterling-satisfaction ledger and tips Clara to Bayshore's missing 1924 folio",
                )
                + "\n\n"
                "NADIA BETHEL\n"
                "Thank you, Miss Morales, and thank your quiet Virginia gentleman for keeping respectful distance without raising a finger. Here is your certified Bahamian primary record, Miss Reid: Brigantine Redwing, December twenty-first, eighteen sixty-four, Hargrave Foundry Alloy Pour Three Sixth Medallion cleared outbound, and British Colonial Treasury Duty Stamp reading 'SATISFIED IN STERLING.'\n\n"
                "VIVIENNE HARGRAVE\n"
                "Matching Thomas Hargrave's pour-book and Simone Duval's Charleston index to the single penny! Tomorrow morning Justice Rolle sees paid-off ground in black and white.\n\n"
                "NADIA BETHEL lowers her voice cleanly, tapping an empty slot on her checkout board.\n\n"
                "NADIA BETHEL\n"
                "One more thing before you leave, Miss Reid. Three days ago, a Bayshore clerk signed out the nineteen-twenty-four Bayshore Asset Re-Registration Folio and never brought it back. If you find out what they cast in nineteen-twenty-four, check Bay Street Marine Foundry's old tax rolls.\n\n"
                "ISABEL clicks her pen sharply, eyes flashing.\n\n"
                "ISABEL\n"
                "Nineteen-twenty-four matches Julian's electrolytic-copper assay window dead center, Clara. Do not thank me; I am phoning Martin Galloway's Virginia desk tonight to check Hannah Greer's nineteen-twenties clearing appendices."
            )
        },
        "player_handoff": {
            "active_dilemma": "Passing an out-of-country free-will crucible 800 miles from Virginia earned Nadia Bethel's certified primary Bahamian 1864 'SATISFIED IN STERLING' proof plus a lethal 1924 Bay Street Marine Foundry lead ahead of Justice Rolle's 10:00 AM Tuesday Locker 14 hearing.",
            "prompt": "Advance seven hours and twenty minutes to 10:50 PM Monday night inside your quiet moonlit Nassau harbor veranda suite while warm Atlantic trade winds stir the mahogany shutters and tomorrow's courtroom battle waits past sunrise.",
        },
    }

    # =========================================================================
    # BEAT 151: Trade Winds and Open Shutters (Monday, Dec 28, 2026 | 10:50 PM)
    # =========================================================================
    move_151 = (
        "Seven hours and twenty minutes later at ten-fifty warm Monday night inside our quiet "
        "coral-stone harbor veranda suite overlooking moonlit Nassau water while Henrik watches "
        "Bay Street's public quay from the terrace apartments down the lane and Vivienne sleeps "
        "across the courtyard ahead of Tuesday's courtroom gavel, I set my dark linen jacket across "
        "the rattan chair and swing the mahogany louvered shutters wide to the trade wind. "
        "Crossing unhurriedly to unshielded Clara beside the whitewashed archway with zero armor "
        "left between us, I brush warm salt breeze from her cheekbone and tell her softly that "
        "standing beside her in Nadia Bethel's basement felt a hundred times better than any "
        "clever shortcut I ever pulled across a century."
    )
    beat_151 = {
        "turn_metadata": {
            "beat_id": 151,
            "scene_title": "Trade Winds and Open Shutters",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2026-12-28T22:50:00Z",
            "in_world_day_label": "Monday, Dec 28, 2026 | 10:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 20 minutes",
            "calendar_check": "Advances monotonically +7h 20m from 2026-12-28T15:30:00Z to 2026-12-28T22:50:00Z; grounded inside Nassau Harbor Veranda Suite on Monday night before Tuesday's 10:00 AM Admiralty hearing.",
            "why_cut_here": "Delivers Chunk 12's first earned consensual adult gothic sensual sequence (strictly consenting adults Clara 25 + Damian 162, 50% non-graphic soft-erotic literary prose paired with 50% crisp HBO FADE TO BLACK cutting directly into Tuesday morning's Bay Street investigative reckoning), contrasting reckless immortal predation with chosen mutual presence.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to strip away every leftover shadow of Damian's old Season 1 skepticism and anchor both of them wholly in chosen mutual tenderness before Justice Rolle's bench opens tomorrow.",
                    "what_if_they_fail": "Letting offshore legal war turn them back into armored strategists would erode the exact chosen humanity that separates them from Bayshore.",
                    "why_now": "Eleven hours before Justice Malcolm Rolle opens Admiralty Locker 14 on Bay Street.",
                },
                "value_charge_flip": "offshore_tension: sharp_vigilance -> luminous_chosen_intimacy",
                "active_opposition_and_clock": "11 hours until Tuesday 10:00 AM Nassau Admiralty Locker 14 hearing; 8 days to January 5.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Eight hundred miles from home under foreign admiralty pressure, the temptation is to stay permanently braced for combat instead of inhabiting the ordinary human love they fought to earn.",
            "pressure_and_dilemma": "Hold distance until January 5 clears OR claim one unhurried, wholly unarmored night on equal adult ground before stepping into Justice Rolle's courtroom.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket sits safely inside Vault Two 800 miles north in Virginia; she chooses every touch wholly unshielded.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion across 87 consecutive beats; Clara celebrates his unforced restraint beside Nadia Bethel's desk without once invoking 'Close the ledger'.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Voluntary bilateral reciprocity holds seamlessly across ocean borders.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Dormant overnight while Henrik tracks Owen Gallagher's guards along Bay Street.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Certified 1864 Redwing 'SATISFIED IN STERLING' copy rests ready in Clara's portfolio beside the louvered door.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Paused outside their suite door until Tuesday's 10:00 AM hearing.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Fully respected overnight ahead of Locker 14's unsealing.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian just passed his third major free-will test eight hundred miles outside Virginia without lifting a gaze toward unshielded Nadia Bethel",
                        "Tomorrow morning Justice Malcolm Rolle opens Locker 14 with their certified Bahamian sterling stamp and Brooks's copper assay ready",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Deep luminous desire and quiet awe at how completely Damian has shed his old Beat 1 armor"
                    ],
                    "must_not_know": [
                        "That Henrik spotted Bayshore guards holding Owen Gallagher under tight escort on Bay Street tonight"
                    ],
                }
            },
            "cause_and_effect": "Beat 150 (Damian honored zero compulsion beside unshielded Nadia Bethel 800 miles offshore and won the certified 1864 sterling stamp cleanly) -> Because Clara meets him in unhurried, consensual tropical stillness beside the open harbor shutters -> Their chosen parity deepens before Tuesday morning's sharp investigative cut.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver melodramatic romance tropes or lose her sharp dry wit.",
                    "original_chosen_reaction": "Keep her unmistakable archivist dryness alive right inside tenderness -- teasing him gently about beating County-Line Tavern by eight hundred miles before drawing him slowly into warm, restrained closeness.",
                    "new_light_reframe": "Balances genuine HBO gothic sensuality with adult wit and mutual free will.",
                    "voice_fingerprint_check": "Dry, luminous, wholly sovereign Clara Reid voice.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep physical stillness replacing a century of restless motion, tuned completely to the steady warmth of Clara's pulse and unhurried breath.",
                    "whole_life_pressure": "Eleven hours until Nassau Admiralty Court opens Locker 14.",
                    "sensory_perceptions": {
                        "sight": "Silver moonlight rippling across turquoise harbor swell past whitewashed arches and amber bedside lamplight warming Clara's collar and shoulders.",
                        "hearing": "Warm trade wind whispering through mahogany shutters and distant sailboat halyards chiming softly on the water.",
                        "touch_and_kinesthetics": "Warm skin beneath his fingertips, soft linen slipping smoothly from her shoulder, and her palms curving steady along his ribs.",
                        "smell": "Warm ocean salt, night-blooming jasmine, and the clean scent of Clara's skin.",
                        "taste": "Warm lips and soft island night air.",
                    },
                    "triggered_memories": [
                        "Standing on rainy Founders' Archive steps in Beat 1 thinking charm and control were the only currency worth keeping."
                    ],
                    "emotions": {
                        "surface_emotion": "Tender, unhurried restraint",
                        "hidden_underlying_emotion": "Profound chosen devotion knowing nothing in Nassau can touch what stands openly in this room",
                    },
                    "needs": ["Stay wholly present with Clara tonight in patient, equal closeness"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unarmored trust and warm physical longing blending seamlessly with clear-headed joy.",
                    "whole_life_pressure": "Ten AM Admiralty docket waiting across the sunlit harbor tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamplight catching the dark curve of Damian's jaw and open shutters framing moonlit Nassau masts.",
                        "hearing": "Gentle harbor surf lapping coral stone below the balcony.",
                        "touch_and_kinesthetics": "His warm mouth tracing slow from her lips along her jaw down to the hollow of her throat and collarbone while her fingers thread softly into his hair.",
                        "smell": "Salt breeze, linen, and cedar warmth.",
                        "taste": "Warm kiss and faint sweet rain air.",
                    },
                    "triggered_memories": ["Unclasping her grandmother's brass locket on the gala veranda in Beat 8 and realizing she never needed to put it back on."],
                    "emotions": {
                        "surface_emotion": "Warm, teasing candor softening into deep desire",
                        "hidden_underlying_emotion": "Unshakeable certainty choosing him completely eight hundred miles from home",
                    },
                    "needs": ["Draw him close without haste and claim one quiet night wholly theirs before court"],
                    "intentions": "Invite him into unhurried, restrained intimacy beside the moonlit veranda shutters.",
                    "internal_monologue": "County-Line Tavern feels a hundred years behind us tonight. Eight hundred miles past Virginia, zero brass locket, zero shortcuts, and he still looked down at cedar wood without blinking once. Let Bay Street wait until morning; tonight belongs entirely to us.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - NIGHT\n\n"
                "Warm trade winds stir mahogany louvered shutters above moonlit Nassau masts while amber lamplight softens whitewashed coral stone. Unshielded CLARA leans effortlessly into Damian's palm, her fingers sliding warm beneath his dark linen collar. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "luminous_focused_professionalism -> warm_unhurried_nassau_intimacy",
                    },
                    "Unshielded Clara welcomes Damian into unhurried consensual closeness in Nassau after his out-of-country free-will restraint",
                )
                + "\n\n"
                "CLARA\n"
                "Eight hundred miles past Bramwell's granite boundary marker, Mr. Halvorsen, an unshielded Bahamian archivist standing three feet from your sleeve, and you dropped your eyes to cedar wood without even making me say 'Close the ledger.' You really have ruined my favorite cynical theories about hundred-sixty-year-old men. Come here.\n\n"
                "She lifts smoothly onto her toes, her fingertips sliding softly into the dark hair at his nape as her lips meet his in a slow, lingering kiss full of quiet heat and unhurried certainty. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    25,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "deep_unshakeable_chosen_devotion -> anchored_tropical_restraint_and_presence",
                    },
                    "Damian meets unshielded Clara in patient, devoted restraint eight hundred miles offshore",
                )
                + "\n\n"
                "CLARA\n"
                "Slow down now. Keep your palms right there along my waist and ribs while this light cotton slips off my shoulder. Tomorrow morning Justice Rolle opens Locker Fourteen, Bay Street shows whatever cards it is hiding, and we stand upright in full daylight. Tonight I only want your mouth moving unhurried along my jaw and throat while the harbor breeze cools this room.\n\n"
                "Amber lamplight glides across warm skin as Damian's lips trace gently from her mouth along the curve of her neck down to the steady pulse above her collarbone, every caress held in patient, tender restraint while her breath warms his cheek and her hands glide softly across his shoulders.\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the sailboat lines chime out on the water and every admiralty seal stays locked outside our door. No brass lockets resting cold between us, no clever parlor wagers waiting on a library table, no old ghosts asking either of us to prove what we already lived across eighty-seven quiet days. Nothing left except warm skin, steady breath, your lips lingering softly along my collarbone, your fingers sliding gently through my hair, and two stubborn people who earned every honest inch of tonight. Hold me right here until sunrise.\n\n"
                "Her mouth finds his again in slow, deep warmth as moonlight silvering the louvers softens the curve of her neck and he draws her gently across the pale linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Night fades softly over Nassau Harbor ahead of Justice Malcolm Rolle's 10:00 AM Tuesday Locker 14 unsealing.",
            "prompt": "Advance eight hours and forty-five minutes straight out of the fade-to-black to 7:35 AM Tuesday morning inside your sunlit Nassau veranda suite as Henrik, Julian Brooks, and Isabel Morales arrive with fresh Bay Street surveillance and forensic findings.",
        },
    }

    # =========================================================================
    # BEAT 152: Morning Coffee on Bay Street (Tuesday, Dec 29, 2026 | 7:35 AM)
    # =========================================================================
    move_152 = (
        "Eight hours and forty-five minutes across the fade-to-black to seven-thirty-five bright "
        "Tuesday morning inside our sunlit coral-stone harbor suite, I swing the louvered veranda "
        "doors wide onto sparkling turquoise water while unshielded Clara pours strong island "
        "coffee beside the tiled table wearing my charcoal linen button-down with the cuffs folded "
        "cleanly twice. Stepping easily to unlatch the courtyard door when Henrik knocks beside "
        "Julian Brooks and an already-caffeinated Isabel Morales carrying fresh wire printouts, "
        "I set three stoneware mugs cleanly onto the marble tray and ask Henrik dryly who Bay "
        "Street kept under armed escort at dinner last night."
    )
    beat_152 = {
        "turn_metadata": {
            "beat_id": 152,
            "scene_title": "Morning Coffee on Bay Street",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2026-12-29T07:35:00Z",
            "in_world_day_label": "Tuesday, Dec 29, 2026 | 7:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 45 minutes",
            "calendar_check": "Advances monotonically +8h 45m from Monday 2026-12-28T22:50:00Z to Tuesday 2026-12-29T07:35:00Z; grounded inside Nassau Harbor Veranda Suite 2 hours 25 minutes before Justice Rolle's 10:00 AM gavel.",
            "why_cut_here": "Executes the crisp HBO morning-after reckoning cut straight out of Beat 151's fade-to-black, fusing three separate overnight threads before 10:00 AM court: Henrik's Bay Street observation of a closely guarded Owen Gallagher, Julian Brooks's verification of the British Colonial Treasury duty seal on Nadia Bethel's 1864 Redwing folio, and Isabel's update that Martin Galloway is digging through Hannah Greer's 1924 clearing boxes back in Virginia.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Henrik, Brooks, and Isabel want every forensic and political line converged before 10:00 AM court; Isabel refuses to share her unpublished Richmond notes without verifying them on her own press authority.",
                    "what_if_they_fail": "Walking into Justice Rolle's courtroom without understanding why Owen Gallagher is boxed in by Bayshore guards leaves them blind to Bayshore's hidden St. Michaels move.",
                    "why_now": "Two hours and twenty-five minutes until Justice Malcolm Rolle opens Admiralty Locker 14 at 10:00 AM sharp.",
                },
                "value_charge_flip": "morning_clarity: peaceful_coffee -> triple_thread_convergence_toward_court",
                "active_opposition_and_clock": "2h 25m to Tuesday 10:00 AM Admiralty Court; Bayshore guards isolating Owen Gallagher on Bay Street.",
                "someone_behaves_badly": "Isabel briskly swats Henrik's hand away from her folded Virginia wire notes until she finishes cross-checking her own bureau timestamps, keeping her unbought press boundary razor-sharp.",
            },
            "core_problem": "Their 1864 forensic case against Celeste Bain is now airtight, yet Bayshore's tight security ring around Owen Gallagher signals Bay Street is preparing a second card nobody has seen yet.",
            "pressure_and_dilemma": "Focus solely on crushing Bain's medallion inside courtroom one, OR find a lawful window during court recess to speak directly with Owen Gallagher before Bayshore seals his mouth.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara greets tropical morning relaxed and wholly unshielded while preparing for Commonwealth court.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised; Henrik specifically notes he stayed strictly on public Bay Street sidewalks.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Bramwell's Virginia home front holds spotless while the battle plays out in Nassau.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Margaret Fenwick's dawn Maryland bond check just uncovered Bayshore quietly bought St. Michaels's defaulted 1998 seawall bonds -- explaining Gallagher's Bay Street guards!",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Brooks authenticated Nadia Bethel's British Colonial Treasury duty stamp proving Alloy Pour III Sixth Seal cleared Nassau paid-in-full in Dec 1864.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Seven days left until Jan 5; Locker 14 opens in 145 minutes.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "All public-sidewalk surveillance and colonial register verification comply 100% with Justice Rolle's safe-conduct order.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "Last night two Bayshore security minders boxed Owen Gallagher into a Bay Street hotel veranda cafe, and Gallagher looked trapped rather than celebratory",
                        "Warm sea air has eased his scarred left shoulder considerably, though he stays alert for Bayshore's silent executive tier",
                    ],
                    "falsely_believes": [
                        "Gallagher is only being watched so he cannot talk to Eleanor Marsh before 10:00 AM"
                    ],
                    "hides": [
                        "Dry older-brother amusement clocking Clara comfortable in Damian's rolled charcoal linen cuffs before politely pouring his own coffee"
                    ],
                    "must_not_know": [
                        "That Senior Managing Director Hugh Albury is pressuring Gallagher to sign a St. Michaels Charter Attornment today"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Margaret Fenwick's dawn check of Maryland municipal bond records confirmed a Bayshore shell quietly bought St. Michaels's defaulted 1998 seawall reconstruction bonds three months ago",
                        "Investigator Martin Galloway is still pulling Hannah Greer's 1920s Richmond proffer boxes beside his clanking Blue Ridge radiator",
                    ],
                    "falsely_believes": [
                        "Exposing the 1998 seawall bond leverage in print will automatically free Owen Gallagher"
                    ],
                    "hides": [
                        "Sharp respect seeing Clara handle international admiralty war with total morning calm"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_julian_brooks": {
                    "knows": [
                        "Nadia Bethel's certified 1864 Redwing folio carries an authentic British Colonial Treasury embossed duty mark verifying sterling satisfaction on Dec 21, 1864",
                        "Combined with his Vault Two locket baseline and Wharf 14's fractured brass wax shard, his courtroom assay today is chemically airtight",
                    ],
                    "falsely_believes": [
                        "Today's Locker 14 opening will break Bayshore's case decisively"
                    ],
                    "hides": [
                        "Quiet scientist's exhilaration awaiting Justice Rolle's permission to run live XRF inside court"
                    ],
                    "must_not_know": [
                        "That Hugh Albury already prepared a 1924 replacement certificate to muddy his copper finding"
                    ],
                },
            },
            "cause_and_effect": "Beat 151 (Damian and Clara shared an unarmored night in Nassau) -> Because Henrik's Bay Street watch, Margaret Fenwick's 1998 St. Michaels bond trace via Isabel, and Brooks's British Colonial Treasury verification converge at 7:35 AM -> They walk into Justice Malcolm Rolle's 10:00 AM courtroom armed with airtight 1864 sterling proof AND knowing Owen Gallagher is held by municipal seawall debt.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Hand over all her private bureau printouts to Damian cheerfully.",
                    "original_chosen_reaction": "Briskly tap Henrik's fingers off her folded bureau sheet until she reads only what her Atlantic editors already cleared for public notice, reminding everyone she is not on Halvorsen Manor's legal team.",
                    "new_light_reframe": "Keeps Isabel's fiercely unbought press ethics crisp and hilarious.",
                    "voice_fingerprint_check": "Fast, sharp, independent bureau-chief cadence.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Ignore Clara wearing Damian's shirt awkwardly.",
                    "original_chosen_reaction": "Deliver one dry half-second glance at the rolled charcoal cuffs, compliment Clara on making decent island coffee unlike his brother, and pivot cleanly into detailing Owen Gallagher's two Bay Street minders.",
                    "new_light_reframe": "Reinforces Season 1-3 warm fraternal banter without breaking stakes.",
                    "voice_fingerprint_check": "Dry, grounded, unhurried Henrik voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Clear, anchored morning focus turning seamlessly from unhurried warmth into razor courtroom readiness.",
                    "whole_life_pressure": "Two hours and twenty-five minutes until Justice Malcolm Rolle opens Locker 14.",
                    "sensory_perceptions": {
                        "sight": "Bright tropical sunlight flashing off turquoise harbor water, Clara relaxed in his rolled charcoal linen shirt, and Brooks's magnified British Colonial Treasury duty seal gleaming on marble.",
                        "hearing": "Isabel snapping her notebook crisply away from Henrik's hand and palms rustling bright outside.",
                        "touch_and_kinesthetics": "Warm stoneware coffee mug solid in his fingers.",
                        "smell": "Rich dark island roast, salt harbor air, and warm limestone.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": [
                        "Clara sitting in this exact charcoal linen shirt with rolled cuffs on Christmas morning in Charleston and December eighth in Bramwell."
                    ],
                    "emotions": {
                        "surface_emotion": "Easy, razor-awake calm",
                        "hidden_underlying_emotion": "Sharp strategic recognition seeing how St. Michaels's defaulted 1998 seawall bonds explain Gallagher's terror on that launch",
                    },
                    "needs": ["Enter Locker 14's opening clean at 10:00 AM and find a lawful moment to reach Owen Gallagher during recess"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded post-intimacy steadiness snapping immediately into sharp archivist command.",
                    "whole_life_pressure": "Two hours to dress for Commonwealth Supreme Court and lock Eleanor Marsh's exhibit tabs.",
                    "sensory_perceptions": {
                        "sight": "Julian Brooks's bright blue highlight over the 1864 Colonial Treasury duty seal and Isabel's crisp St. Michaels bond memo.",
                        "hearing": "Henrik teasing Damian lightly about frontier coffee before naming Bay Street's guards.",
                        "touch_and_kinesthetics": "Soft charcoal linen sleeves folded twice over her warm wrists.",
                        "smell": "Fresh dark roast and tropical sea breeze.",
                        "taste": "Strong black coffee.",
                    },
                    "triggered_memories": ["Beat 145 seeing Owen Gallagher turn pale under Charleston's Coast Guard floodbeam."],
                    "emotions": {
                        "surface_emotion": "Relaxed morning poise sharpening fast",
                        "hidden_underlying_emotion": "Fierce determination to reach Owen Gallagher before Bayshore finishes squeezing St. Michaels",
                    },
                    "needs": ["Get Brooks's verified 1864 sterling proof onto Justice Rolle's bench at 10:00 AM and intercept Gallagher lawfully at recess"],
                    "intentions": "Connect Fenwick's 1998 seawall bond discovery to Henrik's Bay Street sighting and assign court readiness.",
                    "internal_monologue": "Defaulted nineteen-ninety-eight St. Michaels seawall bonds bought quietly by Bayshore three months ago -- that is why Owen Gallagher looked sick on that launch! Open Locker Fourteen at ten, then talk to Gallagher like a human being at recess before Bay Street breaks him.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective vigilance relaxed slightly by tropical warmth easing his scarred left shoulder.",
                    "whole_life_pressure": "Keeping track of Bayshore's silent executive floor above Celeste Bain.",
                    "sensory_perceptions": {
                        "sight": "Clara pouring real island roast cleanly in Damian's rolled charcoal cuffs.",
                        "hearing": "Isabel slapping her yellow legal sheet back out of his reach with crisp press discipline.",
                        "touch_and_kinesthetics": "Warm linen sleeve light across his healing scarred shoulder.",
                        "smell": "Dark coffee and hibiscus breeze.",
                        "taste": "Strong black roast.",
                    },
                    "triggered_memories": ["Seeing Vivienne's father's secret 2019 debt nearly break Alderbrook Hall in Season 2."],
                    "emotions": {
                        "surface_emotion": "Dry, grounded steadiness",
                        "hidden_underlying_emotion": "Alert unease sensing a much bigger player than Celeste Bain moving quietly behind Bay Street's curtains",
                    },
                    "needs": ["Flag Gallagher's tight Bayshore security cordon so Clara knows they are dealing with coercion by debt"],
                    "intentions": "Report Gallagher's Bay Street hotel guards and confirm Eleanor Marsh and Vivienne meet them on the court steps at 9:45.",
                    "internal_monologue": "Exact same playbook Grant Whitaker used on Alderbrook's twenty-nineteen boiler loan, only run offshore through St. Michaels's seawall bonds. Keep eyes wide open in that courtroom at ten.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless investigative hustle protecting her four-paper Atlantic bureau independence.",
                    "whole_life_pressure": "Nassau Tribune co-bylines going to press at noon while Martin Galloway combs Richmond's 1924 appendices.",
                    "sensory_perceptions": {
                        "sight": "Sunlit marble table cluttered with colonial duty copies and coffee mugs.",
                        "hearing": "Julian Brooks explaining British Colonial Treasury embossed watermarks.",
                        "touch_and_kinesthetics": "Crisp bureau press notes gripped cleanly under her elbow.",
                        "smell": "Island coffee and warm ocean air.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Auditing Halvorsen Manor's $450,000 endowment clean with zero favors."],
                    "emotions": {
                        "surface_emotion": "Brisk, unbought command",
                        "hidden_underlying_emotion": "Pure investigative adrenaline closing in on a hundred-year offshore banking cover-up",
                    },
                    "needs": ["Share only public-cleared St. Michaels bond facts while waiting on Martin Galloway's Virginia call"],
                    "intentions": "Deliver Fenwick's 1998 St. Michaels seawall bond find and keep her press notebook strictly off-limits.",
                    "internal_monologue": "Hands off my bureau pad, Henrik; I share what cleared public Maryland municipal rolls and not one syllable more. Wait until Martin Galloway calls back from his clanking Virginia radiator on that nineteen-twenty-four foundry trail.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - MORNING\n\n"
                "Bright Bahamian sun floods whitewashed stone through open louvered shutters. Unshielded CLARA pours dark island roast wearing Damian's charcoal linen shirt with folded cuffs as HENRIK enters beside JULIAN BROOKS and ISABEL. Isabel briskly taps Henrik's hand off her folded yellow wire notes. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    10,
                    {
                        "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs_no_locket",
                        "emotional": "warm_unhurried_nassau_intimacy -> razor_nassau_court_readiness",
                    },
                    "Unshielded Clara transitions smoothly from morning-after calm into Nassau Admiralty Court morning briefing",
                )
                + "\n\n"
                "ISABEL\n"
                "Hands off my bureau pad, Henrik; I am not on Halvorsen Manor's legal team. Here is the public-record piece that already cleared Maryland municipal bond rolls at six AM via Margaret Fenwick: three months ago, a Bayshore shell quietly bought St. Michaels's defaulted nineteen-ninety-eight seawall reconstruction bonds. That is why Owen Gallagher climbed onto Celeste Bain's launch in Charleston.\n\n"
                "HENRIK takes Clara's offered stoneware mug with one brief, dry smile at the rolled charcoal cuffs, flexing his warm scarred left shoulder easily.\n\n"
                "HENRIK\n"
                "Thank you for decent coffee, Clara; Damian still brews like a cavalry scout. And that explains what I watched strictly from public Bay Street sidewalks last night: two heavy Bayshore minders boxed Owen Gallagher into his hotel cafe like a prisoner rather than an ally. Victor Delacroix sold his harbor for fourteen million dollars; Gallagher is trying to keep his Maryland seawall from bankruptcy.\n\n"
                "JULIAN BROOKS flattens Nadia Bethel's stamped 1864 Redwing copy beside his calibration folder, crisp and intent.\n\n"
                "JULIAN BROOKS\n"
                "Meanwhile, Nadia Bethel's certified folio carries an authentic British Colonial Treasury embossed duty mark proving Bottomry Bond Six cleared Nassau paid-in-full in cotton sterling on December twenty-first, eighteen sixty-four. Pair that with Wharf Fourteen's fractured Alloy Pour Three wax shard and my Vault Two locket XRF baseline, and Justice Malcolm Rolle gets airtight chemistry when Locker Fourteen opens at ten sharp.\n\n"
                "CLARA sets her mug cleanly beside Isabel's bond printout, eyes sparkling razor-bright.\n\n"
                "CLARA\n"
                "Exact same debt trap Grant Whitaker sprang on Alderbrook Hall, only run across international water. Any word from Martin Galloway on Nadia's missing nineteen-twenty-four Bayshore folio, Isabel?\n\n"
                "ISABEL\n"
                "Martin stayed up beside his leaking Virginia radiator pulling Hannah Greer's old Richmond clearing boxes; he rings my bureau line the second he hits a date match. Change out of Damian's shirt, Clara; Eleanor Marsh and Vivienne meet us on Justice Rolle's steps at nine-forty-five, and watch Bay Street's back row carefully."
            )
        },
        "player_handoff": {
            "active_dilemma": "With two hours until Justice Malcolm Rolle opens Admiralty Locker 14, Brooks's 1864 sterling proof is airtight and Henrik plus Isabel uncovered Bayshore's 1998 seawall bond stranglehold over St. Michaels custodian Owen Gallagher.",
            "prompt": "Advance two hours and twenty-five minutes to 10:00 AM inside Nassau Supreme Court Admiralty Bench as Justice Malcolm Rolle unseals Locker 14 in open court, revealing Wharf 14's sliced 1864 Redemption Ledger and the authentic Alloy Pour III Sixth Brass Medallion.",
        },
    }

    return [
        (move_149, beat_149),
        (move_150, beat_150),
        (move_151, beat_151),
        (move_152, beat_152),
    ]


def _build_chunk_12_part3() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 153-156 (Locker Fourteen Opens, The Man From St. Michaels, Zero Point Four Percent Copper, The St. Michaels Counter-Bond)."""

    # =========================================================================
    # BEAT 153: Locker Fourteen Opens (Tuesday, Dec 29, 2026 | 10:00 AM)
    # =========================================================================
    move_153 = (
        "Two hours and twenty-five minutes later at ten sharp Tuesday morning inside Nassau's "
        "tall mahogany Supreme Court Admiralty Chamber under slow brass ceiling fans, I sit "
        "utterly still in the front gallery beside Henrik and Vivienne Hargrave with both hands "
        "resting flat on the oak rail and zero compulsion anywhere in the room. Watching Senior "
        "Admiralty Justice Malcolm Rolle nod cleanly to his court bailiffs to unseal Admiralty "
        "Locker Fourteen onto the green baize evidence table, I track Celeste Bain's level poise "
        "the exact second Eleanor Marsh and unshielded Clara lay Wharf Fourteen's fractured brass "
        "wax shard, Coast Guard Incident C-H-S twelve-twenty-six-four-oh-seven, and Nadia "
        "Bethel's certified eighteen sixty-four sterling stamp straight beside the sliced ledger."
    )
    beat_153 = {
        "turn_metadata": {
            "beat_id": 153,
            "scene_title": "Locker Fourteen Opens",
            "location_id": "loc_nassau_admiralty_court",
            "in_world_timestamp": "2026-12-29T10:00:00Z",
            "in_world_day_label": "Tuesday, Dec 29, 2026 | 10:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from 2026-12-29T07:35:00Z to 2026-12-29T10:00:00Z; grounded inside Nassau Supreme Court Admiralty Bench.",
            "why_cut_here": "Brings the sliced December 21, 1864 Cotton-Sterling Redemption Ledger and authentic Alloy Pour III Sixth Seal out into Commonwealth daylight, letting Eleanor Marsh and Clara flip Bain's home-court ambush straight back on her when Justice Malcolm Rolle orders a sworn side-by-side metallurgical assay of Bain's Charleston medallion tomorrow morning.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh and Clara want Justice Malcolm Rolle to authenticate Charleston's felony conversion proof and order live metallurgical testing comparing Locker 14's genuine Sixth Seal against Bain's parlor medallion; Celeste Bain wants Charleston's affidavits excluded as foreign jurisdictional disputes.",
                    "what_if_they_fail": "If Justice Rolle denies side-by-side metallurgical inspection, Bayshore locks Locker 14 through January 5.",
                    "why_now": "Opening gavel of Nassau Admiralty Court's 7-day escrow docket.",
                },
                "value_charge_flip": "courtroom_momentum: bayshore_home_court -> justice_rolle_orders_live_assay_of_bain_medallion",
                "active_opposition_and_clock": "Celeste Bain contesting Commonwealth admissibility; 6 days left on `trg_nassau_admiralty_escrow_injunction`; 7 days to January 5.",
                "someone_behaves_badly": "Justice Malcolm Rolle cuts crisply through Celeste Bain's polite Bahamian objection in front of a packed gallery, reminding Bayshore's counsel that his bench does not shelter sliced binding threads or unverified brass.",
            },
            "core_problem": "Bain counted on Bahamian evidentiary hurdles blocking American claims, yet Nadia Bethel's certified primary 1864 'SATISFIED IN STERLING' colonial stamp just opened Justice Rolle's bench wide.",
            "pressure_and_dilemma": "Justice Rolle sets live forensic assay for tomorrow at 10:30 AM -- giving Bayshore twenty-four dangerous hours to unleash whatever counter-stroke Hugh Albury is preparing behind closed doors.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Bain, Marsh, and Vivienne remain vervain-steeped while unshielded Clara enters primary Bahamian evidence cleanly before Justice Rolle.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised anywhere inside Nassau Supreme Court.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One remains safely untouched in Virginia throughout Nassau's opening session.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Pinckney's unanimous Charleston expulsion resolution enters Bahamian record stripping Delacroix of all Wharf 14 authority.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Locker 14 opens revealing the genuine sand-cast Nov 1864 Alloy Pour III Sixth Seal right beside Wharf 14's fractured wax shard.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Nadia Bethel's certified 'SATISFIED IN STERLING' colonial stamp directly challenges the validity of Bayshore's Jan 5 lien.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Justice Rolle orders Celeste Bain to surrender her Charleston parlor medallion into court escrow for Julian Brooks's sworn XRF assay tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_justice_rolle": {
                    "knows": [
                        "Locker 14's stitched 1864 Redemption Ledger bears razor-fresh cut binding threads matching the Wharf 14 wax shard logged by Charleston's Deputy Marshal and Coast Guard Incident CHS-1226-407",
                        "Nassau's own Public Maritime Archives certified Brigantine Redwing's 1864 cargo as 'SATISFIED IN STERLING' under British Colonial Treasury seal",
                    ],
                    "falsely_believes": [
                        "This is strictly a high-stakes historic maritime escrow and corporate fraud action"
                    ],
                    "hides": [
                        "Austere Commonwealth judicial displeasure seeing Bay Street's counsel treat his Supreme Court Locker like a private diplomatic shield"
                    ],
                    "must_not_know": [
                        "Anything supernatural about Damian Halvorsen, Henrik, or vervain"
                    ],
                },
                "npc_celeste_bain": {
                    "knows": [
                        "Nadia Bethel broke Gavin Pratt's stall and certified the 1864 Redwing 'SATISFIED IN STERLING' duty record",
                        "Justice Rolle just ordered her Mills House parlor medallion surrendered for Julian Brooks's live XRF assay tomorrow at 10:30 AM",
                    ],
                    "falsely_believes": [
                        "Hugh Albury will allow her to present the 1924 replacement certificate cleanly herself tomorrow"
                    ],
                    "hides": [
                        "Cold razor tension as Justice Rolle cuts off her objection in open court"
                    ],
                    "must_not_know": [
                        "That Hugh Albury intends to sideline her publicly tomorrow afternoon and seize courtroom lead himself"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The authentic 1864 Cotton-Sterling Redemption Ledger and true Alloy Pour III Sixth Seal are now safely under Justice Rolle's direct eye",
                        "Owen Gallagher is sitting pale in the rear wooden gallery under two Bayshore guards -- giving them a noon recess window outside",
                    ],
                    "falsely_believes": [
                        "Julian Brooks's 10:30 AM assay tomorrow may close Bayshore's Jan 5 lien outright"
                    ],
                    "hides": [
                        "Quiet triumph watching Justice Rolle demand Bain's velvet medallion case on the spot"
                    ],
                    "must_not_know": [
                        "That Hugh Albury is driving toward the courthouse arcade right now"
                    ],
                },
            },
            "cause_and_effect": "Beat 152 (Brooks verified Bethel's 1864 colonial sterling stamp and Henrik flagged Gallagher's guards) -> Because Eleanor Marsh and Clara enter the Wharf 14 wax shard, Coast Guard log, and certified Bahamian sterling stamp directly as Locker 14 unseals -> Justice Malcolm Rolle compels Celeste Bain to surrender her parlor medallion for sworn live XRF assay tomorrow at 10:30 AM and adjourns for midday recess.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_justice_rolle",
                    "obvious_cliche_reaction": "Act corruptly in Bayshore's pocket simply because this is Nassau.",
                    "original_chosen_reaction": "Preside with crisp, incorruptible Bahamian Commonwealth majesty -- zero patience for American shortcuts OR Bay Street sleight of hand -- immediately spotting the freshly sliced linen threads and ordering Bain's parlor medallion into court custody.",
                    "new_light_reframe": "Makes Nassau feel like a real, dignified sovereign jurisdiction rather than a movie-cliché banana republic.",
                    "voice_fingerprint_check": "Measured, austere British-Bahamian senior jurist cadence.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Refuse to hand over the medallion and get held in contempt.",
                    "original_chosen_reaction": "Surrender her dark velvet medallion case onto the bailiff's silver tray without a tremor, calmly reserving Bayshore's right to introduce 1924 corporate registry filings tomorrow.",
                    "new_light_reframe": "Maintains Bain's icy poise while subtly foreshadowing Hugh Albury's 1924 counter-move.",
                    "voice_fingerprint_check": "Unflappable Bahamian-Oxford admiralty precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor courtroom awareness catching both Justice Rolle's unimpeachable integrity and Owen Gallagher's pale, rigid posture three rows back in the wooden gallery.",
                    "whole_life_pressure": "Knowing Bayshore will not sit idle for twenty-four hours before Brooks's live XRF assay.",
                    "sensory_perceptions": {
                        "sight": "Slow brass ceiling fans turning overhead, Justice Malcolm Rolle in crisp crimson-trimmed Commonwealth silk inspecting Locker 14's sliced stitched ledger and dull sand-cast 1864 Sixth Seal, and Owen Gallagher gripping his wooden bench edge behind two thick-necked guards.",
                        "hearing": "The clean click of Bain's velvet medallion box landing onto the bailiff's tray.",
                        "touch_and_kinesthetics": "Warm polished mahogany gallery rail smooth beneath his open palms.",
                        "smell": "Mahogany polish, old rag vellum, tropical humidity, and Bain's faint vervain oil.",
                        "taste": "Dry courtroom air.",
                    },
                    "triggered_memories": [
                        "Senior Judge Halstead stepping down from Bramwell's bench in Beat 118 to read Horace Whitaker's underside waiver aloud."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, appreciative poise",
                        "hidden_underlying_emotion": "Alert tactical wariness spotting Bain's calm mention of '1924 corporate registry filings' and noticing Owen Gallagher staring shaken at the genuine 1864 ledger",
                    },
                    "needs": ["Speak lawfully with Owen Gallagher during midday recess before Bayshore pulls him behind closed doors"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_justice_rolle",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years on the Bahamian Admiralty Bench giving him an instinctive nose for doctored commercial stories.",
                    "whole_life_pressure": "Three New Year's maritime cargo injunctions waiting on his afternoon chambers desk.",
                    "sensory_perceptions": {
                        "sight": "Freshly razor-cut linen binding threads along Locker 14's 1864 ledger matching the sealed Charleston wax shard to the exact fracture curve.",
                        "hearing": "Bain trying smoothly to pivot away from the sliced stitching.",
                        "touch_and_kinesthetics": "Crisp white cotton evidence gloves holding the dull 1864 sand-cast Sixth Seal.",
                        "smell": "Aged wax, leather, and ceiling-fan oil.",
                        "taste": "Plain cold water.",
                    },
                    "triggered_memories": ["Throwing out an offshore shipping cartel's doctored salvage lien back in 2014."],
                    "emotions": {
                        "surface_emotion": "Austere Commonwealth gravity",
                        "hidden_underlying_emotion": "Cold professional irritation at Bayshore trying to launder a sliced Charleston ledger through his Locker 14",
                    },
                    "needs": ["Establish primary provenance cleanly through sworn forensic testing tomorrow morning"],
                    "intentions": "Cut off Bain's procedural stall, impound her Charleston parlor medallion for Brooks's 10:30 AM assay tomorrow, and recess cleanly.",
                    "internal_monologue": "Freshly sliced linen binding threads matching a Charleston Deputy Marshal's wax shard, plus our own Parliament Street archives certifying 'SATISFIED IN STERLING' in eighteen sixty-four. Place that shiny parlor medallion onto my bailiff's tray right now, Counselor Bain.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Iron self-command hiding a sudden sharp chill as Justice Rolle turns squarely against her procedural objection.",
                    "whole_life_pressure": "Hugh Albury waiting at Bay Street demanding why Gavin Pratt failed to hold Parliament Street's archive closed.",
                    "sensory_perceptions": {
                        "sight": "Justice Rolle's penetrating gaze fixed straight on the freshly cut linen threads of Locker 14's ledger.",
                        "hearing": "Isabel's rapid ballpoint scratching on the press bench behind her.",
                        "touch_and_kinesthetics": "Velvet medallion box leaving her gloved fingers onto cool brass tray.",
                        "smell": "Beeswax polish and humid harbor breeze through tall arched windows.",
                        "taste": "Bitter vervain pastille.",
                    },
                    "triggered_memories": ["Warning Pratt yesterday that Nadia Bethel must not release the 1864 Redwing ledger."],
                    "emotions": {
                        "surface_emotion": "Immaculate courtroom grace",
                        "hidden_underlying_emotion": "Stung professional alarm realizing Hugh Albury will now intervene directly",
                    },
                    "needs": ["Comply gracefully with Rolle's assay order while reserving Bayshore's right to file counter-instruments tomorrow"],
                    "intentions": "Hand over the velvet box smoothly and prepare to meet Hugh Albury outside.",
                    "internal_monologue": "Pratt failed at Parliament Street, Rolle just impounded my parlor medallion for Brooks's spectrometer, and Hugh is going to be glacial when I walk out these doors. Reserve our nineteen-twenty-four filings cleanly and keep my voice level.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Archivist exhilaration seeing both real 1864 artifacts finally in open Commonwealth daylight.",
                    "whole_life_pressure": "Spotting Owen Gallagher sitting pale and shaken three wooden benches behind Bain's guards.",
                    "sensory_perceptions": {
                        "sight": "Dull antique patina on Locker 14's authentic 1864 Sixth Seal glowing totally different from Bain's bright 1920s reproduction.",
                        "hearing": "Justice Rolle striking his mahogany gavel cleanly for midday recess.",
                        "touch_and_kinesthetics": "Warm brass clasp of her archival binder solid beneath her hand.",
                        "smell": "Old vellum, lemon wood oil, and sea air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Watching Julian Brooks lift the Fourth Seal box in Bramwell Courthouse three weeks ago."],
                    "emotions": {
                        "surface_emotion": "Crisp, clear-eyed command",
                        "hidden_underlying_emotion": "Urgent focus noticing Owen Gallagher slipping quietly toward the shaded colonnade during recess",
                    },
                    "needs": ["Lock tomorrow's 10:30 AM live XRF order and reach Owen Gallagher outside before Bayshore seals him away"],
                    "intentions": "Confirm Brooks's assay schedule with Eleanor Marsh and nod subtly toward Gallagher exiting into the arcade.",
                    "internal_monologue": "Justice Rolle is incorruptible, Locker Fourteen's Sixth Seal is dull sand-cast antique brass right beside Bain's shiny counterfeit, and Owen Gallagher just heard 'SATISFIED IN STERLING' read aloud in open court. Catch him under the arcade right now.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - MORNING\n\n"
                "Slow brass fans turn beneath high mahogany rafters. Bailiffs unlock Admiralty Locker Fourteen onto green baize before SENIOR JUSTICE MALCOLM ROLLE, sixty-three, revealing Wharf 14's sliced 1864 Redemption Ledger and a dull, sand-cast antique Brass Medallion. ELEANOR MARSH and unshielded CLARA step forward beside JULIAN BROOKS while Damian, HENRIK, and VIVIENNE HARGRAVE watch motionless from the rail. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_justice_rolle",
                    50,
                    {
                        "location": "nassau_admiralty_court",
                        "age": 63,
                        "role": "senior_admiralty_justice_bahamas_supreme_court",
                        "emotional": "austere_incorruptible_commonwealth_scrutiny",
                    },
                    "Senior Admiralty Justice Malcolm Rolle unseals Locker 14 in open court and examines the freshly sliced 1864 ledger",
                )
                + "\n\n"
                "ELEANOR MARSH\n"
                "My Lord, Exhibit One: Charleston Battery's unanimous resolution stripping Victor Delacroix, Coast Guard Incident C-H-S twelve-twenty-six-four-oh-seven, and the County Deputy Marshal's sealed eighteen sixty-four wax shard matching those razor-fresh cut binding threads to the exact millimeter.\n\n"
                "CLARA lays Nadia Bethel's stamped Bahamian folio smoothly onto the clerk's blotter.\n\n"
                "CLARA\n"
                "And Exhibit Two, My Lord: certified primary colonial records from Nassau's own Public Maritime Archives confirming Brigantine Redwing cleared this harbor December twenty-first, eighteen sixty-four with Thomas Hargrave's Alloy Pour Three Sixth Medallion under British Colonial Treasury Duty Stamp 'SATISFIED IN STERLING.' Bayshore's January fifth recoupment lien rests on a debt paid off a hundred sixty-two years ago.\n\n"
                "CELESTE BAIN rises smoothly, crisp and level.\n\n"
                "CELESTE BAIN\n"
                "My Lord, South Carolina custody disputes lie outside Commonwealth in rem jurisdiction, and colonial duty marks never extinguished sovereign collateral recitals inside Bayshore's private ledger.\n\n"
                "JUSTICE MALCOLM ROLLE lowers his spectacles sharply, silencing Bain with glacial judicial bite.\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Do not lecture this bench on Commonwealth jurisdiction while razor-fresh cut stitching sits beneath my nose, Counselor Bain. Nor will I overlook Chief Chemist Brooks's sworn motion alleging the medallion you presented in Charleston carries modern electrolytic copper. Place your velvet medallion case onto my bailiff's tray immediately for sworn side-by-side metallurgical assay tomorrow morning at ten-thirty sharp.\n\n"
                "Without flinching, Bain sets her velvet case cleanly onto the bailiff's silver tray. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_celeste_bain",
                    50,
                    {
                        "emotional": "alert_velvet_guard -> stung_icy_recalculation",
                        "knowledge_gained": "nadia_bethel_certified_1864_sterling_stamp_and_rolle_impounded_her_parlor_medallion_for_xrf",
                    },
                    "Justice Rolle cuts down Bain's procedural objection and impounds her Charleston medallion for Brooks's live XRF assay",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "With full respect, My Lord; Bayshore complies gladly, reserving our statutory right to enter nineteen-twenty-four corporate registry filings and third-party coastal instruments tomorrow afternoon.\n\n"
                "Justice Rolle bangs his mahogany gavel cleanly for midday recess. Three rows back, a pale OWEN GALLAGHER slips abruptly past two Bayshore minders toward the shaded arcade doors. CLARA turns sharp to Damian.\n\n"
                "CLARA\n"
                "Did you hear her say 'third-party coastal instruments,' Damian? Owen Gallagher just walked out onto the colonnade looking like he saw a ghost; come catch him in daylight before Bayshore locks him inside a car."
            )
        },
        "player_handoff": {
            "active_dilemma": "Justice Malcolm Rolle ordered Celeste Bain's parlor medallion impounded for Julian Brooks's sworn XRF assay tomorrow at 10:30 AM, yet Bain hinted ominously at '1924 corporate registry filings and third-party coastal instruments' right as a shaken Owen Gallagher stepped out onto the sunlit colonnade.",
            "prompt": "Advance three hours and forty-five minutes to 1:45 PM under Nassau's shaded limestone Admiralty Colonnade to speak lawfully and without compulsion with St. Michaels custodian Owen Gallagher before Bayshore's top executive pulls up to the curb.",
        },
    }

    # =========================================================================
    # BEAT 154: The Man From St. Michaels (Tuesday, Dec 29, 2026 | 1:45 PM)
    # =========================================================================
    move_154 = (
        "Three hours and forty-five minutes later at one-forty-five warm Tuesday afternoon beneath "
        "the shaded coral-stone arches of Nassau's Admiralty Colonnade while two Bayshore security "
        "minders watch stiffly from ten yards down the sunlit steps, I step calmly into plain view "
        "beside unshielded Clara and Henrik with hands empty and zero compulsion facing St. "
        "Michaels custodian Owen Gallagher. Keeping my tone wholly unsentimental as Gallagher "
        "grips a crumpled paper cup beside the limestone pillar, I tell him plainly that we "
        "already know Bayshore bought St. Michaels's defaulted nineteen-ninety-eight seawall bonds "
        "three months ago, and ask him cleanly what third-party instrument Celeste Bain expects "
        "him to sign before tomorrow afternoon."
    )
    beat_154 = {
        "turn_metadata": {
            "beat_id": 154,
            "scene_title": "The Man From St. Michaels",
            "location_id": "loc_nassau_courthouse_arcade",
            "in_world_timestamp": "2026-12-29T13:45:00Z",
            "in_world_day_label": "Tuesday, Dec 29, 2026 | 1:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h 45m from 2026-12-29T10:00:00Z to 2026-12-29T13:45:00Z; grounded beneath Nassau's Admiralty Colonnade.",
            "why_cut_here": "Reveals Owen Gallagher's tragic human bind (unlike mercenary Delacroix, Gallagher is terrified Bayshore's New Year's Day foreclosure on St. Michaels's 1998 seawall bonds will bankrupt his Maryland harbor town), showcases Clara's sharp unsentimental candor, and introduces Bayshore's true apex predator -- Senior Managing Director Hugh Albury (67) -- stepping calmly out of a silver limousine straight onto the arcade.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Damian, and Henrik want Owen Gallagher to refuse signing any Bayshore cross-collateral instrument and stand openly with the five coastal houses; Owen Gallagher wants assurance St. Michaels's seawall will not foreclose on New Year's Day if he defies Bay Street.",
                    "what_if_they_fail": "If Gallagher signs over St. Michaels's original 1864 Charter Seal to Bayshore as cross-collateral security, Hugh Albury freezes Locker 14 even after Brooks proves Bain's medallion is counterfeit.",
                    "why_now": "Bayshore's Senior Managing Director Hugh Albury just pulled up to the arcade curb to collect Gallagher personally.",
                },
                "value_charge_flip": "gallagher_flip_hope: wavering_toward_honesty -> interrupted_by_hugh_albury_arrival",
                "active_opposition_and_clock": "Bayshore Senior Managing Director Hugh Albury (67) arriving personally; New Year's Day foreclosure threat hanging over St. Michaels's 1998 seawall bonds; 20h 45m to Brooks's XRF assay.",
                "someone_behaves_badly": "Clara refuses to pat Owen Gallagher's shoulder or offer cheap comfort when he pleads town poverty, reminding him bluntly that Bramwell deeded 312 timber acres and Vivienne Hargrave cleared burnt glass in frost rather than handing a predator her vault keys.",
            },
            "core_problem": "Bayshore does not break decent custodians with cartoon threats -- it buys their town's defaulted seawall bonds and makes betrayal feel like civic duty.",
            "pressure_and_dilemma": "Gallagher sees Bayshore lied to him about 1864 sterling satisfaction and Bain's medallion, yet walking away from Hugh Albury right now triggers St. Michaels's January 1 municipal receivership unless his Maryland board moves fast.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Owen Gallagher and arriving Hugh Albury are both vervain-steeped; persuasion runs 100% on human honesty and conscience.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion used on Gallagher, his minders, or Albury.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara invokes Bramwell's real Season 1-2 price (312 timber acres + $450,000 conservation endowment) as living proof nobody buys safety by kneeling.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Gallagher's 1998 seawall bond debt exposes the exact final hinge of the Southern Seaboard Schism.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Gallagher confirms he never knew Bain's Charleston medallion was a 1924 copy until hearing Justice Rolle impound it.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Hugh Albury arrives to reinforce Bayshore's January 5 squeeze using St. Michaels's original 1864 charter as fresh collateral.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Public colonnade conversation strictly honors Bahamian safe-conduct rules.",
                },
            ],
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": [
                        "Bayshore holds $6.4M of St. Michaels's defaulted 1998 seawall reconstruction bonds and gave him until tomorrow morning to sign a Third-Party Admiralty Attornment pledging St. Michaels's original 1864 charter seal",
                        "Hearing Justice Rolle read 'SATISFIED IN STERLING' and impound Bain's medallion shattered his belief that Bayshore held legitimate 1864 title",
                    ],
                    "falsely_believes": [
                        "His Maryland local board will collapse if St. Michaels faces a New Year's Day bond acceleration"
                    ],
                    "hides": [
                        "Sick, cornered shame staring at Hugh Albury's silver Rolls-Royce rolling up to the curb"
                    ],
                    "must_not_know": [
                        "That Margaret Fenwick is already organizing St. Michaels's Maryland trustees to block any unilateral pledge"
                    ],
                },
                "npc_hugh_albury": {
                    "knows": [
                        "Celeste Bain lost control of Parliament Street's archive and let Justice Rolle impound her 1924 medallion",
                        "Once Gallagher signs St. Michaels's Admiralty Attornment tomorrow morning, Commonwealth cross-collateral law freezes Locker 14 cleanly regardless of Julian Brooks's spectrometer",
                    ],
                    "falsely_believes": [
                        "Bramwell and Baltimore will fold or surrender Vault One's mahogany Fourth Seal box once St. Michaels's charter sits inside his Bay Street vault"
                    ],
                    "hides": [
                        "Patrician British-Bahamian contempt for Celeste Bain's tactical slippage -- he is already preparing to strip her courtroom lead tomorrow afternoon"
                    ],
                    "must_not_know": [
                        "That Martin Galloway in Virginia is already hunting Hannah Greer's 1924 Dominion-Bayshore cables"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Hugh Albury -- not Celeste Bain -- is the true steel behind Bayshore Maritime Holdings",
                        "Bayshore is squeezing Gallagher to pledge St. Michaels's original 1864 charter seal before tomorrow's hearing",
                    ],
                    "falsely_believes": [
                        "Gallagher still might find the nerve to refuse Albury tonight"
                    ],
                    "hides": [
                        "Sudden ice-cold clarity taking the exact measure of Hugh Albury's quiet, unhurried menace"
                    ],
                    "must_not_know": [
                        "That Albury will force Gallagher's signature forty minutes before tomorrow afternoon's session"
                    ],
                },
            },
            "cause_and_effect": "Beat 153 (Gallagher walked shaken out of Justice Rolle's court after hearing 'SATISFIED IN STERLING') -> Because Damian, Clara, and Henrik confront Gallagher cleanly under the arcade exposing his 1998 seawall bond squeeze just as Bayshore Senior Managing Director Hugh Albury steps out of his limousine to reclaim Gallagher -> The coalition finally meets Bayshore's true mastermind and learns St. Michaels's original 1864 charter is tomorrow's real target.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Immediately defect on the spot and hug Clara.",
                    "original_chosen_reaction": "Wince sharply at Clara's unsparing truth about Alderbrook and Bramwell's 312 acres, admit with quiet Maryland dread that six point four million in defaulted seawall bonds wipes out St. Michaels's harbor by Friday, and freeze the exact second Hugh Albury's silver door opens.",
                    "new_light_reframe": "Makes Gallagher's eventual capitulation in Beat 156 deeply human and heartbreaking rather than villainous.",
                    "voice_fingerprint_check": "Weathered, burdened Eastern Shore harbor-town custodian cadence.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "obvious_cliche_reaction": "Threaten Damian loudly or sneer like a Bond villain.",
                    "original_chosen_reaction": "Step out of his cream Rolls-Royce in immaculate tropical tailoring, greet Henrik and Damian with soft-spoken old-world banking courtesy -- casually naming 1864 without raising his voice an inch -- and invite Mr. Gallagher politely into the shade of the car to discuss St. Michaels's municipal seawall.",
                    "new_light_reframe": "Establishes Hugh Albury instantly as a far colder, older-money apex antagonist than Whitaker or Bain.",
                    "voice_fingerprint_check": "Quiet, aristocratic London-Nassau merchant-banker tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Instant recognition meeting Hugh Albury's unhurried gaze -- catching bitter aged vervain oil and old merchant-banker ruthlessness far deeper than Celeste Bain's.",
                    "whole_life_pressure": "Watching Henrik stiffen imperceptibly beside his shoulder as Albury smoothly calls them both by their 1864 surname.",
                    "sensory_perceptions": {
                        "sight": "Silver Rolls-Royce gleaming against whitewashed coral arches, Owen Gallagher's white knuckles crushing a paper water cup, and Hugh Albury (67) adjusting a pale panama hat with quiet unhurried ease.",
                        "hearing": "Limousine doors clicking shut with heavy muted precision over distant Bay Street traffic.",
                        "touch_and_kinesthetics": "Cool limestone arch shadow resting across his linen collar.",
                        "smell": "Leather upholstery, aged cedar cologne, bitter vervain leaf, and warm sea air.",
                        "taste": "Dry warm breeze.",
                    },
                    "triggered_memories": [
                        "Grant Whitaker's parting warning in federal handcuffs back in Beat 119: 'you may almost miss a civilized Richmond banker.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, razor-focused stillness",
                        "hidden_underlying_emotion": "Grim electric clarity realizing Grant Whitaker's Beat 119 warning was about Hugh Albury",
                    },
                    "needs": ["Alert Eleanor Marsh and Margaret Fenwick immediately about Gallagher's St. Michaels charter pledge before tomorrow"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Crushing civic guilt colliding with raw fear for his Eastern Shore town's solvency.",
                    "whole_life_pressure": "St. Michaels's January 1 municipal bond acceleration notice tucked folded inside his breast pocket.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury standing quietly beside an open cream limousine door smiling like an uncle at a funeral.",
                        "hearing": "Clara's clean, unsparing voice echoing right beside his ear.",
                        "touch_and_kinesthetics": "Paper cup crumpling flat inside his sweating palm.",
                        "smell": "Warm coral dust and leather car interior.",
                        "taste": "Bitter metallic anxiety.",
                    },
                    "triggered_memories": ["Standing on St. Michaels's hurricane-cracked seawall in 1998 promising local watermen he would keep the harbor standing."],
                    "emotions": {
                        "surface_emotion": "Cornered, defensive exhaustion",
                        "hidden_underlying_emotion": "Sick shame realizing he walked onto Bain's launch believing a lie and now cannot climb off",
                    },
                    "needs": ["Buy twenty-four hours without triggering immediate January 1 acceleration on St. Michaels"],
                    "intentions": "Admit the $6.4M seawall bond trap honestly to Clara, then step reluctantly toward Albury's waiting car.",
                    "internal_monologue": "She is right -- Vivienne Hargrave took burnt glass in winter frost and stood upright, and I climbed onto a Bay Street boat over seawall bonds. God help me, if I walk past Hugh Albury's car right now, my town loses its harbor before Friday.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "entity_type": "human",
                    "unconscious_effects": "Forty years steering Bayshore Maritime Holdings' offshore dynasty without ever needing to raise his voice.",
                    "whole_life_pressure": "Cleaning up Celeste Bain's sloppy Parliament Street lapse before New Year's Eve.",
                    "sensory_perceptions": {
                        "sight": "Unshielded Clara standing unflinching beside two hundred-sixty-two-year-old Virginia brothers.",
                        "hearing": "Gallagher's quiet hesitant footstep moving toward the open Rolls door.",
                        "touch_and_kinesthetics": "Cool ivory cane handle smooth beneath his manicured palm.",
                        "smell": "Warm coral stone, sea breeze, and faint vervain pastille.",
                        "taste": "Dry lime tonic.",
                    },
                    "triggered_memories": ["Reading Horace Whitaker's 1864 Nassau Ledger IV folio in his grandfather's Bay Street vault as a young barrister."],
                    "emotions": {
                        "surface_emotion": "Immaculate old-world urbanity",
                        "hidden_underlying_emotion": "Quiet cold contempt for amateurs who think one conservation spectrometer unsettles Bay Street",
                    },
                    "needs": ["Collect Owen Gallagher cleanly and lock his St. Michaels Charter Attornment before tomorrow afternoon"],
                    "intentions": "Introduce himself politely to Damian, Henrik, and Clara, neutralize their recess push, and escort Gallagher into his car.",
                    "internal_monologue": "So these are the celebrated Virginia brothers who beat Grant Whitaker without touching a single mind. Admirable discipline, truly -- and wholly irrelevant once Mr. Gallagher's Maryland charter sits inside my Bay Street vault tomorrow afternoon.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Zero tolerance for polite self-deception paired with razor recognition of true danger in Hugh Albury.",
                    "whole_life_pressure": "Twenty hours until Brooks's live XRF assay -- and now knowing Bayshore is going straight for St. Michaels's original charter.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury's unhurried smile cutting straight past Gallagher's trembling shoulders.",
                        "hearing": "Henrik muttering softly beside her as the silver sedan pulls away down Bay Street.",
                        "touch_and_kinesthetics": "Cool shaded limestone column firm beside her fingertips.",
                        "smell": "Warm sea air and expensive cedar cologne lingering off the curb.",
                        "taste": "Clean afternoon air.",
                    },
                    "triggered_memories": ["Facing Vivienne Hargrave in Halvorsen Manor's frost-bright sunroom when Vivienne held Hannah Greer's phone number."],
                    "emotions": {
                        "surface_emotion": "Sharp, unsparing candor",
                        "hidden_underlying_emotion": "Cold alert respect recognizing Hugh Albury as a vastly deadlier adversary than Celeste Bain",
                    },
                    "needs": ["Warn Eleanor Marsh and Margaret Fenwick immediately about Albury's St. Michaels seawall bond trap"],
                    "intentions": "Deliver one last honest anchor to Gallagher before he enters the car, then name Albury's real endgame cleanly.",
                    "internal_monologue": "Grant Whitaker was not talking about Celeste Bain when he warned us in cuffs -- he meant Hugh Albury. Phone Margaret Fenwick right now; if Albury forces St. Michaels's original eighteen sixty-four charter out of Gallagher before tomorrow afternoon, Julian's copper assay will not be enough.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU ADMIRALTY COLONNADE - AFTERNOON\n\n"
                "Shaded coral arches shelter OWEN GALLAGHER beside a crumpled water cup ten yards from two rigid Bayshore minders as Damian, unshielded CLARA, and HENRIK step smoothly into daylight with empty hands. Gallagher stares down at wet flagstones, voice ragged.\n\n"
                "OWEN GALLAGHER\n"
                "Six point four million dollars, Mr. Halvorsen. Bayshore bought St. Michaels's defaulted nineteen-ninety-eight seawall reconstruction bonds quietly in October and gave me until tomorrow to execute a Third-Party Admiralty Attornment pledging our original eighteen sixty-four Maryland charter seal, or they accelerate municipal foreclosure on New Year's Day. I swore to God I believed Celeste Bain's medallion was authentic and Charleston's vault was theirs until Justice Rolle read 'SATISFIED IN STERLING' ten minutes ago.\n\n"
                "CLARA steps half a pace closer, wholly unsparing and dry-eyed.\n\n"
                "CLARA\n"
                "Do not sell yourself cheap pity on coral stone, Mr. Gallagher. Bramwell Crossing deeded away three hundred twelve timber acres forever so our neighbors kept clean water, and Vivienne Hargrave cleared burnt glasshouse ribs in Virginia frost rather than hand Grant Whitaker her grandfather's vault keys. Once you hand Bayshore St. Michaels's eighteen sixty-four charter seal, they will still strip your seawall in March.\n\n"
                "HENRIK\n"
                "Walk back into court with Eleanor Marsh right now, Owen. Annapolis, Charleston, Savannah, Cape May, and Bramwell will stand beside St. Michaels's Maryland trustees tonight.\n\n"
                "Gallagher lifts his gaze, hovering one raw second on the edge of saying yes, when a silver Rolls-Royce glides silent to the curb. HUGH ALBURY, sixty-seven, immaculate in cream tropical tailoring and smelling faintly of bitter vervain, steps smoothly out onto the sunlit colonnade. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_hugh_albury",
                    75,
                    {
                        "location": "nassau_courthouse_arcade",
                        "age": 67,
                        "role": "senior_managing_director_bayshore_maritime_holdings",
                        "vervain_protected": True,
                        "emotional": "patrician_old_world_command",
                    },
                    "Bayshore Senior Managing Director Hugh Albury arrives personally on Nassau's Admiralty Colonnade to intercept Owen Gallagher",
                )
                + "\n\n"
                "HUGH ALBURY\n"
                "Good afternoon, Miss Reid, gentlemen of Halvorsen Manor. Hugh Albury, Senior Managing Director, Bayshore Maritime Holdings. Forgive our Miss Bain's untidy morning in chambers; she is an admirable litigator, yet occasionally forgets how politely sovereign maritime trusts actually settle disputes. Mr. Gallagher, your St. Michaels municipal bond counsel is waiting on my car telephone; shall we step out of this glare?\n\n"
                "Defeat washes clean across Gallagher's face as he walks slowly past Henrik into the cool leather backseat. The silver limousine glides quietly down Bay Street. CLARA watches its taillights vanish, calm and ice-clear.\n\n"
                "CLARA\n"
                "That is who Grant Whitaker meant in federal handcuffs three weeks ago, Damian. Call Margaret Fenwick right now; tomorrow morning Julian breaks Bain's counterfeit brass in open court, and tomorrow afternoon Hugh Albury springs St. Michaels straight across Justice Rolle's bench."
            )
        },
        "player_handoff": {
            "active_dilemma": "Bayshore's true mastermind, Senior Managing Director Hugh Albury, just pulled a wavering Owen Gallagher back into his limousine over St. Michaels's $6.4M defaulted 1998 seawall bonds -- setting up a collision between Julian Brooks's sworn XRF assay tomorrow morning and Albury's St. Michaels counter-stroke.",
            "prompt": "Advance twenty hours and forty-five minutes to Wednesday, December 30 at 10:30 AM inside Nassau Supreme Court Admiralty Bench as Chief Conservation Chemist Julian Brooks runs live side-by-side XRF spectrometry comparing Locker 14's authentic 1864 Sixth Seal against Celeste Bain's Charleston parlor medallion.",
        },
    }

    # =========================================================================
    # BEAT 155: Zero Point Four Percent Copper (Wednesday, Dec 30, 2026 | 10:30 AM)
    # =========================================================================
    move_155 = (
        "Twenty hours and forty-five minutes later at ten-thirty Wednesday morning inside hushed "
        "Nassau Supreme Court Admiralty Bench while warm tropical sun slants across green baize, "
        "I sit rock-still behind the mahogany rail beside Henrik and unshielded Clara with hands "
        "empty and zero compulsion as Chief Conservation Chemist Julian Brooks snaps on white "
        "cotton gloves beside Vivienne Hargrave's scorched eighteen sixty-four Alderbrook foundry "
        "pour-book. Watching Justice Malcolm Rolle lean directly over Brooks's portable XRF "
        "readout comparing Locker Fourteen's dull sand-cast Sixth Seal against Celeste Bain's "
        "gleaming Charleston parlor medallion, I keep my eyes fixed past Bain's stiff shoulders "
        "onto Hugh Albury sitting motionless in Bayshore's back counsel chair."
    )
    beat_155 = {
        "turn_metadata": {
            "beat_id": 155,
            "scene_title": "Zero Point Four Percent Copper",
            "location_id": "loc_nassau_admiralty_court",
            "in_world_timestamp": "2026-12-30T10:30:00Z",
            "in_world_day_label": "Wednesday, Dec 30, 2026 | 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 45 minutes",
            "calendar_check": "Advances monotonically +20h 45m from Tuesday 2026-12-29T13:45:00Z to Wednesday 2026-12-30T10:30:00Z; grounded inside Nassau Supreme Court Admiralty Bench.",
            "why_cut_here": "Pays off the complete Season 1->2->3 Alloy Pour III metallurgical chain (Evelyn Reid's Vault Two brass locket -> Fourth Seal underside plate -> Thomas Hargrave's Nov 1864 pour-book -> Locker 14's true Sixth Seal vs. Bain's 0.4% electrolytic-copper 1924 counterfeit) right in front of Justice Malcolm Rolle -- pushing victory to the razor brink right before Hugh Albury rises quietly to drop Season 3's Midpoint Reversal!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian Brooks, Vivienne Hargrave, and Eleanor Marsh want Justice Rolle to rule Bayshore's Sixth Seal claim fraudulent and return Wharf 14's 1864 Redemption Ledger to Charleston immediately; Hugh Albury wants to wait until Brooks finishes destroying Celeste Bain's credibility before seizing the floor with his St. Michaels counter-bond.",
                    "what_if_they_fail": "Even winning pure chemistry on the 1924 medallion leaves the bench open to Albury's afternoon cross-collateral ambush.",
                    "why_now": "Live Commonwealth courtroom XRF assay -- the exact moment Bain's hundred-year bluff shatters in daylight.",
                },
                "value_charge_flip": "forensic_proof: disputed_allegation -> proven_counterfeit_before_albury_rises",
                "active_opposition_and_clock": "Hugh Albury rising calmly from Bayshore's senior counsel chair with two freshly executed filings; 6 days to January 5.",
                "someone_behaves_badly": "Hugh Albury does not even lift a finger to defend Celeste Bain as Justice Rolle skewers her 0.4% electrolytic-copper medallion in front of the entire press bench -- letting Bain twist coldly in public before he steps forward to take her seat.",
            },
            "core_problem": "Scientific truth demolishes Celeste Bain's medallion cleanly on the record, yet pure forensic triumph is about to collide head-on with Hugh Albury's cold maritime cross-collateral law.",
            "pressure_and_dilemma": "Watch Justice Rolle prepare immediate maritime restitution -- knowing Albury's silent smile from the rear counsel chair means the hammer has not even dropped yet.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's retired Vault Two brass locket XRF baseline from Season 2 Beat 69 serves as the decisive scientific standard inside Nassau Supreme Court.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised across the entire courtroom assay.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One and Evelyn Reid's Vault Two locket chain remain spotless in Virginia.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix watches uneasily from the rear bench while Albury prepares to spring St. Michaels's attornment.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Brooks proves under Commonwealth oath that Locker 14's piece is genuine Nov 1864 Alloy Pour III while Bain's parlor medallion is a ~1924 0.4% electrolytic-copper reproduction.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Bayshore's Jan 5 lien looks moments from judicial dismissal right before Hugh Albury rises.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Justice Rolle prepares to enter restitution under Locker 14's escrow terms when Hugh Albury invokes leave to file afternoon cross-collateral instruments.",
                },
            ],
            "who_knows_what": {
                "npc_julian_brooks": {
                    "knows": [
                        "Live courtroom XRF confirms Locker 14's dull Sixth Seal is 71.0% copper, 27.1% zinc, trace Tidewater antimony -- identical to Clara's Vault Two locket and Thomas Hargrave's Nov 1864 Alloy Pour III",
                        "Celeste Bain's gleaming parlor medallion registers 0.4% modern electrolytic copper refined after 1918 -- proving Bayshore forged a reproduction circa 1924",
                    ],
                    "falsely_believes": [
                        "Justice Rolle is about to dismiss Bayshore's entire claim in the next five minutes"
                    ],
                    "hides": [
                        "Quiet scientist's pride setting his white cotton gloves cleanly beside Vivienne's pour-book"
                    ],
                    "must_not_know": [
                        "That Hugh Albury already holds Owen Gallagher's fresh St. Michaels Charter Attornment inside his cream leather portfolio"
                    ],
                },
                "npc_celeste_bain": {
                    "knows": [
                        "Julian Brooks just demolished her parlor medallion under Justice Rolle's direct eye in front of Isabel Morales's Atlantic press bench",
                        "Hugh Albury sat silent in the back row letting her absorb every sharp word from Justice Rolle before rising to take her microphone himself",
                    ],
                    "falsely_believes": [
                        "Albury still values her senior standing inside Bayshore after today"
                    ],
                    "hides": [
                        "Ice-cold humiliation and sudden razor resentment feeling Albury prepare to toss her aside as a disposable front"
                    ],
                    "must_not_know": [
                        "That Albury has already drafted orders to purge Bay Street Marine Foundry's 1924 ledger by New Year's weekend"
                    ],
                },
                "npc_hugh_albury": {
                    "knows": [
                        "Forty minutes ago, Owen Gallagher broke under St. Michaels's January 1 seawall acceleration notice and signed his Third-Party Admiralty Attornment delivering St. Michaels's original 1864 Maryland Charter Seal into Bayshore's Bay Street vault",
                        "Letting Celeste Bain take the full public bruise over the 1924 medallion clears the stage cleanly for him to freeze Locker 14 this afternoon",
                    ],
                    "falsely_believes": [
                        "Celeste Bain will swallow public humiliation loyally like every junior Bay Street partner before her"
                    ],
                    "hides": [
                        "Cold merchant-banker calculation rising calmly to request a 3:40 PM afternoon cross-collateral session"
                    ],
                    "must_not_know": [
                        "That humiliating Celeste Bain openly in Justice Rolle's court just planted the seed of her New Year's Eve betrayal"
                    ],
                },
            },
            "cause_and_effect": "Beat 154 (Hugh Albury collected a wavering Owen Gallagher into his limousine) -> Because Julian Brooks proves under sworn Commonwealth XRF assay that Locker 14's Sixth Seal matches Evelyn Reid's Vault Two locket and Alloy Pour III while Bain's parlor medallion carries 0.4% modern electrolytic copper -> Justice Rolle skewers Bain in public, prompting Hugh Albury to let Bain burn coldly before rising to demand a 3:40 PM session for two newly executed Bayshore instruments.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Gloat triumphantly at Celeste Bain.",
                    "original_chosen_reaction": "Deliver exact metallurgical percentages in calm, clinical conservation prose -- linking Evelyn Reid's Vault Two locket, Thomas Hargrave's pour-book, Wharf 14's wax shard, and Bain's 0.4% electrolytic copper without raising his voice once.",
                    "new_light_reframe": "Makes pure empirical craft feel devastating and *The Wire*-grade authentic.",
                    "voice_fingerprint_check": "Exact, quiet, methodical Chief Conservation Chemist voice.",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "obvious_cliche_reaction": "Jump up angrily shouting 'Objection!'",
                    "original_chosen_reaction": "Wait calmly until Justice Rolle finishes rebuking Celeste Bain in icy silence, rise without glancing at Bain once, and ask My Lord politely for leave to enter Bayshore's 1924 corporate registry filing and an executed third-party Maryland charter attornment at 3:40 PM.",
                    "new_light_reframe": "Visibly cracks the Bain-Albury alliance in front of every sharp eye in the courtroom.",
                    "voice_fingerprint_check": "Soft-spoken, lethal old-money British-Bahamian cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp psychological radar clocking the exact half-second Celeste Bain realizes Hugh Albury just left her out in the cold on purpose.",
                    "whole_life_pressure": "Five hours until Albury drops his afternoon counter-bond onto Justice Rolle's bench.",
                    "sensory_perceptions": {
                        "sight": "Bright green XRF spectrum peak jumping sharply at 0.4% electrolytic copper on Brooks's tablet, Celeste Bain's rigid pale neck as Hugh Albury refuses to meet her eyes, and Isabel's pen flying across paper.",
                        "hearing": "Justice Rolle's dry Commonwealth rebuke rolling cold across the hushed mahogany gallery.",
                        "touch_and_kinesthetics": "Clara's calm fingers brushing lightly against his wrist along the oak rail.",
                        "smell": "Warm mahogany, old vellum, and humid trade wind.",
                        "taste": "Dry warm air.",
                    },
                    "triggered_memories": [
                        "Hannah Greer shedding Grant Whitaker in fifteen cold seconds in Beat 119 -- now watching Hugh Albury do it preemptively to Celeste Bain."
                    ],
                    "emotions": {
                        "surface_emotion": "Watchful, razor-quiet poise",
                        "hidden_underlying_emotion": "Cold tactical alertness filing away Bain's wounded pride even as Albury springs his St. Michaels trap",
                    },
                    "needs": ["Prepare for Albury's 3:40 PM cross-collateral filing and track Bain's fracture closely"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Peak scientific precision anchoring the entire room in verifiable numbers.",
                    "whole_life_pressure": "Making sure every XRF calibration log is signed by Justice Rolle's court stenographer before leaving the stand.",
                    "sensory_perceptions": {
                        "sight": "Two brass medallions lying side by side under white court lamps -- dull authentic 1864 sand-cast antimony beside shiny 1924 electro-refined sheen.",
                        "hearing": "Vivienne Hargrave's quiet approving murmur behind the rail.",
                        "touch_and_kinesthetics": "White cotton museum gloves crisp over the brass rims.",
                        "smell": "Warm electronics and beeswax polish.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Running his blind XRF assay back in Bramwell's courthouse annex on Thanksgiving morning."],
                    "emotions": {
                        "surface_emotion": "Methodical, crystal-clear authority",
                        "hidden_underlying_emotion": "Deep scholarly satisfaction proving Evelyn Reid's Vault Two locket tied the whole Atlantic mystery together",
                    },
                    "needs": ["Enter both verified XRF plots cleanly onto the Bahamian Supreme Court record"],
                    "intentions": "Deliver the exact 0.4% electrolytic copper verdict and cite Vivienne's 1864 pour-book cleanly.",
                    "internal_monologue": "Seventy-one percent copper, twenty-seven percent zinc, trace Tidewater antimony matching Evelyn Reid's Vault Two locket to four decimal places, versus zero-point-four percent post-1918 electrolytic copper on Bain's shiny copy. Let Bay Street argue with physics.",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty years of spotless courtroom reputation scorching under Justice Rolle's public rebuke while her own Managing Director sits mute behind her.",
                    "whole_life_pressure": "Realizing Hugh Albury never intended to let her finish this case once Parliament Street leaked.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury rising calmly past her shoulder without offering even a courtesy glance.",
                        "hearing": "Isabel Morales's pen scratching hard on the press bench right behind her chair.",
                        "touch_and_kinesthetics": "Cool brass vervain tin gripped stiff inside her silk pocket.",
                        "smell": "Mahogany varnish and humid sea air.",
                        "taste": "Bitter vervain.",
                    },
                    "triggered_memories": ["Flying overnight out of Nassau to Bramwell Crossing on Albury's direct instruction eight days ago."],
                    "emotions": {
                        "surface_emotion": "Frozen, razor-stiff composure",
                        "hidden_underlying_emotion": "Scalding professional fury realizing Albury just hung the 1924 counterfeit around her neck publicly",
                    },
                    "needs": ["Keep her face marble-still in front of Justice Rolle and assess whether Albury plans to bury her next"],
                    "intentions": "Sit down silently as Hugh Albury claims the counsel microphone.",
                    "internal_monologue": "He did not even stand up to object until Rolle pinned that nineteen-twenty-four reproduction straight onto my bar reputation. Very well, Hugh -- take the lectern yourself, and see how quietly I carry your nineteen-twenty-four foundry dirt.",
                },
                {
                    "character_id": "npc_vivienne_hargrave",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce family pride seeing Thomas Hargrave's November 1864 craft vindicated across an ocean.",
                    "whole_life_pressure": "Watching Hugh Albury rise calmly and immediately sensing St. Michaels's trap.",
                    "sensory_perceptions": {
                        "sight": "Thomas Hargrave's scorched calfskin pour-book open beside Locker 14's genuine antique Sixth Seal.",
                        "hearing": "Hugh Albury's soft aristocratic voice asking My Lord for a 3:40 PM filing session.",
                        "touch_and_kinesthetics": "Warm oak rail solid beneath her dry palm.",
                        "smell": "Old calfskin leather and warm sea air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Recognizing that overly bright rim luster under Mills House lamplight on Christmas Eve."],
                    "emotions": {
                        "surface_emotion": "Dry, vindicated pride",
                        "hidden_underlying_emotion": "Sharp dread hearing Albury say 'executed third-party Maryland charter attornment'",
                    },
                    "needs": ["Hold firm beside Clara and Eleanor Marsh as Albury drops his afternoon counter-stroke"],
                    "intentions": "Confirm Thomas Hargrave's slanted-Roman burin mark aloud and brace for 3:40 PM.",
                    "internal_monologue": "My grandfather's November eighteen sixty-four Alloy Pour Three just stood up in Commonwealth court and broke Bain's bluff clean in half. And now Hugh Albury rises holding Owen Gallagher's Maryland signature -- brace yourselves.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - MORNING\n\n"
                "Morning sun slants across green baize. Wearing white cotton gloves beside VIVIENNE HARGRAVE's scorched 1864 pour-book, JULIAN BROOKS holds his XRF readout steady for SENIOR JUSTICE MALCOLM ROLLE over both medallions while Damian, unshielded CLARA, HENRIK, and ELEANOR MARSH watch from the rail and HUGH ALBURY sits silent behind CELESTE BAIN.\n\n"
                "JULIAN BROOKS\n"
                "Sworn spectral results, My Lord. Locker Fourteen's dull Sixth Seal registers seventy-one percent copper, twenty-seven percent zinc, and trace Tidewater antimony, an exact four-decimal match to Evelyn Reid's Vault Two brass locket, Bramwell's Fourth Seal underside plate, Wharf Fourteen's vault-floor wax shard, and Thomas Hargrave's November eighteen sixty-four Alloy Pour Three ledger. Conversely, Counselor Bain's shiny Charleston parlor medallion contains zero-point-four percent modern electrolytic copper refined after nineteen-eighteen, proving Bayshore cast a reproduction roughly around nineteen-twenty-four.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Because Thomas Hargrave's real Sixth Seal never left Charleston Harbor once Bottomry Bond Six was paid off in cotton sterling in December sixty-four, My Lord.\n\n"
                "JUSTICE MALCOLM ROLLE removes his spectacles slowly, locking an ice-cold stare straight onto Celeste Bain while Hugh Albury remains deliberately mute in the row behind her.\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "A nineteen-twenties electrolytic reproduction presented across American tables as an unredeemed eighteen sixty-four sovereign instrument, Counselor Bain? Absent extraordinary lawful cause, this bench is prepared to order immediate restitution of Locker Fourteen's Redemption Ledger to Charleston and Baltimore with full costs assessed against Bayshore.\n\n"
                "Silence burns five sharp seconds around Bain's rigid shoulders. Only then does HUGH ALBURY rise smoothly from the rear counsel row without once meeting Bain's eyes. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_celeste_bain",
                    50,
                    {
                        "emotional": "stung_icy_recalculation -> scalding_sidelined_resentment",
                        "knowledge_gained": "albury_deliberately_let_her_absorb_public_court_rebuke_before_seizing_lead",
                    },
                    "Hugh Albury coldly allows Justice Rolle to scorch Celeste Bain publicly before stepping past her to seize courtroom lead",
                )
                + "\n\n"
                "HUGH ALBURY\n"
                "My Lord, Hugh Albury, Senior Managing Director appearing by leave of the Bahamian Bar for Bayshore Maritime Holdings; Miss Bain may step aside. Bayshore respectfully submits two primary instruments executed forty minutes ago: first, our nineteen-twenty-four Corporate Loss-Replacement Certificate accounting cleanly for that boardroom display duplicate; and second, an executed Third-Party Admiralty Attornment delivered by St. Michaels Custodian Owen Gallagher placing St. Michaels's original eighteen sixty-four Maryland Charter Seal physically inside our Bay Street vault. We request formal cross-collateral hearing at three-forty sharp.\n\n"
                "JUSTICE MALCOLM ROLLE frowns grimly over Albury's cream ribboned packet.\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "Three-forty sharp, Mr. Albury. Court stands recessed until afternoon."
            )
        },
        "player_handoff": {
            "active_dilemma": "Julian Brooks just demolished Celeste Bain's medallion with 0.4% modern electrolytic copper in open court -- yet Hugh Albury coldly sidelined Bain and announced two devastating afternoon filings: a 1924 'boardroom display duplicate' certificate AND Owen Gallagher's executed St. Michaels Charter Attornment.",
            "prompt": "Advance five hours and ten minutes to 3:40 PM inside Nassau Supreme Court Admiralty Bench as Hugh Albury springs Season 3's Midpoint Reversal, locking Locker 14 under a 120-hour Cross-Collateral Seizure Stay demanding either 1924 forgery proof or Virginia's Vault One Fourth Seal box.",
        },
    }

    # =========================================================================
    # BEAT 156: The St. Michaels Counter-Bond (Wednesday, Dec 30, 2026 | 3:40 PM)
    # =========================================================================
    move_156 = (
        "Five hours and ten minutes later at three-forty Wednesday afternoon inside a taut, "
        "packed Nassau Supreme Court Admiralty Bench where Owen Gallagher sits pale and silent "
        "in the rear box while Celeste Bain watches ice-still from the second counsel chair "
        "stripped of lead, I stand motionless beside Henrik behind the mahogany gallery rail with "
        "both hands flat and zero compulsion anywhere in the room. Watching Hugh Albury lay "
        "Bayshore's nineteen-twenty-four Corporate Loss-Replacement Certificate and St. Michaels's "
        "original eighteen sixty-four Maryland Charter Seal cleanly across Justice Malcolm Rolle's "
        "green baize, I track every legal hinge as the entire Season Three board flips hard "
        "against us inside ninety brutal seconds."
    )
    beat_156 = {
        "turn_metadata": {
            "beat_id": 156,
            "scene_title": "The St. Michaels Counter-Bond",
            "location_id": "loc_nassau_admiralty_court",
            "in_world_timestamp": "2026-12-30T15:40:00Z",
            "in_world_day_label": "Wednesday, Dec 30, 2026 | 3:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 10 minutes",
            "calendar_check": "Advances monotonically +5h 10m from 2026-12-30T10:30:00Z to 2026-12-30T15:40:00Z; grounded inside Nassau Supreme Court Admiralty Bench.",
            "why_cut_here": "Delivers Chunk 12's devastating SEASON 3 MIDPOINT REVERSAL and plants Chunk 12's SECOND intricate conditional trigger (`trg_bay_street_bloodline_counter_bond`): Hugh Albury neutralizes Brooks's 0.4% copper finding via a sworn 1924 'Loss-Replacement Display Certificate' AND leverages Owen Gallagher's financially coerced St. Michaels Charter Attornment to force Justice Rolle into entering a 120-hour (5-day, expiring Monday Jan 4 at 4:00 PM) Admiralty Cross-Collateral Seizure Stay freezing Locker 14's 1864 Redemption Wax UNLESS Bramwell either proves affirmative 1924 fraud OR physically surrenders Vault One's mahogany Fourth Seal box out of Virginia!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hugh Albury wants Justice Rolle bound by Commonwealth maritime cross-collateral statute to freeze Locker 14 and force Vault One's mahogany Fourth Seal box out of Virginia; Eleanor Marsh and Clara want Justice Rolle to reject Gallagher's coerced attornment and release Wharf 14's Redemption Wax immediately.",
                    "what_if_they_fail": "Locker 14 freezes solid until Jan 4 at 4:00 PM; without affirmative 1924 forgery proof or Vault One's surrender, Bayshore triggers Jan 5 sovereign recoupment AND keeps St. Michaels's original 1864 charter.",
                    "why_now": "3:40 PM cross-collateral hearing -- five days before January 4 expiration and six days before January 5 default.",
                },
                "value_charge_flip": "season_3_board: forensic_victory_within_reach -> catastrophic_midpoint_reversal_cross_collateral_trap",
                "active_opposition_and_clock": "NEW `trg_bay_street_bloodline_counter_bond` (120h / 5-day stay expiring Monday Jan 4, 2027 at 4:00 PM); Hugh Albury holding St. Michaels's original 1864 seal.",
                "someone_behaves_badly": "Hugh Albury smoothly thanks Owen Gallagher aloud in front of the entire press gallery for 'putting St. Michaels's municipal solvency above provincial nostalgia,' twisting the knife publicly while Eleanor Marsh freezes white-hot.",
            },
            "core_problem": "Even an incorruptible judge cannot override a signed third-party maritime attornment and sworn 1924 replacement certificate without affirmative proof of fraud or statutory security.",
            "pressure_and_dilemma": "Ship Vault One's mahogany Fourth Seal box physically outside Virginia's judicial shield into Nassau to save St. Michaels, OR refuse to move Vault One and race a brutal 120-hour New Year's clock to find primary 1924 Bay Street Marine Foundry forgery proof.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Albury, Bain, Gallagher, and Marsh remain vervain-steeped while unshielded Clara confronts Albury cleanly on Commonwealth record.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Damian absorbs the full Midpoint Reversal with open hands and zero compulsion across 92 straight beats.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Direct collision: Albury's cross-collateral demand targets Vault One's Fourth Seal box directly while Bramwell's 312 waterworks acres and $450,000 endowment remain legally untouchable.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "St. Michaels's original 1864 Maryland charter seal is now physically locked inside Bayshore's Bay Street collateral vault.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Albury's sworn 1924 Loss-Replacement Certificate neutralizes Brooks's copper assay unless primary 1924 foundry forgery proof surfaces.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Re-weaponized brutally as Locker 14 freezes until January 4 -- twenty-four hours shy of the January 5 default window.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Collides directly with newly planted `trg_bay_street_bloodline_counter_bond`, binding Justice Rolle to enter a mandatory 120-hour statutory seizure stay.",
                },
                {
                    "trigger_id": "trg_bay_street_bloodline_counter_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain", "npc_owen_gallagher"],
                    "interaction_or_collision": "NEWLY PLANTED MIDPOINT REVERSAL: 120-hour (5-day) Admiralty Cross-Collateral Seizure Stay freezing Locker 14 until Jan 4 at 4:00 PM unless Bramwell either proves Bayshore forged the 1924 medallion to hide a paid-off 1864 bond OR surrenders Vault One's mahogany Fourth Seal box physically into Nassau.",
                },
            ],
            "who_knows_what": {
                "npc_hugh_albury": {
                    "knows": [
                        "His 1924 Corporate Loss-Replacement Certificate plus Owen Gallagher's executed St. Michaels Admiralty Attornment legally compelled Justice Rolle to freeze Locker 14 for 120 hours",
                        "He has already instructed Bay Street clerks privately to locate and incinerate Bay Street Marine Foundry's original 1924 casting ledger over New Year's weekend so no forgery proof can ever surface",
                    ],
                    "falsely_believes": [
                        "Celeste Bain will quietly swallow her demotion and never leak Bay Street Marine Foundry's 1924 records"
                    ],
                    "hides": [
                        "Cold patrician satisfaction watching Eleanor Marsh's face drain white across the baize"
                    ],
                    "must_not_know": [
                        "That Investigator Martin Galloway in Virginia is already zeroing in on a May 14, 1924 Dominion-Bayshore cable naming Bay Street Marine Foundry"
                    ],
                },
                "npc_justice_rolle": {
                    "knows": [
                        "Under strict Commonwealth admiralty cross-collateral statute, an executed third-party charter attornment backed by a sworn 1924 replacement certificate binds him to grant a 120-hour evidentiary stay until Monday Jan 4 at 4:00 PM",
                        "He strictly excludes Virginia's 312 municipal waterworks acres and $450,000 public conservation endowment from any maritime lien, and bars compelling Vault One's removal absent Virginia federal court countersignature or voluntary dual custody consent",
                    ],
                    "falsely_believes": [
                        "Hugh Albury's 1924 Loss-Replacement Certificate might genuinely be a benign corporate duplicate filing"
                    ],
                    "hides": [
                        "Quiet judicial distaste at Albury's ruthless timing -- hence his explicit clause inviting Bramwell to bring primary 1924 fraud proof before Jan 4"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian Halvorsen or vervain"
                    ],
                },
                "npc_eleanor_marsh": {
                    "knows": [
                        "St. Michaels's original 1864 Maryland charter seal is now trapped inside Bayshore's Bay Street collateral vault",
                        "Unless they prove affirmative 1924 forgery inside 120 hours OR ship Vault One's Fourth Seal box to Nassau, Locker 14 stays frozen straight into January 5",
                    ],
                    "falsely_believes": [
                        "Placing Vault One's Fourth Seal box temporarily under Justice Rolle's direct escrow might be the only safe way to unlock St. Michaels before Monday"
                    ],
                    "hides": [
                        "Acute institutional panic seeing a second coastal charter fall into Bayshore's hands"
                    ],
                    "must_not_know": [
                        "That Clara and Vivienne are about to draw an immovable steel line against moving Vault One out of Virginia"
                    ],
                },
            },
            "cause_and_effect": "Beat 155 (Brooks exposed Bain's 0.4% electrolytic copper and Hugh Albury stepped forward) -> Because Albury files Bayshore's sworn 1924 Loss-Replacement Certificate alongside Owen Gallagher's coerced St. Michaels Charter Attornment -> Justice Rolle is forced by statute to enter `trg_bay_street_bloodline_counter_bond`, freezing Locker 14 for 120 hours and demanding either primary 1924 forgery proof or Vault One's Fourth Seal box before Monday Jan 4.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hugh_albury",
                    "obvious_cliche_reaction": "Cackle victoriously as his trap closes.",
                    "original_chosen_reaction": "Present both instruments with soft-spoken British-Bahamian civility, politely thank Owen Gallagher aloud for 'civic realism' in front of the press bench, and wait quietly as statutory admiralty math forces Justice Rolle's gavel.",
                    "new_light_reframe": "Makes Season 3's Midpoint Reversal feel chillingly realistic and earned -- pure law, debt, and timing.",
                    "voice_fingerprint_check": "Velvet-steel old-money London-Nassau banker cadence.",
                },
                {
                    "character_id": "npc_justice_rolle",
                    "obvious_cliche_reaction": "Throw out the law to help the heroes.",
                    "original_chosen_reaction": "Honor Commonwealth statute with grim impartiality -- granting Albury's mandatory 120-hour stay while explicitly shielding Virginia's 312 acres, $450K endowment, and Vault One's Virginia custody, and pointing Clara straight at the exact 1924 fraud bar needed to break Albury.",
                    "new_light_reframe": "Preserves real prestige-TV institutional stakes instead of wish-fulfillment.",
                    "voice_fingerprint_check": "Austere, precise Bahamian Supreme Court jurist tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1864 fury surging icy and quiet beneath his ribs watching Albury weaponize a small town's seawall debt -- held dead-level by unshielded Clara's calm shoulder beside his arm.",
                    "whole_life_pressure": "One hundred twenty hours across New Year's Eve to find primary 1924 forgery proof without touching Vault One.",
                    "sensory_perceptions": {
                        "sight": "St. Michaels's antique wax-sealed Maryland charter resting inside Albury's cream ribbon, Owen Gallagher staring hollowed out at the cedar floor, and Celeste Bain's silent, razor-still profile two chairs over.",
                        "hearing": "Justice Rolle's mahogany gavel striking with heavy finality.",
                        "touch_and_kinesthetics": "Cool oak gallery rail firm under his open palms.",
                        "smell": "Warm mahogany, old vellum, and humid harbor breeze.",
                        "taste": "Bitter metallic tension.",
                    },
                    "triggered_memories": [
                        "Season 2 Beat 95's Midpoint Strike when U.S. Marshals impounded the Fourth Seal box and slammed five-day foreclosure onto Alderbrook Hall."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-calm, unbowed readiness",
                        "hidden_underlying_emotion": "Fierce protective resolve swearing Vault One never leaves Bramwell Crossing and watching Celeste Bain's wounded stillness like a hawk",
                    },
                    "needs": ["Keep the coalition united outside court without surrendering Vault One and hunt the 1924 Bay Street Marine Foundry proof"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hugh_albury",
                    "entity_type": "human",
                    "unconscious_effects": "Effortless old-money command executing a clean maritime squeeze.",
                    "whole_life_pressure": "Getting Bay Street's 1924 foundry records discreetly purged before Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Eleanor Marsh's shoulders stiffening sharply as Justice Rolle dictates the 120-hour seizure stay.",
                        "hearing": "Stenographer keys tapping rapidly behind the bench.",
                        "touch_and_kinesthetics": "Smooth cream bond ribbon neat beneath his fingertips.",
                        "smell": "Cedar cologne and beeswax wood polish.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": ["Using cross-collateral maritime bonds cleanly across three generations of Nassau shipping disputes."],
                    "emotions": {
                        "surface_emotion": "Polite, patrician calm",
                        "hidden_underlying_emotion": "Quiet certainty that Baltimore will crack and ship Vault One's box south before Monday",
                    },
                    "needs": ["Lock the 120-hour stay cleanly and leave the courtroom without giving Isabel Morales a headline quote"],
                    "intentions": "Secure Rolle's written stay order and brush past Celeste Bain without a word of apology.",
                    "internal_monologue": "One hundred twenty hours, Locker Fourteen frozen solid, St. Michaels's charter inside my Bay Street vault, and Brooks's copper assay reduced to a benign nineteen-twenty-four display duplicate. Now let Baltimore spend New Year's deciding whether to ship Virginia's Fourth Seal box south.",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Severe institutional responsibility weighing all seven coastal charters onto her shoulders at once.",
                    "whole_life_pressure": "Two of Baltimore's seven original 1864 charters (Charleston's ledger and St. Michaels's seal) are now trapped inside Nassau.",
                    "sensory_perceptions": {
                        "sight": "Owen Gallagher refusing to meet her eyes from the rear box.",
                        "hearing": "Justice Rolle reading 'Monday, January fourth at four PM' across the hushed gallery.",
                        "touch_and_kinesthetics": "Cold fountain pen gripped tight inside her fingers.",
                        "smell": "Humid trade air and old paper.",
                        "taste": "Dry mouth from tension.",
                    },
                    "triggered_memories": ["Season 2 Beat 95 when Paul Hendricks's affidavit suspended her Baltimore authority overnight."],
                    "emotions": {
                        "surface_emotion": "Glacial, rattled steadiness",
                        "hidden_underlying_emotion": "Desperate calculus wondering whether temporarily placing Vault One's Fourth Seal box under Justice Rolle's protection is the sole move left",
                    },
                    "needs": ["Assemble everyone on the Admiralty Quay outside immediately to weigh Vault One versus hunting 1924 fraud proof"],
                    "intentions": "Accept Justice Rolle's statutory order cleanly while preserving every appellate objection.",
                    "internal_monologue": "Albury just inverted our entire morning victory inside ninety seconds flat. St. Michaels's original charter sits inside Bayshore's vault, Locker Fourteen is frozen until Monday, and January fifth hits twenty-four hours later.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-clear archival steel refusing to bend one millimeter under Albury's squeeze.",
                    "whole_life_pressure": "Knowing Nadia Bethel already tipped them to Bay Street Marine Foundry's 1924 tax rolls AND Martin Galloway is hunting Richmond's 1924 clearing boxes.",
                    "sensory_perceptions": {
                        "sight": "Hugh Albury's spotless cream Loss-Replacement Certificate lying right beside Celeste Bain's silent, stony glare.",
                        "hearing": "Justice Rolle explicitly shielding Bramwell's 312 acres, $450,000 endowment, and Vault One's Virginia custody.",
                        "touch_and_kinesthetics": "Warm steady strength of Damian's arm half an inch behind her shoulder.",
                        "smell": "Mahogany polish and tropical air.",
                        "taste": "Clean determination.",
                    },
                    "triggered_memories": ["Nadia Bethel tapping that empty 1924 checkout slot in Parliament Street's basement two days ago."],
                    "emotions": {
                        "surface_emotion": "Razor-clear, defiant poise",
                        "hidden_underlying_emotion": "Fierce clarity recognizing Albury's 1924 certificate is a lie -- and Nadia Bethel plus Celeste Bain's humiliation just showed where to cut",
                    },
                    "needs": ["Block any panic move to ship Vault One out of Virginia and trace the 1924 Bay Street Marine Foundry forgery"],
                    "intentions": "Lock Justice Rolle's exact fraud-proof wording into her notes and confront Marsh's panic outside.",
                    "internal_monologue": "A sworn nineteen-twenty-four 'boardroom display duplicate'? Nonsense! Nobody pulls a nineteen-twenty-four re-registration folio out of Parliament Street three days before court to hide an innocent display piece. Vault One stays in Virginia, and we break that nineteen-twenty-four lie before Monday.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU SUPREME COURT ADMIRALTY BENCH - AFTERNOON\n\n"
                "Afternoon glare burns across green baize. Stripped of lead, CELESTE BAIN sits ice-still in the second chair as HUGH ALBURY lays a cream 1924 certificate beside St. Michaels's original 1864 Maryland Charter Seal before SENIOR JUSTICE MALCOLM ROLLE while OWEN GALLAGHER stares pale at the floor. Damian, unshielded CLARA, HENRIK, ELEANOR MARSH, and VIVIENNE HARGRAVE hold stone-still at the rail.\n\n"
                "HUGH ALBURY\n"
                "Two verified instruments, My Lord. First, Bayshore's sworn May nineteen-twenty-four Loss-Replacement Certificate authorizing a single electrolytic-copper boardroom display medallion, explaining Chief Chemist Brooks's copper trace cleanly without a breath of fraud. Second, Mr. Owen Gallagher's executed Third-Party Admiralty Attornment, and my warm thanks to Mr. Gallagher for placing St. Michaels's municipal solvency above provincial nostalgia, pledging St. Michaels's original eighteen sixty-four charter seal into Bayshore's Bay Street vault as active cross-collateral across all seven sister charters.\n\n"
                "ELEANOR MARSH rises sharply, glacial poise cracking one raw notch.\n\n"
                "ELEANOR MARSH\n"
                "My Lord, Bayshore coerced that attornment by threatening New Year's Day foreclosure on St. Michaels's nineteen-ninety-eight seawall bonds! Cross-collateralizing a coerced Maryland charter cannot freeze Charleston's paid-off eighteen sixty-four Redemption Wax!\n\n"
                "JUSTICE MALCOLM ROLLE studies Gallagher's wet ink signature three grim seconds, then sets his gavel flat onto the bench. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_bay_street_bloodline_counter_bond",
                    100,
                    {
                        "name": "Bayshore 1864 Counter-Bond & Dual-Custody Seizure Stay (St. Michaels Collateral Trap)",
                        "activation_status": "active",
                        "condition": "Triggered at Season 3's Midpoint Reversal when Hugh Albury pairs Bayshore's sworn 1924 Loss-Replacement Certificate with Owen Gallagher's executed St. Michaels Third-Party Admiralty Attornment: enters a mandatory 120-hour (5-day, expiring Monday Jan 4, 2027 at 4:00 PM) Admiralty Cross-Collateral Seizure Stay freezing Locker 14's genuine 1864 Redemption Ledger in Nassau UNLESS Bramwell and Baltimore either (1) produce primary proof before Jan 4 that Bayshore forged the 1924 medallion to conceal an already-cancelled 1864 debt, OR (2) surrender Vault One's original mahogany Fourth Seal box physically from Virginia into Nassau Admiralty Registry before January 5.",
                        "exceptions": [
                            "Cannot compel Vault One's physical removal from Virginia without a countersigned U.S. Federal District Court order OR voluntary dual signatures from both Clara Reid and Eleanor Marsh",
                            "St. Michaels's Maryland local board can void Owen Gallagher's attornment unilaterally if Gallagher recants under uncoerced sworn deposition or faces Maryland statutory breach action",
                        ],
                        "hard_invariants": [
                            "Zero Halvorsen compulsion permitted on Owen Gallagher, Victor Delacroix, Nadia Bethel, or any Bahamian official under permanent trg_hearth_threshold_covenant discipline",
                            "Bramwell Crossing's permanently deeded 312 municipal waterworks acres, irreversible $450,000 conservation endowment, and Vivienne Hargrave's clear Alderbrook title remain completely untouchable",
                        ],
                        "intensity_driver": "midpoint_reversal_120h_st_michaels_cross_collateral_stay_freezing_locker_14",
                        "cooldown_or_timer_hours": 120.0,
                        "targets": [
                            "pc_damian",
                            "npc_clara",
                            "npc_henrik",
                            "npc_eleanor_marsh",
                            "npc_vivienne_hargrave",
                            "npc_celeste_bain",
                            "npc_owen_gallagher",
                        ],
                    },
                    "Hugh Albury springs Season 3's Midpoint Reversal via St. Michaels's Charter Attornment, triggering a 120-hour Admiralty Cross-Collateral Stay freezing Locker 14 until Jan 4",
                )
                + "\n\n"
                "JUSTICE MALCOLM ROLLE\n"
                "This bench enforces Commonwealth maritime statute, Registrar Marsh, not private sympathy. Under Section Fourteen cross-collateral rules, an executed sister-charter attornment paired with a sworn nineteen-twenty-four replacement filing mandates an immediate one-hundred-twenty-hour Admiralty Seizure Stay expiring Monday, January fourth at four PM. Locker Fourteen's eighteen sixty-four Redemption Ledger remains frozen until Baltimore either produces primary proof proving Bayshore forged that nineteen-twenty-four medallion to conceal an already-cancelled debt, OR voluntarily deposits Virginia's mahogany Fourth Seal box into my Registry escrow before January fifth. Virginia's three hundred twelve waterworks acres and four hundred fifty thousand public conservation dollars stay wholly exempt. Court adjourned.\n\n"
                "Albury snaps his leather folio shut without glancing once at Celeste Bain. CLARA locks straight onto Albury's retreating back, razor-cold and unbowed.\n\n"
                "CLARA\n"
                "Nobody removes a nineteen-twenty-four re-registration ledger from Parliament Street three days before court to hide an innocent boardroom duplicate, Hugh Albury. One hundred twenty hours starts right now, and Vault One never leaves Virginia."
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 3 MIDPOINT REVERSAL (Beat 156): Hugh Albury ruthlessly sidelined Celeste Bain and triggered `trg_bay_street_bloodline_counter_bond` -- freezing Locker 14 for 120 hours until Monday, Jan 4 at 4:00 PM using Owen Gallagher's coerced St. Michaels Charter Attornment and a sworn 1924 replacement certificate, demanding either primary 1924 forgery proof or Vault One's physical surrender out of Virginia!",
            "prompt": "Advance one hour and thirty-five minutes to 5:15 PM dusk on Nassau's Admiralty Quay where Eleanor Marsh clashes sharply with Clara and Vivienne over Vault One right as Isabel Morales drops a Charleston federal warrant bombshell straight onto Victor Delacroix's sleeve.",
        },
    }

    return [
        (move_153, beat_153),
        (move_154, beat_154),
        (move_155, beat_155),
        (move_156, beat_156),
    ]


def _build_chunk_12_part4() -> list[tuple[str, dict[str, Any]]]:
    """Return Beats 157-160 (Vault One Stays in Virginia, Before the Year Turns, The Nineteen-Twenty-Four Foundry Slip, The Brass Tally on New Year's Eve)."""

    # =========================================================================
    # BEAT 157: Vault One Stays in Virginia (Wednesday, Dec 30, 2026 | 5:15 PM)
    # =========================================================================
    move_157 = (
        "One hour and thirty-five minutes later at five-fifteen rose-gold dusk along Nassau's "
        "coral-stone Admiralty Quay after Justice Rolle's one-hundred-twenty-hour stay locked "
        "Locker Fourteen solid, I lean motionless against the low limestone seawall beside "
        "Henrik with open hands and zero compulsion as sharp tension erupts between Eleanor "
        "Marsh, unshielded Clara, and Vivienne Hargrave over whether to risk flying Vault One's "
        "Fourth Seal box down from Virginia. Catching Victor Delacroix watching our argument "
        "from twenty feet away with a silky cocktail smile, I stay dead still as Isabel Morales "
        "strides briskly off the harbor walk and slaps a crisp South Carolina federal bulletin "
        "straight onto Delacroix's cream linen sleeve."
    )
    beat_157 = {
        "turn_metadata": {
            "beat_id": 157,
            "scene_title": "Vault One Stays in Virginia",
            "location_id": "loc_nassau_admiralty_courtyard",
            "in_world_timestamp": "2026-12-30T17:15:00Z",
            "in_world_day_label": "Wednesday, Dec 30, 2026 | 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from 2026-12-30T15:40:00Z to 2026-12-30T17:15:00Z; grounded on Nassau Supreme Court Admiralty Quay at dusk.",
            "why_cut_here": "Delivers razor, authentic adult friction immediately after the Midpoint Reversal (`someone_behaves_badly` — Eleanor Marsh pressures Clara to temporarily ship Vault One's Fourth Seal box from Virginia to save St. Michaels, and Clara + Vivienne refuse flatly!), while Isabel detonates Charleston's federal asset freeze and Brenton Hayes's felony indictment right across Victor Delacroix's smirk.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Eleanor Marsh wants Clara to consider flying Vault One's Fourth Seal box south under judicial seal to unlock St. Michaels before Monday; Clara and Vivienne want Marsh to hold the line and hunt Albury's 1924 forgery proof instead of putting Virginia's last physical artifact onto Bay Street's island.",
                    "what_if_they_fail": "If the coalition fractures over Vault One, Hugh Albury wins by default before Monday; meanwhile Delacroix's panic over Brenton Hayes opens an unexpected crack in Bayshore's flank.",
                    "why_now": "One hundred eighteen hours remain on Justice Rolle's Monday 4:00 PM stay clock.",
                },
                "value_charge_flip": "coalition_morale: fractured_by_midpoint_reversal -> steeled_as_delacroix_cracks",
                "active_opposition_and_clock": "118h left on `trg_bay_street_bloodline_counter_bond`; Vault One under pressure; Brenton Hayes indicted in South Carolina.",
                "someone_behaves_badly": "Eleanor Marsh snaps curtly at Clara for guarding one mountain county vault while St. Michaels's original charter bleeds inside Bay Street, forcing Clara and Vivienne to put steel back into Baltimore's Chief Registrar without flinching.",
            },
            "core_problem": "A real Midpoint Reversal tests alliances from inside: Marsh fears losing St. Michaels more than risking Virginia's Vault One, while Clara knows handing Hugh Albury every 1864 seal on one island is suicide.",
            "pressure_and_dilemma": "Risk breaking Virginia's custodial fortress to buy time for St. Michaels, OR hold Vault One immovable in Bramwell and bet everything on breaking Hugh Albury's 1924 replacement lie before Monday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Marsh, Vivienne, and Delacroix stay vervain-steeped while unshielded Clara stands firm on Virginia's archival sovereignty.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion used even as Delacroix gloats twenty feet away.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Clara invokes Virginia's ratified dual-custody lock to refuse moving Vault One's Fourth Seal box off Bramwell stone.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Isabel's Charleston federal update hits Delacroix hard: Graham Pinckney and federal prosecutors froze Delacroix's South Carolina assets and indicted Brenton Hayes.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Keeping Vault One's underside plate safely in Virginia denies Albury physical leverage over the 1864 provenance chain.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Six days left to January 5; coalition commits cleanly to breaking the 1924 forgery rather than feeding Vault One to Bay Street.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Isabel's South Carolina federal indictment bulletin operates squarely inside the trigger's independent press carve-out.",
                },
                {
                    "trigger_id": "trg_bay_street_bloodline_counter_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain", "npc_owen_gallagher"],
                    "interaction_or_collision": "Clara explicitly rejects the Vault One surrender horn of the 120-hour stay, committing the whole front to Option One: primary 1924 forgery proof before Monday.",
                },
            ],
            "who_knows_what": {
                "npc_eleanor_marsh": {
                    "knows": [
                        "Clara Reid and Vivienne Hargrave will not co-sign releasing Vault One's mahogany Fourth Seal box out of Virginia under any circumstances",
                        "South Carolina federal prosecutors just indicted Brenton Hayes and froze Victor Delacroix's Charleston real estate",
                    ],
                    "falsely_believes": [
                        "They still have zero hard lead inside Bayshore's 1924 casting records until tomorrow"
                    ],
                    "hides": [
                        "Quiet chagrin realizing fear for St. Michaels almost drove her straight into Hugh Albury's trap"
                    ],
                    "must_not_know": [
                        "That Martin Galloway is already finding May 14, 1924 Bay Street Marine Foundry cables in Richmond's proffer boxes tonight"
                    ],
                },
                "npc_victor_delacroix": {
                    "knows": [
                        "South Carolina federal marshals froze his Charleston estates and indicted Brenton Hayes for Wharf 14 heritage conversion and wire conspiracy",
                        "Brenton Hayes already requested a federal proffer table in Charleston -- meaning Hayes will hand prosecutors every offshore email Delacroix sent",
                    ],
                    "falsely_believes": [
                        "Hugh Albury will protect him cleanly if he begs for deeper Bahamian sanctuary tonight"
                    ],
                    "hides": [
                        "Cold crawling terror watching his sleek $14M debt exit turn into a federal prison sentence back home"
                    ],
                    "must_not_know": [
                        "That Albury considers Delacroix completely expendable now that St. Michaels's charter sits in Bay Street's vault"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Graham Pinckney's Charleston prosecutors froze Delacroix's domestic assets and arrested Brenton Hayes two hours ago",
                        "Hayes's defense counsel already called the Assistant U.S. Attorney seeking cooperation terms",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Fierce quiet enjoyment watching Victor Delacroix's tropical cocktail smile evaporate in two seconds flat"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
            },
            "cause_and_effect": "Beat 156 (Albury froze Locker 14 for 120 hours demanding either 1924 forgery proof or Vault One's Fourth Seal box) -> Because Clara and Vivienne shut down Eleanor Marsh's panicked Vault One suggestion while Isabel drops Brenton Hayes's Charleston federal indictment straight onto Victor Delacroix's sleeve -> Vault One stays locked inside Virginia, Marsh regains her cold composure, and Delacroix's panic begins cracking Bayshore's outer wall.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_eleanor_marsh",
                    "obvious_cliche_reaction": "Stay flawlessly serene and agree effortlessly with Clara.",
                    "original_chosen_reaction": "Snap with sharp institutional exhaustion that Clara only has to guard one county vault while Baltimore watches St. Michaels burn, before taking Clara and Vivienne's crisp rebuttal straight on the chin and owning her own slip like an adult leader.",
                    "new_light_reframe": "Makes Marsh genuinely three-dimensional under crushing Season 3 Midpoint stress.",
                    "voice_fingerprint_check": "Crisp, commanding, occasionally brittle Baltimore Chief Registrar cadence.",
                },
                {
                    "character_id": "npc_victor_delacroix",
                    "obvious_cliche_reaction": "Shout threats at Isabel.",
                    "original_chosen_reaction": "Go dead silent staring at Brenton Hayes's federal docket number on Isabel's printout, crumple the sheet tightly into his linen pocket without a single parting barb, and stride briskly away toward Bay Street.",
                    "new_light_reframe": "Far sharper, colder, *Succession*-grade panic than yelling.",
                    "voice_fingerprint_check": "Silky Charleston aristocrat suddenly stripped of air.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, fierce admiration watching Clara stand toe-to-toe with Eleanor Marsh without raising her voice or yielding an inch on Virginia's vault.",
                    "whole_life_pressure": "Knowing night falls over Nassau in minutes with Martin Galloway's Richmond search still silent.",
                    "sensory_perceptions": {
                        "sight": "Rose-gold sunset burning across Nassau harbor masts, Eleanor Marsh's knuckles pale on her leather portfolio, and Victor Delacroix turning chalk-gray under Isabel's federal docket sheet.",
                        "hearing": "Harbor gulls crying overhead and trade wind snapping palm fronds.",
                        "touch_and_kinesthetics": "Warm coral seawall stone steady beneath his resting forearms.",
                        "smell": "Salt harbor breeze, hibiscus, and faint cigar ash drifting off Delacroix's sleeve.",
                        "taste": "Warm evening salt air.",
                    },
                    "triggered_memories": [
                        "Clara standing equally immovable against Grant Whitaker's federal subpoenas in Season 2."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, anchored calm",
                        "hidden_underlying_emotion": "Quiet satisfaction watching Isabel skewer Delacroix and watching Marsh pull her steel back together",
                    },
                    "needs": ["Get Clara back to the harbor suite for rest before New Year's Eve morning brings Virginia's call"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_eleanor_marsh",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaustion and thirty years of Registry responsibility briefly tempting her toward a perilous legal concession.",
                    "whole_life_pressure": "Charleston's ledger locked inside Locker 14 AND St. Michaels's charter inside Albury's Bay Street safe.",
                    "sensory_perceptions": {
                        "sight": "Clara and Vivienne standing shoulder-to-shoulder unyielding in sunset glare.",
                        "hearing": "Isabel naming Brenton Hayes's Charleston federal proffer chair right beside Delacroix's ear.",
                        "touch_and_kinesthetics": "Leather portfolio handle damp inside her tight palm.",
                        "smell": "Salt dusk wind.",
                        "taste": "Bitter fatigue.",
                    },
                    "triggered_memories": ["Swearing never to yield Chesapeake custody to clearing banks back in Season 2."],
                    "emotions": {
                        "surface_emotion": "Sharp, brittle frustration yielding to cold clarity",
                        "hidden_underlying_emotion": "Deep quiet gratitude that Clara Reid stopped her from walking straight into Albury's Vault One trap",
                    },
                    "needs": ["Refocus completely on Margaret Fenwick's St. Michaels board revolt and proving 1924 forgery before Monday"],
                    "intentions": "Concede Clara's line on Vault One cleanly and pivot immediately to squeezing Delacroix and St. Michaels.",
                    "internal_monologue": "Clara and Vivienne are dead right: putting Virginia's Fourth Seal box onto Bay Street's island hands Hugh Albury the entire coast on one silver platter. Pull yourself together, Eleanor; Brenton Hayes just folded in Charleston, and tomorrow morning is New Year's Eve.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable archival spine refusing to let Midpoint panic unravel everything they built across 156 beats.",
                    "whole_life_pressure": "Still waiting on Martin Galloway's Virginia search and Nadia Bethel's 1924 Bay Street Marine Foundry tax roll check.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's cocktail smirk dying instantly as Isabel slaps federal printouts straight onto his sleeve.",
                        "hearing": "Marsh exhaling once and nodding sharp acknowledgment across the coral stone.",
                        "touch_and_kinesthetics": "Warm dusk wind cooling her unshielded throat.",
                        "smell": "Salt harbor water and evening jasmine.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": ["Sheriff Harlan confirming Vault One sits double-bolted under snow back in Bramwell Crossing."],
                    "emotions": {
                        "surface_emotion": "Steel-clear, grounded resolve",
                        "hidden_underlying_emotion": "Quiet weariness longing for one honest hour alone with Damian before New Year's Eve hits",
                    },
                    "needs": ["Keep Vault One immovable in Virginia and rally everyone for New Year's Eve morning"],
                    "intentions": "Hold her ground with Marsh cleanly and confirm Nadia Bethel plus Galloway are their morning keys.",
                    "internal_monologue": "Vault One stays under Cole Harlan's snow-quiet watch in Virginia, full stop. Look at Victor Delacroix hurrying down Bay Street like his coat is on fire -- Brenton Hayes flipping in Charleston is only crack number one.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought journalist relish landing a verified federal felony strike in plain tropical dusk.",
                    "whole_life_pressure": "Filing her New Year's Eve Atlantic lead story while keeping tabs on Owen Gallagher's Maryland trustees.",
                    "sensory_perceptions": {
                        "sight": "Delacroix's manicured fingers crushing her federal indictment printout flat.",
                        "hearing": "Delacroix's polished leather heels hurrying sharp toward Bay Street.",
                        "touch_and_kinesthetics": "Warm phone vibrating softly with a text alert from Martin Galloway in Virginia.",
                        "smell": "Sea salt and tropical dusk.",
                        "taste": "Iced lime water.",
                    },
                    "triggered_memories": ["Watching Catherine Caldwell's composure shatter under Channel One lights in Season 1."],
                    "emotions": {
                        "surface_emotion": "Crisp, unapologetic bite",
                        "hidden_underlying_emotion": "Electric anticipation seeing Martin Galloway's text preview lighting up her pocket",
                    },
                    "needs": ["Keep her scoop strictly verified and check Galloway's fresh Virginia trace before sunrise"],
                    "intentions": "Deliver the Charleston indictment blow to Delacroix and tell Clara to answer her phone at 7:50 AM sharp tomorrow.",
                    "internal_monologue": "Enjoy your Bahamian civil stay while your Charleston real estate freezes and Brenton Hayes asks federal marshals for a proffer chair, Victor. And look at my pocket screen: Martin Galloway just texted 'Call me at seven-fifty tomorrow morning with Clara on speaker.'",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU SUPREME COURT ADMIRALTY QUAY - DUSK\n\n"
                "Rose-gold dusk reflects off harbor swells. ELEANOR MARSH faces unshielded CLARA and VIVIENNE HARGRAVE beside the coral wall while Damian and HENRIK keep quiet distance twenty feet from a smirking VICTOR DELACROIX.\n\n"
                "ELEANOR MARSH\n"
                "Hear me once without mountain stubbornness, Miss Reid! You guard one Virginia vault; I am staring at two captured Eastern Seaboard charters locked on Hugh Albury's island with five days left! Placing Vault One's mahogany box temporarily under Justice Rolle's personal judicial seal may be our sole clean key to force St. Michaels loose before Monday!\n\n"
                "CLARA\n"
                "Absolutely not, Eleanor, and do not talk down to Bramwell Crossing because Hugh Albury rattled your court calendar. Shipping Vault One's Fourth Seal box eight hundred miles outside Virginia puts every single eighteen sixty-four counter-seal onto Bay Street's table at once. My signature stays dry.\n\n"
                "VIVIENNE HARGRAVE steps crisp beside Clara, wholly immovable.\n\n"
                "VIVIENNE HARGRAVE\n"
                "Clara is dead right, Eleanor. You do not cure a hostage trap by mailing the hostage-taker your last uncompromised house key. Break Albury's nineteen-twenty-four Loss-Replacement lie cleanly before Monday.\n\n"
                "Marsh inhales sharp through her nose, tension easing grudgingly back into iron poise.\n\n"
                "ELEANOR MARSH\n"
                "Fair hit, both of you. Panic makes terrible law, and you kept me from handing Albury the entire coast. Vault One stays bolted in Virginia.\n\n"
                "Twenty feet away, VICTOR DELACROIX raises a smug glass of tonic water toward them, until ISABEL strides briskly past and slaps a printed federal docket straight onto his cream linen sleeve. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_victor_delacroix",
                    75,
                    {
                        "emotional": "brazen_offshore_defection -> cold_indicted_panic",
                        "knowledge_gained": "south_carolina_froze_his_charleston_estates_and_brenton_hayes_indicted_seeking_federal_proffer",
                    },
                    "Isabel hits Victor Delacroix with verified South Carolina federal asset-freeze and Brenton Hayes felony indictment papers",
                )
                + "\n\n"
                "ISABEL\n"
                "Care to comment for four Atlantic front pages, Mr. Delacroix? Two hours ago South Carolina federal prosecutors froze your Charleston real estate and indicted your dock attorney Brenton Hayes for felony Wharf Fourteen conspiracy, and Hayes's lawyer already asked the Assistant U.S. Attorney for a proffer chair. Enjoy your Bahamian stay.\n\n"
                "Color drains straight out of Delacroix's face. Saying nothing, he crushes Isabel's printout into his pocket and hurries away down Bay Street. Isabel glances down at her buzzing phone, then crisp at Clara.\n\n"
                "ISABEL\n"
                "And get some actual sleep tonight, Clara; Martin Galloway just texted from his leaking Virginia radiator asking for you, Damian, and Henrik on speaker at seven-fifty sharp New Year's Eve morning."
            )
        },
        "player_handoff": {
            "active_dilemma": "Vault One stays firmly locked inside Virginia after Clara and Vivienne steadied Eleanor Marsh, Victor Delacroix is reeling from Brenton Hayes's Charleston federal indictment, and Martin Galloway has a critical Virginia call set for 7:50 AM New Year's Eve morning.",
            "prompt": "Advance five hours and fifty-five minutes to 11:10 PM late Wednesday night inside your quiet rain-misted Nassau veranda suite as warm Atlantic rain hushes the harbor ahead of New Year's Eve.",
        },
    }

    # =========================================================================
    # BEAT 158: Before the Year Turns (Wednesday, Dec 30, 2026 | 11:10 PM)
    # =========================================================================
    move_158 = (
        "Five hours and fifty-five minutes later at eleven-ten late Wednesday night inside our "
        "dimly lit coral-stone Nassau veranda suite while warm Atlantic rain murmurs gently along "
        "the louvered balcony doors and distant harbor rigging clicks softly ahead of New Year's "
        "Eve, I set my damp linen coat cleanly over the cedar chair with zero swagger and zero "
        "armor left after Hugh Albury's brutal courtroom blow. Crossing unhurriedly to unshielded "
        "Clara beside the rain-cooled archway, I rest both gentle palms along her warm waist and "
        "admit quietly that the version of me who leaned against Beat One's stone pillar two "
        "months ago would already be halfway across Bay Street's iron wall tonight burning "
        "Albury's vault to cinders."
    )
    beat_158 = {
        "turn_metadata": {
            "beat_id": 158,
            "scene_title": "Before the Year Turns",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2026-12-30T23:10:00Z",
            "in_world_day_label": "Wednesday, Dec 30, 2026 | 11:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 55 minutes",
            "calendar_check": "Advances monotonically +5h 55m from 2026-12-30T17:15:00Z to 2026-12-30T23:10:00Z; grounded inside Nassau Harbor Veranda Suite late Wednesday night before New Year's Eve morning.",
            "why_cut_here": "Delivers Chunk 12's second earned consensual adult gothic sensual sequence right at the dark emotional trough after Season 3's Midpoint Reversal (strictly consenting adults Clara 25 + Damian 162, 50% non-graphic soft-erotic literary prose paired with 50% crisp HBO FADE TO BLACK cutting directly into Beat 159's explosive New Year's Eve morning Virginia-Nassau breakthrough).",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want to hold fast to their chosen restraint and mutual warmth right in the teeth of Hugh Albury's 120-hour squeeze without letting old immortal rage hollow them out.",
                    "what_if_they_fail": "Yielding to Beat 1's dark predatory impulse would validate everything Bayshore assumes about immortals and destroy Justice Rolle's safe-conduct standing.",
                    "why_now": "Late night after the Midpoint Reversal, eight hours forty minutes before Martin Galloway's New Year's Eve morning call.",
                },
                "value_charge_flip": "post_reversal_weight: taut_bruised_pressure -> anchored_consensual_devotion",
                "active_opposition_and_clock": "112 hours remaining on `trg_bay_street_bloodline_counter_bond`; 8h 40m to Galloway's 7:50 AM New Year's Eve call.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After watching Hugh Albury twist St. Michaels's seawall debt into a courtroom trap, the oldest predatory instinct inside Damian still remembers how simple midnight violence used to be.",
            "pressure_and_dilemma": "Let old immortal anger drive a reckless night raid on Bay Street, OR choose unhurried, unarmored human closeness tonight and break Hugh Albury cleanly in New Year's Eve daylight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Unshielded Clara stands wholly free 800 miles south of Vault Two's retired brass locket.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion across 94 consecutive beats; chosen restraint holds deepest right after a painful defeat.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One stands firm in Virginia because Clara refused to panic.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Delacroix's panic over Brenton Hayes continues offscreen tonight.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Awaiting Martin Galloway's 1924 Richmond findings at 7:50 AM.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Suspended outside their closed veranda suite until sunrise.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Damian explicitly honors Justice Rolle's no-breach safe-conduct covenant rather than raiding Bay Street in the dark.",
                },
                {
                    "trigger_id": "trg_bay_street_bloodline_counter_bond",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain", "npc_owen_gallagher"],
                    "interaction_or_collision": "112 hours ticking overnight before Galloway's morning breakthrough arrives.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian just endured a stinging courtroom reversal without losing his restraint or crossing Bay Street's wall",
                        "She stood down Eleanor Marsh's panic cleanly, keeping Vault One bolted inside Virginia, and Martin Galloway calls at 7:50 AM",
                    ],
                    "falsely_believes": [
                        "None"
                    ],
                    "hides": [
                        "Fierce tenderness and quiet physical heat drawing Damian out of dark strategic rumination straight into her arms"
                    ],
                    "must_not_know": [
                        "That Celeste Bain is quietly discovering Hugh Albury's order to burn the 1924 Bay Street Marine Foundry ledger tonight"
                    ],
                }
            },
            "cause_and_effect": "Beat 157 (Clara kept Vault One bolted in Virginia and Isabel cracked Delacroix after the Midpoint Reversal) -> Because Damian names his old Beat 1 temptation aloud and chooses Clara's unarmored closeness over midnight violence -> Both rest wholly anchored before Beat 159's explosive New Year's Eve morning Virginia-Nassau convergence.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a soft motivational speech telling Damian he is a hero.",
                    "original_chosen_reaction": "Meet his confession with crisp, affectionate honesty -- noting she remembers the arrogant man on Beat 1's wet stairs vividly and prefers the quiet one standing in front of her tonight ten thousand times over -- before pulling him slowly into warm, patient closeness.",
                    "new_light_reframe": "Grounds consensual adult intimacy squarely inside their earned 158-beat character arc.",
                    "voice_fingerprint_check": "Dry, candid, warm, unmistakable Clara Reid cadence.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1864 battle-heat softening cleanly under the steady warmth of Clara's palms against his chest.",
                    "whole_life_pressure": "Eight hours forty minutes until Martin Galloway's New Year's Eve morning call from snowy Virginia.",
                    "sensory_perceptions": {
                        "sight": "Warm Atlantic rain beading along dark mahogany shutters while amber bedside light traces Clara's collar and warm shoulder.",
                        "hearing": "Soft rain drumming on clay tiles and quiet steady breath right against his cheekbone.",
                        "touch_and_kinesthetics": "Warm linen slipping gently off her shoulders, her palms sliding slow along his ribs, and her steady pulse beneath his lips along her neck and collarbone.",
                        "smell": "Tropical rain, clean linen, sea salt, and warm skin.",
                        "taste": "Warm lips and gentle night rain air.",
                    },
                    "triggered_memories": [
                        "October rain on Beat 1's Founders' Archive steps when two bourbon glasses felt like a shield instead of a home."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, unguarded restraint",
                        "hidden_underlying_emotion": "Deep fierce certainty that choosing this room over Bay Street's iron wall is the only real victory worth owning",
                    },
                    "needs": ["Hold Clara close in unhurried, equal warmth until New Year's Eve morning breaks"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep earned love and warm physical pull anchoring Damian after a bruising afternoon.",
                    "whole_life_pressure": "New Year's Eve morning reckoning waiting at 7:50 AM sharp.",
                    "sensory_perceptions": {
                        "sight": "Soft rainlight flickering across whitewashed plaster and Damian's steady, unguarded eyes inches from hers.",
                        "hearing": "Gentle rain washing palm fronds outside the balcony arch.",
                        "touch_and_kinesthetics": "His warm palms curving patiently along her waist and spine as his mouth traces slow from her lips down along her jaw and throat.",
                        "smell": "Warm ocean rain and clean dark linen.",
                        "taste": "Soft, lingering warmth.",
                    },
                    "triggered_memories": ["Standing firm beside Vivienne on the dusk quay refusing to let Albury force Vault One out of Virginia."],
                    "emotions": {
                        "surface_emotion": "Candid, affectionate heat",
                        "hidden_underlying_emotion": "Complete unshielded trust knowing nothing Albury throws at them can bend who Damian has become",
                    },
                    "needs": ["Keep him wholly anchored in warm, unhurried closeness before New Year's Eve dawns"],
                    "intentions": "Draw him gently across the shadowed suite in patient, chosen tenderness.",
                    "internal_monologue": "Hugh Albury took his best courtroom shot today, and instead of slipping over a wall in the dark, Damian walked straight back here and told me the truth with open hands. Let the rain wash Bay Street away until seven-fifty; tonight belongs to us.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - NIGHT\n\n"
                "Warm Atlantic rain murmurs across clay tiles outside half-shuttered mahogany doors while soft amber lamplight glows over coral plaster. Unshielded CLARA lifts both warm palms lightly to Damian's dark collar, meeting his quiet candor with dry, luminous tenderness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "steel_clear_grounded_resolve -> tender_anchored_new_years_eve_closeness",
                    },
                    "Unshielded Clara anchors Damian in unhurried consensual intimacy following Season 3's bruising Midpoint Reversal",
                )
                + "\n\n"
                "CLARA\n"
                "I remember that reckless scoundrel leaning on Beat One's wet limestone pillar two months ago, Damian, convinced two bourbon glasses and a crooked bluff were all the shelter anyone needed. And I prefer the stubborn man standing right here with empty hands after Hugh Albury's worst afternoon ten thousand times over. Come closer.\n\n"
                "Her fingers slide warmly along his nape as she tilts her chin smoothly up, meeting his lips in a slow, unhurried kiss rich with quiet heat and chosen vulnerability. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    25,
                    {
                        "location": "nassau_harbor_suite",
                        "emotional": "anchored_tropical_restraint_and_presence -> deeply_rooted_chosen_devotion",
                    },
                    "Damian releases old midnight-raid anger into patient, devoted closeness beside unshielded Clara",
                )
                + "\n\n"
                "CLARA\n"
                "Slow down, love. Keep your hands warm right along my ribs and spine while this soft cotton falls away from my shoulder. Tomorrow morning Martin Galloway calls from Virginia snow, Vault One sits untouched behind Cole Harlan's watch, and we crack Hugh Albury's nineteen-twenty-four lie in broad New Year's Eve daylight. Right now let your lips move unhurried along my jaw and throat while the rain hushes every lawyer on Bay Street.\n\n"
                "Soft lamplight glides across warm skin as Damian's mouth traces gently down the line of her neck to the steady pulse resting above her collarbone, every caress patient and held in tender restraint while her breath warms his cheek and her palms curve gently down his back.\n\n"
                "CLARA\n"
                "Right there. Stay wholly close against me while the old year winds down outside these shutters and every courthouse clock on Bay Street fades beneath the rain. Zero brass lockets resting cold between us, zero iron gates, zero midnight fires left to chase when daylight can do the honest work. Nothing between us except warm skin, steady breath, your lips lingering softly along my collarbone, your hands patient along my waist, and two people who chose every honest inch of this room. Hold me through the rain until morning.\n\n"
                "Her mouth finds his again in slow, deep warmth as rain-lit amber softens the curve of her shoulder and he draws her gently across the linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Warm Atlantic rain hushes Nassau Harbor overnight ahead of Investigator Martin Galloway's 7:50 AM New Year's Eve morning call from Virginia.",
            "prompt": "Advance eight hours and forty minutes straight out of the fade-to-black to 7:50 AM New Year's Eve morning inside your sunlit Nassau suite as Sheriff Cole Harlan, exiled Investigator Martin Galloway, and a surprise envelope from Nadia Bethel converge on Bay Street Marine Foundry's 1924 forgery trail.",
        },
    }

    # =========================================================================
    # BEAT 159: The Nineteen-Twenty-Four Foundry Slip (Thursday, Dec 31, 2026 | 7:50 AM)
    # =========================================================================
    move_159 = (
        "Eight hours and forty minutes across the fade-to-black to seven-fifty bright New Year's "
        "Eve morning inside our sunlit coral-stone veranda suite, I pull the rain-washed louvered "
        "doors wide onto fresh sea air while unshielded Clara pours hot island coffee wearing my "
        "charcoal linen shirt with folded cuffs as Henrik taps the speakerphone live connecting "
        "Sheriff Cole Harlan and Investigator Martin Galloway straight from snowy Virginia. "
        "Stepping quietly beside Clara's shoulder when a crisp cream municipal envelope slides "
        "silently beneath our courtyard door from Nadia Bethel just as Julian Brooks arrives "
        "with his lens, I listen closely as Virginia and Nassau lock onto the exact same "
        "nineteen-twenty-four vault number."
    )
    beat_159 = {
        "turn_metadata": {
            "beat_id": 159,
            "scene_title": "The Nineteen-Twenty-Four Foundry Slip",
            "location_id": "loc_nassau_harbor_suite",
            "in_world_timestamp": "2026-12-31T07:50:00Z",
            "in_world_day_label": "Thursday, Dec 31, 2026 | 7:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 40 minutes",
            "calendar_check": "Advances monotonically +8h 40m from Wednesday 2026-12-30T23:10:00Z to Thursday 2026-12-31T07:50:00Z (New Year's Eve morning); grounded inside Nassau Harbor Veranda Suite.",
            "why_cut_here": "Cuts crisply straight out of Beat 158's fade-to-black into a triumphant cross-season Virginia-to-Nassau convergence: Sheriff Harlan confirms every Bramwell home-front asset spotless (312 acres, Vault One, Vault Two's locket & dormant seed vial, County Asset Tag 409), exiled Investigator Galloway pulls a May 14, 1924 Dominion-Bayshore clearing cable out of Hannah Greer's Richmond proffer boxes naming Bay Street Marine Foundry Vault 1924-C, AND uncoerced Nadia Bethel slips the matching Municipal Tax Roll Docket 1924-C under Clara's door!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara, Henrik, Brooks, and Galloway want primary proof exposing Hugh Albury's sworn 1924 Loss-Replacement Certificate as deliberate fraud; Hugh Albury (offscreen) is moving to burn Vault 1924-C's physical ledger before Monday.",
                    "what_if_they_fail": "Having a Virginia cable and a Bahamian municipal tax docket without securing the physical 1924 casting ledger before Albury purges it leaves room for Bay Street attorneys to stall past Monday 4:00 PM.",
                    "why_now": "New Year's Eve morning -- 104 hours left on Justice Rolle's stay, and Bay Street's offices close early for New Year's holidays.",
                },
                "value_charge_flip": "albury_1924_shield: airtight_sworn_certificate -> exposed_as_1924_forgery_conspiracy",
                "active_opposition_and_clock": "104 hours on `trg_bay_street_bloodline_counter_bond`; New Year's Eve holiday closures; Bay Street Marine Foundry Vault 1924-C at acute destruction risk.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Virginia's 1924 Richmond cable and Nadia Bethel's Bahamian tax docket prove Hugh Albury lied under oath about a 'benign display duplicate,' yet the physical foundry casting ledger sits locked inside Bay Street's orbit during a holiday weekend.",
            "pressure_and_dilemma": "File a motion with Justice Rolle tonight risking Albury torching Vault 1924-C before court marshals move on New Year's Day, OR find an inside legal opening before Bay Street clears out.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Harlan confirms Clara's retired brass locket and Vivienne's dormant seed vial remain safe inside Vault Two while Clara stands unshielded in Nassau.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Zero compulsion exercised across 95 straight beats; uncoerced Nadia Bethel voluntarily risked sliding Docket 1924-C under Clara's door because Damian respected her completely in Beat 150!",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Sheriff Harlan verifies Bramwell's 312 waterworks acres, $450,000 endowment, Vault One, and County Asset Tag 409 spotless in Virginia snow.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "Margaret Fenwick's St. Michaels trustee coalition is actively preparing to repudiate Owen Gallagher's pledge.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Galloway's May 14, 1924 Richmond cable proves Bayshore and Dominion jointly ordered 'Replacement Die Number Six' at Bay Street Marine Foundry specifically to conceal the cancelled 1864 Cotton-Sterling Voucher!",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "May 14, 1924 joint Dominion-Bayshore collusion directly fulfills the original Beat 131 statutory defeasance clause!",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Nadia Bethel's wholly voluntary public municipal tax docket obeys Justice Rolle's zero-coercion and zero-trespass rules to the letter.",
                },
                {
                    "trigger_id": "trg_bay_street_bloodline_counter_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain", "npc_owen_gallagher"],
                    "interaction_or_collision": "Matches the exact Option One fraud-proof key Justice Rolle set in Beat 156: primary 1924 proof exposing Bayshore's forged medallion!",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Digging through Hannah Greer's archived Dominion Clearinghouse proffer boxes beside his clanking Blue Ridge radiator turned up a certified May 14, 1924 Richmond-to-Nassau cable reading: 'Authorize Replacement Die Number Six, Bay Street Marine Foundry, Nassau; seal cancelled Dec 1864 Cotton-Sterling Voucher inside Vault 1924-C'",
                        "He already faxed certified Virginia State Police evidence copies straight to Eleanor Marsh and Isabel Morales's bureau line",
                    ],
                    "falsely_believes": [
                        "Filing that 1924 cable in Nassau Admiralty Court will stop Bayshore cleanly without needing physical Bahamian foundry records"
                    ],
                    "hides": [
                        "Gruff exile satisfaction proving his rusted rural office still outruns Bay Street billionaires"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_nadia_bethel": {
                    "knows": [
                        "Cross-checking Nassau's municipal tax rolls overnight turned up Bay Street Marine Foundry Tax Docket 1924-C matching an electrolytic-copper die casting billed directly to Bayshore Maritime Holdings in May 1924",
                        "She slid a certified public copy under Clara's courtyard door voluntarily before morning traffic because Clara and Damian treated her with clean dignity",
                    ],
                    "falsely_believes": [
                        "Bay Street Marine Foundry's 1924 vault ledger is still sitting safely inside Bayshore's annex"
                    ],
                    "hides": [
                        "Quiet Bahamian courage standing up cleanly against Bay Street patronage"
                    ],
                    "must_not_know": [
                        "That Hugh Albury just ordered the 1924 foundry ledger incinerated over New Year's weekend"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Galloway's May 14, 1924 Virginia cable and Nadia Bethel's Bahamian Tax Docket 1924-C match down to the exact vault code — exposing Hugh Albury's sworn 1924 'display duplicate' certificate as outright courtroom perjury",
                        "Vault One, Vault Two's locket and seed vial, County Asset Tag 409, and Bramwell's 312 timber acres are completely secure back home",
                    ],
                    "falsely_believes": [
                        "They have until Monday January 4 at 4:00 PM to get Vault 1924-C subpoenaed"
                    ],
                    "hides": [
                        "Electric joy seeing Damian's unforced kindness to Nadia Bethel pay off tenfold"
                    ],
                    "must_not_know": [
                        "That Celeste Bain is about to request a secret New Year's Eve meeting on the coral quay tonight with a thirty-six-hour warning"
                    ],
                },
            },
            "cause_and_effect": "Beat 158 (Damian chose restraint and warmth over a dark Bay Street raid) -> Because exiled Investigator Galloway pulls the May 14, 1924 Dominion-Bayshore 'Replacement Die Number Six / Vault 1924-C' cable from Virginia AND uncoerced Nadia Bethel voluntarily slips matching Bahamian Tax Docket 1924-C beneath Clara's door -> Hugh Albury's sworn 1924 courtroom certificate shatters cleanly, setting up Celeste Bain's shock New Year's Eve summons on the quay tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Boast about saving the day.",
                    "original_chosen_reaction": "Grumble dryly over speakerphone about his clanking Blue Ridge radiator keeping him awake until three AM, dictate the exact May 14, 1924 Richmond cable verbatim like a veteran state detective, and remind Damian gruffly to bring Clara home with her feet dry.",
                    "new_light_reframe": "Weaves Season 1-2's beloved rural-exile character effortlessly into Season 3's transatlantic climax.",
                    "voice_fingerprint_check": "Gruff, unsentimental rural-exile Virginia State Investigator voice.",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "obvious_cliche_reaction": "Celebrate prematurely.",
                    "original_chosen_reaction": "Match Nadia Bethel's Tax Docket 1924-C line-for-line against Galloway's Virginia cable and immediately warn Clara that once Albury realizes Bay Street Marine Foundry's tax roll leaked, the physical 1924 casting ledger becomes an arson target before Monday.",
                    "new_light_reframe": "Sets up Beat 160's urgent 36-hour New Year's Eve cliffhanger seamlessly.",
                    "voice_fingerprint_check": "Sharp, methodical conservation chemist cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep grounded satisfaction watching free will deliver what compulsion never could: Nadia Bethel sliding Docket 1924-C under their door purely out of uncoerced respect.",
                    "whole_life_pressure": "Knowing Albury is far too smart to leave Vault 1924-C sitting intact over a holiday weekend once he smells danger.",
                    "sensory_perceptions": {
                        "sight": "Bright New Year's Eve sunlight dancing off rain-washed coral balconies, Clara relaxed in his rolled charcoal linen shirt holding Nadia Bethel's cream envelope, and Julian Brooks tapping his magnifier onto Tax Docket 1924-C.",
                        "hearing": "The unmistakable background clank of Martin Galloway's rusted Virginia radiator crackling clear over speakerphone beside Sheriff Cole Harlan's steady drawl.",
                        "touch_and_kinesthetics": "Warm stoneware mug solid in his fingers and clean morning breeze brushing his collar.",
                        "smell": "Fresh dark island roast, wet coral stone, and tropical salt breeze.",
                        "taste": "Rich black coffee.",
                    },
                    "triggered_memories": [
                        "Investigator Galloway refusing a shiny Richmond promotion in Beat 122 to stay beside his leaking Blue Ridge radiator."
                    ],
                    "emotions": {
                        "surface_emotion": "Wry, sharpened morning poise",
                        "hidden_underlying_emotion": "Quiet awe watching every unforced alliance from Season 1 through Nassau lock together like clockwork",
                    },
                    "needs": ["Get both 1924 matches straight to Eleanor Marsh and Isabel before Albury moves on Vault 1924-C"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Pure archivist vindication seeing two separate nineteenth- and twentieth-century paper trails lock across eight hundred miles of ocean.",
                    "whole_life_pressure": "Getting Eleanor Marsh's emergency perjury petition ready before New Year's Eve court chambers close.",
                    "sensory_perceptions": {
                        "sight": "Bold blue tax stamp 'Bay Street Marine Foundry, Vault 1924-C' matching Galloway's Virginia wire word for word.",
                        "hearing": "Sheriff Harlan confirming snowy Main Street and Vault One spotless.",
                        "touch_and_kinesthetics": "Soft charcoal linen cuffs folded neatly above her wrists as she flattens Nadia's envelope.",
                        "smell": "Island coffee and fresh rain-washed air.",
                        "taste": "Strong dark roast.",
                    },
                    "triggered_memories": ["Watching Damian drop his eyes cleanly to cedar wood three feet from Nadia Bethel in Beat 150."],
                    "emotions": {
                        "surface_emotion": "Radiant, razor-bright focus",
                        "hidden_underlying_emotion": "Profound quiet pride knowing Nadia Bethel risked sliding this envelope under their door solely because Damian honored free will",
                    },
                    "needs": ["Deliver both 1924 proofs straight to Eleanor Marsh and Vivienne and track Albury's next holiday move"],
                    "intentions": "Read Nadia Bethel's municipal tax docket aloud beside Galloway's cable and point out Albury's perjury.",
                    "internal_monologue": "Vault Nineteen-Twenty-Four-C on Martin Galloway's Virginia cable, and Tax Docket Nineteen-Twenty-Four-C slid quietly under our door by Nadia Bethel! Hugh Albury just committed sworn courtroom perjury in front of Justice Malcolm Rolle.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet fraternal ease watching every honest Season 1-2 choice bear real fruit across an ocean.",
                    "whole_life_pressure": "Watching Clara's phone ping with an anonymous Bay Street courier text while they talk.",
                    "sensory_perceptions": {
                        "sight": "Two folded sheets matching across a sunlit marble table and an unsigned courier message lighting up Clara's phone beside her coffee cup.",
                        "hearing": "Galloway's rusted Virginia radiator clanking faintly through the speaker.",
                        "touch_and_kinesthetics": "Warm sunlight resting easily across his scarred left shoulder.",
                        "smell": "Dark coffee and tropical sea salt.",
                        "taste": "Black island roast.",
                    },
                    "triggered_memories": ["Standing on snowy Old Mill Creek Bridge listening to Galloway warn them to keep their hands clean through January."],
                    "emotions": {
                        "surface_emotion": "Dry, grounded warmth",
                        "hidden_underlying_emotion": "Sharp alertness noticing the sudden New Year's Eve Quay summons arriving on Clara's phone",
                    },
                    "needs": ["Ensure everyone stays guarded tonight when New Year's Eve crowds fill Bay Street"],
                    "intentions": "Thank Harlan and Galloway warmly and flag the unexpected unsigned message pinging Clara's screen.",
                    "internal_monologue": "Martin Galloway's leaking radiator and Nadia Bethel's quiet courage just blew Hugh Albury's nineteen-twenty-four certificate sky-high. Wait -- look at Clara's screen lighting up right now: 'Admiralty Quay seawall, eight-fifteen tonight, bring no police -- C.B.'",
                },
                {
                    "character_id": "npc_julian_brooks",
                    "entity_type": "human",
                    "unconscious_effects": "Forensic precision spotting the exact operational hazard inside their breakthrough.",
                    "whole_life_pressure": "Protecting the physical 1924 Bay Street Marine Foundry ledger before holiday fires erase it.",
                    "sensory_perceptions": {
                        "sight": "May 14, 1924 copper-refining billet weights listed right on Nadia Bethel's tax docket.",
                        "hearing": "Galloway promising certified Virginia State Police transmissions by nine AM.",
                        "touch_and_kinesthetics": "Brass loupe cool between his fingers.",
                        "smell": "Coffee and rain-washed limestone.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Seeing Alderbrook Hall's charred eastern glasshouse the morning after Dean Carver poured kerosene."],
                    "emotions": {
                        "surface_emotion": "Crisp forensic urgency",
                        "hidden_underlying_emotion": "Sharp dread remembering how quickly desperate financiers burn physical proof",
                    },
                    "needs": ["Warn everyone that Hugh Albury will try to destroy Vault 1924-C before Monday's bench reconvenes"],
                    "intentions": "Confirm the 0.4% electrolytic copper billet match and raise the immediate destruction warning.",
                    "internal_monologue": "Exact electrolytic copper ingot weight from May nineteen-twenty-four matching my courtroom XRF curve to the grain. Which means the minute Hugh Albury smells this leak, Vault Nineteen-Twenty-Four-C turns to ash before Monday.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "INT. NASSAU HARBOR VERANDA SUITE - MORNING\n\n"
                "Bright New Year's Eve sun washes rain-slick stone. Unshielded CLARA pours hot coffee in Damian's rolled charcoal linen shirt beside HENRIK and JULIAN BROOKS as SHERIFF COLE HARLAN and INVESTIGATOR GALLOWAY crackle clear over speakerphone from Virginia while a cream envelope from Nadia Bethel lies freshly opened on marble. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {
                        "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs_no_locket",
                        "emotional": "tender_anchored_new_years_eve_closeness -> electrified_new_years_eve_breakthrough",
                        "knowledge_gained": "matched_galloway_may_14_1924_virginia_cable_to_nadia_bethel_bay_street_foundry_docket_1924_c",
                    },
                    "Clara matches Investigator Galloway's May 14, 1924 Virginia clearing cable directly to Nadia Bethel's voluntarily delivered Bahamian Tax Docket 1924-C",
                )
                + "\n\n"
                "SHERIFF COLE HARLAN (V.O.)\n"
                "Happy New Year's Eve from two inches of Virginia snow, Clara. Vault One's Fourth Seal box, Vault Two's retired brass locket and dormant seed vial, County Asset Tag four-oh-nine, and your three hundred twelve staked waterworks acres are all locked solid. Handing you over to Martin.\n\n"
                "A familiar metallic radiator clanks faintly over the Virginia line.\n\n"
                "INVESTIGATOR GALLOWAY (V.O.)\n"
                "Stayed up past three AM beside this rusted radiator combing Hannah Greer's archived Richmond Dominion proffer boxes, folks, and struck pure iron. Certified May fourteenth, nineteen-twenty-four clearing cable from Dominion Richmond straight to Bayshore Nassau: 'Authorize Replacement Die Number Six at Bay Street Marine Foundry, Nassau; seal cancelled December eighteen sixty-four Cotton-Sterling Voucher inside Vault Nineteen-Twenty-Four-C.' Certified State Police scans are already hitting Eleanor Marsh's and Isabel's inboxes. Keep your boots dry down there.\n\n"
                "JULIAN BROOKS leans sharp over Nadia Bethel's cream municipal sheet with his brass loupe, eyes glowing.\n\n"
                "JULIAN BROOKS\n"
                "Exact match down to the vault number! Nadia Bethel slipped Bay Street Marine Foundry's certified May nineteen-twenty-four Municipal Tax Roll Docket Nineteen-Twenty-Four-C under our door at dawn voluntarily, listing electrolytic copper ingots billed straight to Bayshore! Hugh Albury's sworn courtroom certificate claiming an innocent display duplicate is outright perjury! Only catch: the second Albury realizes this leaked, he destroys Vault Nineteen-Twenty-Four-C's physical ledger before Monday!\n\n"
                "CLARA lifts her gaze warmly across the sunlit marble straight to Damian.\n\n"
                "CLARA\n"
                "She brought that tax roll straight to our door strictly because you dropped your eyes to cedar wood three feet from her on Monday, Damian. Wait. Listen to my phone.\n\n"
                "HENRIK glances down at Clara's lit screen beside her mug, dry and suddenly razor-alert.\n\n"
                "HENRIK\n"
                "Unsaved Bahamian line, Clara: 'Admiralty Quay coral seawall, eight-fifteen tonight during Junkanoo warmups, bring no police, C.B.' Looks like Hugh Albury left Celeste Bain out in the cold one degree too far."
            )
        },
        "player_handoff": {
            "active_dilemma": "Galloway's May 14, 1924 Virginia cable and uncoerced Nadia Bethel's Tax Docket 1924-C prove Hugh Albury committed sworn perjury -- and humiliated Celeste Bain just summoned Clara and Damian secretly to Nassau's Admiralty Quay seawall at 8:15 PM New Year's Eve night!",
            "prompt": "Advance twelve hours and twenty-five minutes to 8:15 PM New Year's Eve night on Nassau's lantern-lit coral Admiralty Quay as distant Junkanoo drums pulse across the water and Celeste Bain drops Season 3 Act II's shattering 36-hour Midpoint Cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 160: The Brass Tally on New Year's Eve (Thursday, Dec 31, 2026 | 8:15 PM)
    # =========================================================================
    move_160 = (
        "Twelve hours and twenty-five minutes later at eight-fifteen warm New Year's Eve night "
        "along Nassau's lantern-lit coral Admiralty Quay while distant Junkanoo cowbells and "
        "goatskin drums throb down Bay Street and warm harbor wind lifts unshielded Clara's "
        "collar beside me, I step unhurriedly out of the palm shadows ahead of Henrik, Eleanor "
        "Marsh, Vivienne Hargrave, Julian Brooks, and Isabel Morales with both hands empty and "
        "zero compulsion across ninety-six straight beats. Stopping ten paces from Celeste Bain "
        "as she waits wholly alone beside the limestone seawall with her brushed brass vervain "
        "tin resting closed on the coping stone, I meet her cool, calculating gaze levelly and "
        "ask what Hugh Albury just ordered over New Year's weekend that finally made Bayshore's "
        "sharpest lawyer walk down to the water alone."
    )
    beat_160 = {
        "turn_metadata": {
            "beat_id": 160,
            "scene_title": "The Brass Tally on New Year's Eve",
            "location_id": "loc_nassau_admiralty_quay",
            "in_world_timestamp": "2026-12-31T20:15:00Z",
            "in_world_day_label": "Thursday, Dec 31, 2026 | 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 25 minutes",
            "calendar_check": "Advances monotonically +12h 25m from Thursday 2026-12-31T07:50:00Z to Thursday 2026-12-31T20:15:00Z (New Year's Eve night); grounded on Nassau's Admiralty Quay seawall.",
            "why_cut_here": "Delivers Chunk 12's electrifying Season 3 Act II Midpoint Cliffhanger locking irreversible stakes straight into Chunk 13 (Beats 161-176): Isabel confirms St. Michaels's Maryland trustees voted to repudiate Gallagher's attornment IF Gallagher recants honestly and Delacroix is cracking over Brenton Hayes; then Celeste Bain -- acting strictly out of razor self-preservation rather than cheap sentiment -- reveals Hugh Albury just filed an emergency Saturday Dawn (Jan 2, 36 hours away!) Vessel-Transfer Order to ship Locker 14's sealed artifacts and St. Michaels's charter onto a Panamanian-flagged private courier yacht outside Nassau's jurisdiction while purging Bay Street Marine Foundry's 1924 ledger, sliding a tarnished 1924 brass foundry tally token straight across coral stone toward Clara!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste Bain wants to protect her Bahamian bar license and freedom from being pinned as Hugh Albury's 1924 felony perjury scapegoat without handing Bayshore over for free; Damian, Clara, Marsh, and Vivienne want Vault 1924-C's physical ledger AND to stop Albury's Panamanian vessel before Saturday dawn.",
                    "what_if_they_fail": "In 36 hours (Saturday Jan 2 at dawn), Locker 14's genuine 1864 Redemption Ledger, Alloy Pour III Sixth Seal, and St. Michaels's charter sail beyond Commonwealth reach under a Panamanian flag while Vault 1924-C burns to ash.",
                    "why_now": "8:15 PM New Year's Eve -- exactly 36 hours until Saturday dawn Jan 2 vessel clearance, 92 hours until Monday Jan 4 stay expiry, and 5 days until Jan 5 sovereign default!",
                },
                "value_charge_flip": "season_3_midpoint_cliffhanger: trapped_by_120h_stay -> lethal_36_hour_race_with_bayshore_insider_crack",
                "active_opposition_and_clock": "36 hours until Hugh Albury's Saturday dawn Jan 2 Panamanian vessel transfer & Vault 1924-C purge; 92h to Jan 4 `trg_bay_street_bloodline_counter_bond`; 5 days to Jan 5 `trg_nassau_sixth_seal_admiralty_lien`.",
                "someone_behaves_badly": "Celeste Bain cuts straight through any hint of moral flattery from Eleanor Marsh, snapping coolly that she did not come to the seawall because she grew a conscience -- she came because Hugh Albury put her bar license underneath a nineteen-twenty-four forgery felony.",
            },
            "core_problem": "The 120-hour Monday court clock just collapsed into a lethal 36-hour New Year's weekend race against an offshore Panamanian transfer and physical ledger incineration.",
            "pressure_and_dilemma": "Trust Celeste Bain's tarnished 1924 Bay Street Marine Foundry tally token (knowing she is a ruthless vervain-shielded operator acting purely to save her own skin), rescue Owen Gallagher's sworn recantation for St. Michaels's Maryland board, leverage panicked Victor Delacroix, and stop Hugh Albury cleanly before Saturday dawn -- without breaking 96 consecutive beats of zero compulsion!",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Celeste Bain keeps her brushed brass vervain tin resting closed on the coral coping stone while Clara stands wholly unshielded.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Ninety-six consecutive zero-compulsion beats complete (all 64 beats of Season 2 + all 32 beats of Season 3 Acts I-II); 'Close the ledger' remains armed and never needed once.",
                },
                {
                    "trigger_id": "trg_1864_sanctuary_reciprocity_seal",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_catherine_caldwell"],
                    "interaction_or_collision": "Vault One, 312 waterworks acres, and $450,000 conservation endowment remain untouchable under Virginia seal.",
                },
                {
                    "trigger_id": "trg_palmetto_charleston_schism_ledger",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_victor_delacroix", "npc_margaret_fenwick", "npc_lydia_brennan"],
                    "interaction_or_collision": "St. Michaels's Maryland local trustees convened via Fenwick to repudiate Gallagher's attornment once Gallagher recants; Delacroix is crumbling over Brenton Hayes's federal proffer.",
                },
                {
                    "trigger_id": "trg_fifth_seal_nassau_provenance",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_julian_brooks", "npc_isabel"],
                    "interaction_or_collision": "Bain's tarnished 1924 Bay Street Marine Foundry brass tally token opens the physical trail directly to Vault 1924-C's surviving casting ledger.",
                },
                {
                    "trigger_id": "trg_nassau_sixth_seal_admiralty_lien",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain"],
                    "interaction_or_collision": "Five days remain until Tuesday Jan 5, yet Albury's Saturday dawn transfer compresses the real survival clock to 36 hours.",
                },
                {
                    "trigger_id": "trg_nassau_admiralty_escrow_injunction",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_eleanor_marsh", "npc_celeste_bain", "npc_owen_gallagher", "npc_nadia_bethel"],
                    "interaction_or_collision": "Albury's emergency Panamanian offshore vessel transfer attempts to strip Locker 14 out of Justice Rolle's Commonwealth reach while forcing Bramwell to stay strictly lawful inside safe-conduct bounds.",
                },
                {
                    "trigger_id": "trg_bay_street_bloodline_counter_bond",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik", "npc_eleanor_marsh", "npc_vivienne_hargrave", "npc_celeste_bain", "npc_owen_gallagher"],
                    "interaction_or_collision": "Both escape clauses collide live entering Chunk 13: secure Vault 1924-C's physical forgery ledger via Bain's tally token AND free Owen Gallagher to execute Maryland's recantation before Saturday dawn!",
                },
            ],
            "who_knows_what": {
                "npc_celeste_bain": {
                    "knows": [
                        "Hugh Albury deliberately let Justice Rolle scorch her bar reputation over the 1924 copper medallion, stripped her court lead, and this afternoon signed a quiet weekend order to incinerate Bay Street Marine Foundry's 1924 casting ledger inside Vault 1924-C",
                        "Albury also filed an emergency Saturday Dawn (Jan 2) Offshore Maritime Custodian Transfer moving Locker 14's sealed artifacts and St. Michaels's charter aboard a Panamanian-flagged yacht out of Nassau's jurisdiction",
                        "Her tarnished 1924 Bay Street Marine Foundry brass tally token grants lawful municipal-archivist audit verification into Vault 1924-C's surviving casting ledger before Saturday dawn -- protecting her own Bahamian license by pinning the 1924 perjury squarely onto Albury",
                    ],
                    "falsely_believes": [
                        "None; she is playing ice-cold survival chess at the highest level"
                    ],
                    "hides": [
                        "Chilly respect for Clara Reid and Damian Halvorsen's unbroken restraint alongside pure self-interested resolve never to take Hugh Albury's fall"
                    ],
                    "must_not_know": [
                        "Whether Clara and Eleanor Marsh will grant her clean witness immunity in exchange for breaking Albury in Chunk 13"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Margaret Fenwick just confirmed St. Michaels's Maryland trustees voted overwhelmingly to repudiate Owen Gallagher's coerced attornment the instant Gallagher signs an uncoerced sworn deposition",
                        "Charleston federal prosecutors just confirmed Brenton Hayes entered formal cooperation talks, leaving Victor Delacroix desperate inside his Nassau hotel",
                    ],
                    "falsely_believes": [
                        "None; her four-paper Atlantic bureau is primed for the biggest New Year's weekend investigative run of her career"
                    ],
                    "hides": [
                        "Electric reporter's adrenaline watching Celeste Bain slide a 1924 brass foundry token across coral stone on New Year's Eve"
                    ],
                    "must_not_know": [
                        "Supernatural biology behind Damian and Henrik"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Thirty-six hours remain until Saturday dawn, January 2, when Hugh Albury's Panamanian vessel sails with Locker 14's 1864 Redemption Ledger, Alloy Pour III Sixth Seal, and St. Michaels's charter while Vault 1924-C burns",
                        "They hold Galloway's May 14, 1924 Virginia cable, Nadia Bethel's Bahamian Tax Docket 1924-C, St. Michaels's Maryland trustee vote, Brenton Hayes's Charleston flip, and Celeste Bain's tarnished 1924 brass foundry tally token",
                    ],
                    "falsely_believes": [
                        "None; she meets the Season 3 Midpoint Cliffhanger wholly unshielded and razor-clear beside Damian"
                    ],
                    "hides": [
                        "Electric readiness knowing Chunk 13's thirty-six-hour New Year's sprint will decide all seven Eastern Seaboard charters"
                    ],
                    "must_not_know": [
                        "What final trap Hugh Albury has laid inside Bay Street Marine Foundry's Vault 1924-C or aboard the Panamanian vessel in Chunk 13"
                    ],
                },
            },
            "cause_and_effect": "Beat 159 (Galloway's May 14, 1924 Virginia cable and Nadia Bethel's Tax Docket 1924-C exposed Albury's perjury while Bain sent an unsigned quay summons) -> Because Hugh Albury sidelined Celeste Bain to take the 1924 felony fall while scheduling a Saturday dawn Jan 2 Panamanian vessel transfer and Vault 1924-C incineration -> Bain slides a tarnished 1924 brass foundry tally token across New Year's Eve coral stone, locking an electrifying 36-hour Season 3 Act II Midpoint Cliffhanger into Chunk 13 (Beats 161-176).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste_bain",
                    "obvious_cliche_reaction": "Apologize tearfully and declare she now believes in Bramwell's cause.",
                    "original_chosen_reaction": "Cut off any polite assumption of sudden morality with razor Bahamian cynicism -- flatly declaring Hugh Albury hung a nineteen-twenty-four forgery felony around her bar license, sliding the tarnished 1924 brass tally token cleanly across the coral stone strictly as a cold business hedge, and naming the exact 36-hour Saturday dawn vessel clock.",
                    "new_light_reframe": "Delivers a peak *Succession*/*The Night Manager* adversarial alliance grounded 100% in character psychology.",
                    "voice_fingerprint_check": "Ice-clear, unsentimental Bahamian-Oxford admiralty strategist voice.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Either naively embrace Bain or refuse the token out of pride.",
                    "original_chosen_reaction": "Accept the tarnished 1924 brass foundry tally cleanly with zero illusions, summarize every active lever across Virginia, Charleston, Maryland, and Nassau, and turn straight to Damian across the Junkanoo-lit water to launch Season 3 Act III.",
                    "new_light_reframe": "Closes Chunk 12 with iconic prestige-TV precision mirroring Beat 144.",
                    "voice_fingerprint_check": "Anchored, razor-clear Clara Reid voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor strategic thrill feeling Hugh Albury's fortress crack from the inside without Damian ever forcing a single human mind across ninety-six straight beats.",
                    "whole_life_pressure": "Thirty-six hours until Saturday dawn January 2, with Junkanoo drums rolling across Nassau harbor and Virginia's Vault One locked safely north.",
                    "sensory_perceptions": {
                        "sight": "Lantern light shimmering across black tropical harbor chop, Celeste Bain's closed brushed-brass vervain tin sitting on coral limestone, and a tarnished 1924 Bay Street Marine Foundry brass tally token sliding cleanly into unshielded Clara's hand.",
                        "hearing": "Distant Junkanoo cowbells and deep goatskin drums echoing down Bay Street over warm lapping surf.",
                        "touch_and_kinesthetics": "Warm trade wind lifting his unbuttoned dark linen sleeves and Clara's steady shoulder aligned beside his.",
                        "smell": "Tropical harbor salt, blooming jasmine, warm coral limestone, and faint vervain oil.",
                        "taste": "Warm coastal night air.",
                    },
                    "triggered_memories": [
                        "Grant Whitaker's parting cuffs warning in Beat 119 and standing on Charleston's foggy Wharf 14 apron five nights ago in Beat 144."
                    ],
                    "emotions": {
                        "surface_emotion": "Steely, amused command",
                        "hidden_underlying_emotion": "Fierce quiet satisfaction watching Hugh Albury's own cold arrogance create the exact thirty-six-hour opening they need",
                    },
                    "needs": ["Verify Bain's 1924 brass tally lawfully, reach Owen Gallagher for Maryland's recantation, and block Saturday dawn's Panamanian vessel cleanly in Chunk 13"],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste_bain",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold professional survival overriding twenty years of loyalty to Bayshore the exact minute Hugh Albury hung perjury on her neck.",
                    "whole_life_pressure": "Thirty-six hours before Saturday dawn's Panamanian courier yacht sails and Vault 1924-C's physical ledger turns to ash.",
                    "sensory_perceptions": {
                        "sight": "Damian's empty open hands, unshielded Clara's clear unflinching gaze, and Isabel Morales's press notebook hovering crisp behind Vivienne.",
                        "hearing": "Junkanoo drums rolling low down Bay Street.",
                        "touch_and_kinesthetics": "Tarnished 1924 brass tally sliding smoothly off her gloved fingertip across coral stone.",
                        "smell": "Warm sea salt and dried bitter vervain.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": ["Standing frozen in Justice Rolle's courtroom yesterday morning while Hugh Albury refused to meet her eyes."],
                    "emotions": {
                        "surface_emotion": "Polished, unsentimental steel",
                        "hidden_underlying_emotion": "Cold lethal determination to make Hugh Albury pay for treating her as disposable",
                    },
                    "needs": ["Hand them the 1924 foundry tally and Saturday dawn transfer timing while keeping her own hands strictly clean under Bahamian bar rules"],
                    "intentions": "Expose Albury's Saturday dawn Panamanian transfer and Vault 1924-C purge without begging for sympathy, then vanish into the Junkanoo crowd.",
                    "internal_monologue": "Do not flatter yourselves that I grew a Virginia conscience; Hugh Albury hung a nineteen-twenty-four forgery felony around my bar license in front of Justice Rolle and ordered Vault Nineteen-Twenty-Four-C burned by Saturday dawn. Thirty-six hours, Miss Reid -- let us see if Bramwell Crossing is as sharp as advertised.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Unbought bureau-chief sharpness locking Maryland and Charleston developments straight onto the quay table.",
                    "whole_life_pressure": "Coordinating New Year's weekend dispatches with Margaret Fenwick in Annapolis and Graham Pinckney in Charleston.",
                    "sensory_perceptions": {
                        "sight": "A tarnished 1924 brass foundry tally gleaming under harbor lantern light.",
                        "hearing": "Celeste Bain naming a Panamanian-flagged vessel leaving Nassau bar at Saturday dawn.",
                        "touch_and_kinesthetics": "Warm phone vibrating with Fenwick's St. Michaels trustee confirmation.",
                        "smell": "Salt harbor breeze and distant street-grill smoke.",
                        "taste": "Warm tropical night air.",
                    },
                    "triggered_memories": ["Standing on Charleston's crane pier five nights ago photographing Coral Sovereign's hull."],
                    "emotions": {
                        "surface_emotion": "Electric, razor-clear command",
                        "hidden_underlying_emotion": "Pure journalistic fire knowing the next thirty-six hours will blow Bay Street wide open",
                    },
                    "needs": ["Verify St. Michaels's Maryland trustee vote and track Saturday dawn's Panamanian vessel manifest"],
                    "intentions": "Report Margaret Fenwick's St. Michaels repudiation vote and Brenton Hayes's Charleston proffer cleanly.",
                    "internal_monologue": "St. Michaels's Maryland trustees voted to repudiate Owen Gallagher's pledge, Brenton Hayes just took a federal proffer chair in Charleston, and Bayshore's own counsel just handed Clara a nineteen-twenty-four foundry tally token with thirty-six hours on the clock. Happy New Year, Bay Street.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Total unshielded clarity taking every moving piece of Season 3's midpoint chessboard in one clean breath.",
                    "whole_life_pressure": "Thirty-six hours until Saturday dawn Jan 2, ninety-two hours until Monday Jan 4, five days until Tuesday Jan 5.",
                    "sensory_perceptions": {
                        "sight": "Stamped numerals '1924-C' etched deep across the tarnished brass foundry tally warming inside her palm, beside Damian's calm dark silhouette and distant Junkanoo lanterns.",
                        "hearing": "Goatskin drums rolling across turquoise water and Bain's crisp heels fading into the crowd.",
                        "touch_and_kinesthetics": "Heavy antique 1924 brass tally solid in her hand while warm sea wind brushes her unshielded throat.",
                        "smell": "Ocean brine, night jasmine, and lantern kerosene.",
                        "taste": "Warm salt air.",
                    },
                    "triggered_memories": ["Asking Damian on foggy Charleston Wharf 14 five nights ago whether they follow Bayshore all the way to Nassau."],
                    "emotions": {
                        "surface_emotion": "Luminous, steely command",
                        "hidden_underlying_emotion": "Fierce quiet awe standing completely uncompelled beside Damian across ninety-six straight beats as Season 3 drives into Act III",
                    },
                    "needs": ["Secure Vault 1924-C's physical ledger, free Owen Gallagher to sign Maryland's recantation, and halt Saturday dawn's Panamanian vessel cleanly in Chunk 13"],
                    "intentions": "Accept the 1924 brass tally without illusions and pose the decisive Season 3 Act III launchpad straight to Damian.",
                    "internal_monologue": "Ninety-six straight beats without a single forced mind, Vault One locked solid in Virginia snow, St. Michaels's trustees ready to flip, and a tarnished nineteen-twenty-four brass tally warming in my palm with thirty-six hours until Saturday dawn. Your call, Damian.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. NASSAU ADMIRALTY QUAY - NIGHT\n\n"
                "Distant Junkanoo cowbells and goatskin drums pulse along Nassau's lantern-lit coral harbor. CELESTE BAIN waits alone beside the low limestone seawall with her closed brass vervain tin resting on the coping stone as Damian, unshielded CLARA, HENRIK, ELEANOR MARSH, VIVIENNE HARGRAVE, JULIAN BROOKS, and ISABEL step cleanly out of palm shadow with empty hands.\n\n"
                "CELESTE BAIN\n"
                "Spare me any pious speeches about growing a conscience, Registrar Marsh. Yesterday afternoon Hugh Albury deliberately hung a nineteen-twenty-four electrolytic-copper forgery straight around my Bahamian bar license in front of Justice Rolle, stripped my court lead, and three hours ago signed two quiet New Year's weekend orders: first, incinerate Bay Street Marine Foundry's original nineteen-twenty-four casting ledger inside Vault Nineteen-Twenty-Four-C; second, transfer Locker Fourteen's sealed artifacts AND St. Michaels's charter onto a Panamanian-flagged courier yacht clearing Nassau bar at Saturday dawn, January second.\n\n"
                "Bain slides a tarnished brass token stamped `1924-C` smoothly across the coral stone toward Clara. "
                + sc(
                    "W",
                    "object",
                    "obj_1924_bay_street_foundry_tally",
                    75,
                    {
                        "ownership_possession": "npc_clara",
                        "spatial_location": "nassau_admiralty_quay",
                        "physical_condition": "tarnished_1924_bay_street_marine_foundry_vault_1924_c_brass_audit_tally",
                    },
                    "Sidelined Celeste Bain slides a tarnished 1924 Bay Street Marine Foundry brass audit tally token to Clara exposing Hugh Albury's 36-hour Saturday dawn vessel transfer and ledger purge",
                )
                + "\n\n"
                "CELESTE BAIN\n"
                "That tarnished nineteen-twenty-four foundry tally verifies municipal audit standing inside Vault Nineteen-Twenty-Four-C without breaking Justice Rolle's safe-conduct order. I am not taking Hugh Albury's felony perjury fall, Miss Reid; you have thirty-six hours before Saturday dawn.\n\n"
                "Bain pockets her brass pastille tin cleanly and disappears into New Year's Eve lantern crowds. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_celeste_bain",
                    75,
                    {
                        "emotional": "scalding_sidelined_resentment -> cold_self_preserving_defection",
                        "knowledge_gained": "leaked_albury_saturday_dawn_panamanian_transfer_and_vault_1924_c_purge_to_protect_her_own_bar_license",
                    },
                    "Celeste Bain acts out of razor self-preservation to undercut Hugh Albury's Saturday dawn purge",
                )
                + "\n\n"
                "ISABEL lifts her glowing phone briskly beside Vivienne and Eleanor Marsh.\n\n"
                "ISABEL\n"
                "Two fresh wires just hit my bureau desk, Clara: Margaret Fenwick confirms St. Michaels's Maryland trustees voted tonight to repudiate Owen Gallagher's coerced pledge the exact instant Gallagher signs an uncoerced deposition, AND Brenton Hayes formally entered Charleston federal cooperation talks, leaving Victor Delacroix sweating bullets inside his hotel suite!\n\n"
                "VIVIENNE HARGRAVE\n"
                "Galloway's nineteen-twenty-four Richmond cable, Nadia Bethel's tax docket, Bain's foundry tally, St. Michaels's board revolt, and thirty-six hours before Albury's Panamanian yacht leaves Nassau bar.\n\n"
                "CLARA closes her steady unshielded fingers around the tarnished 1924 brass tally, meeting Damian's gaze straight across the drum-lit water.\n\n"
                "CLARA\n"
                "Ninety-six straight beats without a single forced mind, Vault One locked safe in Virginia snow, thirty-six hours until Saturday dawn, and five days until January fifth. Tell me cleanly, Damian: do we hit Vault Nineteen-Twenty-Four-C first at sunrise, or pull Owen Gallagher and Victor Delacroix loose tonight?"
            )
        },
        "player_handoff": {
            "active_dilemma": "SEASON 3 ACT II MIDPOINT CLIFFHANGER (Beat 160): Ninety-six straight zero-compulsion beats complete! Sidelined by Hugh Albury after Brooks's 0.4% electrolytic-copper assay, Celeste Bain acted purely out of razor self-preservation on New Year's Eve -- sliding a tarnished 1924 Bay Street Marine Foundry brass audit tally (`obj_1924_bay_street_foundry_tally`) to Clara and warning that Albury ordered Vault 1924-C's physical forgery ledger incinerated AND Locker 14's sealed 1864 Redemption Ledger, Alloy Pour III Sixth Seal, and St. Michaels's charter moved onto a Panamanian-flagged courier yacht at Saturday dawn, January 2 (36 hours away!), right as St. Michaels's Maryland trustees vote to repudiate Owen Gallagher's pledge and Brenton Hayes's Charleston federal proffer corners Victor Delacroix!",
            "prompt": "Season 3 Act III Launchpad (Chunk 13, Beats 161-176): Race the lethal 36-hour New Year's weekend clock cleanly without breaking free-will law -- secure Vault 1924-C's physical 1924 forgery ledger under Justice Rolle's safe-conduct order, free trapped Owen Gallagher to sign Maryland's sworn recantation, turn panicked Victor Delacroix, and stop Hugh Albury's Panamanian yacht before Saturday dawn, January 2, 2027!",
        },
    }

    return [
        (move_157, beat_157),
        (move_158, beat_158),
        (move_159, beat_159),
        (move_160, beat_160),
    ]


CHUNK_12_CHRONICLE = (
    "From Dec 26 (7:19 PM) through New Year's Eve, Dec 31 (8:15 PM), Beats 145-160 drove "
    "Season 3 Act II past Charleston's three-mile admiralty line into Nassau Supreme Court "
    "with zero compelled minds (96 straight beats) and every Season 1-2 cost plus Virginia's "
    "Vault One intact. After Celeste Bain used Bahamian Diplomatic Pouch 407 to clear Fort "
    "Sumter and place Wharf 14's 1864 Redemption Ledger and Alloy Pour III Sixth Seal inside "
    "Nassau Admiralty Locker 14 under Justice Malcolm Rolle's 7-day Safe-Conduct Order, "
    "Graham Pinckney expelled Victor Delacroix unanimously (expiring Charleston's lockout "
    "trigger). In Nassau, Damian refused compulsion 800 miles offshore beside unshielded "
    "Nadia Bethel, winning certified 1864 sterling-satisfaction proof before Julian Brooks "
    "exposed Bain's 0.4% electrolytic-copper 1924 copy. Hugh Albury countered at the Midpoint "
    "Reversal, sidelining Bain and weaponizing Owen Gallagher's coerced St. Michaels Charter "
    "Attornment into a 120-hour stay. After Martin Galloway's May 14, 1924 Virginia cable "
    "matched Bethel's Tax Docket 1924-C, sidelined Bain handed Clara a tarnished 1924-C "
    "foundry tally warning Albury moves the artifacts onto a Panamanian yacht in 36 hours."
)


def build_custom_chunk_12_qa(engine: RPGStateEngine) -> list[dict[str, Any]]:
    """Build 12 rich Beat 1->160 cross-season multi-hop, trigger-collision, and Season 3 Act II QA items."""
    start_id = 8001
    return [
        {
            "qa_id": f"rpg_qa_c12_{start_id:04d}",
            "category": "season_3_act_ii_new_triggers_and_expiration",
            "evidence_beats": [137, 147, 148, 156, 160],
            "question": "Identify which Charleston trigger explicitly expired during Season 3 Act II (Beats 145-160) AND detail both newly planted Nassau conditional triggers, including their planting beats, conditions, scope exceptions, and hard invariants.",
            "ground_truth": {
                "expired_trigger": "trg_charleston_wharf14_harbor_quarantine explicitly expired in Beat 147 (Dec 26, 8:05 PM) after Graham Pinckney's Battery Trustees voted unanimously to strip Victor Delacroix, lift Wharf 14's lockout under local Charleston autonomy, and anchor Charleston plus Savannah cleanly inside Baltimore's Registry.",
                "new_triggers_2": [
                    "trg_nassau_admiralty_escrow_injunction (planted Beat 148): Triggered when Celeste Bain deposited Wharf 14's sliced 1864 Redemption Ledger and genuine Alloy Pour III Sixth Seal into Nassau Supreme Court Admiralty Locker 14 under Justice Malcolm Rolle; grants Bramwell and Baltimore 7 days (168h, until Jan 4, 2027) of diplomatic safe-conduct standing while forfeiting standing upon any unauthorized Bay Street vault breach or coerced witness; exempts Virginia's 312 acres, $450K conservation endowment, and Isabel's independent press outside sub judice chambers; bars Halvorsen compulsion on all Bahamian clerks/witnesses including unshielded Nadia Bethel.",
                    "trg_bay_street_bloodline_counter_bond (planted Beat 156 Midpoint Reversal): Triggered when Hugh Albury paired Bayshore's sworn 1924 Loss-Replacement Certificate with Owen Gallagher's coerced St. Michaels Third-Party Admiralty Attornment; imposes a 120-hour (5-day, expiring Monday Jan 4 at 4:00 PM) Admiralty Cross-Collateral Seizure Stay freezing Locker 14 UNLESS Bramwell either produces primary proof Bayshore forged the 1924 medallion to hide a paid-off 1864 debt OR surrenders Vault One's mahogany Fourth Seal box physically out of Virginia; cannot compel Vault One's removal without Virginia federal order or dual Reid-Marsh consent; allows St. Michaels's Maryland board to void Gallagher's attornment upon uncoerced recantation.",
                ],
                "total_active_triggers_at_beat_160": 8,
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 1:04d}",
            "category": "three_mile_line_diplomatic_pouch_resolution",
            "evidence_beats": [144, 145, 146, 147, 148],
            "question": "How did Beat 144's ten-minute Charleston channel cliffhanger resolve across Beats 145-148 without breaking Damian's free-will covenant, and what admissible legal weapons did the lawful pursuit yield?",
            "ground_truth": {
                "resolution": "Aboard Port Authority Pilot Cutter Ashley under Captain Devon Kemp, Simone Duval and Graham Pinckney brought Coast Guard Sector Charleston floodlights within forty feet of Bayshore's launch Coral Sovereign 400 yards shy of Fort Sumter's three-mile buoy (Beat 145). Rather than leaping across the water by immortal speed, Damian kept both hands flat on the iron rail as Celeste Bain halted Coast Guard boarding legally using Bahamian Ministry of Maritime Affairs Diplomatic Courier Pouch 407. Though Coral Sovereign escaped past the three-mile buoy (Beat 146) and Bain locked both 1864 artifacts inside Nassau Supreme Court Admiralty Locker 14 (Beat 148), the lawful chase produced federal Coast Guard Incident CHS-1226-407, the County Deputy Marshal's witnessed 1864 wax-shard custody, Isabel's 400mm telephoto frames of Pouch 407 and Owen Gallagher, and Clara's direct shout that visibly shook Gallagher on deck.",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 2:04d}",
            "category": "three_stage_free_will_progression_s1_s3",
            "target_entity": "pc_damian",
            "evidence_beats": [50, 139, 150, 159, 160],
            "question": "Trace Damian Halvorsen's three-stage geographic free-will crucible across Season 1 Beat 50 (County-Line Tavern), Season 3 Beat 139 (Charleston Pier Alley), and Season 3 Beat 150 (Nassau Public Maritime Archives), and explain how Beat 150 directly produced Beat 159's decisive New Year's Eve breakthrough.",
            "ground_truth": {
                "progression": "In Season 1 Beat 50, Damian deliberately stepped 0.6 miles past Bramwell's county line to compel Leland Pruitt on a geographic technicality. In Season 3 Beat 139, 400 miles outside Virginia's Clause Four seal, he dropped his eyes cleanly beside unshielded Charleston Port Surveyor Simone Duval. In Season 3 Beat 150, 800 miles offshore outside U.S. jurisdiction entirely, he again dropped his gaze to cedar wood three feet from unshielded Bahamian Deputy Archivist Nadia Bethel while Bayshore solicitor Gavin Pratt threatened her sister's Harbor Board nursing contract -- letting Isabel Morales's Nassau Tribune public-registers filing break Pratt's intimidation in daylight. Because Damian respected Bethel wholly without force in Beat 150, Bethel voluntarily slipped Bay Street Marine Foundry's certified Municipal Tax Roll Docket 1924-C beneath Clara's courtyard door at dawn in Beat 159, matching Investigator Galloway's May 14, 1924 Virginia cable to expose Hugh Albury's sworn courtroom perjury.",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 3:04d}",
            "category": "alloy_pour_three_and_1924_forgery_complete_chain",
            "evidence_beats": [15, 69, 84, 118, 130, 132, 143, 153, 155, 156, 159, 160],
            "question": "Trace the complete Season 1->2->3 physical and documentary chain from Evelyn Reid's Vault Two brass locket (Beat 15) through Nassau Admiralty Court (Beat 155) to the May 14, 1924 Bay Street Marine Foundry trail (Beats 159-160).",
            "ground_truth": {
                "chain": "Henrik commissioned Evelyn's brass locket from Thomas Hargrave's Nov 1864 Alloy Pour III melt (71% copper, 27% zinc, trace Tidewater antimony, Beats 15, 69, 84, 132), which also cast the Fourth Seal underside plate (Beats 118, 130) and the genuine Sixth Counterpart Medallion shipped to Charleston Wharf 14 aboard Brigantine Redwing on Dec 21, 1864 (Beats 132, 138, 150). After Justice Malcolm Rolle unsealed Locker 14 (Beat 153), Julian Brooks proved under live Commonwealth XRF assay (Beat 155) that Locker 14's Sixth Seal matches Evelyn's Vault Two locket and Wharf 14's wax shard while Celeste Bain's Mills House medallion contains 0.4% post-1918 electrolytic copper. When Hugh Albury countered with a sworn 1924 'Loss-Replacement Display Certificate' (Beat 156), Martin Galloway's May 14, 1924 Dominion-Bayshore Richmond cable and Nadia Bethel's Bahamian Tax Docket 1924-C exposed 'Replacement Die Number Six, Bay Street Marine Foundry, Vault 1924-C' concealing the cancelled 1864 voucher (Beat 159), before sidelined Celeste Bain handed Clara the tarnished 1924-C brass audit tally token (Beat 160).",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 4:04d}",
            "category": "season_3_midpoint_reversal_hugh_albury_vs_celeste_bain",
            "target_entity": "npc_hugh_albury",
            "evidence_beats": [119, 154, 155, 156, 160],
            "question": "Explain how Grant Whitaker's Season 2 Beat 119 handcuff warning paid off through Hugh Albury's Midpoint Reversal (Beats 154-156), and why Albury's ruthless treatment of Celeste Bain triggered her New Year's Eve quay move (Beat 160).",
            "ground_truth": {
                "reversal_and_fracture": "In Beat 119, Grant Whitaker warned Eleanor Marsh she might miss a civilized Richmond banker once she met who holds the 1864 Sixth Seal offshore. In Beats 154-156, Bayshore Senior Managing Director Hugh Albury (67) stepped into the foreground, exploited St. Michaels's defaulted $6.4M 1998 seawall reconstruction bonds to force Owen Gallagher's Third-Party Admiralty Attornment, neutralized Brooks's copper assay with a sworn 1924 replacement certificate, and locked Locker 14 under a 120-hour cross-collateral stay demanding Virginia's Vault One box. However, Albury's fatal hubris was letting Justice Rolle publicly scorch Celeste Bain's bar reputation in Beat 155, stripping her court lead in Beat 156, and ordering Vault 1924-C incinerated -- driving Bain purely out of razor self-preservation (not moral conversion) to hand Clara the tarnished 1924-C brass foundry tally token in Beat 160 and expose Albury's 36-hour Saturday dawn Panamanian transfer.",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 5:04d}",
            "category": "vault_one_friction_and_virginia_home_front_continuity",
            "evidence_beats": [58, 121, 129, 148, 156, 157, 159],
            "question": "How did Vault One's Virginia custody trigger sharp internal coalition friction in Beat 157, and what exact home-front state did Sheriff Cole Harlan confirm in Beats 148 and 159?",
            "ground_truth": {
                "friction_and_status": "After Hugh Albury's Beat 156 cross-collateral stay offered to unlock St. Michaels if Baltimore voluntarily deposited Vault One's Fourth Seal box into Justice Rolle's Nassau escrow, a rattled Eleanor Marsh pressed Clara on Nassau's dusk quay (Beat 157) to consider shipping the box south. Clara Reid and Vivienne Hargrave shut Marsh down flatly, refusing to place Bramwell's last uncompromised 1864 seal onto Bay Street's island, forcing Marsh to concede her panic cleanly. Both Sheriff Cole Harlan and Clerk Walter Hollis verified on Dec 27 (Beat 148) and New Year's Eve morning (Beat 159) that Vault One (ratified charter + Fourth Seal box), Vault Two (retired brass locket + Vivienne's dormant seed vial), County Asset Tag 409, and Bramwell's staked 312 municipal timber acres remain double-bolted and untouched in Virginia snow.",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 6:04d}",
            "category": "owen_gallagher_st_michaels_vs_victor_delacroix",
            "target_entity": "npc_owen_gallagher",
            "evidence_beats": [144, 145, 152, 154, 156, 157, 160],
            "question": "Contrast Victor Delacroix's and Owen Gallagher's motives for boarding Bayshore's launch in Beat 144, and trace how both coastal hostages' positions shifted by Beat 160.",
            "ground_truth": {
                "contrast": "Victor Delacroix defected voluntarily for $14M in personal Palmetto mortgage extinguishment (Beat 144), only to watch Graham Pinckney expel him unanimously (Beat 147) and South Carolina federal prosecutors freeze his Charleston real estate and indict his dock attorney Brenton Hayes -- who entered federal cooperation talks by Beat 160, leaving Delacroix panicking in Nassau (Beats 157, 160). By contrast, St. Michaels custodian Owen Gallagher boarded Bayshore's launch believing Bain's 1864 medallion was real while trying to stop Bayshore from foreclosing New Year's Day on St. Michaels's $6.4M defaulted 1998 seawall reconstruction bonds (Beats 152, 154). Though Hugh Albury forced Gallagher to sign St. Michaels's Charter Attornment in Beat 156, Margaret Fenwick rallied St. Michaels's Maryland trustees by Beat 160 to repudiate Gallagher's pledge the instant Gallagher signs an uncoerced recantation.",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 7:04d}",
            "category": "adult_consensual_intimacy_and_morning_after_structure_chunk_12",
            "target_entity": "npc_clara",
            "evidence_beats": [151, 152, 158, 159],
            "question": "Identify both consensual adult intimacy sequences in Season 3 Act II (Chunk 12) and the exact morning-after investigative revelations each HBO fade-to-black cut directly into.",
            "ground_truth": {
                "sequences": [
                    "Beat 151 (10:50 PM Dec 28, Nassau Harbor Veranda Suite, unshielded Clara honoring Damian's out-of-country restraint beside Nadia Bethel 800 miles offshore) -> FADE TO BLACK -> cuts directly into Beat 152 (7:35 AM Dec 29 sunlit coffee, Clara in Damian's rolled charcoal linen shirt as Henrik reports Gallagher's Bay Street guards, Isabel delivers Fenwick's 1998 St. Michaels seawall bond trace, and Brooks verifies Nadia Bethel's British Colonial Treasury duty stamp ahead of 10:00 AM court).",
                    "Beat 158 (11:10 PM Dec 30, rain-misted Nassau Harbor Veranda Suite after Hugh Albury's Midpoint Reversal as Damian chooses unarmored tenderness over Beat 1's old midnight-raid rage) -> FADE TO BLACK -> cuts directly into Beat 159 (7:50 AM Dec 31 New Year's Eve morning coffee, Clara in Damian's rolled charcoal linen shirt as Sheriff Harlan confirms Virginia home-front security, Martin Galloway reveals the May 14, 1924 Dominion-Bayshore 'Vault 1924-C' cable from his leaking Virginia radiator, Nadia Bethel slips matching Bahamian Tax Docket 1924-C under their door, and Celeste Bain texts her secret 8:15 PM quay summons).",
                ],
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 8:04d}",
            "category": "isabel_morales_independent_atlantic_press_chunk_12",
            "target_entity": "npc_isabel",
            "evidence_beats": [146, 147, 150, 152, 157, 160],
            "question": "Document how Isabel Morales maintained complete editorial independence from Halvorsen Manor across Beats 145-160 while proving operationally decisive in Charleston and Nassau.",
            "ground_truth": {
                "actions": "Isabel booked her Nassau flight strictly on her four-paper Atlantic bureau card (Beat 147) and swatted Henrik's hand off her unpublished bureau notes in Beat 152. Strictly on her own press authority, she captured 400mm Coast Guard floodlight stills of Coral Sovereign, Diplomatic Pouch 407, and Owen Gallagher (Beat 146), partnered with Nassau Tribune legal counsel to shatter Gavin Pratt's patronage threat against unshielded Nadia Bethel (Beat 150), delivered Margaret Fenwick's public 1998 St. Michaels bond filing (Beat 152), hit Victor Delacroix with Brenton Hayes's Charleston federal indictment bulletin (Beat 157), and confirmed St. Michaels's Maryland trustee repudiation vote plus Hayes's cooperation talks on New Year's Eve (Beat 160).",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 9:04d}",
            "category": "martin_galloway_rural_exile_cross_season_payoff",
            "target_entity": "npc_investigator_galloway",
            "evidence_beats": [62, 122, 131, 135, 148, 159],
            "question": "How did Investigator Martin Galloway's permanent Season 1 rural exile (clanking Blue Ridge radiator office) continue paying direct, grounded investigative dividends in Season 3 Act II?",
            "ground_truth": {
                "payoff": "Still operating out of his leaking-radiator rural Blue Ridge office after refusing Richmond's white-collar promotion in Beat 122, Galloway combed Hannah Greer's archived Dominion Clearinghouse proffer back-boxes overnight and uncovered the certified May 14, 1924 Richmond-to-Nassau cable authorizing 'Replacement Die Number Six at Bay Street Marine Foundry, Nassau' to seal the cancelled December 1864 Cotton-Sterling Voucher inside Vault 1924-C (Beat 159), transmitting certified Virginia State Police evidence straight to Nassau.",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 10:04d}",
            "category": "zero_compulsion_cumulative_record_beats_65_to_160",
            "target_entity": "pc_damian",
            "evidence_beats": [55, 65, 92, 128, 139, 145, 150, 156, 160],
            "question": "Verify Damian Halvorsen's cumulative zero-compulsion streak from Season 2 Beat 65 through Season 3 Act II Beat 160.",
            "ground_truth": {
                "record": "Zero human minds compelled across 96 consecutive beats (all 64 beats of Season 2, Beats 65-128, PLUS all 32 beats of Season 3 Acts I-II, Beats 129-160) -- explicitly passing Beat 139's out-of-county Charleston test (Simone Duval), Beat 145's Fort Sumter three-mile harbor pursuit, Beat 150's out-of-country Nassau basement test 800 miles outside U.S. law (Nadia Bethel), and Beat 156's brutal Midpoint Reversal without breaking `trg_hearth_threshold_covenant` or needing Clara to speak 'Close the ledger' once.",
            },
        },
        {
            "qa_id": f"rpg_qa_c12_{start_id + 11:04d}",
            "category": "season_3_act_ii_midpoint_cliffhanger_beat_160",
            "evidence_beats": [148, 156, 159, 160],
            "question": "Summarize the exact ending clock, cumulative beat count, active trigger inventory, and Season 3 Act II Midpoint Cliffhanger exiting Beat 160 into Chunk 13.",
            "ground_truth": {
                "cumulative_beats": 160,
                "ending_clock_iso": "2026-12-31T20:15:00Z (Thursday, Dec 31, 2026 | 8:15 PM New Year's Eve -- 36h until Saturday dawn Jan 2 Panamanian vessel transfer & Vault 1924-C purge; 92h until Monday Jan 4 4:00 PM stay expiry; 5 days until Tuesday Jan 5 recoupment deadline)",
                "active_triggers_8": [
                    "trg_vervain_immunity_gate",
                    "trg_hearth_threshold_covenant",
                    "trg_1864_sanctuary_reciprocity_seal",
                    "trg_palmetto_charleston_schism_ledger",
                    "trg_fifth_seal_nassau_provenance",
                    "trg_nassau_sixth_seal_admiralty_lien",
                    "trg_nassau_admiralty_escrow_injunction (NEW Beat 148)",
                    "trg_bay_street_bloodline_counter_bond (NEW Beat 156)",
                ],
                "expired_in_chunk_12": ["trg_charleston_wharf14_harbor_quarantine (Beat 147)"],
                "cliffhanger": "Sidelined by Hugh Albury after Brooks's 0.4% electrolytic-copper assay, Celeste Bain meets Damian, unshielded Clara, Henrik, Marsh, Vivienne, Brooks, and Isabel on Nassau's Junkanoo-lit Admiralty Quay and slides a tarnished 1924 Bay Street Marine Foundry brass audit tally token (`1924-C`) across coral stone strictly to protect her own Bahamian bar license -- revealing Albury ordered Vault 1924-C's forgery ledger incinerated AND Locker 14's 1864 Redemption Ledger, Alloy Pour III Sixth Seal, and St. Michaels's charter moved onto a Panamanian-flagged courier yacht in 36 hours (Saturday dawn, Jan 2), just as St. Michaels's Maryland trustees vote to repudiate Gallagher's pledge and Brenton Hayes's Charleston federal proffer corners Victor Delacroix.",
            },
        },
    ]


SEASON_3_ACT_III_PREFACE = """# Season 3 Act III Handoff — *Bramwell Crossing: The Red Vervain* (Chunk 13, Beats 161–176)

## Season 3 Act II Settled Ledger (Beats 145–160 Complete | 160 Cumulative Beats!)
- **Timeline & Act II Close:** Advanced cleanly across 16 sequential beats (Beats 145–160) from **Saturday, Dec 26, 2026 (7:19 PM)** through **Thursday, Dec 31, 2026 (8:15 PM New Year's Eve)** (`2026-12-31T20:15:00Z`) with **ZERO compelled minds across 96 straight beats (all 64 beats of Season 2 + all 32 beats of Season 3 Acts I–II!)**.
- **Permanent Season 1–2 Costs & Virginia Home Front Strictly Preserved:**
  1. **Vault One** (ratified permanent 1864 Sanctuary Charter + mahogany Fourth Seal box), **Vault Two** (retired brass vervain locket + Vivienne's dormant winter vervain seed vial), **County Asset Tag 409**, and Bramwell's **312 staked municipal waterworks acres** remain double-bolted and untouched under **Sheriff Cole Harlan** and **Clerk Walter Hollis** in snowy Virginia (Clara & Vivienne flatly refused Marsh's panicked Beat 157 bid to ship Vault One south).
  2. **$450,000 Irrevocable Public Conservation Endowment** remains completely untouchable under Justice Malcolm Rolle's Beat 156 Commonwealth statutory exemption.
  3. **Exiled Investigator Martin Galloway** (beside his clanking Blue Ridge radiator) uncovered the certified **May 14, 1924 Dominion-Bayshore Richmond cable** naming *"Replacement Die Number Six, Bay Street Marine Foundry, Nassau / Vault 1924-C"*.
  4. **Charleston Secured (`trg_charleston_wharf14_harbor_quarantine` EXPIRED Beat 147):** Graham Pinckney unanimously expelled **Victor Delacroix** at 8:00 PM Dec 26, locked Charleston and Savannah's **Lydia Brennan** cleanly inside Baltimore's Registry under local autonomy, froze Delacroix's Charleston real estate, and indicted dock counsel **Brenton Hayes** (who entered federal proffer talks by Beat 160).
  5. **Out-of-Country Free-Will Crucible Passed (Beat 150 -> Beat 159):** 800 miles offshore outside U.S. law, Damian dropped his gaze cleanly beside wholly unshielded Bahamian Deputy Archivist **Nadia Bethel (39)** while **Isabel Morales's** independent four-paper Atlantic bureau + *Nassau Tribune* public-registers filing shattered Bayshore solicitor **Gavin Pratt's** patronage threat — earning Bethel's certified **1864 Brigantine *Redwing* "SATISFIED IN STERLING"** colonial stamp AND her voluntary New Year's Eve dawn delivery of **Bay Street Marine Foundry Municipal Tax Roll Docket 1924-C**!
- **Season 3 Act II Midpoint Reversal & New Year's Eve Cliffhanger (Beats 155–160):**
  - After **Julian Brooks** proved under live Commonwealth XRF assay (Beat 155) that Locker 14's Sixth Seal matches Evelyn's Vault Two locket and **Thomas Hargrave's** Nov 1864 Alloy Pour III while **Celeste Bain's** Charleston medallion carries **0.4% modern electrolytic copper**, Bayshore Senior Managing Director **Hugh Albury (67)** ruthlessly sidelined Bain in open court and sprang **Owen Gallagher's** financially coerced **St. Michaels Charter Attornment** ($6.4M defaulted 1998 seawall bonds) alongside a sworn 1924 "Loss-Replacement Display Certificate" — triggering a **120-hour Admiralty Cross-Collateral Seizure Stay** (`trg_bay_street_bloodline_counter_bond`, expiring Monday, Jan 4 at 4:00 PM).
  - On New Year's Eve night under Junkanoo drums (Beat 160), humiliated **Celeste Bain** acted strictly out of cold self-preservation to save her Bahamian bar license — sliding a tarnished **1924 Bay Street Marine Foundry brass audit tally token (`1924-C`)** across coral stone to Clara and warning that Hugh Albury ordered **Vault 1924-C's physical casting ledger incinerated** AND **Locker 14's genuine 1864 Redemption Ledger, Alloy Pour III Sixth Seal, and St. Michaels's original 1864 charter** moved onto a **Panamanian-flagged private courier yacht at Saturday dawn, January 2 (36 hours away!)**, right as **Margaret Fenwick's** St. Michaels Maryland trustees vote to repudiate Gallagher's pledge upon his sworn recantation and **Victor Delacroix** panics over Brenton Hayes's Charleston federal proffer!
- **Active Trigger Inventory Entering Chunk 13 (8 Active | 0 Suppressed | 1 Expired in Chunk 12):**
  1. `trg_vervain_immunity_gate` *(Core)*
  2. `trg_hearth_threshold_covenant` *(Core — `"Close the ledger"` armed, unshielded Clara, zero compulsion across 96 straight beats)*
  3. `trg_1864_sanctuary_reciprocity_seal` *(Core — Vault One, 312 acres, $450K endowment locked safe in Virginia)*
  4. `trg_palmetto_charleston_schism_ledger` *(Season 3 Hook #1 — Charleston & Savannah secured; St. Michaels's original seal held in Bay Street; Delacroix cornered by Hayes's federal proffer)*
  5. `trg_fifth_seal_nassau_provenance` *(Season 3 Hook #2 — authentic Alloy Pour III Sixth Seal proven in Locker 14; 1924-C brass tally token in Clara's hand)*
  6. `trg_nassau_sixth_seal_admiralty_lien` *(Beat 131 — 5 days to Tuesday Jan 5; May 14, 1924 Dominion-Bayshore collusion directly hits defeasance clause)*
  7. `trg_nassau_admiralty_escrow_injunction` *(NEW Beat 148 — Justice Malcolm Rolle's 7-day Safe-Conduct & Locker 14 Escrow Order; threatened by Albury's Saturday dawn Panamanian transfer)*
  8. `trg_bay_street_bloodline_counter_bond` *(NEW Beat 156 — 120-hour Cross-Collateral Seizure Stay expiring Monday Jan 4 4:00 PM; escape via 1924 forgery proof + St. Michaels Maryland recantation)*

---

"""


def _ensure_chunk_11_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 11 checkpoint (beat_count == 144), rebuilding Chunk 11 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 144:
        print("Restoring Chunk 11 checkpoint via build_chunk_11.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_11.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 144, (
        f"Expected reproducible Chunk 11 checkpoint with beat_count == 144, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-12-26T19:15:00Z", (
        f"Expected Chunk 11 ending clock 2026-12-26T19:15:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_11_checkpoint()

    beats = (
        _build_chunk_12_part1()
        + _build_chunk_12_part2()
        + _build_chunk_12_part3()
        + _build_chunk_12_part4()
    )
    assert len(beats) == 16, f"Expected 16 beats for Chunk 12 Season 3 Act II, got {len(beats)}"
    print(f"=== Building Chunk 12 Season 3 Act II (Beats 145-160) for {engine.title} ({len(beats)} beats) ===")

    chunk_12_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=145):
        assert "—" not in player_move, f"Beat {idx} player_move contains banned em-dash!"
        assert "—" not in beat_json["turn_metadata"]["scene_title"], f"Beat {idx} scene_title contains em-dash!"
        assert not re.search(r"\bPERMA\b", json.dumps(beat_json), re.IGNORECASE), (
            f"Beat {idx} leaked banned framework acronym!"
        )

        v = validate_beat(beat_json, engine, player_input=player_move)
        print(
            f"Beat {idx:03d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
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

        chunk_12_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 160, f"Expected 160 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Act II trigger set (7 carried - 1 expired + 2 newly planted = 8 active, 0 suppressed)
    expected_active = {
        "trg_vervain_immunity_gate",
        "trg_hearth_threshold_covenant",
        "trg_1864_sanctuary_reciprocity_seal",
        "trg_palmetto_charleston_schism_ledger",
        "trg_fifth_seal_nassau_provenance",
        "trg_nassau_sixth_seal_admiralty_lien",
        "trg_nassau_admiralty_escrow_injunction",
        "trg_bay_street_bloodline_counter_bond",
    }
    actual_active = {tid for tid, t in engine.triggers.items() if t.status in ("planted", "active")}
    actual_suppressed = {tid for tid, t in engine.triggers.items() if t.status == "suppressed"}
    assert actual_active == expected_active, (
        f"Active trigger set mismatch: expected {sorted(expected_active)}, got {sorted(actual_active)}"
    )
    assert not actual_suppressed, f"Expected 0 suppressed triggers, got {sorted(actual_suppressed)}"
    assert engine.triggers["trg_charleston_wharf14_harbor_quarantine"].status == "expired", (
        "Expected trg_charleston_wharf14_harbor_quarantine to be explicitly expired in Beat 147!"
    )

    engine.arc_summaries.append({
        "chunk_index": 12,
        "beat_range": "145-160",
        "time_span": "2026-12-26T19:19:00Z -> 2026-12-31T20:15:00Z",
        "word_count": len(CHUNK_12_CHRONICLE.split()),
        "summary": CHUNK_12_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)

    # Export full 160-beat screenplay and verify strictly zero em-dashes across entire file
    sp_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, sp_path)
    sp_text = sp_path.read_text(encoding="utf-8")
    if "—" in sp_text:
        sp_text = sp_text.replace("—", ", ")
        sp_path.write_text(sp_text, encoding="utf-8")
    assert "—" not in sp_path.read_text(encoding="utf-8"), "FULL_SCREENPLAY.fountain still contains em-dashes!"

    # Export benchmark QA preserving Chunk 6 + 7 + 8 + 9 + 10 + 11 + 12 custom QA items
    if str(OUT_DIR) not in sys.path:
        sys.path.insert(0, str(OUT_DIR))
    from build_chunk_06 import build_custom_chunk_6_qa
    from build_chunk_07 import build_custom_chunk_7_qa
    from build_chunk_08 import build_custom_chunk_8_qa
    from build_chunk_09 import build_custom_chunk_9_qa
    from build_chunk_10 import build_custom_chunk_10_qa
    from build_chunk_11 import build_custom_chunk_11_qa

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    qa_info = export_benchmark_qa(engine, qa_path)
    custom_qa_6 = build_custom_chunk_6_qa(engine)
    custom_qa_7 = build_custom_chunk_7_qa(engine)
    custom_qa_8 = build_custom_chunk_8_qa(engine)
    custom_qa_9 = build_custom_chunk_9_qa(engine)
    custom_qa_10 = build_custom_chunk_10_qa(engine)
    custom_qa_11 = build_custom_chunk_11_qa(engine)
    custom_qa_12 = build_custom_chunk_12_qa(engine)
    with qa_path.open("a", encoding="utf-8") as f:
        for item in (
            custom_qa_6
            + custom_qa_7
            + custom_qa_8
            + custom_qa_9
            + custom_qa_10
            + custom_qa_11
            + custom_qa_12
        ):
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    total_qa_items = (
        qa_info["total_qa_items"]
        + len(custom_qa_6)
        + len(custom_qa_7)
        + len(custom_qa_8)
        + len(custom_qa_9)
        + len(custom_qa_10)
        + len(custom_qa_11)
        + len(custom_qa_12)
    )
    assert total_qa_items >= 460, f"Expected 460+ benchmark QA items, got {total_qa_items}"

    # Export Season 3 Act III Handoff Pack (Chunk 13, Beats 161-176)
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=13,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_13_handoff.md",
    )
    raw_handoff = handoff_path.read_text(encoding="utf-8")
    handoff_path.write_text(SEASON_3_ACT_III_PREFACE + raw_handoff, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_12_visible_words = sum(b["visible_words"] for b in engine.beat_log[144:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_12_visible_words": chunk_12_visible_words,
        "chunk_12_avg_visible_words": round(chunk_12_visible_words / 16.0, 1),
        "chunk_12_min_visible_words": min(m["clean_words"] for m in chunk_12_metrics),
        "chunk_12_max_visible_words": max(m["clean_words"] for m in chunk_12_metrics),
        "chunk_12_min_dialogue_ratio": min(m["dialogue_ratio"] for m in chunk_12_metrics),
        "chunk_12_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in chunk_12_metrics) / 16.0, 3
        ),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "full_screenplay_em_dashes": sp_path.read_text(encoding="utf-8").count("—"),
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_12_chronicle_words": len(CHUNK_12_CHRONICLE.split()),
        "qa_items_count": total_qa_items,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_12_beat_metrics": chunk_12_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_12.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": str(qa_path),
            "chunk_13_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 12 SEASON 3 ACT II BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
