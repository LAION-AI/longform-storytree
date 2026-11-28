"""Build, validate, fold, and export Chunk 3 (Beats 17-28) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 2 checkpoint (beat_count == 16), rebuilding Chunk 2 first
if world_state.json is absent or not at beat 16.
"""

from __future__ import annotations

import json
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
from rpg_pipeline.state_engine import RPGStateEngine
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


def build_beats_17_to_20() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 17-20."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 17: Sat Oct 17, 2026 - 12:48 PM | Admin Wing Hallway | "Before the Parlor Door"
    # =========================================================================
    p17 = (
        "I walk down from the birch overlook beside Miriam, advancing ninety-three minutes to 12:48 PM as we meet Tobias "
        "and Nora outside the oak faculty parlor doors with zero covert signals and zero theatrical calm. I tell all three "
        "of them plainly that Dr. Helene Keller did not fly six hours early across an ocean just to verify a calendar date, "
        "ask Tobias and Nora for their finished Appendix C conflict brief before the livery car climbs the circle, and ask "
        "Nora straight out what flaw she thinks we are still missing in Basel's sudden generosity."
    )
    s17 = "\n".join([
        "INT. ADMINISTRATION WING HALLWAY - DAY",
        "",
        "Thin October sun cuts across dark oak wainscoting outside the closed faculty parlor. Tobias taps a blue binder crisp against his knee while Nora leans one shoulder against the plaster sill, watching the empty gravel loop below. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_hallway",
            magnitude=25,
            changes={
                "lighting": "clear_midday_sun_through_tall_casement",
                "atmosphere": "braced_pre_session_corridor_watch",
            },
            cause="All four fellows converge outside the faculty parlor twelve minutes before Keller's 1:00 PM session",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "admin_hallway"},
            cause="Konrad descends from the overlook with Miriam to collect the conflict brief before Keller arrives",
        ),
        "",
        "TOBIAS",
        "Twelve forty-eight, and you two walked down from the ridge looking remarkably relaxed for a pair about to meet a Swiss trustee.",
        "Here is the clean packet, tabbed and cross-indexed to the page. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_conflict_brief",
            magnitude=50,
            changes={
                "ownership_possession": "npc_tobias_handed_to_konrad_and_miriam",
                "spatial_location": "admin_hallway_outside_parlor",
                "functional_or_digital_state": "completed_lindqvist_appendix_c_and_econometrica_trail",
            },
            cause="Tobias hands over the cross-indexed Appendix C and Lindqvist conflict brief",
        ),
        "Exhibit A is Nora's stripped Econometrica referee metadata. Exhibit B is Appendix C from Miriam's rural-reciprocity grant linking Zurich Behavioral Advisory straight to Dr. Martin Lindqvist.",
        "And since we are keeping the exact same written standard for every person on this hill, I left zero hearsay inside those tabs. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_procedural_mercy_bind",
            trigger_id="trg_procedural_mercy_bind",
            targets=["npc_tobias"],
            magnitude=25,
            changes={"activation_status": "firing", "intensity_level": "clean_evidentiary_rigor_without_personal_bias"},
            cause="Tobias holds the Monday brief to strict written proof despite his private sting over Miriam's closeness to Konrad",
        ),
        "When Professor Gert sits inside that parlor with you and Dr. Keller at one o'clock, put Exhibit B on the table early before anybody starts smoothing edges.",
        "",
        "Nora does not look away from the casement window. Her voice drops dry and clipped as she answers Konrad's question directly. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "admin_hallway",
                "emotional": "steady_costed_courage -> razor_skeptical_alertness",
            },
            cause="Nora focuses sharply on the missing economic incentive behind Keller's rushed flight",
        ),
        "",
        "NORA",
        "You asked what flaw we are missing in Basel's generosity? Look at the travel math, Konrad.",
        "Nobody charters an early transatlantic seat into Burlington just to pat a visiting fellow on the sleeve and hand him a character reference.",
        "You all keep treating Basel and Zurich like clean opposite camps because Lindqvist tried to bury you at six in the morning.",
        "In my discipline, when two rival foundations fight over one twenty-five-year-old's rural fieldwork, it usually means they once drank out of the exact same funding well and someone is terrified the pump records are about to surface.",
        "",
        "Miriam lifts her chin sharply at Nora's phrase, one finger resting along the brass clasp of the blue binder. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "admin_hallway",
                "emotional": "warm_anchored_devotion -> sharp_forensic_focus",
                "knowledge_gained": "nora_suspects_basel_and_zurich_share_prior_funding_ties",
            },
            cause="Nora's funding-well hypothesis locks cleanly onto Miriam's analytical radar",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "locked_onto_possible_basel_zurich_funding_link"},
            cause="Nora's hypothesis sharpens Miriam's curiosity loop right before entering Keller's parlor",
        ),
        "",
        "MIRIAM",
        "That is the smartest thing anyone has said on this hilltop since Thursday, Nora. Thank you for not dressing it up.",
        "If Dr. Keller flew up Route 100 to keep Monday's vote quiet rather than clean, we are about to find out in twelve minutes.",
        "",
        "Tires crunch sharply over wet gravel below the casement. A gleaming black sedan rolls to a stop by the stone steps. The parlor latch clicks open, and Prof. Gert steps into the threshold carrying a folded seating note, his expression tight and unsentimental. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "location": "admin_hallway",
                "emotional": "sober_institutional_resolve -> clipped_wary_formality",
            },
            cause="Keller's car arrives and her seating request excludes Gert from the middle stretch of his own parlor",
        ),
        "",
        "PROF. GERT",
        "Dr. Keller's car is at the steps. Wait in the alcove until one-fifteen, Mr. Lindner and Miriam.",
        "She requested fifteen minutes with me to review the formal minutes, and then she specifically asked for the parlor doors closed with just the two of you. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "location": "admin_hallway",
                "emotional": "stung_bitter_defensiveness -> startled_alert_alarm",
                "knowledge_gained": "keller_requested_closed_door_stretch_without_gert",
            },
            cause="Tobias realizes his assumption that Gert would stay in the room throughout the briefing was wrong",
        ),
        "Tobias, Nora, the library is downstairs. I will keep the official minutes open on the sideboard, Mr. Lindner, and I expect a full accounting the instant those doors reopen.",
    ])

    b17 = {
        "turn_metadata": {
            "beat_id": 17,
            "scene_title": "Before the Parlor Door",
            "location_id": "loc_admin_hallway",
            "in_world_timestamp": "2026-10-17T12:48:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 12:48 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 33 minutes",
            "calendar_check": "Advances monotonically +1h 33m from 2026-10-17T11:15:00Z to 2026-10-17T12:48:00Z; all four fellows move to the administration wing hallway outside the parlor as Keller's sedan reaches the steps.",
            "why_cut_here": "Cuts on Gert's unexpected announcement that Keller demanded a closed-door stretch with Konrad and Miriam alone, breaking Tobias's assumption right as the livery sedan pulls up.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants the sharpest forensic flaw in Basel's sudden visit from Nora and Tobias before Keller walks in; Tobias wants airtight written evidence put on the parlor table.",
                    "what_if_they_fail": "Konrad and Miriam walk into Keller's private room blind to a potential Basel-Zurich entanglement.",
                    "why_now": "Keller's Burlington sedan just pulled onto the gravel circle twelve minutes before 1:00 PM.",
                },
                "value_charge_flip": "assumption_of_basel_ally: confident -> sharply_questioned",
                "active_opposition_and_clock": "Dr. Helene Keller's 1:00 PM parlor session arriving at the front steps right now; Monday 9:00 AM trustee vote in 44 hours.",
                "someone_behaves_badly": "Tobias needles Konrad and Miriam's relaxed return from the ridge with a tight edge before handing over his binder.",
            },
            "core_problem": "Everyone wants to treat Dr. Helene Keller as a clean Swiss counterweight to Martin Lindqvist, yet her rushed flight and closed-door seating demand smell like institutional damage control.",
            "pressure_and_dilemma": "Konrad and Miriam cannot refuse Keller's private meeting without looking evasive to Gert, yet entering without Gert inside strips away formal minutes during whatever offer Keller brings.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Nora's funding-well hypothesis locks Miriam's analytical curiosity straight onto uncovering Keller's true tie to Zurich.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed while Nora prioritizes uncovering the real economic conflict behind Lindqvist and Keller, further reinforced when Gert steps into the hall.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Holds Tobias strictly to clean, hearsay-free written evidence in the binder even while he resents the cozy look of Konrad and Miriam returning from the ridge.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Gert honors Keller's trustee courtesy briefly yet insists on keeping formal minutes open and demanding a full accounting afterward.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Tobias and Nora completed a cross-indexed binder linking Lindqvist to Econometrica and Appendix C",
                        "Nora suspects Basel and Zurich may have shared an earlier funding source",
                        "Dr. Keller arrived at 12:48 PM and requested a closed-door stretch with Konrad and Miriam alone",
                    ],
                    "falsely_believes": [
                        "Konrad probably knows how deep Keller's prior contact with Lindqvist actually ran",
                    ],
                    "hides": [
                        "Her crisp intention to read Keller's face before signing or promising anything",
                    ],
                    "must_not_know": [
                        "What exact 2021-2024 co-funding ledger or Basel chair contract sits inside Keller's calfskin portfolio",
                    ],
                    "nested_tom": [
                        "Miriam believes Gert thinks Keller is about to try managing him like a country dean",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Exhibit A and Exhibit B are cleanly documented with zero hearsay",
                        "Dr. Keller specifically excluded Prof. Gert from the middle stretch of her parlor meeting",
                    ],
                    "falsely_believes": [
                        "Keller wants to coach Konrad privately on how to survive Monday's vote",
                    ],
                    "hides": [
                        "A residual flash of personal sting seeing Miriam stand so calmly beside Konrad",
                    ],
                    "must_not_know": [
                        "That university counsel Walter Penn is already drafting an interim seal on student-filed conflict briefs",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora thinks he is too trusting of formal committee minutes",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Dr. Keller's sedan just reached the steps and she asked to meet Konrad and Miriam without Gert",
                        "Her own archive probation is already on the minutes regardless of Monday's vote",
                    ],
                    "falsely_believes": [
                        "Lindqvist is still sitting in Zurich waiting for Monday's remote trustee call",
                    ],
                    "hides": [
                        "Her quiet pride that Miriam treated her funding-well hypothesis as the sharpest insight on the hill",
                    ],
                    "must_not_know": [
                        "That Lindqvist is already preparing a direct career lure aimed at her Econometrica submission",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks she is only helping to get even with Lindqvist",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Dr. Keller's sedan is at the steps and she requested fifteen minutes with him followed by a private talk with Konrad and Miriam",
                        "All four fellows brought a bound blue folder upstairs",
                    ],
                    "falsely_believes": [
                        "Keller's private session with Konrad and Miriam is strictly about confirming his Basel sponsorship terms",
                    ],
                    "hides": [
                        "His sharp irritation at being politely excused from his own faculty parlor",
                    ],
                    "must_not_know": [
                        "That Keller's Basel Institute co-funded Dr. Brunner's 2021-2024 work alongside Lindqvist",
                    ],
                    "nested_tom": [
                        "Gert believes Keller thinks a Vermont ethics chair will defer silently to a Swiss trustee",
                    ],
                },
            },
            "cause_and_effect": "Tobias's text alerts Konrad and Miriam to Keller's early arrival -> Because of that, they return to collect the clean conflict brief where Nora spots the Basel-Zurich funding-well risk right as Keller arrives and excludes Gert from the private parlor stretch.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Boasts smugly about her detective work and promises to save everyone.",
                    "original_chosen_reaction": "Keeps her eyes on the empty driveway and dissects the travel math with unsentimental economic clarity.",
                    "new_light_reframe": "Elevates Nora from bitter rival to the sharpest institutional realist in the corridor.",
                    "voice_fingerprint_check": "Economics framing ('travel math', 'in my discipline', 'funding well', 'pump records').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Graciously blesses Konrad and Miriam with a selfless speech.",
                    "original_chosen_reaction": "Delivers one dry barbed line about their ridge walk before handing over an immaculate hearsay-free evidentiary binder.",
                    "new_light_reframe": "Preserves real human friction while proving his legal integrity outranks his bruised feelings.",
                    "voice_fingerprint_check": "Trial-brief precision ('tabbed and cross-indexed', 'Exhibit A', 'zero hearsay').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Warmly welcomes the famous Swiss donor and waves everyone inside.",
                    "original_chosen_reaction": "Delivers Keller's closed-door request with clipped displeasure and puts Konrad on notice that he expects a full accounting.",
                    "new_light_reframe": "Signals that Gert's institutional spine is stiffening against European trustee pressure.",
                    "voice_fingerprint_check": "Dry committee formality ('official minutes open on the sideboard', 'full accounting').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp vigilance stirred by Nora's funding-well deduction; calm steadiness from Miriam's open solidarity beside him.",
                    "whole_life_pressure": "His Swiss bank card flagged an automatic security check on his hotel hold back in Montpelier.",
                    "sensory_perceptions": {
                        "sight": "Blue binder edges crisp in Tobias's hand; black livery sedan gleaming through the tall corridor glass.",
                        "hearing": "Gravel crunching under heavy tires; the brass parlor latch clicking back.",
                        "touch_and_kinesthetics": "Cool oak paneling beside his elbow; the creased index card resting inside his coat pocket.",
                        "smell": "Floor wax, damp wool, faint lemon tea from inside the parlor.",
                        "taste": "Crisp autumn air lingering from the ridge trail.",
                    },
                    "triggered_memories": ["Standing outside Dr. Keller's wood-paneled office in Basel before signing his visiting fellowship transfer."],
                    "emotions": {"surface_emotion": "composed attention", "hidden_underlying_emotion": "braced calculation over what Keller hid in February"},
                    "needs": ["Enter the parlor with zero blind spots", "Protect Miriam's autonomy against any Basel trade-off"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "The Procedural Scales Bind holds his legal discipline rock-steady even as seeing Miriam relaxed beside Konrad pricks his pride.",
                    "whole_life_pressure": "His father's property-tax filing is now forty-eight minutes past the noon mail drop.",
                    "sensory_perceptions": {
                        "sight": "Konrad and Miriam stepping up the corridor in easy unison; Prof. Gert's tight mouth at the parlor door.",
                        "hearing": "The clean snap of Nora's travel-math warning; tires rolling up the drive.",
                        "touch_and_kinesthetics": "Stiff cardboard edges of the blue binder leaving his palm; wool collar rubbing dry against his neck.",
                        "smell": "Fresh laser toner and warm cedar polish.",
                        "taste": "Bitter second-cup dining-hall coffee.",
                    },
                    "triggered_memories": ["Watching a senior partner exclude junior counsel from a settlement room right before a quiet payoff."],
                    "emotions": {"surface_emotion": "clipped procedural focus", "hidden_underlying_emotion": "sharp alarm at Gert being shut out of the room"},
                    "needs": ["Keep Exhibit B intact", "Find out what Keller tries behind closed oak doors"],
                    "intentions": "Head downstairs with Nora to watch the front lot and prepare for whatever walks out of that parlor.",
                    "internal_monologue": "She asked Gert to leave his own parlor. Nobody shuts the ethics chair out to deliver a polite thank-you note. At least the binder is airtight.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator stays quiet beneath her clean analytical focus on the money trail.",
                    "whole_life_pressure": "Her laptop battery died at twelve percent downstairs with her Econometrica footnotes unsaved to cloud.",
                    "sensory_perceptions": {
                        "sight": "Black livery sedan doors opening on the gravel loop; Miriam's genuine nod of respect.",
                        "hearing": "Prof. Gert's dry dismissal sending her and Tobias back to the library.",
                        "touch_and_kinesthetics": "Cool plaster windowsill against her wool blazer sleeve.",
                        "smell": "Cold rain drying off slate steps below the open crack of glass.",
                        "taste": "Sharp mint lozenge.",
                    },
                    "triggered_memories": ["Auditing a Swiss pharma grant footnote during her second year and finding two rival labs sharing one holding trust."],
                    "emotions": {"surface_emotion": "cool sardonic detachment", "hidden_underlying_emotion": "fierce satisfaction at spotting the real structural angle first"},
                    "needs": ["Cross-check Basel's 2021-2024 public filings downstairs", "Protect her own future without begging anyone"],
                    "intentions": "Pull Basel's Swiss foundation registry filings in the library while Konrad and Miriam meet Keller.",
                    "internal_monologue": "Miriam actually listened without blinking. Good. Now let us see what Basel's annual donor ledger says from 2022 before Keller finishes pouring tea.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop locks onto Nora's funding-well theory with razor clarity.",
                    "whole_life_pressure": "Her rural dairy-co-op interviewees in Stowe expect her follow-up call by Sunday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Gert's stiff shoulders in the parlor doorway; the gleaming black sedan roof below.",
                        "hearing": "Nora's clean economic diagnosis; the distant rustle of coats in the stairwell below.",
                        "touch_and_kinesthetics": "Cool brass binder clasp against her thumb; lingering warmth on her cheeks from the ridge wind.",
                        "smell": "Old oak, lemon tea, and clean October air.",
                        "taste": "Cold spring water from the hallway fountain.",
                    },
                    "triggered_memories": ["Sitting across from a private foundation officer who praised her prose right before asking to redact three village interviews."],
                    "emotions": {"surface_emotion": "steady forensic poise", "hidden_underlying_emotion": "braced refusal to let any Swiss patron bargain over her work"},
                    "needs": ["Hear Keller's actual terms unfiltered", "Test whether Basel and Zurich share history"],
                    "intentions": "Step into the parlor beside Konrad with eyes wide open and zero polite deference.",
                    "internal_monologue": "Nora hit a nerve before Keller even climbed the stairs. Fifteen minutes with Gert, then closed doors with us. Let us hear what Basel thinks my fieldwork is worth.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 keeps his procedural backbone rigid against aristocratic trustee deference.",
                    "whole_life_pressure": "His lower back stiffened after shoveling wet maple leaves off his driveway at seven.",
                    "sensory_perceptions": {
                        "sight": "Four tense graduate fellows outside his parlor; the gleaming Burlington livery sedan outside.",
                        "hearing": "Car door thudding shut at the front portico.",
                        "touch_and_kinesthetics": "Stiff cream seating card pinched between his thumb and forefinger.",
                        "smell": "Fresh Earl Grey steeping on the silver tray inside.",
                        "taste": "Dry peppermint.",
                    },
                    "triggered_memories": ["A university donor in 2019 smiling warmly while asking him to keep a review off the formal minutes."],
                    "emotions": {"surface_emotion": "clipped institutional courtesy", "hidden_underlying_emotion": "deepening resentment at being managed inside his own hall"},
                    "needs": ["Keep formal minutes intact", "Find out what Keller wants from Konrad and Miriam"],
                    "intentions": "Hear Keller's fifteen-minute trustee summary, yield the parlor briefly, and demand full disclosure afterward.",
                    "internal_monologue": "Closed doors in my own administration wing. Fine. Fifteen minutes of polite Swiss charm, then Mr. Lindner had better lay every word onto my minutes.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Aristocratic conviction that discreet stewardship among intelligent adults beats messy institutional scandals.",
                    "whole_life_pressure": "Six hours of jet lag from Zurich-to-Boston-to-Burlington and a missed call from Basel's board treasurer.",
                    "sensory_perceptions": {
                        "sight": "Granite steps of Alder Ridge gleaming beneath bright Vermont birch trees.",
                        "hearing": "Her driver clicking the trunk shut around her leather overnight bag.",
                        "touch_and_kinesthetics": "Heavy tan calfskin portfolio strap steady over her cashmere sleeve.",
                        "smell": "Crisp mountain pine and cold diesel exhaust fading.",
                        "taste": "Dry mineral water from the flight.",
                    },
                    "triggered_memories": ["Co-signing the 2021 Brunner behavioral-autonomy endowment alongside Martin Lindqvist before his commercial pivot."],
                    "emotions": {"surface_emotion": "impeccable serene authority", "hidden_underlying_emotion": "sharp urgency to contain the 2021 co-funding trail before Monday's vote"},
                    "needs": ["Reassure Gert in fifteen minutes", "Close a discreet Basel chair deal with Konrad and Miriam before Lindqvist escalates"],
                    "intentions": "Climb the granite steps, manage Prof. Gert smoothly, and place the Basel offer directly on the parlor table.",
                    "internal_monologue": "A lovely hilltop, and remarkably stubborn locals. Fifteen minutes to soothe Professor Gert, then let us see whether Konrad taught this bright anthropologist how the real world funds research.",
                    "offscreen_activity": "Dr. Helene Keller steps out of the Burlington livery sedan, adjusts her charcoal cashmere coat, and climbs the granite steps carrying her calfskin portfolio toward the parlor.",
                },
            ],
        },
        "screenplay_beat": {"script": s17},
        "player_handoff": {
            "active_dilemma": "Dr. Helene Keller's livery sedan just reached the steps, and she specifically requested a closed-door stretch with you and Miriam alone after fifteen minutes with Prof. Gert.",
            "prompt": "How do you and Miriam enter the faculty parlor at 1:18 PM once Gert steps out?",
        },
    }
    beats.append((p17, b17))

    # =========================================================================
    # BEAT 18: Sat Oct 17, 2026 - 1:18 PM | Faculty Parlor | "The Shared Ledger"
    # =========================================================================
    p18 = (
        "Thirty minutes later, at 1:18 PM, after Prof. Gert steps stiffly out into the adjoining alcove and shuts the tall "
        "oak parlor doors behind him, I sit beside Miriam across from Dr. Helene Keller without accepting tea or opening "
        "with small talk. I lay Tobias's closed blue conflict binder squarely on the walnut table between us, look Keller "
        "straight in the eye, and ask her plainly why Basel's trustee director flew six hours ahead of schedule to meet "
        "two people on a Vermont hill when Martin Lindqvist's name is already on Monday's formal minutes."
    )
    s18 = "\n".join([
        "INT. FACULTY PARLOR - DAY",
        "",
        "High walnut bookshelves frame a tall mullioned window overlooking the bright birch ridge. Prof. Gert's footsteps recede cleanly behind the latched oak doors. Dr. Helene Keller, fifty-eight, silver hair pinned immaculate above charcoal cashmere, rests one composed palm atop a tan calfskin portfolio beside the untouched silver tea service. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_faculty_parlor",
            magnitude=50,
            changes={
                "lighting": "crisp_early_afternoon_sun_across_walnut_table",
                "atmosphere": "closed_door_european_patronage_negotiation",
            },
            cause="Parlor doors close leaving Konrad, Miriam, and Dr. Helene Keller alone for the private stretch",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "location": "faculty_parlor",
                "age": 58,
                "role": "basel_foundation_director_trustee",
                "emotional": "impeccable_serene_authority -> cool_appraising_candor",
            },
            cause="Dr. Helene Keller enters the closed-door negotiation directly without diplomatic prelude",
        ),
        "",
        "DR. HELENE KELLER",
        "No tea, no pleasantries, and a law fellow's tabbed binder dropped squarely between the porcelain. You have not mellowed in Vermont, Konrad.",
        "And Miriam, forgive the bluntness of an old patron who hates wasted hours. Your chapter on voluntary reciprocity among dairy cooperatives is the finest empirical rebuttal of covert nudge theory written in five years.",
        "Which is precisely why I took the morning flight instead of waiting for Monday's clumsy conference call.",
        "",
        "Keller unfastens the brass clasp of her calfskin portfolio and slides a crisp, embossed 2023 grant addendum across the walnut surface toward them. Two Swiss institutional crests sit side by side along the header. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_basel_co_funding_addendum",
            magnitude=75,
            changes={
                "ownership_possession": "npc_helene_keller_placed_on_parlor_table",
                "spatial_location": "faculty_parlor_walnut_table",
                "functional_or_digital_state": "proves_basel_and_zurich_co_funded_brunner_2021_2024",
            },
            cause="Keller discloses the 2023 joint Basel-Zurich co-funding addendum on Dr. Brunner's protocols",
        ),
        "",
        "DR. HELENE KELLER",
        "You asked why I crossed an ocean, Konrad. Read the header before your economist friend downstairs digs it from the Swiss registry.",
        "From 2021 through early 2024, Basel co-funded Dr. Brunner's behavioral-autonomy protocols right beside Martin Lindqvist's Zurich Behavioral Advisory.",
        "When Martin tried to turn Brunner's findings into commercial compliance software last winter, I broke with him and signed your Alder Ridge override so you would not be crushed.",
        "Now Martin is dragging Appendix C into a rural ethics hearing. If Monday's Vermont trustees audit that chain openly, our joint 2021 ledger hits two accreditation boards and three press desks by Wednesday.",
        "",
        "Miriam lifts the embossed sheet by one crisp corner, studying the twin Swiss seals without blinking. Her voice cuts flat and clean through the quiet room. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "faculty_parlor",
                "emotional": "sharp_forensic_focus -> icy_lucid_indignation",
                "knowledge_gained": "basel_co_funded_brunner_alongside_lindqvist_from_2021_to_2024",
            },
            cause="Miriam sees proof that Keller's Basel Institute shared the original Brunner funding well with Lindqvist",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "electrified_by_basel_zurich_co_funding_paradox"},
            cause="The twin Swiss seals ignite Miriam's drive to uncover what actually happened to Brunner's 2024 data",
        ),
        "",
        "MIRIAM",
        "So Nora's travel math was right down to the decimal. You did not fly here to save Konrad from Zurich, Dr. Keller.",
        "You flew here to make sure nobody opens the 2021 pump records before Monday's trustee vote. What exactly is sitting underneath that second folder in your lap?",
        "",
        "A flicker of genuine admiration crosses Keller's mouth. She draws out a thick ivory contract folder and sets a silver fountain pen cleanly beside it. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_basel_chair_offer",
            magnitude=75,
            changes={
                "ownership_possession": "npc_helene_keller_offered_to_konrad_and_miriam",
                "spatial_location": "faculty_parlor_walnut_table",
                "functional_or_digital_state": "three_year_basel_chair_conditioned_on_withdrawing_appendix_c_brief",
            },
            cause="Keller lays a conditional three-year Basel research chair offer on the walnut table",
        ),
        "",
        "DR. HELENE KELLER",
        "A three-year jointly funded Basel research chair for both of you. Independent laboratory, full archive budget, zero compliance clauses, and quiet severance of Appendix C next month.",
        "One civilized condition: withdraw Tobias's conflict brief before Monday's docket so our shared 2021 ledger stays out of Vermont's minutes.",
        "And Konrad, before you preach noble martyrdom, remember what Professor Gert still needs tomorrow night to keep his procedural shield over you intact. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_mirror_of_2019",
            trigger_id="trg_mirror_of_2019",
            targets=["npc_prof_gert"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "threatened_by_keller_authentication_exception"},
            cause="Keller explicitly threatens the Basel authentication exception governing Prof. Gert's Mirror of 2019 trigger",
        ),
        "I confirmed your dates by cable this morning, nothing more. Force a public circus Monday, and Basel's counsel declines to furnish the signed resignation appendix Gert requires. Think before trading a clean life for a noisy footnote.",
    ])

    b18 = {
        "turn_metadata": {
            "beat_id": 18,
            "scene_title": "The Shared Ledger",
            "location_id": "loc_faculty_parlor",
            "in_world_timestamp": "2026-10-17T13:18:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 1:18 PM",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from 2026-10-17T12:48:00Z to 2026-10-17T13:18:00Z; Prof. Gert completes his fifteen-minute trustee briefing and withdraws to the alcove, leaving Konrad, Miriam, and Keller inside the faculty parlor.",
            "why_cut_here": "Cuts right as Keller pairs her gilded three-year Basel chair offer with a surgical threat to withhold the signed resignation appendix that keeps Prof. Gert's Mirror of 2019 shield alive.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Helene Keller wants Konrad and Miriam to withdraw Monday's public Appendix C brief in exchange for a funded Basel chair; Miriam wants the unvarnished truth behind Basel's tie to Lindqvist.",
                    "what_if_they_fail": "If Keller fails, her 2021-2024 co-funding with Lindqvist hits public trustee minutes; if Konrad refuses, Keller withholds the full resignation appendix and triggers Gert's dismissal exception.",
                    "why_now": "Gert is waiting right outside the oak doors, and Monday's docket locks in less than forty-four hours.",
                },
                "value_charge_flip": "basel_patronage: protective_lifeline -> gilded_silencing_trap",
                "active_opposition_and_clock": "Dr. Helene Keller's conditional threat to nullify trg_mirror_of_2019's Basel authentication clause before Sunday night.",
                "someone_behaves_badly": "Keller calmly threatens to leave Konrad exposed to summary expulsion while offering Miriam a prestigious chair to buy her silence.",
            },
            "core_problem": "Konrad assumed Basel was an ethical refuge from Zurich's coercion, yet Keller's polite endowment uses the exact same leverage to protect her own 2021 co-funding history.",
            "pressure_and_dilemma": "Accepting Keller's Basel chair buys safety, prestige, and togetherness at the cost of burying Appendix C and betraying Nora and Tobias; refusing risks triggering Gert's authentication exception and losing Konrad's fellowship.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "The 2023 joint Basel-Zurich seal spikes Miriam's curiosity straight into the gap between Brunner's 2024 work and Lindqvist's split.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora is absent downstairs checking public Swiss foundation records; rivalry remains quiet.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias is downstairs guarding the duplicate conflict brief under strict equal-evidence discipline.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "firing",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Keller explicitly targets Exception #2 ('Nullified if Dr. Helene Keller's Basel foundation refuses to authenticate Konrad's resignation memo') to squeeze Konrad.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Basel co-funded Brunner's 2021-2024 behavioral-autonomy work alongside Lindqvist",
                        "She only sent a minimal date confirmation at 7:00 AM, holding back the full signed resignation appendix",
                        "Miriam's rural-reciprocity chapter directly undercuts Lindqvist's nudge framework",
                    ],
                    "falsely_believes": [
                        "Konrad and Miriam are pragmatic enough to trade a noisy Vermont committee fight for a prestigious Basel chair",
                    ],
                    "hides": [
                        "Her personal disgust at Lindqvist's commercial pivot and her fear that Basel's board treasurer will panic if the 2021 ledger goes public",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist is already preparing to fly across the Atlantic in person",
                    ],
                    "nested_tom": [
                        "Keller believes Konrad thinks she is bluffing about withholding the signed appendix",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Basel and Zurich co-funded Dr. Brunner from 2021 through early 2024",
                        "Keller is offering a three-year Basel chair conditioned on withdrawing Tobias's Monday conflict brief",
                        "Keller threatened to withhold the full resignation appendix Prof. Gert needs",
                    ],
                    "falsely_believes": [
                        "Keller's threat is purely cold financial self-interest with zero bruised intellectual pride underneath",
                    ],
                    "hides": [
                        "Her sharp anger at being offered a prestigious chair as hush money while Nora took a probation letter this morning",
                    ],
                    "must_not_know": [
                        "That Konrad co-signed Brunner's original 2024 laboratory methods logs before resigning",
                    ],
                    "nested_tom": [
                        "Miriam believes Keller thinks an ambitious 25-year-old PhD fellow will jump at a Swiss chair",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Keller politely praised Alder Ridge for fifteen minutes before asking him to step into the alcove",
                        "He still requires Basel's full signed resignation appendix before Monday's trustee vote",
                    ],
                    "falsely_believes": [
                        "Keller is negotiating Konrad's visiting-fellowship compliance terms inside the parlor",
                    ],
                    "hides": [
                        "His intent to verify Basel's foundation filings independently if Keller plays coy",
                    ],
                    "must_not_know": [
                        "That Keller just offered Konrad and Miriam a Basel chair to bury Appendix C",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad thinks Keller's morning cable settled the authentication requirement permanently",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Public Swiss charity filings show a 2022 shared grant code between Basel and Zurich Behavioral Advisory",
                    ],
                    "falsely_believes": [
                        "Konrad probably already knew about the shared 2022 grant code",
                    ],
                    "hides": [
                        "Her growing excitement at uncovering a European funding scandal big enough to reshape her career",
                    ],
                    "must_not_know": [
                        "That Keller just offered Miriam a three-year Basel chair upstairs",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she is digging out of spite rather than curiosity",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Nora just spotted a shared 2022 Swiss grant code on her library terminal",
                    ],
                    "falsely_believes": [
                        "University legal counsel will stay hands-off until Monday morning's trustee call",
                    ],
                    "hides": [
                        "His worry that his probation letter could complicate his bar character-and-fitness review",
                    ],
                    "must_not_know": [
                        "That university counsel Walter Penn is drafting an interim seal on fellow-filed briefs right now",
                    ],
                    "nested_tom": [
                        "Tobias believes Gert thinks the fellows are conspiring downstairs",
                    ],
                },
            },
            "cause_and_effect": "Konrad opens without pleasantries and lays the conflict binder on the parlor table -> Because of that, Dr. Helene Keller drops diplomatic cover, reveals Basel's 2021-2024 co-funding with Lindqvist, and pairs a three-year Basel chair offer with an explicit threat to withhold the authentication appendix keeping Gert's procedural shield intact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Sneers like a Bond villain and threatens to ruin Miriam's life.",
                    "original_chosen_reaction": "Praises Miriam's genuine scholarship warmly, admits Basel's 2021 co-funding upfront before Nora finds it, and frames silence as civilized adult realism.",
                    "new_light_reframe": "Makes Keller genuinely tempting and morally complex: she offers real resources and clean labs, demanding only quiet complicity.",
                    "voice_fingerprint_check": "Aristocratic Swiss patronage ('civilized condition', 'noisy footnote', 'noble martyrdom', 'clumsy conference call').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Shouts that she cannot be bought and knocks the contract off the table.",
                    "original_chosen_reaction": "Lifts the embossed header by one corner, credits Nora's math aloud, and calmly demands to see what sits under Keller's second folder.",
                    "new_light_reframe": "Shows Miriam meeting a 58-year-old European trustee at exact eye level with zero theatrical outrage.",
                    "voice_fingerprint_check": "Field-anthropologist composure ('right down to the decimal', '2021 pump records').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition of the exact trap he fled in Zurich returning in velvet cashmere; protective resolve toward Miriam's unbought work.",
                    "whole_life_pressure": "His rental lease on the Montpelier room expires Wednesday unless renewed.",
                    "sensory_perceptions": {
                        "sight": "Twin Swiss seals on heavy cream paper; ivory chair contract gleaming beside Keller's silver pen.",
                        "hearing": "Faint tick of the parlor mantel clock; distant wind rattling the mullioned pane.",
                        "touch_and_kinesthetics": "Walnut table edge cool beneath his wrist; Miriam's shoulder steady an inch from his.",
                        "smell": "Steeping Earl Grey, leather portfolio oil, cedar shelving.",
                        "taste": "Dry neutral air.",
                    },
                    "triggered_memories": ["Listening to Zurich's incoming chair tell him that sensible scholars never let footnotes spoil a ten-million-franc endowment."],
                    "emotions": {"surface_emotion": "still analytical focus", "hidden_underlying_emotion": "cold lucid refusal to trade Miriam's autonomy for a gilded cage"},
                    "needs": ["Disarm Keller's authentication threat without using cheap blackmail", "Turn Keller's aristocratic disdain for Lindqvist into an active constraint"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Deep-seated patrician conviction that order, beauty, and quiet endowments protect scholarship better than public brawls—mixed with genuine disgust at Martin Lindqvist's vulgar commercialization.",
                    "whole_life_pressure": "A sore stiffness behind her left shoulder blade from the overnight flight into Boston.",
                    "sensory_perceptions": {
                        "sight": "Konrad's unblinking stillness; Miriam inspecting the twin seals like a seasoned archivist.",
                        "hearing": "Miriam's crisp credit to the economist downstairs.",
                        "touch_and_kinesthetics": "Cool silver barrel of her fountain pen beneath her fingertips; soft wool against her wrists.",
                        "smell": "Earl Grey bergamot and polished walnut.",
                        "taste": "Faint lemon from the tea steam.",
                    },
                    "triggered_memories": ["Arguing with Martin Lindqvist in a Zurich boardroom in January when he laughed at her for caring about subject consent."],
                    "emotions": {"surface_emotion": "serene patron poise", "hidden_underlying_emotion": "real respect for Miriam tempered by anxious urgency to close the deal before Monday"},
                    "needs": ["Secure withdrawal of Tobias's conflict brief", "Keep Basel's 2021 ledger out of American trustee minutes"],
                    "intentions": "Hold firm on the signed resignation appendix until Konrad accepts the pragmatic trade.",
                    "internal_monologue": "She really is as sharp as her chapter. Do not play martyr today, Konrad. Take the chair, give the girl an uncorrupted lab, and let me bury Martin cleanly without dragging Basel through a Vermont parish council.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop burns bright: the twin seals prove there is a bigger story buried in 2024 than anyone on this ridge realized.",
                    "whole_life_pressure": "Her stipend renewal email still sits unreturned in her inbox.",
                    "sensory_perceptions": {
                        "sight": "Two Swiss crests embossed side by side; the thick ivory Basel chair contract.",
                        "hearing": "Keller's soft, cultured threat to pull Konrad's resignation appendix.",
                        "touch_and_kinesthetics": "Heavy rag paper crisp between her fingers; warm wool of Konrad's sleeve near her elbow.",
                        "smell": "Expensive perfume muted under bergamot tea.",
                        "taste": "Sharp metallic distaste at the word 'condition'.",
                    },
                    "triggered_memories": ["Watching her rural dairy cooperative vote down a lucrative outside distributor because the fine print claimed their co-op name."],
                    "emotions": {"surface_emotion": "cool forensic composure", "hidden_underlying_emotion": "fierce disgust at gilded bribery masquerading as patronage"},
                    "needs": ["Refuse the silencing clause cleanly", "Protect Konrad's procedural footing without selling out Nora and Tobias"],
                    "intentions": "Watch how Konrad answers Keller's veiled threat before pushing back on the contract herself.",
                    "internal_monologue": "A three-year Basel chair if we gag Tobias's binder and leave Nora hanging with her probation letter. She thinks polish makes coercion smell different from Lindqvist's. Let us see how Konrad cuts through cashmere.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 keeps his irritation channeled into strict procedural vigilance.",
                    "whole_life_pressure": "His phone buzzing silently with a message from university legal counsel Walter Penn.",
                    "sensory_perceptions": {
                        "sight": "Closed oak parlor doors from his chair in the sunlit alcove; an urgent email alert from Walter Penn on his phone.",
                        "hearing": "Muffled low cadence of conversation beyond thick wood.",
                        "touch_and_kinesthetics": "Phone glass cool in his palm.",
                        "smell": "Old cedar hallway polish.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["University counsel calling him at 4:00 PM in 2019 to freeze a student inquiry."],
                    "emotions": {"surface_emotion": "patient formality", "hidden_underlying_emotion": "rising suspicion as Penn's urgent counsel notice hits his screen"},
                    "needs": ["Read Walter Penn's interim legal directive immediately"],
                    "intentions": "Open the counsel email in the alcove while waiting for the parlor doors to reopen.",
                    "internal_monologue": "Walter Penn sending a Saturday afternoon directive with the dean's seal? Somebody in Zurich just called university legal counsel.",
                    "offscreen_activity": "Prof. Gert opens an urgent Saturday directive from university counsel Walter Penn ordering an interim seal on all graduate-fellow-filed conflict briefs pending Monday's formal board review.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Clean investigative focus overriding old rivalry for now.",
                    "whole_life_pressure": "Waiting on a library power outlet while her laptop recharges.",
                    "sensory_perceptions": {
                        "sight": "Swiss public foundation registry showing a 2022 joint grant line between Basel and Zurich.",
                        "hearing": "Tobias flipping statutory pages beside her.",
                        "touch_and_kinesthetics": "Warm laptop palmrest under her wrists.",
                        "smell": "Dusty library stacks.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Finding her first clean econometric identification strategy late at night."],
                    "emotions": {"surface_emotion": "focused triumph", "hidden_underlying_emotion": "unease about what Monday costs her career"},
                    "needs": ["Print the 2022 Swiss registry sheet before Keller leaves"],
                    "intentions": "Print the registry proof and hand a copy to Tobias.",
                    "internal_monologue": "Bingo. Joint endowment line 408-B, 2022. Basel and Zurich were married right up until last winter.",
                    "offscreen_activity": "Nora prints the 2022 Swiss foundation registry page linking Basel and Zurich Behavioral Advisory in the seminar library downstairs.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Procedural Scales Bind keeps him drafting airtight citations rather than pacing.",
                    "whole_life_pressure": "Guilt over missing his father's noon tax call.",
                    "sensory_perceptions": {
                        "sight": "Nora's glowing laptop screen showing the 2022 Swiss grant code.",
                        "hearing": "Library printer humming awake behind the desk.",
                        "touch_and_kinesthetics": "Pen balanced cleanly between two fingers.",
                        "smell": "Warm toner and old cloth bindings.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Cross-checking corporate ownership trees during his summer clerkship."],
                    "emotions": {"surface_emotion": "steady legal calm", "hidden_underlying_emotion": "dread over what Keller is offering upstairs"},
                    "needs": ["Match Nora's new printouts to Exhibit B"],
                    "intentions": "Tab the Swiss registry page as a supplemental exhibit while keeping copies secure.",
                    "internal_monologue": "Nora called it cold. Now let us hope Konrad does not blink upstairs when Keller starts waving Swiss funding around.",
                    "offscreen_activity": "Tobias collects Nora's Swiss registry printout from the library tray and indexes it cleanly into his backup folder.",
                },
            ],
        },
        "screenplay_beat": {"script": s18},
        "player_handoff": {
            "active_dilemma": "Dr. Helene Keller has revealed Basel's 2021-2024 co-funding with Lindqvist and offered you and Miriam a three-year Basel chair—while threatening to withhold your signed resignation appendix (breaking Gert's Mirror of 2019 shield) unless you bury Tobias's conflict brief.",
            "prompt": "How do you counter Keller's velvet threat without resorting to cheap blackmail?",
        },
    }
    beats.append((p18, b18))

    # =========================================================================
    # BEAT 19: Sat Oct 17, 2026 - 1:34 PM | Faculty Parlor | "The Glass Ledger"
    # Plants NEW TRIGGER #1: trg_basel_glass_ledger on npc_helene_keller
    # =========================================================================
    p19 = (
        "I do not touch the silver pen or threaten to leak Basel's 2021 sheet to the press; instead, I slide the ivory "
        "chair contract two inches back toward Dr. Helene Keller in completely flat, uncadenced speech. I tell her plainly "
        "that trading an endowed laboratory for buried footnotes is Martin Lindqvist's exact compliance model dressed in "
        "better wool, and I lay a razor-edged challenge onto her aristocratic pride: if Basel truly split from Zurich "
        "because real scholarship requires uncoerced autonomy rather than bought silence, prove it by putting the full "
        "authentication appendix on Prof. Gert's desk and letting open proof defeat Appendix C on Monday's record—unless "
        "her board treasurer forces a formal legal hold or I ever try to coerce her with parlor tricks."
    )
    s19 = "\n".join([
        "INT. FACULTY PARLOR - DAY",
        "",
        "The thick ivory contract slides cleanly across polished walnut until its corner touches Keller's cuff. Neither Konrad nor Miriam reaches for the fountain pen. Keller stares down at the untouched offer for three measured seconds before lifting her chin. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_basel_glass_ledger",
            trigger_id="trg_basel_glass_ledger",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={
                "name": "The Glass Ledger Reframing",
                "activation_status": "active",
                "condition": "Whenever Dr. Helene Keller considers buying Konrad or Miriam's silence with prestige endowments or withholding Basel's signed resignation appendix to hide her 2021-2024 co-funding with Lindqvist within eighteen hours, her aristocratic disdain for Lindqvist's crude commercial coercion compels her to test whether open, uncoerced proof can defeat Appendix C on Monday's formal record instead.",
                "exceptions": [
                    "Suspended immediately if Basel's board treasurer issues a formal legal hold on 2021-2024 Brunner grant records",
                    "Nullified if Konrad attempts to leverage Keller with covert acoustic cues or press blackmail rather than verifiable scholarly proof",
                ],
                "hard_invariants": [
                    "Keller retains 100 percent of her ruthless strategic acumen, trustee clout, and aristocratic skepticism",
                    "Cannot be dissolved unless Konrad or Miriam leaks Basel records to outside press before Monday's vote",
                ],
                "intensity_driver": "Stung pride at being compared directly to Martin Lindqvist's commercial compliance ethos",
                "cooldown_or_timer_hours": 18.0,
                "targets": ["npc_helene_keller"],
            },
            cause="Konrad holds up an unblinking mirror comparing Keller's velvet silencing clause directly to Lindqvist's compliance model",
        ),
        "",
        "DR. HELENE KELLER",
        "Martin's compliance model dressed in better wool. You always did know exactly which glass pane to strike without raising your voice, Konrad. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "emotional": "cool_appraising_candor -> stung_aristocratic_respect",
                "psychological_defense": "forced_to_distinguish_basel_craft_from_zurich_coercion",
            },
            cause="Konrad's flat refusal strips away the polite veil over her silencing condition",
        ),
        "Do not mistake my distaste for your bluntness for weakness. I have steered European endowments through three ministries and two financial crashes, and idealists usually end up writing letters from cramped offices nobody reads.",
        "Yet you are right about one ugly detail, and I despise admitting it at a Vermont tea table.",
        "If I withhold your signed appendix to bully a committee chair into hiding my own 2021 signature, I have handed Martin Lindqvist the argument before Monday even starts.",
        "",
        "Miriam leans forward slightly, keeping her palms open and steady on the walnut rim. Her voice carries zero heat, only clinical curiosity. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "probing_brunner_2024_missing_audit_gap"},
            cause="Miriam pushes straight into the missing link between Brunner's January retirement and Lindqvist's panic",
        ),
        "",
        "MIRIAM",
        "Then answer one empirical question without the trustee polish, Dr. Keller.",
        "If my dairy-co-op chapter only proves that voluntary reciprocity beats covert nudges, why is Martin Lindqvist risking an international ethics fight over Appendix C of a rural Vermont fellowship?",
        "What actually happened to Dr. Brunner's 2024 dataset before he retired in January?",
        "",
        "Keller's fingers rest motionless beside the embossed 2023 sheet. She studies Miriam with sharp, reluctant recalculation before answering.",
        "",
        "DR. HELENE KELLER",
        "Brunner's 2024 trial proved the exact inverse of what Zurich's commercial clients paid for: covert conditioning degraded trust and collapsed within six weeks unless paired with real reciprocal craft.",
        "Martin buried the dataset under a proprietary copyright claim the afternoon Brunner stepped down. Your Vermont fieldwork replicates Brunner's suppressed conclusion out in the daylight, Miriam, where Zurich cannot seal it.",
        "So here is my counter-test, Konrad, with zero parlor bargains and zero press leaks. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "icy_lucid_indignation -> electrified_clear_eyed_resolve",
                "knowledge_gained": "miriam_fieldwork_replicates_brunner_suppressed_2024_anti_coercion_result",
            },
            cause="Keller reveals why Lindqvist fears Miriam's open Vermont data replicating Brunner's buried 2024 proof",
        ),
        "Build an airtight scholarly and procedural record with Gert by tomorrow afternoon that beats Appendix C strictly on documented merits, and I will place Basel's full signed resignation appendix onto his blotter myself.",
        "",
        "A muted chime vibrates twice against the walnut side table. Keller lifts her slim dark phone, scans a crisp Zurich transit alert, and goes completely still. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "emotional": "stung_aristocratic_respect -> icy_strategic_alarm",
                "knowledge_gained": "martin_lindqvist_booked_transatlantic_flight_to_attend_monday_in_person",
            },
            cause="Zurich desk alerts Keller that Martin Lindqvist just canceled remote attendance to fly to Vermont in person",
        ),
        "",
        "DR. HELENE KELLER",
        "So much for a quiet forty hours. My Zurich liaison just wired from Kloten Airport.",
        "Martin Lindqvist withdrew from Monday's remote link twenty minutes ago. He just boarded the evening flight to Boston to sit at Professor Gert's oak table in person, and he did not travel six hours to lose an argument politely.",
    ])

    b19 = {
        "turn_metadata": {
            "beat_id": 19,
            "scene_title": "The Glass Ledger",
            "location_id": "loc_faculty_parlor",
            "in_world_timestamp": "2026-10-17T13:34:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 1:34 PM",
        },
        "author_simulation": {
            "time_step_duration": "16 minutes",
            "calendar_check": "Advances monotonically +16m from 2026-10-17T13:18:00Z to 2026-10-17T13:34:00Z; negotiation continues inside the closed faculty parlor.",
            "why_cut_here": "Cuts right after Konrad plants trg_basel_glass_ledger and extracts the truth about Brunner's suppressed 2024 dataset—only for Keller's phone to reveal Martin Lindqvist just boarded a flight to Vermont in person.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Keller to put Basel's signed authentication appendix on the open record rather than trading chairs for silence; Miriam wants to know why Lindqvist fears her fieldwork.",
                    "what_if_they_fail": "Basel pulls its authentication shield and Appendix C seals Miriam's rural fieldwork inside Zurich's commercial vault.",
                    "why_now": "Keller's pen is on the table, and Martin Lindqvist just boarded an overnight plane from Zurich to Boston.",
                },
                "value_charge_flip": "keller_silence_leverage: dominant -> bound_to_open_merit_test_as_lindqvist_flies_in",
                "active_opposition_and_clock": "Dr. Martin Lindqvist flying overnight to Vermont; 18-hour Glass Ledger window; Monday 9:00 AM trustee vote.",
                "someone_behaves_badly": "Keller sneers briefly at academic idealists writing unread letters before conceding Konrad's hit.",
            },
            "core_problem": "Keller insists aristocratic discretion protects scholarship, yet Konrad proves her silencing clause mirrors Lindqvist's coercion—right as Lindqvist himself escalates from remote memo to physical arrival.",
            "pressure_and_dilemma": "Konrad wins a conditional path to Basel's authentication without taking hush money, yet the cost is immediate: they now have to defeat Martin Lindqvist face-to-face on Monday's formal record.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam's analytical drive pulls out the decisive missing fact: her Vermont fieldwork independently replicates Brunner's suppressed 2024 anti-coercion proof.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora remains downstairs compiling Swiss registry filings.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias remains downstairs maintaining equal evidentiary standards on the conflict brief.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Gert's authentication exception is temporarily stabilized by Keller's counter-test, yet Gert is outside reading university counsel's Saturday directive.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Newly planted 18h aristocratic-pride constraint; compels Keller to offer an open-merit evidentiary test rather than matching Lindqvist's backroom threat.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Konrad and Miriam refused the three-year Basel chair silencing clause outright",
                        "She committed to delivering the full signed resignation appendix if they build an airtight merits case by tomorrow",
                        "Dr. Martin Lindqvist just boarded an evening flight out of Zurich to attend Monday's trustee vote in person",
                    ],
                    "falsely_believes": [
                        "Her Basel board treasurer has not yet heard about the Vermont dispute",
                    ],
                    "hides": [
                        "That she also brought a sealed copy of Dr. Brunner's January 2025 ethical-release affidavit inside her overnight case",
                    ],
                    "must_not_know": [
                        "That university counsel Walter Penn already sent Prof. Gert an interim seal on student-filed briefs",
                    ],
                    "nested_tom": [
                        "Keller believes Lindqvist thinks Basel will fold quietly once he lands in New England",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Dr. Brunner's 2024 trial proved covert conditioning collapses without voluntary reciprocal craft",
                        "Her rural Vermont fieldwork independently replicates Brunner's suppressed conclusion in daylight",
                        "Martin Lindqvist just boarded a flight from Zurich to attend Monday's hearing in person",
                    ],
                    "falsely_believes": [
                        "Keller gave away every document she brought from Basel",
                    ],
                    "hides": [
                        "Her fierce exhilaration at discovering her fieldwork matters far beyond a graduate seminar",
                    ],
                    "must_not_know": [
                        "That Konrad's signature sits on Brunner's original 2024 Zurich laboratory logs",
                    ],
                    "nested_tom": [
                        "Miriam believes Keller thinks Konrad steered her refusal of the Basel chair",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "University counsel Walter Penn just ordered an interim seal on graduate-fellow conflict briefs",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist is still participating remotely from Zurich on Monday",
                    ],
                    "hides": [
                        "The crisp printed copy of Penn's directive folded inside his coat pocket",
                    ],
                    "must_not_know": [
                        "That Keller just disclosed Brunner's suppressed 2024 anti-coercion proof inside the parlor",
                    ],
                    "nested_tom": [
                        "Gert believes Penn thinks the fellows are overstepping committee bylaws",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Basel and Zurich shared grant line 408-B in 2022",
                    ],
                    "falsely_believes": [
                        "Her Econometrica manuscript is permanently dead after this morning's minutes",
                    ],
                    "hides": [
                        "How sharply losing that publication still stings beneath her calm exterior",
                    ],
                    "must_not_know": [
                        "That Lindqvist just boarded a flight to Boston and sent a restoration lure toward her inbox",
                    ],
                    "nested_tom": [
                        "Nora believes Miriam thinks she does not care about academic prestige anymore",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Basel and Zurich shared a 2022 Swiss grant line",
                    ],
                    "falsely_believes": [
                        "His fellow-filed brief will be admitted directly into Monday's trustee packet",
                    ],
                    "hides": [
                        "His growing respect for Nora's forensic speed",
                    ],
                    "must_not_know": [
                        "That Walter Penn's interim directive is about to trigger the legal-counsel exception on his Procedural Scales Bind",
                    ],
                    "nested_tom": [
                        "Tobias believes Gert thinks the conflict brief is partisan retaliation",
                    ],
                },
            },
            "cause_and_effect": "Konrad rejects the gilded chair and compares Keller's silencing clause directly to Lindqvist's coercion -> Because of that, trg_basel_glass_ledger binds Keller's aristocratic pride to an open merits test and exposes Brunner's suppressed 2024 dataset right as Lindqvist boards a plane for Vermont.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Instantly repents, apologizes for offering the chair, and vows to help defeat Lindqvist.",
                    "original_chosen_reaction": "Stings sharply at the comparison, defends pragmatic patronage unsentimentally, yet accepts a tough 40-hour merits test before Lindqvist's flight alert snaps the room cold.",
                    "new_light_reframe": "Keeps Keller formidable and sovereign while proving Konrad's psychological mirror actually bit deep.",
                    "voice_fingerprint_check": "Patrician crispness ('cramped offices nobody reads', 'without raising your voice', 'Kloten Airport').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gasps in shock and asks Konrad what they should do now.",
                    "original_chosen_reaction": "Cuts straight past the bribery drama to ask the exact empirical question about Brunner's suppressed 2024 dataset.",
                    "new_light_reframe": "Centers the real intellectual craft of the story—authentic voluntary reciprocity defeating hollow control.",
                    "voice_fingerprint_check": "Clinical anthropological precision ('one empirical question', 'rural Vermont fellowship', 'replicates').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet satisfaction that pure unsentimental truth moved Keller more cleanly than any acoustic cadence ever could; sharp tactical focus on Lindqvist's flight.",
                    "whole_life_pressure": "His Zurich legal retainer never replied to his Thursday email.",
                    "sensory_perceptions": {
                        "sight": "Ivory contract pushed back to Keller's sleeve; dark phone screen lighting Keller's pale face.",
                        "hearing": "Double vibration against walnut wood; Keller's clipped news from Kloten Airport.",
                        "touch_and_kinesthetics": "Warmth of Miriam's hand brushing the edge of the oak chair beside him.",
                        "smell": "Cooling bergamot tea and autumn air through the tall sash.",
                        "taste": "Dry neutral stillness.",
                    },
                    "triggered_memories": ["Standing across from Martin Lindqvist in a Zurich conference room watching him smile over a client spreadsheet."],
                    "emotions": {"surface_emotion": "cool unhurried focus", "hidden_underlying_emotion": "sharp electric focus knowing Lindqvist is coming onto their turf"},
                    "needs": ["Brief Prof. Gert honestly on the 2021 co-funding truth", "Prepare Tobias and Nora before Lindqvist lands"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "The newly bound Glass Ledger Reframing makes mimicking Lindqvist's backroom tactics feel beneath her dignity.",
                    "whole_life_pressure": "Jet lag throbbing faintly behind her right temple.",
                    "sensory_perceptions": {
                        "sight": "Zurich liaison message glowing cleanly on her screen; Konrad's steady unblinking eyes.",
                        "hearing": "The quiet snap of the ivory folder shutting under her hand.",
                        "touch_and_kinesthetics": "Cool aluminum rim of her phone; silk lining inside her cashmere cuff.",
                        "smell": "Polished walnut and faint lemon steam.",
                        "taste": "Dry mineral fatigue.",
                    },
                    "triggered_memories": ["Martin Lindqvist raising a champagne glass in Geneva after buying out an opposing lab's survey archive."],
                    "emotions": {"surface_emotion": "aristocratic iron composure", "hidden_underlying_emotion": "cold patrician fury that Martin is flying in to corner her"},
                    "needs": ["Hold Konrad and Miriam to an airtight merits brief", "Prepare her sealed Brunner affidavit if Martin pushes too far"],
                    "intentions": "Step out to greet Prof. Gert calmly, check into her Montpelier suite, and wait to see whether Konrad delivers.",
                    "internal_monologue": "Martin on a plane to Boston. He thinks I came here to cut a quiet deal because I am afraid of him. Very well, Konrad. Give me an airtight record by tomorrow, and let us watch Martin try to smile through it.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop aligns completely with her authentic craft and meaning—protecting uncorrupted research rather than winning parlor games.",
                    "whole_life_pressure": "Her handwritten notes from three dairy cooperatives are sitting unsecured in her attic drawer.",
                    "sensory_perceptions": {
                        "sight": "Keller going bone-still over her phone; the blue binder resting intact beside the silver tray.",
                        "hearing": "Keller naming Kloten Airport and Boston.",
                        "touch_and_kinesthetics": "Fingers steady against the cool walnut edge.",
                        "smell": "Bergamot and faint cedar wax.",
                        "taste": "Clean sharp clarity.",
                    },
                    "triggered_memories": ["Sitting at a kitchen table in Stowe while a retired farmer explained why neighbors keep promises better than contracts."],
                    "emotions": {"surface_emotion": "razor calm", "hidden_underlying_emotion": "fierce protective pride in her real fieldwork"},
                    "needs": ["Get downstairs to Tobias and Nora immediately", "Tell Prof. Gert the truth about 2021 before Lindqvist spins it"],
                    "intentions": "Exit the parlor beside Konrad with the binder and brace the others for Lindqvist's arrival.",
                    "internal_monologue": "My dairy co-op interviews replicated Brunner's suppressed 2024 trial in open daylight. That is why Martin Lindqvist boarded a plane. He is not touching one margin of those interviews.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 makes him deeply suspicious of sudden Saturday interventions from university counsel.",
                    "whole_life_pressure": "His wife Ruth texting to ask if he is coming home for late lunch.",
                    "sensory_perceptions": {
                        "sight": "Walter Penn's signed PDF bearing the dean's interim seal on his phone screen.",
                        "hearing": "Chairs scraping faintly beyond the parlor oak doors.",
                        "touch_and_kinesthetics": "Stiff cream envelope tucked into his tweed pocket after printing Penn's notice at the clerk's desk.",
                        "smell": "Fresh printer ink.",
                        "taste": "Dry peppermint.",
                    },
                    "triggered_memories": ["Reading a near-identical counsel hold memo in October 2019."],
                    "emotions": {"surface_emotion": "grim institutional reserve", "hidden_underlying_emotion": "quiet resolve to find out who whispered in Walter Penn's ear"},
                    "needs": ["Deliver Penn's formal notice to the fellows", "Demand the unvarnished truth from Konrad before evening"],
                    "intentions": "See Dr. Keller off smoothly and confront all four fellows in the seminar library with counsel's seal.",
                    "internal_monologue": "Walter Penn sealing graduate-fellow conflict briefs on a Saturday afternoon. Somebody leaned hard on the administration. Time to hear what actually happened behind that oak door.",
                    "offscreen_activity": "Prof. Gert prints university counsel Walter Penn's interim directive at the clerk's station, seals it in a cream office envelope, and prepares to walk down to the seminar library.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Cool technical conviction that institutional stability belongs to architects who plan three moves ahead of amateur idealists.",
                    "whole_life_pressure": "Two corporate advisory clients in Frankfurt expecting his behavioral-compliance white paper by Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Runway mist outside the Zurich business-class cabin window; Nora's Econometrica manuscript PDF open on his tablet.",
                        "hearing": "Cabin door latching with a dull pneumatic seal.",
                        "touch_and_kinesthetics": "Brushed-aluminum briefcase resting neatly beside his wool overcoat.",
                        "smell": "Hot cabin espresso and clean leather.",
                        "taste": "Dark bitter roast.",
                    },
                    "triggered_memories": ["Watching Konrad walk out of Zurich's sixth-floor seminar room in February without even taking his coffee mug."],
                    "emotions": {"surface_emotion": "serene clinical amusement", "hidden_underlying_emotion": "sharp annoyance that Helene Keller tried to settle Vermont behind his back"},
                    "needs": ["Send the Econometrica reconsideration note to Nora before takeoff", "Arrive in Vermont Sunday morning ahead of Monday's vote"],
                    "intentions": "Dispatch his tailored note through Econometrica's editorial queue and review the Alder Ridge accreditation bylaws over the Atlantic.",
                    "internal_monologue": "Helene always preferred velvet gloves to clean spreadsheets. Let her charm Vermont this afternoon. By the time my wheels touch Boston, the economist girl will have a much more interesting email waiting.",
                    "offscreen_activity": "Before cabin takeoff from Zurich, Dr. Martin Lindqvist sends an editorial-board reconsideration trigger on Nora's Econometrica paper requesting an in-person Sunday review coffee in Vermont.",
                },
            ],
        },
        "screenplay_beat": {"script": s19},
        "player_handoff": {
            "active_dilemma": "You bound Dr. Helene Keller to an open-merit evidentiary test and learned Miriam's fieldwork replicates Dr. Brunner's suppressed 2024 proof—just as Martin Lindqvist boarded a flight to Vermont in person.",
            "prompt": "How do you brief the others downstairs and handle Prof. Gert when he arrives with whatever landed on his desk?",
        },
    }
    beats.append((p19, b19))

    # =========================================================================
    # BEAT 20: Sat Oct 17, 2026 - 4:45 PM | Seminar Library | "The Counsel's Seal"
    # Tests SCOPE EXCEPTION on trg_procedural_mercy_bind + reactivates trg_nora_proxy_pride!
    # =========================================================================
    p20 = (
        "After seeing Dr. Keller down to her car without letting her set terms in the corridor, I regroup with Miriam, "
        "Tobias, and Nora in the seminar library across the afternoon to integrate Nora's 2022 Swiss registry sheet into "
        "our merits record. At 4:45 PM, as amber dusk slants across the reading tables and Prof. Gert walks in carrying "
        "a stamped cream envelope from the administration wing, I do not conceal Basel's 2021 co-funding for a single "
        "second: I tell Gert openly that Martin Lindqvist is flying in tonight, hand him Nora's 2022 registry sheet, and "
        "ask him straight what university counsel just put inside that envelope."
    )
    s20 = "\n".join([
        "INT. SEMINAR LIBRARY - LATE AFTERNOON",
        "",
        "Low amber October light cuts slantwise across three oak tables crowded with grant riders and Swiss registry printouts. Prof. Gert stands at the end of the central table, breaking the crimson seal of a cream legal-counsel envelope with one blunt thumb. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_seminar_library",
            magnitude=25,
            changes={
                "lighting": "low_amber_late_afternoon_sun_across_stacks",
                "atmosphere": "high_stakes_legal_and_prestige_fracture",
            },
            cause="Prof. Gert enters the seminar library bearing university counsel's Saturday directive",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "seminar_library"},
            cause="Konrad proactively discloses the 2021 Basel-Zurich registry trail and Lindqvist's imminent arrival to Gert",
        ),
        "",
        "PROF. GERT",
        "Martin Lindqvist flying in person, and a 2022 Swiss registry sheet showing Basel and Zurich co-funding Dr. Brunner together. At least you handed it to me before sunset, Mr. Lindner. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "seminar_library",
                "emotional": "clipped_wary_formality -> grim_sharpened_resolve",
                "knowledge_gained": "basel_and_zurich_co_funded_brunner_and_lindqvist_is_flying_to_vermont",
            },
            cause="Konrad puts the 2022 Swiss registry sheet and Lindqvist's flight directly into Gert's hands",
        ),
        "Because if you had waited until morning, my procedural patience would have run out right beside my sixteen-hour clock. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_mirror_of_2019",
            trigger_id="trg_mirror_of_2019",
            targets=["npc_prof_gert"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "past_16h_horizon_held_by_konrads_voluntary_candor"},
            cause="Konrad's voluntary disclosure of the Basel-Zurich co-funding keeps Gert's Mirror of 2019 procedural rigor intact past 16 hours",
        ),
        "Now listen carefully to what university legal counsel Walter Penn sent over with the dean's interim seal.",
        "Effective immediately, all graduate-fellow-filed conflict briefs are sealed from Monday's trustee docket pending outside accreditation review. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_counsel_directive",
            magnitude=75,
            changes={
                "ownership_possession": "npc_prof_gert_laid_on_library_table",
                "spatial_location": "seminar_library_central_table",
                "functional_or_digital_state": "official_dean_and_counsel_seal_on_fellow_filed_briefs",
            },
            cause="Gert places Walter Penn's official interim dean directive squarely onto the library table",
        ),
        "",
        "Tobias lifts the stamped sheet cleanly, reading two crisp paragraphs while the room goes taut. When he sets it down, his shoulders drop half an inch out of stiff formality into sharp trial-lawyer lucidity. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_procedural_mercy_bind",
            trigger_id="trg_procedural_mercy_bind",
            targets=["npc_tobias"],
            magnitude=75,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "overridden_by_official_dean_and_counsel_directive_exception",
            },
            cause="Walter Penn's official dean directive explicitly triggers Exception #2 of The Procedural Scales Bind",
        ),
        "",
        "TOBIAS",
        "Official counsel directive with the dean's counter-signature. Technically, that ends my standing to file anything on Monday, and it lifts every obligation I had to stay in this fight.",
        "So let me say this purely on my own name, Professor Gert. Read line nine of Walter Penn's order.",
        "He sealed graduate-fellow-filed briefs. He did not seal committee-requested evidentiary exhibits entered directly by the ethics board chair. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "seminar_library",
                "emotional": "startled_alert_alarm -> fierce_autonomous_legal_clarity",
                "social_relational": "chooses_alliance_freely_even_after_bind_exception_fires",
            },
            cause="Freed by the official counsel exception, Tobias deliberately spots the chair-exhibit loophole on his own convictions",
        ),
        "If you formally request our conflict packet as chair's exhibits tonight, counsel's seal cannot touch a single tab.",
        "",
        "A faint dry glint crosses Gert's spectacles. He taps the cream envelope once against his palm.",
        "",
        "PROF. GERT",
        "Remind me never to let you argue against my committee when you pass the bar, Tobias. Bring the full clean exhibit packet to my office mail slot by ten tonight, and I will hold an evidentiary walk-through at noon tomorrow with Dr. Keller present.",
        "",
        "Before Miriam can answer, Nora's phone chimes sharply beside her open laptop. She reads the short glowing header, and every line of relaxed alliance cools out of her posture in two seconds flat. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "activation_status": "active",
                "intensity_level": "reignited_by_econometrica_restoration_offer_beside_miriam_basel_chair",
            },
            cause="Econometrica's expedited reconsideration note tied to Lindqvist reignites Nora's suppressed prestige ambition right as Miriam's work commands Basel's attention",
        ),
        "",
        "NORA",
        "Well. Speak of the devil's airfare. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "seminar_library",
                "emotional": "razor_skeptical_alertness -> barbed_guarded_temptation",
                "knowledge_gained": "econometrica_offered_expedited_second_review_pending_sunday_coffee_with_lindqvist",
            },
            cause="Nora receives Econometrica's surprise reconsideration email linking directly to a Sunday morning coffee with Lindqvist",
        ),
        "Econometrica's managing editor just reopened my rejected manuscript for expedited second-round review. One little scheduling note at the bottom: visiting advisory reviewer Dr. Martin Lindqvist requested a private ten-thirty coffee on the Commons terrace tomorrow morning.",
        "Before anybody starts lecturing me about solidarity, Miriam just turned down a three-year Basel chair while I am sitting here with an archive probation letter in my permanent file. Do not expect me to swear off my own career before I hear what the man puts on the table.",
    ])

    b20 = {
        "turn_metadata": {
            "beat_id": 20,
            "scene_title": "The Counsel's Seal",
            "location_id": "loc_seminar_library",
            "in_world_timestamp": "2026-10-17T16:45:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 11 minutes",
            "calendar_check": "Advances monotonically +3h 11m from 2026-10-17T13:34:00Z to 2026-10-17T16:45:00Z; all five assemble in the seminar library as dusk gathers.",
            "why_cut_here": "Cuts on Nora's barbed, completely human refusal to promise she will reject Lindqvist's Sunday Econometrica lifeline right after Tobias bypasses counsel's seal freely.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gert wants clean unvarnished disclosure before risking his committee against university counsel; Tobias wants Exhibit B kept alive; Nora wants her doctoral career not to be collateral damage.",
                    "what_if_they_fail": "Counsel buries Monday's evidence before Lindqvist even lands, or Nora defects to Lindqvist's camp Sunday morning.",
                    "why_now": "Walter Penn's interim seal just arrived, Gert's exhibit slot locks at 10:00 PM, and Lindqvist's Econometrica email just hit Nora's phone.",
                },
                "value_charge_flip": "fellows_united_front: solid -> fractured_by_lindqvist_career_lure",
                "active_opposition_and_clock": "10:00 PM chair-exhibit mail-slot deadline; Sunday 10:30 AM Lindqvist-Nora coffee; Sunday noon evidentiary walk-through.",
                "someone_behaves_badly": "Nora throws Miriam's rejected Basel chair back across the table and refuses to pledge loyalty over her own Econometrica survival.",
            },
            "core_problem": "Official university counsel tries to gag the fellows right as Lindqvist splits their coalition by dangling Nora's exact career lifeline.",
            "pressure_and_dilemma": "Even when Tobias finds a legal loophole freely after his trigger exception fires, Nora cannot sacrifice her flagship publication without real cost—and pressuring her clumsily will push her straight into Lindqvist's hands.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam stays sharply attuned to both the Brunner-Appendix C link and Nora's sudden career fork.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Reactivates from suppressed to active/firing! Hearing Miriam turned down a prestigious Basel chair while her own probation sits on file collides directly with Lindqvist's Econometrica lure.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "blocked_by_exception",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "SCOPE EXCEPTION FIRED: Walter Penn's official dean/counsel directive explicitly overrides the bind—proving Tobias's decision to find the chair-exhibit loophole is 100% genuine free will.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "firing",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Past its original 16h window, yet reinforced by Konrad's voluntary disclosure of Basel's 2021 co-funding; Gert uses his chair authority to counter counsel's gag.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller is absent at her Montpelier hotel awaiting Sunday noon's evidentiary walk-through.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "Basel and Zurich co-funded Dr. Brunner in 2022",
                        "Martin Lindqvist is flying to Vermont in person",
                        "University counsel Walter Penn sealed fellow-filed briefs, leaving chair-requested exhibits open",
                        "Econometrica just offered Nora a Sunday 10:30 AM coffee with Lindqvist",
                    ],
                    "falsely_believes": [
                        "Keller has already handed Konrad everything Basel intends to submit tomorrow",
                    ],
                    "hides": [
                        "His quiet satisfaction at Tobias spotting line nine of Walter Penn's order",
                    ],
                    "must_not_know": [
                        "That Keller is still holding Dr. Brunner's sealed January 2025 ethical-release affidavit in reserve",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks a rural chair will rubber-stamp an administrative seal",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Walter Penn sealed fellow-filed briefs, releasing his Procedural Scales Bind via its official-directive exception",
                        "Gert accepted his chair-exhibit loophole with a 10:00 PM mail-slot deadline",
                        "Lindqvist just dangled an Econometrica restoration coffee in front of Nora for Sunday 10:30 AM",
                    ],
                    "falsely_believes": [
                        "Nora might walk away from the group completely tomorrow morning",
                    ],
                    "hides": [
                        "A sharp flash of disappointment that Nora is even considering sitting down with Lindqvist",
                    ],
                    "must_not_know": [
                        "What Konrad plans to say to Nora before 10:30 AM tomorrow",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora thinks everyone in this room is asking her to play martyr for Miriam",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Miriam turned down a three-year Basel chair upstairs while Nora carries a permanent probation letter",
                        "Econometrica's managing editor reopened her manuscript pending a 10:30 AM Sunday coffee with Lindqvist",
                    ],
                    "falsely_believes": [
                        "Lindqvist's restoration offer might actually be an independent second-round review with no hidden string attached to Appendix C",
                    ],
                    "hides": [
                        "Her sharp, gnawing dread that rejecting Lindqvist leaves her empty-handed on the job market",
                    ],
                    "must_not_know": [
                        "That Lindqvist already intends to demand silence on Appendix C in exchange for his editorial step-aside",
                    ],
                    "nested_tom": [
                        "Nora believes Miriam thinks she is weak for even reading the email",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Tobias kept their evidence alive freely even after counsel's directive released him",
                        "Lindqvist just aimed an Econometrica lifeline straight at Nora's biggest career wound",
                    ],
                    "falsely_believes": [
                        "Gert's Sunday noon walk-through will settle the Zurich-Basel conflict before Monday's vote",
                    ],
                    "hides": [
                        "Her quiet sympathy for Nora's position beneath her own steady refusal to flinch",
                    ],
                    "must_not_know": [
                        "That Lindqvist is already studying Alder Ridge's personal-conflict bylaws to attack her relationship with Konrad",
                    ],
                    "nested_tom": [
                        "Miriam believes Nora thinks everyone judges her ambition",
                    ],
                },
            },
            "cause_and_effect": "Konrad hands Gert the 2022 Basel-Zurich registry sheet openly -> Because of that, Gert honors Tobias's chair-exhibit loophole to defeat university counsel's gag (firing the exception on trg_procedural_mercy_bind), right as Lindqvist's Econometrica lifeline reactivates Nora's prestige hunger and threatens to fracture their coalition before Sunday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Despairs that university legal counsel crushed their entire case.",
                    "original_chosen_reaction": "Acknowledges openly that counsel's seal frees him from any obligation, then calmly invokes line nine on his own convictions to hand Gert the chair-exhibit loophole.",
                    "new_light_reframe": "Proves that genuine integrity survives even when an external psychological bind lifts.",
                    "voice_fingerprint_check": "Statute-reading sharpness ('line nine', 'committee-requested evidentiary exhibits', 'on my own name').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Dramatically deletes the Econometrica email to prove her noble friendship.",
                    "original_chosen_reaction": "Names the exact asymmetry between Miriam's Basel chair and her own probation letter and refuses to promise anything before hearing Lindqvist's terms.",
                    "new_light_reframe": "Preserves real psychological stakes and refuses cheap solidarity theater.",
                    "voice_fingerprint_check": "Blunt career calculus ('permanent file', 'expedited second-round review', 'swear off my own career').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Admiration for Tobias's uncoerced stand paired with sharp recognition that Lindqvist just struck Nora's exact soft spot.",
                    "whole_life_pressure": "His boots are still damp along the seams from the morning overlook walk.",
                    "sensory_perceptions": {
                        "sight": "Crimson wax seal broken on cream linen stock; Nora's cold glare above her glowing phone.",
                        "hearing": "Prof. Gert's dry praise of Tobias's legal loophole; Nora's clipped voice cutting across the dusk.",
                        "touch_and_kinesthetics": "Cool oak chair back under his palm.",
                        "smell": "Old library bindings, autumn dust, fading woodsmoke from the hall.",
                        "taste": "Bitter cold tea.",
                    },
                    "triggered_memories": ["Seeing a brilliant junior economist in Zurich accept an endowed fellowship and stop publishing critical work within a year."],
                    "emotions": {"surface_emotion": "steady unhurried calm", "hidden_underlying_emotion": "tactical urgency to reach Nora tomorrow before Lindqvist buys her"},
                    "needs": ["Assemble the clean chair-exhibit packet before 10:00 PM", "Leave Nora room tonight so she does not feel cornered"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 holds firm because Konrad met him with candor before dusk; his pride hates outside counsel dictating to his committee.",
                    "whole_life_pressure": "Ruth left a voicemail reminding him the hardware store closes at five.",
                    "sensory_perceptions": {
                        "sight": "Four sharp young faces lit by slanting amber sun; Nora's sudden cool withdrawal.",
                        "hearing": "Tobias citing line nine without a tremor.",
                        "touch_and_kinesthetics": "Thick counsel envelope creased under his thumb.",
                        "smell": "Dusty book cloth and dry paper.",
                        "taste": "Stale afternoon tea.",
                    },
                    "triggered_memories": ["Standing alone in a hallway in 2019 regretting that he had not asked one harder question."],
                    "emotions": {"surface_emotion": "wry institutional command", "hidden_underlying_emotion": "unexpected respect for the backbone of these graduate fellows"},
                    "needs": ["Receive the clean exhibit packet by 10:00 PM", "Convene Keller and the principals at noon Sunday"],
                    "intentions": "Leave the fellows to finalize the exhibit packet and notify Dr. Keller of tomorrow's noon walk-through.",
                    "internal_monologue": "Well played, Tobias. Penn sealed fellow filings, not my own chair exhibits. Now let us see whether Nora lets Martin Lindqvist buy her back over a cup of Sunday coffee.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "With the Procedural Scales Bind cleanly overridden by Penn's directive, his choice feels lighter and entirely his own.",
                    "whole_life_pressure": "Still needs to call his father back about the property-tax extension before six.",
                    "sensory_perceptions": {
                        "sight": "Nora's chin lifting defensively over her phone; Gert's dry approving glance.",
                        "hearing": "Nora naming the disparity between Miriam's Basel chair and her own probation file.",
                        "touch_and_kinesthetics": "Heavy paper of Penn's directive resting near his wrist.",
                        "smell": "Warm laser toner and amber-lit dust.",
                        "taste": "Dry neutral air.",
                    },
                    "triggered_memories": ["Watching a brilliant law-review classmate take a bad firm offer because nobody offered her a real alternative."],
                    "emotions": {"surface_emotion": "steady courtroom clarity", "hidden_underlying_emotion": "genuine worry for Nora without wanting to preach at her"},
                    "needs": ["Finish tabbing Gert's chair-exhibit packet before ten", "Give Nora space without losing her"],
                    "intentions": "Stay steady on the packet and let Nora breathe rather than turning the room into a loyalty trial.",
                    "internal_monologue": "Counsel lifted every rule binding me, and I still wanted to find line nine. That feels clean. As for Nora, lecturing her right now is the fastest way to hand her straight to Lindqvist.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator burns bright again right beside real economic anxiety over her probation letter.",
                    "whole_life_pressure": "Her doctoral stipend review comes up in six weeks.",
                    "sensory_perceptions": {
                        "sight": "Econometrica's official letterhead glowing on her phone; Miriam watching her without condescension.",
                        "hearing": "Gert naming tomorrow's noon walk-through.",
                        "touch_and_kinesthetics": "Phone edge warm in her palm; blazer collar tight around her throat.",
                        "smell": "Old bindings and cool evening air creeping under the mullion.",
                        "taste": "Sharp adrenaline bitterness.",
                    },
                    "triggered_memories": ["Reading her advisor's warning that an unplaced econometrician rarely gets a second flagship shot."],
                    "emotions": {"surface_emotion": "cool prickly defiance", "hidden_underlying_emotion": "torn between fierce pride in her own paper and dread of being used by Lindqvist"},
                    "needs": ["Protect her career from becoming collateral damage", "Decide on her own terms how to face Lindqvist at 10:30 AM"],
                    "intentions": "Help finish the factual citations she already committed to, then walk out to think alone before tomorrow morning.",
                    "internal_monologue": "Miriam gets offered a Swiss chair just for saying no, and I get a probation letter and a dead manuscript. If Lindqvist thinks he can buy me cheap, he is wrong, yet nobody in this room pays my rent if Econometrica stays shut.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop stays calm; her genuine empathy for Nora's bind tempers any urge to argue.",
                    "whole_life_pressure": "Her attic radiator needs bleeding before temperatures drop below freezing tonight.",
                    "sensory_perceptions": {
                        "sight": "Amber sun fading off the oak shelves; Nora's guarded posture across the table.",
                        "hearing": "Gert setting the ten o'clock deadline for the chair's exhibit slot.",
                        "touch_and_kinesthetics": "Cool brass clip of the binder resting under her palm.",
                        "smell": "Dusty paper and cool October dusk.",
                        "taste": "Faint dark coffee.",
                    },
                    "triggered_memories": ["A colleague in her second year choosing a corporate consultancy because academic prestige felt rigged."],
                    "emotions": {"surface_emotion": "quiet steady composure", "hidden_underlying_emotion": "unflinching respect for Nora's honesty mixed with bone-deep tiredness"},
                    "needs": ["Get Gert's clean exhibit packet delivered by ten", "Find one quiet unarmored hour with Konrad tonight before Sunday breaks open"],
                    "intentions": "Keep her tone free of judgment toward Nora and finish the factual exhibit packet cleanly.",
                    "internal_monologue": "Nora is not wrong about the asymmetry. Nobody owes us martyrdom. Let us finish Gert's packet cleanly by ten, and let Nora make her own call tomorrow morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "The Glass Ledger Reframing keeps her committed to facing Lindqvist on open merits rather than cutting a secret side deal.",
                    "whole_life_pressure": "Her Basel board treasurer left a second voicemail asking why she changed flights.",
                    "sensory_perceptions": {
                        "sight": "Crisp twilight over Montpelier's brick rooftops from her inn suite window.",
                        "hearing": "Soft chime of Prof. Gert's email inviting her to tomorrow's noon evidentiary walk-through.",
                        "touch_and_kinesthetics": "Heavy sealed envelope containing Dr. Brunner's January 2025 ethical-release affidavit resting inside her leather valise.",
                        "smell": "Cedar closet and fresh rain-washed air.",
                        "taste": "Dry white wine.",
                    },
                    "triggered_memories": ["Dr. Brunner handing her the sealed release envelope in January and asking her never to let Martin bury the data."],
                    "emotions": {"surface_emotion": "composed anticipation", "hidden_underlying_emotion": "sharp patrician readiness for tomorrow's collision with Martin"},
                    "needs": ["Confirm attendance for Sunday noon", "Keep Basel's treasurer calm until Monday afternoon"],
                    "intentions": "Confirm Sunday noon with Prof. Gert and wait to see whether Konrad and Miriam deliver an airtight packet.",
                    "internal_monologue": "Noon tomorrow in Gert's chamber. Good. Let Martin fly all night if he likes; I brought Brunner's own ink in my suitcase.",
                    "offscreen_activity": "From her Montpelier suite, Dr. Helene Keller confirms her attendance at Prof. Gert's Sunday noon evidentiary walk-through and inspects the sealed envelope containing Dr. Brunner's January 2025 affidavit.",
                },
            ],
        },
        "screenplay_beat": {"script": s20},
        "player_handoff": {
            "active_dilemma": "Tobias used the chair-exhibit loophole freely after counsel's directive released his bind, Gert expects the clean packet by 10:00 PM, and Nora just got an Econometrica reconsideration lure tied to a Sunday 10:30 AM coffee with Lindqvist.",
            "prompt": "How do you wrap up the chair-exhibit packet before ten and spend the quiet hours of Saturday night before Sunday's storm?",
        },
    }
    beats.append((p20, b20))

    return beats


def build_beats_21_to_24() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 21-24."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 21: Sat Oct 17, 2026 - 10:15 PM | Miriam's Attic Study | "Warmth Without Armor"
    # 50% NON-GRAPHIC SOFT-EROTIC SENSUAL PROSE BEAT (strictly adult 25+, zero clichés)
    # =========================================================================
    p21 = (
        "After we finish tabbing Prof. Gert's clean chair-exhibit packet with Tobias and slip the sealed folder through "
        "Gert's mail slot at nine fifty-five, I let Nora walk back to her dorm unpressured and climb the quiet attic stairs "
        "to Miriam's study at 10:15 PM. Setting my briefcase beside the radiator with zero parlor cues and zero strategic "
        "distance, I ask Miriam plainly whether turning down a three-year Basel chair felt like relief or a wound, and what "
        "happens to the two of us if Monday's trustee vote splits this ridge apart."
    )
    s21 = "\n".join([
        "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - NIGHT",
        "",
        "Cold October wind brushes the pitched slate eaves. Inside, the cast-iron radiator ticks softly beneath a single shaded amber lamp. Miriam drops her heavy wool coat across the desk chair and turns toward Konrad, unhurried and wide awake. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_miriam_study",
            magnitude=25,
            changes={
                "lighting": "low_amber_shaded_lamp_over_wool_quilt",
                "atmosphere": "unarmored_sensual_quiet_before_sunday_storm",
            },
            cause="Konrad and Miriam return alone to the warm attic study after filing Gert's chair-exhibit packet",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "miriam_attic_study",
                "emotional": "braced_clear_eyed_readiness -> quiet_unguarded_presence",
            },
            cause="Konrad drops tactical armor completely in Miriam's lamp-lit attic",
        ),
        "",
        "MIRIAM",
        "Neither a wound nor heroic theater, Konrad. Watching Helene Keller push that ivory contract across the table felt like looking at a very expensive glass box with good ventilation.",
        "I would have had an endowed lab, clean stationery, and ten years of wondering which paragraph I softened to keep the rent paid. That is not craft. That is just a prettier way to go numb.",
        "What actually scared me for five seconds in that parlor was looking at you and realizing I did not want to take a chair anywhere unless you were walking through the same front door at night.",
        "",
        "She steps straight into his reach, catching the open wool lapel of his shirt with both warm hands. She tilts her face up and kisses the corner of his mouth first, slow and deliberate, before her lips settle warmly against his. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "miriam_attic_study",
                "emotional": "electrified_clear_eyed_resolve -> deep_sensual_unmasked_devotion",
                "trust_in_konrad": "unreserved_adult_intimacy_without_leverage",
            },
            cause="Miriam initiates unhurried, completely chosen physical intimacy without any condition or defense",
        ),
        "",
        "MIRIAM",
        "Listen to me, because Martin Lindqvist lands in twelve hours and neither of us gets an easy morning after tonight.",
        "Stop asking what happens if Monday splits this ridge apart. I am twenty-five, I pack light, and I am not letting Swiss advisory clauses or trustee minutes decide whose warmth I wake up beside.",
        "Stay right here. Do not talk strategy for one whole minute.",
        "",
        "Miriam slides one palm up the warm skin at the side of his neck into the hair at his nape, pulling him down into a deeper, unhurried kiss. Her breath moves warm across his lips as she eases her heavy charcoal sweater over her shoulders and drops it onto the armchair, leaving the thin cotton collar open along her collarbone. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={"physiological": "flushed_warm_sensual_closeness"},
            cause="Unmasked skin-to-skin warmth and slow kissing replace institutional tension",
        ),
        "",
        "MIRIAM",
        "Your hands are still cold from that oak hallway. Here, put them right there along my collar. Better.",
        "There is no parlor trick in the world that feels like this, Konrad. Just your mouth at my throat, your weight steady against mine, and nobody keeping score in the dark.",
        "",
        "She tilts her chin back softly as his lips trace the warm line below her ear down to the hollow of her collarbone, her fingers tightening warmly along his chest while she exhales a quiet, low laugh against his temple. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=25,
            changes={"activation_status": "suppressed", "intensity_level": "quieted_by_full_unarmored_physical_presence"},
            cause="Complete physical and emotional presence temporarily quiets Miriam's analytical puzzle loop",
        ),
        "",
        "MIRIAM",
        "Come over to the quilt before that radiator dies down for the night. Keep your hand right where it is, Konrad. Tomorrow we take on Zurich and Basel both, and tonight belongs strictly to us.",
        "",
        "She guides him smoothly down beside her onto the heavy wool quilt, pulling his warmth flush against hers while her fingertips reach back and click the shaded amber lamp off.",
    ])

    b21 = {
        "turn_metadata": {
            "beat_id": 21,
            "scene_title": "Warmth Without Armor",
            "location_id": "loc_miriam_study",
            "in_world_timestamp": "2026-10-17T22:15:00Z",
            "in_world_day_label": "Saturday, Oct 17, 2026, 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h 30m from 2026-10-17T16:45:00Z to 2026-10-17T22:15:00Z; after delivering Gert's exhibit packet at 9:55 PM, Konrad and Miriam withdraw alone to her North Hall attic study.",
            "why_cut_here": "Cuts on warm, non-graphic sensual closeness as Miriam clicks off the amber lamp—providing genuine human depth and contrast right before Sunday's transatlantic collision.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad fully present without strategy or fear of Monday; Konrad wants to know whether rejecting Basel left a hidden wound.",
                    "what_if_they_fail": "They face Martin Lindqvist tomorrow as cautious tactical allies instead of two people fighting for a shared life.",
                    "why_now": "Gert's 10:00 PM packet deadline just closed, and Martin Lindqvist lands within twelve hours.",
                },
                "value_charge_flip": "relational_vulnerability: guarded_against_monday -> openly_claimed_sensual_solidarity",
                "active_opposition_and_clock": "Martin Lindqvist landing in New England overnight; Nora's 10:30 AM Sunday coffee; Sunday noon evidentiary walk-through.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Both Konrad and Miriam know Monday's trustee vote could separate them or strip their academic shelter, making emotional attachment feel dangerous on the eve of Lindqvist's arrival.",
            "pressure_and_dilemma": "Holding back protects against loss if Monday goes wrong, yet withholding closeness turns their alliance into the exact hollow detachment they refused in Keller's parlor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "suppressed_by_context",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Quieted organically by unarmored physical intimacy and complete candor, though not dissolved.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora is alone in her dorm wrestling with Econometrica's Sunday coffee invitation.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "suppressed_by_context",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Remains overridden by Walter Penn's official counsel directive; Tobias acted freely tonight finishing Gert's packet.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Gert is home reviewing the exhibit packet delivered to his mail slot before Sunday noon.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller awaits Sunday noon's walk-through to judge whether Konrad and Miriam built an airtight merits case.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Gert's chair-exhibit packet is safely inside his mail slot before the 10:00 PM deadline",
                        "Neither she nor Konrad wants a gilded Basel chair bought with buried footnotes",
                        "She is choosing Konrad openly regardless of Monday's institutional outcome",
                    ],
                    "falsely_believes": [
                        "Konrad's entire Zurich history is already out in plain daylight",
                    ],
                    "hides": [
                        "How fiercely she hopes tomorrow's fight leaves them both standing on this ridge",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist's overnight plane just cleared customs or that Lindqvist knows about their attic nights",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she might still regret turning down Basel's endowment",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Her Econometrica paper is reopened pending a 10:30 AM Sunday coffee with Dr. Martin Lindqvist",
                        "Gert received the chair-exhibit packet at 9:55 PM",
                    ],
                    "falsely_believes": [
                        "She can sit across from Lindqvist tomorrow without getting pulled into a quiet trade",
                    ],
                    "hides": [
                        "That she already laid out her sharpest charcoal wool blazer for 10:30 AM",
                    ],
                    "must_not_know": [
                        "That Konrad plans to intercept her five minutes before Lindqvist arrives tomorrow morning",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she already decided to defect",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "The chair-exhibit packet landed cleanly in Gert's locked slot at 9:55 PM",
                        "Konrad walked upstairs with Miriam to North Hall",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist will not arrive in Vermont until late Sunday afternoon",
                    ],
                    "hides": [
                        "His lingering worry over Nora's silence when she walked back to her dorm",
                    ],
                    "must_not_know": [
                        "That Lindqvist already filed a Swiss copyright hold on Brunner's 2024 methodology with Walter Penn",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam thinks he is still holding a grudge over Friday night",
                    ],
                },
            },
            "cause_and_effect": "Konrad and Miriam deliver the clean chair-exhibit packet before ten and reject Keller's gilded box -> Because of that, their unarmored closeness deepens into genuine chosen intimacy under the amber lamp right before Sunday's storm arrives.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Delivers a tearful melodramatic speech promising eternal love against the world.",
                    "original_chosen_reaction": "Calls Keller's chair 'a very expensive glass box with good ventilation', initiates unhurried sensual closeness directly, and laughs softly against his temple before clicking off the lamp.",
                    "new_light_reframe": "Grounds erotic tenderness in adult lucidity, dry humor, and authentic chosen meaning rather than hollow conquest.",
                    "voice_fingerprint_check": "Dry earthy clarity ('glass box with good ventilation', 'pack light', 'nobody keeping score in the dark').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Rare, deep exhale of dropping every defensive habit; vivid contrast between hollow parlor triumph and real human warmth.",
                    "whole_life_pressure": "His phone sits silenced in his coat pocket beside the door.",
                    "sensory_perceptions": {
                        "sight": "Warm amber lamplight glowing along Miriam's collar and hair; wool sweater draped across the wooden desk chair.",
                        "hearing": "Cast-iron radiator ticking softly; Miriam's warm quiet laugh against his temple; autumn wind brushing the eaves.",
                        "touch_and_kinesthetics": "Warm lips parting softly against his; skin warmth along her neck and collarbone beneath his palm; heavy wool quilt.",
                        "smell": "Clean cedar, wool, and faint dark roast lingering in the room.",
                        "taste": "Warm sweetness of her kiss.",
                    },
                    "triggered_memories": ["Realizing for the first time in years that he is not calculating the next three conversational turns."],
                    "emotions": {"surface_emotion": "unhurried grounded warmth", "hidden_underlying_emotion": "fierce quiet determination to protect what they built here"},
                    "needs": ["Stay fully present tonight", "Meet Sunday clear-headed"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop rests quiet beneath genuine physical warmth and mutual trust.",
                    "whole_life_pressure": "Her Stowe co-op interview transcripts still need two footnotes before Monday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Shaded amber pool narrowing around the wool quilt; Konrad's dark eyes completely free of theatrical distance.",
                        "hearing": "Soft wind over slate shingles; steady warmth of his breathing near her throat.",
                        "touch_and_kinesthetics": "Cool fingertips warming rapidly along her collarbone; his palm steady against her waist; wool knit slipping off her shoulders.",
                        "smell": "Rain-washed wool and cedar chest.",
                        "taste": "Warmth of his mouth against hers.",
                    },
                    "triggered_memories": ["Sitting beside her grandmother's woodstove during October frost knowing the house held against the mountain wind."],
                    "emotions": {"surface_emotion": "warm unguarded tenderness", "hidden_underlying_emotion": "quiet fearless resolve to stand beside him regardless of Monday's vote"},
                    "needs": ["Hold onto this unarmored night without strategy", "Wake clear-eyed for Sunday"],
                    "intentions": "Click off the amber lamp and keep him close until frost breaks on the skylight.",
                    "internal_monologue": "No parlor tricks, no Swiss glass boxes, nobody keeping score in the dark. Whatever Martin Lindqvist brings up this hill tomorrow, tonight is real and it is ours.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator collides with her sharp self-awareness as she rereads her Econometrica draft.",
                    "whole_life_pressure": "Only slept four hours last night and her eyes ache under her desk lamp.",
                    "sensory_perceptions": {
                        "sight": "Highlighted regressions glowing on her laptop beside her neatly pressed charcoal wool blazer.",
                        "hearing": "Quiet dorm hallway outside her closed door.",
                        "touch_and_kinesthetics": "Cold teacup rim resting beside her trackpad.",
                        "smell": "Cold peppermint tea.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["The afternoon her department chair told her Econometrica was the only currency tenured committees respected."],
                    "emotions": {"surface_emotion": "cool restless determination", "hidden_underlying_emotion": "unease that sitting down with Lindqvist feels like stepping back into a trap"},
                    "needs": ["Prepare airtight econometric defenses before 10:30 AM", "Protect her autonomy without throwing away her paper"],
                    "intentions": "Set her alarm for 7:30 AM and arrive at the Commons terrace early so Lindqvist cannot claim the table first.",
                    "internal_monologue": "I am not selling out Miriam's footnotes, and I am not throwing away two years of regressions either. I will hear Martin Lindqvist out on my own terms.",
                    "offscreen_activity": "Nora prints a clean revised copy of her Econometrica paper, hangs her charcoal wool blazer over her chair, and sets her alarm early for Sunday morning.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical satisfaction as his overnight pieces click into alignment.",
                    "whole_life_pressure": "Delayed luggage carousel at Boston Logan pushing his rental-car drive past midnight.",
                    "sensory_perceptions": {
                        "sight": "Rain-streaked windshield along Interstate 89 north toward Montpelier.",
                        "hearing": "Low hum of rental-car tires on damp asphalt.",
                        "touch_and_kinesthetics": "Leather steering wheel cool under his gloved palms.",
                        "smell": "Fresh leather interior and pine fog.",
                        "taste": "Bitter terminal espresso.",
                    },
                    "triggered_memories": ["Drafting the copyright reservation clause for Zurich's behavioral-autonomy division in January."],
                    "emotions": {"surface_emotion": "serene surgical focus", "hidden_underlying_emotion": "quiet pleasure at outflanking Helene Keller on her own weekend"},
                    "needs": ["Check into Montpelier Inn before 1:00 AM", "Confirm Walter Penn received his Swiss copyright notice"],
                    "intentions": "Reach Montpelier, sleep six crisp hours, and meet Nora on the Commons terrace at 10:30 AM.",
                    "internal_monologue": "Walter Penn already logged my copyright notice on Brunner's 2024 methodology. By noon tomorrow, Helene will see how expensive moral nostalgia becomes in daylight.",
                    "offscreen_activity": "Dr. Martin Lindqvist drives north up Interstate 89 toward Montpelier after electronically filing a formal Swiss copyright notice over Brunner's 2024 methodology with university counsel Walter Penn.",
                },
            ],
        },
        "screenplay_beat": {"script": s21},
        "player_handoff": {
            "active_dilemma": "The amber lamp clicks off on a rare unarmored night with Miriam—while Martin Lindqvist drives north toward Montpelier and Nora prepares for her 10:30 AM Sunday coffee.",
            "prompt": "Do you let the night pass cleanly into Sunday morning and see what arrives with the frost?",
        },
    }
    beats.append((p21, b21))

    # =========================================================================
    # BEAT 22: Sun Oct 18, 2026 - 8:20 AM | Miriam's Attic Study | "Frost on the Slate"
    # 50% CRISP HBO FADE-TO-BLACK + STRATEGIC TIME-SKIP #1 (+10h 05m overnight)
    # =========================================================================
    p22 = (
        "I hold Miriam cleanly through the quiet night with zero watch-checking and zero games, skipping ten hours and five "
        "minutes across the cold mountain darkness to 8:20 AM on Sunday morning. Waking beside her to silver frost on the "
        "attic glass and fresh coffee steaming on the cedar chest, I check what landed overnight from Prof. Gert, Tobias, "
        "or Martin Lindqvist before Nora's ten-thirty terrace meeting."
    )
    s22 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - MORNING",
        "",
        "Silver frost feathers the pitched attic glass under a sharp blue Sunday sky. Miriam sits cross-legged atop the wool quilt wearing Konrad's dark flannel overshirt with rolled cuffs, cradling a steaming ceramic mug while morning sun warms her shoulder. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_miriam_study",
            magnitude=25,
            changes={
                "lighting": "bright_frosty_sunday_morning_sun_on_quilt",
                "atmosphere": "grounded_luminous_morning_after_intimacy",
            },
            cause="Crisp HBO fade-to-black skips +10h 05m overnight into frosty Sunday morning aftermath",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "deep_sensual_unmasked_devotion -> luminous_steady_ease",
                "clothing_appearance": "wearing_konrads_dark_flannel_overshirt_rolled_cuffs",
            },
            cause="Unhurried morning clarity confirms real grounded partnership without lingering parlor fog",
        ),
        "",
        "MIRIAM",
        "Eight twenty, first October frost on the slate, and you actually slept past seven without pacing the rug.",
        "Drink your coffee while it is hot. Notice how neither of us woke up wondering who won the room last night?",
        "Turns out when nobody is pulling strings behind the curtain, a person's shoulders actually remember how to drop. Strange how quiet that feels.",
        "",
        "She reaches across the quilt, brushes her warm knuckles lightly against his wrist, and smiles, until three crisp knocks rap against the oak door at the top of the attic stairs.",
        "",
        "Miriam pulls the flannel collar straight and swings the latch open. Tobias stands on the narrow landing in a frost-dusted wool coat, holding two folded sheets with zero awkwardness and crisp daylight urgency. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "miriam_attic_landing",
                "emotional": "fierce_autonomous_legal_clarity -> brisk_pragmatic_solidarity",
                "knowledge_gained": "lindqvist_arrived_at_montpelier_inn_and_nora_departed_early_for_terrace",
            },
            cause="Tobias arrives at the attic with overnight intelligence, completely past Friday's personal sting",
        ),
        "",
        "TOBIAS",
        "Morning, Miriam. Good shirt, Konrad. Relax, I brought news, not a sermon.",
        "First: Prof. Gert confirmed he pulled our clean exhibit packet out of his mail slot at seven this morning. His noon evidentiary walk-through in the ethics chamber is locked, and Dr. Helene Keller confirmed she will be there in person.",
        "Second: the desk clerk down at the Montpelier Inn happens to be my landlord's cousin. Dr. Martin Lindqvist checked in at twelve-forty last night off a Boston flight, driving a silver Volvo rental.",
        "And ten minutes ago he reserved a corner table on the Commons stone terrace for ten-thirty sharp.",
        "",
        "Miriam steps back beside the cedar chest, her morning ease hardening smoothly into crisp analytical focus. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "active", "intensity_level": "reawakened_by_lindqvist_early_arrival_and_nora_departure"},
            cause="News of Lindqvist's midnight check-in and Nora's early departure wakes Miriam's forensic vigilance cleanly",
        ),
        "",
        "MIRIAM",
        "Twelve-forty last night. He did not even wait for Sunday afternoon. Where is Nora right now, Tobias?",
        "",
        "TOBIAS",
        "That is the third thing. I knocked on Nora's door at eight-oh-five to offer her a fresh printout of our Exhibit A citations. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "quiet_unguarded_presence -> crisp_sunday_tactical_focus",
                "knowledge_gained": "lindqvist_in_montpelier_and_nora_already_headed_toward_commons_terrace",
            },
            cause="Tobias's report triggers an immediate two-hour race before Lindqvist's 10:30 AM terrace coffee",
        ),
        "Her dorm room was already empty, her charcoal blazer was gone, and the front desk saw her heading toward the Commons library wing carrying her revised Econometrica manuscript.",
        "She has two hours before Martin Lindqvist walks up those terrace steps, Konrad. If you try lecturing her about loyalty, she will walk straight into Zurich's arms out of pure spite. So who is going down there to talk to her before ten-thirty?",
    ])

    b22 = {
        "turn_metadata": {
            "beat_id": 22,
            "scene_title": "Frost on the Slate",
            "location_id": "loc_miriam_study",
            "in_world_timestamp": "2026-10-18T08:20:00Z",
            "in_world_day_label": "Sunday, Oct 18, 2026, 8:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 5 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP #1: Advances monotonically +10h 05m from 2026-10-17T22:15:00Z (Sat night) to 2026-10-18T08:20:00Z (Sun morning); frost confirms cold October overnight passage.",
            "why_cut_here": "Cuts cleanly after the crisp HBO fade-to-black morning-after warmth shifts into Tobias's urgent report that Lindqvist arrived overnight and Nora already left for the Commons terrace.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias wants Konrad and Miriam to intercept Nora's frame of mind before Lindqvist meets her at 10:30 AM; Miriam wants their coalition intact for noon's walk-through.",
                    "what_if_they_fail": "Lindqvist splits Nora off with a smooth Econometrica deal before Gert's noon session even begins.",
                    "why_now": "Lindqvist is seven miles away in Montpelier and Nora already headed toward the Commons carrying her revised manuscript.",
                },
                "value_charge_flip": "sunday_morning_peace: warm_stillness -> two_hour_race_for_nora",
                "active_opposition_and_clock": "10:30 AM Commons terrace coffee (2h 10m away); 12:00 PM ethics chamber evidentiary walk-through (3h 40m away).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Peaceful chosen intimacy cannot shield the ridge from Lindqvist's midnight arrival or Nora's very real career dilemma.",
            "pressure_and_dilemma": "Lecturing Nora about solidarity will trigger her pride and push her straight into Lindqvist's camp, yet doing nothing lets Lindqvist frame his Econometrica offer unchallenged.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Shifts cleanly from quieted intimacy back to active forensic alertness at the news of Lindqvist's arrival.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Drives Nora to arrive two hours early in her sharpest blazer with her revised manuscript, refusing to look needy before Lindqvist.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "suppressed_by_context",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Remains overridden by Walter Penn's directive; Tobias's dry warmth toward Konrad and Miriam confirms his solidarity is genuinely chosen.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Gert retrieved the clean chair-exhibit packet at 7:00 AM and locked the Sunday noon walk-through on formal procedure.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller confirmed her attendance at noon Sunday, holding strictly to her open-merit test.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Prof. Gert received their exhibit packet at 7:00 AM and confirmed Keller for noon",
                        "Dr. Martin Lindqvist checked into the Montpelier Inn at 12:40 AM and booked a 10:30 AM terrace table",
                        "Nora already left North Hall carrying her revised Econometrica manuscript",
                    ],
                    "falsely_believes": [
                        "Lindqvist has not yet communicated directly with university legal counsel Walter Penn",
                    ],
                    "hides": [
                        "Her genuine gratitude seeing Tobias drop the last shred of bruised jealousy at the door",
                    ],
                    "must_not_know": [
                        "That Lindqvist already filed a Swiss copyright hold on Brunner's 2024 methodology with Walter Penn",
                    ],
                    "nested_tom": [
                        "Miriam believes Tobias thinks she will stay upstairs while Konrad handles Nora",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Konrad and Miriam are openly together without embarrassment or secrecy",
                        "Lindqvist checked into Montpelier Inn at 12:40 AM and booked the 10:30 AM terrace table",
                        "Nora walked out before 8:05 AM with her manuscript",
                    ],
                    "falsely_believes": [
                        "Nora is purely weighing whether to accept Lindqvist's editorial offer on its face",
                    ],
                    "hides": [
                        "His quiet relief that seeing Miriam in Konrad's flannel did not hurt the way he feared it would",
                    ],
                    "must_not_know": [
                        "That Lindqvist is also planning to attack Konrad and Miriam's relationship under Alder Ridge's personal-conflict bylaws",
                    ],
                    "nested_tom": [
                        "Tobias believes Konrad thinks he still resents Friday night",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "She arrived early at the Commons wing with a freshly printed copy of her Econometrica manuscript",
                    ],
                    "falsely_believes": [
                        "Nobody else noticed how early she slipped out of North Hall",
                    ],
                    "hides": [
                        "Her sharp nervous rehearsals of how to hold her own against a senior European referee",
                    ],
                    "must_not_know": [
                        "That Konrad is about to catch her on the terrace five minutes before Lindqvist walks up",
                    ],
                    "nested_tom": [
                        "Nora believes Lindqvist thinks a twenty-four-year-old probation fellow will take whatever lifeline he offers",
                    ],
                },
            },
            "cause_and_effect": "Konrad and Miriam spend a grounded, unarmored night together -> Because of that, they wake with clear heads right as Tobias brings overnight word of Lindqvist's Montpelier arrival and Nora's early departure for the Commons terrace.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Stammers awkwardly at seeing Miriam in Konrad's flannel shirt and retreats down the stairs.",
                    "original_chosen_reaction": "Delivers one dry two-word nod ('Good shirt, Konrad. Relax, I brought news, not a sermon') and lays out three crisp facts in thirty seconds.",
                    "new_light_reframe": "Shows genuine adult maturation in Tobias—turning a bruised triangle into a razor-sharp working coalition.",
                    "voice_fingerprint_check": "Dry practical law-fellow brevity ('landlord's cousin', 'silver Volvo rental', 'out of pure spite').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Blushes and hides behind the blanket when Tobias knocks.",
                    "original_chosen_reaction": "Straightens the flannel collar calmly, swings the latch open with zero apology, and pivots immediately to asking where Nora went.",
                    "new_light_reframe": "Reinforces her unashamed, grounded sovereignty after an unmanipulated night.",
                    "voice_fingerprint_check": "Plainspoken earthy directness ('first October frost on the slate', 'shoulders actually remember how to drop').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed steadiness from a night without armor sharpening into tactical clarity over Nora's exact vulnerability.",
                    "whole_life_pressure": "His clean wool jacket is still hanging by the door with the Basel resignation memo folded inside.",
                    "sensory_perceptions": {
                        "sight": "Silver frost crystals feathering the dormer glass; Miriam's easy poise in his dark flannel; Tobias's crisp sheets at the doorway.",
                        "hearing": "Three brisk knocks on oak; Tobias's dry morning banter.",
                        "touch_and_kinesthetics": "Warm ceramic mug in his palm; cool morning draft drifting up from the stair landing.",
                        "smell": "Dark fresh coffee, cedar chest, crisp frost air.",
                        "taste": "Rich clean black coffee.",
                    },
                    "triggered_memories": ["Watching a brilliant young colleague in Geneva let status anxiety blind her to a stacked review committee."],
                    "emotions": {"surface_emotion": "composed morning alertness", "hidden_underlying_emotion": "sharp focus on reaching Nora without triggering her pride"},
                    "needs": ["Intercept Nora calmly before 10:30 AM", "Give her a clean quantitative lens to audit Lindqvist's offer herself"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop glides smoothly back online without disturbing her grounded ease with Konrad.",
                    "whole_life_pressure": "Needs to call her Stowe dairy-co-op contact before noon to confirm they never signed Zurich's Appendix C release.",
                    "sensory_perceptions": {
                        "sight": "Bright blue October sky over frost-white slate; Tobias standing totally composed on her landing.",
                        "hearing": "Tobias naming the silver Volvo rental and Nora's early departure.",
                        "touch_and_kinesthetics": "Soft brushed flannel cuffs rolled over her forearms; warm mug against her palms.",
                        "smell": "Fresh coffee and cold frost air off Tobias's coat.",
                        "taste": "Hot dark roast.",
                    },
                    "triggered_memories": ["Waking up early on her uncle's orchard before the first October hard frost."],
                    "emotions": {"surface_emotion": "clear-eyed steady warmth", "hidden_underlying_emotion": "braced urgency for Nora and noon's walk-through"},
                    "needs": ["Confirm her Stowe co-op consent records before noon", "Support Konrad's plan for intercepting Nora cleanly"],
                    "intentions": "Dress warmly, pull her Stowe consent sheets together with Tobias, and let Konrad meet Nora without making Nora feel ganged up on.",
                    "internal_monologue": "Tobias actually dropped the grudge cleanly. Good. If I walk onto that terrace beside Konrad, Nora's pride will double down on sight. Let him talk economist-to-economist while Tobias and I lock down Stowe.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Operating completely outside any psychological bind now; steady pragmatic loyalty drives his step.",
                    "whole_life_pressure": "His father finally texted 'filed extension, call Sunday night'.",
                    "sensory_perceptions": {
                        "sight": "Miriam completely at ease in Konrad's overshirt; frost gleaming on the attic dormer.",
                        "hearing": "Miriam immediately asking after Nora rather than getting defensive.",
                        "touch_and_kinesthetics": "Cold morning chill clinging to his wool sleeves; folded notes crisp in his hand.",
                        "smell": "Fresh coffee pouring out from the warm attic room.",
                        "taste": "Crisp cold morning air.",
                    },
                    "triggered_memories": ["Realizing after a tough moot-court loss that losing gracefully leaves your spine straighter than holding a grudge."],
                    "emotions": {"surface_emotion": "dry practical solidarity", "hidden_underlying_emotion": "quiet relief at feeling genuinely himself again"},
                    "needs": ["Prepare for noon's walk-through with Miriam", "See Nora walk through 10:30 AM with her dignity intact"],
                    "intentions": "Work with Miriam on the co-op consent record while Konrad intercepts Nora at the Commons.",
                    "internal_monologue": "Well, that did not sting nearly as badly as I braced for. She looks steady and wide awake. Now let us hope Konrad finds the right line with Nora before Lindqvist sits down.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator hums hot beneath her cool economist composure.",
                    "whole_life_pressure": "Her heels ache on the cold flagstones after walking across campus too fast.",
                    "sensory_perceptions": {
                        "sight": "Frost melting slowly off the cedar tables on the sunny Commons stone terrace.",
                        "hearing": "Coffee urn hissing inside the quiet Sunday dining hall.",
                        "touch_and_kinesthetics": "Crisp bound manuscript resting flat beneath her palm.",
                        "smell": "Frosty pine and burnt dining-hall espresso.",
                        "taste": "Sharp black coffee.",
                    },
                    "triggered_memories": ["Her mentor warning her never to enter a review meeting without knowing the reviewer's hidden incentive."],
                    "emotions": {"surface_emotion": "cool razor self-possession", "hidden_underlying_emotion": "sharp tension between craving publication and refusing to be bought"},
                    "needs": ["Hold the high ground on the terrace before 10:30 AM", "Figure out what Lindqvist actually wants in return"],
                    "intentions": "Claim the sunlit stone bench early and review her identification tables until 10:30 AM.",
                    "internal_monologue": "Nobody is going to treat me like a desperate graduate student begging for a journal slot. Let Lindqvist make his pitch first, and let us see what price tag he tries to hide.",
                    "offscreen_activity": "Nora claims a sunny cedar bench on the frost-crisp Commons stone terrace with two black coffees and her revised Econometrica manuscript.",
                },
            ],
        },
        "screenplay_beat": {"script": s22},
        "player_handoff": {
            "active_dilemma": "Martin Lindqvist arrived in Montpelier overnight, Nora already claimed the Commons terrace ahead of her 10:30 AM coffee, and Prof. Gert's noon walk-through is three hours and forty minutes away.",
            "prompt": "How do you approach Nora alone on the terrace at 10:25 AM right before Lindqvist arrives?",
        },
    }
    beats.append((p22, b22))

    # =========================================================================
    # BEAT 23: Sun Oct 18, 2026 - 10:25 AM | Commons Terrace | "The Clean Denominator"
    # Plants NEW TRIGGER #2: trg_clean_denominator_oath on npc_nora (COLLIDES WITH trg_nora_proxy_pride!)
    # =========================================================================
    p23 = (
        "Leaving Miriam and Tobias to gather her Stowe co-op consent files for noon, I advance two hours and five minutes "
        "to 10:25 AM and walk alone onto the sunlit stone terrace of Alder Ridge Commons five minutes before Martin Lindqvist "
        "arrives. I bring zero parlor cues, zero double-taps, and zero sermons about loyalty; sitting across from Nora in flat "
        "uncadenced speech, I tell her she does not owe me or Miriam martyrdom, and I challenge her strictly as an econometrician: "
        "take the meeting, listen to every word Lindqvist offers, and run a single ruthless audit on his hidden denominator—ask "
        "yourself what silent concession per citation his restoration buys, and demand transparent written peer-review attribution "
        "without trading away Miriam's fieldwork rights, unless a faculty hearing or her own advisor forces her hand."
    )
    s23 = "\n".join([
        "EXT. ALDER RIDGE COMMONS STONE TERRACE - MORNING",
        "",
        "Bright Sunday sunlight melts silver frost along the low granite wall overlooking the birch valley. Nora sits straight-backed at a cedar table in her charcoal wool blazer, her revised Econometrica manuscript weighted neatly beside a black paper coffee. She does not flinch when Konrad takes the bench opposite. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_commons_terrace",
            magnitude=25,
            changes={
                "lighting": "bright_frost_melting_sunday_morning_sun",
                "atmosphere": "taut_pre_meeting_economist_reckoning",
            },
            cause="Konrad intercepts Nora alone on the stone terrace five minutes before Lindqvist's 10:30 AM coffee",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "commons_terrace"},
            cause="Konrad meets Nora without parlor cues or moral lecturing before Lindqvist arrives",
        ),
        "",
        "NORA",
        "Ten twenty-five. Five minutes early, no guilt speech, and you left Miriam back in North Hall so I would not have to watch the two of you trade meaningful looks over my manuscript. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "prickly_comparison_against_miriam_status_security"},
            cause="Nora's prestige pride still burns over Miriam's Basel chair versus her own probation file",
        ),
        "Smart move, Konrad. If you had walked out here preaching about graduate solidarity while my probation letter sits in Gert's drawer and Miriam turns down Swiss chairs, I would have signed anything Martin Lindqvist slid across this cedar just to watch your face.",
        "Instead you sit down and talk about the hidden denominator. You really are infuriatingly good at knowing which nerve actually matters to me.",
        "",
        "Nora lays one crisp finger atop the title page of her Econometrica manuscript, her gaze sharpening into pure unsentimental quantitative focus. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_clean_denominator_oath",
            trigger_id="trg_clean_denominator_oath",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "name": "The Clean Denominator Compact",
                "activation_status": "active",
                "condition": "Whenever Nora feels status envy toward Miriam or considers accepting Martin Lindqvist's restored Econometrica fast-track within twenty-four hours, her econometric rigor compels her to audit the hidden denominator of what the offer silently buys, demanding transparent written peer-review attribution and refusing any unattributed concession that trades away Miriam's fieldwork rights.",
                "exceptions": [
                    "Suspended during formal faculty disciplinary hearings",
                    "Overridden if her university advisor formally threatens revocation of her doctoral funding",
                ],
                "hard_invariants": [
                    "Nora retains 100 percent of her sharp ambition, skepticism, and prickly independence",
                    "Cannot be dissolved without Nora explicitly choosing status over craft aloud",
                ],
                "intensity_driver": "Collides directly with Rival Prestige Escalator whenever prestige competes with genuine craft",
                "cooldown_or_timer_hours": 24.0,
                "targets": ["npc_nora"],
            },
            cause="Konrad anchors Nora's own econometric craft to auditing the hidden cost per citation of Lindqvist's restoration offer",
        ),
        "",
        "NORA",
        "Fine. Put my craft on the scale instead of my loyalty, because that is a metric I actually respect. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "commons_terrace",
                "emotional": "barbed_guarded_temptation -> razor_colliding_resolve",
                "cognitive_beliefs": "commits_to_auditing_hidden_cost_of_lindqvist_econometrica_offer",
            },
            cause="The Clean Denominator Compact collides directly with Nora's status envy, sharpening her craft discipline",
        ),
        "A bought flagship publication is like a rigged regression: it gets you past the hiring screen and then leaves you staring at dirty numbers every morning for ten years knowing you did not earn the numerator.",
        "I am still taking this ten-thirty meeting, Konrad, and I am not doing it as your loyal little sidekick. I want to hear what price Martin Lindqvist thinks a twenty-four-year-old economist will swallow.",
        "",
        "Steady leather footsteps climb the granite stairs from the lower gravel lot. A tall, silver-templed man of forty-nine in a tailored dark charcoal overcoat steps onto the terrace carrying a brushed-aluminum briefcase. Dr. Martin Lindqvist pauses cleanly at the top step, offering an effortless, genuinely warm academic smile. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=50,
            changes={
                "location": "commons_terrace",
                "age": 49,
                "role": "zurich_behavioral_advisory_architect_antagonist",
                "emotional": "serene_clinical_amusement -> silky_urbane_command",
            },
            cause="Dr. Martin Lindqvist arrives punctually on the Commons terrace and finds Konrad already seated with Nora",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Nora. Forgive me, I hoped the frost would keep the terrace quiet, though I should have guessed Konrad never lets a promising colleague drink coffee unattended.",
        "Good morning, Konrad. Eight months since Zurich, and you still look like a man waiting for the orchestra to strike the wrong note.",
        "Do not get up on my account. Sit, both of you. Ten minutes of adult realism in the Vermont sun will save everyone on this ridge a remarkably wasteful Monday morning.",
    ])

    b23 = {
        "turn_metadata": {
            "beat_id": 23,
            "scene_title": "The Clean Denominator",
            "location_id": "loc_commons_terrace",
            "in_world_timestamp": "2026-10-18T10:25:00Z",
            "in_world_day_label": "Sunday, Oct 18, 2026, 10:25 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances monotonically +2h 05m from 2026-10-18T08:20:00Z to 2026-10-18T10:25:00Z; Konrad meets Nora on the Commons stone terrace five minutes before Lindqvist climbs the steps.",
            "why_cut_here": "Cuts right after planting trg_clean_denominator_oath directly in collision with trg_nora_proxy_pride on Nora, as Dr. Martin Lindqvist makes his poised, urbane entrance inviting both of them to stay seated.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Nora to audit Lindqvist's hidden price on her own econometric terms; Nora wants her career intact without rigging her own craft; Lindqvist wants to command the room cleanly.",
                    "what_if_they_fail": "Nora accepts a hollow fast-track that quietly buries Exhibit A and isolates Miriam.",
                    "why_now": "It is 10:25 AM—Martin Lindqvist just stepped onto the terrace right on cue.",
                },
                "value_charge_flip": "nora_vulnerability: swayed_by_prestige_envy -> armed_with_clean_denominator_collision",
                "active_opposition_and_clock": "Dr. Martin Lindqvist arriving in person at 10:30 AM; Prof. Gert's noon walk-through in 95 minutes.",
                "someone_behaves_badly": "Nora admits bluntly she would have signed Lindqvist's terms out of pure spite if Konrad had brought Miriam or a solidarity lecture.",
            },
            "core_problem": "Nora's legitimate ambition and stinging status envy pull her toward Lindqvist's Econometrica lifeline, yet accepting a rigged deal violates the exact quantitative craft that gives her work meaning.",
            "pressure_and_dilemma": "Konrad cannot demand Nora leave the terrace without triggering her pride; instead he must trust her own sharp mind to sit across from Martin Lindqvist under a live multi-rule collision.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam is absent compiling Stowe dairy co-op consent sheets with Tobias for noon's walk-through.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "COLLISION: Active status envy over Miriam's Basel chair burns right beside newly planted trg_clean_denominator_oath on npc_nora.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "NEWLY PLANTED 24h trigger directly colliding with trg_nora_proxy_pride on npc_nora; locks Nora's craft pride onto auditing the hidden denominator of Lindqvist's offer.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "suppressed_by_context",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Overridden by Walter Penn's counsel directive; Tobias assists Miriam downstairs voluntarily.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Gert is in the administration wing preparing his noon evidentiary walk-through.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller is in Montpelier preparing for her noon confrontation with Lindqvist.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Konrad approached her alone without moral preaching or parlor cues",
                        "She committed to auditing the hidden denominator of Lindqvist's Econometrica offer",
                        "Dr. Martin Lindqvist just stepped onto the terrace and invited Konrad to stay seated",
                    ],
                    "falsely_believes": [
                        "Lindqvist does not know about Keller's Saturday parlor visit yet",
                    ],
                    "hides": [
                        "Her genuine thrill at testing her wits directly against an international referee who tried to bury her",
                    ],
                    "must_not_know": [
                        "That Lindqvist already filed a Swiss copyright hold on Brunner's 2024 methodology with Walter Penn",
                    ],
                    "nested_tom": [
                        "Nora believes Lindqvist thinks Konrad came out here to guard her like a handler",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "Konrad is already seated across from Nora five minutes before his 10:30 AM slot",
                        "Dr. Helene Keller flew in early yesterday and met Konrad and Miriam behind closed doors",
                        "University counsel Walter Penn already logged his Swiss copyright hold on Brunner's 2024 methodology",
                    ],
                    "falsely_believes": [
                        "Nora's wounded pride over her probation letter will make her receptive to a clean-sounding editorial transfer",
                    ],
                    "hides": [
                        "His Swiss copyright hold and his planned bylaw attack on Konrad and Miriam's personal relationship",
                    ],
                    "must_not_know": [
                        "That Dr. Helene Keller brought Dr. Brunner's sealed January 2025 ethical-release affidavit in her luggage",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Konrad thinks he only flew in to bribe Nora",
                    ],
                },
            },
            "cause_and_effect": "Konrad meets Nora without moralizing and frames Lindqvist's offer strictly through econometric craft -> Because of that, trg_clean_denominator_oath locks into direct collision with trg_nora_proxy_pride on Nora right as Dr. Martin Lindqvist steps onto the sunlit terrace.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Smiles warmly, thanks Konrad for believing in her, and promises to reject Lindqvist immediately.",
                    "original_chosen_reaction": "Admits bluntly she would have signed Lindqvist's deal out of spite if Miriam had come, frames bought prestige as a 'rigged regression', and insists on hearing Lindqvist's price on her own terms.",
                    "new_light_reframe": "Shows a real multi-rule collision where pride and craft pull in opposite directions without erasing her spiky personality.",
                    "voice_fingerprint_check": "Econometric precision ('rigged regression', 'earn the numerator', 'metric I actually respect').",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "obvious_cliche_reaction": "Glares furiously at Konrad for intruding and orders him off the terrace.",
                    "original_chosen_reaction": "Greets Konrad with urbane collegial warmth and smoothly invites both of them to sit for 'ten minutes of adult realism'.",
                    "new_light_reframe": "Establishes Lindqvist immediately as a dangerous, polished intellectual antagonist rather than a cartoon heavy.",
                    "voice_fingerprint_check": "Silky European academic poise ('waiting for the orchestra to strike the wrong note', 'adult realism').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Cold electric familiarity seeing Martin Lindqvist again after eight months; quiet trust in Nora's clean-denominator lens.",
                    "whole_life_pressure": "His knuckles are stiff from the brisk walk across the frosty quad.",
                    "sensory_perceptions": {
                        "sight": "Silver frost steaming faintly off granite steps; Lindqvist's tailored charcoal coat and brushed-aluminum briefcase.",
                        "hearing": "Measured leather soles on stone; Lindqvist's smooth Swedish-accented baritone.",
                        "touch_and_kinesthetics": "Cold cedar bench beneath him.",
                        "smell": "Frosty pine, coffee, faint dry cedarwood cologne.",
                        "taste": "Crisp cold morning air.",
                    },
                    "triggered_memories": ["Martin Lindqvist smiling across a Zurich conference table right before proposing to monetize involuntary compliance metrics."],
                    "emotions": {"surface_emotion": "composed stillness", "hidden_underlying_emotion": "braced tactical respect for a genuinely dangerous adversary"},
                    "needs": ["Stay seated calmly", "Let Nora run her own clean-denominator audit while reading Lindqvist's hidden move"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Active collision between Rival Prestige Escalator and the newly planted Clean Denominator Compact keeps her posture razor-straight and alert.",
                    "whole_life_pressure": "Cold stone chilling through the thin soles of her loafers.",
                    "sensory_perceptions": {
                        "sight": "Martin Lindqvist stepping smoothly into the sun with zero anger at seeing Konrad; her bound manuscript clean under her fingers.",
                        "hearing": "Lindqvist addressing her effortlessly by first name.",
                        "touch_and_kinesthetics": "Crisp paper edges beneath her fingertips; sun warming her blazer shoulders.",
                        "smell": "Black coffee and frosty birch leaves.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Spotting an undisclosed conflict variable in a celebrity economist's dataset during her second-year seminar."],
                    "emotions": {"surface_emotion": "cool unblinking poise", "hidden_underlying_emotion": "sharp adrenaline rush at stepping into the real European arena"},
                    "needs": ["Hear Lindqvist's exact terms", "Test whether his offer hides an unspoken concession on Appendix C"],
                    "intentions": "Let Lindqvist lay his cards down first and hit him straight with the clean-denominator question.",
                    "internal_monologue": "He did not even blink seeing Konrad here. Smooth. Let him pitch his ten minutes of adult realism, and let us check what he quietly expects in the denominator.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Deep intellectual certainty that social institutions run on pragmatic bargains rather than romantic notions of pure autonomy.",
                    "whole_life_pressure": "Mild headache from six hours of transatlantic cabin air and an early drive up Route 89.",
                    "sensory_perceptions": {
                        "sight": "Bright Vermont ridge valley; Konrad calm on the cedar bench; Nora's sharp, assessing gaze.",
                        "hearing": "Wind moving lightly through yellow birches below the terrace.",
                        "touch_and_kinesthetics": "Brushed-aluminum briefcase handle cool in his palm.",
                        "smell": "Cold autumn stone and coffee.",
                        "taste": "Dry mineral water from the Montpelier Inn.",
                    },
                    "triggered_memories": ["Signing the 2021 joint research budget with Helene Keller before she developed convenient scruples."],
                    "emotions": {"surface_emotion": "urbane collegial warmth", "hidden_underlying_emotion": "clinical amusement at catching Konrad protecting his little Vermont coalition"},
                    "needs": ["Expose Helene Keller's 2021 hypocrisy to Nora", "Drop his copyright hold cleanly so noon's walk-through starts on his terms"],
                    "intentions": "Sit down calmly, offer Nora an uncontested editorial transfer, and let both of them feel the weight of Walter Penn's copyright file.",
                    "internal_monologue": "Konrad is still playing shepherd to clever graduate students. Good. Let him sit right here while I tell Nora what Helene Keller really funded in 2021, and let them digest my copyright notice before noon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop focused sharply on proving every dairy co-op subject consented strictly to open academic scholarship.",
                    "whole_life_pressure": "One Stowe co-op treasurer took three tries to reach by landline.",
                    "sensory_perceptions": {
                        "sight": "Signed consent forms spread neatly across her attic desk beside Tobias's yellow legal pad.",
                        "hearing": "Tobias dictating statute numbers cleanly.",
                        "touch_and_kinesthetics": "Warm wool sweater sleeves pushed up to her elbows.",
                        "smell": "Fresh coffee and dry paper.",
                        "taste": "Warm roast.",
                    },
                    "triggered_memories": ["Recording her first Stowe town-hall interview two summers ago."],
                    "emotions": {"surface_emotion": "focused calm", "hidden_underlying_emotion": "sharp curiosity about what Lindqvist is saying on the terrace right now"},
                    "needs": ["Verify every Stowe consent sheet before noon"],
                    "intentions": "Complete the co-op consent verification binder with Tobias before walking to the ethics chamber at 11:55 AM.",
                    "internal_monologue": "Every single Stowe co-op signatory signed for open academic research, zero commercial transfer. Whatever Martin Lindqvist tries at noon, my subjects' own ink says no.",
                    "offscreen_activity": "Miriam and Tobias verify every signed Stowe dairy co-op consent sheet by phone and cross-tab them for Prof. Gert's noon walk-through.",
                },
            ],
        },
        "screenplay_beat": {"script": s23},
        "player_handoff": {
            "active_dilemma": "Dr. Martin Lindqvist has arrived on the Commons terrace, unfazed by your presence, inviting both you and Nora to sit for 'ten minutes of adult realism' while Nora's pride and newly planted Clean Denominator Compact collide live.",
            "prompt": "How do you stay seated without speaking over Nora and let the three-way clash with Lindqvist unfold?",
        },
    }
    beats.append((p23, b23))

    # =========================================================================
    # BEAT 24: Sun Oct 18, 2026 - 10:35 AM | Commons Terrace | "The Zurich Architect"
    # Multi-rule collision LIVE on Nora (trg_nora_proxy_pride x trg_clean_denominator_oath)
    # =========================================================================
    p24 = (
        "I stay calmly seated on the cedar bench without shielding Nora or interrupting her turn, letting her own sharp "
        "mind face Martin Lindqvist directly. I tell Lindqvist plainly that we already put Basel's 2021 co-funding sheet "
        "into Prof. Gert's hands yesterday afternoon, so he can skip the dramatic reveal about Helene Keller's hypocrisy "
        "and tell Nora straight what exact terms come attached to his sudden Econometrica generosity."
    )
    s24 = "\n".join([
        "EXT. ALDER RIDGE COMMONS STONE TERRACE - MORNING",
        "",
        "Dr. Martin Lindqvist sets his brushed-aluminum briefcase flat on the sunlit granite wall and sits across from them with unhurried composure. His brows lift a fraction at Konrad's quiet preemptive strike, amused rather than rattled. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=25,
            changes={
                "emotional": "silky_urbane_command -> razor_appreciative_steel",
                "knowledge_gained": "konrad_already_disclosed_basel_2021_co_funding_to_gert",
            },
            cause="Konrad neutralizes Lindqvist's planned reveal of Keller's 2021 co-funding before he can use it on Nora",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "You already handed Helene's 2021 co-funding sheet to Professor Gert yesterday? Bravo, Konrad. That actually saves us four minutes of polite fencing.",
        "Then let us talk cleanly, Nora, scholar to scholar. Your identification strategy in section three is genuinely sharp, even if I disagreed with your premise that institutional nudges always collapse once detected.",
        "Human beings rarely build durable order out of pure spontaneous virtue; they rely on quiet architecture designed by people willing to shoulder the blame. That is all Zurich Behavioral Advisory builds.",
        "I am willing to step down formally from your Econometrica file today so an independent Zurich panel evaluates your revision strictly on math. Zero apology required, zero grudge held.",
        "",
        "Nora rests both forearms cleanly on the cedar table beside her manuscript. A flash of pure competitive hunger crosses her posture, checked immediately as her econometric instinct locks onto the missing column. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "tempted_by_direct_academic_respect_from_senior_referee"},
            cause="Lindqvist's genuine praise of her section-three econometrics pulls hard on Nora's prestige ambition",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_clean_denominator_oath",
            trigger_id="trg_clean_denominator_oath",
            targets=["npc_nora"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "demands_written_attribution_and_appendix_c_waiver"},
            cause="Clean Denominator Compact collides directly with Lindqvist's praise, forcing Nora to test the hidden price aloud",
        ),
        "",
        "NORA",
        "Thank you for reading section three closely, Dr. Lindqvist. Now show me the denominator.",
        "If that independent panel truly carries zero hidden strings, pull a pen out of your coat right now and sign two plain sentences: first, your formal written recusal from my Econometrica submission; second, a full waiver of Zurich Behavioral Advisory's commercial rights to Appendix C of Miriam's rural-reciprocity grant.",
        "Sign both in daylight, and I will gladly accept an honest second review on my math.",
        "",
        "Silence stretches crisp across the sunlit terrace. Lindqvist's smile thins into cool surgical respect as he clicks open one brushed-aluminum latch and draws out a stamped legal receipt. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_zurich_copyright_hold",
            magnitude=75,
            changes={
                "ownership_possession": "npc_martin_lindqvist_filed_with_walter_penn",
                "spatial_location": "commons_terrace_cedar_table",
                "functional_or_digital_state": "swiss_copyright_hold_over_brunner_2024_methodology_freezing_miriam_grant",
            },
            cause="Lindqvist produces the stamped Swiss copyright hold filed with university counsel Walter Penn",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Very sharp, Nora. You actually tested the constraint instead of blushing at the compliment. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "emotional": "razor_colliding_resolve -> cold_clear_eyed_comprehension",
                "knowledge_gained": "lindqvist_filed_swiss_copyright_hold_freezing_miriam_grant_unless_brunner_release_surfaces",
            },
            cause="Nora sees firsthand that Lindqvist's editorial offer was never divorced from locking down Appendix C",
        ),
        "No, I will not waive Appendix C, because yesterday evening I filed a formal Swiss copyright notice over Dr. Brunner's 2024 methodology directly with your university counsel, Walter Penn.",
        "Unless somebody produces Dr. Brunner's original January 2025 ethical-release letter before Monday's vote, Alder Ridge's trustees are legally bound to suspend Miriam's entire rural-reciprocity grant until arbitration clears.",
        "",
        "Lindqvist snaps the aluminum latch shut, stands smoothly, and checks his silver wristwatch with effortless courtesy.",
        "",
        "DR. MARTIN LINDQVIST",
        "My offer of an uncontested peer-review transfer stays open until six o'clock tonight, Nora. After six, the editorial desk closes the file permanently.",
        "Now if you will excuse me, I hear Professor Gert and Helene Keller are expecting company in the ethics chamber at noon. Do bring your binder, Konrad.",
    ])

    b24 = {
        "turn_metadata": {
            "beat_id": 24,
            "scene_title": "The Zurich Architect",
            "location_id": "loc_commons_terrace",
            "in_world_timestamp": "2026-10-18T10:35:00Z",
            "in_world_day_label": "Sunday, Oct 18, 2026, 10:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 minutes",
            "calendar_check": "Advances monotonically +10m from 2026-10-18T10:25:00Z to 2026-10-18T10:35:00Z; three-way confrontation concludes on the Commons terrace 85 minutes before noon's walk-through.",
            "why_cut_here": "Cuts on Lindqvist revealing his Swiss copyright hold filed with Walter Penn and setting Nora's hard 6:00 PM Econometrica cutoff right before heading to Gert's noon session.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants clean unbought peer review from Lindqvist; Lindqvist wants Nora separated from Appendix C and Miriam's grant frozen before Monday.",
                    "what_if_they_fail": "Miriam's entire rural-reciprocity grant gets shelved under Zurich copyright arbitration unless Brunner's January 2025 release surfaces, and Nora loses Econometrica permanently at 6:00 PM.",
                    "why_now": "Lindqvist just filed the copyright notice with Walter Penn and is walking straight into Gert's noon session.",
                },
                "value_charge_flip": "nora_clean_test: exposed_lindqvist_bluff -> escalated_by_copyright_hold_and_6pm_cutoff",
                "active_opposition_and_clock": "Sunday 12:00 PM evidentiary walk-through (1h 25m); Nora's 6:00 PM Econometrica cutoff (7h 25m); Monday 9:00 AM trustee vote.",
                "someone_behaves_badly": "Lindqvist calmly weaponizes Swiss copyright law against a 25-year-old's graduate grant while smiling like a gracious mentor.",
            },
            "core_problem": "Nora's clean-denominator test strips away Lindqvist's generous mask, yet he holds a much heavier legal club—a Swiss copyright hold over Brunner's 2024 methodology already sitting on university counsel's desk.",
            "pressure_and_dilemma": "Nora faces a brutal real deadline at 6:00 PM where keeping her craft clean costs her flagship paper, while Konrad and Miriam need Dr. Brunner's January 2025 release letter they do not even know Keller brought.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam is absent verifying Stowe co-op consent sheets with Tobias.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "COLLISION: Lindqvist's genuine admiration for section three tempts Nora's prestige hunger right as his 6:00 PM cutoff raises the real career cost.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "COLLISION: Overrides flattery cleanly, compelling Nora to demand written recusal plus an Appendix C waiver—forcing Lindqvist to reveal his copyright hold.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "suppressed_by_context",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Remains overridden by Walter Penn's directive.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Gert is about to confront Lindqvist's copyright hold inside his noon chamber.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller holds the exact missing weapon—Dr. Brunner's January 2025 release affidavit—inside her valise, unaware Lindqvist just triggered the copyright trap.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Lindqvist refused to waive Appendix C in writing",
                        "Lindqvist filed a Swiss copyright hold over Brunner's 2024 methodology with Walter Penn",
                        "Her Econometrica transfer offer expires permanently at 6:00 PM tonight",
                    ],
                    "falsely_believes": [
                        "Nobody on this ridge possesses Dr. Brunner's January 2025 ethical-release letter",
                    ],
                    "hides": [
                        "How cold the 6:00 PM cutoff feels in her stomach despite her sharp composure",
                    ],
                    "must_not_know": [
                        "That Dr. Helene Keller brought Brunner's signed January 2025 ethical-release affidavit from Basel",
                    ],
                    "nested_tom": [
                        "Nora believes Lindqvist thinks she will blink by five forty-five tonight",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "Konrad already disclosed Basel's 2021 co-funding to Prof. Gert yesterday",
                        "Nora tested his offer directly instead of taking the bait",
                        "Walter Penn has logged his Swiss copyright hold on Brunner's 2024 methodology",
                    ],
                    "falsely_believes": [
                        "Dr. Brunner's original January 2025 ethical-release affidavit is safely archived in Zurich's locked vault",
                    ],
                    "hides": [
                        "His backup motion ready in his briefcase attacking Konrad and Miriam's attic nights under Alder Ridge's personal-conflict bylaws",
                    ],
                    "must_not_know": [
                        "That Dr. Brunner handed Helene Keller a countersigned duplicate of his January 2025 ethical-release affidavit before retiring",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Keller thinks he is only here to argue about Appendix C",
                    ],
                },
            },
            "cause_and_effect": "Konrad neutralizes the 2021 reveal upfront and Nora applies her Clean Denominator test -> Because of that, Lindqvist drops the velvet mask, exposes his Swiss copyright hold freezing Miriam's grant unless Brunner's release appears, and sets a brutal 6:00 PM Econometrica cutoff on Nora before heading to noon's chamber.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martin_lindqvist",
                    "obvious_cliche_reaction": "Snarls threats when Nora asks him to sign a waiver.",
                    "original_chosen_reaction": "Praises her intellectual nerve genuinely, explains his paternalistic philosophy of quiet social architecture calmly, and lays down his Swiss copyright receipt with effortless poise.",
                    "new_light_reframe": "Makes Lindqvist's worldview genuinely chilling because he believes covert order is kinder than messy freedom.",
                    "voice_fingerprint_check": "Cool paternalist philosophy ('pure spontaneous virtue', 'quiet architecture', 'uncontested peer-review transfer').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Tears up her manuscript in front of Lindqvist for dramatic effect.",
                    "original_chosen_reaction": "Takes the compliment cleanly, refuses to flinch, and demands two plain written sentences in daylight—forcing him to show his real weapon.",
                    "new_light_reframe": "Demonstrates how colliding pride and craft forge genuine strategic courage.",
                    "voice_fingerprint_check": "Crisp economist precision ('show me the denominator', 'honest second review on my math').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition of Lindqvist's real endgame—not just Appendix C, but freezing Miriam's fieldwork before Monday's vote.",
                    "whole_life_pressure": "Cold morning wind stiffens his coat collar.",
                    "sensory_perceptions": {
                        "sight": "Stamped Swiss copyright receipt gleaming briefly on cedar; Lindqvist's silver wristwatch catching bright sun.",
                        "hearing": "Crisp metallic snap of the aluminum briefcase latch; Lindqvist's departing steps down the stone stairs.",
                        "touch_and_kinesthetics": "Chilled cedar edge under his fingertips.",
                        "smell": "Cold stone, birch leaves, faint coffee.",
                        "taste": "Sharp wintry clarity.",
                    },
                    "triggered_memories": ["Dr. Brunner murmuring in January that he had left a spare sealed copy of his ethical release with someone who hated Martin's spreadsheets."],
                    "emotions": {"surface_emotion": "razor calm", "hidden_underlying_emotion": "urgent calculation whether Helene Keller brought Brunner's spare release affidavit"},
                    "needs": ["Get straight to noon's walk-through", "Check whether Keller's Glass Ledger pride will bring Brunner's release onto Gert's oak table"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Clean Denominator Compact held the line against flattery, yet Rival Prestige Escalator stings raw beneath the 6:00 PM countdown.",
                    "whole_life_pressure": "Only seven hours and twenty-five minutes left on the biggest paper of her doctoral career.",
                    "sensory_perceptions": {
                        "sight": "Lindqvist striding calmly down the sunny gravel drive toward the administration wing.",
                        "hearing": "His parting six o'clock deadline echoing cleanly in the cold air.",
                        "touch_and_kinesthetics": "Cold paper coffee cup gone tepid beside her manuscript.",
                        "smell": "Frosty pine and cooling roast.",
                        "taste": "Sharp metallic chill.",
                    },
                    "triggered_memories": ["Two full winters coding section three's instrumental variables alone in a basement lab."],
                    "emotions": {"surface_emotion": "icy self-control", "hidden_underlying_emotion": "real grief and anger over what six o'clock is about to cost her"},
                    "needs": ["Decide before six whether to let Econometrica burn cleanly", "Show up at noon's chamber with her head high"],
                    "intentions": "Collect her manuscript calmly and follow Konrad toward the administration wing before noon.",
                    "internal_monologue": "He praised section three and meant it, and he still refused to sign two honest lines. Six o'clock tonight. If I let that paper die, it dies clean, not rented out to Zurich.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Deep patrician confidence that legal leverage beats moral speeches every single time.",
                    "whole_life_pressure": "Needs to check his Frankfurt client email before stepping into Gert's chamber.",
                    "sensory_perceptions": {
                        "sight": "Red-brick administration wing ahead across the frost-bright lawn.",
                        "hearing": "Gravel crunching rhythmically beneath his polished oxfords.",
                        "touch_and_kinesthetics": "Light aluminum briefcase swinging effortlessly at his side.",
                        "smell": "Clean mountain hemlock.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Helene Keller walking out of his Zurich office in January insisting open trust was stronger than behavioral compliance."],
                    "emotions": {"surface_emotion": "effortless urbanity", "hidden_underlying_emotion": "cool anticipation of cornering Helene Keller in front of a rural committee"},
                    "needs": ["Enter Prof. Gert's noon session commanding the legal frame", "Deploy the personal-conflict bylaw motion if Helene somehow counters his copyright hold"],
                    "intentions": "Walk straight to the administration wing and greet Prof. Gert and Dr. Keller before noon.",
                    "internal_monologue": "Nora has spine; pity she wasted it on Konrad's little campfire. Now let us see how long Helene's high-minded pose survives Walter Penn's copyright docket.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 keeps him rigidly committed to open formal minutes despite Walter Penn's escalating Saturday-Sunday paperwork.",
                    "whole_life_pressure": "Missed Sunday morning coffee with Ruth for the second week running.",
                    "sensory_perceptions": {
                        "sight": "Walter Penn's newly forwarded Swiss copyright notice sitting beside the fellows' blue exhibit packet on his oak table.",
                        "hearing": "Brass radiator clanking awake inside the second-floor ethics chamber.",
                        "touch_and_kinesthetics": "Heavy campus bylaws binder open beside his spectacles.",
                        "smell": "Old oak and fresh lemon floor soap.",
                        "taste": "Hot black tea.",
                    },
                    "triggered_memories": ["Watching two outside donors try to talk over each other in a 2018 trustee hearing."],
                    "emotions": {"surface_emotion": "granite procedural calm", "hidden_underlying_emotion": "rising Vermont stubbornness against European turf wars on his ridge"},
                    "needs": ["Keep noon's walk-through strictly governed by Alder Ridge's written charter"],
                    "intentions": "Seat both Swiss patrons at opposite sides of his oak table and demand verifiable ink from every single party.",
                    "internal_monologue": "First Walter Penn's seal, now a Swiss copyright hold on a graduate student's fieldwork. Nobody is steamrolling this committee before Monday's vote.",
                    "offscreen_activity": "Prof. Gert unlocks the second-floor ethics chamber, lays Walter Penn's copyright forwarding notice beside the fellows' exhibit packet, and places the Alder Ridge accreditation bylaws binder within reach.",
                },
            ],
        },
        "screenplay_beat": {"script": s24},
        "player_handoff": {
            "active_dilemma": "Nora's Clean Denominator test forced Martin Lindqvist to reveal a Swiss copyright hold freezing Miriam's grant unless Dr. Brunner's January 2025 ethical-release letter appears—and Lindqvist just headed toward Prof. Gert's noon walk-through where Helene Keller is waiting.",
            "prompt": "How do you play the noon collision between Helene Keller, Martin Lindqvist, and Prof. Gert inside the ethics chamber?",
        },
    }
    beats.append((p24, b24))

    return beats


def build_beats_25_to_28() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 25-28."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 25: Sun Oct 18, 2026 - 12:15 PM | Ethics Chamber | "Two Patrons, One Table"
    # =========================================================================
    p25 = (
        "Returning from the terrace with Nora to meet Miriam and Tobias outside the administration wing, I advance an hour "
        "and forty minutes to 12:15 PM inside the second-floor ethics chamber where Prof. Gert has seated Dr. Helene Keller "
        "on his left and Dr. Martin Lindqvist on his right. When Lindqvist introduces his Swiss copyright hold over Dr. Brunner's "
        "2024 methodology to freeze Miriam's grant, I place Miriam's Stowe co-op consent sheets cleanly into Prof. Gert's chair "
        "exhibits, remind Dr. Helene Keller calmly of her own open-merits test without a single threat or parlor cue, and ask her "
        "straight across the oak table whether Basel intends to watch Martin Lindqvist bury Dr. Brunner's work a second time."
    )
    s25 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - DAY",
        "",
        "High Sunday noon light pours across the long oak table. Prof. Gert presides with his bylaws binder open beside the fellows' blue chair-exhibit packet. Dr. Helene Keller sits immaculate on his left; Dr. Martin Lindqvist rests his elbow calmly beside his aluminum briefcase on his right, while Konrad, Miriam, Tobias, and Nora face them squarely. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "bright_sunday_noon_sun_across_oak_conference_table",
                "atmosphere": "full_six_way_european_patron_reckoning",
            },
            cause="All seven principals convene in the ethics chamber for Prof. Gert's Sunday evidentiary walk-through",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "ethics_chamber"},
            cause="Konrad places Miriam's Stowe co-op consent sheets into Gert's chair exhibits and puts the open-merits test to Keller",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Charming Vermont dairy co-op signatures, Konrad, truly. Yet local consent forms do not cure a Swiss intellectual-property reservation already logged with Walter Penn.",
        "And since Professor Gert prefers full transparency on his formal record, perhaps Helene would care to explain why Basel co-funded Dr. Brunner's protocols with Zurich through early 2024 before suddenly discovering rural ethics.",
        "",
        "Every eye shifts to Dr. Helene Keller. For two beats she looks strictly at Lindqvist's calm smile, her patrician posture straightening into cold crystal steel. She opens her leather valise and lays two heavy wax-stamped folders flat onto Prof. Gert's blotter. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_basel_glass_ledger",
            trigger_id="trg_basel_glass_ledger",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "aristocratic_pride_chooses_open_record_over_lindqvist_blackmail"},
            cause="Keller's Glass Ledger Reframing fires under Lindqvist's provocation, compelling her to place both sealed Basel records into open minutes",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_brunner_release_affidavit",
            magnitude=100,
            changes={
                "ownership_possession": "npc_helene_keller_entered_into_gert_minutes",
                "spatial_location": "ethics_chamber_prof_gert_blotter",
                "functional_or_digital_state": "signed_january_2025_brunner_ethical_release_plus_basel_resignation_appendix",
            },
            cause="Keller enters Dr. Brunner's countersigned January 2025 ethical-release affidavit and Konrad's full Basel resignation appendix onto the formal record",
        ),
        "",
        "DR. HELENE KELLER",
        "Put it into your minutes in large print, Professor. Basel co-funded Dr. Brunner with Martin until January 2024, when I broke ties over unconsented compliance metrics. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "icy_strategic_alarm -> sovereign_patrician_defiance",
                "social_relational": "breaks_publicly_with_zurich_to_authenticate_konrad_and_brunner",
            },
            cause="Keller sacrifices discretion on the 2021 co-funding to defeat Lindqvist's copyright ambush cleanly",
        ),
        "Folder one is Basel's signed authentication appendix for Mr. Lindner. Folder two is Dr. Brunner's countersigned January 2025 ethical-release affidavit placing his methods in open commons and barring commercial copyright freezes.",
        "There is your copyright claim, Martin. You always assumed everyone feared daylight as much as you.",
        "",
        "Lindqvist lifts his silver pen cleanly, turns to page four of Brunner's affidavit, and smiles across the oak at Miriam and Gert. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "razor_appreciative_steel -> surgical_counterstrike_poise",
                "knowledge_gained": "keller_possessed_and_entered_brunner_january_2025_ethical_release_affidavit",
            },
            cause="Lindqvist pivots instantaneously from his defeated copyright hold to an accreditation conflict-of-interest counterstrike",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Magnificent theater, Helene. Now read Article Four of Alder Ridge's accreditation bylaws beside Miriam's Saturday attestation.",
        "Brunner's release covers independent scholars free of undisclosed entanglement with their visiting advisor. Yet dorm logs and two witnesses confirm Mr. Lindner spent Friday and Saturday nights in Miriam's attic.",
        "I move formally to disqualify Miriam's attestation for undisclosed conflict and terminate Mr. Lindner's fellowship at tomorrow's nine o'clock trustee vote.",
        "",
        "Miriam keeps her palm dead steady on her leather journal, meeting Lindqvist's eyes without a flicker of apology. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "luminous_steady_ease -> fierce_unblinking_dignity",
                "knowledge_gained": "lindqvist_weaponized_attic_nights_into_formal_bylaw_disqualification_motion",
            },
            cause="Lindqvist turns Konrad and Miriam's private nights into a formal bylaw motion before the ethics chair",
        ),
        "",
        "MIRIAM",
        "You flew across an ocean to play dormitory hall monitor, Dr. Lindqvist? Konrad does not grade my papers, fund my stipend, or supervise a single credit of my doctorate.",
        "",
        "Prof. Gert snaps his bylaws binder open with heavy, deliberate weight, his spectacles glinting squarely across the room. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_mirror_of_2019",
            trigger_id="trg_mirror_of_2019",
            targets=["npc_prof_gert"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "bound_to_formal_bylaw_adjudication_neither_dismissed_nor_rushed"},
            cause="Gert refuses to dismiss Lindqvist's formal bylaw motion by fiat, forcing strict written rebuttal before Monday's quorum",
        ),
        "",
        "PROF. GERT",
        "Brunner's affidavit and Basel's signed appendix are admitted into Monday's docket. So is Dr. Lindqvist's formal bylaw motion, because I do not wave away accreditation challenges by instinct.",
        "Tobias, if Article Four genuinely clears Mr. Lindner of supervisory authority, I want that statutory brief stamped at my clerk's night slot before ten tonight. Tomorrow at nine sharp, the full trustee board decides both Appendix C and Mr. Lindner's seat on this ridge.",
    ])

    b25 = {
        "turn_metadata": {
            "beat_id": 25,
            "scene_title": "Two Patrons, One Table",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-18T12:15:00Z",
            "in_world_day_label": "Sunday, Oct 18, 2026, 12:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 40 minutes",
            "calendar_check": "Advances monotonically +1h 40m from 2026-10-18T10:35:00Z to 2026-10-18T12:15:00Z; all seven principals meet inside Prof. Gert's second-floor ethics chamber for Sunday noon's walk-through.",
            "why_cut_here": "Cuts on a razor 'yes, but worse' flip: Helene Keller smashes Lindqvist's copyright hold using Brunner's 2025 affidavit, only for Lindqvist to pivot instantly into a formal bylaw motion attacking Konrad and Miriam's attic nights.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Keller to put Basel's full records onto the open table; Lindqvist wants Miriam's fieldwork frozen or Konrad expelled; Gert wants airtight formal charter compliance.",
                    "what_if_they_fail": "Konrad's visiting fellowship is terminated tomorrow at 9:00 AM and Miriam's attestation is struck from the record.",
                    "why_now": "Sunday noon's walk-through sets the final admissible docket for Monday's 9:00 AM full trustee vote.",
                },
                "value_charge_flip": "copyright_victory: decisive_triumph -> immediately_countered_by_personal_conflict_motion",
                "active_opposition_and_clock": "Nora's 6:00 PM Econometrica cutoff (5h 45m); Gert's 10:00 PM Article IV brief slot (9h 45m); Monday 9:00 AM full trustee vote (20h 45m).",
                "someone_behaves_badly": "Martin Lindqvist calmly weaponizes Konrad and Miriam's private nights in North Hall into a public accreditation motion in front of the entire room.",
            },
            "core_problem": "Defeating Zurich's legal claim requires Keller to open Basel's 2021 ledger publicly—which Lindqvist immediately counters by attacking Konrad and Miriam's personal integrity under campus bylaws.",
            "pressure_and_dilemma": "Miriam refuses to lie or apologize for choosing Konrad, yet proving Article IV clears them before 10:00 PM requires airtight statutory work while Nora's 6:00 PM Econometrica guillotine still ticks.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam registers the historic weight of Brunner's January 2025 ethical-release affidavit while standing ground against Lindqvist's personal smear.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Watching Lindqvist resort to dormitory policing cools Nora's remaining admiration for his prestige sharply.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Watching Lindqvist try to punish Miriam's private life confirms every word of Nora's hidden-denominator audit.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "suppressed_by_context",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Remains overridden by Walter Penn's directive; Tobias takes Gert's Article IV brief assignment cleanly on his own legal spine.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "firing",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Satisfied on Basel's signed resignation appendix, yet Gert's strict procedural honor forbids dismissing Lindqvist's bylaw motion without formal written rebuttal.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "MAJOR PAYOFF: Aristocratic disdain for Lindqvist compels Keller to admit Basel's 2021 co-funding openly and lay both Konrad's signed appendix and Brunner's 2025 release onto Gert's blotter.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "She just placed Basel's 2021 co-funding, Konrad's signed appendix, and Dr. Brunner's January 2025 ethical-release affidavit onto the open Vermont record",
                        "Lindqvist pivoted immediately to an Article IV personal-conflict motion against Konrad and Miriam",
                    ],
                    "falsely_believes": [
                        "Admitting the 2021 co-funding openly defused Lindqvist's leverage over Basel",
                    ],
                    "hides": [
                        "Her sharp unease over how Basel's board treasurer will react when Monday's public minutes hit Zurich",
                    ],
                    "must_not_know": [
                        "That Lindqvist is already preparing to transmit her open 2021 admission straight to the Swiss Federal Science Foundation audit desk in Bern",
                    ],
                    "nested_tom": [
                        "Keller believes Lindqvist thinks his bylaw motion is his strongest remaining weapon",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "Keller just entered Basel's 2021 co-funding admission and Brunner's January 2025 ethical release into a formal American record",
                        "Gert admitted his Article IV conflict motion onto Monday's 9:00 AM docket",
                    ],
                    "falsely_believes": [
                        "Article IV might still force the rural trustees to dismiss Konrad on pure optics tomorrow",
                    ],
                    "hides": [
                        "His devastating second move: forwarding Keller's public admission of Basel's 2021-2024 co-funding straight to Bern's Federal Science Foundation audit desk to trigger a 48-hour freeze and subpoena Brunner's 2024 raw lab logs carrying Konrad's co-signature",
                    ],
                    "must_not_know": [
                        "That Tobias is about to build an airtight Article IV statutory rebuttal before 10:00 PM tonight",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Keller thinks today's copyright defeat finished his European leverage",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Dr. Brunner's January 2025 release affidavit defeated Zurich's copyright freeze",
                        "Lindqvist moved formally to disqualify her attestation and terminate Konrad over their attic nights",
                        "Tobias has until 10:00 PM tonight to file the Article IV statutory rebuttal",
                    ],
                    "falsely_believes": [
                        "Defeating Article IV tomorrow morning will finally end Zurich's reach over Konrad",
                    ],
                    "hides": [
                        "Her fierce quiet anger at having her private nights read aloud like an audit item",
                    ],
                    "must_not_know": [
                        "That Konrad co-signed Brunner's original 2024 Zurich laboratory raw logs",
                    ],
                    "nested_tom": [
                        "Miriam believes Lindqvist thinks public embarrassment will make her distance herself from Konrad",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Basel authenticated Konrad's February resignation and entered Brunner's January 2025 ethical-release affidavit",
                        "Both Appendix C and Lindqvist's Article IV motion will be decided by the full board at 9:00 AM Monday",
                    ],
                    "falsely_believes": [
                        "Monday's trustee vote will bring final closure to this European dispute",
                    ],
                    "hides": [
                        "His sharp disgust at Lindqvist dragging a graduate fellow's bedroom into an ethics docket",
                    ],
                    "must_not_know": [
                        "That Lindqvist is about to copy Bern's Swiss Federal Science Foundation on Monday's minutes",
                    ],
                    "nested_tom": [
                        "Gert believes Lindqvist thinks a rural board will panic over dormitory optics",
                    ],
                },
            },
            "cause_and_effect": "Konrad challenges Keller's open-merits pride cleanly in front of Gert -> Because of that, trg_basel_glass_ledger drives Keller to smash Lindqvist's copyright hold with Brunner's 2025 affidavit and admit Basel's 2021 co-funding on the record, provoking Lindqvist to launch a formal Article IV conflict motion against Konrad and Miriam for Monday's vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Denies Basel's 2021 co-funding angrily and gets caught lying.",
                    "original_chosen_reaction": "Admits the 2021 co-funding in 'large print' on Gert's minutes herself, neutralizing blackmail with patrician contempt as she drops Brunner's release on the blotter.",
                    "new_light_reframe": "Pays off trg_basel_glass_ledger with unforgettable aristocratic grandeur—while unknowingly handing Lindqvist the public admission he needs for Bern.",
                    "voice_fingerprint_check": "Imperial clarity ('in large print', 'assumed everyone else feared daylight as much as you do').",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "obvious_cliche_reaction": "Loses his temper and slams his fist when Brunner's affidavit destroys his copyright hold.",
                    "original_chosen_reaction": "Applauds Keller's 'magnificent theater' without raising his voice and smoothly turns page four into an Article IV personal-conflict ambush.",
                    "new_light_reframe": "Keeps the antagonist terrifyingly composed and raises the personal cost on Konrad and Miriam.",
                    "voice_fingerprint_check": "Velvet-blade proceduralism ('Magnificent theater', 'dorm logs and two corridor witnesses').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp pride in seeing Keller rise above backroom leverage, instantly undercut by cold fury at Lindqvist dragging Miriam's private life onto a formal blotter.",
                    "whole_life_pressure": "Realizes silently that Keller's public admission of 2021-2024 Basel-Zurich co-funding puts Bern's science-audit threshold dangerously close.",
                    "sensory_perceptions": {
                        "sight": "Two heavy wax-stamped Basel folders resting on Gert's oak blotter; Miriam's completely unblinking dignity beside him.",
                        "hearing": "Keller's crisp European cadence; Lindqvist's silky voice reading out North Hall dorm logs.",
                        "touch_and_kinesthetics": "Warm oak tabletop steady beneath his palms.",
                        "smell": "Polished oak, cold mountain air through the upper transom, faint lemon wax.",
                        "taste": "Dry metallic adrenaline.",
                    },
                    "triggered_memories": ["Signing the bottom line of Brunner's 2024 methods logbook in Zurich believing nobody outside the lab would ever read it."],
                    "emotions": {"surface_emotion": "composed iron stillness", "hidden_underlying_emotion": "fierce protectiveness toward Miriam mixed with a cold premonition about Lindqvist's next step"},
                    "needs": ["Help Tobias build an unbreakable Article IV statutory brief before 10:00 PM", "Check where Nora stands before her 6:00 PM deadline"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "The Glass Ledger Reframing burns bright—choosing daylight over Martin's dirty squeeze felt cleaner than any backroom bargain in a decade.",
                    "whole_life_pressure": "Three unread messages from Basel's board treasurer waiting in her coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Martin's thin smile turning toward Miriam; Prof. Gert stamping both Basel folders into his docket.",
                        "hearing": "Miriam firing back at Martin without a trace of shame.",
                        "touch_and_kinesthetics": "Leather valise handle cool beside her calf.",
                        "smell": "Old cedar and fresh sealing wax.",
                        "taste": "Dry satisfaction soured slightly by Martin's countermove.",
                    },
                    "triggered_memories": ["Dr. Brunner smiling quietly when he handed her the duplicate affidavit in January."],
                    "emotions": {"surface_emotion": "sovereign aristocratic poise", "hidden_underlying_emotion": "genuine admiration for Miriam mixed with a nagging dread about what Martin will do with her 2021 admission"},
                    "needs": ["Keep Basel's treasurer calm through Monday morning", "Watch Martin carefully before nine o'clock"],
                    "intentions": "Speak quietly to Gert after adjournment and verify what Martin sends back to Zurich tonight.",
                    "internal_monologue": "I beat his copyright freeze cleanly, and he did not even blink before pivoting to the girl's bedroom. Wait. Why did he look almost pleased when I read 2021 into the formal minutes?",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Cold chess-player satisfaction—Helene's noble flourish just handed him the exact public-record trigger Bern's audit desk requires.",
                    "whole_life_pressure": "Must transmit the certified Vermont transcript snippet to Zurich's compliance desk before midnight CET.",
                    "sensory_perceptions": {
                        "sight": "Gert opening the campus bylaws binder; Helene's slight stillness as she registers his calm pivot.",
                        "hearing": "Miriam's crisp rebuttal across the oak table.",
                        "touch_and_kinesthetics": "Cool silver pen turning smoothly between his fingers.",
                        "smell": "Polished oak and faint lemon polish.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Noticing Konrad's signature still sitting on Brunner's 2024 methods logbook right after Konrad resigned in February."],
                    "emotions": {"surface_emotion": "serene clinical courtesy", "hidden_underlying_emotion": "ice-cold triumph knowing Helene's public admission opens the Bern audit door"},
                    "needs": ["Keep the room focused on Article IV tonight", "Prepare his Bern compliance transmission for Monday's trustee call"],
                    "intentions": "Adjourn politely, wait out Nora's 6:00 PM deadline, and finalize the Bern audit filing tonight.",
                    "internal_monologue": "Oh, Helene. Putting 2021 into a public American trustee minute just handed Zurich compliance a legal duty to notify Bern. Enjoy fighting over Article Four tonight, Konrad; wait until tomorrow's second motion lands.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop registers both the triumph of Brunner's affidavit and the ugly pettiness of Lindqvist's bedroom motion.",
                    "whole_life_pressure": "Her Stowe co-op treasurer asked her to call back with good news by Monday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Wax seals glowing against Gert's dark blotter; Lindqvist's smooth patronizing gaze.",
                        "hearing": "Gert confirming both Brunner's affidavit and the Article IV challenge go to Monday's board.",
                        "touch_and_kinesthetics": "Warm leather grain of her field journal steady beneath her palm.",
                        "smell": "Old oak and crisp sunlight warming the tall windowpanes.",
                        "taste": "Sharp iron determination.",
                    },
                    "triggered_memories": ["Standing up in an undergraduate ethics seminar when a senior professor tried to dismiss a woman's fieldwork with personal gossip."],
                    "emotions": {"surface_emotion": "fierce composed dignity", "hidden_underlying_emotion": "burning anger at Lindqvist paired with solid faith in Tobias's Article IV brief"},
                    "needs": ["Clear Article IV cleanly before 10:00 PM", "Check on Nora before six tonight"],
                    "intentions": "Walk straight back to North Hall with Konrad, Tobias, and Nora to dismantle Lindqvist's bylaw motion line by line.",
                    "internal_monologue": "Brunner's release saved my fieldwork, and Lindqvist immediately went straight for our attic stairs. Fine. Let Tobias shred Article Four in plain ink tonight.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 keeps him strictly fair even when his personal sympathy lies strongly against Lindqvist's dormitory policing.",
                    "whole_life_pressure": "Missed Sunday roast at home; Ruth will leave his plate in the warming oven.",
                    "sensory_perceptions": {
                        "sight": "Two European powerhouses squared off across his rural oak table; Tobias already scribbling Article Four notes.",
                        "hearing": "Miriam's clean, unashamed answer to Lindqvist.",
                        "touch_and_kinesthetics": "Heavy bylaws binder cool under his forearms.",
                        "smell": "Old bindings and dry cedar.",
                        "taste": "Tepid tea.",
                    },
                    "triggered_memories": ["The 2019 accreditation inspector telling him procedure protects the innocent only when applied equally to motions you despise."],
                    "emotions": {"surface_emotion": "stern impartial gravity", "hidden_underlying_emotion": "quiet respect for Miriam and Keller paired with deep distaste for Lindqvist"},
                    "needs": ["Receive Tobias's statutory Article IV brief by 10:00 PM", "Chair Monday's 9:00 AM full trustee vote without a single procedural flaw"],
                    "intentions": "Adjourn the walk-through cleanly and review every tab tonight before Monday morning's quorum.",
                    "internal_monologue": "Give me a clean Article Four brief by ten tonight, Tobias, and I will gladly watch that smug European lawyer lose his motion on the written text tomorrow morning.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s25},
        "player_handoff": {
            "active_dilemma": "Helene Keller smashed Lindqvist's copyright freeze with Dr. Brunner's January 2025 ethical-release affidavit, yet Lindqvist immediately moved under Article IV to disqualify Miriam's attestation and terminate your fellowship over your attic nights—while Nora's 6:00 PM Econometrica deadline ticks down.",
            "prompt": "How do you spend Sunday evening with Tobias, Nora, and Miriam finishing the Article IV brief and facing the night before Monday's decisive vote?",
        },
    }
    beats.append((p25, b25))

    # =========================================================================
    # BEAT 26: Sun Oct 18, 2026 - 8:15 PM | Miriam's Attic Study | "The Unwritten Clause"
    # 50% NON-GRAPHIC SOFT-EROTIC SENSUAL PROSE BEAT #2 + Nora's 6 PM sacrifice payoff
    # =========================================================================
    p26 = (
        "Across Sunday afternoon and early evening I work shoulder-to-shoulder with Tobias, Nora, and Miriam in North Hall "
        "until 8:15 PM, assembling an ironclad Article IV statutory rebuttal proving I hold zero grading, stipend, or supervisory "
        "authority over Miriam. After six o'clock passes without me asking Nora once what she emailed Zurich, I wait until "
        "Tobias and Nora finish collating the final clerk packet and ask Nora quietly how she is holding up—and once they "
        "leave to drop the brief at the clerk's night slot, I turn to Miriam in the quiet lamp-lit attic with zero armor left."
    )
    s26 = "\n".join([
        "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - NIGHT",
        "",
        "Early October snow flurries brush softly against the dark attic skylight. Tobias snaps the brass clip shut over a crisp twelve-page Article IV statutory brief while Nora sets a single printed two-line email calmly beside Miriam's desk lamp. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_article_iv_brief",
            magnitude=75,
            changes={
                "ownership_possession": "npc_tobias_carrying_to_clerk_night_slot",
                "spatial_location": "miriam_attic_desk",
                "functional_or_digital_state": "completed_article_iv_rebuttal_proving_zero_supervisory_authority",
            },
            cause="Tobias completes the Article IV statutory brief clearing Konrad of any supervisory authority over Miriam",
        ),
        "",
        "NORA",
        "Five fifty-two. That is when I sent Martin Lindqvist my one-sentence decline, Konrad, since you had the manners not to hover over my shoulder watching the clock. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_clean_denominator_oath",
            trigger_id="trg_clean_denominator_oath",
            targets=["npc_nora"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "craft_integrity_triumphs_over_bought_econometrica_slot"},
            cause="Nora rejects Lindqvist's 6:00 PM Econometrica restoration offer cleanly rather than accept a rigged denominator",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "suppressed", "intensity_level": "subordinated_to_costed_craft_dignity_though_loss_still_stings"},
            cause="Watching Lindqvist weaponize Miriam's private life and choosing clean craft subordinates Nora's petty status envy",
        ),
        "And no, before anyone offers me a noble medal, it stings like hell. Two winters of econometrics went up in smoke at six-fourteen when the editorial desk sent a chilly two-line desk rejection.",
        "Still better than waking up ten years from now knowing Martin Lindqvist owns the footnote under my name. Come on, Tobias, walk me down to the clerk's night slot before this snow turns to ice.",
        "",
        "Tobias tucks the Article IV packet dry inside his wool coat and offers Nora a quiet, genuine nod as they step out and pull the oak door shut softly behind them. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "north_hall_stairs_to_clerk_slot",
                "emotional": "cold_clear_eyed_comprehension -> bruised_sovereign_dignity",
                "knowledge_gained": "econometrica_issued_formal_desk_rejection_at_1814_utc",
            },
            cause="Nora pays the full real career cost of rejecting Lindqvist's deal with zero melodrama",
        ),
        "",
        "Silence settles warmly around the shaded amber lamp. Miriam lays her fountain pen beside her unclasped journal, steps straight into Konrad's reach, and cups both warm palms along his cheeks, drawing his forehead gently down against hers. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_miriam_study",
            magnitude=25,
            changes={
                "lighting": "warm_amber_lamp_under_snow_dusted_skylight",
                "atmosphere": "tender_unhurried_sensual_refuge_before_quorum",
            },
            cause="Tobias and Nora depart for the clerk's slot, leaving Konrad and Miriam alone in the snow-lit attic",
        ),
        "",
        "MIRIAM",
        "Look at what just happened in this tiny room, Konrad. Tobias found line nine after every rule binding him lifted, and Nora let Econometrica burn rather than sell her own math.",
        "Nobody pulled a string. Nobody tapped a saucer. People actually chose the honest room when it cost them something real.",
        "",
        "She kisses him slowly, lips warm and certain against his, lingering as her fingers slide down from his jaw to the open collar of his wool shirt. Her thumb brushes softly over the warm pulse along his throat while his palm settles warm against the curve of her waist beneath the hem of her soft knit sweater. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "miriam_attic_study",
                "emotional": "fierce_unblinking_dignity -> deep_tender_sensual_clarity",
                "physiological": "warm_unhurried_closeness_beneath_amber_lamp",
            },
            cause="Miriam meets Konrad in slow, unarmored physical tenderness on the eve of Monday's trustee vote",
        ),
        "",
        "MIRIAM",
        "Nine o'clock tomorrow, trustees or no trustees, Martin Lindqvist does not get one inch of what belongs to us.",
        "Kiss me right there again, slower. Right below my collarbone. Yes, just like that.",
        "",
        "Her breath warms softly against his temple as his lips linger along the warm hollow of her throat and collarbone, her fingers lacing securely through his hair while snow whispers quiet against the pitched glass above the quilt.",
        "",
        "MIRIAM",
        "Stay close until daylight, Konrad. Let the snow bury Route 100 for nine hours, and let tomorrow morning take care of itself.",
    ])

    b26 = {
        "turn_metadata": {
            "beat_id": 26,
            "scene_title": "The Unwritten Clause",
            "location_id": "loc_miriam_study",
            "in_world_timestamp": "2026-10-18T20:15:00Z",
            "in_world_day_label": "Sunday, Oct 18, 2026, 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours",
            "calendar_check": "Advances monotonically +8h 00m from 2026-10-18T12:15:00Z to 2026-10-18T20:15:00Z; after an afternoon assembling the Article IV statutory brief and passing Nora's 6:00 PM Econometrica cutoff, snow flurries arrive over North Hall.",
            "why_cut_here": "Cuts on warm, non-graphic sensual closeness after Nora pays the real career price of rejecting Lindqvist—building maximum emotional gravity right before Monday's decisive trustee call.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants her sacrifice acknowledged without patronizing pity; Miriam wants one unguarded night with Konrad before Monday's quorum decides their fate.",
                    "what_if_they_fail": "They walk into Monday's vote exhausted and fragmented instead of anchored in chosen meaning.",
                    "why_now": "Nora's 6:00 PM deadline just cost her Econometrica at 6:14 PM, and the clerk's 10:00 PM night slot closes in under two hours.",
                },
                "value_charge_flip": "nora_career_cost: feared_threat -> paid_with_sovereign_dignity",
                "active_opposition_and_clock": "Monday 9:00 AM full trustee vote in 12 hours 45 minutes; Lindqvist's unseen Bern compliance filing already in motion offscreen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Choosing uncorrupted craft and authentic closeness carries genuine, irreversible costs—Nora just lost two winters of work to a two-line rejection—even before Monday's board votes.",
            "pressure_and_dilemma": "Nobody gets a free victory: Nora pays with her flagship paper, Tobias carries archive probation, and Konrad and Miriam face a full board vote at nine without knowing Lindqvist's hidden Bern weapon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "suppressed_by_context",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Quieted again inside tender unarmored physical presence, though still active and ready to surge if a new hidden fact breaks Monday.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "COLLISION OUTCOME: Subordinated cleanly to trg_clean_denominator_oath as Nora rejects Lindqvist's 6:00 PM offer and absorbs the 6:14 PM desk rejection with proud dignity.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Governs Nora's crisp 5:52 PM refusal of a bought publication—proving genuine craft outlasts hollow prestige.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "suppressed_by_context",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Remains overridden by Walter Penn's directive; Tobias delivers the Article IV statutory brief purely by choice.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Prof. Gert awaits the clerk's night-slot delivery to prepare for Monday's 9:00 AM full trustee call.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller is in Montpelier drafting a revised open-charter proposal while fielding tense messages from Basel's board treasurer.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "She emailed Lindqvist a one-sentence decline at 5:52 PM",
                        "Econometrica issued a formal two-line desk rejection at 6:14 PM",
                        "Tobias's twelve-page Article IV brief proves Konrad has zero supervisory authority over Miriam",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist's remaining hope rests solely on his Article IV conflict motion tomorrow",
                    ],
                    "hides": [
                        "How much Tobias's quiet, unpatronizing walk down to the clerk's slot actually steadies her tonight",
                    ],
                    "must_not_know": [
                        "That Lindqvist just transmitted Basel's 2021 co-funding minute straight to the Swiss Federal Science Foundation audit desk in Bern",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks she might regret her 5:52 PM email by morning",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Nora sacrificed her Econometrica slot cleanly rather than let Lindqvist own her footnote",
                        "Tobias is filing the finished Article IV brief at the clerk's night slot right now",
                    ],
                    "falsely_believes": [
                        "Winning both Appendix C and Article IV tomorrow morning settles the Zurich fight for good",
                    ],
                    "hides": [
                        "Her deep awe at seeing all four fellows choose honest work over hollow leverage",
                    ],
                    "must_not_know": [
                        "That Konrad's 2024 signature sits on Dr. Brunner's original raw Zurich lab logs about to be subpoenaed by Bern",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she is bracing for disappointment at nine tomorrow",
                    ],
                },
            },
            "cause_and_effect": "Konrad leaves Nora unpressured across the 6:00 PM cutoff while finishing Tobias's Article IV brief -> Because of that, Nora rejects Lindqvist cleanly on her own craft dignity and absorbs the 6:14 PM rejection, leaving Konrad and Miriam in warm unarmored closeness before Monday's decisive quorum.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Weeps dramatically in Miriam's arms thanking her for teaching her true friendship.",
                    "original_chosen_reaction": "Sets the two-line rejection flat under the lamp, says plainly 'it stings like hell', rejects noble medals, and asks Tobias to walk her down before the snow turns to ice.",
                    "new_light_reframe": "Honors Nora's spiky, unsentimental realism while making her sacrifice genuinely moving.",
                    "voice_fingerprint_check": "Unsentimental crispness ('noble medal', 'stings like hell', 'owns the footnote under my name').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Freaks out over tomorrow's vote and begs Konrad to promise everything will be fine.",
                    "original_chosen_reaction": "Names the quiet miracle of people choosing the honest room at real cost, then guides Konrad into slow, warm, unhurried physical closeness beneath the falling snow.",
                    "new_light_reframe": "Weaves soft-erotic tenderness directly into the story's core unspoken theme: real craft and chosen connection outlasting hollow control.",
                    "voice_fingerprint_check": "Grounded lyrical directness ('chose the honest room', 'right below my collarbone', 'let the snow bury Route 100').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep rare stillness holding Miriam beneath the falling snow—shadowed only by a faint quiet awareness of what 2024 logs sit in Zurich.",
                    "whole_life_pressure": "His wrist watch is set on the cedar sill for 7:30 AM Monday.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes melting silently against dark dormer glass; warm amber glow along Miriam's cheeks and soft knit collar.",
                        "hearing": "Soft latch closing behind Tobias and Nora; Miriam's warm quiet breath near his temple.",
                        "touch_and_kinesthetics": "Warm palms cradling his cheeks; slow certainty of her lips; warm pulse beneath her collarbone.",
                        "smell": "Clean wool knit, cedarwood, cold winter snow beyond the eaves.",
                        "taste": "Warm softness of her kiss.",
                    },
                    "triggered_memories": ["Realizing that for the first time in his adult life, he wants a single room and one unguarded voice more than any chess match in Europe."],
                    "emotions": {"surface_emotion": "quiet tender devotion", "hidden_underlying_emotion": "fierce desire to protect this unbought life when nine o'clock arrives"},
                    "needs": ["Hold onto this quiet snowlit night", "Walk into Monday's quorum wide awake"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop sleeps peacefully beneath complete physical and emotional trust.",
                    "whole_life_pressure": "Needs to press her clean dark wool skirt before nine tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Amber light pooling softly over Konrad's eyes and open collar; white flakes drifting across dark glass.",
                        "hearing": "Soft steady breathing; quiet tick of the cast-iron radiator.",
                        "touch_and_kinesthetics": "Warmth of his palm at her waist; his lips unhurried along her throat and collarbone; soft weight of his hair between her fingers.",
                        "smell": "Warm wool, faint cedar, winter air.",
                        "taste": "Warmth of his mouth.",
                    },
                    "triggered_memories": ["Hearing her grandmother say that real trust never announces itself—it just stays warm when the wind shifts north."],
                    "emotions": {"surface_emotion": "warm sensual serenity", "hidden_underlying_emotion": "unshakeable love chosen with eyes completely open"},
                    "needs": ["Stay wrapped in his warmth until morning", "Stand squarely beside him at nine"],
                    "intentions": "Draw him down beside her as the lamp dims and let the snow hold the night quiet.",
                    "internal_monologue": "Nora stood tall, Tobias stood tall, and this man stopped playing chess the minute he walked into my room. Let tomorrow bring whatever board vote it likes. Tonight is warm and real.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Cold precision as his international counter-stroke completes across time zones.",
                    "whole_life_pressure": "Monday morning starts at 08:00 CET in Bern—2:00 AM Vermont time—so his compliance filing must transmit tonight.",
                    "sensory_perceptions": {
                        "sight": "Encrypted transmission confirmation glowing green on his laptop inside his Montpelier Inn room: 'Swiss Federal Science Foundation Audit Desk — Receipt #CH-8841'.",
                        "hearing": "Light snow tapping against the brick-framed inn window.",
                        "touch_and_kinesthetics": "Cool glass tumbler of single malt steady in his hand.",
                        "smell": "Dry peat smoke and clean hotel linen.",
                        "taste": "Crisp smoky oak.",
                    },
                    "triggered_memories": ["Inspecting Konrad's signature on page one of Dr. Brunner's 2024 methods logbook before sealing the Zurich archive."],
                    "emotions": {"surface_emotion": "serene surgical calm", "hidden_underlying_emotion": "quiet cold satisfaction at raising the board from Vermont to Bern"},
                    "needs": ["Sleep six hours before Monday's 9:00 AM trustee call"],
                    "intentions": "Wait for Basel's board treasurer to wake up to Bern's freeze alert right around nine o'clock Vermont time.",
                    "internal_monologue": "Receipt confirmed in Bern. That gives Basel's board treasurer just enough time to read the forty-eight-hour freeze order right as Professor Gert calls his little Vermont quorum to order.",
                    "offscreen_activity": "From the Montpelier Inn, Dr. Martin Lindqvist transmits Helene Keller's formal Sunday admission of 2021-2024 Basel-Zurich co-funding to the Swiss Federal Science Foundation audit desk in Bern, triggering a 48-hour endowment freeze and subpoena request for Dr. Brunner's 2024 raw logs co-signed by Konrad.",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "The Glass Ledger Reframing keeps her drafting a cleaner open-charter alternative for Alder Ridge, yet sharp unease about Lindqvist's silence keeps her awake.",
                    "whole_life_pressure": "Jet lag waking her with a faint throb behind her eyes.",
                    "sensory_perceptions": {
                        "sight": "Snow swirling under Montpelier streetlamps; her revised charter memo spread across the walnut writing desk.",
                        "hearing": "Quiet chime of her Zurich liaison's late-night text: 'Martin transmitted an encrypted compliance packet to Bern thirty minutes ago.'",
                        "touch_and_kinesthetics": "Silver fountain pen halting mid-sentence.",
                        "smell": "Faint cedar and cold window glass.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Sitting in a Bern federal audit hearing six years ago watching an entire institute's grants freeze overnight."],
                    "emotions": {"surface_emotion": "taut aristocratic focus", "hidden_underlying_emotion": "cold dread over what Martin just filed in Bern"},
                    "needs": ["Warn Konrad before the 9:00 AM quorum starts tomorrow"],
                    "intentions": "Arrive at Alder Ridge fifteen minutes early Monday morning to warn Konrad before Martin drops his second motion.",
                    "internal_monologue": "Bern. Of course. He did not come to Vermont to fight over a rural footnote. I need to warn Konrad before those chamber doors open at nine.",
                    "offscreen_activity": "Dr. Helene Keller receives a late-night alert from her Zurich liaison that Lindqvist transmitted a compliance packet to Bern, prompting her to plan an early warning to Konrad before Monday's quorum.",
                },
            ],
        },
        "screenplay_beat": {"script": s26},
        "player_handoff": {
            "active_dilemma": "Nora rejected Lindqvist cleanly at real career cost, Tobias filed your ironclad Article IV brief, and snow falls softly over a warm unarmored night with Miriam—while Martin Lindqvist quietly sends a compliance transmission straight to Bern.",
            "prompt": "Do you let the snowlit night fade cleanly into Monday morning fifteen minutes before the 9:00 AM full trustee quorum?",
        },
    }
    beats.append((p26, b26))

    # =========================================================================
    # BEAT 27: Mon Oct 19, 2026 - 8:45 AM | Admin Wing Portico | "Fifteen Minutes to Quorum"
    # 50% CRISP HBO FADE-TO-BLACK + STRATEGIC TIME-SKIP #2 (+12h 30m overnight)
    # =========================================================================
    p27 = (
        "I stay close beside Miriam through the quiet snowlit night without checking the clock once, skipping twelve hours "
        "and thirty minutes across Sunday night into bright frosty Monday morning at 8:45 AM. Walking up the granite steps "
        "of the administration portico beside Miriam fifteen minutes before the full trustee conference call, I check in "
        "with Tobias and Nora on the stamped clerk receipt and watch the heavy oak doors closely to see what Prof. Gert "
        "and Dr. Helene Keller bring into nine o'clock."
    )
    s27 = "\n".join([
        "FADE TO BLACK.",
        "",
        "EXT. ADMINISTRATION WING PORTICO - MORNING",
        "",
        "Thin white October snow dusts the granite balustrade and yellow birch branches under a pale razor-blue Monday sky. Tobias holds up a stamped pink clerk receipt beside Nora, whose wool coat collar sits turned high against the crisp chill. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_portico",
            magnitude=25,
            changes={
                "lighting": "bright_frosty_monday_sun_over_thin_snow",
                "atmosphere": "braced_fifteen_minute_countdown_to_trustee_quorum",
            },
            cause="Crisp HBO fade-to-black skips +12h 30m overnight across snow into Monday morning before the 9:00 AM quorum",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "admin_portico"},
            cause="Konrad and Miriam arrive fifteen minutes before quorum to review the stamped Article IV receipt",
        ),
        "",
        "TOBIAS",
        "Eight forty-five, pink clerk stamp dated nine-forty-two last night, and Walter Penn's office logged our Article Four rebuttal without a single procedural objection. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "location": "admin_portico",
                "emotional": "brisk_pragmatic_solidarity -> taut_trial_morning_readiness",
            },
            cause="Tobias confirms the Article IV rebuttal cleared university counsel's docketing check cleanly",
        ),
        "Wait until you hear the morning briefing from the clerk, though. Prof. Gert spent forty minutes on a private line with Walter Penn at seven-thirty, and Dr. Helene Keller walked straight past us ten minutes ago looking like someone who had not slept since Basel.",
        "Our Article Four statutory text is airtight: zero grading power, zero stipend authority, zero supervision. If Gert enforces the charter strictly instead of bowing to board nerves, Lindqvist loses both motions in twenty minutes.",
        "",
        "Nora exhales a thin white plume of breath into the frosty air, her gaze sharp and entirely stripped of yesterday's self-doubt.",
        "",
        "NORA",
        "Do not start popping cider yet, Tobias. I watched Martin Lindqvist get out of his silver Volvo five minutes ago. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "admin_portico",
                "emotional": "bruised_sovereign_dignity -> razor_focused_alertness",
            },
            cause="Nora spots Lindqvist's eerily relaxed arrival and senses an unseen second play",
        ),
        "A man who just lost a Swiss copyright hold and watched his Econometrica leverage walk away at five fifty-two does not stroll up snowy granite stairs whistling under his breath.",
        "He is carrying something else inside that aluminum case besides Article Four, and my gut says it is aimed straight past Vermont.",
        "",
        "Miriam adjusts the leather strap of her satchel smoothly over her wool coat, giving Nora one steady, appreciative look before checking her watch. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "admin_portico",
                "emotional": "deep_tender_sensual_clarity -> braced_clear_eyed_resolve",
            },
            cause="Miriam shifts cleanly from snowlit morning warmth into poised focus for the trustee vote",
        ),
        "",
        "MIRIAM",
        "Your gut called Basel's funding well on Saturday, Nora, so I am not betting against it now. Whatever Martin brought inside that case, we walk in together with every page in daylight.",
        "",
        "The heavy oak double doors swing inward with a resonant metallic click. Prof. Gert's clerk steps back to admit them, and Dr. Helene Keller pauses for three taut seconds inside the warm brass-lit threshold, her charcoal cashmere coat still buttoned to the throat and her voice dropping to a low, razor-quiet murmur strictly for Konrad. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "location": "admin_portico_threshold",
                "emotional": "sovereign_patrician_defiance -> braced_aristocratic_warning",
                "knowledge_gained": "lindqvist_sent_encrypted_compliance_packet_to_bern_last_night",
            },
            cause="Keller risks breaking formal protocol for three seconds to warn Konrad about Lindqvist's unseen second motion",
        ),
        "",
        "DR. HELENE KELLER",
        "Watch Martin's second motion once the board finishes voting on Appendix C, Konrad. My Zurich desk flagged an encrypted transmission to Bern late last night.",
        "He did not fly across the Atlantic just to lose a rural footnote, and my Basel board treasurer has not stopped calling my room since seven. Come inside. Quorum starts in ten minutes.",
    ])

    b27 = {
        "turn_metadata": {
            "beat_id": 27,
            "scene_title": "Fifteen Minutes to Quorum",
            "location_id": "loc_admin_portico",
            "in_world_timestamp": "2026-10-19T08:45:00Z",
            "in_world_day_label": "Monday, Oct 19, 2026, 8:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 30 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP #2: Advances monotonically +12h 30m from 2026-10-18T20:15:00Z (Sun night) to 2026-10-19T08:45:00Z (Mon morning); thin snow dusting the granite portico confirms overnight flurries.",
            "why_cut_here": "Cuts right on Dr. Helene Keller's urgent threshold whisper about Bern and Basel's board treasurer ten minutes before Monday's full trustee quorum begins.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias and Miriam want a clean statutory win at nine; Keller wants Konrad braced for Martin's unseen Bern strike; Nora wants nobody blindsided by Lindqvist's cheerful calm.",
                    "what_if_they_fail": "They celebrate a Vermont victory only to be blindsided seconds later by a European federal audit ambush.",
                    "why_now": "Full trustee quorum begins in ten minutes inside the oak chamber.",
                },
                "value_charge_flip": "morning_confidence_in_article_iv: solid -> chilled_by_bern_warning",
                "active_opposition_and_clock": "9:00 AM full trustee quorum (15 minutes away); Basel board treasurer calling Keller repeatedly since 7:00 AM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Their Vermont statutory defense on both Appendix C and Article IV is airtight, yet Lindqvist arrived whistling because he already moved the battlefield across the Atlantic to Bern.",
            "pressure_and_dilemma": "Konrad and Keller only have ten minutes before the trustees go live on speakerphone, and neither of them knows the exact scope of what Martin sent to Bern last night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam catches Keller's quiet mention of Bern and braces immediately for what might surface inside the chamber.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains quiet beneath Nora's razor-sharp tactical solidarity and clean craft resolve.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Holds Nora grounded and alert without regret over yesterday's rejected paper.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "suppressed_by_context",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Remains overridden by Walter Penn's directive; Tobias walks into nine o'clock entirely on his own legal authority.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "active_latent",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Prof. Gert is inside finalizing the live speakerphone bridge with three off-site trustees and Walter Penn.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Approaching direct collision with Exception #1: Basel's board treasurer has been calling Keller nonstop since 7:00 AM over Bern.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Lindqvist sent an encrypted compliance packet to Bern late Sunday night",
                        "Her Basel board treasurer has been calling nonstop since 7:00 AM",
                    ],
                    "falsely_believes": [
                        "Bern's inquiry is aimed purely at Basel's 2021-2024 co-funding ledger",
                    ],
                    "hides": [
                        "How close Basel's board treasurer is to imposing a formal legal hold that would trigger Exception #1 of her Glass Ledger Reframing",
                    ],
                    "must_not_know": [
                        "That Bern's subpoena also specifically names Dr. Brunner's 2024 raw laboratory logs bearing Konrad's co-signature",
                    ],
                    "nested_tom": [
                        "Keller believes Konrad thinks Martin is only trying to scare Basel into pulling out before the vote",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Tobias's Article IV brief cleared Walter Penn's docketing check cleanly",
                        "Keller just warned Konrad about an encrypted Bern transmission and a frantic Basel treasurer",
                    ],
                    "falsely_believes": [
                        "Bern's involvement is solely a funding battle between Basel and Zurich",
                    ],
                    "hides": [
                        "Her sharp instinct that something personal from Konrad's 2024 Zurich year might still be unmentioned",
                    ],
                    "must_not_know": [
                        "That Konrad co-signed Dr. Brunner's original 2024 Zurich raw laboratory logs",
                    ],
                    "nested_tom": [
                        "Miriam believes Keller thinks the fellows cannot handle a European federal audit",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Lindqvist arrived looking eerily cheerful despite losing the copyright hold and her Econometrica leverage",
                        "Keller just flagged a late-night transmission to Bern",
                    ],
                    "falsely_believes": [
                        "Lindqvist is trying to freeze Keller's endowment as revenge for Brunner's affidavit",
                    ],
                    "hides": [
                        "Her genuine thrill at watching two European elites finally face an open record",
                    ],
                    "must_not_know": [
                        "That Konrad's signature appears on Brunner's 2024 raw laboratory logs",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks today ends cleanly at nine-thirty",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Article IV clears Konrad cleanly on the written text",
                        "Prof. Gert spoke privately with Walter Penn for forty minutes at 7:30 AM",
                    ],
                    "falsely_believes": [
                        "Gert's long call with Penn was purely confirming the Article IV statutory reading",
                    ],
                    "hides": [
                        "His quiet pride at standing beside Nora, Miriam, and Konrad as full equals",
                    ],
                    "must_not_know": [
                        "That Bern's Federal Science Foundation audit desk is about to enter the transcript",
                    ],
                    "nested_tom": [
                        "Tobias believes Gert thinks the fellows did their homework cleanly",
                    ],
                },
            },
            "cause_and_effect": "Snow fades cleanly into frosty Monday morning -> Because of that, Tobias confirms the airtight Article IV filing right as Nora spots Lindqvist's relaxed arrival and Helene Keller whispers an urgent warning about Bern ten minutes before quorum.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Still sulks bitterly about losing Econometrica.",
                    "original_chosen_reaction": "Reads Lindqvist's whistling calm coming out of his silver Volvo with icy analytical precision and warns everyone not to pop cider early.",
                    "new_light_reframe": "Establishes Nora permanently as the sharp early-warning radar of the cohort.",
                    "voice_fingerprint_check": "Crisp observant bite ('popping cider', 'whistling under his breath', 'aimed straight past Vermont').",
                },
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Panics and begs Konrad to withdraw everything before the meeting starts.",
                    "original_chosen_reaction": "Keeps her coat buttoned to the throat, delivers a three-second surgical warning at the threshold without flinching, and walks straight back into quorum.",
                    "new_light_reframe": "Preserves Keller's aristocratic iron even as Basel's board treasurer rings her phone raw.",
                    "voice_fingerprint_check": "Patrician brevity ('encrypted transmission to Bern', 'rural footnote', 'Quorum starts in ten minutes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant cold recognition the second Keller says the word 'Bern'—knowing his own 2024 signature sits on Brunner's raw laboratory logs.",
                    "whole_life_pressure": "Cold morning air nipping his knuckles as he holds the portico rail.",
                    "sensory_perceptions": {
                        "sight": "Thin white snow on granite arches; Tobias's pink clerk receipt; Keller's pale taut face inside the brass-lit doorway.",
                        "hearing": "Heavy oak doors clicking open; Keller's hushed razor-clear warning.",
                        "touch_and_kinesthetics": "Crisp frost air; Miriam's steady wool shoulder brushing his arm.",
                        "smell": "Cold snow, pine smoke, warm hallway oak.",
                        "taste": "Sharp winter morning air.",
                    },
                    "triggered_memories": ["Watching Dr. Brunner lock the raw 2024 methods binder into Zurich's vault with Konrad's ink still drying on page one."],
                    "emotions": {"surface_emotion": "steady unflinching poise", "hidden_underlying_emotion": "braced dread knowing Miriam is about to hear about his 2024 lab co-signature from Martin's mouth"},
                    "needs": ["Win the Vermont trustee vote cleanly first", "Face whatever Bern motion Martin drops without flinching"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Clean, uncoerced professional confidence entering his biggest real legal test yet.",
                    "whole_life_pressure": "His bar-prep diagnostic exam opens at four this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Pink clerk stamp sharp against white morning snow; Keller's sudden urgent murmur to Konrad.",
                        "hearing": "Nora's warning about Lindqvist whistling up the steps.",
                        "touch_and_kinesthetics": "Cold granite rail under his palm.",
                        "smell": "Frosty birch and faint hallway coffee.",
                        "taste": "Crisp mint.",
                    },
                    "triggered_memories": ["Walking into his first appellate moot-court final knowing his brief was clean."],
                    "emotions": {"surface_emotion": "brisk trial readiness", "hidden_underlying_emotion": "sharp curiosity over what Bern means for the next forty-eight hours"},
                    "needs": ["See Article IV pass cleanly on the record", "Stay alert for Martin's second play"],
                    "intentions": "Step straight into the chamber beside Nora and take his seat before nine.",
                    "internal_monologue": "Bern. Okay, Nora was right—nobody whistles up snowy stairs unless they have a second motion loaded. At least Article Four is stamped and sealed.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Clean Denominator Compact keeps her focus razor-clear; bruised pride stays quiet behind cool adrenaline.",
                    "whole_life_pressure": "Has to call her doctoral advisor by Tuesday to explain why she is rerouting her Econometrica paper to Review of Economic Studies.",
                    "sensory_perceptions": {
                        "sight": "White snow dusting dark hemlock needles; Keller's pale composure at the threshold.",
                        "hearing": "Keller naming Bern and Basel's board treasurer.",
                        "touch_and_kinesthetics": "Warm wool collar tucked tight around her chin.",
                        "smell": "Clean frost and old hallway varnish.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Watching a senior central-bank economist smile right before announcing an unscheduled policy hike."],
                    "emotions": {"surface_emotion": "cool razor vigilance", "hidden_underlying_emotion": "fierce satisfaction that she trusted her own gut"},
                    "needs": ["Watch Martin's face closely inside the chamber", "Keep her new allies from getting blindsided"],
                    "intentions": "Walk inside ahead of the bell and sit squarely where she can read both Swiss patrons.",
                    "internal_monologue": "I knew it. A federal audit trigger in Bern. Let us walk into that chamber and watch Martin try to play polite professor.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop clicks fully awake at Keller's hushed mention of Bern.",
                    "whole_life_pressure": "Promised to telephone the Stowe dairy co-op board right after Monday's vote.",
                    "sensory_perceptions": {
                        "sight": "Keller pausing in the brass-lit doorway; Konrad's micro-stillness the exact second Bern is named.",
                        "hearing": "Keller's urgent low murmur and the distant chapel bell striking quarter to nine.",
                        "touch_and_kinesthetics": "Heavy leather satchel strap over her coat shoulder; crisp frost on her cheeks.",
                        "smell": "Snowy mountain air and warm oak hallway.",
                        "taste": "Clean cold morning air.",
                    },
                    "triggered_memories": ["Noticing Konrad go totally still on the foggy slate balcony right before Tobias pulled out the Basel letter."],
                    "emotions": {"surface_emotion": "calm grounded readiness", "hidden_underlying_emotion": "sharp flash of forensic curiosity over why the word 'Bern' made Konrad freeze half a beat"},
                    "needs": ["See Appendix C stricken permanently", "Hear Martin's second motion firsthand"],
                    "intentions": "Step inside beside Konrad with head high and eyes locked straight on Martin Lindqvist.",
                    "internal_monologue": "Konrad went dead still for half a second when Helene said Bern. Whatever Martin loaded into his second motion, we are about to hear it in ten minutes.",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "The Glass Ledger Reframing holds firm for now, though Basel's frantic board treasurer is pushing straight against Exception #1.",
                    "whole_life_pressure": "Four missed calls from Basel's board treasurer buzzing silently against her hip.",
                    "sensory_perceptions": {
                        "sight": "Four resolute young faces stepping out of the Vermont snow; Konrad's steady unblinking gaze.",
                        "hearing": "Prof. Gert testing the speakerphone bridge inside the second-floor chamber.",
                        "touch_and_kinesthetics": "Phone vibrating silently inside her cashmere pocket.",
                        "smell": "Cold fresh snow drifting through the open oak door.",
                        "taste": "Bitter black hotel coffee.",
                    },
                    "triggered_memories": ["Standing in Basel's boardroom promising her trustees she could contain Martin Lindqvist quietly."],
                    "emotions": {"surface_emotion": "aristocratic iron composure", "hidden_underlying_emotion": "cold dread over Basel's endowment freeze"},
                    "needs": ["Finish the Vermont vote cleanly", "Discover exactly what Martin triggered in Bern"],
                    "intentions": "Return to her seat on Gert's left and brace for Martin's second motion.",
                    "internal_monologue": "Seven missed calls from Basel now. Martin really did send my Sunday minute straight to Bern. Hold your spine straight, Helene; do not let him see a crack.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s27},
        "player_handoff": {
            "active_dilemma": "Ten minutes before Monday's full trustee quorum, Tobias's Article IV brief is stamped clean, yet Helene Keller just warned you Martin Lindqvist sent an encrypted transmission to Bern late last night.",
            "prompt": "How do you step into the second-floor ethics chamber for the decisive 9:00 AM trustee vote and face Martin Lindqvist's second motion?",
        },
    }
    beats.append((p27, b27))

    # =========================================================================
    # BEAT 28: Mon Oct 19, 2026 - 9:15 AM | Ethics Chamber | "The Open Charter"
    # CLIMAX & EXPANDING-SCOPE CLIFFHANGER OF CHUNK 3!
    # Cleanly retires trg_mirror_of_2019 & trg_procedural_mercy_bind; collides Exception #1 on trg_basel_glass_ledger!
    # =========================================================================
    p28 = (
        "Walking into the sunlit second-floor ethics chamber beside Miriam as nine o'clock strikes and the brass "
        "speakerphone connects live to the three off-site trustees and university counsel Walter Penn, I advance thirty "
        "minutes through the formal roll call and written findings to 9:15 AM without a single covert cue or interruption. "
        "Once Prof. Gert calls the unanimous trustee voice vote on Appendix C and Tobias's Article IV statutory rebuttal, "
        "I keep my gaze squarely on Martin Lindqvist's aluminum briefcase and ask him calmly on the live record to stop "
        "smiling over our Vermont minutes and put his Bern motion directly onto the oak table."
    )
    s28 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING",
        "",
        "Bright white snow-glare pours across the long oak table. A brass conference speakerphone hums faintly at the center beside Prof. Gert's open charter binder. All seven principals sit motionless as the final off-site trustee voice finishes calling aye over the line. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "bright_monday_snow_glare_across_oak_conference_table",
                "atmosphere": "historic_trustee_victory_shattered_by_bern_subpoena_shockwave",
            },
            cause="Monday's 9:00 AM full trustee vote concludes and shifts instantaneously into an international Bern audit crisis",
        ),
        "",
        "PROF. GERT",
        "Let the permanent minutes record a unanimous board voice vote. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_mirror_of_2019",
            trigger_id="trg_mirror_of_2019",
            targets=["npc_prof_gert"],
            magnitude=75,
            changes={"activation_status": "expired", "intensity_level": "completed_cleanly_through_full_formal_trustee_minutes"},
            cause="Prof. Gert completes Monday's formal documented hearing with zero shortcuts, fulfilling and retiring The Mirror of 2019 cleanly",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_procedural_mercy_bind",
            trigger_id="trg_procedural_mercy_bind",
            targets=["npc_tobias"],
            magnitude=50,
            changes={"activation_status": "expired", "intensity_level": "closed_after_monday_docket_resolution"},
            cause="Monday's formal trustee resolution closes the original weekend evidentiary window, retiring The Procedural Scales Bind cleanly",
        ),
        "First, Dr. Brunner's signed January 2025 ethical-release affidavit and Basel's authenticated appendix defeat Zurich's copyright hold cleanly. Appendix C's commercial data-sharing rider is stricken permanently; Miriam's rural-reciprocity fieldwork belongs strictly to her and the communities she studied.",
        "Second, under Article Four as briefed by Tobias, Mr. Lindner holds zero grading, stipend, or supervisory authority over Miriam. Dr. Lindqvist's conflict motion is denied, and Mr. Lindner's visiting fellowship stands intact on provisional review.",
        "",
        "Miriam releases one quiet, unhurried exhale beside Konrad, while Tobias and Nora exchange a brief crisp nod across their manila folders. Across the oak, Martin Lindqvist clicks his aluminum briefcase latches shut with serene, unruffled precision. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "stern_impartial_gravity -> sober_commanding_satisfaction",
                "social_relational": "strikes_appendix_c_and_denies_lindqvist_conflict_motion_on_open_record",
            },
            cause="Gert delivers a textbook formal charter ruling preserving both Miriam's fieldwork and Konrad's fellowship",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Congratulations, Professor Gert, and congratulations to your spirited young fellows. Truly a textbook Vermont triumph.",
        "And since Konrad kindly invited me to put my second motion directly onto the live record while university counsel Walter Penn is still listening, here is receipt number CH-8841 from Bern.",
        "Because Helene entered Basel's 2021-to-2024 co-funding of Dr. Brunner's behavioral-autonomy protocols into a public American trustee minute yesterday, Zurich's compliance board held a statutory duty to forward that transcript to the Swiss Federal Science Foundation audit desk in Bern last night.",
        "As of eight o'clock Central European Time this morning, Bern issued a forty-eight-hour freeze on Basel's international endowment disbursements and formally subpoenaed Dr. Brunner's original 2024 raw laboratory logs.",
        "",
        "A sharp buzz vibrates loudly across the polished oak right beside Dr. Helene Keller's hand. Her face drains pale as the dark glass screen lights up in stark capitals: BASEL BOARD TREASURER. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_basel_glass_ledger",
            trigger_id="trg_basel_glass_ledger",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={"activation_status": "suppressed", "intensity_level": "suspended_by_exception_1_basel_treasurer_legal_hold_imminent"},
            cause="Basel's board treasurer calling over Bern's 48-hour endowment freeze triggers Exception #1 pressure on The Glass Ledger Reframing",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "braced_aristocratic_warning -> ice_cold_cornered_shock",
                "knowledge_gained": "bern_issued_48h_basel_endowment_freeze_and_subpoenaed_brunner_2024_raw_logs",
            },
            cause="Lindqvist reveals Bern's 48-hour freeze right as Basel's board treasurer rings Keller's phone on the oak blotter",
        ),
        "",
        "DR. MARTIN LINDQVIST",
        "Oh, and one delightful footnote for the anthropologist at the table before Bern opens the vault tomorrow at nine o'clock Swiss time.",
        "Page one of Dr. Brunner's original 2024 behavioral-conditioning raw logs carries Konrad Lindner's own fountain-pen co-signature as lead methods analyst. Enjoy your Vermont victory, everyone. Forty-eight hours starts now.",
        "",
        "Silence slams down across the snow-lit chamber. Miriam turns slowly in her oak chair to look straight into Konrad's face, every trace of quiet morning warmth sharpening into razor-edged, unblinking forensic light. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=100,
            changes={"activation_status": "firing", "intensity_level": "maximum_voltage_on_konrads_undisclosed_2024_brunner_raw_log_signature"},
            cause="Lindqvist's reveal that Konrad co-signed Dr. Brunner's 2024 raw conditioning logs detonates Miriam's curiosity loop at peak intensity",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "braced_clear_eyed_resolve -> stunned_incisive_reckoning",
                "knowledge_gained": "konrads_signature_sits_on_brunner_2024_raw_conditioning_logs_subpoenaed_by_bern",
            },
            cause="Miriam learns from Martin Lindqvist rather than Konrad that Konrad co-signed Brunner's original 2024 raw lab logs",
        ),
        "",
        "MIRIAM",
        "Wait a second, Konrad. Look at me.",
        "Your fountain-pen signature is sitting on Dr. Brunner's original 2024 raw conditioning logs in Bern, and we are hearing about it from Martin Lindqvist with forty-eight hours left on the clock?",
    ])

    b28 = {
        "turn_metadata": {
            "beat_id": 28,
            "scene_title": "The Open Charter",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-19T09:15:00Z",
            "in_world_day_label": "Monday, Oct 19, 2026, 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from 2026-10-19T08:45:00Z to 2026-10-19T09:15:00Z; Monday's 9:00 AM trustee vote concludes inside the second-floor ethics chamber.",
            "why_cut_here": "Cuts on the peak HBO cliffhanger of Chunk 3: Appendix C is stricken and Konrad keeps his seat, only for Martin Lindqvist to drop Bern's 48-hour freeze on Basel and expose Konrad's own 2024 co-signature on Brunner's raw conditioning logs right in front of Miriam.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants the immediate truth from Konrad about his 2024 raw-log signature; Lindqvist wants Basel's endowment frozen and Konrad's credibility shattered; Keller wants to survive her board treasurer's call.",
                    "what_if_they_fail": "Bern freezes Basel permanently, opens Brunner's 2024 raw logs without context, and shatters the hard-won trust between Konrad and Miriam.",
                    "why_now": "Bern's 48-hour clock just started at 08:00 CET and Keller's Basel board treasurer is ringing on the oak table right now.",
                },
                "value_charge_flip": "vermont_trustee_victory: unanimous_triumph -> shattered_by_bern_subpoena_and_konrad_2024_omission",
                "active_opposition_and_clock": "Swiss Federal Science Foundation 48-hour evidentiary freeze in Bern (opening tomorrow 09:00 CET); Basel board treasurer calling Keller live.",
                "someone_behaves_badly": "Martin Lindqvist weaponizes Helene Keller's honest Sunday testimony to trigger a federal audit freeze in Bern and drops Konrad's 2024 lab co-signature directly into Miriam's lap.",
            },
            "core_problem": "Winning the local Vermont ethics board strictly by daylight rules provoked an international counterstrike in Bern—and exposed one last major Zurich omission Konrad never told Miriam himself.",
            "pressure_and_dilemma": "Konrad has forty-eight hours to stop Bern from misreading the 2024 raw logs, keep Basel's treasurer from pulling Keller's support completely, and answer Miriam's unblinking gaze without losing her trust.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "SURGES TO PEAK VOLTAGE: Hearing Konrad's signature sits on Brunner's 2024 raw conditioning logs ignites Miriam's analytical drive straight toward what Konrad actually built in 2024.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed; Nora locks onto the financial mechanics of Bern's 48-hour Basel endowment freeze.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Keeps Nora committed to clean transparent proof even as the scale jumps from Vermont to Swiss federal science oversight.",
                },
                {
                    "trigger_id": "trg_procedural_mercy_bind",
                    "status": "expired_explicitly",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Explicitly retired now that Monday's formal trustee vote closed the original weekend docket cleanly.",
                },
                {
                    "trigger_id": "trg_mirror_of_2019",
                    "status": "expired_explicitly",
                    "targets": ["npc_prof_gert"],
                    "interaction_or_collision": "Fulfilled to the letter and retired cleanly: Gert delivered an airtight formal charter ruling with zero backroom shortcuts.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "SCOPE EXCEPTION #1 TRIGGERED: Basel's board treasurer ringing over Bern's 48-hour freeze pushes Keller straight into a formal legal hold on 2021-2024 Brunner records.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Appendix C was permanently stricken and her rural-reciprocity fieldwork is fully protected",
                        "Article IV cleared Konrad cleanly on Monday's Vermont board vote",
                        "Bern's Federal Science Foundation issued a 48-hour freeze on Basel and subpoenaed Brunner's 2024 raw logs carrying Konrad's own co-signature as lead methods analyst",
                    ],
                    "falsely_believes": [
                        "Konrad may have helped design the very covert conditioning protocols he later claimed to resign over",
                    ],
                    "hides": [
                        "The sharp hurt beneath her clinical composure at hearing Konrad's 2024 lab role from Martin Lindqvist instead of from him",
                    ],
                    "must_not_know": [
                        "What exact anti-coercion safeguard or raw experimental flaw Konrad buried inside the 2024 Zurich lab logs before signing page one",
                    ],
                    "nested_tom": [
                        "Miriam believes Lindqvist thinks this 2024 reveal will shatter her alliance with Konrad before tomorrow morning",
                    ],
                },
                "npc_helene_keller": {
                    "knows": [
                        "Bern issued a 48-hour freeze on Basel's international endowment disbursements under Receipt #CH-8841",
                        "Basel's board treasurer is calling her phone live right now to impose a formal legal hold",
                        "Bern subpoenaed Brunner's 2024 raw lab logs co-signed by Konrad",
                    ],
                    "falsely_believes": [
                        "Her board treasurer will force her to sever ties with Konrad immediately to unfreeze Basel's accounts",
                    ],
                    "hides": [
                        "Her chilling realization that she never inspected page one of Brunner's raw 2024 methods binder herself",
                    ],
                    "must_not_know": [
                        "Whether Dr. Brunner left a private methodological addendum explaining Konrad's exact 2024 role",
                    ],
                    "nested_tom": [
                        "Keller believes Lindqvist thinks Basel's treasurer will crush her within twenty-four hours",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "He lost Appendix C and Article IV on Alder Ridge's local Vermont vote",
                        "Bern logged Receipt #CH-8841, freezing Basel for 48 hours and subpoenaing Brunner's 2024 raw logs co-signed by Konrad",
                        "Miriam just confronted Konrad openly across the table over the undisclosed 2024 signature",
                    ],
                    "falsely_believes": [
                        "Konrad's 2024 raw-log signature will permanently discredit him in front of both Miriam and Bern's auditors",
                    ],
                    "hides": [
                        "That page seventeen of those same 2024 raw logs also carries Martin's own commercial-pilot modification memo if anyone knows where to look",
                    ],
                    "must_not_know": [
                        "Whether Konrad kept a personal cryptographically dated copy of Brunner's full 2024 lab notebook before resigning",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Miriam thinks Konrad lied to her from Thursday night onward",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "His board unanimously struck Appendix C and denied Lindqvist's Article IV motion",
                        "Bern's Federal Science Foundation just opened a 48-hour evidentiary freeze naming both Basel and Konrad's 2024 raw-log signature",
                    ],
                    "falsely_believes": [
                        "Alder Ridge's jurisdiction ends at the Vermont border unless Bern formally contacts university counsel",
                    ],
                    "hides": [
                        "His grim admiration for how cleanly the fellows won today's vote shadowed by sudden concern for Konrad's 2024 past",
                    ],
                    "must_not_know": [
                        "What actually sits inside Brunner's 2024 raw laboratory logs in Zurich",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks Monday's vote just invited Swiss federal auditors onto campus",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Appendix C is permanently gone and Konrad survived Article IV",
                        "Bern just froze Basel's international disbursements for 48 hours and subpoenaed Brunner's 2024 raw logs co-signed by Konrad",
                    ],
                    "falsely_believes": [
                        "Konrad hid his 2024 methods-analyst role purely out of self-protection",
                    ],
                    "hides": [
                        "Her immediate economist instinct to trace how Bern's 48-hour freeze legally intersects with Zurich's own compliance filings",
                    ],
                    "must_not_know": [
                        "That Lindqvist's own modification memo sits on page seventeen of the subpoenaed 2024 logs",
                    ],
                    "nested_tom": [
                        "Nora believes Miriam thinks Konrad withheld one secret too many",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "His Article IV brief succeeded unanimously",
                        "Bern issued a 48-hour freeze on Basel and subpoenaed Brunner's 2024 raw lab logs carrying Konrad's co-signature",
                    ],
                    "falsely_believes": [
                        "Alder Ridge cannot protect Konrad if Bern opens an international misconduct review",
                    ],
                    "hides": [
                        "His fierce protective spike watching Miriam stare across the oak table at Konrad",
                    ],
                    "must_not_know": [
                        "What Konrad actually wrote inside Brunner's 2024 methods logbook",
                    ],
                    "nested_tom": [
                        "Tobias believes Konrad thinks today's Vermont win would buy him breathing room",
                    ],
                },
            },
            "cause_and_effect": "Prof. Gert records a unanimous trustee victory striking Appendix C and clearing Konrad under Article IV -> Because of that, Martin Lindqvist springs his Bern counter-stroke (freezing Basel's endowment for 48 hours, hitting Exception #1 on trg_basel_glass_ledger) and exposes Konrad's undisclosed 2024 co-signature on Brunner's raw conditioning logs directly in front of Miriam.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martin_lindqvist",
                    "obvious_cliche_reaction": "Storms out swearing revenge after losing the board vote.",
                    "original_chosen_reaction": "Congratulates Gert and the fellows genuinely on their 'textbook Vermont triumph', snaps his aluminum latches shut, and casually cites Receipt #CH-8841 and Konrad's fountain-pen signature on page one of the 2024 logs.",
                    "new_light_reframe": "Elevates the entire campaign from a Vermont campus thriller to a transatlantic high-stakes institutional reckoning.",
                    "voice_fingerprint_check": "Velvet-blade Swiss bureaucracy ('statutory duty', 'Receipt number CH-8841', 'Forty-eight hours starts now').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Screams that Konrad betrayed her and bolts from the chamber.",
                    "original_chosen_reaction": "Turns slowly in her oak chair without raising her voice and locks an unblinking forensic gaze straight onto Konrad demanding the unvarnished truth about page one.",
                    "new_light_reframe": "Preserves her adult sovereignty and sets up an electrifying opening reckoning for Chunk 4.",
                    "voice_fingerprint_check": "Razor anthropologist stillness ('Wait a second, Konrad. Look at me', 'with forty-eight hours left on the clock').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Every last defense stripped clean under Miriam's unblinking eyes as the true scope of his 2024 Zurich past collides with the life he chose on this ridge.",
                    "whole_life_pressure": "The forty-eight-hour Bern audit window opens at 09:00 CET tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Bright snow-glare gleaming on the brass speakerphone; BASEL BOARD TREASURER flashing on Keller's vibrating phone; Miriam's sharp steady eyes locked onto his.",
                        "hearing": "The low hum of the live speakerphone; phone glass buzzing hard against polished oak; Miriam's quiet lethal question.",
                        "touch_and_kinesthetics": "Cold edge of the oak table under his fingers.",
                        "smell": "Polished oak and crisp morning winter air.",
                        "taste": "Sharp metallic stillness.",
                    },
                    "triggered_memories": ["Standing over Dr. Brunner's 2024 raw conditioning logs in Zurich realizing the protocol actually worked too well—and writing the exact ethical kill-switch before signing page one."],
                    "emotions": {"surface_emotion": "braced unblinking gravity", "hidden_underlying_emotion": "fierce urgency to tell Miriam the complete 2024 truth without a single evasion"},
                    "needs": ["Answer Miriam cleanly right now", "Keep Basel's treasurer from collapsing Keller's side before Bern opens the 2024 vault"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop surges to full intensity, colliding raw with the vulnerability she gave Konrad across two unarmored nights.",
                    "whole_life_pressure": "Her Stowe fieldwork is finally legally free, yet the man beside her suddenly carries an undisclosed 2024 signature.",
                    "sensory_perceptions": {
                        "sight": "Konrad's unblinking face across a foot of snow-lit oak; Keller's phone flashing BASEL BOARD TREASURER.",
                        "hearing": "Lindqvist's departing calm voice hanging in the chamber air.",
                        "touch_and_kinesthetics": "Fingers pressed flat and steady onto her closed leather journal.",
                        "smell": "Cold bright morning light and oak wax.",
                        "taste": "Sharp bitter clarity.",
                    },
                    "triggered_memories": ["Asking Konrad on the foggy slate balcony whether he had laid every single card from Zurich onto the table."],
                    "emotions": {"surface_emotion": "razor forensic stillness", "hidden_underlying_emotion": "stinging hurt mixed with fierce refusal to jump to Lindqvist's version before Konrad speaks"},
                    "needs": ["Hear exactly what Konrad built and signed in 2024", "Decide whether his refusal in February was repentance or cover-up"],
                    "intentions": "Hold Konrad's gaze without blinking until he tells her the whole 2024 truth.",
                    "internal_monologue": "Lead methods analyst on Dr. Brunner's 2024 raw conditioning logs. He told me he resigned over a commercial contract; he never told me his own ink was on page one of the raw trial. Do not spin this, Konrad. Look at me and tell me what you actually signed.",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Exception #1 on The Glass Ledger Reframing hits head-on as Basel's board treasurer demands an immediate legal hold.",
                    "whole_life_pressure": "A 48-hour freeze threatens three unrelated Basel medical fellowships.",
                    "sensory_perceptions": {
                        "sight": "BASEL BOARD TREASURER flashing stark across her vibrating phone.",
                        "hearing": "Buzz of glass on oak; Miriam confronting Konrad across the table.",
                        "touch_and_kinesthetics": "Cold cashmere cuff resting over a tense wrist.",
                        "smell": "Old cedar and snow-chilled glass.",
                        "taste": "Dry ice.",
                    },
                    "triggered_memories": ["Her board treasurer warning her last year that one Bern audit freeze would cost her the directorship."],
                    "emotions": {"surface_emotion": "pale patrician shock", "hidden_underlying_emotion": "cold furious clarity that Martin engineered a trap for both her and Konrad"},
                    "needs": ["Take her treasurer's call immediately", "Find out what actually sits on page one of Brunner's 2024 raw logs before Bern opens them"],
                    "intentions": "Answer her board treasurer in the hallway and demand the complete truth from Konrad within ten minutes.",
                    "internal_monologue": "A forty-eight-hour freeze from Bern, and Konrad's own signature on the raw 2024 binder. Martin played all of us into putting 2021 on the record. If I do not hear what is inside those raw logs in ten minutes, Basel's treasurer will bury us both.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Cool clinical mastery—losing Vermont was a cheap pawn sacrifice for freezing Basel and cracking Miriam's trust in Konrad.",
                    "whole_life_pressure": "Flight back to Zurich departs Boston Logan at 6:40 PM tonight.",
                    "sensory_perceptions": {
                        "sight": "Miriam locking razor eyes onto Konrad; Helene staring down at BASEL BOARD TREASURER flashing on her phone.",
                        "hearing": "Dead silence across the sunlit oak chamber.",
                        "touch_and_kinesthetics": "Brushed-aluminum briefcase handle crisp and light beneath his fingers.",
                        "smell": "Polished oak and clean snow light.",
                        "taste": "Dry satisfied calm.",
                    },
                    "triggered_memories": ["Konrad telling him in February that transparent consent would always outlast covert leverage."],
                    "emotions": {"surface_emotion": "effortless gracious poise", "hidden_underlying_emotion": "quiet cold pleasure watching transparency turn sharp in their hands"},
                    "needs": ["Walk cleanly out of the chamber while the shockwave works", "Prepare Zurich's presentation for Bern's 09:00 CET inquiry"],
                    "intentions": "Bow politely to Prof. Gert, exit toward his rental car, and let forty-eight hours do the rest.",
                    "internal_monologue": "Look at Miriam's face. Look at Helene's phone. They wanted an open record, so I gave them Bern. Forty-eight hours, Konrad—let us see how much room stays warm when the 2024 binder opens.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "The Mirror of 2019 retires with complete procedural honor—he did his duty cleanly, yet a brand-new international storm just landed on his blotter.",
                    "whole_life_pressure": "University counsel Walter Penn is still live on the brass speakerphone clearing his throat.",
                    "sensory_perceptions": {
                        "sight": "Seven frozen faces around his oak table; Miriam confronting Konrad directly.",
                        "hearing": "Walter Penn asking sharply over the speakerphone what Receipt #CH-8841 entails.",
                        "touch_and_kinesthetics": "Wooden pencil resting squarely across his signed formal minutes.",
                        "smell": "Old oak and crisp winter sun.",
                        "taste": "Dry chalky disbelief.",
                    },
                    "triggered_memories": ["Thinking he had seen every kind of academic fight in nineteen years—until today."],
                    "emotions": {"surface_emotion": "granite institutional stillness", "hidden_underlying_emotion": "sober concern for both Miriam and Konrad as Bern enters the frame"},
                    "needs": ["Close the trustee call cleanly with Walter Penn", "Give Konrad and Miriam space to speak before the storm widens"],
                    "intentions": "Adjourn the formal trustee voice bridge and watch closely how Konrad answers Miriam.",
                    "internal_monologue": "Appendix C is dead and Article Four held cleanly, and before the ink dries Martin Lindqvist drags a Swiss federal audit onto my blotter. Answer her straight, Mr. Lindner.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s28},
        "player_handoff": {
            "active_dilemma": "You won the unanimous Vermont board vote—striking Appendix C permanently and clearing Article IV—only for Martin Lindqvist to trigger a 48-hour Bern endowment freeze on Basel (triggering Exception #1 on Keller's Glass Ledger) and expose your undisclosed 2024 fountain-pen co-signature on Dr. Brunner's raw conditioning logs directly in front of Miriam.",
            "prompt": "With Miriam locking an unblinking gaze on you across the snow-lit oak table and Basel's board treasurer ringing Keller's phone, what do you reveal about what you actually signed in 2024?",
        },
    }
    beats.append((p28, b28))

    return beats


def main() -> None:
    ws_path = OUT_DIR / "world_state.json"
    needs_chunk_2 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 16:
            needs_chunk_2 = False
    if needs_chunk_2:
        print("=== Rebuilding Chunk 2 checkpoint idempotently (beat_count != 16) ===")
        import build_chunk_02
        build_chunk_02.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 16, f"Expected Chunk 2 checkpoint beat_count == 16, got {engine.beat_count}"

    beats = build_beats_17_to_20() + build_beats_21_to_24() + build_beats_25_to_28()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 3, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 3 (Beats 17-28): {engine.title} ===")
    chunk3_visible_words = 0
    chunk3_dialogue_ratios: list[float] = []
    chunk3_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=17):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        print(
            f"Beat {offset:02d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:28s} | "
            f"words={clean_words:3d} | dial={d_ratio:.2f} | sc={sc_count} | "
            f"errors={len(v.errors)} | warnings={len(v.warnings)}"
        )
        if v.errors:
            print("  ERRORS:", v.errors)
        if v.warnings:
            print("  WARNINGS:", v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} had validation warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, f"Beat {offset} clean_words={clean_words} outside target [350, 500]"
        assert d_ratio >= 0.72, f"Beat {offset} dialogue_ratio={d_ratio} below 0.72"

        engine.apply_beat(player_input, beat_json)
        chunk3_visible_words += clean_words
        chunk3_dialogue_ratios.append(d_ratio)
        chunk3_sc_total += sc_count

    assert engine.beat_count == 28, f"Expected 28 cumulative beats, got {engine.beat_count}"

    # Append crisp ~120-word factual chronicle entry for Chunk 3 (Beats 17-28)
    engine.arc_summaries.append({
        "chunk_index": 3,
        "beat_range": "17-28",
        "time_span": (
            "2026-10-17T11:15:00Z -> 2026-10-19T09:15:00Z (46h 00m, including +10h 05m Sat-Sun "
            "and +12h 30m Sun-Mon strategic overnight skips)"
        ),
        "summary": (
            "In the closed 1:00 PM parlor, Dr. Helene Keller reveals Basel co-funded Dr. Brunner with Martin "
            "Lindqvist through 2024 and offers Konrad and Miriam a three-year Basel chair to drop Appendix C, "
            "threatening Konrad's resignation appendix. Konrad refuses and binds Keller's pride to an open merits "
            "test (trg_basel_glass_ledger) as Lindqvist flies to Vermont. University counsel's seal triggers the "
            "exception on Tobias's bind, yet Tobias freely invokes chair exhibits while Econometrica's lure "
            "reignites Nora's pride. After a warm unarmored Saturday night, Konrad anchors Nora's econometric "
            "rigor (trg_clean_denominator_oath), exposing Lindqvist's Swiss copyright hold. Sunday noon Keller "
            "enters Brunner's 2025 release affidavit, prompting Lindqvist's Article IV conflict motion. Nora "
            "refuses Lindqvist at real cost; Monday's board strikes Appendix C and clears Konrad, but Lindqvist "
            "triggers a 48-hour Bern freeze on Basel and exposes Konrad's 2024 raw-log co-signature before Miriam."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=4,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_04_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_3_beats": 12,
        "chunk_3_visible_words": chunk3_visible_words,
        "chunk_3_avg_dialogue_ratio": round(sum(chunk3_dialogue_ratios) / len(chunk3_dialogue_ratios), 3),
        "chunk_3_inline_state_changes": chunk3_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "qa_items_count": qa_info["total_qa_items"],
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk3_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_03.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(OUT_DIR / "FULL_SCREENPLAY.fountain"),
            "benchmark_qa": str(OUT_DIR / "benchmark_qa.jsonl"),
            "chunk_04_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 3 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
