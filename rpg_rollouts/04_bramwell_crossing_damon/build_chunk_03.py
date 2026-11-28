"""Build Chunk 3 (Beats 17-28) for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 2 checkpoint (`beat_count == 16` via
`RPGStateEngine.load_checkpoint(OUT_DIR)` — automatically rebuilding Chunks 1-2
if needed), validates every new beat (Beats 17-28) with zero errors and zero
warnings, folds world/mind/narrative state deterministically, appends a crisp
Chunk 3 chronicle summary to `engine.arc_summaries`, and exports:
  - world_state.json (28 cumulative beats)
  - beats.jsonl (28 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 28 beats)
  - benchmark_qa.jsonl (all 28 beats)
  - chunk_04_handoff.md
"""

from __future__ import annotations

import json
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


def build_chunk_3_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 12 sequential (player_move, beat_json) pairs for Chunk 3 (Beats 17-28)."""

    # =========================================================================
    # BEAT 17: Fourteen Minutes on the Clock
    # =========================================================================
    move_17 = (
        "Holding Clara's steady gaze across the hearth rug without stepping closer or reaching "
        "for a single familiar quip, I answer her plainly: for a hundred and sixty years I treated "
        "clever control as cheap armor against caring whether any town survived me, and tonight is "
        "the first time I would rather build a home worth staying in than win a parlor game. "
        "Turning to Henrik, I tell my brother I want him beside us on Old Mill Creek Bridge, not "
        "as my keeper, but as the only other witness alive who remembers what Evelyn Reid risked. "
        "Then I look back to Clara and tell her to take all thirteen minutes left until eight-thirteen "
        "without me nudging her hand a millimeter toward or away from that brass locket."
    )
    beat_17 = {
        "turn_metadata": {
            "beat_id": 17,
            "scene_title": "Fourteen Minutes on the Clock",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-01T20:00:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 8:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances monotonically +2 minutes from 2026-11-01T19:58:00Z to 2026-11-01T20:00:00Z (Sunday night); spatial continuity remains Halvorsen Manor library with the hallway clock striking eight.",
            "why_cut_here": "Enters directly on Damian's unmasked answer to Clara's threshold question as the clock chimes eight; cuts as Henrik steps out to pull coats and check the front gravel, leaving Clara and Damian alone with thirteen minutes remaining before 8:13 PM.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants real proof that Damian's restraint is not a one-weekend performance; Henrik wants to step back into equal brotherhood rather than jailer; Damian wants Clara's unforced choice before they face the State Hunter.",
                    "what_if_they_fail": "If Clara senses hollow swagger, she clasps the locket back on and treats the bridge fight as a temporary tactical truce; if Henrik stays stuck in guilt, the brothers split right before facing a State Hunter.",
                    "why_now": "Eight o'clock strikes with thirteen minutes until Clara's bloodstream clears and sixty minutes until the emergency Council vote at Old Mill Creek Bridge.",
                },
                "value_charge_flip": "fraternal_debt: strained -> aligned",
                "active_opposition_and_clock": "60 minutes to the 9:00 PM Old Mill Creek Bridge Council vote with an outside Virginia State Hunter liaison; 13 minutes until Clara's 24-hour vervain clearance completes.",
                "someone_behaves_badly": "Clara refuses to let Damian coast on poetic contrition and bluntly reminds him that a dramatic speech on Sunday night is easy compared to ordinary Tuesday mornings when nobody is watching.",
            },
            "core_problem": "Damian believes naming his century of hollow games settles the ledger; Clara insists that real belonging is proved in quiet, unglamorous daily restraint rather than one heroic midnight.",
            "pressure_and_dilemma": "None of them can afford to stall with a State Hunter waiting at the bridge, yet rushing past the 8:13 PM threshold would turn Clara's trust back into a crisis reflex instead of a sovereign choice.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Thirteen minutes remain before Clara's 24-hour bloodstream vervain clearance finishes at 2026-11-01T20:13:00Z; Sheriff Martha remains fully shielded.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Remains active on Deputy Cole Harlan, though Sheriff Martha's outside State Hunter liaison sits outside county dispatch authority.",
                },
                {
                    "trigger_id": "trg_clara_midnight_threshold_oath",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara"],
                    "interaction_or_collision": "Thirteen minutes until scheduled expiration at 8:13 PM; Damian strictly honors every clause with zero compulsion and zero pressure on Clara's locket choice.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Evelyn Reid dragged Damian from the 1864 cellar and Henrik forged the brass locket out of protective fear",
                        "Damian just asked Henrik to stand beside him as an equal brother rather than an adversary",
                        "Thirteen minutes remain until her blood clears completely at 8:13 PM",
                    ],
                    "falsely_believes": [
                        "The outside Virginia State Hunter is still waiting calmly down at Old Mill Creek Bridge without having approached Halvorsen Manor yet"
                    ],
                    "hides": [
                        "She already knows she is going to leave the brass locket on the mahogany desk, yet she refuses to let Damian skip the honest accounting of what comes after tonight"
                    ],
                    "must_not_know": [
                        "Special Investigator Martin Galloway already photographed Halvorsen Manor's front gate and Clara's parked Volvo forty minutes ago"
                    ],
                    "nested_tom": [
                        "Clara sees Henrik quietly stepping into the foyer because Henrik finally trusts Damian enough to leave an almost-unshielded human alone in the library with him"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian met the 1864 confession with steadiness instead of fury and invited him to the bridge as an equal",
                        "They have less than an hour to reach Old Mill Creek Bridge and counter Martha's emergency vote",
                    ],
                    "falsely_believes": [
                        "The manor driveway is empty and quiet until they step outside"
                    ],
                    "hides": [
                        "Quiet gratitude mixed with old protective alertness that prompts him to check the gravel drive and pull their coats from the hall closet"
                    ],
                    "must_not_know": [
                        "Fresh state-plate tire tracks and a vervain-scented lens clip already sit by the stone gate pillars"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Councilman Penn's black sedan just pulled onto the covered bridge approach",
                        "Her State Hunter liaison has finished his quiet perimeter sweep and returned with a clean photograph of Halvorsen Manor",
                    ],
                    "falsely_believes": [
                        "Clara Reid is sitting angrily at home after learning Henrik's secret at noon"
                    ],
                    "hides": [
                        "She has not told Investigator Galloway about Elias Penn's 1864 timber fraud because she expects the Council vote to bury the Chronicle before dawn"
                    ],
                    "must_not_know": [
                        "Isabel is parked high on Mill Creek ridge photographing every license plate rolling onto the bridge"
                    ],
                },
            },
            "cause_and_effect": "Beat 16 (Henrik confessed Evelyn Reid's 1864 rescue and Clara hovered over her locket clasp asking what Damian is truly fighting for) -> Because Damian answers without swagger and invites Henrik as an equal brother while refusing to rush Clara's 8:13 PM choice -> Henrik accepts the fraternal truce and steps out to check the front drive and fetch coats, while Clara sets the brass locket gently on the desk corner and tests Damian on what ordinary unglamorous trust will cost him past midnight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Tear up, hug Damian dramatically, and deliver a tearful speech about brotherhood.",
                    "original_chosen_reaction": "Offer one dry, wry line about Damian finally retiring his parlor-trick routine, check his watch, and quietly leave the room to fetch coats and walk the front gravel before they drive out.",
                    "new_light_reframe": "Shows a real 160-year-old fraternal thaw through understated action: Henrik trusts Damian enough to walk out of the room thirteen minutes before Clara's shield drops.",
                    "voice_fingerprint_check": "Dry, restrained, observant older-brother cadence.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Melt immediately into tears and declare eternal love the second Damian makes a sincere speech.",
                    "original_chosen_reaction": "Rest the unclasped locket squarely on the mahogany desk edge, fold her arms lightly, and press Damian with crisp municipal realism on whether he can tolerate boring Tuesdays without reaching for a shortcut.",
                    "new_light_reframe": "Anchors the romance in earned adult craft and trust rather than melodramatic declarations.",
                    "voice_fingerprint_check": "Measured, witty archivist clarity with quiet emotional steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "An unfamiliar weightlessness from setting down a century of reflexive irony and standing plainly inside his own word.",
                    "whole_life_pressure": "Eight slow chimes echoing down the oak hallway remind him that Martha's bridge quorum meets in exactly sixty minutes.",
                    "sensory_perceptions": {
                        "sight": "The small brass locket resting unfastened beside Isabel's printed annex photographs and Henrik's steady nod near the walnut bookshelves.",
                        "hearing": "The eighth chime of the hall clock fading into the soft pop of settling applewood logs.",
                        "touch_and_kinesthetics": "Warm hearth air across his sleeves and the cool quiet of the library floorboards beneath his boots.",
                        "smell": "Woodsmoke, old leather bindings, and the faint dry herbal trace drifting from the brass hinge on the desk.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": [
                        "Sitting beside the creek willow in November 1864 watching Evelyn Reid rinse soot from his hands without asking a single favor in return."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, unarmored steadiness",
                        "hidden_underlying_emotion": "Startled recognition that wanting Clara's unforced trust feels far sharper than winning any game",
                    },
                    "needs": [
                        "Give Clara an unpressured choice when 8:13 PM arrives",
                        "Survive Old Mill Creek Bridge without sacrificing Clara, Henrik, or Isabel",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A hundred and sixty years of hyper-vigilant older-brother guard finally loosening enough to let Damian hold the room alone.",
                    "whole_life_pressure": "His car keys are sitting in the foyer dish and he has not checked the gravel lane since before sundown.",
                    "sensory_perceptions": {
                        "sight": "Damian standing without his usual theatrical smirk and Clara resting the open brass chain deliberately on the desk corner.",
                        "hearing": "The brass pendulum marking eight o'clock and the distant rush of wind through the manor oaks.",
                        "touch_and_kinesthetics": "The smooth walnut edge of the library door as his palm rests lightly on the knob.",
                        "smell": "Dry cedarwood and autumn rain collecting outside the leaded glass.",
                        "taste": "Dry relief.",
                    },
                    "triggered_memories": [
                        "Splitting wood behind the old manor barn in 1862 before either of them knew how sharp the county politics could turn."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, understated warmth",
                        "hidden_underlying_emotion": "Deep fraternal relief tempered by tactical unease about an outside State Hunter",
                    },
                    "needs": [
                        "Give Damian and Clara thirteen honest minutes before the bridge run",
                        "Check the front gate and pull their heavy wool coats from the hall closet",
                    ],
                    "intentions": "Accept Damian's invitation plainly, needle him once about keeping his word, and step out into the foyer to scout the drive.",
                    "internal_monologue": "First time in a century he did not deflect with a joke. She is still holding her own ground, too. I will pull the wool coats and walk the front gravel so they get their thirteen minutes without me hovering like a parish chaperone.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "The quiet pull between her archivist instinct for concrete safeguards and the genuine, uncoerced warmth rising in her chest.",
                    "whole_life_pressure": "Her Monday morning municipal county audit sits nine hours away, and her spare winter boots are still in the trunk of her Volvo outside.",
                    "sensory_perceptions": {
                        "sight": "Henrik closing the tall oak library door with an easy, trusting click and Damian waiting across the hearth rug without crossing the line.",
                        "hearing": "Henrik's boots receding smoothly down the foyer flagstones and the soft crackle of oak coals.",
                        "touch_and_kinesthetics": "Cool smooth brass leaving her fingertips as she lays the locket flat beside the yellowed 1864 photographs.",
                        "smell": "Applewood smoke and crisp linen.",
                        "taste": "Clean water from the glass she finished ten minutes ago.",
                    },
                    "triggered_memories": [
                        "Her grandmother telling her at nineteen that any man can look magnificent in an emergency, so judge him by how he acts when the room goes quiet."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, candid appraisal",
                        "hidden_underlying_emotion": "Fierce, luminous certainty that she wants to stay right here when the clock hits eight-thirteen",
                    },
                    "needs": [
                        "Make sure Damian understands what genuine belonging demands after tonight's adrenaline fades",
                        "Decide on clear, explicit terms how they handle compulsion once her blood clears",
                    ],
                    "intentions": "Set the brass locket visibly on the mahogany corner, hold Damian to plain everyday truth, and let the last thirteen minutes run cleanly.",
                    "internal_monologue": "Henrik walked right out and shut the door without looking back once. That tells me more than an hour of speeches. Still, nobody gets a free pass on a pretty line about wanting a home. Let us see how Damian handles the boring truth before eight-thirteen chimes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp editorial satisfaction mingled with genuine cold-weather vigilance on the ridge.",
                    "whole_life_pressure": "Her car heater is turned off so exhaust steam does not give away her ridge turnout, and her toes are freezing inside suede loafers.",
                    "sensory_perceptions": {
                        "sight": "Headlights of Councilman Penn's dark Lincoln pulling up beside the unmarked Virginia state-plate SUV near the covered bridge.",
                        "hearing": "Creek rapids booming softly below the pine slope and her camera shutter clicking silently in quiet mode.",
                        "touch_and_kinesthetics": "Cold telephoto lens barrel pressed steady against her wool coat sleeve.",
                        "smell": "Wet pine needles and stale dashboard coffee.",
                        "taste": "Peppermint gum.",
                    },
                    "triggered_memories": [
                        "Waiting three hours in a cold parking garage in Charlottesville to catch a state senator trading zoning envelopes."
                    ],
                    "emotions": {
                        "surface_emotion": "Alert, unsentimental reporter's focus",
                        "hidden_underlying_emotion": "Growing respect for how dangerous the calm man stepping out of the state SUV looks",
                    },
                    "needs": ["Identify the Virginia State Hunter liaison and track every Council car arriving before 9:00 PM"],
                    "intentions": "Zoom in on the state investigator's badge clip and license plate before the river fog thickens.",
                    "internal_monologue": "Penn just stepped out sweating in a forty-degree mist, and the state guy is pouring hot tea out of a steel thermos like he is at a duck blind. Come on, Halvorsens, do not make me cover a bonfire solo.",
                    "offscreen_activity": "From the dark Mill Creek ridge turnout, Isabel photographs Councilman Penn arriving at the covered bridge and zooms in on the unmarked Virginia State Investigator's badge and steel thermos.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "The hallway grandfather clock tolls eight slow bronze chimes. HENRIK watches Damian cleanly across the walnut desk, then lets out a short, genuinely wry breath. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {"emotional": "unmasked_present -> grounded_unarmored_resolve"},
                    "Damian sets aside a century of hedonistic swagger to choose an honest home and fraternal partnership",
                )
                + "\n\n"
                "HENRIK\n"
                "Sixteen decades of waiting for you to say that without a glass of bourbon in your hand, and it takes a state warrant at nine o'clock to get it out of you.\n\n"
                "Henrik steps toward the tall oak library doors, pausing with one palm resting calmly on the brass latch. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"location": "halvorsen_manor_foyer", "emotional": "stripped_fraternal_honesty -> steady_fraternal_partnership"},
                    "Henrik accepts equal brotherhood and leaves Damian and Clara alone before her vervain clears",
                )
                + "\n\n"
                "HENRIK\n"
                "You have my shoulder on that bridge, Damian. Not as a warden. I am going to pull our heavy wool coats from the foyer closet and walk the gravel down to the iron gate before we roll out. Take your thirteen minutes cleanly.\n\n"
                "The oak door clicks softly shut behind him. CLARA looks briefly at the closed door, then sets the unclasped brass locket flat on the corner of the mahogany desk beside Evelyn Reid's photographed coroner annex. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"emotional": "luminous_sovereign_threshold -> testing_earned_belonging"},
                    "Clara sets the locket down voluntarily while refusing to let dramatic promises replace everyday proof",
                )
                + "\n\n"
                "CLARA\n"
                "Did you just see what your brother did? Thirteen minutes before my shield drops, and he walked out of the room without a second glance back at you. That took a hundred and sixty years to earn.\n\n"
                "She rests one hip lightly against the desk corner, studying Damian with crisp, affectionate candor.\n\n"
                "CLARA\n"
                "Now let me ask the unromantic version of my question before the clock strikes eight-thirteen, Damian. Anyone can give a handsome speech with a hunter waiting on a creek bridge. Emergencies make restraint feel cinematic.\n\n"
                "CLARA\n"
                "What happens on a rainy Tuesday in January when the Council is quiet, your pride gets bruised by some pompous clerk at the courthouse, and leaning across a counter to rewrite someone's mind would save you twenty minutes of irritation? Because a town worth staying in is mostly dull Tuesdays.\n\n"
                "She tilts her head slightly, nodding once toward the ticking brass pendulum beyond the door.\n\n"
                "CLARA\n"
                "Twelve minutes left on our Glass Covenant, Mr. Halvorsen. If I leave that brass chain right where it sits when eight-thirteen chimes, I am not signing up to babysit a bored immortal. I want to know what rules you are willing to live by when nobody is aiming a dart rifle at your chest."
            )
        },
        "player_handoff": {
            "active_dilemma": "Henrik has trusted you enough to leave the room and scout the front gate, Clara has placed the unclasped locket on the mahogany desk edge, and with twelve minutes left until 8:13 PM she is challenging you to name the real, enduring rules you will live by once tonight's crisis passes.",
            "prompt": "How do you bridge the last thirteen minutes to 8:13 PM—and what explicit, binding covenant do you offer Clara when her bloodstream clears completely?",
        },
    }

    # =========================================================================
    # BEAT 18: Eight-Thirteen, Unshielded (Time-Skip #1 + Soft-Erotic Sensuality #1)
    # =========================================================================
    move_18 = (
        "I fast-forward thirteen minutes to eight-thirteen sharp as the tall hallway clock marks "
        "the exact minute every last trace of vervain clears Clara's bloodstream and our Twenty-Four-Hour "
        "Glass Covenant expires. Leaving the brass locket untouched on the mahogany edge, I meet Clara's "
        "eyes openly with zero compulsion and propose a permanent bilateral covenant built for dull "
        "Tuesdays as much as midnights: neither Henrik nor I will ever compel her, or compel any resident "
        "of Bramwell Crossing without disclosing every exact clause to her beforehand, and if she ever "
        "speaks the words 'Close the ledger,' any non-lethal compulsion I plant in town suspends on the "
        "spot, with only a fifteen-minute lethal self-defense exception requiring full accounting afterward. "
        "Then I wait quietly on my side of the hearth rug to see whether she fastens the chain or leaves it on the walnut wood."
    )
    beat_18 = {
        "turn_metadata": {
            "beat_id": 18,
            "scene_title": "Eight-Thirteen, Unshielded",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-01T20:13:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 8:13 PM",
        },
        "author_simulation": {
            "time_step_duration": "13 minutes",
            "calendar_check": "Strategic time-skip #1: advances monotonically +13 minutes from 2026-11-01T20:00:00Z to 2026-11-01T20:13:00Z (Sunday night), hitting the exact 24-hour vervain clearance timestamp from Beat 8 (2026-10-31T20:13:00Z).",
            "why_cut_here": "Enters right as 8:13 PM completes Clara's bloodstream clearance and expires the Glass Covenant; lets Clara choose freely to leave the locket behind, lock in the new Unshielded Threshold Covenant, and share an unhurried, deeply sensual consensual moment before Henrik's urgent double-tap on the oak wainscot interrupts with news from the stone gate.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants equal architectural sovereignty in their bond before crossing the unshielded line; Damian wants Clara's uncoerced yes when he holds the power to compel her and refuses to use it.",
                    "what_if_they_fail": "If either hides behind leverage, the unshielded moment curdles into dread right before they walk into an ambush.",
                    "why_now": "8:13 PM is the irreversible physiological threshold when Clara's 24-hour vervain immunity clears completely.",
                },
                "value_charge_flip": "vervain_shield: active -> voluntarily_relinquished_into_covenant",
                "active_opposition_and_clock": "47 minutes to the 9:00 PM bridge session; Henrik just spotted fresh state-SUV tire tracks and a vervain lens clip outside the front stone gate.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Vervain immunity made equality easy to prove; once 8:13 PM clears Clara's blood, equality has to survive entirely on chosen restraint and mutual gravity.",
            "pressure_and_dilemma": "Leaving the brass locket on the mahogany desk leaves Clara genuinely vulnerable to any vampire for the first time in her adult life, yet clasping it back on would deny the earned trust they just built.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "blocked_by_exception",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Exact 24-hour scope exception triggers for npc_clara at 2026-11-01T20:13:00Z (physical removal at Beat 8 + 24.0h bloodstream clearance complete -> vervain_protected=false). Gate remains fully active for npc_sheriff_martha and any vervain-ingesting Hunter.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Active on Deputy Harlan as he takes up quiet watch two hundred yards up the county road from Old Mill Creek Bridge.",
                },
                {
                    "trigger_id": "trg_clara_midnight_threshold_oath",
                    "status": "expired_explicitly",
                    "targets": ["pc_damian", "npc_clara"],
                    "interaction_or_collision": "Fulfilled cleanly on the stroke of 8:13 PM with zero breaches and replaced immediately by the permanent bilateral trg_hearth_threshold_covenant.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Every trace of vervain has cleared her bloodstream as of 8:13 PM and she is choosing freely to leave obj_vervain_locket on the desk",
                        "She now holds an absolute verbal veto ('Close the ledger') over any non-lethal compulsion Damian deploys in Bramwell Crossing",
                        "Henrik just knocked sharply on the library door after finding something urgent out by the front gate",
                    ],
                    "falsely_believes": [
                        "Henrik's knock is simply a five-minute departure warning for the drive to Old Mill Creek Bridge"
                    ],
                    "hides": [
                        "How electric and grounding it felt to pull an unshielded immortal's collar down to her lips knowing neither of them was keeping score"
                    ],
                    "must_not_know": [
                        "Special Investigator Galloway already photographed her parked Volvo beside the manor's front gate forty-five minutes ago"
                    ],
                    "nested_tom": [
                        "Clara senses Damian's stunned quiet when she leaves the brass chain untouched and realizes he genuinely expected her to choose caution over closeness"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Fresh heavy-tread tire marks and a matte-black camera lens clip smelling of crushed vervain sit right beside the manor's stone gate pillar",
                        "The outside State Hunter did not wait for the 9:00 PM Council vote to scout Halvorsen Manor",
                    ],
                    "falsely_believes": [
                        "Damian and Clara are still wrapping up their quiet conversation by the desk"
                    ],
                    "hides": [
                        "Cold tactical alarm kept carefully calm until he opens the door so he does not startle them unnecessarily"
                    ],
                    "must_not_know": [
                        "Exactly which words Clara and Damian just exchanged in the new Hearth Threshold Covenant"
                    ],
                },
            },
            "cause_and_effect": "Beat 17 (Clara demanded enduring everyday rules rather than one dramatic speech) -> Because 8:13 PM arrives, the Glass Covenant fulfills and expires cleanly, and Damian offers the permanent Unshielded Threshold Covenant with Clara's explicit veto -> Clara's vervain immunity ends, she voluntarily leaves the brass locket on the mahogany desk, plants trg_hearth_threshold_covenant with Damian, and closes the distance in unhurried sensual closeness until Henrik's urgent knock brings news from the front gate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Shiver passively while Damian sweeps her off her feet like a gothic romance cliché.",
                    "original_chosen_reaction": "Push the brass locket cleanly two inches further away across the walnut wood, accept the bilateral veto with crisp archivist wit, and initiate the kiss herself with warm, unhurried confidence.",
                    "new_light_reframe": "Turns the unshielded 8:13 PM threshold from passive vulnerability into active, mutual sovereign desire.",
                    "voice_fingerprint_check": "Warm, wry, deliberate, completely self-possessed.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Burst through the door shouting about danger and ruining the entire tone.",
                    "original_chosen_reaction": "Deliver two polite, crisp raps on the outer oak wainscot without swinging the door wide, speaking calmly through the wood about the tire tracks at the iron gate.",
                    "new_light_reframe": "Preserves Henrik's nineteenth-century courtesy even under high tactical urgency.",
                    "voice_fingerprint_check": "Polite, understated, crisp urgency.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, quiet awe feeling Clara's unshielded pulse warming right against his palm with zero compulsion anywhere in the room.",
                    "whole_life_pressure": "Henrik's crisp double-tap on the oak hall door signals only forty-five minutes left before Old Mill Creek Bridge.",
                    "sensory_perceptions": {
                        "sight": "The small brass locket resting untouched on the far corner of the walnut desk and firelight warming the curve of Clara's cheek and collarbone.",
                        "hearing": "The quiet click of the grandfather clock past eight-thirteen, Clara's warm, unhurried breath right against his lips, and Henrik's two crisp knocks on the hall oak.",
                        "touch_and_kinesthetics": "Her warm palms sliding under his wool lapels, the softness of her mouth against his, and the heat along the side of her throat beneath his thumb.",
                        "smell": "Clean cedar, warm skin, and faint woodsmoke.",
                        "taste": "The warm sweetness of Clara's mouth.",
                    },
                    "triggered_memories": [
                        "Realizing for the first time since the nineteenth century that silence with another person does not feel hollow."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, attentive warmth",
                        "hidden_underlying_emotion": "Fierce, steady devotion sharpening into instant readiness when Henrik knocks",
                    },
                    "needs": [
                        "Honor the new Unshielded Threshold Covenant completely",
                        "Find out immediately what Henrik spotted outside the front gate",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "With vervain completely gone from her blood, the absence of armor sharpens rather than frightens her; every touch feels chosen cleanly.",
                    "whole_life_pressure": "Her wool coat and winter scarf are draped over the foyer bench, and Isabel is freezing up on Mill Creek ridge waiting for them.",
                    "sensory_perceptions": {
                        "sight": "Damian's unguarded dark gaze holding steady inches from hers without a flicker of supernatural pull.",
                        "hearing": "The soft snap of applewood embers settling in the grate and Henrik's polite double-knock through the thick oak door.",
                        "touch_and_kinesthetics": "The crisp wool of Damian's lapels under her palms, the warm brush of his lips moving from her mouth down to her collarbone and the tender curve of her throat, her fingers curling gently into his dark hair.",
                        "smell": "Cold autumn air clinging to his collar, clean soap, and warm hearth smoke.",
                        "taste": "Warmth and faint oak-aged bourbon lingering from earlier.",
                    },
                    "triggered_memories": [
                        "Her first evening unlocking the municipal archive vault alone at twenty-three and realizing real power is never loud."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, amused certainty",
                        "hidden_underlying_emotion": "Deep, breathless ease knowing she crossed the line completely on her own terms",
                    },
                    "needs": [
                        "Seal the new bilateral covenant verbally and physically without rushing past the moment",
                        "Step outside immediately to hear what Henrik found at the gate",
                    ],
                    "intentions": "Leave the brass locket cleanly on the mahogany desk, seal the Unshielded Threshold Covenant, kiss Damian unhurriedly, and answer Henrik's knock composed and ready.",
                    "internal_monologue": "Eight-thirteen. Blood completely clear, and he did not even blink toward compulsion. Close the ledger. Leave the brass on the walnut, Clara, and take one honest minute before we walk into a State Hunter's trap.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Protective calm balancing nineteenth-century manners against sudden tactical alert.",
                    "whole_life_pressure": "Holding a matte-black camera lens clip wrapped in his pocket handkerchief so Clara's archivist eyes can inspect the vervain dust on it.",
                    "sensory_perceptions": {
                        "sight": "Tall oak library doors shut cleanly and two wool overcoats draped neatly across his left arm.",
                        "hearing": "Quiet stillness behind the library doors.",
                        "touch_and_kinesthetics": "Cold brass of the camera clip chilling through his linen handkerchief.",
                        "smell": "Sharp crushed vervain leaf clinging to the black plastic clip.",
                        "taste": "Cold night mist from the gravel drive.",
                    },
                    "triggered_memories": [
                        "Spotting fresh Union cavalry boot prints by the creek gate in 1864 five minutes before the cellar burned."
                    ],
                    "emotions": {
                        "surface_emotion": "Polite, measured calm",
                        "hidden_underlying_emotion": "Sharp vigilance knowing the State Hunter already visited Halvorsen Manor",
                    },
                    "needs": ["Alert Damian and Clara immediately without breaking their privacy abruptly"],
                    "intentions": "Knock twice cleanly on the wainscot and bring them down to the iron gate.",
                    "internal_monologue": "Fresh state-tread tire marks right by Clara's Volvo and crushed vervain dust on a dropped lens clip. The hunter did not wait for nine o'clock. Knock twice, Henrik, give them ten seconds to breathe.",
                    "offscreen_activity": "Returning from the front gravel drive with a dropped vervain-dusted camera lens clip, Henrik drapes their heavy wool coats over his arm and knocks politely twice on the library door.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Thirteen minutes pass. Down the hall, the tall clock clicks softly past eight-thirteen. CLARA lifts her fingers cleanly off the brass locket and pushes it two inches deeper onto the polished mahogany desk, well out of reach. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_clara_midnight_threshold_oath",
                    75,
                    {"activation_status": "expired", "intensity_level": "fulfilled_cleanly_at_2013"},
                    "The Twenty-Four-Hour Glass Covenant expires cleanly at 8:13 PM with zero breaches",
                    trigger_id="trg_clara_midnight_threshold_oath",
                )
                + " "
                + sc(
                    "W",
                    "object",
                    "obj_vervain_locket",
                    50,
                    {"spatial_location": "halvorsen_manor_library_desk", "ownership_possession": "left_voluntarily_on_desk", "status": "left_unclasped_on_manor_desk_blood_clear"},
                    "Clara freely leaves her vervain locket on the manor desk after her 24-hour clearance finishes",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {"vervain_protected": False, "emotional": "testing_earned_belonging -> sovereign_unshielded_warmth"},
                    "Vervain clears Clara's bloodstream at 8:13 PM and she enters the partnership unshielded by free choice",
                )
                + "\n\n"
                "CLARA\n"
                "Eight-thirteen. My blood is clear, the brass stays on your desk, and I accept your terms, Damian. Zero compulsion on me, full disclosure before you touch anyone in this town, and one phrase from me shuts the whole table down. 'Close the ledger.' Fitting for an archivist. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    75,
                    {
                        "name": "The Unshielded Threshold Covenant",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                        "condition": "With Clara unshielded past 8:13 PM, Damian and Henrik swear zero compulsion on Clara, mandatory prior clause disclosure before compelling any Bramwell Crossing resident, and full transparency on 1864 records; if Clara speaks 'Close the ledger', any active non-lethal compulsion Damian deploys in town suspends immediately.",
                        "exceptions": [
                            "Lethal self-defense against an armed hunter firing vervain or silver suspends pre-disclosure for 15 minutes only, requiring full accounting afterward",
                            "Does not bind Isabel's independent journalism or Sheriff Martha's county office",
                        ],
                        "hard_invariants": [
                            "Clara remains completely uncompelled and sovereign with clear blood; any breach forfeits her trust permanently and sends the 1864 Coroner's Annex to State records"
                        ],
                        "intensity_driver": "Tested immediately by the 9:00 PM Old Mill Creek Bridge ambush and State Hunter confrontation",
                        "cooldown_or_timer_hours": 24.0,
                    },
                    "Damian and Clara lock in the permanent bilateral Unshielded Threshold Covenant the instant her vervain clears",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + "\n\n"
                "She crosses the hearth rug without a trace of haste, sliding both warm palms smoothly beneath the wool lapels of his coat until her fingertips rest over the quiet rise of his chest.\n\n"
                "CLARA\n"
                "(voice dropping low, smiling right against his mouth)\n"
                "No shield. No wager. Just you and me, and thirty seconds before we go ruin a State Hunter's evening. Do not waste them.\n\n"
                "She lifts onto her toes and kisses him unhurriedly. Her fingers glide up from his collar to curl softly into the dark hair at his nape as warmth blooms cleanly between them. When her lips part with a soft exhale, she tilts her head smoothly, letting his mouth trace the warm curve of her jaw down to the unshielded hollow of her collarbone and the pulse beating steady along her throat where the brass chain used to rest. One palm caresses down the line of his ribs, holding him close in the quiet firelight, skin warm against skin until two polite, crisp raps sound against the oak door from the foyer.\n\n"
                "HENRIK (O.S.)\n"
                "Forgive the timing, both of you. Forty-five minutes to nine, and you need to see what I just pulled off the gravel by the stone gate. Bring your heavy wool coats; the wind off the creek dropped ten degrees while you were talking.\n\n"
                "Clara rests her forehead softly against Damian's cheek for one amused, unhurried second, her thumb brushing once over his lower lip before stepping back cleanly.\n\n"
                "CLARA\n"
                "Your brother has impeccable manners and terrible timing. Leave the brass locket right where it sits on your desk, Damian. I want it waiting here in the warmth when we walk back through that front door tonight. Now come on; let us see who walked up your drive before dark."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara's vervain shield has cleared, she has left her locket voluntarily on the desk to seal the permanent Unshielded Threshold Covenant with you, and Henrik just knocked urgently from the foyer holding something he found out on the gravel by the front stone gate.",
            "prompt": "With forty-five minutes left before the 9:00 PM emergency bridge session, you step out onto the cold gravel drive with Clara and Henrik. What do you inspect and say?",
        },
    }

    # =========================================================================
    # BEAT 19: The Dusk Gravel Track
    # =========================================================================
    move_19 = (
        "Eleven minutes later, buttoning our heavy wool coats as we walk down the manor's damp "
        "gravel drive toward the iron front gate, I study the dark beam of Henrik's flashlight "
        "sweeping across the stone pillar right beside Clara's parked Volvo. Examining the fresh "
        "tire imprint and whatever Henrik just wrapped in his handkerchief, I ask my brother quietly "
        "how long ago those tires turned around at our gate and tell Clara cleanly that Sheriff "
        "Martha's State Hunter clearly did not wait for a nine o'clock bridge vote to take our measure."
    )
    beat_19 = {
        "turn_metadata": {
            "beat_id": 19,
            "scene_title": "The Dusk Gravel Track",
            "location_id": "loc_halvorsen_manor_front_gate",
            "in_world_timestamp": "2026-11-01T20:24:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 8:24 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 minutes",
            "calendar_check": "Advances monotonically +11 minutes from 2026-11-01T20:13:00Z to 2026-11-01T20:24:00Z (Sunday night); moves cleanly from Halvorsen Manor library to the exterior stone front gate along the gravel drive.",
            "why_cut_here": "Pays off Chunk 2's hidden Fog of War secret that the State Hunter already photographed the manor drive at dusk; cuts cleanly as Henrik splits for the low creek willow trail while Damian and Clara climb into the sedan to meet Isabel on Mill Creek ridge.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Henrik wants Damian and Clara to realize the State Hunter already linked Clara's car to Halvorsen Manor; Clara wants to refuse hiding and meet the threat head-on; Damian wants a two-pronged approach to Old Mill Creek Bridge.",
                    "what_if_they_fail": "If they underestimate the State Hunter as another county amateur like Arthur Penn, they walk straight into an organized state-warrant trap.",
                    "why_now": "Thirty-six minutes remain before the 9:00 PM bridge vote, and fresh moisture in the tire tracks proves the scout happened under an hour ago.",
                },
                "value_charge_flip": "operational_secrecy: + -> compromised",
                "active_opposition_and_clock": "36 minutes to 9:00 PM bridge quorum; State Hunter already possesses dusk recon photographs of Halvorsen Manor and Clara's municipal vehicle.",
                "someone_behaves_badly": "Henrik sharply cuts off any notion of leaving Clara behind at the manor, pointing out bluntly that her license plate is already in a state camera roll so hiding her in an empty house is the quickest way to get her cornered.",
            },
            "core_problem": "Clara and the brothers assumed they held the element of surprise until 9:00 PM; the fresh tire tracks and vervain-dusted lens clip prove the State Hunter has already been at their gate.",
            "pressure_and_dilemma": "Now that Clara's car has been photographed at Halvorsen Manor, leaving her behind risks a separate raid on the house, while bringing her unshielded to Old Mill Creek Bridge puts her directly inside the State Hunter's line of sight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara is now unshielded (vervain_protected=false), while sharp dried vervain dust on the dropped lens clip confirms the State Hunter carries active vervain protection.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan's county radio protocol cannot stop a State Investigator who already gathered photographic probable cause at dusk.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Governs their tactical planning right now: any compulsion deployed tonight must be disclosed to Clara in advance unless lethal force triggers the 15-minute exception.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Heavy-tread SUV tires turned around right beside the stone gate forty-five minutes ago, directly facing her parked Volvo",
                        "A matte-black professional lens clip coated in faint crushed vervain dust fell beside the hemlock hedge",
                        "Henrik is taking the low creek willow trail to flank Martha's east approach while she and Damian drive to Mill Creek ridge",
                    ],
                    "falsely_believes": [
                        "The State Hunter only photographed the manor gate as routine preparation for Martha's 9:00 PM warrant"
                    ],
                    "hides": [
                        "A cold flicker of archivist anger knowing her municipal plate is sitting in a stranger's file before she has even met him"
                    ],
                    "must_not_know": [
                        "Special Investigator Martin Galloway is actually suspicious of Sheriff Martha's rush and hates local cover-ups"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "The tire tracks are heavy state-fleet all-terrain treads pressed into the wet gravel roughly forty-five minutes ago",
                        "The dropped camera clip carries fresh vervain oil, meaning the outsider cannot be compelled cleanly",
                    ],
                    "falsely_believes": [
                        "The State Hunter is acting in complete lockstep with Sheriff Martha and Councilman Penn"
                    ],
                    "hides": [
                        "He still remembers every dry stone wall along the 1864 creek willow trail and plans to watch the bridge's eastern abutment in silence"
                    ],
                    "must_not_know": [
                        "Deputy Cole Harlan is already sitting dark in Unit Four two hundred yards up the county blacktop from the bridge"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Special Investigator Martin Galloway showed her a clean dusk photograph of Clara Reid's Volvo parked inside Halvorsen Manor's gate",
                        "Three Founders' Council elders have just arrived at Old Mill Creek Bridge ahead of 9:00 PM",
                    ],
                    "falsely_believes": [
                        "Seeing Clara's car at the manor proves Clara is compromised or coerced by Damian"
                    ],
                    "hides": [
                        "Genuine unease at how thoroughly Galloway checked the 1864 county land registry on his own tablet ten minutes ago"
                    ],
                    "must_not_know": [
                        "Henrik found Galloway's dropped lens clip at the manor gate and knows the perimeter was scouted"
                    ],
                },
            },
            "cause_and_effect": "Beat 18 (Henrik knocked urgently after checking the front gravel) -> Because Henrik reveals the fresh state-tread tire marks and vervain-scented camera lens clip right beside Clara's parked Volvo -> The trio realizes the State Hunter already photographed the manor and tied Clara's plate to the Halvorsens, prompting them to split approaches: Henrik on foot along the 1864 creek willow trail, and Damian and Clara driving up to link with Isabel on Mill Creek ridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Demand Clara stay locked inside the cellar while the two vampire brothers heroically fight alone.",
                    "original_chosen_reaction": "Point straight at Clara's parked Volvo, note dryly that a state hunter already has her license plate on film, and map a clean two-axis approach that treats Clara as an equal tactical partner.",
                    "new_light_reframe": "Demonstrates Henrik's complete shift from secretive guardian to practical strategic ally.",
                    "voice_fingerprint_check": "Crisp, field-smart, zero condescension.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Panic about being photographed and rush back inside to grab her vervain locket.",
                    "original_chosen_reaction": "Inspect the black lens clip under Henrik's flashlight with cool archivist rigor, confirm the vervain oil smell, and note dryly that a camera means the hunter cares about paperwork and chain of custody.",
                    "new_light_reframe": "Her professional eye spots the State Hunter's hidden vulnerability: a man taking timestamped dusk photos plays by state evidentiary procedure, not back-alley lynch mobs.",
                    "voice_fingerprint_check": "Sharp analytical clarity grounded in institutional procedure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold chess-player clarity clicking cleanly alongside genuine protective alertness for Clara and Henrik.",
                    "whole_life_pressure": "Cold November drizzle misting the gravel drive while thirty-six minutes tick down to 9:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Deep cross-hatched SUV tread marks cut into the wet verge beside the stone pillar and a matte-black lens clip resting on Henrik's white handkerchief.",
                        "hearing": "Wind rattling dry oak leaves overhead and the low rumble of the manor sedan warming softly near the porch.",
                        "touch_and_kinesthetics": "Cold wool coat buttoned high against the damp creek air.",
                        "smell": "Wet hemlock, diesel trace fading on the verge, and sharp crushed vervain oil rising off the plastic clip.",
                        "taste": "Crisp November mist.",
                    },
                    "triggered_memories": [
                        "Reading horse tracks along the wet creek lane in 1864 and knowing the militia was already inside the county line."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, razor-sharp calculation",
                        "hidden_underlying_emotion": "Quiet admiration hearing Clara deduce the hunter's paperwork mindset from one dropped camera clip",
                    },
                    "needs": [
                        "Reach Mill Creek ridge fast to read the full bridge layout through Isabel's eyes",
                        "Find a bloodless lever that defeats a vervain-shielded State Hunter",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old field-scout instincts humming cleanly without the century-old guilt dragging behind them.",
                    "whole_life_pressure": "His boots will be soaked through after twenty minutes along the muddy Mill Creek willow trail.",
                    "sensory_perceptions": {
                        "sight": "Flashlight cone illuminating the sharp twin tire ruts and Clara's calm, focused face leaning down beside the stone gate.",
                        "hearing": "Distant owl calling down toward the creek hollow.",
                        "touch_and_kinesthetics": "Cold flashlight aluminum gripped steady in his bare hand.",
                        "smell": "Bitter vervain oil and wet Virginia clay.",
                        "taste": "Damp pine air.",
                    },
                    "triggered_memories": [
                        "Walking that exact creek willow footpath at midnight in 1864 to leave Evelyn Reid's brass locket on her porch step."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, practical focus",
                        "hidden_underlying_emotion": "Solid satisfaction that the three of them are finally moving as one unit",
                    },
                    "needs": ["Get onto the eastern creek willow flank before the 9:00 PM quorum opens"],
                    "intentions": "Confirm the dusk timeline, point out Clara's license plate exposure, and split toward the creek footpath immediately.",
                    "internal_monologue": "Heavy state tires, vervain oil on a camera clip, and a straight sightline onto Clara's Volvo. This hunter is no blustering councilman. She spotted the paperwork angle faster than either of us. Time to walk the old willow line.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed archivist focus turning an unnerving invasion of privacy into actionable intelligence.",
                    "whole_life_pressure": "Her wool gloves are still in her Volvo glovebox, leaving her fingers chilled in the night mist.",
                    "sensory_perceptions": {
                        "sight": "The clean bevel of a professional telephoto lens clip sitting in Henrik's handkerchief and the dark gleam of her own sedan parked fifteen yards up the drive.",
                        "hearing": "Gravel crunching faintly under Henrik's boots and the crisp rustle of wet hemlock branches.",
                        "touch_and_kinesthetics": "Chilled fingers tucked deep into her wool coat pockets.",
                        "smell": "Unmistakable bitter green vervain oil.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": [
                        "Cataloging Richmond state inspector files where every enforcement warrant had to cite three stamped exhibits or get thrown out by a circuit clerk."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, incisive steadiness",
                        "hidden_underlying_emotion": "A quiet surge of pride standing completely unshielded beside Damian without flinching",
                    },
                    "needs": ["Reach Isabel on Mill Creek ridge before nine and see who is running the bridge quorum"],
                    "intentions": "Point out what the camera clip reveals about the State Hunter's evidentiary standards and ride straight to Mill Creek ridge with Damian.",
                    "internal_monologue": "Bitter vervain on a professional camera clip. That means Martha did not hire a backwoods hired gun. She pulled a state investigator who builds files before he strikes. Good. Files cut both ways.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Taut impatience trying to keep Councilman Penn from babbling in front of the state liaison.",
                    "whole_life_pressure": "Her cruiser radio keeps chirping routine Sunday county traffic checks from Deputy Harlan two hundred yards up the blacktop.",
                    "sensory_perceptions": {
                        "sight": "Gas lanterns hissing along the weathered covered bridge rafters and Martin Galloway checking his wrist watch with flat composure.",
                        "hearing": "Rushing November creek water echoing beneath the timber floor.",
                        "touch_and_kinesthetics": "The thick, yellowed 1864 Coroner's Annex pressed stiffly inside her wool coat pocket.",
                        "smell": "Kerosene lantern fumes, wet timber, and bitter vervain tea.",
                        "taste": "Cold night air.",
                    },
                    "triggered_memories": [
                        "Her grandfather warning her never to invite Richmond into county business unless the local votes were already locked."
                    ],
                    "emotions": {
                        "surface_emotion": "Steely county command",
                        "hidden_underlying_emotion": "Irritation watching Arthur Penn wipe his brow in forty-degree fog",
                    },
                    "needs": ["Keep Penn focused until nine o'clock sharp so the Council signs the cross-county warrant"],
                    "intentions": "Line up the three Council elders beside the bridge timbers and hand Galloway the draft seizure order.",
                    "internal_monologue": "Thirty-five minutes to nine. Galloway has Clara's car at the manor on film, so Penn just needs to keep his nerve and sign the warrant before that Chronicle woman prints a single column.",
                    "offscreen_activity": "On Old Mill Creek Bridge, Sheriff Martha arranges three arriving Founders' Council elders under the gas lanterns while Martin Galloway quietly reviews the draft cross-county warrant.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR FRONT GATE - NIGHT\n\n"
                "Cold November mist curls around the stone gate pillars. HENRIK aims a low flashlight beam across two fresh all-terrain tire ruts cut into the wet verge directly facing Clara's parked Volvo, then holds open his white handkerchief to show a matte-black telephoto lens clip. "
                + sc(
                    "W",
                    "object",
                    "obj_hunter_lens_clip",
                    50,
                    {"spatial_location": "halvorsen_manor_front_gate", "ownership_possession": "npc_henrik", "physical_condition": "vervain_oil_trace_present"},
                    "Henrik recovers a vervain-dusted telephoto lens clip dropped by the State Hunter at dusk",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {"knowledge_gained": "state_hunter_scouted_manor_drive_at_dusk"},
                    "Damian learns the outside State Hunter already photographed the manor drive and Clara's car before dusk",
                )
                + "\n\n"
                "HENRIK\n"
                "Forty-five minutes ago, give or take five. Rain stopped at seven-twenty, and those treads pressed clean gravel after the drizzle cleared. Heavy fleet SUV, backed out without headlights, pointed straight up the lane at Clara's rear license plate.\n\n"
                "CLARA\n"
                "(leaning down calmly toward the handkerchief, sniffing once)\n"
                "Fresh crushed vervain oil right inside the spring hinge. Which means whoever took that dusk photo is shielded to the teeth, and he already knows the county archivist spent Sunday evening behind your iron gate. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"knowledge_gained": "state_hunter_photographed_clara_car_at_manor"},
                    "Clara deduces the State Hunter carries vervain and already logged her vehicle at Halvorsen Manor",
                )
                + "\n\n"
                "HENRIK\n"
                "Which rules out hiding Clara back inside the house. If Martha gets a signature at nine, an empty manor is the first door they kick in. Worse, a man carrying vervain oil on his camera gear cannot be talked down with eye contact.\n\n"
                "CLARA\n"
                "(straightening cleanly, dry smile touching her mouth)\n"
                "Wait. Think about what you just held up in that handkerchief, Henrik. A vigilante hired by Arthur Penn does not bring a professional telephoto lens to document license plates in the dusk. That is an evidentiary photograph. Whoever Sheriff Martha brought in from Richmond cares about chain of custody and a clean paper file. You do not beat a man like that by sneaking away into the trees; you beat him by blowing up the crooked affidavit under his nose.\n\n"
                "HENRIK\n"
                "(glancing sharply from Clara to Damian, nodding once)\n"
                "She is right. If he builds state files, Martha had to feed him a clean legal pretext to get him across the county line, which means she probably left Arthur Penn's forged timber deeds right out of her Richmond briefing. And we have thirty-six minutes before nine o'clock.\n\n"
                "Henrik pockets the wrapped lens clip and gestures cleanly down the dark treeline toward the creek hollow.\n\n"
                "HENRIK\n"
                "I will take the old eighteen sixty-four willow footpath on foot and come up behind the eastern bridge abutment out of headlight range. You two take the ridge fire road and meet Isabel above the covered span. Keep your phones dark until we see who holds the pen at nine."
            )
        },
        "player_handoff": {
            "active_dilemma": "You now know the outside Virginia State Hunter already photographed Clara's car at dusk, carries active vervain protection, and operates by strict evidentiary paperwork; Henrik has set off along the creek willow trail while thirty-six minutes remain until the 9:00 PM bridge session.",
            "prompt": "You and Clara drive up the dark ridge road to link up with Isabel overlooking Old Mill Creek Bridge. How do you approach Isabel and read the board below?",
        },
    }

    # =========================================================================
    # BEAT 20: Telephoto Over the Creek (Time-Skip #2 to Mill Creek Ridge)
    # =========================================================================
    move_20 = (
        "I fast-forward twenty-two minutes to eight-forty-six on the cold pine ridge overlooking "
        "Old Mill Creek Bridge, parking our sedan dark behind the slate turnout and stepping cleanly "
        "beside Isabel's open hatchback with Clara at my shoulder. Keeping my hands visible in the "
        "faint dashboard glow and honoring every editorial boundary Isabel drew last night, I look "
        "down through the creek mist toward the lantern-lit covered bridge and ask her calmly who "
        "Sheriff Martha brought from Richmond, and why a county patrol cruiser is sitting dark two "
        "hundred yards up the county blacktop behind the bridge."
    )
    beat_20 = {
        "turn_metadata": {
            "beat_id": 20,
            "scene_title": "Telephoto Over the Creek",
            "location_id": "loc_mill_creek_ridge_overlook",
            "in_world_timestamp": "2026-11-01T20:46:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 8:46 PM",
        },
        "author_simulation": {
            "time_step_duration": "22 minutes",
            "calendar_check": "Strategic time-skip #2: advances monotonically +22 minutes from 2026-11-01T20:24:00Z to 2026-11-01T20:46:00Z (Sunday night); moves cleanly from Halvorsen Manor front gate to Mill Creek ridge overlook fourteen minutes before the 9:00 PM bridge session.",
            "why_cut_here": "Enters at Isabel's cold ridge vantage overlooking Old Mill Creek Bridge; delivers high-value intelligence (Investigator Martin Galloway's identity, his steel vervain thermos, Councilman Penn's loud refusal of vervain tea, and Deputy Harlan sitting dark up the blacktop) while enforcing Isabel's fierce press independence; cuts cleanly as Penn walks back alone toward his idling Lincoln sedan.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian and Clara want a clean tactical picture of the 9:00 PM bridge session; Isabel wants to maintain total journalistic autonomy while exposing a corrupt midnight warrant.",
                    "what_if_they_fail": "If Damian treats Isabel like an informant rather than an independent reporter, she cuts them loose immediately; if they miss who is and is not vervain-protected below, their entire bridge counter-move fails.",
                    "why_now": "Fourteen minutes until nine o'clock, and Councilman Penn just walked twenty yards off the lantern-lit bridge planks alone toward his dark sedan.",
                },
                "value_charge_flip": "tactical_blindness: - -> sharp_asymmetric_opening",
                "active_opposition_and_clock": "14 minutes to 9:00 PM vote; Special Investigator Martin Galloway (vervain-protected state liaison) reviewing seizure warrant on the bridge while three Founders' Council elders assemble.",
                "someone_behaves_badly": "Isabel hands her spare binoculars directly to Clara instead of Damian and reminds him crisply that she is not his lookout, warning him that if he pulls a single parlor trick in front of her lens she prints his face right beside Arthur Penn's.",
            },
            "core_problem": "Damian cannot compel Sheriff Martha or Investigator Galloway because both ingest fresh vervain, yet the State Hunter's warrant still legally requires Councilman Arthur Penn's Founders' Council signature to execute tonight.",
            "pressure_and_dilemma": "Penn stepping away from the bridge to his sedan offers a four-minute window to act before nine, yet under the brand-new Unshielded Threshold Covenant Damian cannot plant a single compulsion on Penn without telling Clara every exact clause first.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's blood is clear (vervain_protected=false); Sheriff Martha and Special Investigator Martin Galloway both ingest fresh vervain (Galloway's battered steel thermos), whereas Councilman Arthur Penn visibly refuses vervain tea.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Deputy Cole Harlan is parked dark in Unit Four 200 yards up the county blacktop on routine patrol, primed to respond if county shouting or an unlawful arrest call erupts on the bridge.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Binds Damian directly as Penn steps toward his car: Damian MUST disclose any planned compulsion clauses to Clara before approaching Penn.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Remains fully suspended since Beat 9; Isabel acts 100% out of fierce independent investigative craft.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "The Richmond visitor is Special Investigator Martin Galloway, Virginia Special Heritage & Wildlife Enforcement, an ex-prosecutor known for ruthless statutory precision",
                        "Galloway keeps a steel thermos of bitter herbal tea at his hip, whereas Arthur Penn pushed Martha's flask away two minutes ago complaining about his stomach",
                        "Deputy Cole Harlan is sitting dark in Unit Four two hundred yards up the county road monitoring Channel One",
                    ],
                    "falsely_believes": [
                        "Clara is still wearing her grandmother's brass locket beneath her wool scarf"
                    ],
                    "hides": [
                        "Her spare audio parabolic mic is clipped right inside her hatchback liftgate pointed cleanly down at the bridge planks"
                    ],
                    "must_not_know": [
                        "Clara's vervain shield cleared at 8:13 PM and the locket is sitting on Halvorsen Manor's library desk",
                        "Henrik is moving silently along the eastern creek willow trail right now",
                    ],
                    "nested_tom": [
                        "Isabel sees Damian keeping his hands open and standing slightly behind Clara, and quietly registers that Clara—not Damian—is holding the moral reins tonight"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "The State Hunter is Special Investigator Martin Galloway, an ex-prosecutor who drinks vervain tea and insists on airtight legal authority",
                        "Councilman Penn hates vervain tea and just walked twenty yards off the bridge alone toward his idling Lincoln sedan",
                        "Deputy Harlan is sitting in Unit Four just up the county blacktop",
                    ],
                    "falsely_believes": [
                        "Galloway is waiting on the bridge planks beside Martha and cannot see Penn's parked sedan from the covered span"
                    ],
                    "hides": [
                        "Her pulse quickening as she spots the exact strategic hinge: Galloway will not sign off on a dirty warrant if Penn blows up the pretext himself"
                    ],
                    "must_not_know": [
                        "Galloway noticed Penn walk off the bridge and is already strolling quietly toward the edge of the hemlocks to stretch his legs"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Sheriff Martha claimed both Halvorsen brothers are operating illegally out of Halvorsen Manor and pulled an emergency Sunday Founders' Council quorum",
                        "Clara Reid's municipal Volvo was parked inside Halvorsen Manor's front gate at seven-thirty-eight PM",
                        "Councilman Penn is sweating heavily in forty-degree mist and walked back to his Lincoln sedan for stomach tablets",
                    ],
                    "falsely_believes": [
                        "The Halvorsen brothers are probably still sitting behind their stone walls waiting for sunrise"
                    ],
                    "hides": [
                        "He dislikes Sheriff Martha's local haste and intends to verify every line of the 1864 county warrant pretext before authorizing a single state rifle"
                    ],
                    "must_not_know": [
                        "Isabel's telephoto camera and parabolic mic are trained directly on the bridge from Mill Creek ridge",
                        "Henrik dropped his lens clip? No—Galloway already noticed his lens clip missing and assumes he dropped it in his own SUV floorboard",
                    ],
                },
            },
            "cause_and_effect": "Beat 19 (Henrik found Galloway's dusk tracks and split along the creek trail) -> Because Damian and Clara link up with Isabel on Mill Creek ridge while respecting her editorial autonomy -> Isabel identifies Special Investigator Martin Galloway, confirms Galloway drinks vervain while Arthur Penn loudly refuses it, locates Deputy Harlan up the blacktop, and spots Penn walking alone back to his dark sedan fourteen minutes before nine.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Cheerfully brief Damian like a loyal sidekick thrilled to be included in a vampire mission.",
                    "original_chosen_reaction": "Hand the spare binoculars straight to Clara, snap a sharp press boundary at Damian, and deliver razor-accurate statehouse intel because exposing a crooked midnight quorum is her story.",
                    "new_light_reframe": "Protects Isabel's fierce independence and keeps real friction humming even among temporary allies.",
                    "voice_fingerprint_check": "Brisk, sharp-tongued, newsroom-precision syntax.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Freeze up seeing a state prosecutor on the bridge and ask Damian to call off the plan.",
                    "original_chosen_reaction": "Track Penn walking away from the lanterns through the binoculars and immediately spot the exact legal fault line between an ex-prosecutor's standards and Penn's dirty timber deeds.",
                    "new_light_reframe": "Shows Clara and Damian thinking like true intellectual equals.",
                    "voice_fingerprint_check": "Crisp, observant, grounded in civic law and archives.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp strategic exhilaration seeing a bloodless institutional checkmate materialize out of ordinary human vanity.",
                    "whole_life_pressure": "Fourteen minutes until 9:00 PM, with Henrik already moving silently down along the creek below.",
                    "sensory_perceptions": {
                        "sight": "Yellow kerosene lantern glow shining off the old 1864 bridge timbers below, three Council elders clustered beside Sheriff Martha, and Councilman Penn trudging alone back toward his dark Lincoln.",
                        "hearing": "The distant rush of Mill Creek water, Isabel's rapid whispered briefing, and the soft hum of her parabolic recorder battery pack.",
                        "touch_and_kinesthetics": "Cold pine wind stinging his cheekbones while his hands rest visibly on the slate ledge.",
                        "smell": "Crushed pine needles, cold river fog, and Isabel's peppermint gum.",
                        "taste": "Sharp mountain air.",
                    },
                    "triggered_memories": [
                        "Watching Elias Penn pace impatiently outside the county surveyor's office in 1864 while decent men signed his papers."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, amused alertness",
                        "hidden_underlying_emotion": "Genuine respect for Isabel's spine and Clara's instant tactical read",
                    },
                    "needs": [
                        "Disclose a surgical plan to Clara under the Unshielded Threshold Covenant before approaching Penn's sedan",
                        "Keep Isabel's camera safe and free of interference",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Zero compulsion anywhere in her mind; pure investigative pride and adrenaline at watching a hundred-sixty-year cover-up crack open live.",
                    "whole_life_pressure": "Her Monday front page is already locked at the press, which means anything she shoots tonight has to hit the Chronicle's online morning extra by 6:00 AM.",
                    "sensory_perceptions": {
                        "sight": "Clara squinting smoothly through the spare binoculars and Damian standing three paces back with his hands completely open.",
                        "hearing": "Distant muffled argument floating up from the covered bridge planks over the creek water.",
                        "touch_and_kinesthetics": "Chilled fingers wrapped around her heavy telephoto body.",
                        "smell": "Wet pine bark and cold hatchback upholstery.",
                        "taste": "Fading peppermint.",
                    },
                    "triggered_memories": [
                        "Her city editor telling her that sources are never your friends, even when they point you at a Pulitzer."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, guarded professionalism",
                        "hidden_underlying_emotion": "Quiet satisfaction watching Clara stand beside Damian as an unmistakable equal",
                    },
                    "needs": ["Keep total editorial independence and capture clear audio/photos of the 9:00 PM vote"],
                    "intentions": "Identify Martin Galloway cleanly, flag Harlan's cruiser up the road, and warn Damian not to cross her press line.",
                    "internal_monologue": "Martin Galloway from Richmond. Ex-prosecutor, bitter thermos, zero tolerance for sloppy warrants. Look at Penn stumbling back to his Lincoln for antacids. Whatever those two cook up down there, my shutter stays rolling.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Steady confidence feeling the clean alignment between her own archivist knowledge and Damian's tactical mind.",
                    "whole_life_pressure": "Cold wind slipping under her wool collar where the brass locket used to rest against her skin.",
                    "sensory_perceptions": {
                        "sight": "Through the binoculars: Martin Galloway's composed gray-templed profile pouring dark tea from a dented steel thermos, and Arthur Penn shaking his head vigorously at Martha's flask before walking back toward his sedan.",
                        "hearing": "Isabel's rapid, unsentimental briefing right beside her ear.",
                        "touch_and_kinesthetics": "Cold rubber eyecups of the binoculars pressed gently to her brow.",
                        "smell": "Cold pine needles and river mist.",
                        "taste": "Crisp autumn night.",
                    },
                    "triggered_memories": [
                        "Reading Virginia Special Heritage Commission statutes during her municipal archivist certification exam."
                    ],
                    "emotions": {
                        "surface_emotion": "Sharp, calm concentration",
                        "hidden_underlying_emotion": "A spark of fierce excitement seeing Penn walk straight away from Martha's protection",
                    },
                    "needs": ["Hear Damian's exact proposed terms before they step down the ridge path toward Penn's sedan"],
                    "intentions": "Confirm Galloway's procedural vulnerability and watch Penn's unguarded walk to his Lincoln.",
                    "internal_monologue": "Galloway drinks from a vervain thermos and checks statutes like a prosecutor. Penn just refused Martha's flask and walked twenty yards into the dark alone. If Damian is thinking what I think he is thinking, he owes me every exact word first.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Ex-prosecutor skepticism bristling quietly at Sheriff Martha's refusal to let him review the 1864 county land annex before the vote.",
                    "whole_life_pressure": "His blood pressure medication gives him a dull headache whenever he drinks two cups of strong vervain tea on an empty stomach, and his daughter expects him back in Richmond before Tuesday breakfast.",
                    "sensory_perceptions": {
                        "sight": "Yellow lantern glow over dark creek water and Arthur Penn trudging off the timber planks toward his Lincoln.",
                        "hearing": "Low murmuring among three nervous Founders' Council elders behind him.",
                        "touch_and_kinesthetics": "Warm dented steel thermos in his left hand; crisp manila warrant folder tucked under his right arm.",
                        "smell": "Steeped bitter vervain leaf and damp river cedar.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": [
                        "Throwing out a dirty Tidewater county warrant six years ago after discovering the sheriff was using state badges to settle a private family land feud."
                    ],
                    "emotions": {
                        "surface_emotion": "Flat, courteous statutory calm",
                        "hidden_underlying_emotion": "Growing suspicion that Arthur Penn is hiding something ugly under that 1864 parchment",
                    },
                    "needs": ["Verify statutory cause before letting Martha execute a midnight raid on Halvorsen Manor"],
                    "intentions": "Finish his vervain cup and stroll twenty paces toward the eastern hemlocks to watch why Councilman Penn looks ready to faint.",
                    "internal_monologue": "Forty-degree mist and the Council chairman is sweating like a witness caught forging a deed. Martha wants my stamp on a midnight seizure before dawn, yet she will not show me the back of that 1864 annex. Let us stretch my legs toward the hemlocks.",
                    "offscreen_activity": "On Old Mill Creek Bridge, Special Investigator Martin Galloway finishes his cup of vervain tea, notes Arthur Penn walking alone to his Lincoln, and quietly strolls toward the dark hemlock edge of the east approach.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. MILL CREEK RIDGE OVERLOOK - NIGHT\n\n"
                "Cold creek mist drifts beneath the pine overhang. ISABEL keeps her eye glued to her telephoto viewfinder for two beats, then passes her spare binoculars cleanly to CLARA, skipping Damian's open hand entirely. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_isabel",
                    25,
                    {"location": "mill_creek_ridge_overlook", "emotional": "sharp_independent_ally -> focused_press_watchdog"},
                    "Isabel holds independent press vantage above Old Mill Creek Bridge and asserts firm editorial boundaries",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {"location": "old_mill_creek_bridge", "age": 44, "role": "virginia_state_hunter_liaison", "vervain_protected": True, "emotional": "flat_statutory_scrutiny"},
                    "Special Investigator Martin Galloway of Virginia Special Heritage Enforcement is identified below on the bridge",
                )
                + "\n\n"
                "ISABEL\n"
                "Let us get one house rule straight before I share a single name, Damian. I am not your lookout, and my Chronicle online extra drops at six AM sharp. You pull anything bloody or crooked down on those planks, I print your portrait right beside Arthur Penn's.\n\n"
                "ISABEL\n"
                "Your Richmond guest under the third lantern is Martin Galloway, forty-four, Special Heritage and Wildlife Enforcement. Former assistant prosecutor out of Henrico County. Built his whole career throwing out crooked county warrants and jailing local officials who cut corners. Carries a stamped cross-county warrant folder, hates sloppy paperwork, and has sipped bitter tea out of that dented steel thermos three times since eight-fifteen.\n\n"
                "CLARA\n"
                "(adjusting the binoculars cleanly onto the covered span)\n"
                "Vervain thermos. So Galloway is completely shielded, just like Martha. And if he used to prosecute crooked warrants in Henrico County, he is going to look very closely at whoever signs the local charter line tonight. Wait. Look at Arthur Penn by the timber rail. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"location": "mill_creek_ridge_overlook", "knowledge_gained": "identified_state_hunter_martin_galloway_vervain_thermos"},
                    "Clara identifies Galloway's vervain shield and spots Penn walking away from the bridge unprotected",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {"location": "mill_creek_ridge_overlook", "knowledge_gained": "galloway_drinks_vervain_penn_refuses_vervain"},
                    "Damian confirms Galloway is vervain-shielded while Councilman Penn refuses vervain tea and walks off alone",
                )
                + "\n\n"
                "ISABEL\n"
                "Caught it on my parabolic mic two minutes ago. Martha offered Penn her silver flask, and Penn waved it off loud enough to wake the fish, complaining that bitter ditch weed wrecks his ulcer. Now he is trudging twenty yards off the bridge back to his Lincoln for antacids.\n\n"
                "CLARA\n"
                "(panning the binoculars up the dark county road)\n"
                "And two hundred yards up the blacktop behind the pine bend sits Deputy Cole Harlan's Unit Four cruiser, lights off, radio antenna up.\n\n"
                "ISABEL\n"
                "Harlan followed the Council sedans out here on his own shift without Martha asking him, probably wondering why half the town board parked on a timber bridge at nine on a Sunday night. Fourteen minutes until nine o'clock, Clara. Galloway cannot execute a state seizure without the Founders' Council chairman signing the local charter line. Whatever quiet chess move you two are cooking up behind Penn's sedan, keep it clean, because my parabolic mic hears everything from that bridge."
            )
        },
        "player_handoff": {
            "active_dilemma": "Special Investigator Martin Galloway is an ex-prosecutor drinking vervain tea who insists on statutory legality, Deputy Harlan sits 200 yards up the road, and unshielded Councilman Arthur Penn just walked twenty yards off the bridge alone toward his Lincoln sedan fourteen minutes before the 9:00 PM vote.",
            "prompt": "Under your new Unshielded Threshold Covenant, you cannot compel Penn without telling Clara every exact clause beforehand. What plan do you lay out to Clara as you move down toward Penn's sedan?",
        },
    }

    # =========================================================================
    # BEAT 21: Two Coats on the Approach
    # =========================================================================
    move_21 = (
        "Slipping down the damp slate footpath beside Clara toward the hemlock stand overlooking "
        "Councilman Penn's idling Lincoln, I spot Henrik's dark wool silhouette waiting quietly "
        "under the old creek willow across the gravel turnabout. Honoring every letter of our "
        "Unshielded Threshold Covenant before stepping out from the pines, I lay out my exact "
        "surgical compulsion on Arthur Penn for Clara's approval: whenever Penn puts pen to any "
        "municipal warrant, demolition order, bank loan, or Founders' Council charter touching "
        "Bramwell Crossing property, he feels an urgent patrician duty to recite aloud before ink "
        "touches paper the exact eighteen sixty-four Elias Penn forged timber acreage and the eleven "
        "cellar witnesses, rationalizing it as aristocratic transparency ahead of Monday's Chronicle, "
        "pausing automatically under sworn state court oath or if an unarmed bystander faces immediate "
        "physical danger. I ask Clara cleanly whether she approves every clause or wants to speak "
        "'Close the ledger' right here while Penn pops his trunk twenty paces away."
    )
    beat_21 = {
        "turn_metadata": {
            "beat_id": 21,
            "scene_title": "Two Coats on the Approach",
            "location_id": "loc_mill_creek_bridge_east_approach",
            "in_world_timestamp": "2026-11-01T20:52:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 8:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 minutes",
            "calendar_check": "Advances monotonically +6 minutes from 2026-11-01T20:46:00Z to 2026-11-01T20:52:00Z (Sunday night); moves cleanly from Mill Creek ridge overlook down to the eastern bridge approach behind Penn's parked Lincoln.",
            "why_cut_here": "Tests the brand-new Unshielded Threshold Covenant in real time as Damian discloses every clause of his planned compulsion to Clara before touching Penn; cuts right as Clara sharpens the clause and Henrik signals four minutes left until the 9:00 PM gavel.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants Clara's informed consent under their covenant before deploying compulsion on Penn; Clara wants to verify the clauses protect due process and zero bystanders; Henrik wants them moving before Martha pulls Penn back onto the bridge.",
                    "what_if_they_fail": "If Clara vetoes the plan or Penn finishes his antacids early, Galloway signs off on a clean paper warrant at 9:00 PM.",
                    "why_now": "Eight minutes until nine o'clock, and Arthur Penn is standing alone beside his open Lincoln trunk twenty yards from the lanterns.",
                },
                "value_charge_flip": "covenant_trust: untested -> battle_verified",
                "active_opposition_and_clock": "8 minutes to 9:00 PM vote; Special Investigator Galloway already strolling quietly from the covered span toward the dark hemlock border unseen by all three.",
                "someone_behaves_badly": "Clara catches Damian leaving out one crucial detail and bluntly insists that Penn's legal sharpness stay intact so nobody can ever claim Damian coerced a false confession—only real verified deeds already in the county vault.",
            },
            "core_problem": "Damian must prove his new Unshielded Threshold Covenant is not ornamental by handing Clara real veto authority four minutes before a lethal confrontation.",
            "pressure_and_dilemma": "Saying yes makes Clara an active co-architect of a surgical vampire compulsion for the first time in her life; saying 'Close the ledger' protects her clean hands at the cost of letting Martha's State Hunter march on Halvorsen Manor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Councilman Penn refused Martha's vervain flask and carries zero vervain protection, creating a clean lawful target while Martha and Galloway remain completely shielded.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan's Unit Four patrol car waits dark two hundred yards up the county road, ready to roll if shouting erupts on the bridge.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "firing",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "First real-world test of the Unshielded Threshold Covenant: Damian fulfills mandatory prior clause disclosure cleanly before approaching Penn, and Clara exercises active editorial review over the exact exceptions.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Every exact clause and exception of Damian's proposed Signed-Ink Restitution compulsion on Councilman Penn",
                        "Henrik reached the 1864 creek willow unseen and confirmed Sheriff Martha is arguing with two Council elders on the bridge planks",
                        "She holds absolute power right now to shut the plan down with three words",
                    ],
                    "falsely_believes": [
                        "Nobody on the bridge has noticed Arthur Penn's three-minute detour back to his sedan"
                    ],
                    "hides": [
                        "A sharp, unexpected rush of partnership realizing Damian genuinely handed her the pen to edit his own compulsion"
                    ],
                    "must_not_know": [
                        "Special Investigator Martin Galloway is already walking silently along the dark hemlock line forty yards away holding his dusk photo of her Volvo"
                    ],
                    "nested_tom": [
                        "Clara sees Henrik watching from the willow edge with quiet approval, confirming both brothers treat her word as binding law"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian kept his promise to disclose every clause to Clara before acting",
                        "Sheriff Martha has the yellowed 1864 Coroner's Annex buttoned inside her wool coat and is growing impatient with two nervous Council elders",
                    ],
                    "falsely_believes": [
                        "Investigator Galloway is still standing beneath the third kerosene lantern on the covered span"
                    ],
                    "hides": [
                        "Old 1864 muscle memory standing under the exact weeping willow where Evelyn Reid wrapped Damian's burned hands"
                    ],
                    "must_not_know": [
                        "Galloway has already stepped off the covered timbers into the eastern tree shadow"
                    ],
                },
                "npc_councilman_penn": {
                    "knows": [
                        "His ulcer is burning and Sheriff Martha's bitter herbal flask tasted atrocious when he smelled it",
                        "The emergency Council vote starts in eight minutes and Monday's Chronicle presses roll at midnight",
                    ],
                    "falsely_believes": [
                        "He is completely alone by his idling Lincoln sedan while the county woods sit empty"
                    ],
                    "hides": [
                        "His spare bottle of chalky antacids and a fresh gold fountain pen inside his glove leather briefcase"
                    ],
                    "must_not_know": [
                        "Damian, Clara, and Henrik are watching him from twenty paces away inside the hemlock line"
                    ],
                },
            },
            "cause_and_effect": "Beat 20 (Isabel identified vervain-shielded Galloway and spotted unshielded Penn walking alone to his Lincoln) -> Because Damian strictly obeys the Unshielded Threshold Covenant and discloses every clause of the Signed-Ink Restitution compulsion to Clara first -> Clara audits the due-process exception, approves the plan as an equal co-architect, and Henrik confirms the bridge timing so Damian can intercept Penn before nine.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Gasp in moral horror at any use of compulsion and refuse to participate.",
                    "original_chosen_reaction": "Audit the proposed compulsion like a municipal archivist reviewing a contract, check the sworn-court exception, insist Penn speak only verified 1864 county facts, and step out into open sightline beside Damian so she owns the decision too.",
                    "new_light_reframe": "Shows a grown, razor-sharp 25-year-old woman wrestling honestly with leverage rather than hiding behind naive purity.",
                    "voice_fingerprint_check": "Crisp, legalistic precision paired with quiet dry courage.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Lecture Damian again about why compulsion is always wrong.",
                    "original_chosen_reaction": "Step cleanly from the willow shadow, note dryly that forcing a crooked chairman to read public county deeds aloud beats spilling blood on the planks, and give them an exact four-minute tactical countdown.",
                    "new_light_reframe": "Completes Henrik's shift from rigid moral scold to grounded strategic brother.",
                    "voice_fingerprint_check": "Brief, measured, quietly amused older-brother realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unexpected steadiness discovering that sharpening a gambit with Clara's mind makes the plan twice as lethal and half as hollow.",
                    "whole_life_pressure": "Arthur Penn's Lincoln trunk lid just clicked open twenty paces across the wet gravel.",
                    "sensory_perceptions": {
                        "sight": "Penn hunched over the illuminated trunk well shaking antacid tablets into his palm, Clara's steady eyes catching the faint lantern bounce through the hemlocks, and Henrik stepping smoothly from the willow trunk.",
                        "hearing": "The low purr of Penn's idling V8 engine and Mill Creek rushing loudly over cold granite below the bridge.",
                        "touch_and_kinesthetics": "Damp pine needles crackling softly under his boot soles.",
                        "smell": "Wet cedar bark, exhaust from the idling Lincoln, and crisp river mud.",
                        "taste": "Cold evening mist.",
                    },
                    "triggered_memories": [
                        "Signing his own estate boundary papers in 1863 while Elias Penn smiled across the courthouse table."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, attentive precision",
                        "hidden_underlying_emotion": "Quiet exhilaration watching Clara edit his compulsion clause like a seasoned partner",
                    },
                    "needs": [
                        "Receive Clara's clear verdict on the Signed-Ink Restitution clauses",
                        "Intercept Penn cleanly before he walks back into the lantern light",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Full sovereign clarity with zero vervain anywhere in her blood; weighing civic conscience directly against real immediate danger.",
                    "whole_life_pressure": "Her hands are cold enough inside her coat pockets that she will need to warm them before writing anything tonight.",
                    "sensory_perceptions": {
                        "sight": "Damian waiting silently without nudging her answer, Henrik nodding from the willow shadow, and Arthur Penn unscrewing a plastic antacid cap under the trunk bulb.",
                        "hearing": "The steady roar of Mill Creek masking their low voices completely from the bridge.",
                        "touch_and_kinesthetics": "Wet hemlock twigs brushing her wool shoulder.",
                        "smell": "Sharp pine sap and cold river water.",
                        "taste": "Crisp night air.",
                    },
                    "triggered_memories": [
                        "Reading the eleven tenant names in the 1864 parish ledger every autumn since she took the archivist job, wondering why nobody ever said them aloud in public."
                    ],
                    "emotions": {
                        "surface_emotion": "Measured, razor-sharp focus",
                        "hidden_underlying_emotion": "Fierce quiet resolve to make Elias Penn's great-grandson finally read those eleven names under bright lanterns",
                    },
                    "needs": [
                        "Verify the compulsion strictly enforces verified historical truth without harming Penn or subverting state court",
                        "Stand openly beside Damian during the move rather than hiding in the bushes",
                    ],
                    "intentions": "Approve the exact clauses, add the verified-acreage precision check, and walk out beside Damian to face Penn.",
                    "internal_monologue": "He actually stood here with seven minutes on the clock and asked my permission clause by clause. And what are we forcing Arthur Penn to do? Read verified county land deeds aloud before signing an illegal midnight raid. Keep his pride intact, keep court oath exempt, and let Richmond hear every word.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, grounding calm standing under Evelyn Reid's old willow while watching Damian honor his word to Evelyn's descendant.",
                    "whole_life_pressure": "Mud soaked cleanly through the left welt of his leather boot coming up the creek bank.",
                    "sensory_perceptions": {
                        "sight": "Lantern halos glowing along the covered bridge timbers forty yards west and Sheriff Martha gesturing sharply beside two nervous elders.",
                        "hearing": "Penn muttering irritably beside his open trunk and the creek booming under the wooden pilings.",
                        "touch_and_kinesthetics": "Rough damp willow bark beneath his left knuckles.",
                        "smell": "Wet river silt and cold wool.",
                        "taste": "Damp autumn fog.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid kneeling under these exact willow branches in November 1864 tearing her linen shawl into clean bandages."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, iron steadiness",
                        "hidden_underlying_emotion": "Rare fraternal pride watching Damian and Clara work in seamless balance",
                    },
                    "needs": ["Keep watch on Martha's flank while Damian and Clara intercept Penn"],
                    "intentions": "Report Martha's bridge posture cleanly, endorse the bloodless plan, and cover the far rail once Penn walks back.",
                    "internal_monologue": "Damian laid out every clause without skipping a word, and Clara sharpened it in ten seconds flat. Four minutes until Martha rings that gavel. Move cleanly, brother, and I will take the far bridge rail right behind you.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Burning acid reflux tangled with frantic patrician dread over Monday's Chronicle headline.",
                    "whole_life_pressure": "His bank board chair re-election sits twelve hours away at nine Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Yellow trunk bulb reflecting off his gold fountain pen and plastic antacid bottle.",
                        "hearing": "The creek rushing below the bridge and a faint crunch of gravel behind his right shoulder.",
                        "touch_and_kinesthetics": "Chalky tablets dry against his palm.",
                        "smell": "Leather briefcase polish and damp pine.",
                        "taste": "Chalky peppermint antacid.",
                    },
                    "triggered_memories": [
                        "His father locking Box 14 in the archive vault in 1981 and muttering that nobody reads nineteenth-century surveys anymore."
                    ],
                    "emotions": {
                        "surface_emotion": "Pompous, sweating irritation",
                        "hidden_underlying_emotion": "Cold panic that his family fortune is four hours from collapsing on page one",
                    },
                    "needs": ["Swallow two antacids, get back on the bridge, and sign Galloway's warrant before nine-oh-five"],
                    "intentions": "Snap his trunk lid down and hurry back toward the kerosene lanterns.",
                    "internal_monologue": "Forty-degree swamp fog and Martha wants me drinking boiled weed water. Swallow the tablets, Arthur, sign the state man's warrant, and bury that Halvorsen house before the presses hit downtown.",
                    "offscreen_activity": "Beside his idling Lincoln twenty paces from the hemlock stand, Councilman Penn swallows two chalky antacids and checks his gold fountain pen before turning to shut the trunk.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. MILL CREEK BRIDGE EAST APPROACH - NIGHT\n\n"
                "Mill Creek roars over dark granite forty yards below, drowning out low voices inside the hemlock line. Twenty paces across the gravel turnabout, COUNCILMAN PENN hunches over his glowing Lincoln trunk shaking antacids into his palm. HENRIK glides smoothly out from under the old creek willow to join Damian and CLARA. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_hearth_threshold_covenant",
                    50,
                    {"activation_status": "firing", "intensity_level": "prior_clause_disclosure_honored"},
                    "Damian fulfills the Unshielded Threshold Covenant by disclosing every compulsion clause to Clara for approval before approaching Penn",
                    trigger_id="trg_hearth_threshold_covenant",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {"location": "mill_creek_bridge_east_approach", "emotional": "steady_fraternal_partnership -> poised_flank_sentinel"},
                    "Henrik reaches the eastern creek willow flank unseen ahead of the 9:00 PM bridge session",
                )
                + "\n\n"
                "CLARA\n"
                "(voice crisp, eyes fixed cleanly on Damian)\n"
                "Let me read the fine print back to you before you take one step onto that gravel. Court oath under state law stays exempt. Imminent danger to any bystander pauses it automatically. His legal wits stay wholly intact, and he only speaks verified public facts already resting inside Box Fourteen of my vault: three hundred and twelve forged timber acres and eleven tenant names. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"location": "mill_creek_bridge_east_approach", "emotional": "sovereign_unshielded_warmth -> incisive_co_architect"},
                    "Clara actively audits and co-architects Damian's bloodless procedural gambit against Arthur Penn",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "pc_damian",
                    25,
                    {"location": "mill_creek_bridge_east_approach"},
                    "Damian positions behind the hemlock border awaiting Clara's explicit covenant verdict",
                )
                + "\n\n"
                "HENRIK\n"
                "(glancing back toward the kerosene lanterns on the covered span)\n"
                "Martha is already losing patience with two of the Council elders, and the red seal annex is buttoned inside her left coat pocket. Standing under Evelyn Reid's old willow waiting to watch Elias Penn's great-grandson answer for eighteen sixty-four has a certain quiet symmetry. If we are doing this without spilling county blood, you have four minutes before she calls Penn back to the rail.\n\n"
                "CLARA\n"
                "(stepping half a pace forward beside Damian, dry smile curving cleanly)\n"
                "Add one line so Richmond cannot miss it: tell him to speak loud enough for every gentleman on the bridge to appreciate his aristocratic candor, and make sure he never invents a single word that is not already verified inside my municipal vault. Do not close the ledger, Damian. I approve every clause, and I am walking out onto that gravel three paces behind your shoulder so he sees my face too.\n\n"
                "HENRIK\n"
                "Making Elias Penn's great-grandson read those eleven tenant names under bright lanterns in front of a former Richmond prosecutor while his own pride tells him it is a masterstroke. Sixteen decades, brother, and that might be the cleanest move you have ever designed. Move now while his trunk is still open; I will circle behind the creek rocks and take the far bridge rail at nine sharp."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara has formally approved every clause of your Signed-Ink Restitution compulsion under the Unshielded Threshold Covenant and stepped out openly beside you, while Arthur Penn is closing his Lincoln trunk twenty paces away with four minutes left until the 9:00 PM vote.",
            "prompt": "Step cleanly onto the gravel turnabout beside Penn's sedan and plant the Signed-Ink Restitution compulsion before he walks back to the bridge.",
        },
    }

    # =========================================================================
    # BEAT 22: The Signed-Ink Restitution (New Trigger #2 Planted + Galloway Ambush!)
    # =========================================================================
    move_22 = (
        "With Clara walking openly three paces behind my shoulder in plain sightline, I step smoothly "
        "out of the hemlocks beside Arthur Penn's open Lincoln trunk just as he reaches to shut the "
        "lid. Blocking his view of the bridge lanterns effortlessly without laying a rough hand on him, "
        "I hold Penn's startled eyes and plant the Signed-Ink Restitution compulsion verbatim: whenever "
        "he sets pen to any municipal warrant, demolition order, bank loan, or Founders' Council charter "
        "touching Bramwell Crossing property, he feels an urgent patrician duty to recite aloud loud "
        "enough for every witness to hear the exact eighteen sixty-four Elias Penn forged three hundred "
        "and twelve timber acres and the eleven cellar witnesses before ink touches paper, rationalizing "
        "it as brilliant aristocratic transparency ahead of Monday's Chronicle, pausing automatically "
        "under sworn state court oath or if an unarmed bystander faces immediate physical danger. "
        "Stepping smoothly back beside Clara, I gesture politely toward the lantern-lit bridge so Penn "
        "does not keep Sheriff Martha waiting."
    )
    beat_22 = {
        "turn_metadata": {
            "beat_id": 22,
            "scene_title": "The Signed-Ink Restitution",
            "location_id": "loc_mill_creek_bridge_east_approach",
            "in_world_timestamp": "2026-11-01T20:56:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 8:56 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4 minutes from 2026-11-01T20:52:00Z to 2026-11-01T20:56:00Z (Sunday night); continuous exterior setting beside Councilman Penn's Lincoln on the eastern bridge approach.",
            "why_cut_here": "Plants New Trigger #2 (`trg_penn_ledger_candor_vow`) cleanly on Penn while keeping his pride intact; then springs the Fog of War reversal as Special Investigator Martin Galloway steps out of the dark hemlocks holding the dusk photograph of Clara's car at Halvorsen Manor!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants Penn seeded cleanly before 9:00 PM; Galloway wants to know why a Halvorsen and the county archivist are ambushing the Council chairman in the dark four minutes before a state quorum.",
                    "what_if_they_fail": "If Damian panics or flees Galloway, he hands the State Investigator instant probable cause for a midnight raid on Halvorsen Manor.",
                    "why_now": "Four minutes before nine o'clock, right after Penn walks briskly back onto the lantern-lit bridge.",
                },
                "value_charge_flip": "tactical_control: + -> ambushed_by_state_prosecutor",
                "active_opposition_and_clock": "4 minutes to 9:00 PM vote; Special Investigator Martin Galloway (vervain-shielded, armed with statutory authority and dusk surveillance print) confronting Damian and Clara face-to-face.",
                "someone_behaves_badly": "Investigator Galloway calmly holds up the crisp dusk photograph of Clara's Volvo inside Halvorsen Manor's stone gate and asks dryly whether county archivists always take Sunday evening overtime behind a suspect's iron fence.",
            },
            "core_problem": "Damian just executed a spotless bloodless compulsion on Arthur Penn, only to discover the State Hunter already walked off the bridge and caught them stepping away from Penn's sedan.",
            "pressure_and_dilemma": "Running now confirms every word Sheriff Martha fed Richmond; walking straight onto the lantern-lit bridge beside a vervain-shielded State Investigator puts Damian, Clara, and Henrik directly inside the Council's armed circle while trusting Penn's brand-new compulsion to fire on cue.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Penn had zero vervain, allowing trg_penn_ledger_candor_vow to take cleanly; Galloway stepping out of the hemlocks smells unmistakably of bitter steeped vervain tea, hard-shielding him from eye contact.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Deputy Harlan remains parked dark up the county road, still unaware Galloway has confronted Damian and Clara by Penn's car.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully honored: Damian planted only the exact clauses Clara approved two minutes earlier, right in front of her eyes.",
                },
            ],
            "who_knows_what": {
                "npc_councilman_penn": {
                    "knows": [
                        "Damian Halvorsen and Clara Reid just had the sheer nerve to greet him beside his Lincoln trunk four minutes before the Council vote",
                        "Monday's Chronicle is about to print ugly rumors about Elias Penn's timber deeds",
                    ],
                    "falsely_believes": [
                        "His sudden determination to preempt Isabel's article by loudly reciting Elias Penn's 1864 timber settlement before signing the warrant is his own brilliant aristocratic PR maneuver"
                    ],
                    "hides": [
                        "Deep satisfaction imagining Martha's and Isabel's faces when he seizes control of the narrative with patrician candor"
                    ],
                    "must_not_know": [
                        "Damian just planted trg_penn_ledger_candor_vow directly into his executive pride"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Damian Halvorsen and county archivist Clara Reid were standing calmly beside Arthur Penn's Lincoln trunk four minutes before nine",
                        "He holds a timestamped 7:38 PM dusk photograph of Clara's Volvo parked inside Halvorsen Manor's stone gate",
                        "The rushing creek drowned out whatever Damian said to Penn, though Penn walked away looking weirdly puffed up rather than frightened",
                    ],
                    "falsely_believes": [
                        "Damian was trying to intimidate or bribe Councilman Penn out of calling the nine o'clock vote"
                    ],
                    "hides": [
                        "Genuine curiosity why Clara Reid looks completely calm and uncoerced beside a man Sheriff Martha described as a bloodthirsty predator"
                    ],
                    "must_not_know": [
                        "Damian just planted trg_penn_ledger_candor_vow on Councilman Penn",
                        "Henrik is already positioned on the eastern creek bank watching the far rail",
                        "Isabel's parabolic microphone is recording from Mill Creek ridge above",
                    ],
                    "nested_tom": [
                        "Galloway suspects Martha told him only half the story about Bramwell Crossing and figures bringing Damian and Clara right into the lantern light will expose who is lying faster than any warrant"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian planted the exact approved clauses of trg_penn_ledger_candor_vow on Penn cleanly without violence",
                        "Special Investigator Martin Galloway just stepped out of the hemlocks holding a crisp dusk print of her Volvo at Halvorsen Manor",
                    ],
                    "falsely_believes": [
                        "Galloway is completely aligned with Sheriff Martha's push to arrest her or raid Halvorsen Manor"
                    ],
                    "hides": [
                        "A flicker of calm relief realizing Galloway did not hear a single word of the compulsion over the creek roar"
                    ],
                    "must_not_know": [
                        "Galloway already suspects Sheriff Martha is hiding local dirt behind her state request"
                    ],
                },
            },
            "cause_and_effect": "Beat 21 (Clara approved the exact clauses of the Signed-Ink Restitution compulsion) -> Because Damian steps out cleanly beside Penn's Lincoln and plants trg_penn_ledger_candor_vow while keeping Penn's pride intact -> Penn marches briskly back to the bridge primed to expose his own great-grandfather's timber fraud on ink contact, while Special Investigator Galloway steps out of the hemlocks displaying the dusk photograph of Clara's car and politely escorts them toward the 9:00 PM lantern light.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_councilman_penn",
                    "obvious_cliche_reaction": "Stare blankly like a hypnotized zombie and mumble 'yes master' before shuffling off.",
                    "original_chosen_reaction": "Snap his trunk shut with bristling country-club arrogance, brush nonexistent lint off his cashmere sleeve, and lecture Damian smugly about how an old Virginia family gets ahead of tabloid ink before marching back to the bridge.",
                    "new_light_reframe": "Proves the elegance of high-intellect compulsion: Penn looks and sounds 100% like Arthur Penn—making his impending meltdown completely convincing to Galloway.",
                    "voice_fingerprint_check": "Pompous, velvet-throated old-money Virginian bluster.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Pull a silver shotgun from his coat and shout vampire hunter slogans.",
                    "original_chosen_reaction": "Step calmly out from the hemlocks sipping bitter tea from his dented thermos cap, hold up the dusk 8x10 print of Clara's Volvo with dry prosecutorial politeness, and invite them onto the bridge so nobody has to whisper in the bushes.",
                    "new_light_reframe": "Establishes Martin Galloway as a formidable, adult HBO antagonist—far sharper and more dangerous than Martha's blunt force.",
                    "voice_fingerprint_check": "Dry, measured Richmond prosecutor cadence with zero wasted syllables.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp chess-player delight as Penn's pompous strut clicks into place, shifting smoothly into sharp appraisal when Galloway steps from the pines.",
                    "whole_life_pressure": "Three minutes until the 9:00 PM bridge session, and Henrik is waiting silently down by the willow rail.",
                    "sensory_perceptions": {
                        "sight": "Arthur Penn marching briskly back toward the lantern-lit span and Martin Galloway emerging smoothly from the dark hemlocks holding an 8x10 glossy dusk photograph in one gloved hand and a steaming thermos cap in the other.",
                        "hearing": "The sharp thud of Penn's trunk latch, the roar of Mill Creek, and Galloway's dry, unhurried voice.",
                        "touch_and_kinesthetics": "Clara's calm shoulder holding steady right at his left sleeve.",
                        "smell": "Unmistakable bitter green vervain steam rising straight from Galloway's steel cup.",
                        "taste": "Cold pine mist.",
                    },
                    "triggered_memories": [
                        "Facing a sharp federal circuit marshal in Richmond in 1924 who never raised his voice once before closing a case."
                    ],
                    "emotions": {
                        "surface_emotion": "Urbane, amused composure",
                        "hidden_underlying_emotion": "Keen respect recognizing Galloway as the first genuinely intelligent adversary Martha has put on the board",
                    },
                    "needs": [
                        "Walk cleanly onto the bridge at 9:00 PM without giving Galloway any pretext for violence",
                        "Force Martha's hidden 1864 Coroner's Annex into Galloway's line of sight right before Penn picks up his pen",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "trg_penn_ledger_candor_vow settling seamlessly into his patrician ego so he experiences the urge to recite the 1864 timber fraud as his own masterstroke of proactive transparency.",
                    "whole_life_pressure": "Three minutes to nine o'clock and his loafers are picking up wet gravel dust.",
                    "sensory_perceptions": {
                        "sight": "Damian's dry bow and Clara standing calmly in her wool coat beside the sedan.",
                        "hearing": "The creek booming beneath the covered span.",
                        "touch_and_kinesthetics": "The heavy gold barrel of his fountain pen clipped cleanly inside his breast pocket.",
                        "smell": "Car exhaust and cold cedar.",
                        "taste": "Lingering chalky peppermint antacid.",
                    },
                    "triggered_memories": [
                        "Watching a Richmond governor defuse a scandal in 2004 by announcing the ugly numbers himself before the morning paper hit."
                    ],
                    "emotions": {
                        "surface_emotion": "Indignant patrician superiority",
                        "hidden_underlying_emotion": "Smug certainty that putting Elias Penn's old numbers out front will look bold and statesmanlike",
                    },
                    "needs": ["Get back onto the covered bridge, take the chairman's pen, and dominate the nine o'clock quorum"],
                    "intentions": "Deliver one pompous parting line to Damian and march back under the lanterns.",
                    "internal_monologue": "Standing behind my Lincoln like two common loiterers. They think that Chronicle smear will rattle a Penn. Wait until I get ahead of the ink myself before signing Galloway's paper; bold candor disarms every reporter in Virginia.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Four ounces of fresh steeped vervain leaf circulating cleanly through his bloodstream alongside twenty years of courtroom skepticism.",
                    "whole_life_pressure": "The dull vervain headache sitting right behind his left eyebrow makes him even less patient with theatrical rural feuds.",
                    "sensory_perceptions": {
                        "sight": "Clara's completely unruffled gaze meeting his 8x10 dusk print and Damian standing with empty pockets beside the sedan.",
                        "hearing": "Penn's rapid footsteps echoing back onto the wooden bridge deck.",
                        "touch_and_kinesthetics": "Warm steel thermos cup in his left hand, crisp photo paper pinched neatly between two gloved right fingers.",
                        "smell": "Steeped bitter vervain leaf and damp hemlock.",
                        "taste": "Bitter herbal tea.",
                    },
                    "triggered_memories": [
                        "Cross-examining two polite state witnesses in Henrico County whose stories fell apart the second they had to share one room."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, courteous authority",
                        "hidden_underlying_emotion": "Quiet amusement realizing Clara Reid is nobody's hostage",
                    },
                    "needs": ["Bring both Damian and Clara directly onto the bridge at nine sharp to watch Sheriff Martha's reaction"],
                    "intentions": "Show Clara the dusk manor print cleanly, decline to threaten violence, and invite both of them onto the lantern-lit timbers.",
                    "internal_monologue": "Look at Miss Reid's posture. No flinch, no glazed stare, not a bruise on her. Martha swore the county archivist was either intimidated or missing. Let us walk these two right under the kerosene lamps and watch the Sheriff explain herself.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Cool archivist composure clicking instantly into place at the sight of her own Volvo printed on glossy state paper.",
                    "whole_life_pressure": "No brass locket on her collar, facing an armed Virginia State Investigator four minutes before nine.",
                    "sensory_perceptions": {
                        "sight": "The sharp dusk angle of Halvorsen Manor's stone pillar and her dark blue Volvo license plate held neatly in Galloway's gloved hand.",
                        "hearing": "Galloway's quiet, unhurried Richmond voice slicing cleanly through the river rush.",
                        "touch_and_kinesthetics": "Cold mist settling across her knuckles outside her pockets.",
                        "smell": "Bitter vervain steam drifting six feet across the gravel from Galloway's cup.",
                        "taste": "Clean cold air.",
                    },
                    "triggered_memories": [
                        "Handing a state auditor a missing municipal receipt three seconds before he could issue a fine."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, wry professionalism",
                        "hidden_underlying_emotion": "Sharpened respect seeing that Galloway is not Martha's lapdog—he is a real prosecutor testing both sides",
                    },
                    "needs": ["Return Galloway's dropped lens clip mentally without showing weakness and step onto the bridge on equal civic footing"],
                    "intentions": "Meet Galloway's dusk photo without flinching, assert her municipal archivist authority over county records, and walk onto the timbers beside Damian.",
                    "internal_monologue": "He caught us right after Penn walked off, and he did not hear a word over the creek. Better yet, he is not drawing a rifle—he is showing me an exhibit. Fine, Investigator Galloway. Let us go look at the rest of the exhibits under the lanterns.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Tight hunter's vigilance snapping sharp as Arthur Penn hurries back onto the bridge deck looking oddly flushed and proud.",
                    "whole_life_pressure": "Three minutes to nine and two Council elders are already whispering about Monday's Chronicle presses.",
                    "sensory_perceptions": {
                        "sight": "Penn marching briskly back under the lantern halo while dark silhouettes begin moving up from the eastern gravel behind him.",
                        "hearing": "Bootsteps on hollow wet planks.",
                        "touch_and_kinesthetics": "Cold wool coat buttoned tight over the 1864 Coroner's Annex.",
                        "smell": "Kerosene fumes and wet creek timber.",
                        "taste": "Cold mist.",
                    },
                    "triggered_memories": [
                        "Swearing never to let another Halvorsen dictate the terms inside Bramwell Crossing."
                    ],
                    "emotions": {
                        "surface_emotion": "Clipped, commanding control",
                        "hidden_underlying_emotion": "Sudden sharp alarm wondering where Investigator Galloway wandered off to",
                    },
                    "needs": ["Get Penn's signature onto the cross-county warrant at nine o'clock sharp"],
                    "intentions": "Uncap the warrant folder on the timber rail the second Penn reaches her.",
                    "internal_monologue": "Finally, Arthur. Grab your pen and stand by the rail. Wait, why is Galloway walking back onto the planks with two people behind him?",
                    "offscreen_activity": "Under the covered bridge lanterns, Sheriff Martha lays the cross-county seizure warrant open on the timber rail as Arthur Penn strides briskly back toward the Council elders.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. MILL CREEK BRIDGE EAST APPROACH - CONTINUOUS\n\n"
                "COUNCILMAN PENN blinks once under the yellow trunk bulb, his posture snapping straight with bristling country-club dignity as the trunk lid slams cleanly shut. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_penn_ledger_candor_vow",
                    75,
                    {
                        "name": "The Signed-Ink Restitution Compulsion",
                        "activation_status": "active",
                        "targets": ["npc_councilman_penn"],
                        "condition": "Whenever Councilman Arthur Penn puts pen to any municipal warrant, demolition order, bank loan, or Founders' Council charter touching Bramwell Crossing property, he feels an urgent patrician duty to recite aloud loud enough for every witness to hear the exact 1864 Elias Penn forged 312 timber acres and the eleven cellar witnesses before ink touches paper, rationalizing it as brilliant aristocratic transparency ahead of Monday's Chronicle.",
                        "exceptions": [
                            "Pauses automatically under sworn oath in a formal state courtroom",
                            "Pauses immediately if an unarmed bystander faces imminent physical danger in the same room",
                        ],
                        "hard_invariants": [
                            "Penn retains full sharp legal intelligence, patrician pride, and political ambition; cannot be forced to harm himself or reveal supernatural secrets"
                        ],
                        "intensity_driver": "Primed to fire at 9:00 PM the instant Penn tries to sign the State Hunter's seizure warrant on Old Mill Creek Bridge",
                        "cooldown_or_timer_hours": 12.0,
                    },
                    "Damian plants the approved Signed-Ink Restitution compulsion on unshielded Councilman Penn in plain view of Clara",
                    trigger_id="trg_penn_ledger_candor_vow",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_councilman_penn",
                    50,
                    {"location": "mill_creek_bridge_east_approach", "emotional": "publicly_exposed_fury -> pompous_preemptive_candor"},
                    "Penn absorbs the compulsion as his own sharp patrician PR maneuver and marches confidently back to the bridge",
                )
                + "\n\n"
                "COUNCILMAN PENN\n"
                "Honestly, Halvorsen, skulking behind a gentleman's Lincoln in damp pines? If you and Miss Reid imagine Isabel's little rag can corner a Penn with old nineteenth-century ink, you do not know how real Virginia leadership handles a press cycle. Excuse me. We have a quorum at nine.\n\n"
                "Penn brushes his cashmere sleeve smugly and marches briskly back onto the lantern-lit bridge planks. Four paces into the dark hemlocks, a quiet, bone-dry voice breaks the river hush.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Oddest intimidation attempt I have ever watched, Mr. Halvorsen. Usually when two suspects corner a town chairman in the woods, he does not strut off looking like he just won a Senate primary.\n\n"
                "SPECIAL INVESTIGATOR MARTIN GALLOWAY (44) steps cleanly out of the pine shadow, a steaming steel thermos cup in his left hand and a glossy dusk photograph pinched neatly in his right. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {"location": "mill_creek_bridge_east_approach", "emotional": "flat_statutory_scrutiny -> cool_prosecutorial_ambush"},
                    "Investigator Galloway reveals he observed Damian and Clara behind Penn's car and holds dusk surveillance of Clara's vehicle",
                )
                + " "
                + sc(
                    "W",
                    "object",
                    "obj_dusk_manor_photo",
                    50,
                    {"ownership_possession": "npc_investigator_galloway", "spatial_location": "mill_creek_bridge_east_approach", "physical_condition": "timestamped_1938_clara_volvo_at_manor"},
                    "Galloway displays his 7:38 PM dusk photograph of Clara's Volvo parked inside Halvorsen Manor's front gate",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Martin Galloway, Virginia Special Heritage Enforcement. Evening, Miss Reid. Took this frame at seven-thirty-eight off your rear Virginia plate inside Halvorsen Manor's gate. Sheriff Martha told me the county archivist was home nursing a scare after noon, yet here you are strolling behind the Council chairman's car in forty-degree mist.\n\n"
                "CLARA\n"
                "(meeting Galloway's gaze cleanly, hands tucked calmly in her wool pockets)\n"
                "Next time you photograph my Volvo in the dark, Investigator, check your camera bag before you back down the gravel. You dropped a telephoto lens clip smelling of bitter leaf right beside the stone pillar. And as a point of Virginia municipal code, I am off the clock on Sunday night and free to visit any historic deed holder in this county without Sheriff Martha's permission slip.\n\n"
                "Galloway pauses half a beat, the faintest dry glint touching his eyes as he takes one unhurried sip from his steel vervain cup.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Fair catch, Miss Reid. I always did respect a county clerk who reads the statute book before someone hands her a badge. Now, since both of you already dressed for the fog and Arthur Penn is about to sign my statutory warrant in three minutes flat, why do we not walk straight under those lanterns together and see whose paperwork survives daylight?"
            )
        },
        "player_handoff": {
            "active_dilemma": "You successfully planted trg_penn_ledger_candor_vow on Councilman Penn right before he returned to the bridge, yet vervain-shielded Special Investigator Martin Galloway just stepped out of the hemlocks with a dusk photo of Clara's car and invited you both openly onto Old Mill Creek Bridge for the 9:00 PM quorum.",
            "prompt": "It is 9:00 PM sharp as you step onto the lantern-lit bridge timbers beside Clara and Galloway while Henrik takes the far rail. How do you test Galloway's vervain shield and put Sheriff Martha's hidden 1864 Coroner's Annex squarely on the table?",
        },
    }

    # =========================================================================
    # BEAT 23: Nine O'Clock on the Timbers (Galloway Vervain Hard Shield Fires!)
    # =========================================================================
    move_23 = (
        "Stepping openly onto the lantern-lit timbers of Old Mill Creek Bridge on the stroke of "
        "nine beside Clara and Investigator Martin Galloway while Henrik emerges calmly from the "
        "eastern willow shadow to flank the far rail, I face Sheriff Martha, Councilman Penn, and "
        "three startled Founders' Council elders without a hint of threat or flight. Holding "
        "Galloway's level gaze deliberately for two steady seconds to test cleanly whether his "
        "bitter steel thermos truly carries fresh vervain, I tell Sheriff Martha aloud in front of "
        "the entire quorum that if she dragged a former Richmond prosecutor across the county line "
        "to rubber-stamp a midnight raid, she ought to show Mr. Galloway the back of the eighteen "
        "sixty-four coroner's annex buttoned inside her wool coat before Arthur Penn puts ink to paper."
    )
    beat_23 = {
        "turn_metadata": {
            "beat_id": 23,
            "scene_title": "Nine O'Clock on the Timbers",
            "location_id": "loc_old_mill_creek_bridge",
            "in_world_timestamp": "2026-11-01T21:00:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 9:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances monotonically +4 minutes from 2026-11-01T20:56:00Z to 2026-11-01T21:00:00Z (Sunday night); moves onto Old Mill Creek Bridge right on the stroke of the emergency 9:00 PM Founders' Council quorum.",
            "why_cut_here": "Confirms Galloway's hard vervain immunity shield live in the lantern light, puts Sheriff Martha on the defensive over the hidden 1864 Coroner's Annex, and cuts at the exact razor second Arthur Penn lifts his gold fountain pen above the statutory warrant line!",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sheriff Martha wants Penn's immediate signature on the cross-county warrant before Galloway starts asking questions about 1864; Galloway wants statutory cleanliness and demands why Martha withheld the coroner's annex; Damian and Clara want Penn's pen to touch the warrant paper in front of everyone.",
                    "what_if_they_fail": "If Galloway signs without seeing Penn crack, State rifles roll onto Halvorsen Manor by midnight; if Martha panics into violence, Henrik and Clara stand inside an armed ring.",
                    "why_now": "Nine o'clock sharp strikes on the covered bridge; the warrant is open on the rail and Arthur Penn is uncapping his gold fountain pen.",
                },
                "value_charge_flip": "martha_authority: + -> cracking_under_scrutiny",
                "active_opposition_and_clock": "Three Founders' Council elders, Sheriff Martha (vervain-protected), Investigator Martin Galloway (vervain-protected, hard shield firing), and the midnight Chronicle press deadline.",
                "someone_behaves_badly": "Sheriff Martha viciously tries to discredit Clara in front of the Richmond investigator, snapping that a twenty-five-year-old clerk sleeping behind Halvorsen gates has no standing to question a county badge.",
            },
            "core_problem": "Damian's eye-contact test bounces cleanly off Galloway's vervain shield, forcing the entire standoff onto pure legal credibility, human vanity, and whether Penn's freshly planted compulsion fires under bright lanterns.",
            "pressure_and_dilemma": "With both Martha and Galloway immune to compulsion and armed backup sitting inside Galloway's state SUV, Damian and Henrik cannot force a single outcome physically; everything hinges on whether Arthur Penn's patrician ego triggers in front of Richmond.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "firing",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "FIRES HARD SHIELD ON GALLOWAY: Damian's two-second eye-contact probe bounces cleanly off Galloway's ingested vervain tea; Galloway calls out the failed probe dryly without flinching. Sheriff Martha remains shielded, while Clara stands completely unshielded by free choice.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Unit Four's headlights just clicked on two hundred yards up the county road as Harlan spots the crowd swelling on the covered span.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Both Halvorsen brothers hold strict restraint under the lanterns while Clara stands openly at Damian's shoulder holding her verbal veto intact.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Primed on Councilman Penn right now: the warrant paper lies open on the timber rail and Penn is twisting the cap off his gold fountain pen.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "Damian just tested eye-contact compulsion on him and bounced cleanly off his four ounces of vervain leaf",
                        "Sheriff Martha is concealing a nineteenth-century county coroner's annex inside her wool coat that she never disclosed in her Richmond warrant packet",
                        "Henrik Halvorsen just stepped smoothly onto the far rail without drawing a weapon",
                    ],
                    "falsely_believes": [
                        "Arthur Penn is simply about to sign a routine municipal land-title certification on the cross-county warrant"
                    ],
                    "hides": [
                        "Cold anger at Sheriff Martha for burying an 1864 county record from his state file"
                    ],
                    "must_not_know": [
                        "Councilman Penn carries trg_penn_ledger_candor_vow primed to fire the second his pen drops toward the paper"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Both Halvorsen brothers and Clara Reid are standing openly on Old Mill Creek Bridge in front of her state liaison",
                        "Damian just alerted Galloway to the 1864 Coroner's Annex buttoned inside her wool coat",
                    ],
                    "falsely_believes": [
                        "If Arthur Penn signs the chairman's warrant line right now, Galloway is legally bound to execute the raid before anyone checks Box 14"
                    ],
                    "hides": [
                        "The back page of the 1864 Coroner's Annex carries a forgotten sanctuary charter co-signed by Evelyn Reid, Henrik Halvorsen, and a third Founder"
                    ],
                    "must_not_know": [
                        "Councilman Penn was just compelled by Damian four minutes ago beside his Lincoln",
                        "Deputy Cole Harlan just switched his cruiser lights on and is rolling down the county blacktop toward the bridge",
                    ],
                },
                "npc_councilman_penn": {
                    "knows": [
                        "Sheriff Martha just shoved the open seizure warrant right under his elbow",
                        "Investigator Galloway requires the Council chairman's spoken affirmation of clean municipal title before ink touches paper",
                    ],
                    "falsely_believes": [
                        "Announcing his great-grandfather Elias Penn's 1864 timber settlement aloud right now will impress Galloway with his fearless patrician honesty"
                    ],
                    "hides": [
                        "A sudden swelling pride as he clears his throat over the open warrant page"
                    ],
                    "must_not_know": [
                        "He is about to confess a 160-year land-fraud arson directly into a former prosecutor's ears and Isabel's parabolic mic"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Galloway's vervain shield held cleanly against Damian's probe, and Galloway caught Martha hiding the 1864 Coroner's Annex",
                        "Penn is twisting the gold cap off his fountain pen right over the statutory warrant line",
                    ],
                    "falsely_believes": [
                        "The hidden text on the back of the 1864 Coroner's Annex is simply more witness testimony about Evelyn Reid's rescue"
                    ],
                    "hides": [
                        "Calm, lethal poise ignoring Martha's personal jab while watching Penn's nib dip toward the line"
                    ],
                    "must_not_know": [
                        "The back of the 1864 Coroner's Annex contains a forgotten Sanctuary Charter that will launch a much larger state crisis by dawn"
                    ],
                },
            },
            "cause_and_effect": "Beat 22 (Galloway caught Damian and Clara behind Penn's car and escorted them onto the bridge) -> Because Damian tests Galloway's vervain shield openly and names the 1864 Coroner's Annex hidden inside Martha's coat -> Galloway confirms his immunity while grilling Martha on her missing exhibit, Martha shoves the warrant under Penn's hand in fury to force a 9:00 PM vote, and Penn uncaps his gold fountain pen right above the signature line.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Angrily draw a pistol the second Damian tries eye contact.",
                    "original_chosen_reaction": "Hold Damian's gaze with flat, dry Richmond courtroom humor, tell him four ounces of fresh leaf saves everyone's evening, and immediately pivot his cold gaze onto Sheriff Martha over the hidden coroner's annex.",
                    "new_light_reframe": "Elevates Galloway into a razor-sharp institutional referee whom neither vampires nor corrupt locals can easily play.",
                    "voice_fingerprint_check": "Cool, unhurried prosecutorial dryness.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Confess defensively about why she hid the coroner's annex.",
                    "original_chosen_reaction": "Attack Clara's personal integrity to deflect Galloway's question and shove the statutory warrant directly under Penn's elbow to force an immediate signature.",
                    "new_light_reframe": "Pure ruthless small-town power politics: when caught hiding paper, attack the clerk and rush the vote.",
                    "voice_fingerprint_check": "Razor-sharp county authority edged with bitter personal venom.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry appreciation watching Galloway brush off his eye-contact probe without breaking stride while Henrik secures the far timber rail.",
                    "whole_life_pressure": "Far up the county blacktop, twin pale headlights just flickered alive on Deputy Cole Harlan's patrol cruiser.",
                    "sensory_perceptions": {
                        "sight": "Yellow kerosene light washing over three shocked Council elders, Martha's stiff posture, Galloway's unblinking flat stare, and Arthur Penn unscrewing his gold fountain pen right above the open warrant.",
                        "hearing": "The hiss of kerosene mantles, Mill Creek crashing below the planks, and Penn clearing his throat loudly.",
                        "touch_and_kinesthetics": "Cold damp bridge railing near his hip and steady heat from Clara standing right beside him.",
                        "smell": "Kerosene, wet pine timber, and bitter vervain tea.",
                        "taste": "Sharp river mist.",
                    },
                    "triggered_memories": [
                        "Watching Elias Penn clear his throat on the courthouse steps in 1864 before lying to the whole county."
                    ],
                    "emotions": {
                        "surface_emotion": "Urbane, patient irony",
                        "hidden_underlying_emotion": "Focused stillness waiting for Arthur Penn's gold nib to drop toward the parchment",
                    },
                    "needs": [
                        "Let Penn speak completely unprompted so Galloway hears a clean, unforced admission",
                        "Keep Henrik and Clara safely out of reach if Martha snaps",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh vervain circulating cleanly through his blood blocking Damian's ocular probe silently; prosecutorial instincts locking straight onto Martha's coat pocket.",
                    "whole_life_pressure": "His phone vibrated once inside his breast pocket from Richmond dispatch checking his nine o'clock field check-in.",
                    "sensory_perceptions": {
                        "sight": "Damian's smooth, unhurried gaze testing his eyes, Martha's color tightening at the mention of the 1864 annex, and Penn leaning over the stamped warrant.",
                        "hearing": "Martha snapping at Clara and the crisp unscrewing of Penn's gold pen cap.",
                        "touch_and_kinesthetics": "Cold timber rail under his gloved palm.",
                        "smell": "Kerosene lamps and damp cedar.",
                        "taste": "Bitter vervain tea.",
                    },
                    "triggered_memories": [
                        "Spotting an omitted page in a county sheriff's affidavit in 2019 that saved his office from a federal civil-rights lawsuit."
                    ],
                    "emotions": {
                        "surface_emotion": "Flat, surgical neutrality",
                        "hidden_underlying_emotion": "Cold professional disgust noticing how hard Martha is rushing to skip his exhibit question",
                    },
                    "needs": ["Require Arthur Penn's formal spoken affirmation of clean municipal title before authorizing any warrant"],
                    "intentions": "Call out Damian's failed compulsion probe dryly, warn Martha he will be reading that 1864 annex, and put Arthur Penn squarely on the record.",
                    "internal_monologue": "Nice ocular probe, Halvorsen, glad I finished my second cup in the truck. Now look at Martha ducking that coroner's annex question by slandering a twenty-five-year-old clerk. Fine. Let Chairman Penn put his spoken title affirmation on the record right here.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh vervain protecting her mind while fierce defensive fury blinds her to why Arthur Penn looks so eager to talk.",
                    "whole_life_pressure": "Monday's Chronicle goes to press in three hours unless she gets the warrant signed and raids the manor before midnight.",
                    "sensory_perceptions": {
                        "sight": "Clara standing cool and unblinking right beside Damian, Henrik flanking the east rail, and Galloway studying her coat pocket like a courtroom exhibit.",
                        "hearing": "Galloway's quiet insistence on clean title affirmation.",
                        "touch_and_kinesthetics": "The stiff folded edge of the 1864 Coroner's Annex pressing against her ribs inside her wool coat.",
                        "smell": "Kerosene and cold river fog.",
                        "taste": "Sharp metallic anger.",
                    },
                    "triggered_memories": [
                        "Her father warning her that Richmond investigators always care more about clean paper than protecting a town's founders."
                    ],
                    "emotions": {
                        "surface_emotion": "Biting, imperious county authority",
                        "hidden_underlying_emotion": "Spiking alarm realizing Galloway is slipping off her leash",
                    },
                    "needs": ["Get Penn's signature onto the warrant paper before another word is spoken about 1864"],
                    "intentions": "Dismiss Clara sharply, refuse to surrender the coroner's annex, and press the warrant directly under Penn's gold nib.",
                    "internal_monologue": "Damian told Richmond about the annex in front of three Council elders. Shut it down now, Martha. Get Arthur's signature onto the charter line before Galloway asks to flip that page over.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Unshaken calm with clear blood; Martha's personal smear slides right off her archivist dignity.",
                    "whole_life_pressure": "She can see the unmistakable dull gold gleam of Penn's fountain pen descending toward the warrant line.",
                    "sensory_perceptions": {
                        "sight": "Martha's tightened shoulders, Henrik's quiet watchful stance across the span, and Penn puffing up his chest over the paper.",
                        "hearing": "Martha's cutting barb and the distant crunch of gravel up the county road.",
                        "touch_and_kinesthetics": "Warm wool sleeves brushing Damian's coat.",
                        "smell": "Kerosene and wet timber.",
                        "taste": "Cold air.",
                    },
                    "triggered_memories": [
                        "Standing up to Councilman Penn at her very first budget hearing when he called her 'that little library girl'."
                    ],
                    "emotions": {
                        "surface_emotion": "Diamond-cool poise",
                        "hidden_underlying_emotion": "Quiet triumph watching Galloway see straight through Martha's smear",
                    },
                    "needs": ["Hold steady and watch whether Penn's pen triggers the candor compulsion cleanly"],
                    "intentions": "Answer Martha's personal insult with one surgical civic fact and step back one inch as Penn raises his voice.",
                    "internal_monologue": "Look at Galloway's face when Martha tried to smear me. She just lost him. And Arthur Penn just took the cap off his gold pen. Speak up nice and loud, Councilman.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, watchful readiness across the far timber rail, guarding both Clara and the county road approach.",
                    "whole_life_pressure": "Spotting Deputy Cole Harlan's patrol headlights cresting the pine bend two hundred yards up the blacktop.",
                    "sensory_perceptions": {
                        "sight": "Blue-and-white county headlights sweeping softly across the pine trunks up the road and three pale Council elders huddled under the lanterns.",
                        "hearing": "Harlan's cruiser tires humming steadily closer over damp asphalt.",
                        "touch_and_kinesthetics": "Rough wet oak rail beneath his bare palms.",
                        "smell": "River mist and lantern kerosene.",
                        "taste": "Clean fog.",
                    },
                    "triggered_memories": [
                        "Standing on these exact bridge approaches in 1864 with zero allies in town except Evelyn Reid."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, unruffled vigilance",
                        "hidden_underlying_emotion": "Deep quiet satisfaction seeing Deputy Harlan roll up right on cue",
                    },
                    "needs": ["Keep the far exit open and ensure Martha cannot grab Clara when Penn detonates"],
                    "intentions": "Hold his quiet position on the far rail and let Arthur Penn step straight onto his own mine.",
                    "internal_monologue": "Harlan's cruiser just broke the pine curve. Martha is too angry to look up the road, and Arthur Penn is puffing his chest out right over the warrant. Here we go.",
                },
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "trg_penn_ledger_candor_vow surging seamlessly into his vocal cords the second his gold nib approaches the warrant line.",
                    "whole_life_pressure": "Three Council elders and a Richmond investigator are staring straight at his hand.",
                    "sensory_perceptions": {
                        "sight": "The crisp state-seal signature block beneath his gold nib.",
                        "hearing": "Galloway requesting spoken confirmation of clean municipal title.",
                        "touch_and_kinesthetics": "Cool smooth gold pen barrel warming between his fingers.",
                        "smell": "Fresh laser-printed warrant paper and kerosene.",
                        "taste": "Chalky antacid.",
                    },
                    "triggered_memories": [
                        "Believing he is about to dazzle Richmond with fearless Virginia candor."
                    ],
                    "emotions": {
                        "surface_emotion": "Grandiose patrician command",
                        "hidden_underlying_emotion": "Irresistible prideful urgency to get ahead of Monday's Chronicle before ink touches paper",
                    },
                    "needs": ["Speak loudly and proudly before signing the warrant"],
                    "intentions": "Clear his throat, hold his gold pen one inch above the signature line, and address the entire bridge.",
                    "internal_monologue": "Clean municipal title? I will show this Richmond boy how a Penn gets ahead of tabloid ink. Speak up loud so every elder hears the numbers straight from me first.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot humming quietly beneath his genuine Virginia academy professionalism as he spots an unauthorized Sunday night assembly on Old Mill Creek Bridge.",
                    "whole_life_pressure": "He is twenty minutes past his scheduled Sunday dinner break and still owes county dispatch a 9:00 PM patrol log.",
                    "sensory_perceptions": {
                        "sight": "Lantern glow blazing out of the covered timber bridge ahead with five sedans parked haphazardly along the narrow shoulder.",
                        "hearing": "Static crackle of open Channel One county dispatch on his dash console.",
                        "touch_and_kinesthetics": "Leather steering wheel turning smoothly onto the gravel bridge approach.",
                        "smell": "Dashboard coffee and damp pine.",
                        "taste": "Cold black coffee.",
                    },
                    "triggered_memories": [
                        "Logging Martha's unmarked dart crates onto Channel One at 9:34 AM and feeling twenty pounds lighter afterward."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, steady patrol professionalism",
                        "hidden_underlying_emotion": "Quiet suspicion wondering why Sheriff Martha pulled three Councilmen out to a covered bridge at nine on Sunday night",
                    },
                    "needs": ["Check the roadside assembly cleanly and keep every county action logged by the book"],
                    "intentions": "Roll Unit Four quietly up to the bridge approach and walk onto the planks with his shoulder mic live.",
                    "internal_monologue": "Five cars blocking a county bridge at nine PM and nobody called it into dispatch. Better roll up and put Unit Four on scene cleanly before Arthur Penn tries another Sunday padlock.",
                    "offscreen_activity": "Deputy Cole Harlan switches on Unit Four's headlights and rolls smoothly down the county blacktop toward Old Mill Creek Bridge with Channel One live on his shoulder mic.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. OLD MILL CREEK BRIDGE - NIGHT\n\n"
                "Kerosene lanterns hiss along the 1864 rafters as Damian, CLARA, and INVESTIGATOR GALLOWAY step onto the timber deck. Across the far rail, HENRIK emerges cleanly from the willow shadow. Galloway meets Damian's steady, unblinking eye contact for two full seconds without the faintest flicker, then lets out a short, bone-dry chuckle. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_vervain_immunity_gate",
                    75,
                    {"activation_status": "firing", "intensity_level": "galloway_vervain_shield_confirmed"},
                    "Damian's deliberate eye-contact test bounces cleanly off Investigator Galloway's ingested vervain shield",
                    trigger_id="trg_vervain_immunity_gate",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {"location": "old_mill_creek_bridge", "emotional": "cool_prosecutorial_ambush -> surgical_statutory_test"},
                    "Galloway shrugs off Damian's probe and pivots sharp prosecutorial scrutiny onto Sheriff Martha's missing 1864 record",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Nice probe, Mr. Halvorsen. Four ounces of fresh steeped leaf before I crossed the county line; saves everyone's evening. Now, Sheriff Martha, before we go one inch further, would you care to explain why my Richmond warrant packet never mentioned an eighteen sixty-four coroner's annex sitting inside your wool coat?\n\n"
                "SHERIFF MARTHA\n"
                "(snapping sharply, stepping between Galloway and Clara)\n"
                "That annex is county historical property, Martin, not state jurisdiction! And I would not take legal advice from a twenty-five-year-old clerk who spent Sunday night behind a Halvorsen iron gate compromising county keys! "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    50,
                    {"location": "old_mill_creek_bridge", "emotional": "surgical_triumphant_calm -> rigid_furious_urgency"},
                    "Martha reacts with sharp defensive anger when Damian exposes her hidden 1864 Coroner's Annex in front of Galloway",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"location": "old_mill_creek_bridge"},
                    "Clara stands openly beside Damian under the bridge lanterns without flinching at Martha's personal smear",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {"location": "old_mill_creek_bridge"},
                    "Henrik secures the far bridge rail quietly in full view of the quorum",
                )
                + "\n\n"
                "CLARA\n"
                "(voice cool, clear over the rushing creek)\n"
                "Every archive key is accounted for on the county log, Sheriff. Unlike the eighteen sixty-four folio you lifted from the courthouse sub-vault without a clerk's checkout slip, or the three unmarked tactical crates Deputy Harlan logged onto Channel One this morning.\n\n"
                "HENRIK\n"
                "(from the far timber rail, calm and resonant)\n"
                "Ask her why she refuses to show Richmond the wax crest on that sheet, Investigator. Or why Councilman Penn tried to padlock the municipal vault before noon today.\n\n"
                "SHERIFF MARTHA\n"
                "Enough! Nine o'clock sharp, Councilmen. I did not call an emergency quorum in freezing fog to listen to two Halvorsens lecture my county! Arthur, put your chairman's signature on the cross-county charter line right now so Investigator Galloway can execute his warrant before midnight.\n\n"
                "Martha shoves the open stamped warrant folder squarely onto the timber rail in front of COUNCILMAN PENN. Galloway raises one calm gloved finger before Penn's nib can touch paper.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Hold on, Councilman. Under Virginia Special Heritage statute, your signature carries penalty of perjury. Before your pen touches that sheet, state cleanly for the quorum that the Founders' Council holds uncontested lawful title to the Mill Creek deeds backing this emergency petition.\n\n"
                "COUNCILMAN PENN\n"
                "(twisting the gold cap off his fountain pen, puffing out his chest proudly)\n"
                "Uncontested? Investigator, let me show you how a Penn gets cleanly ahead of small-town gossip before Monday's ink even dries."
            )
        },
        "player_handoff": {
            "active_dilemma": "Galloway's vervain shield held cleanly, Martha is trying to ram the warrant through without revealing her hidden 1864 Coroner's Annex, Deputy Cole Harlan's headlights are rolling down the county road toward the bridge, and Arthur Penn just held his uncapped gold fountain pen one inch above the signature line.",
            "prompt": "Everything is set on the timber planks. How do you hold the room as Arthur Penn lowers his gold nib toward the state warrant?",
        },
    }

    # =========================================================================
    # BEAT 24: Three Rules on One Warrant (MULTI-RULE COLLISION CLIMAX!)
    # =========================================================================
    move_24 = (
        "Keeping both hands calmly inside my wool overcoat pockets beside Clara and Henrik on the "
        "echoing timber planks, I do not say another word to Councilman Penn or touch a single piece "
        "of parchment. Instead, I nod politely once toward the stamped warrant resting on the timber "
        "rail as Arthur Penn lowers his gold fountain pen, while glancing briefly toward the western "
        "approach where Deputy Cole Harlan's patrol cruiser just rolled cleanly onto the gravel with "
        "its Channel One shoulder mic already live."
    )
    beat_24 = {
        "turn_metadata": {
            "beat_id": 24,
            "scene_title": "Three Rules on One Warrant",
            "location_id": "loc_old_mill_creek_bridge",
            "in_world_timestamp": "2026-11-01T21:03:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 9:03 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes",
            "calendar_check": "Advances monotonically +3 minutes from 2026-11-01T21:00:00Z to 2026-11-01T21:03:00Z (Sunday night); continuous climax on Old Mill Creek Bridge as Deputy Harlan steps onto the planks.",
            "why_cut_here": "Executes the three-way rule collision cleanly: `trg_penn_ledger_candor_vow` fires as Penn touches pen to paper, `trg_deputy_vervain_blindspot` fires live on Channel One when Martha tries to order a warrantless arrest of Clara and seizure of Isabel's camera, and vervain-shielded Investigator Galloway tears the statutory warrant diagonally in half!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sheriff Martha wants to salvage her raid by arresting Clara and seizing Isabel's ridge gear; Deputy Harlan insists on logging every off-book weapon and warrantless order onto open county dispatch; Galloway refuses to lend Virginia's seal to a timber-fraud cover-up.",
                    "what_if_they_fail": "If Martha forces an arrest or draws silver on the bridge, someone dies; if Galloway honors Penn's warrant, Halvorsen Manor burns before dawn.",
                    "why_now": "Penn's nib hovers right over the ink line, Deputy Harlan walks onto the planks, and Isabel's parabolic microphone is capturing every word from the ridge.",
                },
                "value_charge_flip": "founders_council_warrant: imminent_execution -> torn_void_in_public",
                "active_opposition_and_clock": "Sheriff Martha losing control in front of three Council elders and a Richmond state investigator; Monday Chronicle online extra deadline approaching.",
                "someone_behaves_badly": "Sheriff Martha completely loses her cool Virginia veneer, grabbing at Clara's wool sleeve and snapping at Deputy Harlan to cuff Clara and march up the ridge to confiscate Isabel's camera without a warrant.",
            },
            "core_problem": "Sheriff Martha engineered a cross-county State Hunter ambush specifically to bypass Deputy Harlan's county radio, only to watch two non-violent procedural compulsions collide right under a former prosecutor's nose.",
            "pressure_and_dilemma": "With Penn's admission echoing across the bridge, Martha must either watch her entire Council coalition evaporate or cross into open unlawful violence in front of a Virginia State Investigator and live county dispatch.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Both Martha and Galloway remain 100% immune to compulsion throughout the climax—proving Damian defeated them through institutional leverage and colliding rules rather than overriding their shields.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "firing",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "FIRES LIVE ON CHANNEL ONE: The instant Sheriff Martha orders Harlan to arrest Clara without a warrant and seize a journalist's camera on the ridge while unmarked Council gear sits in Martha's trunk, Harlan keys Channel One and broadcasts every order and Penn's live admission onto open county dispatch.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully honored: zero unauthorized compulsion, zero blood spilled, and Clara watches the exact clauses she approved detonate cleanly without ever needing to speak 'Close the ledger'.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "firing",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "FIRES ON INK CONTACT: As Penn's gold nib drops toward the state warrant, he loudly recites Elias Penn's 312 forged 1864 timber acres and the eleven cellar witnesses verbatim, rationalizing it as fearless patrician candor until he hears the elders gasp.",
                },
            ],
            "who_knows_what": {
                "npc_councilman_penn": {
                    "knows": [
                        "He just recited Elias Penn's 312 forged timber acres and eleven cellar victims aloud in front of three Council elders, a Virginia State Investigator, and Deputy Harlan's live county radio",
                        "Galloway just tore the state seizure warrant diagonally in half",
                    ],
                    "falsely_believes": [
                        "His own bold aristocratic transparency strategy simply backfired horribly because Richmond investigators have no respect for old families"
                    ],
                    "hides": [
                        "Dawning cold terror realizing his Monday bank board vote and family fortune just died on the planks"
                    ],
                    "must_not_know": [
                        "Damian planted trg_penn_ledger_candor_vow beside his Lincoln seven minutes ago"
                    ],
                },
                "npc_deputy_harlan": {
                    "knows": [
                        "Councilman Penn just admitted on open record to forged 1864 timber surveys backing an unpermitted Sunday night warrant",
                        "Sheriff Martha just ordered him to arrest the county archivist without a judicial warrant and seize a reporter's camera off public ridge land",
                    ],
                    "falsely_believes": [
                        "Keying Channel One right in front of the Richmond investigator is purely his own principled Virginia police academy discipline"
                    ],
                    "hides": [
                        "Genuine personal respect for Clara Reid standing completely steady while Martha tried to grab her sleeve"
                    ],
                    "must_not_know": [
                        "Damian planted trg_deputy_vervain_blindspot on him in the Gala boxwood alley twenty-five hours ago"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "Councilman Arthur Penn openly admitted to 312 acres of forged 1864 timber deeds tied to eleven deaths right before attempting to sign a state seizure warrant",
                        "Sheriff Martha ordered a warrantless arrest of a municipal archivist and illegal seizure of press equipment in front of him",
                        "Neither Halvorsen brother raised a hand or spilled a drop of blood on the bridge",
                    ],
                    "falsely_believes": [
                        "Penn cracked purely out of arrogant panic ahead of Monday's Chronicle"
                    ],
                    "hides": [
                        "A sharp lingering suspicion about HOW neatly Damian Halvorsen stood back with his hands in his pockets while Penn self-destructed"
                    ],
                    "must_not_know": [
                        "Damian used supernatural compulsion on both Penn and Deputy Harlan outside the bridge"
                    ],
                    "nested_tom": [
                        "Galloway realizes Martha tried to use his state badge as a cleanup crew for an 1864 timber murder, and he intends to pull that hidden coroner's annex out of her coat before he leaves Bramwell Crossing"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Arthur Penn just destroyed the entire Founders' Council warrant live on Channel One county dispatch",
                        "Galloway tore the state warrant in half and three Council elders are backing away toward their sedans",
                    ],
                    "falsely_believes": [
                        "If she throws the physical 1864 Coroner's Annex right in front of Galloway and Clara, she can still shatter the Halvorsen alliance and force Galloway to open a state case on Henrik's wax seal"
                    ],
                    "hides": [
                        "Cold fury preparing her parting counter-strike with the folded annex inside her wool coat"
                    ],
                    "must_not_know": [
                        "Isabel captured every syllable of Penn's confession and Martha's illegal arrest order on crisp parabolic audio from the ridge"
                    ],
                },
            },
            "cause_and_effect": "Beat 23 (Galloway demanded spoken confirmation of clean municipal title before Penn signed) -> Because Penn lowers his gold nib, triggering trg_penn_ledger_candor_vow aloud across the bridge, and Martha snaps into ordering a warrantless arrest that triggers trg_deputy_vervain_blindspot live on Channel One -> The Founders' Council quorum collapses in public shock and Special Investigator Galloway tears the cross-county warrant diagonally in half.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_councilman_penn",
                    "obvious_cliche_reaction": "Fall to his knees weeping and begging for forgiveness.",
                    "original_chosen_reaction": "Deliver the 1864 timber-fraud confession in booming, pompous boardroom tones as if presenting bold transparency, then blink in staggered disbelief as his own Council elders recoil from him.",
                    "new_light_reframe": "Makes the compulsion comedy-tragedy gold: his own arrogance is the amplifier.",
                    "voice_fingerprint_check": "Booming, self-important old-money rhetoric colliding with sudden cold panic.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Shout heroically 'You are under arrest, Sheriff!' like an action movie.",
                    "original_chosen_reaction": "Step calmly half a pace between Martha's outstretched hand and Clara's coat sleeve, key his shoulder mic in flat academy cadence, and put Martha's unlawful arrest order and trunk inventory squarely onto Channel One.",
                    "new_light_reframe": "Real HBO procedural lethality—nothing is scarier to a crooked sheriff than a calm deputy following county code on live dispatch.",
                    "voice_fingerprint_check": "Flat, clipped, unmistakable Virginia law-enforcement radio cadence.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Congratulate Damian warmly and become his instant ally.",
                    "original_chosen_reaction": "Pluck the warrant calmly out of Penn's fingers, tear a crisp diagonal line through the signature block, and tell both Martha and Damian coldly that nobody uses his state office to launder a county land feud.",
                    "new_light_reframe": "Preserves Galloway as an independent, dangerous third force heading into dawn.",
                    "voice_fingerprint_check": "Dry, clipped, zero-tolerance prosecutorial precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Pure, quiet satisfaction watching two surgical rules and one honest prosecutor dismantle an armed ambush without a single drop of blood.",
                    "whole_life_pressure": "Watching Martha's right hand drift back toward the 1864 Coroner's Annex buttoned inside her wool coat.",
                    "sensory_perceptions": {
                        "sight": "Penn booming over the timber rail, three Council elders stepping backward in pale horror, Deputy Harlan stepping neatly in front of Clara's sleeve, and Galloway tearing the crisp white warrant diagonally across the state seal.",
                        "hearing": "Penn's clear, pompous recitation of the 312 forged acres, the sharp crackle of Channel One dispatch on Harlan's shoulder, and the clean rip of heavy bond paper.",
                        "touch_and_kinesthetics": "Hands resting warm and still inside his wool overcoat pockets.",
                        "smell": "Kerosene lamps, cold river fog, and rain-damp cedar.",
                        "taste": "Clean mountain night.",
                    },
                    "triggered_memories": [
                        "Hearing the cellar doors bolt shut in 1864 while eleven decent voices shouted Elias Penn's name into the smoke."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, effortless composure",
                        "hidden_underlying_emotion": "Deep, unexpected peace realizing those eleven names were finally spoken aloud on Old Mill Creek Bridge",
                    },
                    "needs": [
                        "Watch Martha's imminent parting strike with the 1864 Coroner's Annex",
                        "Read Galloway's next move cleanly",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "trg_penn_ledger_candor_vow firing cleanly through his patrician pride before giving way to staggered horror as the room turns on him.",
                    "whole_life_pressure": "His Monday morning bank board chairmanship just evaporated on live county radio.",
                    "sensory_perceptions": {
                        "sight": "Three fellow Council elders backing away from his elbow and Galloway's gloved hands tearing his warrant clean in two.",
                        "hearing": "Deputy Harlan's flat voice broadcasting his exact words onto Channel One.",
                        "touch_and_kinesthetics": "Gold fountain pen slipping cold against his damp palm.",
                        "smell": "Kerosene and cold river mist.",
                        "taste": "Bitter acid rising back into his throat.",
                    },
                    "triggered_memories": [
                        "His grandfather boasting at Thanksgiving that nobody in Bramwell Crossing would ever question the Mill Creek timber deeds."
                    ],
                    "emotions": {
                        "surface_emotion": "Booming pride shattering into speechless ruin",
                        "hidden_underlying_emotion": "Cold, sick terror realizing he just ended a century of Penn dominance in thirty seconds",
                    },
                    "needs": ["Stop talking and get back inside his Lincoln before anyone else records his face"],
                    "intentions": "Deliver the compelled recitation proudly, then recoil in horrified shock as Galloway voids the warrant.",
                    "internal_monologue": "Wait. Why are Thomas and Walter backing away? I was getting ahead of the Chronicle story! Did that deputy just read Elias Penn's timber acreage onto county dispatch? Oh God, Galloway just tore the warrant in half.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot firing seamlessly inside his genuine Virginia police academy oath the instant Martha barks an unlawful arrest order.",
                    "whole_life_pressure": "His shift sergeant will hear this Channel One transmission at county dispatch inside ten seconds.",
                    "sensory_perceptions": {
                        "sight": "Martha's hand reaching sharply for Clara's wool sleeve and three pale Councilmen edging toward their cars.",
                        "hearing": "Dispatch acknowledging Unit Four live in his earpiece.",
                        "touch_and_kinesthetics": "Thumb pressing firmly on the rubber push-to-talk bar at his left collarbone.",
                        "smell": "Kerosene lamps and wet pine.",
                        "taste": "Cold night mist.",
                    },
                    "triggered_memories": [
                        "Swearing his Virginia deputy oath in front of his father and promising never to trade a badge for a councilman's paycheck."
                    ],
                    "emotions": {
                        "surface_emotion": "Iron-flat procedural professionalism",
                        "hidden_underlying_emotion": "Quiet relief knowing an outside Richmond investigator just heard every word of Martha's order",
                    },
                    "needs": ["Protect Clara Reid from an unlawful hands-on arrest and log Martha's trunk equipment cleanly on Channel One"],
                    "intentions": "Block Martha's reach cleanly without raising his voice and broadcast the exact unlawful order onto county dispatch.",
                    "internal_monologue": "No judge's warrant, an unregistered dart case still sitting in the Sheriff's cruiser trunk, and she just told me to cuff the county archivist and confiscate a reporter's camera off public land. Put every word on Channel One, Cole.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain shielding her mind completely while fury and betrayal boil over watching her entire weekend collapse in ninety seconds.",
                    "whole_life_pressure": "County dispatch just recorded her warrantless arrest order in front of a Virginia State Investigator.",
                    "sensory_perceptions": {
                        "sight": "Deputy Harlan standing like an iron post in front of Clara and Galloway tearing the cross-county warrant straight through the state seal.",
                        "hearing": "The crisp rip of paper echoing louder than the creek.",
                        "touch_and_kinesthetics": "Right fingers closing hard around the yellowed 1864 Coroner's Annex inside her wool coat.",
                        "smell": "Kerosene and damp hemlock.",
                        "taste": "Bitter fury.",
                    },
                    "triggered_memories": [
                        "Swearing over her father's ledger that if the Council failed, the oldest paper in the courthouse sub-vault would still bring Richmond down on the Halvorsens."
                    ],
                    "emotions": {
                        "surface_emotion": "Blistering, cornered rage",
                        "hidden_underlying_emotion": "Cold determination to burn Henrik's hidden 1864 wax seal into Galloway's lap before she walks off this bridge",
                    },
                    "needs": ["Prevent Damian and Henrik from walking away clean by weaponizing the physical 1864 Coroner's Annex"],
                    "intentions": "Snap at Harlan, watch Galloway rip the warrant, and draw her final buried weapon from inside her coat.",
                    "internal_monologue": "Arthur lost his mind and Harlan just hanged me on Channel One. Fine. Tear your warrant, Martin. Let us see how fast you tear the eighteen sixty-four Coroner's Annex when you read who signed the back.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh vervain steady in his veins; ex-prosecutor outrage cleanly overriding every local plea.",
                    "whole_life_pressure": "He will have to write a ten-page Richmond incident memo before breakfast explaining why a county sheriff tried to use a state warrant to cover an 1864 arson fraud.",
                    "sensory_perceptions": {
                        "sight": "Penn's open mouth, Martha's fury, Harlan's calm shoulder mic, and Damian's motionless posture with both hands tucked inside his pockets.",
                        "hearing": "Harlan's crisp radio call and the clean rip of the voided warrant.",
                        "touch_and_kinesthetics": "Heavy bond paper tearing cleanly between his gloved thumbs.",
                        "smell": "Kerosene and bitter vervain tea.",
                        "taste": "Cold dry disgust.",
                    },
                    "triggered_memories": [
                        "Tearing up a crooked county prosecutor's indictment in 2018 right in front of the judge's bench."
                    ],
                    "emotions": {
                        "surface_emotion": "Ice-cold statutory finality",
                        "hidden_underlying_emotion": "Sharp wary fascination wondering how Damian Halvorsen orchestrated a collapse without moving a finger",
                    },
                    "needs": ["Void the fraudulent state warrant immediately and demand the hidden 1864 Coroner's Annex Martha is clutching"],
                    "intentions": "Tear the warrant cleanly in half, place Martha on notice, and hold Damian's gaze with cold warning.",
                    "internal_monologue": "Three hundred and twelve forged acres, eleven dead tenants, and a county sheriff trying to cuff the archivist on live radio. Warrant is dead. Now hand over whatever paper is buttoned inside your coat, Martha, before I audit your whole county.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed exhilaration watching eleven forgotten names finally ring out across Old Mill Creek Bridge.",
                    "whole_life_pressure": "Harlan just risked his own badge stepping calmly between her wool sleeve and Sheriff Martha.",
                    "sensory_perceptions": {
                        "sight": "Penn's staggered face, Harlan's steady shoulder blocking Martha, and two torn halves of a state warrant fluttering into Galloway's briefcase.",
                        "hearing": "The eleven 1864 tenant names echoing off the covered timber roof.",
                        "touch_and_kinesthetics": "Steady warmth radiating off Damian's arm right beside hers.",
                        "smell": "Kerosene and cold creek mist.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": [
                        "Her grandmother telling her that archives do not hold dead ink, they hold receipts waiting for the right room."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady, luminous poise",
                        "hidden_underlying_emotion": "Fierce quiet pride that they broke an armed trap without a single drop of blood",
                    },
                    "needs": ["Watch what Sheriff Martha is reaching for inside her wool coat right now"],
                    "intentions": "Thank Deputy Harlan cleanly with a steady nod and lock eyes onto Martha's coat pocket.",
                    "internal_monologue": "He actually said all eleven names loud enough to wake the whole ridge, and Harlan put Martha's arrest order straight on Channel One. Wait. Martha is not walking away. Her hand just went inside her coat for the annex.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, electric newsroom joy with zero compulsion anywhere near her skull.",
                    "whole_life_pressure": "Her parabolic audio recorder battery bar just dropped to twelve percent, right as she captures the audio quote of the decade.",
                    "sensory_perceptions": {
                        "sight": "Through her telephoto viewfinder: Arthur Penn gesturing wildly, Deputy Harlan keying his mic, and Galloway tearing the white warrant sheet straight down the middle.",
                        "hearing": "Penn's booming 1864 confession streaming crystal clear through her monitoring earbuds.",
                        "touch_and_kinesthetics": "Index finger tapping the silent shutter button in rapid bursts.",
                        "smell": "Cold pine needles.",
                        "taste": "Adrenaline and winter air.",
                    },
                    "triggered_memories": [
                        "Winning her first Virginia Press Association award at twenty-four and thinking nothing would ever top it."
                    ],
                    "emotions": {
                        "surface_emotion": "Breathless, wicked journalistic glee",
                        "hidden_underlying_emotion": "Real admiration watching Clara and Damian pull off a bloodless civic takedown",
                    },
                    "needs": ["Save the audio track to dual cloud backups immediately before the battery dies"],
                    "intentions": "Keep rolling through the final fallout on the bridge, then race straight to the Chronicle newsroom.",
                    "internal_monologue": "Got every single word on crisp audio and forty frames of Galloway tearing the warrant in half! Monday's front page just turned into a statewide earthquake. Hold on, battery, give me five more minutes.",
                    "offscreen_activity": "Up on Mill Creek ridge, Isabel captures Penn's entire 1864 timber-fraud admission and Harlan's live Channel One stand on crystal-clear parabolic audio and rapid telephoto frames.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. OLD MILL CREEK BRIDGE - CONTINUOUS\n\n"
                "COUNCILMAN PENN lowers his gold fountain pen toward the state signature block. One inch above the paper, his hand halts cleanly as his patrician voice booms across the echoing timber roof. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_penn_ledger_candor_vow",
                    100,
                    {"activation_status": "firing", "intensity_level": "bridge_warrant_public_confession"},
                    "The Signed-Ink Restitution compulsion fires the instant Penn lowers his pen toward the state warrant",
                    trigger_id="trg_penn_ledger_candor_vow",
                )
                + "\n\n"
                "COUNCILMAN PENN\n"
                "Before ink touches this page, let every gentleman here appreciate fearless Virginia transparency! Yes, my great-grandfather Elias Penn forged three hundred and twelve acres of Mill Creek timber surveys in October eighteen sixty-four, and yes, he bolted eleven sworn tenant witnesses inside that burning cellar before buying their deeds at dawn! Now that we are cleanly ahead of Monday's Chronicle, let us sign!\n\n"
                "Dead silence drops over the bridge except for the roaring creek. Three Founders' Council elders step backward in pale shock, one muttering angrily about his bank board seat as Penn blinks down at their faces, his pompous smile cracking open in stunned horror. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_councilman_penn",
                    100,
                    {"emotional": "pompous_preemptive_candor -> horrified_public_ruin"},
                    "Penn realizes in public shock that his loud admission of 1864 arson and fraud just destroyed his standing",
                )
                + " "
                + sc(
                    "W",
                    "group_or_faction",
                    "grp_founders_council",
                    100,
                    {"alert_level": "emergency_bridge_vote_state_hunter -> fractured_quorum_collapsed"},
                    "The Founders' Council emergency bridge quorum fractures immediately after Penn's live admission",
                )
                + "\n\n"
                "COUNCIL ELDER\n"
                "Three hundred and twelve forged acres? Arthur, you swore to this board on Friday those timber deeds were clean! I am not putting my signature anywhere near a cellar arson cover-up!\n\n"
                "SHERIFF MARTHA\n"
                "(lunging sharply toward Clara's sleeve, voice snapping)\n"
                "Shut your mouth, Arthur! Deputy Harlan, get over here! Cuff Miss Reid for obstructing a county warrant and hike up that ridge to confiscate Isabel's camera before she leaves the county!\n\n"
                "DEPUTY HARLAN steps smoothly from the western planks right between Martha's outstretched hand and Clara's coat sleeve, pressing his shoulder mic with flat, unhurried academy poise. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    100,
                    {"activation_status": "firing", "intensity_level": "bridge_channel_one_intervention"},
                    "Deputy Harlan's Public-Dispatch Conscience Protocol fires live on Channel One as Martha orders a warrantless arrest",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    75,
                    {"location": "old_mill_creek_bridge", "emotional": "upright_procedural -> iron_channel_one_integrity"},
                    "Deputy Harlan steps cleanly between Martha and Clara while broadcasting the unlawful order onto open county dispatch",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "(into shoulder mic, crisp and unmistakable)\n"
                "Dispatch, Unit Four at Old Mill Creek Bridge. Logging Sheriff Martha's verbal order at twenty-one-oh-three to arrest county archivist Clara Reid without a judicial warrant and seize press equipment off public ridge land, while one unmarked silver dart rifle remains unlogged in the Sheriff's cruiser trunk. Also noting Councilman Arthur Penn's live verbal statement regarding three hundred twelve forged timber acres and eleven cellar deaths.\n\n"
                "INVESTIGATOR GALLOWAY reaches calmly across the timber rail, lifts the unsigned warrant out of Penn's shaking fingers, and tears a crisp diagonal line straight through the state seal. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    75,
                    {"emotional": "surgical_statutory_test -> cold_disgusted_nullification"},
                    "Galloway voids the fraudulent state warrant in disgust after hearing Penn's fraud admission and Martha's illegal order",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "This warrant is void, Sheriff. Nobody drags Virginia Special Heritage Enforcement across a county line to bury a century-old timber arson. Now step back from Miss Reid and put that eighteen sixty-four coroner's annex right here on the timber rail."
            )
        },
        "player_handoff": {
            "active_dilemma": "Penn's compulsion fired on cue, Harlan put Martha's warrantless arrest order straight onto Channel One, the Council quorum has collapsed, and Galloway tore the state warrant in half—yet Sheriff Martha's hand is inside her wool coat pulling out the physical 1864 Coroner's Annex for one vicious parting strike.",
            "prompt": "Hold the bridge as Sheriff Martha slams the physical 1864 Coroner's Annex onto the rail and Galloway makes his parting move.",
        },
    }

    # =========================================================================
    # BEAT 25: The Unburned Seal
    # =========================================================================
    move_25 = (
        "Stepping one quiet pace beside Henrik and Clara as the three Founders' Council elders "
        "hurry off the planks toward their sedans and Arthur Penn stumbles mute back to his Lincoln, "
        "I keep both hands open in plain view of Special Investigator Martin Galloway and tell "
        "Sheriff Martha calmly that since she carried Evelyn Reid's eighteen sixty-four Coroner's "
        "Annex all the way out into the creek fog, she can lay it cleanly on the timber rail for "
        "Richmond and the county archivist instead of hiding behind her grandfather's badge."
    )
    beat_25 = {
        "turn_metadata": {
            "beat_id": 25,
            "scene_title": "The Unburned Seal",
            "location_id": "loc_old_mill_creek_bridge",
            "in_world_timestamp": "2026-11-01T21:08:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 9:08 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 minutes",
            "calendar_check": "Advances monotonically +5 minutes from 2026-11-01T21:03:00Z to 2026-11-01T21:08:00Z (Sunday night); continuous bridge aftermath as the Council scatters and Sheriff Martha delivers her parting counter-strike.",
            "why_cut_here": "Pays off Martha's refusal to surrender quietly: she slams the physical 1864 Coroner's Annex onto the bridge rail revealing there is an unread second page stitched to the back, Galloway bags the folio as state evidence and warns Damian he will arrive at sunrise, and Isabel buzzes Damian's burner from the ridge confirming the audio is locked for Monday's dawn edition.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sheriff Martha wants to wound Damian and Henrik with the unread reverse side of the 1864 Coroner's Annex even as her county authority fractures; Galloway wants chain-of-custody possession of the folio to audit what everyone in Bramwell Crossing is hiding; Clara wants the 1864 county record logged cleanly rather than destroyed.",
                    "what_if_they_fail": "If Martha burns the annex or leaves Galloway empty-handed, the reverse page stays hidden; instead, Galloway takes state custody—giving him live leverage over Halvorsen Manor by sunrise.",
                    "why_now": "Deputy Harlan is escorting Martha off the planks under live Channel One supervision while Galloway prepares to drive back to his motel before dawn.",
                },
                "value_charge_flip": "bridge_victory: triumphant -> shadowed_by_sunrise_reckoning",
                "active_opposition_and_clock": "Special Investigator Galloway taking custody of obj_1864_coroner_annex and setting a 7:15 AM Monday reckoning at Halvorsen Manor.",
                "someone_behaves_badly": "Sheriff Martha slams the yellowed 1864 folio flat onto the wet timber rail with venomous calm, daring Henrik to tell Clara whose third signature sits stitched beneath his wax crest on the back.",
            },
            "core_problem": "Damian and Clara just shattered Sheriff Martha's local coup without spilling blood, yet Martha hands Richmond the one Nineteenth-Century document Henrik never finished explaining.",
            "pressure_and_dilemma": "Stopping Galloway from bagging the physical 1864 Coroner's Annex would require attacking a vervain-shielded Virginia State Investigator in front of Deputy Harlan's live radio; letting him take it means waiting until sunrise to see what explodes out of its reverse page.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Both Galloway and Martha remain fully shielded by ingested vervain; Damian cannot compel Galloway to surrender the evidence sleeve.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Having logged the scene cleanly on Channel One, Harlan stays firmly inside lawful county protocol, escorting Sheriff Martha off the planks without conflict.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Binds Henrik directly when Martha taunts him about the reverse side of the 1864 folio: no more hiding 1864 records from Clara.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Remains active on Arthur Penn as he flees into his Lincoln—still primed to fire if he tries to sign any bank board paperwork Monday morning.",
                },
            ],
            "who_knows_what": {
                "npc_sheriff_martha": {
                    "knows": [
                        "Her county authority is headed for an immediate Commonwealth Attorney review thanks to Deputy Harlan's Channel One log",
                        "Putting the physical 1864 Coroner's Annex directly into Martin Galloway's gloved hands guarantees Richmond sees the reverse-side Sanctuary Charter before dawn",
                    ],
                    "falsely_believes": [
                        "Henrik concealed the third signature on the back of the annex purely out of shame"
                    ],
                    "hides": [
                        "Bitter, cold satisfaction knowing she just dropped a state-level time bomb right onto Halvorsen Manor's porch"
                    ],
                    "must_not_know": [
                        "Isabel already uploaded two encrypted backups of the bridge audio to her Chronicle cloud server"
                    ],
                },
                "npc_investigator_galloway": {
                    "knows": [
                        "He now holds physical chain-of-custody possession of obj_1864_coroner_annex sealed inside a state evidence sleeve",
                        "Sheriff Martha explicitly pointed him toward a hidden reverse page stitched beneath Henrik Halvorsen's 1864 burgundy wax signet",
                        "Damian Halvorsen defeated an armed county ambush without raising a fist",
                    ],
                    "falsely_believes": [
                        "He can decipher the entire 1864 reverse page tonight in his motel room and arrive at Halvorsen Manor at 7:15 AM holding total surprise"
                    ],
                    "hides": [
                        "A grudging, razor-sharp respect for Clara Reid's poise and Damian's bloodless restraint—paired with total resolve to enforce state law come sunrise"
                    ],
                    "must_not_know": [
                        "Isabel has a Richmond statehouse source who will alert her the moment Galloway queries the State Archives at 5:00 AM"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Sheriff Martha just handed Martin Galloway the physical 1864 Coroner's Annex—whose reverse linen backing carries the forgotten Mill Creek Sanctuary Charter",
                        "Judge Thomas Caldwell was the third signatory in 1864 alongside Evelyn Reid and Henrik himself",
                    ],
                    "falsely_believes": [
                        "The Caldwell bloodline died out in Virginia decades ago, so the old charter is simply an embarrassing historical curiosity"
                    ],
                    "hides": [
                        "A flicker of sudden cold worry remembering that the original sealed charter still sits inside Box 14 of Clara's Archive vault"
                    ],
                    "must_not_know": [
                        "Judge Caldwell's great-granddaughter Catherine Caldwell is a prominent Richmond appellate attorney who will be notified by state cross-filing before sunrise"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Galloway sealed obj_1864_coroner_annex into a state evidence sleeve and scheduled a 7:15 AM Monday porch meeting at Halvorsen Manor",
                        "Martha claimed Henrik still left out a third signature stitched to the back of Evelyn Reid's 1864 statement",
                        "Isabel texted Damian's burner confirming the bridge audio is backed up twice and Monday's Chronicle extra drops at 6:00 AM",
                    ],
                    "falsely_believes": [
                        "They have a clean, quiet night to rest before dealing with Galloway's routine historical questions at sunrise"
                    ],
                    "hides": [
                        "Quiet curiosity about Henrik's sudden stillness at Martha's parting jab, which she plans to unpack calmly once they are off the freezing bridge"
                    ],
                    "must_not_know": [
                        "Her own great-great-grandmother co-signed a legally active 1864 Sanctuary Charter binding the Reid name to Halvorsen Manor"
                    ],
                },
            },
            "cause_and_effect": "Beat 24 (Penn's compulsion fired, Harlan logged Martha's unlawful order on Channel One, and Galloway tore the warrant in half) -> Because Martha refuses to lose cleanly and slams the physical 1864 Coroner's Annex onto the rail taunting Henrik over its unread reverse side -> Galloway bags the folio as state evidence and warns Damian he will arrive at Halvorsen Manor at 7:15 AM sharp, while Isabel buzzes Damian's burner confirming Monday's Chronicle front page is sealed.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Scream empty threats while being dragged off in handcuffs.",
                    "original_chosen_reaction": "Slam the yellowed 1864 folio cleanly onto the wet rail right beside Galloway's briefcase, aim one surgical verbal needle at Henrik's hidden third signature, and walk straight to her cruiser with ramrod dignity.",
                    "new_light_reframe": "Keeps Sheriff Martha dangerous and psychologically real even in defeat.",
                    "voice_fingerprint_check": "Icy, spare Virginia steel.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Apologize to Damian and promise never to bother the manor again.",
                    "original_chosen_reaction": "Slide the yellowed folio smoothly into a clear state evidence sleeve without touching the wax crest, warn Damian calmly that nobody makes a councilman confess by pure coincidence, and name 7:15 AM on the manor steps.",
                    "new_light_reframe": "Ensures zero power-fantasy complacency: defeating Martha simply promoted them to a much smarter opponent.",
                    "voice_fingerprint_check": "Dry, exact, courtroom-measured calm.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Crisp satisfaction watching Martha's local machine collapse, immediately sharpened by Henrik's faint stillness at the mention of the annex's back page.",
                    "whole_life_pressure": "Cold November fog soaking through his coat shoulders while his burner phone buzzes briskly inside his pocket from Isabel.",
                    "sensory_perceptions": {
                        "sight": "The yellowed 1864 folio sliding cleanly into Galloway's clear state sleeve, tail lights of three Council sedans vanishing up the ridge road, and Martha striding stiffly beside Deputy Harlan toward her cruiser.",
                        "hearing": "Gravel spitting beneath Penn's retreating Lincoln, the zip of Galloway's leather briefcase, and Isabel's crisp voice bursting from Damian's burner speaker once the state SUV pulls out.",
                        "touch_and_kinesthetics": "Warm vibration of the burner phone against his coat hip.",
                        "smell": "Kerosene fading in the creek wind and cold damp timber.",
                        "taste": "Clean autumn mist.",
                    },
                    "triggered_memories": [
                        "Watching an old opponent leave a single sealed envelope behind on a tavern table in 1899 and knowing the real game was only shifting cities."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unflappable grace",
                        "hidden_underlying_emotion": "Alert protective curiosity noticing Henrik's sudden stillness at Martha's parting line",
                    },
                    "needs": [
                        "Get Clara and Henrik out of the freezing fog and back to Halvorsen Manor",
                        "Prepare cleanly for Martin Galloway's 7:15 AM Monday porch visit",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Vervain shielding her mind cleanly while wounded family pride sharpens her parting blow into pure spiteful precision.",
                    "whole_life_pressure": "Her cruiser radio is already crackling with the county dispatcher asking Unit Four for an incident case number.",
                    "sensory_perceptions": {
                        "sight": "Henrik's slight, unmistakable stillness when she names the reverse page, and Galloway snapping a clean evidence sleeve over the 1864 wax seal.",
                        "hearing": "Harlan's steady boots falling cleanly into step beside her down the wooden deck.",
                        "touch_and_kinesthetics": "Cold county badge weight pressing against her left breast.",
                        "smell": "Wet timber and cruiser exhaust.",
                        "taste": "Cold copper.",
                    },
                    "triggered_memories": [
                        "Reading the stitched reverse linen of the Coroner's Annex in the courthouse sub-vault at sunrise and saving it for worst-case ruin."
                    ],
                    "emotions": {
                        "surface_emotion": "Icy, venomous composure",
                        "hidden_underlying_emotion": "Dark triumph seeing Galloway pocket the exact fuse she meant him to light",
                    },
                    "needs": ["Walk off this bridge upright and let Richmond read the back of that parchment before dawn"],
                    "intentions": "Slam the 1864 annex onto the rail, deliver her parting jab straight at Henrik and Galloway, and walk cleanly to her cruiser.",
                    "internal_monologue": "Take your review, Cole. Take your torn warrant, Martin. Flip that page over in your motel room tonight and see what the Caldwell name does to Halvorsen Manor by sunrise.",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh vervain still dulling any supernatural push while sharp prosecutorial instinct hums at seeing Henrik pause for half a second.",
                    "whole_life_pressure": "Seven hours until sunrise, a motel desk lamp waiting, and a ten-page Richmond filing due by noon.",
                    "sensory_perceptions": {
                        "sight": "The cracked burgundy wax signet sealing a double-layered 1864 linen sheet inside his clear evidence sleeve, and Damian's calm dark eyes watching him bag it.",
                        "hearing": "Martha's departing boots crunching gravel and the low hiss of dying kerosene lamps.",
                        "touch_and_kinesthetics": "Crisp zip of his leather state briefcase closing neatly.",
                        "smell": "Old nineteenth-century linen, wax, and bitter creek fog.",
                        "taste": "Cold vervain aftertaste.",
                    },
                    "triggered_memories": [
                        "Knowing from twenty years of trial work that when two opposing witnesses both go quiet at the exact same sentence, the real case is buried inside that sentence."
                    ],
                    "emotions": {
                        "surface_emotion": "Flat, courteous warning",
                        "hidden_underlying_emotion": "Sharp professional intrigue knowing he just caught sight of something far bigger than Arthur Penn's timber fraud",
                    },
                    "needs": ["Read both sides of the 1864 Coroner's Annex under bright light tonight and cross-file any third signatory with Richmond before 7:15 AM"],
                    "intentions": "Secure the folio cleanly, put Damian on formal notice for 7:15 AM sharp on Halvorsen Manor's porch, and drive back to his motel.",
                    "internal_monologue": "Henrik Halvorsen barely flinched at a loaded warrant, yet he went still as marble when Martha mentioned the back of this sheet. Seven-fifteen on your porch, Mr. Halvorsen. Let us see what Richmond's archive says about this wax seal.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old 1864 memory snapping open as he realizes the stitched linen backing on Evelyn Reid's annex was still intact after a hundred and sixty years.",
                    "whole_life_pressure": "Wet mud freezing inside his left boot while seven hours tick down to Galloway's sunrise porch visit.",
                    "sensory_perceptions": {
                        "sight": "Galloway's red SUV tail lights curving cleanly up the misty ridge road and Clara turning a sharp, steady look straight toward him.",
                        "hearing": "Isabel's crisp voice crackling cheerfully over Damian's burner phone speaker.",
                        "touch_and_kinesthetics": "Cold wet bridge rail finally releasing under his fingers.",
                        "smell": "Cold pine smoke and wet river stone.",
                        "taste": "Crisp November night.",
                    },
                    "triggered_memories": [
                        "Sitting by candlelight in November 1864 with Evelyn Reid and old Judge Thomas Caldwell drafting a peace boundary nobody thought would outlive the century."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, grave candor",
                        "hidden_underlying_emotion": "Unease realizing he forgot Judge Caldwell's signature was stitched to the back of the annex—not out of deceit, out of a century of thinking the line was extinct",
                    },
                    "needs": ["Tell Clara and Damian plainly about Judge Caldwell's old 1864 peace charter on the drive home rather than waiting for sunrise"],
                    "intentions": "Answer Clara's glance honestly without hiding behind a single excuse and head back to Halvorsen Manor.",
                    "internal_monologue": "Judge Thomas Caldwell. I swore his family left Virginia in nineteen-twelve. Martha kept that stitched linen backing under the courthouse floor for a century. Tell them both straight on the drive back, Henrik; no more buried pages.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded relief that tonight ended with zero blood spilled, balanced cleanly by her sharp archivist eye catching Henrik's half-second stillness.",
                    "whole_life_pressure": "Her wool coat is damp through the shoulders and she needs hot tea and a quiet fire before 7:15 AM.",
                    "sensory_perceptions": {
                        "sight": "The bridge finally empty beneath warm yellow lanterns, Henrik meeting her eyes without flinching, and Damian's calm hand resting lightly at her elbow.",
                        "hearing": "Isabel's brisk, triumphant voice rattling off the burner speaker.",
                        "touch_and_kinesthetics": "Warmth radiating off Damian's coat sleeve against her chilled wrist.",
                        "smell": "Cold creek water and faint kerosene.",
                        "taste": "Clean fog.",
                    },
                    "triggered_memories": [
                        "Shutting the Archive vault doors after a long Friday audit and finally letting her shoulders drop."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, amused relief",
                        "hidden_underlying_emotion": "Quiet warmth wanting to take Damian home to a quiet hearth before morning arrives",
                    },
                    "needs": ["Hear Isabel's press update cleanly, get Henrik's honest rundown on the drive home, and warm up by the manor fire"],
                    "intentions": "Acknowledge Isabel's triumph crisply and steer both brothers off the cold bridge toward the cars.",
                    "internal_monologue": "Arthur Penn blew up his own legacy, Martha walked off under Harlan's radio log, and nobody bled a drop. And Henrik did not even try to dodge my look just now. Take them home, Clara. Morning will be here soon enough.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce journalistic pride buzzing clean and fast as she pulls out of the ridge turnout toward the Chronicle newsroom.",
                    "whole_life_pressure": "Seven percent phone battery left while uploading her parabolic audio file straight to her managing editor's desktop.",
                    "sensory_perceptions": {
                        "sight": "Three dark bridge sedans scattering below the pine ridge as she puts her hatchback in drive.",
                        "hearing": "Damian clicking his burner phone onto speaker over the roaring Mill Creek background.",
                        "touch_and_kinesthetics": "Cold steering wheel warming under her palms as the dashboard heater finally kicks on.",
                        "smell": "Warm car heater dust and pine needles.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": [
                        "Calling in her very first front-page exclusive at twenty-three and swearing she would never trade her press pass for anyone's favor."
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk, razor-sharp triumph",
                        "hidden_underlying_emotion": "Genuine warmth for Clara and grudging admiration for Damian's restraint",
                    },
                    "needs": ["Drop the 6:00 AM Chronicle online extra and bring physical papers to Halvorsen Manor at dawn"],
                    "intentions": "Confirm dual audio backups cleanly over the burner and race to the Chronicle office.",
                    "internal_monologue": "Dual cloud backups green, forty crisp telephoto shots of a voided state warrant, and Arthur Penn confessing to three hundred twelve forged acres on parabolic tape. See you at sunrise with fresh newsprint, Bramwell Crossing.",
                    "offscreen_activity": "Pulling out of the ridge turnout toward the Chronicle newsroom, Isabel calls Damian's burner phone to confirm her bridge audio is backed up twice and Monday's dawn edition is locked.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. OLD MILL CREEK BRIDGE - CONTINUOUS\n\n"
                "SHERIFF MARTHA draws the stiff, yellowed 1864 Coroner's Annex from inside her wool coat and slams it squarely onto the wet timber rail beside INVESTIGATOR GALLOWAY's briefcase, her gaze locking ice-cold onto HENRIK. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    75,
                    {"location": "county_cruiser_departing", "emotional": "blistering_cornered_rage -> venomous_parting_gambit"},
                    "Martha refuses quiet defeat and slams the physical 1864 Coroner's Annex onto the rail to hand Richmond Henrik's hidden reverse page",
                )
                + "\n\n"
                "SHERIFF MARTHA\n"
                "There is your county exhibit, Martin. Slide it into a state sleeve and read the stitched linen backing under bright light tonight. Ask saintly Henrik why he forgot to tell Miss Reid whose third signature sits right beneath his burgundy wax crest. Enjoy your Channel One review tomorrow, Cole. I am done talking to children.\n\n"
                "Martha turns cleanly and marches back toward her cruiser with DEPUTY HARLAN matching her stride half a pace behind. Galloway slips the yellowed folio carefully into a clear state evidence sleeve without breaking the wax seal, zips his leather briefcase, and fixes Damian with a dry, unblinking stare. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_coroner_annex",
                    75,
                    {"ownership_possession": "npc_investigator_galloway_evidence_sleeve", "spatial_location": "galloway_state_briefcase", "physical_condition": "reverse_side_charter_photographed"},
                    "Special Investigator Galloway takes formal state custody of the 1864 Coroner's Annex and its stitched reverse linen page",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    50,
                    {"location": "state_suv_departing", "emotional": "cold_disgusted_nullification -> intrigued_sunrise_reckoning"},
                    "Galloway sets a formal 7:15 AM Monday sunrise reckoning at Halvorsen Manor after securing the 1864 annex",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Do not mistake a voided warrant for an acquittal, Mr. Halvorsen. Twenty years in a courtroom taught me that pompous county chairmen do not spontaneously recite century-old felonies by sheer coincidence. I am going to read every word on the back of this linen tonight, run it through Richmond at five, and stand on your front porch at seven-fifteen sharp tomorrow morning. Have coffee ready, Miss Reid.\n\n"
                "Galloway walks briskly back to his silver SUV and pulls cleanly out into the fog. Silence settles over the covered bridge as Damian's burner phone buzzes briskly on speaker.\n\n"
                "ISABEL (V.O.)\n"
                "(through speaker, crisp and electric)\n"
                "Dual audio backups green, forty clean frames of Galloway tearing the warrant in half, and my editor just cleared a six AM online extra to run right beside Monday's front page. Take your archivist home out of this fog, Damian. I am bringing fresh hot newsprint to your sunroom at quarter to seven.\n\n"
                "The line clicks off. CLARA glances cleanly across the lantern light at Henrik's quiet stillness, then slips her cold fingers gently against Damian's wool sleeve.\n\n"
                "CLARA\n"
                "Henrik, you can tell us about that third signature on the drive home. Right now, nobody bled, Arthur Penn just buried his own legacy on county radio, and I would very much like a warm fire before seven-fifteen arrives."
            )
        },
        "player_handoff": {
            "active_dilemma": "Sheriff Martha is walking into a state review while leaving Galloway holding the physical 1864 Coroner's Annex and its stitched reverse page; Galloway has promised to be on Halvorsen Manor's front porch at 7:15 AM Monday, and Isabel is printing Monday's earthquake front page.",
            "prompt": "Fast-forward back to Halvorsen Manor late Sunday night with Clara while Henrik settles downstairs—how do you spend the quiet, unshielded hours before sunrise?",
        },
    }

    # =========================================================================
    # BEAT 26: What Stays When the Armor Drops (Time-Skip #3 + Soft-Erotic Sensuality #2 -> HBO FADE TO BLACK!)
    # =========================================================================
    move_26 = (
        "I fast-forward one hour and twenty-seven minutes to ten-thirty-five Sunday night back "
        "inside Halvorsen Manor's quiet upstairs bedroom, where applewood firelight warms the dark "
        "wainscot while Henrik stays downstairs pouring himself a quiet glass of scotch and locking "
        "the shutters after explaining everything he remembered about old Judge Caldwell's 1864 "
        "peace line. With Clara's brass locket still sitting untouched downstairs on the mahogany "
        "library desk and eight hours left before Investigator Galloway arrives at sunrise, I drape "
        "my wool coat over the armchair, step unhurriedly to where Clara stands unwinding her damp "
        "scarf beside the hearth, and ask her softly without a shred of swagger whether she regrets "
        "leaving that brass chain downstairs tonight."
    )
    beat_26 = {
        "turn_metadata": {
            "beat_id": 26,
            "scene_title": "What Stays When the Armor Drops",
            "location_id": "loc_halvorsen_manor_upstairs_bedroom",
            "in_world_timestamp": "2026-11-01T22:35:00Z",
            "in_world_day_label": "Sunday, Nov 01, 2026 | 10:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 27 minutes",
            "calendar_check": "Strategic time-skip #3: advances monotonically +1h 27m from 2026-11-01T21:08:00Z to 2026-11-01T22:35:00Z (Sunday night); transitions cleanly from Old Mill Creek Bridge to Halvorsen Manor's upstairs bedroom.",
            "why_cut_here": "Delivers the emotional heart of Chunk 3: adult consenting intimacy balancing warm non-graphic soft-erotic sensual prose (skin warmth, kissing, caressing neck/collarbone/lips, breath, closeness) with a crisp HBO `FADE TO BLACK.` cutting cleanly into Monday dawn aftermath!",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants honest assurance that Clara does not feel trapped by an immortal's war after watching a State Hunter photograph her car; Clara wants Damian to drop the last trace of guilty distance and let himself belong right here tonight.",
                    "what_if_they_fail": "If Damian retreats into old self-protective distance before Galloway arrives, the unshielded partnership slips back toward tactical alliance.",
                    "why_now": "Eight hours remain before sunrise brings Martin Galloway onto the manor porch, and this is the first completely quiet, unshielded night they have shared since the locket came off.",
                },
                "value_charge_flip": "guarded_solitude: lingering -> surrendered_to_earned_belonging",
                "active_opposition_and_clock": "8 hours and 40 minutes until Special Investigator Galloway arrives at Halvorsen Manor at 7:15 AM Monday after querying Richmond on the stitched 1864 reverse page.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "For 160 years Damian equated intimacy with either superficial thrills or tactical control; standing beside an unshielded woman who chose him after seeing the worst of 1864 requires learning how to receive trust without flinching.",
            "pressure_and_dilemma": "Sunrise brings a formidable state prosecutor onto their steps, yet tonight demands full presence rather than rehearsing tomorrow's chess board.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's blood remains completely clear (vervain_protected=false) and obj_vervain_locket sits untouched downstairs on the library desk; Sheriff Martha and Investigator Galloway remain shielded.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Active off-screen as Deputy Harlan completes his Sunday night Channel One incident paperwork for the county sergeant.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Honored effortlessly in both letter and spirit: every step of tonight's closeness is wholly voluntary, uncoerced, and grounded in mutual clarity.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Active off-screen on Councilman Penn as he paces his study dreading Monday morning's bank board meeting and Chronicle front page.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Henrik explained on the drive home that old Judge Thomas Caldwell co-signed an 1864 local peace memo with Evelyn Reid and Henrik, believing the Caldwell line died out decades ago",
                        "Eleven tenant names were spoken aloud on Old Mill Creek Bridge without a single drop of blood spilled",
                        "Her brass locket still rests untouched on the mahogany desk downstairs and she does not regret leaving it there for a second",
                    ],
                    "falsely_believes": [
                        "Judge Caldwell's family left Virginia permanently a century ago so the reverse page holds only historical weight"
                    ],
                    "hides": [
                        "How fiercely peaceful it feels to watch Damian finally stop playing a character inside his own bedroom"
                    ],
                    "must_not_know": [
                        "Special Investigator Martin Galloway is already sitting under a motel desk lamp zooming in on Judge Caldwell's signature and preparing a 5:00 AM Richmond query that will wake appellate attorney Catherine Caldwell"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "He kept zero secrets back on the drive home, telling Damian and Clara everything he remembered about Judge Caldwell's 1864 peace paper",
                        "Both Damian and Clara are upstairs with the shutters locked downstairs and zero vervain between them",
                    ],
                    "falsely_believes": [
                        "Galloway's 7:15 AM visit will be a sharp statutory lecture that they can weather cleanly together"
                    ],
                    "hides": [
                        "Deep quiet contentment sitting by the downstairs library hearth with a single neat glass of scotch, watching Clara's brass locket sit untouched on the mahogany desk"
                    ],
                    "must_not_know": [
                        "Catherine Caldwell lives ninety minutes east in Richmond and will file a formal charter revocation before sunrise"
                    ],
                },
            },
            "cause_and_effect": "Beat 25 (They survived Old Mill Creek Bridge bloodlessly and Henrik explained what he remembered on the drive home) -> Because Damian sets down every trace of guarded swagger in the quiet upstairs hearthlight and asks honestly whether Clara regrets standing unshielded -> Clara answers with warm, grounded devotion, closing the distance in unhurried sensual closeness before a crisp HBO fade-to-black carries them into Monday dawn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Deliver a soapy melodramatic monologue about destiny and eternal love.",
                    "original_chosen_reaction": "Unwind her damp wool scarf with dry, warm humor about eleven tenants finally getting their receipt on county radio, tease him softly for still checking whether she wants her armor back, and draw him smoothly into unhurried, deeply felt closeness.",
                    "new_light_reframe": "Grounds sensuality in grown adult trust, wit, and genuine mutual belonging rather than shallow thriller adrenaline.",
                    "voice_fingerprint_check": "Warm, wry, luminous, unmistakable Clara Reid.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century of restless hunger finally quieting into deep, steady presence in the warmth of the hearth.",
                    "whole_life_pressure": "Seven and a half hours until Martin Galloway climbs the front porch steps at 7:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Golden applewood firelight catching the soft wool falling away from Clara's shoulder, the warm line of her collarbone, and the clear, unguarded amusement in her dark eyes.",
                        "hearing": "The low crackle of hearth wood, the soft rustle of wool sliding onto the bedside chair, and Clara's warm, unhurried breath right against his collar.",
                        "touch_and_kinesthetics": "Warm palms sliding over his ribs as her fingers unfasten his top shirt buttons, the heat of her mouth moving along his jaw and throat, and her skin warm beneath his hands.",
                        "smell": "Applewood smoke, rain-washed cedar from her hair, and clean linen.",
                        "taste": "The warm sweetness of Clara's lips.",
                    },
                    "triggered_memories": [
                        "Realizing that the quietest hour of a hundred and sixty years feels richer than every European gala he ever stole."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, attentive warmth",
                        "hidden_underlying_emotion": "Profound, unguarded devotion that needs neither compulsion nor applause",
                    },
                    "needs": [
                        "Stay wholly present with Clara tonight before Monday morning arrives"
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Complete freedom from vervain and from doubt; choosing closeness out of steady joy rather than crisis adrenaline.",
                    "whole_life_pressure": "She set her phone alarm for 6:15 AM so she can brew proper black coffee before Isabel brings Monday's paper.",
                    "sensory_perceptions": {
                        "sight": "Damian standing beside the hearth with his wool coat draped cleanly over the chair and every defensive mask gone from his face.",
                        "hearing": "Soft oak coals settling in the grate and the quiet stillness of the manor below.",
                        "touch_and_kinesthetics": "Soft wool slipping off her shoulders, the steady warmth of Damian's chest beneath her open palms, his lips brushing slowly from her mouth down the warm curve of her neck and collarbone as her fingers curl lightly at his nape.",
                        "smell": "Woodsmoke, clean cotton, and the faint crisp autumn air lingering on his collar.",
                        "taste": "Warmth and quiet sweetness.",
                    },
                    "triggered_memories": [
                        "Waking up Sunday morning in his charcoal linen shirt and knowing for the first time in years she was not bracing for the next room."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, teasing candor",
                        "hidden_underlying_emotion": "Deep, settled joy feeling completely seen and completely safe without a single ounce of brass around her neck",
                    },
                    "needs": ["Drop tomorrow's state prosecutor for one quiet night and meet Damian fully on equal ground"],
                    "intentions": "Answer his question cleanly, close the distance, and let the warmth of the room take over unhurriedly.",
                    "internal_monologue": "Eleven forgotten names spoken aloud on the bridge, zero blood on the timbers, and the man who used to hide behind parlor tricks is standing here asking if I want my armor back. Stop worrying about seven-fifteen, Damian. Come to bed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless prosecutorial focus cutting straight through late-night fatigue under a harsh motel desk lamp.",
                    "whole_life_pressure": "Two empty paper coffee cups beside his laptop as he shines an ultraviolet pocket light across the stitched linen backing of the 1864 Coroner's Annex.",
                    "sensory_perceptions": {
                        "sight": "Faint iron-gall ink blooming crisp under UV light along the reverse side of Evelyn Reid's 1864 statement: 'Mill Creek Sanctuary Charter — Co-Signed: H. Halvorsen, E. Reid, Hon. T. Caldwell.'",
                        "hearing": "The low hum of the motel wall heater and distant highway trucks.",
                        "touch_and_kinesthetics": "Gloved fingertips holding a steel magnifying loupe steady over the evidence sleeve.",
                        "smell": "Stale motel coffee and old linen.",
                        "taste": "Bitter black roast.",
                    },
                    "triggered_memories": [
                        "Arguing an appellate property brief in Richmond two years ago across the aisle from sharp, relentless litigator Catherine Caldwell."
                    ],
                    "emotions": {
                        "surface_emotion": "Cold, focused stillness",
                        "hidden_underlying_emotion": "Startled electric realization recognizing the Caldwell name and knowing exactly who sits in Richmond ninety minutes away",
                    },
                    "needs": ["Queue a 5:00 AM priority Richmond State Archive cross-file and notify the statutory signatory line at dawn"],
                    "intentions": "Photograph the UV-lit charter line cleanly and draft his morning notice for Halvorsen Manor.",
                    "internal_monologue": "Hon. Thomas Caldwell. Co-signed a municipal sanctuary charter with Henrik Halvorsen and Evelyn Reid in November eighteen sixty-four. Wait until Catherine Caldwell in Richmond sees this cross-file at five AM. Looks like I am not leaving Bramwell Crossing tomorrow after all.",
                    "offscreen_activity": "Under a motel desk lamp, Investigator Galloway uses a UV pocket light on the stitched reverse linen of obj_1864_coroner_annex, uncovering the 1864 Mill Creek Sanctuary Charter co-signed by Evelyn Reid, Henrik Halvorsen, and Judge Thomas Caldwell.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR UPSTAIRS BEDROOM - NIGHT\n\n"
                "Soft applewood firelight washes across dark walnut wainscoting and wide linen curtains. CLARA unwinds her damp wool scarf neatly over the hearth chair, turning back toward Damian with a quiet, unhurried smile. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "grounded_unarmored_resolve -> quiet_earned_belonging"},
                    "Damian sets aside restless control for quiet, unhurried presence with Clara after surviving the bridge bloodlessly",
                )
                + "\n\n"
                "CLARA\n"
                "Regret leaving it downstairs? Damian, ten minutes ago your brother sat in the front seat of a sedan and told us the honest truth without us having to pry it out of him with a crowbar. Eleven tenants who burned in eighteen sixty-four finally had their names read aloud on county dispatch. And you walked through an armed trap with both hands in your coat pockets.\n\n"
                "She steps smoothly across the firelit rug until she stands right inside his warmth, lifting both hands to unfasten the top buttons of his dark linen shirt unhurriedly. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"location": "halvorsen_manor_upstairs_bedroom", "emotional": "incisive_co_architect -> luminous_unhurried_devotion", "social_relational": "unshielded_chosen_partner"},
                    "Clara chooses unshielded closeness freely, embracing earned trust and warmth before morning arrives",
                )
                + "\n\n"
                "CLARA\n"
                "(voice dropping low, wry warmth brushing his mouth)\n"
                "If I wanted brass armor between us, I would have left it clasped at eight-thirteen. You spent a hundred and sixty years treating every room like a rigged card table because winning felt safer than caring whether anyone stayed past sunrise. Look at this room tonight, Damian. Nobody is bluffing. Nobody is keeping score. Stop rehearsing Martin Galloway's cross-examination for seven hours and stay right here with me.\n\n"
                "She draws his collar gently apart, sliding her warm palms inside against the steady rise of his chest while her wool sweater slips softly off one shoulder. Leaning up cleanly, she meets his mouth in a slow, unhurried kiss that deepens without rush or swagger. Warm breath mingles against warm skin as her lips trace the clean line of his jaw down to his throat, then tilt smoothly back while his mouth glides across the curve of her neck and unshielded collarbone, fingers caressing softly down the warm hollow of her spine as she curls one hand into his dark hair and pulls him close toward the wide firelit bed.\n\n"
                "CLARA\n"
                "(whispering softly against his lips, unhurried and sure)\n"
                "Morning can wait its turn, Damian. No games tonight. Just stay.\n\n"
                "The applewood coals settle into deep golden light across the oak floorboards as he follows her smoothly down into the warm linen.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "Sunday night ends in quiet, unshielded belonging while Martin Galloway uncovers a hidden 1864 Sanctuary Charter stitched to the back of the Coroner's Annex in his motel room—and Monday sunrise is eight hours away.",
            "prompt": "Fast-forward across the fade-to-black to crisp Monday dawn at 6:45 AM as Isabel arrives at Halvorsen Manor's sunlit sunroom carrying fresh ink-smelling copies of Monday's Bramwell Chronicle.",
        },
    }

    # =========================================================================
    # BEAT 27: Monday Ink and Cold Coffee (Time-Skip #4 to Monday Dawn Aftermath!)
    # =========================================================================
    move_27 = (
        "I fast-forward eight hours and ten minutes across the fade-to-black to crisp Monday dawn "
        "at six-forty-five in the sunlit glass sunroom of Halvorsen Manor, pouring three fresh "
        "mugs of black coffee that Clara actually brewed properly before sunrise while Henrik "
        "glances up from the porch glass as Isabel's hatchback crunches briskly up the frosted "
        "gravel. Opening the french doors smoothly to let Isabel stride in carrying a fresh, "
        "ink-smelling bundle of Monday's Bramwell Chronicle, I ask her dryly how fast Arthur "
        "Penn's bank board folded over breakfast and whether Richmond already hung Sheriff Martha "
        "out to dry."
    )
    beat_27 = {
        "turn_metadata": {
            "beat_id": 27,
            "scene_title": "Monday Ink and Cold Coffee",
            "location_id": "loc_halvorsen_manor_sunroom",
            "in_world_timestamp": "2026-11-02T06:45:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 6:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 10 minutes",
            "calendar_check": "Strategic time-skip #4: advances monotonically +8h 10m across midnight from Sunday 2026-11-01T22:35:00Z to Monday 2026-11-02T06:45:00Z (Monday dawn aftermath); moves cleanly to Halvorsen Manor's sunlit glass sunroom.",
            "why_cut_here": "Delivers the concrete civic payoff of Monday morning's Chronicle earthquake (Penn suspended from the bank board, Sheriff Martha placed on formal Commonwealth Attorney administrative review, Harlan running clean day-shift patrol) while immediately raising fresh pressure as Isabel reports Galloway's 5:00 AM Richmond Archive query—and Galloway's silver state SUV crunches onto the frosted gravel ahead of schedule!",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel wants to deliver Monday's front-page proof and warn them that Galloway just pulled a priority Richmond title query at 5:00 AM; Clara and Henrik want to know what Martha's hidden reverse page just triggered in the state capital.",
                    "what_if_they_fail": "If they celebrate Monday's local victory without bracing for Richmond's state-level escalation, Galloway catches them completely flat-footed on the porch.",
                    "why_now": "Six-forty-five AM Monday: the paper is fresh off the press, Penn's board just voted, and an unmarked silver state SUV is already cresting the manor lane.",
                },
                "value_charge_flip": "monday_victory: earned_high -> shadowed_by_richmond_escalation",
                "active_opposition_and_clock": "Special Investigator Martin Galloway pulling onto the frosted gravel drive with a Richmond State Archive filing and an undisclosed 48-hour ultimatum.",
                "someone_behaves_badly": "Isabel dryly notes Clara's untouched brass locket still sitting visible on the library desk through the open archway and teases Damian sharply not to get smug just because he survived one Sunday night without biting a deputy.",
            },
            "core_problem": "Winning the local battle in Bramwell Crossing toppled Arthur Penn and sidelined Sheriff Martha, yet Sheriff Martha's parting move just dragged Richmond's appellate machinery straight onto Halvorsen Manor's frosted gravel.",
            "pressure_and_dilemma": "With Isabel standing right inside the sunroom with her press notebook and Martin Galloway pulling up the drive early, Damian, Clara, and Henrik must decide whether to meet Richmond completely out in the open daylight with zero secrets left between them.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara's brass locket still sits untouched inside the adjacent library (vervain_protected=false); Sheriff Martha (on administrative review) and approaching Investigator Galloway remain shielded.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan's open Channel One log just triggered a formal Commonwealth Attorney administrative review of Sheriff Martha, leaving Harlan running clean lawful day-shift patrol.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Fully intact in crisp Monday sunlight: Clara stands unshielded beside Damian with complete confidence in their bilateral covenant.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Remains active on Arthur Penn—in fact, Isabel reports Penn started blurting out Elias Penn's timber acreage AGAIN at 6:10 AM when his bank attorneys tried to have him sign an emergency resignation memo!",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Monday's Bramwell Chronicle front page and 6:00 AM online extra broke Elias Penn's 1864 timber fraud and Arthur Penn's bridge confession across three counties",
                        "At 6:10 AM Penn tried to sign a quiet bank-board resignation memo and inexplicably started reciting the 312 forged timber acres again in front of four corporate lawyers",
                        "The Commonwealth Attorney placed Sheriff Martha on formal administrative inquiry at 6:25 AM over the unlogged dart rifle Deputy Harlan put on Channel One",
                        "Her Richmond statehouse source texted five minutes ago that Martin Galloway pulled an emergency 5:00 AM priority historical charter lookup out of the State Archives",
                    ],
                    "falsely_believes": [
                        "Penn's bizarre 6:10 AM confession in front of his bank attorneys was pure nervous-breakdown panic"
                    ],
                    "hides": [
                        "Warm genuine admiration seeing Clara standing relaxed in a cream wool sweater without the brass locket anywhere near her collar"
                    ],
                    "must_not_know": [
                        "Damian planted trg_penn_ledger_candor_vow on Penn—which is why Penn could not even sign his own bank resignation without reciting 1864 again"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Arthur Penn's bank chairmanship collapsed at 6:10 AM and Sheriff Martha is under formal state administrative review",
                        "The moment Isabel mentions Penn reciting 1864 again while signing his bank resignation, Clara catches the exact signature of trg_penn_ledger_candor_vow firing a second time",
                        "Galloway pulled a 5:00 AM Richmond State Archive query and his silver SUV just turned off the county road toward their gravel drive",
                    ],
                    "falsely_believes": [
                        "Galloway's early arrival is strictly about the old peace memo Henrik mentioned last night"
                    ],
                    "hides": [
                        "A quick, wickedly amused sidelong glance at Damian realizing their bank-loan clause literally caught Arthur Penn a second time over breakfast"
                    ],
                    "must_not_know": [
                        "Judge Thomas Caldwell's living great-granddaughter Catherine Caldwell just filed a formal statutory revocation in Richmond"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Penn's bank board fell, Martha is under formal inquiry, and Isabel's Chronicle front page cleared the Halvorsen name of the 1864 arson for the first time in 160 years",
                        "Martin Galloway just ran a 5:00 AM State Archive query and is pulling up the gravel lane right now",
                    ],
                    "falsely_believes": [
                        "No living Caldwell heir exists to contest the old 1864 charter"
                    ],
                    "hides": [
                        "Quiet emotion reading Isabel's printed column that finally tells Bramwell Crossing Damian tried to pull those eleven people out of the cellar"
                    ],
                    "must_not_know": [
                        "Catherine Caldwell is already packing her briefcase in Richmond to drive to Bramwell Crossing by dusk"
                    ],
                },
            },
            "cause_and_effect": "Beat 26 (Damian and Clara spent a quiet, unshielded night while Galloway uncovered the 1864 Sanctuary Charter under UV light) -> Because Isabel arrives at 6:45 AM with Monday's Chronicle front page confirming Penn's bank collapse (triggered a second time by trg_penn_ledger_candor_vow!) and Martha's state review, while warning of Galloway's 5:00 AM Richmond Archive pull -> The household steps cleanly from earned local triumph straight into alert readiness as Galloway's silver state SUV crunches up the frosted gravel drive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Gush over Damian and Clara's romance and hand them the paper like a cheerleader.",
                    "original_chosen_reaction": "Slap the ink-smelling Chronicle bundle squarely onto the sunroom oak, laugh dryly at Penn reciting 312 acres to his own bank lawyers at 6:10 AM, needle Damian not to get smug, and immediately pivot to the alarming 5:00 AM Richmond query.",
                    "new_light_reframe": "Keeps Isabel crackling with independent newsroom edge and gives a hilarious, organic callback to `trg_penn_ledger_candor_vow`'s bank-document clause!",
                    "voice_fingerprint_check": "Fast, sharp, caffeinated investigative reporter rhythm.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Ignore the newspaper and brood solemnly by the window.",
                    "original_chosen_reaction": "Rest two quiet fingers beside the printed headline exonerating Damian from the 1864 cellar fire, share one brief wry look with his brother, and calmly note Galloway's silver SUV cresting the frosted lane.",
                    "new_light_reframe": "Pays off 160 years of fraternal weight in two understated gestures.",
                    "voice_fingerprint_check": "Spare, dignified, emotionally resonant understatement.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Bright, unaccustomed morning lightness watching real newsprint restore a 160-year-old truth without a single drop of blood spilled.",
                    "whole_life_pressure": "Bright frost glittering outside the glass sunroom as silver headlights turn cleanly through the iron front gate.",
                    "sensory_perceptions": {
                        "sight": "Fresh bold black newsprint reading '1864 TIMBER FRAUD EXPOSED: COUNCIL CHAIRMAN ADMITS FORGED DEEDS', Clara smiling dryly over her ceramic mug in a cream wool sweater, and silver SUV paint gleaming through the frosted oaks outside.",
                        "hearing": "Isabel's rapid morning briefing, the snap of crisp newsprint unfolding, and cold gravel crunching beneath heavy state tires.",
                        "touch_and_kinesthetics": "Warm ceramic coffee mug resting comfortably in his palm.",
                        "smell": "Fresh newspaper ink, dark roasted coffee Clara actually brewed right, and cold November frost.",
                        "taste": "Rich, clean black coffee.",
                    },
                    "triggered_memories": [
                        "Reading the crooked November 1864 broadsheet that first pinned Elias Penn's fire on the Halvorsen name."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, bright morning amusement",
                        "hidden_underlying_emotion": "Quiet awe realizing his name just cleared in print beside people who chose to stand in his sunroom",
                    },
                    "needs": [
                        "Hear Isabel's Richmond warning cleanly",
                        "Meet Investigator Martin Galloway calmly on the sunlit front porch",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Running on three hours of sleep and pure journalistic adrenaline with zero compulsion anywhere in her head.",
                    "whole_life_pressure": "Her phone has already buzzed fourteen times from state television producers in Roanoke and Richmond wanting her parabolic audio clip.",
                    "sensory_perceptions": {
                        "sight": "Clara looking completely rested in a cream wool sweater without the brass chain, Henrik quietly touching the printed headline, and a silver state SUV nosing slowly through the stone gate.",
                        "hearing": "Heavy SUV tires crunching over white November frost outside the glass.",
                        "touch_and_kinesthetics": "Fresh printer's ink smudging faintly across her thumb as she grabs a hot coffee mug.",
                        "smell": "Good dark coffee and warm printer ink.",
                        "taste": "Excellent hot coffee—miles better than gas-station sludge.",
                    },
                    "triggered_memories": [
                        "Dreaming at twenty-two of holding a front page that actually changed a town before breakfast."
                    ],
                    "emotions": {
                        "surface_emotion": "Sparkling, unsentimental newsroom swagger",
                        "hidden_underlying_emotion": "Real protective urgency warning them about Martin Galloway's 5:00 AM Richmond query",
                    },
                    "needs": ["Hand over the printed front page, report the 5:00 AM Archive pull, and stay right on the porch with her notebook when Galloway steps out"],
                    "intentions": "Deliver every verified fact fast and grab her press pad as the silver SUV rolls to a stop.",
                    "internal_monologue": "Look at that front page. Penn actually blurted out the 312 acres again signing his own bank resignation at six-ten—man completely melted down. Wait, there are the state plates rolling up the frosted drive. Grab your notebook, Isabel, round two starts at sunrise.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded morning ease with clear blood, flickering instantly into sharp archivist humor hearing Penn triggered the bank-document clause over breakfast.",
                    "whole_life_pressure": "She still has to walk into the Founders' Archive by nine o'clock to unlock Box 14 for the state auditors.",
                    "sensory_perceptions": {
                        "sight": "Isabel's triumphant ink-smudged thumb, Henrik's quiet stillness over the 1864 headline, and silver state paint pausing politely near the bottom porch step.",
                        "hearing": "Isabel laughing over Penn's 6:10 AM bank resignation meltdown.",
                        "touch_and_kinesthetics": "Warm cream wool sleeves and hot stoneware warming both palms.",
                        "smell": "Fresh brewed dark roast and crisp newspaper ink.",
                        "taste": "Clean dark coffee.",
                    },
                    "triggered_memories": [
                        "Reading the words 'bank loan or Founders' Council charter' in the dark pines last night and grinning silently at the fallout."
                    ],
                    "emotions": {
                        "surface_emotion": "Bright, dry archivist amusement",
                        "hidden_underlying_emotion": "Alert steadiness preparing to meet Martin Galloway in clean daylight",
                    },
                    "needs": ["Keep her calm, meet Galloway openly on the front porch, and find out what he pulled from Richmond at 5:00 AM"],
                    "intentions": "Catch Damian's eye over Penn's bank resignation with one dry line, then walk out to the sunlit front porch together.",
                    "internal_monologue": "He tried to sign a quiet bank resignation memo at six-ten and read Elias Penn's three hundred and twelve acres straight into four corporate lawyers' laps. Worth every minute of cold mist. Now let us see what Richmond sent back to Investigator Galloway.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A hundred and sixty years of carried exile lifting quietly as he reads the printed record of Mill Creek cellar.",
                    "whole_life_pressure": "Watching Martin Galloway's silver state SUV roll calmly into view through the frosted oaks twenty-five minutes early.",
                    "sensory_perceptions": {
                        "sight": "Black printed ink naming Elias Penn's 1864 arson clearly across the top fold and Galloway shutting off his SUV engine beside the bottom stone step.",
                        "hearing": "The quiet click of Galloway's car door closing in the crisp frost.",
                        "touch_and_kinesthetics": "Dry newsprint smooth beneath his fingertips.",
                        "smell": "Printer ink, hot coffee, and cold November frost.",
                        "taste": "Crisp morning air.",
                    },
                    "triggered_memories": [
                        "Standing beside the burned cellar stones in November 1864 thinking no paper in Virginia would ever print what Damian actually tried to do that night."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, dignified stillness",
                        "hidden_underlying_emotion": "Steely readiness stepping out to face whatever Galloway uncovered on the reverse linen",
                    },
                    "needs": ["Stand shoulder-to-shoulder with Damian and Clara on the sunlit porch"],
                    "intentions": "Acknowledge Isabel's reporting with genuine grace and gesture cleanly toward Galloway's arriving SUV.",
                    "internal_monologue": "A hundred and sixty years, and the truth finally made page one in Bramwell Crossing. Now let us walk out into the sunlight and hear what Martin Galloway pulled out of Richmond at five AM.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh morning vervain tea humming cleanly in his veins alongside sharp, unsentimental statutory duty.",
                    "whole_life_pressure": "Appellate attorney Catherine Caldwell already filed her digital revocation docket at 5:30 AM and confirmed she reaches Bramwell Crossing before dusk.",
                    "sensory_perceptions": {
                        "sight": "Wide sunlit porch columns of Halvorsen Manor gleaming in crisp white frost and Isabel's compact hatchback parked right beside Clara's dark blue Volvo.",
                        "hearing": "Gravel crunching under his black leather oxfords as he lifts a thick manila state dossier from the passenger seat.",
                        "touch_and_kinesthetics": "Cold morning air stinging his bare cheeks and crisp laminated photo prints tucked cleanly inside the manila folder.",
                        "smell": "Woodsmoke from the manor chimney and crisp frost.",
                        "taste": "Strong bitter vervain tea.",
                    },
                    "triggered_memories": [
                        "Hearing Catherine Caldwell's cool, razor-sharp voice on his phone at 5:40 AM saying: 'My great-grandfather's signature is still live under Virginia code, Martin. Give them forty-eight hours.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Composed, courteous statutory gravity",
                        "hidden_underlying_emotion": "Genuine curiosity watching how Damian Halvorsen and Clara Reid handle an actual legal war rather than a crooked county sheriff",
                    },
                    "needs": ["Deliver the 48-hour statutory charter notice cleanly in plain daylight with zero ambush tactics"],
                    "intentions": "Wait respectfully by the lower porch steps until the clock hits seven-fifteen sharp, then lay the reverse-side charter print on the rail.",
                    "internal_monologue": "Press car parked right beside Miss Reid's Volvo. Good; I prefer clean witnesses when I serve a forty-eight-hour state notice. Let us finish reading the final docket paragraph and climb those steps at seven-fifteen sharp.",
                    "offscreen_activity": "Investigator Martin Galloway parks his unmarked silver state SUV respectfully at the foot of the frosted gravel drive, reviews Catherine Caldwell's 5:30 AM Richmond revocation docket inside his manila folder, and waits for 7:15 AM.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR SUNROOM - MORNING\n\n"
                "Bright November sunrise pours across white frost outside the glass sunroom. ISABEL strides through the french doors and drops a crisp, ink-smelling stack of Monday's Bramwell Chronicle squarely onto the oak table beside Clara's porcelain coffee mugs. "
                + sc(
                    "W",
                    "object",
                    "obj_monday_chronicle_frontpage",
                    75,
                    {"ownership_possession": "npc_isabel", "spatial_location": "halvorsen_manor_sunroom", "physical_condition": "fresh_monday_frontpage_and_online_extra"},
                    "Monday's Bramwell Chronicle breaks Elias Penn's 1864 timber fraud and Arthur Penn's bridge confession across the county",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {"location": "halvorsen_manor_sunroom", "emotional": "focused_press_watchdog -> triumphant_alert_warning"},
                    "Isabel delivers Monday's front page and brings urgent intelligence on Galloway's 5:00 AM Richmond query",
                )
                + "\n\n"
                "ISABEL\n"
                "Front page across three counties, online audio clip hit twelve thousand listens before six-thirty, and thank God someone finally taught this house how to brew decent coffee. Arthur Penn's bank board suspended his chairmanship at six-ten sharp. Funniest part? My courthouse tipster says Penn tried to sign a quiet resignation memo in front of four corporate attorneys and inexplicably started reciting Elias Penn's three hundred and twelve forged acres all over again.\n\n"
                "CLARA\n"
                "(taking a calm sip from her mug, dry smile flashing once toward Damian)\n"
                "Bank paperwork. What an unfortunate bout of aristocratic transparency before breakfast. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"location": "halvorsen_manor_sunroom", "clothing_appearance": "crisp_cream_wool_sweater_no_locket"},
                    "Clara greets Monday morning relaxed and unshielded while noting trg_penn_ledger_candor_vow fired a second time on Penn's bank resignation",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "pc_damian",
                    25,
                    {"location": "halvorsen_manor_sunroom"},
                    "Damian takes in Monday's Chronicle victory alongside Clara and Henrik",
                )
                + "\n\n"
                "ISABEL\n"
                "And at six-twenty-five, the Commonwealth Attorney placed Sheriff Martha on formal administrative inquiry over those unlogged dart crates Deputy Harlan broadcast on Channel One. Harlan is running spotless day-shift patrol like nothing happened, and half the county courthouse is calling my desk asking for copies of Clara's certified eighteen sixty-four parish roll. Before you pour yourself a victory lap, Damian, listen to the bad news.\n\n"
                "HENRIK\n"
                "(resting two quiet fingers beside the printed headline exonerating 1864, looking up cleanly)\n"
                "Sixteen decades of waiting for Bramwell Crossing to read what actually happened in that cellar, and it lasted twenty minutes before Richmond answered. You heard from your statehouse source. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {"location": "halvorsen_manor_sunroom"},
                    "Henrik reads the printed exoneration quietly and shifts straight toward Richmond's response",
                )
                + "\n\n"
                "ISABEL\n"
                "Five minutes ago. Special Investigator Martin Galloway pulled a priority five AM historical charter docket straight out of the Virginia State Archives and routed a copy straight to an appellate litigator in Richmond. Whatever Martha handed him on the back of that eighteen sixty-four annex did not make him pack his bags for home. Look out your glass.\n\n"
                "Through the frosted oaks, an unmarked silver state SUV rolls smoothly up the gravel drive and parks politely at the bottom stone step.\n\n"
                "CLARA\n"
                "(setting her warm mug down cleanly, steady and composed)\n"
                "Fifteen minutes early, parked right by the steps, waiting respectfully for seven-fifteen without a single siren or deputy behind him. Grab your notebook, Isabel, and finish your coffee, Henrik. Let us go greet Virginia out in clean daylight."
            )
        },
        "player_handoff": {
            "active_dilemma": "Monday's Chronicle toppled Arthur Penn's bank board (with your compulsion catching him a second time over his resignation memo!) and put Sheriff Martha under state inquiry, yet Martin Galloway just parked on the frosted gravel holding a 5:00 AM Richmond State Archive docket.",
            "prompt": "Step out onto the sunlit front porch at 7:15 AM sharp with Clara, Henrik, and Isabel to face Investigator Martin Galloway and hear what was stitched onto the back of Evelyn Reid's 1864 Coroner's Annex.",
        },
    }

    # =========================================================================
    # BEAT 28: The Second Signature at Sunrise (CHUNK 3 CLIFFHANGER!)
    # =========================================================================
    move_28 = (
        "Thirty minutes later at seven-fifteen sharp in bright Monday frost, stepping cleanly onto "
        "the wide sunlit front porch of Halvorsen Manor with Clara right beside my shoulder, Henrik "
        "steady at the top step, and Isabel leaning calmly against the white column with her press "
        "notebook open, I greet Special Investigator Martin Galloway as he climbs the stone stairs "
        "alone and visibly unarmed holding a thick manila state dossier. Meeting his level, "
        "vervain-shielded gaze without a flicker of evasion, I tell him smoothly that he is welcome "
        "to a fresh cup of Clara's coffee before he tells us what he found stitched onto the back "
        "of Evelyn Reid's eighteen sixty-four Coroner's Annex."
    )
    beat_28 = {
        "turn_metadata": {
            "beat_id": 28,
            "scene_title": "The Second Signature at Sunrise",
            "location_id": "loc_halvorsen_manor_front_porch",
            "in_world_timestamp": "2026-11-02T07:15:00Z",
            "in_world_day_label": "Monday, Nov 02, 2026 | 7:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30 minutes from 2026-11-02T06:45:00Z to 2026-11-02T07:15:00Z (Monday morning); moves cleanly from the sunroom onto Halvorsen Manor's wide sunlit front porch.",
            "why_cut_here": "Delivers the explosive Chunk 3 climax/cliffhanger launching Chunk 4: Martin Galloway lays down the UV-lit print of the 1864 Mill Creek Sanctuary Charter co-signed by Henrik Halvorsen, Evelyn Reid, and Judge Thomas Caldwell; announces that Judge Caldwell's living great-granddaughter, Richmond appellate litigator Catherine Caldwell, filed an emergency revocation at 5:30 AM and arrives by dusk; and serves a hard 48-hour statutory ultimatum (until Wednesday sunrise) to produce the hidden original charter from the Archive vault—turning straight to Clara with one stunning final question about her own great-great-grandmother's bloodline signature!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Investigator Galloway demands production of the original sealed 1864 Mill Creek Sanctuary Charter within 48 hours to satisfy Richmond statutory code; Damian, Clara, and Henrik must survive Catherine Caldwell's dusk arrival without losing their home or their newfound trust.",
                    "what_if_they_fail": "If they cannot produce the original charter and counter Catherine Caldwell's revocation before Wednesday sunrise (Nov 4, 2026), Virginia State Heritage Enforcement executes a full daylight federal-backed sweep of Halvorsen Manor.",
                    "why_now": "Seven-fifteen AM Monday sharp: Catherine Caldwell's 5:30 AM revocation filing is already live in Richmond and she arrives in Bramwell Crossing at dusk tonight.",
                },
                "value_charge_flip": "morning_peace: + -> 48_hour_state_ultimatum",
                "active_opposition_and_clock": "48-hour statutory deadline (Wednesday sunrise, 2026-11-04T07:15:00Z); Richmond appellate litigator Catherine Caldwell arriving at dusk tonight; vervain-shielded State Investigator Martin Galloway holding formal enforcement authority.",
                "someone_behaves_badly": "Investigator Galloway lays his dusk surveillance print of Clara's Volvo directly beside the UV charter print in front of Isabel's open press pad, forcing Clara's municipal archivist independence straight into the spotlight of a bloodline covenant she never knew existed.",
            },
            "core_problem": "Toppling Arthur Penn and Sheriff Martha cleared the 1864 arson lie, only to awaken a legally binding 1864 Sanctuary Charter whose surviving Richmond heir wants Halvorsen Manor stripped bare by Wednesday sunrise.",
            "pressure_and_dilemma": "Finding the hidden original 1864 Sanctuary Charter inside Box 14 of the Founders' Archive before Catherine Caldwell arrives at dusk forces Clara to navigate both her sworn municipal duty and the astonishing realization that Evelyn Reid bound the Reid name directly into Halvorsen Manor's survival.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Galloway arrives cleanly shielded on morning vervain tea (zero supernatural shortcuts possible), while Clara stands openly unshielded beside Damian with clear blood.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan's lawful county jurisdiction cannot block a formal Virginia statutory charter revocation executed by Richmond.",
                },
                {
                    "trigger_id": "trg_hearth_threshold_covenant",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara", "npc_henrik"],
                    "interaction_or_collision": "Stands intact and tested anew as Richmond drags Evelyn Reid's 1864 signature into the center of a 48-hour legal war.",
                },
                {
                    "trigger_id": "trg_penn_ledger_candor_vow",
                    "status": "active_latent",
                    "targets": ["npc_councilman_penn"],
                    "interaction_or_collision": "Still active on Arthur Penn—now a public cautionary tale after his 6:10 AM bank resignation meltdown, keeping Galloway sharply alert to any unnatural mental tampering in Bramwell Crossing.",
                },
            ],
            "who_knows_what": {
                "npc_investigator_galloway": {
                    "knows": [
                        "The stitched linen backing of obj_1864_coroner_annex carries the legally recorded 1864 Mill Creek Sanctuary Charter co-signed by Henrik Halvorsen, Evelyn Reid, and Judge Thomas Caldwell",
                        "Judge Caldwell's living great-granddaughter, Richmond appellate litigator Catherine Caldwell, filed an emergency statutory revocation docket at 5:30 AM and arrives in Bramwell Crossing at dusk",
                        "Under Virginia statutory code, Halvorsen Manor has exactly 48 hours (until Wednesday sunrise) to produce the sealed original charter from the Archive vault and prove compliance",
                    ],
                    "falsely_believes": [
                        "Clara Reid may have deliberately concealed her great-great-grandmother's signatory stake in Halvorsen Manor"
                    ],
                    "hides": [
                        "Quiet unease over how quickly Catherine Caldwell mobilized at 5:30 AM—suggesting Sheriff Martha may have tipped Caldwell off days before the Gala"
                    ],
                    "must_not_know": [
                        "Clara's vervain shield cleared at 8:13 PM last night and she stands completely unarmored beside Damian right now"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Evelyn Reid did not merely rescue Damian in 1864—she co-signed a legally binding 1864 Mill Creek Sanctuary Charter with Henrik Halvorsen and Judge Thomas Caldwell",
                        "Richmond appellate attorney Catherine Caldwell just filed an emergency revocation docket and arrives in town at dusk",
                        "They have exactly 48 hours until Wednesday sunrise to locate the original sealed charter inside the Founders' Archive vault and hold the sanctuary line",
                    ],
                    "falsely_believes": [
                        "The original 1864 Sanctuary Charter is simply sitting undisturbed inside Box 14 waiting for her morning key"
                    ],
                    "hides": [
                        "A sudden fierce bolt of ancestral recognition seeing Evelyn Reid's crisp nineteenth-century signature printed right beside Henrik's under Monday frost"
                    ],
                    "must_not_know": [
                        "Sheriff Martha already emptied one sub-folder from the courthouse side annex before her suspension took effect at 6:25 AM"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Judge Thomas Caldwell's line did NOT die out—his great-granddaughter Catherine Caldwell is an appellate litigator driving in from Richmond by dusk",
                        "Halvorsen Manor faces a lawful 48-hour daylight enforcement clock unless the original 1864 Sanctuary Charter is produced and upheld",
                    ],
                    "falsely_believes": [
                        "Catherine Caldwell learned about the charter only from Galloway's 5:00 AM Richmond Archive ping"
                    ],
                    "hides": [
                        "Grim determination to stand beside Damian and Clara in broad daylight without running from Virginia ever again"
                    ],
                    "must_not_know": [
                        "Sheriff Martha quietly contacted Catherine Caldwell forty-eight hours ago as her backup contingency"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Every word of Galloway's 48-hour ultimatum, Evelyn Reid's 1864 Sanctuary Charter signature, and Catherine Caldwell's dusk arrival is now inked cleanly inside her press notebook",
                        "Monday's local timber-fraud story just grew straight into a Richmond appellate thriller",
                    ],
                    "falsely_believes": [
                        "Martin Galloway is acting purely as a neutral statutory referee"
                    ],
                    "hides": [
                        "She is already planning to pull every Virginia bar filing on Catherine Caldwell before noon"
                    ],
                    "must_not_know": [
                        "The exact supernatural terms hidden inside the original 1864 Sanctuary Charter"
                    ],
                },
            },
            "cause_and_effect": "Beat 27 (Isabel delivered Monday's front page and warned of Galloway's 5:00 AM Richmond query as his silver SUV rolled up the drive) -> Because Galloway climbs the sunlit porch steps at 7:15 AM and lays down the UV-lit print of the 1864 Mill Creek Sanctuary Charter -> Damian, Clara, Henrik, and Isabel learn Evelyn Reid co-signed a legally active Sanctuary Charter alongside Henrik and Judge Caldwell, that Richmond appellate attorney Catherine Caldwell arrives at dusk to revoke it, and that a hard 48-hour state enforcement clock now ticks toward Wednesday sunrise.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_investigator_galloway",
                    "obvious_cliche_reaction": "Bark threats like a Hollywood federal agent waving handcuffs.",
                    "original_chosen_reaction": "Decline coffee politely with calm Richmond courtesy, lay the UV-lit 1864 charter print flat on the sunlit porch rail beside his dusk photo of Clara's Volvo, state the 48-hour statutory clock in clipped legal precision, and ask Clara one razor-quiet question about her own bloodline.",
                    "new_light_reframe": "Makes the 48-hour ultimatum chilling precisely because Galloway is completely polite, lawful, and incorruptible.",
                    "voice_fingerprint_check": "Measured, bone-dry Richmond appellate courtesy.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Gasp dramatically and accuse Henrik of lying again.",
                    "original_chosen_reaction": "Trace her eyes calmly over Evelyn Reid's crisp nineteenth-century signature on the UV print, look straight back up at Galloway without flinching, and claim her archivist seat at the table cleanly.",
                    "new_light_reframe": "Turns Evelyn Reid's signature from a secret wound into Clara's sovereign anchor heading into Chunk 4.",
                    "voice_fingerprint_check": "Steady, diamond-clear archivist composure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Razor-sharp exhilaration colliding with grounded protective focus: for the first time in 160 years, he is not fighting alone to hide in the dark—he is defending a home in broad sunlight.",
                    "whole_life_pressure": "Forty-eight hours ticking down to Wednesday sunrise, with Catherine Caldwell arriving from Richmond by dusk tonight.",
                    "sensory_perceptions": {
                        "sight": "Crisp white frost steaming gently off the wide porch rail, a high-contrast UV print revealing Evelyn Reid's unmistakable nineteenth-century cursive beside Henrik's wax crest, and Galloway's level gray gaze.",
                        "hearing": "Isabel's ballpoint pen scratching briskly across her press notebook and Galloway's calm, clipped Richmond delivery.",
                        "touch_and_kinesthetics": "Warmth radiating from Clara's wool shoulder holding steady right beside his arm in the cold morning sunlight.",
                        "smell": "Crisp frost, fresh pine, and the faint bitter vervain trace clinging to Galloway's wool collar.",
                        "taste": "Clean morning frost.",
                    },
                    "triggered_memories": [
                        "Remembering Evelyn Reid's quiet, unblinking hand bandaging his burned palms under the creek willow without ever mentioning she had signed a county charter to keep his roof standing."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unblinking readiness",
                        "hidden_underlying_emotion": "Deep, fierce steadiness looking at Clara's quiet poise beside Evelyn Reid's signature",
                    },
                    "needs": [
                        "Secure the original 1864 Sanctuary Charter from the Archive before Catherine Caldwell reaches Bramwell Crossing at dusk",
                        "Outthink an appellate litigator and a vervain-shielded State Investigator without breaking the Unshielded Threshold Covenant",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_investigator_galloway",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh vervain holding his mind clear while twenty years of courtroom training read every micro-expression across the sunlit porch.",
                    "whole_life_pressure": "He has a 9:00 AM briefing call with his Richmond bureau chief and Catherine Caldwell's black town car hits the county line by five-thirty PM.",
                    "sensory_perceptions": {
                        "sight": "Damian standing unruffled in clear daylight, Henrik's stunned quiet recognition of the Caldwell name, Clara studying Evelyn Reid's cursive with diamond calm, and Isabel scribbling fast beside the porch column.",
                        "hearing": "Frost dripping softly from the porch eaves as morning sunlight warms the slate roof.",
                        "touch_and_kinesthetics": "Crisp manila dossier resting cleanly under his gloved palm on the painted rail.",
                        "smell": "Fresh coffee drifting from the open sunroom and cold oak frost.",
                        "taste": "Bitter morning vervain.",
                    },
                    "triggered_memories": [
                        "Watching Catherine Caldwell dismantle a county land trust in thirty minutes flat before the Virginia Supreme Court."
                    ],
                    "emotions": {
                        "surface_emotion": "Courteous, implacable statutory precision",
                        "hidden_underlying_emotion": "Quiet admiration seeing Clara Reid refuse to blink even when confronted with her own family's hidden charter",
                    },
                    "needs": ["Serve the 48-hour statutory notice cleanly in front of witnesses and see how Clara Reid answers"],
                    "intentions": "Lay down the UV charter print, name Catherine Caldwell's dusk arrival and Wednesday sunrise deadline, and put the final pointed question straight to Clara.",
                    "internal_monologue": "Look at Miss Reid's face. She really had no idea Evelyn Reid co-signed this charter, yet she did not flinch once. Forty-eight hours on the clock, Halvorsen. Let us see how your clever bloodless games hold up against Catherine Caldwell.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "A sudden deep chime of clarity realizing her grandmother's brass locket was only half of Evelyn Reid's legacy—the other half was inked right beside Henrik's seal.",
                    "whole_life_pressure": "Her Founders' Archive vault keys sit right inside her wool coat pocket, waiting for nine o'clock.",
                    "sensory_perceptions": {
                        "sight": "Evelyn Reid's neat nineteenth-century handwriting glowing white-on-black across Galloway's UV print right beside the 7:38 PM dusk photo of her Volvo.",
                        "hearing": "Galloway naming Catherine Caldwell and a hard Wednesday sunrise deadline.",
                        "touch_and_kinesthetics": "Cold painted rail beneath her fingertips and Damian's steady sleeve right beside her shoulder.",
                        "smell": "Crisp November frost and warm woodsmoke.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": [
                        "Her grandmother saying softly when she handed Clara the brass locket: 'Reids do not run from old promises, sweetheart. We read the whole page.'"
                    ],
                    "emotions": {
                        "surface_emotion": "Diamond-clear, unhurried resolve",
                        "hidden_underlying_emotion": "Fierce, luminous certainty that she is not handing Evelyn Reid's signature—or this house—over to a Richmond litigator without a fight",
                    },
                    "needs": ["Get into Box 14 of the Archive vault immediately before Catherine Caldwell arrives at dusk"],
                    "intentions": "Answer Galloway cleanly in front of Isabel's press pad and claim her rightful place beside Damian and Henrik as the 48-hour clock begins.",
                    "internal_monologue": "Evelyn Reid co-signed a Sanctuary Charter to keep this house standing, and a Caldwell attorney from Richmond is driving in at dusk to tear it up. Well, Investigator Galloway, my great-great-grandmother signed her name in good ink. Let us go unlock the vault.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Cold tactical clarity snapping cleanly into place hearing the Caldwell name still lives in Richmond.",
                    "whole_life_pressure": "Forty-eight hours to produce a 160-year-old original parchment that sat untouched inside the Archive since 1864.",
                    "sensory_perceptions": {
                        "sight": "Judge Thomas Caldwell's stiff nineteenth-century script right beside his own burgundy wax seal on Galloway's UV print.",
                        "hearing": "Galloway laying out Wednesday sunrise as an immovable statutory wall.",
                        "touch_and_kinesthetics": "Cold morning frost air biting his palms on the porch rail.",
                        "smell": "Woodsmoke and frost.",
                        "taste": "Sharp cold air.",
                    },
                    "triggered_memories": [
                        "Shaking Judge Thomas Caldwell's dry hand by candlelight in 1864 while Evelyn Reid blotted the ink clean."
                    ],
                    "emotions": {
                        "surface_emotion": "Grave, iron composure",
                        "hidden_underlying_emotion": "Fierce protective urgency knowing a Richmond appellate attorney is ten times more dangerous than Arthur Penn",
                    },
                    "needs": ["Verify immediately whether the original sealed 1864 Sanctuary Charter is still untouched inside the Archive vault"],
                    "intentions": "Confirm the authenticity of the 1864 charter openly without dodging a single fact.",
                    "internal_monologue": "Catherine Caldwell. Judge Caldwell's line never died out at all, and Martha's little parting gift just woke Richmond's sharpest appellate shark. Forty-eight hours until Wednesday sunrise. Stay steady, Henrik; at least this time we are facing it together.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative electricity firing on every cylinder as she copies Catherine Caldwell's name cleanly onto fresh paper.",
                    "whole_life_pressure": "She knows Catherine Caldwell's reputation from Richmond court reporting—nobody beats Caldwell without airtight paper.",
                    "sensory_perceptions": {
                        "sight": "Galloway laying down the UV charter print beside Clara's dusk Volvo photo and Clara answering without blinking once.",
                        "hearing": "The crisp scratch of her own pen racing to capture every date and statutory clause.",
                        "touch_and_kinesthetics": "Cold white porch column against her wool shoulder.",
                        "smell": "Frost and warm coffee.",
                        "taste": "Rich black roast.",
                    },
                    "triggered_memories": [
                        "Covering a Richmond statehouse panel three years ago where Catherine Caldwell dismantled two veteran lobbyists without raising her voice."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-sharp reporter's fascination",
                        "hidden_underlying_emotion": "Thrilled awareness that Bramwell Crossing's real story just began",
                    },
                    "needs": ["Pull Catherine Caldwell's full Virginia bar history and find out whether Martha called Richmond days ago"],
                    "intentions": "Keep her notebook open and flag Catherine Caldwell's formidable Richmond reputation right on the porch.",
                    "internal_monologue": "Catherine Caldwell driving into Bramwell Crossing by dusk to revoke an eighteen sixty-four Sanctuary Charter co-signed by Clara's own great-great-grandmother? Forget a local award; this is a book deal. Let us see how Damian plays forty-eight hours.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HALVORSEN MANOR FRONT PORCH - MORNING\n\n"
                "Bright Monday frost steams gently off the wide painted porch rail. INVESTIGATOR GALLOWAY mounts the top stone step alone and visibly unarmed, declining coffee with a polite nod before laying a crisp ultraviolet-lit photograph flat beside his dusk print of Clara's Volvo. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_investigator_galloway",
                    75,
                    {"location": "halvorsen_manor_front_porch", "emotional": "intrigued_sunrise_reckoning -> cool_48h_statutory_ultimatum"},
                    "Galloway serves a formal 48-hour Virginia statutory ultimatum over the newly uncovered 1864 Mill Creek Sanctuary Charter",
                )
                + " "
                + sc(
                    "W",
                    "group_or_faction",
                    "grp_founders_council",
                    75,
                    {"alert_level": "fractured_quorum_collapsed -> state_charter_revocation_clock_48h"},
                    "Conflict escalates from the collapsed local Council to a formal 48-hour Virginia State Heritage charter revocation clock",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Pass on the coffee, Mr. Halvorsen; I prefer to keep my hands clean when I serve state notice. Stitched beneath your brother's burgundy wax crest on the reverse linen of that eighteen sixty-four coroner's annex sits a legally recorded document: the Mill Creek Sanctuary Charter. Three co-signatories. Henrik Halvorsen. Judge Thomas Caldwell. And Evelyn Reid.\n\n"
                "HENRIK\n"
                "(voice low, iron-steady, eyes fixed on the UV print)\n"
                "We believed Judge Caldwell's line left Virginia in nineteen-twelve, Investigator. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"location": "halvorsen_manor_front_porch", "knowledge_gained": "catherine_caldwell_filed_charter_revocation"},
                    "Henrik learns Judge Caldwell's living descendant just moved to revoke the 1864 Sanctuary Charter",
                )
                + "\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "You believed wrong. Judge Caldwell's great-granddaughter, Richmond appellate litigator Catherine Caldwell, filed an emergency statutory revocation docket at five-thirty this morning and arrives in Bramwell Crossing at dusk. Under Virginia Special Heritage code, that charter shields this estate only if the original sealed parchment is produced from the municipal vault and verified intact.\n\n"
                "ISABEL\n"
                "(pen freezing briefly over her open press pad, whistling low)\n"
                "Catherine Caldwell? She dismantled two Richmond land trusts before the Virginia Supreme Court last spring. Arthur Penn was a warm-up act.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "Forty-eight hours, Mr. Halvorsen. Wednesday sunrise, seven-fifteen sharp. Produce the original sealed eighteen sixty-four Sanctuary Charter and meet Miss Caldwell's statutory audit, or Virginia State Heritage Enforcement executes a full daylight sweep of Halvorsen Manor. "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {"location": "halvorsen_manor_front_porch", "knowledge_gained": "48h_state_ultimatum_and_1864_sanctuary_charter"},
                    "Damian receives a hard 48-hour statutory deadline before a daylight state sweep of Halvorsen Manor",
                )
                + "\n\n"
                "Galloway shifts his flat, courteous gaze cleanly onto CLARA, resting one gloved fingertip beside Evelyn Reid's crisp nineteenth-century signature.\n\n"
                "INVESTIGATOR GALLOWAY\n"
                "One quiet question before I drive back to town, Miss Reid. Did you know your own great-great-grandmother signed a bloodline charter tying the Reid name to this house, or are you walking into your archive vault at nine o'clock blind?\n\n"
                "CLARA\n"
                "(meeting Galloway's gaze cleanly in bright sunlight, unshielded and diamond-steady)\n"
                "I did not know until thirty seconds ago, Investigator. Which means I am not walking into my vault at nine o'clock. I am going right now. And you can tell Catherine Caldwell when she hits the county line at dusk that Evelyn Reid signed her name in good ink, and none of us are going anywhere."
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {"location": "halvorsen_manor_front_porch", "knowledge_gained": "evelyn_reid_cosigned_1864_mill_creek_sanctuary_charter", "emotional": "luminous_unhurried_devotion -> stunned_fierce_resolve"},
                    "Clara claims Evelyn Reid's newly exposed 1864 Sanctuary Charter legacy in daylight and steps straight into the 48-hour fight",
                )
            )
        },
        "player_handoff": {
            "active_dilemma": "Martin Galloway has served a formal 48-hour Virginia statutory ultimatum (expiring Wednesday sunrise, Nov 4, 2026): Evelyn Reid co-signed the 1864 Mill Creek Sanctuary Charter alongside Henrik and Judge Thomas Caldwell, Richmond appellate powerhouse Catherine Caldwell arrives at dusk to revoke it, and Clara is heading straight to the Founders' Archive vault right now to see whether the original sealed parchment is still intact.",
            "prompt": "Chunk 4 opens at 7:15 AM Monday with forty-eight hours on the clock and Catherine Caldwell arriving at dusk: how do you move with Clara, Henrik, and Isabel to secure the original 1864 Sanctuary Charter and prepare for Richmond's sharpest litigator?",
        },
    }

    return [
        (move_17, beat_17),
        (move_18, beat_18),
        (move_19, beat_19),
        (move_20, beat_20),
        (move_21, beat_21),
        (move_22, beat_22),
        (move_23, beat_23),
        (move_24, beat_24),
        (move_25, beat_25),
        (move_26, beat_26),
        (move_27, beat_27),
        (move_28, beat_28),
    ]


CHUNK_3_CHRONICLE = (
    "From Sunday 7:58 PM to Monday 7:15 AM (Beats 17-28), Damian reconciled with Henrik and "
    "honored Clara's 8:13 PM vervain clearance, expiring the Glass Covenant cleanly. Unshielded "
    "by choice, Clara left her brass locket on the desk and sealed the Unshielded Threshold "
    "Covenant holding veto power over Damian's town compulsions. After dusk tire tracks exposed "
    "State Hunter surveillance, Isabel identified vervain-shielded Virginia Investigator Martin "
    "Galloway at Old Mill Creek Bridge. With Clara's prior approval, Damian planted the Signed-Ink "
    "Restitution compulsion on unshielded Councilman Arthur Penn. At 9:00 PM, Penn's compulsion "
    "fired aloud on ink contact, Deputy Harlan logged Sheriff Martha's unlawful arrest order on "
    "Channel One, and Galloway voided the warrant. By Monday sunrise, Isabel's Chronicle toppled "
    "Penn and triggered Martha's state review, before Galloway delivered a 48-hour ultimatum over "
    "Evelyn Reid's newly exposed 1864 Sanctuary Charter."
)


def _ensure_chunk_2_checkpoint() -> RPGStateEngine:
    """Load the verified Chunk 2 checkpoint (beat_count == 16), rebuilding Chunks 1-2 if needed."""
    world_state_path = OUT_DIR / "world_state.json"
    engine = RPGStateEngine.load_checkpoint(OUT_DIR) if world_state_path.exists() else None
    if engine is None or engine.beat_count != 16:
        if engine is None or engine.beat_count != 8:
            print("Restoring Chunk 1 checkpoint via build_chunk_01.py...")
            subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_01.py")], check=True)
        print("Restoring Chunk 2 checkpoint via build_chunk_02.py...")
        subprocess.run([sys.executable, str(OUT_DIR / "build_chunk_02.py")], check=True)
        engine = RPGStateEngine.load_checkpoint(OUT_DIR)

    assert engine.beat_count == 16, (
        f"Expected reproducible Chunk 2 checkpoint with beat_count == 16, got {engine.beat_count}."
    )
    assert engine.clock_iso == "2026-11-01T19:58:00Z", (
        f"Expected Chunk 2 ending clock 2026-11-01T19:58:00Z, got {engine.clock_iso}"
    )
    return engine


def main() -> None:
    engine = _ensure_chunk_2_checkpoint()

    beats = build_chunk_3_beats()
    print(f"=== Building Chunk 3 (Beats 17-28) for {engine.title} ({len(beats)} beats) ===")

    chunk_3_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=17):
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
        chunk_3_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 28, f"Expected 28 cumulative beats, got {engine.beat_count}"

    engine.arc_summaries.append({
        "chunk_index": 3,
        "beat_range": "17-28",
        "time_span": "2026-11-01T19:58:00Z -> 2026-11-02T07:15:00Z",
        "word_count": len(CHUNK_3_CHRONICLE.split()),
        "summary": CHUNK_3_CHRONICLE,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=4,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_04_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_3_visible_words = sum(b["visible_words"] for b in engine.beat_log[16:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_3_visible_words": chunk_3_visible_words,
        "chunk_3_avg_visible_words": round(chunk_3_visible_words / 12.0, 1),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "arc_summaries_count": len(engine.arc_summaries),
        "chunk_3_chronicle_words": len(CHUNK_3_CHRONICLE.split()),
        "qa_items_count": qa_info["total_qa_items"],
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_3_beat_metrics": chunk_3_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_03.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_04_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 3 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

