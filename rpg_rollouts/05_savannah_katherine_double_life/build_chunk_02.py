#!/usr/bin/env python3
"""Build, validate, fold, and export Chunk 2 (Beats 9-16) of:
Magnolia Vault: The Velvet Alibi (05_savannah_katherine_double_life).

Resumes deterministically from the verified Chunk 1 checkpoint (beat_count == 8) via
RPGStateEngine.load_checkpoint(OUT_DIR), validates every beat with 0 errors and 0 warnings,
saves cumulative world_state.json and beats.jsonl (16 beats), and exports
FULL_SCREENPLAY.fountain, benchmark_qa.jsonl, and chunk_03_handoff.md.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

OUT_DIR = Path(__file__).resolve().parent
STORYTREE_ROOT = OUT_DIR.parents[1]

if str(STORYTREE_ROOT) not in sys.path:
    sys.path.insert(0, str(STORYTREE_ROOT))

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat


def sc(
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    *,
    trigger_id: str | None = None,
    targets: list[str] | None = None,
) -> str:
    """Emit a guaranteed-valid inline state_change JSON string for screenplay_beat.script."""
    payload: dict[str, Any] = {
        "layer": layer,
        "entity_type": entity_type,
        "entity_id": entity_id,
        "magnitude": magnitude,
        "changes": changes,
        "cause": cause,
    }
    if trigger_id is not None:
        payload["trigger_id"] = trigger_id
    if targets is not None:
        payload["targets"] = targets
    return json.dumps({"state_change": payload}, ensure_ascii=False)


def build_chunk_2_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return 8 sequential (player_move, beat_json) tuples for Chunk 2 (Beats 9-16)."""

    # =========================================================================
    # BEAT 9: Consecrated Parlor - Charleston Truth & Marcel's Dual-Trigger Collision
    # =========================================================================
    move_9 = (
        "Instead of feeding Helena another velvet evasion, I hold her unblinking stare across the candlelight "
        "and tell her the ugly truth flatly: in Charleston in 1986 I framed a corrupt port broker behind a staged "
        "warehouse fire so Celeste's people would stamp me dead, and I let Gabriel think I burned rather than risk "
        "handing him my leverage. Then I push the 1790 silver coin back toward Celeste's glove without flinching "
        "and remind her that inside consecrated walls threats against mortal mortgages buy her nothing unless she "
        "actually knows which ledger holds the seal."
    )

    beat_9_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SATURDAY, 6:32 PM)\n\n"
        "Rain hammers the shutters. Helena sets her porcelain teacup down without a clink, studying Katarina "
        "like a canvas under ultraviolet glass. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "shaken_penetrating -> grim_clear_eyed",
                "knowledge_gained": "katarina_staged_1986_charleston_fire_framing_corrupt_broker_and_faked_death",
            },
            "Katarina chose blunt honesty about Charleston 1986 instead of spinning another alibi",
        )
        + "\n\nHELENA\n"
        "Nineteen eighty-six. Forty years before my twenty-sixth birthday, and you do not have a single silver hair "
        "at your temples. Fine. We are clearly done pretending you are a cousin from Prague with good moisturizer.\n"
        "You let Gabriel grieve a warehouse fire because trusting him cost too much, and now you expect me to trust "
        "you with my studio lease before dawn. At least you finally stopped lying to my face.\n\n"
        "Gabriel exhales slowly behind Helena's chair, fingers lifting off the carved mahogany rail. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "braced_alert -> jarred_respectful",
                "social_relational": "testing_katarina -> grudging_solidarity_earned_by_honesty",
            },
            "Witnessed Katarina confess Charleston 1986 openly in front of Helena instead of hiding",
        )
        + "\n\nGABRIEL\n"
        "Forty years I walked past that burned pier wondering if I had missed a note, Katarina. Funny how hearing "
        "the rotten truth out loud hurts less than your polite versions.\n\n"
        "Celeste taps the tarnished 1790 silver coin once with a gloved knuckle, entirely unmoved.\n\n"
        "CELESTE\n"
        "How touching. A confession over bitter tea. Unfortunately, sentiment does not unlock Savannah's customs "
        "ledgers or pause my attorneys at Oglethorpe Square. Speaking of River Street customs manifests and that "
        "1790 brass seal, this folded Charleston receipt beside your teapot smells distinctly like Bay Street ink.\n\n"
        "The frosted conservatory door bursts inward against the wainscoting. Marcel strides onto the rug, coat "
        "collar damp with fern mist, pointing straight at Celeste's glove. "
        + sc(
            "W",
            "person_or_agent",
            "npc_marcel",
            25,
            {"location": "forsyth_parlor"},
            "Marcel burst out of the conservatory after hearing his Bay Street mortgage threatened",
        )
        + "\n\nMARCEL\n"
        "My late sister's name is on that Bay Street deed, lady! You think you can walk into my cellar asking for "
        "Katarina and then file a dawn lien on my mortgage? Hold on. My real brass ledger stays locked in the "
        "back safe for River Street customs, strictly good business, here is the Charleston shipping receipt, "
        "no, wait, why did I just say that?! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_silver_bell_alibi",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "collided_with_proxy_switch_and_snapped_mid_sentence",
            },
            "Celeste named River Street customs manifests and the 1790 brass seal as Marcel entered",
            trigger_id="trg_marcel_silver_bell_alibi",
            targets=["npc_marcel"],
        )
        + "\n\nMarcel grabs the back of a walnut chair, staring wildly between Celeste and Helena's sapphire brooch.\n\n"
        "MARCEL\n"
        "Helena, your pin is right there on your collar and my tongue keeps trying to hand this woman fake "
        "Charleston papers while telling her to visit your studio! What is wrong with my mouth?! "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_proxy_switch",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "dual_compulsion_collision_exposed_before_celeste",
            },
            "Marcel's River Street proxy script collided head-on with his brooch guilt and Charleston forgery",
            trigger_id="trg_marcel_proxy_switch",
            targets=["npc_marcel"],
        )
        + "\n\nGABRIEL\n"
        "Marcel, stop talking and look at me. Claire. Remember Claire's laugh on the porch. Let the script drop.\n\n"
        "Marcel slumps onto the walnut chair, blinking hard as the rehearsed polish drains out of his shoulders. "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "emotional": "guilt_fractured_shaken -> raw_horrified_clarity",
                "psychological_defense": "compulsion_collision_frozen_by_claire_exception",
            },
            "Gabriel spoke Claire's name, freezing trg_marcel_silver_bell_alibi mid-collision",
        )
        + "\n\nCeleste rises smoothly, pocketing her 1790 silver coin and hooking the ivory parasol over her wrist.\n\n"
        "CELESTE\n"
        "Stacked leashes snapping in stereo. Sloppy work, Katarina. I leave you to clean up your antique dealer.\n"
        "Midnight for the genuine 1790 brass seal at River Street. Miss it, and at six forty-five Sunday morning "
        "Arthur Pendelton stamps both foreclosures at Oglethorpe Square before the coffee boils. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            50,
            {
                "activation_status": "active -> firing",
                "intensity_level": "30.53h_of_48h_celeste_named_pendelton_oglethorpe_dawn_filing",
            },
            "Celeste departed the parlor locking midnight seal deadline and 6:45 AM Oglethorpe foreclosure",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + "\n\nShe glides across the consecrated sill and pulls the heavy oak door shut behind her."
    )

    beat_9 = {
        "turn_metadata": {
            "beat_id": 9,
            "scene_title": "Two Scripts Breaking at Once",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-07T18:32:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 6:32 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances monotonically +2 minutes from Beat 8 (18:30 -> 18:32 UTC, Saturday Nov 7, 2026); 5h 28m to midnight seal deadline, 17h 28m to Sunday noon harbor lock.",
            "why_cut_here": "Cuts the instant Celeste closes the consecrated door after witnessing Marcel's stacked compulsions collide and dropping the concrete name of her dawn foreclosure attorney (Arthur Pendelton at Oglethorpe Square).",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants to fracture Katarina's parlor alliance using Charleston 1986; Katarina wants to hold Helena's trust while forcing Celeste to show her legal hand.",
                    "what_if_they_fail": "Helena walks away, Marcel's mind fractures permanently, or dawn foreclosures wipe out both mortals' livelihoods.",
                    "why_now": "Marcel overheard his mortgage threatened and walked straight into Celeste naming the 1790 brass seal and River Street customs.",
                },
                "value_charge_flip": "secrecy: + -> shattered; legal_target_clarity: - -> + (Pendelton named)",
                "active_opposition_and_clock": "Celeste's 48h clock at 30.53h/48h; midnight seal deadline in 5h 28m; Arthur Pendelton's 6:45 AM Sunday foreclosure filing in 12h 13m.",
                "someone_behaves_badly": "Marcel bursts straight through the conservatory door defying Gabriel's order to stay hidden, exposing both of Katarina's stacked compulsions in front of Celeste.",
            },
            "core_problem": "IS: Katarina's blunt honesty holds Helena and Gabriel, yet her stacked compulsions on Marcel detonate publicly in front of Celeste; SHOULD: Katarina wants total surgical control without collateral wreckage.",
            "pressure_and_dilemma": "Katarina now knows Celeste's mortal attorney's name and office, but Marcel is sitting shaken in her parlor realizing someone wired his mouth against his will.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "firing",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Collided directly with trg_marcel_silver_bell_alibi as Marcel faced Celeste, Helena's sapphire brooch, and the River Street customs phrase simultaneously.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "blocked_by_exception",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Fired mid-sentence on Celeste naming '1790 brass seal' and 'River Street customs manifests', then froze instantly when Gabriel invoked Marcel's late sister 'Claire'.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "30.53h/48h elapsed. Celeste respected the consecrated parlor truce, exited cleanly, and locked her 6:45 AM Sunday foreclosure appointment with Arthur Pendelton.",
                },
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "active_latent",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Next 6-hour itch approaches midnight while Raymond struggles with the silver-coin dread breach back at River Street Hotel.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina confessed framing a corrupt broker in Charleston 1986 to stage her own death",
                        "Celeste's foreclosure attorney is Arthur Pendelton at Oglethorpe Square filing at 6:45 AM Sunday",
                        "Marcel heard his own two stacked compulsions collide before Gabriel spoke 'Claire' to freeze the script",
                    ],
                    "falsely_believes": ["Katarina still holds the 1790 brass seal tucked in a private Savannah vault"],
                    "hides": ["Relief that Katarina finally told an ugly truth without ornament"],
                    "must_not_know": ["Helena already noticed an anomalous brass plate inside a frame backing at her Bull Street studio"],
                    "nested_tom": ["Gabriel sees Helena recalculating Katarina's impossible age in real time"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina was an adult in 1986 and has not aged a day since",
                        "Marcel's mind was literally overwritten by two clashing scripts until Gabriel said 'Claire'",
                        "Arthur Pendelton at Oglethorpe Square plans to file liens on her studio and Marcel's cellar at 6:45 AM Sunday",
                    ],
                    "falsely_believes": ["Katarina and Celeste are part of an ancient immortal blood-feud over a single lost stamp"],
                    "hides": ["The realization that a 1790 frame backing sitting on her Bull Street bench matches Celeste's crimson wax disc"],
                    "must_not_know": ["That her evening vervain tisane is the exact chemical reason Katarina could not compel her"],
                    "nested_tom": ["Helena knows Katarina expects her to bolt now that the supernatural mask slipped"],
                },
                "npc_marcel": {
                    "knows": [
                        "His own tongue recited forged Charleston paperwork against his conscious will",
                        "Arthur Pendelton at Oglethorpe Square is moving on his Bay Street mortgage at 6:45 AM Sunday",
                    ],
                    "falsely_believes": ["Gabriel used a memory cue to snap him out of an elite syndicate hypnosis drug"],
                    "hides": ["Deep humiliation at nearly betraying Helena twice without realizing it"],
                    "must_not_know": ["Vampires drink blood or live centuries"],
                    "nested_tom": ["Marcel suspects Katarina planted the script in his head during her cellar visits"],
                },
                "npc_celeste": {
                    "knows": [
                        "Katarina stacked two clumsy compulsions on Marcel that broke on 'Claire'",
                        "Helena stood her ground even after hearing Charleston 1986",
                        "She deliberately dropped Arthur Pendelton's name to bait Katarina into moving tonight",
                    ],
                    "falsely_believes": ["Katarina will either surrender the seal by midnight or leave an opening at Oglethorpe Square"],
                    "hides": ["She already arranged a contingency check on Pendelton's loyalty at Sunday dawn"],
                    "must_not_know": ["The real 1790 brass seal is hidden inside Helena's Bull Street studio"],
                    "nested_tom": ["Celeste anticipates Katarina will try to compel Pendelton before sunrise"],
                },
                "npc_raymond_cleary": {
                    "knows": ["Celeste's dockside couriers are shifting to Bay Street surveillance tonight"],
                    "falsely_believes": ["He can quiet his creeping urge to copy the midnight dispatch by taking a late walk in the rain"],
                    "hides": ["He already folded a carbon sheet of the evening Bay Street courier roster into his raincoat"],
                    "must_not_know": ["Celeste just named Arthur Pendelton inside the Forsyth parlor"],
                },
            },
            "cause_and_effect": "Katarina answers Helena honestly about Charleston 1986 and challenges Celeste -> Because Marcel bursts from the conservatory just as Celeste names River Street customs, both of Marcel's compulsions collide publicly -> Celeste exits holding leverage and naming Arthur Pendelton's 6:45 AM Oglethorpe filing as the new target.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Scream in disbelief that vampires are impossible and run out into the rain.",
                    "original_chosen_reaction": "Do the arithmetic on 1986 instantly, drop the Prague-cousin fiction with dry sarcasm, and credit Katarina for finally telling one ugly truth.",
                    "new_light_reframe": "Establishes Helena as an analytical equal whose craft trains her to face rot cleanly rather than flinch.",
                    "voice_fingerprint_check": "Dry restorer precision, arithmetic pragmatism, zero melodrama.",
                },
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Rage at losing her parlor gambit and vow bloody vengeance.",
                    "original_chosen_reaction": "Critique Katarina's stacked compulsions like a professor grading sloppy craft, pocket her coin, and drop Pendelton's exact name and hour as a calculated bait.",
                    "new_light_reframe": "Proves Celeste is two moves ahead even while exiting politely.",
                    "voice_fingerprint_check": "Cool institutional condescension, crisp timelines, effortless poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare discomfort at having her real past exposed without an immediate velvet mask to hide behind.",
                    "whole_life_pressure": "Five hours and twenty-eight minutes remain before Celeste's midnight seal ultimatum expires.",
                    "sensory_perceptions": {
                        "sight": "Marcel gripping the walnut chair back while the consecrated oak door settles shut.",
                        "hearing": "Rain drumming hard against the shutters and Marcel's unsteady breathing.",
                        "touch_and_kinesthetics": "Warmth from the parlor candles along her wrists.",
                        "smell": "Wet fern mist from the conservatory, vervain steam, and fading French iris perfume.",
                        "taste": "Dry metallic edge of adrenaline.",
                    },
                    "triggered_memories": ["Watching Charleston harbor smoke curl above the cypress trees in 1986 while boarding a coastal launch alone."],
                    "emotions": {
                        "surface_emotion": "composed_unflinching_focus",
                        "hidden_underlying_emotion": "quiet_shock_that_honesty_held_the_room_better_than_a_lie",
                    },
                    "needs": ["Decide whether to free Marcel's mind or keep the leash", "Counter Celeste's Oglethorpe attorney before dawn"],
                    "intentions": "Await player move on Marcel, the 1919 letter, and Arthur Pendelton.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's trained detachment keeps panic at bay even as her mind connects 1986 to impossible longevity.",
                    "whole_life_pressure": "Her quarterly studio liability insurance auto-debits Monday and a foreclosure freeze would bounce her business account.",
                    "sensory_perceptions": {
                        "sight": "Marcel slumped in the walnut chair and the yellowed 1919 envelope sitting beside her teacup.",
                        "hearing": "The latch clicking shut behind Celeste's coat.",
                        "touch_and_kinesthetics": "The sapphire brooch heavy against her collar bone.",
                        "smell": "Steeped vervain, beeswax, and damp wool.",
                        "taste": "Clean bitterness of the herbal tea.",
                    },
                    "triggered_memories": ["Scraping yellowed shellac off an 1790 portrait frame three nights ago and hitting cold stamped brass underneath."],
                    "emotions": {
                        "surface_emotion": "sharp_unsentimental_scrutiny",
                        "hidden_underlying_emotion": "protective_fury_for_marcel_and_dawning_realization_about_her_bench",
                    },
                    "needs": ["Get Marcel's head completely clear", "Read the 1919 letter before revealing what is on her Bull Street bench"],
                    "intentions": "Demand Katarina untangle Marcel's mind first before sharing any clue about the seal.",
                    "internal_monologue": "Nineteen eighty-six, and she looks twenty-six. Fine, whatever they are, she just broke Marcel's tongue in front of me. Untie him first, Katarina, and then maybe I tell you what I scraped out of that 1790 frame backing.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing Katarina own Charleston without excuses melts a sliver of ice he has carried forty years.",
                    "whole_life_pressure": "Knows Arthur Pendelton's firm from Savannah estate auctions and remembers Pendelton is fiercely proud of his daughter's Emory scholarship.",
                    "sensory_perceptions": {
                        "sight": "Candlelight glinting off the brass conservatory latch Marcel left swinging.",
                        "hearing": "Celeste's measured footsteps fading down the front limestone steps.",
                        "touch_and_kinesthetics": "Warmth returning to his knuckles after releasing the chair rail.",
                        "smell": "Rainwater, vervain, and old paper.",
                        "taste": "Dry cedar air.",
                    },
                    "triggered_memories": ["Arthur Pendelton bidding stubbornly on a Georgian law volume last winter to fund his daughter's Atlanta tuition."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_calm",
                        "hidden_underlying_emotion": "wary_hope_that_katarina_might_actually_unbind_marcel",
                    },
                    "needs": ["Keep Marcel safe from further mental strain", "Brief Katarina on Pendelton before she makes a move"],
                    "intentions": "Wait to see whether Katarina voluntarily releases Marcel's proxy compulsion now that the mask is down.",
                    "internal_monologue": "She told the truth about Charleston. First time in a century she didn't reach for velvet to cover an ugly scar. Now let us see if she can unclip Marcel's leash without being forced.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Claire's name halted trg_marcel_silver_bell_alibi, leaving raw nausea and fierce pride colliding in his chest.",
                    "whole_life_pressure": "His Bay Street shop lights are still on and the back alley lock sticks when the rain swells the wood.",
                    "sensory_perceptions": {
                        "sight": "Two identical faces looking down at him in candlelight.",
                        "hearing": "His own ringing ears after hearing words spill out of his mouth unbidden.",
                        "touch_and_kinesthetics": "Damp wool sleeves clinging to his forearms.",
                        "smell": "Potted conservatory ferns and hot candle wax.",
                        "taste": "Sour copper bile.",
                    },
                    "triggered_memories": ["Claire handing him the Bay Street ledger keys the week before she died, telling him never to sell the basement."],
                    "emotions": {
                        "surface_emotion": "shaken_defiant_anger",
                        "hidden_underlying_emotion": "terror_of_losing_control_of_his_own_mind",
                    },
                    "needs": ["Clear the fog out of his head completely", "Save Claire's cellar deed from Pendelton"],
                    "intentions": "Demand straight answers from Katarina before stepping foot back on Bay Street.",
                    "internal_monologue": "My mouth moved on its own like a rigged player piano. I do not care who this twin is or what syndicate she belongs to, she is getting out of my head right now.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Centuries of strategic discipline turn every partial setback into a deeper trap.",
                    "whole_life_pressure": "Must confirm her midnight tugboat barricade with the River Street port captain before 9 PM.",
                    "sensory_perceptions": {
                        "sight": "Wet Forsyth Square lamps haloed in November drizzle.",
                        "hearing": "Rain pattering cleanly on her stretched silk parasol.",
                        "touch_and_kinesthetics": "Cool tarnished silver coin warming inside her leather glove.",
                        "smell": "Wet live-oak bark and river salt.",
                        "taste": "Clean coastal mist.",
                    },
                    "triggered_memories": ["Buying a magistrate's debt in Marseille in 1794 right after Katarina thought she had bribed him."],
                    "emotions": {
                        "surface_emotion": "amused_unhurried_dominance",
                        "hidden_underlying_emotion": "sharp_curiosity_about_why_helena_did_not_flinch",
                    },
                    "needs": ["Set her dawn cashier's check trap for Arthur Pendelton", "Have couriers watch Bay Street and Bull Street"],
                    "intentions": "Walk back toward River Street and dispatch two couriers to surveil Marcel's cellar while preparing Pendelton's dawn leverage.",
                    "internal_monologue": "Go ahead and visit Arthur Pendelton tonight, Katarina. Tie one of your clever little knots behind his spectacles. At six forty-five tomorrow morning I will see how neatly it unties.",
                    "offscreen_activity": "Celeste walks calmly down Bull Street under her parasol, phoning her Savannah banker to prepare a dawn cashier's check covering Arthur Pendelton's daughter's Emory bridge loan.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Trapped between silver-coin dread of Celeste and the mounting 6-hour itch of trg_cleary_harbor_bell_loop.",
                    "whole_life_pressure": "His mother's Savannah roofer just texted demanding a three-thousand-dollar deposit by Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Fax thermal paper curling out of the River Street concierge back desk.",
                        "hearing": "Rain beating against the lobby awning.",
                        "touch_and_kinesthetics": "Stiff collar rubbing his neck as he pockets the courier carbon sheet.",
                        "smell": "Hot toner and damp trench wool.",
                        "taste": "Stale peppermint.",
                    },
                    "triggered_memories": ["His mother laying blue tarps across the attic rafters during last October's squall."],
                    "emotions": {
                        "surface_emotion": "rigid_politeness",
                        "hidden_underlying_emotion": "frantic_exhaustion_from_fighting_his_own_impulses",
                    },
                    "needs": ["Figure out why he feels compelled to walk into the rain toward Forsyth and Bull Street"],
                    "intentions": "Slip off the front desk during the dinner lull to deliver the Bay Street surveillance warning.",
                    "internal_monologue": "My roof bill is due Monday, Madame Celeste terrified me with a silver coin, and yet my boots are pulling me out into the rain toward Bull Street. I need somebody to explain what happened to my head.",
                    "offscreen_activity": "Raymond pockets a fresh carbon sheet showing Celeste's couriers deploying to Bay Street and prepares to slip out of the River Street Hotel on his break.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_9_script},
        "player_handoff": {
            "active_dilemma": "Celeste has exited after watching Marcel's stacked compulsions collide and dropping Arthur Pendelton's 6:45 AM Oglethorpe Square foreclosure deadline, leaving Marcel furious and shaken in the parlor while Helena and Gabriel watch whether Katarina lifts the leash.",
            "prompt": "How does Katarina handle Marcel's fractured compulsions, Gabriel's unburned 1919 letter, and Helena's unblinking scrutiny before moving on Arthur Pendelton?",
        },
    }

    # =========================================================================
    # BEAT 10: Consecrated Parlor - Unbinding Marcel, The 1919 Letter & Studio Clue
    # =========================================================================
    move_10 = (
        "I step squarely in front of Marcel's walnut chair, meet his furious eyes without hiding behind charm, "
        "and cleanly lift the original mirror-name compulsion so he will never again hand Helena's name or address "
        "to anyone from River Street against his will, telling him plainly that keeping his Bay Street safe locked "
        "is now his own choice and offering him a glass of water before he returns to his cellar. Then, once Marcel "
        "leaves, I pick up Gabriel's yellowed 1919 envelope from the rosewood table, lay it open beside Helena's "
        "vervain teapot, and tell Helena the straight truth about what Gabriel and I are and why her herbal tea "
        "kept me out of her head."
    )

    beat_10_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE PARLOR - NIGHT (SATURDAY, 7:05 PM)\n\n"
        "Marcel blinks twice under Katarina's gaze, then rubs the bridge of his nose as a stiff crease leaves his "
        "brow. He drains half the water glass in one pull and sets it flat beside the tea tray. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_proxy_switch",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_by_katarina_restoring_marcel_agency",
            },
            "Katarina voluntarily stripped the mirror-name decoy compulsion off Marcel",
            trigger_id="trg_marcel_proxy_switch",
            targets=["npc_marcel"],
        )
        + "\n\nMARCEL\n"
        "Feels like somebody pulled a rusted nail from behind my ear. "
        "Do not expect thanks, Katarina. That safe habit still hums in my head if customs papers come up, "
        "though I was keeping my real ledger bolted away from that silver-haired shark on my own terms anyway. "
        + sc(
            "M",
            "person_or_agent",
            "npc_marcel",
            50,
            {
                "emotional": "raw_horrified_clarity -> guarded_self_possessed",
                "social_relational": "refuses_trust_yet_allied_to_save_his_cellar_and_helena",
            },
            "Regained clear agency after proxy switch expired and chose to guard his cellar",
        )
        + "\nHelena, I am heading back to Bay Street to bolt the alley door and pull Claire's original deed from "
        "my safe. Call me the minute you figure out how we stop Arthur Pendelton before sunrise.\n\n"
        "The pantry latch clicks behind Marcel's boots. Silence settles over the rosewood table, broken only by "
        "rain on the tall glass.\n\n"
        "Helena unfolds the yellowed 1919 letter gently with dry, practiced fingertips, reading three lines of faded "
        "blue-black ink aloud before setting it down beside her steaming pot of vervain. "
        + sc(
            "W",
            "object",
            "obj_1919_letter",
            25,
            {"visibility": "read_aloud_by_helena_between_katarina_and_gabriel"},
            "Katarina opened Gabriel's unburned 1919 letter openly on the parlor table",
        )
        + "\n\nHELENA\n"
        "'If the New Orleans docks hold until Tuesday, meet me under the iron magnolias. I am tired of running out "
        "of rooms I actually liked.' You wrote that a hundred and seven years ago, Katarina, and you still let "
        "him think you preferred the fire escape.\n\n"
        "Gabriel leans his hip against the dark wood mantle, eyes staying steadily on Katarina rather than the page. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "jarred_respectful -> quietly_unshielded",
                "knowledge_gained": "katarina_unbound_marcel_voluntarily_and_opened_1919_letter_without_mockery",
            },
            "Watched Katarina free Marcel and treat the 1919 letter with unguarded honesty",
        )
        + "\n\nGABRIEL\n"
        "She wrote it on hotel stationery and slipped it under my door twenty minutes before the port authority "
        "raided Bourbon Street. Took me a century to decide whether she meant the last line or just wanted a spare "
        "boat waiting. And for the record, Helena, yes. Vampires, centuries, vervain in your grandmother's tea, "
        "all of it is real, and none of it explains why your face matches hers down to the jaw.\n\n"
        "Helena taps her fingertip once against the warm silver teapot, a dry, startled half-laugh escaping her. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "grim_clear_eyed -> electric_focused",
                "knowledge_gained": "vampires_are_real_and_her_vervain_tisane_blocks_compulsion",
            },
            "Absorbed the supernatural truth and learned why her family vervain tea protected her",
        )
        + "\n\nHELENA\n"
        "Well. My grandmother swore that bitter weed kept smooth talkers from swindling our silver. "
        "Turns out she meant it literally.\n"
        "Listen carefully, because I am not paying Arthur Pendelton a dime at dawn. Three nights ago I stripped "
        "damaged oak backing off a 1790 Savannah ledger frame from her attic and uncovered a recessed brass die "
        "matching Celeste's red wax crest. It is locked inside my Bull Street studio right now.\n\n"
        "Gabriel straightens off the mantle immediately, looking from Helena to Katarina.\n\n"
        "GABRIEL\n"
        "The genuine 1790 brass seal has been sitting under your varnish lamp all week, and Celeste does not "
        "know it. Wait. Before we go to Bull Street, I know Arthur Pendelton from the estate auctions. "
        "Proud Georgia lawyer, obsessed with procedure, vulnerable in one place only: his daughter's Emory Law "
        "tuition bridge note comes due this month. If you tie a knot in his head tonight, Katarina, expect "
        "Celeste already found that exact bill."
    )

    beat_10 = {
        "turn_metadata": {
            "beat_id": 10,
            "scene_title": "The Unburned Line and the Hidden Die",
            "location_id": "forsyth_parlor",
            "in_world_timestamp": "2026-11-07T19:05:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 7:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "33 minutes",
            "calendar_check": "Advances monotonically +33 minutes from Beat 9 (18:32 -> 19:05 UTC, Saturday Nov 7, 2026); 4h 55m to midnight seal deadline, 11h 40m to Pendelton's 6:45 AM filing.",
            "why_cut_here": "Cuts right after Helena reveals the genuine 1790 brass seal is hidden in her Bull Street studio AND Gabriel reveals Arthur Pendelton's exact psychological leverage and vulnerability (his daughter's Emory tuition bridge note).",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants authentic alliance without compulsion; Helena wants full truth before trading her studio's biggest secret; Gabriel wants Katarina to walk into Oglethorpe Square with open eyes.",
                    "what_if_they_fail": "Celeste forecloses both mortgages at dawn or locates the 1790 seal before they can leverage it.",
                    "why_now": "With 4h 55m to midnight, they must decide whether to strike Pendelton's office first or retrieve the seal from Bull Street immediately.",
                },
                "value_charge_flip": "trust: fractured -> earned_working_alliance; seal_location: unknown -> Bull_Street_studio",
                "active_opposition_and_clock": "Celeste's 48h clock at 31.08h/48h; Celeste's couriers are already watching Bay Street and preparing her Oglethorpe dawn trap.",
                "someone_behaves_badly": "Marcel refuses to offer gratitude even after being unbound, leaving sharp and resentful that Katarina's safe habit still lingers.",
            },
            "core_problem": "IS: The real 1790 brass seal has been sitting inside Helena's grandmother's frame all week, while Pendelton's dawn foreclosure looms; SHOULD: Katarina wants to protect both mortals and outmaneuver Celeste without sliding back into cheap puppets.",
            "pressure_and_dilemma": "Katarina can either hit Arthur Pendelton's Oglethorpe office tonight while his pride is accessible or rush straight to Bull Street for the seal, knowing Celeste is already angling for Pendelton's daughter's tuition debt.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_marcel_proxy_switch",
                    "status": "expired_explicitly",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Explicitly dissolved by Katarina in front of Helena and Gabriel; Marcel will no longer redirect River Street hunters to Helena.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Remains latent as Marcel returns to Bay Street; Marcel consciously chooses to keep his real ledger bolted away from Celeste regardless.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "31.08h/48h elapsed. Midnight seal deadline in 4h 55m; Sunday noon full Savannah lockdown in 16h 55m.",
                },
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "active_latent",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Raymond's 6-hour itch is nearing peak tension as he slips out of River Street Hotel into the rain.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina dissolved Marcel's proxy switch voluntarily",
                        "The genuine 1790 brass seal is recessed inside a frame backing at Helena's Bull Street studio",
                        "Arthur Pendelton's financial pressure point is his daughter's Emory Law tuition bridge note",
                    ],
                    "falsely_believes": ["The 1790 brass seal is strictly an Old-World debt voucher Celeste wants back"],
                    "hides": ["How deeply hearing Helena read his 1919 letter aloud shook his remaining defenses"],
                    "must_not_know": ["Celeste already phoned her banker for a dawn cashier's check on Pendelton's daughter's note"],
                    "nested_tom": ["Gabriel wonders if Katarina will now craft a clean conditional rule on Pendelton instead of brute compulsion"],
                },
                "npc_helena": {
                    "knows": [
                        "Vampires exist and her grandmother's vervain tisane makes her immune to mental compulsion",
                        "Katarina wrote Gabriel an unburned 1919 confession about being tired of running",
                        "The brass die plate in her Bull Street studio matches Celeste's crimson wax crest",
                    ],
                    "falsely_believes": ["The 1790 brass plate is simply a rare colonial stamp hidden inside her grandmother's frame"],
                    "hides": ["Quiet awe mixed with sharp caution at discovering her own family line ties straight to 1790 Savannah"],
                    "must_not_know": ["Celeste's couriers are watching Bay Street right now"],
                    "nested_tom": ["Helena sees Gabriel still loves Katarina despite a century of armor"],
                },
                "npc_marcel": {
                    "knows": [
                        "Katarina removed the River Street redirect fog from his mind",
                        "Arthur Pendelton plans to move on his Bay Street mortgage at 6:45 AM Sunday",
                    ],
                    "falsely_believes": ["He is facing a ruthless syndicate hostile takeover rather than immortal politics"],
                    "hides": ["He plans to photograph his real ledger and Claire's deed tonight"],
                    "must_not_know": ["Vampires exist", "The real 1790 seal is in Helena's Bull Street studio"],
                },
                "npc_celeste": {
                    "knows": ["Marcel left Forsyth Square walking back toward Bay Street"],
                    "falsely_believes": ["Katarina hid the 1790 brass seal in a private bank box or carriage house"],
                    "hides": ["Her dawn cashier's check for Arthur Pendelton's Emory bridge loan is ready for 6:30 AM courier pickup"],
                    "must_not_know": ["Helena possesses the genuine 1790 brass seal on Bull Street", "Katarina dissolved Marcel's proxy compulsion"],
                },
                "npc_raymond_cleary": {
                    "knows": ["Celeste's couriers just stationed a dark sedan across from Marcel's Bay Street cellar"],
                    "falsely_believes": ["Delivering this carbon sheet to Forsyth Square or Bull Street will finally quiet the itch behind his ribs"],
                    "hides": ["He left the front desk covered by a junior night clerk without signing out"],
                    "must_not_know": ["Katarina knows about Arthur Pendelton"],
                },
            },
            "cause_and_effect": "Katarina voluntarily dissolves Marcel's proxy compulsion and lays the 1919 letter and supernatural truth openly before Helena -> Because Helena finally sees unvarnished honesty instead of manipulation, she reveals the hidden 1790 brass die plate in her Bull Street studio -> Gabriel gives Katarina the exact psychological profile of Arthur Pendelton before their next move.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Faint or spend two pages demanding supernatural lore exposition.",
                    "original_chosen_reaction": "Connect her grandmother's folk saying about vervain with dry humor, then immediately pivot to the concrete physical object on her workbench.",
                    "new_light_reframe": "Turns Helena from passive decoy into the keeper of the story's central McGuffin.",
                    "voice_fingerprint_check": "Dry family-folk humor, artisan material terms (oak backing, recessed die plate, varnish lamp).",
                },
                {
                    "character_id": "npc_marcel",
                    "obvious_cliche_reaction": "Forgive Katarina warmly the instant the compulsion lifts.",
                    "original_chosen_reaction": "Refuse to thank her, acknowledge the lingering safe habit bitterly, and leave to guard Claire's deed on his own grit.",
                    "new_light_reframe": "Respects mortal dignity and prevents cheap emotional reset.",
                    "voice_fingerprint_check": "Gravelly practical defiance, concrete references to Claire's deed and alley bolts.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hearing her own 1919 line read aloud by her mirror face stirs an unfamiliar ache for permanence.",
                    "whole_life_pressure": "Arthur Pendelton will lock his Oglethorpe Square office around 8:30 PM on a Saturday night.",
                    "sensory_perceptions": {
                        "sight": "Yellowed 1919 ink curling open beside Helena's silver vervain teapot.",
                        "hearing": "Rain steady against the tall shutters and the distant click of Marcel's departing footsteps.",
                        "touch_and_kinesthetics": "Dry paper warmth still lingering on her fingertips.",
                        "smell": "Bitter vervain leaves, beeswax, and damp cedar.",
                        "taste": "Clean chill of parlor air.",
                    },
                    "triggered_memories": ["Slipping that folded New Orleans stationery under Gabriel's hotel door in 1919 with ink still wet."],
                    "emotions": {
                        "surface_emotion": "razor_strategic_poise",
                        "hidden_underlying_emotion": "startled_tenderness_colliding_with_ancient_caution",
                    },
                    "needs": ["Neutralize Arthur Pendelton's dawn foreclosure legally", "Recover the 1790 brass seal from Bull Street safely"],
                    "intentions": "Await player move on whether to intercept Pendelton first or go straight to Bull Street.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline sharpens her craft instincts; she wants her studio back under her own control.",
                    "whole_life_pressure": "Left her Bull Street studio heater on low to prevent oil paint cracking in the damp.",
                    "sensory_perceptions": {
                        "sight": "Gabriel's steady eyes fixed on Katarina across the candle flame.",
                        "hearing": "A Savannah trolley bell clanging three streets east.",
                        "touch_and_kinesthetics": "Warm silver handle of her teapot under her palm.",
                        "smell": "Herbal vervain and old yellowed rag paper.",
                        "taste": "Clean astringent herb.",
                    },
                    "triggered_memories": ["Her grandmother showing her the secret dowel pin on the back of the 1790 oak frame when she was twelve."],
                    "emotions": {
                        "surface_emotion": "brisk_tactical_resolve",
                        "hidden_underlying_emotion": "quiet_thrill_at_finally_holding_real_cards_in_this_game",
                    },
                    "needs": ["Stop Pendelton's dawn filing", "Retrieve the brass die from Bull Street before Celeste smells it out"],
                    "intentions": "Prepare her canvas satchel and raincoat to head to Bull Street once Katarina sets the Oglethorpe plan.",
                    "internal_monologue": "So my grandmother's bitter tea is armor, and the brass plate under my workbench is the whole reason a four-hundred-year-old shark came to Savannah. Let us see what Katarina does with Arthur Pendelton first.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unspoken pull toward Katarina intensifies now that she dropped two masks in one hour.",
                    "whole_life_pressure": "Still has an unanswered voice note from his Savannah estate broker about Monday's auction deposit.",
                    "sensory_perceptions": {
                        "sight": "Candlelight softening the sharp line of Katarina's shoulder beside the rosewood table.",
                        "hearing": "Rain dripping off the wrought-iron balcony above.",
                        "touch_and_kinesthetics": "Cool marble mantle steady beneath his forearm.",
                        "smell": "Jasmine oil, damp wool, and bitter vervain.",
                        "taste": "Faint salt from coastal rain.",
                    },
                    "triggered_memories": ["Standing under the iron magnolias in New Orleans in 1919 for three hours after the docks closed."],
                    "emotions": {
                        "surface_emotion": "grounded_tactical_focus",
                        "hidden_underlying_emotion": "unsettled_longing_mixed_with_protective_vigilance",
                    },
                    "needs": ["Watch Katarina's back at Oglethorpe Square", "Keep Helena safe while recovering the seal"],
                    "intentions": "Escort Katarina to Oglethorpe Square if she targets Pendelton tonight, keeping watch from the street.",
                    "internal_monologue": "She let Marcel go without a bargain. She opened the 1919 letter without mocking it. Do not get careless, Gabriel, Celeste is still three steps into Sunday morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief of a cleared head mixed with stubborn Bay Street vigilance.",
                    "whole_life_pressure": "Water heater in the cellar needs draining before tomorrow's rain swells the brick.",
                    "sensory_perceptions": {
                        "sight": "A dark sedan idling half a block from his Bay Street cellar awning.",
                        "hearing": "Tires hissing softly on wet cobblestones.",
                        "touch_and_kinesthetics": "Brass cellar keys gripped tight inside his coat pocket.",
                        "smell": "Wet asphalt and river brine.",
                        "taste": "Cold night drizzle.",
                    },
                    "triggered_memories": ["Locking the heavy iron grill across the cellar windows during the 2016 hurricane."],
                    "emotions": {
                        "surface_emotion": "wary_grit",
                        "hidden_underlying_emotion": "cold_recognition_that_celestes_people_are_already_outside",
                    },
                    "needs": ["Slip into the cellar via the alley door and lock his real brass ledger in the safe"],
                    "intentions": "Enter through the brick alley stairwell and watch the street sedan through the high cellar vent.",
                    "internal_monologue": "Dark sedan with no headlights right across from my stairs. Good thing my head is clear now.",
                    "offscreen_activity": "Marcel returns to Bay Street, spots Celeste's surveillance sedan across from his cellar, and enters quietly via the back alley door to double-bolt his safe.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Methodical satisfaction as every piece of her Sunday dawn legal vise clicks into alignment.",
                    "whole_life_pressure": "Must review the Tybee Sound pilot chart before midnight.",
                    "sensory_perceptions": {
                        "sight": "River fog curling past her hotel suite balcony.",
                        "hearing": "Soft chime of a banker's confirmation text on her desk.",
                        "touch_and_kinesthetics": "Crisp vellum lien copies stacked neatly beside her lamp.",
                        "smell": "Cedar closet and river damp.",
                        "taste": "Dry vintage port.",
                    },
                    "triggered_memories": ["Watching a Prague notary drop his pen the second she paid off his son's tavern debt."],
                    "emotions": {
                        "surface_emotion": "serene_assurance",
                        "hidden_underlying_emotion": "quiet_anticipation_for_dawn",
                    },
                    "needs": ["Hold River Street steady until midnight", "Spring the dawn check at Arthur Pendelton's office"],
                    "intentions": "Wait for midnight harbor seal confirmation from Raymond Cleary while her couriers watch Bay Street.",
                    "internal_monologue": "Banker confirmed the cashier's check for six-thirty sharp. Let Katarina spend her evening weaving silk around Arthur Pendelton.",
                    "offscreen_activity": "In her River Street Hotel suite, Celeste receives final confirmation that her dawn cashier's check for Arthur Pendelton's daughter's Emory bridge note will be delivered before sunrise.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Compulsion trg_cleary_harbor_bell_loop pulls him irresistibly toward Forsyth Square and Bull Street despite lingering dread.",
                    "whole_life_pressure": "Left the front desk unattended for twenty minutes; night auditor checks the timecard at 11 PM.",
                    "sensory_perceptions": {
                        "sight": "Rain beading on the brim of his dark umbrella as he crosses Drayton Street.",
                        "hearing": "His own leather dress shoes splashing across wet brick.",
                        "touch_and_kinesthetics": "Folded carbon sheet pressed dry inside his inner breast pocket.",
                        "smell": "Wet magnolia leaves and cold river wind.",
                        "taste": "Sharp coastal rain.",
                    },
                    "triggered_memories": ["Walking six blocks in Savannah rain as a boy to pay his mother's light bill before five o'clock."],
                    "emotions": {
                        "surface_emotion": "tense_hurried_resolve",
                        "hidden_underlying_emotion": "desperation_to_be_rid_of_the_mental_itch",
                    },
                    "needs": ["Find Katarina before Celeste's Bay Street sweep closes in"],
                    "intentions": "Check the Forsyth brass threshold plate first, then follow the wet footsteps toward Bull Street.",
                    "internal_monologue": "I know Madame Celeste is watching the lobby, and I am walking straight into a storm anyway. Somebody at Forsyth Square owes me my own mind back.",
                    "offscreen_activity": "Raymond slips out of River Street Hotel in the rain carrying the carbon copy of Celeste's Bay Street courier sweep, heading toward Forsyth Square and Bull Street.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_10_script},
        "player_handoff": {
            "active_dilemma": "Helena has revealed that the genuine 1790 brass seal sits inside a frame backing at her Bull Street studio, while Arthur Pendelton is still working late at Oglethorpe Square preparing Sunday dawn's foreclosure filings.",
            "prompt": "Does Katarina strike Arthur Pendelton's Oglethorpe Square law office first while his lights are still on, or head straight to Bull Street for the seal?",
        },
    }

    # =========================================================================
    # BEAT 11: Oglethorpe Square Law Office - Planting New Trigger #1 (Escrow Paradox)
    # =========================================================================
    move_11 = (
        "Advance seventy minutes to 8:15 PM. Leaving Helena safely inside the consecrated Forsyth parlor with a "
        "charged phone and taking Gabriel to watch the wet square outside, I walk into Arthur Pendelton's quiet "
        "Oglethorpe Square law office under the pretense of reviewing the Bull Street historic title easement. "
        "Once his clerk steps out for coffee, I lock eyes squarely with Arthur across his mahogany blotter and "
        "plant a precision conditional compulsion that preserves his proud Georgia-bar intellect intact: whenever "
        "Celeste or her courier demands he stamp or file the Bull Street or Bay Street foreclosures at Sunday "
        "dawn, his procedural pride insists a mandatory seventy-two-hour Savannah historic-preservation title audit "
        "blocks filing, and he automatically forwards a timestamped PDF of Celeste's offshore shell-company registry "
        "to Helena's studio email, EXCEPT if someone settles his daughter's Emory Law tuition bridge note right in "
        "front of him or presents an authentic 1790 Savannah port deed bearing a verified brass seal, his "
        "caution flips into immediate compliance and he stamps the papers on the spot. Then I ask him calmly who "
        "retains his firm for the Bull Street option."
    )

    beat_11_script = (
        "INT. PENDELTON & ASSOCIATES LAW OFFICE, OGLETHORPE SQUARE - NIGHT (SATURDAY, 8:15 PM)\n\n"
        "A green banker's lamp casts warm brass light across stacked deed folders. Arthur Pendelton, fifty-four "
        "with silver spectacles and a sharp legal chin, blinks once out of Katarina's gaze, then adjusts his cuffs "
        "with brisk courtroom dignity. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_pendelton_escrow_paradox",
            75,
            {
                "name": "Pendelton's 72-Hour Historic Escrow Paradox",
                "activation_status": "active",
                "condition": "Whenever Celeste or her courier demands Arthur Pendelton file the Bull Street or Bay Street foreclosures at Sunday dawn, his sharp Georgia-bar pride insists a mandatory 72-hour Savannah historic-preservation title audit blocks filing, and he automatically emails a timestamped PDF of Celeste's offshore shell-company registry to Helena's studio address.",
                "exceptions": [
                    "Flips immediately into brisk filing compliance if someone settles his daughter's Emory Law tuition bridge note directly in front of him",
                    "Flips immediately if someone presents an authentic 1790 Savannah port deed bearing a verified brass seal",
                ],
                "hard_invariants": [
                    "Arthur keeps full Southern-attorney intellect and consciously believes he is protecting his bar standing against sloppy offshore filings",
                    "Does not erase Arthur's genuine paternal devotion to his daughter's Emory Law tuition",
                ],
                "intensity_driver": "Primed for Celeste's 6:45 AM Sunday dawn foreclosure appointment at Oglethorpe Square",
                "cooldown_or_timer_hours": 12.0,
            },
            "Katarina planted a conditional legal-pride and shell-registry leak compulsion on Arthur Pendelton",
            trigger_id="trg_pendelton_escrow_paradox",
            targets=["npc_arthur_pendelton"],
        )
        + "\n\nARTHUR\n"
        "Forgive me, Miss, I nearly misplaced my train of thought there. Regarding the Bull Street and Bay Street "
        "option holders: strictly speaking, client retainer identity is privileged under Georgia bar rules. "
        "That said, the holding company is registered through a Geneva trust represented locally by Madame Celeste, "
        "and frankly their rush to file at six forty-five on a Sunday morning offends every bone in my practice. "
        + sc(
            "M",
            "person_or_agent",
            "npc_arthur_pendelton",
            50,
            {
                "emotional": "weary_obliged -> upright_procedural_pride",
                "psychological_defense": "compelled_bar_ethics_rationale_intact",
            },
            "Absorbed trg_pendelton_escrow_paradox while framing resistance as exemplary Georgia legal rigor",
        )
        + "\n\nHe taps a thick cream folder bound with red ribbon, squinting across the desk.\n\n"
        "ARTHUR\n"
        "Both parcels sit inside the 1790 Oglethorpe historic overlay. I will not put my signature on a dawn "
        "foreclosure without a seventy-two-hour preservation title audit, no matter how generously Geneva wires "
        "retainers. In fact, if Madame Celeste presses me in the morning, transparency law practically requires "
        "notifying the current studio tenant of the offshore beneficial registry.\n\n"
        "His desk phone chimes softly with a calendar alert. Arthur glances at a framed photograph of a young "
        "woman in graduation regalia beside his inkwell, his brisk tone cooling a half-step.\n\n"
        "ARTHUR\n"
        "Mind you, I am not a charity saint either. Emory Law does not wait on Savannah preservation boards when "
        "tuition bridge notes come due, and if somebody walked in here with a clean 1790 port deed or cleared my "
        "ledger honestly, I would have no legal excuse left to stall. Wait. Have we met before? You bear an "
        "uncanny likeness to the young woman who restores gilt frames over on Bull Street.\n\n"
        "Outside the rain-streaked ground-floor window, Gabriel's dark silhouette passes slowly beneath the "
        "gaslamp, tapping his silver pocket watch twice against the glass in a sharp warning rhythm. "
        + sc(
            "W",
            "location",
            "oglethorpe_law_office",
            25,
            {"atmosphere": "quiet_late_office -> coiled_legal_trap"},
            "Arthur's escrow paradox is set while Gabriel signals urgency from Oglethorpe Square",
        )
        + "\n\nARTHUR\n"
        "My clerk is pulling back up with the coffee, Miss, and I have a six-thirty Sunday courier arriving "
        "ahead of Madame Celeste's six forty-five appointment. Funny thing. Her clerk sounded remarkably confident "
        "when she booked the early slot ten minutes ago. Told me I would be smiling before seven o'clock."
    )

    beat_11 = {
        "turn_metadata": {
            "beat_id": 11,
            "scene_title": "The Seventy-Two-Hour Clause",
            "location_id": "oglethorpe_law_office",
            "in_world_timestamp": "2026-11-07T20:15:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 10 minutes",
            "calendar_check": "Advances monotonically +1h 10m from Beat 10 (19:05 -> 20:15 UTC, Saturday Nov 7, 2026); 3h 45m to midnight seal deadline, 10h 30m to 6:45 AM Sunday dawn.",
            "why_cut_here": "Cuts on Arthur casually dropping a chilling warning: Celeste's clerk just booked a mysterious 6:30 AM courier ahead of her 6:45 AM appointment, promising Arthur would be 'smiling before seven' — telegraphing the exact Emory tuition counter-trap.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina wants a surgical legal firewall inside Arthur Pendelton's mind before Sunday dawn; Arthur wants to defend his bar pride while surviving his daughter's Emory debt.",
                    "what_if_they_fail": "Celeste strips Helena's studio and Marcel's cellar legally before morning coffee.",
                    "why_now": "Arthur's clerk returns in minutes and his office closes for the night until 6:30 AM Sunday.",
                },
                "value_charge_flip": "legal_firewall: - -> + (with a hidden ticking weakness exposed)",
                "active_opposition_and_clock": "Celeste's 48h clock at 32.25h/48h; Celeste's 6:30 AM banker courier is already booked right before her 6:45 AM meeting.",
                "someone_behaves_badly": "Arthur brushes aside Georgia bar privilege casually to vent about Geneva retainers while eyeing Katarina's resemblance to Helena with blunt lawyerly suspicion.",
            },
            "core_problem": "IS: Katarina just built a razor-sharp compulsion around Arthur's legal pride, yet Arthur's closing remark warns that Celeste already scheduled a 6:30 AM courier aimed straight at his vulnerability; SHOULD: Katarina wants her intellectual trap to outlast Celeste's counter-move.",
            "pressure_and_dilemma": "Katarina cannot stay to rewrite Arthur with his clerk returning and Gabriel signaling urgency outside; she must now race to Bull Street to secure the real 1790 brass seal and port deed before midnight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_pendelton_escrow_paradox",
                    "status": "active_latent",
                    "targets": ["npc_arthur_pendelton"],
                    "interaction_or_collision": "Newly planted on Arthur Pendelton; armed for 6:45 AM Sunday dawn with both the Emory tuition exception and the 1790 port deed exception.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "32.25h/48h elapsed. Celeste's clerk just booked a 6:30 AM courier at Oglethorpe Square 15 minutes ahead of her own arrival.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Primed inside Marcel's Bay Street cellar as Celeste's dark sedan monitors his stairwell outside.",
                },
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "active_latent",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Approaching its second 6-hour threshold; Raymond has left Forsyth Square empty-handed and is now walking up Bull Street in the rain.",
                },
            ],
            "who_knows_what": {
                "npc_arthur_pendelton": {
                    "knows": [
                        "Madame Celeste represents a Geneva holding trust seeking Sunday dawn liens on Bull Street and Bay Street",
                        "Celeste's clerk scheduled a 6:30 AM Sunday courier promising he will be smiling before seven",
                        "His visitor looks uncannily like Helena from Bull Street",
                    ],
                    "falsely_believes": ["His insistence on a 72-hour historic title audit and emailing Helena the shell registry is pure personal legal integrity"],
                    "hides": ["Acute stress over his daughter's Emory Law tuition bridge note"],
                    "must_not_know": ["He was just placed under vampiric compulsion", "Vampires exist"],
                    "nested_tom": ["Arthur assumes his sharp visitor may be a well-connected relative hired to intimidate him ethically"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Katarina finished planting her conditional rule on Arthur Pendelton",
                        "A dark sedan matching River Street hotel livery just rolled past Oglethorpe Square heading toward Bull Street",
                    ],
                    "falsely_believes": ["Helena is still completely safe inside Forsyth Square until they pick her up for Bull Street"],
                    "hides": ["Unease at seeing Katarina weave another intricate compulsion even when it is aimed at Celeste's lawyer"],
                    "must_not_know": ["Raymond Cleary is currently walking toward Bull Street carrying a Bay Street courier warning"],
                    "nested_tom": ["Gabriel guesses Celeste's 6:30 AM courier is tied directly to Emory tuition"],
                },
                "npc_helena": {
                    "knows": ["Katarina and Gabriel went to Oglethorpe Square to counter Arthur Pendelton"],
                    "falsely_believes": ["Her Bull Street studio is unwatched while the rain pours"],
                    "hides": ["She already packed her leather tool roll and flashlight to meet them at Bull Street the moment they text"],
                    "must_not_know": ["What exact exceptions Katarina built into Arthur Pendelton's compulsion"],
                },
                "npc_marcel": {
                    "knows": ["One man from the dark sedan stepped out onto Bay Street to check his cellar door sign"],
                    "falsely_believes": ["Keeping his alley bolt shut will hold them until morning"],
                    "hides": ["Claire's original Bay Street deed tucked inside his brass ledger safe"],
                    "must_not_know": ["Katarina just planted a legal compulsion on Arthur Pendelton"],
                },
                "npc_celeste": {
                    "knows": ["Her clerk confirmed the 6:30 AM courier slot at Pendelton's office"],
                    "falsely_believes": ["Katarina has no physical access to the genuine 1790 brass seal yet"],
                    "hides": ["She already alerted the Old-World Council's offshore tribunal vessel waiting outside Tybee Light"],
                    "must_not_know": ["Arthur Pendelton's mind now contains a 72-hour audit and shell-registry email leak trigger"],
                },
                "npc_raymond_cleary": {
                    "knows": ["No one answered at Forsyth Square, and Celeste's men are prowling Bay Street"],
                    "falsely_believes": ["Finding Katarina or her double on Bull Street is the only way to stop the pressure in his temples"],
                    "hides": ["Waterlogged shoes and a folded Bay Street courier dispatch inside his raincoat"],
                    "must_not_know": ["Katarina just left Oglethorpe Square"],
                },
            },
            "cause_and_effect": "Katarina intercepts Arthur Pendelton at Oglethorpe Square and plants trg_pendelton_escrow_paradox -> Because Arthur's pride absorbs the 72-hour audit cleanly while his calendar reminds him of his daughter's tuition, he inadvertently reveals Celeste's 6:30 AM courier slot -> Gabriel taps the window signaling urgency so they race to retrieve the real 1790 seal from Bull Street.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Speak in glassy-eyed monotone like a zombie promising to obey Katarina.",
                    "original_chosen_reaction": "Defend his 72-hour audit with brisk Southern-bar indignation, glance realistically at his daughter's graduation photo, and casually drop the 6:30 AM courier clue.",
                    "new_light_reframe": "Demonstrates intelligent-agency compulsion at its finest: Arthur sounds 100% himself while bound by razor-sharp conditional logic.",
                    "voice_fingerprint_check": "Measured Savannah legal cadence, Georgia-bar phrasing, proud paternal realism.",
                }
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Intellectual thrill of crafting a trap worthy of Celeste's chess mind, tempered by hearing that 6:30 AM warning.",
                    "whole_life_pressure": "Less than four hours remain before Celeste's midnight seal deadline.",
                    "sensory_perceptions": {
                        "sight": "Green glass lamp glow over red-ribboned folders and Gabriel's silhouette tapping the wet pane.",
                        "hearing": "Two crisp clicks of silver against glass and the soft hum of the office heater.",
                        "touch_and_kinesthetics": "Cool wool coat brushing the oak visitor chair.",
                        "smell": "Old bond paper, lemon furniture wax, and rain off the hallway umbrella stand.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Bribing a Vienna probate clerk in 1882 only to discover her rival had bought his brother's bakery the night before."],
                    "emotions": {
                        "surface_emotion": "velvet_cool_appreciation",
                        "hidden_underlying_emotion": "sharp_alarm_that_celeste_already_aimed_at_the_tuition_exception",
                    },
                    "needs": ["Exit cleanly before Arthur's clerk returns", "Secure the 1790 brass seal and port deed at Bull Street"],
                    "intentions": "Await player move to extract the 1790 seal from Helena's studio.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Newly planted trg_pendelton_escrow_paradox harmonizes effortlessly with his real disdain for pushy offshore trusts.",
                    "whole_life_pressure": "His daughter's Emory Law bridge loan statement is open in a minimized tab on his desktop.",
                    "sensory_perceptions": {
                        "sight": "Framed Emory graduation photo beside the brass inkwell and the visitor's calm dark eyes.",
                        "hearing": "Rain steady against Oglethorpe Square live oaks and footsteps in the reception hall.",
                        "touch_and_kinesthetics": "Warm steel spectacles resting lightly on the bridge of his nose.",
                        "smell": "Cedar desk drawers and damp wool.",
                        "taste": "Cold black coffee.",
                    },
                    "triggered_memories": ["His senior partner warning him in 1998 never to sign a Sunday lien without a clean historic overlay check."],
                    "emotions": {
                        "surface_emotion": "dignified_lawyerly_briskness",
                        "hidden_underlying_emotion": "nagging_financial_fatigue_over_tuition",
                    },
                    "needs": ["Finish reviewing the historic overlay files", "Go home to sleep before his 6:30 AM Sunday courier"],
                    "intentions": "Politely show the visitor out as his clerk returns and lock up by nine.",
                    "internal_monologue": "Geneva holding companies think Savannah attorneys jump on Sunday mornings. Seventy-two-hour preservation audit, straight by the book. Unless that six-thirty courier actually brings something miraculous.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective focus sharpens the instant he sees a River Street hotel sedan roll past the square.",
                    "whole_life_pressure": "Rain is soaking through his wool shoulders while standing sentry.",
                    "sensory_perceptions": {
                        "sight": "Arthur's clerk hurrying up the front limestone steps with two paper coffee cups.",
                        "hearing": "Wet tires receding north toward Bull Street.",
                        "touch_and_kinesthetics": "Cold silver pocket watch wet in his gloved palm.",
                        "smell": "Wet azalea mulch and car exhaust.",
                        "taste": "Cold drizzle.",
                    },
                    "triggered_memories": ["Standing watch outside a New Orleans shipping clerk's window in 1919 waiting for Katarina's signal."],
                    "emotions": {
                        "surface_emotion": "alert_measured_urgency",
                        "hidden_underlying_emotion": "wry_admiration_mixed_with_worry_over_bull_street",
                    },
                    "needs": ["Get Katarina out before the clerk sees her face", "Fetch Helena and beat Celeste's men to Bull Street"],
                    "intentions": "Step back into the shadow of the live oak so Katarina exits smoothly toward Forsyth and Bull Street.",
                    "internal_monologue": "Clerk is thirty seconds from the door and a River Street sedan just turned toward Bull Street. Time to move, Katarina.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restless determination to retrieve her grandmother's brass die plate before anyone else touches her workbench.",
                    "whole_life_pressure": "Her phone battery is at nineteen percent and her charger is at Bull Street.",
                    "sensory_perceptions": {
                        "sight": "Dim candle stubs burning low along the Forsyth Square parlor mantle.",
                        "hearing": "Rain tapping steady on the tall shutters.",
                        "touch_and_kinesthetics": "Canvas portfolio strap slung ready over her dry coat.",
                        "smell": "Cool vervain leaves and beeswax.",
                        "taste": "Dry herbal finish.",
                    },
                    "triggered_memories": ["Unlocking her Bull Street studio alone at dawn the first week she opened her business."],
                    "emotions": {
                        "surface_emotion": "impatient_composed",
                        "hidden_underlying_emotion": "fierce_ownership_over_her_studio_and_craft",
                    },
                    "needs": ["Meet Katarina and Gabriel and get the 1790 brass plate out of Bull Street"],
                    "intentions": "Wait by the front parlor window for Gabriel's text so they can walk straight to Bull Street together.",
                    "internal_monologue": "Nineteen percent battery and my studio sitting six blocks away with the one brass plate everybody wants. Text me already, Gabriel.",
                    "offscreen_activity": "Helena packs her raking inspection lamp and canvas portfolio in the Forsyth parlor, waiting for Katarina and Gabriel to escort her to Bull Street.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Latent trg_marcel_silver_bell_alibi hovers quietly beneath his genuine Bay Street stubbornness.",
                    "whole_life_pressure": "Rainwater is creeping under the cellar alley threshold.",
                    "sensory_perceptions": {
                        "sight": "Footsteps pausing above his sidewalk grating before moving down the block.",
                        "hearing": "Muffled engine idle across Bay Street.",
                        "touch_and_kinesthetics": "Cold steel dial of his back-room safe under his fingertips.",
                        "smell": "Old cedar, damp brick, and brass polish.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Checking the cellar sandbags with Claire during autumn storms."],
                    "emotions": {
                        "surface_emotion": "stubborn_vigilant",
                        "hidden_underlying_emotion": "quiet_relief_that_his_thoughts_feel_like_his_own_again",
                    },
                    "needs": ["Keep his real ledger and Claire's deed safe until morning"],
                    "intentions": "Sit quietly in the dark back room with his phone muted and a forged Charleston receipt sitting ready by the register.",
                    "internal_monologue": "Let them knock. Real ledger stays in the steel box, and if anybody mentions customs manifests, they get paper and a locked grin.",
                    "offscreen_activity": "Marcel double-bolts his Bay Street safe around his real brass ledger and Claire's deed while watching Celeste's couriers patrol the wet street above.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "trg_cleary_harbor_bell_loop pushes him relentlessly toward Helena's Bull Street awning.",
                    "whole_life_pressure": "Soaked trousers and thirty minutes before his hotel shift supervisor notices he slipped out.",
                    "sensory_perceptions": {
                        "sight": "Dark shutters and a faint crimson wax corner poking under the Bull Street studio door.",
                        "hearing": "Rain pouring down copper gutters.",
                        "touch_and_kinesthetics": "Shivering damp shoulders under his black umbrella.",
                        "smell": "Wet brick and crushed vervain near the studio mail slot.",
                        "taste": "Cold night air.",
                    },
                    "triggered_memories": ["Standing outside his mother's porch during a hurricane waiting for the roof crew."],
                    "emotions": {
                        "surface_emotion": "drawn_anxious",
                        "hidden_underlying_emotion": "helpless_confusion_fighting_concierge_dignity",
                    },
                    "needs": ["Hand off the Bay Street surveillance carbon and get back to River Street before Celeste notices"],
                    "intentions": "Wait beneath the Bull Street alley awning for ten minutes in case Katarina comes to the studio.",
                    "internal_monologue": "Forsyth Square was dark, yet my feet carried me straight to Bull Street. Give me five minutes under this awning and then I have to run back to the desk.",
                    "offscreen_activity": "Raymond shelters under Helena's Bull Street alley awning in the rain, gripping the Bay Street courier carbon sheet as his 6-hour itch spikes.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_11_script},
        "player_handoff": {
            "active_dilemma": "Arthur Pendelton is now bound by the 72-hour historic audit and shell-registry leak, yet his parting words reveal Celeste booked a 6:30 AM courier aimed straight at his daughter's Emory tuition exception.",
            "prompt": "With midnight under four hours away and Gabriel signaling from the wet square, how does Katarina handle the Bull Street extraction of the 1790 brass seal?",
        },
    }

    # =========================================================================
    # BEAT 12: Bull Street Restoration Studio - The Real 1790 Seal & Raymond's Collision
    # =========================================================================
    move_12 = (
        "Advance eighty-five minutes to 9:40 PM. After collecting Helena from Forsyth Square, I accompany her and "
        "Gabriel into her darkened Bull Street restoration studio through the side alley door, keeping the street "
        "shutters drawn while Gabriel watches the front square. I stay back a respectful pace from Helena's "
        "workbench, letting her open the 1790 oak frame under her own raking lamp without touching her tools, and "
        "watch closely to see both what lies inside the backing and who just rattled the back alley latch."
    )

    beat_12_script = (
        "INT. HELENA'S BULL STREET ART RESTORATION STUDIO - NIGHT (SATURDAY, 9:40 PM)\n\n"
        "A low hooded raking lamp slices across Helena's workbench, catching gold-leaf dust and the crimson card "
        "Celeste slipped through the mail slot. Helena eases two brass dowel pins free and lifts the oak backing "
        "off the 1790 frame.\n\n"
        "Nestled inside velvet felt sits a heavy octagon of dark engraved brass beside a folded vellum port deed "
        "dated 1790. "
        + sc(
            "W",
            "object",
            "obj_1790_brass_seal",
            75,
            {
                "spatial_location": "helena_bull_street_workbench",
                "physical_condition": "authentic_intact_with_1790_savannah_port_deed",
                "ownership_possession": "recovered_by_helena_under_raking_light",
            },
            "Helena opened her grandmother's 1790 oak frame revealing the authentic brass seal and port deed",
        )
        + "\n\nHELENA\n"
        "There it is. Solid 1790 brass, zero casting seams, same crescent-and-anchor die as Celeste's wax. "
        "Wait a second. Hold the lamp still, Gabriel. Look at the bottom margin of the vellum deed stitched behind "
        "the felt. This is not an auction receipt or a smuggling debt. Look at the Latin notary line under my "
        "great-grandmother's maiden name.\n\n"
        "Gabriel steps over from the shutter slat, squinting down into the yellow beam. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "alert_measured_urgency -> stunned_recalculating",
                "knowledge_gained": "1790_brass_seal_is_bound_to_a_savannah_sanctuary_deed_in_helenas_bloodline",
            },
            "Saw the Latin sanctuary notary line stitched beneath the 1790 brass seal",
        )
        + "\n\nGABRIEL\n"
        "Sanctuary charter. Signed by the Savannah port magistrate and sealed in 1790 for both Bull Street and "
        "the Bay Street warehouse slips. Katarina, Celeste did not come here just to collect an old debt from you. "
        "If she destroys this seal before noon, she erases consecrated sanctuary status across half the historic "
        "district, including Helena's studio and Marcel's cellar.\n\n"
        "Three ragged knocks rattle the rain-swollen alley door. Gabriel slides smoothly beside the hinges and "
        "pulls the oak open an inch.\n\n"
        "Raymond Cleary stumbles across the brick sill, umbrella dripping onto the concrete, clutching a folded "
        "blue carbon sheet like it burns his fingers. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_harbor_bell_loop",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "acute_collision_between_silver_coin_dread_and_6h_carbon_itch",
            },
            "Raymond's 6-hour carbon itch drove him to Bull Street despite acute dread of Celeste's silver coin",
            trigger_id="trg_cleary_harbor_bell_loop",
            targets=["npc_raymond_cleary"],
        )
        + "\n\nRAYMOND\n"
        "Forgive the intrusion, Miss, both of you, good Lord, there really are two of you. "
        "I tried to stay behind my concierge desk, I swear I did, after Madame Celeste showed me that silver coin "
        "and my knees nearly went out. Yet my boots walked me straight through Forsyth Square to your alley door "
        "with tonight's dispatch carbon! "
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            50,
            {
                "emotional": "drawn_anxious -> ragged_dignity_fraying",
                "knowledge_gained": "saw_katarina_and_helena_standing_together_in_bull_street_studio",
            },
            "Confronted Katarina and Helena together while wrestling with his colliding compulsion",
        )
        + "\n\nHe lays the damp carbon sheet on the edge of Helena's workbench, breathing steadily to keep his "
        "professional poise from cracking.\n\n"
        "RAYMOND\n"
        "Two of Madame Celeste's couriers just knocked on Marcel's Bay Street door twenty minutes ago. "
        "He kept his nerve, handed them some Charleston shipping slip, and sent them packing, so they parked "
        "down by the wharf. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_marcel_silver_bell_alibi",
            50,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_cleanly_at_bay_street_diverting_celestes_couriers",
            },
            "Marcel's Charleston forgery routine diverted Celeste's Bay Street couriers cleanly offscreen",
            trigger_id="trg_marcel_silver_bell_alibi",
            targets=["npc_marcel"],
        )
        + "\nMore importantly, Madame Celeste's banker courier just picked up a sealed cashier's check from the "
        "hotel safe for a six-thirty delivery at Oglethorpe Square. Whatever you put inside my head at noon, Miss "
        "Katarina, it is tearing me in two. Either take it out of me cleanly, or tell me what kind of war I am "
        "serving so I can at least keep my mother's roof standing by Monday."
    )

    beat_12 = {
        "turn_metadata": {
            "beat_id": 12,
            "scene_title": "The Sanctuary Matrix and the Drenched Concierge",
            "location_id": "savannah_art_restoration_studio",
            "in_world_timestamp": "2026-11-07T21:40:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from Beat 11 (20:15 -> 21:40 UTC, Saturday Nov 7, 2026); 2h 20m to midnight seal deadline, 9h 05m to Sunday dawn.",
            "why_cut_here": "Cuts the exact second Raymond exposes BOTH Celeste's 6:30 AM cashier's check aimed at Arthur Pendelton AND the human cost of Katarina's breached compulsion tearing him apart, demanding she either free him or treat him with dignity.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Helena and Katarina want the 1790 brass seal secured; Raymond wants relief from the colliding compulsion tearing his mind while saving his mother's Savannah roof.",
                    "what_if_they_fail": "Celeste's 6:30 AM cashier's check breaks Pendelton's escrow paradox and erases the Bull Street and Bay Street sanctuary charter at dawn.",
                    "why_now": "Only 2h 20m remain until midnight, and Raymond just delivered live intelligence at personal risk.",
                },
                "value_charge_flip": "stakes: personal_debt -> historic_sanctuary_charter; cleary_control: breached -> moral_reckoning",
                "active_opposition_and_clock": "Celeste's 48h clock at 33.67h/48h; Celeste's sealed cashier's check just left River Street Hotel for the 6:30 AM Oglethorpe drop.",
                "someone_behaves_badly": "Raymond breaks hotel protocol to track Katarina to Bull Street and confronts her bluntly in front of Helena instead of shrinking back into meek servitude.",
            },
            "core_problem": "IS: The 1790 seal is actually a Savannah sanctuary charter tied to Helena's own maternal line, and Celeste's 6:30 AM cashier's check is already primed to shatter Pendelton's compulsion; SHOULD: Katarina wants to keep her ruthless edge without breaking decent mortals like Raymond.",
            "pressure_and_dilemma": "Katarina holds the genuine 1790 seal AND the port deed, yet Raymond is bleeding cognitive dissonance right in front of Helena and Gabriel — forcing Katarina to decide whether to discard him, re-leash him cruelly, or release his painful loop and build an honest-dignity counter-trap.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "firing",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Fired painfully off-rhythm as Raymond's 6-hour carbon itch collided with his fresh silver-coin dread, driving him straight to Bull Street.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "firing",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Fired cleanly offscreen at Bay Street twenty minutes ago, sending Celeste's couriers away with a Charleston shipping receipt without touching Marcel's real safe.",
                },
                {
                    "trigger_id": "trg_pendelton_escrow_paradox",
                    "status": "active_latent",
                    "targets": ["npc_arthur_pendelton"],
                    "interaction_or_collision": "Now directly threatened at 6:30 AM by the sealed cashier's check Raymond saw leave the hotel safe.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "33.67h/48h elapsed. Midnight seal deadline in 2h 20m; harbor tugs and bridges lock hard at midnight.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "The 1790 brass seal and stitched vellum deed form a consecrated Savannah sanctuary charter covering Bull Street and Bay Street",
                        "Marcel's Charleston receipt cleanly deflected Celeste's couriers on Bay Street",
                        "Celeste's banker courier picked up a sealed cashier's check for 6:30 AM Oglethorpe Square",
                    ],
                    "falsely_believes": ["Celeste's only remaining card after dawn is the noon harbor lockdown"],
                    "hides": ["Quiet anger at watching Raymond suffer the split inside his head, paired with hope Katarina handles him differently than she used to"],
                    "must_not_know": ["Celeste already summoned an Old-World Council tribunal vessel anchored off Tybee Light"],
                    "nested_tom": ["Gabriel watches Helena gauge how Katarina treats a wounded mortal pawn"],
                },
                "npc_helena": {
                    "knows": [
                        "Her great-grandmother's name sits on the 1790 Savannah sanctuary charter alongside the authentic brass seal",
                        "Celeste's cashier's check is headed for Arthur Pendelton at 6:30 AM",
                        "Katarina's earlier compulsion on Raymond Cleary is causing him genuine distress",
                    ],
                    "falsely_believes": ["The sanctuary charter alone might stop Celeste if presented properly at Oglethorpe Square"],
                    "hides": ["Fierce determination to keep the brass seal and vellum deed inside her own canvas portfolio"],
                    "must_not_know": ["Celeste's offshore tribunal vessel is already waiting for Sunday noon"],
                    "nested_tom": ["Helena expects Katarina to show whether freeing Marcel was a fluke or a real turn"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Two identical women stand inside the Bull Street studio holding an antique brass seal",
                        "Marcel turned Celeste's couriers away on Bay Street with a Charleston slip",
                        "Celeste's banker picked up a 6:30 AM cashier's check from the hotel safe",
                    ],
                    "falsely_believes": ["Katarina used elite psychological conditioning on him at noon"],
                    "hides": ["Genuine terror that losing his hotel job will leave his mother's Savannah roof leaking through winter"],
                    "must_not_know": ["Vampires exist", "What the 1790 sanctuary charter means"],
                    "nested_tom": ["Raymond believes the gentler twin (Helena) may hold Katarina accountable if he speaks plainly"],
                },
                "npc_marcel": {
                    "knows": ["He turned Celeste's two couriers away from Bay Street cleanly twenty minutes ago"],
                    "falsely_believes": ["The dark sedan left for the night"],
                    "hides": ["He still felt a brief smooth click in his mind when the couriers asked about customs manifests"],
                    "must_not_know": ["Helena just uncovered the real 1790 brass seal and sanctuary deed on Bull Street"],
                },
                "npc_celeste": {
                    "knows": [
                        "Marcel handed her couriers another forged Charleston shipping receipt on Bay Street",
                        "Her cashier's check for Arthur Pendelton is secured for 6:30 AM",
                    ],
                    "falsely_believes": ["Raymond Cleary is simply running a lobby errand and remains cowed by the 1790 silver coin"],
                    "hides": ["The Old-World tribunal vessel enters Tybee channel at Sunday noon"],
                    "must_not_know": ["Helena and Katarina now possess the genuine 1790 brass seal and Savannah sanctuary charter", "Raymond just leaked her 6:30 AM cashier's check to Bull Street"],
                },
            },
            "cause_and_effect": "Helena opens the 1790 frame backing under raking light -> Because the authentic brass seal is stitched to a 1790 Savannah sanctuary charter in her maternal line, the stakes expand from a personal debt to district-wide sanctuary -> Raymond arrives driven by his colliding compulsion, exposing Celeste's 6:30 AM cashier's check and forcing Katarina to reckon with his dignity.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Babble in terror or faint upon seeing identical twins.",
                    "original_chosen_reaction": "Keep his concierge posture intact despite wet shoes, deliver exact actionable intelligence, and demand his dignity and his mother's roof security in blunt human terms.",
                    "new_light_reframe": "Elevates Raymond from disposable background concierge into a three-dimensional adult stakeholder whose survival matters.",
                    "voice_fingerprint_check": "Polished hospitality syntax stretched taut by working-class urgency.",
                },
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Snatch the brass seal out of Helena's hands and order her to run.",
                    "original_chosen_reaction": "Read the Latin sanctuary line carefully beside Helena and instantly grasp Celeste's larger institutional endgame.",
                    "new_light_reframe": "Respects Helena's ownership of the workbench and deepens the historical worldbuilding.",
                    "voice_fingerprint_check": "Historical literacy, crisp strategic synthesis, restrained tone.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sees the exact architecture of Celeste's trap snapping into focus while Raymond's quiet dignity pricks an old habit of treating mortals as chess pieces.",
                    "whole_life_pressure": "Two hours and twenty minutes until midnight harbor lockdown seals the bridges.",
                    "sensory_perceptions": {
                        "sight": "The dark brass octagon shining beside 1790 vellum and rainwater pooling off Raymond's umbrella.",
                        "hearing": "Rain steady on the skylight and the low hum of the studio heater.",
                        "touch_and_kinesthetics": "Cool night draft blowing through the cracked alley door.",
                        "smell": "Turpentine, wet wool, old parchment, and crushed vervain.",
                        "taste": "Clean copper-sharp night air.",
                    },
                    "triggered_memories": ["Signing a sanctuary boundary stone in Prague two centuries ago before burning her own safe house to escape."],
                    "emotions": {
                        "surface_emotion": "cool_calculating_command",
                        "hidden_underlying_emotion": "fierce_exhilaration_at_the_sanctuary_twist_and_quiet_respect_for_raymond",
                    },
                    "needs": ["Relieve Raymond's colliding dread loop while still blocking Celeste's midnight harbor wire", "Protect the 1790 seal and deed until dawn"],
                    "intentions": "Await player move back at Forsyth Square with Raymond and the recovered seal.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce artisan pride at discovering her grandmother's studio is literally consecrated historic sanctuary.",
                    "whole_life_pressure": "Needs to pack the brass seal and vellum deed in acid-free tissue so damp air does not curl the 1790 ink.",
                    "sensory_perceptions": {
                        "sight": "Her great-grandmother's surname inked neatly under the 1790 Latin notary seal.",
                        "hearing": "Raymond's rain-drenched raincoat dripping steadily onto the studio concrete.",
                        "touch_and_kinesthetics": "Heavy cold brass weight resting against her archival tissue.",
                        "smell": "Linseed oil, damp wool, and bitter vervain from her workbench jar.",
                        "taste": "Dry studio dust.",
                    },
                    "triggered_memories": ["Her grandmother insisting she never sell the Bull Street lease, saying the floorboards held old promises."],
                    "emotions": {
                        "surface_emotion": "sharp_protective_wonder",
                        "hidden_underlying_emotion": "quiet_resolve_to_stand_beside_katarina_only_if_she_treats_raymond_fairly",
                    },
                    "needs": ["Wrap the seal and deed safely in her portfolio", "See Katarina heal Raymond's frayed mind cleanly"],
                    "intentions": "Pack the 1790 artifacts carefully and walk everyone back to the consecrated Forsyth townhouse.",
                    "internal_monologue": "My grandmother knew something about these floorboards. And look at this poor hotel concierge shivering on my rug. Fix his head cleanly, Katarina, before we move one more piece.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Centuries of sanctuary lore click together; he realizes Celeste is trying to wipe out every safe harbor Katarina could ever hold.",
                    "whole_life_pressure": "His wet leather boots are tracking rain across Helena's clean studio floor.",
                    "sensory_perceptions": {
                        "sight": "Yellow raking light gilding the brass crest and Helena's steady fingers wrapping acid-free tissue.",
                        "hearing": "Distant river tug horn sounding past Bay Street.",
                        "touch_and_kinesthetics": "Cool oak door edge braced under his left shoulder.",
                        "smell": "Varnish, wet wool, and river salt.",
                        "taste": "Cold evening mist.",
                    },
                    "triggered_memories": ["Watching an Old-World envoy burn a sanctuary charter in Charleston in 1894 to flush out a rival house."],
                    "emotions": {
                        "surface_emotion": "taut_strategic_clarity",
                        "hidden_underlying_emotion": "deep_pride_in_helena_and_silent_test_of_katarinas_next_choice",
                    },
                    "needs": ["Move the 1790 seal inside consecrated Forsyth walls immediately", "Help Katarina disarm Celeste's dawn cashier's check"],
                    "intentions": "Watch the alley while Helena packs the seal and escort Raymond back to Forsyth Square to resolve his compulsion.",
                    "internal_monologue": "A 1790 sanctuary charter in Helena's own line. That changes the entire board. Now let us get out of this alley and see how Katarina settles her debt with Cleary.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Painful tug-of-war between silver-coin dread and trg_cleary_harbor_bell_loop leaves him exhausted yet lucid.",
                    "whole_life_pressure": "Must be back behind the River Street Hotel desk before the 11 PM night auditor checks the roster.",
                    "sensory_perceptions": {
                        "sight": "Warm yellow task lamp cutting across gilt frames and a gleaming brass octagon.",
                        "hearing": "Quiet click of archival paper folding around the brass plate.",
                        "touch_and_kinesthetics": "Cold wet socks inside polished oxfords.",
                        "smell": "Paint solvent, cedar, and sharp meadow herbs.",
                        "taste": "Dry exhaustion.",
                    },
                    "triggered_memories": ["His mother sitting at her kitchen table circling roofer estimates in red pen."],
                    "emotions": {
                        "surface_emotion": "strained_formal_frankness",
                        "hidden_underlying_emotion": "humiliation_at_losing_control_and_hope_for_relief",
                    },
                    "needs": ["Have the painful compulsion removed", "Secure the deposit for his mother's Savannah roof without getting fired"],
                    "intentions": "Follow Katarina back toward Forsyth Square if she promises to clear the fog out of his head before 11 PM.",
                    "internal_monologue": "I delivered the carbon, I warned them about Oglethorpe Square, and now I just want my head quiet and my mother's rafters dry.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Feels a strange brief echo of trg_marcel_silver_bell_alibi fading after successfully deflecting Celeste's couriers.",
                    "whole_life_pressure": "Needs to mop a small puddle beside the cellar drainage grate before vinyl crates soak.",
                    "sensory_perceptions": {
                        "sight": "Empty cobblestones visible through the high iron cellar vent.",
                        "hearing": "Soft vinyl crackle after he switches the Bill Evans record back on low.",
                        "touch_and_kinesthetics": "Warm linen towel drying his palms.",
                        "smell": "Cedar dust and espresso.",
                        "taste": "Bitter roast coffee.",
                    },
                    "triggered_memories": ["Handling pushy estate buyers alongside Claire with a cool smile and locked safe."],
                    "emotions": {
                        "surface_emotion": "wry_steadied_grit",
                        "hidden_underlying_emotion": "protective_anxiety_for_helena_waiting_for_her_text",
                    },
                    "needs": ["Hear from Helena that she is safe inside Forsyth Square"],
                    "intentions": "Keep the cellar locked until dawn and stay awake by the back desk waiting for Helena's signal.",
                    "internal_monologue": "Two suits in wool coats walked down my stairs asking about manifests, got a Charleston receipt, and left grumbling. Stay sharp, Helena.",
                    "offscreen_activity": "Having cleanly diverted Celeste's two couriers with his Charleston shipping slip, Marcel texts Helena that Bay Street is quiet for the moment and stays on guard by his locked safe.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Confident impatience as midnight approaches.",
                    "whole_life_pressure": "Must confirm the Tybee Light anchorage signal with her Old-World Council courier at midnight.",
                    "sensory_perceptions": {
                        "sight": "Port cranes glowing amber through wet fog along the Savannah River.",
                        "hearing": "Low horn of a coastal freighter entering the channel.",
                        "touch_and_kinesthetics": "Silk cuff resting on the mahogany windowsill.",
                        "smell": "River silt and fine cognac.",
                        "taste": "Dry aged brandy.",
                    },
                    "triggered_memories": ["Reading the original 1790 Savannah sanctuary registry in London before sailing south."],
                    "emotions": {
                        "surface_emotion": "cool_aristocratic_certainty",
                        "hidden_underlying_emotion": "sharp_hunger_to_erase_katarinas_last_safe_haven",
                    },
                    "needs": ["Receive midnight harbor confirmation from the lobby desk", "Force Katarina's hand at 6:45 AM"],
                    "intentions": "Descend to the River Street lobby just before midnight to collect her port-authority envoy's dispatch from Raymond Cleary.",
                    "internal_monologue": "Two hours until midnight closes the bridges. By noon tomorrow the tribunal cutter docks off Tybee and Savannah's old sanctuary charter will be ash.",
                    "offscreen_activity": "Celeste reviews the Tybee Light anchorage code in her River Street suite, unaware that Raymond has already warned Katarina about her 6:30 AM cashier's check.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_12_script},
        "player_handoff": {
            "active_dilemma": "Helena holds the genuine 1790 brass seal and Savannah sanctuary charter, while Raymond Cleary stands drenched on her rug begging for relief from the colliding compulsion tearing him apart and warning that Celeste's 6:30 AM cashier's check is primed to shatter Arthur Pendelton's escrow paradox.",
            "prompt": "How does Katarina settle her debt with Raymond Cleary back at Forsyth Square, and what move does she make in the quiet hour left before midnight?",
        },
    }

    # =========================================================================
    # BEAT 13: Forsyth Square Townhouse - Cleary's Vesper Swap (New Trigger #2)
    #          & Charged Adult Southern Gothic Intimacy (50% Literary Subtext)
    # =========================================================================
    move_13 = (
        "Advance seventy-five minutes to 10:55 PM inside the consecrated Forsyth Square townhouse. First, in the "
        "front foyer, I count out four thousand dollars in crisp bills into Raymond Cleary's palm for his mother's "
        "Savannah roof repair, explicitly dissolve his painful six-hour carbon loop so the silver-coin dread drains "
        "out of his chest, and replace it with a clean, dignity-preserving conditional trigger: whenever Celeste "
        "demands midnight harbor clearance at River Street, his sharp concierge poise holds as he hands her a "
        "decoy Tybee launch sheet while quietly routing her port-authority envoy straight to the consecrated Forsyth "
        "parlor bell instead of the docks, EXCEPT if Celeste speaks his mother's name 'Evelyn' or the cathedral "
        "bells finish striking twelve before he seals the envelope, his protective instinct overrides the bluff and "
        "he locks the hotel ledger in the vault. Once Raymond leaves steadied and Helena heads downstairs to "
        "photograph the 1790 deed under raking light, I walk upstairs into the rain-lit gallery where Gabriel is "
        "setting the unburned 1919 letter on the writing desk, step smoothly inside his arm's reach, and ask him "
        "softly whether he still believes I only ever stay in a room while the fire escape stays open."
    )

    beat_13_script = (
        "INT. FORSYTH SQUARE TOWNHOUSE FOYER - NIGHT (SATURDAY, 10:55 PM)\n\n"
        "Raymond folds the crisp cash neatly into his waistcoat, rolling his shoulders once as the tight ridge "
        "between his brows smooths away completely. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_harbor_bell_loop",
            75,
            {
                "activation_status": "active -> expired",
                "intensity_level": "explicitly_dissolved_dread_loop_relieved_with_roof_payment",
            },
            "Katarina paid for Raymond's mother's roof and cleanly expired the painful six-hour carbon loop",
            trigger_id="trg_cleary_harbor_bell_loop",
            targets=["npc_raymond_cleary"],
        )
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_vesper_ledger_swap",
            75,
            {
                "name": "Cleary's Vesper Envoy Misdirection",
                "activation_status": "active",
                "condition": "Whenever Celeste requests midnight harbor clearance telemetry at River Street Hotel, Raymond keeps crisp concierge authority, presents a decoy Tybee Island launch sheet, and quietly routes Celeste's port-authority envoy directly to the consecrated Forsyth Square parlor bell.",
                "exceptions": [
                    "Overrides immediately into locking the hotel ledger in the vault if Celeste speaks his mother's name 'Evelyn'",
                    "Overrides immediately into locking the ledger if the Savannah cathedral bells finish striking midnight before he seals the envelope",
                ],
                "hard_invariants": [
                    "Raymond retains full executive concierge pride and zero residual dread from the silver coin",
                    "His genuine relief over his mother's secured roof repair stays intact",
                ],
                "intensity_driver": "Armed for Celeste's midnight lobby briefing and Sunday morning port envoy arrival",
                "cooldown_or_timer_hours": 8.0,
            },
            "Katarina replaced the broken dread loop with a crisp, dignity-preserving envoy misdirection trigger",
            trigger_id="trg_cleary_vesper_ledger_swap",
            targets=["npc_raymond_cleary"],
        )
        + "\n\nRAYMOND\n"
        "My mother will have cedar shingles nailed down before Tuesday, and my head is clear as river glass. "
        "I will be back behind the mahogany desk before eleven, Miss Katarina. Should Madame Celeste's port "
        "envoy inquire about midnight clearances, a crisp Tybee launch chart and a courteous redirect to Forsyth "
        "Square are simply good Savannah service. "
        + sc(
            "M",
            "person_or_agent",
            "npc_raymond_cleary",
            50,
            {
                "emotional": "ragged_dignity_fraying -> steadied_grateful_composure",
                "psychological_defense": "dignity_restored_clean_vesper_swap_active",
            },
            "Freed from silver-coin dread with his mother's roof secured and clean concierge composure restored",
        )
        + "\nGood evening to you both.\n\n"
        "The front latch clicks shut. Helena lifts her canvas portfolio from the hall chair, casting one sharp, "
        "knowing glance up the mahogany stairwell before turning toward the bright kitchen.\n\n"
        "HELENA\n"
        "I am going to steep fresh vervain and photograph every Latin line of this 1790 sanctuary deed on the "
        "kitchen island. Do not start a duel upstairs before midnight.\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, 11:02 PM)\n\n"
        "One brass candle burns beside the rain-lashed tall window. Gabriel turns from the writing desk as "
        "Katarina steps close enough for her wool sleeve to brush his wrist. He does not step back. "
        + sc(
            "W",
            "location",
            "forsyth_gallery",
            50,
            {"atmosphere": "quiet_rainlit_candlelight -> charged_unshielded_intimacy"},
            "Katarina stepped inside Gabriel's guard beside the 1919 letter in the upstairs gallery",
        )
        + "\n\nGABRIEL\n"
        "Four thousand cash for a concierge's roof, an expired leash on Marcel, and an honest answer about "
        "Charleston. Keep this up, Katarina, and you are going to ruin five centuries of perfectly good cynicism.\n\n"
        "His hand lifts slowly, warm knuckles grazing the cool curve of her jawline before sliding into the dark "
        "hair at her nape, holding her gaze inches from his mouth.\n\n"
        "GABRIEL\n"
        "You want the honest answer about the fire escape? Every time we ended up in a room like this, Paris, "
        "New Orleans, Charleston, you took the heat like stolen champagne and left before sunrise could ask you "
        "for a real name. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            75,
            {
                "emotional": "quietly_unshielded -> raw_magnetic_resolve",
                "social_relational": "century_armor_dropped_offering_chosen_vulnerability",
            },
            "Closed the physical distance with Katarina and challenged her survivalist flight reflex directly",
        )
        + "\nIt was glorious, and it was hollow by noon. Tonight nobody in this house is compelled, Helena is "
        "downstairs guarding a 1790 charter, and Celeste locks the bridges in fifty-eight minutes.\n\n"
        "He draws her flush against the wool of his vest, voice dropping to a low, rough murmur against her "
        "collarbone, thumb tracing the pulse below her ear.\n\n"
        "GABRIEL\n"
        "So tell me before I kiss you, Katarina. Are you reaching for me tonight to numb the clock until dawn, "
        "or are you finally brave enough to stay in the room after the candle burns down?"
    )

    beat_13 = {
        "turn_metadata": {
            "beat_id": 13,
            "scene_title": "The Room Without a Fire Escape",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-07T23:02:00Z",
            "in_world_day_label": "Saturday, Nov 7, 2026 - 11:02 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 22 minutes",
            "calendar_check": "Advances monotonically +1h 22m from Beat 12 (21:40 -> 23:02 UTC, Saturday Nov 7, 2026); 58 minutes until midnight seal deadline and harbor bridge lock.",
            "why_cut_here": "Cuts on the razor edge of consenting adult sensual intimacy (50% non-graphic literary subtext): Gabriel's fingers at Katarina's nape, asking whether she is taking him as another survivalist distraction or risking real vulnerability before midnight.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gabriel wants Katarina to choose authentic presence rather than hollow survivalist pleasure before he lowers his last wall; Katarina wants both strategic mastery over Celeste and the one connection she never burned.",
                    "what_if_they_fail": "They repeat the century-old cycle of exhilarating escape followed by hollow exile.",
                    "why_now": "Fifty-eight minutes remain before Celeste's midnight deadline locks every Savannah bridge.",
                },
                "value_charge_flip": "cleary_trap: cracked -> surgically_rebuilt; intimacy: guarded_history -> unshielded_threshold",
                "active_opposition_and_clock": "Celeste's 48h clock at 35.03h/48h; 58 minutes to midnight bridge closure; 7h 43m to Arthur Pendelton's 6:45 AM Sunday dawn confrontation.",
                "someone_behaves_badly": "Helena teases them bluntly from the bottom of the stairwell before walking off with the 1790 deed, refusing to play polite chaperone.",
            },
            "core_problem": "IS: Centuries of ruthless hedonism taught Katarina to take pleasure without ever trusting anyone after dawn; SHOULD: Staying to fight beside Gabriel and Helena requires risking real vulnerability instead of a velvet exit.",
            "pressure_and_dilemma": "Katarina just proved she can design smarter, cleaner traps without breaking people like Raymond; now she faces the harder test of letting Gabriel close without hiding behind an escape hatch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_cleary_harbor_bell_loop",
                    "status": "expired_explicitly",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Explicitly dissolved by Katarina in the foyer after paying for Raymond's mother's roof repair, removing his silver-coin dread collision.",
                },
                {
                    "trigger_id": "trg_cleary_vesper_ledger_swap",
                    "status": "active_latent",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Newly planted on Raymond Cleary; primed for Celeste's midnight River Street briefing and Sunday morning port envoy arrival.",
                },
                {
                    "trigger_id": "trg_pendelton_escrow_paradox",
                    "status": "active_latent",
                    "targets": ["npc_arthur_pendelton"],
                    "interaction_or_collision": "Armed for 6:45 AM Sunday dawn at Oglethorpe Square; directly in the path of Celeste's 6:30 AM cashier's check.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant while Marcel holds his locked Bay Street safe overnight.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "active_latent",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "35.03h/48h elapsed. Midnight bridge lock hits in 58 minutes.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina paid four thousand dollars for Raymond's mother's roof, dissolved the painful dread loop, and built a clean Vesper swap",
                        "Helena is photographing the 1790 sanctuary deed downstairs",
                        "Katarina just stepped directly inside his reach beside the unburned 1919 letter",
                    ],
                    "falsely_believes": ["Katarina might still pull back behind a sharp joke the second he names the fire escape"],
                    "hides": ["How terrifyingly steady his devotion to her remains after a hundred and forty years"],
                    "must_not_know": ["Celeste's offshore tribunal vessel is already steaming toward Tybee Light for Sunday noon"],
                    "nested_tom": ["Gabriel knows Katarina understands he is asking for real loyalty past sunrise, not a midnight distraction"],
                },
                "npc_helena": {
                    "knows": [
                        "Katarina paid Raymond honestly and cleared his dread before setting the clean redirect",
                        "The 1790 sanctuary charter covers both Bull Street and Bay Street",
                        "Gabriel and Katarina are upstairs beside the 1919 letter",
                    ],
                    "falsely_believes": ["Photographing the sanctuary deed and emailing copies to Marcel gives them an airtight legal counter at dawn"],
                    "hides": ["Genuine respect for how Katarina handled Raymond's dignity in the foyer"],
                    "must_not_know": ["Arthur Pendelton's exact Emory tuition exception"],
                    "nested_tom": ["Helena knows Gabriel and Katarina have a century of unfinished business to settle before sunrise"],
                },
                "npc_raymond_cleary": {
                    "knows": [
                        "Four thousand dollars in his pocket guarantees his mother's Savannah roof gets fixed by Tuesday",
                        "He is back behind the River Street desk before the 11 PM auditor arrives",
                    ],
                    "falsely_believes": ["Routing Celeste's port envoy to Forsyth Square with a crisp Tybee sheet is master-class concierge diplomacy"],
                    "hides": ["Deep relief that the knot behind his ribs is completely gone"],
                    "must_not_know": ["Vampires exist", "Celeste already knows his mother's name is Evelyn on his HR emergency form"],
                },
                "npc_marcel": {
                    "knows": ["Helena texted that she is safe inside Forsyth Square with something big from her studio"],
                    "falsely_believes": ["They have the upper hand legally before Arthur Pendelton opens at dawn"],
                    "hides": ["He is making a second pot of espresso to stay awake until sunrise"],
                    "must_not_know": ["The 1790 seal is a supernatural sanctuary charter"],
                },
                "npc_celeste": {
                    "knows": ["Midnight is fifty-eight minutes away and Katarina has not surrendered the 1790 seal"],
                    "falsely_believes": ["Raymond Cleary is cowed and waiting quietly at the lobby desk to hand over clean harbor telemetry"],
                    "hides": ["She plans to lock Savannah's bridges at midnight and file Pendelton's foreclosures at 6:45 AM"],
                    "must_not_know": ["Raymond's dread loop was expired and replaced by trg_cleary_vesper_ledger_swap"],
                },
            },
            "cause_and_effect": "Katarina pays for Raymond's roof, expires the painful dread loop, and plants the cleaner Vesper envoy swap -> Because Gabriel watches her choose real dignity over cheap control three times in one night, his century-old shield drops in the rain-lit gallery -> He draws her close beside the 1919 letter and challenges her to stay past sunrise instead of treating pleasure as an escape.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver breathless gothic romance clichés or lose all skepticism instantly.",
                    "original_chosen_reaction": "Name the exact hollowness of their past escapes ('stolen champagne... hollow by noon') while holding her gently and demanding real presence past sunrise.",
                    "new_light_reframe": "Anchors adult romantic intimacy in hard-won character truth and the unspoken gulf between hollow thrill and authentic connection.",
                    "voice_fingerprint_check": "Dry historical cadence melting into quiet, earned gravity; zero melodrama.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "obvious_cliche_reaction": "Grovel gratefully or vanish without agency.",
                    "original_chosen_reaction": "Fold the roof money with composed self-respect and step back into his concierge authority.",
                    "new_light_reframe": "Pays off his whole-life pressure (mother's roof) cleanly while setting up Beat 16's envoy misdirection.",
                    "voice_fingerprint_check": "Crisp Savannah hospitality register, proud and grounded.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Every survivalist instinct warns that staying after dawn makes her breakable, yet Gabriel's warmth feels steadier than five centuries of running.",
                    "whole_life_pressure": "Fifty-eight minutes until Celeste's midnight seal deadline expires.",
                    "sensory_perceptions": {
                        "sight": "Amber candle flame reflecting in Gabriel's dark irises inches away and rain streaming down the tall glass.",
                        "hearing": "Low rumble of Savannah thunder and the steady rhythm of his voice at her throat.",
                        "touch_and_kinesthetics": "Warmth of his fingers in the hair at her nape and rough wool pressed against her waist.",
                        "smell": "Cedar wool, beeswax, rain, and faint rye.",
                        "taste": "Warm night air parted between them.",
                    },
                    "triggered_memories": ["Slipping out of a New Orleans balcony at 4 AM in 1919 before Gabriel woke, convincing herself freedom meant staying untouchable."],
                    "emotions": {
                        "surface_emotion": "still_velvet_charge",
                        "hidden_underlying_emotion": "unfamiliar_hunger_to_stop_running_even_if_it_costs_armor",
                    },
                    "needs": ["Answer Gabriel's challenge honestly", "Hold her ground when midnight strikes"],
                    "intentions": "Await player move on consenting intimacy before midnight.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Hundred years of guarded longing finally meets real evidence that Katarina can choose loyalty.",
                    "whole_life_pressure": "Dawn confrontation at Oglethorpe Square is under eight hours away.",
                    "sensory_perceptions": {
                        "sight": "Candlelight tracing the curve of Katarina's mouth and collarbone.",
                        "hearing": "Rain soft on the slate roof above the gallery.",
                        "touch_and_kinesthetics": "Silk hair against his fingers and the steady pulse warming his thumb below her ear.",
                        "smell": "Jasmine oil, damp wool, and beeswax.",
                        "taste": "Clean evening warmth.",
                    },
                    "triggered_memories": ["Waking in Paris in 1889 to an empty silk pillow and an unsigned rail ticket."],
                    "emotions": {
                        "surface_emotion": "low_unhurried_intensity",
                        "hidden_underlying_emotion": "fierce_hope_tempered_by_old_memory_of_empty_mornings",
                    },
                    "needs": ["Hear her choose to stay without a back door", "Close the last inch between them honestly"],
                    "intentions": "Wait one heartbeat for Katarina's answer, ready to meet her fully if she chooses real presence.",
                    "internal_monologue": "Do not hand me another velvet exit, Katarina. Stay in this room with the candle burning and let me remember what we could have been without the smoke.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Absorbed in true craft flow as she photographs and transcribes the 1790 Latin sanctuary charter.",
                    "whole_life_pressure": "Phone battery is now charging on the kitchen counter while she emails encrypted backups to Marcel.",
                    "sensory_perceptions": {
                        "sight": "Crisp macro focus revealing 1790 notary signatures under the kitchen pendant light.",
                        "hearing": "Kettle whistling low over fresh vervain leaves.",
                        "touch_and_kinesthetics": "Warm ceramic mug beside her camera lens.",
                        "smell": "Steeped vervain and lemon peel.",
                        "taste": "Bitter hot tisane.",
                    },
                    "triggered_memories": ["Working past midnight in conservation grad school on a fragile colonial map, losing track of hours in pure focus."],
                    "emotions": {
                        "surface_emotion": "absorbed_lucid_calm",
                        "hidden_underlying_emotion": "quiet_gratitude_for_craft_that_cannot_be_faked",
                    },
                    "needs": ["Finish high-resolution scans of the 1790 deed before midnight", "Send Marcel a clean digital copy"],
                    "intentions": "Archive every line of the sanctuary charter and alert upstairs the instant midnight passes or Arthur's office messages.",
                    "internal_monologue": "Three Latin clauses, two witness seals, and my great-grandmother's estate line. Let them sort out a hundred years upstairs while I make sure Celeste cannot burn this proof.",
                    "offscreen_activity": "Downstairs in the bright kitchen, Helena photographs the 1790 sanctuary deed under raking light, emails backup scans to Marcel, and monitors her studio inbox.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "New trg_cleary_vesper_ledger_swap settles seamlessly into his professional concierge competence.",
                    "whole_life_pressure": "Night auditor walks through the lobby at 11:05 PM.",
                    "sensory_perceptions": {
                        "sight": "Polished marble lobby quiet under brass sconces.",
                        "hearing": "Elevator gears humming softly on the upper floors.",
                        "touch_and_kinesthetics": "Thick cash envelope safe inside his waistcoat.",
                        "smell": "Lemon polish and hot lobby coffee.",
                        "taste": "Fresh peppermint.",
                    },
                    "triggered_memories": ["Handing his mother her first mortgage-free tax receipt five years ago."],
                    "emotions": {
                        "surface_emotion": "crisp_executive_poise",
                        "hidden_underlying_emotion": "deep_steady_relief",
                    },
                    "needs": ["Prepare the decoy Tybee Island launch chart cleanly before Celeste descends at midnight"],
                    "intentions": "Stamp the Tybee harbor sheet neatly and set the Forsyth Square address card beneath his blotter for the port envoy.",
                    "internal_monologue": "Eleven on the dot, auditor happy, roof paid for, and my head finally belongs to me again. Now let Madame Celeste come down for her midnight ledger.",
                    "offscreen_activity": "Raymond slips smoothly back behind the River Street Hotel desk at 10:59 PM, preparing the decoy Tybee launch chart ahead of Celeste's midnight check.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Preparing to escalate her 48-hour clock at the stroke of midnight.",
                    "whole_life_pressure": "Must dispatch her port-authority envoy to lock Savannah's bridges and check the Tybee channel.",
                    "sensory_perceptions": {
                        "sight": "Mantle clock hands creeping toward eleven-thirty.",
                        "hearing": "Rain lessening into wet river fog.",
                        "touch_and_kinesthetics": "Gloved hand smoothing her slate wool coat.",
                        "smell": "French iris and damp river stone.",
                        "taste": "Dry cognac.",
                    },
                    "triggered_memories": ["Closing the Marseille customs chain at midnight in 1794."],
                    "emotions": {
                        "surface_emotion": "icy_precision",
                        "hidden_underlying_emotion": "cold_determination_to_force_dawn_surrender",
                    },
                    "needs": ["Verify midnight bridge closures through Raymond's desk", "Prepare for Arthur Pendelton at 6:45 AM"],
                    "intentions": "Descend to the lobby at 11:55 PM to collect midnight harbor telemetry and dispatch her port envoy.",
                    "internal_monologue": "No brass seal on my table by midnight. Very well, Katarina. Let us see how long your consecrated parlor holds once the bridges close and Arthur Pendelton stamps both deeds at sunrise.",
                    "offscreen_activity": "Celeste dons her gloves in her River Street suite, waiting for the stroke of midnight to tighten her harbor lockdown.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_13_script},
        "player_handoff": {
            "active_dilemma": "With Raymond freed and re-armed, Helena securing the 1790 charter downstairs, and fifty-eight minutes left before midnight locks the bridges, Gabriel holds Katarina close in the candlelit gallery asking whether she is reaching for hollow escape or finally choosing to stay past sunrise.",
            "prompt": "How does Katarina answer Gabriel across the final inch between them as midnight approaches?",
        },
    }

    # =========================================================================
    # BEAT 14: Crisp HBO Fade-to-Black -> Midnight Aftermath & Dawn Alarm (12:05 AM Sun)
    # =========================================================================
    move_14 = (
        "I lay my palm flat over his steady heartbeat without a single clever dodge, tell him quietly that the "
        "fire escape is bolted tonight and I am staying through sunrise on my own terms, and pull him down to kiss "
        "me as the candle burns low, letting the hour pass cleanly until midnight strikes across Forsyth Square."
    )

    beat_14_script = (
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SATURDAY, 11:03 PM)\n\n"
        "Gabriel exhales once against her mouth, all century-old restraint giving way to slow, deliberate heat as "
        "his hand slides along her waist and draws her back toward the candlelit alcove.\n\n"
        "FADE OUT.\n\n"
        "FADE IN:\n\n"
        "INT. FORSYTH SQUARE UPSTAIRS GALLERY - NIGHT (SUNDAY, 12:05 AM)\n\n"
        "The single brass candle sits low in melted wax. Outside, the twelfth bronze stroke of the Savannah "
        "cathedral bell fades into river fog. Gabriel buttons his white collar beside the tall window, pausing "
        "to straighten the yellowed 1919 letter where it fell beside a discarded wool coat. "
        + sc(
            "M",
            "person_or_agent",
            "npc_gabriel",
            50,
            {
                "emotional": "raw_magnetic_resolve -> quiet_unshakeable_steadiness",
                "social_relational": "intimate_alliance_sealed_without_escape_hatch",
            },
            "Shared unguarded consenting intimacy with Katarina and crossed midnight with her still in the room",
        )
        + "\n\nGABRIEL\n"
        "Twelve strokes. The bridges just closed, Celeste did not get her brass seal, and you are still sitting "
        "on my window ledge instead of half a mile down Highway 17. "
        "Do not look smug, Katarina. I am still deciding whether staying was the bravest thing you have done "
        "since 1919 or the most dangerous.\n\n"
        "He picks up her silk scarf from the chair back and drapes it lightly over her shoulder, lingering one "
        "quiet second before footsteps climb fast up the mahogany stairs.\n\n"
        "Three sharp knocks strike the landing door. Helena pushes it open a sensible six inches, holding up "
        "her glowing phone screen without stepping inside.\n\n"
        "HELENA\n"
        "Good, everybody is decent and nobody jumped out a window. Midnight just hit, and my phone lit up twice "
        "in ninety seconds. First text is from Marcel: Savannah port patrol just swung the Talmadge Bridge "
        "checkpoint barriers down and river launches stopped clearing the slips. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "36h_of_48h_midnight_deadline_passed_bridges_and_slips_sealed",
            },
            "Midnight passed without seal surrender; Celeste escalated harbor lockdown at the 36-hour mark",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + "\n\nShe steps one pace onto the landing rug, tilting the bright phone toward both of them. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            25,
            {
                "emotional": "absorbed_lucid_calm -> razor_alert",
                "knowledge_gained": "bridges_locked_at_midnight_and_pendelton_clerk_confirmed_dawn_foreclosure_slot",
            },
            "Received midnight texts confirming bridge lockdown and Pendelton's 6:45 AM filing schedule",
        )
        + "\n\nHELENA\n"
        "Second message is from Arthur Pendelton's junior paralegal, who happens to take oil-painting night classes "
        "at my studio. She stayed late finishing deed packets and texted to warn me Madame Celeste booked six "
        "forty-five sharp tomorrow morning at Oglethorpe Square, right after a private banker drop at six-thirty. "
        "She says Pendelton looked gray around the gills when he saw the Geneva folder, yet still swore he was "
        "filing both liens if his morning courier cleared.\n\n"
        "Gabriel's eyes cut cleanly from Helena's glowing phone to Katarina, dry focus returning over the quiet "
        "warmth still in his posture.\n\n"
        "GABRIEL\n"
        "Six hours and forty minutes until Oglethorpe Square opens its brass doors, and twelve hours until Celeste "
        "seals Savannah completely at Sunday noon. We have the real 1790 brass seal, we have the sanctuary charter, "
        "and we know Celeste's six-thirty banker is walking straight at Pendelton's weak spot. "
        "Sleep three hours or plan through the rain, Katarina, because at six forty-five we walk into that law "
        "office together."
    )

    beat_14 = {
        "turn_metadata": {
            "beat_id": 14,
            "scene_title": "Twelve Strokes After Candlelight",
            "location_id": "forsyth_gallery",
            "in_world_timestamp": "2026-11-08T00:05:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 12:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 3 minutes",
            "calendar_check": "Advances monotonically +1h 03m across midnight from Saturday Nov 7 23:02 UTC to Sunday Nov 8 00:05 UTC; 36.08h/48h on Celeste's clock (11h 55m until Sunday noon).",
            "why_cut_here": "Executes a crisp HBO fade-to-black across the intimate hour straight into 12:05 AM Sunday psychological aftermath, then snaps immediately back into high-stakes plot urgency as midnight locks the bridges and Arthur Pendelton's paralegal confirms the 6:30/6:45 AM dawn vise.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants to crush their escape routes at midnight and force dawn foreclosures; Helena, Gabriel, and Katarina want to survive the 6:45 AM Oglethorpe ambush without losing the 1790 seal.",
                    "what_if_they_fail": "Arthur Pendelton's Emory tuition exception trips at 6:30 AM and both properties are stripped before noon.",
                    "why_now": "Midnight just struck: bridges are sealed and only 6h 40m remain before Oglethorpe Square opens.",
                },
                "value_charge_flip": "relational_trust: risked -> forged; physical_exit: open -> sealed_at_midnight",
                "active_opposition_and_clock": "Celeste's 48h clock just fired at 36h/48h (Sunday 12:05 AM); bridges and slips locked; 6h 40m to Oglethorpe Square dawn showdown.",
                "someone_behaves_badly": "Helena cracks a dry remark through the six-inch door gap right after midnight, refusing to pretend she did not notice what happened upstairs.",
            },
            "core_problem": "IS: Katarina finally stayed through midnight and lowered her armor with Gabriel, and in return Celeste slammed every Savannah bridge shut and aimed her 6:30 AM banker straight at Arthur Pendelton's tuition exception; SHOULD: Katarina wants her newfound solidarity to beat Celeste's institutional sledgehammer.",
            "pressure_and_dilemma": "No bridges remain open to run; Katarina must walk openly into Oglethorpe Square at Sunday dawn alongside Helena and Gabriel knowing Celeste is about to spring the exact exception built into Pendelton's mind.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "36.08h/48h elapsed. Midnight deadline passed without seal handover; Celeste locked Talmadge Bridge checkpoints and river slips.",
                },
                {
                    "trigger_id": "trg_cleary_vesper_ledger_swap",
                    "status": "active_latent",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Just survived midnight intact at River Street Hotel: Raymond handed Celeste the decoy Tybee sheet before the twelfth bell finished and is now poised to misroute her port envoy at sunrise.",
                },
                {
                    "trigger_id": "trg_pendelton_escrow_paradox",
                    "status": "active_latent",
                    "targets": ["npc_arthur_pendelton"],
                    "interaction_or_collision": "Primed for 6:45 AM Sunday; Pendelton's paralegal just confirmed the 6:30 AM banker drop threatening its Emory tuition exception.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant while Marcel monitors the bridge lockdown news from his locked Bay Street cellar.",
                },
            ],
            "who_knows_what": {
                "npc_gabriel": {
                    "knows": [
                        "Katarina stayed through midnight with him honestly instead of slipping out",
                        "Talmadge Bridge checkpoints and river slips just sealed at midnight",
                        "Pendelton's paralegal confirmed the 6:30 AM banker drop ahead of Celeste's 6:45 AM slot",
                    ],
                    "falsely_believes": ["Walking into Oglethorpe Square together with the 1790 sanctuary charter will force Celeste onto the defensive"],
                    "hides": ["Quiet awe at feeling zero impulse to guard his back around Katarina for the first time in a century"],
                    "must_not_know": ["Celeste's Old-World Council tribunal vessel arrives off Tybee Light at Sunday noon"],
                    "nested_tom": ["Gabriel sees Katarina already calculating how to turn the 1790 port deed exception against Celeste's cashier's check"],
                },
                "npc_helena": {
                    "knows": [
                        "Bridges and slips locked at midnight",
                        "Her night-class student (Pendelton's paralegal) warned her about the 6:30 AM banker courier and 6:45 AM Geneva filing",
                        "Her encrypted scans of the 1790 sanctuary deed are already backed up in Marcel's inbox",
                    ],
                    "falsely_believes": ["Pendelton is acting solely under financial pressure rather than also carrying a conditional compulsion"],
                    "hides": ["Fierce nervousness about walking face-to-face into a legal ambush against a 420-year-old envoy at dawn"],
                    "must_not_know": ["The exact conditional clauses Katarina planted inside Arthur Pendelton"],
                    "nested_tom": ["Helena sees something fundamental settled between Gabriel and Katarina upstairs"],
                },
                "npc_marcel": {
                    "knows": ["Savannah bridges locked at midnight and Helena sent him crisp scans of a 1790 Savannah sanctuary deed"],
                    "falsely_believes": ["A historic sanctuary charter is an ironclad municipal property covenant"],
                    "hides": ["He printed three hard copies of the 1790 deed on his cellar laser printer just in case"],
                    "must_not_know": ["Vampires exist"],
                },
                "npc_raymond_cleary": {
                    "knows": ["He sealed and handed Madame Celeste the decoy Tybee launch chart at 11:58 PM before the cathedral bells finished striking twelve"],
                    "falsely_believes": ["His smooth service kept River Street running without incident"],
                    "hides": ["He already slid the Forsyth Square address card into the morning port-envoy welcome packet"],
                    "must_not_know": ["Celeste's courier is delivering a cashier's check to Oglethorpe Square at 6:30 AM"],
                },
                "npc_celeste": {
                    "knows": ["Midnight passed with no seal; bridges and slips are now sealed under her 36-hour checkpoint"],
                    "falsely_believes": ["Raymond's Tybee Island launch chart is authentic and Katarina may try a dawn run toward Tybee Sound"],
                    "hides": ["Her port-authority envoy is scheduled to collect final orders at River Street at 6:15 AM before meeting the Tybee tribunal vessel"],
                    "must_not_know": ["Helena's studio paralegal leaked her 6:30 AM banker schedule", "Raymond primed her port envoy to go to Forsyth Square instead of Tybee"],
                },
            },
            "cause_and_effect": "Katarina chooses consenting presence with Gabriel across the midnight fade-to-black -> Because midnight passes without surrendering the 1790 seal, Celeste locks Savannah's bridges at the 36-hour mark -> Helena brings word from Pendelton's paralegal confirming the 6:30/6:45 AM Oglethorpe ambush, forcing a direct dawn confrontation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gabriel",
                    "obvious_cliche_reaction": "Deliver a mushy post-coital monologue swearing eternal devotion.",
                    "original_chosen_reaction": "Button his collar beside the window, drape her scarf over her shoulder with understated warmth, and joke dryly about Highway 17 before locking back into dawn tactics.",
                    "new_light_reframe": "Matches crisp HBO prestige aftermath: deep emotional shift communicated through quiet posture and dry wit.",
                    "voice_fingerprint_check": "Understated, wry, tactile, zero sentimentality.",
                },
                {
                    "character_id": "npc_helena",
                    "obvious_cliche_reaction": "Apologize awkwardly and retreat down the stairs blushing.",
                    "original_chosen_reaction": "Crack a crisp six-inch-door joke and deliver concrete paralegal intelligence immediately.",
                    "new_light_reframe": "Grounds the midnight shift in practical real-world social ties (her painting student working at Pendelton's firm).",
                    "voice_fingerprint_check": "Brisk, unembarrassed, detail-driven.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "First dawn in five centuries where staying beside someone feels like strength rather than exposure.",
                    "whole_life_pressure": "Six hours and forty minutes until Oglethorpe Square opens.",
                    "sensory_perceptions": {
                        "sight": "Melted wax pooled around a low wick and Helena's bright phone screen at the doorway.",
                        "hearing": "The final vibration of the twelfth cathedral bell dying across Forsyth Park.",
                        "touch_and_kinesthetics": "Warm silk scarf settling across her shoulder and cool night air off the window ledge.",
                        "smell": "Beeswax smoke, cedar, rain, and faint jasmine.",
                        "taste": "Warm lingering sweetness.",
                    },
                    "triggered_memories": ["Looking out at wet cobblestones from a warm room without packing a single bag."],
                    "emotions": {
                        "surface_emotion": "unhurried_satin_calm",
                        "hidden_underlying_emotion": "fierce_steady_clarity_about_what_is_worth_defending",
                    },
                    "needs": ["Prepare the dawn counter-gambit at Oglethorpe Square", "Protect Helena and Gabriel when Celeste springs the tuition check"],
                    "intentions": "Await player move to time-skip into Sunday dawn at Oglethorpe Square.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet steadiness replaces a hundred years of expecting betrayal.",
                    "whole_life_pressure": "Must make sure his tailored wool coat dries by 6:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Katarina's silhouette against the misty square lamps and Helena's phone glow in the doorway.",
                        "hearing": "Cathedral bell harmonics fading into light drizzle.",
                        "touch_and_kinesthetics": "Crisp cotton collar buttoning against his throat.",
                        "smell": "Candle wax, jasmine oil, and cold river fog.",
                        "taste": "Clean midnight air.",
                    },
                    "triggered_memories": ["The exact quiet of New Orleans before rain in 1919, except this time the chair beside him is not empty."],
                    "emotions": {
                        "surface_emotion": "dry_grounded_warmth",
                        "hidden_underlying_emotion": "unflinching_readiness_to_stand_against_celeste_at_dawn",
                    },
                    "needs": ["Coordinate the dawn walk into Oglethorpe Square with Helena and Katarina"],
                    "intentions": "Review the 1790 deed scans with Helena and Katarina before catching brief rest ahead of sunrise.",
                    "internal_monologue": "Midnight came and went and she is still right here. Now let Celeste bring her banker to Oglethorpe Square; she has no idea who is walking through that door at six forty-five.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Alert pragmatism fueled by two cups of vervain tea and her student's urgent warning.",
                    "whole_life_pressure": "Needs at least three hours of sleep or her hands will ache holding the portfolio at dawn.",
                    "sensory_perceptions": {
                        "sight": "Soft low candle flame and Gabriel's straightened 1919 letter on the writing desk.",
                        "hearing": "Distant foghorn down by the locked river slips.",
                        "touch_and_kinesthetics": "Warm phone casing gripped in her right hand.",
                        "smell": "Beeswax, warm wool, and damp pine.",
                        "taste": "Lingering bitter vervain.",
                    },
                    "triggered_memories": ["Chatting over linseed oil last Tuesday with Pendelton's paralegal about Savannah historic zoning."],
                    "emotions": {
                        "surface_emotion": "crisp_humorous_urgency",
                        "hidden_underlying_emotion": "tight_determination_not_to_lose_her_studio_at_sunrise",
                    },
                    "needs": ["Lock down the dawn strategy for Arthur Pendelton's office"],
                    "intentions": "Show them the paralegal's exact text and plan how to carry the real 1790 seal safely into Oglethorpe Square.",
                    "internal_monologue": "Well, they definitely buried the 1919 hatchet. Good, because we need both of their heads sharp when Arthur Pendelton opens his doors at six forty-five.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "trg_cleary_vesper_ledger_swap operated seamlessly at 11:58 PM before the cathedral bells finished.",
                    "whole_life_pressure": "Morning shift relief arrives at 7:00 AM so he can finally call his mother's roofer.",
                    "sensory_perceptions": {
                        "sight": "Celeste's gloved fingers slipping the decoy Tybee Island launch chart into her coat.",
                        "hearing": "Twelfth bell echoing faintly through the revolving lobby doors.",
                        "touch_and_kinesthetics": "Crisp Forsyth Square routing card tucked inside the 6:15 AM envoy folder.",
                        "smell": "Quiet hotel lobby brass polish.",
                        "taste": "Warm decaf coffee.",
                    },
                    "triggered_memories": ["Winning Savannah Hospitality Concierge of the Year in 2022."],
                    "emotions": {
                        "surface_emotion": "impeccable_calm",
                        "hidden_underlying_emotion": "quiet_pride_at_pulling_off_a_flawless_handoff",
                    },
                    "needs": ["Hand the morning port envoy the Forsyth Square routing packet cleanly at 6:15 AM"],
                    "intentions": "Complete the night ledger calmly and wait for Celeste's port envoy before sunrise.",
                    "internal_monologue": "Eleven fifty-eight, envelope sealed cleanly before the last bell, Madame Celeste pleased with her Tybee chart. At six-fifteen her port envoy gets the Forsyth Square welcome packet.",
                    "offscreen_activity": "At 11:58 PM Raymond smoothly handed Celeste the decoy Tybee Island launch sheet without tripping either exception, and prepped the Forsyth Square misdirection packet for her 6:15 AM port envoy.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Triumphant procedural focus as the 36-hour checkpoint locks every Savannah bridge.",
                    "whole_life_pressure": "Must coordinate the 6:30 AM cashier's check drop and 6:45 AM Oglethorpe signing.",
                    "sensory_perceptions": {
                        "sight": "Raymond's neatly stamped Tybee Island launch chart under her suite desk lamp.",
                        "hearing": "Distant harbor patrol sirens confirming the midnight bridge closure.",
                        "touch_and_kinesthetics": "Heavy crimson wax warrant resting inside her leather folio.",
                        "smell": "Dry parchment and coastal fog.",
                        "taste": "Cold spring water.",
                    },
                    "triggered_memories": ["Watching a hunted rival run out of bridges in Venice before sunrise."],
                    "emotions": {
                        "surface_emotion": "glacial_satisfaction",
                        "hidden_underlying_emotion": "keen_anticipation_for_dawn_at_oglethorpe",
                    },
                    "needs": ["Watch Arthur Pendelton stamp both foreclosures at 6:45 AM", "Prepare the noon Tybee tribunal warrant"],
                    "intentions": "Sleep zero minutes, review the Old-World Council tribunal warrant, and arrive at Oglethorpe Square at 6:42 AM.",
                    "internal_monologue": "Tybee Island launch chart in hand, bridges sealed at midnight, cashier's check queued for six-thirty. By seven o'clock Katarina will have nowhere left to stand.",
                    "offscreen_activity": "Celeste pockets Raymond's decoy Tybee launch chart as authentic, confirms the midnight Talmadge Bridge checkpoint lockdown, and packs her Old-World Council tribunal warrant for sunrise.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_14_script},
        "player_handoff": {
            "active_dilemma": "Midnight has locked every Savannah bridge at the 36-hour mark, and Arthur Pendelton's paralegal just confirmed Celeste's 6:30 AM banker drop ahead of the 6:45 AM foreclosure appointment.",
            "prompt": "Does Katarina fast-forward to Sunday dawn (6:45 AM) and walk openly into Oglethorpe Square with Gabriel, Helena, and the hidden 1790 brass seal?",
        },
    }

    # =========================================================================
    # BEAT 15: STRATEGIC TIME-SKIP -> Sunday Dawn at Oglethorpe Square (6:45 AM)
    #          Escrow Paradox Fires LIVE, Then Celeste Trips the Emory Exception!
    # =========================================================================
    move_15 = (
        "Fast-forward six hours and forty minutes through the rainy night to Sunday, November 8, 6:45 AM, "
        "five hours and fifteen minutes before Celeste's 48-hour harbor audit seals Savannah completely at noon. "
        "Walking openly into Arthur Pendelton's Oglethorpe Square law office beside Gabriel and Helena, with the "
        "genuine 1790 brass seal and stitched sanctuary deed concealed inside Helena's canvas portfolio, I take "
        "a calm chair opposite Celeste as Arthur opens the red-ribboned foreclosure folders, letting my "
        "seventy-two-hour historic escrow paradox fire directly in Celeste's face while watching closely for how "
        "she plays her six-thirty cashier's check."
    )

    beat_15_script = (
        "INT. PENDELTON & ASSOCIATES LAW OFFICE, OGLETHORPE SQUARE - DAWN (SUNDAY, 6:45 AM)\n\n"
        "Pale pewter dawn filters through wet live-oak leaves onto mahogany tables. Steam curls from untouched "
        "coffee cups. Celeste sits poised in charcoal cashmere across from Arthur Pendelton, who sets his brass "
        "foreclosure stamp upside down on the blotter and taps the red-ribboned Bull Street and Bay Street folders. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            50,
            {
                "activation_status": "active -> firing",
                "intensity_level": "42.75h_of_48h_sunday_dawn_foreclosure_confrontation_5h15m_to_noon",
            },
            "Time-skip reached Sunday 6:45 AM dawn (42.75h/48h); Celeste initiated foreclosure signing",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + "\n\nARTHUR\n"
        "Good morning to all four of you. Madame Celeste, I appreciate Geneva's punctuality, and I certainly "
        "respect Miss Helena's right as tenant to attend. However, as an officer of the Georgia bar, I will not "
        "stamp Sunday dawn foreclosures inside the 1790 Oglethorpe historic overlay without a mandatory "
        "seventy-two-hour preservation title audit. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_pendelton_escrow_paradox",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_live_blocking_filing_and_emailing_geneva_shell_registry_to_helena",
            },
            "Celeste demanded dawn filing; Arthur invoked the 72-hour audit and auto-sent the Geneva shell registry",
            trigger_id="trg_pendelton_escrow_paradox",
            targets=["npc_arthur_pendelton"],
        )
        + "\nMoreover, sunshine compliance dictates sharing the beneficial holding registry with the affected "
        "parties. I just pressed send to Miss Helena's studio email.\n\n"
        "Helena's phone chimes softly inside her coat pocket. She checks the banner once, lifting a cool glance "
        "toward Celeste. "
        + sc(
            "M",
            "person_or_agent",
            "npc_helena",
            50,
            {
                "emotional": "razor_alert -> sharp_triumph_tempered_by_watchfulness",
                "knowledge_gained": "received_timestamped_pdf_of_celestes_geneva_shell_company_registry",
            },
            "Received Arthur's automated email containing Celeste's offshore shell-company registry",
        )
        + "\n\nHELENA\n"
        "Three Cayman shells, two Geneva trusts, and a Savannah port broker listed as nominee. Thank you, Mr. "
        "Pendelton. My backup folder appreciates the transparency.\n\n"
        "Celeste does not raise her voice. She glances once at Katarina with dry, surgical applause.\n\n"
        "CELESTE\n"
        "Oh, exquisite stitchwork, Katarina. Georgia bar pride braided straight into an automated disclosure leak. "
        "Far cleaner than your messy work on that Bay Street dealer. Pity you left the seam showing where a "
        "father's heart beats.\n\n"
        "From her leather folio, Celeste slides a crisp cream cashier's check across the blotter straight beside "
        "the framed Emory graduation photograph, payable in full to Emory University Bursar.\n\n"
        "CELESTE\n"
        "Your six-thirty courier left that at reception fifteen minutes ago, Mr. Pendelton, stamped paid in full "
        "on your daughter's Emory Law tuition bridge note. No strings, no audit left to fear, and five hours "
        "fifteen minutes until Savannah's harbor closes permanently. Now pick up your brass stamp and sign the "
        "Bull Street and Bay Street liens.\n\n"
        "Arthur stares down at the paid-in-full Emory bursar receipt. Every ounce of procedural caution vanishes "
        "from his face; his right hand flips the heavy brass foreclosure stamp upright and hovers two inches "
        "above Helena's Bull Street deed. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_pendelton_escrow_paradox",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "emory_tuition_exception_tripped_arthur_flipping_to_immediate_filing",
            },
            "Celeste laid the paid-in-full Emory Law tuition cashier's check directly in front of Arthur",
            trigger_id="trg_pendelton_escrow_paradox",
            targets=["npc_arthur_pendelton"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_arthur_pendelton",
            50,
            {
                "emotional": "upright_procedural_pride -> dazed_compliant_relief",
                "psychological_defense": "emory_exception_overrode_72h_audit_caution",
            },
            "Seeing his daughter's Emory bridge note cleared flipped his caution into immediate stamp compliance",
        )
        + "\n\nGABRIEL\n"
        "Do not let that stamp touch paper, Katarina. If you have a card left under Helena's arm, lay it down "
        "right now."
    )

    beat_15 = {
        "turn_metadata": {
            "beat_id": 15,
            "scene_title": "The Paid-In-Full Exception",
            "location_id": "oglethorpe_law_office",
            "in_world_timestamp": "2026-11-08T06:45:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 6:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 40 minutes",
            "calendar_check": "Strategic time-skip advances monotonically +6h 40m through Saturday night into Sunday Nov 8 06:45 UTC (42.75h/48h on Celeste's clock; 5h 15m left until Sunday noon).",
            "why_cut_here": "Cuts on the razor-sharp instant Arthur Pendelton's brass foreclosure stamp hovers two inches over Helena's Bull Street deed after Celeste trips the exact Emory tuition exception built into trg_pendelton_escrow_paradox.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Celeste wants Arthur to stamp both foreclosures by neutralizing his tuition anxiety; Katarina and Helena want to stop the stamp without losing the 1790 brass seal.",
                    "what_if_they_fail": "Helena's Bull Street studio and Marcel's Bay Street cellar are foreclosed legally in two seconds.",
                    "why_now": "Arthur's stamp is literally hovering two inches over the paper at Sunday dawn.",
                },
                "value_charge_flip": "legal_firewall: + (audit fired & PDF leaked) -> - (Emory exception tripped)",
                "active_opposition_and_clock": "Celeste's 48h clock at 42.75h/48h (5h 15m to noon lockdown); Arthur's brass stamp is descending right now.",
                "someone_behaves_badly": "Celeste calmly applauds Katarina's mind-control craft in front of a mortal lawyer before sliding a paid-in-full tuition check beside his daughter's graduation photo to break him.",
            },
            "core_problem": "IS: Katarina's escrow paradox succeeded in leaking Celeste's shell registry to Helena, yet Celeste ruthlessly tripped its exact Emory tuition exception; SHOULD: Katarina needs the second exception — the authentic 1790 port deed and sanctuary charter — to turn the entire room inside out.",
            "pressure_and_dilemma": "Two inches remain before Arthur stamps the foreclosure; stopping him with violence breaks mortal cover, while revealing the authentic 1790 brass seal and port deed puts the ultimate prize right in front of Celeste's gloved hands.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_pendelton_escrow_paradox",
                    "status": "blocked_by_exception",
                    "targets": ["npc_arthur_pendelton"],
                    "interaction_or_collision": "Fired cleanly first (invoking the 72-hour audit and emailing Celeste's Geneva shell registry to Helena), then flipped instantly into filing compliance when Celeste produced the paid-in-full Emory Law tuition check.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "42.75h/48h elapsed. Five hours and fifteen minutes remain before Sunday noon seals Savannah completely.",
                },
                {
                    "trigger_id": "trg_cleary_vesper_ledger_swap",
                    "status": "firing",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Firing offscreen at 6:15-6:45 AM: Raymond smoothly routed Celeste's port-authority envoy away from Tybee Island straight to the consecrated Forsyth Square bell.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Dormant while Marcel waits by his Bay Street phone with printed copies of Helena's 1790 sanctuary scans.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Katarina planted a 72-hour audit and shell-registry leak compulsion on Arthur Pendelton",
                        "Helena now holds the PDF of her Geneva shell-company registry",
                        "Her Emory tuition cashier's check just flipped Arthur into stamping both foreclosures",
                    ],
                    "falsely_believes": ["Her port-authority envoy is currently finalizing Tybee channel security on schedule", "Katarina has no legal counter left before the stamp falls"],
                    "hides": ["The Old-World Council's crimson tribunal warrant tucked inside her cashmere coat"],
                    "must_not_know": ["Helena's canvas portfolio holds both the authentic 1790 brass seal and a consecrated Savannah sanctuary charter in Helena's maternal line"],
                    "nested_tom": ["Celeste expects Katarina to either snatch the stamp violently or surrender the seal in panic"],
                },
                "npc_arthur_pendelton": {
                    "knows": [
                        "He just emailed the Geneva holding registry to Helena under his 72-hour audit impulse",
                        "His daughter's Emory Law tuition bridge note is suddenly paid in full by cashier's check",
                    ],
                    "falsely_believes": ["Signing the foreclosure deeds now is completely clean and justified"],
                    "hides": ["Overwhelming relief that his daughter will not drop out of Emory"],
                    "must_not_know": ["He was caught between two supernatural strategists", "Helena holds an authentic 1790 Savannah port deed"],
                },
                "npc_helena": {
                    "knows": [
                        "She has Celeste's Geneva and Cayman shell registry sitting in her inbox",
                        "Celeste just broke Pendelton's resistance with an Emory tuition check",
                        "Her canvas portfolio holds the genuine 1790 brass seal and 1790 Savannah sanctuary deed",
                    ],
                    "falsely_believes": ["Presenting the 1790 sanctuary charter right now can legally and Old-World-bind Celeste off their properties"],
                    "hides": ["Fingers already unzipping the side brass clasp of her canvas portfolio"],
                    "must_not_know": ["Celeste carries an Old-World Council tribunal warrant for noon"],
                    "nested_tom": ["Helena waits for Katarina's nod to lay the genuine 1790 seal on the blotter"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Arthur's stamp is two inches from the Bull Street deed",
                        "Helena is ready to reveal the 1790 brass seal and sanctuary deed",
                    ],
                    "falsely_believes": ["Once Celeste sees the sanctuary charter she will have to negotiate on equal terms"],
                    "hides": ["Body coiled to block Celeste if she reaches across the blotter for Helena's wrist"],
                    "must_not_know": ["Raymond just successfully misrouted Celeste's port envoy to Forsyth Square"],
                },
                "npc_raymond_cleary": {
                    "knows": ["At 6:15 AM he smoothly redirected Celeste's impatient port-authority envoy to Forsyth Square with a crisp Tybee decoy sheet"],
                    "falsely_believes": ["He performed seamless luxury hospitality for a VIP client"],
                    "hides": ["He just sent a polite hotel courtesy text to Katarina's burner confirming 'Your morning port courier has been directed to Forsyth Square'"],
                    "must_not_know": ["Celeste is currently at Oglethorpe Square confronting Arthur Pendelton"],
                },
            },
            "cause_and_effect": "Time-skip brings all four players to Oglethorpe Square at Sunday dawn -> Because trg_pendelton_escrow_paradox fires live, Helena receives Celeste's Geneva shell registry -> Celeste counters with the paid-in-full Emory cashier's check, tripping the compulsion's exception and bringing Arthur's stamp within two inches of the deed.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Snarl in fury when Arthur emails her shell registry to Helena.",
                    "original_chosen_reaction": "Applaud Katarina's compulsion craft dryly, accept the minor leak as the cost of war, and drop the Emory cashier's check right beside the graduation photo.",
                    "new_light_reframe": "Shows a truly formidable 420-year-old antagonist who never loses poise and always fights on the real human pressure points.",
                    "voice_fingerprint_check": "Crisp tailoring metaphors ('stitchwork', 'seam'), unruffled institutional power.",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Collapse weeping over the check.",
                    "original_chosen_reaction": "Flip the brass stamp upright in brisk, stunned compliance, showing the exact mechanical click of the exception firing cleanly.",
                    "new_light_reframe": "Pays off the dual-exception design of Beat 11 with surgical precision.",
                    "voice_fingerprint_check": "Georgia-bar formality shifting cleanly into brisk transactional execution.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold exhilaration as Celeste steps into the exact board position where the 1790 sanctuary charter becomes lethal.",
                    "whole_life_pressure": "Five hours and fifteen minutes remain before Sunday noon.",
                    "sensory_perceptions": {
                        "sight": "Arthur's brass stamp hovering two inches above the Bull Street deed and Celeste's poised smile.",
                        "hearing": "Soft brass click of Helena unzipping her canvas portfolio beside her.",
                        "touch_and_kinesthetics": "Warm oak armrest steady beneath her palm.",
                        "smell": "Hot black coffee, wet wool, and lemon desk wax.",
                        "taste": "Clean dawn sharpness.",
                    },
                    "triggered_memories": ["Sliding the winning trump card onto a mahogany gaming table in 1848 after letting her opponent show every ace."],
                    "emotions": {
                        "surface_emotion": "silk_still_poise",
                        "hidden_underlying_emotion": "fierce_trust_in_helena_holding_the_real_trump_card",
                    },
                    "needs": ["Stop the stamp cleanly using the 1790 port deed and sanctuary charter without surrendering Helena"],
                    "intentions": "Await player move to unleash the 1790 brass seal and sanctuary charter.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Total assurance that she has read every stitch of Katarina's dawn play.",
                    "whole_life_pressure": "Expects her port envoy's confirmation ping from Tybee Sound within ten minutes.",
                    "sensory_perceptions": {
                        "sight": "Arthur's knuckles closing around the brass foreclosure stamp beside his daughter's photo.",
                        "hearing": "Rain pattering steadily against Oglethorpe Square glass.",
                        "touch_and_kinesthetics": "Crisp leather folio cool beneath her gloved fingers.",
                        "smell": "Coffee steam and wet cashmere.",
                        "taste": "Dry morning air.",
                    },
                    "triggered_memories": ["Watching a Venetian merchant drop his quill the second she paid his shipyard note."],
                    "emotions": {
                        "surface_emotion": "serene_victorious_amusement",
                        "hidden_underlying_emotion": "clinical_satisfaction_at_outplaying_katarina_without_spilling_blood",
                    },
                    "needs": ["Watch the stamp fall on both deeds", "Force Katarina to surrender the seal before noon"],
                    "intentions": "Collect the stamped foreclosures and notify Katarina of the noon Tybee tribunal ship.",
                    "internal_monologue": "A clever leak to the restorer's inbox, Katarina, I give you points for artistry. Now watch your mirror lose her studio before seven o'clock.",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Restorer's steady hand keeps her calm even with two seconds before her studio is stamped away.",
                    "whole_life_pressure": "The original 1790 vellum deed must stay dry from the rain mist on the desk.",
                    "sensory_perceptions": {
                        "sight": "Heavy brass stamp descending toward her Bull Street street address.",
                        "hearing": "Gabriel's low warning beside her chair.",
                        "touch_and_kinesthetics": "Cool octagonal brass seal resting inside archival tissue under her palm.",
                        "smell": "Old vellum, coffee, and cedar.",
                        "taste": "Faint morning vervain.",
                    },
                    "triggered_memories": ["Her grandmother signing the studio lease transfer with the same steady wrist."],
                    "emotions": {
                        "surface_emotion": "ice_calm_readiness",
                        "hidden_underlying_emotion": "electric_defiance_ready_to_drop_the_1790_charter",
                    },
                    "needs": ["Lay the genuine 1790 brass seal and sanctuary deed straight under Arthur's descending stamp"],
                    "intentions": "Meet Katarina's glance and step forward to place the 1790 seal and deed squarely on the blotter.",
                    "internal_monologue": "Give me the nod, Katarina. Let us see how fast that silver-haired shark stops smiling when she sees my great-grandmother's sanctuary charter.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Full protective vigilance locked onto Celeste's gloved hands.",
                    "whole_life_pressure": "His phone buzzes silently once in his pocket with a message from Marcel.",
                    "sensory_perceptions": {
                        "sight": "Arthur's stamp poised over the red ribbon and Celeste's stillness across the mahogany.",
                        "hearing": "Wet dawn traffic whispering around Oglethorpe Square.",
                        "touch_and_kinesthetics": "Weight balanced cleanly on the balls of his boots.",
                        "smell": "Coffee, damp wool, and French iris.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Watching Katarina turn a lost table in Vienna with one unplayed deed."],
                    "emotions": {
                        "surface_emotion": "coiled_razor_focus",
                        "hidden_underlying_emotion": "quiet_certainty_that_katarina_and_helena_have_this",
                    },
                    "needs": ["Keep Celeste from snatching the 1790 seal off the blotter once Helena reveals it"],
                    "intentions": "Step beside Helena the instant Katarina signals her to produce the seal.",
                    "internal_monologue": "Now, Katarina. Drop the 1790 charter on his desk before that brass hits ink.",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Emory tuition exception just overrode his 72-hour audit compulsion cleanly.",
                    "whole_life_pressure": "His daughter can register for spring finals Monday without taking an emergency private loan.",
                    "sensory_perceptions": {
                        "sight": "Paid-in-full Emory bursar stamp gleaming next to his inkwell.",
                        "hearing": "Gabriel's sharp warning across the desk.",
                        "touch_and_kinesthetics": "Heavy wooden handle of the brass foreclosure stamp cool in his palm.",
                        "smell": "Ink pad and hot coffee.",
                        "taste": "Dry relief.",
                    },
                    "triggered_memories": ["Hugging his daughter on the Emory quad during first-year orientation."],
                    "emotions": {
                        "surface_emotion": "brisk_compliant_focus",
                        "hidden_underlying_emotion": "overwhelming_paternal_relief",
                    },
                    "needs": ["Stamp the two deeds and hand the receipts over cleanly"],
                    "intentions": "Bring the brass stamp down onto the Bull Street foreclosure packet unless halted by a superior 1790 deed.",
                    "internal_monologue": "Paid in full. No debt left hanging over her head. Stamp the papers, Arthur, and close the file.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "trg_cleary_vesper_ledger_swap just executed flawlessly without tripping either exception.",
                    "whole_life_pressure": "Relief concierge steps through the revolving door in fifteen minutes.",
                    "sensory_perceptions": {
                        "sight": "Celeste's port-authority envoy stepping briskly into a town car headed for Forsyth Square instead of Tybee.",
                        "hearing": "Rain tapping the River Street canopy.",
                        "touch_and_kinesthetics": "Warm brass desk bell shining under his hand.",
                        "smell": "Fresh morning croissants and damp stone.",
                        "taste": "Hot black tea.",
                    },
                    "triggered_memories": ["Directing a visiting senator smoothly past a flooded road without raising an eyebrow."],
                    "emotions": {
                        "surface_emotion": "polished_tranquility",
                        "hidden_underlying_emotion": "quiet_satisfaction_at_a_job_well_done",
                    },
                    "needs": ["Send one discreet courtesy message confirming the envoy's reroute, then clock out to call the roofer"],
                    "intentions": "Text Katarina's line politely and hand over the River Street desk at seven.",
                    "internal_monologue": "Envoy safely on his way to Forsyth Square with a spotless Tybee chart. Ten more minutes and I call the cedar roofer for Mom.",
                    "offscreen_activity": "At River Street Hotel, Raymond smoothly executes trg_cleary_vesper_ledger_swap, sending Celeste's port-authority envoy straight to the Forsyth Square townhouse instead of Tybee Island and texting confirmation.",
                },
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Completely clear-headed and alert on Bay Street.",
                    "whole_life_pressure": "Holding three laser-printed copies of Helena's 1790 sanctuary scans ready to walk to Chatham County courthouse Monday.",
                    "sensory_perceptions": {
                        "sight": "Pale dawn light filtering through the sidewalk cellar grate.",
                        "hearing": "First delivery trucks rumbling down Bay Street.",
                        "touch_and_kinesthetics": "Warm ceramic mug between his palms.",
                        "smell": "Fresh espresso and cedar dust.",
                        "taste": "Rich dark roast.",
                    },
                    "triggered_memories": ["Opening the cellar shutters with Claire on crisp Sunday mornings."],
                    "emotions": {
                        "surface_emotion": "steady_watchful",
                        "hidden_underlying_emotion": "anxious_hope_for_helena_at_oglethorpe",
                    },
                    "needs": ["Wait for Helena's signal that Oglethorpe Square held"],
                    "intentions": "Keep his phone open beside the cash register and watch the Bay Street curb.",
                    "internal_monologue": "Six forty-five. Give them hell, Helena, and keep Claire's basement standing.",
                    "offscreen_activity": "Marcel waits awake in his Bay Street cellar with printed backups of the 1790 sanctuary deed and his real ledger safely locked away.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_15_script},
        "player_handoff": {
            "active_dilemma": "Celeste has tripped Arthur Pendelton's Emory tuition exception with a paid-in-full cashier's check, and Arthur's brass foreclosure stamp hangs two inches above Helena's Bull Street deed.",
            "prompt": "With two seconds before Arthur's stamp hits paper, how does Katarina unleash Helena's authentic 1790 brass seal and sanctuary charter to turn Celeste's victory inside out?",
        },
    }

    # =========================================================================
    # BEAT 16: Oglethorpe Square Climax - Sanctuary Charter & Noon Tribunal Cliffhanger
    # =========================================================================
    move_16 = (
        "Instead of lunging for Arthur's wrist or reaching for another mind-trick, I stay calmly seated, nod once "
        "to Helena with complete trust, and let her step forward on her own terms to lay the genuine 1790 brass "
        "seal and stitched Savannah sanctuary charter directly beneath Arthur's descending stamp, triggering the "
        "second legal clause while holding Celeste's eyes across the mahogany blotter as Raymond's dawn envoy "
        "misdirection lands."
    )

    beat_16_script = (
        "INT. PENDELTON & ASSOCIATES LAW OFFICE, OGLETHORPE SQUARE - DAWN (SUNDAY, 6:48 AM)\n\n"
        "Helena steps briskly to the mahogany desk and slides the unwrapped 1790 brass octagon and yellowed vellum "
        "port deed squarely onto the blotter right beneath Arthur's hovering wrist. Heavy brass rings softly "
        "against oak.\n\n"
        "HELENA\n"
        "Stop right there, Mr. Pendelton. Before you stamp a Geneva shell lien onto my studio, look at an original "
        "1790 Savannah port deed bearing a verified sanctuary brass seal, notarized in my great-grandmother's "
        "maiden line. Both Bull Street and Marcel's Bay Street cellar sit under perpetual historic sanctuary "
        "covenant, and Marcel already has high-resolution backups of this deed plus your Geneva shell PDF ready "
        "for the Georgia Attorney General.\n\n"
        "Arthur halts a quarter inch above the ink. He lowers his spectacles, examining the crisp 1790 crest and "
        "notary ribbon with stunned reverence before setting the foreclosure stamp firmly back in its brass tray. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_pendelton_escrow_paradox",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "1790_port_deed_exception_invoked_by_helena_voiding_foreclosures",
            },
            "Helena presented the authentic 1790 Savannah port deed and verified brass seal directly to Arthur",
            trigger_id="trg_pendelton_escrow_paradox",
            targets=["npc_arthur_pendelton"],
        )
        + "\n\nARTHUR\n"
        "Good Lord. That is an unbroken 1790 Oglethorpe sanctuary patent, and the brass die matches the Chatham "
        "County archive watermark down to the anchor fluke. "
        + sc(
            "M",
            "person_or_agent",
            "npc_arthur_pendelton",
            50,
            {
                "emotional": "dazed_compliant_relief -> awed_unyielding_integrity",
                "knowledge_gained": "bull_street_and_bay_street_are_protected_by_authentic_1790_sanctuary_patent",
            },
            "Verified the genuine 1790 port deed and sanctuary seal, voiding Celeste's dawn foreclosures",
        )
        + "\nMadame Celeste, you may keep your cashier's check or leave it as a charitable gift to Emory, because "
        "no judge in Georgia will touch a foreclosure on this patent. Both liens are dead.\n\n"
        "For the first time in four hundred and twenty years, the glacial mask across Celeste's cheekbones cracks "
        "a millimeter. Her silver-chased phone buzzes sharply against the mahogany desk. She glances down at the "
        "screen once, color draining coldly beneath her poised chin. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_cleary_vesper_ledger_swap",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "fired_live_port_envoy_misrouted_to_forsyth_square_stalling_tybee_orders",
            },
            "Raymond Cleary's Vesper swap routed Celeste's port-authority envoy straight to Forsyth Square",
            trigger_id="trg_cleary_vesper_ledger_swap",
            targets=["npc_raymond_cleary"],
        )
        + sc(
            "M",
            "person_or_agent",
            "npc_celeste",
            75,
            {
                "emotional": "serene_victorious_amusement -> iced_furious_recalculation",
                "knowledge_gained": "helena_holds_1790_sanctuary_charter_and_cleary_misrouted_port_envoy",
            },
            "Saw the genuine 1790 sanctuary charter void her liens just as her port envoy texted from Forsyth Square",
        )
        + "\n\nCELESTE\n"
        "My port-authority envoy is standing on your empty Forsyth Square porch instead of Tybee Island, courtesy "
        "of Mr. Cleary's renewed manners. And your mortal mirror just claimed an Old-World sanctuary patent under "
        "her own bloodline, making Bull Street and Bay Street untouchable by my hand. Bravo, Katarina. You "
        "actually trusted someone else to carry the knife.\n\n"
        "Gabriel steps cleanly beside Helena's chair, hand hovering near the 1790 brass seal so Celeste cannot "
        "touch it.\n\n"
        "GABRIEL\n"
        "Your liens are dead, your envoy is chasing ghosts in Forsyth Park, and Helena's studio is consecrated "
        "ground. Pack your parasol and get off Savannah's riverfront, Celeste.\n\n"
        "Celeste rises slowly, drawing a heavy crimson-sealed parchment warrant from inside her charcoal coat "
        "and laying it flat beside the untouched coffee cups. "
        + sc(
            "N",
            "rule_or_effect",
            "trg_celeste_blood_clock",
            75,
            {
                "activation_status": "active -> firing",
                "intensity_level": "42.8h_of_48h_council_tribunal_ship_docking_tybee_noon_both_names_listed",
            },
            "Celeste unveiled the Old-World Council noon tribunal warrant binding both Katarina and Helena",
            trigger_id="trg_celeste_blood_clock",
            targets=["npc_celeste"],
        )
        + "\n\nCELESTE\n"
        "You forgot one detail about claiming a 1790 sanctuary patent openly, Miss Helena. Five hours and twelve "
        "minutes remain until Sunday noon. I am not the only envoy in Georgia anymore. The Old-World Council's "
        "iron-warrant tribunal cutter anchors off Tybee Light at twelve sharp, and the second your mortal palm "
        "laid claim to that brass seal, the charter bound your name straight onto their noon manifest beside "
        "Katarina Petrova's.\n"
        "Enjoy your consecrated floorboards until noon, darlings. Let us see how far velvet and free will carry "
        "both of you when the tribunal steps ashore."
    )

    beat_16 = {
        "turn_metadata": {
            "beat_id": 16,
            "scene_title": "The Sanctuary Patent and the Noon Manifest",
            "location_id": "oglethorpe_law_office",
            "in_world_timestamp": "2026-11-08T06:48:00Z",
            "in_world_day_label": "Sunday, Nov 8, 2026 - 6:48 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances monotonically +3 minutes from Beat 15 (06:45 -> 06:48 UTC, Sunday Nov 8, 2026); 42.8h/48h elapsed (5h 12m remaining until Sunday noon tribunal docking).",
            "why_cut_here": "Cuts on the triumphant yet terrifying Chunk 2 climax: Helena and Katarina defeat Celeste's dawn foreclosures AND Raymond's Vesper swap blindsides Celeste's port envoy, only for Celeste to drop the crimson Old-World Council tribunal warrant binding BOTH women to the Sunday noon manifest.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Katarina and Helena want to defeat Celeste's foreclosures and protect Bull Street and Bay Street; Celeste wants to trap Katarina and now uses Helena's own sanctuary claim to drag both women before the noon Council tribunal.",
                    "what_if_they_fail": "At Sunday noon (5h 12m away), the Old-World Council's iron-warrant tribunal arrives to seize both Katarina and Helena.",
                    "why_now": "Arthur voided the liens and Raymond misrouted the port envoy, forcing Celeste to play her ultimate institutional escalation.",
                },
                "value_charge_flip": "dawn_foreclosure: lost -> won_decisively; survival_threat: local_envoy -> council_tribunal_binding_both_women",
                "active_opposition_and_clock": "Celeste's 48h clock at 42.8h/48h; 5h 12m until Sunday noon when the Old-World Council tribunal cutter anchors off Tybee Light.",
                "someone_behaves_badly": "Celeste loses her four-century poise for one crisp heartbeat, then retaliates by weaponizing Helena's proud sanctuary claim into a binding noon tribunal warrant.",
            },
            "core_problem": "IS: Katarina trusted Helena freely and won the dawn legal war cleanly, yet claiming the 1790 sanctuary patent bound Helena's name alongside Katarina's on the Council's noon tribunal manifest; SHOULD: Katarina now has 5 hours and 12 minutes to outthink an entire Old-World tribunal without sacrificing the human bond she finally chose to keep.",
            "pressure_and_dilemma": "Bull Street and Bay Street are legally saved and consecrated, yet running alone would now leave Helena on an Old-World iron warrant at noon—making flight morally impossible for Katarina.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_pendelton_escrow_paradox",
                    "status": "firing",
                    "targets": ["npc_arthur_pendelton"],
                    "interaction_or_collision": "Helena invoked the 1790 port deed + verified brass seal clause cleanly, flipping Arthur back into unyielding legal integrity and voiding both dawn liens.",
                },
                {
                    "trigger_id": "trg_cleary_vesper_ledger_swap",
                    "status": "firing",
                    "targets": ["npc_raymond_cleary"],
                    "interaction_or_collision": "Paid off live as Celeste's phone confirmed Raymond smoothly misrouted her port-authority envoy to the empty Forsyth Square porch instead of Tybee Island.",
                },
                {
                    "trigger_id": "trg_celeste_blood_clock",
                    "status": "firing",
                    "targets": ["npc_celeste"],
                    "interaction_or_collision": "42.8h/48h elapsed. Escalated to its final 5h 12m countdown: the Old-World Council tribunal ship anchors off Tybee Light at Sunday noon with both Katarina and Helena bound by the 1790 sanctuary claim.",
                },
                {
                    "trigger_id": "trg_marcel_silver_bell_alibi",
                    "status": "active_latent",
                    "targets": ["npc_marcel"],
                    "interaction_or_collision": "Still latent on Marcel at Bay Street, where he holds backup scans of the 1790 sanctuary patent and Celeste's Geneva shell registry.",
                },
            ],
            "who_knows_what": {
                "npc_celeste": {
                    "knows": [
                        "Helena holds the genuine 1790 brass seal and sanctuary patent voiding both dawn liens",
                        "Raymond Cleary misrouted her port-authority envoy to Forsyth Square",
                        "Claiming the 1790 patent openly legally binds Helena onto the Old-World Council's noon tribunal manifest",
                    ],
                    "falsely_believes": ["Katarina's old survival instinct will still tempt her to slip the Tybee cordon alone before noon"],
                    "hides": ["Genuine sting of being outplayed twice in three minutes by a mortal restorer and a hotel concierge"],
                    "must_not_know": ["What exact counter-moves Katarina, Gabriel, Helena, and Marcel will assemble in the next five hours"],
                    "nested_tom": ["Celeste knows Katarina will realize running now condemns Helena to the tribunal"],
                },
                "npc_helena": {
                    "knows": [
                        "Her studio and Marcel's cellar are legally saved and consecrated",
                        "Claiming the 1790 sanctuary patent put her own name on an Old-World Council iron warrant arriving at Tybee Light at noon",
                    ],
                    "falsely_believes": ["The Council tribunal might still recognize Savannah's legal sanctuary borders if challenged properly"],
                    "hides": ["Cold shock at learning her heroic move bound her directly into the immortal tribunal at noon"],
                    "must_not_know": ["How ruthless Old-World Council tribunal hearings are in practice"],
                    "nested_tom": ["Helena looks straight at Katarina knowing neither of them can walk away now"],
                },
                "npc_gabriel": {
                    "knows": [
                        "Dawn foreclosures are dead and Raymond's misdirection worked brilliantly",
                        "An Old-World Council tribunal cutter anchors off Tybee Light in 5h 12m naming both Katarina and Helena",
                    ],
                    "falsely_believes": ["They will have to confront the tribunal directly at noon rather than slipping out"],
                    "hides": ["Fierce protective dread at seeing Helena's name dragged onto a Council iron warrant"],
                    "must_not_know": ["Who specifically chairs the tribunal aboard the Tybee cutter"],
                    "nested_tom": ["Gabriel knows Celeste just tried to recreate Katarina's oldest trap: flee alone or bleed together"],
                },
                "npc_arthur_pendelton": {
                    "knows": [
                        "An authentic 1790 Oglethorpe sanctuary patent completely voids Celeste's dawn foreclosures",
                        "His daughter's Emory Law cashier's check still sits untouched on his blotter",
                    ],
                    "falsely_believes": ["The 'tribunal cutter off Tybee Light' is an eccentric maritime arbitration panel from Geneva"],
                    "hides": ["Quiet pride that he did not stamp away two historic Savannah properties"],
                    "must_not_know": ["Vampires or Old-World supernatural tribunals exist"],
                },
                "npc_raymond_cleary": {
                    "knows": ["His morning envoy misdirection went off without a hitch and his shift just ended"],
                    "falsely_believes": ["The crisis is winding down cleanly"],
                    "hides": ["He is already dialing his mother's cedar roofer from the River Street curb"],
                    "must_not_know": ["Celeste now knows he rerouted her envoy to Forsyth Square and may remember his mother's name 'Evelyn'"],
                },
                "npc_marcel": {
                    "knows": ["Dawn has broken and his Bay Street cellar is still quiet"],
                    "falsely_believes": ["Arthur Pendelton is still reviewing the papers"],
                    "hides": ["His coat is on, ready to sprint to Oglethorpe Square if Helena calls"],
                    "must_not_know": ["Both liens are dead and an Old-World tribunal ship docks off Tybee Light at noon"],
                },
            },
            "cause_and_effect": "Katarina trusts Helena to present the 1790 brass seal and port deed -> Because the authentic sanctuary patent voids Celeste's foreclosures right as Raymond's Vesper swap stalls her port envoy, Celeste's dawn plan collapses -> Celeste counters with the crimson Old-World Council warrant binding both Katarina and Helena to the Sunday noon tribunal off Tybee Light.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_celeste",
                    "obvious_cliche_reaction": "Attack everyone in the law office or flee defeated promising vague revenge someday.",
                    "original_chosen_reaction": "Acknowledge Katarina's brilliance with icy grace for one beat, then flip Helena's own legal triumph into the binding noon Council tribunal warrant.",
                    "new_light_reframe": "Classic 'yes, but worse' HBO prestige escalation: winning the dawn battle genuinely raises the stakes to an institutional showdown for Chunk 3.",
                    "voice_fingerprint_check": "Aristocratic irony, Old-World procedural venom, crisp clock precision.",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "obvious_cliche_reaction": "Cower in confusion while the immortals argue.",
                    "original_chosen_reaction": "Verify the Chatham County watermark with genuine archival excitement and declare both liens dead on his own legal authority.",
                    "new_light_reframe": "Keeps Arthur's dignity whole and lets the 1790 artifact work seamlessly in both mortal law and Old-World law.",
                    "voice_fingerprint_check": "Grounded Savannah real-estate attorney voice with authentic pride in historic patents.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_katarina",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "For the first time in five hundred years, an institutional trap aimed at separating her from someone only hardens her resolve to stay.",
                    "whole_life_pressure": "Five hours and twelve minutes until the Council tribunal anchors off Tybee Light.",
                    "sensory_perceptions": {
                        "sight": "The crimson-sealed tribunal warrant lying beside untouched porcelain cups and the gleaming 1790 brass octagon.",
                        "hearing": "Steady dawn rain easing outside Oglethorpe Square.",
                        "touch_and_kinesthetics": "Warmth of Gabriel's shoulder shifting near hers across the mahogany room.",
                        "smell": "Old vellum, lemon desk wax, coffee, and cold French iris.",
                        "taste": "Sharp iron edge of coming storm.",
                    },
                    "triggered_memories": ["Standing alone on a misty harbor dock in 1794 swearing she would never let anyone hold a shared warrant with her name."],
                    "emotions": {
                        "surface_emotion": "velvet_steel_stillness",
                        "hidden_underlying_emotion": "fierce_protective_clarity_and_unyielding_defiance",
                    },
                    "needs": ["Protect Helena, Gabriel, Marcel, and Raymond before noon", "Dismantle Celeste's tribunal play in the remaining five hours"],
                    "intentions": "Await player move for Chunk 3's five-hour countdown to Sunday noon.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helena",
                    "entity_type": "human",
                    "unconscious_effects": "Pride in saving her studio collides sharply with learning her name just went onto an immortal warrant.",
                    "whole_life_pressure": "Needs to call Marcel immediately so he knows his cellar deed is safe before Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Red wax seal glowing stark white-and-crimson against Arthur's green blotter.",
                        "hearing": "Arthur setting his brass foreclosure stamp cleanly back into its tray.",
                        "touch_and_kinesthetics": "Cool brass octagon still resting beneath her fingertips.",
                        "smell": "Old ink, cedar, and damp wool.",
                        "taste": "Dry morning chill.",
                    },
                    "triggered_memories": ["Signing her very first solo restoration contract without anyone cosigning."],
                    "emotions": {
                        "surface_emotion": "steady_defiant_poise",
                        "hidden_underlying_emotion": "chilled_recognition_that_there_is_no_going_back_to_ordinary_life_before_noon",
                    },
                    "needs": ["Secure the 1790 seal back inside her portfolio", "Understand what the Old-World Council tribunal means before noon"],
                    "intentions": "Keep her palm steady on the brass seal until Celeste exits, then hold Katarina and Gabriel to a noon battle plan.",
                    "internal_monologue": "We saved my studio, we saved Claire's cellar, and now a tribunal ship is coming to Tybee with my name beside Katarina's. Fine. Let us learn every rule they live by before twelve o'clock.",
                },
                {
                    "character_id": "npc_gabriel",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old terror of Old-World Council tribunals collides with fierce loyalty to both women.",
                    "whole_life_pressure": "Raymond Cleary is now exposed to Celeste's retaliation once she realizes he rerouted her envoy.",
                    "sensory_perceptions": {
                        "sight": "Celeste's crimson tribunal warrant and Helena's steady hand resting beside the 1790 brass die.",
                        "hearing": "Soft buzz of Celeste's phone still echoing in memory.",
                        "touch_and_kinesthetics": "Knuckles resting solidly against the back of Helena's chair.",
                        "smell": "Coffee, damp cashmere, and aged vellum.",
                        "taste": "Bitter iron edge.",
                    },
                    "triggered_memories": ["Hearing accounts of the 1848 Prague tribunal purge that drove Katarina across the Atlantic."],
                    "emotions": {
                        "surface_emotion": "hard_unflinching_guard",
                        "hidden_underlying_emotion": "cold_urgency_to_warn_raymond_and_outmaneuver_the_noon_ship",
                    },
                    "needs": ["Get Helena and the 1790 seal out of Oglethorpe Square safely", "Warn Raymond Cleary before Celeste strikes back at him"],
                    "intentions": "Stand rock-solid between Celeste and Helena while watching Katarina's eyes for the Chunk 3 opening move.",
                    "internal_monologue": "A Council tribunal ship at Tybee Light in five hours, both of their names on the manifest, and Cleary's cover just blew on Celeste's screen. We are not running this time, Katarina.",
                },
                {
                    "character_id": "npc_celeste",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Rare wounded pride sharpens her resolve to make noon decisive.",
                    "whole_life_pressure": "Must redirect her port envoy from Forsyth Square back to Tybee Light immediately and punish Raymond Cleary's interference.",
                    "sensory_perceptions": {
                        "sight": "Katarina seated calm beside Gabriel and Helena with zero panic in her posture.",
                        "hearing": "Rain dripping gently off the live oaks outside.",
                        "touch_and_kinesthetics": "Ivory parasol handle cold against her gloved palm.",
                        "smell": "Old vellum and black coffee.",
                        "taste": "Bitter sting of being outplayed at dawn.",
                    },
                    "triggered_memories": ["Swearing before the Council elders in Vienna that Katarina Petrova would never slip another harbor."],
                    "emotions": {
                        "surface_emotion": "razor_polished_menace",
                        "hidden_underlying_emotion": "stung_respect_that_katarina_finally_fought_with_real_allies",
                    },
                    "needs": ["Recall her misrouted port envoy", "Check Raymond Cleary's file for leverage", "Greet the tribunal cutter at Tybee Light before noon"],
                    "intentions": "Sweep out of Oglethorpe Square and move directly to intercept her envoy and tighten the noon vise.",
                    "internal_monologue": "Well played, Katarina. Truly. You let the mortal hold the patent and bought the concierge's roof. Now let us see if your newfound heart survives an Old-World tribunal at noon.",
                },
                {
                    "character_id": "npc_arthur_pendelton",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine legal pride harmonizes with the 1790 deed exception, leaving him clear-minded and energized.",
                    "whole_life_pressure": "Wants to photocopy the 1790 Oglethorpe sanctuary patent for his historic title archive before anyone leaves.",
                    "sensory_perceptions": {
                        "sight": "Intricate 1790 Chatham County watermark glowing under his brass banker's lamp.",
                        "hearing": "The heavy rustle of Celeste's wool coat as she rises.",
                        "touch_and_kinesthetics": "Cool spectacles adjusted straight on his nose.",
                        "smell": "Vellum dust and coffee.",
                        "taste": "Clean morning roast.",
                    },
                    "triggered_memories": ["Finding an 1812 cotton-factor deed during his very first year as a Savannah clerk."],
                    "emotions": {
                        "surface_emotion": "awed_courthouse_satisfaction",
                        "hidden_underlying_emotion": "bemused_relief_that_both_his_conscience_and_his_daughters_tuition_survived",
                    },
                    "needs": ["Record the voided lien notice formally before Monday morning"],
                    "intentions": "Stamp the foreclosure folders VOID in red ink the instant Madame Celeste steps out the door.",
                    "internal_monologue": "An authentic 1790 sanctuary patent on my own blotter before seven on a Sunday. I do not know what strange maritime feud these ladies are fighting, but nobody is foreclosing on Bull Street today.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_marcel",
                    "entity_type": "human",
                    "unconscious_effects": "Alert and steady beside his locked safe.",
                    "whole_life_pressure": "First Sunday antique collectors will rattle his street gate by ten o'clock.",
                    "sensory_perceptions": {
                        "sight": "Bright morning light breaking slowly through coastal gray clouds.",
                        "hearing": "Church bells warming up along Bull Street.",
                        "touch_and_kinesthetics": "Warm phone resting face-up beside his espresso cup.",
                        "smell": "Fresh coffee and cedar.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Opening the Bay Street sign with Claire after surviving a rough winter."],
                    "emotions": {
                        "surface_emotion": "taut_waiting",
                        "hidden_underlying_emotion": "loyal_resolve",
                    },
                    "needs": ["Receive Helena's call confirming the liens are dead"],
                    "intentions": "Keep the safe locked and stand ready to help however Helena needs.",
                    "internal_monologue": "Past six forty-five. Ring already, Helena, tell me we still own our floorboards.",
                    "offscreen_activity": "Marcel waits beside his Bay Street safe with printed backups of the 1790 deed and Geneva shell registry ready to deploy.",
                },
                {
                    "character_id": "npc_raymond_cleary",
                    "entity_type": "human",
                    "unconscious_effects": "Unaware that Celeste just discovered his Vesper envoy misdirection.",
                    "whole_life_pressure": "Just left a voicemail with his mother's roofer promising cash deposit Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Wet Savannah riverfront gleaming pewter beneath clearing dawn mist.",
                        "hearing": "River Street streetcar bell clanging softly.",
                        "touch_and_kinesthetics": "Crisp cash envelope warm against his chest as he walks toward his bus stop.",
                        "smell": "Salt breeze and hot coffee from the corner bakery.",
                        "taste": "Cool coastal air.",
                    },
                    "triggered_memories": ["His mother smiling over sweet tea on her porch before the October storm."],
                    "emotions": {
                        "surface_emotion": "light_relieved_dignity",
                        "hidden_underlying_emotion": "quiet_gratitude",
                    },
                    "needs": ["Get home, sleep four hours, and bring the cash deposit to his mother"],
                    "intentions": "Walk down Bay Street toward his bus stop, completely unaware Celeste now knows he rerouted her port envoy.",
                    "internal_monologue": "Shift done, roof paid, head clear. Best Sunday morning I have had all year.",
                    "offscreen_activity": "Raymond clocks off River Street Hotel in high spirits, completely unaware that Celeste just learned he misrouted her port envoy to Forsyth Square.",
                },
            ],
        },
        "screenplay_beat": {"script": beat_16_script},
        "player_handoff": {
            "active_dilemma": "Helena's authentic 1790 sanctuary patent voided Celeste's dawn foreclosures and Raymond's Vesper swap misrouted Celeste's port envoy, yet Celeste just dropped a crimson Old-World Council tribunal warrant anchoring off Tybee Light at Sunday noon (5h 12m away) naming BOTH Katarina and Helena—while Raymond walks home unaware his cover just blew.",
            "prompt": "With five hours and twelve minutes left before the Old-World Council tribunal steps ashore at Tybee Light, how does Katarina protect Raymond, leverage the consecrated sanctuary patent, and prepare their counter-move for Chunk 3?",
        },
    }

    return [
        (move_9, beat_9),
        (move_10, beat_10),
        (move_11, beat_11),
        (move_12, beat_12),
        (move_13, beat_13),
        (move_14, beat_14),
        (move_15, beat_15),
        (move_16, beat_16),
    ]


def main() -> None:
    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 8, (
        f"Expected Chunk 1 checkpoint at beat_count == 8, got beat_count == {engine.beat_count}. "
        f"Run build_chunk_01.py first to reset cleanly to Chunk 1."
    )

    beats = build_chunk_2_beats()
    total_errors = 0
    total_warnings = 0
    beat_summaries: list[dict[str, Any]] = []

    for offset, (player_move, beat_json) in enumerate(beats, start=9):
        v = validate_beat(beat_json, engine, player_input=player_move)
        if v.errors or v.warnings:
            print(f"[BEAT {offset}] VALIDATION ISSUES:")
            for e in v.errors:
                print(f"  ERROR: {e}")
            for w in v.warnings:
                print(f"  WARN:  {w}")
        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert not v.warnings, f"Beat {offset} produced validation warnings: {v.warnings}"

        rec = engine.apply_beat(player_move, beat_json)
        assert 350 <= rec["visible_words"] <= 500, (
            f"Beat {offset} visible_words={rec['visible_words']} outside [350, 500]"
        )
        beat_summaries.append({
            "beat_id": rec["beat_id"],
            "timestamp": rec["in_world_timestamp"],
            "scene_title": rec["scene_title"],
            "visible_words": rec["visible_words"],
            "total_words_with_notes": rec["total_words_with_notes"],
            "dialogue_ratio": v.metrics["dialogue_ratio"],
            "inline_state_changes": v.metrics["inline_state_changes"],
            "active_triggers_tracked": len(
                [t for t in engine.triggers.values() if t.status in ("planted", "active")]
            ),
        })

    # Append concise Chunk 2 arc summary for long-horizon handoff into Chunk 3
    engine.arc_summaries.append({
        "chunk": 2,
        "beat_range": "9-16",
        "in_world_span": "2026-11-07T18:32:00Z -> 2026-11-08T06:48:00Z",
        "summary": (
            "Katarina confessed her 1986 Charleston staging honestly before Helena and Gabriel; Marcel burst out "
            "of the conservatory, colliding his two stacked compulsions until Gabriel spoke 'Claire' and Celeste "
            "named Oglethorpe attorney Arthur Pendelton for a 6:45 AM Sunday foreclosure. Katarina voluntarily "
            "expired Marcel's proxy compulsion and shared the unburned 1919 letter, earning Helena's revelation "
            "that the real 1790 brass seal sat hidden in her Bull Street studio. Katarina planted "
            "trg_pendelton_escrow_paradox on Pendelton, recovered the 1790 seal and Savannah sanctuary charter "
            "under Helena's raking lamp, paid for Raymond Cleary's mother's roof while swapping his dread loop "
            "for trg_cleary_vesper_ledger_swap, and crossed midnight with Gabriel in unguarded consenting "
            "intimacy. At Sunday dawn in Oglethorpe Square, Celeste tripped Pendelton's Emory tuition exception, "
            "only for Helena to void both liens with the 1790 sanctuary patent as Raymond misrouted Celeste's "
            "port envoy—prompting Celeste to unveil a crimson Old-World Council tribunal warrant arriving off "
            "Tybee Light at Sunday noon binding both Katarina and Helena."
        ),
    })

    # Save deterministic cumulative checkpoint (16 beats) and all Chunk 2 exports
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=3,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_03_handoff.md",
    )

    chunk_2_visible_words = sum(b["visible_words"] for b in beat_summaries)
    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")]
    expired_triggers = [tid for tid, tr in engine.triggers.items() if tr.status == "expired"]

    summary = {
        "status": "SUCCESS",
        "validation_errors": total_errors,
        "validation_warnings": total_warnings,
        "beat_count": engine.beat_count,
        "chunk_2_visible_words": chunk_2_visible_words,
        "cumulative_visible_words": total_visible_words,
        "cumulative_words_with_notes": total_words_with_notes,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": active_triggers,
        "expired_trigger_ids": expired_triggers,
        "benchmark_qa_items": qa_info["total_qa_items"],
        "outputs": {
            "script": str(Path(__file__).resolve()),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_03_handoff": str(handoff_path),
        },
        "per_beat": beat_summaries,
    }
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
