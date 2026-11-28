#!/usr/bin/env python3
"""Build Chunk 1 (Beats 1-8) for Scenario 02: The Fourth Wall Rehearsal.

Loads the scenario seed into RPGStateEngine, validates every beat with
validate_beat() (asserting 0 errors and 0 warnings), folds all inline W/M/N
state changes and conditional triggers, and exports:
  - world_state.json
  - beats.jsonl
  - CHUNK_01_SCREENPLAY.fountain
  - benchmark_qa.jsonl
  - chunk_02_handoff.md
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

SEED_PATH = REPO_ROOT / "rpg_rollouts/seeds/02_broadway_avant_garde_director.json"
OUT_DIR = REPO_ROOT / "rpg_rollouts/02_broadway_avant_garde_director"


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
    """Format a guaranteed-valid inline state_change JSON object for screenplay_beat.script."""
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
    """Return 8 sequential (player_input, beat_json) pairs for Chunk 1."""

    # =========================================================================
    # BEAT 1: Wed Nov 4, 2026 - 21:15:45 UTC (45 seconds)
    # Opening move from seed; tests trg_lighter_candor firing + Daniel's pushback
    # =========================================================================
    p1 = seed["opening_player_move"]
    script1 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT",
        "",
        "One crisp brass click cuts across the loft. Fluorescent work-lights hum above white spike tape.",
        "",
        f'Simone halts mid-sentence, shoulders dropping half an inch as Julian stops beside her taped mark. {sc("N", "rule_or_effect", "trg_lighter_candor", 50, {"activation_status": "active -> firing", "intensity_level": "high_after_runthrough"}, "Julian clicked the brass lighter once in quiet proximity on stage", trigger_id="trg_lighter_candor", targets=["npc_simone"])}',
        "",
        "SIMONE",
        "You swore you would leave that lighter in your coat during full runs.",
        f'If I let the real silence in, Julian, the scene stops sounding pretty and starts sounding like my mother in a hospital parking lot. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "electrified_defensive -> raw_resentful_candor", "psychological_defense": "polished_stage_mask -> stripped_by_cue"}, "Brass lighter cue dropped her polished deflection mid-monologue")}',
        "You know what I mean. Do not look at my hands like you just tuned a violin.",
        "",
        "In row four, Daniel snaps his red pen onto his legal pad and stands.",
        "",
        "DANIEL",
        "Wait. Hold the floor. We were ten lines from the turn, Julian, and she was finally landing the meter.",
        f'If you have an adjustment for Act Two, give it from the house where the playwright can actually hear what you are rewriting. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "territorial_suspicious -> openly_combative", "knowledge_gained": "Witnessed Julian using the brass lighter at close range to interrupt Simone mid-monologue"}, "Julian ignored him in row four and whispered directly on the spike tape")}',
        "",
        "SIMONE",
        "He was not rewriting your cadence, Daniel. I was lying through my teeth on the second stanza and everybody in the loft could smell it.",
        "Well, everybody except you, because you are still mourning three pages of exposition that died yesterday.",
        "",
        "DANIEL",
        "Those three pages told an audience why the sister stayed in the house, Simone. Without them you are just standing in a pool of light waiting for a cue click.",
        "I am asking a reasonable question. Why is a director standing eight inches from his lead actress with a prop lighter at nine-fifteen at night?",
        "",
        "Static pops overhead from the lighting booth.",
        "",
        "CLAIRE (OVER MIC)",
        f'Nine-sixteen, folks. Equity hard out is eleven sharp, and we still have the cross with Rafael on page sixty-four. {sc("W", "location", "loc_rehearsal_stage", 10, {"atmosphere": "focused_runthrough -> taut_standoff"}, "Claire logged the interruption on the Equity sheet")}',
        "For the record, Daniel, the yellow cut pages went out in yesterday's packet with producer sign-off. Nobody lost them.",
        "",
        "DANIEL",
        "Producer sign-off means Martha read a cover memo in a town car, Claire, not that the play works.",
        "And it still does not answer why private method notes are happening onstage while the author sits in row four like an usher.",
        "",
        "Simone turns her face two degrees toward Julian, voice dropping low enough that row four catches only the rhythm.",
        "",
        "SIMONE",
        "Look at him. He thinks you are ruining his masterpiece to feed your ego.",
        "Tell me something honest while my armor is still on the floor, Julian. Did you click that thing to save Act Two, or just to prove you still can?",
    ])

    beat1 = {
        "turn_metadata": {
            "beat_id": 1,
            "scene_title": "One Brass Click",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-04T21:15:45Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "45 seconds",
            "calendar_check": "Advances monotonically +45s from 2026-11-04T21:15:00Z (Wednesday night rehearsal); spatial continuity matches seed positions.",
            "why_cut_here": "Enters at the brass click and cuts right when Simone turns the candor cue back on Julian as a direct challenge in front of Daniel.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants unguarded truth from Simone; Daniel wants transparent authority over his script; Simone wants Julian to prove his method is craft and not vanity.",
                    "what_if_they_fail": "Act Two stays glossy and dead fourteen days before previews, and Daniel builds a formal grievance.",
                    "why_now": "The brass lighter cue just fired in plain sight of the playwright and stage manager with under two hours until Equity cutoff.",
                },
                "value_charge_flip": "director_control: + -> publicly_contested",
                "active_opposition_and_clock": "Daniel policing offstage/onstage boundaries from row four + Claire's 11:00 PM Equity hard out + Martha's hidden 72-hour ultimatum.",
                "someone_behaves_badly": "Simone skewers Daniel's attachment to his cut pages in front of the booth while Julian deliberately freezes Daniel out of row four.",
            },
            "core_problem": "IS: Julian's conditioning cue cracks Simone's glossy mask instantly, producing raw truth laced with resentment. SHOULD: Daniel insists rehearsal belong to transparent text craft, and Simone insists real vulnerability cannot be unilateral.",
            "pressure_and_dilemma": "Previews open in 14 days and none of them can walk off a Broadway lead or premiere without career fallout. Julian must either double down on his method in front of an increasingly hostile playwright or retreat to polite conventional notes that leave Act Two lifeless.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "firing",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Elapsed >6h since 14:00 plant, no press or Equity rep present; fires cleanly on the single brass click. Simone retains full wit and challenges Julian directly rather than turning pliable.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "No offstage boundary crossed yet (this happened onstage at 9:15 PM), so the 24h inquiry clock does not fire yet, but Daniel's suspicion spikes and Claire logs the timestamp.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "The lighter click dropped her stage mask instantly",
                        "Daniel hates Julian's late-night private notes",
                        "She asked Julian on Monday to cut the three explanatory pages",
                    ],
                    "falsely_believes": [
                        "Julian is purely pushing her for a Tony-caliber Act Two climax",
                    ],
                    "hides": [
                        "She turned down a lucrative streaming series just to feel real onstage flow again",
                        "She half-craves the sudden stillness the lighter produces even while resenting the lever",
                    ],
                    "must_not_know": [
                        "Lead producer Martha Rosen gave Julian 72 hours to lock Act Two or face replacement",
                        "Daniel secretly taped part of Tuesday's rehearsal argument",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel thinks Julian unilaterally hacked his pages for ego",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Julian cut three of his favorite pages yesterday without consulting him",
                        "Julian just stopped Simone with a single brass lighter click and whispered on her mark",
                    ],
                    "falsely_believes": [
                        "Julian is turning his play into an ego-driven psychological stunt",
                    ],
                    "hides": [
                        "He secretly taped part of Tuesday's rehearsal argument on his phone",
                    ],
                    "must_not_know": [
                        "Simone actually asked Julian to cut the explanatory monologue herself",
                        "Martha gave Julian a private 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Daniel believes Claire thinks he is being territorial rather than protective of the cast",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Equity hard out is 11:00 PM sharp",
                        "Yesterday's yellow cut pages arrived with Martha's office sign-off",
                        "Julian stopped the run at 9:15 PM with his brass lighter",
                    ],
                    "falsely_believes": [
                        "Daniel's friction is mostly standard playwright-versus-director opening anxiety",
                    ],
                    "hides": [
                        "She noticed Simone's shoulders drop instantaneously at the lighter click and flagged it mentally",
                    ],
                    "must_not_know": [
                        "Daniel secretly taped Tuesday's rehearsal",
                        "Martha's 72-hour firing threat against Julian",
                    ],
                    "nested_tom": [
                        "Claire believes Julian assumes she will overlook grey-area rehearsal tactics as long as the clock stays under 11 PM",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "The Act Two run just stopped abruptly on the green-room monitor",
                        "Daniel raised his voice about Julian standing inches from Simone with a lighter",
                    ],
                    "falsely_believes": [
                        "Julian has already written off Rafael's scene as secondary to Simone's solo aria",
                    ],
                    "hides": [
                        "He has been rehearsing alternative timing for his downstage cross to steal focus back",
                    ],
                    "must_not_know": [
                        "The mechanics of the brass lighter cue",
                        "Martha's 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone thinks he is merely a warm body to bounce Act Two off",
                    ],
                },
            },
            "cause_and_effect": "Opening move (Julian clicks the brass lighter and whispers on Simone's mark while ignoring Daniel) -> Because of that, Simone's polished grief collapses into sharp unguarded candor and Daniel erupts from row four -> Irreversible consequence: the brass lighter is now explicitly named aloud on the rehearsal floor in front of Daniel and Claire.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Breaks down crying into Julian's chest or meekly whispers 'I will try harder.'",
                    "original_chosen_reaction": "Drops the polish involuntarily, snaps at Daniel to defend the cut without exposing her own request, then turns the raw candor directly back at Julian like a scalpel.",
                    "new_light_reframe": "Shows her mind is completely intact; the trigger strips politeness, not intelligence or pride.",
                    "voice_fingerprint_check": "Short, stinging, tactile phrases ('hospital parking lot', 'tuned a violin') unique to Simone's stage-honed clarity.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Screams obscenities and storms out of the theater immediately.",
                    "original_chosen_reaction": "Keeps his voice clipped and forensic, pinning the lighter click into the public record while testing Claire's neutrality.",
                    "new_light_reframe": "Positions Daniel as a serious institutional threat rather than a jealous cartoon.",
                    "voice_fingerprint_check": "Craft-and-record vocabulary ('meter', 'cover memo in a town car', 'usher') unmistakably Daniel.",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Stays silent or lectures Julian morally over the intercom.",
                    "original_chosen_reaction": "Drops the exact clock minute and union paperwork fact over the god-mic, keeping both men inside procedural rails.",
                    "new_light_reframe": "Establishes Claire as the neutral fulcrum whose timestamp ledger decides careers.",
                    "voice_fingerprint_check": "Dry, logistical, zero-adjective booth cadence ('Nine-sixteen, folks', 'yellow cut pages').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Heightened adrenaline from Martha Rosen's hidden 72-hour ultimatum colliding with genuine hunger to hear Simone hit real unscripted stillness.",
                    "whole_life_pressure": "Three unread texts from Martha's associate buzzing silent in his trouser pocket since 8:40 PM.",
                    "sensory_perceptions": {
                        "sight": "White spike tape under harsh overhead fluorescents; Simone's pupils steady three feet away; Daniel rising in row four.",
                        "hearing": "The metallic echo of the lighter cap, Claire's crisp intercom static, the low hum of Hell's Kitchen traffic through the freight windows.",
                        "touch_and_kinesthetics": "Warm brass edges of the lighter in his palm; the draft off the wing curtains.",
                        "smell": "Stage dust, cold paper coffee cups, faint cedar from Simone's wool sweater.",
                        "taste": "Bitter espresso residue from an hour ago.",
                    },
                    "triggered_memories": ["His first off-Broadway workshop where an actress thanked him on opening night and never spoke to him again."],
                    "emotions": {
                        "surface_emotion": "composed_surgical_stillness",
                        "hidden_underlying_emotion": "wired_urgency",
                    },
                    "needs": ["Unlock Act Two honestly before Friday", "Keep Daniel from blowing up the room"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "trg_lighter_candor just fired: her practiced vocal armor fell away before conscious consent could catch it, leaving her both exposed and fiercely lucid.",
                    "whole_life_pressure": "Her agent left a voicemail at 7:00 PM asking if she is certain about walking away from a six-figure streaming pilot pickup that closes Monday.",
                    "sensory_perceptions": {
                        "sight": "The glint of tarnished brass against Julian's knuckles; Daniel's red pen stabbing air in row four.",
                        "hearing": "That single click still ringing under the fluorescent hum; her own voice coming out lower and drier than she meant.",
                        "touch_and_kinesthetics": "Heat rising up her collarbones; the grit of taped Marley flooring under her worn rehearsal boots.",
                        "smell": "Lighter fluid trace, wool, lemon lozenge on her own breath.",
                        "taste": "Sharp honey-menthol from the throat drop she chewed before places.",
                    },
                    "triggered_memories": [
                        "Standing outside Beth Israel hospital at 2 AM at nineteen trying not to sound theatrical when her uncle asked how her mother was doing.",
                        "Week two of rehearsal when Julian first clicked that lighter in an empty room and she finished a speech without checking her reflection once.",
                    ],
                    "emotions": {
                        "surface_emotion": "stinging_lucid_defiance",
                        "hidden_underlying_emotion": "unsettled_relief_mixed_with_wounded_pride",
                    },
                    "needs": ["Reclaim parity with Julian right now", "Keep Daniel from restoring those dead explanatory pages"],
                    "intentions": "Force Julian to drop his cool observer posture and answer whether he cares about the play or only his leverage over her.",
                    "internal_monologue": "Goddamn it, my shoulders dropped before my brain even heard the lid shut. That pisses me off more than Daniel hovering in row four. Still, I was faking the second stanza, and Julian knew it before I did. If he wants me naked onstage without the gloss, he does not get to stay behind glass.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Territorial grief over his cut pages colliding with genuine dread that Julian's method crosses ethical lines on his name.",
                    "whole_life_pressure": "His sister's mortgage co-sign paperwork needs notarization before Friday noon, and this play's Broadway royalty advance is the only cushion he has.",
                    "sensory_perceptions": {
                        "sight": "Julian's back turned squarely to row four; Simone leaning in despite herself; Claire's silhouette behind booth glass.",
                        "hearing": "The low murmur onstage he cannot quite parse; Claire's tinny god-mic cutting across his objection.",
                        "touch_and_kinesthetics": "The stiff edge of his legal pad pressing his thumb; cold theater folding-chair vinyl behind his knees.",
                        "smell": "Old plush seat fabric, dry-erase marker from the callboard, wet wool from the rainy avenue.",
                        "taste": "Stale peppermint from a tin in his jacket.",
                    },
                    "triggered_memories": [
                        "An actor at Steppenwolf ten years ago crying in a stairwell after a 'genius' director humiliated him into a standing ovation.",
                        "Tuesday night when he hit record on his phone inside his coat pocket after Julian kept Simone twenty minutes past break.",
                    ],
                    "emotions": {
                        "surface_emotion": "clipped_procedural_indignation",
                        "hidden_underlying_emotion": "gnawing_fear_that_his_cut_pages_actually_were_weaker",
                    },
                    "needs": ["Put Julian's private lighter cue on the official room record", "Stop the rehearsal from sliding into a closed cult of two"],
                    "intentions": "Force Julian to direct out loud in front of the full room and watch Claire's reaction closely.",
                    "internal_monologue": "He did not even glance at row four. Walks straight onto her mark, clicks a piece of brass like a dog trainer, and she snaps at me over my own dialogue. Something in that room is tilted off its axis, and Martha is too busy chasing previews to look.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic stage-manager reflex to protect both the Equity contract and the show's opening schedule without playing therapist.",
                    "whole_life_pressure": "Her cat has a 7:30 AM vet follow-up in Astoria tomorrow, so any post-11 PM overtime destroys her sleep.",
                    "sensory_perceptions": {
                        "sight": "Two figures close on center spike tape through angled booth glass; red LEDs on her stop-clock reading 21:16.",
                        "hearing": "Stage pickup mic feeding Simone's sharp edge straight into her headset.",
                        "touch_and_kinesthetics": "Cool aluminum intercom toggle under her thumb; sore lower back from six hours on a drafting stool.",
                        "smell": "Warm electronics from the dimmer rack and lukewarm chamomile tea.",
                        "taste": "Flat herbal tea.",
                    },
                    "triggered_memories": [
                        "A 2023 revival shut down for three days by Equity over an undocumented 'intimacy exercise' nobody logged.",
                    ],
                    "emotions": {
                        "surface_emotion": "deadpan_operational_calm",
                        "hidden_underlying_emotion": "sharp_watchful_unease",
                    },
                    "needs": ["Keep rehearsal strictly inside Equity rules and under the 11:00 PM hard out", "Document every anomaly cleanly"],
                    "intentions": "Remind everyone of the clock and wait to see whether Julian pulls the room back into legitimate craft.",
                    "internal_monologue": "Nine-sixteen and Daniel is already swinging at the yellow pages. Fine, standard week-three bloodsport. What I do not love is how Simone went dead still the exact millisecond Julian snapped that lighter. I am writing down the time and keeping my pencil sharp.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded pride at being parked offstage while Julian lavishes micro-attention on Simone.",
                    "whole_life_pressure": "Subletting a cramped fourth-floor walk-up in Washington Heights whose landlord wants November rent cleared Friday.",
                    "sensory_perceptions": {
                        "sight": "His own yellow script pages highlighted in green on a scuffed green-room table; the flickering wall monitor.",
                        "hearing": "Daniel's sharp challenge and Claire's god-mic rattling the tiny speaker above the mirror.",
                        "touch_and_kinesthetics": "Restless heel bouncing against the chair rung.",
                        "smell": "Burnt drip coffee and radiator dust.",
                        "taste": "Salty pretzel crumbs.",
                    },
                    "triggered_memories": ["Being cut to two lines in a workshop showcase three years ago while the lead soaked up all the notes."],
                    "emotions": {
                        "surface_emotion": "tight_jawed_impatience",
                        "hidden_underlying_emotion": "hungry_fear_of_being_replaceable",
                    },
                    "needs": ["Get called onto the floor and force Julian to look at him as an equal force in Act Two"],
                    "intentions": "Stay wired by the door so he enters on the first syllable of his name.",
                    "internal_monologue": "Nine-sixteen and they are still fighting over her monologue while my cross sits untouched. If Julian calls me out there tonight, I am not giving him polite blocking.",
                    "offscreen_activity": "Rafael closes his script, paces to the green-room door, and listens intently to the stage monitor speaker while rolling his shoulders loose.",
                },
            ],
        },
        "screenplay_beat": {"script": script1},
        "player_handoff": {
            "active_dilemma": "Simone has thrown your own candor cue back at you in a whisper only you can hear, while Daniel stands in row four demanding public transparency and Claire watches the clock from the booth.",
            "prompt": "What do you say or do next?",
        },
    }

    # =========================================================================
    # BEAT 2: Wed Nov 4, 2026 - 21:19:00 UTC (+3 min 15 sec)
    # Julian pockets the lighter, steps off the tape, and plants NEW TRIGGER #1
    # (trg_spike_tape_mirror) publicly with Claire logging it + calls Rafael out!
    # =========================================================================
    p2 = (
        'I step back off the spike tape just far enough to look legal from row four, pocket the lighter, '
        'and propose a rehearsal compact out loud where Claire can log it: '
        '"From tonight until tech, whenever Rafael enters on the downstage cross before Simone finishes her breath, '
        'neither of you may touch or raise your voice above a whisper; whoever breaks the silence first owes the other '
        'one unguarded biographical truth in the wings before the next entrance." '
        'Then I call Rafael out of the green room to run the scene immediately.'
    )
    script2 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT",
        "",
        f'Julian steps three paces back off the white tape and drops the brass lighter deep into his coat pocket. {sc("W", "object", "obj_brass_lighter", 25, {"spatial_location": "julian_coat_pocket", "physical_condition": "closed_silent"}, "Julian pocketed the lighter in full view of row four and the booth")}',
        "",
        "JULIAN",
        f"""From tonight until tech, whenever Rafael enters on the downstage cross before Simone finishes her breath, neither of you may touch or raise your voice above a whisper; whoever breaks the silence first owes the other one unguarded biographical truth in the wings before the next entrance. {sc("N", "rule_or_effect", "trg_spike_tape_mirror", 75, {"name": "The Whisper-Debt Rehearsal Compact", "activation_status": "active", "condition": "Whenever Rafael enters on the Act Two downstage cross before Simone finishes her breath, both actors must hold whisper volume and zero physical contact; whoever breaks silence first owes the other one unguarded biographical truth in the wings before the next entrance.", "exceptions": ["Suspended during producer walk-throughs, Equity union audits, or technical stops called by Claire"], "hard_invariants": ["Both actors retain full agency to refuse publicly or step off the mark; turns private candor into live dramatic pressure without removing consent"], "intensity_driver": "Escalates with proximity under work-lights and Rafael's competitive hunger to match Simone", "cooldown_or_timer_hours": 12.0, "targets": ["npc_simone", "npc_rafael"]}, "Julian publicly proposed and logged the whisper-debt rehearsal compact", trigger_id="trg_spike_tape_mirror", targets=["npc_simone", "npc_rafael"])}""",
        "",
        "The green-room door swings wide before Julian finishes Rafael's name. Rafael strides into the light, script folded in his back pocket.",
        "",
        "DANIEL",
        "Hold on. Claire, please tell me you are writing that sentence down verbatim on the daily report.",
        f'We are not rehearsing a truth-or-dare basement party, Julian. You are weaponizing personal confessions between two cast members to goose a scene you already cut. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "openly_combative -> cold_record_keeper", "cognitive_beliefs": "Convinced Julian is running escalating psychological games on the cast"}, "Heard Julian lay down the whisper-debt compact openly")}',
        "",
        "CLAIRE (OVER MIC)",
        "Logged as a voluntary vocal-restraint improvisation, nine-nineteen. Zero physical contact required.",
        "Equity rules say any actor can pass on personal disclosure exercises at any time without penalty. Simone, Rafael, speak up for the booth mic if you are opting out.",
        "",
        "Rafael stops six feet from Simone, glancing from Daniel's legal pad to Julian's coat pocket, then smiling without much warmth.",
        "",
        "RAFAEL",
        f'I am in. Honestly, Daniel, I have spent four days walking on from stage right like a coat rack waiting for her aria to wrap. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "hungry_insecure -> razor_competitive", "social_relational": "accepts_compact_to_claim_equal_status"}, "Rafael seized the compact as his chance to seize center focus")}',
        "If whispering six inches from the star without touching her is what puts my heartbeat back in Act Two, put my initials on the sheet.",
        "",
        "SIMONE",
        "Charming. Listen to him, Julian. You tossed one shiny rule on the floor and already he thinks he can crowd my breath.",
        "Do not misread me, Daniel. I do not need rescuing from a vocal rule. I can hold silence longer than anyone in this building.",
        "",
        "She steps deliberately onto her center mark, pulling her yellow pages flat against her thigh.",
        "",
        "SIMONE",
        f'I will take your compact, Julian, on one clean rider Claire can also log. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "raw_resentful_candor -> calculating_engaged", "artistic_flow": "blocked_by_pride -> coiled_competitive_readiness"}, "Accepted the compact while demanding reciprocal exposure from Julian")}',
        "If this thing actually catches fire tonight, you stop hiding behind the table. You tell the room why you have been sweating Friday like your rent depends on it.",
        "",
        "DANIEL",
        "Friday? Tech does not even start until Monday, Simone. What is happening Friday?",
        "",
        "RAFAEL",
        "Good question. Places, everybody, or are we talking all night?",
    ])

    beat2 = {
        "turn_metadata": {
            "beat_id": 2,
            "scene_title": "The Whisper-Debt Compact",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-04T21:19:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 9:19 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 minutes 15 seconds",
            "calendar_check": "Advances monotonically +195s from 21:15:45Z to 21:19:00Z; Rafael moves from green_room to rehearsal_stage.",
            "why_cut_here": "Cuts the instant both actors opt in on the record and Simone's counter-rider accidentally brushes near Martha Rosen's hidden Friday deadline.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to channel Simone's resentment and Rafael's hunger into electric restraint; Simone wants reciprocal skin in the game from Julian; Daniel wants a union-reportable line crossed.",
                    "what_if_they_fail": "If Simone refuses, Julian's method collapses in front of the cast; if she wins the rider, Julian risks exposing Martha's 72-hour ultimatum.",
                    "why_now": "Claire just asked both actors on the booth mic whether they consent, locking the new rule into the room's social contract.",
                },
                "value_charge_flip": "room_coalition: two_vs_one -> four_corner_chessboard",
                "active_opposition_and_clock": "Daniel documenting every word for Equity + Simone's sharp instinct sniffing out Julian's Friday panic + 11:00 PM hard out.",
                "someone_behaves_badly": "Rafael openly dismisses Simone's monologue as an 'aria' while using Daniel's protest to climb over her status.",
            },
            "core_problem": "IS: Julian designs a legally clean, voluntary restraint rule that weaponizes pride and proximity without violating Equity text. SHOULD: Daniel believes rehearsal games coerce actors, while Simone demands Julian stop treating himself as exempt from the rules he invents.",
            "pressure_and_dilemma": "Both actors know refusing looks cowardly in front of their co-star, so pride locks them onto the floor. Julian gets his laboratory, but Simone just attached a public counter-hook aimed straight at the secret he cannot reveal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Inside 6h cooldown from Beat 1 (21:15) and pocketed by Julian; residual sharpness lingers in Simone's candor, not a fresh firing.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Claire's vocal-restraint consent check keeps the rule technically legal onstage, frustrating Daniel and pushing him to watch for any offstage slip.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "Newly planted and formally opted into by both targets; arms the next Act Two run-through.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian pocketed the lighter and introduced the whisper-debt compact publicly",
                        "Rafael accepted eagerly to steal center gravity",
                        "Julian has been unusually wired about Friday's schedule",
                    ],
                    "falsely_believes": [
                        "Julian's tension about Friday is probably an investor preview or Tony-buzz whisper, not an ultimatum to fire him",
                    ],
                    "hides": [
                        "She is half-thrilled that Rafael finally showed teeth because polite scene partners bore her to death",
                    ],
                    "must_not_know": [
                        "Martha Rosen's 72-hour replacement threat against Julian",
                        "Daniel's secret Tuesday audio recording",
                    ],
                    "nested_tom": [
                        "Simone believes Julian thinks she will blink first rather than owe Rafael a real confession",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Claire logged Julian's whisper-debt rule as voluntary",
                        "Simone noticed Julian sweating Friday",
                    ],
                    "falsely_believes": [
                        "Simone accepted the compact because Julian has already rattled her judgment",
                    ],
                    "hides": [
                        "He is mentally comparing Julian's wording against Actors' Equity safe-workplace bulletins",
                    ],
                    "must_not_know": [
                        "Simone requested the monologue cut herself",
                        "Martha Rosen's 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Daniel believes Rafael thinks sucking up to Julian will expand his Act Two footprint",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Both Simone and Rafael verbally opted in on the record at 9:19 PM",
                        "Simone flagged something unusual about Friday",
                    ],
                    "falsely_believes": [
                        "Julian has the room back under legitimate artistic control for now",
                    ],
                    "hides": [
                        "She wrote down Julian's exact whisper-debt phrasing in her personal backup notebook, not just the clean summary",
                    ],
                    "must_not_know": [
                        "Daniel's secret Tuesday audio recording",
                        "Martha Rosen's 72-hour firing threat",
                    ],
                    "nested_tom": [
                        "Claire believes Daniel will escalate to Martha the second Julian slips past 11 PM or takes a rule offstage",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "The exact terms of trg_spike_tape_mirror",
                        "Simone just rattled Julian slightly by mentioning Friday",
                    ],
                    "falsely_believes": [
                        "Julian invented the rule mainly to jolt Simone, giving Rafael an unguarded opening to outplay them both",
                    ],
                    "hides": [
                        "He already plans to enter two beats early on the cross to test Simone's breath control",
                    ],
                    "must_not_know": [
                        "The brass lighter's conditioning history",
                        "Martha's 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone thinks he is too eager to win a silence contest against her",
                    ],
                },
            },
            "cause_and_effect": "Simone challenges Julian's unilateral control -> Because of that, Julian pockets the lighter and widens the leverage into a logged two-actor whisper-debt compact with Rafael -> Irreversible consequence: trg_spike_tape_mirror is now live on the floor, Rafael is armed with ambition, and Simone has put Julian's Friday secret on Daniel's radar.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Hesitates nervously and asks if the rule is allowed.",
                    "original_chosen_reaction": "Walks out before his cue finishes, mocks his own sidelined blocking as a 'coat rack', and snaps up the compact to put Simone on the defensive.",
                    "new_light_reframe": "Turns Rafael from background co-star into a live rival force with his own agenda.",
                    "voice_fingerprint_check": "Blunt, kinetic, casting-savvy edge ('coat rack', 'put my initials on the sheet').",
                },
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Rejects the exercise angrily or submits silently.",
                    "original_chosen_reaction": "Accepts out of fierce craft pride while attaching a public counter-rider aimed straight at Julian's hidden Friday anxiety.",
                    "new_light_reframe": "Shows she plays Julian's own game at grandmaster level.",
                    "voice_fingerprint_check": "Crisp, wry, surgical ('one clean rider', 'hold silence longer than anyone in this building').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Takes Daniel's side or refuses to log the rule.",
                    "original_chosen_reaction": "Translates Julian's psychological trap into spotless Equity language while forcing explicit vocal opt-in on the mic.",
                    "new_light_reframe": "Highlights how thin the legal line is between brilliant directing and sanctionable conduct.",
                    "voice_fingerprint_check": "Compact procedural precision ('voluntary vocal-restraint improvisation, nine-nineteen').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Thrill of watching a room re-center around a clean structural rule competing with sudden unease that Simone noticed his Friday tension.",
                    "whole_life_pressure": "His phone vibrates once inside his jacket again; Martha's office never texts at nine-twenty unless a board member is panicking.",
                    "sensory_perceptions": {
                        "sight": "Rafael and Simone squaring off across six feet of scuffed floor; Daniel scribbling furiously in row four.",
                        "hearing": "Claire's headset click; the squeak of Rafael's rubber boot heels on tape.",
                        "touch_and_kinesthetics": "The weight of the brass lighter settled in his coat pocket.",
                        "smell": "Fresh sweat, radiator heat, cheap copy-paper toner from the yellow revisions.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["His old mentor at Yale saying that the cleanest trap is the one both actors ask to step inside."],
                    "emotions": {
                        "surface_emotion": "cool_architectural_poise",
                        "hidden_underlying_emotion": "sharp_alertness_at_simones_rider",
                    },
                    "needs": ["Keep Friday's ultimatum buried", "Test whether the compact unlocks genuine onstage truth"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Lingering afterglow of trg_lighter_candor keeps her unusually candid and impatient with polite masks.",
                    "whole_life_pressure": "Her streaming agent's Monday deadline makes every wasted rehearsal hour feel like lighting money on fire.",
                    "sensory_perceptions": {
                        "sight": "Rafael's bright hungry grin; Julian's hand leaving his coat pocket empty.",
                        "hearing": "The slight scratch of Daniel's pen four rows out; Claire's dry voice overhead.",
                        "touch_and_kinesthetics": "Yellow script edges crisp against her palm; cool air along her forearms.",
                        "smell": "Rafael's cedar cologne cutting through the loft dust.",
                        "taste": "Faint lemon from her throat drop.",
                    },
                    "triggered_memories": ["Watching Julian pace the empty aisle during Monday's lunch break counting days on his fingers."],
                    "emotions": {
                        "surface_emotion": "amused_combative_poise",
                        "hidden_underlying_emotion": "electric_curiosity_about_what_rafael_and_julian_will_break_first",
                    },
                    "needs": ["Win the silence standoff", "Pull Julian out from behind his bulletproof screen"],
                    "intentions": "Outlast Rafael on the cross and force Julian to owe the room a real answer by 11 PM.",
                    "internal_monologue": "Nice pivot, Julian. Pocket the lighter, hand Claire clean union phrasing, and sic Rafael on my breathing. Fine. I saw you staring at Friday's call sheet twice yesterday like a man reading an eviction notice. Let us see how brave you stay when the floor actually heats up.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Ambition to stop being treated as Simone's supporting scenery driving him to accept high personal exposure.",
                    "whole_life_pressure": "November rent check clears Friday morning; Broadway reviews for this role decide his next three years.",
                    "sensory_perceptions": {
                        "sight": "Center tape bright under the overhead rigs; Simone's steady gaze sizing him up.",
                        "hearing": "Daniel's sharp protest dying out behind him.",
                        "touch_and_kinesthetics": "Warmth in his forearms; loose posture hiding coiled timing.",
                        "smell": "Floor wax and stale green-room coffee clinging to his cuffs.",
                        "taste": "Salt and black coffee.",
                    },
                    "triggered_memories": ["A conservatory scene partner who cried for real only when Rafael stopped giving her polite pauses."],
                    "emotions": {
                        "surface_emotion": "loose_confident_swagger",
                        "hidden_underlying_emotion": "razor_hunger_to_match_simones_gravity",
                    },
                    "needs": ["Force Simone to break silence first", "Make Julian direct *him*, not just her"],
                    "intentions": "Crowd her breath two beats early on the downstage cross and make her blink.",
                    "internal_monologue": "She called it a shiny rule because she already knows it works. Good. Four nights of standing upstage like a lamp post ends right now. I am walking into her breath early and seeing what falls out.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Growing conviction that Julian's brilliance is structurally indistinguishable from coercion.",
                    "whole_life_pressure": "Sister's closing documents due Friday noon; he cannot afford a stalled production, yet cannot swallow watching his play hijacked.",
                    "sensory_perceptions": {
                        "sight": "Both actors stepping onto the tape while Julian stands safely back in the dark.",
                        "hearing": "Simone saying 'Friday' with surgical precision.",
                        "touch_and_kinesthetics": "Pen cap clicking steadily under his thumb.",
                        "smell": "Dusty velvet seats.",
                        "taste": "Dry mouth from talking over the loft.",
                    },
                    "triggered_memories": ["Julian's voice on Tuesday's audio clip telling Simone that polite actors die unremembered."],
                    "emotions": {
                        "surface_emotion": "frosty_skepticism",
                        "hidden_underlying_emotion": "alarmed_watchfulness",
                    },
                    "needs": ["Find out what Julian is hiding about Friday", "Catch verifiable proof if Julian pushes past 11 PM or offstage"],
                    "intentions": "Sit back down in row four, log every time stamp, and wait for Julian to overreach.",
                    "internal_monologue": "Claire gave him legal cover, and both of them walked straight into it out of vanity. Wait until eleven. Men like Julian never stop when the clock says stop. And what the hell is happening Friday?",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward keeping the cast safe without killing a legitimately electric room.",
                    "whole_life_pressure": "Early morning vet visit in Astoria means she is enforcing 11:00 PM to the second tonight.",
                    "sensory_perceptions": {
                        "sight": "Rafael moving to the stage-right tape; Daniel settling back in row four with his pad angled toward the aisle.",
                        "hearing": "Muted footsteps crossing Marley floor.",
                        "touch_and_kinesthetics": "Pencil balanced neatly against her callbook margin.",
                        "smell": "Warm lighting console dust.",
                        "taste": "Cool water from her thermos.",
                    },
                    "triggered_memories": ["Her first union mentor telling her: 'Log what they actually say, not what they claim they meant.'"],
                    "emotions": {
                        "surface_emotion": "impartial_efficiency",
                        "hidden_underlying_emotion": "quiet_admiration_for_simones_counter_move",
                    },
                    "needs": ["Keep both actors clearly consenting", "Hold the 11:00 PM hard out without exception"],
                    "intentions": "Call places cleanly and track every minute until 11:00 PM.",
                    "internal_monologue": "Simone just turned his own lever sideways in twelve words. Smart woman. Everybody opted in on mic, nobody is touching, and we have a hundred minutes left on the clock. Let us see if this actually fixes Act Two.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script2},
        "player_handoff": {
            "active_dilemma": "Both actors have locked into your Whisper-Debt Compact, Rafael is coiled to crowd Simone's mark, and Simone has put your hidden Friday pressure right in Daniel's line of sight.",
            "prompt": "How do you run the next stretch of rehearsal before the 11:00 PM Equity cutoff?",
        },
    }

    # =========================================================================
    # BEAT 3: Wed Nov 4, 2026 - 22:52:00 UTC (+1 hour 33 minutes)
    # 5th take under dimmed work-lights; trg_spike_tape_mirror FIRES live!
    # Real creative flow erupts, Rafael loses the whisper wager, Daniel pushes back hard.
    # =========================================================================
    p3 = (
        "I let them run the Act Two confrontation four times straight until 10:52 PM, then during the fifth take "
        "I click the work-light dimmer down thirty percent myself and stay silent in the wings while Rafael crowds "
        "Simone's downstage mark early."
    )
    script3 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - NIGHT",
        "",
        f'The overhead work-lights sink thirty percent into amber shadow. Sweat shines along Rafael\'s temple as he steps onto Simone\'s downstage tape two beats early. {sc("W", "location", "loc_rehearsal_stage", 25, {"lighting": "bright_fluorescent -> dimmed_amber_70pct", "atmosphere": "taut_standoff -> electric_creative_flow"}, "Julian dimmed the work-lights during the fifth straight take at 10:52 PM")}',
        "",
        "Neither moves back. Six inches separate their wool sleeves. Simone holds her breath on the dead count.",
        "",
        "RAFAEL (WHISPERING)",
        f'You left the porch light off on purpose. You wanted me to miss the step and break my neck before you had to say goodbye. {sc("N", "rule_or_effect", "trg_spike_tape_mirror", 75, {"activation_status": "active -> firing", "intensity_level": "peak_fifth_take_proximity"}, "Rafael crowded the mark early under whisper-restraint and broke silence half a beat ahead of Simone", trigger_id="trg_spike_tape_mirror", targets=["npc_simone", "npc_rafael"])}',
        "",
        "That line is not in Daniel's script. In row four, Daniel's red pen stops dead above his pad.",
        "",
        "SIMONE (WHISPERING)",
        f'No. I turned the switch off because I could not stand watching you look back at the house like you were waiting to be forgiven. {sc("M", "person_or_agent", "npc_simone", 75, {"artistic_flow": "coiled_competitive_readiness -> authentic_unscripted_flow", "emotional": "calculating_engaged -> stunned_electric_presence"}, "Genuine improvisational stillness broke through her polished defense on take five")}',
        "Keep your coat on. Stay out of the hallway.",
        "",
        "For five full seconds nobody in the loft coughs, shifts, or turns a page. Rafael blinks first, exhaling a dry laugh under his breath.",
        "",
        "RAFAEL",
        f'Damn it. I broke half a beat before you did. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "razor_competitive -> shaken_exhilarated", "social_relational": "owes_simone_biographical_truth_in_wings"}, "Lost the whisper-debt wager while hitting his deepest honesty of rehearsal")}',
        "I know the deal. Wings, before we pack. Do not grin like that, Simone, you felt the floor drop too.",
        "",
        "CLAIRE (OVER MIC)",
        "Ten-fifty-five. Five minutes to Equity hard out. Bring work-lights back to full, please, Julian. Safety code.",
        "",
        "The fluorescents snap bright. Daniel walks briskly up the center aisle straight past Julian toward the stage-manager stairs.",
        "",
        "DANIEL",
        "Call it now, Claire. We are five minutes out and he is already dimming house rigs from the wings without booth clearance.",
        f'And before anyone confuses adrenaline with genius, half of that exchange was ad-libbed off my text because you ran them ragged for ninety minutes. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "cold_record_keeper -> rattled_defensive_fury", "cognitive_beliefs": "Terrified the improvised cut played stronger than his original pages"}, "Watched the cut scene catch undeniable theatrical fire without his restored monologue")}',
        "",
        "SIMONE",
        "Wait a second. You just sat through the first real forty seconds this play has had in three weeks, Daniel, and your note is about the dimmer switch?",
        "",
        "DANIEL",
        "My note is about consent, equity hours, and an unauthorized offstage confession Rafael apparently still owes you in the wings after ten-fifty-five.",
        f'Check the booth clock, Julian. Keep this rehearsal running one minute past eleven, or pull anyone into a corner off the clock, and Martha gets more than an email tomorrow. She gets Tuesday\'s audio too. {sc("M", "person_or_agent", "npc_daniel", 50, {"knowledge_gained": "Explicitly warned Julian about Tuesday audio", "social_relational": "open_hostility_toward_julian"}, "Daniel revealed he holds Tuesday audio to force an immediate 11 PM halt")}',
        "",
        "CLAIRE (OVER MIC)",
        f'Hold everything. Did you just say audio, Daniel? Recording inside an Equity rehearsal room without written cast consent is a union violation all by itself. {sc("M", "person_or_agent", "npc_claire", 50, {"emotional": "impartial_efficiency -> sharp_procedural_alarm", "knowledge_gained": "Learned Daniel secretly recorded Tuesday rehearsal"}, "Daniel let slip that he holds audio from Tuesday")}',
        "",
        "DANIEL",
        "It was a voice memo of my own pages running late in the back row, Claire. Keep the lights up and sign the sheet at eleven.",
    ])

    beat3 = {
        "turn_metadata": {
            "beat_id": 3,
            "scene_title": "Five Minutes to Eleven",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-04T22:52:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 10:52 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 33 minutes",
            "calendar_check": "Advances monotonically +93m from 21:19:00Z to 22:52:00Z (five takes; finishes around 22:55 inside beat); 5 minutes left to 11:00 PM Equity cutoff.",
            "why_cut_here": "Cuts right after genuine creative flow erupts AND Daniel lets slip Tuesday's secret audio while drawing a bright 11:00 PM line.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants the fifth take to crack real silence open; Daniel wants the rehearsal stopped before offstage confessions cross into coercion; Claire wants strict union compliance from both men.",
                    "what_if_they_fail": "If Julian crosses 11:00 PM or pushes offstage, Daniel triggers a formal Equity/producer review backed by Tuesday's audio.",
                    "why_now": "Five minutes remain before the 11:00 PM hard out, Rafael just lost the whisper-debt wager, and the scene genuinely worked.",
                },
                "value_charge_flip": "creative_breakthrough: absent -> undeniable (but institutional_safety: thin -> armed_tripwire)",
                "active_opposition_and_clock": "5 minutes to 11:00 PM Equity hard out + Daniel's revealed Tuesday audio clip + Claire's sharp scrutiny of BOTH Daniel and Julian.",
                "someone_behaves_badly": "Daniel minimizes an undeniable artistic breakthrough out of bruised authorship pride and brandishes a secret rehearsal recording as a club.",
            },
            "core_problem": "IS: The manipulative compact paradoxically unlocked the most authentic, unscripted creative flow of the entire rehearsal process. SHOULD: Daniel insists a compromised process invalidates the art, while Simone refuses to let him bury the first honest forty seconds she has felt in weeks.",
            "pressure_and_dilemma": "Rafael owes Simone an unguarded truth under the compact right as the 11:00 PM siren approaches. Stepping offstage after sign-off could deepen the real connection or hand Daniel the exact two-witness Equity trigger he needs.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Only 1.6h elapsed of 6h cooldown and lighter stayed pocketed; yet Simone reached real flow through live partner tension rather than the lighter cue.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "active_latent",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Escalating sharply at 10:55 PM; Daniel explicitly arms the threat with Tuesday's audio. Any offstage boundary crossed with two witnesses now fires the 24h review.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "firing",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "Fires cleanly on take five: Rafael enters early, holds whisper range, breaks silence half a beat first, and now owes Simone one unguarded biographical truth before the next entrance.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Take five produced authentic, unscripted onstage flow without the brass lighter",
                        "Rafael lost the silence wager and owes her one unguarded truth",
                        "Daniel secretly recorded audio on Tuesday night",
                    ],
                    "falsely_believes": [
                        "Daniel's panic is purely about losing control of his script text",
                    ],
                    "hides": [
                        "For forty seconds onstage she forgot her streaming offer, the critics, and even Julian's lighter",
                    ],
                    "must_not_know": [
                        "Martha Rosen's 72-hour firing ultimatum against Julian",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel knows deep down that the cut scene played better than his missing pages",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "The improvised take stunned the room",
                        "Claire now knows he has Tuesday audio and flagged it as a potential union breach",
                    ],
                    "falsely_believes": [
                        "Julian is planning to push the cast past 11:00 PM to exploit their exhaustion",
                    ],
                    "hides": [
                        "The real reason he snapped is that Simone's unscripted line cut deeper than the three pages he fought to keep",
                    ],
                    "must_not_know": [
                        "Simone asked Julian to cut those three pages herself",
                        "Martha's 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Daniel believes Claire will still have to report Julian if Julian crosses an offstage line after 11 PM",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Daniel possesses a Tuesday recording he claims was a voice memo of his own pages",
                        "Julian dimmed the work-lights himself without booth clearance at 10:52 PM",
                        "Take five genuinely solved the dead spot in Act Two",
                    ],
                    "falsely_believes": [
                        "Both Julian and Daniel will cool off once she signs the 11:00 PM sheet",
                    ],
                    "hides": [
                        "She is documenting BOTH Julian's dimmer move and Daniel's admitted audio clip in her backup log",
                    ],
                    "must_not_know": [
                        "Martha Rosen's 72-hour firing ultimatum",
                    ],
                    "nested_tom": [
                        "Claire believes Daniel slipped by mentioning the tape aloud because his pride got stung by the improvisation",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He broke silence first and owes Simone a biographical truth",
                        "Daniel secretly taped Tuesday rehearsal",
                        "That forty-second run felt real in a way nothing else this month has",
                    ],
                    "falsely_believes": [
                        "Julian planned the dimmer drop specifically to make Rafael blink first",
                    ],
                    "hides": [
                        "He is unsettled by how much he wants to run the scene again despite hating being managed",
                    ],
                    "must_not_know": [
                        "Martha's 72-hour ultimatum",
                        "Simone asked for the page cuts herself",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone thinks he will try to wiggle out of paying his whisper debt",
                    ],
                },
            },
            "cause_and_effect": "Julian runs four exhausting takes and dims the lights on take five -> Because of that, trg_spike_tape_mirror fires into genuine creative flow, Rafael breaks half a beat first, and Daniel panics enough to reveal his Tuesday audio clip -> Irreversible consequence: the cast tasted real flow, Rafael owes a truth, and Claire now knows Daniel taped Tuesday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Gets angry at losing or turns instantly romantic toward Simone.",
                    "original_chosen_reaction": "Laughs dryly, owns the loss immediately, and points out that Simone felt the floor drop too.",
                    "new_light_reframe": "Shows genuine artistic hunger competing with ego rather than cheap jealousy.",
                    "voice_fingerprint_check": "Quick, physical, unpretentious ('felt the floor drop too', 'Wings, before we pack').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Admits Julian is a genius and tears up his own pages.",
                    "original_chosen_reaction": "Hides his bruised craft ego behind safety code and Equity rules, accidentally overplaying his hand by citing Tuesday's tape.",
                    "new_light_reframe": "Humanizes his blind spot while raising the institutional stakes sharply.",
                    "voice_fingerprint_check": "Crisp, litigious defense ('ad-libbed off my text', 'voice memo of my own pages').",
                },
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Ignores Daniel's slip about the recording.",
                    "original_chosen_reaction": "Immediately nails Daniel on union recording rules even while calling Julian on safety lights.",
                    "new_light_reframe": "Proves Claire is nobody's ally except the contract and the truth.",
                    "voice_fingerprint_check": "Exact, unsentimental booth shorthand ('Safety code', 'written cast consent').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Rare, clean creative high from watching unscripted presence catch fire without touching his lighter, immediately colliding with alarm over Daniel's Tuesday tape.",
                    "whole_life_pressure": "Five minutes until the Equity hard out; Martha's 72-hour clock is now down to forty-eight hours.",
                    "sensory_perceptions": {
                        "sight": "Harsh fluorescents snapping back across Simone's flushed face; Daniel marching up the aisle.",
                        "hearing": "Claire's headset warning; the faint buzz of a dimming ballast cooling down.",
                        "touch_and_kinesthetics": "Warm metal dimmer slider still tingling on his fingertips.",
                        "smell": "Warm wool, sweat, ozone from the overhead rigs.",
                        "taste": "Dry tongue after ninety minutes without water.",
                    },
                    "triggered_memories": ["Tuesday night's sharp argument after nine-thirty when he told Simone polite actors never survive preview week."],
                    "emotions": {
                        "surface_emotion": "watchful_unflinching_quiet",
                        "hidden_underlying_emotion": "exhilaration_crossed_with_cold_calculation",
                    },
                    "needs": ["Protect the artistic breakthrough", "Decide how to handle Simone's rider and Daniel's tape after 11:00 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine artistic flow just overrode her habitual armor without any brass lighter click, disrupting her neat narrative that Julian is only a manipulator.",
                    "whole_life_pressure": "Her streaming offer suddenly feels hollow compared to those forty seconds under dimmed amber lights.",
                    "sensory_perceptions": {
                        "sight": "Rafael wiping his brow with his sleeve; Daniel's stiff back near the booth stairs.",
                        "hearing": "The sudden sterile crack of full work-lights; Claire calling out Daniel's tape.",
                        "touch_and_kinesthetics": "Alive warmth in her fingers; steadiness in her knees after ninety minutes on her feet.",
                        "smell": "Cedar, dust, rain leaking faintly around the alley fire door.",
                        "taste": "Clean air, no lozenge left.",
                    },
                    "triggered_memories": ["Her first standing ovation at twenty-three in a ninety-seat basement theater when she forgot the audience existed."],
                    "emotions": {
                        "surface_emotion": "fierce_protective_clarity",
                        "hidden_underlying_emotion": "startled_gratitude_she_refuses_to_hand_julian_for_free",
                    },
                    "needs": ["Hold onto the truth they just found", "Find out what Julian is going to do once the clock strikes eleven"],
                    "intentions": "Collect Rafael's owed truth cleanly and press Julian on his own honesty after sign-out.",
                    "internal_monologue": "Forty seconds. I did not check my pitch, I did not check row four, and I did not need his goddamn lighter. And Daniel wants to talk about the dimmer switch because he heard what just happened to his precious third page. Still, Julian is not off the hook. He still owes me Friday.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Mixed thrill of hitting real depth and sudden caution after hearing Daniel mention Tuesday's tape and Martha.",
                    "whole_life_pressure": "Cannot afford to get dragged into a union shutdown on his first Broadway principal contract.",
                    "sensory_perceptions": {
                        "sight": "Simone's eyes bright under the returned fluorescents; Daniel gripping his legal pad.",
                        "hearing": "Claire snapping back at Daniel over the god-mic.",
                        "touch_and_kinesthetics": "Shirt damp between his shoulder blades; pulse steadying.",
                        "smell": "Sweat and stage tape adhesive.",
                        "taste": "Dry salt on his lip.",
                    },
                    "triggered_memories": ["His agent warning him on opening day of rehearsal: 'Stay clean of director drama until your name is above the fold.'"],
                    "emotions": {
                        "surface_emotion": "wry_sportsmanlike_cool",
                        "hidden_underlying_emotion": "wary_career_self_preservation",
                    },
                    "needs": ["Pay his whisper debt without looking weak", "Keep his own Equity record spotless"],
                    "intentions": "Pack up on time at 11:00 PM, pay Simone her truth in the corridor, and keep his eyes wide open around Julian.",
                    "internal_monologue": "Best forty seconds I have acted since grad school, bar none. I do not even care that she beat me by half a breath. What I do care about is Daniel throwing around the words Equity and tape five minutes before sign-out. Keep your head sharp, Rafa.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Stung pride over hearing an improvised line outperform his drafted monologue, masked immediately as righteous safeguarding.",
                    "whole_life_pressure": "Financial dependence on this Broadway run colliding with genuine fear of losing artistic authorship.",
                    "sensory_perceptions": {
                        "sight": "Simone defending the ad-lib without blinking; Julian motionless in the wings.",
                        "hearing": "Claire rebuking his recording over the public speaker.",
                        "touch_and_kinesthetics": "Phone heavy in his breast pocket; slick sweat on his palm.",
                        "smell": "Cold rain blowing down the freight corridor.",
                        "taste": "Metallic bite of anger.",
                    },
                    "triggered_memories": ["Writing those three cut pages at four in the morning after his father's funeral."],
                    "emotions": {
                        "surface_emotion": "rigid_righteous_control",
                        "hidden_underlying_emotion": "raw_humiliation_and_dread",
                    },
                    "needs": ["Regain leverage after Claire's rebuke", "Document any post-11 PM offstage overreach by Julian"],
                    "intentions": "Wait for the 11:00 PM sign-out and watch the backstage corridor like a hawk.",
                    "internal_monologue": "Stupid to mention Tuesday's audio over Claire's open mic. Fine, call it a script memo and shut up. Wait until eleven. Look at Julian hovering by the wings already. He cannot leave Simone alone once the lights go off, and when he proves me right, Martha will listen.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Heightened vigilance now that both playwright and director are bending rules from opposite sides.",
                    "whole_life_pressure": "Must clear the loft by 11:10 PM to catch the N train back to Astoria.",
                    "sensory_perceptions": {
                        "sight": "Red clock ticking to 22:56; Daniel stiff beside the stairs.",
                        "hearing": "Muted clatter of backpacks starting offstage.",
                        "touch_and_kinesthetics": "Clipboard edge resting on her forearm.",
                        "smell": "Dry paper and hot tungsten fixtures.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["A nasty Equity arbitration in 2024 that turned entirely on who stood outside the door at 11:05 PM."],
                    "emotions": {
                        "surface_emotion": "crisp_commanding_calm",
                        "hidden_underlying_emotion": "weary_frustration_at_brilliant_men_playing_chicken",
                    },
                    "needs": ["Sign every actor out cleanly at 11:00 PM sharp", "Keep the rehearsal room clear of off-clock fallout"],
                    "intentions": "Descend with the sign-out clipboard at 10:59 PM and clear the floor.",
                    "internal_monologue": "Great. A director pulling dimmers without clearance and a playwright hoarding covert audio. And the sick joke is that take five actually made the play sing. Five minutes to eleven, clipboards out, everybody goes home.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script3},
        "player_handoff": {
            "active_dilemma": "Take five unlocked undeniable creative flow without the lighter, Rafael owes Simone a biographical truth in the wings, and Daniel just revealed Tuesday's secret audio while daring you to cross an offstage line past 11:00 PM.",
            "prompt": "What do you do once Claire calls the 11:00 PM sign-out?",
        },
    }

    # =========================================================================
    # BEAT 4: Wed Nov 4, 2026 - 23:08:00 UTC (+16 minutes, PAST 11:00 PM!)
    # Backstage corridor by freight elevator. Julian hands Simone the brass lighter
    # unclicked, planting NEW TRIGGER #2 (trg_lighter_custody_wager).
    # Rafael overhears + pays his whisper debt; Daniel catches them from the stairwell
    # -> TWO WITNESSES past 11:00 PM -> trg_daniel_equity_clock FIRES!
    # =========================================================================
    p4 = (
        "After Claire officially signs off the Equity sheet at 11:00 PM and everyone packs coats in the backstage corridor, "
        "I catch Simone alone by the freight elevator while Rafael is still tying his boots ten feet away within earshot. "
        "I slip my brass lighter onto the steel shelf between us without clicking it and say: "
        '"Keep it until Friday\'s stumble-through. If you ever want the rehearsed armor off when the room is empty, '
        "put it back in my coat pocket yourself; if you leave it on Claire's desk before call tomorrow, "
        'I drop every game and direct the play straight."'
    )
    script4 = "\n".join([
        "INT. ST. MARK REPERTORY - BACKSTAGE CORRIDOR - NIGHT",
        "",
        "Rain ticks against the alley freight glass. Ten feet down the brick wall, Rafael bends over his boot laces, eyes lifting at the dull clink of brass on steel.",
        "",
        f'Julian sets the unclicked lighter on the freight shelf between himself and Simone, keeping one step of corridor air between them. {sc("W", "object", "obj_brass_lighter", 50, {"spatial_location": "freight_elevator_steel_shelf", "ownership_possession": "offered_to_simone"}, "Julian placed the unclicked brass lighter between them after the 11 PM sign-off")}',
        "",
        "JULIAN",
        f"""Keep it until Friday's stumble-through. If you ever want the rehearsed armor off when the room is empty, put it back in my coat pocket yourself; if you leave it on Claire's desk before call tomorrow, I drop every game and direct the play straight. {sc("N", "rule_or_effect", "trg_lighter_custody_wager", 75, {"name": "The Custody Transfer Wager", "activation_status": "active", "condition": "Simone holds Julian's brass lighter until Friday's stumble-through. Returning it directly into Julian's coat pocket in an empty room signals voluntary consent to drop theatrical armor off-script as equals; placing it on Claire's desk before call forces Julian to abandon all psychological cues and direct conventionally.", "exceptions": ["Voided if a third party confiscates or intercepts the lighter as inquiry evidence"], "hard_invariants": ["Inverts the asymmetry of trg_lighter_candor by placing the physical cue solely in Simone's hands; forces Julian to risk real reciprocal vulnerability"], "intensity_driver": "Peaks during solitary late-night and pre-call moments when Simone weighs artistic transcendence against self-protection", "cooldown_or_timer_hours": 36.0, "targets": ["npc_simone", "pc_julian"]}, "Julian transferred custody of the brass lighter to Simone with a 36-hour reciprocal wager", trigger_id="trg_lighter_custody_wager", targets=["npc_simone", "pc_julian"])}""",
        "",
        "Simone looks down at the tarnished brass, then up at Julian's face. Neither reaches for the shelf for three slow beats.",
        "",
        "SIMONE",
        "You are clever, Julian. Handing the key to the lock sounds generous right up until you notice you still wrote both doors.",
        f'Still, ten minutes ago on that floor, I did not need your key at all. Did you notice that, or were you too busy watching me to watch yourself? {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "fierce_protective_clarity -> charged_guarded_fascination", "social_relational": "takes_custody_of_lighter_without_promising_outcome"}, "Simone picked up the brass lighter, keeping both options live")}',
        "",
        f"""She slides the lighter off the steel ledge and drops it into her wool coat pocket. {sc("W", "object", "obj_brass_lighter", 50, {"spatial_location": "simone_coat_pocket", "ownership_possession": "simone_custody"}, "Simone pocketed Julian's brass lighter")}""",
        "",
        "Down the brick wall, Rafael straightens up, slinging his canvas bag across his shoulder.",
        "",
        "RAFAEL",
        "Good timing. I still owe a biographical truth before I leave the building, Simone, so take it while the corridor is cheap.",
        f"""I did not take this gig for Daniel's poetry. My agent told me Julian breaks leads into Tony contenders, and I wanted a front-row seat to see whether you cracked first or he did. {sc("M", "person_or_agent", "npc_rafael", 50, {"social_relational": "paid_whisper_debt_with_blunt_candor", "knowledge_gained": "Heard Julian's entire post-11 PM brass lighter proposition verbatim"}, "Rafael paid his whisper debt while signaling he overheard the corridor exchange")}""",
        "Tonight looked like a draw. See you both at ten tomorrow.",
        "",
        "The stairwell door behind them clicks open. Daniel steps out carrying a wet black umbrella he left by the fire extinguisher, stopping dead at the sight of all three of them past eleven.",
        "",
        "DANIEL",
        f"""Eleven-oh-eight. Signed out at eleven, still holding court by the freight lift with personal wagers and a pocket lighter. {sc("N", "rule_or_effect", "trg_daniel_equity_clock", 100, {"activation_status": "active -> firing", "intensity_level": "formal_24h_inquiry_triggered"}, "Daniel and Rafael both witnessed Julian's post-11 PM offstage corridor proposition to Simone", trigger_id="trg_daniel_equity_clock", targets=["npc_daniel", "npc_claire"])}""",
        "Do not bother explaining, Julian. Rafael heard it, I saw it, and I am done pretending this loft is a normal rehearsal room.",
        "Goodnight, Simone. Take a cab home in this rain.",
        "",
        f'Daniel pushes through the alley fire door into the wet Hell\'s Kitchen dark. The steel latch bangs shut behind him. {sc("M", "person_or_agent", "npc_daniel", 75, {"emotional": "raw_humiliation_and_dread -> cold_decisive_resolve", "knowledge_gained": "Witnessed Julian making a post-11 PM corridor wager with Simone in front of Rafael"}, "Resolved to trigger a formal producer and Equity review within 24 hours")}',
        "",
        "SIMONE",
        "Well. Looks like Friday just got crowded, Julian. Try not to look so pleased when a house starts burning.",
    ])

    beat4 = {
        "turn_metadata": {
            "beat_id": 4,
            "scene_title": "Custody of the Brass",
            "location_id": "stage_wings_and_alley_exit",
            "in_world_timestamp": "2026-11-04T23:08:00Z",
            "in_world_day_label": "Wednesday, Nov 04, 2026 | 11:08 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from 22:52:00Z to 23:08:00Z (8 minutes past Equity sign-out); moved cleanly from rehearsal_stage to backstage corridor.",
            "why_cut_here": "Cuts right after Simone pockets the lighter without committing, Rafael pays his blunt truth, and Daniel exits into the rain having triggered the 24-hour Equity inquiry clock.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian hands Simone the physical trigger to test whether their pull survives equality; Simone refuses to hand him a cheap yes; Daniel seizes verifiable post-11 PM offstage proof.",
                    "what_if_they_fail": "If Daniel reports this with Rafael as second witness, Martha and Equity can strip Julian's authority before Friday's stumble-through.",
                    "why_now": "It is 11:08 PM off the Equity clock, and both Rafael and Daniel just witnessed the corridor exchange.",
                },
                "value_charge_flip": "julian_asymmetric_control: dominant -> handed_over_and_witnessed",
                "active_opposition_and_clock": "trg_daniel_equity_clock just FIRED (24h review countdown live!) + 36h Custody Wager window ticking toward Friday stumble-through.",
                "someone_behaves_badly": "Rafael turns his required biographical truth into a razor-edged jab at both Julian and Simone, then walks out leaving them exposed to Daniel.",
            },
            "core_problem": "IS: Julian genuinely surrenders the brass lighter to test whether connection with Simone is real or engineered, yet doing so at 11:08 PM in front of Rafael looks to Daniel like textbook off-clock grooming and coercion. SHOULD: Simone wants real unscripted partnership without becoming an experiment, while Daniel insists on institutional accountability.",
            "pressure_and_dilemma": "Julian cannot chase Daniel down the alley without looking guilty, and cannot pull back his wager with Simone without proving he never meant it. Two clocks now run headlong into Friday morning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Inside 6h cooldown AND Julian deliberately did not click it; physical possession of obj_brass_lighter just transferred to Simone.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "firing",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "FIRES: Julian crossed a perceived offstage personal boundary at 11:08 PM (past 11 PM cutoff) witnessed by TWO cast/company members (Rafael + Daniel). Daniel now triggers a formal producer/Equity review within 24 hours.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "Rafael paid his owed biographical truth from Beat 3's firing cleanly before leaving; compact remains active for future runs until tech.",
                },
                {
                    "trigger_id": "trg_lighter_custody_wager",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Newly planted (36h window to Friday stumble-through); directly collides with trg_lighter_candor by placing the trigger instrument in Simone's pocket.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "She holds Julian's brass lighter under the exact terms of the Custody Transfer Wager",
                        "Rafael heard Julian's line verbatim and paid his whisper debt",
                        "Daniel caught them at 11:08 PM and intends to report Julian to Martha and Equity",
                    ],
                    "falsely_believes": [
                        "Julian enjoys chaos and probably thinks he can charm Martha out of any complaint",
                    ],
                    "hides": [
                        "The weight of the brass lighter in her coat pocket feels strangely electric, and she has not decided whether she wants to leave it on Claire's desk tomorrow",
                    ],
                    "must_not_know": [
                        "Martha Rosen already gave Julian a 72-hour ultimatum on Monday",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel thinks she is being cornered rather than playing Julian right back",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Julian met Simone off-clock at 11:08 PM with the brass lighter and made a personal wager",
                        "Rafael stood ten feet away and heard the exact words",
                    ],
                    "falsely_believes": [
                        "Julian's hallway wager proves the rehearsal room is unsafe and exploitative",
                    ],
                    "hides": [
                        "He plans to email Martha Rosen and Equity deputy Greg Okafor tonight with Tuesday's audio clip attached",
                    ],
                    "must_not_know": [
                        "Simone asked Julian to cut the three Act Two pages herself",
                        "Martha already threatened to fire Julian by Friday",
                    ],
                    "nested_tom": [
                        "Daniel believes Rafael will corroborate the hallway exchange honestly if Martha's office asks him",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Julian's exact corridor proposition word for word",
                        "Daniel witnessed it at 11:08 PM and is escalating",
                    ],
                    "falsely_believes": [
                        "Julian and Simone are playing a high-stakes personal game that could blow up the production before previews",
                    ],
                    "hides": [
                        "If Martha or Equity asks him directly, he will not lie to protect Julian",
                    ],
                    "must_not_know": [
                        "Martha's 72-hour ultimatum",
                        "Simone requested the monologue cuts",
                    ],
                    "nested_tom": [
                        "Rafael believes Daniel will list him as a witness before sunrise",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Everyone signed out by 11:00 PM on her sheet",
                    ],
                    "falsely_believes": [
                        "The cast and director dispersed straight onto the avenue after sign-out",
                    ],
                    "hides": [
                        "She is still uneasy about Daniel's admitted Tuesday audio clip",
                    ],
                    "must_not_know": [
                        "Julian's 11:08 PM corridor lighter wager with Simone",
                        "Daniel walking out of the stairwell to catch them",
                    ],
                    "nested_tom": [
                        "Claire believes the evening ended cleanly inside union hours",
                    ],
                },
            },
            "cause_and_effect": "Julian hands Simone custody of the brass lighter at 11:08 PM within earshot of Rafael -> Because of that, Simone pockets the wager without committing, Rafael delivers a stinging truth, and Daniel catches them off-clock -> Irreversible consequence: trg_lighter_custody_wager is live AND trg_daniel_equity_clock fires its 24-hour formal review.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Melts into Julian's arms or throws the lighter on the floor in outrage.",
                    "original_chosen_reaction": "Dissects the cleverness of his two-door trap, reminds him she did not need the lighter onstage, and pockets it without promising either door.",
                    "new_light_reframe": "Keeps adult romantic/psychological tension razor-sharp while refusing to flatten her autonomy.",
                    "voice_fingerprint_check": "Dry, incisive, unfooled ('you still wrote both doors', 'when a house starts burning').",
                },
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Pretends he heard nothing and hurries out awkwardly.",
                    "original_chosen_reaction": "Uses his owed whisper-debt truth to name the exact power game in the hallway aloud, calling tonight a draw.",
                    "new_light_reframe": "Establishes Rafael as an observant third mind nobody can safely ignore.",
                    "voice_fingerprint_check": "Direct, unvarnished New York ambition ('while the corridor is cheap', 'front-row seat').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Punches Julian or yells in the hallway.",
                    "original_chosen_reaction": "Reads the exact minute off his watch, notes Rafael as witness, wishes Simone a safe cab home, and walks calmly into the rain to execute.",
                    "new_light_reframe": "Makes Daniel genuinely formidable; cold administrative power beats theatrical yelling.",
                    "voice_fingerprint_check": "Exact, icy courtesy ('Eleven-oh-eight', 'Take a cab home in this rain').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Strange, unfamiliar relief at setting the brass lighter down colliding with the cold shock of seeing Daniel emerge from the stairwell at 11:08 PM.",
                    "whole_life_pressure": "Rain pouring outside on 42nd Street; forty-eight hours left on Martha's clock.",
                    "sensory_perceptions": {
                        "sight": "Simone's coat pocket closing over the brass lighter; Daniel's wet umbrella; the red exit sign glowing over the alley door.",
                        "hearing": "Rain drumming the freight glass; the steel door latch slamming behind Daniel.",
                        "touch_and_kinesthetics": "His own coat pocket feeling unexpectedly light without the lighter.",
                        "smell": "Wet pavement air rushing in from the alley, damp wool, cold elevator grease.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Leaving a theater after an opening-night party alone because everyone applauded the trick and nobody knew him."],
                    "emotions": {
                        "surface_emotion": "still_unreadable_composure",
                        "hidden_underlying_emotion": "exposed_anticipation_and_imminent_crisis",
                    },
                    "needs": ["Survive the next 24 hours of Daniel's fallout", "See which door Simone actually chooses"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep pull between craving the unscripted stillness she felt onstage and guarding her self-authorship against Julian's engineered frames.",
                    "whole_life_pressure": "Car service waiting outside on 9th Avenue; still needs to call her mother before midnight.",
                    "sensory_perceptions": {
                        "sight": "Julian's empty hands; Daniel's cold nod before the alley door slams.",
                        "hearing": "Rafael's boots fading down the lobby stairs; rain on metal.",
                        "touch_and_kinesthetics": "The cool brass weight settling against her fingertips inside her wool pocket.",
                        "smell": "Cold rain, wet brick, faint cedar.",
                        "taste": "Cool night air.",
                    },
                    "triggered_memories": ["Her streaming agent warning her that Broadway directors fall in love with the version of you they sculpt, never the woman who leaves the building."],
                    "emotions": {
                        "surface_emotion": "cool_incisive_irony",
                        "hidden_underlying_emotion": "charged_unsettled_curiosity",
                    },
                    "needs": ["Think clearly overnight without Julian's voice in the room", "Protect Act Two from Daniel's panic"],
                    "intentions": "Go home with the brass lighter in her coat and decide on her own terms before Friday.",
                    "internal_monologue": "He actually gave it to me. Unclicked, in front of Rafael, knowing Daniel could walk around any corner. Either Julian is reckless enough to burn his own show down, or he is finally tired of standing on the safe side of the glass. I am keeping this in my coat tonight and watching what he does tomorrow.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Self-protective clarity: refuses to become collateral damage in Julian and Daniel's war.",
                    "whole_life_pressure": "Subway local train runs every fifteen minutes after eleven; wants seven hours sleep before Thursday blocking.",
                    "sensory_perceptions": {
                        "sight": "The tarnished lighter moving from steel shelf to Simone's pocket; Daniel freezing at the stairwell door.",
                        "hearing": "Daniel naming him out loud as a witness.",
                        "touch_and_kinesthetics": "Canvas bag strap digging into his wet jacket shoulder.",
                        "smell": "Damp concrete and rain.",
                        "taste": "Nothing but dry air.",
                    },
                    "triggered_memories": ["Watching a stagehand get blacklisted after lying to a union rep to protect a famous choreographer."],
                    "emotions": {
                        "surface_emotion": "cool_detached_amusement",
                        "hidden_underlying_emotion": "sharp_caution_about_tomorrow",
                    },
                    "needs": ["Keep his testimony truthful if asked", "Hold onto the breakthrough he earned onstage tonight"],
                    "intentions": "Catch the A train uptown and stay clean if Martha's office calls.",
                    "internal_monologue": "Daniel just put my name in his mouth on the way out the door. Terrific. I paid Simone an honest truth, I heard Julian's exact words, and I am not lying to Martha Rosen for anybody's ego. Still, Julian was right about Act Two.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Relief at having a clean moral case masking the raw sting of knowing Act Two worked better without his three pages.",
                    "whole_life_pressure": "Must draft a tight, unassailable email before morning so Martha cannot brush him off as hysterical.",
                    "sensory_perceptions": {
                        "sight": "Julian and Simone framed under the dim corridor bulb at 11:08 PM; Rafael watching ten feet away.",
                        "hearing": "Rain pounding the alley pavement as he pushes the bar.",
                        "touch_and_kinesthetics": "Cold rain striking his collar; phone gripped hard inside his pocket.",
                        "smell": "Wet asphalt and garbage steam from the alley.",
                        "taste": "Rain mist on his upper lip.",
                    },
                    "triggered_memories": ["Claire's warning about his Tuesday recording; he knows he must frame it cleanly as a script-note audio memo."],
                    "emotions": {
                        "surface_emotion": "icy_composed_certainty",
                        "hidden_underlying_emotion": "fierce_vindicatory_adrenaline",
                    },
                    "needs": ["Alert Martha Rosen and Equity deputy Greg Okafor within 24 hours", "Force an official observer into the room before Friday"],
                    "intentions": "Go straight home, trim Tuesday's audio clip to Julian's lines, and send the formal complaint tonight.",
                    "internal_monologue": "Eleven-oh-eight, off the clock, handing her that brass lighter in a corridor while Rafael listens. Nobody at Equity can call that a vocal exercise. I am emailing Martha and Greg Okafor before two in the morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Relief at clearing the loft on time mixed with lingering unease about Daniel's admitted audio clip.",
                    "whole_life_pressure": "Running to catch the uptown N train before her 7:30 AM Astoria vet appointment.",
                    "sensory_perceptions": {
                        "sight": "Rain streaking the 49th Street subway stairs; her clipboard tucked inside a waterproof tote.",
                        "hearing": "Rumble of an approaching train beneath the grate.",
                        "touch_and_kinesthetics": "Wet umbrella handle slick in her palm.",
                        "smell": "Wet concrete and subway ozone.",
                        "taste": "Cold rain air.",
                    },
                    "triggered_memories": ["Signing out cleanly at 11:00 PM sharp."],
                    "emotions": {
                        "surface_emotion": "tired_professional_relief",
                        "hidden_underlying_emotion": "nagging_sense_she_left_a_lit_match_behind",
                    },
                    "needs": ["Get home and sleep six hours before Thursday call"],
                    "intentions": "File her clean Wednesday report from her phone on the train.",
                    "internal_monologue": "Everybody signed out at eleven. If they stood around in the hallway afterwards, that is not on my sheet. Still, I am double-checking the Equity deputy's number tomorrow morning.",
                    "offscreen_activity": "Claire boards the N train at 49th Street and emails the official Wednesday rehearsal report to Martha Rosen's office from her phone, noting 11:00 PM on-time dismissal.",
                },
            ],
        },
        "screenplay_beat": {"script": script4},
        "player_handoff": {
            "active_dilemma": "Simone walked away with your brass lighter unspent, Rafael overheard the whole wager, and Daniel just left into the rain at 11:08 PM ready to trigger a 24-hour producer and Equity review.",
            "prompt": "Do you act immediately tonight, or fast-forward into the fallout?",
        },
    }

    # =========================================================================
    # BEAT 5: STRATEGIC 34.5-HOUR TIME-SKIP -> Fri Nov 6, 2026 - 09:40:00 UTC
    # 20 minutes before Friday Act Two stumble-through call.
    # trg_daniel_equity_clock (>24h elapsed!) has landed; Equity observer arriving at 11:00 AM!
    # Simone did NOT leave the lighter on Claire's desk!
    # =========================================================================
    p5 = (
        "I fast-forward thirty-four hours to Friday morning at 9:40 AM, twenty minutes before the Act Two "
        "stumble-through call. I arrive early with two black coffees, walk straight to Claire's stage-manager "
        "desk to check whether my brass lighter is sitting on her callboard, and ask Claire quietly who Martha "
        "Rosen called first after Daniel's email."
    )
    script5 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL LOFT - MORNING",
        "",
        "Gray Friday daylight washes across empty spike tape. Claire's blotter holds a crisp yellow Actors' Equity notice envelope and a red-tabbed memo from Martha Rosen's office. No brass lighter sits anywhere on the desk.",
        "",
        "Claire slides one black coffee toward her elbow without lifting her eyes from the call sheet.",
        "",
        "CLAIRE",
        f"""If you are looking for your hardware, Julian, it never touched my desk yesterday or this morning. Either Simone threw it in the Hudson or it is still warming her coat pocket. {sc("W", "location", "loc_rehearsal_stage", 25, {"access_security": "closed_rehearsal -> open_equity_observer_protocol", "atmosphere": "quiet_pre_call_tension"}, "Martha Rosen revoked Julian's closed-rehearsal privileges following Daniel's formal complaint")}""",
        "And thanks for the coffee, though you are going to need both cups before eleven.",
        "",
        "She taps the yellow Equity envelope with the eraser end of her pencil.",
        "",
        "CLAIRE",
        f"""Daniel sent his formal complaint at one-twelve Thursday morning. Attached forty seconds of Tuesday's audio where you told Simone polite actors rot in regional theater. {sc("M", "person_or_agent", "npc_claire", 25, {"knowledge_gained": "Received formal Equity notice and Martha's revised protocol on Thursday", "emotional": "weary_professional_frankness"}, "Briefed Julian on the exact 34-hour offscreen fallout")}""",
        "Martha did not call you first. She called Equity deputy Greg Okafor at eight-thirty Thursday, and then her associate pulled Rafael into a conference room after yesterday's dry tech.",
        "",
        "Claire finally looks straight up at Julian, flat and unsentimental.",
        "",
        "CLAIRE",
        "Rafael did not lie for you, and he did not invent drama either. He quoted your Wednesday hallway proposition word for word.",
        f'Out of context, on a printed legal memo, handing a lead actress a lighter at eleven-oh-eight and telling her to slip it in your coat pocket when the room is empty reads like a textbook harassment exhibit. {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "elevated -> formal_audit_live", "external_stance": "martha_and_equity_deputy_arriving_1100"}, "Formal Equity observer check scheduled for 11:00 AM Friday stumble-through")}',
        "Martha revoked closed-door rehearsals effective immediately. She and Greg Okafor are sitting in row four for the eleven o'clock stumble-through.",
        "",
        "She turns her pencil point toward the hallway.",
        "",
        "CLAIRE",
        "One piece of mercy nobody in Martha's office knows yet. Simone sat through all of Thursday's dry blocking without mentioning a word about Monday's page cuts.",
        f"""Which means Daniel still thinks you butchered his play on an ego trip, and Simone is sitting on the one fact that flips your motive back to craft. {sc("M", "person_or_agent", "npc_claire", 25, {"social_relational": "frank_neutral_warning_to_julian"}, "Claire highlighted Simone's unspoken leverage without taking sides")}""",
        "Why she stayed quiet all day yesterday, I could not tell you. Rafael is already in the green room if you want to test the temperature before call.",
    ])

    beat5 = {
        "turn_metadata": {
            "beat_id": 5,
            "scene_title": "The Empty Blotter",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-06T09:40:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 9:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "34 hours 32 minutes",
            "calendar_check": "Advances monotonically +34h 32m from Wednesday 2026-11-04T23:08:00Z to Friday 2026-11-06T09:40:00Z; all timers audited accurately.",
            "why_cut_here": "Cuts the moment Julian learns the exact institutional trap closing at 11:00 AM—AND that Simone never surrendered the brass lighter to Claire's desk.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to know where his brass lighter and Martha's axe stand before call; Claire wants Julian clear-eyed so the 11:00 AM stumble-through does not implode.",
                    "what_if_they_fail": "Martha and Equity deputy Greg Okafor pull Julian off the production at 11:00 AM.",
                    "why_now": "Twenty minutes to call, eighty minutes to the formal Equity/producer observer check, and Simone's 36-hour Custody Wager expires right at 11:08 AM.",
                },
                "value_charge_flip": "institutional_ground: shaky -> formal_audit_live (while simone_lighter_wager: unresolved -> still_in_play)",
                "active_opposition_and_clock": "Martha Rosen + Equity deputy Greg Okafor arriving at 11:00 AM (80 minutes) + 88 minutes left on trg_lighter_custody_wager.",
                "someone_behaves_badly": "None in-room this beat (Claire is brutally frank rather than petty); offscreen Daniel weaponized a clipped 40-second excerpt without context.",
            },
            "core_problem": "IS: Julian's offstage wager now looks damning on paper because Rafael told the literal truth without emotional subtext, yet Simone neither dropped the lighter on Claire's desk nor rushed to rescue Julian on Thursday. SHOULD: Julian needs real partnership to survive 11:00 AM, which cannot be coerced under an Equity observer's eyes.",
            "pressure_and_dilemma": "Eighty minutes until Martha and Equity judge both his conduct and Act Two simultaneously. Julian has to walk into a room with an informant co-star, a triumphant playwright, and a lead actress who still holds his brass lighter.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "36.4h elapsed (>6h cooldown), so physiologically ready, BUT Julian does not possess obj_brass_lighter and Equity audit is imminent (explicit scope exception at 11:00 AM).",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "firing",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "34.5h elapsed (>24h timer): formal review HAS LANDED. Martha revoked closed rehearsals and scheduled Equity deputy Greg Okafor for 11:00 AM today.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "34.8h elapsed (>12h cooldown); dormant during Thursday dry tech, and will be explicitly suspended under its scope exception once Greg Okafor enters at 11:00 AM.",
                },
                {
                    "trigger_id": "trg_lighter_custody_wager",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "34.5h elapsed of 36.0h deadline. Simone did NOT leave the lighter on Claire's desk Thursday or Friday morning, keeping the reciprocal wager alive into the final 88 minutes.",
                },
            ],
            "who_knows_what": {
                "npc_claire": {
                    "knows": [
                        "Daniel emailed Martha and Greg Okafor at 1:12 AM Thursday with a 40-second Tuesday clip",
                        "Rafael quoted Julian's Wednesday corridor proposition verbatim to Martha's associate",
                        "Simone never left the brass lighter on Claire's desk and never mentioned Monday's page cuts",
                        "Martha and Greg Okafor are attending the 11:00 AM stumble-through",
                    ],
                    "falsely_believes": [
                        "Julian is facing a standard disciplinary warning rather than an already-existing 72-hour firing ultimatum",
                    ],
                    "hides": [
                        "She flagged Daniel's covert Tuesday recording in her own side memo to Greg Okafor so Equity sees both sides",
                    ],
                    "must_not_know": [
                        "Martha's private Monday 72-hour ultimatum to Julian",
                    ],
                    "nested_tom": [
                        "Claire believes Julian suspects Rafael betrayed him out of malice rather than strict survival",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "She still holds Julian's brass lighter in her coat pocket",
                        "Martha's office cancelled closed rehearsals yesterday and scheduled an 11:00 AM observer",
                    ],
                    "falsely_believes": [
                        "Julian will try to smooth-talk Martha privately before eleven",
                    ],
                    "hides": [
                        "She deliberately withheld telling Martha about requesting the page cuts on Thursday to see whether Julian would run for cover or stand on the work",
                    ],
                    "must_not_know": [
                        "Martha's 72-hour replacement threat against Julian",
                    ],
                    "nested_tom": [
                        "Simone believes Julian expects her either to drop the lighter on Claire's desk or bail him out quietly",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Martha took his complaint seriously and brought in Equity deputy Greg Okafor for 11:00 AM",
                        "Rafael corroborated the hallway quote",
                    ],
                    "falsely_believes": [
                        "Simone will gladly take back his restored uncut Act Two pages once Julian's grip is broken",
                    ],
                    "hides": [
                        "He printed fresh copies of the uncut Act Two pages this morning to hand Simone before call",
                    ],
                    "must_not_know": [
                        "Simone asked Julian to cut those three pages herself",
                        "Claire flagged his covert Tuesday audio to Greg Okafor",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian is out of road by noon",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "He quoted Julian verbatim to Martha's associate on Thursday afternoon",
                        "Daniel just walked into the building lobby carrying a thick white script packet",
                    ],
                    "falsely_believes": [
                        "Julian is about to walk into the green room furious at him",
                    ],
                    "hides": [
                        "He hates how clinical his verbatim quote sounded on the associate's notepad because Wednesday night's scene felt genuinely alive",
                    ],
                    "must_not_know": [
                        "Martha's private 72-hour ultimatum",
                        "Simone requested the Act Two cuts herself",
                    ],
                    "nested_tom": [
                        "Rafael believes Julian thinks he deliberately sabotaged the director to curry favor with Daniel",
                    ],
                },
            },
            "cause_and_effect": "Daniel's 24-hour Equity clock expires across the 34.5-hour skip -> Because of that, Martha revokes closed rehearsals, Rafael's literal quote becomes formal ammo, and Equity deputy Greg Okafor is arriving at 11:00 AM -> Irreversible consequence: Julian has eighty minutes to salvage the room with zero closed-door cover, while Simone still holds his unspent brass lighter.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire",
                    "obvious_cliche_reaction": "Scolds Julian self-righteously or secretly vows to help him cover things up.",
                    "original_chosen_reaction": "Takes the coffee calmly, delivers the exact procedural damage report without flinching, and points out Simone's unspent leverage purely as a matter of room accuracy.",
                    "new_light_reframe": "Makes Claire the sharpest truth-teller in the building.",
                    "voice_fingerprint_check": "Dry, exact, unhurried logistics ('warming her coat pocket', 'textbook harassment exhibit').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Jolt of quiet exhilaration that Simone kept the lighter off Claire's desk competing with razor-sharp crisis focus over the 11:00 AM audit.",
                    "whole_life_pressure": "Martha Rosen's 72-hour clock effectively closes at today's 11:00 AM stumble-through.",
                    "sensory_perceptions": {
                        "sight": "Yellow Equity envelope on Claire's blotter; bare steel callboard free of brass; pale November rain light through loft windows.",
                        "hearing": "Steam pipes ticking; distant elevator hum from the lobby.",
                        "touch_and_kinesthetics": "Paper coffee cup warm through its cardboard sleeve.",
                        "smell": "Fresh dark roast, copy toner, wet lobby wool.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["The empty weight of his coat pocket all through Thursday's dry blocking while Simone looked straight past him."],
                    "emotions": {
                        "surface_emotion": "composed_analytical_focus",
                        "hidden_underlying_emotion": "taut_reckoning_mixed_with_surprise_at_simone",
                    },
                    "needs": ["Confront Rafael before call", "Discover Simone's real stance before Martha and Equity sit down at 11:00 AM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet respect for Wednesday's artistic breakthrough balanced against ironclad loyalty to union safety standards.",
                    "whole_life_pressure": "Her cat's antibiotics cost four hundred dollars yesterday; she cannot afford a cancelled Broadway run any more than Daniel can.",
                    "sensory_perceptions": {
                        "sight": "Julian scanning her blotter before looking at her face; red revision tabs neatly stacked.",
                        "hearing": "Low footsteps from the green room corridor.",
                        "touch_and_kinesthetics": "Warm cardboard coffee cup against her palm.",
                        "smell": "Black coffee and damp plaster.",
                        "taste": "Rich dark roast.",
                    },
                    "triggered_memories": ["Thursday afternoon's tense fifteen-minute call with Greg Okafor where she insisted on logging Daniel's covert recording too."],
                    "emotions": {
                        "surface_emotion": "dry_matter_of_fact_candor",
                        "hidden_underlying_emotion": "guarded_hope_the_show_survives_eleven",
                    },
                    "needs": ["Keep the 11:00 AM stumble-through spotless and on schedule", "Ensure Julian walks in knowing the exact ground beneath his feet"],
                    "intentions": "Prep the booth and stay strictly neutral when Martha and Greg Okafor arrive.",
                    "internal_monologue": "He looked at the blotter first, not the Equity envelope. That tells me more than Martha's whole memo did. I gave him every fact he is entitled to know; what he builds out of the next eighty minutes is on him.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Guilt over making Wednesday's moment sound sterile on a legal notepad competing with fierce determination not to be intimidated.",
                    "whole_life_pressure": "Rent check cleared this morning leaving four hundred dollars in checking.",
                    "sensory_perceptions": {
                        "sight": "Yellow cut pages spread across the green-room table; Daniel's shadow passing the lobby glass two minutes ago.",
                        "hearing": "Low voices carrying faintly from Claire's desk.",
                        "touch_and_kinesthetics": "Pencil tapping steadily on page sixty-four.",
                        "smell": "Fresh-brewed green-room coffee.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Martha's associate repeating Julian's corridor quote back in a flat monotone."],
                    "emotions": {
                        "surface_emotion": "guarded_readiness",
                        "hidden_underlying_emotion": "conflicted_loyalty_to_the_craft",
                    },
                    "needs": ["Figure out whether Julian is actually fighting for the play or only his own skin"],
                    "intentions": "Finish marking his cues and face Julian head-on when he comes down the hall.",
                    "internal_monologue": "Julian is already at Claire's desk. Ten seconds until he walks in here asking why I sang to Martha's lawyer. Fine. Let him ask.",
                    "offscreen_activity": "Rafael finishes underlining his Act Two cues in the green room after watching Daniel enter the ground-floor lobby with a fresh stack of white script pages.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Adrenaline of institutional vindication masking lingering doubt about his uncut Act Two monologue.",
                    "whole_life_pressure": "Has to drop his sister's notarized form at FedEx by noon right after the stumble-through.",
                    "sensory_perceptions": {
                        "sight": "Crisp white uncut pages clipped neatly inside a blue folder; Simone stepping out of a yellow cab at the curb.",
                        "hearing": "Street traffic and elevator buzzer.",
                        "touch_and_kinesthetics": "Cold folder spine pressed against his wool coat.",
                        "smell": "Wet pavement and bakery steam from Ninth Avenue.",
                        "taste": "Peppermint.",
                    },
                    "triggered_memories": ["Martha Rosen's terse Thursday reply promising an observer at 11:00 AM sharp."],
                    "emotions": {
                        "surface_emotion": "brisk_righteous_purpose",
                        "hidden_underlying_emotion": "anxious_need_for_simone_to_validate_his_original_text",
                    },
                    "needs": ["Get the restored uncut pages into Simone's hands before call"],
                    "intentions": "Ride the elevator up with Simone and restore his original Act Two scene.",
                    "internal_monologue": "Simone just got out of her cab. Perfect. Once she sees the restored pages and knows Equity is coming at eleven, she can finally breathe without Julian's mind games.",
                    "offscreen_activity": "Daniel waits in the ground-floor lobby holding freshly printed copies of his original uncut Act Two pages, greeting Simone as she walks in from Ninth Avenue.",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Heightened clarity after a sleepless Thursday night weighing her streaming contract against Wednesday's forty seconds of real flow.",
                    "whole_life_pressure": "Streaming producer extended her final answer window only until 5:00 PM today.",
                    "sensory_perceptions": {
                        "sight": "Daniel waiting by the lobby elevator with an unmistakably thick white script packet.",
                        "hearing": "The rattle of the freight lift descending.",
                        "touch_and_kinesthetics": "Julian's brass lighter warm inside her right coat pocket.",
                        "smell": "Cold November air and wet wool.",
                        "taste": "Mint toothpaste and oat latte.",
                    },
                    "triggered_memories": ["Her thumb resting on the unclicked brass lid three times yesterday without pulling it out."],
                    "emotions": {
                        "surface_emotion": "collected_unhurried_poise",
                        "hidden_underlying_emotion": "quiet_determination_to_force_truth_from_both_men_before_eleven",
                    },
                    "needs": ["Keep her agency intact against both Daniel's rescue narrative and Julian's games"],
                    "intentions": "Walk up to the rehearsal floor with Daniel and see how Julian plays this without closed doors.",
                    "internal_monologue": "Daniel has printed white pages in his hand like he is delivering a peace treaty. He still has no idea I was the one who killed his monologue. And I still have Julian's lighter in my pocket. This morning is going to clear the air whether any of us survive it or not.",
                    "offscreen_activity": "Simone steps into the lobby elevator beside Daniel, eyeing the thick white script folder in his hand while keeping her right hand curled loosely around Julian's brass lighter in her pocket.",
                },
            ],
        },
        "screenplay_beat": {"script": script5},
        "player_handoff": {
            "active_dilemma": "Martha Rosen and Equity deputy Greg Okafor arrive in 80 minutes; Rafael's verbatim quote handed them formal ammunition, Simone never put your lighter on Claire's desk, and Rafael is alone in the green room right now.",
            "prompt": "What is your next move?",
        },
    }

    # =========================================================================
    # BEAT 6: Fri Nov 6, 2026 - 09:52:00 UTC (+12 minutes)
    # Green room confrontation with Rafael. Probing loyalty vs. craft.
    # Rafael doesn't apologize, flips the blade back, and drops the Fog-of-War bomb
    # that Daniel is bringing uncut white pages straight to Simone right now.
    # =========================================================================
    p6 = (
        "I leave the second coffee on Claire's desk and walk into the green room where Rafael is marking his script alone. "
        "I close the door halfway so it stays propped open to Equity code, lean against the doorframe, and say: "
        '"Martha\'s associate told Claire you quoted my hallway line verbatim. Tell me whether you handed Daniel '
        'ammunition because you think I\'m ruining the play, or because you finally felt what Act Two costs when '
        'you stop auditioning for approval."'
    )
    script6 = "\n".join([
        "INT. ST. MARK REPERTORY - GREEN ROOM - MORNING",
        "",
        "Julian nudges the green-room door halfway shut, leaving the rubber doorstop wedged cleanly in plain sight of the corridor.",
        "",
        "JULIAN",
        "Martha's associate told Claire you quoted my hallway line verbatim. Tell me whether you handed Daniel ammunition because you think I'm ruining the play, or because you finally felt what Act Two costs when you stop auditioning for approval.",
        "",
        "Rafael sets his pencil neatly across page sixty-four and leans back in the folding chair, studying Julian without flinching.",
        "",
        "RAFAEL",
        "Cute doorstop, Julian. Very compliant.",
        f"""Let us skip the part where you try to turn a union interview into an acting note. Martha's lawyer looked me in the eye and asked what was said by the freight lift at eleven-oh-eight. {sc("M", "person_or_agent", "npc_rafael", 50, {"emotional": "guarded_readiness -> blunt_self_possessed_candor", "psychological_defense": "refuses_guilt_trip"}, "Rafael met Julian's probe head-on without apologizing")}""",
        "I have four hundred bucks left in my checking account and my first Broadway principal contract. I am not lying to an Equity inquiry to protect a director who left his own brass lighter on a shelf in front of witnesses.",
        "",
        "He flips his yellow pages shut, voice dropping half a register.",
        "",
        "RAFAEL",
        "Now ask the honest half of your question. Do I think you are ruining the play?",
        f"""No. Wednesday night at ten-fifty-two was the best forty seconds I have put onstage in four years, and it scared the hell out of me because it worked. {sc("M", "person_or_agent", "npc_rafael", 50, {"social_relational": "reluctant_craft_respect_with_hard_boundary", "emotional": "blunt_self_possessed_candor -> sharp_ambivalent_respect"}, "Rafael admitted Wednesday night's breakthrough was authentic while drawing a line against manipulation")}""",
        "What I cannot tell, Julian, is whether you are using real craft to unlock Act Two, or using Act Two as velvet cover to play chicken with Simone after hours.",
        "Because if Martha pulls you at eleven and hands this show to some safe house-director, I go right back to standing upstage like a lamp post.",
        "",
        "Rafael stands, slides his yellow script under his arm, and nods toward the open doorway.",
        "",
        "RAFAEL",
        f'So here is your free tip, off any union sheet. Daniel rode up in the elevator two minutes ago carrying fresh white prints of his uncut Act Two monologue. {sc("M", "person_or_agent", "npc_rafael", 25, {"social_relational": "shares_critical_intel_to_protect_the_play"}, "Rafael warned Julian that Daniel is ambushing Simone with restored uncut pages")}',
        "He is out on the stage right now trying to hand them to Simone before call.",
        "If you actually care about Wednesday night more than winning a private game, go deal with the text. Keep your hands where the booth can see them.",
    ])

    beat6 = {
        "turn_metadata": {
            "beat_id": 6,
            "scene_title": "The Open Doorstop",
            "location_id": "green_room",
            "in_world_timestamp": "2026-11-06T09:52:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 9:52 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from 09:40:00Z to 09:52:00Z; moved from rehearsal_stage to green_room.",
            "why_cut_here": "Cuts the second Rafael refuses Julian's guilt frame, validates Wednesday's craft, and warns Julian that Daniel is handing Simone the uncut pages onstage right now.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to read whether Rafael is an enemy or a craft ally; Rafael wants Julian to prove this show is about the work and not a private control game with Simone.",
                    "what_if_they_fail": "Daniel convinces Simone to restore the dead pages before 11:00 AM, turning the stumble-through into a safe funeral and getting Julian replaced.",
                    "why_now": "Eight minutes to call, sixty-eight minutes to Equity arrival, and Daniel is already onstage with Simone.",
                },
                "value_charge_flip": "rafael_status: hostile_informant -> blunt_craft_stakeholder",
                "active_opposition_and_clock": "Daniel actively trying to restore his uncut Act Two pages onstage + Equity deputy arriving in 68 minutes.",
                "someone_behaves_badly": "Rafael punctures Julian's theatrical poise right out of the gate ('Cute doorstop, Julian') and calls out his after-hours obsession with Simone.",
            },
            "core_problem": "IS: Rafael respects the real creative flow Julian unlocked yet refuses to shield Julian's reckless after-hours games. SHOULD: Julian wants total strategic control of his cast, but real craft allies only stand beside him when he respects their survival and dignity.",
            "pressure_and_dilemma": "Julian has eight minutes before call to walk out onto an open stage where Daniel is handing Simone the restored uncut pages—without any trickery, hidden room, or lighter in his hand.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Simone is not in the green room and still holds the lighter; cannot fire here.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "firing",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Formal observer check arrives in 68 minutes; Julian's propped-open door shows the institutional constraint actively shaping his physical blocking.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "Not firing in green room, yet its artistic payoff from Wednesday is the exact reason Rafael just tipped Julian off about Daniel's white pages.",
                },
                {
                    "trigger_id": "trg_lighter_custody_wager",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "76 minutes remaining in the 36-hour window; Simone is onstage right now with the lighter still in her pocket.",
                },
            ],
            "who_knows_what": {
                "npc_rafael": {
                    "knows": [
                        "Julian did not explode at him for quoting the corridor line truthfully",
                        "Daniel is onstage right now handing Simone printed uncut Act Two pages",
                        "Wednesday's scene genuinely worked",
                    ],
                    "falsely_believes": [
                        "Julian's main risk today is simply getting replaced by a boring house director if Martha dislikes the optics",
                    ],
                    "hides": [
                        "He actually wants to run the cut pages at eleven so badly his palms are sweating",
                    ],
                    "must_not_know": [
                        "Martha's Monday 72-hour ultimatum",
                        "Simone originally requested the Act Two cuts herself",
                    ],
                    "nested_tom": [
                        "Rafael believes Julian thinks everyone in the room can be steered by ego, and wants to see if Julian can handle blunt equality instead",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Daniel just handed her fresh white prints of the uncut Act Two pages onstage",
                        "She still carries Julian's brass lighter in her coat pocket",
                    ],
                    "falsely_believes": [
                        "Daniel probably suspects by now that she disliked the three explanatory pages",
                    ],
                    "hides": [
                        "She is irritated that Daniel is treating her like a rescued hostage instead of an artist who chose the cut",
                    ],
                    "must_not_know": [
                        "Martha's Monday 72-hour firing ultimatum",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel expects her to fold back into his original text now that Equity is arriving",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Martha and Greg Okafor arrive at 11:00 AM",
                        "He has placed his restored white pages directly in Simone's hands onstage",
                    ],
                    "falsely_believes": [
                        "Simone stayed silent on Thursday because she was intimidated by Julian",
                    ],
                    "hides": [
                        "He noticed Simone's right hand resting inside her coat pocket and wonders if she is hiding something",
                    ],
                    "must_not_know": [
                        "Simone asked Julian to cut those three pages herself",
                        "Claire reported his covert Tuesday audio to Greg Okafor",
                    ],
                    "nested_tom": [
                        "Daniel believes Rafael is firmly on his side after Thursday's interview",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Julian propped the green-room door open while talking to Rafael",
                        "Daniel and Simone just arrived on the rehearsal floor with white pages",
                    ],
                    "falsely_believes": [
                        "Julian is about to get caught flat-footed if Daniel wins Simone over before ten",
                    ],
                    "hides": [
                        "She switched on the booth headset early so she has a clear record of everything said onstage",
                    ],
                    "must_not_know": [
                        "Martha's Monday 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Claire believes Daniel has no clue she logged his Tuesday recording with Equity",
                    ],
                },
            },
            "cause_and_effect": "Julian confronts Rafael transparently with the door propped open -> Because of that, Rafael refuses to be guilted yet admits Wednesday's scene was his best work in four years -> Irreversible consequence: Rafael warns Julian about Daniel's white-page ambush onstage, giving Julian an eight-minute window to confront them together.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rafael",
                    "obvious_cliche_reaction": "Stammers an apology for talking to Martha's lawyer or doubles down as a cartoonish villain.",
                    "original_chosen_reaction": "Mocks the compliant doorstop, lays out his bank-account reality cleanly, admits Wednesday night scared him with how good it was, and hands Julian intel purely to save the art.",
                    "new_light_reframe": "Elevates Rafael into a grounded adult peer whose loyalty belongs to the work, not to either man's ego.",
                    "voice_fingerprint_check": "Sharp, candid, unsentimental New York working-actor cadence ('four hundred bucks left', 'velvet cover').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Unexpected jolt of respect at Rafael's blunt equality—the first person today who neither flattered him nor hid behind paperwork.",
                    "whole_life_pressure": "Eight minutes until call; sixty-eight minutes until Martha Rosen decides his fate.",
                    "sensory_perceptions": {
                        "sight": "Rubber doorstop holding the painted jamb; Rafael's yellow script tucked neatly under his arm.",
                        "hearing": "Muted voices beginning to carry from the rehearsal stage down the hall.",
                        "touch_and_kinesthetics": "Cool painted doorframe against his shoulder.",
                        "smell": "Green-room drip coffee and wool.",
                        "taste": "Lingering black coffee.",
                    },
                    "triggered_memories": ["His early twenties assisting in a tiny Brooklyn theater where everybody fought over text with zero lawyers in the room."],
                    "emotions": {
                        "surface_emotion": "steady_measured_attention",
                        "hidden_underlying_emotion": "sharpened_respect_and_urgency",
                    },
                    "needs": ["Step onto the stage before Daniel locks Simone into the uncut pages", "Stay strictly visible and aboveboard"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce desire to protect the creative honesty he felt Wednesday night without selling his own dignity.",
                    "whole_life_pressure": "Checking account down to four hundred dollars; needs this Broadway run to stay open and extraordinary.",
                    "sensory_perceptions": {
                        "sight": "Julian keeping his distance at the jamb; yellow pages marked with fresh pencil cues.",
                        "hearing": "Daniel's voice rising faintly from center stage.",
                        "touch_and_kinesthetics": "Cold metal folding chair back leaving his shoulders as he stands.",
                        "smell": "Paper, graphite, coffee.",
                        "taste": "Bitter roast.",
                    },
                    "triggered_memories": ["The dead silence of the loft at 10:52 PM Wednesday when nobody coughed for five seconds."],
                    "emotions": {
                        "surface_emotion": "level_no_nonsense_candor",
                        "hidden_underlying_emotion": "quiet_hope_julian_chooses_the_play_over_his_tricks",
                    },
                    "needs": ["Keep his integrity clean", "Make sure Act Two stays alive at eleven"],
                    "intentions": "Follow Julian out to the rehearsal floor a few paces behind and watch who flinches.",
                    "internal_monologue": "At least he did not try to charm me or threaten me. Took it standing up. Now let us see what he does out there with Daniel holding white pages and zero magic tricks in his pocket.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Growing annoyance at Daniel presuming to speak for her artistic choices.",
                    "whole_life_pressure": "Her agent texted five minutes ago: streaming network wants a firm yes or no by 5:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Thick white pages fanned in Daniel's hands under harsh work-lights.",
                        "hearing": "Daniel speaking too warmly about 'giving her the spine of the scene back.'",
                        "touch_and_kinesthetics": "Brass lighter resting solid against her knuckle inside her coat pocket.",
                        "smell": "Fresh laser-printer toner on the white sheets.",
                        "taste": "Faint espresso.",
                    },
                    "triggered_memories": ["Begging Julian Monday night to cut those exact three pages because they made her character sound like a therapist."],
                    "emotions": {
                        "surface_emotion": "polite_tight_restraint",
                        "hidden_underlying_emotion": "rising_irritation_at_being_patronized",
                    },
                    "needs": ["Stop Daniel from rewriting history in front of the company", "See whether Julian walks out hiding or standing straight"],
                    "intentions": "Hold the white pages without accepting them until Julian enters the room.",
                    "internal_monologue": "He printed them on crisp white bond like a wedding invitation. Stop calling them my lifeline, Daniel, I was the one who asked to bury them.",
                    "offscreen_activity": "Simone stands near center spike tape listening silently as Daniel hands her the restored uncut white pages.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Desperate wish to believe his original pages were victims of Julian's ego rather than genuine dramatic deadweight.",
                    "whole_life_pressure": "FedEx noon cutoff for his sister's mortgage paperwork.",
                    "sensory_perceptions": {
                        "sight": "Simone's unreadable face as she takes the top sheet; empty director's table behind row one.",
                        "hearing": "Boot heels approaching down the green-room corridor.",
                        "touch_and_kinesthetics": "Dry paper rustling between his fingers.",
                        "smell": "Warm copy paper and wool.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Rewriting those three pages four times in August trying to explain why the sister never left."],
                    "emotions": {
                        "surface_emotion": "warm_protective_assurance",
                        "hidden_underlying_emotion": "fragile_need_for_confirmation",
                    },
                    "needs": ["Get Simone to endorse the uncut pages before 11:00 AM"],
                    "intentions": "Lock Simone into running the original text at eleven before Julian can spin her.",
                    "internal_monologue": "Just say yes, Simone. Look at the pages, take the air back into the scene, and let Martha see what this play is supposed to sound like.",
                    "offscreen_activity": "Daniel walks Simone onto center tape and hands her the restored three-page Act Two monologue while urging her to run it at eleven.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Heightened operational focus before a high-stakes union visit.",
                    "whole_life_pressure": "Needs to verify fire-lane clearance and sign-in sheets before 10:00 AM call.",
                    "sensory_perceptions": {
                        "sight": "Daniel handing white pages to Simone; Julian emerging from the green-room hallway.",
                        "hearing": "Stage mics live in her headset.",
                        "touch_and_kinesthetics": "Pen ready over the Friday call log.",
                        "smell": "Coffee and warm booth electronics.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Checking Greg Okafor's arrival ETA at 11:00 AM sharp."],
                    "emotions": {
                        "surface_emotion": "steady_watchful_poise",
                        "hidden_underlying_emotion": "braced_for_collision",
                    },
                    "needs": ["Keep everyone strictly on the record"],
                    "intentions": "Monitor the stage floor from the booth without interrupting unless safety or union protocol requires it.",
                    "internal_monologue": "White pages out on the tape at nine-fifty-two, and Julian just stepped out of the green room with Rafael right behind him. Here comes the real stumble-through.",
                    "offscreen_activity": "Claire climbs back into the lighting booth, puts on her headset, and opens the Friday Equity logbook.",
                },
            ],
        },
        "screenplay_beat": {"script": script6},
        "player_handoff": {
            "active_dilemma": "Daniel is onstage right now handing Simone his restored uncut white pages before call, Rafael is walking out behind you waiting to see if you care about the work more than your tricks, and Martha plus Equity arrive in 68 minutes.",
            "prompt": "How do you enter the rehearsal stage?",
        },
    }

    # =========================================================================
    # BEAT 7: Fri Nov 6, 2026 - 10:04:00 UTC (+12 minutes)
    # Stage showdown. Julian stays behind director's table in full view of booth
    # and gives Simone the choice openly. Simone breaks Daniel's core Fog-of-War
    # false belief ON-SCREEN! Daniel pivots fiercely to what's in her coat pocket!
    # =========================================================================
    p7 = (
        "I walk out onto the empty stage just as Daniel is handing Simone the restored uncut white pages near center "
        "spike tape. I don't step onto her mark and I don't ask for my lighter back. I stand squarely behind the "
        'director\'s table in full view of the booth and say: "If you want the three explanatory pages back in Act Two, '
        "Daniel, we run them cold at eleven in front of Martha and the Equity deputy. Simone gets to decide which "
        'version she\'s willing to stand inside when the lights come up."'
    )
    script7 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING",
        "",
        "Julian stops squarely behind the director's table in full sight of the booth glass. Rafael leans silently against the proscenium arch ten paces away.",
        "",
        "JULIAN",
        "If you want the three explanatory pages back in Act Two, Daniel, we run them cold at eleven in front of Martha and the Equity deputy. Simone gets to decide which version she's willing to stand inside when the lights come up.",
        "",
        "Daniel lowers his blue folder an inch, giving Julian a tight, triumphant smile.",
        "",
        "DANIEL",
        "How democratic all of a sudden. Funny what a yellow Equity envelope does for a director's manners.",
        "Go ahead, Simone. Tell him you are tired of being carved up for an ego stunt and let us put the spine of the scene back where it belongs.",
        "",
        "Simone looks down at the fresh white sheets in her left hand. Her right hand stays tucked deep inside her wool coat pocket.",
        "",
        "SIMONE",
        "Stop talking about me like a hostage you just untied from a radiator, Daniel.",
        f"""Julian did not ambush your pages to show off. I walked into his office Monday night after blocking and asked him to cut all three of them myself. {sc("M", "person_or_agent", "npc_daniel", 75, {"knowledge_gained": "Learned directly from Simone that she requested the three Act Two page cuts herself", "cognitive_beliefs": "Ego-spectacle theory shattered on the floor", "emotional": "brisk_righteous_purpose -> blindsided_stung"}, "Simone shattered Daniel's core false belief aloud onstage")}""",
        "",
        "Dead quiet settles over the taped floor. Even Rafael shifts his weight off the arch.",
        "",
        "DANIEL",
        "What? Monday night? Simone, those pages are the reason the audience understands why she stays.",
        "",
        "SIMONE",
        f'No, Daniel. Those pages are a polite press release explaining her grief so nobody in row four gets uncomfortable. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "polite_tight_restraint -> fierce_unapologetic_ownership", "social_relational": "claimed_full_artistic_authorship_in_front_of_company"}, "Simone owned her creative choice openly rather than hiding behind Julian")}',
        "I turned down a streaming deal that would have bought my mother a house in Vermont because I wanted to feel what happened on this floor Wednesday night. Not recite a book report.",
        "",
        "Daniel's grip crumples the corner of his blue folder. He steps one pace closer to the tape, eyes dropping sharply to her coat pocket.",
        "",
        "DANIEL",
        "Fine. You wanted the cut. That still does not erase Tuesday's recording, and it sure as hell does not erase eleven-oh-eight by the freight lift.",
        f"""Do not stand here lecturing me about artistic purity while you still have Julian's brass lighter sitting in your right coat pocket, Simone. {sc("N", "rule_or_effect", "trg_lighter_custody_wager", 75, {"activation_status": "active -> firing", "intensity_level": "public_exposure_before_equity_arrival"}, "Daniel publicly called out the brass lighter in Simone's pocket, forcing the Custody Wager into the open", trigger_id="trg_lighter_custody_wager", targets=["npc_simone", "pc_julian"])}""",
        "Rafael quoted the wager word for word. Tell the booth why you kept it instead of dropping it on Claire's desk.",
        "",
        "Simone's fingers close visibly around the shape inside her pocket. She does not look at Daniel; her gaze locks straight onto Julian behind the table.",
        "",
        "CLAIRE (OVER MIC)",
        "Ten-oh-six. Fifty-four minutes until Martha and Greg Okafor walk through that door. Whatever is in anybody's pocket, settle it before call.",
    ])

    beat7 = {
        "turn_metadata": {
            "beat_id": 7,
            "scene_title": "The White Pages",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-06T10:04:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 10:04 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 minutes",
            "calendar_check": "Advances monotonically +12m from 09:52:00Z to 10:04:00Z (finishes around 10:06); moved cleanly from green_room to rehearsal_stage.",
            "why_cut_here": "Cuts the instant Simone shatters Daniel's script illusion AND Daniel counter-strikes by exposing Julian's brass lighter inside her coat pocket in front of the entire room.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants the text fight decided cleanly on Simone's agency; Daniel wants to salvage his moral authority after being blindsided; Simone wants both men to stop speaking over her choices.",
                    "what_if_they_fail": "If Simone refuses to clarify the lighter wager, Equity treats it as covert coercion regardless of who cut the pages.",
                    "why_now": "Fifty-four minutes until Martha and Greg Okafor arrive, and the hidden Custody Wager was just dragged into daylight.",
                },
                "value_charge_flip": "daniel_moral_monopoly: intact -> fractured (while lighter_wager_secrecy: private -> exposed_on_mic)",
                "active_opposition_and_clock": "Daniel pivoting ruthlessly to the corridor wager + 54 minutes to Martha and Greg Okafor's arrival.",
                "someone_behaves_badly": "Stung by Simone's reveal, Daniel immediately weaponizes her coat pocket publicly in front of Rafael and Claire's live booth mic.",
            },
            "core_problem": "IS: Simone destroys Daniel's rescue narrative by owning both the page cuts and her streaming sacrifice, yet she STILL holds Julian's brass lighter in her pocket—exposing the unresolved knot between engineered cues and real choice. SHOULD: Every person in the loft demands truth, yet Julian has still kept Martha's 72-hour ultimatum hidden.",
            "pressure_and_dilemma": "The Custody Transfer Wager is now completely public in front of Claire's mic and Rafael. Simone is staring straight across the director's table waiting to see whether Julian hides behind plausible deniability or finally drops his own armor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "blocked_by_exception",
                    "targets": ["npc_simone"],
                    "interaction_or_collision": "Blocked: Julian does not hold the lighter, has not clicked it, and Equity observer protocol is live.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "firing",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Fifty-four minutes until Martha and Equity deputy Greg Okafor arrive; Daniel's script motive just cracked, so he leans entirely on the corridor lighter wager.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "active_latent",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "Dormant during the confrontation; Rafael stands silently watching whether Simone chooses the cut scene they broke open Wednesday.",
                },
                {
                    "trigger_id": "trg_lighter_custody_wager",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "FIRES publicly: Daniel exposed Simone's custody of the brass lighter before the 36h deadline, forcing the binary decision (Claire's desk vs. Julian's pocket) into full public view.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian stayed cleanly behind the table and gave her the text choice openly",
                        "Daniel now knows she requested the page cuts and turned down a streaming deal",
                        "Daniel and Rafael both know the exact terms of the Custody Transfer Wager",
                    ],
                    "falsely_believes": [
                        "Julian's Friday tension is still about reputation or Tony stakes rather than an explicit firing deadline",
                    ],
                    "hides": [
                        "She is deciding right this second whether to turn Julian's own brass lighter straight back on him",
                    ],
                    "must_not_know": [
                        "Martha Rosen's private Monday 72-hour ultimatum against Julian",
                    ],
                    "nested_tom": [
                        "Simone believes Daniel is now scared that his own complaint might collapse if she refuses to play victim",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Simone herself asked Julian to cut his three explanatory pages on Monday",
                        "Simone turned down a lucrative streaming deal to feel Wednesday's kind of onstage flow",
                        "Simone still has Julian's brass lighter in her coat pocket",
                    ],
                    "falsely_believes": [
                        "Claire has not reported his covert Tuesday audio to Equity",
                    ],
                    "hides": [
                        "Deep embarrassment and grief that his lead actress called his favorite pages a 'polite press release'",
                    ],
                    "must_not_know": [
                        "Martha's Monday 72-hour ultimatum",
                        "Claire's side memo to Greg Okafor about Tuesday's covert recording",
                    ],
                    "nested_tom": [
                        "Daniel believes Julian will squirm now that the corridor lighter wager is out on Claire's open mic",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Simone requested the Act Two cuts herself and turned down a streaming deal for this play",
                        "Simone kept Julian's brass lighter in her coat pocket",
                    ],
                    "falsely_believes": [
                        "Simone might still drop the lighter on Claire's desk to protect herself from Equity fallout",
                    ],
                    "hides": [
                        "A sudden surge of respect for Simone refusing to let Daniel speak for her",
                    ],
                    "must_not_know": [
                        "Martha's Monday 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Rafael believes Daniel just lost half the room the second Simone owned the page cuts",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Simone requested the Monday page cuts herself",
                        "Julian's brass lighter is still inside Simone's coat pocket right now",
                        "Martha and Greg Okafor arrive in 54 minutes",
                    ],
                    "falsely_believes": [
                        "Julian's safest move is to ask Simone to put the lighter on the desk immediately before Equity arrives",
                    ],
                    "hides": [
                        "She is relieved Simone finally told Daniel the truth about the yellow pages",
                    ],
                    "must_not_know": [
                        "Martha's Monday 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Claire believes Daniel just realized his play's strongest defender is not on his side about the text",
                    ],
                },
            },
            "cause_and_effect": "Julian steps behind the table and hands Simone public authority over the Act Two text -> Because of that, Simone shatters Daniel's ego-rewrite accusation by owning the page cuts aloud, forcing a cornered Daniel to expose the brass lighter in her pocket -> Irreversible consequence: Daniel's Fog-of-War blind spot breaks AND trg_lighter_custody_wager reaches open public reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Stays silent to spare Daniel's feelings or dramatically defends Julian as a misunderstood genius.",
                    "original_chosen_reaction": "Cuts through Daniel's patronizing rescue act without excusing Julian, owning both the page cuts and her streaming sacrifice in one clean blade.",
                    "new_light_reframe": "Establishes Simone as the true artistic center of gravity in the loft.",
                    "voice_fingerprint_check": "Sharp, unsentimental, devastatingly concrete ('untied from a radiator', 'polite press release', 'house in Vermont').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Crumples into immediate apology and abandons his complaint.",
                    "original_chosen_reaction": "Takes the gut-punch to his text pride and pivots instantly to the one hard physical fact still on the board: the brass lighter in her pocket.",
                    "new_light_reframe": "Keeps real dramatic friction alive; wounded playwrights do not surrender easily.",
                    "voice_fingerprint_check": "Quick, stinging rhetorical counterpunch ('What a yellow Equity envelope does for a director's manners').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Startled, sobering hit of real gratitude—she just defended the work without being cued, and now she is looking straight at him with the lighter in her hand.",
                    "whole_life_pressure": "Fifty-four minutes until Martha Rosen walks through the door expecting locked Act Two pages.",
                    "sensory_perceptions": {
                        "sight": "Simone's left hand holding crisp white pages, right hand shaped around the brass lighter in her pocket; Daniel's crumpled blue folder.",
                        "hearing": "Claire's dry countdown crackling down from the booth; faint hum of the freight lift far below.",
                        "touch_and_kinesthetics": "Cool laminated surface of the director's table under his palms.",
                        "smell": "Fresh toner, rain-damp wool, stale stage dust.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Monday night when Simone sat across from him after rehearsal and circled those three pages in heavy graphite."],
                    "emotions": {
                        "surface_emotion": "open_still_accountability",
                        "hidden_underlying_emotion": "razor_tension_at_the_edge_of_unscripted_honesty",
                    },
                    "needs": ["Meet Simone's gaze without retreating into games", "Let her resolve the lighter wager on her own terms"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilaration of finally speaking with zero masks—not triggered by brass, purely chosen by herself.",
                    "whole_life_pressure": "Five o'clock streaming deadline feels smaller by the second compared to what is alive in this loft.",
                    "sensory_perceptions": {
                        "sight": "Daniel's face draining of smugness; Julian standing exposed behind the table with nothing to hide behind.",
                        "hearing": "Claire's crisp fifty-four-minute clock.",
                        "touch_and_kinesthetics": "The warm brass cylinder tucked cleanly against her palm inside her pocket.",
                        "smell": "Fresh white paper and cedar.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Julian's eyes Wednesday night when he handed her the lighter unclicked instead of using it."],
                    "emotions": {
                        "surface_emotion": "commanding_lucid_fire",
                        "hidden_underlying_emotion": "fierce_hope_that_julian_will_finally_meet_her_without_a_mask",
                    },
                    "needs": ["See whether Julian tries to spin the lighter or owns it straight in front of everyone"],
                    "intentions": "Hold Julian's gaze until he answers Daniel's challenge honestly.",
                    "internal_monologue": "There. Daniel finally knows the pages were mine, and he still went straight for my pocket like a prosecutor. Good. Look at Julian behind the table, hands bare, no tricks left. Show me who you are without the glass, Julian.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Acute humiliation over his three beloved pages being dismissed as a 'book report' driving him to double down on the lighter wager.",
                    "whole_life_pressure": "Cannot lose control of his own play AND face an Equity inquiry where his Tuesday tape might boomerang.",
                    "sensory_perceptions": {
                        "sight": "Simone refusing to glance back at him; Rafael's silent appraisal from the arch.",
                        "hearing": "His own voice echoing sharper than he intended in the high loft.",
                        "touch_and_kinesthetics": "Bent cardboard corner of his blue folder digging into his thumb.",
                        "smell": "Dust and wet wool.",
                        "taste": "Bitter bile beneath stale mint.",
                    },
                    "triggered_memories": ["Rehearsals in Chicago where a director and lead actress froze him out of his own premiere."],
                    "emotions": {
                        "surface_emotion": "cutting_prosecutorial_challenge",
                        "hidden_underlying_emotion": "bruised_authorship_grief",
                    },
                    "needs": ["Force the truth about the lighter wager out before Equity arrives", "Not walk out of this room looking like a fool"],
                    "intentions": "Pin Julian on the corridor wager and watch whether Simone finally sets the lighter down.",
                    "internal_monologue": "She asked him to cut them. Monday night. She called my grief monologue a polite press release in front of Rafael. Fine, maybe the text needed air, I can swallow that in private, not here. Explain the damn lighter in her pocket, Julian.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Growing conviction that Simone and Julian actually have a shot at making something unforgettable if Julian drops the cute games right now.",
                    "whole_life_pressure": "Fifty-four minutes until the producer decides whether this show stays alive.",
                    "sensory_perceptions": {
                        "sight": "Simone holding the center of the floor without raising her voice; Julian motionless behind the table.",
                        "hearing": "The quiet snap of Daniel's folder edge.",
                        "touch_and_kinesthetics": "Cool plaster arch supporting his shoulder.",
                        "smell": "Coffee drifting from the hallway.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Simone outlasting him by half a breath Wednesday night."],
                    "emotions": {
                        "surface_emotion": "quiet_alert_stillness",
                        "hidden_underlying_emotion": "fierce_investment_in_keeping_the_cut_pages",
                    },
                    "needs": ["See Julian drop the parlor tricks so they can run the real Act Two at eleven"],
                    "intentions": "Stay silent until the lighter is settled, then back the yellow cut pages for the stumble-through.",
                    "internal_monologue": "She turned down a streaming deal for Wednesday night and cut the pages herself. Daniel just ran straight into a brick wall. Your turn, Julian. Do not blow this with a cute speech.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp relief that the artistic dispute just cleared up, paired with strict vigilance over the Equity clock.",
                    "whole_life_pressure": "Needs the room completely settled and warmed up before Martha and Greg Okafor enter.",
                    "sensory_perceptions": {
                        "sight": "Three principals locked in a clean triangle on the floor; Julian staying squarely behind the director's table.",
                        "hearing": "Every crisp syllable through her stage mics.",
                        "touch_and_kinesthetics": "Intercom toggle cool beneath her fingers.",
                        "smell": "Warm electronics.",
                        "taste": "Coffee.",
                    },
                    "triggered_memories": ["Opening-week breakthroughs that only happen after the worst argument in the building."],
                    "emotions": {
                        "surface_emotion": "focused_booth_command",
                        "hidden_underlying_emotion": "quiet_relief_the_truth_is_finally_on_the_table",
                    },
                    "needs": ["Get the lighter resolved before Martha arrives"],
                    "intentions": "Keep the clock visible and hold call until the air clears.",
                    "internal_monologue": "Well, that explains Thursday. Simone cut the pages herself and still has his lighter in her pocket. Fifty-four minutes, people. Clear the junk off the table so we can actually rehearse.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script7},
        "player_handoff": {
            "active_dilemma": "Simone just broke Daniel's core false belief by owning the Act Two cuts aloud, and a cornered Daniel immediately exposed your brass lighter inside her coat pocket in front of Rafael and Claire's live booth mic.",
            "prompt": "With Simone locking eyes on you across the director's table, what do you say or do?",
        },
    }

    # =========================================================================
    # BEAT 8: Fri Nov 6, 2026 - 10:11:00 UTC (+7 minutes) -> CLIFFHANGER FINALE!
    # Julian keeps both hands flat on the script and tells Simone to tell the truth
    # about the lighter too and drop every trick.
    # Simone flips the script: clicks his own brass lighter inches from his hand,
    # puts it in his coat pocket ON HER TERMS (demanding Julian's own truth about Martha!),
    # chooses the cut pages without parlor rules, and Claire announces Martha Rosen &
    # Equity deputy Greg Okafor just arrived early at the freight elevator!
    # =========================================================================
    p8 = (
        "I stay behind the director's table with both hands flat on the yellow script pages so nobody can claim "
        "I'm crowding the floor. Looking straight at Simone while Daniel watches her coat pocket, I say: "
        '"Tell him the truth about the lighter too, Simone. If you want to drop it on Claire\'s desk right now '
        "and hand me to Equity, do it. If we're keeping the cut, we keep it without a single trick left in the room.\""
    )
    script8 = "\n".join([
        "INT. ST. MARK REPERTORY - REHEARSAL STAGE - MORNING",
        "",
        "Julian presses both palms flat onto the yellow script pages. Simone lets the crisp white monologue sheets drift down onto a folding chair beside Daniel.",
        "",
        "JULIAN",
        "Tell him the truth about the lighter too, Simone. If you want to drop it on Claire's desk right now and hand me to Equity, do it. If we're keeping the cut, we keep it without a single trick left in the room.",
        "",
        "Simone pulls the tarnished brass lighter from her coat pocket, holding it cleanly in the light so Daniel, Rafael, and the booth glass all see it.",
        "",
        "SIMONE",
        "Here is the truth, Daniel. He used this cheap piece of brass for three weeks to strip my polite voice off, and I hated how fast it worked.",
        "Wednesday night he handed it to me unclicked and gave me the exit door. I kept it in my coat because I wanted to see whether the man behind the table could survive one hour without pulling a string.",
        "",
        "She crosses straight to the director's table, stopping two feet from Julian's flat hands. Nobody in the loft moves.",
        "",
        "With one deliberate flick of her thumb, Simone clicks the brass lighter once inches from Julian's wrist, then slides it straight into the pocket of his wool coat draped over the chair.",
        "",
        f"""The single metallic snap rings clear across the quiet room. {sc("W", "object", "obj_brass_lighter", 50, {"spatial_location": "julian_coat_pocket", "ownership_possession": "returned_by_simone_on_equal_terms"}, "Simone clicked the lighter herself in front of Julian and slipped it into his coat pocket")} {sc("N", "rule_or_effect", "trg_lighter_custody_wager", 100, {"activation_status": "active -> expired", "intensity_level": "resolved_by_reciprocal_inversion"}, "Simone completed the Custody Transfer Wager by returning the lighter into Julian's coat pocket while inverting the candor cue onto him", trigger_id="trg_lighter_custody_wager", targets=["npc_simone", "pc_julian"])} {sc("N", "rule_or_effect", "trg_lighter_candor", 75, {"activation_status": "active -> firing", "intensity_level": "inverted_reciprocal_candor_on_julian"}, "Simone turned Julian's own brass-lighter candor cue back on him, stripping the unilateral hierarchy", trigger_id="trg_lighter_candor", targets=["npc_simone", "pc_julian"])}""",
        "",
        "SIMONE",
        f"""My turn to click it, Julian. No tricks left in the room means you too. {sc("M", "person_or_agent", "npc_simone", 75, {"emotional": "commanding_lucid_fire -> unguarded_equal_resolve", "social_relational": "chose_authentic_unscripted_partnership_over_games"}, "Simone claimed full parity and demanded Julian's own hidden truth")}""",
        "We are running the yellow cut pages at eleven. Rafael, give me Wednesday night again without a single wager attached.",
        "",
        "RAFAEL",
        f'Done. Yellow pages, no parlor rules. Look alive, Daniel, she just saved your second act. {sc("M", "person_or_agent", "npc_rafael", 50, {"social_relational": "aligned_with_simone_and_cut_pages"}, "Rafael backed the yellow cut pages cleanly")}',
        "",
        "Daniel stares at his white sheets lying on the folding chair, then at Julian's coat pocket. His voice comes out lower, rougher.",
        "",
        "DANIEL",
        f'You two are out of your minds. I am not deleting Tuesday\'s audio, Julian, and I am not lying to Martha either. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "cutting_prosecutorial_challenge -> shaken_grudging_unease", "social_relational": "refuses_to_withdraw_inquiry_yet_unsure_of_text"}, "Daniel stood by his institutional accountability while visibly shaken over the Act Two text")}',
        "If the yellow pages earn their keep in front of Martha, fine. We fight about the script like adults after Equity leaves.",
        "",
        "Simone stays two feet from the table, voice dropping low enough for Julian alone.",
        "",
        "SIMONE",
        "Now pay your own rider before the room fills up. What did Martha Rosen actually threaten you with on Monday?",
        "",
        "The booth intercom buzzes sharp overhead.",
        "",
        "CLAIRE (OVER MIC)",
        f'Scratch fifty minutes, everybody. Front desk just buzzed. Martha Rosen and Equity deputy Greg Okafor showed up early. {sc("N", "rule_or_effect", "trg_spike_tape_mirror", 50, {"activation_status": "active -> suppressed", "intensity_level": "suspended_by_equity_observer_exception"}, "Equity deputy Greg Okafor arriving early triggers the explicit scope exception suspending the whisper-debt compact", trigger_id="trg_spike_tape_mirror", targets=["npc_simone", "npc_rafael"])} {sc("W", "location", "loc_rehearsal_stage", 50, {"access_security": "open_equity_observer_protocol -> live_producer_and_equity_inspection"}, "Martha Rosen and Greg Okafor just buzzed the freight elevator early")}',
        "They are in the freight elevator right now. You have ninety seconds.",
    ])

    beat8 = {
        "turn_metadata": {
            "beat_id": 8,
            "scene_title": "Ninety Seconds to the Elevator",
            "location_id": "rehearsal_stage",
            "in_world_timestamp": "2026-11-06T10:11:00Z",
            "in_world_day_label": "Friday, Nov 06, 2026 | 10:11 AM",
        },
        "author_simulation": {
            "time_step_duration": "7 minutes",
            "calendar_check": "Advances monotonically +7m from 10:04:00Z to 10:11:00Z; continuous spatial blocking on rehearsal_stage.",
            "why_cut_here": "Cuts on a razor-sharp HBO season-episode cliffhanger: Simone just clicked Julian's own lighter in his face demanding the truth about Martha's threat, and Martha plus Equity deputy Greg Okafor are ninety seconds away in the elevator.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Simone wants Julian's real, unguarded truth before she goes to war for his production; Daniel wants real accountability without letting his play die; Martha and Equity want answers in ninety seconds.",
                    "what_if_they_fail": "If Julian lies to Simone in these ninety seconds, their fragile reciprocal parity dies right before the producer walks in; if he tells the truth, he puts his survival completely in her hands.",
                    "why_now": "Martha Rosen and Greg Okafor just buzzed the elevator forty-five minutes early.",
                },
                "value_charge_flip": "julian_unilateral_control: dissolved -> reciprocal_vulnerability_at_90s_cliffhanger",
                "active_opposition_and_clock": "90 seconds until Martha Rosen and Equity deputy Greg Okafor step out of the freight elevator + Daniel keeping Tuesday's audio live.",
                "someone_behaves_badly": "None gratuitous—Daniel stubbornly refuses to retract his Equity complaint even after losing the script vote, preserving real adult friction.",
            },
            "core_problem": "IS: Authentic artistic flow and reciprocal adult respect just beat unilateral mind games, yet Julian is now standing completely unarmored with ninety seconds before the producer who threatened to fire him enters the loft. SHOULD: Simone refuses to enter that firing line alongside a director who still hides behind polish.",
            "pressure_and_dilemma": "Ninety seconds before the freight elevator opens. Julian must decide whether to tell Simone the raw truth about Martha's 72-hour ultimatum right here in front of an uneasy Daniel and watchful Rafael—or lie to protect his status and lose the one real human connection he just earned.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_lighter_candor",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Dramatic inversion: Simone clicks the lighter once in Julian's face before Equity steps off the elevator, turning his own candor threshold back onto him before the scope exception kicks in.",
                },
                {
                    "trigger_id": "trg_daniel_equity_clock",
                    "status": "firing",
                    "targets": ["npc_daniel", "npc_claire"],
                    "interaction_or_collision": "Peak payoff: Martha Rosen and Equity deputy Greg Okafor just arrived early and are ninety seconds from stepping onto the floor.",
                },
                {
                    "trigger_id": "trg_spike_tape_mirror",
                    "status": "suppressed_by_context",
                    "targets": ["npc_simone", "npc_rafael"],
                    "interaction_or_collision": "Explicit scope exception activates immediately as producer Martha Rosen and Equity deputy Greg Okafor enter the rehearsal room.",
                },
                {
                    "trigger_id": "trg_lighter_custody_wager",
                    "status": "expired_explicitly",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Resolved explicitly ahead of the 11:08 AM deadline: Simone returned the lighter directly into Julian's coat pocket while demanding reciprocal armor-off truth from him.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian did not blink when offered the Equity exit door and committed to zero tricks",
                        "She returned his lighter into his coat pocket on equal terms after clicking it at him",
                        "Martha Rosen and Greg Okafor are ninety seconds away",
                    ],
                    "falsely_believes": [
                        "Julian might still try to deflect her question about Monday's threat if he panics about the elevator",
                    ],
                    "hides": [
                        "If Julian gives her one unvarnished sentence of truth right now, she is ready to call her agent at lunch and turn down the streaming series for good",
                    ],
                    "must_not_know": [
                        "The exact terms of Martha's Monday 72-hour ultimatum (unless Julian tells her next beat!)",
                    ],
                    "nested_tom": [
                        "Simone believes Julian realizes she did not put that lighter in his coat out of obedience, but out of deliberate adult choice",
                    ],
                },
                "npc_daniel": {
                    "knows": [
                        "Simone and Rafael both chose the yellow cut pages without any parlor rules attached",
                        "Simone returned Julian's brass lighter into his coat pocket publicly",
                        "Martha Rosen and Greg Okafor are ninety seconds from entering",
                    ],
                    "falsely_believes": [
                        "Greg Okafor has no knowledge that Daniel secretly recorded Tuesday's rehearsal without cast consent",
                    ],
                    "hides": [
                        "He is suddenly torn between wanting Julian disciplined and realizing this cut version of Act Two might be the best theater he has ever written",
                    ],
                    "must_not_know": [
                        "Claire flagged his covert Tuesday audio to Greg Okafor",
                        "Martha's private Monday 72-hour ultimatum",
                    ],
                    "nested_tom": [
                        "Daniel believes Martha will still grill Julian hard over the hallway wager even if Simone defends the script cuts",
                    ],
                },
                "npc_rafael": {
                    "knows": [
                        "Simone chose the yellow cut pages and killed the parlor games cleanly",
                        "Martha Rosen and Equity deputy Greg Okafor arrive in ninety seconds",
                    ],
                    "falsely_believes": [
                        "Julian is sweating mainly over the Equity complaint rather than a separate Monday ultimatum",
                    ],
                    "hides": [
                        "He is genuinely excited to run Act Two cold in front of Martha right now",
                    ],
                    "must_not_know": [
                        "Martha's Monday 72-hour firing ultimatum",
                    ],
                    "nested_tom": [
                        "Rafael believes Simone just took control of the entire loft without raising her voice once",
                    ],
                },
                "npc_claire": {
                    "knows": [
                        "Martha Rosen and Greg Okafor just buzzed the freight elevator early at 10:11 AM",
                        "Simone publicly returned Julian's lighter on her own terms and backed the yellow cut pages",
                        "trg_spike_tape_mirror is now formally suspended under Equity observer presence",
                    ],
                    "falsely_believes": [
                        "The only remaining bombshell is Greg Okafor questioning Daniel about his covert recording",
                    ],
                    "hides": [
                        "She is silently rooting for Julian to keep his mouth clean for the next two hours so this show actually opens",
                    ],
                    "must_not_know": [
                        "Martha's private Monday 72-hour firing ultimatum",
                    ],
                    "nested_tom": [
                        "Claire believes Daniel has no idea Greg Okafor is going to ask him about union recording consent",
                    ],
                },
            },
            "cause_and_effect": "Julian lays his hands flat on the script and offers Simone the Equity exit with zero tricks -> Because of that, Simone clicks his own brass lighter in his face, returns it to his coat pocket on equal terms, backs the cut pages, and demands his hidden Monday truth right as Martha Rosen and Greg Okafor buzz the elevator -> Irreversible consequence: the unilateral manipulation era ends, trg_lighter_custody_wager resolves into reciprocal parity, and Chunk 2 opens with ninety seconds before producer and Equity walk onstage.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a soft romantic speech or tosses the lighter into a trash can.",
                    "original_chosen_reaction": "Clicks Julian's own brass lighter inches from his wrist before slipping it into his coat pocket, demanding his hidden truth about Martha on the exact same terms.",
                    "new_light_reframe": "Masterstroke thematic inversion: turns an instrument of asymmetric control into a charged symbol of mutual adult parity.",
                    "voice_fingerprint_check": "Crisp, fearless, deeply intimate without sentimentality ('My turn to click it, Julian', 'pay your own rider').",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Suddenly becomes Julian's best friend and deletes the recording.",
                    "original_chosen_reaction": "Refuses to delete Tuesday's tape or fold his ethical line, while grudgingly agreeing to judge the yellow cut pages on their feet.",
                    "new_light_reframe": "Preserves genuine, grounded adult antagonism heading into Chunk 2.",
                    "voice_fingerprint_check": "Stubborn, unpolished honesty ('You two are out of your minds', 'fight about the script like adults').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Disarming shock of hearing his own brass click aimed straight at his defenses, paired with an electric pull toward Simone that feels completely unscripted.",
                    "whole_life_pressure": "Ninety seconds until Martha Rosen and Equity deputy Greg Okafor step out of the freight elevator.",
                    "sensory_perceptions": {
                        "sight": "Simone's steady gaze two feet across the yellow pages; his wool coat pocket holding the returned brass lighter; the red elevator indicator light beginning to climb above the corridor door.",
                        "hearing": "The crisp metallic echo of her click still fading; Claire's ninety-second warning; distant freight-cable hum.",
                        "touch_and_kinesthetics": "Warmth radiating off Simone's sleeve two feet away; cool script paper beneath his flat palms.",
                        "smell": "Cedar, rain-damp wool, faint lighter brass.",
                        "taste": "Sharp dry air.",
                    },
                    "triggered_memories": ["Monday afternoon in Martha Rosen's office when she told him he had seventy-two hours to make Act Two bleed or she would bring in a commercial closer."],
                    "emotions": {
                        "surface_emotion": "naked_still_attention",
                        "hidden_underlying_emotion": "charged_vertigo_at_being_truly_seen",
                    },
                    "needs": ["Answer Simone honestly or deflect in the next ninety seconds", "Prepare to face Martha and Greg Okafor"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Clean, intoxicating rush of choosing someone as an equal rather than being steered—heart-steady creative flow spilling straight into off-script life.",
                    "whole_life_pressure": "Ninety seconds before an Equity observer sits in row four; streaming deadline at 5 PM.",
                    "sensory_perceptions": {
                        "sight": "Julian's palms flat and unguarded on the yellow script; Daniel's stunned stance by the folding chair.",
                        "hearing": "The elevator hum growing louder through the brick wall.",
                        "touch_and_kinesthetics": "Her own pocket light again; warmth tingling along her thumb where she snapped his brass lid.",
                        "smell": "Lighter brass, cedar, cold morning rain drifting from the shaft.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Every director who ever flinched when an actress asked them to risk half as much as they demanded onstage."],
                    "emotions": {
                        "surface_emotion": "razor_quiet_intimacy",
                        "hidden_underlying_emotion": "fierce_hope_he_answers_honestly_before_the_doors_open",
                    },
                    "needs": ["Hear Julian tell her the unvarnished truth about Monday in the next ninety seconds"],
                    "intentions": "Hold her ground two feet across the table and wait for Julian's answer before the elevator doors slide open.",
                    "internal_monologue": "Your move, Julian. I put it back in your coat pocket with my eyes wide open and zero tricks left on this floor. Ninety seconds until Martha walks out of that lift. Do not lie to me now.",
                },
                {
                    "character_id": "npc_daniel",
                    "entity_type": "human",
                    "unconscious_effects": "Painful, sobering split between wanting his ethical complaint heard and realizing his play might actually survive because of the cut.",
                    "whole_life_pressure": "Martha Rosen is ninety seconds away and his sister's mortgage deadline is still noon.",
                    "sensory_perceptions": {
                        "sight": "His white uncut pages sitting ignored on the folding chair; Simone standing two feet from Julian.",
                        "hearing": "The freight elevator grinding up past the third floor.",
                        "touch_and_kinesthetics": "Phone heavy in his coat pocket.",
                        "smell": "Dust and cold metal.",
                        "taste": "Dry mouth.",
                    },
                    "triggered_memories": ["The forty seconds on Wednesday night when the loft went completely silent."],
                    "emotions": {
                        "surface_emotion": "grudging_stubborn_guard",
                        "hidden_underlying_emotion": "unsettled_respect_for_simones_spine",
                    },
                    "needs": ["Stand by his safety principles without looking petty in front of Martha and Greg"],
                    "intentions": "Take his seat in row four and let Act Two speak for itself when Martha sits down.",
                    "internal_monologue": "She clicked his own lighter in his face and put it back in his coat like she owns the building. Fine. Let Martha and Greg sort out the conduct. If those yellow pages actually bleed at ten-fifteen, I will deal with my bruised ego later.",
                },
                {
                    "character_id": "npc_rafael",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, wired actor's adrenaline—no games left, producer arriving early, real stakes on the line.",
                    "whole_life_pressure": "This stumble-through is effectively an audition to keep the whole show from being gutted.",
                    "sensory_perceptions": {
                        "sight": "Simone and Julian locked across the yellow script; Daniel picking up his folder.",
                        "hearing": "Freight lift slowing toward the fourth-floor landing.",
                        "touch_and_kinesthetics": "Shoulders loose, breathing deep into his ribs.",
                        "smell": "Stage dust and coffee.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["His best opening night back at NYU when everything almost fell apart five minutes before curtain."],
                    "emotions": {
                        "surface_emotion": "sharp_ready_grin",
                        "hidden_underlying_emotion": "wired_anticipation",
                    },
                    "needs": ["Hit his downstage cross cleaner and truer than Wednesday night"],
                    "intentions": "Take his stage-right mark and give Simone every ounce of presence he has when Martha walks in.",
                    "internal_monologue": "No parlor rules, yellow pages, producer in ninety seconds. Now this actually feels like Broadway. Let us run it.",
                },
                {
                    "character_id": "npc_claire",
                    "entity_type": "human",
                    "unconscious_effects": "Pure stage-manager combat focus—ninety seconds to lock the room into flawless union readiness.",
                    "whole_life_pressure": "Must hand Greg Okafor clean logs and keep Martha calm.",
                    "sensory_perceptions": {
                        "sight": "Work-lights at clean full brightness; all four company members visible on the open floor.",
                        "hearing": "Freight elevator bell chiming faint down the hall.",
                        "touch_and_kinesthetics": "Equity logbook squared neatly beside her headset cord.",
                        "smell": "Warm lighting console.",
                        "taste": "Cold coffee.",
                    },
                    "triggered_memories": ["Her calmest tech weeks when crisis forced everybody to stop posturing."],
                    "emotions": {
                        "surface_emotion": "crisp_commanding_readiness",
                        "hidden_underlying_emotion": "quiet_admiration_for_how_simone_handled_that_lighter",
                    },
                    "needs": ["Greet Martha and Greg Okafor smoothly and launch Act Two on schedule"],
                    "intentions": "Step down from the booth to meet the elevator door with the Friday call sheet in hand.",
                    "internal_monologue": "Ninety seconds. The lighter is off the floor, the whisper wager is suspended, everybody agreed on the yellow pages, and Greg Okafor is about to ask Daniel where he got his Tuesday audio. Deep breath, Claire. Showtime.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": script8},
        "player_handoff": {
            "active_dilemma": "Simone just clicked your own brass lighter in your face, slipped it back into your coat pocket on equal terms, and asked what Martha Rosen actually threatened you with on Monday—with Martha and Equity deputy Greg Okafor ninety seconds away in the freight elevator.",
            "prompt": "What do you tell Simone before the elevator doors open?",
        },
    }

    return [
        (p1, beat1),
        (p2, beat2),
        (p3, beat3),
        (p4, beat4),
        (p5, beat5),
        (p6, beat6),
        (p7, beat7),
        (p8, beat8),
    ]


def main() -> None:
    seed = json.loads(SEED_PATH.read_text(encoding="utf-8"))
    engine = RPGStateEngine(seed)
    beats = build_beats(seed)

    total_errors = 0
    total_warnings = 0

    print(f"Building Chunk 1 for {seed['title']} ({len(beats)} beats)...")
    for idx, (player_input, beat_json) in enumerate(beats, start=1):
        v = validate_beat(beat_json, engine, player_input=player_input)
        print(
            f"  Beat {idx:02d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"words={v.metrics.get('clean_words')} "
            f"dial_ratio={v.metrics.get('dialogue_ratio')} "
            f"inline_sc={v.metrics.get('inline_state_changes')} "
            f"errors={len(v.errors)} warnings={len(v.warnings)}"
        )
        for e in v.errors:
            print(f"    ERROR: {e}")
        for w in v.warnings:
            print(f"    WARN:  {w}")
        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {idx} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {idx} produced warnings: {v.warnings}"

        engine.apply_beat(player_input, beat_json)

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "CHUNK_01_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=2,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_02_handoff.md",
    )

    visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "beats": engine.beat_count,
        "total_errors": total_errors,
        "total_warnings": total_warnings,
        "visible_words": visible_words,
        "total_words_with_notes": total_words_with_notes,
        "active_triggers_count": len(active_triggers),
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 01 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
