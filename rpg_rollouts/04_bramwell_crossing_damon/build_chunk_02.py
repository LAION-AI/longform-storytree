"""Build Chunk 2 (Beats 9-16) for Bramwell Crossing: The Red Vervain.

Starts reproducibly from the verified Chunk 1 checkpoint (`beat_count == 8` via
`RPGStateEngine.load_checkpoint(OUT_DIR)`), validates every new beat (Beats 9-16)
with zero errors and zero warnings, folds world/mind/narrative state
deterministically, and exports:
  - world_state.json (16 cumulative beats)
  - beats.jsonl (16 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 16 beats)
  - benchmark_qa.jsonl (all 16 beats)
  - chunk_03_handoff.md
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


def build_chunk_2_beats() -> list[tuple[str, dict[str, Any]]]:
    """Return the 8 sequential (player_move, beat_json) pairs for Chunk 2 (Beats 9-16)."""

    # =========================================================================
    # BEAT 9: The Unedited Tape
    # =========================================================================
    move_9 = (
        "I leave Clara's brass locket untouched on the damp cedar railing, keep both hands "
        "open in plain view, and tell Isabel calmly that I see the tiny red recording light "
        "inside her clutch clasp and will not ask her to turn it off. Stripping away every "
        "ounce of parlor charm, I give them both the unedited truth in twenty seconds: Tuesday "
        "night behind Creek Tavern I wiped my fangs from Isabel's memory to protect myself, "
        "Thursday night I layered the Silver-Glass protocol onto her own real reporter's instinct "
        "with two built-in kill-switches for source danger and Clara's word, and in 1864 neither "
        "Halvorsen brother set that cellar fire. Then I look cleanly at Clara and invite her to "
        "speak the exact clause that shuts down my compulsion on Isabel for good before Martha "
        "pushes through the glass."
    )
    beat_9 = {
        "turn_metadata": {
            "beat_id": 9,
            "scene_title": "The Unedited Tape",
            "location_id": "loc_heritage_gala_veranda",
            "in_world_timestamp": "2026-10-31T20:14:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 8:14 PM",
        },
        "author_simulation": {
            "time_step_duration": "60 seconds",
            "calendar_check": "Advances monotonically +60s from 2026-10-31T20:13:00Z to 2026-10-31T20:14:00Z (Saturday night); spatial placement remains heritage_gala_veranda with Martha closing on the glass doors.",
            "why_cut_here": "Enters directly on Damian's unvarnished confession with the recorder live; cuts the instant Sheriff Martha swings the veranda door open while a metallic crash erupts from Henrik's clash with the flanking deputies below.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Isabel demands proof of where Damian's compulsion ended and her own mind began; Clara demands a clean shutdown of Isabel's tether before Martha arrives; Damian wants to honor both women's sovereignty without fleeing the trap.",
                    "what_if_they_fail": "If Isabel stays trapped inside a broken compulsion, she bolts straight into Martha's arms with a live confession tape; if Clara hesitates, Martha traps all three on the terrace.",
                    "why_now": "Sheriff Martha is ten steps from the veranda latch and her two armed deputies are colliding with Henrik in the dark boxwood alley below.",
                },
                "value_charge_flip": "concealment: + -> stripped_open",
                "active_opposition_and_clock": "Sheriff Martha advancing with vervain-spiked cider; two deputies armed with a silver lockbox below the veranda steps; live audio recorder running in Isabel's clutch.",
                "someone_behaves_badly": "Isabel refuses to accept Damian's honesty as absolution and bluntly warns him that building a polite off-switch into a stolen mind still makes him a thief.",
            },
            "core_problem": "Damian believes confessing his safeguards on live tape earns a clean truce; Isabel insists a gilded cage with an emergency exit is still a violation of her mind.",
            "pressure_and_dilemma": "None of the three can step back into the crowded ballroom without walking into Martha's ambush, yet staying on the veranda puts Isabel's live recording and Clara's unfastened locket within reach of the Sheriff.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "obj_vervain_locket rests untouched on the wet cedar railing; 24-hour bloodstream clearance has just begun (1 minute elapsed), so Clara remains physiologically immune even though she believes she stands unarmored.",
                },
                {
                    "trigger_id": "trg_isabel_selective_amnesia",
                    "status": "expired_explicitly",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Having already fractured on Martha's 1864 cellar cue, Damian's explicit unedited confession on live tape completes memory integration and permanently dissolves the selective amnesia.",
                },
                {
                    "trigger_id": "trg_isabel_silver_cufflink_tell",
                    "status": "suppressed_by_context",
                    "targets": ["npc_isabel"],
                    "interaction_or_collision": "Clara directly invokes the built-in scope exception ('Pauses immediately if Clara directly asks Isabel to stop digging'), cleanly releasing Isabel's journalistic compulsion on the spot.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "Damian continues holding every clause inside the Gala Pavilion with zero feeding and zero compulsion while Henrik guards the garden stairs below.",
                },
            ],
            "who_knows_what": {
                "npc_isabel": {
                    "knows": [
                        "Damian saw the red light on her clutch recorder and confessed Tuesday night and Thursday's protocol anyway",
                        "Her own sharpness with Arthur Penn was real, though Damian nudged the timing and memo drop",
                        "Clara just invoked the kill-switch clause that lifted the lingering pressure behind Isabel's ribs",
                        "Damian claims neither Halvorsen brother started the 1864 cellar fire",
                    ],
                    "falsely_believes": [
                        "Clara is completely vulnerable to compulsion right now with the locket off her throat"
                    ],
                    "hides": [
                        "She is keeping the recorder running through Martha's arrival so she has both sides on tape"
                    ],
                    "must_not_know": [
                        "Clara still has 23 hours and 59 minutes of residual vervain protection in her bloodstream",
                        "Henrik is the man currently confronting Martha's deputies in the dark hedge below",
                    ],
                    "nested_tom": [
                        "Isabel believes Damian expects her to forgive him for being candid, so she withholds forgiveness to keep total ownership of her own verdict"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian built Clara's own word as an off-switch into Isabel's compulsion Thursday night before the manor wager",
                        "Isabel's evening clutch has been recording every word on the veranda",
                        "Damian did not touch the brass locket or attempt eye contact once",
                    ],
                    "falsely_believes": [
                        "Putting the brass locket into her beaded clutch leaves her unprotected the moment she steps near Damian"
                    ],
                    "hides": [
                        "Hearing that Damian used her name as a safeguard before they even struck a truce shook her deeper than she will admit aloud"
                    ],
                    "must_not_know": [
                        "Vervain stays active in human blood for twenty-four hours after physical removal",
                        "Henrik originally forged her grandmother's locket in 1864",
                    ],
                    "nested_tom": [
                        "Clara realizes Martha thinks she is holding all the cards indoors, unaware that Isabel's live audio just changed the board"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "She has cleared the Governor's aide and reached the veranda glass door",
                        "Two of her deputies should be reaching the bottom of the terrace stairs right now",
                    ],
                    "falsely_believes": [
                        "Damian is panicking on the dark terrace trying to re-compel Isabel",
                        "Her deputies have an uncontested approach up the boxwood steps",
                    ],
                    "hides": [
                        "Her deputies' silver case holds loaded vervain-dart carbines authorized only by Councilman Penn's private Council seal"
                    ],
                    "must_not_know": [
                        "Isabel has a live recorder capturing Martha's entrance",
                        "Henrik is intercepting her deputies ten yards down the boxwood walk",
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian confessed openly without using compulsion on either woman",
                        "Two armed county deputies just drew a heavy silver vervain-dart rifle from their lockbox in the boxwood alley",
                    ],
                    "falsely_believes": [
                        "Clara is completely unarmored on the terrace above"
                    ],
                    "hides": [
                        "He is deliberately drawing the deputies' fire away from the stairs so Damian does not have to break the Gala wager"
                    ],
                    "must_not_know": [
                        "Isabel's recorder captured Damian's confession on tape"
                    ],
                },
            },
            "cause_and_effect": "Beat 8 (Clara placed her locket on the railing and Isabel demanded the unedited truth) -> Because Damian spots Isabel's live recorder, confesses without erasing her, and hands Clara the kill-switch to free Isabel -> Isabel's selective amnesia expires permanently, her Silver-Glass compulsion suspends, Clara secures her locket inside her clutch off her skin, and Martha bursts through the glass just as violence sparks in the boxwood alley below.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Gasp in relief that he built a safeguard and immediately team up with him romantically.",
                    "original_chosen_reaction": "Feel the mental tether snap off the instant Clara speaks, keep her recorder running, and slice cleanly through Damian's moral self-congratulation with reporter's steel.",
                    "new_light_reframe": "Refuses to let honesty erase accountability while still recognizing Damian's restraint as genuinely different from a predator's panic.",
                    "voice_fingerprint_check": "Staccato newsroom cadence, sharp moral arithmetic, zero sentimentality.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Swoon over Damian using her name as a safeguard or scramble to put the locket back around her neck.",
                    "original_chosen_reaction": "Speak the shutdown clause cleanly for Isabel's sake, drop the brass locket into her beaded clutch rather than back around her neck so Martha cannot seize it, and step calmly into Martha's sightline.",
                    "new_light_reframe": "Preserves her deliberate unarmored dare while acting with ice-cool civic practicality the second Martha touches the door handle.",
                    "voice_fingerprint_check": "Measured, dry, authoritative archivist precision.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Barge outside shouting vampire accusations in front of eighty Gala donors.",
                    "original_chosen_reaction": "Glide onto the cedar deck with a warm country-club smile and a fresh glass of spiced cider, weaponizing small-town hospitality while signaling her deputies below.",
                    "new_light_reframe": "Highlights Martha's terrifying institutional competence as a hunter who never drops her county badge.",
                    "voice_fingerprint_check": "Unhurried Virginia politeness wrapped around iron menace.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "An unfamiliar, startling steadiness from telling the bare truth on a live microphone without reaching for a single shortcut.",
                    "whole_life_pressure": "Heavy bootsteps and the metallic click of a dart rifle safety sounding from the boxwood hedge below the terrace.",
                    "sensory_perceptions": {
                        "sight": "The pinprick red light inside Isabel's clutch clasp, Clara dropping the brass locket into her beaded handbag off her skin, and Sheriff Martha's silhouette filling the glass veranda doorway.",
                        "hearing": "Isabel's crisp disbelief, Clara's quiet shutdown words, the latch clicking behind Martha's wrist, and a sharp crash of splintering wood down in the dark garden.",
                        "touch_and_kinesthetics": "Cold October wind lifting his tuxedo lapels while both palms remain open at his sides.",
                        "smell": "Sharp vervain steam rising from the spiced cider tumbler in Martha's hand.",
                        "taste": "Clean chill night air.",
                    },
                    "triggered_memories": [
                        "The last time he told a human the unvarnished truth in 1864 before the cellar doors slammed shut."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, unruffled calm",
                        "hidden_underlying_emotion": "Fierce protective focus snapping toward Henrik's struggle in the garden below",
                    },
                    "needs": [
                        "Keep Martha's vervain cider and deputies from trapping Henrik, Clara, or Isabel",
                        "Decide whether Martha's lethal force outside the pavilion voids the Gala restraint clause",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Both trg_isabel_selective_amnesia and trg_isabel_silver_cufflink_tell releasing simultaneously leaves a dizzying, sudden clarity behind her temples.",
                    "whole_life_pressure": "Her Sunday Chronicle column deadline sits twelve hours away, and her editor already texted twice asking why she left the press table.",
                    "sensory_perceptions": {
                        "sight": "Damian's completely still posture, Clara's calm glance, and Sheriff Martha stepping onto the deck with a steaming dark tumbler.",
                        "hearing": "The whisper-quiet click of Clara's handbag clasp and a sudden shouted deputy command from the dark lawn below.",
                        "touch_and_kinesthetics": "Warm plastic casing of her pocket recorder pressing through the silk lining of her clutch.",
                        "smell": "Clove, hot apple cider, and bitter green herb wafting straight off Martha's glass.",
                        "taste": "Dry copper aftertaste fading as full memory settles back in place.",
                    },
                    "triggered_memories": [
                        "Checking every fact twice at journalism school in Richmond because one sloppy quote kills a career."
                    ],
                    "emotions": {
                        "surface_emotion": "Razor-edged skepticism",
                        "hidden_underlying_emotion": "Startled relief at finally owning every thought in her skull again, tangled with reluctant fascination",
                    },
                    "needs": [
                        "Protect the audio recording from Sheriff Martha",
                        "Hear the full truth about 1864 once they survive the next five minutes",
                    ],
                    "intentions": "Refuse Damian easy absolution, tuck her clutch tight against her ribs, and watch how Martha plays her hand.",
                    "internal_monologue": "The hum behind my ears just vanished the second Clara spoke. He really built a kill-switch around an archivist he met forty-eight hours ago, and he confessed straight into my mic. Does not absolve him for Tuesday, not by a mile, and here comes the Sheriff with a fresh glass of poison.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, steadying wonder that Damian built her word into a safeguard before they ever agreed to a truce.",
                    "whole_life_pressure": "Her archive office keys sit in her beaded clutch; if Martha arrests her or confiscates the bag, the municipal vault sits wide open to Councilman Penn.",
                    "sensory_perceptions": {
                        "sight": "The dull brass gleam of her grandmother's locket vanishing into her dark silk clutch, Martha's cold smile under the porch lantern.",
                        "hearing": "A metallic clatter and a sharp male shout erupting from the dark boxwood hedge fifteen yards down.",
                        "touch_and_kinesthetics": "Cool breeze against her collarbone where the brass chain used to rest.",
                        "smell": "Hot cinnamon cider masking sharp crushed vervain.",
                        "taste": "Crisp autumn wind.",
                    },
                    "triggered_memories": [
                        "Her grandmother showing her how to catalog county fire deeds without letting elected councilors rush her hand."
                    ],
                    "emotions": {
                        "surface_emotion": "Composed civic coolness",
                        "hidden_underlying_emotion": "Tight, fierce protectiveness toward both Isabel and the two brothers now caught in Martha's crosshairs",
                    },
                    "needs": [
                        "Keep her locket out of Martha's hands without putting it back on her throat",
                        "Stop Martha from turning the veranda into a private execution",
                    ],
                    "intentions": "Release Isabel cleanly, pocket the locket out of Martha's reach, and confront Martha with calm public visibility.",
                    "internal_monologue": "He put my name in that safeguard Thursday night when he still thought I was just a stubborn clerk. Now the door is opening and somebody just drew metal down in the hedge. Keep the locket in the bag, Clara, and do not give Martha an inch.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cold hunter's satisfaction colliding with sudden alarm as shouts break out from her flanking unit below.",
                    "whole_life_pressure": "Councilman Penn promised the county board would double her tactical budget Monday if she cleans up the Halvorsen problem quietly tonight.",
                    "sensory_perceptions": {
                        "sight": "Damian standing with empty hands, Isabel clutching her handbag tightly, and Clara stepping calmly between them.",
                        "hearing": "Deputy Cole Harlan barking a sharp warning from the lower boxwood walk followed by a heavy crack of cedar.",
                        "touch_and_kinesthetics": "Warm ceramic cider tumbler balanced on her left palm; cold steel of her belt radio against her right hip.",
                        "smell": "Steaming vervain cider and damp October boxwood.",
                        "taste": "Bitter satisfaction turning urgent.",
                    },
                    "triggered_memories": [
                        "Her father teaching her in 1998 never to corner a Halvorsen inside a room with only one door."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, biting county hospitality",
                        "hidden_underlying_emotion": "Sharp tactical anger realizing Henrik just intercepted her ground team",
                    },
                    "needs": [
                        "Pin Damian on the terrace or force him to break cover in front of witnesses",
                        "Find out what just tripped up Deputy Harlan in the boxwood alley",
                    ],
                    "intentions": "Offer Damian the spiked cider as a public test while stepping toward the railing to overlook her deputies.",
                    "internal_monologue": "Empty hands and a pretty archivist standing right beside him. Wait, that was Harlan shouting down by the hedge. The other brother is down there. Let us see which way Damian jumps when the steel comes out.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old battlefield calm snapping into gear as he shields the terrace stairs without spilling human blood.",
                    "whole_life_pressure": "Two county deputies are ten feet away and one just leveled a vervain-dart carbine straight at Henrik's chest.",
                    "sensory_perceptions": {
                        "sight": "Two flashlight beams cutting across wet boxwood and the matte silver barrel of a Council dart rifle.",
                        "hearing": "Deputy Harlan yelling for him to get on the gravel, and the latch opening up on the veranda above.",
                        "touch_and_kinesthetics": "Wet boxwood leaves brushing his dark wool sleeves as he kicks the silver lockbox lid shut.",
                        "smell": "Pungent vervain oil slicking the dart tips.",
                        "taste": "Cold night air.",
                    },
                    "triggered_memories": [
                        "Pulling Damian away from a Council militia line in 1864 with both of them swearing never to fire first."
                    ],
                    "emotions": {
                        "surface_emotion": "Icily controlled restraint",
                        "hidden_underlying_emotion": "Grim urgency knowing a single vervain dart in the chest drops him for an hour",
                    },
                    "needs": ["Keep both deputies pinned in the boxwood alley without injuring a county officer"],
                    "intentions": "Kick the spare dart tray into the hedge and hold Deputy Harlan's line of sight until Damian makes his move.",
                    "internal_monologue": "A Council carbine at a charity gala. Martha is not even pretending to keep this under the courthouse floor anymore. Hold the line, Henrik, no blood on the gravel.",
                    "offscreen_activity": "In the dark boxwood alley below the terrace, Henrik knocks the deputies' open silver lockbox into the hedge, prompting Deputy Cole Harlan to level a loaded vervain-dart carbine and shout a loud warning.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. HERITAGE GALA VERANDA - CONTINUOUS\n\n"
                "Isabel stares down at her evening clutch, where the faint red pinprick still glows beneath the brass clasp, then snaps her gaze back up to Damian. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_isabel_selective_amnesia",
                    75,
                    {"activation_status": "expired", "intensity_level": "fully_integrated_recall"},
                    "Damian's unedited confession on live tape completes memory integration and dissolves Isabel's selective amnesia",
                    trigger_id="trg_isabel_selective_amnesia",
                )
                + "\n\n"
                "ISABEL\n"
                "You spotted the red light on my bag ten minutes ago and you still walked out here and confessed Tuesday night on tape? Either you have lost your mind, Damian, or you think honesty buys you a clean slate.\n\n"
                "She shifts one inch closer to Clara, keeping the microphone angled squarely between them.\n\n"
                "ISABEL\n"
                "Let me be clear so the tape catches it cleanly. Putting a polite off-switch inside a rigged mind still makes you the man who reached into my head behind Creek Tavern. I am not handing you a medal for installing a brake pedal on a car you stole.\n\n"
                "CLARA\n"
                "(calm, looking straight at Isabel)\n"
                "Then let us pull the brake right now. Isabel, I am asking you directly to stop digging for him. Drop every ounce of whatever he planted Thursday night.\n\n"
                "Isabel blinks once, sharp and sudden, lifting two fingers briefly to her temple before lowering them with crisp astonishment. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_isabel_silver_cufflink_tell",
                    75,
                    {"activation_status": "suppressed", "intensity_level": "paused_by_clara_exception"},
                    "Clara invokes the built-in scope exception, suspending Isabel's Silver-Glass compulsion immediately",
                    trigger_id="trg_isabel_silver_cufflink_tell",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {"emotional": "fierce_demanding_clarity -> startled_sovereign_anger", "cognitive_beliefs": "fully_autonomous_and_aware_of_killswitch"},
                    "Isabel feels the lingering mental tug vanish the instant Clara speaks the safeguard clause",
                )
                + "\n\n"
                "ISABEL\n"
                "Huh. It actually just let go. Like a radio turning off in the next room. Wait, Clara, you are telling me he built your name into that trigger before he even invited you to the manor?\n\n"
                "CLARA\n"
                "(quiet, eyes flickering once toward the glass doors)\n"
                "We can dissect his appalling habits later. Martha just shook off the Governor's aide.\n\n"
                "Without fastening the chain around her throat, Clara sweeps the brass locket cleanly off the damp cedar railing and drops it inside her beaded evening clutch, snapping the clasp shut. "
                + sc(
                    "W",
                    "object",
                    "obj_vervain_locket",
                    25,
                    {"spatial_location": "clara_beaded_clutch", "ownership_possession": "npc_clara_off_skin", "status": "physically_removed_24h_clearance_running"},
                    "Clara stows the locket inside her clutch to keep it from Martha while leaving it off her skin",
                )
                + "\n\n"
                "The glass veranda door swings wide. SHERIFF MARTHA steps smoothly onto the dark deck holding a steaming tumbler of dark orchard cider, her smile unhurried and razor-bright. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    50,
                    {"location": "heritage_gala_veranda", "emotional": "stalled_impatient -> poised_lethal_hospitality"},
                    "Sheriff Martha arrives on the veranda carrying vervain-spiked cider to spring her trap",
                )
                + "\n\n"
                "SHERIFF MARTHA\n"
                "My goodness, what a cozy little editorial meeting out in the chill. Brought you that spiced cider I promised, Damian. Founding recipe. Fresh steeped tonight, so do not let it go cold on my account.\n\n"
                "Down in the dark boxwood hedge below the terrace steps, a heavy aluminum case crashes hard into wet branches. A sharp male voice cuts cleanly through the quartet music.\n\n"
                "DEPUTY HARLAN (O.S.)\n"
                "Hands off the case, Halvorsen! Step back on the gravel or I put two green darts straight through your coat!\n\n"
                "SHERIFF MARTHA\n"
                "(glancing coldly over the rail, then back at Damian)\n"
                "Oh, dear. Sounds like your brother tripped over county property down by the hedge. Now, are you going to sip your cider like a gentleman, Damian, or go help him explain why he is lurking in the bushes?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel is completely free of your compulsion with a live audio tape in her clutch, Clara has hidden her locket off her skin, Sheriff Martha is offering you vervain-spiked cider at the terrace doorway, and Deputy Cole Harlan just leveled a loaded vervain-dart rifle at Henrik in the dark boxwood walk below.",
            "prompt": "Martha's deputies just initiated lethal vervain force outside the Gala Pavilion. How do you answer Martha and save Henrik without spilling blood or breaking Clara's trust?",
        },
    }

    # =========================================================================
    # BEAT 10: Spiked Cider and the Boxwood Line
    # =========================================================================
    move_10 = (
        "I do not touch Martha's spiced cider or break a single clause inside the Gala Pavilion. "
        "Instead, noting aloud that a loaded vervain rifle outside the pavilion triggers both "
        "exceptions of Henrik's wager, I vault cleanly over the damp cedar railing into the dark "
        "boxwood alley, disarm Deputy Cole Harlan without spilling a drop of blood, and flick the "
        "dart magazine safely onto the grass. Holding Harlan's startled gaze while Henrik stands "
        "clear, I plant a surgical, non-violent compulsion that leaves his sharp tactical judgment "
        "and county loyalty wholly intact: whenever Sheriff Martha orders him to deploy off-book "
        "Council weapons or run a warrantless raid against unarmed citizens, he feels an urgent "
        "professional duty to radio every weapon serial number and order onto the open county "
        "dispatch channel first, pausing automatically if an actual violent crime unfolds in front "
        "of him."
    )
    beat_10 = {
        "turn_metadata": {
            "beat_id": 10,
            "scene_title": "Spiked Cider and the Boxwood Line",
            "location_id": "loc_heritage_gala_boxwood_walk",
            "in_world_timestamp": "2026-10-31T20:16:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 8:16 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 minutes",
            "calendar_check": "Advances monotonically +2 minutes from 2026-10-31T20:14:00Z to 2026-10-31T20:16:00Z (Saturday night); moves cleanly from the veranda rail down into the exterior boxwood walk below.",
            "why_cut_here": "Enters as Damian clears the cedar railing onto the dark gravel; cuts the instant Martha tries to reclaim authority from the veranda rail only to hear Deputy Harlan politely insist on logging the unregistered dart rifle onto county dispatch.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants to neutralize Martha's lethal ambush without killing a county deputy or betraying Clara's trust; Martha wants to force Damian into visible violence; Henrik wants to get everyone off Gala grounds before backup arrives.",
                    "what_if_they_fail": "If Damian hurts a deputy, Martha has public probable cause and Clara walks away forever; if Harlan fires a vervain dart into Henrik, the Council drags Henrik into the courthouse cellar.",
                    "why_now": "Harlan's finger is on the dart rifle trigger and Sheriff Martha is peering straight down over the terrace rail.",
                },
                "value_charge_flip": "tactical_trap: - -> flipped",
                "active_opposition_and_clock": "Sheriff Martha observing from ten feet above; second deputy standing stunned by the hedge; eighty Gala guests inside who must not witness supernatural violence.",
                "someone_behaves_badly": "Sheriff Martha coldly revokes Clara's municipal Gala escort pass from the railing and threatens an emergency Council audit of the Archive by morning.",
            },
            "core_problem": "Sheriff Martha assumes any Halvorsen cornered by vervain weaponry will either flee or rip a throat; Damian weaponizes small-town police bureaucracy instead of fangs.",
            "pressure_and_dilemma": "Damian must protect Henrik from lethal vervain force while proving to Clara and Isabel watching from the railing above that his compulsion can serve restraint rather than cruelty.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "Clara keeps obj_vervain_locket off her skin inside her clutch (3 minutes into 24h bloodstream clearance); Martha remains protected by ingested vervain, while Deputy Cole Harlan is NOT wearing or ingesting vervain because Martha keeps the Council secret compartmentalized.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "blocked_by_exception",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "Both explicit exceptions apply cleanly here: the boxwood alley sits outside the Gala Pavilion AND Sheriff Martha's deputies initiated lethal vervain force first. The broader Sunday noon truth clause remains active.",
                },
            ],
            "who_knows_what": {
                "npc_deputy_harlan": {
                    "knows": [
                        "The unloaded dart carbine just ended up back in his own hands with the magazine safely ejected",
                        "Sheriff Martha ordered him to carry an unregistered silver case around the hedge without a county dispatch log",
                    ],
                    "falsely_believes": [
                        "His sudden insistence on logging every unmarked weapon onto public dispatch is purely his own principled training from the Virginia police academy"
                    ],
                    "hides": [
                        "He has disliked Councilman Penn's off-book requests for six months and feels quiet relief putting it on the record"
                    ],
                    "must_not_know": [
                        "Damian just planted trg_deputy_vervain_blindspot via eye-contact compulsion"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Damian disarmed Deputy Harlan without drawing blood and left the deputy's dignity intact",
                        "Damian used a precision procedural compulsion outside the pavilion only after lethal vervain force was leveled at Henrik",
                    ],
                    "falsely_believes": [
                        "Clara may still walk away once she processes watching Damian compel a deputy in front of her"
                    ],
                    "hides": [
                        "Deep, startled admiration that his reckless brother just defused a Council hit squad with a dispatch protocol"
                    ],
                    "must_not_know": [
                        "Isabel recorded the entire confrontation from the terrace rail above"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Both Halvorsen brothers are standing calmly on the lower gravel while her deputy refuses to fire",
                        "Clara and Isabel watched the entire exchange from the terrace above",
                    ],
                    "falsely_believes": [
                        "Deputy Harlan is merely intimidated by Isabel's press badge and Clara's civic standing"
                    ],
                    "hides": [
                        "She intends to call Councilman Penn tonight to seal the Founders' Archive vault before Sunday noon"
                    ],
                    "must_not_know": [
                        "Damian just planted trg_deputy_vervain_blindspot inside Harlan's professional conscience",
                        "Isabel's pocket recorder captured Harlan's exact words about green darts",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Damian honored both exceptions cleanly and saved Henrik without injuring Harlan",
                        "Sheriff Martha just threatened her archive credentials in public",
                    ],
                    "falsely_believes": [
                        "Her vervain shield is already gone while the locket sits inside her clutch"
                    ],
                    "hides": [
                        "She is already mapping which 1864 deed books Martha will try to pull from the Archive first"
                    ],
                    "must_not_know": [
                        "Her bloodstream still protects her from compulsion until Sunday at 8:13 PM"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Deputy Harlan literally threatened Henrik with green darts out of an unmarked silver case",
                        "Damian disarmed him cleanly and talked him down in three seconds flat",
                    ],
                    "falsely_believes": [
                        "Damian simply rattled Harlan with sheer nerve, unaware of the subtle procedural trigger just planted"
                    ],
                    "hides": [
                        "Her pocket recorder caught every word from Harlan's dart threat to Martha's archive threat"
                    ],
                    "must_not_know": [
                        "Damian planted trg_deputy_vervain_blindspot on Deputy Harlan"
                    ],
                },
            },
            "cause_and_effect": "Beat 9 (Martha arrived on the veranda while Deputy Harlan aimed a vervain-dart rifle at Henrik below) -> Because Damian vaults outside the pavilion under both wager exceptions, disarms Harlan bloodlessly, and plants the Public-Dispatch Conscience Protocol -> Martha's armed ambush collapses in front of witnesses, Harlan becomes an unwitting procedural check on the Founders' Council, and Martha pivots furiously to threatening Clara's Archive before Sunday noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Go glassy-eyed and monotone like a sci-fi robot announcing his new programming.",
                    "original_chosen_reaction": "Blink sharply, check the ejected magazine with genuine professional pride, and briskly tell Sheriff Martha that county statute requires serial numbers logged on dispatch before any tactical case leaves the cruiser.",
                    "new_light_reframe": "Demonstrates the elegance of high-intelligence compulsion: Harlan sounds more competent and self-respecting than before, making Martha look crooked by contrast.",
                    "voice_fingerprint_check": "Crisp Virginia sheriff's deputy diction, procedural and grounded.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Scold Damian for using compulsion at all despite being rescued.",
                    "original_chosen_reaction": "Look from the ejected magazine to Harlan's earnest lecture, let out one dry, startled half-laugh, and tell Martha politely that the Halvorsen family will see her at the courthouse Monday.",
                    "new_light_reframe": "First genuine crack in a century of fraternal bitterness.",
                    "voice_fingerprint_check": "Dry, understated nineteenth-century poise meeting quiet fraternal respect.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Throw the cider tumbler over the railing in a screaming fit.",
                    "original_chosen_reaction": "Set the cider calmly on the cedar rail, smile frostily at Clara, and smoothly strip Clara's Gala escort privilege while hinting that the Town Council will audit the Archive vault before Sunday services.",
                    "new_light_reframe": "Shifts the battleground from ambush violence to institutional power over Clara's livelihood and records.",
                    "voice_fingerprint_check": "Polite bureaucratic steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Quiet, wicked intellectual satisfaction at turning small-town police paperwork into a sharper weapon than fangs.",
                    "whole_life_pressure": "Knowing Clara and Isabel are watching every line he crosses from ten feet above on the veranda.",
                    "sensory_perceptions": {
                        "sight": "Deputy Harlan's steady brown eyes focusing cleanly as the unloaded carbine settles back in his grip, Henrik's startled half-smile beside the boxwood, and Martha's cold silhouette leaning over the rail above.",
                        "hearing": "Harlan's crisp procedural rebuke to his own Sheriff, the distant strings playing Mozart inside the pavilion, and Clara's calm reply from the veranda.",
                        "touch_and_kinesthetics": "Cool damp gravel under his dress shoes and faint green vervain resin tingling where his fingertips grazed the dart magazine.",
                        "smell": "Crushed boxwood leaves, wet Virginia clay, and sharp vervain oil.",
                        "taste": "Clean autumn mist.",
                    },
                    "triggered_memories": [
                        "A county clerk in 1864 who quietly hid three tax pages because he hated bullies more than he feared the Council."
                    ],
                    "emotions": {
                        "surface_emotion": "Effortless, amused poise",
                        "hidden_underlying_emotion": "Genuine relief that Henrik is unhurt and sharp anticipation over how Clara will judge the move",
                    },
                    "needs": [
                        "Get Henrik, Clara, and Isabel safely off Gala grounds to Halvorsen Manor",
                        "Prepare for Martha's imminent move against the Founders' Archive",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot locking seamlessly onto his real, long-standing resentment of Councilman Penn's off-book errands.",
                    "whole_life_pressure": "His wife works night shift at the regional clinic and told him this morning not to get dragged into Councilman Penn's private errands again.",
                    "sensory_perceptions": {
                        "sight": "The unloaded rifle in his hands, the ejected dart clip lying harmlessly in the grass, and Sheriff Martha glaring down from the cedar deck.",
                        "hearing": "The quiet hiss of his shoulder radio and Martha's tight voice from above.",
                        "touch_and_kinesthetics": "Cold matte metal of the carbine barrel resting safely pointed at the gravel.",
                        "smell": "Wet boxwood and strong herbal solvent on the dart tips.",
                        "taste": "Dry October air.",
                    },
                    "triggered_memories": [
                        "His academy instructor at Roanoke drilling into cadets that unlogged weapons end careers in federal court."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, upright procedural firmness",
                        "hidden_underlying_emotion": "Quiet vindication at finally drawing a clean legal line with Martha",
                    },
                    "needs": [
                        "Secure the unregistered case back into the cruiser",
                        "Log every serial number cleanly with county dispatch if Martha tries this again",
                    ],
                    "intentions": "Stand down, collect the magazine, and inform Sheriff Martha politely that off-book gear stays locked until it goes on dispatch.",
                    "internal_monologue": "Wait a second, what am I doing aiming an unlogged dart rifle in a charity garden without a warrant or a dispatch ticket? Martha can chew me out Monday if she wants, but my badge is not taking the fall for Councilman Penn's private gear.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century of braced older-brother dread dissolving into startled, reluctant respect.",
                    "whole_life_pressure": "Watching Martha pivot immediately toward Clara's workplace and realizing Sunday morning is about to get ugly.",
                    "sensory_perceptions": {
                        "sight": "The ejected dart magazine glistening on dark grass, Damian standing cleanly two paces away without a drop of blood on his cuffs, and Clara leaning calmly over the rail above.",
                        "hearing": "Harlan reciting county dispatch procedure up toward Sheriff Martha.",
                        "touch_and_kinesthetics": "Cool evening wind smoothing down his dark wool coat.",
                        "smell": "Crushed greenery and faint vervain oil.",
                        "taste": "Clean night chill.",
                    },
                    "triggered_memories": [
                        "Damian laughing in an 1862 parlor after winning a chess match by sacrificing his queen on move nine."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, amused composure",
                        "hidden_underlying_emotion": "Quiet gratitude that his brother just saved his skin without becoming the monster Martha claims they are",
                    },
                    "needs": [
                        "Escort Clara and Isabel off Gala grounds before Martha invents a new pretext",
                        "Finally tell Clara the whole truth about 1864 tonight at the manor",
                    ],
                    "intentions": "Acknowledge Damian's clean play and walk straight toward the valet drive with Clara and Isabel.",
                    "internal_monologue": "He cleared the railing, stripped a dart carbine without breaking a wrist, and weaponized county radio procedure instead of fangs. All right, Damian. I owe you an apology for Thursday night.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold fury at watching her carefully boxed Gala ambush evaporate under her own deputy's sudden attack of civic virtue.",
                    "whole_life_pressure": "Arthur Penn is standing fifty feet away inside the pavilion drinking cabernet and expecting a clean midnight wrap-up.",
                    "sensory_perceptions": {
                        "sight": "Deputy Harlan calmly clicking the safety on the carbine, Henrik's faint dry smile below, and Clara standing unflinching beside Isabel on the terrace.",
                        "hearing": "Harlan's clear voice citing county equipment statute loud enough for Isabel to memorize.",
                        "touch_and_kinesthetics": "Cool damp cedar rail under her right palm as she sets the cider glass down.",
                        "smell": "Cooling spiced cider and autumn boxwood.",
                        "taste": "Sharp, bitter frustration.",
                    },
                    "triggered_memories": [
                        "Councilman Penn reminding her last Tuesday that whoever controls the 1864 vault deeds controls the town's story."
                    ],
                    "emotions": {
                        "surface_emotion": "Frosty administrative poise",
                        "hidden_underlying_emotion": "Cold determination to lock down the Founders' Archive before sunrise",
                    },
                    "needs": [
                        "Cut her losses on the lawn before Gala donors notice a scene",
                        "Move immediately on the Archive vault with Councilman Penn",
                    ],
                    "intentions": "Pull Harlan back to the cruisers, put Clara on formal notice, and call Penn the second she steps back inside.",
                    "internal_monologue": "Harlan picked tonight of all nights to grow a law-school spine. Fine. Let the brothers walk off the grass. By sunrise Arthur Penn and I will have every eighteen sixty-four ledger locked behind a Council seal, and Miss Reid can explain why she skipped town protocol.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Startled, razor-sharp admiration watching Damian dismantle an armed ambush without breaking a single bone.",
                    "whole_life_pressure": "Martha's threat of a Council Archive audit is real—Penn sits on the municipal oversight board and can suspend her access Monday morning.",
                    "sensory_perceptions": {
                        "sight": "Damian and Henrik standing shoulder-to-shoulder on the dark gravel below, Harlan holstering his gear, and Martha setting the untouched cider tumbler on the railing.",
                        "hearing": "Martha's smooth threat about the Archive keys and Isabel's quiet, delighted whisper beside her.",
                        "touch_and_kinesthetics": "The solid weight of her beaded clutch pressed cleanly under her left arm.",
                        "smell": "Faint cinnamon steam and crisp October wind.",
                        "taste": "Cool night air.",
                    },
                    "triggered_memories": [
                        "Reading the municipal charter cover-to-cover during her first week on the job so no councilman could ever bluff her about vault access."
                    ],
                    "emotions": {
                        "surface_emotion": "Unflinching polite frost",
                        "hidden_underlying_emotion": "Electric exhilaration mixed with urgent worry for the 1864 vault records",
                    },
                    "needs": [
                        "Leave the Gala with Isabel and the brothers before Martha escalates",
                        "Get the complete, unedited 1864 history at Halvorsen Manor tonight",
                    ],
                    "intentions": "Meet Martha's threat with crisp charter precision, then walk down the steps to meet Damian and Henrik.",
                    "internal_monologue": "Not a drop of blood. Not even a bruised knuckle. And now Martha is going straight for my vault before Sunday noon. Fine, Sheriff. Let us go back to Halvorsen Manor and open the real books tonight.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, uncompelled journalistic adrenaline surging now that her own mind is 100% hers again.",
                    "whole_life_pressure": "Knowing she is holding the biggest story of her career inside an evening clutch while standing three feet from the County Sheriff.",
                    "sensory_perceptions": {
                        "sight": "The unloaded dart rifle gleaming under the garden lamps and Martha's sudden rigid posture.",
                        "hearing": "Harlan's textbook dispatch refusal and Clara's calm counter-parry.",
                        "touch_and_kinesthetics": "Her thumb resting safely outside her clutch clasp.",
                        "smell": "Spilled champagne still faint on her evening shoes and cool pine wind.",
                        "taste": "Sharp triumph.",
                    },
                    "triggered_memories": [
                        "Winning her first state press award after catching a county supervisor lying on an open committee mic."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, wicked reporter's calm",
                        "hidden_underlying_emotion": "Startled intrigue realizing Damian just outplayed a Council hunter without violence",
                    },
                    "needs": [
                        "Keep the recording intact and hear Henrik's half of 1864 tonight",
                        "Confirm whether Martha raids the Archive before noon tomorrow",
                    ],
                    "intentions": "Deliver one polite, lethal journalist's parting shot to Martha and follow Clara down to the gravel.",
                    "internal_monologue": "Oh, that is front-page gold. Unregistered Council dart rifles at a heritage fundraiser, shut down by her own deputy on procedural grounds. No compulsion needed for this one, Damian, I am riding shotgun all the way to your library.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. BOXWOOD GARDEN WALK - CONTINUOUS\n\n"
                "The ejected dart magazine skitters harmlessly across dark wet grass. DEPUTY COLE HARLAN (34) blinks once as the unloaded carbine rests cleanly back across his own palms, his eyes sharp, clear, and suddenly upright. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    75,
                    {
                        "name": "The Public-Dispatch Conscience Protocol",
                        "activation_status": "active",
                        "targets": ["npc_deputy_harlan"],
                        "condition": "Whenever Sheriff Martha orders Deputy Cole Harlan to deploy off-book Council weapons or conduct warrantless raids against unarmed citizens, he feels an urgent professional duty to radio every weapon serial number and order onto the open county dispatch channel first.",
                        "exceptions": [
                            "Pauses automatically if an actual violent crime occurs in front of him",
                            "Does not impair Harlan's tactical judgment, lawful policing, or loyalty to Bramwell Crossing",
                        ],
                        "hard_invariants": [
                            "Harlan retains full sharp intelligence and professional pride, experiencing the protocol strictly as principled Virginia police academy discipline"
                        ],
                        "intensity_driver": "Weaponizes public county transparency against Sheriff Martha's off-book Founders' Council operations",
                        "cooldown_or_timer_hours": 12.0,
                    },
                    "Damian plants a non-violent procedural conscience trigger on Deputy Harlan outside Gala grounds after lethal vervain force is initiated",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + " "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_deputy_harlan",
                    50,
                    {"location": "heritage_gala_boxwood_walk", "role": "county_deputy_procedural_check", "emotional": "tense_obedient -> upright_procedural"},
                    "Deputy Harlan stands down cleanly with his tactical composure intact",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "(clicking the safety on, looking straight up at the veranda)\n"
                "Sheriff, I am standing down. Nobody laid a hand on county property down here, and this case is not logged on the evening shift sheet.\n\n"
                "Up on the cedar terrace, SHERIFF MARTHA sets the steaming cider tumbler down on the damp rail with crisp, flat precision.\n\n"
                "SHERIFF MARTHA\n"
                "Cole, pick up that clip and secure the perimeter. We are not having a department review in front of Gala guests.\n\n"
                "DEPUTY HARLAN\n"
                "Respecting the badge, ma'am, Virginia code requires every specialty launcher checked out on recorded dispatch before it leaves a patrol trunk. If we deploy anything off-book tonight, I am calling the serial numbers straight onto Channel One first.\n\n"
                "Beside the dark hedge, HENRIK lets out one low, startled half-laugh, glancing cleanly across at Damian. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"location": "heritage_gala_boxwood_walk", "emotional": "startled_respect -> quiet_fraternal_alliance"},
                    "Henrik sees Damian neutralize a lethal vervain ambush bloodlessly using county procedure",
                )
                + "\n\n"
                "HENRIK\n"
                "Good evening, Deputy. Do give your wife our best, and tell Councilman Penn his hedge trimmer missed a branch.\n\n"
                "Martha ignores Henrik completely. She pivots one cool inch toward CLARA on the terrace.\n\n"
                "SHERIFF MARTHA\n"
                "Funny how fast a municipal archivist finds time to socialize outside town hours, Clara. Drop your Gala heritage pass at the check-in desk on your way out. Councilman Penn and I will be auditing the Archive vault bright and early tomorrow morning. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    50,
                    {"emotional": "poised_lethal_hospitality -> frosty_retaliatory", "social_relational": "targets_clara_archive_access"},
                    "Martha pivots from failed physical ambush to institutional pressure against Clara's Archive",
                )
                + "\n\n"
                "CLARA\n"
                "(unruffled, tucking her clutch cleanly under her arm)\n"
                "Section four of the municipal charter requires forty-eight hours written notice and a clerk's countersignature before any Sunday vault audit, Sheriff. Do bring a notary if you plan on waking up early.\n\n"
                "ISABEL\n"
                "(lifting her press badge lightly in the lantern light)\n"
                "And do let me know what time you arrive, Sheriff. The Chronicle loves a good Sunday morning feature on unregistered green darts at a heritage fundraiser. "
                + sc(
                    "W",
                    "object",
                    "obj_isabel_recorder",
                    50,
                    {"ownership_possession": "npc_isabel", "spatial_location": "isabel_evening_clutch", "functional_or_digital_state": "recorded_veranda_confession_and_dart_threat"},
                    "Isabel holds verified audio of both Damian's confession and Deputy Harlan's vervain-dart threat",
                )
                + "\n\n"
                "Martha holds Clara's steady gaze for two silent beats, then turns crisply back toward the glowing glass doors.\n\n"
                "CLARA\n"
                "(calling down smoothly over the cedar rail to Damian and Henrik)\n"
                "Gentlemen, if the valet has not hidden my sedan, I believe you both owe us an actual explanation over dry ink. Your library, twenty minutes."
            )
        },
        "player_handoff": {
            "active_dilemma": "Your Public-Dispatch Conscience Protocol dismantled Martha's armed ambush without spilling blood, Henrik stands squarely beside you, and Clara has summoned all four of you back to Halvorsen Manor's library while Martha prepares a Sunday-morning Council move on the Founders' Archive.",
            "prompt": "Fast-forward to Halvorsen Manor's library or set the terms on the drive back: how do you handle Isabel's tape, Henrik's buried 1864 secrets, and Martha's impending Archive lockdown?",
        },
    }

    # =========================================================================
    # BEAT 11: Four Voices Over Uncorked Bourbon
    # =========================================================================
    move_11 = (
        "I fast-forward forty-nine minutes to nine-oh-five inside Halvorsen Manor's library, "
        "where I pour four glasses of neat bourbon without looking to compel a single person "
        "and invite Isabel to set her evening clutch and pocket recorder openly beside the "
        "unrolled 1864 estate map. Laying Clara's parish photocopy right next to the original "
        "Halvorsen ink lines, I turn cleanly to Henrik and tell him that if Clara's Sunday noon "
        "deadline means anything to either of us, he needs to stop editing 1864 and tell both "
        "women whose wax seal actually bought the Mill Creek timber rights the morning after "
        "eleven townsfolk burned in that cellar."
    )
    beat_11 = {
        "turn_metadata": {
            "beat_id": 11,
            "scene_title": "Four Voices Over Uncorked Bourbon",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-10-31T21:05:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 9:05 PM",
        },
        "author_simulation": {
            "time_step_duration": "49 minutes",
            "calendar_check": "Advances monotonically +49 minutes from 2026-10-31T20:16:00Z to 2026-10-31T21:05:00Z (Saturday night); spatial transition cleanly relocated to halvorsen_manor_library.",
            "why_cut_here": "Enters right as the four glasses hit the mahogany table beside Isabel's recorder and the 1864 deeds; cuts the instant Isabel sets her fierce independent alliance terms and departs with Henrik following to watch the courthouse road, leaving Damian and Clara alone by the fire.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants Henrik to expose the Founders' Council's true 1864 land-theft conspiracy in front of Clara and Isabel; Isabel wants independent verifiable evidence rather than vampire folklore; Henrik wants to tell the truth without exposing one final personal secret about Evelyn Reid.",
                    "what_if_they_fail": "If Isabel leaves convinced both brothers are spinning self-serving myths, she publishes Tuesday's tape and hands Martha public ammunition; if Henrik withholds the core 1864 motive, Clara invokes her Sunday noon counter-clause.",
                    "why_now": "Sheriff Martha and Councilman Penn are mobilizing to seal the Founders' Archive vault before Sunday noon.",
                },
                "value_charge_flip": "historical_guilt: clouded -> reframed_with_hidden_crack",
                "active_opposition_and_clock": "Sunday noon ledger deadline in 14 hours 55 minutes; Clara's 24-hour vervain clearance ticking down (52 minutes elapsed); Martha and Penn coordinating an Archive vault lock tonight.",
                "someone_behaves_badly": "Isabel sharply cuts off Henrik's solemn brooding and Damian's smugness in the same breath, refusing to let either immortal turn eleven dead Virginians into a brooding family drama.",
            },
            "core_problem": "Both Halvorsen brothers have spent 160 years treating 1864 as their private tragedy; Isabel and Clara insist on treating it as documented municipal theft with living heirs and real receipts.",
            "pressure_and_dilemma": "Henrik must confess the Penn family's 1864 land grab cleanly while biting back the one piece he still cannot face aloud—who dragged Damian out of the cellar ruins and why Clara's grandmother owned that brass locket.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "52 minutes elapsed since obj_vervain_locket left Clara's throat; 23 hours 8 minutes of bloodstream immunity remain. Clara still falsely assumes she is completely unshielded right now.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "Gala pavilion phase passed cleanly; Clara's Sunday noon honesty counter-clause remains live and under active audit as Henrik answers about 1864.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan is off-screen returning the silver case to the Sheriff's substation; armed and ready to fire the moment Martha orders an off-book raid tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_henrik": {
                    "knows": [
                        "Elias Penn and Martha's great-grandfather locked eleven local debt-witnesses in the Mill Creek cellar in 1864 to erase forged timber titles and frame the Halvorsens",
                        "Henrik signed the salvage deed only after Penn threatened to burn the remaining valley farms",
                        "A twelfth witness, Evelyn Reid, survived the cellar and pulled a burned Damian from the ruins—and Henrik forged the brass vervain locket for her line",
                    ],
                    "falsely_believes": [
                        "Keeping Evelyn Reid's name out of tonight's briefing protects Clara from old blood feuds"
                    ],
                    "hides": [
                        "Evelyn Reid was Clara's great-great-grandmother, and Henrik stamped his own maker's mark inside her brass locket hinge"
                    ],
                    "must_not_know": [
                        "Sheriff Martha already located the 1864 Mill Creek Coroner's Annex naming Evelyn Reid inside the Council sub-vault"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Elias Penn's wax seal sits on the 1864 Mill Creek timber buyout executed the morning after the cellar fire",
                        "Damian broke the cellar lock too late to save eleven people while Henrik signed the salvage title under duress",
                        "She now owns the Gala audio tape completely free of supernatural compulsion",
                    ],
                    "falsely_believes": [
                        "All eleven people locked in the Mill Creek cellar died that night"
                    ],
                    "hides": [
                        "She is going straight to her apartment to back up the audio file to two cloud drives before meeting Clara at the Archive tomorrow"
                    ],
                    "must_not_know": [
                        "Damian planted a procedural trigger on Deputy Harlan in the boxwood alley",
                        "Evelyn Reid survived the 1864 fire",
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Councilman Arthur Penn's family fortune rests directly on the burned 1864 Mill Creek timber deeds",
                        "Damian tried to break the cellar doors open in 1864 instead of setting the fire",
                        "Henrik looked sharply away for half a second when the brass locket was mentioned—something is still missing from his account",
                    ],
                    "falsely_believes": [
                        "She has no vervain protection left in her body right now"
                    ],
                    "hides": [
                        "She intends to stay behind in the library after Isabel and Henrik leave because she is not done with Damian tonight"
                    ],
                    "must_not_know": [
                        "Her bloodstream stays vervain-shielded until Sunday at 8:13 PM",
                        "Henrik forged her grandmother's locket for Evelyn Reid in 1864",
                    ],
                    "nested_tom": [
                        "Clara sees Henrik withholding one quiet detail about 1864, and realizes Damian genuinely does not know what Henrik is still hiding"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Both Halvorsen brothers left the Gala with Clara and Isabel",
                        "Councilman Penn agreed to draft an emergency Sunday structural lock for the Founders' Archive",
                    ],
                    "falsely_believes": [
                        "Deputy Harlan will fall back in line once Penn signs a formal Town Council preservation memo"
                    ],
                    "hides": [
                        "She is unlocking the courthouse sub-vault tonight to pull the sealed 1864 Mill Creek Coroner's Annex"
                    ],
                    "must_not_know": [
                        "Deputy Harlan is bound by trg_deputy_vervain_blindspot to broadcast off-book serial numbers on Channel One"
                    ],
                },
            },
            "cause_and_effect": "Beat 10 (Martha threatened an Archive audit after Damian dismantled the Gala ambush) -> Because Damian convenes all four voices openly in the library and forces Henrik to lay out the 1864 Penn timber theft -> Isabel commits freely to an independent investigative pact with strict red lines, Henrik departs to monitor the courthouse road while concealing one final secret about Evelyn Reid, and Clara deliberately stays behind with Damian.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Dump every single tragic secret at once in a tearful monologue.",
                    "original_chosen_reaction": "Deliver the Penn timber-deed conspiracy with crisp, ashamed precision while instinctively withholding Evelyn Reid's survival out of deeply ingrained, flawed protective habit.",
                    "new_light_reframe": "Seeds the devastating Beat 15 reversal naturally while keeping Henrik psychologically realistic.",
                    "voice_fingerprint_check": "Formal, haunted, crisp economy of guilt.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Delete her tape out of newfound loyalty to Damian.",
                    "original_chosen_reaction": "Keep her recorder locked in her clutch, lecture both brothers for romanticizing a real-estate massacre, and set ice-cold editorial terms for verifying the 1864 tax index tomorrow morning.",
                    "new_light_reframe": "Proves Isabel's autonomy is completely restored and raises the real-world journalistic stakes.",
                    "voice_fingerprint_check": "Sharp, unsentimental investigative pragmatism.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Leave immediately with Isabel out of caution.",
                    "original_chosen_reaction": "Match the 1864 wax seal line to her photocopy, let Isabel depart with a precise Sunday morning research schedule, and stay calmly by the hearth with her untouched bourbon glass.",
                    "new_light_reframe": "Signals quiet, adult agency—she stays by deliberate choice, not drift.",
                    "voice_fingerprint_check": "Measured archivist clarity laced with warm, dry understatement.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp, quiet curiosity noticing Henrik hesitate for half a beat over a detail from 1864 even Damian does not recognize.",
                    "whole_life_pressure": "Applewood fire burning low while Martha and Penn plot a Sunday morning raid across town.",
                    "sensory_perceptions": {
                        "sight": "Isabel's slim recorder resting openly on mahogany, four amber tumblers catching firelight, Henrik's taut shoulders beside the tall bookshelves, and Clara remaining unhurriedly in her armchair as the others rise.",
                        "hearing": "Henrik's low, flat confession of Elias Penn's wax seal, Isabel's heels clicking briskly out through the foyer, and the heavy oak front door latching shut.",
                        "touch_and_kinesthetics": "Warmth of the hearth across his tuxedo cuffs as he leans one hand lightly on the mantel.",
                        "smell": "Aged single-barrel bourbon, dry nineteenth-century vellum, and applewood smoke.",
                        "taste": "Smoky oak and neat bourbon.",
                    },
                    "triggered_memories": [
                        "Blistered palms pulling hot iron bars off a cellar door in 1864 while smoke poured through the floorboards."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, attentive stillness",
                        "hidden_underlying_emotion": "Startled, deep warmth realizing Clara chose to stay after the room emptied",
                    },
                    "needs": [
                        "Decide whether to tell Clara the physiological truth about her 24-hour vervain clearance clock",
                        "Face what is actually building between them without hiding behind cynicism",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Old reflexive guardianship making him stop one name short of the complete 1864 roster.",
                    "whole_life_pressure": "He saw a county cruiser idling near the courthouse alley on the drive back and wants to watch Martha's movements before midnight.",
                    "sensory_perceptions": {
                        "sight": "Elias Penn's faded red wax seal on the 1864 timber deed and Clara's calm emerald silk catching hearthlight.",
                        "hearing": "Isabel snapping her leather notebook shut and the wind rattling the library casements.",
                        "touch_and_kinesthetics": "Dry linen paper cool beneath his thumb.",
                        "smell": "Old iron-gall ink and peat smoke.",
                        "taste": "Untouched bourbon aroma.",
                    },
                    "triggered_memories": [
                        "Pressing a newly forged brass locket into Evelyn Reid's soot-blackened palm behind the creek willow in November 1864."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, grave candor",
                        "hidden_underlying_emotion": "Unsettled dread that Martha will dig deeper than the timber deeds tomorrow",
                    },
                    "needs": [
                        "Confirm his half of the Gala pact held and scout the courthouse road",
                        "Give Damian and Clara space without hovering like a warden",
                    ],
                    "intentions": "Lay out the Penn conspiracy cleanly, concede Damian's Gala discipline, and head out to watch the courthouse square.",
                    "internal_monologue": "Elias Penn's seal is enough to burn Arthur Penn in daylight. Leave Evelyn Reid's name buried where it cannot put a target on Clara's chest. And leave these two alone; for the first time in a century, Damian is not playing a parlor trick.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce determination never to surrender her judgment to charm or supernatural force again.",
                    "whole_life_pressure": "Needs to back up tonight's audio file and pull the 1864 county tax microfiche list before her editor calls at eight.",
                    "sensory_perceptions": {
                        "sight": "Matched nineteenth-century signatures, Elias Penn's wax crest, and the quiet unspoken voltage lingering between Clara and Damian.",
                        "hearing": "The low crackle of applewood logs and the crisp snap of her own clutch.",
                        "touch_and_kinesthetics": "Smooth glass tumbler cool against her fingertips as she leaves it half-full.",
                        "smell": "Bourbon, old cedar shelving, and autumn rain outside.",
                        "taste": "Neat rye warmth.",
                    },
                    "triggered_memories": [
                        "Her grandfather saying never trust a powerful family's version of a fire until you check who bought the ashes the next morning."
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk, razor-witted authority",
                        "hidden_underlying_emotion": "Grudging respect for Damian's candor paired with sharp resolve to keep him on a short leash",
                    },
                    "needs": [
                        "Secure her recording off-site tonight",
                        "Verify the Penn timber transfer with Clara before Sunday noon",
                    ],
                    "intentions": "Deliver her blunt red lines to both brothers, sync times with Clara, and head back to her apartment.",
                    "internal_monologue": "Elias Penn bought three hundred acres of creek timber twelve hours after eleven people burned, and Arthur Penn is sitting on the Council today. That is a Pulitzer story, vampire or not. Keep the tape safe, Isabel, and let the archivist handle the charming brother.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet pull toward the unmasked version of Damian she has watched hold his nerve all evening.",
                    "whole_life_pressure": "Knows Councilman Penn will try to lock the Archive doors by morning and she needs a sharp plan before Sunday noon.",
                    "sensory_perceptions": {
                        "sight": "Henrik's slight pause over the 1864 casualty line, Isabel's brisk exit, and firelight moving cleanly across Damian's dark sleeves.",
                        "hearing": "The foyer door closing softly behind Henrik, leaving only the ticking hallway clock and settling embers in the grate.",
                        "touch_and_kinesthetics": "Warm leather chair arms beneath her palms; the strange lightness at her collarbone without the brass chain.",
                        "smell": "Applewood smoke, old archival paper, and warm bourbon.",
                        "taste": "Single-barrel vanilla and oak.",
                    },
                    "triggered_memories": [
                        "Late rainy evenings archiving nineteenth-century letters and wondering what it felt like to matter to someone who did not look away."
                    ],
                    "emotions": {
                        "surface_emotion": "Unhurried, amused poise",
                        "hidden_underlying_emotion": "Steady, electric anticipation now that the room is finally quiet",
                    },
                    "needs": [
                        "Stay present with Damian after all the noise and strategy clear out",
                        "Understand whether his honesty tonight was strategy or something real",
                    ],
                    "intentions": "Let Isabel and Henrik depart cleanly, remain seated by the fire, and hold Damian's gaze.",
                    "internal_monologue": "Henrik left one name out of eighteen sixty-four, I could hear it in the cadence of his pause. Tomorrow we dig up the rest. Tonight, the doors are wide open again, the bourbon is actually poured, and I am not walking out.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Single-minded hunter's focus overriding her annoyance over Deputy Harlan.",
                    "whole_life_pressure": "Councilman Penn is fussing on speakerphone about his reputation instead of signing the preservation order cleanly.",
                    "sensory_perceptions": {
                        "sight": "Dusty brass file drawers in the courthouse sub-vault and a yellowed 1864 coroner's envelope.",
                        "hearing": "Arthur Penn's agitated voice tinny over her desk phone.",
                        "touch_and_kinesthetics": "Dry archival ribbon parting under her thumb.",
                        "smell": "Damp limestone cellar and stale cedar.",
                        "taste": "Cold black coffee.",
                    },
                    "triggered_memories": [
                        "Reading the sealed coroner's annex at age twenty-four when her father first inducted her into the Founders' Council."
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk, cold focus",
                        "hidden_underlying_emotion": "Grim satisfaction discovering the exact 1864 weapon that will fracture Clara's trust in both brothers",
                    },
                    "needs": ["Pull the 1864 Coroner's Annex and seal the municipal Archive before Sunday noon"],
                    "intentions": "Secure Penn's signature on the Sunday vault lock and bring the Evelyn Reid coroner's manifest to the Archive steps tomorrow.",
                    "internal_monologue": "Let them play historians over bourbon tonight. Wait until Miss Clara Reid reads her own great-great-grandmother's name beneath Henrik Halvorsen's wax seal tomorrow at noon.",
                    "offscreen_activity": "Inside the courthouse sub-vault, Sheriff Martha unlocks the sealed 1864 Mill Creek Coroner's Annex naming survivor Evelyn Reid while pressing Councilman Arthur Penn to draft an emergency Sunday Archive lock.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Firelight glows across walnut shelves. On the mahogany table sit four neat tumblers of bourbon, Isabel's silver clutch recorder, and the unrolled 1864 estate ledger. HENRIK sets two fingers beside a cracked red wax crest on the yellowing paper. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_ledger_copy",
                    50,
                    {"spatial_location": "halvorsen_manor_library_table", "physical_condition": "matched_to_elias_penn_timber_deed"},
                    "Clara's 1864 photocopy is aligned directly against the original Halvorsen deed revealing Elias Penn's wax crest",
                )
                + "\n\n"
                "HENRIK\n"
                "Elias Penn. Arthur's great-grandfather. He owned three failing sawmills and owed half the county bank. Eleven tenants found his forged timber surveys and gathered at the Mill Creek cellar to sign sworn depositions.\n\n"
                "Henrik lifts his gaze cleanly to Clara and Isabel.\n\n"
                "HENRIK\n"
                "Penn and Sheriff Martha's grandfather bolted the cellar doors from the outside and blamed the Halvorsen name before the roof even fell. Damian tore the iron latch off with both hands trying to haul people out. I signed the salvage deed at dawn because Elias threatened to burn three neighboring farms if I contested it.\n\n"
                "ISABEL\n"
                "(tapping her pen briskly against her notebook)\n"
                "Stop right there before either of you turns a land-fraud massacre into a tragic gothic ballad. Eleven dead county residents, a timber buyout signed twelve hours later, and Arthur Penn still sits on the heritage trust collecting rent. That is not folklore. That is a paper trail.\n\n"
                "She drops her recorder neatly back inside her clutch and rises, eyeing Damian with crisp, uncompelled directness. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_isabel",
                    50,
                    {"emotional": "startled_sovereign_anger -> sharp_independent_ally", "social_relational": "sets_strict_editorial_boundary_with_damian"},
                    "Isabel establishes an autonomous investigative alliance on her own hard terms",
                )
                + "\n\n"
                "ISABEL\n"
                "Here are my terms, Damian, since my skull belongs strictly to me again. I keep tonight's tape backed up off-site. Clara and I cross-check the county tax rolls before noon tomorrow. If Martha tries to bury the vault, I print the whole mess. And if you ever lean across my wineglass again, Tuesday's confession goes to every station in Virginia.\n\n"
                "CLARA\n"
                "(calm, looking up from the wax crest)\n"
                "Nine-thirty at the Archive vestibule tomorrow, Isabel. Bring your press pass and a spare battery.\n\n"
                "ISABEL\n"
                "Nine-thirty sharp. Try not to let either brother rewrite history before breakfast.\n\n"
                "The oak front door clicks shut behind Isabel. Henrik stands beside the doorway for one quiet second, glancing briefly toward Clara's evening clutch before meeting Damian's gaze with dry, unfamiliar ease. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    25,
                    {"location": "halvorsen_manor_foyer", "emotional": "quiet_fraternal_alliance -> guarded_protective_departure"},
                    "Henrik concedes Damian's restraint and leaves to watch the courthouse road while still hiding Evelyn Reid's survival",
                )
                + "\n\n"
                "HENRIK\n"
                "You kept the wager tonight, Damian. Even outside the doors. I am going to drive past the courthouse square and see how fast Penn moves on that vault. Lock the side terrace if I am late.\n\n"
                "Footsteps fade down the gravel drive. By the hearth, Clara lifts her bourbon tumbler, takes one unhurried sip, and studies Damian across the quiet room.\n\n"
                "CLARA\n"
                "(soft, dry smile)\n"
                "Everyone else left, Damian. Your doors are still unlocked, and for the first time all week nobody is holding a ledger over your head. So tell me honestly: why are you standing six feet away like I am still wearing brass around my neck?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Isabel has set fierce independent terms and left to secure her tape, Henrik has gone to scout Martha's courthouse moves, and Clara stayed behind by the hearth—still believing her vervain shield vanished the second she took off her locket.",
            "prompt": "You are alone with Clara in the quiet library. Do you tell her the honest 24-hour physiological truth about her bloodstream clearance, propose a new covenant, or close the distance?",
        },
    }

    # =========================================================================
    # BEAT 12: Twenty-One Hours of Borrowed Armor
    # =========================================================================
    move_12 = (
        "Two hours later as eleven o'clock nears and the applewood fire settles to warm coals, "
        "I refuse to let Clara mistake borrowed safety for recklessness. Walking smoothly to the "
        "hearth, I tell her the quiet physiological fact she does not know: removing fresh "
        "vervain from her collar does not clear her bloodstream for a full twenty-four hours, "
        "meaning she stays completely immune to my compulsion until eight-thirteen tomorrow "
        "evening. Sliding my fountain pen across the clean margin of the 1864 estate map, I "
        "propose a binding covenant: zero compulsion on anyone in Bramwell Crossing without her "
        "prior knowledge until 8:13 PM Sunday, when she decides genuinely unshielded whether to "
        "clasp that locket back on or leave it on this desk, paused only if Martha arrests her "
        "or raids the Archive. Then, leaving the pen beside her hand, I step close enough to "
        "ask softly why she stayed after Henrik walked out."
    )
    beat_12 = {
        "turn_metadata": {
            "beat_id": 12,
            "scene_title": "Twenty-One Hours of Borrowed Armor",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-10-31T23:10:00Z",
            "in_world_day_label": "Saturday, Oct 31, 2026 | 11:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances monotonically +2h 5m from 2026-10-31T21:05:00Z to 2026-10-31T23:10:00Z (Saturday night); remains inside halvorsen_manor_library with 21 hours 3 minutes left on Clara's 24-hour vervain clearance clock.",
            "why_cut_here": "Enters at the quiet late-night confession of the 24-hour bloodstream rule and the signing of the Glass Covenant; escalates through charged non-graphic literary sensual subtext and cuts on a crisp HBO FADE TO BLACK at the exact consensual threshold.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Damian wants Clara to see him without a single parlor trick or hidden advantage; Clara wants to test whether this reckless immortal can actually stay present in a quiet room where nothing is stolen.",
                    "what_if_they_fail": "If Damian retreats into sarcastic swagger or Clara puts the armor back on out of pride, both return to guarded solitude before Sunday's storm hits.",
                    "why_now": "Twenty-one hours remain before Clara is truly unshielded and twelve hours remain before Martha moves on the Archive.",
                },
                "value_charge_flip": "guarded_distance: + -> chosen_intimacy",
                "active_opposition_and_clock": "24-hour vervain clearance matures at 2026-11-01T20:13:00Z; Sunday noon wager expires in 12 hours 50 minutes; Sheriff Martha preparing the Archive seal across town.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Damian has spent a century confusing effortless conquest with real connection; Clara refuses to be either a prize or a project, insisting on meeting him strictly as an equal.",
            "pressure_and_dilemma": "Handing away the secret of the 24-hour clearance clock strips Damian of every remaining edge, while accepting his covenant means Clara stakes her real vulnerability on Sunday evening at 8:13 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "2 hours 57 minutes elapsed since locket removal; 21 hours 3 minutes of bloodstream immunity remain. Damian explicitly discloses this hidden clock to Clara, ending her false belief and linking it directly to the new Glass Covenant.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "Sunday noon truth deadline still stands 12 hours 50 minutes away; tonight's radical candor deepens Clara's trust while leaving Henrik's hidden omission untested until noon.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Dormant overnight while Deputy Harlan sleeps off-shift; armed for Sunday morning dispatch.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Vervain stays active in her bloodstream for 24 hours after physical removal, until Sunday at 8:13 PM",
                        "Damian voluntarily gave up that hidden advantage instead of letting her keep guessing",
                        "They just countersigned trg_clara_midnight_threshold_oath on the 1864 estate margin",
                    ],
                    "falsely_believes": [
                        "Henrik told her the complete roster of the 1864 cellar fire"
                    ],
                    "hides": [
                        "She stopped thinking of Damian as a dangerous curiosity hours ago and wants tonight with her eyes completely open"
                    ],
                    "must_not_know": [
                        "Sheriff Martha pulled the 1864 Coroner's Annex naming Evelyn Reid from the courthouse sub-vault",
                        "Damian planted trg_deputy_vervain_blindspot on Deputy Harlan",
                    ],
                    "nested_tom": [
                        "Clara realizes Damian told her about the 24-hour blood clock because he could not bear winning her closeness under even an accidental misunderstanding"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Councilman Penn's sedan just left Sheriff Martha's office after a ninety-minute closed meeting"
                    ],
                    "falsely_believes": [
                        "Damian and Clara merely wrapped up their research and Clara drove home"
                    ],
                    "hides": [
                        "He is staying awake parked across from the Founders' Archive until dawn"
                    ],
                    "must_not_know": [
                        "Damian and Clara forged the Twenty-Four-Hour Glass Covenant and stayed together tonight"
                    ],
                },
            },
            "cause_and_effect": "Beat 11 (Clara chose to stay after Isabel and Henrik left) -> Because Damian voluntarily discloses the 24-hour vervain clearance clock and proposes the Twenty-Four-Hour Glass Covenant -> Clara countersigns the covenant on equal footing, both drop a century of ironic armor in charged consensual closeness, and the scene fades cleanly to black before Sunday morning's reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Melt passively into his arms the instant he steps near the fireplace or deliver a melodramatic speech about fixing him.",
                    "original_chosen_reaction": "Laugh softly with dry, startled clarity at his confession of the 24-hour biology rule, sign the estate margin in crisp archival ink, and meet him halfway with poised, adult heat and sharp wit.",
                    "new_light_reframe": "Elevates the gothic romance into genuine mutual sovereignty: neither person conquers the other, and every inch of proximity is consciously chosen.",
                    "voice_fingerprint_check": "Dry archival wit warming into low, unhurried candor.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century of restless, hollow distraction going completely quiet in the warmth of a single earned room.",
                    "whole_life_pressure": "Knowing Sunday morning brings Martha, Penn, and the noon deadline, which makes this unhurried midnight hour feel sharper than gold.",
                    "sensory_perceptions": {
                        "sight": "Clara's crisp cursive drying beside the 1864 ink lines, dark emerald silk catching the hearth glow, and the faint red indentation on her collar where the brass chain rested for years.",
                        "hearing": "The low crack of settling applewood, the soft scratch of the fountain pen nib, and Clara's quiet laugh two feet away.",
                        "touch_and_kinesthetics": "Warmth of the stone hearth at his back and the steady brush of Clara's fingers catching the silk lapel of his tuxedo.",
                        "smell": "Dry cedar bookshelves, faint green vervain still lingering in her hair, and warm bourbon.",
                        "taste": "Clean oak warmth.",
                    },
                    "triggered_memories": [
                        "Realizing he cannot remember the last decade he stayed in one parlor without wanting to bolt before dawn."
                    ],
                    "emotions": {
                        "surface_emotion": "Low, unhurried magnetism",
                        "hidden_underlying_emotion": "Startled, fierce stillness at finally being seen without needing a single trick",
                    },
                    "needs": [
                        "Meet Clara's honesty with complete presence",
                        "Honor the Glass Covenant all the way to Sunday 8:13 PM",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Relief and electric warmth colliding now that the last piece of strategic theater between them has been set down.",
                    "whole_life_pressure": "Her Monday schedule and Martha's Archive audit wait beyond sunrise, making tonight's stolen quiet feel fiercely deliberate.",
                    "sensory_perceptions": {
                        "sight": "Damian's unguarded stillness by the fire, the fountain pen resting across the estate margin, and the brass locket sitting quiet inside her clutch on the far end of the desk.",
                        "hearing": "The tall hall clock chiming eleven slow strokes in the foyer.",
                        "touch_and_kinesthetics": "Fine wool of Damian's lapel under her steady palm, the crisp warmth radiating off the hearth.",
                        "smell": "Bourbon, cool October cedar, and faint smoke in his collar.",
                        "taste": "Warm oak and sweet quiet.",
                    },
                    "triggered_memories": [
                        "Turning down safe, predictable dinners with town councilors' sons because none of them ever actually listened when she spoke."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, dry composure",
                        "hidden_underlying_emotion": "Unmistakable, clear-eyed desire anchored in earned respect",
                    },
                    "needs": [
                        "Lock in the Sunday 8:13 PM covenant cleanly",
                        "Close the final six inches between them on her own terms",
                    ],
                    "intentions": "Countersign the covenant, tease him softly for ruining his own villainous reputation, and pull him cleanly toward her by the lapel.",
                    "internal_monologue": "He could have let me believe I was defenseless all night and scored every romantic point in the book. Instead he handed me the exact clock and a fountain pen. Keep your wit, Clara, and stop pretending you stayed for the nineteenth-century maps.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Restless older-brother vigilance keeping him parked in the cold dark across from the courthouse.",
                    "whole_life_pressure": "Cold rain starting to mist the windshield while he watches Martha's office lights finally click off.",
                    "sensory_perceptions": {
                        "sight": "Councilman Penn hurrying down the courthouse steps under a black umbrella.",
                        "hearing": "Soft drizzle tapping the sedan roof.",
                        "touch_and_kinesthetics": "Cold leather steering wheel under his knuckles.",
                        "smell": "Wet asphalt and cedar.",
                        "taste": "Chill night air.",
                    },
                    "triggered_memories": [
                        "Standing watch outside the same county courthouse a century ago."
                    ],
                    "emotions": {
                        "surface_emotion": "Patient grimness",
                        "hidden_underlying_emotion": "Growing unease over whatever paper Martha carried out under her coat",
                    },
                    "needs": ["Track Martha's Sunday morning move early"],
                    "intentions": "Keep watch on the town square until sunrise.",
                    "internal_monologue": "Penn walked out with a signed folder and Martha walked out smiling. That means they are moving before noon tomorrow.",
                    "offscreen_activity": "Parked across from the courthouse square, Henrik watches Councilman Penn and Sheriff Martha exit after drafting an emergency Sunday vault preservation lock.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Clara stares at the fountain pen resting across the yellowed 1864 estate margin, then lets out a quiet, genuinely amused laugh.\n\n"
                "CLARA\n"
                "Wait. Let me verify the footnotes on this, Mr. Halvorsen. You had me convinced on that veranda that I was standing unarmored in front of a hundred-and-sixty-year-old vampire, and you just voluntarily handed me the biology textbook proving I am still immune until eight-thirteen tomorrow night?\n\n"
                "She picks up the fountain pen, flips the cap off cleanly, and writes her crisp initials and the timestamp neatly beneath the margin line. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_clara_midnight_threshold_oath",
                    75,
                    {
                        "name": "The Twenty-Four-Hour Glass Covenant",
                        "activation_status": "active",
                        "targets": ["pc_damian", "npc_clara"],
                        "condition": "Zero compulsion by Damian or Henrik on any resident of Bramwell Crossing without Clara's prior knowledge until Sunday 8:13 PM (when Clara's 24-hour bloodstream vervain clearance ends); at 8:13 PM, unshielded, Clara decides freely whether to put obj_vervain_locket back on or leave it on the desk.",
                        "exceptions": [
                            "Suspended if Sheriff Martha arrests Clara or raids the Founders' Archive with armed force before sunset"
                        ],
                        "hard_invariants": [
                            "Every step of intimacy and alliance between Damian and Clara must remain strictly voluntary and uncoerced; breaking the covenant forfeits Clara's trust permanently"
                        ],
                        "intensity_driver": "Converges precisely at Sunday 8:13 PM when trg_vervain_immunity_gate finishes clearing from Clara's blood",
                        "cooldown_or_timer_hours": 21.0,
                    },
                    "Damian and Clara countersign the Twenty-Four-Hour Glass Covenant tied directly to her Sunday 8:13 PM vervain clearance",
                    trigger_id="trg_clara_midnight_threshold_oath",
                )
                + "\n\n"
                "CLARA\n"
                "Honestly, Damian, you are terrible at being a proper gothic villain. Most scoundrels would have milked the drama for at least a week. Eight-thirteen tomorrow evening. No shortcuts, no whispers in dark corners, and if Sheriff Martha locks my vault door before sunset, we talk before you do anything clever.\n\n"
                "She sets the pen down beside the 1864 ink lines and steps cleanly around the corner of the mahogany desk, closing the quiet space between them until hearthlight catches the dark emerald silk at her collarbone.\n\n"
                "CLARA\n"
                "You asked why I stayed after Henrik drove off. Look at this room, Damian. Two unlocked doors, a fire you actually bothered to tend, and a man who spent twenty minutes handing away his only tactical advantage because he could not stand winning something on a technicality.\n\n"
                "Her hand rises unhurriedly, fingers catching the black silk lapel of his tuxedo without a flicker of hesitation. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {"emotional": "exposed_hopeful -> clear_eyed_chosen_desire", "social_relational": "mutually_chosen_intimate_trust"},
                    "Clara closes the distance consciously on equal footing after Damian discloses the 24-hour clock",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    75,
                    {"location": "halvorsen_manor_library", "emotional": "intrigued_sharpened -> unmasked_present"},
                    "Damian sets aside a century of sarcastic armor to meet Clara with full honesty",
                )
                + "\n\n"
                "CLARA\n"
                "(voice dropping low, dry warmth right at his collar)\n"
                "I have spent five years cataloging dead men's pride and listening to polite town councilors rehearse compliments they do not mean. You are reckless, infuriating, and hopelessly dramatic. You also stood in front of an armed sheriff tonight and chose the hard road.\n\n"
                "Down the hall, the grandfather clock finishes its eleventh chime. Clara tilts her chin up cleanly, her free hand resting warm against his chest, her smile quiet and wholly unguarded.\n\n"
                "CLARA\n"
                "So stop hovering by the fireplace like you are waiting for me to file a complaint, Damian. The doors are unlocked. Neither of us is pretending tonight. Come here.\n\n"
                "She draws him cleanly across the last three inches as the hearth glow dims to warm gold across the bookshelves.\n\n"
                "FADE TO BLACK."
            )
        },
        "player_handoff": {
            "active_dilemma": "The Twenty-Four-Hour Glass Covenant is signed in dry ink, all ironic armor has fallen away, and the scene fades cleanly to black on a hard-won, consensual midnight.",
            "prompt": "Fast-forward to Sunday morning after the fade-to-black: how do you wake into the aftermath with Sunday noon's wager deadline and Martha's Archive move closing in?",
        },
    }

    # =========================================================================
    # BEAT 13: Sunday Light and Two Clocks
    # =========================================================================
    move_13 = (
        "I fast-forward ten and a half hours across the fade-to-black to Sunday morning at "
        "nine-forty, carrying two porcelain mugs of black coffee into the sunlit upstairs parlor "
        "with two hours and twenty minutes left until Henrik's Sunday noon wager deadline and "
        "ten and a half hours until Clara's vervain clearance finishes. Seeing Clara already "
        "awake by the mullioned window in my dark charcoal button-down with the cuffs rolled "
        "cleanly past her wrists, scanning a county dispatch alert on her phone while her brass "
        "locket rests untouched beside the 1864 deed folder on the writing table, I set a mug "
        "beside her elbow and ask smoothly whether Sheriff Martha is interrupting our Sunday "
        "morning with a subpoena or a county audit."
    )
    beat_13 = {
        "turn_metadata": {
            "beat_id": 13,
            "scene_title": "Sunday Light and Two Clocks",
            "location_id": "loc_halvorsen_manor_parlor",
            "in_world_timestamp": "2026-11-01T09:40:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 9:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 30 minutes",
            "calendar_check": "Advances monotonically +10h 30m from Saturday 2026-10-31T23:10:00Z to Sunday 2026-11-01T09:40:00Z (Nov 1 morning); transitions cleanly into the sunlit upstairs parlor of Halvorsen Manor after the Beat 12 fade-to-black.",
            "why_cut_here": "Opens directly on the crisp HBO morning-after intimacy with both clocks live (2h 20m to Sunday noon, 10h 33m to 8:13 PM vervain clearance); cuts right as Henrik's burner call confirms Deputy Harlan just fired the Public-Dispatch Protocol on open county radio while Penn tries to seal the Archive doors.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to beat Councilman Penn to the Founders' Archive before his Sunday preservation lock strips the 1864 tax rolls; Damian wants to keep the Glass Covenant intact while turning Martha's own deputy into their wedge.",
                    "what_if_they_fail": "If Penn and Martha seal the Archive vault before Sunday noon, Isabel loses the primary public records needed to corroborate the 1864 timber fraud.",
                    "why_now": "Penn's emergency Sunday notice hit Clara's municipal inbox ten minutes ago, and Isabel is already waiting on the Archive steps.",
                },
                "value_charge_flip": "morning_after_calm: + -> ambushed_by_council_clock",
                "active_opposition_and_clock": "Sunday noon ledger deadline in 2h 20m; Clara's 24h vervain clearance in 10h 33m (13h 27m elapsed); Penn and Martha currently marching toward the Founders' Archive vestibule.",
                "someone_behaves_badly": "Clara dryly critiques Damian's atrocious nineteenth-century coffee-making while briskly refusing to let morning-after warmth make her late for a bureaucratic knife fight.",
            },
            "core_problem": "Damian and Clara just won a rare, unguarded morning of real trust; the Founders' Council immediately tests whether that intimacy survives broad daylight and institutional pressure.",
            "pressure_and_dilemma": "Racing straight to the Archive puts Damian in broad sunlight face-to-face with Penn and Martha while strictly bound by the Glass Covenant against using any new compulsion without Clara's consent.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "13 hours 27 minutes elapsed since locket removal at 20:13 Saturday; 10 hours 33 minutes remain before Clara's bloodstream clears at 20:13 Sunday. The brass locket sits untouched on the writing desk.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "2 hours 20 minutes remain until Clara's Sunday noon honesty verdict; Henrik is positioned near the town square monitoring Martha's approach.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "firing",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Fires off-screen at 9:34 AM when Sheriff Martha orders Harlan to load the silver tactical lockbox for the Archive sealing; Harlan calmly broadcasts every serial number onto open Channel One county dispatch.",
                },
                {
                    "trigger_id": "trg_clara_midnight_threshold_oath",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara"],
                    "interaction_or_collision": "Fully active and honored; Clara immediately notices the suspicious convenience of Deputy Harlan's sudden radio broadcast and presses Damian on whether he touched Harlan's mind before signing the covenant.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Councilman Penn filed an emergency Sunday structural lock notice for the Founders' Archive at 9:25 AM",
                        "Deputy Cole Harlan just read three unmarked equipment serial numbers onto public county dispatch radio",
                        "Her vervain bloodstream clearance finishes at 8:13 PM tonight",
                    ],
                    "falsely_believes": [
                        "The Archive vault has not been opened yet this morning"
                    ],
                    "hides": [
                        "She caught the timing of Harlan's radio heroics immediately and is quietly testing whether Damian tells her the truth about the boxwood alley"
                    ],
                    "must_not_know": [
                        "Sheriff Martha already entered the courthouse sub-vault last night and pulled the 1864 Coroner's Annex naming Evelyn Reid"
                    ],
                    "nested_tom": [
                        "Clara suspects Damian planted a rule on Deputy Harlan in the boxwood alley before they signed the Glass Covenant, and wants to see if he confesses voluntarily rather than letting her think it was luck"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Harlan's Channel One radio log just stalled Martha's patrol departure by fifteen minutes",
                        "Isabel is already standing on the Founders' Archive portico with her press credentials",
                    ],
                    "falsely_believes": [
                        "Martha is bringing only the Council preservation lock to the Archive"
                    ],
                    "hides": [
                        "He can hear Clara's calm voice through Damian's speakerphone and realizes she stayed the night at Halvorsen Manor"
                    ],
                    "must_not_know": [
                        "Martha holds the 1864 Coroner's Annex with Henrik's own wax seal"
                    ],
                },
            },
            "cause_and_effect": "Beat 12 (Damian and Clara forged the Glass Covenant and faded to black on consensual midnight intimacy) -> Because Penn files a Sunday-morning Archive lock while Deputy Harlan triggers the Public-Dispatch Protocol on open county radio -> Clara wakes into crisp morning-after intimacy only to pivot straight into institutional combat, immediately catching Damian's handiwork in Harlan's radio broadcast and holding him to total honesty before noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Act bashful in his shirt or swoon passively while letting Damian rescue her job.",
                    "original_chosen_reaction": "Take one sip of his terrible coffee, wince affectionately, show him Penn's Sunday seal notice, and nail him with a sharp, amused question the instant Henrik mentions Deputy Harlan's sudden dispatch manifesto.",
                    "new_light_reframe": "Shows authentic adult post-intimacy intimacy: warmer, closer, and even more intellectually formidable than before.",
                    "voice_fingerprint_check": "Dry morning clarity, affectionate bite, crisp institutional instincts.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Lecture Damian over speakerphone upon hearing Clara in the room.",
                    "original_chosen_reaction": "Pause for exactly half a beat upon hearing Clara critique Damian's coffee in the background, offer one dry deadpan greeting, and deliver clean tactical intelligence about Penn and Martha.",
                    "new_light_reframe": "Signals genuine fraternal thaw through understated HBO comedy.",
                    "voice_fingerprint_check": "Crisp, laconic, politely dry.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Unfamiliar, deeply grounded morning contentment colliding with a sharp twitch of amusement as Clara spots his boxwood-alley handiwork in five seconds flat.",
                    "whole_life_pressure": "Two clocks running simultaneously: Sunday noon in two hours twenty minutes, and 8:13 PM clearance tonight.",
                    "sensory_perceptions": {
                        "sight": "Bright November sun slanting across dark oak floorboards, Clara perched on the window seat in his charcoal linen shirt with cuffs rolled neatly twice, and the brass locket lying untouched beside her portfolio.",
                        "hearing": "Clara's dry laugh over his coffee mug, the ping of her county email alert, and Henrik's crisp voice cracking over the burner speakerphone.",
                        "touch_and_kinesthetics": "Warm glazed porcelain against his fingers and cool autumn sunlight through the mullioned panes.",
                        "smell": "Fresh dark roast, cedarwood soap, and faint autumn frost outside.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": [
                        "Waking up alone in three dozen hotel rooms across Europe and never once remembering what sunlight on a shared table felt like."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, wicked morning ease",
                        "hidden_underlying_emotion": "Startled, deep fondness knowing she reads right through his cleverest gambits",
                    },
                    "needs": [
                        "Reach the Founders' Archive vestibule with Clara before Penn seals the doors",
                        "Keep the Glass Covenant airtight while letting Harlan's radio protocol do its work publicly",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, settled clarity from last night sharpening rather than softening her archivist instincts.",
                    "whole_life_pressure": "Her weekday wool trousers and coat are downstairs by the hall bench, and Penn's preservation notice gives her less than two hours to reach the Archive before noon.",
                    "sensory_perceptions": {
                        "sight": "Dust motes turning in clean November sun, Damian's unguarded morning grin, and the county seal PDF glowing on her phone screen.",
                        "hearing": "The burner phone buzzing on the writing desk and Henrik's dry pause when she speaks.",
                        "touch_and_kinesthetics": "Soft charcoal linen cuffs rolled past her wrists and hot porcelain warming her palms.",
                        "smell": "Over-steeped black coffee, cedar, and faint fireplace smoke carried up from the library.",
                        "taste": "Strong, slightly scorched dark roast.",
                    },
                    "triggered_memories": [
                        "Sunday mornings at her grandmother's table drinking real pour-over coffee while cross-checking town land surveys."
                    ],
                    "emotions": {
                        "surface_emotion": "Warm, razor-bright amusement",
                        "hidden_underlying_emotion": "Deep, fierce certainty that last night was real—and immediate resolve to protect the Archive",
                    },
                    "needs": [
                        "Get dressed and reach the Archive vestibule to meet Isabel before noon",
                        "Know cleanly whether Damian planted that dispatch impulse on Deputy Harlan last night",
                    ],
                    "intentions": "Tease Damian over his coffee, read Penn's notice aloud, and ask him straight out about Deputy Harlan after Henrik's report.",
                    "internal_monologue": "A hundred and sixty years on this earth and he still burns black coffee. And wait, Deputy Harlan just read Sheriff Martha's secret dart case onto Channel One? Oh, Damian. You planted that in the boxwood alley before we ever picked up the fountain pen, did you not?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Dry fraternal surprise at realizing Damian actually kept someone past sunrise.",
                    "whole_life_pressure": "Standing across from St. Jude's Church watching Martha's cruisers finally pull away from the sheriff's depot.",
                    "sensory_perceptions": {
                        "sight": "Two county sedans rolling slowly toward the Founders' Archive portico while Councilman Penn climbs out clutching a manila seal.",
                        "hearing": "Church choir practice echoing faintly from St. Jude's and Clara's calm morning voice on Damian's speakerphone.",
                        "touch_and_kinesthetics": "Cold brass railing along the church square bench.",
                        "smell": "Crisp November leaves and exhaust.",
                        "taste": "Cool morning air.",
                    },
                    "triggered_memories": [
                        "Realizing he has not heard genuine ease in Damian's house since before the war."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, steady tactical focus",
                        "hidden_underlying_emotion": "Quiet hope tangled with rising dread over the thick envelope tucked under Martha's arm",
                    },
                    "needs": ["Get Damian and Clara to the Archive portico before Sunday noon"],
                    "intentions": "Relay Harlan's radio broadcast clearly and hold watch across the square.",
                    "internal_monologue": "She is still there at nine-forty and roasting his coffee. Good. Now get down to the square fast, because Arthur Penn brought a brass padlock and Martha is carrying something yellowed under her coat.",
                    "offscreen_activity": "From the church square across from the Founders' Archive, Henrik calls Damian's burner phone to report that Deputy Harlan just logged Martha's dart case onto Channel One while Martha and Councilman Penn approach the Archive portico.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot firing seamlessly as principled adherence to state dispatch law.",
                    "whole_life_pressure": "Sheriff Martha is riding shotgun glaring holes through the windshield while his dispatch supervisor logs his exact serial-number readout.",
                    "sensory_perceptions": {
                        "sight": "Councilman Penn's black sedan pulling up behind the Archive curb.",
                        "hearing": "County dispatch confirming receipt of three tactical case serial numbers on Channel One.",
                        "touch_and_kinesthetics": "Plastic radio mic warm in his palm.",
                        "smell": "Car coffee and winter mint.",
                        "taste": "Clean satisfaction.",
                    },
                    "triggered_memories": [
                        "Signing his deputy oath at twenty-four."
                    ],
                    "emotions": {
                        "surface_emotion": "Calm, immovable professionalism",
                        "hidden_underlying_emotion": "Stubborn pride refusing to bend for Arthur Penn",
                    },
                    "needs": ["Keep every step of today's Archive visit strictly inside public statute"],
                    "intentions": "Follow Martha onto the Archive steps with his body camera and county dispatch log wide open.",
                    "internal_monologue": "Logged, timestamped, and stamped by dispatch. Let Councilman Penn frown all he wants; nobody locks a public archive on Sunday morning without a judge's ink on my shift.",
                    "offscreen_activity": "At 9:34 AM, Deputy Cole Harlan calmly reads Sheriff Martha's off-book tactical lockbox serial numbers onto open Channel One county dispatch before pulling up to the Founders' Archive.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR PARLOR - MORNING\n\n"
                "Clean November sunlight pours across oak floorboards. CLARA sits perched on the sunlit window bench in Damian's dark charcoal linen shirt with the cuffs neatly folded twice, cradling a porcelain mug while her brass locket rests untouched beside the 1864 deed folder on the writing table. "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_clara",
                    50,
                    {"location": "halvorsen_manor_parlor", "clothing_appearance": "damian_charcoal_linen_shirt_rolled_cuffs", "emotional": "clear_eyed_chosen_desire -> warm_alert_morning_poise"},
                    "Clara wakes in sunlit morning-after ease while checking county alerts",
                )
                + "\n\n"
                "CLARA\n"
                "(taking one small sip, dry smile curving cleanly)\n"
                "A hundred and sixty years of European travel, Damian, and you still brew black coffee like a frontier cavalry scout. Next time, let me touch the kettle before you ruin good beans.\n\n"
                "She turns her phone screen smoothly toward him, displaying an embossed county PDF stamped with Councilman Arthur Penn's seal.\n\n"
                "CLARA\n"
                "And to answer your question, neither subpoena nor polite audit. Arthur Penn just filed an emergency Sunday structural preservation lock on the Founders' Archive vault. Claims damp mortar requires sealing the eighteen sixty-four deed room before noon. Isabel already texted me from the front steps; she is pacing holes in the limestone.\n\n"
                "On the writing table, Damian's burner phone buzzes briskly. Clara nods once toward the desk and taps speakerphone cleanly without leaving her seat.\n\n"
                "HENRIK (V.O.)\n"
                "(through speaker, pausing half a beat at Clara's voice)\n"
                "Good morning, Clara. Tell my brother he makes terrible coffee. Quick update from the church square: Martha and Councilman Penn just pulled up to the Archive with a brass seal, except they are fifteen minutes late because Deputy Cole Harlan just read three unmarked equipment serial numbers straight onto open Channel One county dispatch. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    50,
                    {"activation_status": "firing", "intensity_level": "public_channel_one_broadcast"},
                    "Deputy Harlan's Public-Dispatch Conscience Protocol fires on open county radio, publicly logging Martha's unmarked Council gear",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + "\n\n"
                "HENRIK (V.O.)\n"
                "Martha looks ready to chew through steel, and she is carrying a yellowed archive envelope under her wool coat. Meet me on the portico before noon.\n\n"
                "The burner line clicks off. Clara sets her mug neatly beside the untouched brass locket and turns a sharp, wickedly amused look straight up at Damian. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    25,
                    {"knowledge_gained": "penn_sealing_archive_and_harlan_logged_channel_one"},
                    "Clara connects Harlan's sudden radio disclosure directly to Damian's boxwood-alley disarm",
                )
                + "\n\n"
                "CLARA\n"
                "Channel One county dispatch. Funny how Deputy Harlan suddenly turned into a constitutional scholar twelve hours after you vaulted into a dark boxwood hedge.\n\n"
                "She rises smoothly, pausing one inch from his chest to adjust his collar with unhurried, affectionate candor.\n\n"
                "CLARA\n"
                "That happened before eleven o'clock last night, so your Glass Covenant still holds on a technicality, Mr. Halvorsen. Give me five minutes to put my wool trousers back on, and do not touch that brass locket on the table. We are going to go ruin Arthur Penn's Sunday morning before twelve."
            )
        },
        "player_handoff": {
            "active_dilemma": "Clara caught your boxwood-alley protocol in five seconds flat without losing a shred of warmth or trust, Penn and Martha are currently trying to padlock the Founders' Archive before noon, and Martha is carrying a mysterious yellowed envelope under her wool coat.",
            "prompt": "Fast-forward to the Founders' Archive portico just before Sunday noon: how do you play Harlan's public dispatch trigger, Isabel's live microphone, and Arthur Penn's temper in broad daylight while honoring the Glass Covenant?",
        },
    }

    # =========================================================================
    # BEAT 14: Public Dispatch and Private Seals
    # =========================================================================
    move_14 = (
        "I fast-forward two hours to eleven-forty-two Sunday morning, eighteen minutes before "
        "Sunday noon, arriving openly at the Founders' Archive limestone portico in bright "
        "November sunlight beside Clara and Isabel while Henrik watches calmly from the church "
        "square. Keeping both hands tucked cleanly in my overcoat pockets in strict obedience to "
        "the Glass Covenant, I face Sheriff Martha, a bristling Councilman Arthur Penn, and an "
        "unflinching Deputy Cole Harlan outside the brass vault doors. Smiling mildly at Penn's "
        "silver cufflinks, I ask Deputy Harlan aloud within easy range of Isabel's phone "
        "microphone whether the Sheriff logged the three unmarked crates of herbal darts onto "
        "Channel One before signing an emergency heritage lock without a circuit judge."
    )
    beat_14 = {
        "turn_metadata": {
            "beat_id": 14,
            "scene_title": "Public Dispatch and Private Seals",
            "location_id": "loc_founders_archive_vestibule",
            "in_world_timestamp": "2026-11-01T11:42:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 11:42 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 2 minutes",
            "calendar_check": "Advances monotonically +2h 2m from 2026-11-01T09:40:00Z to 2026-11-01T11:42:00Z (Sunday morning, 18 minutes before noon); moves cleanly to founders_archive_vestibule in full autumn daylight.",
            "why_cut_here": "Enters directly on the daylight standoff outside the Archive vault doors; cuts the instant Arthur Penn loses his aristocratic poise, Harlan blocks the warrantless padlock on live dispatch, and Sheriff Martha coldly steps forward revealing she already pulled a sealed 1864 document an hour ago.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Councilman Penn wants Clara's Archive keys to bury the 1864 timber fraud before Monday's Chronicle prints; Damian and Isabel want Harlan's dispatch protocol to expose Penn's illegal lock in daylight; Martha wants to split Clara from both Halvorsen brothers with one surgical historical bomb.",
                    "what_if_they_fail": "If Penn snatches the vault keys, the primary 1864 tax ledgers vanish; if Martha's hidden document cracks Clara's trust before noon, the alliance fractures right in front of the Council.",
                    "why_now": "Eighteen minutes remain until St. Jude's noon bells strike and expire Henrik's ledger wager.",
                },
                "value_charge_flip": "council_authority: + -> publicly_cracked_then_counterstruck",
                "active_opposition_and_clock": "18 minutes to Sunday noon wager resolution; 8 hours 31 minutes to Clara's 24-hour vervain clearance; churchgoers beginning to filter out along Main Street across the square.",
                "someone_behaves_badly": "Councilman Arthur Penn drops every shred of patrician Southern polish, sneers at Clara's salary in front of a journalist, and lunges rudely toward her Archive key ring.",
            },
            "core_problem": "Councilman Penn insists the Founders' Council still owns Bramwell Crossing behind closed doors; Deputy Harlan's public radio and Isabel's microphone drag their 160-year machinery straight into Sunday sunlight.",
            "pressure_and_dilemma": "Damian has disarmed the Council's physical and bureaucratic leverage without touching compulsion once today, yet Martha clearly waited for this exact public stage to play a personal weapon nobody in the room anticipated.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "15 hours 29 minutes elapsed since Clara removed obj_vervain_locket; 8 hours 31 minutes remain until 20:13 Sunday. Martha remains vervain-fortified; Harlan remains unshielded and cleanly executing his procedural protocol.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "active_latent",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "18 minutes until Sunday noon expiration; Henrik watches cleanly from across the square ready to step onto the portico the second the bells toll.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "firing",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Fires live on screen in daylight! When Penn demands Harlan enforce the warrantless Sunday seal and seize Clara's keys, Harlan calmly keys his shoulder mic onto public Channel One and cites Virginia circuit-court warrant statute.",
                },
                {
                    "trigger_id": "trg_clara_midnight_threshold_oath",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara"],
                    "interaction_or_collision": "Damian keeps both hands in his pockets and executes zero new compulsion, proving he relies purely on wit and pre-existing leverage in daylight.",
                },
            ],
            "who_knows_what": {
                "npc_deputy_harlan": {
                    "knows": [
                        "Councilman Penn's Sunday preservation notice lacks a circuit judge's signature and a municipal clerk's countersignature",
                        "Isabel's phone is recording live and Channel One county dispatch is actively logging his status",
                    ],
                    "falsely_believes": [
                        "His calm refusal to touch Clara's keys is purely his own principled devotion to Virginia county code"
                    ],
                    "hides": [
                        "Quiet satisfaction watching Arthur Penn turn red in broad daylight"
                    ],
                    "must_not_know": [
                        "Damian planted trg_deputy_vervain_blindspot on him in the boxwood alley last night"
                    ],
                },
                "npc_councilman_penn": {
                    "knows": [
                        "Isabel is recording his outburst and Harlan just read his warrantless padlock onto county radio",
                        "Damian Halvorsen is standing openly in noon sunlight mocking his cufflinks",
                    ],
                    "falsely_believes": [
                        "Threatening Clara's municipal salary will make a twenty-five-year-old archivist hand over the brass keys"
                    ],
                    "hides": [
                        "His grandfather Elias Penn's forged 1864 timber surveys still sit in Box 14 inside the Archive vault"
                    ],
                    "must_not_know": [
                        "Clara already photographed the matching 1864 parish roll Thursday night"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Penn just bungled the bureaucratic lock in front of a reporter and a radio-happy deputy",
                        "She already used her courthouse master key at nine o'clock to pull the sealed 1864 Mill Creek Coroner's Annex from the sub-vault",
                    ],
                    "falsely_believes": [
                        "Revealing Henrik's wax seal on Evelyn Reid's 1864 coroner manifest will shatter Clara's loyalty to both Halvorsen brothers immediately"
                    ],
                    "hides": [
                        "The exact contents of the yellowed wax-sealed envelope tucked inside her navy wool coat"
                    ],
                    "must_not_know": [
                        "Damian genuinely has no idea Henrik forged Clara's family vervain locket for Evelyn Reid in 1864"
                    ],
                },
                "npc_clara": {
                    "knows": [
                        "Harlan just blocked Penn's illegal vault lock on live county dispatch",
                        "Sheriff Martha is weirdly calm despite Penn's meltdown—meaning Martha already got what she wanted before they arrived",
                    ],
                    "falsely_believes": [
                        "Martha's yellowed envelope probably contains another forged Penn land claim"
                    ],
                    "hides": [
                        "She carries a certified archival photocopy of the 1864 parish ledger inside her coat ready for Sunday noon"
                    ],
                    "must_not_know": [
                        "Martha's envelope names her own great-great-grandmother Evelyn Reid under Henrik's wax signet"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "She just captured Councilman Penn threatening a municipal employee and Deputy Harlan logging a warrantless raid on Channel One",
                    ],
                    "falsely_believes": [
                        "Martha is bluffing with that yellowed envelope to salvage Penn's embarrassment"
                    ],
                    "hides": [
                        "She is live-streaming backup audio directly to her Chronicle editor's voicemail"
                    ],
                    "must_not_know": [
                        "Damian compelled Deputy Harlan last night in the boxwood alley"
                    ],
                },
            },
            "cause_and_effect": "Beat 13 (Henrik warned that Penn and Martha reached the Archive while Harlan broadcast serial numbers on Channel One) -> Because Damian baits Penn and lets Harlan's Public-Dispatch Protocol fire in daylight on Isabel's live mic -> Penn's illegal vault lock implodes publicly, forcing Sheriff Martha to drop bureaucracy and produce the sealed 1864 Mill Creek Coroner's Annex right as Sunday noon approaches.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_councilman_penn",
                    "obvious_cliche_reaction": "Twirl his mustache and confess his 1864 family conspiracy aloud on the steps.",
                    "original_chosen_reaction": "Hide his panic behind wounded small-town gentry indignation, snap at Clara about who signs municipal paychecks, and reach petulantly for her brass vault keys before Harlan steps cleanly between them.",
                    "new_light_reframe": "Feels terrifyingly real—an entitled Virginia county power broker unaccustomed to being told no in public.",
                    "voice_fingerprint_check": "Pompous, clipped Southern committee bluster cracking into pettiness.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "obvious_cliche_reaction": "Arrest Councilman Penn dramatically on the spot.",
                    "original_chosen_reaction": "Step calmly half a pace between Penn and Clara, key his shoulder radio with flat textbook civility, and note aloud that seizing county keys without a circuit judge's order requires a recorded dispatch incident number.",
                    "new_light_reframe": "Makes procedural dullness funnier and more lethal than any superhero brawl.",
                    "voice_fingerprint_check": "Steady, polite, deadpan Virginia law enforcement.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Yell at Harlan to turn off his radio.",
                    "original_chosen_reaction": "Order Penn sharply to step back, ignore Harlan's radio completely, and draw a yellowed 1864 coroner's manifest from her wool coat with chilling, unhurried courtesy.",
                    "new_light_reframe": "Proves Martha is three moves smarter than Arthur Penn and turns the brothers' victory into an instant cliffhanger.",
                    "voice_fingerprint_check": "Cold, quiet, surgical composure.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sharp delight watching Deputy Harlan dismantle Arthur Penn in broad daylight—cut instantly by a cold spike of wariness at Martha's unruffled smile.",
                    "whole_life_pressure": "St. Jude's clock tower across the square sits minutes away from twelve noon while churchgoers begin stepping out onto the sunlit sidewalk.",
                    "sensory_perceptions": {
                        "sight": "Councilman Penn's manicured hand halting two inches short of Clara's brass key ring, Deputy Harlan's thumb pressing his shoulder mic, Isabel holding her phone steady, and Martha drawing a stiff, wax-sealed 1864 document from her navy coat.",
                        "hearing": "Channel One dispatch static crackling calmly off Harlan's shoulder, Penn's sharp hiss, and distant organ music finishing across the square.",
                        "touch_and_kinesthetics": "Warm wool lining of his overcoat pockets around his open hands; crisp November sun on his cheekbones.",
                        "smell": "Cold limestone, dry oak leaves, Penn's expensive cedar cologne, and old courthouse dust off Martha's paper.",
                        "taste": "Clean autumn air.",
                    },
                    "triggered_memories": [
                        "Recognizing the exact deep-burgundy wax stamp on Martha's folded parchment—Henrik's private nineteenth-century signet."
                    ],
                    "emotions": {
                        "surface_emotion": "Dry, razor-sharp composure",
                        "hidden_underlying_emotion": "Sudden, cold jolt recognizing Henrik's private 1864 seal in Martha's hand",
                    },
                    "needs": [
                        "Hold steady through Sunday noon without losing Clara or breaking the Glass Covenant",
                        "Find out what Henrik sealed in 1864 that Martha just dragged into sunlight",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_councilman_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Boiling generational panic realizing his grandfather's 1864 timber surveys are one phone call away from front-page ruin.",
                    "whole_life_pressure": "His Monday morning bank board vote on the Mill Creek development parcel collapses if the Chronicle prints an 1864 title dispute.",
                    "sensory_perceptions": {
                        "sight": "Isabel's unblinking phone lens, Deputy Harlan's solid khaki shoulder blocking his reach, and Clara's maddeningly calm stare.",
                        "hearing": "Harlan announcing his name calmly onto county dispatch Channel One.",
                        "touch_and_kinesthetics": "Stiff silk cuffs trembling slightly against his wrists as he pulls his hand back.",
                        "smell": "Limestone dust and cold autumn air.",
                        "taste": "Sour panic.",
                    },
                    "triggered_memories": [
                        "His father warning him in 1992 never to let an outsider read Box 14 in the town archive."
                    ],
                    "emotions": {
                        "surface_emotion": "Indignant committee bluster",
                        "hidden_underlying_emotion": "Raw terror that his family fortune is unraveling on a Sunday sidewalk",
                    },
                    "needs": [
                        "Shut down Isabel's recording and get inside Box 14 before Monday morning"
                    ],
                    "intentions": "Intimidate Clara using Council payroll leverage, then fall back behind Martha when Harlan blocks him.",
                    "internal_monologue": "Harlan is reading my name onto open county radio in front of a reporter! Martha swore she had this town buttoned up. Shut this down right now or the Mill Creek deal is dead by Tuesday.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "trg_deputy_vervain_blindspot firing seamlessly as calm, rock-solid statutory discipline.",
                    "whole_life_pressure": "His dispatcher already asked twice why Councilman Penn is trying to padlock a municipal archive on Sunday morning.",
                    "sensory_perceptions": {
                        "sight": "Penn reaching for Clara's key ring, Isabel's steady microphone, and Martha stepping smoothly past Penn.",
                        "hearing": "Channel One confirming his incident stamp.",
                        "touch_and_kinesthetics": "Cool brass mic clip pressed cleanly under his thumb.",
                        "smell": "Crisp November air and gun oil.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": [
                        "Every petty county favor Penn ever pushed through the sheriff's office."
                    ],
                    "emotions": {
                        "surface_emotion": "Flat, textbook courtesy",
                        "hidden_underlying_emotion": "Dry amusement watching Arthur Penn back up two steps",
                    },
                    "needs": ["Keep every action on the portico strictly lawful and logged on dispatch"],
                    "intentions": "Block Penn from touching Clara's keys and log the warrantless preservation notice cleanly onto Channel One.",
                    "internal_monologue": "No circuit judge signature, no municipal clerk countersignature, and a councilman grabbing for a clerk's keys in front of the press. Put it all on Channel One, Cole. Clean by the book.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, patient triumph overriding her disgust with Penn's amateur panic.",
                    "whole_life_pressure": "Already sent a coded text to an outside Virginia State Hunter liaison to arrive by dusk—because county deputies clearly cannot be trusted with Council work anymore.",
                    "sensory_perceptions": {
                        "sight": "Damian's sudden micro-stillness at the sight of Henrik's burgundy wax crest, Clara's sharp curiosity, and Henrik starting across the church square.",
                        "hearing": "St. Jude's bell mechanism clicking softly before the noon chimes.",
                        "touch_and_kinesthetics": "Dry, crisp nineteenth-century parchment steady between her gloved fingers.",
                        "smell": "Old cedar vault dust and cold wool.",
                        "taste": "Sharp triumph.",
                    },
                    "triggered_memories": [
                        "Reading Evelyn Reid's 1864 sworn mark beneath Henrik Halvorsen's seal and knowing one day a Reid would stand on these exact steps."
                    ],
                    "emotions": {
                        "surface_emotion": "Unhurried, chilling Southern grace",
                        "hidden_underlying_emotion": "Razor pleasure watching Damian realize his own brother lied to both of them",
                    },
                    "needs": ["Wait for Henrik to step onto the portico, then drop the Evelyn Reid coroner manifest at Sunday noon"],
                    "intentions": "Pull Penn back cleanly, let Clara know the padlock was only a distraction, and flash Henrik's wax seal on the 1864 Coroner's Annex.",
                    "internal_monologue": "Oh, look at Damian's face. He recognizes Henrik's wax signet right away, and he has no earthly idea what is written underneath it. Come on up the steps, Henrik. Twelve o'clock is about to ring.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp archival pride refusing to flinch at Penn's paycheck threat, instantly sharpened by Martha's quiet confidence.",
                    "whole_life_pressure": "Knows her job is genuinely on the chopping block Tuesday if Penn survives Monday's Chronicle headline.",
                    "sensory_perceptions": {
                        "sight": "Penn's manicured fingers pulling back from her brass keys, Harlan's calm shoulder blocking him, and a yellowed folded document with a burgundy wax crest sliding from Martha's wool coat.",
                        "hearing": "Harlan logging Penn's warrantless order on Channel One and Martha's dangerously soft laugh.",
                        "touch_and_kinesthetics": "Cold brass vault keys gripped firmly in her left hand.",
                        "smell": "November stone and dry century-old paper.",
                        "taste": "Clean chill air.",
                    },
                    "triggered_memories": [
                        "Her grandmother telling her never to let anyone bully her off the courthouse steps."
                    ],
                    "emotions": {
                        "surface_emotion": "Cool, unyielding poise",
                        "hidden_underlying_emotion": "Sudden uneasy alertness seeing Damian go completely still at the wax seal in Martha's hand",
                    },
                    "needs": ["See what document Martha pulled from the sub-vault before noon strikes"],
                    "intentions": "Hold her ground against Penn and demand cleanly what nineteenth-century record Martha just took without an archive checkout slip.",
                    "internal_monologue": "Arthur Penn just burned himself on live county radio, so why is Sheriff Martha smiling like she already won? Wait. Damian knows that burgundy wax seal. Whatever is inside that folder, we are about to hear it on the steps.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure investigative electricity—completely uncompelled, completely in her element.",
                    "whole_life_pressure": "Monday's front-page print lock is six hours away.",
                    "sensory_perceptions": {
                        "sight": "Penn recoiling from Harlan's radio mic and Martha producing a yellowed nineteenth-century wax-sealed folio.",
                        "hearing": "Channel One dispatch crackling cleanly right beside her phone microphone.",
                        "touch_and_kinesthetics": "Warm phone battery buzzing gently against her palm.",
                        "smell": "Crisp autumn leaves and limestone.",
                        "taste": "Electric triumph turning wary.",
                    },
                    "triggered_memories": [
                        "Every corrupt councilman who tried to pivot the story right when the cameras rolled."
                    ],
                    "emotions": {
                        "surface_emotion": "Predatory journalistic glee",
                        "hidden_underlying_emotion": "Sharp curiosity noticing Martha actually has a real card left to play",
                    },
                    "needs": ["Keep recording every word on the portico through noon"],
                    "intentions": "Call out Penn's attempt to intimidate Clara on tape and press Martha on the mystery envelope.",
                    "internal_monologue": "Penn threatening an archivist's job on live dispatch radio is already page one above the fold. Now what on earth did Sheriff Martha just pull out of her coat?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Sudden, ice-cold recognition hitting him from forty yards away across the square.",
                    "whole_life_pressure": "St. Jude's noon bell is less than two minutes from striking.",
                    "sensory_perceptions": {
                        "sight": "Martha lifting a yellowed folded parchment stamped with his own 1864 burgundy wax signet under bright November sun.",
                        "hearing": "Harlan's Channel One radio carrying faintly across the brick square.",
                        "touch_and_kinesthetics": "Cold wool overcoat whipping back as he steps off the curb into the crosswalk.",
                        "smell": "Crisp dry leaves.",
                        "taste": "Bitter dread.",
                    },
                    "triggered_memories": [
                        "Pressing his signet ring into melted burgundy wax on November 4, 1864 to seal Evelyn Reid's survival out of the public record."
                    ],
                    "emotions": {
                        "surface_emotion": "Grim, rapid steadiness",
                        "hidden_underlying_emotion": "Sinking dread realizing his 160-year omission is about to explode right in front of Clara",
                    },
                    "needs": ["Reach the Archive portico before Martha twists Evelyn Reid's name into a weapon"],
                    "intentions": "Cross the square immediately and stand beside Damian and Clara on the stroke of noon.",
                    "internal_monologue": "That is my eighteen sixty-four signet. Martha went into the courthouse sub-vault last night and pulled Evelyn Reid's coroner annex. Move, Henrik. Do not let her read that aloud before you are standing on those steps.",
                    "offscreen_activity": "Spotting his own 1864 burgundy wax seal in Sheriff Martha's hand, Henrik leaves the church square and strides briskly toward the Founders' Archive portico.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE VESTIBULE - DAY\n\n"
                "Bright November sun falls across the limestone portico. COUNCILMAN ARTHUR PENN (58) stands red-faced beside the brass vault doors clutching an unsigned sealing notice while DEPUTY COLE HARLAN keys his shoulder mic with flat, unhurried poise. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_deputy_vervain_blindspot",
                    75,
                    {"activation_status": "firing", "intensity_level": "daylight_portico_dispatch_intervention"},
                    "Deputy Harlan's Public-Dispatch Conscience Protocol fires live in front of Isabel's microphone and Councilman Penn",
                    trigger_id="trg_deputy_vervain_blindspot",
                )
                + "\n\n"
                "DEPUTY HARLAN\n"
                "(into shoulder radio, crisp and clear)\n"
                "Dispatch, Unit Four at the Founders' Archive. Confirming three specialty equipment serial numbers logged at zero-nine-thirty-four, and noting for the record that Councilman Penn's Sunday preservation seal carries no circuit judge signature.\n\n"
                "COUNCILMAN PENN\n"
                "(snapping sharply, lunging half a step toward Clara's key ring)\n"
                "Turn that damn radio off, Cole! Miss Reid, the Town Council signs your municipal paycheck, and we can have a more cooperative archivist behind that desk by Tuesday morning. Hand over those vault keys before I cite you for obstruction! "
                + sc(
                    "W",
                    "person_or_agent",
                    "npc_councilman_penn",
                    50,
                    {"location": "founders_archive_vestibule", "role": "founders_council_chairman", "emotional": "panicked_pompous -> publicly_exposed_fury"},
                    "Councilman Penn loses his patrician veneer and threatens Clara's job on live recording",
                )
                + "\n\n"
                "Harlan steps smoothly half a pace between Penn and Clara, holding Penn cleanly back without raising his voice.\n\n"
                "DEPUTY HARLAN\n"
                "Easy, Councilman. Seizing county keys off a clerk on Sunday without a judicial warrant is an unlawful detention. You want me to put that on Channel One right beside the press microphone?\n\n"
                "ISABEL\n"
                "(angling her phone cleanly toward Penn's collar)\n"
                "Please do, Arthur. Tell Monday's Chronicle readers how your great-grandfather Elias Penn bought three hundred acres of Mill Creek timber twelve hours after eleven witnesses burned in that cellar.\n\n"
                "Penn freezes, color draining from his cheeks. Before he can stutter a denial, SHERIFF MARTHA catches his wool elbow firmly and pulls him one pace back with chilling, unhurried calm. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_sheriff_martha",
                    50,
                    {"location": "founders_archive_vestibule", "emotional": "frosty_retaliatory -> surgical_triumphant_calm"},
                    "Sheriff Martha abandons Penn's failed lock and prepares her 1864 Coroner's Annex counterstrike",
                )
                + "\n\n"
                "SHERIFF MARTHA\n"
                "Hush, Arthur. Put your padlock back in your briefcase. I only needed them standing on these steps before noon.\n\n"
                "Martha reaches smoothly inside her navy wool coat and draws out a stiff, yellowed nineteenth-century folio stamped with a cracked burgundy wax signet. "
                + sc(
                    "W",
                    "object",
                    "obj_1864_coroner_annex",
                    75,
                    {"ownership_possession": "npc_sheriff_martha", "spatial_location": "founders_archive_vestibule", "physical_condition": "henrik_1864_wax_seal_intact"},
                    "Sheriff Martha reveals the sealed 1864 Mill Creek Coroner's Annex bearing Henrik's private wax signet",
                )
                + "\n\n"
                "CLARA\n"
                "(voice crisp, eyes fixed on the cracked burgundy crest)\n"
                "That paper is county property, Sheriff. You did not sign an archive checkout slip for anything dated eighteen sixty-four.\n\n"
                "SHERIFF MARTHA\n"
                "Pulled it from the courthouse sub-vault an hour ago, honey. Funny thing about the Mill Creek cellar fire. Everybody keeps counting eleven bodies. Looks like Damian's saintly older brother forgot to mention witness number twelve, or why he stamped his own private wax crest across her coroner file. Look up the sidewalk, Damian. Here comes Henrik right on time for noon."
            )
        },
        "player_handoff": {
            "active_dilemma": "Deputy Harlan's dispatch protocol crushed Penn's illegal vault lock in broad daylight, yet Sheriff Martha just drew a sealed 1864 Mill Creek Coroner's Annex stamped with Henrik's private burgundy wax signet—naming a twelfth witness Henrik hid even from you—just as Henrik strides up the steps and St. Jude's noon bells prepare to strike.",
            "prompt": "St. Jude's church bells are about to ring twelve noon, expiring Henrik's 24-hour ledger wager. How do you hold your line beside Clara and Henrik as Martha springs the twelfth-witness reveal?",
        },
    }

    # =========================================================================
    # BEAT 15: Noon Bells and the Missing Page
    # =========================================================================
    move_15 = (
        "As the first bronze chime of St. Jude's noon bells echoes across the brick square, "
        "hitting the exact expiration hour of Henrik's wager, I step squarely beside Clara and "
        "let Henrik mount the limestone portico at my left shoulder in full daylight without "
        "raising a finger or touching compulsion. Meeting Sheriff Martha's eyes calmly across "
        "the yellowed coroner's folio, I tell her that if she thinks an ambush built out of a "
        "hundred-and-sixty-year-old wax seal makes Arthur Penn's timber theft disappear or sends "
        "Clara running back behind Council skirts, she has misread all four of us. Then I turn "
        "directly to Clara on the twelfth chime and ask for her unvarnished noon verdict on the "
        "wager."
    )
    beat_15 = {
        "turn_metadata": {
            "beat_id": 15,
            "scene_title": "Noon Bells and the Missing Page",
            "location_id": "loc_founders_archive_vestibule",
            "in_world_timestamp": "2026-11-01T12:00:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 12:00 PM",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18 minutes from 2026-11-01T11:42:00Z to exactly 2026-11-01T12:00:00Z (Sunday noon); triggers exact expiration of trg_henrik_vervain_ledger_wager on the archive portico.",
            "why_cut_here": "Enters as St. Jude's twelve noon bells toll; resolves the Gala wager publicly in Damian's favor as Clara hands her certified 1864 copy to Isabel, then lands Martha's devastating counter-reveal that twelfth survivor Evelyn Reid was Clara's great-great-grandmother and Henrik forged the brass vervain locket for her line.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants to render an honest public noon verdict without letting Martha manipulate her; Martha wants to fracture Clara's trust in both Halvorsen brothers on the spot; Henrik wants to absorb the blast before it hits Clara.",
                    "what_if_they_fail": "If Clara hands her 1864 copy to Martha, Penn buries the timber story; even when Clara hands it to Isabel, Martha's Evelyn Reid reveal rips open a deep personal wound between Clara, Henrik, and Damian.",
                    "why_now": "Sunday noon strikes right now, expiring trg_henrik_vervain_ledger_wager while 8 hours 13 minutes remain on Clara's 24-hour vervain clearance.",
                },
                "value_charge_flip": "wager_victory: + -> yes_but_at_devastating_personal_cost",
                "active_opposition_and_clock": "Sunday noon wager expires now; 8h 13m remain until Clara's bloodstream clears at 8:13 PM; Sheriff Martha has already summoned an outside Virginia State Hunter liaison for tonight's emergency Council vote.",
                "someone_behaves_badly": "Sheriff Martha reads Evelyn Reid's 1864 deposition aloud with surgical cruelty right in front of Isabel's microphone, twisting Henrik's protective gift into a weapon against Clara's heart.",
            },
            "core_problem": "Damian kept every word of the Gala wager honestly and won Clara's noon verdict; Henrik's 160-year protective omission hands Martha the exact chisel to split their hard-won trust.",
            "pressure_and_dilemma": "Clara wins the public war against Arthur Penn by handing Isabel the certified 1864 ledger, yet simultaneously discovers her own family's sacred heirloom locket was forged by Henrik Halvorsen to shield her ancestor from Damian.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "15 hours 47 minutes elapsed since Clara removed obj_vervain_locket; 8 hours 13 minutes remain until 20:13 Sunday. The origin of obj_vervain_locket is violently reframed: Henrik forged it in 1864 for Evelyn Reid.",
                },
                {
                    "trigger_id": "trg_henrik_vervain_ledger_wager",
                    "status": "expired_explicitly",
                    "targets": ["npc_henrik", "npc_clara"],
                    "interaction_or_collision": "Expires cleanly on the stroke of Sunday noon (2026-11-01T12:00:00Z). Clara rules that Damian held his Gala restraint and told the truth he knew, delivering her certified 1864 copy to Isabel instead of Martha.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Harlan holds his lawful perimeter cleanly on the steps, preventing Martha or Penn from physically snatching Isabel's new certified photocopy.",
                },
                {
                    "trigger_id": "trg_clara_midnight_threshold_oath",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara"],
                    "interaction_or_collision": "Remains binding until 8:13 PM tonight; Martha's locket-origin bomb puts unbearable emotional weight directly onto Clara's upcoming 8:13 PM unshielded choice.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Damian kept his wager cleanly and honestly did not know what was inside Martha's coroner annex",
                        "Her great-great-grandmother Evelyn Reid was witness number twelve who survived the 1864 Mill Creek cellar fire",
                        "Henrik Halvorsen sealed Evelyn's survival and forged the brass vervain locket passed down to Clara's grandmother",
                    ],
                    "falsely_believes": [
                        "Henrik forged the locket solely because Damian was a ruthless monster Evelyn needed shielding from"
                    ],
                    "hides": [
                        "She is furious at Henrik for withholding her own family's name last night, yet fiercely refuses to let Martha see her crack in public"
                    ],
                    "must_not_know": [
                        "Evelyn Reid actually pulled a badly burned Damian out of the cellar ruins and risked her life to save him",
                        "Sheriff Martha has already invited an outside Virginia State Hunter liaison to town for tonight's 9:00 PM Council meeting",
                    ],
                    "nested_tom": [
                        "Clara sees the genuine shock on Damian's face and realizes Henrik kept Evelyn Reid's name from both of them for a hundred and sixty years"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "Martha just weaponized Evelyn Reid's coroner annex in broad daylight to break Clara's trust",
                        "Damian is learning for the first time that Henrik gave Evelyn the brass locket",
                    ],
                    "falsely_believes": [
                        "Clara may never step back inside Halvorsen Manor after hearing her family's heirloom came from his forge"
                    ],
                    "hides": [
                        "The full tender, devastating reason Evelyn saved Damian in 1864—which cannot be spoken in front of Martha and Penn"
                    ],
                    "must_not_know": [
                        "Martha has summoned an outside State Hunter liaison unbound by Deputy Harlan's county radio"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "Isabel now holds Clara's certified 1864 parish ledger copy and Harlan will not let her confiscate it",
                        "Her Evelyn Reid reveal landed squarely between Henrik, Damian, and Clara",
                    ],
                    "falsely_believes": [
                        "Clara will put that brass locket straight back around her throat and cut both Halvorsens loose before dusk"
                    ],
                    "hides": [
                        "Arthur Penn is calling an emergency 9:00 PM closed-door Council vote at Old Mill Creek Bridge with an outside State Hunter liaison"
                    ],
                    "must_not_know": [
                        "Clara already left her locket off her skin since 8:13 PM Saturday and has less than eight hours until full clearance"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Clara just handed her the certified 1864 parish ledger copy on the stroke of noon for Monday's Chronicle",
                        "Clara's own ancestor Evelyn Reid survived the 1864 fire and Henrik sealed the file",
                    ],
                    "falsely_believes": [
                        "Martha's defeat on the steps buys them until Monday morning's press run"
                    ],
                    "hides": [
                        "She plans to snap high-resolution photos of Martha's open coroner folio the second Martha flashes it and run a tip check on Penn's Sunday afternoon meetings"
                    ],
                    "must_not_know": [
                        "Damian compelled Deputy Harlan last night"
                    ],
                },
            },
            "cause_and_effect": "Beat 14 (Martha revealed Henrik's burgundy wax seal on the 1864 Coroner's Annex) -> Because St. Jude's noon bells strike, Clara resolves the Gala wager in Damian's favor by handing Isabel the certified 1864 ledger, and Martha strikes back by reading Evelyn Reid's survival and Henrik's forged brass locket aloud -> The Gala wager expires cleanly, Penn's cover-up is doomed to print, yet a 160-year family wound rips wide open right before Clara's 8:13 PM vervain clearance.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Burst into tears on the Archive steps and accuse Damian of tricking her from day one.",
                    "original_chosen_reaction": "Deliver her crisp noon verdict handing the certified 1864 copy straight to Isabel first, then absorb Martha's Evelyn Reid bomb with steel public dignity before commanding Henrik calmly to be in the manor library before sunset.",
                    "new_light_reframe": "Refuses to give Sheriff Martha the theatrical breakdown she came for while signaling how devastatingly high the stakes are for tonight's reckoning.",
                    "voice_fingerprint_check": "Ice-clear public composure with quiet, lethal personal precision.",
                },
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Shout excuses at Sheriff Martha across the steps.",
                    "original_chosen_reaction": "Own the burgundy wax signet without flinching one millimeter, refuse to let Martha speak Evelyn's name twice, and bow his head slightly to Clara promising the unedited truth before eight o'clock.",
                    "new_light_reframe": "Shows Henrik's true nineteenth-century gravity and prepares the emotional centerpiece of Beat 16.",
                    "voice_fingerprint_check": "Quiet, iron-spined nineteenth-century formality.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "obvious_cliche_reaction": "Threaten to arrest everyone anyway and escalate into a fistfight.",
                    "original_chosen_reaction": "Fold the coroner's annex neatly back into her coat, concede the sidewalk with mocking Southern courtesy, and warn them smoothly that county dispatch only governs county badges—never state hunters.",
                    "new_light_reframe": "Plants the ominous institutional escalation for tonight without spilling her exact 9:00 PM bridge ambush.",
                    "voice_fingerprint_check": "Velvet-edged Virginia steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Raw, startled shock hitting beneath his ribs as Martha reads Evelyn Reid's name and Henrik's brass locket aloud—realizing his own brother kept a piece of 1864 locked away from him too.",
                    "whole_life_pressure": "Eight hours and thirteen minutes until Clara's vervain clearance hits zero at 8:13 PM tonight.",
                    "sensory_perceptions": {
                        "sight": "Clara sliding the crisp certified 1864 ledger smoothly into Isabel's waiting hand, Henrik's pale stillness beside him on the top step, and Martha unfolding Evelyn Reid's yellowed deposition just long enough for Isabel's camera to catch the wax crest.",
                        "hearing": "Twelve slow bronze noon strokes ringing across St. Jude's square, Martha's velvet voice naming Evelyn Reid, and Clara's dangerously quiet command to Henrik.",
                        "touch_and_kinesthetics": "Warm November sunlight turning suddenly thin across his shoulders.",
                        "smell": "Cold stone, autumn leaves, and dry wool.",
                        "taste": "Sharp metallic shock.",
                    },
                    "triggered_memories": [
                        "Waking up coughing soot beneath a creek willow in 1864 with a stranger's linen shawl bound around his blistered palms—never knowing her name."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, watchful control",
                        "hidden_underlying_emotion": "Stunned betrayal toward Henrik colliding with fierce protectiveness over Clara",
                    },
                    "needs": [
                        "Get Henrik and Clara back to Halvorsen Manor before 8:13 PM for the complete unedited truth about Evelyn Reid",
                        "Track whatever move Martha and Penn make after leaving these steps",
                    ],
                    "intentions": "Awaiting the player's next move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Iron self-possession clamping down over genuine shock so Sheriff Martha gets zero satisfaction from watching her react.",
                    "whole_life_pressure": "Her grandmother's brass locket sits back at Halvorsen Manor on a mahogany desk, suddenly carrying a hundred and sixty years of Halvorsen ink inside its hinge.",
                    "sensory_perceptions": {
                        "sight": "Martha's gloved finger tracing the name 'Evelyn Reid' beneath Henrik's burgundy wax seal, Damian's unmistakable honest shock, and Henrik's bowed, guilty stillness.",
                        "hearing": "The final twelfth bronze bell fading over Main Street.",
                        "touch_and_kinesthetics": "Her fingertips cool against the brass keys in her coat pocket.",
                        "smell": "Limestone steps and crisp wind.",
                        "taste": "Dry composure.",
                    },
                    "triggered_memories": [
                        "Turning her grandmother's brass locket over at age twelve and wondering what the tiny faded 'H' stamped inside the hinge stood for."
                    ],
                    "emotions": {
                        "surface_emotion": "Diamond-hard civic dignity",
                        "hidden_underlying_emotion": "Stung fury at Henrik's silence last night paired with sudden dizzying realization that her bloodline and Damian's collided 160 years ago",
                    },
                    "needs": [
                        "Finish her noon wager verdict cleanly so Penn cannot escape the press",
                        "Demand the full, unedited truth about Evelyn Reid from Henrik before 8:13 PM tonight",
                    ],
                    "intentions": "Hand the certified 1864 copy to Isabel, stare Martha cleanly off the steps, and summon both brothers to the library before eight.",
                    "internal_monologue": "Do not blink in front of Martha. Hand Isabel the paper first. Damian did not know—I saw it hit him square in the chest. Henrik knew last night and kept his mouth shut. Eight o'clock tonight, Henrik Halvorsen, you are emptying the whole vault.",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "Deep, aching relief mixed with shame now that the 160-year lie is finally dragged into daylight.",
                    "whole_life_pressure": "Standing in full noon sun between a furious younger brother, a betrayed archivist, and a smiling County Sheriff.",
                    "sensory_perceptions": {
                        "sight": "His own cracked 1864 burgundy crest gleaming in Martha's hand and Clara's ice-clear gaze locking straight onto his.",
                        "hearing": "Martha twisting his gift to Evelyn Reid into a tidy warning about Damian.",
                        "touch_and_kinesthetics": "Cold limestone beneath his boots.",
                        "smell": "November breeze and old vellum.",
                        "taste": "Bitter ash of an old mistake.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid looking him dead in the eye in November 1864 and saying Damian was not the monster Elias Penn claimed."
                    ],
                    "emotions": {
                        "surface_emotion": "Grave, unflinching dignity",
                        "hidden_underlying_emotion": "Raw remorse for underestimating both Clara and Damian",
                    },
                    "needs": ["Tell Clara and Damian the complete, unedited truth about Evelyn Reid before 8:13 PM"],
                    "intentions": "Acknowledge the seal cleanly, refuse to let Martha rewrite Evelyn's courage, and accept Clara's summons for tonight.",
                    "internal_monologue": "I should have told them both last night over bourbon instead of playing guardian from the shadows. Let Martha gloat for five minutes; tonight I put every single page of eighteen sixty-four on the mahogany table.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, veteran hunter's satisfaction watching the shock ripple cleanly across all three faces on the portico.",
                    "whole_life_pressure": "Must get Arthur Penn back to the private Council office before he says another stupid word near Isabel's microphone.",
                    "sensory_perceptions": {
                        "sight": "Isabel's quick camera click, Clara's iron control, and Damian's unmistakable blindsided stillness.",
                        "hearing": "The noon bells dying out across the church square.",
                        "touch_and_kinesthetics": "Crisp coroner's parchment folding cleanly back inside her wool lapel.",
                        "smell": "Crisp autumn sun and cold brick.",
                        "taste": "Dry satisfaction.",
                    },
                    "triggered_memories": [
                        "Her father telling her that vampires rarely die from silver first—they break from the secrets they keep from each other."
                    ],
                    "emotions": {
                        "surface_emotion": "Polite, cutting finality",
                        "hidden_underlying_emotion": "Steely readiness for tonight's 9:00 PM Council vote with outside help",
                    },
                    "needs": ["Withdraw cleanly with Penn and prepare tonight's 9:00 PM ambush at Mill Creek Bridge"],
                    "intentions": "Deliver the Evelyn Reid twist cleanly, drop one subtle warning about outside jurisdiction, and escort Penn down the steps.",
                    "internal_monologue": "Isabel got her parish copy, fine. Penn will survive an audit if we clean the board tonight at nine. Let those three tear each other apart over Evelyn Reid's brass locket until dusk.",
                },
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp journalistic wonder watching Clara handle a generational bombshell with total grace.",
                    "whole_life_pressure": "Has to get this certified 1864 parish ledger scanned into the Chronicle layout system and dig into what Arthur Penn is doing for the rest of Sunday.",
                    "sensory_perceptions": {
                        "sight": "The crisp certified stamp on Clara's 1864 photocopy and the sharp zoom photo she just snapped of Evelyn Reid's coroner annex.",
                        "hearing": "Martha's parting line about county badges versus outside authorities.",
                        "touch_and_kinesthetics": "Crisp folded photocopy secure inside her trench-coat pocket.",
                        "smell": "Fresh copier toner and cold November air.",
                        "taste": "Clean victory tinged with sharp vigilance.",
                    },
                    "triggered_memories": [
                        "Learning never to celebrate a scoop before checking who the villain calls right after leaving the courthouse."
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk, loyal composure",
                        "hidden_underlying_emotion": "Real concern for Clara—and burning suspicion about Martha's parting hint",
                    },
                    "needs": ["File the Penn timber story and find out who Martha is bringing into town tonight"],
                    "intentions": "Confirm she photographed the coroner's annex cleanly, thank Clara, and head straight to work her county sources.",
                    "internal_monologue": "Got the certified parish page AND a clean zoom shot of Evelyn Reid's coroner file. Wait—did Martha just hint she called in somebody outside county jurisdiction? I am calling my statehouse contact the second I hit the car.",
                },
                {
                    "character_id": "npc_deputy_harlan",
                    "entity_type": "human",
                    "unconscious_effects": "Steady professional vigilance keeping the peace on the portico.",
                    "whole_life_pressure": "Needs to grab lunch before his afternoon patrol shift along Route 29.",
                    "sensory_perceptions": {
                        "sight": "Sheriff Martha steering a pale Arthur Penn cleanly down the limestone steps toward the curb.",
                        "hearing": "Church doors opening across the square as Sunday service lets out.",
                        "touch_and_kinesthetics": "Cool breeze across his khaki sleeves.",
                        "smell": "Autumn air.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": [
                        "Thinking how quiet Bramwell Crossing used to look before this week."
                    ],
                    "emotions": {
                        "surface_emotion": "Steady neutrality",
                        "hidden_underlying_emotion": "Quiet respect for Clara holding her ground",
                    },
                    "needs": ["Close out the Channel One log cleanly and escort Penn off the portico"],
                    "intentions": "Tip his brim politely to Clara and follow Martha back to the patrol sedan.",
                    "internal_monologue": "No arrest, no illegal lock, everybody keeps their keys. Whatever family history Martha just dropped on those steps is way above my pay grade.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {
            "script": (
                "EXT. FOUNDERS' ARCHIVE VESTIBULE - CONTINUOUS\n\n"
                "The bronze bells of St. Jude's toll twelve slow strokes across the brick square. HENRIK mounts the top limestone step cleanly beside Damian in bright November sunlight. CLARA draws a crisp, certified archival photocopy of the 1864 parish ledger from her wool coat and extends it squarely to ISABEL. "
                + sc(
                    "N",
                    "rule_or_effect",
                    "trg_henrik_vervain_ledger_wager",
                    75,
                    {"activation_status": "expired", "intensity_level": "resolved_sunday_noon_in_damian_favor"},
                    "St. Jude's noon bells strike and Clara formally resolves the Two-Glass Gala Wager in Damian's favor",
                    trigger_id="trg_henrik_vervain_ledger_wager",
                )
                + "\n\n"
                "CLARA\n"
                "Twelve o'clock, gentlemen. Damian kept every clause of his Gala wager and told me the truth he knew. So the certified eighteen sixty-four parish roll does not go to the Sheriff's desk. Isabel, run every line of Elias Penn's timber deed on Monday's front page.\n\n"
                "ISABEL\n"
                "(tucking the certified copy cleanly into her coat)\n"
                "Consider it typeset, Clara. Say goodnight to your Monday bank board vote, Arthur.\n\n"
                "COUNCILMAN PENN\n"
                "You print one unverified colonial smudge, Isabel, and my attorneys will own that paper before Friday!\n\n"
                "SHERIFF MARTHA\n"
                "(snapping open the yellowed 1864 folio with chilling calm)\n"
                "Lovely theatrical triumph, Clara. Truly. Since we are celebrating family honesty at noon, let me read line twelve of the Mill Creek Coroner's Annex right beside Henrik Halvorsen's private wax signet. Survivor number twelve: Evelyn Reid, age twenty-two. Your own great-great-grandmother.\n\n"
                "Isabel's phone camera clicks twice in rapid silence. Clara holds completely still on the bright stone step, her posture diamond-straight.\n\n"
                "SHERIFF MARTHA\n"
                "Funny Henrik left that footnote out over bourbon last night. Even funnier he forgot to mention who forged your grandmother's brass vervain locket in November eighteen sixty-four, stamped his own initial inside the hinge, and pressed it into Evelyn Reid's palm to keep his reckless little brother out of her bloodline forever. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {"emotional": "warm_alert_morning_poise -> ice_calm_shaken_resolve", "knowledge_gained": "evelyn_reid_survived_1864_and_henrik_forged_vervain_locket"},
                    "Clara learns in public that Evelyn Reid survived 1864 and Henrik forged her family's vervain locket",
                )
                + " "
                + sc(
                    "M",
                    "person_or_agent",
                    "pc_damian",
                    50,
                    {"knowledge_gained": "henrik_forged_clara_family_vervain_locket_for_evelyn_reid"},
                    "Damian learns for the first time that Henrik forged Clara's heirloom locket in 1864",
                )
                + "\n\n"
                "HENRIK\n"
                "(voice low, iron-steady, eyes never leaving Clara)\n"
                "Stop reading her name off that page, Martha. You do not know half of what Evelyn Reid did that night, and you do not get to spend her courage to cover Arthur Penn's ledger.\n\n"
                "SHERIFF MARTHA\n"
                "(folding the folio neatly back inside her wool coat)\n"
                "Oh, I am sure you brothers will tell a lovely bedtime story about it by dusk. Enjoy Deputy Harlan's little county radio log while it lasts, Damian. County dispatch only governs county badges. Come along, Arthur.\n\n"
                "Martha steers a rigid Councilman Penn down the sunlit steps as Harlan follows calmly behind them. Clara lets two silent seconds pass, glances once at Damian's unguarded shock, then turns razor-cool toward Henrik. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    50,
                    {"location": "founders_archive_vestibule", "emotional": "guarded_protective_departure -> exposed_remorseful_candor"},
                    "Henrik accepts full accountability for hiding Evelyn Reid's history from both Clara and Damian",
                )
                + "\n\n"
                "CLARA\n"
                "Halvorsen Manor library. Before eight o'clock tonight, Henrik. Both of you. Because at eight-thirteen my blood clears completely, and I am not touching that brass locket until every single lie from eighteen sixty-four is dead on the table."
            )
        },
        "player_handoff": {
            "active_dilemma": "You won the Sunday noon wager and handed Isabel the weapon to sink Arthur Penn's cover-up, yet Martha detonated Henrik's 160-year secret about Evelyn Reid and the brass vervain locket right on the portico—and hinted she is bringing in an outside hunter beyond Deputy Harlan's reach.",
            "prompt": "Fast-forward to 7:58 PM Sunday evening inside Halvorsen Manor's library, fifteen minutes before Clara's 24-hour vervain clearance and the Glass Covenant both strike 8:13 PM: how do you confront Henrik's secret and meet Clara's unshielded choice?",
        },
    }

    # =========================================================================
    # BEAT 16: Fifteen Minutes to Clear Blood
    # =========================================================================
    move_16 = (
        "I fast-forward seven hours and fifty-eight minutes to Sunday evening at seven-fifty-eight, "
        "fifteen minutes before the twenty-four-hour vervain clearance window and the Glass "
        "Covenant both hit eight-thirteen PM. Inside Halvorsen Manor's quiet library, where "
        "Isabel's printed zoom photographs of the 1864 coroner's annex lie spread across the "
        "mahogany desk beside Clara's unclasped brass locket and my burner phone, I pour zero "
        "bourbon, keep my distance across the hearth rug, and look cleanly from Henrik's bowed "
        "shoulders to Clara's steady eyes. Dropping every ounce of brotherly sarcasm, I tell "
        "them both that Henrik owes Clara the complete unedited truth about Evelyn Reid and that "
        "brass locket before eight-thirteen strikes, so when the last trace of vervain clears "
        "her veins she can clasp that locket back on or leave it on this desk knowing every "
        "secret inside this house."
    )
    beat_16 = {
        "turn_metadata": {
            "beat_id": 16,
            "scene_title": "Fifteen Minutes to Clear Blood",
            "location_id": "loc_halvorsen_manor_library",
            "in_world_timestamp": "2026-11-01T19:58:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026 | 7:58 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 58 minutes",
            "calendar_check": "Advances monotonically +7h 58m from Sunday 2026-11-01T12:00:00Z to Sunday 2026-11-01T19:58:00Z (Sunday evening, exactly 15 minutes before the 24-hour vervain clearance and Glass Covenant threshold at 20:13:00Z).",
            "why_cut_here": "Enters at 7:58 PM with the grandfather clock counting down fifteen minutes to clear blood; delivers Henrik's raw, healing confession of Evelyn Reid's 1864 courage, drops Isabel's urgent speakerphone alert about tonight's 9:00 PM bridge vote and outside State Hunter liaison, and cuts on a razor-edge emotional cliffhanger as Clara lifts the brass locket by its fine chain with her fingers hovering over the clasp.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Clara wants the unedited truth of Evelyn Reid and her family's locket before 8:13 PM; Henrik wants to lay down 160 years of misguided guardianship honestly; Isabel wants all three ready before Martha's outside State Hunter strikes at 9:00 PM.",
                    "what_if_they_fail": "If Henrik falters, Clara leaves before 8:13 PM; if they are divided when the 9:00 PM Mill Creek Bridge Council vote convenes with an outside hunter, both brothers and Clara's Archive face a lethal night.",
                    "why_now": "Fifteen minutes remain until Clara's vervain clearance hits 24.0 hours (8:13 PM), and sixty-two minutes remain until the Council's emergency 9:00 PM Mill Creek Bridge session.",
                },
                "value_charge_flip": "brotherly_wound_and_origin: fractured -> healed_on_threshold_of_war",
                "active_opposition_and_clock": "15 minutes to 8:13 PM vervain clearance & Glass Covenant decision; 62 minutes to 9:00 PM Founders' Council emergency session at Old Mill Creek Bridge with an outside Virginia State Hunter liaison immune to Deputy Harlan's county dispatch.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Henrik spent 160 years assuming Damian could only ever ruin what he loved, so he hid Evelyn Reid's kindness; now an outside State Hunter is an hour away while Clara stands fifteen minutes from total vulnerability.",
            "pressure_and_dilemma": "At 8:13 PM Clara loses the last biological shield protecting her mind from vampires—right as an external hunter enters Bramwell Crossing and the town's blood feud moves to the exact bridge where 1864 began.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_vervain_immunity_gate",
                    "status": "active_latent",
                    "targets": ["npc_clara", "npc_sheriff_martha"],
                    "interaction_or_collision": "23 hours 45 minutes elapsed since Clara unclasped obj_vervain_locket at 20:13 Saturday; exactly 15 minutes remain until full bloodstream clearance at 20:13 Sunday. Clara holds the open locket chain in her hand weighing whether to re-fasten it.",
                },
                {
                    "trigger_id": "trg_deputy_vervain_blindspot",
                    "status": "active_latent",
                    "targets": ["npc_deputy_harlan"],
                    "interaction_or_collision": "Continues binding Deputy Harlan on county jurisdiction, which directly drove Sheriff Martha to summon an outside Virginia State Hunter liaison for tonight's 9:00 PM bridge session.",
                },
                {
                    "trigger_id": "trg_clara_midnight_threshold_oath",
                    "status": "active_latent",
                    "targets": ["pc_damian", "npc_clara"],
                    "interaction_or_collision": "Exactly 15 minutes from its 20:13 Sunday decision threshold! Both Damian and Henrik honored zero-compulsion all day; Clara now faces the culminating free-will choice of the covenant.",
                },
            ],
            "who_knows_what": {
                "npc_clara": {
                    "knows": [
                        "Evelyn Reid dragged a badly burned Damian out of the 1864 Mill Creek cellar ruins and bandaged his blistered hands under the creek willow",
                        "Henrik forged the brass vervain locket not out of hatred for Damian, but out of terror that grief would drive Damian into a bloodbath that would endanger Evelyn's family",
                        "Councilman Penn called an emergency 9:00 PM Founders' Council vote at Old Mill Creek Bridge with an outside Virginia State Hunter liaison",
                        "Fifteen minutes remain before every last trace of vervain clears her bloodstream at 8:13 PM",
                    ],
                    "falsely_believes": [
                        "The State Hunter liaison will wait until the 9:00 PM Council vote formally authorizes a move"
                    ],
                    "hides": [
                        "Her decision about the brass locket—her fingers hover calmly over the clasp as she tests Damian's gaze one final time"
                    ],
                    "must_not_know": [
                        "The outside State Hunter liaison has already photographed Halvorsen Manor's gravel drive at dusk"
                    ],
                    "nested_tom": [
                        "Clara sees that for the first time in 160 years, Damian is not asking her to take off her armor for his ego—he genuinely wants her safe even if that means she puts the brass chain right back around her neck"
                    ],
                },
                "npc_henrik": {
                    "knows": [
                        "He has finally told both Damian and Clara the complete, unedited truth about Evelyn Reid and the brass locket",
                        "Sheriff Martha brought in an outside State Hunter liaison for a 9:00 PM Council session at Old Mill Creek Bridge",
                    ],
                    "falsely_believes": [
                        "Clara is almost certain to clasp the locket back around her neck now that a State Hunter is in town"
                    ],
                    "hides": [
                        "Profound quiet relief that Damian did not meet the confession with rage, but with steady grace"
                    ],
                    "must_not_know": [
                        "The State Hunter liaison already scouted the manor drive at dusk"
                    ],
                },
                "npc_isabel": {
                    "knows": [
                        "Her statehouse contact confirmed Sheriff Martha signed a special cross-county warrant for an outside Virginia State Hunter liaison arriving tonight",
                        "Councilman Penn summoned every Founders' Council voter to Old Mill Creek Bridge for 9:00 PM sharp",
                        "Her Monday Chronicle front-page expose on the 1864 Penn timber fraud is locked at the printer",
                    ],
                    "falsely_believes": [
                        "The Halvorsen brothers and Clara still have a full hour to prepare before anyone moves on the manor"
                    ],
                    "hides": [
                        "She is already parked near the Mill Creek ridge road with her telephoto lens and recorder waiting to cover the 9:00 PM bridge session herself"
                    ],
                    "must_not_know": [
                        "Clara's vervain bloodstream shield expires in fifteen minutes"
                    ],
                },
                "npc_sheriff_martha": {
                    "knows": [
                        "The Chronicle front page on Elias Penn's timber deeds goes to press at midnight unless the Council acts tonight",
                        "Her outside Virginia State Hunter liaison arrived in Bramwell Crossing at seven-thirty PM and is wholly outside Deputy Harlan's county dispatch authority",
                    ],
                    "falsely_believes": [
                        "Clara Reid has broken cleanly with both Halvorsen brothers over the Evelyn Reid coroner annex"
                    ],
                    "hides": [
                        "The State Hunter liaison already ran a silent perimeter pass past Halvorsen Manor's front gate twenty minutes ago"
                    ],
                    "must_not_know": [
                        "Isabel already learned about the 9:00 PM Mill Creek Bridge vote and alerted Damian's burner phone"
                    ],
                },
            },
            "cause_and_effect": "Beat 15 (Martha dropped the Evelyn Reid and forged-locket bombshell at Sunday noon) -> Because Damian refuses sarcasm and gives Henrik space to confess Evelyn Reid's 1864 rescue honestly while Isabel calls in Martha's 9:00 PM Mill Creek Bridge State Hunter escalation -> A 160-year fraternal wound finally heals cleanly, an external lethal threat enters Chunk 3, and Chunk 2 cuts at 7:58 PM with Clara's fingers hovering over the brass locket clasp fifteen minutes before her blood runs clear.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_henrik",
                    "obvious_cliche_reaction": "Sob melodramatically and beg for Damian's forgiveness.",
                    "original_chosen_reaction": "Stand tall beside the bookshelves, lay out Evelyn Reid's quiet grit in November 1864 with crisp, aching dignity, and admit openly to Damian that he misjudged his brother for a century out of his own fear.",
                    "new_light_reframe": "Turns the brass locket from a symbol of brotherly betrayal into a complicated heirloom of survival, grief, and mistaken love.",
                    "voice_fingerprint_check": "Quiet, stately, unsparing nineteenth-century honesty.",
                },
                {
                    "character_id": "npc_isabel",
                    "obvious_cliche_reaction": "Panic over speakerphone and tell them to run away from town.",
                    "original_chosen_reaction": "Deliver her statehouse scoop in rapid-fire newsroom shorthand, confirm Monday's Chronicle front page is locked at the printer, and casually mention she is already parked up on Mill Creek ridge road with a telephoto lens.",
                    "new_light_reframe": "Cements Isabel as an unstoppable, wholly autonomous adult ally heading into Chunk 3.",
                    "voice_fingerprint_check": "Brisk, fearless, sharp-edged reporter banter.",
                },
                {
                    "character_id": "npc_clara",
                    "obvious_cliche_reaction": "Dramatically toss the locket into the fireplace to prove her love.",
                    "original_chosen_reaction": "Open the tiny brass hinge to read Henrik's 1864 maker's initial with quiet reverence for Evelyn Reid, let the clock tick toward eight-thirteen, and lift the fine chain between her fingers while asking Damian one razor-sharp question that turns the final choice into pure electric subtext.",
                    "new_light_reframe": "Honors both her ancestor's wisdom and her own sovereign freedom—a true prestige HBO season-midpoint cliffhanger.",
                    "voice_fingerprint_check": "Quiet, luminous, devastatingly sharp.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_damian",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A hundred and sixty years of bitter smoke clearing out of his chest as he realizes a brave woman saved his life in 1864—and her great-great-granddaughter is standing across the hearth rug holding that same brass locket.",
                    "whole_life_pressure": "Fifteen minutes to 8:13 PM, and sixty-two minutes before an outside State Hunter meets the Founders' Council at Old Mill Creek Bridge.",
                    "sensory_perceptions": {
                        "sight": "Henrik's quiet unguarded posture by the walnut shelves, Isabel's printed coroner photos glowing warm under the brass desk lamp, and Clara lifting the fine brass chain cleanly between her fingertips.",
                        "hearing": "The tall hallway clock ticking steadily toward eight, Henrik's low steady confession, and Isabel's crisp voice crackling off the burner speakerphone.",
                        "touch_and_kinesthetics": "Warmth of the stone hearth along his sleeves while his hands stay calmly open at his sides.",
                        "smell": "Dry vellum, applewood fire, and the faint green whisper of dried vervain rising from the open brass hinge.",
                        "taste": "Clean evening air.",
                    },
                    "triggered_memories": [
                        "The smell of wet willow leaves and clean linen strips wound around his blistered palms in November 1864."
                    ],
                    "emotions": {
                        "surface_emotion": "Still, stripped-down gravity",
                        "hidden_underlying_emotion": "Aching gratitude toward Evelyn Reid and quiet awe watching Clara weigh her choice without fear",
                    },
                    "needs": [
                        "Honor whatever choice Clara makes at 8:13 PM—locket on or locket off",
                        "Move on Old Mill Creek Bridge before 9:00 PM to keep Isabel safe and stop Martha's State Hunter",
                    ],
                    "intentions": "Awaiting the player's Chunk 3 opening move.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_henrik",
                    "entity_type": "non_human_entity",
                    "unconscious_effects": "A century-old stone finally rolling off his chest as he gives Evelyn Reid her true voice back.",
                    "whole_life_pressure": "Sixty-two minutes before an outside Virginia State Hunter joins Martha and Penn at Old Mill Creek Bridge.",
                    "sensory_perceptions": {
                        "sight": "Clara opening the brass hinge to inspect his tiny 1864 stamped initial and Damian listening without a flicker of cynicism.",
                        "hearing": "Isabel's burner-phone warning about the 9:00 PM Mill Creek Bridge session.",
                        "touch_and_kinesthetics": "Dry mahogany bookshelf edge resting steady beneath his left hand.",
                        "smell": "Applewood smoke and old library leather.",
                        "taste": "Clean autumn quiet.",
                    },
                    "triggered_memories": [
                        "Evelyn Reid holding a lantern steady over Damian's burned hands in 1864 while rain pounded the creek bank."
                    ],
                    "emotions": {
                        "surface_emotion": "Quiet, unsparing candor",
                        "hidden_underlying_emotion": "Deep fraternal gratitude that they are finally standing on the same side of the hearth before war arrives",
                    },
                    "needs": [
                        "Prepare cleanly for the 9:00 PM confrontation at Old Mill Creek Bridge",
                        "Respect Clara's choice at 8:13 PM completely",
                    ],
                    "intentions": "Finish the confession cleanly and stand ready beside Damian the second Isabel's warning lands.",
                    "internal_monologue": "Evelyn saved his life, and I spent a century hiding it because I was afraid of my own brother's grief. No more secrets in this house. Now an outside hunter is meeting Martha at Mill Creek Bridge in an hour, and we have fifteen minutes until eight-thirteen.",
                },
                {
                    "character_id": "npc_clara",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, luminous clarity uniting her family's past with her own fearless present.",
                    "whole_life_pressure": "Fifteen minutes until every trace of vervain leaves her blood, and an hour until a State Hunter meets the Council at Old Mill Creek Bridge.",
                    "sensory_perceptions": {
                        "sight": "The tiny stamped 'H' gleaming inside the open brass hinge, Henrik's quiet humility, and Damian standing ten feet away across the hearth rug with zero armor left.",
                        "hearing": "Isabel signing off from Mill Creek ridge road and the hallway pendulum ticking smoothly toward eight.",
                        "touch_and_kinesthetics": "Cool, slender brass links draping lightly across her fingertips.",
                        "smell": "Faint crushed vervain from the open locket, applewood hearth smoke, and crisp archival paper.",
                        "taste": "Clean quiet resolve.",
                    },
                    "triggered_memories": [
                        "Her grandmother telling her the locket was never meant to make her afraid of the dark—only to remind her that her mind belonged to nobody but herself."
                    ],
                    "emotions": {
                        "surface_emotion": "Luminous, razor-steady poise",
                        "hidden_underlying_emotion": "Fierce, clear-eyed devotion balanced with total self-possession",
                    },
                    "needs": [
                        "Make her 8:13 PM choice with absolute clarity",
                        "Keep Isabel alive at Old Mill Creek Bridge before 9:00 PM",
                    ],
                    "intentions": "Acknowledge Henrik's truth cleanly, lift the brass locket chain between her fingers, and put the final, unforgettable question straight to Damian as the clock nears eight-thirteen.",
                    "internal_monologue": "Evelyn Reid pulled him out of the fire, and Henrik forged this brass to protect her courage, not to curse him. Fifteen minutes until my blood runs completely clear, and an outside hunter is waiting at the bridge in an hour. Look at him standing across the rug without a single mask left. Let us ask him one honest question before the chime.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_isabel",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, fearless reporter's focus driving her straight toward the biggest story in Virginia.",
                    "whole_life_pressure": "Engine idling cold on the dark gravel overlook above Old Mill Creek Bridge while headlights begin gathering near the covered span below.",
                    "sensory_perceptions": {
                        "sight": "Three dark Council sedans and an unmarked state-plate SUV rolling slowly onto the misty bridge approach.",
                        "hearing": "Damian's burner phone clicking onto speaker inside the quiet manor library.",
                        "touch_and_kinesthetics": "Cold steering wheel and her heavy telephoto lens resting on the passenger seat.",
                        "smell": "Wet creek pine and cold car leather.",
                        "taste": "Strong gas-station coffee.",
                    },
                    "triggered_memories": [
                        "Swearing in the library last night that nobody edits her beat ever again."
                    ],
                    "emotions": {
                        "surface_emotion": "Brisk, wicked urgency",
                        "hidden_underlying_emotion": "Real adrenaline realizing the unmarked state SUV is far deadlier than Arthur Penn",
                    },
                    "needs": ["Warn Damian, Henrik, and Clara immediately before 9:00 PM"],
                    "intentions": "Deliver the statehouse intel fast and hold her ridge vantage until they arrive.",
                    "internal_monologue": "State-plate SUV just rolled up behind Martha's cruiser, and Monday's front page is already locked on the press. Get out here fast, Halvorsens, because this does not look like a town council meeting.",
                    "offscreen_activity": "From the dark ridge road overlooking Old Mill Creek Bridge, Isabel calls Damian's burner phone to report that Arthur Penn called an emergency 9:00 PM Council vote and Sheriff Martha just met an outside Virginia State Hunter liaison.",
                },
                {
                    "character_id": "npc_sheriff_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Steely tactical relief stepping beside an external hunter whom no county dispatch protocol can touch.",
                    "whole_life_pressure": "Councilman Penn is sweating through his overcoat beside the bridge timbers while Monday's Chronicle presses roll in four hours.",
                    "sensory_perceptions": {
                        "sight": "Misty creek water gleaming under SUV headlights and a silver-latched hunter's case resting across the tailgate.",
                        "hearing": "Low river rush beneath the old 1864 timber pilings.",
                        "touch_and_kinesthetics": "Cold wool gloves gripping her flashlight.",
                        "smell": "Wet hemlock, vervain oil, and diesel exhaust.",
                        "taste": "Cold night mist.",
                    },
                    "triggered_memories": [
                        "Swearing her hunter's oath at twenty-four beside this exact creek."
                    ],
                    "emotions": {
                        "surface_emotion": "Crisp, lethal command",
                        "hidden_underlying_emotion": "Grim satisfaction knowing Deputy Harlan cannot log a single bullet the State liaison fires tonight",
                    },
                    "needs": ["Secure the Founders' Council 9:00 PM emergency vote to strike Halvorsen Manor before midnight"],
                    "intentions": "Brief the outside State Hunter liaison and lock Penn's Council vote on the stroke of nine.",
                    "internal_monologue": "County dispatch stops at the county line, Damian. Nine o'clock sharp, the Council signs the warrant, and we finish eighteen sixty-four at the bridge.",
                    "offscreen_activity": "At Old Mill Creek Bridge, Sheriff Martha briefs an outside Virginia State Hunter liaison ahead of Councilman Penn's emergency 9:00 PM closed-door Council vote.",
                },
            ],
        },
        "screenplay_beat": {
            "script": (
                "INT. HALVORSEN MANOR LIBRARY - NIGHT\n\n"
                "Soft hearthlight touches Isabel's printed photographs of the 1864 coroner's annex spread across the mahogany desk beside Clara's unclasped brass locket. In the hall, the tall clock ticks cleanly toward eight. HENRIK stands beside the walnut shelves, meeting Clara's gaze without flinching. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_henrik",
                    75,
                    {"location": "halvorsen_manor_library", "emotional": "exposed_remorseful_candor -> stripped_fraternal_honesty"},
                    "Henrik lays down 160 years of secretive guardianship to confess Evelyn Reid's true role in 1864",
                )
                + "\n\n"
                "HENRIK\n"
                "Martha lied about why I forged that locket, Clara. When Elias Penn bolted the Mill Creek cellar in eighteen sixty-four, Damian tore the iron bar clean off the door with blistered hands. He dragged eleven people out until the roof beams came down on his shoulders. Your great-great-grandmother Evelyn Reid crawled back through the smoke and hauled my unconscious brother out under the creek willow.\n\n"
                "Henrik glances quietly across the hearth rug at Damian, every trace of a century's bitterness gone from his voice.\n\n"
                "HENRIK\n"
                "She tore her own linen shawl to bind his burns while Penn's militia hunted the ridge. I forged that brass locket three nights later and sealed her survival under my wax signet because I was terrified Damian's grief would turn him reckless enough to bring the Council back to Evelyn's door. I hid her name from you both out of my own fear, Damian. And I was wrong.\n\n"
                "CLARA\n"
                "(lifting the small brass locket and flipping open the tiny hinge)\n"
                "An engraved 'H' right under the clasp. Twelve years old, I thought it stood for heritage.\n\n"
                "On the mahogany desk, Damian's burner phone buzzes urgently and clicks straight onto speaker. "
                + sc(
                    "W",
                    "group_or_faction",
                    "grp_founders_council",
                    75,
                    {"alert_level": "tactical_lockdown_armed -> emergency_bridge_vote_state_hunter"},
                    "Founders' Council convenes an emergency 9:00 PM bridge vote with an outside Virginia State Hunter liaison",
                )
                + "\n\n"
                "ISABEL (V.O.)\n"
                "(through speaker, rapid and sharp)\n"
                "Stop whatever gothic family therapy you three are having and listen fast. Monday's Chronicle front page on Elias Penn's timber fraud is locked at the printer. Penn panicked and just called an emergency closed-door Council vote for nine o'clock sharp at Old Mill Creek Bridge. Worse, my statehouse contact confirmed Sheriff Martha signed a cross-county warrant for an outside Virginia State Hunter liaison. State plates just rolled up behind Martha's cruiser, and Deputy Harlan's county radio cannot touch them.\n\n"
                "ISABEL (V.O.)\n"
                "I am parked up on Mill Creek ridge with my telephoto lens and spare tape. You have sixty minutes before they sign a warrant to burn your manor down, so get moving.\n\n"
                "The burner clicks dead. Silence settles back over the warm library as the hallway pendulum marks seven-fifty-nine. Clara closes the brass hinge softly, lifts the slender chain between her fingers, and looks straight across the hearth rug at Damian. "
                + sc(
                    "M",
                    "person_or_agent",
                    "npc_clara",
                    75,
                    {"location": "halvorsen_manor_library", "emotional": "ice_calm_shaken_resolve -> luminous_sovereign_threshold"},
                    "Clara weighs her unshielded 8:13 PM choice with complete knowledge of 1864 and the looming State Hunter threat",
                )
                + "\n\n"
                "CLARA\n"
                "Fourteen minutes until my blood runs completely clear, Damian. Sixty minutes until a State Hunter stands on the bridge where Evelyn Reid saved your life.\n\n"
                "Her fingers hover steadily right over the tiny brass clasp, neither fastening it nor setting it down.\n\n"
                "CLARA\n"
                "Tell me honestly, without a shred of swagger: if I leave this locket right here on your desk when the clock strikes eight-thirteen and ride out to Old Mill Creek Bridge beside you, are we fighting to win a clever game tonight, or are we finally fighting for a town worth staying in?"
            )
        },
        "player_handoff": {
            "active_dilemma": "Henrik has healed a 160-year wound by confessing how Evelyn Reid saved your life in 1864, Isabel is perched above Old Mill Creek Bridge where Penn and Sheriff Martha are meeting an outside Virginia State Hunter liaison at 9:00 PM, and with fourteen minutes left before Clara's 24-hour vervain clearance completes at 8:13 PM, her fingers hover over the brass locket clasp asking what you are really fighting for.",
            "prompt": "Chunk 3 opens right here at 7:58 PM Sunday: how do you answer Clara's unguarded question before 8:13 PM strikes, and what bold strategy do you and Henrik take to Old Mill Creek Bridge against Sheriff Martha's State Hunter?",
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
        f"Expected reproducible Chunk 1 checkpoint with beat_count == 8, got {engine.beat_count}. "
        "Re-run build_chunk_01.py first to restore the Beat 8 checkpoint."
    )
    assert engine.clock_iso == "2026-10-31T20:13:00Z", (
        f"Expected Chunk 1 ending clock 2026-10-31T20:13:00Z, got {engine.clock_iso}"
    )

    beats = build_chunk_2_beats()
    print(f"=== Building Chunk 2 (Beats 9-16) for {engine.title} ({len(beats)} beats) ===")

    chunk_2_metrics: list[dict[str, Any]] = []
    for idx, (player_move, beat_json) in enumerate(beats, start=9):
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
        chunk_2_metrics.append({
            "beat_id": idx,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            **v.metrics,
        })
        engine.apply_beat(player_move, beat_json)

    assert engine.beat_count == 16, f"Expected 16 cumulative beats, got {engine.beat_count}"

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=3,
        beats_per_chunk=8,
        out_path=OUT_DIR / "chunk_03_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    chunk_2_visible_words = sum(b["visible_words"] for b in engine.beat_log[8:])
    total_all_words = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active")]
    all_triggers_status = {tid: t.status for tid, t in engine.triggers.items()}

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beats": engine.beat_count,
        "ending_clock_iso": engine.clock_iso,
        "chunk_2_visible_words": chunk_2_visible_words,
        "chunk_2_avg_visible_words": round(chunk_2_visible_words / 8.0, 1),
        "cumulative_visible_words": total_visible_words,
        "cumulative_avg_visible_words": round(total_visible_words / max(1, engine.beat_count), 1),
        "cumulative_total_words_with_notes": total_all_words,
        "active_triggers_count": len(active_triggers),
        "active_trigger_ids": [t.trigger_id for t in active_triggers],
        "all_triggers_status": all_triggers_status,
        "qa_items_count": qa_info["total_qa_items"],
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "chunk_2_beat_metrics": chunk_2_metrics,
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_02.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay": sp_info["out_path"],
            "benchmark_qa": qa_info["out_path"],
            "chunk_03_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 2 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

