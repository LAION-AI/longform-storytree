#!/usr/bin/env python3
"""Build & Validate Chunk 1 (Beats 1-8) of 'The Velvet Routine' (03_vegas_seduction_subculture).

Runs in Subscription-Mode RPG Pipeline:
- Loads scenario seed into RPGStateEngine
- Validates every beat via validate_beat() asserting 0 errors and 0 warnings
- Applies all 8 sequential beats across W/M/N layers and conditional triggers
- Saves world_state.json & beats.jsonl
- Exports CHUNK_01_SCREENPLAY.fountain, benchmark_qa.jsonl, and chunk_02_handoff.md
"""

from __future__ import annotations

import json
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

SEED_PATH = REPO_ROOT / "rpg_rollouts" / "seeds" / "03_vegas_seduction_subculture.json"
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "03_vegas_seduction_subculture"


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
    """Format a guaranteed-valid inline state_change JSON object for screenplay scripts."""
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


def build_beats(seed: dict[str, Any]) -> list[tuple[str, dict[str, Any]]]:
    """Return the 8 tightly connected (player_input, beat_json) turns for Chunk 1."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 1: Opening Situation — The Twenty-Foot Tell (Strip Lounge Terrace)
    # =========================================================================
    p1 = seed["opening_player_move"]
    s1 = "\n".join([
        "INT. STRIP LOUNGE TERRACE - NIGHT",
        "",
        "Neon from the blackjack pit washes the brass rail. Twenty feet below, DENNIS retreats from the mahogany bar as HANNAH turns back to her soda water, pen tapping a cocktail napkin.",
        "",
        "TAREK",
        f"You're betting prime rib at Carbone on an unscripted chat with the sharpest pair of eyes in the room? Bold night to discover religion, Roman. {sc('M', 'person_or_agent', 'npc_tarek', 25, {'emotional': 'hungry_cynical -> amused_predatory', 'social_relational': 'accepts_dinner_wager_with_roman'}, 'Roman bets dinner on winning Hannah without a canned routine')}",
        "",
        "Tarek leans both elbows on the rail, chin angled down at the bar.",
        "",
        "TAREK",
        "Look at her posture. Left ankle hooked behind the stool rung, phone face down, notebook edge peeking from a canvas tote. Either she counts cards at Bellagio or she's billing somebody by the hour. Either way, you walk down there without a frame and she strips your paint in ninety seconds.",
        "",
        "Dennis climbs the terrace steps, collar damp, clutching an untouched club soda.",
        "",
        "DENNIS",
        f"She didn't even let me get to the punchline. She asked if my fake friend with the jealous girlfriend had a name. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'location': 'strip_lounge_terrace', 'emotional': 'overwhelmed_desperate -> humiliated_rattled', 'psychological_defense': 'script_confidence_cracked'}, 'Hannah exposed Dennis recycled opener from twenty feet away')}",
        "",
        "TAREK",
        "Because you delivered it like a software patch note, Dennis. Shoulders up. You dropped your vocal tone on the question mark and telegraphed approval-seeking from the stairwell.",
        "",
        "DENNIS",
        "Four thousand dollars, Tarek. That's two months of rent in San Jose. And a stranger at a bar looked at me like I was selling timeshares.",
        "",
        "Tarek steps smoothly between Roman and Dennis, lowering his voice just loud enough for the other two students at the high-top behind them to catch the drift.",
        "",
        "TAREK",
        f"Listen to me, not the poetry tonight. Roman's in a philosophical mood, wants to prove he can fly without instruments. You're not ready to fly without instruments. Stick to the three-second rule, hold the takeaway, and let the script absorb the sting until your nerves catch up. {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'elevated_public_doubt_seeded'}, 'Tarek frames Roman unscripted wager as indulgent risk in front of rattled paying student Dennis', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "DENNIS",
        "Wait. Roman just told us upstairs to stop sounding memorized. Which one am I paying for?",
        "",
        "TAREK",
        f"You're paying to leave Nevada not hating Friday nights. Right now Roman wants to prove a point to a brunette who already clocked our syllabus. Let him take the bet. {sc('M', 'person_or_agent', 'npc_dennis', 25, {'cognitive_beliefs': 'suspects_instructors_are_split_on_method'}, 'Tarek publicly undercuts Roman unscripted premise')}",
        "",
        "Down near the VIP velvet rope, VALERIA raises two fingers toward the terrace rail, then points once at her watch.",
        "",
        "TAREK",
        "Valeria wants our table tab settled before midnight. Go collect your steak, maestro. No negs, no false time-constraints, no ring-spin story. If she hands you her real name before her glass empties, dinner's on me. If she burns you, you let me run tomorrow morning's debrief my way.",
        "",
        "Dennis looks from Tarek's grin to Roman's silver ring resting on the brass rail.",
        "",
        "DENNIS",
        f"If you go down there with nothing prepared... are you actually going to tell her who you are? {sc('W', 'location', 'loc_strip_lounge_terrace', 25, {'atmosphere': 'pressurized_wager_under_student_scrutiny'}, 'Stakes locked publicly between Roman, Tarek, and Dennis')}",
    ])
    b1 = {
        "turn_metadata": {
            "beat_id": 1,
            "scene_title": "The Twenty-Foot Tell",
            "location_id": "loc_strip_lounge_terrace",
            "in_world_timestamp": "2026-10-23T22:32:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026 | 10:32 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances +2m monotonically from 2026-10-23T22:30:00Z to 22:32:00Z; terrace overlooks lounge bar and VIP booth.",
            "why_cut_here": "Enters right after Dennis's opener crashes; cuts the instant Tarek raises the wager from dinner to control of tomorrow's debrief and Dennis asks the sharpest question in the room.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tarek wants Roman to either fail publicly or cede tomorrow's workshop floor; Dennis wants reassurance his $4,000 was not wasted.",
                    "what_if_they_fail": "If Roman declines or bombs, Tarek seizes pedagogical authority over the cohort and accelerates his brand split.",
                    "why_now": "Hannah just dismantled Dennis's routine in sight of the paying students, and Valeria's VIP midnight clock is ticking.",
                },
                "value_charge_flip": "authority: undisputed -> openly contested",
                "active_opposition_and_clock": "Tarek's covert poaching campaign (48-hour split window) plus Valeria's midnight VIP table settlement.",
                "someone_behaves_badly": "Tarek subtly undercuts Roman's unscripted bet in earshot of paying students while disguising it as tough-love coaching for Dennis.",
            },
            "core_problem": "IS: Paying students bought mechanical armor that just failed in public. SHOULD: Roman wants to prove real presence beats canned scripts, while Tarek insists scripts are the only scalable product.",
            "pressure_and_dilemma": "Roman cannot back down without looking rattled in front of Dennis and the other students; going down stripped of routines risks public humiliation and hands Tarek the Saturday debrief.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Roman's unscripted wager immediately gives Tarek ammunition to frame Roman as self-indulgent in front of Dennis, raising the stakes to Saturday's debrief.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah has already clocked Dennis's textbook opener at the bar and awaits Roman's approach with elevated scrutiny.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Dennis bombed his opener at the bar", "Roman bet dinner on approaching Hannah without canned routines", "Valeria wants the VIP tab closed by midnight"],
                    "falsely_believes": ["Hannah is just a sharp tourist or poker regular", "Roman has no suspicion about the copied client list"],
                    "hides": ["He copied Roman's entire alumni client list onto a matte-black thumb drive this afternoon", "He plans to poach the weekend cohort"],
                    "must_not_know": ["Hannah is an investigative journalist writing a feature on the workshop"],
                    "nested_tom": ["Tarek believes Roman thinks this wager is playful rivalry rather than an audition for student loyalty."],
                },
                "npc_dennis": {
                    "knows": ["Hannah dismantled his opener instantly", "Roman and Tarek openly disagree on scripted vs. unscripted approach"],
                    "falsely_believes": ["Everyone else in the lounge can tell he paid $4,000 for a pickup class"],
                    "hides": ["He is already calculating whether his credit card allows a dispute"],
                    "must_not_know": ["Tarek stole Roman's client list", "Hannah is a journalist"],
                    "nested_tom": ["Dennis believes Tarek thinks he is weak, and wonders if Roman actually cares whether he succeeds."],
                },
                "npc_hannah": {
                    "knows": ["Roman Halek runs the $4,000 Velvet Workshop", "Dennis just used a textbook opener at the bar", "Two men are watching her from the terrace rail"],
                    "falsely_believes": ["Roman is completely hollow behind the peacocking gear"],
                    "hides": ["She is writing a longform magazine feature that could ruin Roman's business or turn him into a tragic portrait"],
                    "must_not_know": ["Tarek is negotiating behind Roman's back to split the company"],
                    "nested_tom": ["Hannah believes Roman thinks she is an ordinary bar patron who got lucky spotting Dennis's script."],
                },
            },
            "cause_and_effect": "Seed premise (Dennis fails opener under Hannah's gaze) -> Because Roman wagers on unscripted honesty, Tarek weaponizes the bet in front of Dennis and raises the stakes to Saturday's debrief -> Roman must descend to the bar under open student scrutiny.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Sneer villainously and openly threaten to steal Roman's company on the balcony.",
                    "original_chosen_reaction": "Treat the bet with breezy club-promoter charm while smoothly attaching Saturday's debrief control as a side-stake in front of Dennis.",
                    "new_light_reframe": "Turns an idle wager into a live boardroom proxy war watched by paying clients.",
                    "voice_fingerprint_check": "Sales-floor pragmatism, aviation metaphors ('fly without instruments'), Vegas venue shorthand.",
                },
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Whimper apologetically and beg Roman for another scripted line.",
                    "original_chosen_reaction": "Name the exact dollar cost against his San Jose rent and call out the contradiction between his two coaches.",
                    "new_light_reframe": "Grounds the workshop subculture in real adult financial stakes instead of cartoon insecurity.",
                    "voice_fingerprint_check": "Concrete numbers, software-engineer phrasing ('patch note', 'two months of rent'), blunt directness under embarrassment.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Familiar rush of terrace-level status surveillance colliding with quiet exhaustion at watching another student flounder in borrowed lines.",
                    "whole_life_pressure": "Penthouse lease renewal invoice due Monday morning; sore left shoulder from sleeping awkwardly on the flight from Reno.",
                    "sensory_perceptions": {
                        "sight": "Amber uplighting along the brass rail, Hannah's steady hand turning a cocktail napkin twenty feet below, Valeria's two-finger signal from the VIP rope.",
                        "hearing": "Low house bass thumping under blackjack chip clatter and Tarek's smooth baritone beside his ear.",
                        "touch_and_kinesthetics": "Cool brass rail under his knuckles; heavy silver band hugging his left ring finger.",
                        "smell": "Cedar cologne, ozone from casino air vents, stale lime peel.",
                        "taste": "Dry mineral linger from an earlier espresso.",
                    },
                    "triggered_memories": ["His first Vegas floor night at twenty-five, memorizing three routines on hotel stationery until his wrist cramped."],
                    "emotions": {
                        "surface_emotion": "cool_amused_command",
                        "hidden_underlying_emotion": "restless_hunger_for_something_unrehearsed",
                    },
                    "needs": ["Hold authority without retreating into fake bravado", "Test whether real honesty still works in a city built on angles"],
                    "intentions": "Awaiting player decision on how to descend and open with Hannah.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Active trg_status_mirror impulse driving him to reframe any softness from Roman as declining market value.",
                    "whole_life_pressure": "Matte-black thumb drive digging against his thigh inside his trouser pocket; promoter Dante Morales expecting confirmation before 1 AM.",
                    "sensory_perceptions": {
                        "sight": "Roman's velvet lapel catching terrace light; Dennis's flushed neck; two paying students eavesdropping three tables back.",
                        "hearing": "Dennis's crisp complaint about four thousand dollars carrying cleanly over the bassline.",
                        "touch_and_kinesthetics": "Cold brass rail pressing into his forearms; slight weight of the USB key ring in his right pocket.",
                        "smell": "Gin tonic mist drifting up from the bar well.",
                        "taste": "Peppermint gum chewed flat.",
                    },
                    "triggered_memories": ["Watching a mentor in Miami lose his entire weekend business in 2022 after trying to pivot into 'mindful dating.'"],
                    "emotions": {
                        "surface_emotion": "breezy_brotherly_challenge",
                        "hidden_underlying_emotion": "sharp_opportunistic_contempt",
                    },
                    "needs": ["Win Saturday morning's debrief podium", "Keep Roman distracted long enough to close the split cleanly"],
                    "intentions": "Lock Roman into high-visibility stakes while nudging Dennis back toward scripted dependency.",
                    "internal_monologue": "Go ahead, saint Roman, walk down there naked and watch her eat you alive. Dennis is already counting his rent money, and once the engineer cracks, Gavin follows by brunch. Keep smiling, keep it a friendly bet, and don't touch the right pocket.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Shame-rebound from the bar rejection colliding with trg_status_mirror's tug-of-war between his two instructors.",
                    "whole_life_pressure": "Missed two texts from his sister asking how the 'Nevada conference' is going; tight dress shoes rubbing his right heel.",
                    "sensory_perceptions": {
                        "sight": "Roman's silver ring glinting on the rail; Hannah's cool profile twenty feet below.",
                        "hearing": "Tarek's quick critique cutting over the hum of the slot floor.",
                        "touch_and_kinesthetics": "Condensation from the club soda chilling his palm; collar damp against his collarbone.",
                        "smell": "Bleached bar towels and expensive cologne.",
                        "taste": "Flat tonic and bitter lime pith.",
                    },
                    "triggered_memories": ["Standing outside a Cupertino company mixer last winter, rehearsing three small-talk questions in the parking garage before driving home."],
                    "emotions": {
                        "surface_emotion": "stung_defensive",
                        "hidden_underlying_emotion": "fear_he_bought_another_scam",
                    },
                    "needs": ["See proof that Roman is not just selling polished theater", "Regain basic adult dignity after bombing in public"],
                    "intentions": "Force Roman to show whether he practices the honesty he preached upstairs.",
                    "internal_monologue": "Four grand and I sounded like a spam call. Tarek talks like I'm a broken vending machine that just needs harder kicking, while Roman is making dinner bets over my wreckage. Let's see if the legend actually bleeds when he goes down there.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker primed by Dennis's textbook opener; poker-player reflex reading terrace body language via the back-bar mirror.",
                    "whole_life_pressure": "Pacific Monthly editor wants an outline by Monday noon; left contact lens drying out in the casino AC.",
                    "sensory_perceptions": {
                        "sight": "Reflection of two men leaning on the brass terrace rail in the dark mirror behind the top-shelf bourbon.",
                        "hearing": "Ice cracking in her soda glass; bartender wiping glassware.",
                        "touch_and_kinesthetics": "Smooth felt-tip barrel under her thumb; cool leather barstool.",
                        "smell": "Citrus bitters and polished walnut.",
                        "taste": "Cold seltzer with lemon.",
                    },
                    "triggered_memories": ["Covering a 2023 WSOP side-table where two pros ran soft-play signals until she caught the chip-stack rhythm."],
                    "emotions": {
                        "surface_emotion": "calm_amused_detachment",
                        "hidden_underlying_emotion": "clinical_curiosity_about_roman",
                    },
                    "needs": ["Observe Roman's actual floor technique without tipping her press credentials"],
                    "intentions": "Wait for Roman to come down and test whether he can survive three minutes without pulling a canned line.",
                    "internal_monologue": "The student retreated straight to the balcony, and now the tall one with the ring is lining up the drop. Let's see which chapter of the Velvet PDF walks up to my left elbow.",
                    "offscreen_activity": "Jots '22:31 - jealous GF opener spotted, student retreats to terrace coach' on her cocktail napkin and tucks the edge under her glass.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Territorial protectiveness over her lounge floor margins and lingering ambivalence toward Roman's old charm.",
                    "whole_life_pressure": "Floor manager docked her VIP table count last weekend; heels aching after a six-hour shift.",
                    "sensory_perceptions": {
                        "sight": "Roman and Tarek trading tight grins above the blackjack pit.",
                        "hearing": "Champagne cork popping in Booth Four.",
                        "touch_and_kinesthetics": "Heavy laminated booth ledger tucked against her ribs.",
                        "smell": "Sweet peach hookah mist and rose perfume.",
                        "taste": "Black espresso.",
                    },
                    "triggered_memories": ["Co-hosting a chaotic 2024 workshop afterparty with Roman that got two rival coaches banned from the Rio."],
                    "emotions": {
                        "surface_emotion": "poised_hostess_warmth",
                        "hidden_underlying_emotion": "sharp_suspicion_about_tarek",
                    },
                    "needs": ["Protect her VIP room bookings", "Sound Roman out privately about who Tarek met near the valet elevator at eight"],
                    "intentions": "Flag Roman down once he leaves Tarek's earshot.",
                    "internal_monologue": "Tarek thinks nobody watches the service elevator at eight o'clock. Roman better stop playing balcony games before his junior partner sells the room out from under both of us.",
                    "offscreen_activity": "Signals the terrace about the midnight tab and instructs her cocktail runner to keep an eye on the bar seat beside Hannah.",
                },
            ],
        },
        "screenplay_beat": {"script": s1},
        "player_handoff": {
            "active_dilemma": "Tarek just raised the bet to control of Saturday's debrief in front of Dennis, and Dennis wants to know if you will actually drop the mask at the bar.",
            "prompt": "How do you descend to the lounge bar and open the conversation with Hannah?",
        },
    }
    beats.append((p1, b1))

    # =========================================================================
    # BEAT 2: Inciting Incident — No Costumes at the Bar (Lounge Bar)
    # =========================================================================
    p2 = (
        "I leave Tarek and Dennis on the terrace, walk down to the bar without the angled shoulder lean, "
        "order two neat rye whiskies from the bartender while leaving a clean buffer beside Hannah, and look straight at her: "
        "\"You clocked my student's opener from twenty feet away, and you're holding a felt-tip pen under a cocktail napkin. "
        "Tell me what gave him away first: his posture, or the fact that he forgot to actually listen to your answer?\""
    )
    s2 = "\n".join([
        "INT. LOUNGE BAR - NIGHT",
        "",
        "Low brass lamps pool amber light across dark walnut. MARCO (38), stocky bartender in a rolled linen shirt, sets two neat ryes on coasters. Hannah leaves her felt-tip resting flat against the folded napkin.",
        "",
        "ROMAN",
        f"You clocked my student's opener from twenty feet away, and you're holding a felt-tip pen under a cocktail napkin. Tell me what gave him away first: his posture, or the fact that he forgot to actually listen to your answer? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'lounge_bar'}, 'Roman descends from terrace and opens directly without staged posture')}",
        "",
        "Hannah rotates her soda glass a quarter-turn, eyes lifting from the silver ring on Roman's left hand to his collar.",
        "",
        "HANNAH",
        f"Bold play, leading with a confession. Is that the updated module, or did page forty-two of your seminar handbook finally get an edit? {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'amused_skeptical -> alert_testing', 'social_relational': 'engages_roman_in_verbal_sparring'}, 'Hannah tests whether Roman candor is a meta-routine')}",
        "",
        "MARCO",
        "Tabs open, Roman, or are we putting this on Valeria's booth slip?",
        "",
        "HANNAH",
        "Leave mine off any booth slip, Marco. I buy my own seltzer.",
        "",
        "Marco grins once and drifts down to the espresso rail. Hannah shifts half an inch on the leather stool.",
        "",
        "HANNAH",
        "To answer your question, your student walked up holding his breath like he was defusing luggage. And when I told him his imaginary friend sounded exhausting, he blinked twice and launched into paragraph two anyway. You spend enough late nights around Bellagio poker tables, you stop watching the cards and start watching who memorized the script.",
        "",
        "She nods once toward Roman's wrist, where his left cuff slid back for half a second as he checked the time.",
        "",
        "HANNAH",
        f"Case in point. You just glanced at your watch forty seconds after sitting down. Classic false time-constraint tell. Make me feel like the train is pulling out of the station so I scramble to keep you on the stool. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 50, {'activation_status': 'active -> firing', 'intensity_level': 'logged_watch_glance_tell'}, 'Hannah catches Roman reflexive watch-glance and logs it as a rehearsed false time-constraint', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "She slides the cocktail napkin an inch closer to her purse, covering the ink.",
        "",
        "HANNAH",
        f"That's two points for habit, zero for spontaneity. I'm writing a Strip nightlife piece for a west coast magazine, mostly poker rooms and late-hour hustlers, so consider this free research. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'emotional': 'alert_testing -> cooled_clinical', 'cognitive_beliefs': 'confirms_roman_carries_automatic_stage_reflexes'}, 'Watch-glance drops Hannah warmth two notches under trg_hannah_tell_tracker')}",
        "",
        "She taps a manicured fingernail against the walnut bar, pointing directly at Roman's heavy silver band.",
        "",
        "HANNAH",
        f"Here's my curiosity, though. You walked down here acting like you threw the costume in the trash, yet you're still wearing a chunk of hammered silver the size of a hotel key fob on your left hand so strangers ask where you got it. If you aren't running a routine right now, why are you still dressed for the stage? {sc('W', 'object', 'obj_napkin_notes', 25, {'spatial_location': 'under_hannah_left_wrist', 'functional_or_digital_state': 'contains_watch_glance_entry'}, 'Hannah secures her notes while challenging Roman silver ring anchor')}",
    ])
    b2 = {
        "turn_metadata": {
            "beat_id": 2,
            "scene_title": "No Costumes at the Bar",
            "location_id": "loc_lounge_bar",
            "in_world_timestamp": "2026-10-23T22:36:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026 | 10:36 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "4 minutes",
            "calendar_check": "Advances +4m monotonically from 22:32:00Z to 22:36:00Z; Roman moved from terrace to lounge bar.",
            "why_cut_here": "Cuts the moment Hannah catches Roman's unconscious watch-glance, triggers trg_hannah_tell_tracker, and challenges the peacocking silver ring directly.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants to expose the rehearsed machinery beneath Roman's directness; Roman wants to earn a genuine exchange without canned leverage.",
                    "what_if_they_fail": "If Roman rationalizes or runs a smooth deflection, Hannah locks him in as a hollow fraud and walks with her notes.",
                    "why_now": "Roman's reflexive watch-glance just tripped her micro-routine detector forty seconds into the conversation.",
                },
                "value_charge_flip": "warmth: curious -> clinically chilled",
                "active_opposition_and_clock": "Hannah's investigative skepticism (trg_hannah_tell_tracker) plus Tarek watching from the terrace above.",
                "someone_behaves_badly": "Hannah refuses Roman's hospitality sharply via Marco and publicly calls out his watch-glance as a cheap parlor trick.",
            },
            "core_problem": "IS: Even when trying to drop routines, Roman's body executes ingrained stage habits like the watch-glance and peacocking ring. SHOULD: Hannah insists authenticity cannot coexist with stage props.",
            "pressure_and_dilemma": "Roman cannot defend the ring without sounding like a salesman, nor walk away without losing both Tarek's wager and Saturday's debrief.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Fires on Roman's involuntary watch-glance; warmth drops two notches and she logs the false time-constraint tell while maintaining her nightlife-piece cover.",
                },
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek observes from the terrace rail above, poised to spin any visible frostiness from Hannah as proof Roman lost his edge.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman Halek runs the $4,000 Velvet Workshop", "Roman admitted Dennis is his student", "Roman glanced at his watch forty seconds in", "Roman is known by name to bartender Marco and linked to Valeria's VIP booth"],
                    "falsely_believes": ["Roman's watch-glance was a calculated false time-constraint rather than an anxious check on Valeria's midnight clock"],
                    "hides": ["Her magazine piece is an investigative expose on the loneliness-coaching industry, not a casual nightlife column", "She already read leaked transcripts of his syllabus"],
                    "must_not_know": ["Tarek copied Roman's alumni client list", "Roman and Tarek wagered Saturday's debrief on this exact conversation"],
                    "nested_tom": ["Hannah believes Roman thinks his 'meta-honest' opener will disarm her like an amateur."],
                },
                "npc_tarek": {
                    "knows": ["Roman sat beside Hannah and ordered two ryes", "Hannah pushed her napkin aside and leaned back"],
                    "falsely_believes": ["Hannah is just a sharp bar tourist rejecting Roman's soft approach"],
                    "hides": ["Stolen alumni client thumb drive in his right pocket"],
                    "must_not_know": ["Hannah is a journalist", "Hannah knows about the Velvet handbook"],
                    "nested_tom": ["Tarek believes Dennis thinks Roman is stalling at the bar."],
                },
            },
            "cause_and_effect": "Beat 1 wager -> Because Roman approaches Hannah directly without a script, she tests him for hidden meta-routines and catches an ingrained watch-glance -> Her warmth chills and she challenges the silver ring as proof he is still performing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Be immediately charmed by Roman's candor and blurt out that she is writing an expose about him.",
                    "original_chosen_reaction": "Keep her poker cover intact, decline his tab through the bartender, penalize the watch-glance tell, and zero in on the silver ring.",
                    "new_light_reframe": "Establishes Hannah as Roman's intellectual equal who treats social engineering like a rigged card game.",
                    "voice_fingerprint_check": "Poker-table syntax, brisk editorial precision, clipped ironic phrasing ('defusing luggage', 'two points for habit').",
                },
                {
                    "character_id": "npc_marco",
                    "obvious_cliche_reaction": "Deliver wise bartender philosophy about love.",
                    "original_chosen_reaction": "Ask one pragmatic billing question about Valeria's booth slip and get out of the line of fire.",
                    "new_light_reframe": "Accidentally exposes Roman's VIP entanglement with Valeria in front of Hannah.",
                    "voice_fingerprint_check": "Short Vegas service shorthand.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Years of floor-habit muscle memory triggered a brief watch-glance without deliberate intent.",
                    "whole_life_pressure": "Valeria's midnight tab deadline; three paying students watching his back from the mezzanine.",
                    "sensory_perceptions": {
                        "sight": "Hannah's dark nail tapping the walnut rail; felt-tip ink bleeding faintly through the folded cocktail napkin; amber rye catching bar light.",
                        "hearing": "Marco's stainless shaker clinking down the bar; Hannah's crisp, unhurried cadence.",
                        "touch_and_kinesthetics": "Heavy silver ring feeling suddenly loud against his left finger; cool wood under his forearm.",
                        "smell": "Rye spice, fresh lemon oil, faint lavender from Hannah's coat.",
                        "taste": "Unopened burn of rye on the air.",
                    },
                    "triggered_memories": ["Buying the hammered silver ring at a Santa Fe pawn shop five years ago specifically because a test group asked about it six times in one night."],
                    "emotions": {
                        "surface_emotion": "steady_unflustered_attention",
                        "hidden_underlying_emotion": "sharp_sting_of_being_caught_in_his_own_reflex",
                    },
                    "needs": ["Break out of the meta-routine trap without lying", "Decide whether to sacrifice the costume prop right now"],
                    "intentions": "Awaiting player response to Hannah's challenge over the silver ring.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker actively penalizing any familiar workshop cadence; competitive poker pride refusing to be played.",
                    "whole_life_pressure": "Hotel Wi-Fi dropped her draft sync earlier; needs concrete quotes before her 1 AM editor check-in in New York time.",
                    "sensory_perceptions": {
                        "sight": "Roman's cuff sliding over a brushed steel watch face; the oversized hammered silver ring; two untouched neat ryes.",
                        "hearing": "Marco mentioning Valeria's booth slip; the low hum of the lounge band warming up.",
                        "touch_and_kinesthetics": "Cool bar edge against her wrist; smooth felt pen capped under her palm.",
                        "smell": "Sharp rye whiskey and warm cedar cologne.",
                        "taste": "Flat lemon seltzer.",
                    },
                    "triggered_memories": ["Interviewing a charismatic crypto founder in Austin who tried the exact same 'I'm tired of my own hype' routine five minutes before begging off the record."],
                    "emotions": {
                        "surface_emotion": "cooled_clinical_amusement",
                        "hidden_underlying_emotion": "grudging_fascination_with_his_composure",
                    },
                    "needs": ["Keep her journalistic cover intact while forcing Roman off-script", "See whether anything real sits under the silver ring"],
                    "intentions": "Corner him on the contradiction between his honest pitch and his peacocking prop.",
                    "internal_monologue": "He dropped the angle lean, I'll give him that, and he didn't flinch when I threw page forty-two at him. Still caught the wrist check at forty seconds flat, though. Take off the magician's ring, Halek, or admit you're just selling a fancier ticket.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "trg_status_mirror humming as he reads Hannah's cool body language from twenty feet above.",
                    "whole_life_pressure": "Phone buzzing once in his jacket with a text from Dante Morales asking about Monday's venue deposit.",
                    "sensory_perceptions": {
                        "sight": "Hannah shifting back on her stool; Roman's untouched drink.",
                        "hearing": "Student Gavin asking nervous questions about eye contact.",
                        "touch_and_kinesthetics": "Cold high-top marble under his palm.",
                        "smell": "Sweet rum mixer from Gavin's glass.",
                        "taste": "Bitter espresso residue.",
                    },
                    "triggered_memories": ["Closing his first $12,000 private coaching package in Scottsdale after the head coach froze on a live approach."],
                    "emotions": {
                        "surface_emotion": "confident_mentorship",
                        "hidden_underlying_emotion": "impatient_greed",
                    },
                    "needs": ["Consolidate Gavin and Dennis under his wing while Roman is tied up at the bar"],
                    "intentions": "Seed quiet doubt about Roman's focus and offer Gavin an 'advanced' off-book drill.",
                    "internal_monologue": "Look at her shoulders, turned thirty degrees away already. Give it three more minutes and Dennis will be begging me to take over tomorrow morning.",
                    "offscreen_activity": "Pulls Gavin and Dennis to the terrace high-top, quietly remarking that Roman hasn't closed a cold set in six months, and texts Dante Morales 'Hold the suite for Sunday.'",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Caught between humiliation and stubborn curiosity about whether Roman's honesty actually lands.",
                    "whole_life_pressure": "Flight back to San Jose leaves Sunday at 7 PM; bank app still open in his background tabs.",
                    "sensory_perceptions": {
                        "sight": "Roman sitting calmly beside the woman who just flattened him.",
                        "hearing": "Tarek murmuring sales jargon to Gavin.",
                        "touch_and_kinesthetics": "Phone warming his left pocket.",
                        "smell": "Stale casino smoke drifting from the pit.",
                        "taste": "Dry mouth after finishing his soda.",
                    },
                    "triggered_memories": ["Watching his college roommate talk effortlessly to a waitress without a single clever line."],
                    "emotions": {
                        "surface_emotion": "quiet_sullen_watchfulness",
                        "hidden_underlying_emotion": "desperate_hope_roman_proves_tarek_wrong",
                    },
                    "needs": ["Know if genuine conversation is actually possible for a guy like him"],
                    "intentions": "Watch Roman's body language at the bar instead of blindly swallowing Tarek's pitch.",
                    "internal_monologue": "Tarek is already working Gavin like a used-car lot. Roman didn't puff his chest or do the lean, and she hasn't walked away yet.",
                    "offscreen_activity": "Ignores Tarek's drill card and keeps his eyes fixed on the bar below while thumbing his phone screen off.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Wary instinct triggered by watching Roman spend solo minutes with an unfamiliar woman carrying a notebook.",
                    "whole_life_pressure": "Two high-rollers in Booth Two complaining about slow bottle service.",
                    "sensory_perceptions": {
                        "sight": "Roman and Hannah leaning into an intense bar exchange.",
                        "hearing": "House DJ shifting into a slower mid-tempo track.",
                        "touch_and_kinesthetics": "Tight silk waistband pinching as she steps out of the booth.",
                        "smell": "Vanilla vodka and candle wax.",
                        "taste": "Mint lozenge.",
                    },
                    "triggered_memories": ["Last spring when a local blogger snuck into her VIP room and got two hosts suspended."],
                    "emotions": {
                        "surface_emotion": "velvet_professional_poise",
                        "hidden_underlying_emotion": "sharp_curiosity_and_territorial_unease",
                    },
                    "needs": ["Get Roman alone for ninety seconds to warn him about Tarek's 8 PM valet meeting", "Size up the brunette at the bar"],
                    "intentions": "Walk over to the lounge bar and interrupt cleanly.",
                    "internal_monologue": "Marco said she refused the booth tab and kept a pen out. Either Roman found a real problem or he's about to step into one while Tarek empties his pockets.",
                    "offscreen_activity": "Hands her booth clipboard to a junior host and crosses the lounge floor toward Roman and Hannah.",
                },
            ],
        },
        "screenplay_beat": {"script": s2},
        "player_handoff": {
            "active_dilemma": "Hannah caught your reflexive watch-glance, logged it under her micro-routine radar, and challenged your silver ring as proof you are still onstage.",
            "prompt": "How do you answer her challenge and shift the dynamic without falling back on a rehearsed angle?",
        },
    }
    beats.append((p2, b2))

    # =========================================================================
    # BEAT 3: Progressive Complication — The Silver Ring Wager (PLANTS TRIGGER #1)
    # =========================================================================
    p3 = (
        "I twist the heavy silver ring off my left hand, set it flat on top of her cocktail napkin between us, "
        "and establish an explicit truth toggle: if I ever touch the ring, I am allowed to run a stage technique; "
        "while it stays in her custody, neither of us hides behind a practiced angle. I look her in the eye and say: "
        "\"Keep the prop. You want to know why I watched the clock? Because I've got three lonely men upstairs paying "
        "four grand apiece to learn how to sound like me, and half the time I can't stand the sound of my own voice by midnight. "
        "Now tell me what you're really taking notes for.\""
    )
    s3 = "\n".join([
        "INT. LOUNGE BAR - NIGHT",
        "",
        "The hammered silver band lands on the cocktail napkin with a dull metallic clink.",
        "",
        "ROMAN",
        f"Keep the prop. You want to know why I watched the clock? Because I've got three lonely men upstairs paying four grand apiece to learn how to sound like me, and half the time I can't stand the sound of my own voice by midnight. Now tell me what you're really taking notes for. {sc('W', 'object', 'obj_silver_ring', 50, {'ownership_possession': 'roman_left_hand -> npc_hannah_custody', 'spatial_location': 'on_hannah_cocktail_napkin'}, 'Roman surrenders his peacocking silver ring as a live truth toggle')}",
        "",
        "Hannah stares down at the ring. Slowly, she lifts it between thumb and forefinger, testing its weight like a clay casino chip.",
        "",
        "HANNAH",
        f"That's a clever leash, Roman. Hand the skeptic the toggle switch so she starts policing her own honesty right alongside yours. {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 75, {'name': 'The Silver Ring Tell-Inversion Anchor', 'targets': ['npc_hannah', 'npc_valeria'], 'condition': 'While Hannah holds or watches the flat silver ring, Roman is barred from stage techniques and she reciprocates by auditing both his tells and her own candor; if Roman touches the ring, stage craft resumes; third-party interruptions snap her back to reporter distance.', 'exceptions': ['Fails immediately if Roman touches the ring to dodge a direct business or money question', 'Third-party venue interruptions suspend warmth until privacy returns'], 'hard_invariants': ['Hannah retains complete editorial autonomy and will burn the story if she catches him faking vulnerability'], 'intensity_driver': 'Deepens each time Roman risks unscripted loss without reclaiming the ring', 'cooldown_or_timer_hours': 6.0, 'activation_status': 'active'}, 'Roman establishes the silver ring as a mutual truth-tell toggle, engaging Hannah poker instinct', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
        "",
        "Still, the tight ridge between her brows eases. She tucks the felt-tip pen completely inside her coat pocket.",
        "",
        "HANNAH",
        f"Fair trade, though. You didn't spin the watch check into a compliment, and you didn't flatter me to change the subject. So here's the unvarnished version: I write long pieces about what people buy in this town when they're tired of being invisible. Poker players buy math. Your guys buy a louder jacket and a script. And I wanted to see whether the man selling the armor actually lives inside it. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 50, {'activation_status': 'firing -> suppressed', 'intensity_level': 'disarmed_temporarily_by_uncalculated_disclosure'}, 'Roman uncalculated self-disclosure triggers scope exception disarming trg_hannah_tell_tracker', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "She sets the silver ring flat beside her glass, leaning two inches closer over the walnut.",
        "",
        "HANNAH",
        f"Tell me honestly, ring flat on the wood: when was the last time you sat across from a woman without quietly scoring yourself out of ten? {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'cooled_clinical -> candid_magnetized', 'social_relational': 'lowers_guard_tests_genuine_intimacy'}, 'Unscripted honesty plus silver ring wager shifts Hannah from reporter distance to live curiosity')}",
        "",
        "A shimmer of emerald silk cuts between the barstools. VALERIA (26) rests one manicured hand on the brass rail beside Roman's elbow, smiling brightly down at Hannah.",
        "",
        "VALERIA",
        f"My favorite illusionist. Still turning tables in ninety seconds like the Rio weekend, or are we doing the reformed monk act tonight? {sc('W', 'person_or_agent', 'npc_valeria', 25, {'location': 'lounge_bar', 'emotional': 'calculating_warm -> territorial_testing'}, 'Valeria interrupts the bar exchange to probe Hannah and flag Roman')}",
        "",
        "Hannah's posture straightens an inch. Her fingers close cleanly over the silver ring on the napkin.",
        "",
        "HANNAH",
        f"The Rio weekend. That sounds like a chapter I missed. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 50, {'activation_status': 'suppressed -> active', 'intensity_level': 're_escalated_by_valeria_reputation_hint'}, 'Valeria hints at Roman Rio past, triggering trg_hannah_tell_tracker intensity driver and trg_silver_ring_anchor interruption exception', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "VALERIA",
        "Oh, nothing printed in polite company. Roman, darling, I need ninety seconds at the booth rail before midnight. Your junior partner made an interesting friend near the valet elevator at eight, and I'd hate to charge the wrong tab.",
        "",
        "Hannah slips off the leather stool, holding Roman's silver ring pinched visibly between two fingers.",
        "",
        "HANNAH",
        f"Go handle your booth tab, maestro. Looks like your evening has more moving parts than your brochure. {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'candid_magnetized -> wary_magnetized', 'cognitive_beliefs': 'links_valeria_to_roman_old_reputation_and_notes_partner_friction'}, 'Valeria interruption cools Hannah while sharpening her investigative curiosity')}",
    ])
    b3 = {
        "turn_metadata": {
            "beat_id": 3,
            "scene_title": "The Silver Ring Wager",
            "location_id": "loc_lounge_bar",
            "in_world_timestamp": "2026-10-23T22:41:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026 | 10:41 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "5 minutes",
            "calendar_check": "Advances +5m monotonically from 22:36:00Z to 22:41:00Z; bar location maintained.",
            "why_cut_here": "Plants trg_silver_ring_anchor, earns a genuine unscripted breakthrough with Hannah, then slams Valeria into the frame right at the peak so two triggers collide and Roman must choose how to leave Hannah holding his ring.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants unscripted truth from Hannah; Valeria wants Roman pulled back into booth politics to hear about Tarek; Hannah wants to know who Roman really is.",
                    "what_if_they_fail": "If Roman chases Valeria smoothly without addressing the ring or Hannah, Hannah files him under 'polished operator' permanently.",
                    "why_now": "Valeria dropped the Rio reputation hint AND mentioned Tarek's 8 PM valet meeting in the same breath.",
                },
                "value_charge_flip": "intimacy: rising real warmth -> interrupted by past reputation",
                "active_opposition_and_clock": "Valeria's VIP turf politics + Tarek's covert valet deal + trg_hannah_tell_tracker re-arming.",
                "someone_behaves_badly": "Valeria deliberately needles Hannah with the 'reformed monk' / Rio remark to test whether Roman is working a mark or losing focus.",
            },
            "core_problem": "IS: Genuine connection finally crackles when Roman drops his prop, but his past reputation and partner's betrayal crash the bar immediately. SHOULD: Roman wants an unscripted room free of old Vegas ghosts.",
            "pressure_and_dilemma": "Stay at the bar and miss Valeria's intel on Tarek's betrayal, OR walk to the booth while Hannah watches with his ring in her palm.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "firing",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "First disarmed by Roman's uncalculated confession (honoring scope exception), then re-armed instantly when Valeria invokes Roman's 2024 Rio reputation (intensity driver).",
                },
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "From the terrace above, Tarek witnesses Roman handing over his signature ring and getting interrupted by Valeria.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Newly planted trigger activates immediately: Hannah takes custody of the ring, reciprocates with deeper honesty, then snaps back to clinical guard on Valeria's third-party interruption.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman admitted he sometimes hates the sound of his own voice coaching lonely men", "Roman surrendered his silver ring as an honesty toggle", "Valeria calls Roman 'my favorite illusionist' and referenced a 'Rio weekend'", "Roman's partner met someone suspicious at the valet elevator at 8 PM"],
                    "falsely_believes": ["Valeria might be a deliberate wing-plant testing her jealousy"],
                    "hides": ["Her piece is an investigative magazine expose, not a light lifestyle profile"],
                    "must_not_know": ["Tarek stole Roman's alumni client list onto a thumb drive"],
                    "nested_tom": ["Hannah believes Roman thinks she hasn't noticed the tension between him and Valeria."],
                },
                "npc_valeria": {
                    "knows": ["Tarek met promoter Dante Morales near the valet elevator at 8 PM with a matte-black USB", "Roman handed his silver ring to a sharp woman taking notes at the bar"],
                    "falsely_believes": ["Hannah is either a high-stakes personal crush or a local blogger"],
                    "hides": ["She wants Roman's November cohort locked exclusively into her VIP room in exchange for her loyalty"],
                    "must_not_know": ["Hannah is an investigative journalist writing for a national monthly"],
                    "nested_tom": ["Valeria believes Roman thinks she only came over to collect the booth tab."],
                },
                "npc_tarek": {
                    "knows": ["Roman took off his silver ring and gave it to the brunette", "Valeria just walked over and pulled Roman's attention"],
                    "falsely_believes": ["Roman bombed the close and Valeria bailed him out"],
                    "hides": ["Stolen alumni client thumb drive and active deal with Dante Morales"],
                    "must_not_know": ["Valeria saw him at the valet elevator at 8 PM", "Hannah is a journalist"],
                    "nested_tom": ["Tarek believes Roman thinks he is safely upstairs coaching Dennis."],
                },
            },
            "cause_and_effect": "Beat 2 challenge on the silver ring -> Because Roman surrenders the ring and offers real self-disclosure, trg_silver_ring_anchor plants and Hannah drops her guard -> Valeria interrupts with the Rio jab and Tarek valet warning, colliding with trg_hannah_tell_tracker and forcing Roman to manage both fronts at once.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Melt completely over his vulnerability and invite him straight up to her hotel room.",
                    "original_chosen_reaction": "Call out the cleverness of the ring-toggle explicitly, match his honesty with a pointed personal question, then step off the stool keeping his ring when Valeria crashes the frame.",
                    "new_light_reframe": "Shows her intact intellect enjoying the wager while holding physical collateral.",
                    "voice_fingerprint_check": "Card-player realism, unsentimental warmth, crisp pivot on 'moving parts than your brochure.'",
                },
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Whisper the warning about Tarek dramatically behind Roman's hand like a spy movie.",
                    "original_chosen_reaction": "Test Hannah with a glossy Rio anecdote first, then slide the valet-elevator bomb inside a casual remark about billing tabs.",
                    "new_light_reframe": "Reveals Valeria operates on Vegas transactional instinct—testing leverage before giving intel.",
                    "voice_fingerprint_check": "VIP-host cadence ('darling', 'booth tab', effortless velvet barbed-wire).",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Rare jolt of genuine relief when the silver band left his finger, instantly jarred by Valeria's warning about Tarek.",
                    "whole_life_pressure": "Three students upstairs and a partner apparently taking secret valet meetings.",
                    "sensory_perceptions": {
                        "sight": "Silver ring pinched between Hannah's fingers; emerald shimmer of Valeria's dress; pale strip of untanned skin on his own left finger.",
                        "hearing": "Valeria's purring Rio jab; Hannah's barstool legs scraping the hardwood.",
                        "touch_and_kinesthetics": "Strange lightness on his left hand without the ring.",
                        "smell": "Rose perfume overpowering lemon peel and rye.",
                        "taste": "Dry air from the lounge vents.",
                    },
                    "triggered_memories": ["The morning after the 2024 Rio workshop, sitting alone in a hotel robe wondering why forty applause lines left the room feeling completely hollow."],
                    "emotions": {
                        "surface_emotion": "composed_focused_tension",
                        "hidden_underlying_emotion": "unexpected_reluctance_to_let_hannah_walk_away",
                    },
                    "needs": ["Keep the thread alive with Hannah without reclaiming the ring", "Extract exact facts from Valeria about Tarek's 8 PM meeting"],
                    "intentions": "Awaiting player move to split the exit cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_silver_ring_anchor pulling her toward genuine fascination with the real man beneath the act, colliding with trg_hannah_tell_tracker's sudden alarm over Valeria.",
                    "whole_life_pressure": "Needs to transcribe that exact quote about 'can't stand the sound of my own voice by midnight' before memory blurs it.",
                    "sensory_perceptions": {
                        "sight": "Pale untanned band on Roman's left finger; Valeria's territorial hand on the brass rail.",
                        "hearing": "The word 'Rio' and 'valet elevator at eight.'",
                        "touch_and_kinesthetics": "Warm metal of Roman's silver ring still holding his body heat in her palm.",
                        "smell": "Heavy rose perfume colliding with rye whiskey.",
                        "taste": "Trace of bitter lemon.",
                    },
                    "triggered_memories": ["Watching a veteran poker pro admit over 3 AM diner pancakes that he hadn't felt joy winning a pot since 2018."],
                    "emotions": {
                        "surface_emotion": "wary_poised_wit",
                        "hidden_underlying_emotion": "surprised_electric_pull_toward_his_honesty",
                    },
                    "needs": ["Keep editorial distance intact", "Decide whether to return the ring tonight or use it to see him again tomorrow"],
                    "intentions": "Test whether Roman tries to grab the ring back or lets her walk with it.",
                    "internal_monologue": "He actually took it off. And that line about hating his own voice by midnight didn't sound rehearsed—it sounded bruised. Now velvet-dress shows up talking about Rio and a shady partner at the valet. Hold the ring, Hannah, and see which version of him chases which door.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Competitive reflex around any woman who holds Roman's genuine attention, tempered by hard business pragmatism.",
                    "whole_life_pressure": "VIP manager eyeing her from across the pit; needs Roman's November dates signed before corporate reallocates her booths.",
                    "sensory_perceptions": {
                        "sight": "Roman's signature silver ring in a stranger's fingers; the brunette's unblinking composure.",
                        "hearing": "Hannah's cool remark about 'a chapter I missed.'",
                        "touch_and_kinesthetics": "Cool brass bar rail under her palm; pinch of heels on marble tile.",
                        "smell": "Rye whiskey and clean cotton.",
                        "taste": "Spearmint.",
                    },
                    "triggered_memories": ["Roman turning down her offer to split a nightclub consultancy in 2024 because he hated splitting control."],
                    "emotions": {
                        "surface_emotion": "amused_territorial_charm",
                        "hidden_underlying_emotion": "genuine_alarm_that_tarek_is_undercutting_their_room",
                    },
                    "needs": ["Get Roman back to the VIP booth out of earshot", "Trade her valet intel for November booth exclusivity"],
                    "intentions": "Draw Roman away from the bar before he forgets his partner is robbing him.",
                    "internal_monologue": "He handed her the ring. Roman never hands anyone the ring. Either she's very good or he's slipping at the worst possible week—because Tarek was smiling way too wide next to Dante Morales at eight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "trg_status_mirror feeding vindication as he watches Hannah step off her stool from the terrace.",
                    "whole_life_pressure": "Dante Morales texted back asking for a sample alumni contact batch tonight to verify the list.",
                    "sensory_perceptions": {
                        "sight": "Hannah standing up from the bar while Valeria steps beside Roman.",
                        "hearing": "Blackjack dealer calling twenty-one below.",
                        "touch_and_kinesthetics": "Thumb brushing the USB ring inside his pocket.",
                        "smell": "Spilled gin on the high-top.",
                        "taste": "Flat peppermint.",
                    },
                    "triggered_memories": ["Being treated like Roman's coffee boy during their first Scottsdale seminar three years ago."],
                    "emotions": {
                        "surface_emotion": "smug_control",
                        "hidden_underlying_emotion": "simmering_resentment",
                    },
                    "needs": ["Get Dennis and Gavin back to the penthouse convinced Roman lost the wager"],
                    "intentions": "Wrap the floor session early and plant the seed for tomorrow morning's takeover.",
                    "internal_monologue": "Ring's gone, she's walking, no phone in her hand. Dinner's mine and tomorrow's podium is mine. Time to walk Dennis to the elevator before he changes his mind.",
                    "offscreen_activity": "Taps Dennis's shoulder on the terrace, points down at Hannah stepping away from the bar without exchanging numbers, and steers both students toward the lobby escalators.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Disappointment fighting stubborn doubt as Tarek narrates the scene below.",
                    "whole_life_pressure": "Exhausted from traveling; credit-card alert popped up earlier reminding him of the $4,000 charge.",
                    "sensory_perceptions": {
                        "sight": "Hannah walking away holding something shiny; Valeria leaning in close to Roman.",
                        "hearing": "Tarek saying 'See? No script, no number.'",
                        "touch_and_kinesthetics": "Blister stinging inside his right dress shoe.",
                        "smell": "Escalator grease and casino air freshener.",
                        "taste": "Bitter fatigue.",
                    },
                    "triggered_memories": ["Paying $900 for an online resume course that turned out to be three recycled PDFs."],
                    "emotions": {
                        "surface_emotion": "quiet_exhaustion",
                        "hidden_underlying_emotion": "quiet_anger_at_feeling_played",
                    },
                    "needs": ["Sleep and decide by morning whether to demand a refund"],
                    "intentions": "Head back to his hotel room and review his workshop receipt.",
                    "internal_monologue": "She walked off with his ring and no phone number, and Tarek is practically celebrating. Maybe both of them are just better at talking than living.",
                    "offscreen_activity": "Follows Tarek and Gavin down the mezzanine escalator, opening his banking app in the elevator to inspect the Velvet Workshop transaction receipt.",
                },
            ],
        },
        "screenplay_beat": {"script": s3},
        "player_handoff": {
            "active_dilemma": "Hannah is stepping away with your silver ring while Valeria waits to reveal who Tarek met at the valet elevator at eight.",
            "prompt": "What do you say to Hannah before walking over to Valeria's VIP booth?",
        },
    }
    beats.append((p3, b3))

    # =========================================================================
    # BEAT 4: Pinch Point — What Tarek Took (VIP Booth Alcove)
    # =========================================================================
    p4 = (
        "I don't reach for the silver ring. I tell Hannah quietly: \"Hold it until tomorrow. You'll know if I come collect it "
        "for the metal or the company.\" Then I walk with Valeria to the edge of the VIP booth, angling my shoulder toward "
        "the terrace stairs in case anyone is still watching, and press her straight: \"You didn't come down from the booth "
        "just to sabotage my bar seat. Who was Tarek talking to near the valet elevator at eight, and what did he promise them?\""
    )
    s4 = "\n".join([
        "INT. VIP BOOTH ALCOVE - NIGHT",
        "",
        "Crimson velvet banquettes hug the dark corner behind a velvet rope. Roman's words hang between them as Hannah's silhouette moves slowly toward the lobby archway, silver ring slipping onto her thumb.",
        "",
        "ROMAN",
        f"Hold it until tomorrow. You'll know if I come collect it for the metal or the company. {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 25, {'activation_status': 'active -> firing', 'intensity_level': 'delayed_return_hook_armed'}, 'Roman leaves the ring in Hannah custody overnight, deepening the mutual curiosity loop', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
        "",
        "Seconds later inside the VIP alcove, Roman angles his back toward the mezzanine stairs.",
        "",
        "ROMAN",
        f"You didn't come down from the booth just to sabotage my bar seat. Who was Tarek talking to near the valet elevator at eight, and what did he promise them? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vip_booth'}, 'Roman shifts to VIP booth alcove to extract valet intel from Valeria')}",
        "",
        "Valeria laughs once, sliding a leather check presenter across the black marble table.",
        "",
        "VALERIA",
        "Relax, Roman. I only poked your brunette to see if you were working a weekend mark or actually catching feelings on company time. Giving away the Santa Fe ring answered that pretty fast.",
        "",
        "She pours two fingers of sparkling water, glances past the velvet rope to make sure the aisle is clear, then drops her voice.",
        "",
        "VALERIA",
        f"Dante Morales. Remember him? The Scottsdale promoter you cut loose last winter for stuffing undercover club girls into your afterparties. At eight-ten tonight, Tarek met Dante by the service elevator behind valet. Handshake took ten seconds, and Tarek had a matte-black thumb drive clipped to his key ring. He never brings drives to floor nights. {sc('M', 'person_or_agent', 'pc_roman', 50, {'knowledge_gained': 'tarek_met_dante_morales_at_valet_with_matte_black_usb'}, 'Valeria reveals Tarek secret meeting with Dante Morales and the thumb drive')}",
        "",
        "Valeria taps the frosted rim of her glass.",
        "",
        "VALERIA",
        f"Also, your engineer kid with the bad posture just rode the escalator down looking ready to call Visa fraud protection. Tarek spent the whole walk talking into his ear like a bereavement counselor. {sc('W', 'object', 'obj_client_usb', 25, {'spatial_location': 'tarek_key_ring_pocket', 'functional_or_digital_state': 'suspected_stolen_alumni_export'}, 'Matte-black USB drive enters Roman active awareness')}",
        "",
        "Across the main lounge aisle, Hannah pauses near the marble column by the lobby doors. She sees Roman and Valeria leaning close inside the crimson booth, turns the silver ring once on her thumb, and steps out into the taxi portico.",
        "",
        "VALERIA",
        f"Here's my price for telling you before Monday, Roman. You sign your November and December cohorts exclusively to my lounge rooms, and I make sure Dante Morales and Tarek never get a comped table inside this casino. Otherwise, I'm a host, not a priest. Whoever brings the four-thousand-dollar tabs gets the velvet rope. {sc('M', 'person_or_agent', 'npc_valeria', 50, {'emotional': 'territorial_testing -> transactional_ally_provisional', 'social_relational': 'offers_exclusivity_pact_against_tarek'}, 'Valeria ties her loyalty to November-December VIP exclusivity')}",
        "",
        "She holds up a heavy gold pen over the venue booking slip.",
        "",
        "VALERIA",
        f"Oh, and one free warning about your ring-keeper? She wasn't drinking, she refused a comped tab, and she looked straight past the velvet rope like she was counting exits. Make sure you know whose story you're standing in before tomorrow morning. {sc('M', 'person_or_agent', 'npc_hannah', 25, {'location': 'lobby_taxi_portico', 'emotional': 'wary_magnetized -> investigative_alert'}, 'Hannah witnesses Roman conferring privately with Valeria in the VIP booth before departing')}",
    ])
    b4 = {
        "turn_metadata": {
            "beat_id": 4,
            "scene_title": "What Tarek Took",
            "location_id": "loc_vip_booth",
            "in_world_timestamp": "2026-10-23T22:48:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026 | 10:48 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances +7m monotonically from 22:41:00Z to 22:48:00Z; spatial shift from lounge bar to VIP booth alcove.",
            "why_cut_here": "Delivers the concrete betrayal intel (Dante Morales + matte-black thumb drive + Dennis refund risk), locks Valeria's exclusivity price, and lets Hannah witness the VIP huddle as she leaves with Roman's ring.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Tarek's betrayal facts from Valeria; Valeria wants Roman's November-December VIP booking exclusivity.",
                    "what_if_they_fail": "If Roman ignores Valeria's warning or stalls, Tarek and Dante poach both his alumni list and his Strip venue access.",
                    "why_now": "Tarek already met Dante at 8:10 PM and Dennis is on the brink of demanding a chargeback tonight.",
                },
                "value_charge_flip": "control: threatened -> actively sabotaged from inside",
                "active_opposition_and_clock": "Tarek's stolen client list + Dante Morales + Dennis's looming refund + Hannah watching from the lobby column.",
                "someone_behaves_badly": "Valeria openly admits she poked Hannah just to test Roman and refuses loyalty unless paid in venue exclusivity.",
            },
            "core_problem": "IS: Tarek is actively preparing to steal the business using Dante Morales while Dennis loses faith. SHOULD: Roman wants to reform the workshop without losing his livelihood or turning Hannah into collateral.",
            "pressure_and_dilemma": "Protect the business using ruthless transactional politics (confirming everything Hannah suspects about him), OR bet on unscripted honesty tomorrow morning and risk a full mutiny.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's escalator whisper-campaign has pushed Dennis to the edge of a chargeback after Roman's unscripted approach appeared to fail.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah logs Roman's immediate pivot into the VIP booth with Valeria as potential proof of backroom operator habits.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Roman's refusal to reclaim the ring keeps the psychological tether alive overnight; Hannah slides it onto her thumb as she departs.",
                },
            ],
            "who_knows_what": {
                "npc_valeria": {
                    "knows": ["Tarek met Dante Morales at 8:10 PM with a matte-black thumb drive", "Dennis looked ready to dispute his charge", "Roman left his silver ring with the brunette"],
                    "falsely_believes": ["The brunette is probably a local lifestyle blogger or rival scout"],
                    "hides": ["Dante Morales already texted her assistant earlier asking about Sunday booth availability"],
                    "must_not_know": ["Hannah writes for Pacific Monthly", "The exact contents of Tarek's thumb drive"],
                    "nested_tom": ["Valeria believes Roman thinks she is offering friendship when she is actually hedging her Q4 booth numbers."],
                },
                "npc_hannah": {
                    "knows": ["Roman let her keep the silver ring overnight", "Roman immediately retreated into a private VIP huddle with Valeria"],
                    "falsely_believes": ["Valeria may be Roman's business partner rather than Tarek"],
                    "hides": ["She plans to pull Nevada Secretary of State LLC filings tomorrow morning"],
                    "must_not_know": ["Tarek stole the alumni thumb drive or met Dante Morales"],
                    "nested_tom": ["Hannah believes Roman thinks leaving the ring guarantees she will reach out first."],
                },
                "npc_tarek": {
                    "knows": ["Dennis is furious about the $4,000 fee", "Gavin is eager for harder scripted drills"],
                    "falsely_believes": ["Nobody noticed his ten-second valet handoff with Dante Morales"],
                    "hides": ["He copied the master alumni CSV onto the matte-black USB drive"],
                    "must_not_know": ["Valeria saw him at the valet elevator and just told Roman", "Hannah is a journalist"],
                    "nested_tom": ["Tarek believes Roman is still nursing his ego at the bar or booth."],
                },
            },
            "cause_and_effect": "Beat 3 Valeria interruption -> Because Roman lets Hannah keep the ring and presses Valeria directly, Valeria reveals Tarek's valet meeting with Dante Morales and demands VIP exclusivity -> Roman now knows his alumni database is in danger before Saturday's debrief.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Dramatically swear undying loyalty to Roman out of old romantic affection.",
                    "original_chosen_reaction": "Deliver sharp, verified venue intel and immediately put a gold pen on top of a Q4 exclusivity contract.",
                    "new_light_reframe": "Reinforces Vegas's central theme: transactional currency feels clean until you need real trust.",
                    "voice_fingerprint_check": "Hostess pragmatism ('I'm a host, not a priest', 'comped table', 'counting exits').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Cold tactical reflex snapping back online at the name Dante Morales, wrestling against the quieter pull of Hannah walking out with his ring.",
                    "whole_life_pressure": "Tomorrow's 10 AM debrief at the penthouse; six years of client trust stored on one shared CRM drive.",
                    "sensory_perceptions": {
                        "sight": "Valeria's gold pen resting on the booking slip; Hannah's brief silhouette by the marble column turning the silver ring on her thumb.",
                        "hearing": "Valeria's brisk business cadence over muffled bass from the main pit.",
                        "touch_and_kinesthetics": "Plush crimson velvet behind his shoulder blades; smooth empty space on his left ring finger.",
                        "smell": "Cold mineral water, vanilla candle, faint cigarette trace from the lobby doors.",
                        "taste": "Dry roof of mouth, untouched rye left at the bar.",
                    },
                    "triggered_memories": ["Planting a dummy contact named Arthur Kowalski inside the master CRM spreadsheet six months ago after an ex-intern vanished with a mailing list."],
                    "emotions": {
                        "surface_emotion": "ice_calm_focus",
                        "hidden_underlying_emotion": "betrayal_anger_mixed_with_clarity",
                    },
                    "needs": ["Verify whether Tarek actually exported the master CRM", "Prepare a Saturday morning trap that protects Dennis without becoming Tarek"],
                    "intentions": "Awaiting player move (time-skip or immediate counter-play).",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Mixed pride and pragmatic self-preservation; respects Roman's brain more than Tarek's, yet refuses to subsidize him for free.",
                    "whole_life_pressure": "Must close out three bottle tabs before 1 AM shift handoff.",
                    "sensory_perceptions": {
                        "sight": "Roman's still posture; the pale untanned band on his left hand; the brunette disappearing toward the cab stand.",
                        "hearing": "Ice clinking in her sparkling water.",
                        "touch_and_kinesthetics": "Cool lacquer of the gold pen between her fingers.",
                        "smell": "Cedar cologne and chilled glass.",
                        "taste": "Crisp sparkling water.",
                    },
                    "triggered_memories": ["Watching Dante Morales stiff two of her cocktail waitresses on a $600 tip in 2025."],
                    "emotions": {
                        "surface_emotion": "sleek_transactional_poise",
                        "hidden_underlying_emotion": "quiet_hope_roman_crushes_tarek_cleanly",
                    },
                    "needs": ["Secure Q4 booth revenue", "Keep Dante Morales off her floor"],
                    "intentions": "Get Roman's commitment and send him into Saturday morning forewarned.",
                    "internal_monologue": "Dante Morales doesn't tip and Tarek doesn't build anything that lasts past Tuesday. Still, Roman looked far too interested in that brunette's disappearing act. Let him chew on both warnings tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_silver_ring_anchor humming softly as she rolls the heavy band in the back of the cab.",
                    "whole_life_pressure": "Needs six hours of sleep before checking Nevada corporate registries at 8 AM.",
                    "sensory_perceptions": {
                        "sight": "Strip billboards streaking amber across the cab window; Roman's silver ring gleaming on her thumb.",
                        "hearing": "Turn-signal click and cab radio playing soft news.",
                        "touch_and_kinesthetics": "Vinyl backseat cool under her coat.",
                        "smell": "Pine air freshener and warm dust.",
                        "taste": "Mint gum.",
                    },
                    "triggered_memories": ["Winning a brutal river bluff in Reno because her opponent stared three seconds too long at his own chips."],
                    "emotions": {
                        "surface_emotion": "sharp_investigative_energy",
                        "hidden_underlying_emotion": "uncomfortable_hope_roman_passes_her_test",
                    },
                    "needs": ["Transcribe her bar notes verbatim", "Trace Velvet Workshop's business filings before contacting Roman"],
                    "intentions": "Dig into the company's LLC records tomorrow morning and see who else is on the paperwork.",
                    "internal_monologue": "He didn't ask for the ring back, and he didn't ask for my number. That takes nerve—or a very long game. Let's see what Nevada business filings say about Velvet Dynamics before I decide which.",
                    "offscreen_activity": "Rides a taxi back to her off-Strip hotel, types Roman's midnight quote into her encrypted notes, and sets an 8 AM alarm to pull Nevada Secretary of State LLC filings.",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Overconfidence fueled by thinking Roman bombed at the bar.",
                    "whole_life_pressure": "Needs to upload the CSV batch to Dante's mail server before 9:30 AM Saturday.",
                    "sensory_perceptions": {
                        "sight": "Strip traffic glowing outside his hotel suite window.",
                        "hearing": "Laptop fan spinning up.",
                        "touch_and_kinesthetics": "Warm matte-black USB drive plugged into his side port.",
                        "smell": "Hotel carpet shampoo.",
                        "taste": "Cold scotch.",
                    },
                    "triggered_memories": ["Roman rejecting his proposal for a 50/50 equity split six months ago."],
                    "emotions": {
                        "surface_emotion": "focused_triumph",
                        "hidden_underlying_emotion": "restless_impatience",
                    },
                    "needs": ["Prepare the alumni blast list and lock down Gavin before brunch"],
                    "intentions": "Send the exported master CSV to Dante Morales's bulk mailer overnight.",
                    "internal_monologue": "Four hundred and eighty paying alumni, credit-card verified. By the time Roman finishes mooning over a brunette at the bar, Apex Social will already have Sunday morning booked solid.",
                    "offscreen_activity": "Plugs the matte-black USB into his laptop and sends the copied Velvet alumni CSV to Dante Morales's bulk-mailer setup for a morning test ping.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaustion and pride colliding over the $4,000 receipt.",
                    "whole_life_pressure": "Sister texted again asking for a photo from the conference.",
                    "sensory_perceptions": {
                        "sight": "Blue glow of his credit-card dispute form on his phone screen.",
                        "hearing": "Ice machine rattling down the hotel corridor.",
                        "touch_and_kinesthetics": "Stiff hotel pillow behind his neck.",
                        "smell": "Starched linen.",
                        "taste": "Toothpaste.",
                    },
                    "triggered_memories": ["Quitting guitar lessons at nineteen the second an instructor laughed at his tempo."],
                    "emotions": {
                        "surface_emotion": "grim_indecision",
                        "hidden_underlying_emotion": "reluctance_to_give_up_before_saturday_morning",
                    },
                    "needs": ["Give Roman one honest morning debrief before hitting submit on the chargeback"],
                    "intentions": "Show up at 10 AM and call out both coaches directly.",
                    "internal_monologue": "I'll wait until ten tomorrow. If Roman gives me another glossy pep talk, I hit dispute before lunch.",
                    "offscreen_activity": "Leaves the bank dispute form unsent in his browser tab and goes to sleep angry.",
                },
            ],
        },
        "screenplay_beat": {"script": s4},
        "player_handoff": {
            "active_dilemma": "You now know Tarek met Dante Morales with a matte-black thumb drive and Dennis is inches from a chargeback, while Hannah left with your silver ring.",
            "prompt": "Do you fast-forward to Saturday morning's penthouse debrief to spring a live counter-trap, or make a move tonight?",
        },
    }
    beats.append((p4, b4))

    # =========================================================================
    # BEAT 5: Midpoint — The Morning Debrief Trap (STRATEGIC TIME-SKIP #1 + PLANTS TRIGGER #2)
    # =========================================================================
    p5 = (
        "Time-skip to Saturday 10:15 AM at the off-Strip bootcamp penthouse for the morning debrief. "
        "Before Tarek can spin last night's floor results, I spread the printed student feedback sheets across the glass table, "
        "slide Dennis's blank page aside, and announce a live Saturday rule change in front of Tarek, Dennis, and Gavin: "
        "no canned openers today, and any student who holds one genuine ten-minute conversation without a rehearsed line earns "
        "one-on-one afternoon coaching. Then I turn to Tarek with warm public praise: "
        "\"Tarek's been loyal enough to guard our entire alumni database like Fort Knox. So let's put real skin on Saturday, Tarek: "
        "if Dennis asks for a refund before dinner tonight, you take lead instructor tomorrow. If he doesn't, I take your twenty percent "
        "split on this weekend's roster. Shake on it in front of the room.\""
    )
    s5 = "\n".join([
        "INT. BOOTCAMP PENTHOUSE - DAY",
        "",
        "Harsh Nevada sunlight cuts through floor-to-ceiling blinds onto a long glass table. Printed feedback sheets fan across the glass. DENNIS sits upright in a rumpled flannel; GAVIN (30), crisp polo and anxious grin, taps a highlighter. TAREK holds an espresso cup beside the whiteboard.",
        "",
        "ROMAN",
        f"Tarek's been loyal enough to guard our entire alumni database like Fort Knox. So let's put real skin on Saturday, Tarek: if Dennis asks for a refund before dinner tonight, you take lead instructor tomorrow. If he doesn't, I take your twenty percent split on this weekend's roster. Shake on it in front of the room. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'bootcamp_penthouse'}, 'Time-skip +11h27m to Saturday morning debrief; Roman springs public wager and database needle')}",
        "",
        "Tarek sets his espresso cup onto the glass saucer a fraction too hard. Ceramic rings sharply across the quiet room.",
        "",
        "TAREK",
        f"Guard the database. Cute phrasing, Roman. And cute timing to throw out the whole syllabus right after you struck out downstairs. {sc('M', 'person_or_agent', 'npc_tarek', 50, {'location': 'bootcamp_penthouse', 'emotional': 'hungry_cynical -> cornered_paranoid', 'cognitive_beliefs': 'suspects_roman_knows_something_about_alumni_list'}, 'Roman Fort Knox remark hits Tarek hidden guilt over the stolen USB')}",
        "",
        "Tarek turns straight to Gavin and Dennis, gesturing at the whiteboard.",
        "",
        "TAREK",
        f"Let's be adults about what happened last night. Roman went down to that bar to prove he didn't need routines. He took off his own ring, handed it over, didn't get a phone number, and got rescued by a VIP host. Now he wants you guys doing unstructured coffee chats like it's a book club. You paid four grand for repeatable mechanics, not vibes. {sc('N', 'rule_or_effect', 'trg_status_mirror', 75, {'activation_status': 'active -> firing', 'intensity_level': 'public_co_instructor_mutiny_pitch'}, 'Tarek weaponizes Roman empty-handed bar exit in front of paying cohort', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "GAVIN",
        "Honestly? Tarek's drill got me talking to two girls near the craps table for four minutes. I'd rather have lines that work than stare at my shoes.",
        "",
        "Dennis leans forward, flattening his blank feedback sheet against the glass.",
        "",
        "DENNIS",
        f"I didn't pay four grand to feel like a telemarketer in a loud shirt, Tarek. Last night that woman at the bar laughed at my opener before I finished the second sentence. And you didn't ask why it broke. You just told me to say it louder. {sc('M', 'person_or_agent', 'npc_dennis', 50, {'location': 'bootcamp_penthouse', 'emotional': 'humiliated_rattled -> defiant_skeptical', 'social_relational': 'openly_challenges_tarek_authority'}, 'Dennis pushes back against Tarek hard-sell framing')}",
        "",
        "TAREK",
        "Because volume cures nerves, Dennis. Ask Gavin. Nobody writes a love story on approach number one.",
        "",
        "DENNIS",
        "I'm not asking for a love story. I'm asking how to talk to another adult for ten minutes without feeling like a fraud. If Roman's putting real money on me doing that without a script today, fine. I'll try the coffee shop. And if it's still nonsense by six o'clock, I'm filing the chargeback anyway.",
        "",
        "Tarek stares at Dennis for two beats, then slides his right hand out from his blazer pocket, brushing the fabric flat over his hidden key ring, and extends his palm across the glass table toward Roman.",
        "",
        "TAREK",
        f"Deal. Twenty percent against Sunday's podium. Just remember you set the clock, Roman. Six o'clock tonight. {sc('N', 'rule_or_effect', 'trg_velvet_audit_clock', 75, {'name': 'The 24-Hour Refund and Client-List Tripwire', 'targets': ['npc_tarek', 'npc_dennis', 'npc_valeria'], 'condition': 'Public wager binds Tarek 20% split vs Sunday lead podium to Dennis refund decision before dinner and Sunday noon; simultaneously, Roman public praise of Tarek database loyalty spikes Tarek paranoia, pressuring him to accelerate his stolen-list coup prematurely or lose the cohort.', 'exceptions': ['Suspended during public lounge floor hours while Valeria house security monitors the room'], 'hard_invariants': ['Dennis trusts only whichever coach treats him as a capable adult rather than a broken mark'], 'intensity_driver': 'Spikes sharply if Gavin requests a refund or if Tarek stolen alumni blast goes live', 'cooldown_or_timer_hours': 14.0, 'activation_status': 'active'}, 'Roman and Tarek lock the public Saturday refund-and-podium wager in front of students while database paranoia arms', trigger_id='trg_velvet_audit_clock', targets=['npc_tarek', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Gavin looks uneasily between the two instructors as the handshake locks.",
        "",
        "GAVIN",
        f"Wait. Are we still doing the afternoon casino walk, or are you two splitting the weekend right here? {sc('W', 'group_or_faction', 'grp_velvet_cohort', 50, {'cohesion': 'united -> fractured_split_between_coaches', 'alert_level': 'students_aware_of_instructor_rift'}, 'Open wager splits cohort loyalty between Dennis and Gavin')}",
    ])
    b5 = {
        "turn_metadata": {
            "beat_id": 5,
            "scene_title": "The Morning Debrief Trap",
            "location_id": "loc_bootcamp_penthouse",
            "in_world_timestamp": "2026-10-24T10:15:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026 | 10:15 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 27 minutes",
            "calendar_check": "Strategic time-skip +11h27m from Friday 22:48:00Z to Saturday 10:15:00Z; date advances cleanly from Oct 23 to Oct 24, 2026.",
            "why_cut_here": "Plants trg_velvet_audit_clock in front of witnesses, collides it immediately with trg_status_mirror, and cuts as Gavin names the open schism in the room.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants to rattle Tarek's loyalty cover and give Dennis an unscripted chance; Tarek wants Dennis to crack and Gavin to stay loyal.",
                    "what_if_they_fail": "If Dennis asks for a refund by 6 PM, Roman loses Sunday's podium and credibility; if Tarek flinches over the database remark, his theft is exposed.",
                    "why_now": "Saturday's morning debrief sets the terms for the entire weekend—and Tarek's bulk-mailer test ping just ran off-screen at 9:40 AM.",
                },
                "value_charge_flip": "cohort unity: strained -> openly fractured",
                "active_opposition_and_clock": "6:00 PM refund clock (trg_velvet_audit_clock) + Tarek's active client-list coup + Gavin leaning toward Tarek.",
                "someone_behaves_badly": "Dennis refuses polite student deference and calls out Tarek's 'telemarketer in a loud shirt' method to his face while Tarek airs Roman's bar exit publicly.",
            },
            "core_problem": "IS: The workshop has split openly into two philosophies—repeatable manipulation vs. unscripted human presence—while a covert theft ticks underneath. SHOULD: Paying students deserve results without becoming props in a co-founder civil war.",
            "pressure_and_dilemma": "Roman has staked both his partner's cut and Sunday's podium on Dennis finding authentic conversation by 6 PM—while Tarek's alarm over the 'Fort Knox' remark guarantees Tarek will escalate.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Fires directly as Tarek frames Roman's unscripted bar exit as failure in front of Dennis and Gavin, winning Gavin but backfiring on Dennis.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah is off-screen investigating Nevada LLC records; not present in penthouse.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Hannah still holds Roman's silver ring; Tarek unknowingly cites the missing ring as proof Roman failed.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Newly planted trigger locks the 6 PM refund / Sunday podium wager and spikes Tarek's paranoia over the alumni database.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Roman praised him for guarding the 'alumni database like Fort Knox'", "Roman staked Tarek's 20% split against Sunday's podium on Dennis's refund", "Gavin prefers scripted mechanics while Dennis is rebelling"],
                    "falsely_believes": ["Roman might just be bluffing with the Fort Knox line rather than holding hard proof"],
                    "hides": ["He already sent the exported alumni CSV to Dante Morales, who ran a test ping at 9:40 AM"],
                    "must_not_know": ["Roman planted a seeded dummy email (Arthur Kowalski) inside the master CRM", "Hannah is an investigative journalist pulling his LLC filings right now"],
                    "nested_tom": ["Tarek believes Roman thinks Gavin is neutral, when Tarek can already flip Gavin privately."],
                },
                "npc_dennis": {
                    "knows": ["Roman and Tarek just bet real money and Sunday's podium on his Saturday experience", "Roman offered an unscripted 10-minute conversation challenge"],
                    "falsely_believes": ["The tension between Roman and Tarek is purely philosophical about pickup technique"],
                    "hides": ["He still has the credit-card dispute form open on his phone browser"],
                    "must_not_know": ["Tarek stole the alumni client list", "Hannah is a reporter"],
                    "nested_tom": ["Dennis believes Tarek expects him to fold by 6 PM."],
                },
                "npc_hannah": {
                    "knows": ["Nevada Secretary of State records show Tarek Haddad registered 'Apex Social LLC' three days ago with Dante Morales listed as registered agent"],
                    "falsely_believes": ["Roman might be in on the LLC rebrand or oblivious to it"],
                    "hides": ["She is tracking the Velvet workshop's Saturday schedule for Pacific Monthly"],
                    "must_not_know": ["The exact details of the morning penthouse wager"],
                    "nested_tom": ["Hannah believes Roman will eventually text or show up looking for his ring."],
                },
            },
            "cause_and_effect": "Beat 4 valet intel -> Because Roman knows Tarek has a thumb drive and Dennis is near a refund, Roman springs the Fort Knox line and public Saturday wager -> trg_velvet_audit_clock plants, Dennis defies Tarek, and Tarek's paranoia spikes.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Stammer nervously at the 'Fort Knox' jab and give himself away immediately.",
                    "original_chosen_reaction": "Betray only one tiny physical tell (espresso cup ringing on the saucer), then immediately counter-attack by narrating Roman's empty-handed bar exit to the cohort.",
                    "new_light_reframe": "Shows Tarek is a dangerous, nimble adversary who turns defense into offense in front of clients.",
                    "voice_fingerprint_check": "Crisp sales-floor cadence ('repeatable mechanics', 'volume cures nerves', 'not vibes').",
                },
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Shrink passively into his chair while the two alpha coaches argue over him.",
                    "original_chosen_reaction": "Stand his ground as a paying adult, reject Tarek's 'say it louder' advice, and impose his own 6 PM accountability deadline on both men.",
                    "new_light_reframe": "Elevates Dennis from comic relief into the moral fulcrum of the workshop.",
                    "voice_fingerprint_check": "Plainspoken adult engineering bluntness ('telemarketer in a loud shirt', 'filing the chargeback anyway').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp tactical satisfaction watching Tarek's espresso saucer ring, braided with real respect for Dennis finally finding his own spine.",
                    "whole_life_pressure": "Phone vibrating silently in his jacket pocket—likely the automated CRM canary bounce alert from his Arthur Kowalski dummy address.",
                    "sensory_perceptions": {
                        "sight": "Bright Strip glare slanting across glass; Tarek's hand brushing his blazer pocket; Dennis's knuckles flat on his blank feedback page.",
                        "hearing": "Sharp ceramic clink of Tarek's cup; Gavin tapping his plastic highlighter.",
                        "touch_and_kinesthetics": "Warm, dry handshake from Tarek across the glass table; lightness of his ringless left hand.",
                        "smell": "Burnt dark-roast espresso and dry desert air from the AC vents.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["The afternoon he and Tarek first painted this penthouse whiteboard three years ago, laughing over cheap tacos before the money got big."],
                    "emotions": {
                        "surface_emotion": "commanding_warm_assurance",
                        "hidden_underlying_emotion": "cold_certainty_that_tarek_is_guilty",
                    },
                    "needs": ["Get Dennis and Gavin out to the coffee shop cleanly", "Confront Tarek alone once his phone confirms the CRM bounce"],
                    "intentions": "Awaiting player move to isolate Tarek after sending students on the drill.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "trg_velvet_audit_clock paranoia colliding with trg_status_mirror's genuine conviction that Roman's softness is killing the brand.",
                    "whole_life_pressure": "Phone sitting face down on the sideboard with Dante Morales's 9:45 AM message: 'Test ping sent, two bounces, list looks clean.'",
                    "sensory_perceptions": {
                        "sight": "Roman's steady gaze; Dennis's defiant chin; Gavin nodding eagerly along with his pitch.",
                        "hearing": "His own saucer clinking louder than intended; Dennis calling his drill a telemarketer script.",
                        "touch_and_kinesthetics": "Key ring and matte-black USB heavy inside his blazer lining.",
                        "smell": "Strong espresso and whiteboard marker.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["Signing the Apex Social LLC paperwork at a Henderson notary on Wednesday afternoon."],
                    "emotions": {
                        "surface_emotion": "sharp_combative_bravado",
                        "hidden_underlying_emotion": "racing_suspicion_that_roman_set_a_tripwire",
                    },
                    "needs": ["Flip Gavin completely during the afternoon break", "Figure out how much Roman actually knows about the database"],
                    "intentions": "Take the handshake, keep cool, and accelerate the alumni launch before Roman can lock him out.",
                    "internal_monologue": "Fort Knox. Nobody drops that phrase by accident. Did Valeria spot Dante by the valet, or is he fishing? Either way, Gavin is mine already, and if Dennis flakes at six, I take the whole weekend clean.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Hard invariant of trg_velvet_audit_clock firing: responding positively to being treated as an adult capable of real conversation rather than a broken mark.",
                    "whole_life_pressure": "Flight home tomorrow evening; still sore heel from last night's shoes, wearing sneakers today.",
                    "sensory_perceptions": {
                        "sight": "Tarek's sudden tight posture when Roman mentioned the database; sunlit dust motes over the glass table.",
                        "hearing": "The saucer ring; Gavin whining about staring at his shoes.",
                        "touch_and_kinesthetics": "Smooth blank paper under his palms; comfortable cotton flannel.",
                        "smell": "Fresh coffee and lemon glass cleaner.",
                        "taste": "Dry toast from hotel breakfast.",
                    },
                    "triggered_memories": ["Standing up to a bullying tech lead in Mountain View two years ago and realizing the sky didn't fall."],
                    "emotions": {
                        "surface_emotion": "blunt_adult_skepticism",
                        "hidden_underlying_emotion": "quiet_relief_at_dropping_the_script",
                    },
                    "needs": ["Try one honest ten-minute conversation without feeling ridiculous", "Hold both coaches to their word"],
                    "intentions": "Head to the strip-mall coffee shop and test whether real curiosity beats canned lines.",
                    "internal_monologue": "For the first time since I landed in Vegas, somebody didn't talk to me like a defective robot. Ten minutes, no script, just talk to a human being. I can test that before six.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_silver_ring_anchor subtly keeping Roman on her mind even while her investigative instincts zero in on the corporate filings.",
                    "whole_life_pressure": "Editor replied asking for a stronger conflict spine beyond 'men pay for dating advice.'",
                    "sensory_perceptions": {
                        "sight": "Printed Nevada Secretary of State PDF showing Apex Social LLC formed Oct 21, 2026 under Tarek Haddad; Roman's silver ring resting beside her laptop trackpad.",
                        "hearing": "Espresso steamer hissing at the Strip-adjacent diner café.",
                        "touch_and_kinesthetics": "Warm ceramic mug between her palms.",
                        "smell": "Toasted sourdough and dark coffee.",
                        "taste": "Bitter black diner roast.",
                    },
                    "triggered_memories": ["Breaking a 2024 casino-host kickback story after spotting a three-day-old LLC tucked under a junior partner's name."],
                    "emotions": {
                        "surface_emotion": "focused_editorial_thrill",
                        "hidden_underlying_emotion": "complex_sympathy_for_roman_being_blindside_robbed",
                    },
                    "needs": ["Verify whether Roman knows about Apex Social LLC", "Get Roman into a quiet off-Strip booth to return his ring and confront him"],
                    "intentions": "Observe the workshop's coffee-shop drill from a discreet corner later today and text Roman a diner address for tonight.",
                    "internal_monologue": "Apex Social LLC, filed three days ago by Tarek Haddad without Roman Halek's name anywhere on the page. Now I have my spine for Pacific Monthly—and suddenly last night's valet whisper makes complete sense.",
                    "offscreen_activity": "Downloads and prints the Nevada LLC filing for Apex Social LLC, folds it into her canvas tote beside Roman's silver ring, and heads toward the off-Strip coffee corridor.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Weighing profit vs. trust after receiving a morning text from Dante Morales.",
                    "whole_life_pressure": "Saturday afternoon VIP table chart still short two high-spend groups.",
                    "sensory_perceptions": {
                        "sight": "Dante Morales's text offering a 15% kickback if she blocks Roman's roster Sunday night.",
                        "hearing": "Poolside bass booming faintly through her office glass.",
                        "touch_and_kinesthetics": "Cold phone screen against her fingertips.",
                        "smell": "Fresh-cut lilies on her desk.",
                        "taste": "Iced matcha.",
                    },
                    "triggered_memories": ["Roman paying out of pocket to cover a ruined tablecloth when a nervous student knocked over champagne in 2024."],
                    "emotions": {
                        "surface_emotion": "cool_calculation",
                        "hidden_underlying_emotion": "growing_irritation_with_dante_and_tarek",
                    },
                    "needs": ["See whether Roman actually neutralizes Tarek today before committing her Sunday VIP tables"],
                    "intentions": "Hold Dante off with a non-committal reply until tonight.",
                    "internal_monologue": "Dante thinks fifteen percent buys my memory of how he treats staff. I'll wait until tonight to see if Roman still has teeth.",
                    "offscreen_activity": "Texts Dante Morales 'Busy until midnight, talk later' and flags her concierge to alert her if Tarek books any rooms on property.",
                },
            ],
        },
        "screenplay_beat": {"script": s5},
        "player_handoff": {
            "active_dilemma": "Tarek just locked the Saturday wager in front of Dennis and Gavin, your jacket phone buzzed with an alert, and the students are waiting to be sent out on the drill.",
            "prompt": "How do you clear the room and spring the evidence on Tarek?",
        },
    }
    beats.append((p5, b5))

    # =========================================================================
    # BEAT 6: Reversal — The Canary in the Roster (Penthouse Kitchenette)
    # =========================================================================
    p6 = (
        "After sending Dennis and Gavin down to the strip-mall coffee shop for their unscripted ten-minute conversation drill, "
        "I step beside Tarek at the penthouse kitchenette espresso bar, hold up my phone showing the 9:40 AM bounce alert from "
        "a seeded dummy contact ('Arthur Kowalski - VIP Alumni') I planted in our master CRM six months ago, and say calmly: "
        "\"Funny thing about our client list, Tarek. An email address that only exists on our master drive just got pinged from "
        "a bulk-mailer domain registered to Dante Morales at nine-forty this morning. You want to tell me how it walked out of "
        "this penthouse, or should we wait for the students to come back?\""
    )
    s6 = "\n".join([
        "INT. PENTHOUSE KITCHENETTE - DAY",
        "",
        "The front door clicks shut behind Dennis and Gavin. Steam hisses lazily from the chrome espresso wand. Roman holds the lit phone screen inches from Tarek's chest.",
        "",
        "ROMAN",
        f"Funny thing about our client list, Tarek. An email address that only exists on our master drive just got pinged from a bulk-mailer domain registered to Dante Morales at nine-forty this morning. You want to tell me how it walked out of this penthouse, or should we wait for the students to come back? {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'penthouse_balcony'}, 'Roman isolates Tarek and exposes the 9:40 AM seeded canary bounce alert')}",
        "",
        "Tarek doesn't flinch. He turns off the steam knob, wipes the metal wand with a folded bar cloth, and reaches smoothly into his blazer pocket.",
        "",
        "He unclips the matte-black thumb drive from his key ring and sets it down beside the espresso tamp.",
        "",
        "TAREK",
        f"Arthur Kowalski. Clever little tripwire, Roman. You always did love hiding mirrors inside mirrors. {sc('W', 'object', 'obj_client_usb', 75, {'spatial_location': 'penthouse_kitchenette_counter', 'functional_or_digital_state': 'returned_as_mockery_already_mirrored_offsite'}, 'Tarek drops the physical thumb drive on the counter knowing the CSV is already copied offsite')}",
        "",
        "Tarek leans back against the quartz counter, folding his arms with zero apology.",
        "",
        "TAREK",
        f"Keep the plastic. Dante already has the clean file on a cloud server, minus your imaginary Polish guy now, thanks for the heads-up. And before you start auditioning for daytime television, ask yourself why I didn't bother asking permission. {sc('M', 'person_or_agent', 'npc_tarek', 75, {'emotional': 'cornered_paranoid -> brazen_mutinous', 'social_relational': 'drops_loyalty_pretense_declares_open_war'}, 'Tarek drops all pretense and reframes the theft as self-defense')}",
        "",
        "He taps the folded seminar flyer on the counter.",
        "",
        "TAREK",
        f"For three years I ran logistics, closed the shy engineers at the deposit table, and cleaned up after your Rio stunts while you kept eighty percent and called yourself a philosopher. Now you're bored of your own throne, Roman. One smart brunette spots our opener at a bar, you toss away your ring like a movie scene, and suddenly we're running a feelings workshop? {sc('N', 'rule_or_effect', 'trg_status_mirror', 50, {'activation_status': 'active -> firing', 'intensity_level': 'open_ideological_split_accusation'}, 'Tarek frames Roman unscripted pivot as selfish vanity destroying a profitable brand', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Tarek grabs his sunglasses off the quartz slab.",
        "",
        "TAREK",
        "Don't flatter yourself that taking off silver makes you honest. You're still running a routine. You just traded a room full of paying guys for an audience of one at the mahogany bar. And if you try locking me out before tonight's floor walk, I tell Gavin and the rest of the cohort right now that Velvet is folding, and every single one of them calls their bank before sunset.",
        "",
        "Roman's phone buzzes once on the marble island. A text lights up from a local 702 number: *Still have your metal. Red vinyl booth at the Peppermint Diner, 11:30 tonight. Bring your own story. - H.*",
        "",
        "Tarek glances down at the lit screen, smirks, and pockets his sunglasses.",
        "",
        "TAREK",
        f"Look at that. Your audience of one wants an encore. Better go figure out whether you're saving your company or chasing your conscience, partner. Because Sunday morning belongs to whoever still knows what Vegas actually buys. {sc('N', 'rule_or_effect', 'trg_velvet_audit_clock', 50, {'activation_status': 'active -> firing', 'intensity_level': 'tarek_accelerating_offsite_poaching_before_sunday'}, 'Tarek leaves with cloud copy live and threatens immediate student chargebacks if fired', trigger_id='trg_velvet_audit_clock', targets=['npc_tarek', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Tarek walks out of the penthouse, leaving the matte-black thumb drive glinting beside the espresso machine and the front latch clicking cleanly shut.",
    ])
    b6 = {
        "turn_metadata": {
            "beat_id": 6,
            "scene_title": "The Canary in the Roster",
            "location_id": "loc_penthouse_balcony",
            "in_world_timestamp": "2026-10-24T11:05:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026 | 11:05 AM UTC",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances +50m monotonically from 10:15:00Z to 11:05:00Z; spatial shift to penthouse kitchenette/balcony after students exit.",
            "why_cut_here": "Reverses Roman's canary-trap victory into a harsher standoff: Tarek brazenly drops the physical drive because the file is already mirrored offsite, threatens mass chargebacks, and spots Hannah's 11:30 PM diner invite on the counter.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Roman wants Tarek cornered into backing down; Tarek wants Roman paralyzed by chargeback leverage while he prepares Sunday's coup.",
                    "what_if_they_fail": "If Roman fires Tarek right now, Gavin and the cohort demand immediate chargebacks; if Roman leaves him loose, Tarek blasts the alumni list tonight.",
                    "why_now": "The 9:40 AM bounce alert blew Tarek's cover, forcing open war twelve hours ahead of schedule.",
                },
                "value_charge_flip": "tactical upper hand: Roman's trap -> neutralized into mutual assured leverage",
                "active_opposition_and_clock": "Mirrored alumni CSV in Dante's cloud + Gavin chargeback threat + 11:30 PM Peppermint Diner rendezvous with Hannah.",
                "someone_behaves_badly": "Tarek brazenly hands back the empty physical drive as mockery and reads Roman's incoming text off the counter.",
            },
            "core_problem": "IS: Catching Tarek red-handed did not neutralize the stolen cloud file, and Tarek's critique of Roman's 'audience of one' carries an uncomfortable sliver of truth. SHOULD: Roman wants clean justice without wrecking his students' weekend.",
            "pressure_and_dilemma": "Spend tonight locking down legal/venue defenses and skip Hannah's diner table, OR meet Hannah at 11:30 PM while Tarek works Gavin and the stolen list.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Tarek's hard invariant ('transactional game is the only honest currency in Vegas') drives him to attack Roman's honesty as vanity rather than apologize.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Hannah's diner text ('Bring your own story') sets up a direct test of Roman's honesty tonight.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "active_latent",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Hannah invokes the ring ('Still have your metal') to pull Roman into an off-Strip neutral booth.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Confrontation accelerates Tarek's timeline: he now knows Roman spotted the canary and will launch his alumni blast tonight.",
                },
            ],
            "who_knows_what": {
                "npc_tarek": {
                    "knows": ["Roman planted Arthur Kowalski as a CRM canary and caught the 9:40 AM bounce", "The brunette from the bar texted Roman to meet at Peppermint Diner at 11:30 PM about his ring"],
                    "falsely_believes": ["The brunette is just a personal romantic distraction pulling Roman off-ball"],
                    "hides": ["He plans to email the entire alumni list tonight announcing a 9:30 AM Sunday coup workshop"],
                    "must_not_know": ["Hannah is an investigative journalist who already found his Apex Social LLC filing"],
                    "nested_tom": ["Tarek believes Roman thinks firing him is too risky before Sunday's close."],
                },
                "npc_dennis": {
                    "knows": ["He has until 6 PM to test one genuine unscripted conversation"],
                    "falsely_believes": ["Both coaches are staying upstairs prepping afternoon drills"],
                    "hides": ["He is genuinely nervous walking into the coffee shop without a line"],
                    "must_not_know": ["Tarek stole the client list and just walked out after a mutiny"],
                    "nested_tom": ["Dennis believes Gavin is waiting for him to bomb again."],
                },
                "npc_hannah": {
                    "knows": ["Tarek formed Apex Social LLC with Dante Morales three days ago", "She just texted Roman to meet at Peppermint Diner at 11:30 PM"],
                    "falsely_believes": ["Roman is still unaware of Tarek's side LLC"],
                    "hides": ["She is sitting two booths over at the strip-mall coffee shop watching Dennis attempt the unscripted drill"],
                    "must_not_know": ["Roman just confronted Tarek with the Arthur Kowalski bounce alert"],
                    "nested_tom": ["Hannah believes Roman will assume she only wants to return his ring."],
                },
            },
            "cause_and_effect": "Beat 5 Fort Knox provocation -> Because Roman confronts Tarek with the 9:40 AM canary bounce, Tarek drops his loyalty mask, leaves the physical USB as a taunt, and accelerates his offsite poaching -> Roman faces an active mutiny tonight right as Hannah summons him to the diner.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tarek",
                    "obvious_cliche_reaction": "Deny stealing the list weakly or throw a melodramatic punch.",
                    "original_chosen_reaction": "Calmly wipe the espresso wand, leave the physical USB behind because the cloud mirror is safe, and land a stinging psychological critique of Roman's 'audience of one.'",
                    "new_light_reframe": "Makes the antagonist intellectually formidable and forces Roman to question his own motives.",
                    "voice_fingerprint_check": "Sharp entrepreneurial bitterness ('eighty percent', 'audience of one', 'what Vegas actually buys').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Tarek's jab about trading a room of paying clients for an audience of one lands closer to the bone than he likes.",
                    "whole_life_pressure": "Four hundred and eighty alumni email addresses sitting on Dante Morales's mail server; Dennis and Gavin walking back from the coffee shop in forty minutes.",
                    "sensory_perceptions": {
                        "sight": "Matte-black thumb drive resting beside the silver espresso tamp; glowing 702 text on his phone screen.",
                        "hearing": "Front penthouse latch clicking shut; gentle hiss of cooling espresso boiler.",
                        "touch_and_kinesthetics": "Cool marble island under his fingertips.",
                        "smell": "Steamed milk and dark roast.",
                        "taste": "Bitter espresso linger.",
                    },
                    "triggered_memories": ["Signing his very first client privacy pledge in 2021 when Velvet was just four chairs in a rented Henderson loft."],
                    "emotions": {
                        "surface_emotion": "still_contained_resolve",
                        "hidden_underlying_emotion": "stung_clarity_about_the_empire_he_built",
                    },
                    "needs": ["Get Dennis through Saturday intact", "Decide how to meet Hannah at 11:30 PM without walking into a blindside"],
                    "intentions": "Awaiting player move through Saturday afternoon into the 11:30 PM diner meeting.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline spike masked by polished swagger; trg_status_mirror convincing him he is rescuing a viable business from a sentimental founder.",
                    "whole_life_pressure": "Needs to scrub Arthur Kowalski from Dante's cloud CSV immediately and book the Sunday 9:30 AM conference suite.",
                    "sensory_perceptions": {
                        "sight": "Roman's calm face; the glowing Peppermint Diner text on the counter.",
                        "hearing": "His own measured tone echoing off the penthouse tile.",
                        "touch_and_kinesthetics": "Plastic sunglasses frames cool against his knuckles.",
                        "smell": "Espresso steam and lemon polish.",
                        "taste": "Metallic edge of adrenaline.",
                    },
                    "triggered_memories": ["Working double shifts selling timeshares on Las Vegas Boulevard at twenty-four, swearing nobody would ever cut him out of equity again."],
                    "emotions": {
                        "surface_emotion": "brazen_cool_defiance",
                        "hidden_underlying_emotion": "tight_urgency_to_strike_before_roman_locks_the_accounts",
                    },
                    "needs": ["Flip Gavin to demand a chargeback tonight", "Fire the alumni email blast before midnight"],
                    "intentions": "Walk straight to the elevator, call Dante Morales, and prep the 9:30 AM Sunday coup.",
                    "internal_monologue": "He caught the canary faster than I figured, so waiting until Monday is dead. Scrub Kowalski, flip Gavin over dinner, and blast the alumni list before midnight while Roman's sitting in a vinyl booth chasing his silver ring.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Experiencing unexpected calm once he stops reciting memorized lines.",
                    "whole_life_pressure": "Still watching the clock toward 6 PM.",
                    "sensory_perceptions": {
                        "sight": "A fellow tech worker laughing genuinely at his joke about broken hotel Wi-Fi across the coffee counter.",
                        "hearing": "Grinder whirring and easy back-and-forth chatter.",
                        "touch_and_kinesthetics": "Warm paper coffee cup relaxed in his hand.",
                        "smell": "Cinnamon rolls and roasted beans.",
                        "taste": "Sweet oat latte.",
                    },
                    "triggered_memories": ["Staying up until 2 AM in college talking comfortably with lab partners when nobody was keeping score."],
                    "emotions": {
                        "surface_emotion": "surprised_relaxed_warmth",
                        "hidden_underlying_emotion": "quiet_pride_in_being_himself",
                    },
                    "needs": ["Keep this grounded feeling alive through tonight's lounge floor"],
                    "intentions": "Tell Roman honestly that dropping the script actually worked.",
                    "internal_monologue": "Twelve minutes. No opener, no takeaway, no fake timer, and she asked where I was from because she actually wanted to know. Maybe I wasn't broken after all.",
                    "offscreen_activity": "Holds a genuine twelve-minute conversation at the strip-mall coffee shop without a single canned line, while Gavin impatiently checks his phone near the pastry case.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hannah_tell_tracker quietly softening as she watches Dennis succeed naturally across the café.",
                    "whole_life_pressure": "Needs to verify Roman's side of the Apex Social story before drafting Monday's outline.",
                    "sensory_perceptions": {
                        "sight": "Dennis laughing naturally with a stranger by the coffee bar; Gavin looking sulky in the corner.",
                        "hearing": "Easy unhurried laughter from Dennis's table.",
                        "touch_and_kinesthetics": "Roman's silver ring resting warm in her coat pocket.",
                        "smell": "Fresh pastries and dark roast.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Watching a burned-out boxing trainer quietly celebrate when a shy amateur finally stopped flinching."],
                    "emotions": {
                        "surface_emotion": "observant_stillness",
                        "hidden_underlying_emotion": "deepening_curiosity_and_softening_skepticism",
                    },
                    "needs": ["Confront Roman with the Apex Social LLC printout tonight and test whether he drops all spin"],
                    "intentions": "Wait at Peppermint Diner tonight with the ring and the Nevada filing.",
                    "internal_monologue": "Well I'll be damned. The kid from last night just held twelve effortless minutes without a single trick, and he actually looks happy. Roman Halek, you are ruining my simple villain narrative.",
                    "offscreen_activity": "Watches Dennis's unscripted coffee-shop conversation from a corner table, logs the contrast with Gavin, and texts Roman the 11:30 PM Peppermint Diner invitation.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Business instinct sharpening as Dante pushes harder.",
                    "whole_life_pressure": "Weekend VIP floor fills fast after 9 PM.",
                    "sensory_perceptions": {
                        "sight": "A second text from Dante Morales naming Tarek's new company, 'Apex Social.'",
                        "hearing": "Housekeepers vacuuming the VIP velvet before evening doors.",
                        "touch_and_kinesthetics": "Smooth desk glass under her wrist.",
                        "smell": "Fresh citrus polish.",
                        "taste": "Cold sparkling water.",
                    },
                    "triggered_memories": ["Watching two partners tear apart a downtown nightclub in 2023 and leave every host holding unpaid tabs."],
                    "emotions": {
                        "surface_emotion": "cool_readiness",
                        "hidden_underlying_emotion": "growing_impatience_to_find_roman_tonight",
                    },
                    "needs": ["Track Roman down after tonight's lounge floor to see if he's still standing"],
                    "intentions": "Watch how the Saturday night lounge floor plays out between Roman, Tarek, and Dennis.",
                    "internal_monologue": "Apex Social. Tarek actually incorporated behind his back. If Roman doesn't move tonight, I'm going to have to walk straight into his face and wake him up.",
                    "offscreen_activity": "Saves Dante's 'Apex Social' text as proof and keeps an eye on the Saturday night floor roster.",
                },
            ],
        },
        "screenplay_beat": {"script": s6},
        "player_handoff": {
            "active_dilemma": "Tarek openly declared war with a cloud copy of your client list, threatened mass student chargebacks, and saw Hannah's 11:30 PM diner text.",
            "prompt": "How do you play the rest of Saturday and walk into Hannah's booth at the Peppermint Diner tonight?",
        },
    }
    beats.append((p6, b6))

    # =========================================================================
    # BEAT 7: Recognition — Vinyl Booths and Cold Coffee (STRATEGIC TIME-SKIP #2)
    # =========================================================================
    p7 = (
        "Time-skip to Saturday 11:40 PM at the late-night Peppermint Diner after a bruising second night on the floor "
        "where Dennis held his own without a single canned line while Tarek quietly worked Gavin in the corner. "
        "I slide into the red vinyl booth opposite Hannah, ignore the laminated menu, and push a folded copy of Dennis's "
        "torn-up opener script across the Formica beside my silver ring: "
        "\"Keep the ring one more hour. You've got Nevada business filings sticking out of your tote bag, Hannah, which means "
        "you aren't writing a fluffy nightlife column. Ask me the real question before the coffee gets cold: no stage lighting, no spin.\""
    )
    s7 = "\n".join([
        "INT. LATE-NIGHT VEGAS DINER - NIGHT",
        "",
        "Pink neon hums outside the plate-glass window. Red vinyl squeaks as Roman slides in opposite Hannah. NORA (41), crisp apron and tired grace, tops off two thick ceramic mugs without asking and drifts back toward the pie case. Roman's silver ring rests dead center on the Formica.",
        "",
        "ROMAN",
        f"Keep the ring one more hour. You've got Nevada business filings sticking out of your tote bag, Hannah, which means you aren't writing a fluffy nightlife column. Ask me the real question before the coffee gets cold: no stage lighting, no spin. {sc('W', 'person_or_agent', 'pc_roman', 25, {'location': 'vegas_diner'}, 'Time-skip +12h35m to Saturday 11:40 PM diner meeting; Roman calls out Hannah Nevada filings directly')}",
        "",
        "Hannah glances down at the corner of the state seal peeking from her canvas tote, then laughs softly, pulling the folded packet free and smoothing it beside the torn-up script.",
        "",
        "HANNAH",
        f"Good eyes, Halek. Six thousand words for Pacific Monthly. Working title is 'The Loneliness Invoice.' And if you're wondering whether I came to Nevada expecting a hollow cartoon villain in a velvet blazer, yes. That was draft one. {sc('M', 'person_or_agent', 'pc_roman', 50, {'knowledge_gained': 'hannah_writing_pacific_monthly_feature_and_has_apex_social_llc_filing'}, 'Hannah drops her cover and places the Pacific Monthly assignment and LLC packet on the table')}",
        "",
        "She slides the state filing half an inch toward him so Tarek's name catches the booth lamp.",
        "",
        "HANNAH",
        f"Your partner Tarek Haddad registered Apex Social LLC three days ago with a promoter named Dante Morales. I assumed until noon today you were either asleep at the wheel or hiding assets. Then I watched your kid Dennis sit in a strip-mall coffee shop for twelve minutes talking to a stranger like a normal human being without a single trick, looking like someone finally handed him air. {sc('W', 'object', 'obj_llc_filing', 50, {'spatial_location': 'vegas_diner_booth_table', 'functional_or_digital_state': 'exposed_between_roman_and_hannah'}, 'Hannah places Tarek Apex Social LLC state filing on the table')}",
        "",
        "She turns Roman's silver ring completely flat against the Formica with one fingertip, keeping her gaze steady on his.",
        "",
        "HANNAH",
        f"Ring's flat, Roman. So here's the real question, and don't dress it up for print. You clearly know how to walk into a room and pull every string in sight. You also clearly know it leaves the room dead inside when the check arrives. So why are you still taking four thousand dollars a weekend to teach lonely engineers how to build the same cage you're trying to climb out of? {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 50, {'activation_status': 'active -> firing', 'intensity_level': 'peak_mutual_truth_intimacy'}, 'Hannah invokes the flat silver ring to demand an unscripted moral reckoning', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
        "",
        "The diner jukebox drops into a quiet country ballad. Hannah nudges the heavy silver band half an inch closer to Roman's wrist, leaving it within reach without pushing it back.",
        "",
        "HANNAH",
        f"And let's be clean about one boundary before we go any further. I like talking to you when the costume's off. More than I planned to, honestly. Which is exactly why I'm telling you right now: I am not killing the piece, and if I get one whiff that this midnight honesty is a long play to soften my editor's headline, I will print every word from the bar to this booth. {sc('N', 'rule_or_effect', 'trg_hannah_tell_tracker', 50, {'activation_status': 'active -> suppressed', 'intensity_level': 'disarmed_by_honesty_hard_editorial_invariant_stated_aloud'}, 'Hannah lowers cynicism after watching Dennis and Roman candor while stating her hard editorial boundary aloud', trigger_id='trg_hannah_tell_tracker', targets=['npc_hannah'])}",
        "",
        "She wraps both hands around her chipped coffee mug, waiting without blinking.",
        "",
        "HANNAH",
        f"Your turn, Roman. Ring stays flat. What are you actually building tomorrow morning? {sc('M', 'person_or_agent', 'npc_hannah', 50, {'emotional': 'wary_magnetized -> candid_conflicted', 'cognitive_beliefs': 'drops_belief_that_roman_is_completely_hollow'}, 'Hannah admits genuine unscripted pull while keeping editorial integrity intact')}",
    ])
    b7 = {
        "turn_metadata": {
            "beat_id": 7,
            "scene_title": "Vinyl Booths and Cold Coffee",
            "location_id": "loc_vegas_diner",
            "in_world_timestamp": "2026-10-24T23:40:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026 | 11:40 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 35 minutes",
            "calendar_check": "Strategic time-skip +12h35m from Saturday 11:05:00Z to Saturday 23:40:00Z; spatial shift to late-night Vegas diner.",
            "why_cut_here": "Delivers the full reveal of Hannah's Pacific Monthly assignment and Tarek's Apex Social LLC filing, lets genuine unscripted tension surface while enforcing Hannah's hard editorial invariant, and hands Roman the defining question of the story.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hannah wants the unvarnished truth about why Roman runs the workshop; Roman wants a real unscripted exchange with the one person who sees straight through him.",
                    "what_if_they_fail": "If Roman tries to charm her into burying the article, he triggers her hard invariant and loses both his reputation and any real intimacy.",
                    "why_now": "Midnight before the final Sunday workshop session, with both the LLC filing and Dennis's torn script on the table.",
                },
                "value_charge_flip": "illusion: mutual cover stories -> stripped to bare adult truth",
                "active_opposition_and_clock": "Monday's Pacific Monthly deadline + Tarek's impending alumni coup tonight + Hannah's stated editorial boundary.",
                "someone_behaves_badly": "Hannah refuses romantic softening and flatly warns Roman she will print every word if she smells a seduction-to-kill-the-story play.",
            },
            "core_problem": "IS: Empty transactional armor makes money while starving people of real presence, yet dismantling the armor threatens Roman's entire livelihood and exposes him in national print. SHOULD: Genuine craft and human connection should not require lying to survive.",
            "pressure_and_dilemma": "Try to protect his business by spinning the reporter, OR tell the raw truth and risk letting Pacific Monthly dissect his life's work.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "suppressed_by_context",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Disarmed by Roman's uncalculated candor and Dennis's real coffee-shop success, while Hannah explicitly articulates its hard invariant (editorial autonomy).",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Firing at peak mutual honesty: Hannah keeps the ring flat and risks admitting genuine attraction alongside her professional boundary.",
                },
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Off-screen at the hotel, Tarek is actively spinning Roman's departure tonight to Gavin and Dennis.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "active_latent",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Off-screen clock nears midnight as Gavin prepares a chargeback and Tarek queues the alumni email blast.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman spotted her Nevada filings immediately", "Dennis held a real 12-minute conversation without scripts", "Tarek filed Apex Social LLC with Dante Morales three days ago", "Roman brought Dennis's torn-up opener script"],
                    "falsely_believes": ["Tarek's split is still waiting for Monday rather than firing tonight"],
                    "hides": ["How strongly she wants Roman to give her a reason to believe people actually change"],
                    "must_not_know": ["Tarek already mirrored the alumni CSV and is blasting it tonight", "Gavin just initiated a chargeback"],
                    "nested_tom": ["Hannah believes Roman thinks she still views him purely as a subject rather than a man she is genuinely drawn to."],
                },
                "npc_tarek": {
                    "knows": ["Gavin just filed a $4,000 bank chargeback after Tarek framed Roman as abandoning the Saturday floor", "His alumni blast announcing a 9:30 AM Sunday Apex Social session just hit 480 inboxes"],
                    "falsely_believes": ["Roman is completely blindsided sitting in a diner with a bar fling"],
                    "hides": ["The alumni email used Velvet's header styling to confuse past clients"],
                    "must_not_know": ["Hannah is a Pacific Monthly journalist", "Hannah already gave Roman the Apex Social LLC filing"],
                    "nested_tom": ["Tarek believes Dennis will panic and follow Gavin's refund before midnight."],
                },
                "npc_dennis": {
                    "knows": ["He succeeded at genuine unscripted conversation today", "Gavin just filed a $4,000 chargeback", "Tarek just sent an alumni email using Velvet branding announcing a 9:30 AM rival session"],
                    "falsely_believes": ["Roman is still at the diner unaware that the coup just launched"],
                    "hides": ["He deleted his own bank dispute tab after the coffee shop"],
                    "must_not_know": ["Hannah is an investigative journalist"],
                    "nested_tom": ["Dennis believes Valeria is the only person who knew which diner Roman drove to."],
                },
            },
            "cause_and_effect": "Beat 6 diner invite + Saturday floor -> Because Roman meets Hannah stripped of spin and exposes her filings calmly, she lays her Pacific Monthly feature and Tarek's LLC packet on the table -> Both covers dissolve into genuine adult tension right before midnight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Promise to kill the article out of sudden romantic chemistry or lecture him self-righteously.",
                    "original_chosen_reaction": "Admit openly that she likes him off-script AND simultaneously refuse to kill the piece, turning the ring flat on the table to force an honest answer.",
                    "new_light_reframe": "Elevates romantic tension into genuine adult intimacy where neither party surrenders self-respect.",
                    "voice_fingerprint_check": "Editorial sharpness paired with unguarded candor ('The Loneliness Invoice', 'draft one', 'soften my editor's headline').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected stillness—for the first time all weekend, not a single urge to steer the conversation with a rehearsed status pivot.",
                    "whole_life_pressure": "Saturday floor just ended with Gavin sulking beside Tarek; midnight approaching with his alumni list exposed.",
                    "sensory_perceptions": {
                        "sight": "Silver ring flat on pale Formica; Nevada state seal on the LLC sheet; Hannah's steady dark gaze above her chipped mug.",
                        "hearing": "Soft country guitar from the jukebox; muffled clatter of ceramic plates behind the diner counter.",
                        "touch_and_kinesthetics": "Warmth radiating from the mug; sticky red vinyl beneath his elbows.",
                        "smell": "Burnt diner coffee, bacon grease, faint lavender from Hannah's coat.",
                        "taste": "Sharp, slightly acidic dark roast.",
                    },
                    "triggered_memories": ["Standing in his father's quiet repair shop in Tucson watching him fix clocks no one else bothered with, completely absorbed without caring who watched."],
                    "emotions": {
                        "surface_emotion": "unmasked_quiet_attention",
                        "hidden_underlying_emotion": "fierce_clarity_and_unrehearsed_desire_to_be_seen_truly",
                    },
                    "needs": ["Answer Hannah without spin or self-pity", "Decide whether to let the journalist inside tomorrow morning's real workshop"],
                    "intentions": "Awaiting player move to answer Hannah's question.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_silver_ring_anchor pulling her past detached observer mode into genuine emotional investment, balanced by fierce professional self-respect.",
                    "whole_life_pressure": "Editor expecting her first 800-word lede by Monday morning; phone battery down to 14% in her tote.",
                    "sensory_perceptions": {
                        "sight": "Torn-up opener script beside the official state LLC filing; Roman's unhurried stillness.",
                        "hearing": "Nora's rubber soles squeaking past the pie case; low hum of neon.",
                        "touch_and_kinesthetics": "Chipped ceramic warming both palms; smooth silver rim just inches from her fingertips.",
                        "smell": "Coffee, cinnamon pie crust, faint cedar from Roman's jacket.",
                        "taste": "Strong diner coffee.",
                    },
                    "triggered_memories": ["Sitting across from her ex in Chicago realizing halfway through dinner that both of them were performing the versions of themselves they thought the other wanted."],
                    "emotions": {
                        "surface_emotion": "candid_controlled_intensity",
                        "hidden_underlying_emotion": "real_vulnerability_hoping_he_does_not_flinch",
                    },
                    "needs": ["Hear an answer that isn't a pitch", "Protect her journalistic independence without shutting down what is real between them"],
                    "intentions": "Hold silence until Roman declares what he is actually building tomorrow.",
                    "internal_monologue": "I shouldn't have told him I liked talking to him, not with a six-thousand-word draft due Monday. Except lying to a man who just laid a torn script and his silence on the table felt cheaper than telling the truth. Come on, Halek. Don't sell me—tell me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "trg_velvet_audit_clock pushing him into all-or-nothing execution now that the bridge is burned.",
                    "whole_life_pressure": "Paid $1,800 out of pocket for Sunday's 9:30 AM hotel conference suite; needs alumni RSVPs overnight.",
                    "sensory_perceptions": {
                        "sight": "Bulk-mailer progress bar hitting 480 sent; Gavin's screenshot of his initiated $4,000 chargeback.",
                        "hearing": "Inbox chime pinging twice with curious alumni replies.",
                        "touch_and_kinesthetics": "Warm laptop aluminum on his knees.",
                        "smell": "Stale takeout container on the nightstand.",
                        "taste": "Warm ginger ale.",
                    },
                    "triggered_memories": ["Swearing he would own the room by thirty-two."],
                    "emotions": {
                        "surface_emotion": "wired_triumph",
                        "hidden_underlying_emotion": "brittle_nerves_until_sunday_morning_fills",
                    },
                    "needs": ["Convert at least six local alumni for 9:30 AM tomorrow and keep Dennis isolated"],
                    "intentions": "Lock the Sunday suite and prepare to take the cohort cleanly.",
                    "internal_monologue": "Four hundred and eighty out the door, Gavin already called his bank, and Roman's eating midnight pie with his bar crush. By ten o'clock tomorrow there won't be a Velvet Workshop left to save.",
                    "offscreen_activity": "Launches the Velvet-branded alumni email blast announcing a 9:30 AM 'New Management' workshop after convincing Gavin to file a $4,000 bank chargeback.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_velvet_audit_clock hard invariant kicking in—fierce loyalty sparked because Roman treated him like an adult today.",
                    "whole_life_pressure": "Missed Roman twice on voicemail; rushing across town with Valeria in her car.",
                    "sensory_perceptions": {
                        "sight": "Pink neon sign of Peppermint Diner looming ahead through Valeria's windshield.",
                        "hearing": "Valeria cursing Tarek under her breath as she pulls into the curb spot.",
                        "touch_and_kinesthetics": "Phone gripped tight with the forwarded alumni coup email open on screen.",
                        "smell": "Leather car interior and rose perfume.",
                        "taste": "Dry winter-night air.",
                    },
                    "triggered_memories": ["Watching a good engineer get blindsided in a San Jose startup takeover because nobody warned him in time."],
                    "emotions": {
                        "surface_emotion": "urgent_alarm",
                        "hidden_underlying_emotion": "stubborn_loyalty_to_roman",
                    },
                    "needs": ["Warn Roman before midnight about Gavin's chargeback and Tarek's 9:30 AM email blast"],
                    "intentions": "Walk straight into Peppermint Diner with Valeria and show Roman the email.",
                    "internal_monologue": "Tarek actually told Gavin Roman ditched us to chase a woman at a bar—right after I finally had a real conversation for the first time in a year. Not on my watch.",
                    "offscreen_activity": "Forwards Tarek's coup email to his own inbox, intercepts Valeria outside the lounge to locate Roman, and pulls up outside Peppermint Diner.",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Furious that Tarek and Dante used her casino's name in the alumni blast without clearance.",
                    "whole_life_pressure": "Left her VIP floor mid-shift to track Roman down; hotel security will grill her if Dante starts poaching on property.",
                    "sensory_perceptions": {
                        "sight": "Roman sitting in the bright corner booth across from last night's brunette.",
                        "hearing": "Car door thudding shut beside the diner curb.",
                        "touch_and_kinesthetics": "Emerald trench coat belt knotted tight against the cool desert wind.",
                        "smell": "Diesel exhaust and diner grill onions.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Swearing she would never let Dante Morales run a scam near her floor again."],
                    "emotions": {
                        "surface_emotion": "sharp_controlled_fury",
                        "hidden_underlying_emotion": "suspicion_about_the_woman_in_the_booth",
                    },
                    "needs": ["Get Roman moving on Tarek's 9:30 AM ambush immediately"],
                    "intentions": "March into the diner right behind Dennis and confront the crisis.",
                    "internal_monologue": "Dante put our lounge name on a pirate email blast. Let's see what's so important inside this booth that Roman stopped answering his phone.",
                    "offscreen_activity": "Drives Dennis to Peppermint Diner after learning Tarek blasted the alumni list and heads straight for the diner entrance.",
                },
            ],
        },
        "screenplay_beat": {"script": s7},
        "player_handoff": {
            "active_dilemma": "Hannah put her Pacific Monthly feature, Tarek's LLC filing, and her real feelings on the table with one hard condition: no spin, no burying the piece.",
            "prompt": "How do you answer her and stake tomorrow morning's session?",
        },
    }
    beats.append((p7, b7))

    # =========================================================================
    # BEAT 8: Cliffhanger — The Midnight Invoice (Convergence of All 4 Triggers)
    # =========================================================================
    p8 = (
        "I leave the silver ring on Hannah's side of the table, tap Tarek's LLC printout once, and refuse to ask her "
        "to soften a single paragraph. Instead, I invite her straight into Sunday morning's final session on the record: "
        "\"Print the truth about what I built and what it broke. Sit in my penthouse at ten tomorrow morning with your recorder "
        "on the table. If I'm still running a routine, bury me. If Dennis walks out of there knowing how to be a real man instead "
        "of a parrot, put that in the piece too.\""
    )
    s8 = "\n".join([
        "INT. LATE-NIGHT VEGAS DINER - NIGHT",
        "",
        "Roman's fingertip lifts off the Nevada state seal. The silver ring stays untouched on Hannah's side of the Formica.",
        "",
        "ROMAN",
        f"Print the truth about what I built and what it broke. Sit in my penthouse at ten tomorrow morning with your recorder on the table. If I'm still running a routine, bury me. If Dennis walks out of there knowing how to be a real man instead of a parrot, put that in the piece too. {sc('N', 'rule_or_effect', 'trg_silver_ring_anchor', 75, {'activation_status': 'active -> firing', 'intensity_level': 'maximum_unscripted_trust_wager'}, 'Roman leaves the ring with Hannah and hands her an open microphone on the record', trigger_id='trg_silver_ring_anchor', targets=['npc_hannah', 'npc_valeria'])}",
        "",
        "Hannah holds dead still for three seconds, then lets out a short, surprised laugh and drops the silver ring neatly into her coat pocket.",
        "",
        "HANNAH",
        f"Either that's the bravest gamble I've seen in Clark County, or you're trying to break my poker face with pure reckless honesty. Ten a.m. Recorder on the center table. No quote approval, no soft edits. And I'm keeping the ring until the tape stops. {sc('M', 'person_or_agent', 'npc_hannah', 75, {'emotional': 'candid_conflicted -> committed_on_record', 'social_relational': 'accepts_sunday_10am_penthouse_invitation'}, 'Hannah accepts Roman on-record invitation and pockets silver ring as collateral')}",
        "",
        "The brass bell above the diner door jingles sharply. DENNIS hurries down the center aisle in his rumpled flannel, phone glowing in his fist. VALERIA follows two paces behind in a belted emerald trench coat, desert wind still clinging to her hair.",
        "",
        "DENNIS",
        f"Roman, I called twice. Gavin just filed a four-thousand-dollar chargeback with his bank! Tarek told him you ditched the floor to chase a woman at a bar, and then twenty minutes ago Tarek blasted your entire alumni list with a Velvet header announcing a 'New Management' seminar at nine-thirty tomorrow morning. Thirty minutes before ours! {sc('N', 'rule_or_effect', 'trg_velvet_audit_clock', 100, {'activation_status': 'active -> firing', 'intensity_level': 'coup_launched_930am_counter_workshop_and_gavin_chargeback'}, 'Tarek triggers alumni email blast and Gavin files chargeback before midnight', trigger_id='trg_velvet_audit_clock', targets=['npc_tarek', 'npc_dennis', 'npc_valeria'])}",
        "",
        "Dennis sets his lit phone down beside the sugar dispenser, showing Tarek's pirated alumni header.",
        "",
        "DENNIS",
        f"I deleted my own dispute tab after the coffee shop, Roman. I'm not letting him burn this down after today actually worked. Tell me what we do at nine-thirty. {sc('M', 'person_or_agent', 'npc_dennis', 75, {'location': 'vegas_diner', 'emotional': 'defiant_skeptical -> panicked_loyal', 'social_relational': 'commits_loyalty_to_roman_deletes_chargeback'}, 'Dennis rejects refund and warns Roman of Tarek coup')}",
        "",
        "Valeria doesn't look at Dennis's phone. She stops dead beside the red vinyl booth, gaze dropping from Hannah's face to the Pacific Monthly press pass clipped inside her open canvas tote and the Nevada LLC printout flat on the Formica.",
        "",
        "VALERIA",
        f"Hold everything. I know that face from the bar, and I sure as hell know what a Pacific Monthly press lanyard looks like. {sc('M', 'person_or_agent', 'npc_valeria', 75, {'location': 'vegas_diner', 'emotional': 'sharp_controlled_fury -> stunned_alarmed', 'knowledge_gained': 'hannah_is_pacific_monthly_journalist_investigating_velvet'}, 'Valeria spots Hannah press lanyard and Nevada LLC filing in the booth')}",
        "",
        "Hannah doesn't hide the tote. She rests one elbow calmly on the table, meeting Valeria's glare.",
        "",
        "HANNAH",
        "Hannah Cole, staff writer. Nice to meet you without the Rio anecdotes.",
        "",
        "VALERIA",
        f"Roman. Look at me. Tarek just hijacked your client list, stole my lounge's name for a nine-thirty pirate seminar, and your student's bank is already clawing back four grand. Please tell me you did not just invite a national magazine reporter into our penthouse twelve hours before your partner steals your company. {sc('N', 'rule_or_effect', 'trg_status_mirror', 75, {'activation_status': 'active -> firing', 'intensity_level': 'gavin_chargeback_plus_press_exposure_crisis'}, 'Gavin chargeback spikes trg_status_mirror while Valeria exposes Hannah press identity in front of Dennis', trigger_id='trg_status_mirror', targets=['npc_tarek', 'npc_dennis'])}",
        "",
        "Dennis blinks hard, turning slowly toward Hannah, then back to Roman.",
        "",
        "DENNIS",
        f"Wait... you're the woman from the bar last night? And you're writing a magazine story about us? {sc('W', 'group_or_faction', 'grp_velvet_cohort', 75, {'alert_level': 'crisis_split_and_press_exposure', 'resources': 'gavin_4000_chargeback_initiated'}, 'All four narrative threads collide inside the diner booth at midnight')}",
    ])
    b8 = {
        "turn_metadata": {
            "beat_id": 8,
            "scene_title": "The Midnight Invoice",
            "location_id": "loc_vegas_diner",
            "in_world_timestamp": "2026-10-24T23:52:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026 | 11:52 PM UTC",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances +12m monotonically from 23:40:00Z to 23:52:00Z; diner booth location continuous.",
            "why_cut_here": "Cuts on the exact razor-edge convergence: Hannah accepts the on-record 10 AM invite, Dennis reports Gavin's chargeback and Tarek's 9:30 AM coup blast, and Valeria blows Hannah's Pacific Monthly press identity wide open in front of Dennis.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Valeria wants Roman to shut down press exposure and crush Tarek; Dennis wants to know if his vulnerability is about to be printed in a magazine; Hannah wants to see if Roman honors his open-mic promise under fire.",
                    "what_if_they_fail": "If Roman revokes Hannah's invite to appease Valeria, he breaks the silver-ring truth pact; if he keeps her without protecting Dennis's dignity, Dennis feels used all over again.",
                    "why_now": "Tarek's rival seminar starts in nine and a half hours, Gavin's chargeback is live, and Hannah's press identity just exploded across the booth.",
                },
                "value_charge_flip": "breakthrough intimacy: + -> collided with business coup and press exposure",
                "active_opposition_and_clock": "9:30 AM Sunday Apex Social coup (9h 38m away) + Gavin's $4,000 chargeback + Valeria's VIP turf panic + Dennis's sudden fear of being exposed in print.",
                "someone_behaves_badly": "Valeria bursts into the booth and publicly outs Hannah's press credentials in front of Dennis without waiting for Roman to speak.",
            },
            "core_problem": "IS: Authentic trust with Hannah, loyalty from Dennis, and survival against Tarek's coup are now crashing head-on inside one diner booth. SHOULD: Roman wants to survive tomorrow morning without betraying either Dennis's privacy or his own word to Hannah.",
            "pressure_and_dilemma": "Honor the 10 AM open-mic invitation to Hannah (risking Valeria walking away and Dennis feeling exposed in print), OR rescind the invitation under pressure (proving Tarek and Hannah's worst suspicions right).",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_status_mirror",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis"],
                    "interaction_or_collision": "Spikes sharply on Gavin's $4,000 chargeback; meanwhile Dennis's loyalty holds until Hannah's press identity threatens to trigger a fresh breach of trust.",
                },
                {
                    "trigger_id": "trg_hannah_tell_tracker",
                    "status": "active_latent",
                    "targets": ["npc_hannah"],
                    "interaction_or_collision": "Re-arms as a live test: Hannah watches closely to see if Roman folds under Valeria's panic or holds steady without running a smooth spin.",
                },
                {
                    "trigger_id": "trg_silver_ring_anchor",
                    "status": "firing",
                    "targets": ["npc_hannah", "npc_valeria"],
                    "interaction_or_collision": "Hannah pocketed the ring as collateral for Sunday 10 AM; Valeria's explosive interruption triggers the third-party collision clause right in front of Dennis.",
                },
                {
                    "trigger_id": "trg_velvet_audit_clock",
                    "status": "firing",
                    "targets": ["npc_tarek", "npc_dennis", "npc_valeria"],
                    "interaction_or_collision": "Climax timer engaged: Tarek's 9:30 AM counter-workshop beats Roman's 10:00 AM slot by thirty minutes while Gavin's chargeback hits the books.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": ["Roman invited her on the record at 10 AM Sunday", "Tarek just launched a 9:30 AM counter-workshop using stolen alumni emails", "Gavin filed a $4,000 chargeback", "Dennis deleted his dispute tab because Roman's unscripted coaching actually worked", "Valeria now knows she writes for Pacific Monthly"],
                    "falsely_believes": ["Valeria will pressure Roman into immediately cancelling tomorrow's open-mic invite"],
                    "hides": ["She has zero intention of humiliating Dennis in print; she sees Dennis as the human heartbeat of the story"],
                    "must_not_know": ["How many alumni have actually RSVP'd to Tarek's 9:30 AM suite so far"],
                    "nested_tom": ["Hannah believes Dennis thinks she is there to mock him like she mocked his opener at the bar."],
                },
                "npc_valeria": {
                    "knows": ["Hannah Cole is a staff writer for Pacific Monthly", "Tarek blasted the alumni list using Velvet and her lounge's reputation for a 9:30 AM rival seminar", "Gavin initiated a $4,000 chargeback"],
                    "falsely_believes": ["Roman carelessly walked into a journalist trap while distracted by attraction"],
                    "hides": ["She hasn't fully closed the door on cutting Roman loose if press blowback threatens her casino job"],
                    "must_not_know": ["Roman intentionally invited Hannah to sit on the record knowing who she was"],
                    "nested_tom": ["Valeria believes Roman thinks she came here purely out of loyalty rather than self-preservation over her casino floor."],
                },
                "npc_dennis": {
                    "knows": ["Gavin filed a chargeback", "Tarek launched a 9:30 AM coup seminar", "The woman who caught his opener last night is Hannah Cole, a magazine writer sitting in Roman's booth"],
                    "falsely_believes": ["His humiliating bar failure might end up printed under his real name in a national magazine"],
                    "hides": ["Sudden spike of dread after feeling genuinely proud of himself just an hour ago"],
                    "must_not_know": ["Roman invited Hannah specifically so she could see Dennis's real unscripted growth"],
                    "nested_tom": ["Dennis believes Hannah remembers him only as the nervous guy reciting a canned line."],
                },
                "npc_tarek": {
                    "knows": ["Four alumni already RSVP'd to his 9:30 AM suite", "Gavin's bank dispute is submitted"],
                    "falsely_believes": ["Roman is still clueless at a diner with a tourist from the bar"],
                    "hides": ["He promised Dante Morales half of Sunday's upsell revenue to pay for the suite"],
                    "must_not_know": ["Hannah is a Pacific Monthly journalist", "Dennis warned Roman and stayed loyal", "Valeria is furious over the lounge name usage"],
                    "nested_tom": ["Tarek believes Roman will wake up at 9 AM to an empty roster."],
                },
            },
            "cause_and_effect": "Beat 7 diner reckoning -> Because Roman invites Hannah on the record for Sunday 10 AM, she pockets the silver ring as collateral -> Dennis and Valeria burst in with Tarek's 9:30 AM coup blast and Gavin's chargeback, and Valeria exposes Hannah's press identity in front of Dennis, locking Chunk 1 on an explosive four-way cliffhanger.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Scramble to hide her press lanyard or apologize defensively to Valeria.",
                    "original_chosen_reaction": "Introduce herself cleanly by full name and title with dry humor ('without the Rio anecdotes') and wait to see whether Roman holds his nerve.",
                    "new_light_reframe": "Proves Hannah refuses to play small or hidden, putting the moral test squarely back on Roman.",
                    "voice_fingerprint_check": "Crisp journalist self-possession ('Hannah Cole, staff writer', 'Clark County', 'until the tape stops').",
                },
                {
                    "character_id": "npc_valeria",
                    "obvious_cliche_reaction": "Pull Roman politely into the hallway to whisper about the press pass.",
                    "original_chosen_reaction": "Call out the Pacific Monthly lanyard straight across the Formica table with full Vegas turf panic.",
                    "new_light_reframe": "Creates an immediate, unmanageable collision between Dennis's privacy, Valeria's survival, and Roman's word to Hannah.",
                    "voice_fingerprint_check": "Fast, high-stakes hospitality bluntness ('clawing back four grand', 'pirate seminar').",
                },
                {
                    "character_id": "npc_dennis",
                    "obvious_cliche_reaction": "Blindly cheer Roman on regardless of a reporter sitting there.",
                    "original_chosen_reaction": "Show fierce adult loyalty over Tarek's coup, then instantly freeze when he realizes the woman from the bar is writing a magazine piece.",
                    "new_light_reframe": "Protects Dennis's humanity—loyalty does not erase a normal person's terror of public humiliation.",
                    "voice_fingerprint_check": "Plainspoken urgency shifting into stunned disbelief.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_roman",
                    "entity_type": "human",
                    "unconscious_effects": "Every room-management instinct firing simultaneously, yet grounded by the stark choice between running an old damage-control script or standing by what he just promised.",
                    "whole_life_pressure": "Nine hours and thirty-eight minutes until Tarek's 9:30 AM counter-seminar opens; $4,000 chargeback already in motion.",
                    "sensory_perceptions": {
                        "sight": "Dennis's lit phone showing the pirated Velvet email header; Valeria's trench coat still trembling slightly from the breeze; Hannah's calm elbow planted beside the Pacific Monthly lanyard.",
                        "hearing": "Diner door settling shut; jukebox fading between songs; Dennis's stunned question hanging over the booth.",
                        "touch_and_kinesthetics": "Cold vinyl edge beneath his palms; bare skin on his left ring finger.",
                        "smell": "Night desert wind, rose perfume, burnt diner coffee.",
                        "taste": "Bitter coffee lingering on his tongue.",
                    },
                    "triggered_memories": ["Walking onstage at his very first Vegas bootcamp five years ago when the projector died and he had to hold twenty men with nothing but an unscripted story."],
                    "emotions": {
                        "surface_emotion": "razor_alert_stillness",
                        "hidden_underlying_emotion": "fierce_determination_not_to_betray_either_dennis_or_himself",
                    },
                    "needs": ["Protect Dennis's dignity immediately", "Hold his word to Hannah while countering Tarek's 9:30 AM ambush and keeping Valeria onside"],
                    "intentions": "Awaiting player move to launch Chunk 2.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "trg_silver_ring_anchor and trg_hannah_tell_tracker locked in tandem: watching every syllable Roman speaks next to see if he folds under heat.",
                    "whole_life_pressure": "Phone down to 11%; this scene alone just doubled the stakes of her Pacific Monthly feature.",
                    "sensory_perceptions": {
                        "sight": "Dennis's startled face; Valeria's glare; Tarek's pirated email glowing on Dennis's phone.",
                        "hearing": "Valeria's sharp indictment; Dennis realizing who she is.",
                        "touch_and_kinesthetics": "Weight of Roman's silver ring tucked warm inside her coat pocket.",
                        "smell": "Cool desert air rushing in from the door, sharp perfume.",
                        "taste": "Cold coffee.",
                    },
                    "triggered_memories": ["A source in Reno who begged her to promise anonymity only after his own boss walked into the restaurant."],
                    "emotions": {
                        "surface_emotion": "unflappable_reporter_calm",
                        "hidden_underlying_emotion": "protective_empathy_for_dennis_and_fierce_curiosity_about_roman",
                    },
                    "needs": ["See whether Roman stands by his 10 AM invitation now that Valeria is screaming", "Keep Dennis from thinking she is a vulture"],
                    "intentions": "Let Roman speak first before clarifying her ground rules on student anonymity.",
                    "internal_monologue": "Look at Dennis—he actually deleted his dispute tab and drove across Vegas to warn Roman. That kid isn't a punchline, he's the whole story. Now let's see if Halek holds his nerve with a VIP host breathing fire over his shoulder.",
                },
                {
                    "character_id": "npc_dennis",
                    "entity_type": "human",
                    "unconscious_effects": "Sudden whiplash between newfound pride and sharp fear of being turned into magazine clickbait.",
                    "whole_life_pressure": "Works at a mid-sized San Jose engineering firm where HR Googles employees; cannot afford his real name tied to a pickup-artist expose.",
                    "sensory_perceptions": {
                        "sight": "Hannah's press lanyard inside her canvas tote; the torn-up opener script lying right next to it on the Formica.",
                        "hearing": "Valeria saying 'national magazine reporter.'",
                        "touch_and_kinesthetics": "Damp palms pressing against his flannel hem as he grips the booth back.",
                        "smell": "Diner grease and strong rose perfume.",
                        "taste": "Dry panic.",
                    },
                    "triggered_memories": ["A coworker in Santa Clara getting roasted for a week after a cringe LinkedIn post went viral."],
                    "emotions": {
                        "surface_emotion": "stunned_dread",
                        "hidden_underlying_emotion": "fear_of_being_used_again_just_when_he_trusted_roman",
                    },
                    "needs": ["Immediate assurance his real name and job aren't about to be scorched in print", "A real plan to beat Tarek at 9:30 AM"],
                    "intentions": "Demand a straight answer from Roman right now before deciding whether to stay.",
                    "internal_monologue": "Wait a second—that's my torn opener script right next to her press badge. I drove across town to save Roman's business, and he's handing my worst night in Vegas to a magazine writer?",
                },
                {
                    "character_id": "npc_valeria",
                    "entity_type": "human",
                    "unconscious_effects": "Self-protective Vegas survival reflex firing at maximum heat after spotting the press lanyard.",
                    "whole_life_pressure": "Casino compliance would suspend her on the spot if her VIP room ended up named in a national magazine expose.",
                    "sensory_perceptions": {
                        "sight": "Pacific Monthly lanyard; Nevada LLC papers; Roman's empty ring finger.",
                        "hearing": "Hannah's cool, unbothered introduction.",
                        "touch_and_kinesthetics": "Trench belt cinched tight; fingertips pressing into the top of the red vinyl booth.",
                        "smell": "Coffee and cold night wind.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Her former floor manager getting quietly fired in 2023 forty-eight hours after a magazine profile mentioned off-book VIP comps."],
                    "emotions": {
                        "surface_emotion": "incandescent_alarm",
                        "hidden_underlying_emotion": "real_fear_of_losing_her_strip_career_over_roman_gamble",
                    },
                    "needs": ["Keep her casino lounge completely out of Hannah's article", "Force Roman to choose between surviving Sunday morning and entertaining a journalist"],
                    "intentions": "Demand Roman shut the journalist out right now or lose her backing for Sunday.",
                    "internal_monologue": "Pacific Monthly. Not a local blog—Pacific Monthly. If my lounge ends up in a six-thousand-word hit piece next to Dante Morales and a pickup bootcamp, I'm cleaning resumes by Tuesday. Fix this right now, Roman.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tarek",
                    "entity_type": "human",
                    "unconscious_effects": "Flush with early momentum, blind to the converging counter-storm.",
                    "whole_life_pressure": "Needs to print fresh workbooks at a 24-hour FedEx before 8 AM.",
                    "sensory_perceptions": {
                        "sight": "Fifth alumni RSVP landing in his Apex Social inbox.",
                        "hearing": "Dante Morales laughing over speakerphone.",
                        "touch_and_kinesthetics": "Cool hotel headboard behind his shoulders.",
                        "smell": "Cold takeout and cologne.",
                        "taste": "Flat soda.",
                    },
                    "triggered_memories": ["Feeling invisible behind Roman's shadow during last spring's sold-out seminar."],
                    "emotions": {
                        "surface_emotion": "cocky_momentum",
                        "hidden_underlying_emotion": "thin_wire_tension_over_sunday_attendance",
                    },
                    "needs": ["Confirm Gavin shows up at 9:30 AM as social proof for the returning alumni"],
                    "intentions": "Text Gavin the suite number and sleep four hours before the coup.",
                    "internal_monologue": "Five alumni locked in already, plus Gavin bringing a fresh grudge. Roman won't even know the floor moved until ten o'clock.",
                    "offscreen_activity": "Confirms the 9:30 AM conference suite room number with Dante Morales and texts Gavin the private address for Sunday morning.",
                },
            ],
        },
        "screenplay_beat": {"script": s8},
        "player_handoff": {
            "active_dilemma": "Valeria just outed Hannah as a Pacific Monthly reporter in front of Dennis right as Dennis delivered news of Gavin's chargeback and Tarek's 9:30 AM rival seminar.",
            "prompt": "With all three staring at you across the diner booth at midnight, how do you protect Dennis, answer Valeria, and hold your ground with Hannah before Sunday's 9:30 AM clash?",
        },
    }
    beats.append((p8, b8))

    return beats


def main() -> None:
    seed = json.loads(SEED_PATH.read_text(encoding="utf-8"))
    engine = RPGStateEngine(seed)
    for ent in engine.entities.values():
        ent.setdefault("history", [])
    beats = build_beats(seed)

    total_visible_words = 0
    total_words_with_notes = 0

    for idx, (player_input, beat_json) in enumerate(beats, start=1):
        v = validate_beat(beat_json, engine, player_input=player_input)
        print(
            f"Beat {idx:02d} ({beat_json['turn_metadata']['scene_title']}): "
            f"ok={v.ok} errors={len(v.errors)} warnings={len(v.warnings)} metrics={v.metrics}"
        )
        if v.errors:
            for err in v.errors:
                print(f"  ERROR: {err}")
        if v.warnings:
            for warn in v.warnings:
                print(f"  WARN:  {warn}")
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {idx} produced warnings: {v.warnings}"

        rec = engine.apply_beat(player_input, beat_json)
        total_visible_words += rec["visible_words"]
        total_words_with_notes += rec["total_words_with_notes"]

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "CHUNK_01_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=2,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_02_handoff.md",
    )

    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active", "suppressed")
    ]
    summary = {
        "scenario_id": engine.scenario_id,
        "beats": engine.beat_count,
        "visible_words": total_visible_words,
        "total_words_with_notes": total_words_with_notes,
        "active_triggers_count": len(active_triggers),
        "all_triggers": {tid: tr.status for tid, tr in engine.triggers.items()},
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "qa_items": qa_info["total_qa_items"],
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_01.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "screenplay": str(sp_info["out_path"]),
            "benchmark_qa": str(qa_info["out_path"]),
            "chunk_02_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 01 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
