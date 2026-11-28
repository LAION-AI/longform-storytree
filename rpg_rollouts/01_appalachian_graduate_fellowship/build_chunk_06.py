"""Build, validate, fold, and export Chunk 6 — Season 1 Finale (Beats 53-64) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 5 checkpoint (beat_count == 52), rebuilding Chunk 5 first
if world_state.json is absent or not at beat 52.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
OUT_DIR = REPO_ROOT / "rpg_rollouts" / "01_appalachian_graduate_fellowship"
for _p in (str(REPO_ROOT), str(OUT_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine, extract_inline_state_changes
from rpg_pipeline.validators import validate_beat


def sc(
    *,
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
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


def build_beats_53_to_56() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 53-56."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 53: Sat Oct 24, 2026 - 7:45 AM | Route 12 Cabin | "Sleet on the Threshold"
    # =========================================================================
    p53 = (
        "Advancing eight hours and thirty minutes to a freezing Saturday dawn at 7:45 AM inside my Route 12 cabin, "
        "I keep the woodstove low and the coffee plain while Prof. Gert arrives through the glazed pines carrying his "
        "bound 2019 transcript and Tobias and Nora double-check their twin USB copies of campus IT's conduit headers. "
        "Honoring my signed appeal waiver completely, I verify the off-campus witness speakerphone bridge Dr. Hannah "
        "Okafor assigned for noon without offering a single coached word for Miriam's opening statement. Before they "
        "drive up the hill, I warn Tobias and Nora that Walter Penn may shutter the senate clerk's window until eleven-fifteen, "
        "so they must serve IT's raw headers directly onto Faculty Senate Chair Margaret Hollis at ten-fifteen if the desk is locked."
    )
    s53 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Gray sleet crusts the birch limbs outside. Four coats crowd the narrow pine table where Prof. Gert sets his gray 2019 binder beside Miriam's clasped journal. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "pale_gray_saturday_sleet_through_cedar_glass",
                "atmosphere": "taut_pre_departure_war_briefing_before_twin_saturday_votes",
            },
            cause="All five convene at dawn before the four campus allies ascend Alder Ridge without Konrad",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "razor_eve_of_finale_stillness -> lucid_off_campus_command",
            },
            cause="Konrad locks the off-campus audio bridge and anticipates Penn shuttering the clerk's window without steering Miriam",
        ),
        "",
        "PROF. GERT",
        "Margaret Hollis takes her Saturday coffee in the south faculty alcove at ten sharp, Tobias. If Walter locked the registrar window for sudden boiler work, hand Margaret the IT header packet straight across her teacup and ask her to initial the receipt in ink. My wife Ruth packed hot ginger tea in the thermos and told me to tell you, Konrad, that an honest bench is still worth more than an Emeritus supplement.",
        "",
        "TOBIAS",
        "Wait. Hold the coats a second. My clerk friend at North Hall just texted me from the south gate.",
        "Martin Lindqvist's Zurich red-eye touched down in Burlington at six-fifty, forty minutes ahead of schedule. Walter Penn picked him up personally in a black sedan and drove him straight to the Trustee Breakfast Room five minutes ago. Arthur Caldwell and Dr. Arthur Delaney are both already inside eating eggs with them. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=50,
            changes={
                "location": "trustee_breakfast_room",
                "emotional": "scorched_earth_in_person_reckoning -> poised_early_morning_lobbying",
                "knowledge_gained": "arrived_early_to_brief_caldwell_and_delaney_before_1030am",
            },
            cause="Lindqvist lands early in Burlington and joins Penn, Caldwell, and Delaney in the Trustee Breakfast Room",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "emotional": "cold_battle_ready_clarity -> taut_accelerated_urgency",
                "knowledge_gained": "lindqvist_landed_early_and_is_currently_meeting_penn_caldwell_and_delaney",
            },
            cause="Clerk text confirms Penn and Lindqvist are actively lobbying Caldwell and Delaney three hours before noon",
        ),
        "",
        "NORA",
        "Of course they are having breakfast together. Lindqvist never crosses an ocean just to read slides. He is feeding Caldwell reassurance so vote number seven signs before eleven, and he is handing Dr. Delaney whatever procedural knife he packed in Zurich to block Basel's audio line.",
        "Good. That means Tobias and I leave right now, beat ten-fifteen with Margaret Hollis, and keep my phone open on a quiet audio line to your table, Konrad, until Dr. Okafor activates the official chamber bridge at eleven.",
        "",
        "Miriam slides her journal into her wool satchel, leaving the creased white index card resting squarely beside Konrad's mug on the pine sill. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "stark_unblinking_finale_resolve -> luminous_sovereign_readiness",
                "knowledge_gained": "lindqvist_already_on_campus_with_penn_caldwell_and_delaney",
            },
            cause="Miriam absorbs Lindqvist's early arrival without flinching and leaves the index card anchored for tonight",
        ),
        "",
        "MIRIAM",
        "Leave the index card right where it sits until we come back down this lane tonight. Thank you for not editing one sentence of my opening statement, Konrad. You stayed completely on your side of the line, and now the rest belongs to the four of us climbing that hill.",
        "Martin Lindqvist thinks flying through the night puts him back at the head of my seminar table. At twelve o'clock we let him hear what an unscripted room sounds like. Keep the speakerphone charged.",
    ])

    b53 = {
        "turn_metadata": {
            "beat_id": 53,
            "scene_title": "Sleet on the Threshold",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-24T07:45:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 7:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 30 minutes",
            "calendar_check": "Advances monotonically +8h 30m overnight from 2026-10-23T23:15:00Z to 2026-10-24T07:45:00Z (Saturday morning, 3h 45m before Bylaw 14 vote and 4h 15m before AARC noon).",
            "why_cut_here": "Cuts right as Tobias's 7:42 AM gate text shatters any margin for comfort: Martin Lindqvist landed forty minutes early and is already seated with Walter Penn, Trustee Arthur Caldwell, and AARC Chair Dr. Arthur Delaney in the Trustee Breakfast Room.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and his four allies want to certify IT's conduit headers and unseal the 2019 Caldwell transcript before 11:30 AM; Penn and Lindqvist are already lobbying Caldwell and Delaney over breakfast.",
                    "what_if_they_fail": "Penn locks vote seven before 11:00 AM and Delaney bars Basel's remote bridge before Miriam speaks.",
                    "why_now": "Lindqvist just arrived on campus forty minutes ahead of schedule.",
                },
                "value_charge_flip": "morning_margin: structured_preparation -> compressed_immediate_race",
                "active_opposition_and_clock": "3h 45m until Bylaw 14 roll call (11:30 AM); Penn, Lindqvist, Caldwell, and Delaney already closeted together on campus.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Konrad's signed waiver permanently keeps him off the hill while Martin Lindqvist walks freely into the Trustee Breakfast Room beside Walter Penn.",
            "pressure_and_dilemma": "Konrad must trust his four allies and his off-campus procedural read completely without attempting to script Miriam's testimony or cross onto campus.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Aligned cleanly with Miriam's focus as she packs her Beat 1-2 journal to confront Lindqvist in person.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Konrad strictly honors Exception #1 by rehearsing zero words of Miriam's noon opening statement, keeping her sworn testimony uncontaminated.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Offscreen at the Montpelier Inn, Dr. Okafor finalizes her IT header compliance report racing Penn's 11:30 AM Bylaw 14 Exception #2 clock.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Martin Lindqvist landed at 6:50 AM and is already inside the Trustee Breakfast Room with Penn, Caldwell, and Delaney",
                        "Konrad left her noon opening statement completely uncoached",
                    ],
                    "falsely_believes": [
                        "Lindqvist has not yet guessed that Dr. Keller plans to join by live audio",
                    ],
                    "hides": [
                        "A quiet pulse of awe at how clean her own mind feels leaving the index card behind for tonight",
                    ],
                    "must_not_know": [
                        "The exact wording of Dr. Delaney's remote-witness host-certification stipulation being drafted at breakfast",
                    ],
                    "nested_tom": [
                        "Miriam believes Lindqvist thinks arriving early on campus will rattle her before noon",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Penn drove Lindqvist straight into the Trustee Breakfast Room with Caldwell and Delaney",
                        "Margaret Hollis takes coffee in the south faculty alcove at 10:00 AM if the clerk's window is locked",
                    ],
                    "falsely_believes": [
                        "Penn still lacks the seventh Bylaw 14 signature",
                    ],
                    "hides": [
                        "His sharp concern that Caldwell might have already been warned about 2019",
                    ],
                    "must_not_know": [
                        "That Penn actually already locked a tentative seventh trustee signature over breakfast",
                    ],
                    "nested_tom": [
                        "Tobias believes Penn thinks the fellows will waste thirty minutes knocking on a shuttered clerk window",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Lindqvist is already on campus with Penn and Delaney",
                        "She holds twin verified USB copies of IT's 2:40 AM Boston conduit log",
                    ],
                    "falsely_believes": [
                        "Dr. Lukas Meier's Bern office is closed until Monday morning",
                    ],
                    "hides": [
                        "Her sharp private thrill at serving Lindqvist's own Boston IP address directly onto Faculty Senate Chair Hollis",
                    ],
                    "must_not_know": [
                        "That Bern's emergency registry clerk is already flagging Lindqvist's American commercial client exports this weekend",
                    ],
                    "nested_tom": [
                        "Nora believes Lindqvist thinks she still fears losing her New Haven academic network",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "His wife Ruth supports forfeiting his Emeritus pension supplement to unseal 2019",
                        "Arthur Caldwell is already inside the Trustee Breakfast Room",
                    ],
                    "falsely_believes": [
                        "Penn will wait until 11:00 AM inside the chamber before attacking his 2019 silence stipulation",
                    ],
                    "hides": [
                        "The quiet ache of walking up Alder Ridge for his last morning as an unbowed senior scholar",
                    ],
                    "must_not_know": [
                        "How fiercely Caldwell will try to invoke confidentiality when the binder opens",
                    ],
                    "nested_tom": [
                        "Gert believes Ruth knows he would never sleep cleanly again if he kept Caldwell's 2019 file locked",
                    ],
                },
            },
            "cause_and_effect": "Konrad warns Tobias to bypass a locked clerk window via Margaret Hollis -> Because of that, Tobias's 7:42 AM gate text revealing Lindqvist's early arrival with Penn, Caldwell, and Delaney launches the four allies up Alder Ridge immediately while Konrad holds the off-campus bridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Gives a tearful farewell speech about dying on his sword for academic freedom.",
                    "original_chosen_reaction": "Gives practical 10:00 AM coffee intel on Margaret Hollis and casually passes along Ruth's thermos of ginger tea and dry New England blessing.",
                    "new_light_reframe": "Grounds Gert's enormous pension sacrifice in lived marriage and practical institutional savvy.",
                    "voice_fingerprint_check": "Dry New England pragmatism ('sudden boiler work', 'initial the receipt in ink', 'honest bench').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Clings to Konrad at the door begging him to watch over her from afar.",
                    "original_chosen_reaction": "Leaves the Beat 3/16 index card dry beside his mug as a quiet adult promise for tonight and thanks him specifically for keeping his hands off her opening words.",
                    "new_light_reframe": "Turns Konrad's forced absence into proof of genuine unconditioned equality.",
                    "voice_fingerprint_check": "Crisp ethnographic poise ('stayed completely on your side of the line', 'unscripted room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, steady acceptance of watching the decisive morning unfold from off-campus without pulling a single covert string.",
                    "whole_life_pressure": "Route 12 power flickered twice overnight in the freezing rain; his spare phone battery pack sits plugged into the wall.",
                    "sensory_perceptions": {
                        "sight": "Creased white index card resting flat beside his plain coffee mug; four wool coats buttoning up at the door.",
                        "hearing": "Sleet tapping cedar shingles; Tobias reading the 7:42 AM Burlington touchdown text.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady between his palms.",
                        "smell": "Woodsmoke, damp wool, and plain stove coffee.",
                        "taste": "Clean bitter coffee.",
                    },
                    "triggered_memories": ["First setting that blank white index card beside Miriam's notebook nine nights ago when everything was still a wager."],
                    "emotions": {"surface_emotion": "composed stillness", "hidden_underlying_emotion": "deep quiet trust in Miriam, Gert, Tobias, and Nora climbing the hill free"},
                    "needs": ["Keep his phone bridge charged and ready for Tobias's 10:30 AM call and Dr. Okafor's 11:00 AM line", "Honor his appeal waiver without a single slip"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Both active rules rest in quiet alignment as she steps into open daylight completely unscripted.",
                    "whole_life_pressure": "Ice has crusted her Subaru windshield; she needs five minutes scraping before Route 12.",
                    "sensory_perceptions": {
                        "sight": "Konrad standing steady beside the pine table; the white card dry on the sill.",
                        "hearing": "Gert naming Margaret Hollis's ten o'clock coffee alcove.",
                        "touch_and_kinesthetics": "Leather satchel strap firm across her shoulder.",
                        "smell": "Ginger tea, birch ash, and crisp sleet air.",
                        "taste": "Clean morning air.",
                    },
                    "triggered_memories": ["Standing on Saturday's windy overlook writing 'Still choosing the room' in black ink."],
                    "emotions": {"surface_emotion": "calm luminous focus", "hidden_underlying_emotion": "fierce gladness knowing tonight belongs to them once noon is settled"},
                    "needs": ["Reach Alder Ridge cleanly with Prof. Gert", "Hold her unscripted opening statement sharp for noon"],
                    "intentions": "Drive Prof. Gert up the ridge while Tobias and Nora intercept Margaret Hollis.",
                    "internal_monologue": "Let Lindqvist eat breakfast with Penn and Delaney. He still thinks he is walking into a room of intimidated students.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Seven years of sealed institutional compromise resolved into calm, stubborn clarity.",
                    "whole_life_pressure": "His left knee aches sharply in freezing sleet climbing porch steps.",
                    "sensory_perceptions": {
                        "sight": "Gray 2019 binder tucked dry beneath his tweed arm.",
                        "hearing": "Tobias reading Arthur Caldwell's name inside the breakfast room.",
                        "touch_and_kinesthetics": "Warm steel thermos tucked inside his deep coat pocket.",
                        "smell": "Ginger, old archival glue, and wet pine.",
                        "taste": "Warm spiced tea.",
                    },
                    "triggered_memories": ["Ruth pouring the thermos at six-thirty telling him not to forget his scarf."],
                    "emotions": {"surface_emotion": "dry unhurried steadiness", "hidden_underlying_emotion": "sober pride seeing his fellows move like grown scholars"},
                    "needs": ["Reach the chamber before eleven with his 2019 transcript dry", "Keep his footing on the icy steps"],
                    "intentions": "Ride up the hill with Miriam and wait cleanly for the 11:00 AM procedural floor.",
                    "internal_monologue": "Caldwell eating eggs with Lindqvist at seven-forty. Good. He will have a full stomach when I open page twelve.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp courtroom vigilance heightened by seeing Penn and Lindqvist moving two hours early.",
                    "whole_life_pressure": "His wiper blades are still streaking icy slush across the driver's glass.",
                    "sensory_perceptions": {
                        "sight": "Phone glowing with his North Hall clerk's message about Penn's black sedan.",
                        "hearing": "Nora locking down the 10:15 AM Margaret Hollis handoff.",
                        "touch_and_kinesthetics": "Cold brass house keys pressed into his coat pocket.",
                        "smell": "Wet cedar and coffee.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Checking his Vermont Bar ethics standing on Wednesday night and realizing clean rules beat backroom favors."],
                    "emotions": {"surface_emotion": "crisp tactical alertness", "hidden_underlying_emotion": "intense determination not to let Penn steal a single minute"},
                    "needs": ["Reach Margaret Hollis by 10:15 AM sharp", "Keep Konrad patched onto live audio cleanly"],
                    "intentions": "Drive Nora straight to North Hall and find Margaret Hollis before approaching the clerk's window.",
                    "internal_monologue": "Konrad called the locked clerk window before we even turned the ignition. Serve Margaret Hollis first, then let Penn play radiator repair all morning.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Pure, stripped-down econometric clarity with zero vanity left to bait.",
                    "whole_life_pressure": "Her gloves got soaked scraping ice off Tobias's hatchback.",
                    "sensory_perceptions": {
                        "sight": "Two silver USB drives zipped securely inside her inner coat pocket.",
                        "hearing": "Tobias confirming Lindqvist's early touchdown.",
                        "touch_and_kinesthetics": "Cold damp wool cuff brushing her wrist.",
                        "smell": "Birch smoke and cold rain.",
                        "taste": "Clean black coffee.",
                    },
                    "triggered_memories": ["Listening to Lindqvist lecture her about knowing her denominator on Sunday terrace."],
                    "emotions": {"surface_emotion": "cool dry grit", "hidden_underlying_emotion": "sharp satisfaction preparing to hand Margaret Hollis Lindqvist's own Boston relay IP"},
                    "needs": ["Serve Hollis at 10:15 AM and copy Bern's public docket clerk", "Keep one backup audio line live to Konrad"],
                    "intentions": "Ride up immediately with Tobias and lock the public register before 10:30 AM.",
                    "internal_monologue": "Six-fifty touchdown in Burlington. He really is running out of runway in Switzerland.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Predatory transatlantic focus masking deep urgency over Bern's Monday deposition.",
                    "whole_life_pressure": "Six hours of transatlantic jet lag held at bay with double espresso.",
                    "sensory_perceptions": {
                        "sight": "White linen tablecloth inside Alder Ridge's Trustee Breakfast Room; Dr. Delaney reviewing the AARC witness stipulation.",
                        "hearing": "Walter Penn quietly assuring Arthur Caldwell that Gert will never risk his pension.",
                        "touch_and_kinesthetics": "Crisp wool cuff resting beside his porcelain saucer.",
                        "smell": "Dark espresso and buttered toast.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing the Zurich advisory charter in 2019 believing American campuses never checked foreign relays."],
                    "emotions": {"surface_emotion": "impeccable Swiss polish", "hidden_underlying_emotion": "cold ruthless resolve to bury Miriam's Stowe grant before flying back Sunday"},
                    "needs": ["Lock Dr. Delaney's remote-witness host stipulation before noon", "Keep Arthur Caldwell steady until 11:30 AM"],
                    "intentions": "Finalize Delaney's procedural stipulation over breakfast and confront the fellows in the hallway before eleven.",
                    "internal_monologue": "One stipulation barring uncertified remote audio witnesses, seven Bylaw Fourteen votes by eleven-thirty, and Miriam Hale stands alone at noon.",
                    "offscreen_activity": "Inside Alder Ridge's Trustee Breakfast Room, Martin Lindqvist and Walter Penn reassure Trustee Arthur Caldwell and coach AARC Chair Dr. Arthur Delaney on adding a host-certification bar against remote Swiss audio witnesses.",
                },
            ],
        },
        "screenplay_beat": {"script": s53},
        "player_handoff": {
            "active_dilemma": "Martin Lindqvist landed forty minutes early and is already closeted inside the Trustee Breakfast Room with Walter Penn, Trustee Arthur Caldwell, and AARC Chair Dr. Arthur Delaney while your four allies race up the icy hill.",
            "prompt": "Two hours and forty-seven minutes later at 10:32 AM, listening live from your Route 12 cabin over Nora's quiet open phone line as Tobias and Nora reach the shuttered clerk's window and run straight into Walter Penn and Martin Lindqvist exiting the trustee anteroom, what quiet strategic signal do you leave Tobias and Nora with before the hallway confrontation turns?",
        },
    }
    beats.append((p53, b53))

    # =========================================================================
    # BEAT 54: Sat Oct 24, 2026 - 10:32 AM | Admin Hallway | "The Shuttered Window"
    # FRICTION BEAT: Penn & Lindqvist pull dirty administrative sabotage + 7th vote taunt
    # =========================================================================
    p54 = (
        "Advancing two hours and forty-seven minutes to 10:32 AM while I stay off-campus inside my Route 12 cabin "
        "listening closely on the muted line Nora kept tucked open inside her coat pocket, I hear Tobias's knuckles rap "
        "against the shuttered registrar clerk window exactly as predicted. Seconds before Walter Penn and Martin Lindqvist "
        "step out of the trustee anteroom into the marble hallway, I drop a single silent five-word text to Tobias's watch "
        "reminding him to stay completely off bait and let Nora put the 10:15 AM Margaret Hollis receipt straight into "
        "Lindqvist's face without raising her voice."
    )
    s54 = "\n".join([
        "INT. ADMINISTRATION HALLWAY - MORNING",
        "",
        "A paper sign reading RADIATOR MAINTENANCE UNTIL 11:15 covers the clerk grille. Walter Penn exits the anteroom beside Dr. Martin Lindqvist. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_hallway",
            magnitude=50,
            changes={
                "lighting": "flat_silver_sleet_glare_across_wet_marble",
                "atmosphere": "icy_pre_vote_ambush_at_shuttered_clerks_window",
            },
            cause="Penn shutters the clerk window until 11:15 AM and confronts Tobias and Nora alongside Martin Lindqvist",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "emotional": "glacial_endgame_command -> urbane_predatory_confidence",
                "knowledge_gained": "secured_tentative_seventh_bylaw_14_commitment_over_breakfast",
            },
            cause="Penn believes he blocked the faculty senate filing and secured his seventh Bylaw 14 vote at breakfast",
        ),
        "",
        "WALTER PENN",
        "Morning, Mr. Marsh, Ms. Lindholm. Maintenance locked the clerk's counter until eleven-fifteen, I am afraid. Saves you the walk anyway: seven trustees confirmed Bylaw Fourteen quorum at breakfast, so Dr. Okafor's little IT binder will be moot at eleven-thirty sharp. Tell Professor Gert to spare himself the stairs.",
        "",
        "Martin Lindqvist adjusts one cufflink, smiling coolly down at Nora. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "emotional": "poised_early_morning_lobbying -> sleek_patronizing_contempt",
            },
            cause="Lindqvist tries to rattle Nora face-to-face with Delaney's new remote-audio bar",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Still chasing server headers in the sleet, Ms. Lindholm? Your advisor in New Haven sent his regards, by the way. He mentioned you still have time to salvage a respectable spring placement if you stop carrying Konrad Lindner's water. And do tell Ms. Hale that Dr. Delaney just issued a ten-o'clock procedural order: no remote foreign audio testimony enters AARC's record at noon unless an accredited primary co-funding host certifies the bridge in real time. A pity Basel is six hours away and legally muzzled by Bern.",
        "",
        "Tobias glances at his watch and slips his hands into his pockets. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "emotional": "taut_accelerated_urgency -> cool_unflinching_precision",
                "knowledge_gained": "penn_claims_seven_bylaw_14_votes_and_delaney_requires_primary_host_certification_for_remote_audio",
            },
            cause="Tobias catches Konrad's watch cue, absorbs both traps cleanly, and yields the floor to Nora",
        ),
        "",
        "TOBIAS",
        "Appreciate the courtesy notice on Dr. Delaney's ten-o'clock order, Dr. Lindqvist. Really considerate of you to hand us the exact rule eighty-eight minutes early. And Mr. Penn, I would hold off canceling Professor Gert's morning walk until eleven o'clock sharp. Nora, show counsel our radiator receipt.",
        "",
        "Nora lifts a pink ink-initialed receipt cleanly toward Penn's lapel. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "admin_hallway",
                "emotional": "cool_dry_grit -> razor_sovereign_command",
                "knowledge_gained": "penn_claims_seven_votes_and_delaney_issued_remote_audio_certification_stipulation",
            },
            cause="Nora outmaneuvers Penn's shuttered clerk window and confronts Lindqvist completely free of New Haven leverage",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_conduit_audit_log",
            magnitude=75,
            changes={
                "ownership_possession": "faculty_senate_chair_margaret_hollis_and_bern_public_docket",
                "spatial_location": "faculty_senate_register_and_bern_electronic_docket",
                "functional_or_digital_state": "certified_by_margaret_hollis_at_1015am_and_transmitted_to_dr_lukas_meier_docket",
            },
            cause="Nora bypassed Penn's locked window by serving IT's verified 2:40 AM Boston conduit log directly onto Chair Hollis and Bern at 10:15 AM",
        ),
        "",
        "NORA",
        "We did not bother knocking on your radiator sign, Mr. Penn. Faculty Senate Chair Margaret Hollis stamped campus IT's raw two-forty AM Boston relay headers directly onto the public trustee register at ten-fifteen over her coffee. Every trustee packet on that table already carries your Boston firm's exact IP address, complete with the draft AARC petition transmitted six hours before Bern opened.",
        "Oh, and tell my New Haven advisor I saved him a stamp, Dr. Lindqvist. I copied that same certified two-forty AM relay sheet straight onto Dr. Lukas Meier's public Bern docket ten minutes ago. Enjoy your breakfast majority while it lasts, gentlemen. See you at eleven.",
        "",
        "Penn cuts a sharp look sideways onto Lindqvist as Lindqvist's hand stills on his briefcase latch. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=50,
            changes={
                "emotional": "urbane_predatory_confidence -> taut_blindsided_alarm",
                "knowledge_gained": "margaret_hollis_already_certified_it_conduit_headers_onto_trustee_packets_at_1015am",
            },
            cause="Penn realizes Hollis already placed his Boston conduit headers into the trustees' hands and Bern holds a copy",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "knowledge_gained": "penn_has_seven_bylaw_14_commitments_and_delaney_requires_accredited_primary_host_certification_for_basel_bridge",
            },
            cause="Konrad hears both Penn's seven-vote claim and Delaney's host-certification hurdle over Nora's live phone line",
        ),
        "",
        "WALTER PENN",
        "Stay in the hallway, Martin. Wait inside Dr. Delaney's room until noon. I have a board chair to calm down before eleven o'clock.",
    ])

    b54 = {
        "turn_metadata": {
            "beat_id": 54,
            "scene_title": "The Shuttered Window",
            "location_id": "loc_admin_hallway",
            "in_world_timestamp": "2026-10-24T10:32:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 10:32 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 47 minutes",
            "calendar_check": "Advances monotonically +2h 47m from 2026-10-24T07:45:00Z to 2026-10-24T10:32:00Z; Tobias and Nora already served Margaret Hollis at 10:15 AM before reaching the shuttered clerk window.",
            "why_cut_here": "Cuts on the crisp dual-edge reversal: Nora destroys Penn's clerk-window sabotage and puts Bern's docket right in Lindqvist's face, yet Penn reveals he locked seven Bylaw 14 commitments at breakfast and Lindqvist drops Delaney's 10:00 AM remote-audio certification trap.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Penn and Lindqvist want to intimidate Tobias and Nora and block both the IT filing and Basel's noon audio bridge; Nora and Tobias want the IT conduit headers locked permanently into trustee hands.",
                    "what_if_they_fail": "Bylaw 14 passes 7-2 at 11:30 AM and Basel is barred from speaking at noon.",
                    "why_now": "Fifty-eight minutes until the Bylaw 14 vote and eighty-eight minutes until AARC opens.",
                },
                "value_charge_flip": "hallway_leverage: ambushed_by_shuttered_window -> counterstruck_via_hollis_yet_facing_seven_votes_and_audio_rule",
                "active_opposition_and_clock": "58 minutes until 11:30 AM Bylaw 14 roll call; Penn claims 7 votes; Delaney requires primary co-funding host certification for remote audio.",
                "someone_behaves_badly": "Walter Penn fakes radiator maintenance to lock the registrar window while Martin Lindqvist smoothly name-drops Nora's New Haven advisor to needle her career.",
            },
            "core_problem": "Even after Nora beats Penn's locked window via Chair Margaret Hollis, Penn's breakfast seven-vote lock and Delaney's remote-audio certification stipulation threaten to crush both hearings back-to-back.",
            "pressure_and_dilemma": "Everything before 11:30 AM now depends on Prof. Gert's pension-forfeiting 2019 Caldwell transcript breaking Penn's seventh vote at 11:00 AM, while Helene Keller must prove Basel's primary co-funding host status live at noon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam awaits the 11:00 AM chamber session upstairs beside Prof. Gert while Lindqvist's hallway ambush unfolds below.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Delaney's new 10:00 AM remote-audio stipulation raises the stakes of Miriam's unscripted noon opening even higher.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Exception #2 now sits at 7 claimed breakfast commitments, forcing Okafor's IT conduit proof and Gert's 11:00 AM filing to collide at maximum voltage.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Margaret Hollis stamped IT's 2:40 AM Boston relay headers onto the trustee register at 10:15 AM and Bern's clerk received a copy",
                        "Penn claims seven Bylaw 14 votes and Delaney requires primary co-funding host certification for remote audio",
                    ],
                    "falsely_believes": [
                        "Lindqvist name-dropping her New Haven advisor was merely empty hallway bluffing",
                    ],
                    "hides": [
                        "How cleanly satisfying it felt seeing Lindqvist's hand freeze on his briefcase latch",
                    ],
                    "must_not_know": [
                        "That her New Haven advisor actually sits on the advisory board of a Boston consortium licensing Lindqvist's Page 17 code",
                    ],
                    "nested_tom": [
                        "Nora believes Lindqvist thinks mentioning New Haven will still make her flinch",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Penn locked the clerk window and claims seven Bylaw 14 commitments from breakfast",
                        "Delaney issued a 10:00 AM order requiring an accredited primary co-funding host to certify Basel's audio line",
                    ],
                    "falsely_believes": [
                        "Dr. Keller might struggle to satisfy Delaney's host certification without advance paperwork",
                    ],
                    "hides": [
                        "His sharp relief that Beat 18's Basel-Zurich 2021-2024 co-funding addendum already proves Basel is an accredited primary host",
                    ],
                    "must_not_know": [
                        "Whether Trustee Arthur Caldwell will deny his nephew's 2019 file outright at 11:00 AM",
                    ],
                    "nested_tom": [
                        "Tobias believes Penn thinks the radiator trick kept IT's headers off the trustee packets",
                    ],
                },
                "npc_walter_penn": {
                    "knows": [
                        "Margaret Hollis already stamped IT's 2:40 AM Boston headers onto every trustee packet at 10:15 AM",
                        "Nora copied the same relay headers onto Dr. Lukas Meier's Bern docket",
                    ],
                    "falsely_believes": [
                        "His seven breakfast votes will still hold solid at 11:30 AM because Gert will never forfeit his pension",
                    ],
                    "hides": [
                        "Sudden cold fury realizing Martin Lindqvist's Bern exposure just landed directly on the trustees' breakfast tables",
                    ],
                    "must_not_know": [
                        "That Prof. Gert is already walking down the corridor carrying the unsealed 2019 Caldwell transcript",
                    ],
                    "nested_tom": [
                        "Penn believes Arthur Caldwell thinks his 2019 family favor is buried forever inside the locked vault",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "Nora transmitted the certified 2:40 AM Boston relay headers directly onto Bern's public docket ten minutes ago",
                        "Delaney's 10:00 AM stipulation bars uncertified remote Swiss audio testimony",
                    ],
                    "falsely_believes": [
                        "Basel cannot certify an institutional bridge while under Bern's scrutiny, and retired Dr. Brunner is quietly sitting out the weekend in Zurich",
                    ],
                    "hides": [
                        "A brief icy jolt realizing Bern now has exact American mail-relay proof linking his Boston firm to Penn before Wednesday's ruling",
                    ],
                    "must_not_know": [
                        "That retired Dr. Heinrich Brunner is sitting beside Dr. Helene Keller's Basel microphone ready to go live at noon",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Walter Penn thinks Zurich's Bern problem is safely contained in Europe",
                    ],
                },
            },
            "cause_and_effect": "Konrad anticipated Penn shuttering the clerk's window and pointed Tobias and Nora to Margaret Hollis -> Because of that, Nora beats Penn's radiator sabotage at 10:15 AM and puts Bern's docket in Lindqvist's face, yet Penn reveals seven Bylaw 14 votes and Delaney's remote-audio hurdle, raising the stakes of Prof. Gert's 11:00 AM Caldwell filing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Snaps angrily at Lindqvist over him mentioning her New Haven advisor.",
                    "original_chosen_reaction": "Ignores the career threat completely, holds up Hollis's pink ink carbon slip, and calmly tells Lindqvist she saved her advisor a stamp by copying Bern's docket.",
                    "new_light_reframe": "Proves Nora's sovereign voice is wholly immune to prestige intimidation.",
                    "voice_fingerprint_check": "Dry quantitative bite ('radiator sign', 'exact IP address', 'saved him a stamp').",
                },
                {
                    "character_id": "npc_walter_penn",
                    "obvious_cliche_reaction": "Shouts at Nora for going behind his back to Margaret Hollis.",
                    "original_chosen_reaction": "Stays silent and shoots one cold sideways look straight onto Martin Lindqvist, signaling their alliance just developed a hairline fracture.",
                    "new_light_reframe": "Shows Penn calculating self-preservation the exact second Bern enters the trustees' folders.",
                    "voice_fingerprint_check": "Smooth institutional varnish ('saves you the walk anyway', 'little IT binder').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic satisfaction hearing Nora dismantle Lindqvist cleanly, paired with immediate focus on Delaney's primary-host certification clause.",
                    "whole_life_pressure": "The phone speaker crackles lightly on Route 12's weak cell tower; he keeps the handset flat near the south pane.",
                    "sensory_perceptions": {
                        "sight": "Melting sleet streaking his cabin glass; Beat 18's photocopy of Basel's 2021-2024 co-funding addendum sitting beside his notebook.",
                        "hearing": "Penn naming seven Bylaw 14 votes and Lindqvist reciting Delaney's 10:00 AM remote-audio rule over Nora's coat mic.",
                        "touch_and_kinesthetics": "Cool tabletop under his resting forearm.",
                        "smell": "Birch smoke and cold glass.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Dr. Helene Keller sliding the 2021-2024 Basel-Zurich co-funding addendum across the walnut parlor table in Beat 18."],
                    "emotions": {"surface_emotion": "razor calm", "hidden_underlying_emotion": "fierce quiet admiration hearing Nora stand completely unbent before Lindqvist"},
                    "needs": ["Alert Tobias that Beat 18's Basel co-funding addendum already satisfies Delaney's primary-host clause", "Prepare for Dr. Okafor's 11:00 AM chamber audio bridge"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Complete inner steadiness with zero rival vanity left to exploit.",
                    "whole_life_pressure": "Phone battery in her coat pocket sits at thirty-four percent while keeping Konrad patched in.",
                    "sensory_perceptions": {
                        "sight": "Pink fountain-pen receipt bright against Penn's dark lapel; Lindqvist's fingers pausing on his brass latch.",
                        "hearing": "Lindqvist smoothly dropping her New Haven advisor's name.",
                        "touch_and_kinesthetics": "Crisp carbon paper steady between two dry fingers.",
                        "smell": "Wet marble, wool, and faint cologne.",
                        "taste": "Clean dry satisfaction.",
                    },
                    "triggered_memories": ["Standing on Sunday terrace realizing Lindqvist only respects people who refuse his denominator."],
                    "emotions": {"surface_emotion": "cool cutting poise", "hidden_underlying_emotion": "deep clean relief knowing her New Haven fear no longer owns her"},
                    "needs": ["Warn Miriam and Dr. Keller about Delaney's primary-host clause before 11:00 AM", "Keep her phone charged until the chamber bridge opens"],
                    "intentions": "Head straight upstairs with Tobias to brief Prof. Gert and Miriam before 11:00 AM.",
                    "internal_monologue": "Look at Penn glance sideways at Lindqvist. The minute Bern's name touched those trustee packets, their breakfast truce started cracking.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Trial-lawyer discipline filtering noise instantly into statutory remedies.",
                    "whole_life_pressure": "His left shoe sole took on icy puddle water crossing the quadrangle.",
                    "sensory_perceptions": {
                        "sight": "Konrad's five-word watch text glowing briefly before dimming; Penn's pale flicker of surprise.",
                        "hearing": "Penn claiming seven Bylaw 14 votes.",
                        "touch_and_kinesthetics": "Cold damp sock against his heel.",
                        "smell": "Floor polish and wet wool.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Reading Charter Article VII Section 3 on mandatory trustee recusal past midnight last night."],
                    "emotions": {"surface_emotion": "dry courtroom ease", "hidden_underlying_emotion": "sharp adrenaline realizing Gert's 2019 Caldwell filing is now the whole hinge of Bylaw 14"},
                    "needs": ["Escort Prof. Gert cleanly onto the 11:00 AM procedural floor", "Send Keller Beat 18's co-funding docket reference for Delaney's audio rule"],
                    "intentions": "Meet Prof. Gert outside the ethics chamber doors right before eleven.",
                    "internal_monologue": "Seven breakfast votes, and Arthur Caldwell is number four. Twenty-eight minutes until we hand Margaret Hollis page twelve.",
                },
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional survival instinct snapping instantly onto damage control.",
                    "whole_life_pressure": "His board chair already texted twice asking why Margaret Hollis distributed an unscheduled addendum.",
                    "sensory_perceptions": {
                        "sight": "Margaret Hollis's unmistakable heavy fountain-pen initials on Nora's pink receipt.",
                        "hearing": "Nora naming Bern's federal docket in the open hall.",
                        "touch_and_kinesthetics": "Phone buzzing sharply inside his suit breast pocket.",
                        "smell": "Cold hall stone and Lindqvist's faint Swiss cologne.",
                        "taste": "Sour coffee.",
                    },
                    "triggered_memories": ["Realizing in 2019 that Margaret Hollis never misses a procedural opening once she signs her initials."],
                    "emotions": {"surface_emotion": "clipped polished chill", "hidden_underlying_emotion": "sharp alarm seeing his Boston relay headers reach the trustees before roll call"},
                    "needs": ["Hold all seven Bylaw 14 votes through the next fifty-eight minutes", "Block any surprise filing by Prof. Gert at 11:00 AM"],
                    "intentions": "Return immediately to the trustee anteroom to contain Margaret Hollis's packet distribution before eleven.",
                    "internal_monologue": "Margaret Hollis stamped that header sheet at ten-fifteen. If even two trustees read that IP relay before eleven-thirty, Lindqvist is going to drag my license straight into Bern with him.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Refusal to concede an inch of room status despite cold recognition that Bern's docket just grew teeth.",
                    "whole_life_pressure": "His Zurich counsel left three unread encrypted messages since touchdown.",
                    "sensory_perceptions": {
                        "sight": "Nora Lindholm standing completely unruffled holding a pink carbon slip.",
                        "hearing": "Penn's sudden silence beside him.",
                        "touch_and_kinesthetics": "Cold brass briefcase latch rigid beneath his fingertips.",
                        "smell": "Wet marble and radiator steam.",
                        "taste": "Dry bitter espresso.",
                    },
                    "triggered_memories": ["Approving the 2:40 AM Boston relay Tuesday night assuming Vermont campus IT never archived outbound headers."],
                    "emotions": {"surface_emotion": "arctic composure", "hidden_underlying_emotion": "tight lethal calculation seeing Penn waver for half a second"},
                    "needs": ["Keep Dr. Delaney's noon AARC ruling completely insulated from Penn's trustee fight", "Break Miriam Hale on her own October 15 journal pages at noon"],
                    "intentions": "Walk straight to Dr. Delaney's prep room and leave Walter Penn to hold his own trustees.",
                    "internal_monologue": "So the economist sent my Boston relay straight to Lukas Meier. Fine. Let Penn fight his trustees at eleven-thirty; at twelve o'clock I still have Miriam Hale's own handwriting.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, immovable dignity preparing for the exact eleven o'clock filing.",
                    "whole_life_pressure": "Adjusting his reading glasses dry from sleet outside the second-floor chamber doors.",
                    "sensory_perceptions": {
                        "sight": "The heavy oak doors of the ethics chamber where he chaired for nineteen years.",
                        "hearing": "Trustees murmuring inside as Margaret Hollis lays packets around the table.",
                        "touch_and_kinesthetics": "Thick gray linen binding of his 2019 transcript firm in his palm.",
                        "smell": "Old mahogany and wool.",
                        "taste": "Warm ginger tea.",
                    },
                    "triggered_memories": ["Locking that gray transcript into his home desk drawer seven years ago promising Ruth he would only open it if the hill truly burned."],
                    "emotions": {"surface_emotion": "austere calm", "hidden_underlying_emotion": "deep steady relief that the waiting is finally over"},
                    "needs": ["Enter the chamber cleanly at 11:00 AM with Tobias and Miriam"],
                    "intentions": "Wait outside the chamber doors until Tobias and Nora arrive from downstairs.",
                    "internal_monologue": "Seven years in a drawer. Twenty-six minutes left, Arthur Caldwell.",
                    "offscreen_activity": "Prof. Gert and Miriam wait calmly outside the second-floor ethics chamber doors holding the unsealed 2019 transcript while Margaret Hollis seats the Board of Trustees inside.",
                },
            ],
        },
        "screenplay_beat": {"script": s54},
        "player_handoff": {
            "active_dilemma": "Nora beat Penn's locked clerk window via Chair Margaret Hollis and copied Bern's docket, yet Penn claims seven Bylaw 14 commitments from breakfast and Lindqvist revealed Delaney's 10:00 AM rule requiring an accredited primary co-funding host to certify Basel's audio line.",
            "prompt": "Thirty-two minutes later at 11:04 AM, patched silently onto Dr. Hannah Okafor's open off-campus respondent audio bridge as Trustee Chair Margaret Hollis convenes pre-vote procedural filings inside the packed chamber, how do you support Prof. Gert and Tobias remotely before Arthur Caldwell and Walter Penn move to bury the 2019 transcript?",
        },
    }
    beats.append((p54, b54))

    # =========================================================================
    # BEAT 55: Sat Oct 24, 2026 - 11:04 AM | Ethics Chamber | "Signature Number Four"
    # FRICTION BEAT: Arthur Caldwell & Penn try to silence Gert & strip his pension live
    # =========================================================================
    p55 = (
        "Advancing thirty-two minutes to 11:04 AM as Dr. Hannah Okafor activates the open off-campus respondent audio "
        "line to my Route 12 cabin while Trustee Chair Margaret Hollis convenes pre-vote procedural filings twenty-six "
        "minutes ahead of the Bylaw Fourteen roll call, I remain strictly silent on the muted bridge per my signed "
        "appeal waiver after texting Tobias the exact Beat Eighteen Basel co-funding exhibit citation for noon. "
        "Holding my breath beside the cedar table, I listen over the brass speaker as Prof. Gert steps up to the oak "
        "table carrying his gray 2019 binder and lays his own Emeritus pension supplement squarely onto the line against "
        "Trustee Arthur Caldwell."
    )
    s55 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - LATE MORNING",
        "",
        "Nine trustees line the oak under Chairwoman Margaret Hollis. Prof. Gert lays his gray 2019 transcript beside a signed waiver. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "stark_gray_late_morning_glare_across_full_trustee_table",
                "atmosphere": "explosive_pre_vote_reckoning_over_2019_caldwell_transcript",
            },
            cause="Full Board of Trustees convenes ahead of 11:30 AM Bylaw 14 vote as Gert unseals his 2019 transcript",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_2019_unsealed_transcript",
            magnitude=100,
            changes={
                "ownership_possession": "entered_into_official_trustee_record_before_margaret_hollis",
                "spatial_location": "ethics_chamber_chairwoman_hollis_blotter",
                "functional_or_digital_state": "formally_unsealed_on_record_triggering_gert_pension_forfeiture_and_caldwell_recusal_review",
            },
            cause="Prof. Gert enters his complete 2019 ethics transcript onto the open trustee record alongside his Emeritus supplement waiver",
        ),
        "",
        "PROF. GERT",
        "Madam Chair, before you call Bylaw Fourteen at eleven-thirty, enter two items. First, my signed acknowledgment forfeiting my Emeritus pension supplement effective this hour for breaching my 2019 confidentiality stipulation. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=100,
            changes={
                "location": "ethics_chamber",
                "emotional": "granite_dawn_readiness -> unshakeable_cost_paid_liberation",
                "social_relational": "formally_forfeited_emeritus_pension_supplement_to_unseal_2019_caldwell_file",
            },
            cause="Prof. Gert permanently forfeits his Emeritus pension supplement aloud to place the 2019 transcript into daylight",
        ),
        "Second, the complete unredacted 2019 Ethics Board transcript that Mr. Penn cited Thursday as Exhibit Nine. Turn to page twelve, please. You will find I was never reprimanded for tampering with a panel. I removed Trustee Arthur Caldwell's nephew from an undergraduate research grant after catching him forging eleven human-subjects consent sheets, and I accepted a sealed reprimand so the board could avoid a Boston press scandal.",
        "",
        "Trustee Arthur Caldwell slams his palm onto oak as Penn rises beside him. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_arthur_caldwell",
            magnitude=100,
            changes={
                "location": "ethics_chamber",
                "age": 66,
                "role": "senior_trustee_bylaw_14_signatory_four",
                "emotional": "blindsided_patrician_rage -> cornered_defensive_fury",
                "knowledge_gained": "gert_forfeited_emeritus_pension_to_unseal_2019_nephew_consent_forgery_transcript",
            },
            cause="Prof. Gert publicly exposes Caldwell's nephew's 2019 consent forgery before the full Board of Trustees",
        ),
        "",
        "TRUSTEE ARTHUR CALDWELL",
        "Out of order! Margaret, shut that binder immediately! That settlement is sealed by board covenant, Gert, and if you read one more line I will see every dime of your retirement supplement clawed back before Monday!",
        "",
        "WALTER PENN",
        "Mr. Caldwell is right, Madam Chair. A dismissed faculty chair cannot ambush a trustee roll call with a confidential personnel stipulation simply to delay Bylaw Fourteen!",
        "",
        "TOBIAS",
        "Not to delay it, Madam Chair. To enforce Charter Article Seven, Section Three. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "cool_unflinching_precision -> commanding_parliamentary_strike",
            },
            cause="Tobias invokes Charter Article VII Section 3 mandatory recusal directly against Arthur Caldwell",
        ),
        "Read sentence two of Article Seven: any trustee carrying an undisclosed direct familial ethics sanction within ten years is mandatorily recused from voting on any compliance examiner's mandate or ethics-chair removal. Mr. Penn himself broke confidentiality Thursday by entering that 2019 reprimand as Exhibit Nine. Under your own charter, Signature Number Four is disqualified from casting a ballot at eleven-thirty.",
        "",
        "Margaret Hollis opens page twelve, scans eleven forged lines, and uncaps her pen. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_margaret_hollis",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "age": 64,
                "role": "trustee_and_faculty_senate_chair",
                "emotional": "austere_procedural_gravitas -> icy_unyielding_enforcement",
                "knowledge_gained": "verified_caldwell_nephew_2019_forgery_and_penn_opened_door_via_exhibit_9",
            },
            cause="Margaret Hollis verifies page twelve and enforces Charter Article VII Section 3 recusal",
        ),
        "",
        "CHAIRWOMAN MARGARET HOLLIS",
        "Sit down, Arthur, and lower your voice in my chamber. Professor Gert's pension forfeiture is entered as filed, regretfully and permanently. Yet Walter opened the 2019 door himself Thursday afternoon, and Article Seven leaves zero discretion. Trustee Caldwell is formally recused from Bylaw Fourteen, reducing Mr. Penn's petition from seven votes to six. Now, before eleven-thirty strikes, every remaining trustee will read Ms. Lindholm's certified two-forty AM Boston server headers word for word.",
    ])

    b55 = {
        "turn_metadata": {
            "beat_id": 55,
            "scene_title": "Signature Number Four",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-24T11:04:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 11:04 AM",
        },
        "author_simulation": {
            "time_step_duration": "32 minutes",
            "calendar_check": "Advances monotonically +32m from 2026-10-24T10:32:00Z to 2026-10-24T11:04:00Z; exactly twenty-six minutes before the 11:30 AM Bylaw 14 vote.",
            "why_cut_here": "Cuts at the seismic parliamentary turn: Prof. Gert pays the permanent price of his Emeritus pension supplement aloud, Tobias springs Charter Article VII Section 3 on Penn's own Exhibit Nine waiver, and Margaret Hollis mandatorily recuses Arthur Caldwell right as the remaining trustees open Nora's 2:40 AM Boston conduit headers.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Prof. Gert and Tobias want Caldwell mandatorily recused under Charter Article VII; Caldwell and Penn want the 2019 binder sealed and Gert silenced.",
                    "what_if_they_fail": "Penn enters 11:30 AM holding all seven votes and fires Dr. Okafor immediately.",
                    "why_now": "Twenty-six minutes until Bylaw 14 roll call.",
                },
                "value_charge_flip": "bylaw_14_majority: penn_7_of_7_locked -> caldwell_recused_6_remaining_under_it_header_fire",
                "active_opposition_and_clock": "26 minutes until 11:30 AM Bylaw 14 vote; Penn still holds six remaining signatories unless IT's conduit headers flip swing trustees.",
                "someone_behaves_badly": "Trustee Arthur Caldwell slams the table and threatens to claw back Prof. Gert's retirement supplement in front of the entire board.",
            },
            "core_problem": "Exposing Trustee Caldwell's 2019 corruption saves the seminar's hearing floor only at the real, irreversible cost of Prof. Gert's Emeritus pension supplement.",
            "pressure_and_dilemma": "Even with Caldwell recused (6 of 7 required), Penn can still try to pressure one remaining swing trustee unless Dr. Okafor's verified IT headers break his bloc decisively at 11:30 AM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam watches Prof. Gert sacrifice his pension without blinking, deepening her quiet resolve for noon.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Holds cleanly poised fifty-six minutes before Miriam takes the AARC witness floor.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Caldwell's mandatory recusal rips open Penn's Exception #2 majority just as Margaret Hollis directs every remaining trustee to read Okafor's verified 2:40 AM Boston conduit log.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "His Emeritus pension supplement forfeiture is permanently entered on the record",
                        "Margaret Hollis formally recused Arthur Caldwell under Charter Article VII Section 3",
                    ],
                    "falsely_believes": [
                        "He will likely have zero institutional role left at Alder Ridge after today",
                    ],
                    "hides": [
                        "Immense quiet lightness lifting off his chest after seven years of silence",
                    ],
                    "must_not_know": [
                        "That Margaret Hollis already plans to nominate him for an unsalaried Honorary Senior Fellow seat once Bylaw 14 fails",
                    ],
                    "nested_tom": [
                        "Gert believes Caldwell thought money could buy a New England teacher twice",
                    ],
                },
                "npc_arthur_caldwell": {
                    "knows": [
                        "His nephew's 2019 forged consent sheets are now entered permanently onto the open trustee record",
                        "Margaret Hollis mandatorily recused him from Bylaw 14",
                    ],
                    "falsely_believes": [
                        "Walter Penn can still salvage his seat on the Audit Committee after today",
                    ],
                    "hides": [
                        "Cold mortification seeing eight fellow trustees stare at his hands",
                    ],
                    "must_not_know": [
                        "That his fellow trustees are already privately deciding he must resign from the Audit Committee by next week",
                    ],
                    "nested_tom": [
                        "Caldwell believes Walter Penn knowingly walked him into Exhibit Nine without warning him",
                    ],
                },
                "npc_walter_penn": {
                    "knows": [
                        "Entering Exhibit Nine Thursday opened the legal door to unsealing Gert's 2019 transcript",
                        "Caldwell's recusal drops him from seven votes to six right as trustees read Nora's IT conduit headers",
                    ],
                    "falsely_believes": [
                        "His remaining six signatories will still fear campus litigation enough to vote out Okafor",
                    ],
                    "hides": [
                        "Rising cold panic realizing his own Exhibit Nine blunder just crippled his majority",
                    ],
                    "must_not_know": [
                        "That two of his six remaining signatories are already crossing their names off his petition while reading the 2:40 AM Boston IP relay",
                    ],
                    "nested_tom": [
                        "Penn believes Margaret Hollis is merely following form rather than preparing to refer him to Governance",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Arthur Caldwell is recused and Hollis ordered every trustee to read IT's 2:40 AM Boston relay headers before 11:30 AM",
                        "Konrad texted him Beat 18's Basel co-funding exhibit citation to defeat Delaney's remote-audio bar at noon",
                    ],
                    "falsely_believes": [
                        "Penn might still scrape together a last-second procedural motion to adjourn Bylaw 14",
                    ],
                    "hides": [
                        "Fierce pride watching Prof. Gert stand taller losing a pension than Caldwell ever stood holding one",
                    ],
                    "must_not_know": [
                        "Exactly how many remaining trustees are flipping against Penn right now",
                    ],
                    "nested_tom": [
                        "Tobias believes Dr. Okafor is already uncapping her pen to sign her final report the instant Bylaw 14 dies",
                    ],
                },
            },
            "cause_and_effect": "Walter Penn entered Gert's 2019 reprimand as Exhibit Nine in Beat 47 -> Because of that, Prof. Gert forfeits his Emeritus pension supplement to unseal page twelve publicly, letting Tobias invoke Charter Article VII Section 3 so Chair Margaret Hollis recuses Arthur Caldwell and directs the remaining trustees to inspect IT's 2:40 AM Boston conduit headers.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Wags a finger angrily at Caldwell and delivers a sweeping moral sermon.",
                    "original_chosen_reaction": "Enters his own signed pension-supplement forfeiture first in one calm, matter-of-fact sentence before turning quietly to page twelve.",
                    "new_light_reframe": "Strips Caldwell of his only financial threat before Caldwell even opens his mouth.",
                    "voice_fingerprint_check": "Crisp New England austerity ('effective this hour', 'turn to page twelve, please', 'avoid a Boston press scandal').",
                },
                {
                    "character_id": "npc_margaret_hollis",
                    "obvious_cliche_reaction": "Cheers Gert's bravery and restores his pension on the spot.",
                    "original_chosen_reaction": "Records Gert's pension forfeiture regretfully and permanently without bending the covenant, then enforces Caldwell's mandatory recusal with equal cold precision.",
                    "new_light_reframe": "Honors irreversible institutional costs on both sides of the table like peak HBO drama.",
                    "voice_fingerprint_check": "Exact parliamentary steel ('regretfully and permanently', 'leaves zero discretion', 'lower your voice in my chamber').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep sobering reverence hearing Prof. Gert pay a permanent real-world price with zero theatrics.",
                    "whole_life_pressure": "Cold draft creeping under the Route 12 cabin threshold as he sits motionless beside the brass audio bridge.",
                    "sensory_perceptions": {
                        "sight": "Red mute LED steady on the speakerphone unit; sleet thinning to wet silver outside.",
                        "hearing": "Caldwell's palm slamming oak, Tobias reciting Article Seven, and Hollis recusing Signature Number Four.",
                        "touch_and_kinesthetics": "Both palms flat and still against the scarred pine planks.",
                        "smell": "Birch ash and cool cedar.",
                        "taste": "Dry stillness.",
                    },
                    "triggered_memories": ["First reading Gert's 2019 reprimand on Nora's damp archive printout in Beat 8, never guessing what honorable wound lay inside it."],
                    "emotions": {"surface_emotion": "grave stillness", "hidden_underlying_emotion": "fierce gratitude and sober weight knowing what Gert just traded to keep the room clean"},
                    "needs": ["Listen cleanly through the 11:30 AM roll call without breaching mute", "Stay ready for noon if AARC calls his remote witness line"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Seven years of buried shame dissolved permanently the instant his pension forfeiture hit the record.",
                    "whole_life_pressure": "His left knee throbs from standing straight at the oak table.",
                    "sensory_perceptions": {
                        "sight": "Caldwell's face reddening beside Walter Penn; Hollis writing cleanly in fountain ink.",
                        "hearing": "Hollis recording his pension forfeiture permanently and recusing Caldwell.",
                        "touch_and_kinesthetics": "Empty hands feeling strangely weightless without the gray binder.",
                        "smell": "Old mahogany, ink, and radiator warmth.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Ruth telling him at dawn that a quiet conscience heats the house better than a trustee bonus."],
                    "emotions": {"surface_emotion": "unruffled calm", "hidden_underlying_emotion": "profound clean relief"},
                    "needs": ["Take his seat calmly and watch the 11:30 AM vote unfold"],
                    "intentions": "Step back beside Miriam and let Margaret Hollis finish the roll call.",
                    "internal_monologue": "Paid in full, Ruth. And Arthur Caldwell does not touch Dr. Okafor's gavel.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Razor courtroom clarity clicking every statutory piece into place cleanly.",
                    "whole_life_pressure": "Skipping breakfast left his stomach hollow.",
                    "sensory_perceptions": {
                        "sight": "Two trustees beside Caldwell silently turning straight to Nora's 2:40 AM Boston header page.",
                        "hearing": "Caldwell shouting 'Out of order!' and Hollis shutting him down in six words.",
                        "touch_and_kinesthetics": "Charter binder warm beneath his steady fingertips.",
                        "smell": "Paper and damp wool.",
                        "taste": "Dry focus.",
                    },
                    "triggered_memories": ["His first constitutional law professor saying the sharpest sword in any hearing is the opponent's own exhibit."],
                    "emotions": {"surface_emotion": "crisp authoritative poise", "hidden_underlying_emotion": "fierce quiet triumph watching Penn's own Exhibit Nine shatter Bylaw 14"},
                    "needs": ["Watch the 11:30 AM roll call kill Bylaw 14 cleanly", "Pass Beat 18's Basel co-funding exhibit to Dr. Keller's clerk before noon"],
                    "intentions": "Hold steady through the 11:30 AM roll call and stay ready to back Miriam at noon.",
                    "internal_monologue": "Six votes left and two of them are staring right at Penn's two-forty AM Boston IP relay. Bylaw Fourteen is dead on arrival.",
                },
                {
                    "character_id": "npc_arthur_caldwell",
                    "entity_type": "human",
                    "unconscious_effects": "Decades of unchallenged trustee entitlement colliding head-on with open sunlight.",
                    "whole_life_pressure": "His physician warned him twice this autumn about his blood pressure.",
                    "sensory_perceptions": {
                        "sight": "Margaret Hollis calmly reading eleven forged student consent lines across the oak.",
                        "hearing": "Tobias citing Article Seven Section Three cleanly to the entire board.",
                        "touch_and_kinesthetics": "Sting across his palm where he struck the table.",
                        "smell": "Floor wax and stale breakfast coffee.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": ["Telling Walter Penn in 2019 to bury the file deep so his sister's boy could finish medical school."],
                    "emotions": {"surface_emotion": "indignant fury", "hidden_underlying_emotion": "cold mortifying dread realizing every colleague at this table now knows"},
                    "needs": ["Salvage whatever dignity remains without making another scene"],
                    "intentions": "Push his chair slightly back from the voting table in stony silence.",
                    "internal_monologue": "Walter Penn promised me nobody could open that vault without losing their pension. The old fool actually signed his pension away just to bury me.",
                },
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Cold institutional calculus realizing his Bylaw 14 vote is slipping away in real time.",
                    "whole_life_pressure": "Needs to protect his own bar standing before Dr. Okafor enters her final report.",
                    "sensory_perceptions": {
                        "sight": "Trustees five and six leaning together over Nora's certified 2:40 AM Boston relay page.",
                        "hearing": "Hollis directing the board to read the IT conduit headers before 11:30 AM.",
                        "touch_and_kinesthetics": "Gold pen clipped cool inside his breast pocket.",
                        "smell": "Dry paper and radiator heat.",
                        "taste": "Ashy coffee.",
                    },
                    "triggered_memories": ["Drafting Exhibit Nine Thursday afternoon feeling certain Prof. Gert would blink before forfeiting his retirement."],
                    "emotions": {"surface_emotion": "rigid composure", "hidden_underlying_emotion": "icy dread realizing Dr. Okafor is about to refer him to the Governance Committee"},
                    "needs": ["Hold at least five votes to blunt Okafor's governance referral"],
                    "intentions": "Argue procedural privilege quietly when roll call opens at 11:30 AM.",
                    "internal_monologue": "Gert actually threw away his Emeritus supplement. And now they are reading my two-forty AM Boston headers right before roll call.",
                },
                {
                    "character_id": "npc_margaret_hollis",
                    "entity_type": "human",
                    "unconscious_effects": "Unbending civic duty forged across thirty years of New England faculty governance.",
                    "whole_life_pressure": "Has an afternoon train to Boston to meet her granddaughter if this hearing closes cleanly.",
                    "sensory_perceptions": {
                        "sight": "Eleven unmistakably identical forged signatures on page twelve of Gert's binder.",
                        "hearing": "Caldwell losing his temper across the oak.",
                        "touch_and_kinesthetics": "Heavy fountain pen steady in her right hand.",
                        "smell": "Old binder linen and coffee.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Standing beside Prof. Gert in 2012 defending Alder Ridge's founding charter from a real-estate donor."],
                    "emotions": {"surface_emotion": "glacial parliamentary authority", "hidden_underlying_emotion": "deep quiet grief over Gert's forfeited pension paired with fierce respect for his nerve"},
                    "needs": ["Keep Bylaw 14 strictly lawful and clean", "Let Dr. Okafor enter her final compliance report without obstruction"],
                    "intentions": "Give every remaining trustee twenty-five minutes to inspect IT's headers before calling the 11:30 AM roll.",
                    "internal_monologue": "Walter Penn walked into his own trap by citing 2019. Now let the whole board look at his two-forty AM Boston email before we call roll at eleven-thirty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "The Unredacted Methodology Rule humming calmly at full precision as she waits to enter her signed final report.",
                    "whole_life_pressure": "Already checked out of the Montpelier Inn with her leather carry-on stowed neatly in the cloakroom.",
                    "sensory_perceptions": {
                        "sight": "Her signed forty-page Final Compliance Report resting flat inside her navy binder beside the chamber clock.",
                        "hearing": "Hollis calling Caldwell's recusal cleanly across the room.",
                        "touch_and_kinesthetics": "Cool brass fountain pen poised cleanly beside her blotter.",
                        "smell": "Fresh ink and cedar paneling.",
                        "taste": "Plain mineral water.",
                    },
                    "triggered_memories": ["Konrad telling her Thursday morning not to rubber-stamp Zurich's retaliation."],
                    "emotions": {"surface_emotion": "impartial steel", "hidden_underlying_emotion": "quiet fierce satisfaction preparing to sign her report aloud once Bylaw 14 fails"},
                    "needs": ["Wait cleanly for the 11:30 AM Bylaw 14 verdict before reading her final compliance rulings aloud"],
                    "intentions": "Deliver every single unsparing ruling across Penn, Section 9, Gert, Konrad, Tobias, and Nora at 11:32 AM.",
                    "internal_monologue": "Caldwell is out and the remaining trustees are reading my IT relay headers. Twenty-six minutes, Walter, and then my signature closes this ledger.",
                    "offscreen_activity": "Seated silently at the examiner's side desk inside the chamber, Dr. Hannah Okafor rests her fountain pen atop her finalized forty-page Compliance Report awaiting the 11:30 AM roll call.",
                },
            ],
        },
        "screenplay_beat": {"script": s55},
        "player_handoff": {
            "active_dilemma": "Prof. Gert permanently forfeited his Emeritus pension supplement to unseal 2019, recusing Trustee Arthur Caldwell and cutting Walter Penn from seven votes to six right as the remaining trustees read Nora's verified 2:40 AM Boston conduit log.",
            "prompt": "Twenty-eight minutes later at 11:32 AM, staying strictly silent on the off-campus audio bridge as Margaret Hollis announces the Bylaw 14 roll-call tally and Dr. Hannah Okafor uncaps her pen to sign her Final Compliance Report aloud on the record, how do you take the irreversible institutional verdict before noon strikes?",
        },
    }
    beats.append((p55, b55))

    # =========================================================================
    # BEAT 56: Sat Oct 24, 2026 - 11:32 AM | Ethics Chamber | "The Seven-Vote Floor"
    # PLOT VERDICT #1 (Bylaw 14 fails 4-5; Section 9 terminated; permanent costs locked)
    # TRIGGER EXPIRY #1: trg_open_charter_mirror expires explicitly aloud!
    # =========================================================================
    p56 = (
        "Advancing twenty-eight minutes to 11:32 AM inside my quiet Route 12 cabin, I keep both hands still beside the "
        "muted speakerphone without a flicker of triumph as Chairwoman Margaret Hollis announces the Bylaw Fourteen "
        "roll-call tally and Dr. Hannah Okafor uncaps her pen to read and sign her Final Compliance Report aloud onto "
        "the permanent university record. Listening without flinching as Dr. Okafor terminates Section Nine receivership "
        "while permanently upholding both my own campus exile and Prof. Gert's forfeited pension supplement, I stay poised "
        "for whatever immediate strike Dr. Arthur Delaney and Martin Lindqvist launch the instant the trustee gavel falls."
    )
    s56 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - LATE MORNING",
        "",
        "Margaret Hollis counts the hands and raps oak once. Two trustees beside Penn turn their ballots face-down. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "cool_clear_pre_noon_daylight_across_oak_table",
                "atmosphere": "decisive_bylaw_14_defeat_and_formal_section_9_termination",
            },
            cause="Bylaw 14 fails 4 to 5 and Dr. Okafor enters her signed Final Compliance Report",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bylaw_14_petition",
            magnitude=100,
            changes={
                "ownership_possession": "clerk_archived_defeated_4_to_5",
                "spatial_location": "ethics_chamber_chairwoman_hollis_blotter",
                "functional_or_digital_state": "defeated_on_roll_call_4_to_5_with_caldwell_recused_dr_okafor_mandate_preserved",
            },
            cause="Caldwell's recusal plus IT's 2:40 AM Boston conduit log defeat Bylaw 14 decisively 4 to 5",
        ),
        "",
        "CHAIRWOMAN MARGARET HOLLIS",
        "Four in favor, five opposed, one recused. Bylaw Fourteen fails for lack of two-thirds majority. Dr. Hannah Okafor's independent examiner mandate stands in full. Enter your final report onto the record, Doctor.",
        "",
        "Dr. Okafor signs the final page in black ink and addresses the tape. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_okafor_final_report",
            magnitude=100,
            changes={
                "ownership_possession": "npc_hannah_okafor_signed_and_entered_on_permanent_record",
                "spatial_location": "ethics_chamber_dr_okafor_blotter",
                "functional_or_digital_state": "terminates_section_9_receivership_refers_penn_to_governance_upholds_konrad_permanent_ban_and_clears_tobias_bar",
            },
            cause="Dr. Okafor signs and delivers her Final Compliance Report aloud on the permanent record",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_charter_mirror",
            trigger_id="trg_open_charter_mirror",
            targets=["npc_hannah_okafor"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "dissolved_cleanly_upon_signing_final_compliance_report_aloud_on_record",
            },
            cause="Dr. Okafor fulfills Hard Invariant #2 verbatim by signing and reading her final compliance report aloud on the record",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_hannah_okafor",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "icy_unsparing_judgment -> austere_completed_finality",
            },
            cause="Dr. Okafor closes her impartial mandate cleanly after surviving Bylaw 14",
        ),
        "",
        "DR. HANNAH OKAFOR",
        "Signed and entered at eleven-thirty-two AM, closing my examiner ledger permanently. Four rulings stand with equal weight. First, because campus IT verified University Counsel Walter Penn solicited an off-campus witness file and draft AARC petition from Martin Lindqvist's Boston firm six hours before Bern ruled, Emergency Charter Section Nine receivership is terminated effective immediately. The Alder Ridge Seminar charter remains independent, and Mr. Penn is formally referred to the Board Governance Committee and removed from all seminar oversight.",
        "Second, Mr. Tobias Marsh is cleared of every compliance allegation with an attested letter straight to Vermont Bar Ethics Counsel; Ms. Nora Lindholm's stairwell reprimand is noted and closed. Third, no clean verdict erases genuine costs: Mr. Konrad Lindner's permanent campus ban and signed appeal waiver remain final and irreversible alongside his two-year Swiss censure, and Professor Gert's Emeritus pension supplement remains forfeited under his 2019 covenant, though Chairwoman Hollis has placed his name for an unsalaried Honorary Senior Fellow seat.",
        "",
        "Penn snaps his folio shut. By the north wall, AARC Chair Dr. Arthur Delaney rises beside Lindqvist. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=100,
            changes={
                "emotional": "rigid_composure -> glacial_career_ruin",
                "social_relational": "stripped_of_seminar_oversight_and_referred_to_board_governance_committee",
            },
            cause="Bylaw 14 fails 4-5 and Dr. Okafor refers Penn to the Board Governance Committee over the 2:40 AM Boston relay",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_arthur_delaney",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "age": 61,
                "role": "aarc_panel_chair",
                "emotional": "clipped_bureaucratic_defiance -> rigid_jurisdictional_resolve",
            },
            cause="Dr. Delaney separates AARC's noon Stowe revocation hearing from the trustees' Section 9 verdict",
        ),
        "",
        "DR. ARTHUR DELANEY",
        "Well argued on campus governance, Dr. Okafor. Yet university trustees do not govern the American Anthropological Review Committee. Your own report just affirmed Mr. Lindner's two-year Swiss conditioning censure and Ms. Hale's unredacted October fifteenth notes. We recess twenty-eight minutes. At twelve o'clock sharp, AARC calls Dr. Martin Lindqvist as our sworn in-person lead witness on revoking Ms. Hale's Stowe grant.",
        "",
        "MIRIAM",
        "Keep the twelve o'clock gavel right where it sits, Dr. Delaney. And make sure your conference speaker is plugged in, because at noon Dr. Lindqvist is not the only European scholar speaking on this floor. Twenty-eight minutes suits me fine.",
    ])

    b56 = {
        "turn_metadata": {
            "beat_id": 56,
            "scene_title": "The Seven-Vote Floor",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-24T11:32:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 11:32 AM",
        },
        "author_simulation": {
            "time_step_duration": "28 minutes",
            "calendar_check": "Advances monotonically +28m from 2026-10-24T11:04:00Z to 2026-10-24T11:32:00Z; Bylaw 14 vote finishes cleanly twenty-eight minutes before AARC noon.",
            "why_cut_here": "Cuts on a twin Season 1 Finale milestone: Bylaw 14 fails 4-5, Dr. Okafor terminates Section 9 receivership while honoring every permanent cost (Konrad's ban, Gert's pension) and explicitly expiring trg_open_charter_mirror aloud, right as Dr. Arthur Delaney pivots immediately to Martin Lindqvist's noon AARC assault on Miriam's Stowe grant.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Okafor wants her unsparing final compliance verdict entered cleanly on the record; Dr. Delaney and Lindqvist want to insulate AARC's noon revocation vote from the trustees' verdict.",
                    "what_if_they_fail": "Miriam's Stowe grant could still be destroyed at noon even though the seminar charter just survived.",
                    "why_now": "Bylaw 14 just died 4-5, leaving twenty-eight minutes until AARC opens at noon.",
                },
                "value_charge_flip": "alder_ridge_charter: existential_receivership -> permanently_saved_while_miriam_stowe_grant_stands_exposed",
                "active_opposition_and_clock": "28 minutes until 12:00 PM AARC hearing with Martin Lindqvist as sworn lead witness.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Winning the university trustee battle saves Alder Ridge's charter and breaks Walter Penn, yet leaves Konrad permanently exiled, Gert permanently stripped of his pension supplement, and Miriam twenty-eight minutes from facing Lindqvist in person.",
            "pressure_and_dilemma": "Miriam must walk into AARC noon completely unshielded by campus trustees, counting solely on her own unscripted Beat 1 ten-percent opening and Basel's live host certification.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "expired_explicitly",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "EXPLICITLY EXPIRED ALOUD: Dr. Okafor defeats Exception #2 (4-5 roll call), upholds Hard Invariant #1 by penalizing Konrad's permanent ban and Penn's collusion equally, and fulfills Hard Invariant #2 by signing and reading her Final Compliance Report aloud on the record.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Hums steady twenty-eight minutes before Miriam faces Lindqvist across the AARC floor.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Now the sole active institutional crucible heading into Saturday noon as Dr. Delaney cites Konrad's Bern censure and Miriam's October 15 journal notes directly.",
                },
            ],
            "who_knows_what": {
                "npc_hannah_okafor": {
                    "knows": [
                        "Bylaw 14 failed 4-5 with Caldwell recused",
                        "Section 9 receivership is permanently terminated and Walter Penn is referred to Governance",
                        "Her impartial mandate is formally completed on the record",
                    ],
                    "falsely_believes": [
                        "Her remaining role at noon is merely that of a quiet observer",
                    ],
                    "hides": [
                        "Deep rare satisfaction leaving an institution cleaner than she found it",
                    ],
                    "must_not_know": [
                        "That Dr. Brunner is about to reveal Lindqvist's American commercial Page 17 derivatives live at noon",
                    ],
                    "nested_tom": [
                        "Okafor believes Walter Penn knows his tenure as university counsel ended five minutes ago",
                    ],
                },
                "npc_walter_penn": {
                    "knows": [
                        "Bylaw 14 failed 4-5 and Okafor formally referred him to the Board Governance Committee",
                        "His oversight over Alder Ridge is permanently revoked",
                    ],
                    "falsely_believes": [
                        "He can negotiate a quiet severance before the Governance Committee votes next week",
                    ],
                    "hides": [
                        "Cold bitterness realizing Martin Lindqvist's 2:40 AM Boston email just cost him a twenty-year career",
                    ],
                    "must_not_know": [
                        "That Margaret Hollis already intends to accept his early-retirement resignation by Tuesday afternoon",
                    ],
                    "nested_tom": [
                        "Penn believes Arthur Caldwell blames him entirely for unsealing 2019",
                    ],
                },
                "npc_arthur_delaney": {
                    "knows": [
                        "Dr. Okafor's signed report formally affirmed Konrad's two-year Swiss censure and Miriam's October 15 notes",
                        "Martin Lindqvist is sworn and ready to testify in person at noon",
                    ],
                    "falsely_believes": [
                        "No Swiss signatory can satisfy his 10:00 AM primary-host certification rule on live audio",
                    ],
                    "hides": [
                        "Mild irritation at Miriam's serene confidence about plugging in the conference speaker",
                    ],
                    "must_not_know": [
                        "That Beat 18's Basel co-funding addendum proves Basel is an accredited primary co-funding host and Dr. Heinrich Brunner is sitting beside Dr. Keller right now",
                    ],
                    "nested_tom": [
                        "Delaney believes Miriam thinks Dr. Okafor's trustee victory binds AARC",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Alder Ridge's charter is saved, Tobias's bar clearance is safe, and Konrad's campus ban plus Gert's pension loss are permanently locked",
                        "Dr. Delaney is calling Martin Lindqvist in person at noon",
                    ],
                    "falsely_believes": [
                        "Lindqvist will focus mainly on Zurich's 2024 logs rather than weaponizing her Beat 1 coffee pages on the overhead screen",
                    ],
                    "hides": [
                        "Sharp quiet sorrow hearing Konrad's permanent campus ban read aloud even though she knew it was coming",
                    ],
                    "must_not_know": [
                        "That Lindqvist intends to project her October 15 handwriting onto the chamber wall in thirty minutes",
                    ],
                    "nested_tom": [
                        "Miriam believes Lindqvist thinks Basel is still blocked by Delaney's ten-o'clock stipulation",
                    ],
                },
            },
            "cause_and_effect": "Caldwell's recusal and IT's 2:40 AM Boston conduit log collapse Penn's Bylaw 14 bloc 4-5 -> Because of that, Dr. Okafor terminates Section 9 receivership, refers Penn to Governance, locks Konrad's permanent ban and Gert's pension loss, and expires trg_open_charter_mirror aloud, pivoting straight into Dr. Delaney and Lindqvist's noon AARC reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_okafor",
                    "obvious_cliche_reaction": "Overturns Konrad's suspension as a reward for exposing Penn.",
                    "original_chosen_reaction": "Terminates Section 9 and refers Penn to Governance while explicitly confirming Konrad's permanent campus ban and Gert's forfeited pension in the exact same breath.",
                    "new_light_reframe": "Locks Season 1's prestige moral realism: real victories never magically erase real costs.",
                    "voice_fingerprint_check": "Unsparing auditor balance ('closing my examiner ledger permanently', 'no clean verdict erases genuine costs').",
                },
                {
                    "character_id": "npc_arthur_delaney",
                    "obvious_cliche_reaction": "Immediately caves to Dr. Okafor's authority and drops the AARC inquiry.",
                    "original_chosen_reaction": "Uses Okafor's own affirmation of Konrad's Swiss censure and Miriam's October 15 notes to keep the noon AARC knife pointed straight at Miriam's Stowe grant.",
                    "new_light_reframe": "Maintains relentless Season Finale tension into the noon showdown.",
                    "voice_fingerprint_check": "Territorial committee stiffness ('do not govern', 'twenty-eight minutes', 'sworn in-person lead witness').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, unresentful peace hearing his own permanent campus ban entered alongside Alder Ridge's survival.",
                    "whole_life_pressure": "Twenty-eight minutes until AARC opens; he pours one small cup of cold water beside the silent bridge.",
                    "sensory_perceptions": {
                        "sight": "Bright break of pale noon sun edging above the snowy ridge outside his cabin pane.",
                        "hearing": "Margaret Hollis rapping oak; Dr. Okafor closing her ledger; Delaney calling Lindqvist for noon.",
                        "touch_and_kinesthetics": "Cool glass steady in his palm.",
                        "smell": "Cedar planks and faint woodsmoke.",
                        "taste": "Clean cold water.",
                    },
                    "triggered_memories": ["Signing his irrevocable waiver on this exact pine board last night knowing Alder Ridge had to stand without him."],
                    "emotions": {"surface_emotion": "austere steady calm", "hidden_underlying_emotion": "fierce protective pride hearing Miriam challenge Delaney cleanly to plug in the speaker"},
                    "needs": ["Hold strict silence during Miriam's noon opening so Exception #1 never flickers", "Stand ready if AARC calls his remote witness line"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet completion as The Unredacted Methodology Rule dissolves cleanly on the signed page.",
                    "whole_life_pressure": "Her Boston Amtrak connection leaves at 4:40 PM from Montpelier Junction.",
                    "sensory_perceptions": {
                        "sight": "Fresh black ink drying cleanly on line forty of her report; Penn snapping his folio shut.",
                        "hearing": "Delaney announcing the twenty-eight-minute AARC recess.",
                        "touch_and_kinesthetics": "Heavy navy binder closing cleanly beneath her fingers.",
                        "smell": "Ink, oak wax, and crisp wool.",
                        "taste": "Clean mineral water.",
                    },
                    "triggered_memories": ["Twenty years ago signing her very first independent accreditation audit and swearing never to bend either way."],
                    "emotions": {"surface_emotion": "austere impartiality", "hidden_underlying_emotion": "quiet rare admiration for Gert, Tobias, Nora, and Miriam"},
                    "needs": ["Hand certified report copies to Margaret Hollis and Tobias", "Remain seated quietly through noon's AARC session as record custodian"],
                    "intentions": "Take a quiet seat beside the conference console during the recess.",
                    "internal_monologue": "Signed, sealed, and balanced on both sides. Now let us see what Arthur Delaney does when Basel actually answers that speaker.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Ten-Percent Witness Standard burns crystal-clear as she squares up directly against Delaney and Lindqvist.",
                    "whole_life_pressure": "Has not eaten since toast at six-thirty; Tobias slips a dry oat biscuit beside her elbow.",
                    "sensory_perceptions": {
                        "sight": "Prof. Gert nodding once toward her with quiet steady pride; Lindqvist gathering his leather folder across the aisle.",
                        "hearing": "Dr. Okafor confirming Konrad's campus ban permanently.",
                        "touch_and_kinesthetics": "Smooth brass clasp of her field journal warm under her thumb.",
                        "smell": "Old oak and faint winter light.",
                        "taste": "Dry calm.",
                    },
                    "triggered_memories": ["Konrad telling her in the parlor Thursday that her unredacted pages mattered more than his title."],
                    "emotions": {"surface_emotion": "fearless composure", "hidden_underlying_emotion": "deep electric readiness to face Lindqvist eye-to-eye in twenty-eight minutes"},
                    "needs": ["Verify Dr. Keller and Dr. Brunner are queued on the 6:00 PM Swiss dial-in with Beat 18's co-funding docket", "Take the AARC floor clean at noon"],
                    "intentions": "Step into the alcove with Tobias and Nora for ten minutes to confirm Basel's bridge code, then claim the noon floor.",
                    "internal_monologue": "The seminar is saved, Tobias is clear, and Walter Penn is finished. Twenty-eight minutes left, Martin Lindqvist. Just you, me, and the open floor.",
                },
                {
                    "character_id": "npc_arthur_delaney",
                    "entity_type": "human",
                    "unconscious_effects": "Rigid professional pride refusing to let a campus trustee vote eclipse AARC's national committee authority.",
                    "whole_life_pressure": "His flight back to Washington leaves Burlington at 6:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Miriam Hale's calm unblinking stare across the aisle; Okafor's signed report naming Konrad's Swiss censure.",
                        "hearing": "Miriam telling him to keep the conference speaker plugged in.",
                        "touch_and_kinesthetics": "Brass committee gavel cold in his palm.",
                        "smell": "Radiator warmth and fresh toner.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Chairing a contentious 2021 ethics revocation where a junior fellow collapsed once her field notes went on screen."],
                    "emotions": {"surface_emotion": "clipped committee authority", "hidden_underlying_emotion": "brief sharp flicker of caution hearing Miriam mention another European scholar"},
                    "needs": ["Keep AARC strictly focused on methodological contamination at noon", "Enforce his ten-o'clock remote-host certification rule tightly"],
                    "intentions": "Meet Lindqvist briefly in the side corridor to review the overhead slides before noon.",
                    "internal_monologue": "Another European scholar on that speaker? Fine. Unless an accredited primary co-funding host certifies that line live, nobody speaks from Switzerland today.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Austere Swiss precision honed to maximum edge twenty-eight minutes before 6:00 PM Basel time.",
                    "whole_life_pressure": "Rain pattering steadily against her tall Basel study windows while retired Dr. Heinrich Brunner adjusts his microphone beside her desk.",
                    "sensory_perceptions": {
                        "sight": "Tobias's freshly texted copy of Beat 18's 2021-2024 Basel-Zurich primary co-funding addendum glowing cleanly on her tablet beside Dr. Brunner's worn eyeglasses.",
                        "hearing": "Dr. Brunner clearing his throat calmly over a cup of linden tea.",
                        "touch_and_kinesthetics": "Crisp foundation seal embossed beneath her fingertips.",
                        "smell": "Linden tea and old library leather.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Signing Basel's co-funding charter with Brunner in 2021 before Lindqvist ever touched page seventeen."],
                    "emotions": {"surface_emotion": "patrician composure", "hidden_underlying_emotion": "cold fierce satisfaction holding the exact primary-host document that shatters Delaney's ten-o'clock bar"},
                    "needs": ["Hold silent on the muted bridge until Miriam delivers her unscripted Beat 1 ten-percent opening", "Certify Basel's host status and hand the microphone to Dr. Brunner"],
                    "intentions": "Dial into the AARC conference bridge at 5:58 PM Swiss beside Dr. Heinrich Brunner.",
                    "internal_monologue": "An accredited primary co-funding host. Thank you, Martin, for handing us the exact clause we co-signed in 2021. Twenty-eight minutes, Heinrich.",
                    "offscreen_activity": "In Basel at 5:32 PM Swiss time, Dr. Helene Keller receives Tobias's copy of Beat 18's co-funding addendum and cues retired Dr. Heinrich Brunner beside her conference microphone ahead of the noon Vermont bridge.",
                },
            ],
        },
        "screenplay_beat": {"script": s56},
        "player_handoff": {
            "active_dilemma": "Bylaw 14 failed 4-5, Section 9 receivership is permanently terminated, Walter Penn is referred to Governance, and Dr. Okafor explicitly expired trg_open_charter_mirror while upholding your permanent campus ban and Prof. Gert's forfeited pension. Yet Dr. Arthur Delaney just called Martin Lindqvist as AARC's sworn in-person lead witness at noon.",
            "prompt": "Thirty minutes later at 12:02 PM, listening strictly off-campus on the muted AARC audio bridge as Dr. Delaney swears in Martin Lindqvist and projects Miriam's Beat 1 October 15 journal pages across the chamber wall to destroy her Stowe grant, how do you hold the line without crossing a single inch onto Miriam's sovereign floor?",
        },
    }
    beats.append((p56, b56))

    return beats


def build_beats_57_to_60() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 57-60."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 57: Sat Oct 24, 2026 - 12:02 PM | Ethics Chamber | "The Twelve-O'Clock Witness"
    # FRICTION BEAT: Lindqvist projects Beat 1's Montpelier coffee pages to humiliate Miriam
    # =========================================================================
    p57 = (
        "Advancing thirty minutes to 12:02 PM as the AARC hearing convenes inside the second-floor chamber and "
        "my Route 12 speakerphone switches onto Dr. Arthur Delaney's live open-hearing monitor, I keep my microphone "
        "strictly muted and my hands folded flat on the pine planks so not a single syllable crosses Exception One of "
        "Miriam's witness standard. Even as Martin Lindqvist steps to the lectern in person and projects Miriam's "
        "unredacted October fifteenth journal pages across the white plaster wall to paint her Stowe fieldwork as "
        "contaminated by my dark Sumatran parlor trick, I refuse to interrupt, steer, or rescue her by even half a breath."
    )
    s57 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - NOON",
        "",
        "Noon bells fade outside. An overhead beam throws Miriam's handwritten October fifteenth journal pages across the plaster wall beside Martin Lindqvist at the oak lectern. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "dimmed_blinds_with_sharp_overhead_projector_glare_on_plaster_wall",
                "atmosphere": "brutal_noon_aarc_inquisition_with_lindqvist_in_person",
            },
            cause="AARC Chair Dr. Arthur Delaney convenes the noon Stowe revocation hearing with Martin Lindqvist testifying live",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "arctic_composure -> surgical_predatory_command",
            },
            cause="Lindqvist takes the sworn lectern and projects Beat 1's dark Sumatran journal entries onto the chamber wall",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Look closely at line nine of Ms. Hale's own handwriting, Dr. Delaney. October fifteenth, seven-thirty PM: 'Coarse-grind dark Sumatran from behind the Montpelier hardware store, poured beside my notebook before I spoke a word.' Three days later she was spending nights inside the attic with a Zurich analyst who now carries a two-year Swiss federal censure for unauthorized conditioning protocols.",
        "I am not questioning Ms. Hale's charm or courage, committee members. I am questioning her empirical instrument. If an anthropologist failed to spot a textbook priming trigger staged six inches from her own teacup in week one, how can AARC certify her Stowe cooperative interviews as uncontaminated observational data? Revocation is not punishment here. It is basic methodological hygiene.",
        "",
        "Tobias shifts sharply beside Nora as Dr. Arthur Delaney taps his brass gavel once against the blotter. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_arthur_delaney",
            magnitude=50,
            changes={
                "emotional": "rigid_jurisdictional_resolve -> cold_procedural_momentum",
            },
            cause="Delaney treats Lindqvist's Beat 1 journal projection as prima facie contamination evidence",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_ten_percent_witness_rule",
            trigger_id="trg_ten_percent_witness_rule",
            targets=["npc_miriam"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "peak_noon_crucible_facing_lindqvist_face_to_face",
            },
            cause="Lindqvist projects Beat 1's unredacted coffee pages publicly, pressing Miriam directly into her sovereign opening statement",
        ),
        "",
        "DR. ARTHUR DELANEY",
        "Thank you, Dr. Lindqvist. The record notes that Mr. Lindner's remote respondent line remains strictly muted by his own signed waiver. Before Ms. Hale takes the chair, let me repeat my ten-o'clock procedural bar cleanly: our committee console shows an inbound Swiss conference dial-in holding on Line Two, yet under AARC rules no unverified foreign voice joins this tape unless Ms. Hale first lays her primary methodological rebuttal on the record and an accredited primary co-funding host certifies that line live.",
        "",
        "NORA",
        "Dr. Delaney, quick point of order before you close Line Two: Dr. Lindqvist just lectured this room about methodological hygiene while omitting that Bern opened a federal tampering inquiry against his office Wednesday for deleting page seventeen of the exact 2024 dataset he is citing.",
        "",
        "DR. MARTIN LINDQVIST",
        "Charming footnote from a reprimanded graduate student, Ms. Lindholm, yet Bern's procedural dispute does not erase one line of Ms. Hale's October fifteenth handwriting up on that wall. Come take the witness chair, Ms. Hale. Tell this committee in your own words how you kept a censured Zurich engineer out of your fieldwork.",
        "",
        "Miriam rises smoothly with her clasped leather journal in one hand, stepping directly into the projector's pale glare across from Lindqvist without glancing once at the speakerphone. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "ethics_chamber_witness_chair",
                "emotional": "luminous_sovereign_readiness -> razor_incandescent_command",
            },
            cause="Miriam steps unassisted into the projector beam directly across from Martin Lindqvist",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "converged_sharply_on_dismantling_lindqvist_premise_in_open_daylight",
            },
            cause="Seeing her Beat 1 handwriting weaponized on the wall locks Miriam's analytical clarity into full convergence",
        ),
    ])

    b57 = {
        "turn_metadata": {
            "beat_id": 57,
            "scene_title": "The Twelve-O'Clock Witness",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-24T12:02:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 12:02 PM",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from 2026-10-24T11:32:00Z to 2026-10-24T12:02:00Z; Saturday noon AARC hearing live.",
            "why_cut_here": "Cuts at the exact breathless threshold as Martin Lindqvist weaponizes Beat 1's Montpelier dark Sumatran coffee notes on the wall, dismisses Nora with silk venom, and challenges Miriam to take the witness chair alone while Swiss Line Two waits silently on hold.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Lindqvist wants AARC to revoke Miriam's Stowe grant by framing her Beat 1 coffee encounter as proof of empirical gullibility; Miriam wants the open floor to speak unscripted and unlock Line Two.",
                    "what_if_they_fail": "Miriam's doctorate and Stowe grant are revoked on national record while Line Two stays permanently locked.",
                    "why_now": "The overhead projector just threw Miriam's own October 15 words across the wall and Line Two is holding.",
                },
                "value_charge_flip": "aarc_floor_control: poised_anticipation -> seared_by_lindqvist_beat_1_projection",
                "active_opposition_and_clock": "Line Two holding in Basel; Delaney poised to bar remote audio unless Miriam clears the methodological bar first.",
                "someone_behaves_badly": "Martin Lindqvist smears Miriam's private nights and dismisses Nora publicly as a 'reprimanded graduate student' while projecting Beat 1's coffee entry across the wall.",
            },
            "core_problem": "Konrad's own Beat 1 parlor trick is now projected six feet tall across the AARC hearing wall to destroy the woman he loves, and Konrad cannot speak a single syllable to defend her.",
            "pressure_and_dilemma": "Miriam cannot soften October 15 or hide behind Konrad's intentions; she must stand alone in the projector beam and dismantle Lindqvist's entire theory of social gravity on her own empirical terms.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Fires in clean alignment with trg_ten_percent_witness_rule as Miriam confronts the exact Beat 1 entry that began her puzzle.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "PEAK FIRING MOMENT: Konrad holds 100% silence on mute (honoring Exception #1) while Line Two waits on Miriam's unscripted sworn opening statement to satisfy both Dr. Delaney and Dr. Keller.",
                },
            ],
            "who_knows_what": {
                "npc_martin_lindqvist": {
                    "knows": [
                        "Miriam's October 15 coffee entry is projected six feet tall across the AARC wall",
                        "Line Two carries an inbound Swiss conference dial-in held under Delaney's primary-host rule",
                    ],
                    "falsely_believes": [
                        "Only Helene Keller is sitting on Line Two and Basel cannot certify host standing under Bern's audit",
                    ],
                    "hides": [
                        "Sharp cruel pleasure turning Konrad's own Beat 1 opening flourish into the axe over Miriam's career",
                    ],
                    "must_not_know": [
                        "That retired Dr. Heinrich Brunner is seated beside Dr. Keller on Line Two holding Bern's export-freeze dispatch",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Miriam thinks she has to defend Konrad's character rather than her June chronology",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Her Stowe cooperative consent affidavits were signed and notarized in June 2026, four months before October 15",
                        "Dr. Keller and retired Dr. Brunner are holding live on Line Two with Beat 18's co-funding addendum ready",
                    ],
                    "falsely_believes": [
                        "Delaney will still need heavy convincing before opening Line Two",
                    ],
                    "hides": [
                        "Quiet electric clarity realizing Lindqvist just handed her the exact Beat 1 thesis on a six-foot screen",
                    ],
                    "must_not_know": [
                        "What fresh morning Bern seizure news Dr. Brunner is about to reveal once Line Two opens",
                    ],
                    "nested_tom": [
                        "Miriam believes Lindqvist thinks projecting her October 15 notes will embarrass her into defensiveness",
                    ],
                },
                "npc_arthur_delaney": {
                    "knows": [
                        "Line Two is holding from Switzerland and Miriam is stepping into the witness chair",
                    ],
                    "falsely_believes": [
                        "Miriam cannot explain away an undisclosed October 15 conditioning cue documented in her own ink",
                    ],
                    "hides": [
                        "Genuine curiosity over why Dr. Hannah Okafor chose to remain seated quietly by the console",
                    ],
                    "must_not_know": [
                        "That Beat 18's primary co-funding addendum already sits inside Basel's live transmission packet",
                    ],
                    "nested_tom": [
                        "Delaney believes Lindqvist's Zurich credentials are still unassailable inside American anthropology",
                    ],
                },
            },
            "cause_and_effect": "Dr. Delaney keeps AARC insulated from Bylaw 14's collapse -> Because of that, Martin Lindqvist projects Beat 1's Montpelier coffee journal pages onto the wall to indict Miriam's empirical judgment, pushing Miriam alone into the projector beam while Line Two holds silently from Basel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martin_lindqvist",
                    "obvious_cliche_reaction": "Rants hysterically about Konrad ruining his career in Switzerland.",
                    "original_chosen_reaction": "Delivers a silk-smooth, devastatingly credible methodological critique praising Miriam's 'charm and courage' while surgically attacking her observational instrument.",
                    "new_light_reframe": "Makes Lindqvist genuinely terrifying as an institutional antagonist right before his fall.",
                    "voice_fingerprint_check": "Silk academic condescension ('empirical instrument', 'methodological hygiene', 'reprimanded graduate student').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Blushes and defends her private nights with Konrad defensively.",
                    "original_chosen_reaction": "Says zero words in retort while walking steadily into the projector light with her clasped leather journal, letting the silence turn the room back onto her.",
                    "new_light_reframe": "Commands the room through poise before her first sworn sentence lands.",
                    "voice_fingerprint_check": "Measured silent blocking matched to her ethnographic steel.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp stinging recognition hearing his own Beat 1 Montpelier coffee vanity read back verbatim as a weapon against Miriam, held steady by total trust in her sovereign intellect.",
                    "whole_life_pressure": "Sitting motionless beside the pine table while wet snow slides off the cedar eaves outside.",
                    "sensory_perceptions": {
                        "sight": "Red mute LED glowing beside the creased white Beat 3/16 index card on the sill.",
                        "hearing": "Lindqvist reading Miriam's Beat 1 dark Sumatran entry aloud over the brass speaker.",
                        "touch_and_kinesthetics": "Fingers laced still against the rough pine edge.",
                        "smell": "Cold woodsmoke and plain coffee.",
                        "taste": "Bitter iron stillness.",
                    },
                    "triggered_memories": ["Pouring that exact Montpelier dark Sumatran cup in Beat 1 thinking he was testing how easily a room bends."],
                    "emotions": {"surface_emotion": "motionless discipline", "hidden_underlying_emotion": "raw aching pride knowing she does not need a single rescued word from him"},
                    "needs": ["Keep his mic strictly muted until Miriam finishes her sworn opening", "Honor Exception #1 completely"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Both The Ten-Percent Witness Standard and The Unfinished Hypothesis Loop fuse into crystalline public clarity.",
                    "whole_life_pressure": "Bright projector beam hits straight across her eyes as she turns to face the committee.",
                    "sensory_perceptions": {
                        "sight": "Her own slanted ink handwriting enlarged across the plaster wall; Lindqvist's calm smug chin.",
                        "hearing": "The quiet hum of the conference console with Line Two holding green.",
                        "touch_and_kinesthetics": "Warm brass clasp of her field journal solid in her palm.",
                        "smell": "Projector heat, wool, and cold oak.",
                        "taste": "Crisp dry air.",
                    },
                    "triggered_memories": ["Sitting in the seminar library ten days ago telling Konrad that ninety percent is gravity and ten percent is where you put your feet."],
                    "emotions": {"surface_emotion": "incandescent calm", "hidden_underlying_emotion": "fierce quiet joy knowing she is about to turn Lindqvist's own slide upside down"},
                    "needs": ["Put her June Stowe affidavits and Beat 1 ten-percent method squarely on the record", "Unlock Line Two cleanly"],
                    "intentions": "Take the witness chair, swear in, and dismantle Lindqvist's premise line by line.",
                    "internal_monologue": "Thank you for putting my October fifteenth handwriting six feet tall on the wall, Dr. Lindqvist. You forgot to read line eleven.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Deep patrician arrogance mistaking quiet graduate poise for cornered hesitation.",
                    "whole_life_pressure": "Fatigue from the red-eye pulling dimly behind his temples.",
                    "sensory_perceptions": {
                        "sight": "Miriam stepping squarely into the projector light; Delaney nodding crisply.",
                        "hearing": "Nora's dry interruption about Bern's page-seventeen inquiry.",
                        "touch_and_kinesthetics": "Warm oak rail of the lectern under his manicured fingers.",
                        "smell": "Projector dust and dark espresso.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Watching Konrad flinch the night he read page seventeen in Zurich."],
                    "emotions": {"surface_emotion": "velvet surgical dominance", "hidden_underlying_emotion": "cold urgency to close this vote before Zurich's counsel sends worse news"},
                    "needs": ["Keep Line Two locked out", "Watch Miriam stumble trying to excuse Konrad's October 15 roast"],
                    "intentions": "Step back from the lectern and wait for Miriam to incriminate herself defending Konrad.",
                    "internal_monologue": "Now defend your censured lover's dark Sumatran trick in front of Arthur Delaney, Ms. Hale. Every excuse seals your grant's coffin.",
                },
                {
                    "character_id": "npc_arthur_delaney",
                    "entity_type": "human",
                    "unconscious_effects": "Strict procedural conservatism leaning toward Lindqvist's clean contamination narrative unless disproven on primary dates.",
                    "whole_life_pressure": "Watching the wall clock tick past 12:04 PM with a 6:15 PM flight to Washington.",
                    "sensory_perceptions": {
                        "sight": "Green hold lamp blinking steadily on Line Two of the conference console.",
                        "hearing": "Nora raising Bern's tampering inquiry.",
                        "touch_and_kinesthetics": "Cool brass gavel resting beside his lined yellow pad.",
                        "smell": "Old wood and projector warmth.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Signing his ten-o'clock remote-host rule expecting nobody from Switzerland to meet it."],
                    "emotions": {"surface_emotion": "formal scrutiny", "hidden_underlying_emotion": "mild professional impatience waiting to hear whether Miriam actually has primary proof"},
                    "needs": ["Swear Miriam in cleanly and hear her methodological rebuttal"],
                    "intentions": "Administer the witness oath to Miriam and evaluate whether Line Two clears his host-certification bar.",
                    "internal_monologue": "Let us hear what Ms. Hale has besides indignation. If her dates hold, fine; if not, this grant closes by one o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_heinrich_brunner",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet elderly moral resolve breaking twenty months of retired silence to defend honest science.",
                    "whole_life_pressure": "Arthritic fingers curled gently around a porcelain mug of warm tea in Helene Keller's Basel study.",
                    "sensory_perceptions": {
                        "sight": "Red mute lamp on Helene Keller's Basel conference desk; Bern's stamped 8:15 AM export-freeze notice resting beside his notes.",
                        "hearing": "Martin Lindqvist's smooth patronizing voice echoing across the Atlantic speaker.",
                        "touch_and_kinesthetics": "Warm porcelain mug steadying his stiff knuckles.",
                        "smell": "Linden tea and rain-wet stone outside.",
                        "taste": "Mild herbal tea.",
                    },
                    "triggered_memories": ["Listening to young Martin Lindqvist promise in 2021 that Zurich would never suppress an opt-out finding."],
                    "emotions": {"surface_emotion": "grave quiet patience", "hidden_underlying_emotion": "cold sorrowful indignation hearing his former deputy smear a twenty-five-year-old ethnographer"},
                    "needs": ["Wait cleanly for Miriam to finish her opening and Keller to certify Basel's host standing", "Put the full 2024 truth and Bern's morning export freeze onto AARC's record"],
                    "intentions": "Sit completely silent beside Helene Keller until she presses unmute.",
                    "internal_monologue": "Using a cup of coffee to bury a young woman's June fieldwork while hiding page seventeen. Wait until you hear my voice, Martin.",
                    "offscreen_activity": "In Basel at 6:02 PM Swiss time, retired Dr. Heinrich Brunner sits silently beside Dr. Helene Keller on Line Two listening to Martin Lindqvist smear Miriam's October 15 notes.",
                },
            ],
        },
        "screenplay_beat": {"script": s57},
        "player_handoff": {
            "active_dilemma": "Martin Lindqvist just projected your Beat 1 Montpelier coffee entry six feet tall onto the AARC wall to portray Miriam as an easily conditioned subject, while Swiss Line Two holds silently pending Miriam's unscripted opening and primary-host certification.",
            "prompt": "Fourteen minutes later at 12:16 PM, staying completely off the mic in your Route 12 cabin while Miriam takes the sworn witness chair directly beneath her own projected handwriting, how do you witness her turning Beat 1's ten-percent thesis straight back onto Martin Lindqvist?",
        },
    }
    beats.append((p57, b57))

    # =========================================================================
    # BEAT 58: Sat Oct 24, 2026 - 12:16 PM | Ethics Chamber | "The Ten-Percent Floor"
    # MIRIAM'S DEFINING SEASON 1 MOMENT + TRIGGER EXPIRY #2 (trg_ten_percent_witness_rule)
    # + KELLER CERTIFIES BASEL PRIMARY HOST + RETIRED DR. HEINRICH BRUNNER GOES LIVE!
    # =========================================================================
    p58 = (
        "Advancing fourteen minutes to 12:16 PM inside my silent Route 12 cabin, I keep the microphone button untouched "
        "beside the creased white index card as Miriam swears in beneath the overhead beam and speaks completely in her "
        "own unscripted voice straight across the oak into Martin Lindqvist's face. Listening with total stillness as she "
        "turns my Beat One dark Sumatran coffee and our original ninety-percent social gravity debate straight back onto "
        "Lindqvist's deleted page seventeen, I wait for the exact breath when Line Two unmutes from Basel."
    )
    s58 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - NOON",
        "",
        "Miriam sits squared cleanly beneath her projected handwriting, opening her leather journal straight to October fifteenth alongside six notarized June Stowe affidavits. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=75,
            changes={
                "spatial_location": "ethics_chamber_aarc_witness_table_open_beside_june_stowe_affidavits",
                "physical_condition": "open_flat_on_sworn_record_rebutting_lindqvist_contamination_claim",
            },
            cause="Miriam enters her unredacted October 15-16 pages alongside six notarized June Stowe cooperative affidavits",
        ),
        "",
        "MIRIAM",
        "Dr. Lindqvist stopped reading at line nine because line eleven ruins his flight over the Atlantic. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_ten_percent_witness_rule",
            trigger_id="trg_ten_percent_witness_rule",
            targets=["npc_miriam"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "dissolved_cleanly_upon_miriam_delivering_sworn_aarc_opening_statement_aloud",
            },
            cause="Miriam delivers her unscripted sworn opening statement aloud on the AARC record, fulfilling Hard Invariant #2 verbatim",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=100,
            changes={
                "emotional": "razor_incandescent_command -> serene_sovereign_mastery",
            },
            cause="Miriam delivers her defining Beat 1 ten-percent thesis aloud without defending Konrad's October 15 vanity or flinching",
        ),
        "First, check the calendar. Every single Stowe dairy-cooperative consent sheet in this stack was notarized in June 2026, four full months before Konrad Lindner set foot in Vermont. Second, I am not excusing his October fifteenth coffee stunt. He brought that Montpelier roast trying to test social gravity, and he paid for his 2024 Swiss hubris with a two-year censure and his campus seat. Now read line eleven of my own page, Dr. Delaney: within five minutes I spotted his three-beat cadence, logged every anomaly in ink, refused to edit one syllable to save his fellowship, and proved in real time what I told him that very night.",
        "Ninety percent of institutional life runs on gravity, vanity, and covert nudges, Dr. Lindqvist. The remaining ten percent only counts when someone sees the gravity clearly and still decides where to put their feet. Transparent method defeats covert conditioning every single time, which is the exact result you deleted on page seventeen in Zurich. Now, Dr. Delaney, open Line Two.",
        "",
        "Dr. Arthur Delaney checks the notarized June dates, nods once, and presses the green console key. A crisp Swiss voice fills the quiet chamber. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=75,
            changes={
                "location": "basel_live_aarc_audio_bridge",
                "emotional": "patrician_composure -> incisive_live_authority",
            },
            cause="Dr. Helene Keller comes live on Line Two immediately after Miriam's unscripted opening statement",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Good afternoon, Dr. Delaney. Dr. Helene Keller, Director of the Basel Foundation, certifying Line Two in real time under your ten-o'clock rule as accredited primary co-funding host of the 2021 through 2024 Brunner study, Exhibit Eighteen already transmitted to your clerk. Ms. Hale spoke every word unscripted, honoring her own ten-percent standard cleanly. I am handing this microphone to the principal investigator whose 2024 proof Dr. Lindqvist flew six hours to bury.",
        "",
        "A second, deeper, gravelly Zurich voice comes onto the speaker. Across the aisle, all color drains cleanly from Martin Lindqvist's face. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_heinrich_brunner",
            magnitude=100,
            changes={
                "location": "basel_live_aarc_audio_bridge",
                "age": 69,
                "role": "retired_zurich_principal_investigator",
                "emotional": "grave_quiet_patience -> thunderous_moral_authority",
            },
            cause="Retired Dr. Heinrich Brunner joins Basel's live audio bridge directly opposite Martin Lindqvist",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=100,
            changes={
                "emotional": "surgical_predatory_command -> stunned_blindsided_collapse",
                "knowledge_gained": "retired_dr_heinrich_brunner_is_testifying_live_beside_helene_keller_on_line_two",
            },
            cause="Lindqvist hears retired Dr. Heinrich Brunner's live voice fill the AARC chamber",
        ),
        "",
        "DR. HEINRICH BRUNNER (OVER SPEAKER)",
        "Good afternoon, Martin. You look surprised to hear an old man still knows how to use a telephone. Swear me in, Dr. Delaney. Let us put page seventeen, and what Bern froze on Zurich's export desk at nine o'clock this morning, straight onto your American tape.",
    ])

    b58 = {
        "turn_metadata": {
            "beat_id": 58,
            "scene_title": "The Ten-Percent Floor",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-24T12:16:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 12:16 PM",
        },
        "author_simulation": {
            "time_step_duration": "14 minutes",
            "calendar_check": "Advances monotonically +14m from 2026-10-24T12:02:00Z to 2026-10-24T12:16:00Z; Miriam delivers her sworn opening and unlocks Line Two.",
            "why_cut_here": "Cuts on the unforgettable Season 1 thunderbolt: Miriam finishes her unscripted Beat 1 ten-percent opening explicitly expiring trg_ten_percent_witness_rule, Dr. Helene Keller certifies Basel's primary co-funding host status live under Beat 18, and retired Dr. Heinrich Brunner himself greets Martin Lindqvist by name across the chamber speaker.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants AARC to recognize her June chronology and open Line Two; Lindqvist wants Basel locked out and Miriam discredited.",
                    "what_if_they_fail": "Miriam's Stowe grant dies unrefuted while Brunner stays silenced across the Atlantic.",
                    "why_now": "Miriam just put line eleven and her June affidavits straight into Dr. Delaney's hands.",
                },
                "value_charge_flip": "aarc_control: lindqvist_inquisition -> shattered_by_miriam_and_dr_brunner_live",
                "active_opposition_and_clock": "Martin Lindqvist physically trapped across the aisle as Dr. Brunner asks Dr. Delaney to swear him in live.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Lindqvist built his entire ambush on the assumption that graduate fellows either crumble or lie to protect each other, and that retired elders stay silent.",
            "pressure_and_dilemma": "Miriam refuses to shield Konrad's Beat 1 vanity, proving her own sovereign method aloud and triggering the exact live Swiss reckoning Lindqvist never saw coming.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "expired_explicitly",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "EXPLICITLY EXPIRED ALOUD: Miriam delivers her completely unscripted sworn opening statement at the AARC hearing (Konrad having honored Exception #1 with 100% silence), fulfilling Hard Invariant #2 verbatim and retiring The Ten-Percent Witness Standard cleanly.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Stands alone now as the final Season 1 trigger awaiting its deliberate face-to-face counter-cue after the hearing closes.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Her June Stowe dates and Beat 1 line-eleven rebuttal broke Delaney's hesitation completely",
                        "Dr. Helene Keller certified Basel's primary co-funding standing via Beat 18 and handed the mic live to retired Dr. Heinrich Brunner",
                    ],
                    "falsely_believes": [
                        "Brunner will restrict his testimony strictly to the 2024 Swiss lab binder",
                    ],
                    "hides": [
                        "Exhilarating quiet triumph seeing all color leave Martin Lindqvist's face",
                    ],
                    "must_not_know": [
                        "The exact American export-registry freeze Bern issued at 9:00 AM CET today",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad is listening in silent awe back at the cedar cabin",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "Basel satisfied Delaney's primary-host stipulation using the 2021-2024 co-funding addendum",
                        "Retired Dr. Heinrich Brunner is live on the AARC speaker and knows something Bern froze on Zurich's export desk this morning",
                    ],
                    "falsely_believes": [
                        "He can still object to Brunner's export-desk testimony as outside AARC's jurisdiction",
                    ],
                    "hides": [
                        "Total sudden vertigo realizing his three unread encrypted Zurich messages were about Bern's morning export freeze",
                    ],
                    "must_not_know": [
                        "Exactly how far Bern's seizure has already traced his Boston compliance firm's American commercial pilots",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Dr. Delaney might still protect him on jurisdictional relevance if he interrupts forcefully",
                    ],
                },
                "npc_helene_keller": {
                    "knows": [
                        "Miriam honored the unscripted ten-percent condition without flinching",
                        "Delaney accepted Basel's primary co-funding host certification live",
                    ],
                    "falsely_believes": [
                        "Lindqvist will accept defeat quietly once Brunner swears in",
                    ],
                    "hides": [
                        "Rare deep warmth admiring Miriam Hale's poise across four thousand miles",
                    ],
                    "must_not_know": [
                        "That Lindqvist is about to lose his composure publicly in the next sixty seconds",
                    ],
                    "nested_tom": [
                        "Keller believes Brunner has waited twenty months to speak to Martin Lindqvist on an open record",
                    ],
                },
                "npc_heinrich_brunner": {
                    "knows": [
                        "Miriam's June Stowe study replicated his suppressed 2024 anti-coercion proof cleanly",
                        "Bern froze Zurich's commercial export registry at 9:00 AM CET today after Nora's header copy arrived alongside Meier's audit",
                    ],
                    "falsely_believes": [
                        "Konrad may still hope Brunner will excuse his autumn 2024 pages 1 through 6",
                    ],
                    "hides": [
                        "Deep quiet grief watching a brilliant former deputy turn behavioral science into commercial coercion",
                    ],
                    "must_not_know": [
                        "That Konrad has already accepted his two-year censure completely without asking for pardon",
                    ],
                    "nested_tom": [
                        "Brunner believes Martin Lindqvist never imagined an old retired professor would cross the Atlantic by wire",
                    ],
                },
            },
            "cause_and_effect": "Miriam refuses to shield Konrad's Beat 1 vanity and puts her June Stowe dates plus line eleven straight into open daylight -> Because of that, trg_ten_percent_witness_rule expires cleanly aloud, Delaney opens Line Two, Helene Keller certifies Basel as primary co-funding host via Beat 18, and retired Dr. Heinrich Brunner blindsides Martin Lindqvist live.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a romantic courtroom speech declaring Konrad innocent of everything.",
                    "original_chosen_reaction": "Calls Konrad's October 15 roast a stunt outright, confirms he paid for his 2024 hubris, and uses her own unredacted line eleven to prove transparent method defeats covert nudging.",
                    "new_light_reframe": "Elevates Beat 1's opening thesis into Season 1's moral and intellectual capstone.",
                    "voice_fingerprint_check": "Sovereign ethnographic steel ('stopped reading at line nine', 'notarized in June 2026', 'still decides where to put their feet').",
                },
                {
                    "character_id": "npc_heinrich_brunner",
                    "obvious_cliche_reaction": "Thunders dramatically like a movie villain-hunter.",
                    "original_chosen_reaction": "Opens with dry elderly Swiss understatement ('still knows how to use a telephone') before dropping Bern's 9:00 AM export freeze calmly onto the tape.",
                    "new_light_reframe": "Makes Brunner immediately iconic in three sentences.",
                    "voice_fingerprint_check": "Dry gravelly Zurich elder cadence ('Good afternoon, Martin', 'an old man still knows how to use a telephone').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet awe hearing Miriam reclaim Beat 1's ten-percent thesis in her own voice without asking for a single shield.",
                    "whole_life_pressure": "Bright midday sun finally breaks across the melting pine snow outside his cabin window.",
                    "sensory_perceptions": {
                        "sight": "Sunlight warming the creased white index card on the pine sill.",
                        "hearing": "Miriam's clear fearless voice naming line eleven, followed by Dr. Heinrich Brunner's unmistakable gravelly greeting.",
                        "touch_and_kinesthetics": "Warmth spreading across his shoulder from the south window glass.",
                        "smell": "Warm pine wood and faint coffee.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Standing across from Dr. Brunner in Zurich in early 2025 before retiring from his lab, wishing he had found this much courage a year sooner."],
                    "emotions": {"surface_emotion": "still radiant clarity", "hidden_underlying_emotion": "deep humble love knowing Miriam just outgrew every parlor game he ever designed"},
                    "needs": ["Wait silently in case Dr. Delaney calls his remote respondent line for sworn verification"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Ten-Percent Witness Standard dissolves cleanly into pure earned self-possession.",
                    "whole_life_pressure": "Bright projector heat warming her left cheek as she settles calmly back in the witness chair.",
                    "sensory_perceptions": {
                        "sight": "Martin Lindqvist losing his composure across the aisle; Nora's razor-thin smile beside Tobias.",
                        "hearing": "Dr. Heinrich Brunner's calm gravelly voice filling the chamber.",
                        "touch_and_kinesthetics": "Open leather journal flat and cool beneath her palms.",
                        "smell": "Paper, oak, and warm wool.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 1's rainy evening library when she wondered whether she would ever get the final word on social gravity."],
                    "emotions": {"surface_emotion": "serene mastery", "hidden_underlying_emotion": "fierce clean exhilaration hearing Brunner name Zurich's morning export freeze"},
                    "needs": ["Let Dr. Brunner finish putting page seventeen and the export freeze onto AARC's permanent record"],
                    "intentions": "Hold her seat steady and listen cleanly as Dr. Delaney swears in Dr. Brunner.",
                    "internal_monologue": "Line eleven, Martin. And now meet the man whose paper you stole.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Sudden visceral shock shattering decades of controlled superiority.",
                    "whole_life_pressure": "His phone vibrates silently inside his breast pocket again from Zurich counsel.",
                    "sensory_perceptions": {
                        "sight": "Dr. Delaney leaning intently toward the conference speaker; Dr. Okafor uncapping a note pen quietly.",
                        "hearing": "Heinrich Brunner's unmistakable voice announcing a 9:00 AM Bern export freeze.",
                        "touch_and_kinesthetics": "Phone buzzing cold against his ribs inside his wool jacket.",
                        "smell": "Projector heat and dry linen.",
                        "taste": "Bitter metallic dryness.",
                    },
                    "triggered_memories": ["Signing off on the Boston commercial opt-out derivative contract last spring telling his partners Brunner was too frail to ever read an export ledger."],
                    "emotions": {"surface_emotion": "pale rigid shock", "hidden_underlying_emotion": "cold rising desperation to cut Brunner off before he names the Boston pilots"},
                    "needs": ["Object on jurisdictional grounds before Brunner names his American commercial clients on tape"],
                    "intentions": "Interrupt the swearing-in aggressively as soon as Brunner mentions Zurich's export desk.",
                    "internal_monologue": "Brunner is on the wire, and Bern hit the export desk at nine o'clock this morning. If he names the Boston pilots on an American committee tape, I am finished on both continents.",
                },
                {
                    "character_id": "npc_arthur_delaney",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong scholar's instinct overriding bureaucratic defensiveness once primary June dates and Brunner's name land.",
                    "whole_life_pressure": "Reaching swiftly for his committee oath card.",
                    "sensory_perceptions": {
                        "sight": "Six cleanly notarized June 2026 Stowe affidavits; Lindqvist suddenly pale across the room.",
                        "hearing": "Dr. Helene Keller citing Exhibit Eighteen and Dr. Heinrich Brunner speaking live.",
                        "touch_and_kinesthetics": "Crisp laminated oath card sliding smoothly across his blotter.",
                        "smell": "Ink and warm oak.",
                        "taste": "Sharp attention.",
                    },
                    "triggered_memories": ["Reading Dr. Heinrich Brunner's seminal 2016 methods monograph as a department chair."],
                    "emotions": {"surface_emotion": "grave attentive authority", "hidden_underlying_emotion": "sharp displeasure realizing Martin Lindqvist led AARC straight into a transatlantic ambush"},
                    "needs": ["Swear Dr. Brunner in immediately and verify Konrad's non-involvement in Miriam's Stowe grant"],
                    "intentions": "Administer the sworn oath to Dr. Brunner and clear the record completely.",
                    "internal_monologue": "June 2026 affidavits, Basel's primary co-funding seal, and Heinrich Brunner himself live on the wire. Martin Lindqvist just played my committee for fools.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s58},
        "player_handoff": {
            "active_dilemma": "Miriam delivered her sovereign Beat 1 ten-percent opening aloud, expiring trg_ten_percent_witness_rule cleanly, Helene Keller certified Basel's primary host standing via Beat 18, and retired Dr. Heinrich Brunner just came live on Line Two naming a 9:00 AM Bern export freeze.",
            "prompt": "Eighteen minutes later at 12:34 PM, as Martin Lindqvist erupts to block Dr. Brunner's explosive testimony about the American commercial Page 17 pilots and Dr. Delaney briefly unmutes your off-campus Line One for a single sworn verification question on whether you claim any credit or authority over Miriam's Stowe grant, how do you answer on the permanent national record?",
        },
    }
    beats.append((p58, b58))

    # =========================================================================
    # BEAT 59: Sat Oct 24, 2026 - 12:34 PM | Ethics Chamber | "Page Seventeen in Daylight"
    # PLOT VERDICT #2: Brunner exposes Page 17 & Boston commercial derivatives (S2 seed!),
    # Lindqvist cracks (friction beat), Konrad gives 1 clean uncredited sworn answer remotely,
    # AARC dismisses referral & reinstates Miriam's Stowe grant in full!
    # =========================================================================
    p59 = (
        "Advancing eighteen minutes to 12:34 PM inside my Route 12 cabin as Dr. Heinrich Brunner's live testimony "
        "dismantles Martin Lindqvist's entire cover story and exposes Zurich's commercial American licensing of page "
        "seventeen, Dr. Arthur Delaney flashes Line One green to ask me one final remote sworn question on the national "
        "tape: whether I claim any co-authorship, methodological credit, or institutional authority over Miriam Hale's "
        "Stowe fellowship. Speaking calmly and plainly into the brass microphone without defending my autumn 2024 Swiss "
        "censure by one millimeter, I state on the permanent record that I claim zero credit, zero authorship, and zero "
        "authority over her Stowe work, that Bern's two-year censure on my 2024 pages stands justly, and that Miriam's "
        "empirical findings belong one hundred percent to her own independent scholarship."
    )
    s59 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - AFTERNOON",
        "",
        "Dr. Brunner finishes reading Bern's morning dispatch. Martin Lindqvist pushes out of his chair. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "pale_afternoon_sun_breaking_past_raised_blinds_onto_oak",
                "atmosphere": "decisive_aarc_verdict_and_collapse_of_lindqvist_campaign",
            },
            cause="Dr. Brunner testifies live, Lindqvist erupts, Konrad affirms zero claim remotely, and AARC reinstates Miriam's grant",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_heinrich_brunner",
            magnitude=75,
            changes={
                "emotional": "thunderous_moral_authority -> grave_unsparing_completeness",
                "knowledge_gained": "konrad_affirmed_zero_credit_and_accepted_bern_censure_without_excuse",
            },
            cause="Dr. Brunner completes his sworn testimony exposing both Page 17 and Zurich's Boston commercial pilots",
        ),
        "",
        "DR. HEINRICH BRUNNER (OVER SPEAKER)",
        "Let the record hold zero sentimentality, Dr. Delaney. Konrad Lindner genuinely co-authored autumn 2024 baseline conditioning pages one through six, and Bern's two-year censure on him stands properly. Yet the moment he saw Martin Lindqvist's commercial page-seventeen opt-out suppression override, Konrad built our transparency kill-switch and resigned. Ms. Hale's June 2026 Stowe work independently replicated my suppressed anti-coercion proof without one word from Zurich. And at nine AM Swiss time today, prosecutor Dr. Lukas Meier froze Zurich's export registry because Martin's Boston compliance firm already licensed a commercial American derivative of page seventeen to two regional credit and utility pilots in Boston and New Haven. That is the only contamination anywhere near this table, Martin, and it carries your signature, not Ms. Hale's.",
        "",
        "DR. MARTIN LINDQVIST",
        "That is an unverified European administrative freeze completely outside this committee's charter! Strike Dr. Brunner's remarks immediately, Arthur, or Zurich files an injunctive stay before Monday!",
        "",
        "Nora sets her pen down as Delaney raps his gavel twice. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "razor_sovereign_command -> electrified_forensic_recognition",
                "knowledge_gained": "lindqvist_boston_firm_licensed_page_17_opt_out_derivative_to_boston_and_new_haven_pilots",
            },
            cause="Nora hears Brunner link Lindqvist's Boston firm directly to New Haven commercial opt-out pilots",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=100,
            changes={
                "emotional": "stunned_blindsided_collapse -> icy_ruined_retreat",
                "social_relational": "discredited_before_aarc_facing_monday_bern_deposition_and_export_freeze",
            },
            cause="Lindqvist loses control in public and watches Delaney reject his threat outright",
        ),
        "",
        "DR. ARTHUR DELANEY",
        "Sit down, Martin. You do not threaten an American review committee after concealing an active federal tampering inquiry and commercial licensing conflict. Line One is closed, Mr. Lindner, and your sworn disclaimer claiming zero authorship, zero credit, and zero authority over Ms. Hale's Stowe study sits permanently on tape beside your upheld two-year Swiss censure.",
        "This committee has heard enough. AARC formally dismisses Zurich Behavioral Advisory's contamination referral with prejudice. Ms. Miriam Hale's Stowe fellowship grant is reinstated in full with an open-methodology commendation, and both Dr. Brunner's testimony and Ms. Lindholm's certified conduit headers enter our national ethics archive. Adjourned.",
        "",
        "The gavel drops. Lindqvist snaps his briefcase shut and walks silently out into the sleeting hall. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_aarc_clearance_order",
            magnitude=100,
            changes={
                "ownership_possession": "npc_miriam_and_aarc_national_ethics_archive",
                "spatial_location": "ethics_chamber_dr_delaney_blotter",
                "functional_or_digital_state": "zurich_referral_dismissed_with_prejudice_miriam_stowe_grant_reinstated_in_full_with_open_methodology_commendation",
            },
            cause="Dr. Delaney dismisses Zurich's referral with prejudice and reinstates Miriam's Stowe grant in full",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "emotional": "serene_sovereign_mastery -> luminous_unburdened_triumph",
                "knowledge_gained": "stowe_grant_reinstated_in_full_and_zurich_licensed_page_17_to_american_pilots",
            },
            cause="AARC reinstates Miriam's Stowe grant in full with open-methodology commendation",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "still_radiant_clarity -> deep_settled_exoneration_with_honored_cost",
                "knowledge_gained": "stowe_grant_reinstated_and_bern_froze_zurich_export_registry_over_boston_and_new_haven_pilots",
            },
            cause="Konrad hears AARC reinstate Miriam's grant in full after placing his own uncredited disclaimer on the national tape",
        ),
        "",
        "PROF. GERT",
        "Take a clean breath, all three of you. And Nora, put that look away for two hours. New Haven can wait until Monday. First we collect Ms. Hale's stamped reinstatement order, buy hot cider in Montpelier, and drive down Route Twelve to tell Konrad in person.",
    ])

    b59 = {
        "turn_metadata": {
            "beat_id": 59,
            "scene_title": "Page Seventeen in Daylight",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-24T12:34:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 12:34 PM",
        },
        "author_simulation": {
            "time_step_duration": "18 minutes",
            "calendar_check": "Advances monotonically +18m from 2026-10-24T12:16:00Z to 2026-10-24T12:34:00Z; AARC adjourns cleanly with full verdict.",
            "why_cut_here": "Cuts on total Season 1 courtroom closure paired with an organic Season 2 thunderclap: Brunner exposes both Page 17 and Zurich's Boston/New Haven commercial derivatives, Lindqvist cracks and retreats in ruin, Konrad puts his zero-credit disclaimer on the tape honoring his 2-year censure, AARC reinstates Miriam's Stowe grant in full, and Gert calls them all down Route 12.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Brunner, Miriam, and Konrad want the complete unedited truth on AARC's permanent record; Lindqvist desperately tries to threaten an injunction to suppress his Boston/New Haven commercial derivatives.",
                    "what_if_they_fail": "Lindqvist keeps his commercial American pilots hidden and clouds Miriam's Stowe grant.",
                    "why_now": "Brunner just named Bern's 9:00 AM export freeze and Delaney holds the gavel.",
                },
                "value_charge_flip": "season_1_aarc_verdict: miriam_career_on_block -> stowe_grant_reinstated_in_full_and_lindqvist_broken",
                "active_opposition_and_clock": "Season 1's immediate clocks resolve cleanly; Bern's Monday deposition and Boston/New Haven commercial Page 17 pilots ignite Season 2's horizon.",
                "someone_behaves_badly": "Martin Lindqvist snaps out of his chair threatening AARC Chair Dr. Arthur Delaney with a Monday injunctive stay to silence Dr. Brunner.",
            },
            "core_problem": "Settling Season 1's verdict honestly requires holding both truths simultaneously: Miriam's work is 100% pure and Lindqvist is exposed, while Konrad's 2024 Swiss censure remains genuinely earned.",
            "pressure_and_dilemma": "Konrad accepts zero credit and zero mitigation for his 2024 censure so Miriam's triumph stands completely spotless.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "The public institutional paradox is solved completely; only the private face-to-face counter-cue between Konrad and Miriam remains to retire Beat 1's original trigger cleanly.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "AARC dismissed Zurich's referral with prejudice and reinstated her Stowe grant in full with an open-methodology commendation",
                        "Konrad claimed zero authorship or credit on the national tape while accepting his two-year Swiss censure cleanly",
                        "Lindqvist's Boston firm licensed a Page 17 derivative to Boston and New Haven pilots",
                    ],
                    "falsely_believes": [
                        "Nora is merely intellectually outraged about New Haven rather than directly entangled through her advisor",
                    ],
                    "hides": [
                        "Deep aching desire to drive straight down Route 12 and close Beat 1's loop with Konrad face-to-face tonight",
                    ],
                    "must_not_know": [
                        "That Nora's New Haven advisor is about to offer Nora a spring NDA postdoc linked directly to those exact pilots",
                    ],
                    "nested_tom": [
                        "Miriam believes Prof. Gert saw right through Nora's sudden stillness at the word 'New Haven'",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Dr. Brunner just linked Lindqvist's Boston firm directly to regional credit and utility pilots in Boston and New Haven",
                        "Her certified IT conduit headers just entered AARC's national ethics archive",
                    ],
                    "falsely_believes": [
                        "Her New Haven advisor might have merely been an unknowing acquaintance of Lindqvist",
                    ],
                    "hides": [
                        "Sudden razor suspicion connecting Lindqvist's hallway jab about her New Haven advisor to Brunner's Boston/New Haven pilot disclosure",
                    ],
                    "must_not_know": [
                        "That her New Haven advisor sits formally on the Boston consortium's advisory board",
                    ],
                    "nested_tom": [
                        "Nora believes Martin Lindqvist never expected Brunner to say 'New Haven' aloud on an American tape",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "AARC dismissed his referral with prejudice, reinstated Miriam's grant, and archived Brunner's export-freeze testimony alongside Nora's Boston relay headers",
                    ],
                    "falsely_believes": [
                        "His Zurich counsel can still contain Bern's export freeze to a civil fine on Monday",
                    ],
                    "hides": [
                        "Hollow cold fury walking down the granite steps alone in freezing sleet",
                    ],
                    "must_not_know": [
                        "That Dr. Lukas Meier is already preparing to suspend his Zurich advisory license at 9:00 AM CET Sunday",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Walter Penn will already be drafting a blame-shifting memo before Lindqvist reaches Burlington Airport",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Both Alder Ridge's charter and Miriam's Stowe grant survived intact",
                        "His Emeritus pension supplement is permanently gone and he has one clean afternoon ahead to celebrate with his fellows",
                    ],
                    "falsely_believes": [
                        "The seminar's troubles with Zurich and Boston ended the second Delaney's gavel dropped",
                    ],
                    "hides": [
                        "Deep quiet joy watching his four students walk out of that room unbroken",
                    ],
                    "must_not_know": [
                        "That Nora is already planning a FOIA request into the New Haven pilots",
                    ],
                    "nested_tom": [
                        "Gert believes Ruth will laugh when she hears how cleanly Caldwell folded",
                    ],
                },
            },
            "cause_and_effect": "Dr. Brunner testifies live exposing Page 17 and Zurich's Boston/New Haven commercial derivatives while Konrad enters his zero-credit sworn disclaimer remotely -> Because of that, Lindqvist loses control publicly, AARC dismisses Zurich's referral with prejudice and reinstates Miriam's Stowe grant in full, and Nora locks onto the New Haven pilot thread as Gert gathers the fellows to drive down Route 12.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_heinrich_brunner",
                    "obvious_cliche_reaction": "Absolves Konrad completely of his 2024 Swiss work as a misunderstood hero.",
                    "original_chosen_reaction": "States bluntly that Konrad genuinely co-authored autumn 2024 pages 1-6 and earned Bern's two-year censure, which makes his exoneration of Miriam and indictment of Lindqvist completely airtight.",
                    "new_light_reframe": "Turns moral honesty into unbeatable evidentiary credibility.",
                    "voice_fingerprint_check": "Unsentimental Swiss rigor ('hold zero sentimentality', 'stands properly', 'replicated my suppressed anti-coercion proof').",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "obvious_cliche_reaction": "Gets dragged out in handcuffs by police bursting into the room.",
                    "original_chosen_reaction": "Snaps once with a rigid injunctive threat, gets shut down cold by Delaney, closes his leather briefcase with stiff fingers, and walks out alone into the sleet to face Monday in Bern.",
                    "new_light_reframe": "Pure prestige realism: institutional collapse is quieter and colder than melodrama.",
                    "voice_fingerprint_check": "Brittle legalistic fury ('unverified European administrative freeze', 'injunctive stay before Monday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Profound, quiet exhale of relief—feeling the final weight of Zurich's manipulative pride fall off completely as Miriam's grant stands clear.",
                    "whole_life_pressure": "The cabin stove has burned low while he stayed glued to the speakerphone for ninety minutes.",
                    "sensory_perceptions": {
                        "sight": "Bright noon sunlight warming the scarred pine planks and the white index card.",
                        "hearing": "Dr. Delaney's gavel dropping sharp; Gert's dry warm voice announcing hot cider down Route 12.",
                        "touch_and_kinesthetics": "Warmth returning slowly to his still fingertips as he clicks the speakerphone off.",
                        "smell": "Cold ash, cedar, and crisp afternoon sun.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Dr. Brunner telling him two winters ago in Zurich that real scholarship never needs a hidden string."],
                    "emotions": {"surface_emotion": "deep quiet steadiness", "hidden_underlying_emotion": "overwhelming grateful peace knowing Miriam won wholly on her own ground"},
                    "needs": ["Build up the woodstove fire before Gert, Tobias, Nora, and Miriam arrive with cider"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop quiets toward natural closure now that the entire public storm has broken.",
                    "whole_life_pressure": "Suddenly realizes she is starving and her hands feel cold from sitting still beneath the projector.",
                    "sensory_perceptions": {
                        "sight": "Dr. Delaney's signed reinstatement order resting beside her open leather journal; Lindqvist's back vanishing through the oak doors.",
                        "hearing": "Gert teasing Nora about hot cider in Montpelier.",
                        "touch_and_kinesthetics": "Tobias's steady hand clapping briefly against her wool shoulder.",
                        "smell": "Warm oak, old paper, and winter sunlight.",
                        "taste": "Clean relief.",
                    },
                    "triggered_memories": ["Konrad's calm unhesitating voice over Line One claiming zero credit so her name stayed spotless."],
                    "emotions": {"surface_emotion": "luminous quiet relief", "hidden_underlying_emotion": "deep longing to sit alone with Konrad tonight and finish Beat 1's counter-cue cleanly"},
                    "needs": ["Collect her stamped AARC order", "Drive down Route 12 with Gert, Tobias, and Nora"],
                    "intentions": "Pack her journal and June affidavits cleanly and head down Route 12.",
                    "internal_monologue": "Reinstated in full, with open-methodology commendation, and Konrad did not claim one comma of it. Tonight we close the last loop for good.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Pure sharpened curiosity locking straight onto Brunner's mention of New Haven commercial opt-out pilots.",
                    "whole_life_pressure": "Her phone buzzes softly with an email notification from her New Haven department header.",
                    "sensory_perceptions": {
                        "sight": "Martin Lindqvist shutting his briefcase stiffly; Gert eyeing her with dry amusement.",
                        "hearing": "Brunner's words 'Boston and New Haven' ringing crisp inside her memory.",
                        "touch_and_kinesthetics": "Cool aluminum rim of her pen resting against the oak.",
                        "smell": "Radiator warmth and fresh ink.",
                        "taste": "Sharp intellectual focus.",
                    },
                    "triggered_memories": ["Lindqvist smiling thinly in the hallway two hours ago saying her New Haven advisor sent his regards."],
                    "emotions": {"surface_emotion": "dry wry poise", "hidden_underlying_emotion": "electrified determination to trace who in New Haven licensed page seventeen"},
                    "needs": ["Celebrate cleanly with Konrad and the others at Route 12 first", "File a public-records check on the Boston firm's New Haven pilots Monday"],
                    "intentions": "Slide her notebook into her bag and drive down Route 12 with Tobias.",
                    "internal_monologue": "Boston and New Haven. So that hallway smile from Lindqvist was not empty gossip after all. Cider first, Konrad; Monday I find the missing denominator.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, earned peace carrying his real pension loss lightly beside watching his fellows prevail.",
                    "whole_life_pressure": "Wants to stop by Montpelier's cider mill and call Ruth before driving down Route 12.",
                    "sensory_perceptions": {
                        "sight": "Miriam's radiant calm; Nora's sudden sharp stare; Dr. Okafor nodding once across the room before lifting her carry-on.",
                        "hearing": "The clean final drop of Delaney's brass gavel.",
                        "touch_and_kinesthetics": "Warm wool scarf looped neatly around his collar.",
                        "smell": "Mahogany dust and cool afternoon air.",
                        "taste": "Clean satisfaction.",
                    },
                    "triggered_memories": ["Starting the Alder Ridge Seminar nineteen years ago hoping a handful of students might learn to think cleanly without fear."],
                    "emotions": {"surface_emotion": "dry grandfatherly warmth", "hidden_underlying_emotion": "profound quiet pride knowing his final week as chair mattered"},
                    "needs": ["Call Ruth with the verdict", "Bring hot cider down Route 12 to Konrad"],
                    "intentions": "Escort the fellows out into the brightening afternoon and head for Montpelier.",
                    "internal_monologue": "Charter intact, grant restored, Penn finished, and Lindqvist walking out alone. Worth every dime of that pension supplement, Ruth.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s59},
        "player_handoff": {
            "active_dilemma": "Both Season 1 verdicts are settled permanently: Alder Ridge's charter is saved, Miriam's Stowe grant is reinstated in full with commendation, Walter Penn is referred to Governance, and Martin Lindqvist walked out ruined while your two-year Swiss censure, permanent campus ban, and Prof. Gert's forfeited pension stand honestly intact.",
            "prompt": "Two hours and thirty-six minutes later at 3:10 PM, as pale afternoon sun breaks across melting snow outside your Route 12 cedar cabin and Prof. Gert, Tobias, Nora, and Miriam arrive carrying hot Montpelier cider and stamped copies of both rulings, how do you receive them on your off-campus porch without a shred of theatrics?",
        },
    }
    beats.append((p59, b59))

    # =========================================================================
    # BEAT 60: Sat Oct 24, 2026 - 3:10 PM | Route 12 Cabin | "The Settled Ledger"
    # Post-Hearing Coalition Reckoning — Real Bittersweet HBO Weight, Zero Cheap Resets
    # =========================================================================
    p60 = (
        "Advancing two hours and thirty-six minutes to 3:10 PM as late October sun turns the melting sleet bright along "
        "my Route 12 cedar steps, I feed split birch into the woodstove and set five stoneware mugs cleanly across the "
        "pine table before Prof. Gert, Tobias, Nora, and Miriam pull up the gravel lane carrying a glass jug of hot "
        "Montpelier cider and the stamped originals of Dr. Okafor's compliance report and AARC's reinstatement decree. "
        "Stepping out onto the porch in my wool sweater without any grand speech, I pour all five mugs first, thank "
        "Prof. Gert plainly for what his 2019 transcript actually cost him, and ask Tobias and Nora squarely what the "
        "settled ledger looks like for each of them come Monday morning."
    )
    s60 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - LATE AFTERNOON",
        "",
        "Low sun warms five cider mugs beside two stamped folders. Prof. Gert lifts his mug dryly toward Konrad. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "low_amber_late_october_sun_through_melting_cedar_eaves",
                "atmosphere": "grounded_bittersweet_post_verdict_coalition_gathering",
            },
            cause="All five gather off-campus to take honest stock of Season 1's permanent verdicts and real costs",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "deep_settled_exoneration_with_honored_cost -> grounded_humble_belonging",
            },
            cause="Konrad receives his allies without theatrics and acknowledges Gert's real pension loss directly",
        ),
        "",
        "PROF. GERT",
        "Spare me the funeral face over my Emeritus supplement, Konrad. Ruth already opened a dry Riesling on our kitchen counter and told me she would rather split a simpler budget than share dinner with Arthur Caldwell's silence. Chairwoman Hollis offered me an unsalaried Honorary Senior Fellow seat through spring so the seminar transitions cleanly to an elected chair. My gavel days are finished, and honestly my left knee is grateful.",
        "",
        "TOBIAS",
        "Vermont Bar Ethics Counsel logged Dr. Okafor's clearance letter twenty minutes ago, Konrad. Penn's complaint is expunged completely. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=75,
            changes={
                "location": "route12_cabin",
                "emotional": "commanding_parliamentary_strike -> clean_unburdened_integrity",
                "social_relational": "vermont_bar_ethics_clearance_fully_restored_after_okafor_final_report",
            },
            cause="Vermont Bar Ethics Counsel logs Dr. Okafor's clearance letter expunging Penn's complaint",
        ),
        "And I meant what I said walking down the stairs: your two-year Swiss censure and your permanent waiver stay real, no shortcuts. When November settles, though, the seminar's public open-methods archive sits off-campus at the Montpelier reading room, and any unaffiliated scholar can check out a box.",
        "",
        "Nora sets her mug beside AARC's decree, her gaze sharp and clear. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "electrified_forensic_recognition -> focused_independent_resolve",
            },
            cause="Nora announces her new dissertation direction auditing commercial opt-out derivatives",
        ),
        "",
        "NORA",
        "Speaking of Monday morning: I am dropping my old behavioral-pricing dissertation chapter completely. Did you catch Dr. Brunner's last sentence on that tape? Martin Lindqvist's Boston firm already licensed a stripped-down American variant of page seventeen into two regional credit and utility pilots in Boston and New Haven. My advisor in New Haven just emailed me ten minutes ago asking to 'catch up' about a spring postdoc. Funny coincidence, right? Monday I start filing public-records requests on every missing denominator in that corridor.",
        "",
        "PROF. GERT",
        "God help New Haven. Come on, Tobias, Nora, finish your cider and let us drive back before the slush freezes over Route Twelve. Ruth wants dinner at six, and these two still have a long quiet evening owed to them.",
        "",
        "Their taillights fade up the snowy drive. Miriam stays by the sill beside the white index card. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "luminous_unburdened_triumph -> quiet_intimate_readiness",
            },
            cause="Miriam stays behind with Konrad at twilight to close Beat 1's last active loop cleanly",
        ),
        "",
        "MIRIAM",
        "Stay right here by the stove with me tonight, Konrad. No legal pads, no Swiss timelines, no campus clocks. Every single room up on that hill is settled now, and there is only one last loop from October fifteenth left to close in plain English before we let this week go.",
    ])

    b60 = {
        "turn_metadata": {
            "beat_id": 60,
            "scene_title": "The Settled Ledger",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-24T15:10:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 36 minutes",
            "calendar_check": "Advances monotonically +2h 36m from 2026-10-24T12:34:00Z to 2026-10-24T15:10:00Z; Saturday late afternoon at Konrad's off-campus cabin.",
            "why_cut_here": "Cuts warmly as Gert, Tobias, and Nora depart into twilight with every Season 1 institutional ledger honestly settled—and Nora's New Haven email foreshadowing Season 2—leaving Miriam and Konrad alone beside the Beat 3/16 index card to close trg_sisyphus_curiosity cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "All five want to honor the real permanent costs paid without false triumphalism; Miriam wants the cabin quiet at twilight to close the very first Beat 1 loop with Konrad.",
                    "what_if_they_fail": "Unspoken guilt over Gert's pension or lingering Season 1 conditioning loops would shadow their adult future.",
                    "why_now": "Both rulings are stamped and Vermont Bar Ethics Counsel just cleared Tobias twenty minutes ago.",
                },
                "value_charge_flip": "post_battle_tension: raw_adrenaline -> grounded_bittersweet_community",
                "active_opposition_and_clock": "Immediate Season 1 clocks finished; Nora's sudden New Haven advisor email quietly ticks on the Season 2 horizon.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After ten days of relentless institutional warfare, each person must step out of crisis mode and inhabit the real, permanently altered life their choices bought.",
            "pressure_and_dilemma": "Honoring what was genuinely lost (Konrad's campus seat and Swiss standing, Gert's pension supplement) while claiming what was genuinely earned (unrigged craft, restored bar integrity, sovereign voice, and chosen belonging).",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "The sole surviving Season 1 trigger; Miriam explicitly signals she stayed behind to close October 15's last unfinished-hypothesis loop with Konrad in plain English tonight.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "Ruth opened a dry Riesling and supports his forfeited Emeritus supplement cleanly",
                        "Chairwoman Hollis offered him an unsalaried Honorary Senior Fellow seat through spring",
                    ],
                    "falsely_believes": [
                        "He has seen the last of high-stakes policy fights once spring term ends",
                    ],
                    "hides": [
                        "Quiet fatherly warmth watching Miriam stay behind beside Konrad's woodstove",
                    ],
                    "must_not_know": [
                        "That Walter Penn is already drafting his quiet early-retirement letter this weekend",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad needed to hear directly that Gert does not regret trading the supplement",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Vermont Bar Ethics Counsel logged Dr. Okafor's clearance letter expunging Penn's complaint",
                        "Konrad's two-year Swiss censure and permanent campus waiver remain irreversible",
                    ],
                    "falsely_believes": [
                        "Nora's New Haven advisor email is just awkward damage control",
                    ],
                    "hides": [
                        "Deep quiet relief seeing his law career wholly intact without having betrayed a friend",
                    ],
                    "must_not_know": [
                        "That Nora's New Haven advisor is preparing an NDA-conditioned postdoc tied directly to Lindqvist's Boston firm",
                    ],
                    "nested_tom": [
                        "Tobias believes Konrad values honest boundaries more than fake promises of campus reinstatement",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Her New Haven advisor emailed ten minutes ago asking to 'catch up' about a spring postdoc right after Brunner named New Haven pilots",
                        "She is pivoting her dissertation to audit commercial opt-out suppression",
                    ],
                    "falsely_believes": [
                        "Her advisor might only be offering an ordinary postdoc until she reads the actual NDA clause Wednesday",
                    ],
                    "hides": [
                        "Crisp exhilarating sense of intellectual purpose completely divorced from prestige chasing",
                    ],
                    "must_not_know": [
                        "That Dr. Lukas Meier is suspending Lindqvist's license tomorrow morning in Bern",
                    ],
                    "nested_tom": [
                        "Nora believes her New Haven advisor thinks she can still be folded back inside the club",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Her Stowe grant is restored, Tobias's bar standing is expunged, and Gert is at peace with his forfeited supplement",
                        "One final Beat 1 rule (trg_sisyphus_curiosity) still sits unclosed between her and Konrad",
                    ],
                    "falsely_believes": [
                        "Tomorrow morning will be entirely quiet without any phone calls from Switzerland",
                    ],
                    "hides": [
                        "Warm unhurried anticipation as headlights fade up the gravel lane leaving them alone",
                    ],
                    "must_not_know": [
                        "That Dr. Helene Keller will call Sunday morning with Bern's license suspension and 90-day restitution audit",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad already knows the exact counter-cue needed to retire October 15 cleanly",
                    ],
                },
            },
            "cause_and_effect": "Both hearings close permanently -> Because of that, Gert, Tobias, and Nora gather off-campus to take honest stock of their settled ledgers (with Nora clocking her New Haven advisor's sudden email) before departing into twilight so Miriam and Konrad can close Beat 1's final active trigger face-to-face.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Weeps sentimentally while the fellows hoist champagne glasses.",
                    "original_chosen_reaction": "Teases Konrad dryly about his funeral face, jokes that his left knee is grateful to lose the gavel, and briskly shepherds Tobias and Nora out the door before slush freezes.",
                    "new_light_reframe": "Keeps Season 1's resolution unmistakably grounded and unsentimental.",
                    "voice_fingerprint_check": "Dry New England wit ('spare me the funeral face', 'left knee is grateful', 'God help New Haven').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Promises to file an appeal next semester to sneak Konrad back onto campus.",
                    "original_chosen_reaction": "Honors Konrad's permanent waiver and two-year Swiss censure openly while pointing to the off-campus Montpelier public archive box—real dignity without cheap resets.",
                    "new_light_reframe": "Respects adult consequences as the foundation of true friendship.",
                    "voice_fingerprint_check": "Clean legal practicality ('expunged completely', 'no shortcuts', 'check out a box').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet warmth replacing ten days of taut vigilance—belonging earned with zero leverage or scorekeeping.",
                    "whole_life_pressure": "Woodstove crackling steadily against early twilight cold along Route 12.",
                    "sensory_perceptions": {
                        "sight": "Red taillights disappearing up the snowy pine drive; Miriam standing framed by warm cedar light beside the white index card.",
                        "hearing": "Birch logs popping softly inside cast iron; gravel crunching silent outside.",
                        "touch_and_kinesthetics": "Warm stoneware mug settled lightly in his palm.",
                        "smell": "Spiced hot cider, woodsmoke, and wool.",
                        "taste": "Warm tart apple cider.",
                    },
                    "triggered_memories": ["Miriam opening her leather field journal across from him on Beat 1's rainy evening."],
                    "emotions": {"surface_emotion": "quiet grounded ease", "hidden_underlying_emotion": "deep unarmored tenderness looking across at Miriam alone in the firelight"},
                    "needs": ["Speak the clean counter-cue retiring October 15's unfinished hypothesis loop completely", "Meet Miriam tonight as an unguarded equal"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady readiness to hear Beat 1's final loop retired aloud so zero conditioning trace remains between them.",
                    "whole_life_pressure": "Her shoulders finally drop an inch as the tension of three straight sleepless days melts in the stove heat.",
                    "sensory_perceptions": {
                        "sight": "Two stamped decrees resting quiet on the pine planks; Konrad watching her cleanly with zero armor.",
                        "hearing": "The quiet hush of snow settling along the cedar eaves after the cars leave.",
                        "touch_and_kinesthetics": "Creased white index card dry beneath her fingertips.",
                        "smell": "Hot apple cider, cedar resin, and woodsmoke.",
                        "taste": "Sweet warm cider.",
                    },
                    "triggered_memories": ["Driving down Route 12 in Thursday's rain carrying two dry mugs wondering whether they would survive Saturday."],
                    "emotions": {"surface_emotion": "warm unhurried poise", "hidden_underlying_emotion": "deep tender desire waiting for dusk to settle fully around the cabin"},
                    "needs": ["Close October 15's hypothesis loop aloud with Konrad", "Spend tonight wholly unguarded beside the woodstove"],
                    "intentions": "Rinse the three guest mugs quietly and sit beside Konrad by the stove once evening falls.",
                    "internal_monologue": "Every room on that hill is settled. Just one last sentence from October fifteenth to put to bed cleanly, and then the night is ours.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Light, unburdened contentment stepping cleanly out of institutional combat.",
                    "whole_life_pressure": "Ruth expects him home by six before the Route 12 black ice sets.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm unguarded gratitude; Miriam's warm quiet stance by the sill.",
                        "hearing": "Nora's dry laugh over her New Haven advisor's email.",
                        "touch_and_kinesthetics": "Warm cider glass warming his stiff fingers.",
                        "smell": "Apple spice and birch smoke.",
                        "taste": "Hot Montpelier cider.",
                    },
                    "triggered_memories": ["His first seminar class twenty years ago before trustee committees ever mattered."],
                    "emotions": {"surface_emotion": "dry genial warmth", "hidden_underlying_emotion": "deep fatherly relief knowing these four will carry clean scholarship forward"},
                    "needs": ["Drive carefully home to Ruth before dark"],
                    "intentions": "Head up the gravel drive and leave Konrad and Miriam their quiet evening.",
                    "internal_monologue": "Good cider, clean endings, and two young people finally out of the crossfire. Time to go drink Ruth's Riesling.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Clean ethical clarity after watching every formal rule hold under maximum fire.",
                    "whole_life_pressure": "Needs to pick up a new wiper blade in Montpelier before Sunday's freeze.",
                    "sensory_perceptions": {
                        "sight": "Vermont Bar clearance notice tucked crisp inside his jacket.",
                        "hearing": "Nora committing to audit the Boston/New Haven corridor.",
                        "touch_and_kinesthetics": "Warm cider mug cooling gently in his palm.",
                        "smell": "Woodsmoke and spiced apple.",
                        "taste": "Tart cider.",
                    },
                    "triggered_memories": ["Feeling sick in his stomach Wednesday night reading Vermont Bar Counsel's preliminary conflict fax."],
                    "emotions": {"surface_emotion": "steady relaxed ease", "hidden_underlying_emotion": "quiet pride in keeping both his integrity and his friendship intact"},
                    "needs": ["Drive Nora safely back up the ridge before dusk"],
                    "intentions": "Head out behind Prof. Gert and get eight solid hours of sleep.",
                    "internal_monologue": "Bar clearance expunged, seminar intact, and Konrad taking his two-year exile like a grown man. Not a bad week's work.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp, joyous intellectual flow entirely free of status craving.",
                    "whole_life_pressure": "Her New Haven advisor's email sits unread past the subject line in her coat pocket.",
                    "sensory_perceptions": {
                        "sight": "AARC's stamped open-methodology commendation shining under low amber sun.",
                        "hearing": "Gert muttering 'God help New Haven.'",
                        "touch_and_kinesthetics": "Warm wool coat lifting easily onto her shoulders.",
                        "smell": "Cider, cedar planks, and winter air.",
                        "taste": "Crisp apple cider.",
                    },
                    "triggered_memories": ["Deleting Econometrica's lure six nights ago and feeling clean air fill her lungs for the first time."],
                    "emotions": {"surface_emotion": "wry incisive relish", "hidden_underlying_emotion": "deep quiet belonging standing among people who never ask her to bow"},
                    "needs": ["Read her New Haven advisor's full email tonight once back in North Hall", "Start FOIA prep Monday"],
                    "intentions": "Ride back up the ridge with Tobias and open her New Haven inbox with fresh eyes.",
                    "internal_monologue": "Let us see exactly what my advisor wants to 'catch up' about, and how big an NDA sits attached to it.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s60},
        "player_handoff": {
            "active_dilemma": "Gert, Tobias, and Nora have gone up the gravel lane leaving both stamped verdicts behind, and twilight settles quietly around the cedar cabin with one final Season 1 trigger (trg_sisyphus_curiosity) left unclosed between you and Miriam.",
            "prompt": "Six hours and ten minutes later at 9:20 PM beside the warm woodstove, with Miriam's leather journal resting open beside the creased Beat 3/16 white index card, how do you speak the explicit transparent counter-cue dissolving October 15's unfinished-hypothesis loop forever and meet her in unguarded adult closeness?",
        },
    }
    beats.append((p60, b60))

    return beats


def build_beats_61_to_64() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 61-64."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 61: Sat Oct 24, 2026 - 9:20 PM | Route 12 Cabin | "The Counter-Cue"
    # TRIGGER EXPIRY #3 (trg_sisyphus_curiosity via explicit counter-cue)
    # + ADULT INTIMACY PART 1 (50% NON-GRAPHIC SOFT-EROTIC SENSUAL PROSE)
    # =========================================================================
    p61 = (
        "Advancing six hours and ten minutes to 9:20 PM as night frost settles bright outside the cedar panes and the "
        "woodstove casts warm amber across the pine table, I open Miriam's leather journal beside the creased white "
        "index card from Saturday's overlook and speak the explicit counter-cue retiring October fifteenth's very first "
        "loop cleanly into open daylight: I tell her plainly that ten nights ago I walked into that library fascinated "
        "by social gravity and parlor dominance, that losing every title while watching her stand unscripted at noon "
        "cured my appetite for rigged rooms permanently, and that the unfinished hypothesis between us is formally "
        "closed with zero unsolved riddles left. Stepping around the table completely unguarded once she snaps her "
        "brass clasp shut, I meet her warm mouth slowly beside the hearth."
    )
    s61 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Hearth light warms Miriam's open journal beside the white card. She listens steadily, then snaps the brass clasp shut. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "warm_hearth_amber_against_frosty_october_night",
                "atmosphere": "hushed_unconditioned_adult_intimacy_after_final_counter_cue",
            },
            cause="Miriam and Konrad close Season 1's very first trigger cleanly and meet in unguarded closeness",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "dissolved_permanently_via_explicit_spoken_counter_cue",
            },
            cause="Konrad speaks the explicit transparent counter-cue and Miriam closes her journal echoing it aloud, fulfilling Hard Invariant #2 verbatim",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=50,
            changes={
                "spatial_location": "route12_cabin_pine_table_clasped_shut",
                "physical_condition": "brass_clasp_closed_cleanly_ending_october_15_experiment",
            },
            cause="Miriam snaps her brass clasp shut retiring the October 15 self-observation loop forever",
        ),
        "",
        "MIRIAM",
        "Say it one more time cleanly so the room keeps it, Konrad: the hypothesis is finished. No more unsolved riddles between us, no hidden cues, no laboratory left in this house. Do you hear how quiet my mind gets when you release that line out loud? Ten days ago I thought you brought dark Sumatran coffee because you liked seeing whether a smart room would bend. Tonight you lost your badge, took Bern's censure without whimpering, claimed zero credit on a national tape, and still handed me back the last key cleanly.",
        "I am not staying tonight out of gratitude or adrenaline, Konrad. I am staying because when I looked across that witness chair today, every single thing I ever feared was staged between us had already burned away. Step around the corner of the table now. Let me show you what choosing the room feels like when neither of us is testing a single variable.",
        "",
        "She rises into his warmth, lifting both palms along his jaw to draw his mouth slowly onto hers. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=100,
            changes={
                "emotional": "quiet_intimate_readiness -> incandescent_unconditioned_sensual_devotion",
                "physiological": "warm_flushed_unhurried_sensual_closeness",
                "trust_in_konrad": "wholly_free_mutual_adult_belonging_with_zero_active_triggers",
            },
            cause="With trg_sisyphus_curiosity permanently expired, Miriam initiates deeply chosen unguarded adult intimacy",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "emotional": "grounded_humble_belonging -> deeply_present_unarmored_tenderness",
            },
            cause="Konrad meets Miriam completely free of parlor craft or institutional armor",
        ),
        "",
        "MIRIAM",
        "Mmm... slower, Konrad. Kiss me right there again, right along the corner of my mouth. Your hands are so warm from the stove. Slip them underneath my sweater along the warm curve of my waist and pull me closer against you.",
        "Leave the flannel buttons to me. There... feel how steady your pulse sits right beneath my fingertips? No rushing, no keeping score, just your skin warm against mine while the frost settles outside.",
        "",
        "Her palms slide inside his open flannel shirt as his lips trace slow kisses down her throat and warm collarbone.",
        "",
        "MIRIAM",
        "Yes... right along my neck, stay right there. Feel how softly I am breathing against your ear when I do not have to guard one thought in this cabin? Ease the wool off my shoulder and come down onto the wool throw beside the stove with me.",
        "Slide your palm warm along my ribs, Konrad. Every single piece of armor from Zurich and Alder Ridge is lying out in the snow tonight. Stay close against me, kiss me slowly, and do not hurry past dawn.",
    ])

    b61 = {
        "turn_metadata": {
            "beat_id": 61,
            "scene_title": "The Counter-Cue",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-24T21:20:00Z",
            "in_world_day_label": "Saturday, Oct 24, 2026, 9:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 10 minutes",
            "calendar_check": "Advances monotonically +6h 10m from 2026-10-24T15:10:00Z to 2026-10-24T21:20:00Z; Saturday night at Konrad's off-campus cabin.",
            "why_cut_here": "Cuts cleanly at the luminous threshold of consensual adult intimacy (50% non-graphic soft-erotic sensual prose) right after explicitly retiring Season 1's final trigger (trg_sisyphus_curiosity) via spoken counter-cue, setting up Beat 62's crisp HBO FADE TO BLACK into Sunday dawn.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants to release the very last Beat 1 trigger honestly so Miriam stands 100% unconditioned; Miriam wants full unhurried physical and emotional parity beside the hearth.",
                    "what_if_they_fail": "Leaving Beat 1's curiosity loop unclosed would taint genuine love with an unfinished laboratory frame.",
                    "why_now": "Both institutional hearings are permanently settled and the cabin is finally quiet.",
                },
                "value_charge_flip": "relational_freedom: last_beat_1_trigger_lingering -> wholly_unconditioned_mutual_intimacy",
                "active_opposition_and_clock": "Zero active Season 1 clocks; every active Season 1 conditional trigger is now cleanly retired.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Love that began inside a Beat 1 psychological experiment can only endure if the original conditioning frame is consciously dissolved aloud by both adults.",
            "pressure_and_dilemma": "Releasing every last vestige of cleverness and stepping into unadorned, mutual tenderness with zero institutional shields left.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "expired_explicitly",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "EXPLICITLY EXPIRED ALOUD: Konrad speaks the transparent counter-cue retiring October 15's unfinished-hypothesis loop and Miriam snaps her journal clasp shut echoing it verbatim, fulfilling Hard Invariant #2 and retiring the final active Season 1 trigger cleanly.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad formally retired October 15's unfinished-hypothesis loop with zero tricks or scorekeeping",
                        "Zero conditional triggers remain active between them",
                    ],
                    "falsely_believes": [
                        "Sunday morning will stay wholly untouched by Swiss institutional news",
                    ],
                    "hides": [
                        "Nothing at all—complete unmasked physical and emotional candor",
                    ],
                    "must_not_know": [
                        "That Dr. Lukas Meier is preparing to suspend Martin Lindqvist's Swiss advisory license at 9:00 AM CET Sunday",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad finally feels how much lighter real belonging is than parlor control",
                    ],
                },
            },
            "cause_and_effect": "Konrad speaks the explicit counter-cue releasing Beat 1's unfinished-hypothesis loop and Miriam closes her leather journal echoing it -> Because of that, trg_sisyphus_curiosity expires permanently (leaving zero active Season 1 triggers) and both step into deeply earned, unguarded consensual adult intimacy beside the woodstove.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Melts into breathless clichés promising they will run away together forever.",
                    "original_chosen_reaction": "Requires Konrad to seal the spoken counter-cue cleanly first ('the hypothesis is finished'), then initiates slow, warmly grounded, emotionally sovereign physical closeness.",
                    "new_light_reframe": "Marries Season 1's psychological-rule discipline directly with authentic HBO adult sensuality.",
                    "voice_fingerprint_check": "Warm candid precision ('no laboratory left in this house', 'handed me back the last key cleanly', 'do not hurry past dawn').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total unforced calm—intellectual restlessness quieted completely into genuine presence and mutual warmth.",
                    "whole_life_pressure": "Frost silvering the outside glass while the birch logs settle deep into warm steady heat.",
                    "sensory_perceptions": {
                        "sight": "Hearth light warm across Miriam's flushed cheek and collarbone; the clasped leather journal beside the creased white card.",
                        "hearing": "Soft woodstove crackle and Miriam's warm quiet breath beside his ear.",
                        "touch_and_kinesthetics": "Her warm palms resting directly over his chest; soft wool knit yielding gently under his hands.",
                        "smell": "Cedar warmth, mild soap, and woodsmoke.",
                        "taste": "Soft warm sweetness of her lips.",
                    },
                    "triggered_memories": ["Standing on Saturday's windy ridge overlook realizing he never wanted to rig a room again."],
                    "emotions": {"surface_emotion": "deep quiet tenderness", "hidden_underlying_emotion": "profound unarmored gratitude for being chosen wholly as a flawed man"},
                    "needs": ["Stay completely present with Miriam through the night"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete dissolution of The Unfinished Hypothesis Loop leaves pure chosen desire and unguarded trust.",
                    "whole_life_pressure": "No campus clock or seminar morning until Monday—an entire quiet Sunday stretches ahead.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight across Konrad's unguarded eyes; his flannel collar open beneath her palms.",
                        "hearing": "The quiet hush of autumn frost outside and the steady beat of his pulse under her fingers.",
                        "touch_and_kinesthetics": "His warm mouth slow along her throat and collarbone; his palms warm against her waist and ribs.",
                        "smell": "Birch smoke, cedar planks, and warm skin.",
                        "taste": "Warm lingering kiss.",
                    },
                    "triggered_memories": ["Closing her journal clasp ten nights ago in wary defiance, now closing it in unmasked peace."],
                    "emotions": {"surface_emotion": "warm unhurried sensuality", "hidden_underlying_emotion": "deep enduring love freed from every test or ledger"},
                    "needs": ["Hold Konrad close beside the woodstove until morning without rushing a single breath"],
                    "intentions": "Draw him gently down onto the warm wool throw beside the stove.",
                    "internal_monologue": "No laboratory, no scores, no Swiss shadows. Just warm hands, slow breath, and the man I chose in open daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s61},
        "player_handoff": {
            "active_dilemma": "You spoke the explicit counter-cue permanently dissolving trg_sisyphus_curiosity—retiring Season 1's final active trigger—and stepped into deeply earned, unguarded adult intimacy beside the woodstove.",
            "prompt": "Ten hours and ten minutes later at 7:30 AM Sunday morning after a crisp HBO fade-to-black into frost-bright daylight, as plain coffee brews on the stove and your phone rings from Basel with Dr. Helene Keller's Sunday afternoon dispatch, how do you meet both Miriam's honest adult terms for Monday and Keller's call?",
        },
    }
    beats.append((p61, b61))

    # =========================================================================
    # BEAT 62: Sun Oct 25, 2026 - 7:30 AM | Route 12 Cabin | "After the Thaw"
    # ADULT INTIMACY PART 2 (50% CRISP HBO FADE-TO-BLACK -> DAWN AFTERMATH RECKONING)
    # + SEASON 2 HOOK #1 PLANTED (trg_bern_restitution_ledger on npc_helene_keller)
    # =========================================================================
    p62 = (
        "Cutting cleanly past a ten-hour-and-ten-minute overnight fade-to-black into bright Sunday morning at 7:30 AM "
        "as meltwater drips steadily off the Route 12 cedar eaves, I kindle fresh birch in the stove while Miriam "
        "pours two plain black coffees wearing my flannel overshirt. Facing Monday's real costs without a single fantasy "
        "rescue, I tell her cleanly that I am signing a quiet year-long off-campus lease outside Montpelier to write an "
        "independent non-affiliated monograph on institutional gravity while serving out my two-year Swiss censure cleanly, "
        "asking nothing that narrows her Stowe doctorate by an inch. When my phone rings on the pine planks showing "
        "Dr. Helene Keller's Basel line at one-thirty Swiss time, I tap speaker so Miriam hears every word right beside me."
    )
    s62 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Frost-bright Sunday sunlight streams over the pine table. Wearing Konrad's dark flannel overshirt with rolled cuffs, Miriam slides a plain black mug beside his wrist as the phone rings from Basel. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "crisp_frost_bright_sunday_morning_sun_with_melting_eaves",
                "atmosphere": "grounded_morning_after_adult_parity_turning_toward_season_2_horizon",
            },
            cause="Crisp HBO fade-to-black cuts directly to Sunday dawn clarity and Helene Keller's Basel call",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "incandescent_unconditioned_sensual_devotion -> luminous_grounded_adult_clarity",
                "clothing_appearance": "konrads_dark_flannel_overshirt_with_rolled_cuffs_over_wool_socks",
            },
            cause="Morning-after stillness settles into honest adult partnership honoring both Konrad's exile and Miriam's Stowe doctorate",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "deeply_present_unarmored_tenderness -> austere_grounded_new_beginning",
            },
            cause="Konrad commits cleanly to serving out his two-year Swiss censure off-campus writing independent scholarship",
        ),
        "",
        "MIRIAM",
        "Good. Keep the Montpelier lease, write your unaffiliated monograph cleanly, and do not ever offer to shrink yourself or ask me to shrink Stowe. I am finishing my doctorate up on that ridge, you are writing twenty minutes down the valley, and my Subaru knows every turn of Route Twelve by heart. No parlor tricks, no scores kept. Now answer Helene Keller before she decides Americans sleep until noon.",
        "",
        "Dr. Helene Keller's crisp patrician voice fills the sunlit cabin cleanly off the speaker. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=75,
            changes={
                "location": "basel_foundation_study_over_speakerphone",
                "emotional": "incisive_live_authority -> austere_reckoning_resolve",
                "knowledge_gained": "dr_lukas_meier_suspended_lindqvist_advisory_license_and_ordered_90_day_basel_restitution_audit",
            },
            cause="Bern suspends Lindqvist's advisory license at 9:00 AM CET Sunday and opens a 90-day restitution audit on Basel",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_restitution_ledger",
            trigger_id="trg_bern_restitution_ledger",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={
                "name": "The Ninety-Day Restitution Ledger",
                "activation_status": "active",
                "condition": "Whenever commercial partners or European trustees pressure Dr. Helene Keller to settle Bern's 90-day restitution audit quietly behind sealed non-disclosure clauses, her newly forged public-accountability oath compels her to release primary 2021-2024 anti-coercion datasets and American export licensing trails into open international peer review.",
                "exceptions": [
                    "Suspended if Bern federal prosecutor Dr. Lukas Meier issues a formal grand-jury seal barring public disclosure during active criminal indictment",
                    "Does not permit Basel to sponsor, fund, or employ Konrad Lindner before his two-year Swiss censure expires in October 2028",
                ],
                "hard_invariants": [
                    "Dr. Keller honors Konrad's two-year Bern censure strictly with zero financial workarounds",
                    "Cannot be dissolved until Bern's 90-day restitution audit closes publicly on the open record",
                ],
                "intensity_driver": "patrician_honor_cleansing_basels_co_funded_2021_2024_legacy",
                "cooldown_or_timer_hours": 2160.0,
            },
            cause="Bern's 90-day public restitution audit binds Dr. Helene Keller to open disclosure over quiet commercial settlements",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Good morning, Ms. Hale, Mr. Lindner. Nine o'clock Swiss time this morning, federal prosecutor Dr. Lukas Meier formally suspended Martin Lindqvist's advisory license pending Monday's tampering deposition. Do not celebrate prematurely, Konrad. Bern also placed the Basel Foundation under a strict ninety-day public restitution audit for our 2021 through 2024 co-funding role, and your two-year Swiss censure remains completely untouched. I cannot offer you one franc or one Swiss title before October 2028.",
        "I am calling because Bern's export-desk seizure just turned up a fresh ledger you and Ms. Lindholm ought to watch closely. Two American policy-consulting pilots in Boston and New Haven did not merely receive Martin's page-seventeen opt-out code; their senior American consortium is already pressuring Basel's board for a quiet sealed settlement. I refused them this morning. For the next ninety days, every time a commercial partner asks Basel for silence, I intend to put our primary anti-coercion records straight into daylight. Good luck with Stowe, Ms. Hale. Work cleanly, Konrad.",
        "",
        "The line clicks silent. Miriam sets her warm mug squarely beside Konrad's hand, smiling dryly into the bright morning light.",
        "",
        "MIRIAM",
        "Ninety days in Basel, Martin Lindqvist suspended before breakfast, and a Boston-New Haven consortium already scrambling for sealed settlements. Somehow I do not think Nora is going to wait until Monday to buy coffee in Montpelier.",
    ])

    b62 = {
        "turn_metadata": {
            "beat_id": 62,
            "scene_title": "After the Thaw",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-25T07:30:00Z",
            "in_world_day_label": "Sunday, Oct 25, 2026, 7:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h 10m overnight via crisp HBO FADE TO BLACK from 2026-10-24T21:20:00Z to 2026-10-25T07:30:00Z (Sunday morning).",
            "why_cut_here": "Cuts cleanly after completing the 50/50 HBO fade-to-black intimacy sequence into grounded adult reality, settling Bern's immediate verdict on Martin Lindqvist, honoring Konrad's two-year censure strictly, and planting Season 2 Hook #1 (trg_bern_restitution_ledger on Dr. Helene Keller).",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Miriam want honest adult terms that respect both his two-year exile and her Stowe doctorate; Dr. Keller wants to warn them cleanly about the American consortium pressuring Basel for silence.",
                    "what_if_they_fail": "Commercial opt-out coercion simply migrates quietly from Zurich into American policy pilots behind sealed NDAs.",
                    "why_now": "Bern just suspended Lindqvist's license at 9:00 AM CET Sunday and triggered Basel's 90-day restitution audit.",
                },
                "value_charge_flip": "season_1_aftermath: intimate_sunday_calm -> crisp_international_season_2_horizon",
                "active_opposition_and_clock": "90-day Bern restitution audit newly live; American Boston/New Haven policy consortium pushing Basel for a sealed settlement.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Defeating Martin Lindqvist in Vermont ends Season 1's personal war, yet his commercial opt-out technology is already embedded inside an American consulting consortium seeking quiet NDAs.",
            "pressure_and_dilemma": "Konrad and Miriam protect their earned peace and unrigged craft while deciding how to meet a much larger institutional horizon without slipping back into covert games.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad is signing an off-campus Montpelier lease to write an independent monograph while serving his two-year Swiss censure cleanly",
                        "Bern suspended Martin Lindqvist's advisory license at 9:00 AM CET Sunday and opened a 90-day restitution audit on Basel",
                        "An American Boston-New Haven consortium is already pressuring Basel for a quiet sealed settlement over Page 17's commercial derivatives",
                    ],
                    "falsely_believes": [
                        "Nora's New Haven advisor is still only an indirect link until Wednesday's Montpelier meeting",
                    ],
                    "hides": [
                        "Deep quiet joy wearing Konrad's flannel overshirt in frost-bright sunlight with zero secrets left between them",
                    ],
                    "must_not_know": [
                        "The exact NDA postdoc clause Nora's New Haven advisor is drafting for Wednesday",
                    ],
                    "nested_tom": [
                        "Miriam believes Helene Keller genuinely respects Konrad more now under censure than she ever did when she sponsored him",
                    ],
                },
                "npc_helene_keller": {
                    "knows": [
                        "Dr. Lukas Meier suspended Lindqvist's license and placed Basel under a 90-day public restitution audit",
                        "An American consortium in Boston and New Haven already tried to negotiate a sealed settlement with Basel's trustees this morning",
                    ],
                    "falsely_believes": [
                        "Konrad and Miriam may stay completely out of the Boston-New Haven derivative story while Konrad serves his two-year censure",
                    ],
                    "hides": [
                        "Sharp quiet relief that refusing the consortium's sealed settlement this morning felt cleaner than twenty years of quiet diplomacy",
                    ],
                    "must_not_know": [
                        "That Nora Lindholm's own New Haven advisor sits on that consortium's advisory board",
                    ],
                    "nested_tom": [
                        "Keller believes Bern prosecutor Dr. Lukas Meier is testing whether Basel truly reformed or merely blamed Lindqvist",
                    ],
                },
            },
            "cause_and_effect": "Konrad and Miriam wake to unconditioned adult clarity honoring his two-year Swiss censure -> Because of that, Dr. Helene Keller's Sunday call announcing Lindqvist's license suspension and Basel's 90-day restitution audit plants trg_bern_restitution_ledger cleanly as Season 2 Hook #1 without eroding a single Season 1 cost.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Offers Konrad a secret consulting stipend once the dust settles.",
                    "original_chosen_reaction": "Reiterates bluntly that Basel cannot pay Konrad one franc before October 2028, owns Basel's own 90-day Bern restitution audit without excuses, and passes along the open-record American derivative warning as an equal.",
                    "new_light_reframe": "Elevates Keller into a razor-sharp Season 2 institutional pillar.",
                    "voice_fingerprint_check": "Crisp Swiss candor ('do not celebrate prematurely', 'one franc or one Swiss title before October 2028', 'work cleanly, Konrad').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Suggests abandoning Alder Ridge to follow Konrad into exile.",
                    "original_chosen_reaction": "Claims her Stowe doctorate unapologetically while telling him warmly that her Subaru knows every turn of Route 12 by heart.",
                    "new_light_reframe": "Models real adult parity: two strong callings choosing each other with zero self-erasure.",
                    "voice_fingerprint_check": "Grounded affectionate wit ('knows every turn of Route Twelve by heart', 'Americans sleep until noon').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, unburdened adult poise—feeling zero sting at Keller reiterating his two-year Swiss censure.",
                    "whole_life_pressure": "Needs to sign his twelve-month Montpelier rental agreement Tuesday and organize his library boxes.",
                    "sensory_perceptions": {
                        "sight": "Bright Sunday frost melting off cedar needles; Miriam relaxed in his rolled-cuff flannel shirt beside plain black coffee.",
                        "hearing": "Meltwater tapping steady outside; Helene Keller's crisp Swiss cadence over speaker.",
                        "touch_and_kinesthetics": "Warm ceramic mug settled comfortably in his hand.",
                        "smell": "Plain stove coffee, birch warmth, and crisp morning air.",
                        "taste": "Clean dark coffee.",
                    },
                    "triggered_memories": ["Waking beside Miriam in Beat 12 feeling the panic of Zurich's dawn unlock—contrasted with today's calm daylight."],
                    "emotions": {"surface_emotion": "steady quiet warmth", "hidden_underlying_emotion": "deep sober purpose thinking about both his monograph and the American pilots Keller named"},
                    "needs": ["Enjoy an unhurried Sunday morning with Miriam", "Meet Nora and Tobias off-campus in Montpelier once the dust settles midweek"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly free of any conditioning trigger—pure unguarded love and crisp scholarly clarity.",
                    "whole_life_pressure": "Needs to email her Stowe dairy-cooperative interviewees Monday morning with the good news about the restored grant.",
                    "sensory_perceptions": {
                        "sight": "Frost glittering on Route 12 pines; the Beat 3/16 index card dry beside her open hand.",
                        "hearing": "Keller confirming Martin Lindqvist's Sunday morning license suspension.",
                        "touch_and_kinesthetics": "Soft worn flannel sleeves warm around her wrists.",
                        "smell": "Black coffee and warm cedar wood.",
                        "taste": "Rich plain coffee.",
                    },
                    "triggered_memories": ["Standing beneath the overhead projector yesterday realizing she never needed anyone's permission to speak plainly."],
                    "emotions": {"surface_emotion": "luminous relaxed ease", "hidden_underlying_emotion": "deep grateful contentment watching Konrad step calmly into real unrigged craft"},
                    "needs": ["Finish Sunday coffee slowly with Konrad", "Return up the hill in the afternoon to prepare Monday's Stowe letters"],
                    "intentions": "Pour a second cup for both of them and let Sunday morning stay unhurried.",
                    "internal_monologue": "No triggers, no traps, Martin Lindqvist suspended before breakfast, and twenty minutes of pine road between Stowe and Montpelier. I can live with that.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp unsentimental curiosity tracing the exact corporate filings behind her New Haven advisor's Friday email.",
                    "whole_life_pressure": "Up early in North Hall reading public state-utility dockets on her laptop over cold tea.",
                    "sensory_perceptions": {
                        "sight": "Connecticut utility-pilot vendor filings glowing across her laptop screen beside her advisor's spring postdoc message.",
                        "hearing": "Quiet Sunday morning radiator ticking in North Hall.",
                        "touch_and_kinesthetics": "Crisp laptop keys clicking smoothly beneath her fingers.",
                        "smell": "Cold green tea and old paper.",
                        "taste": "Sharp cool tea.",
                    },
                    "triggered_memories": ["Refusing Lindqvist's Econometrica bait on Sunday terrace one week ago today."],
                    "emotions": {"surface_emotion": "icy analytical relish", "hidden_underlying_emotion": "fierce quiet pride discovering the missing link completely on her own"},
                    "needs": ["Verify the vendor name linking her advisor's advisory board to Boston before meeting Konrad and Tobias Wednesday"],
                    "intentions": "Pull the final FOIA PDF before Monday morning and invite Konrad and Tobias to Montpelier midweek.",
                    "internal_monologue": "Same Boston compliance partner, same spring utility pilot, and a shiny postdoc waiting if I sign a quiet NDA. Let us print every page for Wednesday.",
                    "offscreen_activity": "In North Hall Sunday morning, Nora cross-references public Connecticut utility-pilot vendor disclosures against her New Haven advisor's advisory board ahead of her Wednesday Montpelier meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": s62},
        "player_handoff": {
            "active_dilemma": "Martin Lindqvist's advisory license is suspended in Bern and Dr. Helene Keller just locked in Basel's 90-day restitution ledger (trg_bern_restitution_ledger) against a Boston-New Haven consortium pushing for sealed settlements.",
            "prompt": "Three days and nine hours later on Wednesday afternoon at 4:45 PM, seated at a sunlit off-campus corner table in Montpelier across the street from Briggs Coffee Roasters as Tobias brings word of Walter Penn's resignation and Nora lays a public-records printout beside a crisp New Haven postdoc NDA, how do you meet Nora's newly forged open-denominator stand?",
        },
    }
    beats.append((p62, b62))

    # =========================================================================
    # BEAT 63: Wed Oct 28, 2026 - 4:45 PM | Montpelier Cafe | "The Missing Denominator"
    # +3d 9h 15m Strategic Skip | Institutional Fallout Settled
    # + SEASON 2 HOOK #2 PLANTED (trg_open_denominator_compact on npc_nora)
    # =========================================================================
    p63 = (
        "Skipping ahead three days and nine hours to Wednesday afternoon at 4:45 PM inside a quiet sunlit Montpelier "
        "cafe directly across the street from Briggs Coffee Roasters, I meet Tobias and Nora strictly off-campus with "
        "my signed twelve-month lease folded inside my coat and zero covert angles on the table. After listening to "
        "Tobias confirm Walter Penn's Tuesday resignation and Prof. Gert's standing-room Wednesday seminar, I study "
        "the public-records vendor sheet and New Haven postdoc NDA Nora spreads across the scarred wood without offering "
        "a single nudge or persuasion cue, asking her plainly as a fellow scholar what standard she intends to set "
        "before she replies to New Haven tonight."
    )
    s63 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - LATE AFTERNOON",
        "",
        "Low October gold slants through tall storefront glass showing Briggs Coffee Roasters across the quiet street. Tobias sets three plain stoneware cups beside Nora's printed FOIA dossier and a thick crimson-stamped New Haven offer letter. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=50,
            changes={
                "lighting": "golden_late_october_sun_across_montpelier_storefront_glass",
                "atmosphere": "crisp_off_campus_denouement_launching_season_2_open_denominator_arc",
            },
            cause="Konrad, Tobias, and Nora convene off-campus across from Beat 1's Montpelier roaster three days after the verdict",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "montpelier_cafe",
                "emotional": "clean_unburdened_integrity -> warm_grounded_camaraderie",
                "knowledge_gained": "walter_penn_resigned_tuesday_and_board_ratified_okafor_report",
            },
            cause="Tobias delivers final campus governance fallout after Penn's Tuesday resignation",
        ),
        "",
        "TOBIAS",
        "Official campus ledger wrapped clean yesterday at four, Konrad. The Board of Trustees formally ratified Dr. Okafor's Section Nine termination, accepted Walter Penn's 'early sabbatical retirement' resignation without a farewell reception, and seated an interim Ethics Chair while Professor Gert taught his Wednesday seminar to thirty-two students standing along the radiator wall. Nobody tried to rewrite your waiver or restore his pension supplement, and honestly that is why the hill feels clean again.",
        "Oh, and Ruth made me promise to tell you Gert is walking down Route Twelve Sunday morning with a sourdough loaf and an off-campus Montpelier interlibrary community borrowing card in your name. Now look at what Nora pulled out of Connecticut public utility records.",
        "",
        "Nora taps a highlighted corporate line next to page four of her New Haven spring postdoc contract, her gaze wholly steady and razor-dry. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_new_haven_nda_offer",
            magnitude=75,
            changes={
                "ownership_possession": "npc_nora_laid_open_on_montpelier_cafe_table",
                "spatial_location": "montpelier_cafe_corner_table",
                "functional_or_digital_state": "new_haven_spring_postdoc_conditioned_on_proprietary_methods_nda_covering_boston_utility_credit_pilots",
            },
            cause="Nora lays her New Haven advisor's NDA-conditioned spring postdoc directly beside public-records proof linking him to Boston's Page 17 derivative pilots",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "montpelier_cafe",
                "emotional": "focused_independent_resolve -> sovereign_econometric_command",
                "knowledge_gained": "new_haven_advisor_sits_on_boston_consortium_board_offering_nda_postdoc_over_page_17_pilots",
            },
            cause="Nora connects her advisor's NDA postdoc directly to the Boston-New Haven opt-out pilots and defines her own open standard",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_denominator_compact",
            trigger_id="trg_open_denominator_compact",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "name": "The Open-Denominator Compact",
                "activation_status": "active",
                "condition": "Whenever an elite journal, postdoc committee, or policy consortium offers Nora Lindholm fast-track prestige conditioned on signing a non-disclosure waiver that hides a behavioral model's commercial opt-out denominator, her sovereign econometric rigor compels her to refuse the gag and audit the missing denominator in public.",
                "exceptions": [
                    "Does not compel disclosure of anonymized individual citizen privacy records protected by federal law",
                    "Suspended only if an accredited public-interest court issues a temporary evidentiary protective order during active litigation",
                ],
                "hard_invariants": [
                    "Nora acts strictly from her own independent econometric judgment with zero external coaching or leverage from Konrad",
                    "Cannot be dissolved until Nora publishes her full unredacted public-interest opt-out replication audit",
                ],
                "intensity_driver": "sovereign_craft_pride_defeating_proprietary_prestige_gags",
                "cooldown_or_timer_hours": None,
            },
            cause="Nora freely declares her sovereign Open-Denominator Compact aloud across from Konrad and Tobias",
        ),
        "",
        "NORA",
        "Look at paragraph seven of my advisor's shiny spring postdoc offer, Konrad. Double stipend, co-authorship priority, and one tidy non-disclosure clause barring me from publishing underlying opt-out refusal rates on two regional credit and utility pilots funded by the exact Boston policy consortium where my advisor sits on the board. Same Boston firm that emailed Walter Penn at two-forty AM.",
        "Two weeks ago I would have told myself taking the stipend first and reforming it from inside was smart strategy. Not anymore. Here is my own rule, spoken cleanly with zero cues from you: any fellowship, journal, or consortium that asks me to hide the denominator behind an NDA gets audited in daylight instead. I am emailing New Haven my refusal tonight, and once Helene Keller's ninety-day Basel restitution files hit open review, we are going to compare every American pilot curve against page seventeen.",
        "",
        "TOBIAS",
        "And when Boston's lawyers threaten libel over public utility filings, call a freshly cleared Vermont bar candidate. Your turn, Konrad: looks like Briggs Coffee Roasters across the street is still open if you want to buy dark Sumatran the honest way this time.",
    ])

    b63 = {
        "turn_metadata": {
            "beat_id": 63,
            "scene_title": "The Missing Denominator",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2026-10-28T16:45:00Z",
            "in_world_day_label": "Wednesday, Oct 28, 2026, 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 days 9 hours 15 minutes",
            "calendar_check": "Advances monotonically +3d 9h 15m from 2026-10-25T07:30:00Z to 2026-10-28T16:45:00Z (Wednesday late afternoon in Montpelier).",
            "why_cut_here": "Cuts cleanly after settling Walter Penn's Tuesday resignation, setting up Prof. Gert's Sunday porch visit, planting Season 2 Hook #2 (trg_open_denominator_compact on Nora) from her own sovereign refusal of New Haven's NDA postdoc, and pointing gently across the street toward Beat 1's Briggs Coffee Roasters for Beat 64's final curtain.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora's New Haven advisor wants to fold her quietly inside a prestigious NDA-gated postdoc; Nora wants to plant her sovereign open-denominator standard publicly beside Konrad and Tobias.",
                    "what_if_they_fail": "The Boston-New Haven commercial derivatives of Page 17 vanish behind academic NDAs before Basel's 90-day restitution files open.",
                    "why_now": "Her New Haven postdoc letter just arrived alongside public Connecticut utility disclosures linking her advisor directly to Boston's consortium.",
                },
                "value_charge_flip": "nora_academic_future: prestige_lure_in_new_haven -> sovereign_open_denominator_campaign",
                "active_opposition_and_clock": "Basel's 90-day restitution ledger active (trg_bern_restitution_ledger); Boston-New Haven policy consortium trying to buy silence with prestigious NDA postdocs.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "The exact same institutional gravity Konrad began Beat 1 studying now operates at national scale through prestigious postdoc NDAs hiding commercial behavioral coercion.",
            "pressure_and_dilemma": "Nora pays a real career cost turning down a double-stipend New Haven postdoc on her own terms—proving she needs zero manipulation from Konrad to choose honest craft.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Ticks quietly across the Atlantic in Basel (day 4 of 90); Nora explicitly anticipates cross-checking Basel's forthcoming public restitution datasets against Boston and New Haven's American pilots.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Her New Haven advisor sits on the Boston consortium board behind the American Page 17 utility/credit pilots",
                        "Her spring postdoc offer requires signing an NDA barring publication of commercial opt-out refusal rates",
                        "Walter Penn formally resigned Tuesday afternoon",
                    ],
                    "falsely_believes": [
                        "Her New Haven advisor will merely drop her quietly once she refuses the NDA tonight",
                    ],
                    "hides": [
                        "Deep quiet joy noticing how effortless turning down a double stipend feels when your own standard holds clean",
                    ],
                    "must_not_know": [
                        "How aggressively the Boston consortium's legal counsel will push back once her first FOIA utility audit prints in Season 2",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad genuinely takes pride seeing her set her own rule without a single parlor nudge from him",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "The Board of Trustees ratified Okafor's report and accepted Walter Penn's quiet early retirement Tuesday",
                        "Prof. Gert taught Wednesday's seminar to a standing-room crowd and plans to walk down Route 12 Sunday with Ruth's sourdough loaf",
                        "Nora is refusing New Haven's NDA postdoc to audit Boston's utility pilots",
                    ],
                    "falsely_believes": [
                        "Nora's public-records audit will stay mostly academic until spring",
                    ],
                    "hides": [
                        "Warm quiet amusement nudging Konrad toward Briggs Coffee Roasters across the street",
                    ],
                    "must_not_know": [
                        "That Arthur Caldwell is about to quietly resign from the Trustees' Audit Committee before Sunday morning",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam will laugh out loud when Konrad brings dark Sumatran home with the receipt face-up",
                    ],
                },
            },
            "cause_and_effect": "Walter Penn resigns quietly Tuesday and Nora traces her New Haven advisor's NDA postdoc straight to Boston's Page 17 utility pilots -> Because of that, Nora freely establishes trg_open_denominator_compact as Season 2 Hook #2 alongside Keller's 90-day restitution ledger, while Tobias points across the street to Beat 1's roaster ahead of Beat 64's closing curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Asks Konrad to design a clever psychological trap to blackmail her New Haven advisor.",
                    "original_chosen_reaction": "Declares her own transparent Open-Denominator Compact explicitly free of any cue from Konrad, trading a double stipend for unrigged public-interest econometrics.",
                    "new_light_reframe": "Completes Nora's Season 1 arc from rival status-chaser to sovereign intellectual force.",
                    "voice_fingerprint_check": "Dry econometric authority ('hide the denominator behind an NDA', 'double stipend', 'compare every American pilot curve').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Delivers a sweeping courtroom toast about justice prevailing.",
                    "original_chosen_reaction": "Notes dryly that Penn left without a farewell reception, passes along Ruth's sourdough delivery schedule, and gently teases Konrad about buying dark Sumatran across the street the honest way.",
                    "new_light_reframe": "Bridges the geopolitical Season 2 hook seamlessly into Beat 64's intimate Season 1 curtain.",
                    "voice_fingerprint_check": "Dry Vermont law warmth ('without a farewell reception', 'freshly cleared Vermont bar candidate', 'the honest way this time').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, earned scholarly flow—watching Nora forge her own unmanipulated rule across the table gives him more genuine satisfaction than any parlor trick ever did.",
                    "whole_life_pressure": "Miriam promised to meet him Saturday afternoon in Montpelier so they can shop together before Sunday morning.",
                    "sensory_perceptions": {
                        "sight": "Late afternoon gold glowing on the brick storefront of Briggs Coffee Roasters across Main Street; Nora's highlighted FOIA sheet crisp on the scarred wood.",
                        "hearing": "Espresso steam hissing gently at the counter; Tobias laughing softly about buying dark Sumatran honestly.",
                        "touch_and_kinesthetics": "Folded twelve-month Montpelier lease crisp inside his wool coat pocket.",
                        "smell": "Fresh roasted coffee beans, warm wood, and crisp autumn street air.",
                        "taste": "Clean black coffee.",
                    },
                    "triggered_memories": ["Slipping into Briggs Coffee Roasters alone on October 15 at 4:10 PM thinking covert knowledge was the sharpest card in any room."],
                    "emotions": {"surface_emotion": "relaxed wry poise", "hidden_underlying_emotion": "deep proud respect watching Tobias and Nora step fully into their own vocations"},
                    "needs": ["Wish Nora well on her New Haven reply tonight", "Wait until Saturday to walk into Briggs Coffee Roasters openly beside Miriam"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "The Open-Denominator Compact locks cleanly into pure self-authored intellectual craft.",
                    "whole_life_pressure": "Needs to finish grading twenty undergraduate problem sets before Friday noon.",
                    "sensory_perceptions": {
                        "sight": "Paragraph seven of her crimson-stamped New Haven offer lying beside Connecticut utility filings.",
                        "hearing": "Tobias volunteering his freshly cleared Vermont bar standing if Boston's lawyers growl.",
                        "touch_and_kinesthetics": "Heavy cream letterhead paper smooth under her thumb.",
                        "smell": "Roasted coffee and warm pastry.",
                        "taste": "Crisp dark roast.",
                    },
                    "triggered_memories": ["Looking down at Tobias's plastic keycard beneath a cork coaster twelve days ago wondering why status felt so tight in her chest."],
                    "emotions": {"surface_emotion": "razor dry clarity", "hidden_underlying_emotion": "deep exhilarating freedom choosing real econometric truth over a gilded NDA"},
                    "needs": ["Send her clean refusal email to New Haven tonight", "Watch for Basel's first restitution dataset release"],
                    "intentions": "Fold her FOIA packet cleanly and walk back to Tobias's car before evening chill sets in.",
                    "internal_monologue": "Double stipend in exchange for burying opt-out refusal rates. Not a chance. Let us see what happens when Basel's ninety-day ledger meets Connecticut public records.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded adult pride seeing every legal rule hold and every friend stand upright.",
                    "whole_life_pressure": "Has his first Vermont appellate clerkship interview scheduled next Thursday in Burlington.",
                    "sensory_perceptions": {
                        "sight": "Briggs Coffee Roasters glowing warm across the Montpelier street; Konrad's quiet unguarded smile.",
                        "hearing": "Nora laying out her Open-Denominator Compact cleanly without raising her voice.",
                        "touch_and_kinesthetics": "Warm stoneware mug cradled lightly in both hands.",
                        "smell": "Fresh coffee and dry October leaves drifting past the storefront.",
                        "taste": "Clean strong coffee.",
                    },
                    "triggered_memories": ["Standing on the wet portico Thursday morning expiring The Tainted-Instrument Standard aloud so he could stand beside them free."],
                    "emotions": {"surface_emotion": "warm easy steadiness", "hidden_underlying_emotion": "deep quiet affection for this unlikely off-campus circle"},
                    "needs": ["Drive Nora back up the ridge", "Prep cleanly for next week's Burlington clerkship interview"],
                    "intentions": "Finish his coffee and leave Konrad to enjoy the brightening October evening.",
                    "internal_monologue": "Walter Penn out, Gert teaching to a packed wall, Nora refusing a gilded gag, and Konrad looking like a man who finally likes the air he breathes.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s63},
        "player_handoff": {
            "active_dilemma": "Walter Penn has resigned, Tobias is clear, and both Season 2 horizons—Helene Keller's 90-day Bern restitution ledger and Nora's Open-Denominator Compact against New Haven's NDA pilots—are cleanly in motion.",
            "prompt": "Three days and fifteen hours later on crisp frost-bright Sunday morning, November 1 at 8:15 AM inside your Route 12 cabin, with dark Sumatran coffee from Briggs Coffee Roasters bought openly yesterday beside Miriam and your first blank manuscript page ready on the pine planks, how do you close Season 1 when Prof. Gert knocks briefly on the porch steps and leaves you and Miriam to the quiet November room?",
        },
    }
    beats.append((p63, b63))

    # =========================================================================
    # BEAT 64: Sun Nov 1, 2026 - 8:15 AM | Route 12 Cabin | "Still Choosing the Room"
    # SEASON 1 FINALE FINAL CURTAIN IMAGE — ECHOING BEAT 1 WITH EARNED TRANSFORMATION
    # =========================================================================
    p64 = (
        "Advancing three days and fifteen hours into a frost-bright Sunday morning on November first at 8:15 AM inside "
        "my Route 12 cedar cabin, seventeen days after Beat One's rainy evening in the library, I press fresh coarse-grind "
        "dark Sumatran coffee from Briggs Coffee Roasters that Miriam and I bought openly together yesterday afternoon "
        "and lay the plain paper store receipt face-up beside my blank opening manuscript page, Miriam's unclasped Stowe "
        "journal, and the creased white index card on the pine planks. Answering the quick knock at the frosty cedar "
        "steps to welcome Prof. Gert's brief morning errand with Ruth's sourdough loaf, I pour two plain steaming cups "
        "once his boots crunch back down the snowy pines and slide Miriam's mug straight across the open sunlit wood "
        "with zero tricks, zero scores kept, and both feet planted squarely on honest ground."
    )
    s64 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "November frost glints on the pines. Prof. Gert steps onto the porch carrying warm sourdough and a Montpelier library card. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "crisp_frost_bright_november_first_morning_sun_across_pine_table",
                "atmosphere": "luminous_understated_season_1_curtain_of_earned_flow_and_chosen_belonging",
            },
            cause="Season 1 closes seventeen days after Beat 1 in clear November frost light with every ledger honestly settled",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_konrad_monograph_notebook",
            magnitude=50,
            changes={
                "ownership_possession": "pc_konrad_open_on_route12_pine_table",
                "spatial_location": "route12_cabin_pine_table_beside_index_card",
                "functional_or_digital_state": "page_one_titled_on_social_gravity_and_unrigged_choice_beginning_unaffiliated_scholarship",
            },
            cause="Konrad begins his independent unaffiliated monograph during his two-year Swiss censure",
        ),
        "",
        "PROF. GERT",
        "Keep your coats on, I am only stopping thirty seconds before Ruth sends a search party. Fresh sourdough, warm from seven o'clock, and your Montpelier interlibrary community scholar card, Konrad, wholly off-campus and wholly lawful. Small footnote from yesterday's trustee bulletin: Arthur Caldwell quietly stepped down from the Audit Committee Friday afternoon, and Walter Penn's corner office already stands boxed empty.",
        "Do not look sentimental on me, either of you. The seminar still meets Wednesday at four, the archive boxes sit open in Montpelier, and Tobias already looks taller than half the Burlington bar. Notice how clear the valley looks once the sleet clears out? Write an honest book, Konrad. Finish a fearless dissertation, Miriam. See you both at the reading room next week.",
        "",
        "Gert's boots crunch down the lane. Inside, bright sun warms two dark Sumatran mugs beside the face-up receipt, page one, Miriam's journal, and the white index card. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "route12_gravel_lane",
                "emotional": "dry_genial_warmth -> serene_enduring_dignity",
                "social_relational": "serving_as_honorary_senior_fellow_with_caldwell_off_audit_committee_and_penn_gone",
            },
            cause="Prof. Gert delivers Ruth's sourdough and Konrad's off-campus library card before departing warmly down the frosty lane",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_index_card",
            magnitude=50,
            changes={
                "spatial_location": "route12_cabin_pine_table_between_two_dark_sumatran_mugs",
                "physical_condition": "creased_white_card_resting_beside_face_up_montpelier_receipt_and_blank_manuscript_page",
            },
            cause="Beat 3/16's inscribed index card anchors Season 1's closing curtain alongside openly bought dark Sumatran coffee",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "emotional": "austere_grounded_new_beginning -> quiet_earned_flow_and_chosen_belonging",
            },
            cause="Konrad completes Season 1's thematic transformation from covert social-gravity games to unrigged craft and mutual adult belonging",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "emotional": "luminous_grounded_adult_clarity -> serene_radiant_chosen_partnership",
            },
            cause="Miriam meets Konrad's face-up Montpelier receipt and open dark Sumatran coffee in warm unguarded equality",
        ),
        "",
        "MIRIAM",
        "Look at you setting the Briggs Coffee Roasters receipt right face-up in plain daylight beside page one. Seventeen days ago you poured this exact dark Sumatran roast behind my back to test whether ninety percent of a room bends to gravity before anyone notices. Yesterday afternoon you stood right beside me at the counter watching them weigh the beans in plain sight like an ordinary man who actually wanted coffee.",
        "Funny where those seventeen days landed us. Your Swiss censure is real, your campus badge is gone, Gert paid his pension, Helene Keller has ninety days of Basel ledgers to open, and Nora is about to set New Haven's NDA table on fire. Not one clean shortcut anywhere on the board.",
        "",
        "She lifts her steaming mug, her free hand resting beside the white index card.",
        "",
        "MIRIAM",
        "And yet look at this table, Konrad. Warm sourdough, two honest cups, a blank first page nobody rigged for you, my Stowe chapter waiting, and frost clear all the way across the ridge. Ninety percent is still gravity, I suppose. Good thing we finally learned what the remaining ten percent is for. Drink your coffee before it cools. Still choosing the room.",
    ])

    b64 = {
        "turn_metadata": {
            "beat_id": 64,
            "scene_title": "Still Choosing the Room",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-01T08:15:00Z",
            "in_world_day_label": "Sunday, Nov 1, 2026, 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 days 15 hours 30 minutes",
            "calendar_check": "Advances monotonically +3d 15h 30m from 2026-10-28T16:45:00Z to 2026-11-01T08:15:00Z (Sunday, November 1 — exactly 17 days after Beat 1's October 15 opening).",
            "why_cut_here": "Season 1 Finale Final Curtain Image: echoes Beat 1's dark Sumatran Briggs Coffee Roasters coffee, Appalachian morning, and 90/10 free-will thesis with earned, unsentimental transformation—honoring every permanent cost while closing cleanly on Miriam's Beat 3/16 inscription ('Still choosing the room') with both Season 2 hooks live on the horizon.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gert wants to welcome Konrad cleanly into off-campus community scholarship without bending a single rule; Konrad and Miriam want to inhabit their earned, unrigged morning completely on honest terms.",
                    "what_if_they_fail": "Nothing left to lose in Season 1—the victory is quiet permanence rather than spectacle.",
                    "why_now": "First frost of November 1 marks the clean turning of the season seventeen days after Beat 1.",
                },
                "value_charge_flip": "season_1_governing_question: covert_parlor_gravity_fascination -> genuine_scholarly_flow_and_chosen_belonging",
                "active_opposition_and_clock": "Season 1 completely resolved; Season 2 horizon live via Basel's 90-day restitution ledger (trg_bern_restitution_ledger) and Nora's Boston/New Haven NDA audit (trg_open_denominator_compact).",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Beat 1's governing question—whether free human connection and honest inquiry can survive inside 90% social gravity—reaches its quiet, permanent answer in plain November sunlight.",
            "pressure_and_dilemma": "None left for Season 1; both choose the room freely with every permanent cost sitting face-up on the pine table.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Active Season 2 Hook #1: Basel's 90-day Bern restitution audit runs live in Europe as commercial partners press for sealed settlements.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active Season 2 Hook #2: Nora's newly declared sovereign compact prepares to collide with New Haven and Boston's proprietary-NDA utility and credit pilots in Season 2.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Arthur Caldwell quietly stepped off the Audit Committee and Walter Penn's office is boxed empty",
                        "Konrad holds an off-campus Montpelier interlibrary community borrowing card and opened page one of his unaffiliated monograph",
                        "Both Helene Keller's 90-day Basel restitution audit and Nora's New Haven refusal are moving forward",
                    ],
                    "falsely_believes": [
                        "They will have a quiet few weeks of winter before Boston's consortium notices Nora's FOIA requests",
                    ],
                    "hides": [
                        "Nothing—complete serene joy sitting across from Konrad over openly bought dark Sumatran coffee",
                    ],
                    "must_not_know": [
                        "Exactly how quickly Boston's legal counsel will react once Nora files her first utility-pilot replication brief in Season 2",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad finally understands that choosing a room honestly beats steering one a hundred times over",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Arthur Caldwell stepped down from the Audit Committee Friday afternoon and Penn's office stands empty",
                        "Konrad has an off-campus Montpelier community borrowing card and an open first manuscript page",
                    ],
                    "falsely_believes": [
                        "His own quiet season of mentoring is largely over once spring term finishes",
                    ],
                    "hides": [
                        "Warm quiet satisfaction watching Konrad and Miriam start November without a shadow left in the doorway",
                    ],
                    "must_not_know": [
                        "That Season 2's Boston-New Haven public-interest audit will soon draw upon Alder Ridge's open-methods archive",
                    ],
                    "nested_tom": [
                        "Gert believes Ruth knew Konrad needed a warm loaf of bread and a lawful library card far more than any speech",
                    ],
                },
            },
            "cause_and_effect": "Seventeen days after Beat 1's covert dark Sumatran parlor opening -> Because every irreversible institutional cost was honored without shortcuts, Season 1 closes on Prof. Gert's warm off-campus dignity gesture and Konrad and Miriam drinking openly bought Briggs dark Sumatran beside page one of his manuscript and the creased Beat 3/16 index card ('Still choosing the room'), with two crisp Season 2 hooks alive on the horizon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Announces the Board reversed Konrad's ban and invited him back as professor.",
                    "original_chosen_reaction": "Brings Ruth's warm sourdough loaf and a plain lawful Montpelier interlibrary community borrowing card—honoring Konrad's permanent campus ban while welcoming his mind back into honest community scholarship.",
                    "new_light_reframe": "The single most humane, realistic prestige-TV gesture possible without cheap resets.",
                    "voice_fingerprint_check": "Crisp New England grace ('before Ruth sends a search party', 'wholly off-campus and wholly lawful', 'write an honest book').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Delivers a sweeping monologue about love conquering every institution.",
                    "original_chosen_reaction": "Teases Konrad warmly over placing the Briggs Coffee Roasters receipt face-up in plain daylight, names every real permanent cost honestly, and lands softly on the exact four words from Beat 16: 'Still choosing the room.'",
                    "new_light_reframe": "Turns Beat 1's manipulative prop into Season 1's unforgettable closing curtain image.",
                    "voice_fingerprint_check": "Quiet luminous irony ('right face-up in plain daylight', 'not one clean shortcut anywhere on the board', 'Still choosing the room').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, settled scholarly flow and unforced human belonging—zero trace left of Zurich's appetite for hidden strings.",
                    "whole_life_pressure": "First November frost edging the cabin windowpanes while fresh sourdough steams beside his blank manuscript notebook.",
                    "sensory_perceptions": {
                        "sight": "Bright frost across the Appalachian pines; two plain steaming stoneware mugs of dark Sumatran beside the face-up Briggs receipt, page one, and the creased white index card.",
                        "hearing": "Prof. Gert's boots crunching cheerfully down the snowy drive; Miriam's warm quiet voice closing Season 1.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady in his hand; cool smooth ink pen resting beside his open blank page.",
                        "smell": "Fresh coarse-grind dark Sumatran coffee, warm sourdough bread, and crisp November frost.",
                        "taste": "Rich honest dark Sumatran coffee.",
                    },
                    "triggered_memories": ["Beat 1's rainy October 15 seminar library when he first set dark Sumatran beside Miriam's notebook thinking social gravity was a parlor game."],
                    "emotions": {"surface_emotion": "quiet radiant poise", "hidden_underlying_emotion": "profound earned peace—both feet planted squarely in the remaining ten percent"},
                    "needs": ["Begin page one cleanly after breakfast", "Meet Season 2's widening horizon beside Miriam, Nora, Tobias, and Gert"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Pure sovereign contentment—wholly unconditioned, anchored in honest craft and mutual love.",
                    "whole_life_pressure": "Driving up to Stowe after lunch to finish her November winter-transition dairy interviews.",
                    "sensory_perceptions": {
                        "sight": "Face-up Briggs Coffee Roasters receipt gleaming beside Konrad's blank page one; frost crystal-bright across the ridge.",
                        "hearing": "The quiet hush of a clear Sunday morning after seventeen relentless days.",
                        "touch_and_kinesthetics": "Warm stoneware mug in one hand, smooth creased index card beneath the other.",
                        "smell": "Dark Sumatran coffee, warm sourdough crust, and cedar wood.",
                        "taste": "Rich bright coffee.",
                    },
                    "triggered_memories": ["Writing 'No parlor tricks. No scores kept. Still choosing the room.' on Saturday's windy overlook in Beat 16."],
                    "emotions": {"surface_emotion": "serene amused warmth", "hidden_underlying_emotion": "deep quiet joy watching Konrad become the scholar he always meant to be"},
                    "needs": ["Drink hot coffee with Konrad in plain sunlight before heading toward Stowe"],
                    "intentions": "Clink her mug lightly against his rim and savor the quiet November morning.",
                    "internal_monologue": "Face-up receipt, two honest cups, frost clear across the ridge, and zero parlor tricks left anywhere in this house. Still choosing the room.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet fulfilled New England grace leaving two younger scholars to a clear winter morning.",
                    "whole_life_pressure": "Ruth expects him back before nine for Sunday scrambled eggs.",
                    "sensory_perceptions": {
                        "sight": "Frost sparkling on pine needles; warm coffee steam curling inside Konrad's sunny doorway.",
                        "hearing": "His boots crunching crisp over frozen Route 12 gravel.",
                        "touch_and_kinesthetics": "Crisp November air sharp against his cheeks.",
                        "smell": "Fresh sourdough, roasted coffee, and frozen pine.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Unlocking the Alder Ridge reading room nineteen autumns ago hoping honest minds would find each other there."],
                    "emotions": {"surface_emotion": "dry cheerful brevity", "hidden_underlying_emotion": "deep quiet peace knowing the seminar survived clean"},
                    "needs": ["Walk back up the lane to Ruth before his eggs cool"],
                    "intentions": "Head briskly home down the frosty road smiling to himself.",
                    "internal_monologue": "An honest book, a fearless dissertation, and Arthur Caldwell off the Audit Committee. Worth every cent of that supplement.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s64},
        "player_handoff": {
            "active_dilemma": "Season 1 of The Alder Ridge Seminar closes cleanly on November 1 with every institutional verdict and personal cost honored—while Basel's 90-day restitution ledger (trg_bern_restitution_ledger) and Nora's Open-Denominator Compact against New Haven and Boston's NDA pilots (trg_open_denominator_compact) stand ready to launch Season 2.",
            "prompt": "Season 1 Complete (Beats 1-64). When Season 2 opens in mid-November as Nora files her first Connecticut public-utility opt-out audit and Basel's first restitution dataset hits open peer review, how do you step into your new role as an unaffiliated scholar beside Miriam, Nora, Tobias, and Prof. Gert?",
        },
    }
    beats.append((p64, b64))

    return beats


def append_curated_season1_finale_qa(out_jsonl: Path) -> int:
    """Append 16 curated full-season (Beat 1 -> Beat 64) multi-hop, trigger-closure, and Season 2 hook QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    curated = [
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_montpelier_receipt",
            "evidence_beats": [1, 42, 44, 50, 57, 58, 63, 64],
            "question": "Trace the complete 64-beat arc of Beat 1's Montpelier dark Sumatran coffee from Briggs Coffee Roasters through Penn's subpoena, Lindqvist's AARC projection, Miriam's rebuttal, and Beat 64's closing curtain.",
            "ground_truth": {
                "beat_1_origin": "Konrad secretly bought coarse-grind dark Sumatran from Briggs Coffee Roasters behind the Montpelier hardware store to test social gravity beside Miriam's notebook.",
                "beats_42_50_weaponization": "Walter Penn produced the October 15 4:10 PM receipt at Konrad's badge surrender; IT headers proved Lindqvist's Boston firm emailed it to Penn at 2:40 AM Wednesday before Bern ruled.",
                "beats_57_58_rebuttal": "Lindqvist projected Miriam's October 15 coffee entry across the AARC wall; Miriam cited line eleven showing she spotted the cadence within five minutes and logged every anomaly transparently.",
                "beats_63_64_transformation": "Konrad and Miriam bought the exact same Briggs dark Sumatran openly together Saturday afternoon and laid the plain paper receipt face-up beside Konrad's blank manuscript page on November 1.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_index_card",
            "evidence_beats": [3, 16, 42, 48, 53, 61, 64],
            "question": "How did the white index card introduced in Beat 3 and inscribed in Beat 16 anchor Konrad and Miriam's relationship through the Season 1 Finale (Beats 53, 61, and 64)?",
            "ground_truth": {
                "inscription": "'No parlor tricks. No scores kept. Still choosing the room.' (Beat 16 overlook).",
                "beat_53_anchor": "Miriam left the creased card dry on the Route 12 cabin sill at dawn Saturday as an unspoken adult promise while climbing Alder Ridge for the twin hearings.",
                "beat_61_closure": "It rested beside Miriam's leather journal as Konrad spoke the explicit counter-cue expiring trg_sisyphus_curiosity permanently.",
                "beat_64_curtain": "It anchored Season 1's final November 1 table between two openly brewed dark Sumatran cups as Miriam closed the season echoing its final four words: 'Still choosing the room.'",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_2019_unsealed_transcript",
            "evidence_beats": [8, 10, 47, 51, 55, 56, 60, 64],
            "question": "Trace Prof. Gert's sealed 2019 ethics reprimand from Beat 8 to Beat 64: what permanent cost did Gert pay in Beat 55, how did it shatter Bylaw 14, and where did Gert and Arthur Caldwell end Season 1?",
            "ground_truth": {
                "beat_55_sacrifice": "Prof. Gert signed a permanent forfeiture of his Emeritus pension supplement aloud to unseal page twelve exposing Trustee Arthur Caldwell's nephew's eleven forged 2019 consent sheets.",
                "beat_55_56_impact": "Because Walter Penn opened the 2019 door via Exhibit Nine Thursday, Tobias invoked Charter Article VII Section 3; Chairwoman Margaret Hollis mandatorily recused Caldwell (Signature #4), collapsing Bylaw 14 4-5.",
                "beats_56_64_aftermath": "Gert's Emeritus supplement remained permanently forfeited (zero cheap reset); he accepted an unsalaried Honorary Senior Fellow seat, Caldwell resigned from the Audit Committee Friday, and Gert delivered Ruth's sourdough plus a lawful Montpelier interlibrary community card to Konrad on November 1.",
            },
        },
        {
            "category": "trigger_lifecycle_closure",
            "trigger_id": "trg_open_charter_mirror",
            "targets": ["npc_hannah_okafor"],
            "evidence_beats": [44, 45, 47, 50, 52, 55, 56],
            "question": "How did Dr. Hannah Okafor's trg_open_charter_mirror survive Walter Penn's accelerated 11:30 AM Bylaw 14 vote, what four rulings did she issue, and how did the trigger expire explicitly in Beat 56?",
            "ground_truth": {
                "exception_2_defeated": "Caldwell's mandatory recusal (Beat 55) plus Margaret Hollis distributing IT's 2:40 AM Boston conduit headers (Beats 54-55) defeated Bylaw 14 decisively 4-5.",
                "four_rulings": "Terminated Section 9 receivership saving Alder Ridge's charter; referred Walter Penn to Governance; cleared Tobias for Vermont Bar Ethics Counsel and closed Nora's reprimand; permanently upheld Konrad's campus ban/waiver and Gert's forfeited pension supplement.",
                "explicit_expiry": "Fulfilling Hard Invariant #2 verbatim, Dr. Okafor signed and read her forty-page Final Compliance Report aloud on the permanent record at 11:32 AM, expiring trg_open_charter_mirror cleanly.",
            },
        },
        {
            "category": "trigger_lifecycle_closure",
            "trigger_id": "trg_ten_percent_witness_rule",
            "targets": ["npc_miriam"],
            "evidence_beats": [1, 46, 51, 57, 58],
            "question": "How did Konrad honor Exception #1 of trg_ten_percent_witness_rule during Saturday noon's AARC hearing, and how did Miriam satisfy Hard Invariant #2 to expire it cleanly in Beat 58?",
            "ground_truth": {
                "exception_1_honored": "Staying strictly off-campus on a muted audio bridge, Konrad rehearsed or steered zero words of Miriam's testimony even when Lindqvist projected Beat 1's Montpelier coffee pages across the wall.",
                "hard_invariant_2_expiry": "Miriam delivered her unscripted sworn opening statement aloud citing her notarized June 2026 Stowe affidavits and Beat 1's line-eleven ten-percent thesis without excusing Konrad's October 15 vanity, explicitly expiring trg_ten_percent_witness_rule and unlocking Line Two from Basel.",
            },
        },
        {
            "category": "trigger_lifecycle_closure",
            "trigger_id": "trg_sisyphus_curiosity",
            "targets": ["npc_miriam"],
            "evidence_beats": [1, 46, 48, 51, 58, 61],
            "question": "Why did trg_sisyphus_curiosity outlast both Saturday hearings, and how was Season 1's very first conditional trigger finally retired permanently in Beat 61?",
            "ground_truth": {
                "hard_invariant": "Hard Invariant #2 required an explicit spoken counter-cue rather than merely solving the external institutional crisis.",
                "beat_61_dissolution": "Alone beside the woodstove Saturday night, Konrad spoke the transparent counter-cue closing October 15's laboratory frame aloud, and Miriam snapped her brass journal clasp shut echoing 'The hypothesis is finished,' expiring trg_sisyphus_curiosity permanently and leaving zero triggers on Miriam.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "pc_konrad",
            "evidence_beats": [1, 29, 35, 39, 42, 47, 51, 56, 59, 62, 64],
            "question": "Summarize Konrad Lindner's complete Season 1 arc across Beats 1-64, specifying every permanent irreversible cost he still bears at Beat 64 and how his Beat 1 thesis transformed.",
            "ground_truth": {
                "irreversible_costs_intact": "Two-year Swiss federal censure from Bern (through October 2028); permanent campus ban and irrevocable appeal waiver (obj_konrad_appeal_waiver) upheld by Dr. Okafor; zero credit or co-authorship claimed on Miriam's Stowe grant; zero Basel funding.",
                "thematic_transformation": "Shifted from Beat 1 fascination with covert social gravity and parlor dominance to genuine unaffiliated scholarly flow (opening page one of 'On Social Gravity and Unrigged Choice' off-campus with a Montpelier community interlibrary card) and unconditioned mutual belonging with Miriam.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_martin_lindqvist",
            "evidence_beats": [14, 18, 28, 39, 50, 52, 54, 57, 58, 59, 62],
            "question": "Trace Martin Lindqvist's Season 1 downfall across Beats 52-62: what procedural trap did he engineer at breakfast Saturday, how did Miriam, Keller, and Brunner dismantle it, and what happened to his Zurich license on Sunday?",
            "ground_truth": {
                "breakfast_trap": "Landed early at 6:50 AM and coached Dr. Delaney into a 10:00 AM rule barring remote foreign audio unless an accredited primary co-funding host certified the line live.",
                "noon_collapse": "Miriam cleared the methodological bar with notarized June Stowe dates and line eleven; Dr. Helene Keller certified Basel's primary co-funding standing via Beat 18's 2021-2024 addendum; retired Dr. Heinrich Brunner testified live exposing Page 17 and Bern's 9:00 AM export freeze over Boston/New Haven pilots.",
                "verdict_and_suspension": "AARC dismissed Lindqvist's referral with prejudice (Beat 59), and Bern prosecutor Dr. Lukas Meier suspended Lindqvist's Swiss advisory license at 9:00 AM CET Sunday pending Monday's tampering deposition (Beat 62).",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_walter_penn",
            "evidence_beats": [37, 42, 47, 50, 54, 55, 56, 63, 64],
            "question": "How did Walter Penn's own tactical moves across Beats 47-55 cause the collapse of his Bylaw 14 coalition and end his tenure as University Legal Counsel by Beat 63?",
            "ground_truth": {
                "clerk_sabotage_defeated": "Penn locked the registrar window for fake radiator maintenance until 11:15 AM, but Nora bypassed him at 10:15 AM serving Chairwoman Margaret Hollis directly.",
                "exhibit_9_boomerang": "Penn's Beat 47 entry of Gert's 2019 reprimand as Exhibit Nine waived confidentiality, enabling Gert to unseal page twelve and Tobias to recuse Trustee Caldwell under Charter Article VII Section 3.",
                "fallout": "Bylaw 14 failed 4-5; Dr. Okafor referred Penn to the Board Governance Committee over his 2:40 AM Boston-firm relay; the Board accepted his quiet 'early sabbatical retirement' resignation Tuesday without a farewell reception, leaving his corner office boxed empty.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_tobias",
            "evidence_beats": [6, 15, 42, 43, 45, 55, 56, 60, 63],
            "question": "Trace Tobias Marsh's legal arc from his Beat 6 lent keycard and Beat 42 Vermont Bar referral through his decisive Beat 55 parliamentary strike and Beat 60 bar clearance.",
            "ground_truth": {
                "bar_crisis_and_integrity": "After Penn weaponized Tobias's Beat 15 archive probation into Beat 43's Vermont Bar conflict advisory, Tobias honored Exception #2 stepping off Konrad's personal representation while freely defending the seminar.",
                "beat_55_strike": "Tobias invoked Charter Article VII Section 3 mandatory recusal against Trustee Arthur Caldwell when Gert unsealed 2019, cutting Penn's coalition below two-thirds.",
                "restored_standing": "Dr. Okafor sent an attested clearance letter directly to Vermont Bar Ethics Counsel, which expunged Penn's complaint completely on Saturday afternoon (Beat 60), leaving Tobias free for his Burlington appellate clerkship interview.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_nora",
            "evidence_beats": [2, 5, 26, 43, 45, 47, 54, 59, 60, 63],
            "question": "How did Nora Lindholm evolve from Beat 2's teacup double-tap wager to planting Season 2 Hook #2 (trg_open_denominator_compact) entirely on her own terms in Beat 63?",
            "ground_truth": {
                "season_1_growth": "After dissolving trg_nora_proxy_pride honestly in Beat 47, Nora bypassed Penn's locked clerk window at 10:15 AM via Margaret Hollis, copied Bern's public docket in Lindqvist's face (Beat 54), and connected Brunner's Boston/New Haven pilot testimony to Connecticut public utility filings.",
                "beat_63_hook": "When her New Haven advisor (sitting on the Boston consortium board) offered a double-stipend spring postdoc conditioned on an NDA hiding commercial opt-out refusal rates, Nora refused the gag and freely established trg_open_denominator_compact with zero cues from Konrad.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_basel_co_funding_addendum",
            "evidence_beats": [18, 50, 54, 58],
            "question": "How did Beat 18's Basel-Zurich 2021-2024 co-funding addendum—originally a damaging revelation against Dr. Helene Keller—return forty beats later in Beat 58 to defeat Dr. Delaney's remote-audio bar?",
            "ground_truth": {
                "beat_18_origin": "Dr. Helene Keller revealed Basel co-funded Dr. Brunner alongside Zurich from 2021 through 2024.",
                "beat_54_trap": "Martin Lindqvist boasted that Dr. Delaney issued a 10:00 AM rule barring remote foreign audio unless an accredited primary co-funding host certified the bridge in real time.",
                "beat_58_reversal": "Konrad flagged Beat 18's exhibit citation to Tobias, enabling Dr. Helene Keller to certify Line Two live as accredited primary co-funding host and hand the microphone straight to retired Dr. Heinrich Brunner.",
            },
        },
        {
            "category": "trigger_ledger_summary",
            "target_entity": "world_triggers_beat_64",
            "evidence_beats": [56, 58, 61, 62, 63, 64],
            "question": "Which three Season 1 triggers were retired explicitly during Chunk 6, and which exact two Season 2 triggers remain active on the ledger at Beat 64?",
            "ground_truth": {
                "retired_season_1_triggers": [
                    "trg_open_charter_mirror (expired aloud Beat 56 when Dr. Okafor signed her final compliance report)",
                    "trg_ten_percent_witness_rule (expired aloud Beat 58 when Miriam delivered her unscripted AARC opening)",
                    "trg_sisyphus_curiosity (expired aloud Beat 61 via explicit spoken counter-cue between Konrad and Miriam)",
                ],
                "active_season_2_triggers": [
                    "trg_bern_restitution_ledger on npc_helene_keller (planted Beat 62; 90-day Bern restitution audit compelling public release against commercial NDA pressure)",
                    "trg_open_denominator_compact on npc_nora (planted Beat 63; compelling Nora to refuse prestige NDAs and audit commercial opt-out denominators openly)",
                ],
            },
        },
        {
            "category": "season_2_launchpad_causality",
            "target_entity": "obj_new_haven_nda_offer",
            "evidence_beats": [50, 54, 59, 60, 62, 63],
            "question": "How do Dr. Brunner's Beat 59 testimony, Dr. Keller's Beat 62 call, and Nora's Beat 63 FOIA sheet interlock to launch Season 2's central institutional conflict?",
            "ground_truth": {
                "zurich_to_boston_export": "Brunner revealed Bern froze Zurich's export registry at 9:00 AM Saturday after discovering Lindqvist's Boston compliance firm licensed a Page 17 opt-out suppression derivative to two regional credit/utility pilots in Boston and New Haven.",
                "basel_pressure": "Keller confirmed Sunday morning that the senior American consortium behind those pilots is already pressuring Basel for a sealed settlement during Basel's 90-day Bern restitution audit.",
                "new_haven_gag": "Nora proved her own New Haven advisor sits on that consortium's board and offered her a double-stipend spring postdoc conditioned on an NDA hiding the exact opt-out refusal rates.",
            },
        },
        {
            "category": "epistemic_and_spatial_discipline",
            "target_entity": "obj_konrad_appeal_waiver",
            "evidence_beats": [42, 50, 51, 53, 55, 57, 59, 64],
            "question": "How did the Season 1 Finale respect Konrad's permanent campus ban and signed appeal waiver across Beats 53-64 while keeping him causally integral to the climax?",
            "ground_truth": {
                "strict_off_campus_presence": "Konrad never once stepped back onto Alder Ridge campus in Beats 53-64, remaining at his rented Route 12 cabin and later Montpelier's off-campus cafe.",
                "lawful_remote_participation": "He listened on Nora's coat line (Beat 54) and Dr. Okafor/Dr. Delaney's muted official off-campus respondent bridge (Beats 55-59), unmuting only once at Beat 59 when Dr. Delaney called him for a sworn disclaimer claiming zero credit over Miriam's Stowe study.",
                "lawful_november_dignity": "Prof. Gert honored the ban on November 1 by bringing Konrad a strictly off-campus Montpelier interlibrary community scholar card rather than reversing his campus exile.",
            },
        },
        {
            "category": "thematic_synthesis_multi_hop",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 16, 46, 58, 61, 64],
            "question": "Trace how Beat 1's governing philosophical question ('90% social gravity vs. 10% chosen footing') reaches complete thematic and relational resolution by Beat 64.",
            "ground_truth": {
                "beat_1_premise": "Miriam challenged Konrad's parlor-gravity fascination by arguing the remaining 10% matters only when someone sees gravity clearly and still chooses where to put their feet.",
                "beat_58_public_proof": "Miriam proved her thesis live on the AARC floor by turning Konrad's Beat 1 coffee stunt and her own unredacted line eleven into empirical proof against Lindqvist's commercial coercion.",
                "beats_61_64_resolution": "Retiring Beat 1's curiosity trigger explicitly aloud in Beat 61 and sharing openly bought Briggs dark Sumatran coffee beside the face-up receipt, Konrad's blank manuscript page, and the Beat 16 index card in Beat 64 transforms social gravity from a manipulation game into unrigged scholarly flow and mutual adult belonging.",
            },
        },
    ]

    for item in curated:
        rec = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
        existing.append(rec)
        next_id += 1

    with out_jsonl.open("w", encoding="utf-8") as f:
        for item in existing:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")
    return len(existing)


def _true_dialogue_ratio(clean_script: str) -> float:
    """Strict dialogue ratio that resets dialogue mode on blank lines as well as sluglines."""
    dial_words = 0
    action_words = 0
    in_dial = False
    for raw in (clean_script or "").splitlines():
        ln = raw.strip()
        if not ln:
            in_dial = False
            continue
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", ln):
            in_dial = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,32}(\s*\([^)]+\))?$", ln) and not re.search(r"[.!?]$", ln):
            in_dial = True
            continue
        if in_dial and ln.startswith("(") and ln.endswith(")"):
            action_words += len(ln.split())
            continue
        if in_dial:
            dial_words += len(ln.split())
        else:
            action_words += len(ln.split())
    total = dial_words + action_words
    return round(dial_words / total, 3) if total else 0.0


def main() -> None:
    ws_path = OUT_DIR / "world_state.json"
    needs_chunk_5 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 52:
            needs_chunk_5 = False
    if needs_chunk_5:
        print("=== Rebuilding Chunk 5 checkpoint idempotently (beat_count != 52) ===")
        import build_chunk_05
        build_chunk_05.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 52, f"Expected Chunk 5 checkpoint beat_count == 52, got {engine.beat_count}"

    beats = build_beats_53_to_56() + build_beats_57_to_60() + build_beats_61_to_64()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 6, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 6 — Season 1 Finale (Beats 53-64): {engine.title} ===")
    chunk6_visible_words = 0
    chunk6_dialogue_ratios: list[float] = []
    chunk6_true_dial_ratios: list[float] = []
    chunk6_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=53):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        clean_txt, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        true_d = _true_dialogue_ratio(clean_txt)
        print(
            f"Beat {offset:02d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:28s} | "
            f"words={clean_words:3d} | dial={d_ratio:.2f} (true={true_d:.2f}) | sc={sc_count} | "
            f"errors={len(v.errors)} | warnings={len(v.warnings)}"
        )
        if v.errors:
            print("  ERRORS:", v.errors)
        if v.warnings:
            print("  WARNINGS:", v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} had validation warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, f"Beat {offset} clean_words={clean_words} outside target [350, 500]"
        assert d_ratio >= 0.80, f"Beat {offset} dialogue_ratio={d_ratio} below 0.80"
        assert true_d >= 0.80, f"Beat {offset} true_dialogue_ratio={true_d} below 0.80"
        assert "—" not in clean_txt, f"Beat {offset} clean_script contains em-dash"
        assert "—" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        chunk6_visible_words += clean_words
        chunk6_dialogue_ratios.append(d_ratio)
        chunk6_true_dial_ratios.append(true_d)
        chunk6_sc_total += sc_count

    assert engine.beat_count == 64, f"Expected 64 cumulative beats, got {engine.beat_count}"

    # Append crisp ~130-word Season 1 Finale chronicle summary for Chunk 6 (Beats 53-64)
    engine.arc_summaries.append({
        "chunk_index": 6,
        "beat_range": "53-64",
        "time_span": (
            "2026-10-23T23:15:00Z -> 2026-11-01T08:15:00Z (8d 9h 00m across Saturday's twin hearings and "
            "the November 1 aftermath, including +8h 30m, +10h 10m fade-to-black, +3d 9h 15m, and +3d 15h 30m skips)"
        ),
        "summary": (
            "Season 1 Finale: Nora bypasses Walter Penn's shuttered clerk window via Chairwoman Margaret Hollis to "
            "certify IT's 2:40 AM Boston conduit log and copy Bern's docket. At 11:04 AM Prof. Gert permanently "
            "forfeits his Emeritus pension supplement to unseal his 2019 transcript exposing Trustee Arthur Caldwell's "
            "nephew, letting Tobias recuse Caldwell so Bylaw 14 fails 4-5. Dr. Hannah Okafor terminates Section 9 "
            "receivership, refers Penn to Governance, upholds Konrad's permanent campus ban and Gert's pension loss, "
            "and expires trg_open_charter_mirror aloud. At noon Miriam dismantles Martin Lindqvist's Beat 1 coffee "
            "projection using June Stowe affidavits and line eleven, expiring trg_ten_percent_witness_rule so Helene "
            "Keller certifies Basel via Beat 18 and retired Dr. Heinrich Brunner exposes Page 17's Boston/New Haven "
            "pilots; AARC reinstates Miriam's grant in full. Saturday night Konrad and Miriam retire "
            "trg_sisyphus_curiosity via spoken counter-cue before Bern suspends Lindqvist's license, Penn resigns, "
            "and trg_bern_restitution_ledger plus trg_open_denominator_compact launch Season 2 over November 1 coffee."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    # Guarantee zero em-dashes across the entire exported 64-beat screenplay file
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "—" in fountain_text:
        fountain_text = fountain_text.replace("—", " - ")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("—") == 0, "FULL_SCREENPLAY.fountain still contains em-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
    total_qa = append_curated_season1_finale_qa(qa_path)
    assert total_qa >= 215, f"Expected >= 215 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=7,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_07_handoff.md",
    )
    season2_launchpad = """
---

## 3. Season 1 Settled Ledger & Season 2 Launchpad (Entering Beat 65)

- **Season 1 Status:** Complete across **64 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-11-01T08:15:00Z`, 17 days).
- **Permanent Irreversible Season 1 Outcomes (NEVER Retcon in Season 2):**
  1. **Alder Ridge Seminar Charter:** Saved intact; Emergency Charter Section 9 receivership terminated by Dr. Hannah Okafor's signed Final Compliance Report (Beat 56) and ratified by the Board of Trustees (Beat 63).
  2. **Miriam Hale (`npc_miriam`):** Stowe fellowship grant reinstated in full by AARC with an open-methodology commendation (Beat 59); all three Season 1 conditioning/witness triggers on Miriam (`trg_honest_counterweight`, `trg_ten_percent_witness_rule`, `trg_sisyphus_curiosity`) are explicitly **expired**; stands wholly free on unconditioned adult terms with Konrad (*"No parlor tricks. No scores kept. Still choosing the room."*).
  3. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure from Bern remains legally binding through **October 2028**; Alder Ridge campus ban & `obj_konrad_appeal_waiver` remain permanent and irreversible; zero Basel funding or Swiss affiliation permitted. Lives off-campus on a 12-month lease near Montpelier, holds a lawful Montpelier interlibrary community scholar card, and opened page one of his independent monograph *On Social Gravity and Unrigged Choice*.
  4. **Prof. Gert (`npc_prof_gert`):** Emeritus pension supplement **permanently forfeited** for breaking his 2019 silence clause to recuse Trustee Arthur Caldwell (Beats 55-56); stepped down from Ethics Chair and serves cleanly as an unsalaried Honorary Senior Fellow through spring.
  5. **Tobias Marsh (`npc_tobias`):** Vermont Bar Ethics Counsel expunged Penn's complaint completely (Beat 60); interviewing for Burlington appellate clerkships and backing Nora's public-records work cleanly.
  6. **Nora Lindholm (`npc_nora`):** Stairwell reprimand closed; refused her New Haven advisor's double-stipend NDA postdoc (Beat 63) and pivoted her dissertation to auditing commercial opt-out suppression across Boston and New Haven.
  7. **Antagonists Settled:** Walter Penn referred to Governance and resigned quietly into early retirement Tuesday (Beat 63); Trustee Arthur Caldwell stepped off the Audit Committee Friday (Beat 64); Martin Lindqvist defeated in person at AARC and had his Swiss advisory license suspended by Bern prosecutor Dr. Lukas Meier at 9:00 AM CET Sunday pending Monday tampering proceedings (Beat 62).
- **Exact Active Season 2 Hooks / Triggers (2 Live, All Season 1 Triggers Retired):**
  1. **`trg_bern_restitution_ledger` (`active`, target: `npc_helene_keller`):** *The Ninety-Day Restitution Ledger* — Bern placed Basel under a 90-day public restitution audit for its 2021-2024 co-funding role; an American Boston/New Haven policy-consulting consortium is already pressuring Basel for a sealed settlement over commercial Page 17 derivatives, compelling Keller to release primary anti-coercion datasets into open international review while strictly honoring Konrad's two-year censure.
  2. **`trg_open_denominator_compact` (`active`, target: `npc_nora`):** *The Open-Denominator Compact* — Planted freely by Nora after exposing that her New Haven advisor sits on the Boston consortium board behind two regional utility and credit opt-out pilots; compels Nora to refuse prestige NDAs and audit the missing commercial opt-out denominator in open daylight alongside Tobias and Basel's forthcoming datasets.
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season2_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_6_beats": 12,
        "chunk_6_visible_words": chunk6_visible_words,
        "chunk_6_avg_dialogue_ratio": round(sum(chunk6_dialogue_ratios) / len(chunk6_dialogue_ratios), 3),
        "chunk_6_avg_true_dialogue_ratio": round(sum(chunk6_true_dial_ratios) / len(chunk6_true_dial_ratios), 3),
        "chunk_6_inline_state_changes": chunk6_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("—"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk6_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_06.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa": str(qa_path),
            "chunk_07_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 6 (SEASON 1 FINALE) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
