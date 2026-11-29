"""Build, validate, fold, and export Chunk 8 - Season 2 Act II: The Dual Subpoena & The December First Collision
(Beats 81-96) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 7 checkpoint (beat_count == 80), rebuilding Chunk 7 first
if world_state.json is absent or not at beat 80.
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


def build_beats_81_to_84() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 81-84 (Episode 1: The Vise & The Counter-Brief)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 81: Thu Nov 19, 2026 - 12:45 PM | Boston DPU Granite Corridor | "The Subpoena Rail"
    # Distant Callback #1 (Season 1 Beat 39 & Beat 46): Bern censure & permanent waiver.
    # =========================================================================
    p81 = (
        "Advancing thirty minutes to 12:45 PM inside the sunlit granite corridor outside the Massachusetts Department "
        "of Public Utilities hearing room, I fold my freshly served administrative witness subpoena neatly beside my "
        "October twenty-first Bern censure order without asking Tobias to move to quash it on technicalities, and dial "
        "Miriam in Vermont first before Boston trade reporters hit the wire. Standing by the tall winter glass with "
        "Nora and Tobias as Rachel Solis and Cambridge attorney Sarah Alvarez step out past the oak doors holding "
        "stamped clerk receipts, I tell Miriam plainly that Claire Hargrove withdrew fast-track certification, "
        "suspended David Chen, opened a fourteen-day audit running straight past December first, and subpoenaed my "
        "sworn testimony on Zurich's 2024 pages one through six."
    )
    s81 = "\n".join([
        "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - AFTERNOON",
        "",
        "Cold sun hits granite. Miriam's steady voice carries off speaker as Sarah Alvarez and Rachel Solis join them. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_dpu_corridor",
            magnitude=25,
            changes={
                "lighting": "crisp_post_noon_winter_sun_across_granite_tiles",
                "atmosphere": "brisk_legal_triage_immediately_after_dual_subpoena_launch",
            },
            cause="Konrad briefs Miriam by phone while Sarah Alvarez and Rachel Solis join the corridor huddle",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "razor_luminous_morning_clarity -> fierce_clear_eyed_vigilance",
                "knowledge_gained": "hargrove_served_konrad_massachusetts_dpu_subpoena_and_bern_subpoenaed_meridian_boston_servers",
            },
            cause="Miriam learns directly from Konrad about the dual subpoena before Boston press breaks",
        ),
        "",
        "MIRIAM (OVER SPEAKER)",
        "Good, thank you for calling me before the Boston utility blogs wake up, Konrad. Do not ask Tobias to dodge that subpoena, and listen carefully to why Claire Hargrove wrote your name on it. She is too disciplined to waste an administrative writ on spite. She wants two things at once: first, to put your autumn 2024 pages one through six under Massachusetts oath so reporters see you helped build Zurich's baseline before you ever condemned Martin Lindqvist; second, to see if Lindqvist's Swiss lawyers scream that testifying in Boston violates your October 2028 Bern censure.",
        "I have my four o'clock Stowe colloquium at Alder Ridge in three hours, and Prof. Gert already brought Ruth's walnut bread to the faculty parlor to sit in the front row. Do not rush back tonight if you need Cambridge counsel first. Hold your Beat Forty-Six rule cleanly: tell the whole unedited truth on the record and refuse every dime.",
        "",
        "Sarah Alvarez extends a crisp hand toward Konrad while Rachel checks a tense phone message. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sarah_alvarez",
            magnitude=50,
            changes={
                "location": "boston_dpu_corridor",
                "age": 44,
                "role": "cambridge_chapter_149_whistleblower_counsel",
                "emotional": "crisp_unflappable_trial_command",
                "knowledge_gained": "konrad_served_dpu_witness_subpoena_under_active_swiss_censure_constraints",
            },
            cause="Cambridge whistleblower counsel Sarah Alvarez enters the active evidentiary huddle beside Rachel Solis",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "location": "boston_dpu_corridor",
                "emotional": "calm_unflinching_public_resolve -> taut_weary_defiance",
                "knowledge_gained": "meridian_outside_hr_counsel_issued_strict_audit_availability_and_non_disparagement_letter",
            },
            cause="Meridian's outside HR lawyers send Rachel a pointed non-disparagement and keycard restriction notice minutes after the hearing",
        ),
        "",
        "SARAH ALVAREZ",
        "Sarah Alvarez, Mr. Lindner. Your partner up in Vermont just saved us twenty minutes of legal diagnosis. My office in Harvard Square is open at four-thirty, and I already invited public-utility litigator Daniel Kowalski to check your Massachusetts witness boundaries against Bern's compliance order before Lindqvist's Zurich counsel files a single protest.",
        "Meanwhile, Meridian's outside employment counsel just emailed Dr. Solis a wonderfully polite ice pick: paid administrative leave extended indefinitely, building badge frozen, and a stiff reminder of her post-employment non-disparagement clause if she speaks to trade journalists outside the hearing chamber.",
        "",
        "Rachel slips her phone into her wool coat pocket with brisk composure.",
        "",
        "RACHEL SOLIS",
        "Two analysts from my old Back Bay modeling desk already muted me in our alumni chat, Ms. Lindholm. Nobody gets fired on day one under Chapter One-Forty-Nine; they just let the room go quiet around your chair and remind you how much a Somerville mortgage costs in December. Still, my SHA-256 checksum is locked in the DPU safe, and nobody can smooth it now.",
        "",
        "TOBIAS",
        "Then we take four-thirty in Cambridge, Ms. Alvarez, and dial Dr. Helene Keller's Swiss compliance office on speaker before five. I catch the early train to Burlington tomorrow afternoon for my appellate clerkship interview, so let us lock Konrad's unpaid-witness shield down in ink before dinner.",
    ])

    b81 = {
        "turn_metadata": {
            "beat_id": 81,
            "scene_title": "The Subpoena Rail",
            "location_id": "loc_boston_dpu_corridor",
            "in_world_timestamp": "2026-11-19T12:45:00Z",
            "in_world_day_label": "Thursday, Nov 19, 2026, 12:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "30 minutes",
            "calendar_check": "Advances monotonically +30m from Beat 80 (2026-11-19T12:15:00Z) to Thursday, Nov 19, 2026 at 12:45 PM UTC.",
            "why_cut_here": "Cuts right after Miriam diagnoses Hargrove's two-pronged subpoena vise, Sarah Alvarez sets the 4:30 PM Cambridge legal conference, and Rachel discloses Meridian HR's immediate chilling notice.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad, Tobias, and Sarah Alvarez want a clean lawful path for Konrad to answer Massachusetts's subpoena without breaching Bern's censure; Meridian HR wants Rachel socially and financially chilled within statutory limits.",
                    "what_if_they_fail": "Swiss counsel turns Konrad's Boston testimony into a censure violation while corporate isolation breaks Rachel's stamina before December 1.",
                    "why_now": "Thirty minutes post-gavel, before Boston trade press publishes the docket and before Basel closes for the evening.",
                },
                "value_charge_flip": "post_hearing_adrenaline: sharp_relief -> cold_legal_and_social_vise",
                "active_opposition_and_clock": "4:30 PM Cambridge compliance call with Basel; Day 1 of the 14-day DPU audit; 8 days left on Suffolk's protective order; 12 days until Bern's December 1 seal lifts.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Answering Claire Hargrove's subpoena honestly exposes Konrad to both American press scrutiny of 2024 Pages 1-6 and a Swiss censure trap, while statutory whistleblower protection cannot shield Rachel from quiet professional ostracism.",
            "pressure_and_dilemma": "Quashing the subpoena looks evasive and leaves Beacon Grid's lineage contested; testifying carelessly risks extending Konrad's Swiss censure past October 2028.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked by Exception #1 (Bern's 14-day grand-jury seal) until December 1, while Meier's Boston server subpoena is now live in Back Bay.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Paused by Exception #2 (Judge Callahan's 10-day Suffolk protective order) through Friday, Nov 27.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active across the 14-day Public Evidentiary Audit; Hargrove's subpoena on Konrad is her active prosecutorial counter-move honoring Hard Invariant #1.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active with checksum locked on DPU docket; Meridian's HR non-disparagement letter tests Rachel's family-risk endurance without tripping Exception #2 termination.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Claire Hargrove withdrew fast-track renewal, suspended David Chen, launched a 14-day DPU audit, and served Konrad a witness subpoena",
                        "Bern's grand jury subpoenaed Meridian's Boston servers",
                    ],
                    "falsely_believes": [
                        "Her Alder Ridge 4:00 PM Stowe colloquium will keep her fieldwork comfortably removed from Boston's courtroom crossfire next week",
                    ],
                    "hides": [
                        "Sharp protective grit hoping Konrad keeps his Bern compliance boundaries watertight this afternoon",
                    ],
                    "must_not_know": [
                        "That David Chen's New Haven allies will soon pull her Beat 1-2 Alder Ridge journal entries from AARC's archive to attack her benchmark",
                    ],
                    "nested_tom": [
                        "Miriam believes Claire Hargrove expects Konrad either to flinch from 2024 Pages 1-6 or trip over his Swiss censure rules",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "Meridian's outside HR counsel extended her paid leave, froze her badge, and cited her post-employment non-disparagement clause",
                        "Former Back Bay colleagues are already distancing themselves online",
                    ],
                    "falsely_believes": [
                        "Her Q4 earned bonus vest is safe under Massachusetts Chapter 149 non-retaliation law",
                    ],
                    "hides": [
                        "A cold pinch of anxiety calculating December mortgage and mother's pharmacy bills if Meridian drags administrative review past January",
                    ],
                    "must_not_know": [
                        "That David Chen's defense memo tomorrow will attempt to portray her checksum as a junior analyst misreading a winter weather spline",
                    ],
                    "nested_tom": [
                        "Rachel believes Sarah Alvarez is the only wall standing between her family budget and corporate attrition",
                    ],
                },
                "npc_sarah_alvarez": {
                    "knows": [
                        "Konrad holds a live Massachusetts witness subpoena while bound by a two-year Swiss federal censure",
                        "Meridian's HR letter is carefully drafted to chill Rachel without formally violating Chapter 149",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist's Zurich lawyers will wait until next week to protest Konrad's Massachusetts subpoena",
                    ],
                    "hides": [
                        "Respect for Konrad refusing to seek a cheap procedural quash",
                    ],
                    "must_not_know": [
                        "That Lindqvist's Swiss counsel is already drafting an emergency Bern censure complaint this very afternoon",
                    ],
                    "nested_tom": [
                        "Alvarez believes Claire Hargrove did not personally draft HR's petty non-disparagement warning",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove served Konrad a Massachusetts witness subpoena and Rachel entered her checksum in Beat 80 -> Because of that, Konrad briefs Miriam first, Meridian HR sends Rachel a chilling non-disparagement notice, and Sarah Alvarez convenes a 4:30 PM Cambridge legal strategy session with Basel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Begs Konrad frantically to come home immediately and fight the subpoena.",
                    "original_chosen_reaction": "Diagnoses Hargrove's two-pronged legal trap in thirty seconds, tells Konrad not to dodge the oath, and invokes Beat 46's unedited-truth rule while keeping her own 4:00 PM Stowe colloquium.",
                    "new_light_reframe": "Shows Miriam's grounded intellectual equality and complete freedom from passive worry.",
                    "voice_fingerprint_check": "Sharp analytical affection ('waste an administrative writ on spite', 'Ruth's walnut bread', 'Beat Forty-Six rule cleanly').",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Breaks down crying about losing her friends at work.",
                    "original_chosen_reaction": "Describes corporate ostracism with dry realism ('let the room go quiet around your chair') while taking cold comfort in her locked SHA-256 checksum.",
                    "new_light_reframe": "Grounds whistleblowing in adult financial reality rather than melodrama.",
                    "voice_fingerprint_check": "Dry working-class quantitative poise ('muted me in our alumni chat', 'Somerville mortgage costs in December').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast refusal to duck lawful accountability; recognizing Beat 46's hard-won candor as his cleanest shield.",
                    "whole_life_pressure": "Folded Massachusetts subpoena pressing against his coat lining beside his Bern censure sheet.",
                    "sensory_perceptions": {
                        "sight": "Bright winter light across granite; Rachel's composed stillness beside Sarah Alvarez's briefcase.",
                        "hearing": "Miriam's clear Vermont voice over speakerphone; distant footsteps of reporters leaving the chamber.",
                        "touch_and_kinesthetics": "Cold phone casing warm in his palm.",
                        "smell": "Wet winter wool and courthouse floor wax.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 46 in the Alder Ridge faculty parlor signing away his campus appeal so Miriam's record stayed spotless."],
                    "emotions": {"surface_emotion": "composed unhurried steadiness", "hidden_underlying_emotion": "quiet gratitude hearing Miriam read the board as sharply as he does"},
                    "needs": ["Verify Swiss compliance boundaries at Sarah Alvarez's office at 4:30 PM", "Keep every witness step strictly unpaid and uncompensated"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sarah_alvarez",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned employment-litigator skepticism of corporate 'administrative review' phrasing.",
                    "whole_life_pressure": "Her son's youth hockey ride at 6:30 PM in Arlington means she wants the Cambridge briefing crisp and done by six.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm folded subpoena; Rachel's stiff shoulders beneath her wool coat.",
                        "hearing": "Miriam diagnosing a Swiss censure trap over speakerphone.",
                        "touch_and_kinesthetics": "Firm leather strap of her litigation satchel on her shoulder.",
                        "smell": "Paper toner and cold Boston rain drying on granite.",
                        "taste": "Faint peppermint.",
                    },
                    "triggered_memories": ["A 2022 hospital billing whistleblower case where HR froze bonuses three days after the statutory notice."],
                    "emotions": {"surface_emotion": "brisk pragmatic command", "hidden_underlying_emotion": "genuine respect for Rachel holding her nerve without theatricality"},
                    "needs": ["Coordinate Konrad's unpaid-witness boundaries with Basel and Daniel Kowalski at 4:30 PM", "Document every Meridian HR communication for potential retaliation damages"],
                    "intentions": "Lead the group out to the Red Line toward Harvard Square ahead of the 4:30 PM Basel wire.",
                    "internal_monologue": "Meridian's outside labor firm knows Chapter 149 word for word, so they will not swing a hammer. They will turn down the heat until December wears Rachel out. Not on my watch.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_residual_craft_conscience keeping her spine straight despite acute financial pressure.",
                    "whole_life_pressure": "Her mother's Somerville heating bill arrived Monday morning and needs to be paid before December 5.",
                    "sensory_perceptions": {
                        "sight": "Two gray muted-channel icons still fresh in her mind from her phone screen.",
                        "hearing": "Tobias arranging the 4:30 PM Basel compliance call.",
                        "touch_and_kinesthetics": "Cold metal keycard still sitting useless inside her coat pocket.",
                        "smell": "Granite dust and wool.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Paying off her first graduate-school loan while promising her mother she would never cut corners to climb a corporate ladder."],
                    "emotions": {"surface_emotion": "dry unbowed steadiness", "hidden_underlying_emotion": "sharp sting from old modeling peers muting her without even asking for the math"},
                    "needs": ["Keep her family's legal indemnity intact", "Prepare cleanly for December 1 checksum reconciliation"],
                    "intentions": "Walk to Harvard Square with Sarah Alvarez and listen closely to Basel's 4:30 PM call.",
                    "internal_monologue": "Nobody yells at a whistleblower in Boston. They just mute your alumni thread and remind you of your mortgage. Fine. The hash does not care who sits at my lunch table.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh appellate discipline balancing loyalty to Konrad against his upcoming Friday clerkship interview.",
                    "whole_life_pressure": "Needs to catch the 12:15 PM train north tomorrow so he arrives rested for Burlington's appellate panel.",
                    "sensory_perceptions": {
                        "sight": "Sarah Alvarez's brisk courtroom bearing; Nora scanning her Elm City timeline.",
                        "hearing": "Miriam mentioning Prof. Gert bringing Ruth's walnut bread to her colloquium.",
                        "touch_and_kinesthetics": "Warm brass clasp of his briefcase.",
                        "smell": "Winter air rushing in from the lobby doors.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 42 when Walter Penn used a Vermont Bar referral to isolate Konrad; determined never to let a jurisdictional seam surprise them again."],
                    "emotions": {"surface_emotion": "crisp focused teamwork", "hidden_underlying_emotion": "deep relief handing Massachusetts utility litigation cleanly to licensed local counsel"},
                    "needs": ["Lock Konrad's Swiss-American witness protocol at 4:30 PM", "Hand off DPU procedural filings cleanly to Daniel Kowalski before heading to Burlington"],
                    "intentions": "Confirm Dr. Keller's 4:30 PM Basel compliance wire on his encrypted phone as they head for Cambridge.",
                    "internal_monologue": "Massachusetts local counsel, a clean Swiss compliance check, and then I nail my Burlington interview tomorrow afternoon. No improvised lawyering this season.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Electrified econometric focus slightly blinding her to how heavy Rachel's financial exposure feels.",
                    "whole_life_pressure": "Has not heard a single word from New Haven's Graduate Placement Office since Tuesday's Belmont refusal.",
                    "sensory_perceptions": {
                        "sight": "Rachel's muted phone slipping away; Konrad holding his subpoena calm and flat.",
                        "hearing": "Miriam's cool strategic clarity over speaker.",
                        "touch_and_kinesthetics": "Cold strap of her heavy FOIA satchel digging into her left shoulder.",
                        "smell": "Cold air and damp wool.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Watching senior fellows treat tenure fights like chess until the funding check actually stopped arriving."],
                    "emotions": {"surface_emotion": "sharp restless energy", "hidden_underlying_emotion": "quiet unease over New Haven's three-day silence on her dissertation docket"},
                    "needs": ["Map every public-domain metric before Suffolk's order expires next Friday", "Hear Basel's compliance ruling at 4:30 PM"],
                    "intentions": "Walk with the group to Harvard Square and map out the public DPU timeline.",
                    "internal_monologue": "Ten days left on Suffolk's order, twelve until Bern's seal lifts. And David Chen has not sent a single word through New Haven yet, which means he is building something nastier than an email.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Completely unconditioned clarity and deep pride in her empirical craft.",
                    "whole_life_pressure": "Three hours until her 4:00 PM Stowe colloquium at Alder Ridge; projector slides ready.",
                    "sensory_perceptions": {
                        "sight": "Her clean Stowe transparency graphs spread across the Route 12 pine table.",
                        "hearing": "Konrad's calm steady cadence over the Boston corridor line.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting against her palms.",
                        "smell": "Pine resin and plain dark coffee.",
                        "taste": "Clean roast.",
                    },
                    "triggered_memories": ["Beat 46's parlor choice; proud Konrad did not even hesitate before refusing a technical quash."],
                    "emotions": {"surface_emotion": "steady analytical warmth", "hidden_underlying_emotion": "fierce quiet longing to have him home beside the woodstove tomorrow night"},
                    "needs": ["Deliver a spotless 4:00 PM Stowe colloquium at Alder Ridge"],
                    "intentions": "Pack her field binder and drive up the hill to meet Prof. Gert before 4:00 PM.",
                    "internal_monologue": "Claire Hargrove wants Konrad to flinch on 2024 or trip over Bern. Neither is happening. Now let me give Alder Ridge seventy-nine percent in plain daylight.",
                    "offscreen_activity": "Miriam packs her Stowe colloquium slides cleanly and heads up to Alder Ridge to meet Prof. Gert ahead of her 4:00 PM public presentation.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause driving total institutional vigilance as she reads Bern's MLA server subpoena upstairs.",
                    "whole_life_pressure": "Meridian CFO Grant Halvorsen is demanding an emergency Back Bay board call at 2:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Dr. Lukas Meier's stamped Bern mutual-legal-assistance server demand spread across her glass conference desk.",
                        "hearing": "Low hum of Back Bay HVAC vents.",
                        "touch_and_kinesthetics": "Cold pen clicking once against legal pad margins.",
                        "smell": "Black tea and fresh toner.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Her first week leaving the Attorney General's office, believing Meridian's founders had verified every software license cleanly."],
                    "emotions": {"surface_emotion": "icy operational command", "hidden_underlying_emotion": "gnawing suspicion wondering why Bern's server demand reaches back to November 2025, five months before Chen's April commit"},
                    "needs": ["Audit Meridian's 2025 licensing ledger before her 2:00 PM board call with CFO Grant Halvorsen"],
                    "intentions": "Pull the 2025 procurement folders from Meridian's vault before Grant Halvorsen joins the board line.",
                    "internal_monologue": "Why is Bern asking for server logs starting November 2025 when David Chen did not touch the repo until April? Grant better have a clean invoice waiting for me at two o'clock.",
                    "offscreen_activity": "Claire Hargrove returns to Meridian's Back Bay headquarters, reads Bern's mutual-legal-assistance server subpoena in full, and notices its November 2025 date window predating David Chen's April commit.",
                },
            ],
        },
        "screenplay_beat": {"script": s81},
        "player_handoff": {
            "active_dilemma": "Miriam diagnosed Claire Hargrove's subpoena vise and Rachel just received Meridian HR's chilling non-disparagement notice; Sarah Alvarez has convened a 4:30 PM Cambridge session with utility counsel Daniel Kowalski and Basel's compliance line.",
            "prompt": "Arriving at Sarah Alvarez's Harvard Square office at 4:30 PM as Dr. Helene Keller calls from Basel on speaker, how do you lay down your exact unpaid-witness boundaries while keeping friction honest in the room?",
        },
    }
    beats.append((p81, b81))

    # =========================================================================
    # BEAT 82: Thu Nov 19, 2026 - 4:30 PM | Cambridge Law Office of Sarah Alvarez | "The Unpaid Oath"
    # Someone behaves badly (friction check): Rachel snaps sharply at Nora over financial privilege.
    # =========================================================================
    p82 = (
        "Advancing three hours and forty-five minutes to 4:30 PM inside Sarah Alvarez's brick Harvard Square law "
        "office as early dusk settles over Cambridge, I sit across the oak table beside Tobias, Nora, Rachel Solis, "
        "and Massachusetts utility counsel Daniel Kowalski with my Bern censure document open flat beside zero "
        "retainer agreements. Answering Dr. Helene Keller's encrypted Basel speakerphone line strictly on uncompensated "
        "informational terms, I ask plainly whether Martin Lindqvist's Zurich defense counsel has already tried to "
        "weaponize Claire Hargrove's Massachusetts subpoena before Bern's compliance board."
    )
    s82 = "\n".join([
        "INT. SARAH ALVAREZ'S CAMBRIDGE LAW OFFICE - DUSK",
        "",
        "Amber desk lamps warm brick walls. Daniel Kowalski reviews Konrad's subpoena as Dr. Helene Keller's voice fills the speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_alvarez_cambridge_office",
            magnitude=50,
            changes={
                "lighting": "warm_brass_desk_lamps_against_november_cambridge_dusk",
                "atmosphere": "taut_transatlantic_compliance_conference_with_raw_personal_friction",
                "access_security": "privileged_cambridge_whistleblower_counsel_suite",
            },
            cause="Sarah Alvarez hosts the compliance conference with Massachusetts utility counsel Daniel Kowalski and Basel on speaker",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_daniel_kowalski",
            magnitude=50,
            changes={
                "location": "alvarez_cambridge_office",
                "age": 51,
                "role": "massachusetts_public_utility_litigator",
                "emotional": "calm_methodical_regulatory_precision",
                "knowledge_gained": "reviewed_konrad_dpu_subpoena_and_swiss_unpaid_factual_witness_rules",
            },
            cause="Massachusetts public-utility litigator Daniel Kowalski joins to handle local DPU subpoena representation cleanly",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Good evening, everyone, and let me confirm straight away that Bern's grand-jury seal still locks my 2021 through 2024 export vault completely until December first. Not one sheet leaves Basel early. However, Martin Lindqvist's Zurich counsel filed an emergency censure-breach complaint at Bern's federal compliance office twenty minutes ago, claiming your Massachusetts DPU subpoena constitutes unauthorized American commercial advisory work.",
        "I just received Bern's written ruling ten minutes ago, Konrad. Under compulsory American administrative subpoena, you may testify under oath ONLY on four strict terms: zero witness fee, zero travel reimbursement from any party, zero commercial consulting opinions on Beacon Grid's pricing, and testimony restricted strictly to factual authorship of autumn 2024 pages one through six plus your public October twenty-first hash. Cross that line by one sentence, and Bern extends your two-year censure to a five-year European bar. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "alvarez_cambridge_office",
                "knowledge_gained": "bern_compliance_ruled_unpaid_factual_testimony_allowed_but_any_consulting_opinion_triggers_five_year_bar",
            },
            cause="Bern's compliance office sets razor-thin unpaid-witness guardrails after Lindqvist's Swiss lawyers protest the DPU subpoena",
        ),
        "",
        "Daniel Kowalski taps his fountain pen beside the subpoena's return date.",
        "",
        "DANIEL KOWALSKI",
        "Fair enough, Doctor, we can live cleanly inside those four rails. I will enter a formal limited-scope appearance tomorrow morning stipulating zero witness fee and objecting to any question from Claire Hargrove asking Mr. Lindner for commercial design advice. Meanwhile, notice what Dr. Meier's Boston server subpoena just did to Meridian: Back Bay now has twelve days to produce every server commit before December first.",
        "",
        "Nora leans forward over her notebook, energized and brisk.",
        "",
        "NORA",
        "Wait until you hear the symmetry, Dr. Solis! Your sealed SHA-256 checksum locks Q3 on the docket, Bern's server subpoena locks Back Bay's commit history, and in eight days Judge Callahan's Suffolk protective order expires so Elm City's forty columns blow the whole optimization model wide open. Honestly, this is the cleanest natural experiment in institutional economics I have ever seen!",
        "",
        "Rachel sets her cold paper cup down hard on the coaster, voice clipped and raw. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "emotional": "taut_weary_defiance -> sharp_unvarnished_resentment",
                "social_relational": "rebukes_nora_openly_for_treating_her_livelihood_like_an_academic_experiment",
            },
            cause="Rachel snaps at Nora's exhilarating 'natural experiment' framing while facing real mortgage and blacklist risk",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "emotional": "bright_razor_composure -> sober_stung_humility",
            },
            cause="Nora absorbs Rachel's blunt rebuke cleanly without hiding behind academic banter",
        ),
        "",
        "RACHEL SOLIS",
        "Stop calling my paycheck a natural experiment, Ms. Lindholm. You turned down a hundred-and-fifteen-thousand-dollar fellowship with a New Haven doctoral cushion waiting underneath you. My mother takes two prescription refills on the first of the month, Meridian's HR lawyers are sitting on my Q4 bonus vest, and if I get blackballed across Boston utilities, nobody hands me a seminar chair.",
        "",
        "Silence holds for three seconds. Nora closes her notebook flat, meeting Rachel's gaze steadily.",
        "",
        "NORA",
        "You are right, Dr. Solis. That was thoughtless and smug, and I owe you an apology without a single footnote. Tomorrow morning David Chen is going to hit back hard, and none of us are going to treat your family's margin like a chalkboard puzzle again.",
    ])

    b82 = {
        "turn_metadata": {
            "beat_id": 82,
            "scene_title": "The Unpaid Oath",
            "location_id": "loc_alvarez_cambridge_office",
            "in_world_timestamp": "2026-11-19T16:30:00Z",
            "in_world_day_label": "Thursday, Nov 19, 2026, 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h 45m from Beat 81 (2026-11-19T12:45:00Z) to Thursday, Nov 19, 2026 at 4:30 PM UTC.",
            "why_cut_here": "Cuts right after Bern's compliance office locks Konrad's razor-thin unpaid-witness guardrails (risking a 5-year bar if breached) and Rachel delivers an honest, stinging class-and-stakes check to Nora.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Daniel Kowalski need exact Swiss compliance clearance to testify lawfully; Rachel wants her allies to respect the real financial cost sitting on her kitchen table.",
                    "what_if_they_fail": "One misstep under Hargrove's cross-examination turns Konrad's 2-year censure into a 5-year European ban, while alliance tone-deafness fractures trust with Rachel.",
                    "why_now": "Lindqvist's Zurich lawyers already filed a censure complaint twenty minutes ago.",
                },
                "value_charge_flip": "coalition_euphoria: high_intellectual_momentum -> sober_cost_aware_discipline",
                "active_opposition_and_clock": "Lindqvist's Bern compliance complaint active; 5-year censure-extension tripwire; Daniel Kowalski entering limited appearance tomorrow morning.",
                "someone_behaves_badly": "Rachel snaps bluntly at Nora for calling her whistleblower livelihood a 'natural experiment', piercing Nora's academic exhilaration with real working-class financial stakes.",
            },
            "core_problem": "Bern's compliance ruling allows Konrad to obey Massachusetts's subpoena only across an ultra-narrow unpaid factual tightrope, while Nora's intellectual excitement clashes painfully with Rachel's real-world mortgage exposure.",
            "pressure_and_dilemma": "Konrad must answer Hargrove's sharpest questions under oath without offering a single sentence of commercial design advice; Nora must strip away scholarly detachment to stand beside Rachel as a real adult.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Exception #1 still locks Basel's export vault until December 1; Keller strictly honors Hard Invariant #1 (zero francs/affiliation) while relaying Bern's compliance ruling.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Exception #2 pauses Connecticut FOIA disclosure through Nov 27; Rachel's rebuke sharpens Nora's awareness that denominators belong to real households, not pure econometric sport.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Hargrove's subpoena now intersects with Lindqvist's Swiss censure tripwire, making cross-examination a high-wire legal trap.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Rachel's outburst proves Hard Invariant #1 (she acts from authentic personal integrity and real family-risk calculus, never as a docile chess piece).",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Lindqvist's Zurich counsel filed an emergency Bern censure complaint over Konrad's Massachusetts subpoena",
                        "Bern's compliance office authorized strictly unpaid factual testimony on 2024 Pages 1-6 under threat of a five-year European bar for any commercial consulting opinion",
                    ],
                    "falsely_believes": [
                        "David Chen's suspension ends his active threat to the Massachusetts evidentiary docket",
                    ],
                    "hides": [
                        "Cold fury watching Lindqvist's defense team try to silence a truthful witness through Swiss administrative tripwires",
                    ],
                    "must_not_know": [
                        "That David Chen is preparing a counter-memorandum tonight blaming Konrad's 2024 Pages 1-6 for k = 0.142",
                    ],
                    "nested_tom": [
                        "Keller believes Konrad has grown disciplined enough not to take Claire Hargrove's bait on commercial pricing",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "Bern's compliance office just tightened Konrad's witness boundaries to a razor edge",
                        "Nora apologized cleanly without defensiveness after her rebuke",
                    ],
                    "falsely_believes": [
                        "Her biggest threat tomorrow is Meridian HR rather than David Chen attacking her quantitative competence in public",
                    ],
                    "hides": [
                        "Quiet relief hearing Nora own the mistake straight instead of giving a patronizing lecture",
                    ],
                    "must_not_know": [
                        "That David Chen will call her a junior auditor misreading a winter spline tomorrow morning",
                    ],
                    "nested_tom": [
                        "Rachel believes Konrad genuinely respects what her Somerville mortgage weighs because he never treats her like a prop",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Her 'natural experiment' phrasing genuinely hurt Rachel under active financial duress",
                        "Konrad faces a five-year European bar if Hargrove lures him into consulting commentary",
                    ],
                    "falsely_believes": [
                        "Her own New Haven PhD graduation pipeline remains procedurally secure despite declining Belmont",
                    ],
                    "hides": [
                        "Genuine shame at slipping back into old seminar-table detachment for ten seconds",
                    ],
                    "must_not_know": [
                        "That David Chen's New Haven allies just placed a 'methodological replication hold' on her doctoral sign-off",
                    ],
                    "nested_tom": [
                        "Nora believes Rachel will judge her strictly by tomorrow's actions, not tonight's apology",
                    ],
                },
            },
            "cause_and_effect": "Lindqvist's Swiss lawyers protest Konrad's Massachusetts subpoena -> Because of that, Bern imposes strict unpaid factual guardrails under penalty of a five-year bar, Daniel Kowalski steps in as local counsel, and Rachel pierces Nora's academic euphoria with real working-class financial pressure.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Smiles bravely and thanks Nora for cheering her on.",
                    "original_chosen_reaction": "Sets her paper cup down hard and tells Nora bluntly to stop calling her mortgage and her mother's prescriptions a 'natural experiment'.",
                    "new_light_reframe": "Prevents polite-ethics theater and grounds the alliance in real adult class and risk asymmetry.",
                    "voice_fingerprint_check": "Unvarnished practical fire ('prescription refills on the first of the month', 'nobody hands me a seminar chair').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Gets defensive and argues that she also sacrificed a $115,000 chair.",
                    "original_chosen_reaction": "Closes her notebook flat and apologizes cleanly in two sentences with zero footnotes or excuses.",
                    "new_light_reframe": "Demonstrates real character growth since Season 1's prideful Nora.",
                    "voice_fingerprint_check": "Crisp unadorned accountability ('thoughtless and smug', 'without a single footnote').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear appreciation for Rachel's blunt honesty and Daniel Kowalski's crisp legal craftsmanship.",
                    "whole_life_pressure": "Five-year Swiss bar tripwire now sits directly beside his Massachusetts subpoena.",
                    "sensory_perceptions": {
                        "sight": "Warm brass desk light across brick; Nora closing her notebook flat before Rachel.",
                        "hearing": "Helene Keller laying down Bern's four compliance rails; Rachel's quiet firm snap.",
                        "touch_and_kinesthetics": "Cool oak table edge steady beneath his forearms.",
                        "smell": "Old law books, cider, and damp brick outside.",
                        "taste": "Crisp cold cider.",
                    },
                    "triggered_memories": ["Beat 34 in Alder Ridge's grad lounge when Nora first had to drop performative bravado."],
                    "emotions": {"surface_emotion": "grave attentive stillness", "hidden_underlying_emotion": "deep respect watching both women meet truth without flinching"},
                    "needs": ["Keep tomorrow's Back Bay encounter cleanly inside Bern's four rails", "Support Nora and Rachel against whatever David Chen files tomorrow"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Exhaustion and protective maternal duty snapping cleanly through polite academic framing.",
                    "whole_life_pressure": "Needs to pick up her mother's pharmacy refill on Highland Avenue before 7:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Nora's unguarded contrition across the oak table.",
                        "hearing": "The quiet three-second hush after she speaks.",
                        "touch_and_kinesthetics": "Warmth returning to her shoulders once the air clears.",
                        "smell": "Apple cider and paper.",
                        "taste": "Plain lukewarm tea.",
                    },
                    "triggered_memories": ["Working double statistics-tutoring shifts at Michigan while wealthier classmates joked about grading curves."],
                    "emotions": {"surface_emotion": "blunt unvarnished candor", "hidden_underlying_emotion": "relieved respect seeing Nora take the hit like a grown adult"},
                    "needs": ["Finish the compliance plan by six so she makes her Somerville pharmacy stop", "Ensure her Q4 bonus vest is tracked by Sarah Alvarez"],
                    "intentions": "Accept Nora's apology with a brief firm nod and move straight back to preparing for tomorrow's filings.",
                    "internal_monologue": "Good. She did not argue or cry or quote a paper. Now we actually know where each other stands.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Stung humility dissolving lingering graduate-school cleverness.",
                    "whole_life_pressure": "A silent phone sitting face-down in her coat pocket with zero messages from New Haven.",
                    "sensory_perceptions": {
                        "sight": "Rachel's cold paper cup resting square on the cork coaster.",
                        "hearing": "Her own phrase 'natural experiment' echoing embarrassingly in hindsight.",
                        "touch_and_kinesthetics": "Smooth cover of her closed notebook beneath her palms.",
                        "smell": "Law-office dust and warm cider.",
                        "taste": "Dry tongue.",
                    },
                    "triggered_memories": ["Beat 45 on the Alder Ridge portico owning her stairwell trap error without excuses."],
                    "emotions": {"surface_emotion": "sober clear accountability", "hidden_underlying_emotion": "fierce determination to protect Rachel's margin alongside the math"},
                    "needs": ["Earn Rachel's real trust through concrete work tomorrow", "Anticipate David Chen's morning counter-stroke"],
                    "intentions": "Stay quiet for the next five minutes and listen strictly to Daniel Kowalski's evidentiary roadmap.",
                    "internal_monologue": "She is right. Calling someone's mortgage a natural experiment is exactly the kind of Ivy detachment I swore I left behind in October.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-four years of Massachusetts DPU practice turning high drama into clean procedural guardrails.",
                    "whole_life_pressure": "Has an 8:00 AM rate-case motion in Worcester before driving back to Boston tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "Bern's four compliance conditions written neatly in blue ink on his yellow pad.",
                        "hearing": "Rachel and Nora clearing the air cleanly in ten seconds.",
                        "touch_and_kinesthetics": "Balanced fountain pen resting between his fingers.",
                        "smell": "Old oak and faint winter rain.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Representing a municipal power co-op in 2018 against an out-of-state energy broker."],
                    "emotions": {"surface_emotion": "steady dry competence", "hidden_underlying_emotion": "quiet approval seeing a witness coalition that can survive honest internal friction"},
                    "needs": ["Draft Konrad's limited-scope unpaid-witness stipulation tonight", "Prepare for Meridian's Friday scheduling conference"],
                    "intentions": "Review the subpoena date with Tobias before Tobias leaves for Burlington tomorrow.",
                    "internal_monologue": "A team that handles a blunt fight at 4:45 PM without fracturing is a team that survives cross-examination.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Steady courtroom poise handing Massachusetts reins smoothly to Kowalski.",
                    "whole_life_pressure": "Packing list for tomorrow's Burlington appellate clerkship interview.",
                    "sensory_perceptions": {
                        "sight": "Kowalski's clean legal pad; Sarah Alvarez nodding quietly beside Rachel.",
                        "hearing": "Helene Keller's firm Swiss cadence clicking off the speaker.",
                        "touch_and_kinesthetics": "Warm cuff of his wool jacket.",
                        "smell": "Cider and legal folders.",
                        "taste": "Sweet apple.",
                    },
                    "triggered_memories": ["Sitting beside Prof. Gert in Montpelier realizing good counsel knows when to hand off jurisdiction."],
                    "emotions": {"surface_emotion": "calm procedural readiness", "hidden_underlying_emotion": "quiet pride watching Nora grow up right across the table"},
                    "needs": ["Transfer all Massachusetts public-domain exhibits cleanly to Kowalski tonight"],
                    "intentions": "Hand Kowalski the certified Appendix D and Stowe packets before heading back to the guesthouse.",
                    "internal_monologue": "Bern's four rails are crystal clear, Kowalski has the Massachusetts docket locked, and tomorrow afternoon I walk into Burlington clean.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Wounded academic status and acute institutional survival instinct driving a surgical counter-attack.",
                    "whole_life_pressure": "Three senior New Haven faculty colleagues just called asking why his name hit a Boston utility suspension order.",
                    "sensory_perceptions": {
                        "sight": "His Cambridge defense counsel's crisp draft memorandum citing Konrad's 2024 baseline Pages 1-6.",
                        "hearing": "Keyboard clicks across his Back Bay hotel suite desk.",
                        "touch_and_kinesthetics": "Stiff neck from four hours leaning over regression printouts.",
                        "smell": "Hotel coffee and stale air.",
                        "taste": "Cold espresso.",
                    },
                    "triggered_memories": ["His 2019 Econometrica rebuttal where reframing a rival's baseline equation won back an entire symposium."],
                    "emotions": {"surface_emotion": "icy academic focus", "hidden_underlying_emotion": "burning dread knowing December 1 could destroy twenty years of New Haven eminence unless he reframes k = 0.142 now"},
                    "needs": ["Reframe k = 0.142 as an open-literature winter spline derived from Konrad's 2024 pages", "Freeze Nora's New Haven dissertation sign-off lawfully through committee procedure"],
                    "intentions": "Sign off on the New Haven replication-hold email tonight and intercept Nora and Konrad publicly in Back Bay at 10:15 AM tomorrow.",
                    "internal_monologue": "Claire wants a scapegoat and Nora thinks she won an easy moral victory. Fine. Let us see how clean their story looks when New Haven holds Nora's dissertation and I hand the DPU Konrad's own 2024 pages.",
                    "offscreen_activity": "Dr. David Chen finalizes his spline-defense memorandum with Cambridge counsel and triggers a formal New Haven Graduate Placement Committee methodological replication hold on Nora's doctoral sign-off.",
                },
            ],
        },
        "screenplay_beat": {"script": s82},
        "player_handoff": {
            "active_dilemma": "Bern authorized your sworn testimony only under four strict unpaid-factual guardrails carrying a five-year European bar tripwire, and the team has cleared the air honestly with Rachel ahead of Friday's DPU pre-hearing conference.",
            "prompt": "Walking through Back Bay's public glass atrium at 10:15 AM Friday beside Nora and Tobias before Tobias catches his Burlington train, you spot Dr. David Chen stepping out of the mezzanine elevator holding a fresh defense filing. How do you meet Chen's counter-stroke and lay a mathematical-pride snare on his April 14 derivation?",
        },
    }
    beats.append((p82, b82))

    # =========================================================================
    # BEAT 83: Fri Nov 20, 2026 - 10:15 AM | Back Bay Glass Atrium | "The New Haven Counter-Stroke"
    # PLANT NEW TRIGGER #1: trg_belmont_attribution_snare on npc_david_chen!
    # =========================================================================
    p83 = (
        "Advancing seventeen hours and forty-five minutes to 10:15 AM Friday inside Back Bay's sunlit public glass "
        "atrium two hours before Tobias catches his train to Burlington, I hold my ground calmly beside Nora as "
        "suspended Meridian advisor Dr. David Chen steps off the mezzanine stairs carrying a freshly filed DPU "
        "defense memorandum alongside a formal New Haven committee notice. Keeping strictly within Bern's unpaid "
        "factual rails without raising my voice or insulting his scholarship, I listen to his spline defense and "
        "New Haven dissertation hold, then calmly challenge his professional pride as a published econometrician: "
        "if k equals 0.142 truly came from my autumn 2024 baseline pages one through six as a symmetric winter-weather "
        "spline rather than Martin Lindqvist's page seventeen confirmation delay, then any serious New Haven theorist "
        "should be proud to put his exact April fourteenth mathematical derivation onto the open stenographic record "
        "at Monday's evidentiary session."
    )
    s83 = "\n".join([
        "INT. BACK BAY GLASS ATRIUM - MORNING",
        "",
        "Sharp Friday sun crosses limestone. David Chen slides two stamped briefs across the public atrium table toward Nora and Konrad. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_chen_defense_memorandum",
            magnitude=75,
            changes={
                "ownership_possession": "npc_david_chen_served_public_copy_to_nora_and_konrad",
                "spatial_location": "boston_glass_atrium_marble_table",
                "functional_or_digital_state": "dpu_defense_filing_claiming_k_0_142_is_benign_winter_spline_from_konrad_2024_pages_plus_new_haven_phd_hold",
            },
            cause="Dr. David Chen strikes back via Boston DPU defense filings and New Haven graduate committee procedure",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=50,
            changes={
                "location": "boston_glass_atrium",
                "emotional": "cornered_defensive_panic -> icy_formidable_academic_precision",
                "social_relational": "mobilized_new_haven_graduate_committee_replication_hold_against_nora",
            },
            cause="Chen recovers his institutional nerve and mounts an intelligent two-front academic and legal counter-offensive",
        ),
        "",
        "DR. DAVID CHEN",
        "Before anyone writes my obituary, Nora, read both documents cleanly. First, my defense memorandum filed with the DPU ten minutes ago: the parameter k equals 0.142 merged on April fourteenth was not Martin Lindqvist's proprietary Zurich script. It was an open-literature winter-dropout smoothing spline adapted straight from Mr. Lindner's own autumn 2024 baseline pages one through six, which a stressed junior auditor at Meridian mistook for deceptive friction.",
        "Second, a courtesy copy from New Haven's Graduate Placement Committee. Because your unpublished Belmont critique disputes an active state regulatory model without replicating the weather-variance term, the committee voted this morning to place a routine methodological replication hold on your spring dissertation sign-off until Massachusetts closes this audit. Nothing vindictive, Nora; pure institutional due diligence. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "boston_glass_atrium",
                "emotional": "sober_stung_humility -> frigid_clear_eyed_fury",
                "knowledge_gained": "new_haven_graduate_committee_placed_replication_hold_on_her_spring_phd_signoff",
            },
            cause="David Chen uses legitimate-sounding New Haven committee procedure to freeze Nora's doctoral graduation pipeline",
        ),
        "",
        "Nora rests two fingers cleanly over the New Haven committee seal without raising her voice.",
        "",
        "NORA",
        "You spent four years teaching me that committee procedure is the cleanest place to hide a knife, David. And notice how carefully you framed it so nobody at New Haven can call it retaliation. Fine. Hold my signature for two weeks. Just tell me why a weather-variance spline somehow only fires on step three of a manual opt-out click.",
        "",
        "Chen straightens his cuff, stung unmistakably by Konrad's quiet challenge to his published mathematical authorship. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_belmont_attribution_snare",
            trigger_id="trg_belmont_attribution_snare",
            targets=["npc_david_chen"],
            magnitude=100,
            changes={
                "name": "The Belmont Attribution Snare",
                "activation_status": "active",
                "targets": ["npc_david_chen"],
                "condition": "Whenever Dr. David Chen attempts to defend his April 14 commit before an academic committee or DPU examiner by claiming k = 0.142 was merely a harmless winter-weather spline adapted from Konrad's 2024 baseline pages 1-6 rather than Martin Lindqvist's Page 17 confirmation-friction exponent, his pride as a senior New Haven econometrician compels him to place his own April 14 mathematical derivation onto the open stenographic record, exposing the asymmetric step-three opt-out discontinuity that weather noise cannot produce.",
                "exceptions": [
                    "Suspended if Dr. David Chen formally invokes Fifth Amendment criminal silence under federal defense counsel advice during Bern mutual-legal-assistance or criminal proffer proceedings",
                    "Does not apply to Dr. Chen's legitimate non-Meridian econometric publications or doctoral advising records predating 2025",
                ],
                "hard_invariants": [
                    "Dr. Chen retains full ruthless academic and legal agency to pressure New Haven committees, cross-examine rivals, and litigate vigorously without ever collapsing into cartoon confession",
                    "Cannot be dissolved until Dr. Chen either puts his full April 14 mathematical derivation on the open public record or formally retracts his weather-spline defense",
                ],
                "intensity_driver": "academic_pride_stung_by_konrad_challenging_his_derivation_rigor_in_front_of_nora",
            },
            cause="Konrad challenges David Chen's published econometrician pride to defend his claimed April 14 spline derivation live on the DPU record",
        ),
        "",
        "DR. DAVID CHEN",
        "Do not lecture me about nonlinear piecewise splines, Mr. Lindner. I was publishing panel-dropout proofs at New Haven while you were still adjusting coffee spoons in Zurich. If your friend Dr. Solis cannot distinguish a piecewise threshold spline from a Swiss confirmation wall, I will gladly walk the DPU commissioners through my exact April fourteenth derivation on Monday afternoon line by line.",
        "Enjoy Burlington, Mr. Marsh, and make sure Mr. Lindner reads his own 2024 pages one through six again before Claire puts him under oath. Good morning.",
        "",
        "Chen strides cleanly toward the Boylston Street doors. Tobias exhales softly, glancing from Nora's frozen New Haven letter to Konrad.",
        "",
        "TOBIAS",
        "He just took the exact bait you set on the marble, Konrad, without a single parlor cue. If he steps up to a DPU microphone Monday to prove his piecewise spline is smarter than Rachel Solis, his own chalk marks bury him. Now let us get Nora's committee record copied before I catch the noon train north.",
    ])

    b83 = {
        "turn_metadata": {
            "beat_id": 83,
            "scene_title": "The New Haven Counter-Stroke",
            "location_id": "loc_boston_glass_atrium",
            "in_world_timestamp": "2026-11-20T10:15:00Z",
            "in_world_day_label": "Friday, Nov 20, 2026, 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 45 minutes",
            "calendar_check": "Advances monotonically +17h 45m from Beat 82 (2026-11-19T16:30:00Z) to Friday, Nov 20, 2026 at 10:15 AM UTC.",
            "why_cut_here": "Cuts right after David Chen lands a brutal, grounded two-front counter-stroke (blaming Konrad's 2024 pages + freezing Nora's New Haven PhD sign-off) while Konrad plants new conditional trigger trg_belmont_attribution_snare straight into Chen's academic pride.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "David Chen wants to shift liability onto Konrad's 2024 Pages 1-6, dismiss Rachel as a junior auditor, and squeeze Nora via New Haven committee procedure; Konrad wants Chen's econometric pride to lock him into putting his April 14 equation on Monday's public record.",
                    "what_if_they_fail": "Chen muddies the DPU lineage audit cleanly enough to save his career while delaying Nora's PhD indefinitely.",
                    "why_now": "Chen just filed his DPU defense memorandum ten minutes ago and New Haven's committee voted this morning.",
                },
                "value_charge_flip": "chen_threat: suspended_outcast -> dangerous_institutional_counter_attacker",
                "active_opposition_and_clock": "Monday DPU evidentiary session (Audit Day 5); Nora's frozen spring PhD sign-off; Tobias's noon train to Burlington; afternoon 3:40 PM DPU scheduling conference.",
                "someone_behaves_badly": "David Chen weaponizes a polite 'methodological replication hold' through New Haven's Graduate Placement Committee to threaten his former mentee's doctoral degree.",
            },
            "core_problem": "David Chen refuses to roll over like a cartoon villain: he uses real academic prestige and committee procedure to threaten Nora's PhD while reframing k = 0.142 as Konrad's own 2024 baseline work.",
            "pressure_and_dilemma": "Nora's doctoral degree is now actively hostage to the DPU audit, while Konrad cannot answer Chen's spline attack with commercial consulting remarks without violating Bern's five-year censure tripwire.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked by Exception #1 until December 1; Chen exploits the 11-day European silence to muddy 2024 attribution.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Exception #2 pauses Elm City columns 7 more days while Chen piles fresh New Haven doctoral pressure onto Nora.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Chen's spline filing complicates Claire's narrative before this afternoon's 3:40 PM DPU scheduling conference.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Chen's attempt to dismiss Rachel as a 'stressed junior auditor' sets up Monday's head-on mathematical clash with trg_belmont_attribution_snare.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "NEWLY PLANTED: Locks onto David Chen's New Haven econometrician pride, priming him to walk straight onto Monday's stenographic record with his asymmetric April 14 equation.",
                },
            ],
            "who_knows_what": {
                "npc_david_chen": {
                    "knows": [
                        "His DPU spline-defense memorandum is filed and New Haven's committee placed a replication hold on Nora's doctoral sign-off",
                        "Konrad challenged him to put his exact April 14 derivation onto Monday's public DPU record",
                    ],
                    "falsely_believes": [
                        "His piecewise-spline jargon will confuse Massachusetts utility commissioners and intimidate Rachel Solis out of open debate",
                    ],
                    "hides": [
                        "Stung pride at being questioned by a censured Zurich theorist in front of his former student",
                    ],
                    "must_not_know": [
                        "That Rachel Solis's sealed SHA-256 checksum already isolates the exact asymmetric step-three opt-out signature matching Page 17 to four decimal places",
                    ],
                    "nested_tom": [
                        "Chen believes Nora will quietly moderate her DPU testimony once she realizes her spring PhD sign-off is frozen",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "David Chen used New Haven committee procedure to freeze her spring dissertation sign-off",
                        "Chen committed to presenting his April 14 derivation on Monday afternoon",
                    ],
                    "falsely_believes": [
                        "New Haven's committee will lift the hold swiftly once Monday's DPU session disproves Chen's spline",
                    ],
                    "hides": [
                        "Cold fury realizing her four-year mentor just proved he would sacrifice her PhD to save his consulting chair",
                    ],
                    "must_not_know": [
                        "That Chen's eventual resignation will dissolve her entire doctoral committee at the midpoint of the trial",
                    ],
                    "nested_tom": [
                        "Nora believes Chen genuinely thinks his piecewise-spline phrasing is clever enough to fool a state commission",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Konrad just baited Chen cleanly into committing to Monday's stenographic derivation without stepping outside Bern's compliance rails",
                    ],
                    "falsely_believes": [
                        "This afternoon's 3:40 PM DPU scheduling conference will be a routine procedural calendar check",
                    ],
                    "hides": [
                        "Nerves and quiet excitement ahead of his afternoon Burlington appellate clerkship interview",
                    ],
                    "must_not_know": [
                        "That Meridian's municipal bond insurer just threatened to freeze Dorchester's 60,000 winter heating rebates unless Claire pushes a sealed hotfix",
                    ],
                    "nested_tom": [
                        "Tobias believes Daniel Kowalski and Sarah Alvarez can handle this afternoon's 3:40 PM conference cleanly while he interviews in Vermont",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove suspended David Chen in Beat 80 -> Because of that, Chen mounts a ruthless institutional counter-stroke via DPU spline filings and a New Haven doctoral hold on Nora, allowing Konrad to plant trg_belmont_attribution_snare straight into Chen's econometrician pride.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_david_chen",
                    "obvious_cliche_reaction": "Threatens Nora openly with screaming blackmail like a soap-opera villain.",
                    "original_chosen_reaction": "Delivers a chillingly polite, procedurally watertight New Haven 'methodological replication hold' while taking Konrad's mathematical-vanity dare on Monday's spline derivation.",
                    "new_light_reframe": "Makes Chen a formidable, recognizable prestige-TV academic adversary whose fatal flaw is genuine intellectual pride.",
                    "voice_fingerprint_check": "Suave Ivy condescension ('pure institutional due diligence', 'nonlinear piecewise splines', 'adjusting coffee spoons in Zurich').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Explodes in anger and tears up the New Haven letter.",
                    "original_chosen_reaction": "Rests two steady fingers on the New Haven seal and asks one surgical mathematical question about step-three asymmetry.",
                    "new_light_reframe": "Shows Nora meeting her former mentor at full adult intellectual altitude.",
                    "voice_fingerprint_check": "Razor econometric calm ('cleanest place to hide a knife', 'only fires on step three').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant structural diagnosis of an academic ego; setting a clean truth-snare using zero coercion, only open daylight.",
                    "whole_life_pressure": "Respecting Bern's four compliance rails to the letter even while Chen blames his 2024 pages.",
                    "sensory_perceptions": {
                        "sight": "New Haven's embossed committee seal resting beside Chen's spline filing on marble.",
                        "hearing": "Chen's sharp dismissive dig about adjusting coffee spoons in Zurich.",
                        "touch_and_kinesthetics": "Cool marble rim steady beneath his palm.",
                        "smell": "Atrium espresso and winter wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 23 on Alder Ridge's terrace realizing prideful theorists always undo themselves once handed a public microphone."],
                    "emotions": {"surface_emotion": "cool unbothered clarity", "hidden_underlying_emotion": "quiet protective anger for Nora seeing her mentor freeze her degree"},
                    "needs": ["Prepare Rachel Solis and Sarah Alvarez for Monday's spline collision", "Attend the 3:40 PM DPU scheduling conference cleanly"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "trg_belmont_attribution_snare taking immediate root in his Ivy mathematical vanity.",
                    "whole_life_pressure": "Belmont's board chair demanded a written rebuttal by Monday morning or his lab endowment goes into review.",
                    "sensory_perceptions": {
                        "sight": "Nora's unblinking composure; Konrad's quiet challenge.",
                        "hearing": "Nora asking about step-three asymmetry in front of two lawyers.",
                        "touch_and_kinesthetics": "Crisp wool cuff pulled tight over his wristwatch.",
                        "smell": "Roasted atrium coffee.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Winning a brutal 2018 faculty senate debate by burying an opponent under piecewise regression notation."],
                    "emotions": {"surface_emotion": "polished patrician disdain", "hidden_underlying_emotion": "hot injured pride determined to humiliate both Konrad and Rachel on Monday"},
                    "needs": ["Prepare his April 14 derivation slides for Monday's DPU session", "Keep Belmont's board calm through the weekend"],
                    "intentions": "Return to his Back Bay suite to polish Monday's spline whiteboard proof.",
                    "internal_monologue": "A censured Swiss theorist and a junior utility auditor want to debate piecewise splines with me? Fine. Monday afternoon I put the derivation on the board and end their little crusade.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Cold sovereign anger hardening into exact empirical precision.",
                    "whole_life_pressure": "Spring graduation lease in New Haven expires June 1; a prolonged dissertation freeze costs real money and job-market timing.",
                    "sensory_perceptions": {
                        "sight": "Her advisor's signature at the bottom of the committee hold letter.",
                        "hearing": "Chen walking cleanly out the revolving glass doors.",
                        "touch_and_kinesthetics": "Heavy stock of the New Haven letter cool under her fingertips.",
                        "smell": "Cold air sweeping through the Back Bay lobby.",
                        "taste": "Metallic tension.",
                    },
                    "triggered_memories": ["Four winters of late-night regressions in David Chen's New Haven seminar room."],
                    "emotions": {"surface_emotion": "icy unshakeable poise", "hidden_underlying_emotion": "final grief cutting the last cord of filial respect for her advisor"},
                    "needs": ["Brief Rachel Solis so Chen's Monday spline attack walks straight into a mathematical wall"],
                    "intentions": "Copy the New Haven notice with Tobias before heading to the 3:40 PM DPU scheduling conference.",
                    "internal_monologue": "He actually froze my dissertation sign-off. Good. Now I do not owe him one ounce of hesitation on Monday.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp litigator joy spotting a witness commit voluntarily to an indefensible public proof.",
                    "whole_life_pressure": "Noon Amtrak north to Vermont leaves Back Bay Station in one hour and forty minutes.",
                    "sensory_perceptions": {
                        "sight": "Chen's crisp defense brief resting beside Nora's hand.",
                        "hearing": "Station announcements faintly echoing down the avenue outside.",
                        "touch_and_kinesthetics": "Train ticket folded neatly inside his breast pocket.",
                        "smell": "Fresh coffee and winter sleet.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Beat 54 watching Walter Penn walk himself straight into Margaret Hollis's procedural trap."],
                    "emotions": {"surface_emotion": "dry appreciative focus", "hidden_underlying_emotion": "reluctant concern leaving Nora and Konrad for twenty-four hours while he interviews in Burlington"},
                    "needs": ["Deliver copies of Chen's brief to Daniel Kowalski before boarding his train"],
                    "intentions": "Drop Chen's filing at Kowalski's desk and sprint for the Burlington express.",
                    "internal_monologue": "Chen just promised to walk the commissioners through his April 14 math line by line. Kowalski is going to love reading this.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Mounting alarm after her morning call with Meridian's municipal bond insurer.",
                    "whole_life_pressure": "Bond insurer just issued a December 2 default warning threatening 60,000 Dorchester heating rebates unless an interim patch is certified.",
                    "sensory_perceptions": {
                        "sight": "Red-inked bond-insurer default notice beside Meridian's interim hotfix motion.",
                        "hearing": "CFO Grant Halvorsen insisting over speaker that she seal historical logs to save the contract.",
                        "touch_and_kinesthetics": "Cold glass conference table pressing against her wrists.",
                        "smell": "Strong black tea.",
                        "taste": "Bitter leaf.",
                    },
                    "triggered_memories": ["Walking through Dorchester triple-deckers in 2022 inspecting winter utility shutoff appeals as an Assistant AG."],
                    "emotions": {"surface_emotion": "steely executive resolve", "hidden_underlying_emotion": "acute moral strain torn between saving Dorchester's heat fast and hiding Meridian's historical baseline"},
                    "needs": ["Win an interim remediation hotfix order at 3:40 PM to satisfy the bond insurer without collapsing Dorchester's December heat"],
                    "intentions": "Walk into the 3:40 PM DPU scheduling conference carrying Meridian's emergency remediation-hotfix proposal.",
                    "internal_monologue": "If our bond insurer pulls Dorchester's line on December second, forty-five thousand households fall into a twenty-one-percent billing vendor before the first hard freeze. I have to test whether the DPU will trade a clean hotfix for a sealed historical log.",
                    "offscreen_activity": "Claire Hargrove receives a December 2 municipal bond default notice triggered by Bern's server subpoena and drafts Meridian's emergency sealed-hotfix motion for the 3:40 PM DPU conference.",
                },
            ],
        },
        "screenplay_beat": {"script": s83},
        "player_handoff": {
            "active_dilemma": "Dr. David Chen blamed your 2024 pages for k = 0.142 and froze Nora's New Haven PhD sign-off, yet took your pride-bait (trg_belmont_attribution_snare) to defend his derivation live on Monday; now Claire Hargrove enters the 3:40 PM DPU scheduling conference with a dangerous winter-heat compromise.",
            "prompt": "Sitting behind the public rail beside Nora, Rachel Solis, Sarah Alvarez, and Daniel Kowalski at 3:40 PM as Claire Hargrove unveils her sealed remediation-hotfix motion citing Dorchester's 60,000 winter heating rebates, how do you test Claire's former Assistant AG conscience without crossing Bern's unpaid-consulting line?",
        },
    }
    beats.append((p83, b83))

    # =========================================================================
    # BEAT 84: Fri Nov 20, 2026 - 3:40 PM | Boston DPU Pre-Hearing Conference Room | "The Dorchester Ledger"
    # LIVE TRIGGER COLLISION #1: trg_sanitized_lineage_clause x trg_residual_craft_conscience!
    # PLANT NEW TRIGGER #2: trg_winter_heat_compact on npc_claire_hargrove!
    # Distant Callback (Beat 1 90/10 & Stowe 79%).
    # =========================================================================
    p84 = (
        "Advancing five hours and twenty-five minutes to 3:40 PM inside the oak-walled Massachusetts DPU pre-hearing "
        "conference room as winter rain darkens the windows, I remain strictly behind the unpaid observer rail beside "
        "Nora and Daniel Kowalski while Sarah Alvarez sits at counsel's table beside Rachel Solis and Tobias checks in "
        "briefly by text confirming he just nailed his Burlington appellate clerkship interview. When Claire Hargrove "
        "lays her municipal bond insurer's December second default warning across the conference table and asks the "
        "examiner to let Meridian push a silent remediation hotfix stripping k equals 0.142 in exchange for sealing "
        "Beacon Grid's pre-patch historical logs, I speak calmly within Bern's factual boundaries once invited to state "
        "my witness objection: reminding Claire that Beat One's ninety-percent social-gravity argument collapses the "
        "moment you seal the denominator, and challenging her former Assistant Attorney General conscience to prove "
        "Dorchester's sixty thousand families keep their heat under Miriam's open seventy-nine-percent transparent exit "
        "instead of trading honest proof for a dark patch."
    )
    s84 = "\n".join([
        "INT. MASSACHUSETTS DPU PRE-HEARING CONFERENCE ROOM - LATE AFTERNOON",
        "",
        "Rain blurs tall conference panes. Claire Hargrove slides a red-stamped bond-insurer notice across the oak table toward the hearing examiner and Sarah Alvarez. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bond_insurer_default_notice",
            magnitude=75,
            changes={
                "ownership_possession": "npc_claire_hargrove_entered_into_dpu_prehearing_conference",
                "spatial_location": "boston_dpu_prehearing_oak_table",
                "functional_or_digital_state": "municipal_bond_insurer_december_2_default_warning_threatening_60000_dorchester_heating_rebates",
            },
            cause="Bern's Boston server subpoena triggers Meridian's municipal bond insurer to issue a December 2 credit freeze",
        ),
        "",
        "CLAIRE HARGROVE",
        "Read page two before anyone lectures me on purity, Mr. Kowalski. Bern's server subpoena triggered our municipal bond insurer's liquidity clause at noon. Unless Massachusetts certifies an interim patch by December second, our credit line freezes and Beacon Grid's routing defaults straight to New England Billing Services, whose manual opt-in enrollment in Dorchester was twenty-one percent last winter. Forty-five thousand low-income households lose automatic heating rebates before the first hard freeze.",
        "Meridian is offering a practical solution today: we strip Dr. Chen's k equals 0.142 parameter completely tonight in a clean remediation hotfix so zero disputed code runs this winter, provided this panel seals pre-patch historical logs from trade-press publication and waives third-party lineage inspection so our bond insurer restores credit Monday morning. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sanitized_lineage_clause",
            trigger_id="trg_sanitized_lineage_clause",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "acute_collision_attempting_sealed_hotfix_to_bypass_open_lineage_audit_under_bond_pressure",
            },
            cause="Hargrove attempts a sealed remediation hotfix to satisfy Meridian's bond insurer while avoiding independent cryptographic lineage inspection",
        ),
        "",
        "Sarah Alvarez sets a certified copy of Rachel's docket receipt beside the bond notice as Rachel speaks evenly. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_residual_craft_conscience",
            trigger_id="trg_residual_craft_conscience",
            targets=["npc_rachel_solis"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "head_on_collision_blocking_silent_hotfix_via_locked_docket_checksum",
            },
            cause="Rachel's locked SHA-256 checksum collides directly with Hargrove's sealed-hotfix motion, refusing silent erasure of the Q3 cliff",
        ),
        "",
        "RACHEL SOLIS",
        "If you push a silent hotfix tonight and seal pre-patch logs, Ms. Hargrove, you erase the exact Q3 baseline my SHA-256 checksum was entered to preserve, and nobody in Dorchester ever learns whether fifteen thousand families were held in by honest defaults or by a three-click wall. Even worse, how do you know a stripped hotfix without k equals 0.142 clears your bond insurer's seventy-four-percent retention floor if you refuse to test it in daylight?",
        "",
        "Claire pauses, looking across the rail at Konrad's quiet challenge naming her years in the Attorney General's office. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_winter_heat_compact",
            trigger_id="trg_winter_heat_compact",
            targets=["npc_claire_hargrove"],
            magnitude=100,
            changes={
                "name": "The Winter Heat Compact",
                "activation_status": "active",
                "targets": ["npc_claire_hargrove"],
                "condition": "Whenever Claire Hargrove attempts to protect Dorchester's 60,000 winter heating rebates by pushing a sealed remediation hotfix that hides Meridian's historical opt-out denominator or substitutes a quieter secondary friction delay, her former Assistant Attorney General civic conscience and pride in proving honest defaults work compels her to test Beacon Grid's zero-friction code side-by-side against Miriam Hale's open 79-percent transparent-exit benchmark on the public DPU record rather than letting a hidden patch or predatory billing vendor bury the baseline.",
                "exceptions": [
                    "Suspended during a declared Massachusetts Governor's emergency winter utility blackout requiring immediate temporary heat-continuation waivers",
                    "Does not compel Meridian Civic Labs to waive attorney-client privilege over criminal defense strategy responding to Bern's mutual-legal-assistance subpoena",
                ],
                "hard_invariants": [
                    "Claire Hargrove retains full combative legal autonomy to defend Meridian's institutional interests and cross-examine Konrad Lindner relentlessly under Massachusetts oath",
                    "Cannot be dissolved until Dorchester's winter heating rebates are secured under a publicly audited zero-friction opt-out charter or Meridian formally withdraws from Massachusetts certification",
                ],
                "intensity_driver": "former_ag_civic_conscience_pierced_by_konrad_90_10_challenge_and_rachel_checksum",
            },
            cause="Konrad binds Claire's former-AG conscience to proving honest zero-friction heat rather than sealing historical denominators behind a silent hotfix",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "boston_dpu_prehearing_room",
                "emotional": "steely_executive_resolve -> taut_divided_civic_reckoning",
                "knowledge_gained": "examiner_refuses_sealed_hotfix_and_rachel_checksum_blocks_quiet_baseline_erasure",
            },
            cause="Hargrove absorbs both Rachel's technical objection and Konrad's 90/10 open-exit challenge",
        ),
        "",
        "CLAIRE HARGROVE",
        "Careful, Mr. Lindner. You are speaking strictly as an unpaid factual witness under Bern's notice, so do not wander into designing my utility software for me. Still... you and Dr. Solis just put the real question on the table, and I spent eight years in the Attorney General's office refusing to buy clean press releases with dirty math.",
        "Madam Examiner, Meridian withdraws its request to seal historical logs today, reserving every right to cross-examine Mr. Lindner under oath on Monday, November thirtieth. Keep the fourteen-day audit open. And Dr. Solis, Ms. Lindholm, if your seventy-nine-percent Vermont benchmark actually works at urban scale, bring your anthropologist to Boston next week before December second freezes sixty thousand kitchens.",
        "",
        "DANIEL KOWALSKI",
        "Noted on the record, Ms. Hargrove: zero sealed hotfixes, Dr. Chen's spline session locked for Monday afternoon, and Mr. Lindner's unpaid factual testimony set for Monday, November thirtieth at ten AM sharp. Catch your evening train north to Vermont, Mr. Lindner. You earned one quiet night before Monday starts.",
    ])

    b84 = {
        "turn_metadata": {
            "beat_id": 84,
            "scene_title": "The Dorchester Ledger",
            "location_id": "loc_boston_dpu_prehearing_room",
            "in_world_timestamp": "2026-11-20T15:40:00Z",
            "in_world_day_label": "Friday, Nov 20, 2026, 3:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 25 minutes",
            "calendar_check": "Advances monotonically +5h 25m from Beat 83 (2026-11-20T10:15:00Z) to Friday, Nov 20, 2026 at 3:40 PM UTC.",
            "why_cut_here": "Cuts right after live Trigger Collision #1 (trg_sanitized_lineage_clause x trg_residual_craft_conscience) defeats Meridian's sealed-hotfix bid and Konrad plants trg_winter_heat_compact on Claire Hargrove while locking Monday Nov 23 (Chen's spline session) and Monday Nov 30 (Konrad's sworn oath).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Hargrove wants a sealed hotfix to save Dorchester's $12M winter credit line before December 2; Rachel, Sarah Alvarez, and Konrad want Dorchester's heat protected in full daylight without burying Q3's denominator.",
                    "what_if_they_fail": "Either Meridian hides its historical Zurich lineage behind a silent patch OR 45,000 Dorchester households fall into a 21% opt-in private billing vendor before winter.",
                    "why_now": "Meridian's municipal bond insurer just issued a December 2 default warning triggered by Bern's server subpoena.",
                },
                "value_charge_flip": "civic_dilemma: abstract_code_dispute -> live_60000_household_winter_heat_deadline",
                "active_opposition_and_clock": "December 2 municipal bond default cliff; Monday Nov 23 David Chen spline hearing; Friday Nov 27 Suffolk order lift; Monday Nov 30 Konrad subpoena oath; Tuesday Dec 1 Bern grand-jury seal lift.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Bern's righteous criminal subpoena accidentally triggered Meridian's municipal bond default clause, putting 60,000 Dorchester families' winter heating rebates directly at risk on December 2.",
            "pressure_and_dilemma": "Blocking Claire's sealed hotfix preserves historical truth only if the coalition can actually help prove an unrigged 74%+ transparent-exit design works at urban scale before December 2.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked until Dec 1 under Exception #1; Meier's companion Boston server subpoena just triggered the bond-insurer default clock colliding with Dorchester's heat.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Paused 7 more days under Exception #2; Nora stays strictly outside Elm City columns while backing Rachel's Q3 baseline.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "LIVE COLLISION #1: Fires head-on against trg_residual_craft_conscience as Hargrove tries to trade a silent hotfix for sealed historical logs, then withdraws the seal request while locking Konrad's Nov 30 cross-examination.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "firing",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "LIVE COLLISION #1: Rachel's locked SHA-256 checksum blocks the silent hotfix and exposes the unresolved 74% retention test.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Locked onto Monday afternoon's DPU evidentiary docket where Chen vowed to prove his spline derivation.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "NEWLY PLANTED: Binds Claire's former-AG conscience to testing zero-friction transparent defaults against Miriam's 79% benchmark rather than sealing baselines, while preserving Hard Invariant #1 (ruthless Nov 30 cross-examination of Konrad).",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Meridian's municipal bond insurer will freeze Dorchester's credit line on December 2 unless Beacon Grid proves >=74% clean retention",
                        "Rachel's locked checksum and Konrad's 90/10 challenge blocked a sealed hotfix",
                        "Konrad's unpaid factual testimony is locked for Monday, November 30 at 10:00 AM",
                    ],
                    "falsely_believes": [
                        "CFO Grant Halvorsen will still support an open zero-friction sandbox test if it saves Dorchester's contract",
                    ],
                    "hides": [
                        "Quiet unease over why Meridian's 2025 procurement binder was missing two wire vouchers when she checked Back Bay at two o'clock",
                    ],
                    "must_not_know": [
                        "That Grant Halvorsen personally wired $420,000 to Zurich in November 2025 for Legacy Module v2.4",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad stayed razor-close to Bern's unpaid-witness boundary without actually crossing it",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "Her checksum just stopped a silent hotfix from erasing Meridian's historical opt-out cliff",
                        "Claire Hargrove withdrew the seal request and challenged them to prove honest defaults clear 74% before December 2",
                    ],
                    "falsely_believes": [
                        "Claire withdrew the seal strictly because the DPU examiner would have rejected it",
                    ],
                    "hides": [
                        "Quiet surprise realizing Claire Hargrove genuinely cares whether Dorchester families freeze in December",
                    ],
                    "must_not_know": [
                        "That Claire will personally override Meridian HR next week to protect Rachel's earned Q4 salary review",
                    ],
                    "nested_tom": [
                        "Rachel believes Miriam's Stowe open-exit methodology might actually hold above 74% if given a real urban simulation",
                    ],
                },
                "npc_daniel_kowalski": {
                    "knows": [
                        "Monday Nov 23 is locked for David Chen's spline defense and Monday Nov 30 for Konrad's sworn testimony",
                        "Zero historical logs were sealed today",
                    ],
                    "falsely_believes": [
                        "Meridian's board speaks with one voice behind Claire Hargrove",
                    ],
                    "hides": [
                        "Admiration for Konrad staying strictly inside Bern's four compliance rails under pressure",
                    ],
                    "must_not_know": [
                        "That Meridian CFO Grant Halvorsen is already preparing a board revolt if Hargrove refuses to bury the 2025 lineage",
                    ],
                    "nested_tom": [
                        "Kowalski believes Claire Hargrove will show Konrad zero mercy on November 30 even if she respects his math",
                    ],
                },
            },
            "cause_and_effect": "Bern's server subpoena triggers Meridian's municipal bond insurer's December 2 default warning -> Because of that, Claire Hargrove seeks a sealed remediation hotfix, colliding trg_sanitized_lineage_clause with trg_residual_craft_conscience, allowing Konrad to plant trg_winter_heat_compact and keep the open audit alive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Insists stubbornly on the sealed hotfix until the examiner shouts her down.",
                    "original_chosen_reaction": "Warns Konrad sharply not to cross Bern's consulting line, then owns her eight years in the AG's office by withdrawing the seal request and challenging their 79% benchmark to prove itself at urban scale before December 2.",
                    "new_light_reframe": "Deepens Claire as a genuinely principled yet dangerous institutional adversary who fights hard on both civic duty and courtroom edge.",
                    "voice_fingerprint_check": "Crisp former-prosecutor cadence ('twenty-one percent last winter', 'clean press releases with dirty math', 'freezes sixty thousand kitchens').",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Stays silent letting her lawyer do all the talking.",
                    "original_chosen_reaction": "Puts a direct quantitative question straight to Hargrove about how a stripped hotfix can clear the 74% bond threshold without open baseline testing.",
                    "new_light_reframe": "Shows Rachel stepping into sovereign statistical authority beside Claire rather than beneath her.",
                    "voice_fingerprint_check": "Exact empirical clarity ('erase the exact Q3 baseline', 'seventy-four-percent retention floor').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear satisfaction seeing Beat 1's 90/10 question turn into genuine civic accountability for 60,000 real households rather than an abstract parlor duel.",
                    "whole_life_pressure": "Evening train north to Montpelier leaves in ninety minutes; Miriam is waiting back at the Route 12 cabin.",
                    "sensory_perceptions": {
                        "sight": "Red-inked bond default notice beside Rachel's checksum receipt; rain coursing down oak-framed panes.",
                        "hearing": "Claire reminding him cleanly of Bern's unpaid-witness boundary while withdrawing the seal.",
                        "touch_and_kinesthetics": "Cool oak observer rail steady beneath his fingers.",
                        "smell": "Rain-damp coats and oak polish.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 68 in the Montpelier cafe when Claire first invoked Dorchester's 60,000 winter kitchens; now the stakes are completely real."],
                    "emotions": {"surface_emotion": "grave unhurried poise", "hidden_underlying_emotion": "quiet exhaustion ready to go home to Miriam for one honest winter evening"},
                    "needs": ["Catch the evening express back to Vermont to reunite with Miriam", "Keep Bern's unpaid-witness rules spotless through Monday's spline hearing"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact locking seamlessly beside trg_sanitized_lineage_clause; genuine disgust at buying peace with sealed denominators.",
                    "whole_life_pressure": "CFO Grant Halvorsen has texted three times since 3:15 PM asking if the examiner signed the seal order.",
                    "sensory_perceptions": {
                        "sight": "Konrad sitting completely still behind the public rail; Rachel Solis meeting her gaze without flinching.",
                        "hearing": "Kowalski putting November 30 at 10:00 AM onto the stenographic calendar.",
                        "touch_and_kinesthetics": "Heavy silver pen cool between her fingers.",
                        "smell": "Old oak and rain.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Signing her first consumer-protection consent decree in 2021 refusing to hide utility shutoff numbers in an addendum."],
                    "emotions": {"surface_emotion": "sharp restrained command", "hidden_underlying_emotion": "cold dread over the conversation she is about to have with Grant Halvorsen upstairs"},
                    "needs": ["Confront Grant Halvorsen over the missing 2025 procurement vouchers", "Test whether an honest zero-friction opt-out really holds above 74%"],
                    "intentions": "Pack her briefcase crisply and return to Back Bay to confront her co-founder.",
                    "internal_monologue": "Grant is going to lose his mind when he hears I withdrew the seal. Good. Maybe he will finally explain why two November 2025 vouchers vanished from our vault.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_residual_craft_conscience rewarded by seeing quantitative honesty hold its ground in a real state hearing.",
                    "whole_life_pressure": "Needs to pick up fresh groceries in Somerville before Sunday snow.",
                    "sensory_perceptions": {
                        "sight": "Claire sliding the seal motion back into her folder.",
                        "hearing": "Claire acknowledging her question directly.",
                        "touch_and_kinesthetics": "Relaxing stiffness across her neck.",
                        "smell": "Wet wool and paper.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Her statistics mentor telling her good numbers only need daylight once."],
                    "emotions": {"surface_emotion": "steady quiet steel", "hidden_underlying_emotion": "genuine surprise seeing Claire Hargrove blink at dirty math rather than double down"},
                    "needs": ["Prepare her asymmetric step-three proof for David Chen's Monday spline hearing"],
                    "intentions": "Walk out with Sarah Alvarez and review Monday's equation checks over coffee.",
                    "internal_monologue": "She actually withdrew the seal. Claire is still going to fight like hell on November thirtieth, yet she is not David Chen.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Experienced satisfaction seeing a clean procedural docket locked before the weekend.",
                    "whole_life_pressure": "Driving west to Newton in Friday rush-hour rain.",
                    "sensory_perceptions": {
                        "sight": "Stamped scheduling sheet sitting clean on his blotter.",
                        "hearing": "Rain steady against glass.",
                        "touch_and_kinesthetics": "Leather briefcase snapping shut cleanly.",
                        "smell": "Ink and rain.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Dozens of Friday utility conferences where one calm question changed an entire winter docket."],
                    "emotions": {"surface_emotion": "dry collegial ease", "hidden_underlying_emotion": "respect for Konrad's restraint"},
                    "needs": ["Prepare Monday's objections ahead of Chen's spline testimony"],
                    "intentions": "Send Konrad toward North Station and review Sarah Alvarez's Monday exhibit list.",
                    "internal_monologue": "No silent patch, Monday afternoon for Chen's spline, and November thirtieth for Konrad. A clean Friday afternoon's work.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Warm grounded glow following yesterday's triumphant 4:00 PM Stowe colloquium.",
                    "whole_life_pressure": "Stacking split birch logs beside the Route 12 stove as freezing drizzle starts outside.",
                    "sensory_perceptions": {
                        "sight": "Warm orange coals glowing inside the cast-iron stove; two dark ceramic mugs set out on pine.",
                        "hearing": "Rain tapping cedar shingles.",
                        "touch_and_kinesthetics": "Dry birch bark rough against her wool cuff.",
                        "smell": "Woodsmoke and rosemary potatoes roasting in the oven.",
                        "taste": "Warm cider.",
                    },
                    "triggered_memories": ["Prof. Gert clapping quietly in the front row yesterday while Ruth's walnut bread disappeared in ten minutes."],
                    "emotions": {"surface_emotion": "calm bright contentment", "hidden_underlying_emotion": "warm eager tenderness waiting for Konrad's headlights on Route 12 tonight"},
                    "needs": ["Have dinner warm and the cabin stove stoked when Konrad gets off the evening train"],
                    "intentions": "Set the birch stove draft low and wait for Konrad's car climbing the gravel drive at 9:15 PM.",
                    "internal_monologue": "Two days in Boston corridors are enough for one week. Tonight the stove is hot, the road is quiet, and nobody is serving a subpoena at our door.",
                    "offscreen_activity": "Miriam finishes her Alder Ridge week cleanly, lights the Route 12 birch woodstove, and sets dinner warming for Konrad's Friday night return.",
                },
            ],
        },
        "screenplay_beat": {"script": s84},
        "player_handoff": {
            "active_dilemma": "Meridian's sealed-hotfix gambit collapsed under Rachel's checksum and your 90/10 open-exit challenge, planting trg_winter_heat_compact on Claire Hargrove while locking Monday's David Chen spline session and your November 30 sworn oath; now you catch the evening express north to Vermont.",
            "prompt": "Returning to the warm birch-lit Route 12 cedar cabin at 9:15 PM Friday night where Miriam waits with dinner and fresh news of her Stowe colloquium, how do you lay down Boston's armor completely and meet her on equal, unguarded ground?",
        },
    }
    beats.append((p84, b84))

    return beats


def build_beats_85_to_88() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 85-88 (Episode 2: The Vermont Breath & The Thanksgiving Reckoning)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 85: Fri Nov 20, 2026 - 9:15 PM | Route 12 Cedar Cabin | "No Parlor Glass"
    # Consensual Adult Sensual Sequence #1 (50% non-graphic soft-erotic literary prose).
    # =========================================================================
    p85 = (
        "Advancing five hours and thirty-five minutes to 9:15 PM after taking the evening express north from Boston "
        "through wet November snow, I step inside the warm birch-scented Route 12 cedar cabin, hang my damp wool coat "
        "cleanly beside the woodstove, and set both my Massachusetts subpoena and Bern's four-point unpaid-witness "
        "ruling face-up on the pine table beside Miriam's Stowe colloquium folder. Answering her unguarded question "
        "honestly with zero evasion when she asks whether any hidden part of me still savors standing in the center "
        "of a high-stakes crossfire, I tell her plainly that the appetite for steering a room died in October and the "
        "only thing keeping me in Boston is refusing to let sixty thousand families pay for my 2024 Swiss shortcuts; "
        "then when she steps close by the warm stove, I catch her warm wrists lightly and draw her near."
    )
    s85 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Birch coals cast warm amber across pine planks. Miriam sets two plates beside the stove, studying Konrad's face without blinking. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_birch_hearth_glow_against_wet_november_snow_on_glass",
                "atmosphere": "unguarded_intimate_parity_and_honest_reckoning_by_the_stove",
            },
            cause="Konrad returns off-campus to Vermont for an honest evening beside Miriam away from Boston's corridors",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "grave_unhurried_poise -> warm_unarmored_tenderness",
            },
            cause="Konrad drops Boston's legal armor completely beside Miriam with zero hidden scorekeeping",
        ),
        "",
        "MIRIAM",
        "First, my four o'clock colloquium went cleanly: even two faculty skeptics stayed twenty minutes afterward asking how Stowe held seventy-nine percent without a single nudge, and Prof. Gert sat in row one passing Ruth's walnut bread down the aisle. Second, thank you for answering my question straight instead of polishing it. I needed to hear from your own mouth that you are not chasing the old Zurich thrill inside a Massachusetts hearing room.",
        "Look at how cold your hands still are from that Montpelier platform. Leave Claire Hargrove's subpoena and Bern's five-year warning on the table until dawn. Come stand beside the stove with me, Konrad, right here where nobody is writing stenographic notes.",
        "",
        "She slides her palms up his wool collar, rising smoothly to kiss his lips with slow, steady warmth. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "fierce_clear_eyed_vigilance -> warm_unhurried_sensual_closeness",
                "physiological": "flushed_warmth_and_steady_breath_beside_the_birch_hearth",
            },
            cause="Miriam initiates completely equal, trigger-free adult intimacy by the woodstove",
        ),
        "",
        "MIRIAM",
        "There... kiss me again like that, unhurried, right across my lower lip while your fingers warm against my neck. Take off that damp shirt; the cedar room is seventy degrees by the coals and I missed the warmth of your skin all week while you rode trains south.",
        "Yes, right there, let your mouth linger along my jaw and down the warm hollow below my collarbone. Feel how calm and steady my pulse sits under your lips? No parlor tricks, no leverage, just your hands curving firmly around my waist pulling me flush against your chest.",
        "",
        "Her cardigan slips cleanly onto the oak chair back as his fingertips trace the soft warmth along her shoulder and spine.",
        "",
        "MIRIAM",
        "Stay right close against me on the quilt, Konrad. Keep kissing my throat and my mouth while wet snow hits the skylight outside. Every time you step into a room full of lawyers and keep your word cleanly, I want you more, not because you won a trick, because you stay completely real with me. Hold me tight through the dark tonight, slow breath against my skin, and let Monday wait on the porch until sunrise.",
    ])

    b85 = {
        "turn_metadata": {
            "beat_id": 85,
            "scene_title": "No Parlor Glass",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-20T21:15:00Z",
            "in_world_day_label": "Friday, Nov 20, 2026, 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h 35m from Beat 84 (2026-11-20T15:40:00Z) to Friday, Nov 20, 2026 at 9:15 PM UTC.",
            "why_cut_here": "Cuts cleanly at the warm sensual crest of Consensual Adult Intimacy Sequence #1, preparing Beat 86's crisp HBO fade-to-black Saturday dawn reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants unguarded emotional truth confirming Konrad is fighting for real civic accountability rather than old Zurich ego-sport; Konrad wants genuine unarmored belonging beside his equal partner.",
                    "what_if_they_fail": "Unspoken suspicion about Konrad's old taste for psychological games quietly corrodes their partnership during Season 2's heaviest legal stretch.",
                    "why_now": "Konrad's one brief Friday evening off-campus before Monday's DPU spline collision and the sprint to December 1.",
                },
                "value_charge_flip": "boston_exhaustion: cold_legal_vigilance -> warm_chosen_mutual_belonging",
                "active_opposition_and_clock": "Weekend lull before Monday Nov 23 Chen spline session; Tuesday Dec 1 Bern seal lift; December 2 Dorchester bond cliff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "High-stakes courtroom chess can easily tempt a strategist back into enjoying covert dominance; Miriam tests Konrad openly before letting the night soften.",
            "pressure_and_dilemma": "Even in shelter, both know Boston's dual subpoena and Dorchester's 60,000 heating rebates resume at first light.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 until December 1; Konrad leaves Basel's compliance sheet untouched on the pine table.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Paused under Exception #2 until Friday Nov 27 while Nora prepares Monday's spline rebuttal.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active in Boston; Claire is confronting CFO Grant Halvorsen over missing 2025 vouchers tonight.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Rachel prepares her step-three asymmetry charts in Somerville for Monday.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Primed for Monday afternoon's DPU evidentiary session.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Claire faces the December 2 bond default threshold.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Her 4:00 PM Stowe colloquium succeeded cleanly with Prof. Gert supporting in the front row",
                        "Konrad returned home honestly carrying Bern's four unpaid-witness guardrails and zero lingering appetite for covert control",
                    ],
                    "falsely_believes": [
                        "Her Alder Ridge Stowe dataset will remain an undisputed benchmark while Boston lawyers fight over Beacon Grid",
                    ],
                    "hides": [
                        "Zero secrets from Konrad; complete luminous adult devotion",
                    ],
                    "must_not_know": [
                        "That David Chen's New Haven faculty chair just pulled her Beat 1-2 October 15 journal pages from AARC's archive to challenge her benchmark on Monday",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad finally feels the difference between winning a room and belonging inside one",
                    ],
                },
            },
            "cause_and_effect": "Konrad keeps his Bern compliance rules spotless and defeats Meridian's sealed-hotfix gambit in Beat 84 -> Because of that, he returns to Vermont completely unarmored, answering Miriam's candid test truthfully and sharing an unhurried, deeply equal winter night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Fusses tearfully over Konrad's exhaustion without asking any hard questions about his motives.",
                    "original_chosen_reaction": "Shares her Stowe colloquium triumph cleanly, tests Konrad's inner motive honestly first, and only then initiates warm, unhurried adult closeness on completely equal footing.",
                    "new_light_reframe": "Anchors the romance in earned meaning, mutual agency, and zero active triggers on Miriam.",
                    "voice_fingerprint_check": "Warm grounded directness ('Ruth's walnut bread down the aisle', 'not chasing the old Zurich thrill', 'keep your word cleanly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical and psychological release replacing two days of cold Back Bay granite vigilance.",
                    "whole_life_pressure": "Train soot still faint on his wool coat hanging by the stove; Monday morning Boston express looms ahead.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming Miriam's face and wool knit as snow brushes the skylight.",
                        "hearing": "Birch logs settling softly inside the stove; Miriam's unhurried low murmur.",
                        "touch_and_kinesthetics": "Warmth of her palms against his collar and the steady curve of her waist.",
                        "smell": "Birch smoke, roasted rosemary, and warm cedar.",
                        "taste": "Warm cider and the softness of her lips.",
                    },
                    "triggered_memories": ["Beat 16's sunlit ridge overlook when they retired the last artificial compact; feeling how real chosen closeness stays."],
                    "emotions": {"surface_emotion": "deep present warmth", "hidden_underlying_emotion": "quiet awe realizing unrigged meaning outlasts every clever trap he ever engineered"},
                    "needs": ["Rest wholly present beside Miriam through the night before Saturday's calls"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unconditioned trust and zero residual vigilance; deep sensory ease beside the fire.",
                    "whole_life_pressure": "Her Stowe colloquium slides still sit stacked neatly on the desk ready for winter publication formatting.",
                    "sensory_perceptions": {
                        "sight": "Konrad's dark eyes finally softened by hearth glow rather than courtroom fluorescents.",
                        "hearing": "Wet snow ticking softly overhead while the cedar walls hold the heat.",
                        "touch_and_kinesthetics": "His cool fingers warming steadily against her neck, collarbone, and waist.",
                        "smell": "Cold November rain drying off his wool beside rosemary and birch wood.",
                        "taste": "Clean winter warmth on his lips.",
                    },
                    "triggered_memories": ["Beat 70's snowbound cabin evening beside the creased white index card."],
                    "emotions": {"surface_emotion": "luminous unguarded desire", "hidden_underlying_emotion": "fierce quiet joy knowing their closeness requires zero armor from either of them"},
                    "needs": ["Hold Konrad completely away from Boston's noise until sunrise"],
                    "intentions": "Draw him smoothly onto the warm quilt beside the birch stove.",
                    "internal_monologue": "He did not blink when I asked about the old Zurich thrill, and he did not try to flatter me past it. Just an honest man coming home out of the snow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp retired archivist's radar catching an unusual public AARC retrieval timestamp.",
                    "whole_life_pressure": "Ruth went to bed at nine while he finishes cross-checking Meridian's municipal bond insurer trustees by desk lamp.",
                    "sensory_perceptions": {
                        "sight": "An AARC public-access log showing a New Haven faculty request for Miriam's Beat 1-2 October 15 journal exhibit.",
                        "hearing": "Old radiator clinking softly in his Montpelier study.",
                        "touch_and_kinesthetics": "Wool cardigan snug over his stiff left knee.",
                        "smell": "Walnut bread crumbs and chamomile tea.",
                        "taste": "Mild tea.",
                    },
                    "triggered_memories": ["Beat 46 when Miriam entered those Beat 1-2 pages transparently knowing someone might one day try to twist them again."],
                    "emotions": {"surface_emotion": "dry alert disapproval", "hidden_underlying_emotion": "quiet pride knowing Miriam's June Stowe affidavits predated October 15 by four months"},
                    "needs": ["Call Konrad and Miriam early Saturday morning alongside Tobias's clerkship news so they are never blindsided Monday"],
                    "intentions": "Print the AARC access receipt and call Route 12 at 7:45 AM Saturday.",
                    "internal_monologue": "David Chen's New Haven faculty chair pulled Miriam's October fifteenth journal pages from AARC at four o'clock today. Clever, dirty, and completely toothless once Miriam walks into Boston herself.",
                    "offscreen_activity": "Prof. Gert discovers that Dr. David Chen's New Haven faculty chair pulled Miriam's Beat 1-2 October 15 journal entries from the public AARC archive to attack her Stowe benchmark at Monday's DPU session.",
                },
            ],
        },
        "screenplay_beat": {"script": s85},
        "player_handoff": {
            "active_dilemma": "After an honest, unarmored Friday night beside the birch woodstove, Saturday dawn breaks crisp over Route 12 just as Tobias and Prof. Gert ring in with both celebration and a sudden New Haven strike aimed directly at Miriam's Stowe benchmark.",
            "prompt": "Cutting cleanly across a ten-hour-and-thirty-minute overnight fade-to-black into bright Saturday morning at 7:45 AM over toasted walnut bread and Briggs dark Sumatran coffee, how do you greet Tobias's clerkship news and Prof. Gert's warning while honoring Miriam's sovereign choice over her own fieldwork?",
        },
    }
    beats.append((p85, b85))

    # =========================================================================
    # BEAT 86: Sat Nov 21, 2026 - 7:45 AM | Route 12 Cedar Cabin | "The Saturday Packet"
    # 50% crisp HBO Fade-to-Black morning reckoning!
    # Distant Callback #2 (Season 1 Beat 1-2 journal pages & Beat 46/58 June Stowe affidavits).
    # =========================================================================
    p86 = (
        "Cutting cleanly across a ten-hour-and-thirty-minute overnight fade-to-black into crisp snow-dusted Saturday "
        "morning at 7:45 AM inside the Route 12 cedar cabin, I pour two steaming mugs of openly bought Briggs dark "
        "Sumatran coffee beside sliced walnut bread as Miriam sits across the sunlit pine table in her warm flannel "
        "overshirt with clear rested eyes. Tapping speaker cleanly when Prof. Gert and Tobias call jointly from "
        "Montpelier, I congratulate Tobias warmly on his Burlington appellate clerkship offer and listen without "
        "interrupting or trying to shelter Miriam behind glass when Gert reveals what David Chen's New Haven faculty "
        "chair just pulled from the AARC archive."
    )
    s86 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Bright snow light pours across two Briggs coffee mugs and walnut bread. Miriam leans over the speakerphone beside Konrad as Tobias and Prof. Gert call from Montpelier. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "bright_snow_dusted_saturday_dawn_across_pine_table",
                "atmosphere": "lucid_morning_after_clarity_meeting_a_new_boston_provocation",
            },
            cause="Crisp HBO fade-to-black cuts cleanly from hearth warmth into bright Saturday reckoning",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "calm_procedural_readiness -> bright_earned_triumph",
                "social_relational": "offered_burlington_appellate_clerkship_starting_after_boston_audit",
            },
            cause="Tobias earns his Burlington appellate clerkship offer cleanly after his restored Vermont Bar standing",
        ),
        "",
        "TOBIAS (OVER SPEAKER)",
        "Good morning, you two, and forgive the early bell before eight. First, the good news: Burlington's appellate panel offered me the spring clerkship at five o'clock yesterday, and the presiding judge even complimented our Massachusetts public-domain intervention brief. Second, Prof. Gert found something ugly on the public AARC access portal last night that Miriam needs straight from the source.",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Congratulations again, Tobias, though Ruth still says lawyers celebrate too loudly before breakfast. Miriam, listen closely: at four o'clock yesterday, Dr. David Chen's New Haven department chair, who also sits on the advisory board of Meridian's municipal bond insurer, pulled a certified public copy of your Season One October fifteenth and sixteenth Alder Ridge field journal pages from the AARC ethics docket.",
        "They are attaching those pages to a Monday DPU supplemental brief arguing that your seventy-nine-percent Stowe transparent-exit benchmark was designed under the romantic influence of a censured Zurich behavioral strategist, so Massachusetts should reject it as an urban baseline. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_new_haven_stowe_challenge",
            magnitude=75,
            changes={
                "ownership_possession": "chen_new_haven_chair_filed_public_aarc_extract_for_monday_dpu_session",
                "spatial_location": "boston_dpu_electronic_docket_saturday_morning",
                "functional_or_digital_state": "supplemental_challenge_citing_beat_1_2_alder_ridge_journal_pages_to_discredit_miriam_stowe_79_percent_benchmark",
            },
            cause="Chen's New Haven ally pulls Miriam's Beat 1-2 journal pages to try disqualifying her 79% Stowe benchmark before Monday",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "warm_unhurried_sensual_closeness -> razor_unflinching_sovereign_command",
                "knowledge_gained": "chen_new_haven_chair_pulled_beat_1_2_journal_pages_to_attack_stowe_79_percent_benchmark_monday",
            },
            cause="Miriam sees her own Beat 1-2 pages weaponized again and refuses to let anyone fight her scholarship battle for her",
        ),
        "",
        "Miriam sets her mug down calmly, smiling a sharp, entirely unafraid morning smile across the table at Konrad.",
        "",
        "MIRIAM",
        "First, Tobias, I am genuinely thrilled for you; Burlington picked the right clerk. Second, tell New Haven's chair thank you for reading my footnotes so carelessly. Martin Lindqvist already tried that exact projection at AARC in Beat Fifty-Eight, and every single Stowe dairy-coop consent sheet was collected, stamped, and notarized in June 2026, four full months before I ever laid eyes on Konrad Lindner.",
        "And do not even think about asking me to stay safe in Vermont while men in Back Bay debate my fieldwork, Konrad. I am riding the Sunday evening express down to Boston beside you carrying my June Stowe notarized ledger. If Claire Hargrove and David Chen want to test seventy-nine percent in plain daylight, they can ask the anthropologist sitting three feet in front of them.",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "That is the exact answer I bet Ruth two dollars you would give, Miriam. Keep your coffee warm, pack your June affidavits, and I will keep combing Meridian's 2025 Massachusetts bond filings from my zero-dollar chair up here.",
    ])

    b86 = {
        "turn_metadata": {
            "beat_id": 86,
            "scene_title": "The Saturday Packet",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-21T07:45:00Z",
            "in_world_day_label": "Saturday, Nov 21, 2026, 7:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 30 minutes",
            "calendar_check": "Advances monotonically +10h 30m via crisp HBO fade-to-black from Beat 85 (2026-11-20T21:15:00Z) to Saturday, Nov 21, 2026 at 7:45 AM UTC.",
            "why_cut_here": "Cuts cleanly after Tobias's earned Burlington clerkship news, Gert's Distant Callback #2 discovery (New Haven pulling Miriam's Beat 1-2 journal pages), and Miriam's sovereign decision to travel to Boston herself with her June Stowe affidavits.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Chen's New Haven ally wants to disqualify Miriam's 79% Stowe benchmark using Beat 1-2 journal pages before Monday's session; Miriam wants to defend her spotless June 2026 fieldwork in person without letting Konrad shield her.",
                    "what_if_they_fail": "Massachusetts strikes the 79% transparent-exit benchmark, handing Meridian's bond insurer an excuse to demand hidden friction or dump Dorchester onto a 21% billing vendor.",
                    "why_now": "Monday's DPU evidentiary hearing convenes in 54 hours, and New Haven already entered the AARC extract onto the electronic docket.",
                },
                "value_charge_flip": "morning_calm: restful_saturday_sun -> decisive_joint_march_to_boston",
                "active_opposition_and_clock": "Monday Nov 23 2:20 PM DPU evidentiary session (Chen's spline defense + New Haven's Stowe challenge); Prof. Gert honoring his permanent zero-dollar Honorary Senior Fellow status.",
                "someone_behaves_badly": None,
            },
            "core_problem": "David Chen's academic network recycles Martin Lindqvist's Beat 58 smear across state lines, pulling Beat 1-2 journal pages to taint Miriam's transparent Stowe benchmark before Massachusetts regulators.",
            "pressure_and_dilemma": "Bringing Miriam physically into Boston's courtroom crossfire puts her directly under Back Bay press glare, yet leaving her home lets rival academics caricature her work unchallenged.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 until December 1 (10 days remaining).",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Paused under Exception #2 until Friday Nov 27 (6 days remaining).",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Miriam's physical arrival in Boston directly raises pressure on Claire's lineage defense.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Rachel prepares to meet Chen's Monday spline claim alongside Nora and Miriam.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Primed for Monday afternoon's DPU session where Chen's own ally just dragged Miriam into the hearing room.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Miriam bringing her notarized June Stowe ledger directly equips Claire's looming 74% Dorchester retention dilemma.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Tobias earned the Burlington appellate clerkship",
                        "Chen's New Haven chair pulled her Beat 1-2 journal pages from AARC to attack her 79% Stowe benchmark",
                        "Her June 2026 Stowe affidavits predate meeting Konrad by four months",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove coordinated New Haven's AARC extract with David Chen",
                    ],
                    "hides": [
                        "Quiet steady fire excited to test her empirical methodology at urban Massachusetts scale",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove is currently locked in a cold private confrontation with CFO Grant Halvorsen over missing 2025 Zurich vouchers",
                    ],
                    "nested_tom": [
                        "Miriam believes Chen's New Haven ally never actually read the June timestamps on her AARC clearance order",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Chen's New Haven department chair sits on Meridian's municipal bond insurer's advisory board",
                        "Miriam is riding south to Boston Sunday night with her notarized June ledger",
                    ],
                    "falsely_believes": [
                        "Meridian's 2025 bond filings contain only standard municipal insurance boilerplate",
                    ],
                    "hides": [
                        "Dry enjoyment tracking Massachusetts public records cleanly from his unsalaried seat",
                    ],
                    "must_not_know": [
                        "That David Chen will fire his civil counsel next week and hire a federal white-collar defense lawyer",
                    ],
                    "nested_tom": [
                        "Gert believes Ruth is right that nobody in Boston will out-argue Miriam once she lays June 2026 on oak",
                    ],
                },
            },
            "cause_and_effect": "Konrad and Miriam share a grounded Friday night -> Because of that, Saturday dawn brings clear unhurried resolve when Tobias announces his clerkship and Prof. Gert exposes New Haven's Beat 1-2 journal smear, bringing Miriam physically into Boston's Monday hearing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gets upset that Konrad's past is ruining her fieldwork again.",
                    "original_chosen_reaction": "Smiles dryly at New Haven's sloppy footnote reading, cites her June 2026 timestamps cleanly, and announces she is taking Sunday's train to Boston herself.",
                    "new_light_reframe": "Reinforces Miriam's complete zero-trigger agency and honors Beat 58's settled timeline.",
                    "voice_fingerprint_check": "Crisp anthropological iron ('reading my footnotes so carelessly', 'four full months before I ever laid eyes on Konrad', 'ask the anthropologist sitting three feet in front of them').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Delivers a solemn warning about how dangerous Boston politics are.",
                    "original_chosen_reaction": "Teases Tobias about celebrating before breakfast and notes he just won a two-dollar bet with Ruth over Miriam's refusal to stay home.",
                    "new_light_reframe": "Keeps Gert's unsalaried Honorary Senior Fellow warmth authentic and lightly ironic.",
                    "voice_fingerprint_check": "Dry New England wit ('celebrate too loudly before breakfast', 'bet Ruth two dollars', 'zero-dollar chair up here').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep admiration and zero impulse to hover or manage Miriam's response.",
                    "whole_life_pressure": "Briggs dark Sumatran steaming cleanly across the pine planks; Sunday evening tickets south to book.",
                    "sensory_perceptions": {
                        "sight": "Bright snow glare through cedar windows; Miriam's warm flannel sleeves rolled cleanly as she meets his eyes.",
                        "hearing": "Tobias's bright voice announcing Burlington's offer; Gert's dry chuckle over his two-dollar bet.",
                        "touch_and_kinesthetics": "Warm earthenware mug steady in his hand.",
                        "smell": "Toasted walnut bread and dark Sumatran coffee.",
                        "taste": "Rich clean roast.",
                    },
                    "triggered_memories": ["Beat 58 at Alder Ridge when Miriam dismantled Lindqvist's coffee projection cleanly with her June Stowe affidavits."],
                    "emotions": {"surface_emotion": "steady quiet pride", "hidden_underlying_emotion": "deep calm gratitude traveling back into Boston beside his equal partner"},
                    "needs": ["Book two Sunday express tickets south to Boston", "Prepare cleanly for Monday's DPU spline collision"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete rested clarity and fierce professional pride in her June 2026 fieldwork.",
                    "whole_life_pressure": "Needs to email her Monday Alder Ridge undergrad section to cover reading-group notes while she spends the week in Boston.",
                    "sensory_perceptions": {
                        "sight": "Snow bright on the cedar rail; Konrad listening without trying to steer her.",
                        "hearing": "Prof. Gert naming the exact New Haven AARC timestamp.",
                        "touch_and_kinesthetics": "Soft warm flannel over rested shoulders.",
                        "smell": "Coffee and toasted walnut bread.",
                        "taste": "Warm nutty crust.",
                    },
                    "triggered_memories": ["Sitting in Stowe's creamery barn in June 2026 watching dairy farmers sign one-click open opt-out sheets."],
                    "emotions": {"surface_emotion": "crisp unafraid resolve", "hidden_underlying_emotion": "quiet thrill knowing Monday puts her transparent-exit proof right in front of Massachusetts's utilities commission"},
                    "needs": ["Pack her notarized June Stowe binder and travel south with Konrad Sunday evening"],
                    "intentions": "Finish breakfast, email her seminar TA, and pull her June 2026 Stowe affidavits from her study shelf.",
                    "internal_monologue": "They really thought recycling Martin Lindqvist's October fifteenth smear would keep me in Vermont. Let us see how long that brief lasts against June notarized stamps.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine earned confidence from Burlington's offer sharpening his legal coordination.",
                    "whole_life_pressure": "Needs to sign his Burlington clerkship acceptance by Tuesday and still make Friday's Suffolk hearing in Boston.",
                    "sensory_perceptions": {
                        "sight": "Burlington's signed appellate offer sheet resting beside Gert's coffee pot.",
                        "hearing": "Miriam's warm congratulations over speakerphone.",
                        "touch_and_kinesthetics": "Warm wool sweater against crisp Montpelier morning air.",
                        "smell": "Brewed coffee and Ruth's toast.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Beat 42 thinking Walter Penn's bar referral had ruined his clerkship dreams forever."],
                    "emotions": {"surface_emotion": "bright grounded relief", "hidden_underlying_emotion": "fierce loyalty planning to ride down Friday morning for Judge Callahan's Suffolk protective-order lift"},
                    "needs": ["Send Miriam's certified AARC clearance order straight to Daniel Kowalski before Monday"],
                    "intentions": "Scan Beat 59's AARC clearance order for Kowalski right after hanging up.",
                    "internal_monologue": "Burlington clerkship locked, clean bar standing, and now we hand Kowalski Miriam's June timestamps before Monday even starts.",
                    "offscreen_activity": "Tobias transmits certified copies of Miriam's Beat 59 AARC clearance order and June Stowe timestamps to Daniel Kowalski in Boston ahead of Monday's hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s86},
        "player_handoff": {
            "active_dilemma": "Miriam travels south with you carrying her notarized June 2026 Stowe ledger to answer New Haven's recycled Beat 1-2 smear directly, and Monday afternoon brings Dr. David Chen to the DPU witness microphone to defend his April 14 spline.",
            "prompt": "Taking your seat behind the public observer rail at 2:20 PM Monday inside the Boston DPU hearing room beside Miriam while Nora, Rachel Solis, Sarah Alvarez, and Daniel Kowalski sit forward as Dr. David Chen approaches the whiteboard microphone, how do you hold strictly silent inside Bern's unpaid rails and let trg_belmont_attribution_snare collide live with trg_residual_craft_conscience?",
        },
    }
    beats.append((p86, b86))

    # =========================================================================
    # BEAT 87: Mon Nov 23, 2026 - 2:20 PM | Boston DPU Hearing Room | "The Spline Defense"
    # LIVE TRIGGER COLLISION #2: trg_belmont_attribution_snare FIRES x trg_residual_craft_conscience FIRES!
    # Costly Friction: New Haven suspends Nora's spring dissertation defense docket!
    # =========================================================================
    p87 = (
        "Advancing two days, six hours, and thirty-five minutes to 2:20 PM Monday inside the packed Massachusetts DPU "
        "hearing room on Day Five of the Public Evidentiary Audit, I sit completely silent beside Miriam behind the "
        "public rail honoring Bern's unpaid-witness rules to the letter while Miriam's June 2026 notarized Stowe "
        "affidavits already rest stamped on the clerk's blotter neutralizing New Haven's supplemental challenge. "
        "Watching calmly without a single whispered hint as Dr. David Chen takes the witness floor with his defense "
        "counsel to present his April fourteenth spline defense, I let Sarah Alvarez and Nora put one surgical "
        "public-domain question to his econometric pride using zero Suffolk-sealed Elm City columns."
    )
    s87 = "\n".join([
        "INT. MASSACHUSETTS DPU HEARING ROOM - AFTERNOON",
        "",
        "Winter glare hits the dry-erase easel. David Chen adjusts his lapel mic beside his defense counsel.",
        "",
        "DR. DAVID CHEN",
        "Madam Chair, first let me acknowledge Ms. Hale's June 2026 Vermont timestamps kindly entered this morning; fine rural work, simply unscalable to sixty thousand urban Boston apartments. Second, regarding Beacon Grid's April fourteenth commit, let us put sensationalism to bed. The coefficient k equals 0.142 is a standard piecewise winter-weather dropout spline derived directly from Mr. Lindner's own 2024 baseline pages one through six, which Dr. Solis sadly misread from a raw summary log without understanding municipal heating elasticity.",
        "",
        "Nora stands holding Meridian's unsealed 2025 grant white paper.",
        "",
        "NORA",
        "Zero Suffolk-sealed Connecticut columns here, Madam Chair; purely Meridian's public 2025 grant formula. Dr. Chen, if k equals 0.142 models symmetric Massachusetts winter-weather variance, why did you omit the indicator variable from your written brief showing which exact user screen triggers it? Put the exact equation on the easel right now.",
        "",
        "Chen ignores his lawyer's tap, writing his equation on the board. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_belmont_attribution_snare",
            trigger_id="trg_belmont_attribution_snare",
            targets=["npc_david_chen"],
            magnitude=100,
            changes={
                "activation_status": "firing",
                "intensity_level": "full_academic_vanity_ignition_writing_asymmetric_step_three_formula_live_on_stenographic_record",
            },
            cause="Stung by Nora and Rachel questioning his statistical rigor in public, David Chen defies his counsel's tap and writes his April 14 derivation live onto the DPU record",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=75,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "icy_formidable_academic_precision -> exposed_stung_dread",
                "knowledge_gained": "rachel_solis_just_proved_his_live_board_equation_only_triggers_on_step_three_manual_opt_out",
            },
            cause="Chen's pride traps him into writing the exact asymmetric step-three indicator variable before three state commissioners",
        ),
        "",
        "DR. DAVID CHEN",
        "Because elementary notation bores regulators, Nora! Look at the board: delta-hat equals zero-point-one-four-two multiplied by indicator I-sub-three, capturing late-stage winter enrollment hesitation before final account confirmation. Completely standard piecewise threshold modeling, taught in every graduate econometrics seminar in New Haven!",
        "",
        "Rachel Solis rises beside Sarah Alvarez, pointing to the black subscript. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_residual_craft_conscience",
            trigger_id="trg_residual_craft_conscience",
            targets=["npc_rachel_solis"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "surgical_public_refutation_matching_indicator_I_sub_3_to_page_17_friction_cliff",
            },
            cause="Rachel Solis collides directly with Chen's live whiteboard derivation, proving I-sub-three fires strictly on step three of manual opt-out",
        ),
        "",
        "RACHEL SOLIS",
        "Madam Chair, please let the stenographer lock the exact subscript Dr. Chen just wrote: indicator I-sub-three. Weather variance affects enrollment clicks and opt-out clicks symmetrically. In Beacon Grid's production schema, I-sub-three equals zero on enrollment, zero on step one, zero on step two, and turns on EXCLUSIVELY on step three of the manual opt-out confirmation screen, producing a fourteen-point-two-percent cliff matching Martin Lindqvist's page seventeen to four decimal places.",
        "",
        "Press murmur rises as Chen's counsel hands a New Haven notice to the clerk. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "frigid_clear_eyed_fury -> taut_bleak_defiance",
                "social_relational": "new_haven_graduate_committee_formally_suspended_spring_dissertation_defense_docket",
            },
            cause="Chen's counsel counters immediately by entering New Haven's formal suspension of Nora's spring defense docket",
        ),
        "",
        "CLAIRE HARGROVE",
        "Thank you, Dr. Solis; Meridian waives redirect on Dr. Chen completely, and notes for the record that Dr. Chen's New Haven committee just placed Ms. Lindholm's spring defense docket on formal suspension pending audit closure. Now let us see how cleanly Mr. Lindner explains pages one through six when he takes that exact witness chair under Massachusetts oath next Monday at ten AM.",
    ])

    b87 = {
        "turn_metadata": {
            "beat_id": 87,
            "scene_title": "The Spline Defense",
            "location_id": "loc_boston_dpu_hearing_room",
            "in_world_timestamp": "2026-11-23T14:20:00Z",
            "in_world_day_label": "Monday, Nov 23, 2026, 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 6 hours 35 minutes",
            "calendar_check": "Advances monotonically +2d 6h 35m from Beat 86 (2026-11-21T07:45:00Z) to Monday, Nov 23, 2026 at 2:20 PM UTC (Audit Day 5).",
            "why_cut_here": "Cuts right after live Trigger Collision #2 (trg_belmont_attribution_snare fires on Chen's pride x trg_residual_craft_conscience destroys his spline proof via I-sub-three), answered immediately by real institutional pain (Nora's spring PhD defense suspended and Konrad's Nov 30 oath locked).",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "David Chen wants to bury Rachel's checksum behind piecewise-spline jargon and blame Konrad's 2024 baseline; Rachel and Nora want Chen's own pride to expose I-sub-three's asymmetric opt-out cliff on the stenographic record.",
                    "what_if_they_fail": "Chen escapes regulatory liability and paints Beacon Grid's 14% cliff as normal winter variance.",
                    "why_now": "Audit Day 5 evidentiary session with press and commissioners watching live.",
                },
                "value_charge_flip": "chen_credibility: polished_ivy_expert -> exposed_on_stenographic_record (at cost to Nora's PhD docket)",
                "active_opposition_and_clock": "Nora's spring PhD defense formally suspended; Suffolk protective order expires in 4 days (Fri Nov 27); Konrad's Nov 30 subpoena oath in 7 days; Bern's Dec 1 seal lift in 8 days.",
                "someone_behaves_badly": "David Chen ignores his own lawyer's warning to condescend to Nora and Rachel live at the whiteboard, while his allies escalate Nora's committee hold into a formal defense-docket suspension.",
            },
            "core_problem": "David Chen's hubris finally breaks his own spline cover on the public record, yet destroying an Ivy mentor's defense triggers immediate, costly academic retaliation against Nora's doctoral graduation.",
            "pressure_and_dilemma": "Even with Chen publicly exposed, Meridian still needs a proven 74%+ transparent urban enrollment rate before December 2, and Claire Hargrove is sharpening her knife for Konrad's Monday Nov 30 sworn testimony.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 until Dec 1; Chen's live I-sub-three slip raises the odds that Chen will seek a federal criminal proffer before Bern unseals.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Still paused 4 more days under Exception #2; Nora strictly honors Judge Callahan's order using zero Elm City columns even while her PhD defense is suspended.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Hargrove cleanly waives redirect on Chen, distancing Meridian from Chen's collapse while preparing to cross-examine Konrad Nov 30.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "firing",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "LIVE COLLISION #2: Fires publicly as Rachel dismantles Chen's I-sub-three whiteboard subscript with crisp four-decimal proof matching Page 17.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "firing",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "LIVE COLLISION #2: Fires exactly as engineered! Chen's econometrician pride overrides his lawyer's tap and puts I-sub-three on the permanent stenographic record.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Chen's concession that Miriam's June Stowe timestamps are spotless puts fresh weight on testing 79% transparent exit at Boston scale.",
                },
            ],
            "who_knows_what": {
                "npc_david_chen": {
                    "knows": [
                        "His own whiteboard subscript I-sub-three just proved asymmetric opt-out friction on the Massachusetts stenographic record",
                        "Claire Hargrove waived redirect and publicly washed her hands of him",
                    ],
                    "falsely_believes": [
                        "Pressuring Nora's New Haven defense docket will still give him leverage inside Belmont's faculty board",
                    ],
                    "hides": [
                        "Ice-cold panic realizing he needs a Boston federal criminal defense attorney tonight before Bern unseals on December 1",
                    ],
                    "must_not_know": [
                        "That Judge Callahan is about to lift the Suffolk protective order in four days, revealing Meridian's February 2026 Cohort A friction predating April 14",
                    ],
                    "nested_tom": [
                        "Chen believes Konrad engineered that exact whiteboard trap without speaking a single syllable in the room",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "She just disproved a senior New Haven econometrician on the public DPU record using his own ink",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove's cold demeanor means Meridian HR will surely strip her Q4 bonus vest before Thanksgiving",
                    ],
                    "hides": [
                        "Sharp quiet triumph tempered by dread over Meridian's pending Q4 bonus review",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove is already preparing to override HR on Wednesday to protect Rachel's earned pay and invite Miriam and Rachel into an open 72-hour sandbox test",
                    ],
                    "nested_tom": [
                        "Rachel believes Sarah Alvarez's statutory shield is the only reason Meridian did not retaliate before dinner",
                    ],
                },
                "npc_claire_hargrove": {
                    "knows": [
                        "David Chen just buried himself on the stenographic record with I-sub-three",
                        "Miriam's June 2026 Stowe affidavits cleanly survived New Haven's recycled Beat 1-2 smear",
                    ],
                    "falsely_believes": [
                        "CFO Grant Halvorsen's missing 2025 procurement vouchers might still be an innocent bookkeeping delay",
                    ],
                    "hides": [
                        "Growing respect for Rachel Solis's razor statistical composure and deepening alarm over December 2's bond deadline",
                    ],
                    "must_not_know": [
                        "That Grant Halvorsen personally wired $420,000 to Zurich in November 2025",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad knows she respected his silence today while still coming after him hard on Monday November 30",
                    ],
                },
            },
            "cause_and_effect": "Konrad planted trg_belmont_attribution_snare in Beat 83 and Miriam filed her June Stowe affidavits cleanly -> Because of that, Chen's pride overrides his counsel's warning, exposing I-sub-three to Rachel's surgical refutation, while Chen's allies retaliate by suspending Nora's spring dissertation defense.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_david_chen",
                    "obvious_cliche_reaction": "Breaks down sweating and confesses he conspired with Martin Lindqvist.",
                    "original_chosen_reaction": "Brushes off his lawyer's tap with arrogant Ivy impatience ('elementary notation bores regulators'), inadvertently trapping himself with his own clean mathematical subscript I-sub-three.",
                    "new_light_reframe": "Makes his downfall 100% earned through real statistical craft rather than theatrical villainy.",
                    "voice_fingerprint_check": "Crisp academic condescension ('fine rural work', 'elementary notation bores regulators', 'delta-hat equals zero-point-one-four-two').",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Accuses Chen passionately of hurting poor Boston families.",
                    "original_chosen_reaction": "Asks the stenographer calmly to lock the exact subscript I-sub-three and demonstrates symmetry vs. asymmetry in two crisp sentences.",
                    "new_light_reframe": "Turns quantitative precision itself into peak HBO courtroom tension.",
                    "voice_fingerprint_check": "Exact technical steel ('zero on enrollment, zero on step one', 'matching Martin Lindqvist's page seventeen to four decimal places').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere satisfaction seeing pure mathematical daylight dismantle a prestige lie without him uttering a single word outside Bern's compliance rails.",
                    "whole_life_pressure": "Seven days until he sits in that exact witness chair himself under Claire Hargrove's cross-examination.",
                    "sensory_perceptions": {
                        "sight": "Black dry-erase ink spelling I-sub-three; Miriam's hand resting warm and steady on the oak rail beside his.",
                        "hearing": "Rachel's crisp clinical cadence followed by press murmurs.",
                        "touch_and_kinesthetics": "Cool wood of the observer bench.",
                        "smell": "Dry-erase marker fumes and winter coats.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 31 unlocking the 24-page Zurich binder; seeing how a single mathematical tell outlasts every press strategy."],
                    "emotions": {"surface_emotion": "composed quiet vigilance", "hidden_underlying_emotion": "sober concern for Nora absorbing New Haven's formal suspension of her PhD defense"},
                    "needs": ["Support Nora cleanly without offering hollow pep talks", "Watch how Claire Hargrove handles December 2's bond default deadline"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "trg_belmont_attribution_snare firing straight through his lifelong instinct to lecture juniors at a whiteboard.",
                    "whole_life_pressure": "His defense counsel's sharp glare confirms he just turned a civil regulatory dispute into criminal perjury risk.",
                    "sensory_perceptions": {
                        "sight": "Three commissioners writing down I-sub-three in silence; Claire Hargrove shutting her binder.",
                        "hearing": "Rachel Solis reading his own production schema back to him.",
                        "touch_and_kinesthetics": "Slick plastic marker cap slipping slightly against his thumb.",
                        "smell": "Sharp marker alcohol.",
                        "taste": "Bitter bile.",
                    },
                    "triggered_memories": ["Signing the April 14 solo merge at 11:00 PM believing no state regulator would ever read past slide three."],
                    "emotions": {"surface_emotion": "stiff patrician glare", "hidden_underlying_emotion": "sickening realization he has to hire a federal criminal lawyer before December 1"},
                    "needs": ["Leave the hearing room without answering press questions", "Retain Boston federal white-collar counsel tonight"],
                    "intentions": "Step down sharply from the witness chair and confer with defense counsel in the stairwell.",
                    "internal_monologue": "I walked straight onto the board like a first-year assistant professor. Claire just cut me loose, and if Bern unseals on Tuesday I need a federal criminal lawyer by morning.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_residual_craft_conscience glowing with authentic statistical craft.",
                    "whole_life_pressure": "Her Q4 bonus vest ($28,000) is due to clear Meridian payroll review tomorrow afternoon.",
                    "sensory_perceptions": {
                        "sight": "The stenographer's fingers locking I-sub-three onto the official tape.",
                        "hearing": "Claire Hargrove calmly waiving redirect.",
                        "touch_and_kinesthetics": "Warm steadying hand from Sarah Alvarez beside her elbow.",
                        "smell": "Oak room polish.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Her Michigan thesis defense when a hostile reviewer realized her residual proof was airtight."],
                    "emotions": {"surface_emotion": "cool understated poise", "hidden_underlying_emotion": "deep fierce pride knowing nobody in Boston can call her a confused junior analyst ever again"},
                    "needs": ["Watch Meridian HR's Q4 bonus decision tomorrow", "Prepare for Friday's Suffolk protective-order ruling"],
                    "intentions": "Gather her residual graphs beside Sarah Alvarez as the Chair calls afternoon recess.",
                    "internal_monologue": "Zero on enrollment, zero on step one, zero on step two, active exclusively on step three. Say it into the microphone, Dr. Chen.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Steely resolve refusing to flinch at New Haven's defense-docket suspension.",
                    "whole_life_pressure": "Four days until Friday's Suffolk protective-order expiration; spring lease and doctoral graduation now genuinely at risk.",
                    "sensory_perceptions": {
                        "sight": "New Haven's formal suspension letter stamped on the clerk's rail.",
                        "hearing": "Claire Hargrove reading the suspension onto the record smoothly.",
                        "touch_and_kinesthetics": "Steady cool pencil rolled once between her thumb and forefinger.",
                        "smell": "Old oak and dry paper.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Beat 72 in the Back Bay atrium knowing declining Belmont carried a price far steeper than $115,000."],
                    "emotions": {"surface_emotion": "icy unblinking composure", "hidden_underlying_emotion": "sharp real fear that Chen's allies could drag her dissertation into next autumn"},
                    "needs": ["Stay strictly inside Judge Callahan's order until Friday morning at 10:30 AM", "Keep Rachel supported through Thanksgiving week"],
                    "intentions": "Meet Konrad, Miriam, and Rachel on Thanksgiving Eve to prepare for Friday's Suffolk lift.",
                    "internal_monologue": "My spring defense docket is formally suspended, and David Chen just committed mathematical suicide on the whiteboard. Fine. Four more days until Judge Callahan lifts the lid on Elm City.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unhurried presence watching her June 2026 Stowe affidavits stand spotless.",
                    "whole_life_pressure": "Staying with Konrad at a small Cambridge guesthouse through December 1.",
                    "sensory_perceptions": {
                        "sight": "David Chen conceding her June 2026 timestamps in the first fifteen seconds.",
                        "hearing": "Claire Hargrove fixing Monday November 30 on Konrad.",
                        "touch_and_kinesthetics": "Warmth of Konrad's sleeve resting steadily against her forearm.",
                        "smell": "Winter wool and oak.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Beat 58 in Alder Ridge's ethics chamber watching Martin Lindqvist's projection evaporate the same way."],
                    "emotions": {"surface_emotion": "composed alert clarity", "hidden_underlying_emotion": "quiet pride watching Rachel Solis hold the room with zero theatrics"},
                    "needs": ["Offer to demonstrate Stowe's transparent-exit design at Boston scale if Claire actually wants Dorchester warm"],
                    "intentions": "Step out into the corridor beside Konrad and Nora to check on Rachel.",
                    "internal_monologue": "Two minutes into Monday and New Haven's Beat One smear died on contact. Now watch what Claire Hargrove does about December second.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s87},
        "player_handoff": {
            "active_dilemma": "David Chen's pride blew open his own spline defense via I-sub-three on the public DPU record, yet New Haven formally suspended Nora's spring PhD defense and Meridian froze Rachel's $28,000 Q4 bonus vest heading into Thanksgiving Eve.",
            "prompt": "Meeting Miriam, Nora, and Rachel Solis at a quiet Harvard Square cafe at 4:10 PM Wednesday on Thanksgiving Eve as snow flurries drift past the glass and Claire Hargrove walks in alone off the snowy street, how do you hold strictly inside Bern's unpaid boundaries while letting trg_winter_heat_compact put Claire's civic offer straight onto the table?",
        },
    }
    beats.append((p87, b87))

    # =========================================================================
    # BEAT 88: Wed Nov 25, 2026 - 4:10 PM | Harvard Square Cafe (Thanksgiving Eve) | "The Mortgage and the Margin"
    # trg_winter_heat_compact FIRES LIVE! Claire overrides HR for Rachel & proposes open 72h sandbox test!
    # =========================================================================
    p88 = (
        "Advancing two days, one hour, and fifty minutes to 4:10 PM Wednesday on Thanksgiving Eve inside a quiet "
        "Harvard Square cafe as light snow dusts the brick sidewalk, I sit beside Miriam, Nora, and Rachel Solis "
        "listening soberly without glib reassurance as Rachel lays out the real personal toll of Monday's testimony: "
        "Meridian's HR firm placed a freeze on her twenty-eight-thousand-dollar Q4 bonus vest and a Back Bay "
        "consultancy withdrew her job interview this morning. When the cafe door chimes and Claire Hargrove steps "
        "in completely alone wearing a snow-dusted wool coat and holding a single paper cup of black tea, I keep "
        "my posture quiet and strictly uncompensated under Bern's rules while watching her approach Rachel first."
    )
    s88 = "\n".join([
        "INT. HARVARD SQUARE CAFE - LATE AFTERNOON",
        "",
        "Snow drifts past brick storefronts. Rachel folds a rejection email flat beside her teacup as Claire Hargrove enters alone, setting her black tea near the booth. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_harvard_square_cafe",
            magnitude=50,
            changes={
                "lighting": "pale_thanksgiving_eve_snow_glare_outside_warm_cafe_lamps",
                "atmosphere": "unexpected_unguarded_truce_over_dorchester_winter_heat_and_personal_cost",
                "access_security": "public_cambridge_cafe_two_blocks_from_sarah_alvarez_office",
            },
            cause="Claire Hargrove enters alone off snowy Harvard Square to confront Rachel's HR freeze and December 2's bond cliff",
        ),
        "",
        "RACHEL SOLIS",
        "Before you sit down, Ms. Hargrove, Sarah Alvarez is two blocks away and I am recording nothing off-record. Your outside HR counsel froze my twenty-eight-thousand-dollar Q4 earned bonus vest yesterday afternoon citing 'ongoing administrative review,' and a Back Bay modeling firm quietly canceled my December interview this morning. If you walked in here to ask me to soften Monday's transcript, save your tea.",
        "",
        "Claire slides a signed Back Bay payroll override sheet smoothly across the wood toward Rachel without sitting down yet. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "harvard_square_cafe",
                "emotional": "taut_divided_civic_reckoning -> weary_steely_candor",
                "social_relational": "personally_overrode_meridian_hr_to_release_rachel_earned_q4_bonus_review",
            },
            cause="Claire refuses to let Meridian starve an honest whistleblower while facing her own board pressure",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "location": "harvard_square_cafe",
                "emotional": "cool_understated_poise -> startled_guarded_respect",
                "knowledge_gained": "hargrove_personally_overrode_hr_freeze_on_her_q4_bonus_vest",
            },
            cause="Rachel receives Claire's signed payroll override verifying Hargrove is not waging petty financial war against her family",
        ),
        "",
        "CLAIRE HARGROVE",
        "Read the top signature before you throw me back into the snow, Dr. Solis. I found out about outside HR's freeze at nine o'clock this morning and overrode it personally before lunch; your earned Q4 review clears payroll Monday, with a clean copy already emailed to Sarah Alvarez. Whatever fight we finish on December first, my firm does not starve an honest statistician's mother over Christmas.",
        "Now let me tell all four of you why I came alone on Thanksgiving Eve. Meridian's bond insurer refused to blink after Monday's whiteboard collapse. Unless we put a publicly audited, zero-friction enrollment simulation onto the DPU docket showing at least seventy-four-percent retention before December second, Dorchester's sixty thousand households drop into a twenty-one-percent private billing vendor next week. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_winter_heat_compact",
            trigger_id="trg_winter_heat_compact",
            targets=["npc_claire_hargrove"],
            magnitude=100,
            changes={
                "activation_status": "firing",
                "intensity_level": "full_civic_conscience_fire_inviting_open_public_sandbox_test_at_k_0_000",
            },
            cause="Claire Hargrove refuses hidden patches and proposes an open DPU public-record 72-hour sandbox stress test pairing stripped Beacon Grid (k = 0.000) with Miriam's 79% transparent-exit protocol",
        ),
        "So here is my open-record proposition, Ms. Hale, Dr. Solis, Ms. Lindholm, with Mr. Lindner sitting strictly as an unpaid silent observer so Bern cannot touch him: Saturday afternoon at the Boston Public Library civic annex, under Daniel Kowalski's docket eye, we strip k down to zero-point-zero-zero-zero, pair it with Ms. Hale's plain-language Stowe exit notice, and run a live urban stress test on Dorchester's real historical profiles.",
        "",
        "Miriam leans forward slightly, her clear steady gaze meeting Claire's completely as an equal.",
        "",
        "MIRIAM",
        "On one strict condition, Ms. Hargrove: zero Meridian NDA over the results, whether the simulation lands at eighty percent or sixty-two percent. Every row goes straight onto the open Massachusetts DPU docket Saturday night. And do not pretend Saturday makes us allies before Monday's subpoena.",
        "",
        "CLAIRE HARGROVE",
        "Zero NDA, every row public, and do not worry about false warmth, Ms. Hale. Monday morning at ten AM I am still putting Mr. Lindner under oath on his 2024 Swiss pages without pulling a single punch. Thank you for the tea, Dr. Solis. See you all Friday at Suffolk Superior Court first.",
    ])

    b88 = {
        "turn_metadata": {
            "beat_id": 88,
            "scene_title": "The Mortgage and the Margin",
            "location_id": "loc_harvard_square_cafe",
            "in_world_timestamp": "2026-11-25T16:10:00Z",
            "in_world_day_label": "Wednesday, Nov 25, 2026, 4:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 1 hour 50 minutes",
            "calendar_check": "Advances monotonically +2d 1h 50m from Beat 87 (2026-11-23T14:20:00Z) to Wednesday, Nov 25, 2026 at 4:10 PM UTC (Thanksgiving Eve).",
            "why_cut_here": "Cuts cleanly after Claire overrides Meridian HR to protect Rachel's $28,000 Q4 bonus vest and fires trg_winter_heat_compact by proposing an open, zero-NDA Saturday sandbox test at k = 0.000 while warning she will still cross-examine Konrad mercilessly Monday morning.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Hargrove wants an honest, publicly audited urban test of Miriam's transparent-exit design to save Dorchester's 60,000 winter rebates without hidden friction; Rachel and Miriam want zero retaliation and zero corporate NDA strings.",
                    "what_if_they_fail": "Dorchester's bond line defaults on December 2 and 45,000 families drop into a predatory 21% billing vendor.",
                    "why_now": "Thanksgiving Eve leaves just seven days until December 2's bond cliff and two days until Judge Callahan's Friday Suffolk ruling.",
                },
                "value_charge_flip": "hargrove_character: polished_corporate_adversary -> formidable_civic_realist_caught_between_board_and_conscience",
                "active_opposition_and_clock": "Friday Nov 27 Judge Callahan's 10-day Suffolk order expiration; Saturday Nov 28 open BPL sandbox test; Monday Nov 30 Konrad's subpoena oath; Tuesday Dec 1 Bern seal lift; Wednesday Dec 2 bond cliff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Meridian's outside HR and industry whispers punish Rachel financially even under Chapter 149, while Claire Hargrove realizes her only honest shot at saving Dorchester's heat requires inviting her own courtroom opponents to test Beacon Grid at k = 0.000.",
            "pressure_and_dilemma": "Collaborating on an open Saturday sandbox risks looking cozy before Monday's adversarial cross-examination, yet refusing leaves 60,000 Dorchester households exposed to December's bond default.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 for 6 more days until Tuesday Dec 1.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Paused under Exception #2 for 2 more days until Friday morning's Suffolk ruling.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Claire keeps her Nov 30 cross-examination blade sharp while refusing to hide behind a silent hotfix.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Claire's payroll override honors Rachel's family-risk calculus without trying to buy her silence.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Active after firing Monday; Chen is quietly consulting federal white-collar defense counsel offscreen.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "FIRES LIVE! Claire chooses a zero-NDA open Saturday sandbox test pairing k = 0.000 with Miriam's transparent Stowe protocol while honoring Hard Invariant #1 (ruthless Monday oath cross-examination).",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "She personally overrode outside HR to protect Rachel's $28,000 Q4 bonus review",
                        "Miriam, Rachel, and Nora agreed to an open zero-NDA Saturday sandbox test at Boston Public Library",
                    ],
                    "falsely_believes": [
                        "Meridian CFO Grant Halvorsen's irritation over her HR override is merely short-term risk aversion",
                    ],
                    "hides": [
                        "Deep quiet exhaustion carrying both Dorchester's heating rebates and a growing suspicion about Meridian's missing 2025 Zurich vouchers",
                    ],
                    "must_not_know": [
                        "That Friday's Suffolk lift will expose Elm City's February 2026 Cohort A friction, proving Halvorsen licensed Zurich code four months before Claire even joined Meridian",
                    ],
                    "nested_tom": [
                        "Hargrove believes Miriam respects straight combat far more than corporate politeness",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "Claire Hargrove personally overrode HR's Q4 bonus freeze with a copy sent straight to Sarah Alvarez",
                        "Saturday's Boston Public Library sandbox will test Beacon Grid cleanly at k = 0.000",
                    ],
                    "falsely_believes": [
                        "Meridian's leadership shares Claire's willingness to run an open-record urban test",
                    ],
                    "hides": [
                        "Immense physical relief knowing her mother's December bills and Somerville mortgage are safe",
                    ],
                    "must_not_know": [
                        "That Grant Halvorsen will move to fire Claire Hargrove once Saturday's open sandbox succeeds",
                    ],
                    "nested_tom": [
                        "Rachel believes Claire Hargrove is genuinely fighting to save the civic program she believed she joined",
                    ],
                },
            },
            "cause_and_effect": "David Chen's Monday collapse leaves Meridian's bond insurer unmoved -> Because of that, trg_winter_heat_compact fires on Thanksgiving Eve, driving Claire Hargrove to override HR's bonus freeze on Rachel and propose an open zero-NDA Saturday sandbox test of Miriam's transparent-exit design.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Suddenly switches sides completely and apologizes for ever opposing Konrad.",
                    "original_chosen_reaction": "Overrides HR cleanly for Rachel's family, sets up a zero-NDA open Saturday sandbox to save Dorchester's heat, and calmly promises to show Konrad zero mercy on Monday's witness stand.",
                    "new_light_reframe": "Maintains peak HBO prestige tension where shared civic integrity coexists with ruthless courtroom conflict.",
                    "voice_fingerprint_check": "Crisp unsentimental balance ('my firm does not starve an honest statistician's mother', 'zero NDA, every row public', 'without pulling a single punch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet respect recognizing Claire Hargrove as the rarest kind of adversary: one whose pride actually answers to public truth.",
                    "whole_life_pressure": "Staying strictly silent and unpaid during Saturday's sandbox so Bern's compliance office has zero foothold.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes melting on Claire's wool shoulders; the signed payroll override resting before Rachel.",
                        "hearing": "Miriam's crisp zero-NDA condition met immediately by Claire's candid Monday warning.",
                        "touch_and_kinesthetics": "Warm ceramic cup steady between his palms.",
                        "smell": "Black tea, wet wool, and baked cinnamon.",
                        "taste": "Plain warm tea.",
                    },
                    "triggered_memories": ["Beat 68 in Montpelier noticing the genuine civic pride underneath Claire's prosecutorial armor."],
                    "emotions": {"surface_emotion": "composed observant gravity", "hidden_underlying_emotion": "real relief seeing Rachel's mortgage margin protected before Thanksgiving"},
                    "needs": ["Attend Friday morning's Suffolk Superior Court ruling beside Nora and Tobias", "Keep strictly silent inside Bern's compliance rules during Saturday's sandbox"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact overriding corporate defensiveness; genuine former-AG revulsion at starving a whistleblower.",
                    "whole_life_pressure": "Cold snowy drive back to Back Bay where CFO Grant Halvorsen left two sharp voicemails about her HR override.",
                    "sensory_perceptions": {
                        "sight": "Rachel's startled relief reading the payroll signature; Miriam's steady unblinking parity.",
                        "hearing": "Snow hiss outside as cafe doors open and close.",
                        "touch_and_kinesthetics": "Warm paper tea cup steadying cold fingers.",
                        "smell": "Bergamot tea and wet wool.",
                        "taste": "Sharp black tea.",
                    },
                    "triggered_memories": ["Signing consumer heating relief checks during the 2021 Boston cold snap."],
                    "emotions": {"surface_emotion": "cool unsentimental command", "hidden_underlying_emotion": "lonely weariness realizing her own board co-founder may not want clean daylight at all"},
                    "needs": ["Survive Friday's Suffolk protective-order hearing", "Prove zero-friction enrollment clears 74% Saturday so Dorchester stays warm"],
                    "intentions": "Step back out into the Harvard Square flurries and prepare Meridian's Suffolk opposition brief.",
                    "internal_monologue": "Rachel's bonus is safe and Saturday's test is locked in plain daylight. Now let us see what Judge Callahan decides Friday morning about Connecticut.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Enormous knot loosening across her shoulders without lowering her empirical guard.",
                    "whole_life_pressure": "Cooking Thanksgiving dinner tomorrow in Somerville with her mother.",
                    "sensory_perceptions": {
                        "sight": "Claire's crisp ink signature on the Meridian payroll override sheet.",
                        "hearing": "Claire confirming a copy already went to Sarah Alvarez.",
                        "touch_and_kinesthetics": "Warmth returning to her fingers around her teacup.",
                        "smell": "Cinnamon pastry and snow air.",
                        "taste": "Warm herbal tea.",
                    },
                    "triggered_memories": ["Staring at her mortgage statement at 2:00 AM Tuesday wondering if honesty would cost her house."],
                    "emotions": {"surface_emotion": "measured guarded respect", "hidden_underlying_emotion": "profound human gratitude mixed with eager excitement to run Saturday's k = 0.000 test cleanly"},
                    "needs": ["Verify the payroll override with Sarah Alvarez", "Build Saturday's open Dorchester simulation pipeline cleanly"],
                    "intentions": "Forward a photo of the override sheet to Sarah Alvarez and outline Saturday's data specs with Miriam and Nora.",
                    "internal_monologue": "Twenty-eight thousand back on payroll, zero strings, and she wants to test k equals zero in public. Maybe Boston still has a few adults left.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Clear scholarly focus welcoming an honest urban test of her Stowe open-exit framework.",
                    "whole_life_pressure": "Sharing a quiet Thanksgiving meal tomorrow with Konrad and Nora at the small Cambridge guesthouse.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove stepping back out into white flurries completely alone.",
                        "hearing": "Rachel exhaling softly over the payroll sheet.",
                        "touch_and_kinesthetics": "Warm wool scarf draped across her lap.",
                        "smell": "Tea and snow.",
                        "taste": "Crisp apple cider.",
                    },
                    "triggered_memories": ["Beat 19 in the Alder Ridge parlor hearing why honest anti-coercion proof matters more than winning an argument."],
                    "emotions": {"surface_emotion": "steady bright resolve", "hidden_underlying_emotion": "respect for Claire owning both her decency and her courtroom edge cleanly"},
                    "needs": ["Format Stowe's bilingual plain-language exit prompt for Dorchester's urban simulation Saturday"],
                    "intentions": "Sketch the zero-friction urban prompt schema beside Rachel and Nora before heading back through the snow.",
                    "internal_monologue": "No NDA, every row public. Let us see what sixty thousand Dorchester households actually choose when nobody rigs the third screen.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet admiration seeing Claire protect Rachel's margin while keeping her own eyes locked on Friday's Suffolk ruling.",
                    "whole_life_pressure": "Forty-two hours until Judge Callahan's 10-day Suffolk protective order expires.",
                    "sensory_perceptions": {
                        "sight": "The payroll override resting beside Rachel's cup.",
                        "hearing": "Claire mentioning Friday morning at Suffolk Superior Court.",
                        "touch_and_kinesthetics": "Warmth of her coat collar against her chin.",
                        "smell": "Warm coffee and winter snow.",
                        "taste": "Rich espresso.",
                    },
                    "triggered_memories": ["Beat 82 apologizing to Rachel in Sarah Alvarez's office; relieved Rachel's family budget just cleared."],
                    "emotions": {"surface_emotion": "alert dry focus", "hidden_underlying_emotion": "keen anticipation for Friday morning at 10:30 AM when Elm City's forty blacked-out columns finally unlock"},
                    "needs": ["Prepare her clean public-interest filing for Judge Callahan's Friday morning ruling"],
                    "intentions": "Coordinate with Tobias for his early Friday arrival from Vermont ahead of Suffolk Superior Court.",
                    "internal_monologue": "Rachel's mortgage is safe, Saturday's sandbox is set, and Friday at ten-thirty Judge Callahan rules on Elm City. Two days left.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s88},
        "player_handoff": {
            "active_dilemma": "Claire Hargrove overrode HR to protect Rachel's earned Q4 bonus vest and triggered an open zero-NDA Saturday sandbox test at k = 0.000; now Friday morning, November 27 brings the exact Day-10 expiration of Judge Callahan's Suffolk Superior Court protective order over Elm City's Connecticut FOIA columns.",
            "prompt": "Standing inside Suffolk Superior Court's granite corridor at 10:30 AM Friday beside Nora, Tobias (down from Vermont for the ruling), and Daniel Kowalski as Judge Callahan denies Meridian's extension motion and lifts the ten-day seal, how do you react as trg_open_denominator_compact unsuppresses and Nora opens Elm City's Cohort A refusal table right in front of Claire Hargrove?",
        },
    }
    beats.append((p88, b88))

    return beats


def build_beats_89_to_92() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 89-92 (Episode 3: The Suffolk Lift & The Unpaid Witness)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 89: Fri Nov 27, 2026 - 10:30 AM | Suffolk Superior Court Corridor | "Judge Callahan's Gavels"
    # Exact Day 10 Expiration! trg_open_denominator_compact UNSUPPRESSES & FIRES LIVE!
    # =========================================================================
    p89 = (
        "Advancing one day, eighteen hours, and twenty minutes to 10:30 AM Friday, November twenty-seventh inside the "
        "granite corridor outside Judge Callahan's Suffolk Superior Court session on the exact tenth day of Meridian's "
        "temporary protective order, I stand quietly behind the rail beside Miriam, Tobias (down from Vermont ahead "
        "of his Burlington start), and Daniel Kowalski as Judge Callahan denies Meridian's extension motion from the "
        "bench and orders Elm City Credit Cooperative's forty redacted refusal columns unsealed on public-interest "
        "grounds. Watching without steering Nora by a single syllable as she breaks the certified seal across the "
        "courthouse bench right in front of Claire Hargrove, I wait as her eyes lock onto Cohort A's February 2026 "
        "deployment timestamp."
    )
    s89 = "\n".join([
        "INT. SUFFOLK SUPERIOR COURT GRANITE CORRIDOR - MORNING",
        "",
        "Cold sun glints off brass doors. Judge Callahan's stamped unsealing order rests beside Elm City's open binder as Nora scans Cohort A across the granite bench. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_suffolk_protective_order",
            magnitude=75,
            changes={
                "functional_or_digital_state": "expired_day_10_extension_denied_by_judge_callahan_unsealing_all_40_elm_city_opt_out_columns",
            },
            cause="Judge Callahan denies Meridian's extension request on Day 10, ruling municipal utility refusal denominators cannot hide behind trade-secret claims",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_denominator_compact",
            trigger_id="trg_open_denominator_compact",
            targets=["npc_nora"],
            magnitude=100,
            changes={
                "activation_status": "suppressed -> active",
                "intensity_level": "unsuppressed_and_firing_exposing_february_2026_cohort_a_friction_predating_chen",
            },
            cause="Exception #2 (Suffolk 10-day protective order) expires cleanly; trg_open_denominator_compact reactivates and fires as Nora audits Elm City's unredacted columns in public",
        ),
        "",
        "NORA",
        "Judge Callahan just wrote the cleanest sentence of the month: public utility opt-out denominators cannot hide behind commercial trade secrets. Now stop everything and look at column twelve of Elm City's unredacted ledger, Ms. Hargrove, because David Chen did NOT bring Zurich's code into Meridian Civic Labs.",
        "Cohort B shows Chen's fourteen-point-two-percent cliff starting April fifteenth. Look two inches left at Cohort A, deployed in New Haven on February third, 2026, ten full weeks BEFORE David Chen's April fourteenth solo merge: a nine-point-four-percent step-three opt-out dropout spike stamped straight off 'Zurich Legacy Opt-Out Module version two-point-four.' Someone inside Meridian's executive office licensed Martin Lindqvist's code in late 2025, four months before you ever left the Attorney General's office. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "suffolk_superior_court_corridor",
                "emotional": "taut_bleak_defiance -> electrified_surgical_revelation",
                "knowledge_gained": "elm_city_cohort_a_february_3_2026_proves_meridian_executive_licensed_zurich_module_months_before_chen",
            },
            cause="Nora uncovers February 2026 Cohort A friction proving Meridian's executive board imported Zurich code before David Chen's April 14 merge",
        ),
        "",
        "Claire Hargrove stares at the February third date line, every trace of courtroom polish turning flint-cold. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=75,
            changes={
                "location": "suffolk_superior_court_corridor",
                "emotional": "weary_steely_candor -> ice_cold_betrayed_dread",
                "knowledge_gained": "meridian_cfo_grant_halvorsen_missing_november_2025_vouchers_match_february_2026_zurich_deployment",
            },
            cause="Claire realizes her co-founder CFO Grant Halvorsen licensed Zurich's code four months before recruiting her from the Attorney General's office",
        ),
        "",
        "CLAIRE HARGROVE",
        "February third. That explains why two November 2025 procurement vouchers vanished from our Back Bay vault before my two o'clock board call last Thursday, and why Dr. Lukas Meier's Bern server subpoena asked for logs dating back to November 2025 instead of April.",
        "Do not look at me with pity, Mr. Marsh. My co-founder and Chief Financial Officer, Grant Halvorsen, recruited me out of the Attorney General's office in March promising Meridian ran clean American software. Four days from now Bern's grand-jury seal lifts on December first, and if Grant signed a Zurich wire in November 2025, my entire partnership blows sky-high.",
        "",
        "Tobias glances from the stamped Suffolk unsealing order to Daniel Kowalski.",
        "",
        "TOBIAS",
        "And notice what that does to tomorrow's Boston Public Library sandbox, Ms. Hargrove. If Halvorsen signed a 2025 Zurich license before you ever walked through Meridian's door, he is NOT going to let you put an open seventy-four-percent zero-friction proof onto the Massachusetts docket quietly.",
        "",
        "CLAIRE HARGROVE",
        "Let Grant try to stop tomorrow's sandbox. Until a majority board vote strips my bar appearance, I am still Meridian's General Counsel, and sixty thousand Dorchester kitchens are not paying for my co-founder's 2025 wire. Tomorrow at two PM, Copley Square, every row public.",
    ])

    b89 = {
        "turn_metadata": {
            "beat_id": 89,
            "scene_title": "Judge Callahan's Gavels",
            "location_id": "loc_suffolk_court_corridor",
            "in_world_timestamp": "2026-11-27T10:30:00Z",
            "in_world_day_label": "Friday, Nov 27, 2026, 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 18 hours 20 minutes",
            "calendar_check": "Advances monotonically +1d 18h 20m from Beat 88 (2026-11-25T16:10:00Z) to Friday, Nov 27, 2026 at 10:30 AM UTC (exact Day 10 expiration of Judge Callahan's Nov 17 Suffolk order).",
            "why_cut_here": "Cuts right after Judge Callahan lifts the Suffolk order, trg_open_denominator_compact unsuppresses and fires live, and Nora exposes Elm City's February 2026 Cohort A friction pointing straight at Meridian CFO Grant Halvorsen's November 2025 wire.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants Elm City's forty columns audited publicly after ten days of legal silence; Claire Hargrove wants to know who truly brought Zurich code into Meridian before she joined.",
                    "what_if_they_fail": "Meridian pins everything falsely on David Chen while CFO Grant Halvorsen conceals the real November 2025 Zurich licensing wire until Bern blows up the firm.",
                    "why_now": "Exact Day 10 expiration of Suffolk's protective order, just four days before Bern's December 1 grand-jury seal lifts.",
                },
                "value_charge_flip": "meridian_conspiracy: rogue_advisor_david_chen -> executive_founder_grant_halvorsen_2025_wire",
                "active_opposition_and_clock": "4 days until Bern's December 1 seal lift; 5 days until December 2's Dorchester bond default cliff; Grant Halvorsen preparing board retaliation.",
                "someone_behaves_badly": None,
            },
            "core_problem": "David Chen was not the original importer: Elm City's unsealed February 2026 Cohort A proves Meridian CFO Grant Halvorsen brought Zurich's friction module into Boston four months before recruiting Claire Hargrove as his clean former-AG shield.",
            "pressure_and_dilemma": "Claire realizes her own co-founder used her spotless Attorney General pedigree as regulatory camouflage; moving forward with Saturday's open sandbox now risks triggering an all-out board war inside Meridian.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 for 4 more days; Nora's Feb 2026 discovery explains why Meier's Bern server subpoena demanded November 2025 logs.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "UNSUPPRESSED & FIRING LIVE! Judge Callahan denies Meridian's extension on exact Day 10, terminating Exception #2 cleanly; Nora audits Elm City's 40 columns on the spot and uncovers Cohort A's Feb 3, 2026 friction.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Intensifies sharply as Claire realizes Meridian's entire 2025 executive lineage is compromised.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Elm City's Cohort A validates Rachel's Q3 checksum as part of a deeper multi-month Meridian pattern.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Active; Chen's spline defense collapses further as February 2026 Cohort A proves Zurich friction existed before his April 14 merge.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Holds Claire firmly committed to Saturday's Copley Square zero-friction sandbox despite looming board rebellion from Grant Halvorsen.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Judge Callahan unsealed Elm City's 40 columns cleanly",
                        "Cohort A proves Zurich Legacy Opt-Out Module v2.4 was deployed February 3, 2026, ten weeks before David Chen's April 14 merge",
                        "Her co-founder CFO Grant Halvorsen hid November 2025 procurement vouchers matching Bern's subpoena date window",
                    ],
                    "falsely_believes": [
                        "She still holds enough board credibility to keep Grant Halvorsen from stripping her litigation authority before Tuesday",
                    ],
                    "hides": [
                        "Cold furious humiliation realizing Grant Halvorsen hired her out of the AG's office to launder his 2025 Zurich code behind her reputation",
                    ],
                    "must_not_know": [
                        "That Grant Halvorsen is already polling Meridian's outside investors for an emergency Monday board vote to fire her",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad sees immediately that she was recruited as institutional window dressing",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Her Elm City FOIA columns are legally unsealed on the public record",
                        "Meridian deployed Zurich friction in February 2026 before David Chen's April 14 commit",
                    ],
                    "falsely_believes": [
                        "Exposing Halvorsen's executive involvement will force New Haven to lift her dissertation hold immediately",
                    ],
                    "hides": [
                        "Razor exhilaration watching ten days of silence break open into the true corporate conspiracy",
                    ],
                    "must_not_know": [
                        "That David Chen will resign from New Haven entirely next week, dissolving her doctoral committee right before graduation",
                    ],
                    "nested_tom": [
                        "Nora believes Claire Hargrove is genuinely horrified to discover her own co-founder betrayed her",
                    ],
                },
            },
            "cause_and_effect": "Judge Callahan's 10-day Suffolk protective order expires -> Because of that, trg_open_denominator_compact reactivates and fires live, revealing February 2026 Cohort A friction that exposes CFO Grant Halvorsen's November 2025 Zurich license and turns Claire's corporate defense into an internal board war.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Denies the February date angrily and accuses Nora of forging Connecticut records.",
                    "original_chosen_reaction": "Connects February 3 instantly to the missing November 2025 vouchers and Bern's subpoena window, rejects Tobias's pity coldly, and commits to Saturday's Copley Square sandbox anyway.",
                    "new_light_reframe": "Elevates Claire's tragedy into true prestige drama: a sharp former prosecutor discovering she was recruited as prestige camouflage.",
                    "voice_fingerprint_check": "Flint-cold candor ('Do not look at me with pity, Mr. Marsh', 'my entire partnership blows sky-high', 'every row public').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear recognition of an institutional pattern he knows intimately from Basel and Zurich: clean reputations recruited to shield dirty code.",
                    "whole_life_pressure": "Three days until his own Monday morning sworn testimony under Claire's cross-examination.",
                    "sensory_perceptions": {
                        "sight": "Claire's flint stillness staring at February third; Nora's unsealed forty-column printout spread wide on granite.",
                        "hearing": "Courthouse footsteps echoing past brass courtroom doors.",
                        "touch_and_kinesthetics": "Cold granite rail under his hand.",
                        "smell": "Floor wax and crisp November air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 18 in Alder Ridge's parlor learning Basel co-funded Zurich from 2021-2024; recognizing the exact shock of institutional betrayal on Claire's face."],
                    "emotions": {"surface_emotion": "grave silent lucidity", "hidden_underlying_emotion": "sharp respect watching Claire refuse to run from her co-founder's treachery"},
                    "needs": ["Observe Saturday's BPL sandbox silently inside Bern's compliance wall", "Prepare calmly for Claire's Monday morning cross-examination"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause and trg_winter_heat_compact locking together inside cold personal betrayal.",
                    "whole_life_pressure": "Her $2M Meridian equity stake and eight-year former-AG reputation sit directly inside the blast radius of December 1.",
                    "sensory_perceptions": {
                        "sight": "Column twelve's crisp February 3, 2026 timestamp staring up off Nora's page.",
                        "hearing": "Tobias warning that Halvorsen will try to kill tomorrow's sandbox.",
                        "touch_and_kinesthetics": "Ice-cold leather briefcase handle clamped tight in her grip.",
                        "smell": "Granite dust and winter air.",
                        "taste": "Dry metallic shock.",
                    },
                    "triggered_memories": ["Grant Halvorsen shaking her hand in March promising Meridian would never touch European dark patterns."],
                    "emotions": {"surface_emotion": "flint-cold composure", "hidden_underlying_emotion": "scalding betrayal realizing her co-founder bought her bar pedigree as a human shield"},
                    "needs": ["Lock Saturday's zero-friction sandbox onto the DPU record before Halvorsen can convene an emergency board vote"],
                    "intentions": "Stride straight back to Back Bay to secure Beacon Grid's sandbox staging logs before Halvorsen locks her out.",
                    "internal_monologue": "November 2025. Four months before he hired me out of the AG's office. Grant used my name to buy Boston's trust, and Tuesday morning Bern puts his wire on the front page.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact surging cleanly after ten days of legal restraint.",
                    "whole_life_pressure": "Her New Haven spring PhD defense remains suspended until Massachusetts closes the audit.",
                    "sensory_perceptions": {
                        "sight": "Forty unredacted columns finally free of black trade-secret bars.",
                        "hearing": "Claire naming CFO Grant Halvorsen aloud.",
                        "touch_and_kinesthetics": "Crisp cold paper edges under her thumbs.",
                        "smell": "Courthouse varnish and fresh photocopier ink.",
                        "taste": "Sharp espresso.",
                    },
                    "triggered_memories": ["Beat 65 laying the blacked-out Elm City binder onto Montpelier's oak table eleven days ago."],
                    "emotions": {"surface_emotion": "razor analytical triumph", "hidden_underlying_emotion": "chilled sympathy seeing Claire realize her own partner betrayed her"},
                    "needs": ["Enter Elm City's unredacted Cohort A table onto the DPU docket immediately via Daniel Kowalski"],
                    "intentions": "Hand Daniel Kowalski the certified unsealed sheets for immediate DPU filing and prepare for tomorrow's BPL sandbox.",
                    "internal_monologue": "February third, 2026. David Chen was only the second pair of hands on Zurich's code. Now let us see what happens when Basel opens its 2025 wires on Tuesday.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Appellate clarity foreseeing Halvorsen's imminent corporate counter-stroke.",
                    "whole_life_pressure": "Driving back north to Vermont tomorrow morning to finalize his Burlington housing before returning Monday for Konrad's testimony.",
                    "sensory_perceptions": {
                        "sight": "Judge Callahan's crisp black ink stamp across the unsealing order.",
                        "hearing": "Claire refusing pity without blinking.",
                        "touch_and_kinesthetics": "Warmth of his winter scarf against the courthouse draft.",
                        "smell": "Winter wool and stone.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 55 watching Trustee Arthur Caldwell's face go rigid when 2019 hit the open record."],
                    "emotions": {"surface_emotion": "steady trial alertness", "hidden_underlying_emotion": "quiet worry over how ruthless Grant Halvorsen will turn before Tuesday"},
                    "needs": ["Make sure Daniel Kowalski gets Elm City's Cohort A filed onto the DPU docket before 5:00 PM"],
                    "intentions": "Walk straight over to the DPU clerk's desk with Nora and Kowalski.",
                    "internal_monologue": "A CFO facing a Bern criminal subpoena does not go quietly into Tuesday. Claire just stepped straight into her own board's crosshairs.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s89},
        "player_handoff": {
            "active_dilemma": "Judge Callahan lifted Suffolk's protective order, reactivating trg_open_denominator_compact and exposing February 2026 Cohort A friction tied to Meridian CFO Grant Halvorsen's hidden November 2025 Zurich wire; now Saturday evening brings the decisive Copley Square zero-friction sandbox test.",
            "prompt": "Sitting silently behind the public-docket table inside the Boston Public Library civic annex at 7:45 PM Saturday during a November snowstorm while Miriam, Rachel Solis, Nora, and Claire Hargrove finish running Beacon Grid at k = 0.000 against Dorchester's profiles, how do you meet the 78.6% result and Claire's cold board-pressure warning ahead of Monday's oath?",
        },
    }
    beats.append((p89, b89))

    # =========================================================================
    # BEAT 90: Sat Nov 28, 2026 - 7:45 PM | Boston Public Library Civic Annex | "Zero Friction"
    # 78.6% Zero-Friction Breakthrough! Someone behaves badly: Halvorsen board threat -> Claire's cold Monday warning.
    # =========================================================================
    p90 = (
        "Advancing one day, nine hours, and fifteen minutes to 7:45 PM Saturday inside a tall lamp-lit civic seminar "
        "room off Boston Public Library's Copley Square annex while thick wet snow blows past arched windows, I keep "
        "my chair three paces back from the worktable with my hands folded cleanly off every keyboard and zero "
        "consulting remarks spoken aloud, honoring Bern's compliance rules completely while Miriam, Rachel Solis, "
        "Nora, and Claire Hargrove close out the open-record Dorchester heating-rebate stress test under Daniel "
        "Kowalski's docket eye. Meeting Claire's gaze calmly when the final 78.6-percent zero-friction tally prints "
        "onto the public docket and her phone vibrates sharply with an emergency Back Bay board directive from "
        "CFO Grant Halvorsen, I accept her stark warning about Monday morning's witness stand without flinching."
    )
    s90 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - NIGHT",
        "",
        "Heavy snow streaks arched glass. Rachel taps enter as clean green summary rows print across Daniel Kowalski's open DPU docket ledger. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_bpl_civic_annex",
            magnitude=50,
            changes={
                "lighting": "green_bankers_lamps_against_copley_square_snowstorm",
                "atmosphere": "luminous_open_craft_triumph_cut_short_by_meridian_board_ultimatum",
                "access_security": "public_boston_library_civic_data_seminar_room",
            },
            cause="The zero-friction Dorchester sandbox concludes on the public DPU record at Boston Public Library",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_open_sandbox_report",
            magnitude=100,
            changes={
                "ownership_possession": "npc_daniel_kowalski_certified_for_dpu_public_docket",
                "spatial_location": "bpl_civic_annex_oak_table",
                "functional_or_digital_state": "open_zero_nda_simulation_k_0_000_plus_stowe_bilingual_exit_achieving_78_6_percent_dorchester_retention",
            },
            cause="Miriam, Rachel, Nora, and Claire prove honest zero-friction defaults hold 78.6% retention, clearing the bond insurer's 74% floor cleanly",
        ),
        "",
        "RACHEL SOLIS",
        "Check every decimal, Mr. Kowalski, zero smoothing and zero private filters: Beacon Grid with k stripped cleanly to zero-point-zero-zero-zero, paired with Ms. Hale's plain bilingual Stowe exit notice across sixty thousand historical Dorchester profiles, holds seventy-eight-point-six-percent winter rebate retention. Four-point-six points above the municipal bond insurer's seventy-four-percent threshold without stealing a single opt-out click.",
        "",
        "Miriam rests one quiet palm beside the printed sheet, smiling warmly at Rachel and Nora.",
        "",
        "MIRIAM",
        "Seventy-eight-point-six percent at full urban scale, Dr. Solis. Treat Dorchester families like consenting adults who want warm radiators in December, show them the exit door in plain English and Spanish, and nearly four out of five still choose to stay. Beat One's old theory just grew up into a real municipal charter.",
        "",
        "Claire's phone buzzes twice hard across oak. She reads an encrypted board notice, her posture snapping rigid. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=75,
            changes={
                "location": "bpl_civic_annex",
                "emotional": "ice_cold_betrayed_dread -> lethal_cornered_steel",
                "knowledge_gained": "grant_halvorsen_convened_emergency_board_ultimatum_threatening_to_fire_her_monday_unless_she_buries_sandbox_and_impeaches_konrad",
            },
            cause="CFO Grant Halvorsen texts Claire an emergency board ultimatum threatening immediate termination unless she buries the 78.6% report and attacks Konrad Monday",
        ),
        "",
        "CLAIRE HARGROVE",
        "Log that report onto the DPU portal tonight, Mr. Kowalski, before anybody calls Back Bay. My co-founder Grant Halvorsen just polled four outside directors from his condo: they are threatening to strip my General Counsel seat by Monday at five PM unless I move to exclude this sandbox and impeach both Dr. Solis's checksum and Zurich's entire 2024 baseline before Bern's seal lifts Tuesday.",
        "Do not mistake tonight's math for friendship, Mr. Lindner. Your silent compliance kept Bern off your back tonight, yet Monday morning at ten AM I am still Meridian Civic Labs' sworn counsel until my board votes me out of that chair. I am putting your autumn 2024 pages one through six in front of every Boston reporter in that room without a single ounce of softness. Good night, all four of you.",
        "",
        "Heavy library doors swing shut behind Claire into the Copley snow. Nora lets out a quiet sharp whistle.",
        "",
        "NORA",
        "Seventy-eight-point-six percent proves her whole civic dream works without Zurich, and her own CFO is going to fire her for proving it. Still, notice she made sure Daniel Kowalski puts that report onto the Massachusetts portal tonight before Back Bay wakes up. Go back to your Cambridge guesthouse tomorrow, Konrad and Miriam, and stay off the phones until Monday morning. Claire is bringing everything she has left to ten o'clock.",
    ])

    b90 = {
        "turn_metadata": {
            "beat_id": 90,
            "scene_title": "Zero Friction",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2026-11-28T19:45:00Z",
            "in_world_day_label": "Saturday, Nov 28, 2026, 7:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 9 hours 15 minutes",
            "calendar_check": "Advances monotonically +1d 9h 15m from Beat 89 (2026-11-27T10:30:00Z) to Saturday, Nov 28, 2026 at 7:45 PM UTC.",
            "why_cut_here": "Cuts cleanly after the luminous 78.6% zero-friction breakthrough gets slammed by CFO Grant Halvorsen's board ultimatum and Claire Hargrove's stark warning that she will shred Konrad's 2024 pages on Monday morning.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam, Rachel, Nora, and Claire want an audited 74%+ transparent heating design on the docket; Grant Halvorsen wants Claire to bury the 78.6% proof and impeach Konrad before Bern unseals Tuesday.",
                    "what_if_they_fail": "Halvorsen fires Claire Monday afternoon, buries the open charter, and leaves Dorchester facing December 2's bond cliff.",
                    "why_now": "Thirty-eight hours until Konrad takes the sworn witness stand Monday at 10:00 AM, and sixty-one hours until Bern's December 1 seal lifts.",
                },
                "value_charge_flip": "sandbox_triumph: luminous_78_6_percent_craft -> immediate_board_ultimatum_and_monday_cross_exam_blade",
                "active_opposition_and_clock": "Monday Nov 30 10:00 AM Konrad sworn DPU oath; Monday 5:00 PM Halvorsen board ultimatum; Tuesday Dec 1 9:00 AM Bern grand-jury seal lift.",
                "someone_behaves_badly": "Claire Hargrove's co-founder Grant Halvorsen threatens an emergency board purge over encrypted text, prompting Claire to cut off the room's earned warmth with a frosty courtroom warning straight at Konrad.",
            },
            "core_problem": "Proving that honest zero-friction defaults hold 78.6% retention actually terrifies Meridian's CFO Grant Halvorsen because it eliminates his only excuse for licensing Zurich's friction module in November 2025.",
            "pressure_and_dilemma": "Claire must walk into Monday morning's hearing caught between her sworn duty as Meridian's counsel, her co-founder's firing threat, and the 78.6% civic truth sitting right in her own briefcase.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 for 61 more hours until Tuesday Dec 1 at 9:00 AM EST.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active; Elm City's Cohort A is now entered on the DPU docket beside tonight's 78.6% open-exit report.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Halvorsen's ultimatum collides squarely with Claire's Hard Invariant #1 and her impending Monday cross-examination.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Rachel awaits Tuesday's December 1 unsealing to formally reconcile her Q3 checksum against Basel's open 2021-2024 ledger.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Active; offscreen Chen is finalizing a move to Boston federal white-collar counsel preparing to invoke Exception #1.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Claire quietly ensured Daniel Kowalski logs the 78.6% report tonight BEFORE Halvorsen can block it Monday, honoring her civic duty while keeping her Monday cross-examination ruthless.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Zero-friction Beacon Grid paired with Miriam's bilingual Stowe exit prompt holds 78.6% retention",
                        "Grant Halvorsen polled four outside directors to fire her Monday at 5:00 PM unless she buries the report and impeaches Konrad",
                    ],
                    "falsely_believes": [
                        "Delivering a blistering cross-examination of Konrad's 2024 pages Monday morning might buy her enough board room to keep Dorchester's charter alive",
                    ],
                    "hides": [
                        "Deep quiet joy at seeing 78.6% hit the screen before Halvorsen's text arrived",
                    ],
                    "must_not_know": [
                        "That David Chen is about to cut a federal proffer naming both Halvorsen's 2025 wire AND Konrad's 2024 pages",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad caught why she deliberately told Kowalski to file the 78.6% report tonight before Back Bay wakes up",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "Her zero-friction urban test achieved 78.6% retention cleanly on the DPU record",
                        "Meridian's CFO is threatening to fire Claire Hargrove over it",
                    ],
                    "falsely_believes": [
                        "Once 78.6% is filed on the DPU docket, Dorchester's municipal bond insurer will automatically renew credit Tuesday",
                    ],
                    "hides": [
                        "Deep quiet fulfillment experiencing genuine statistical flow for the first time in two years",
                    ],
                    "must_not_know": [
                        "That Halvorsen will respond Tuesday by withdrawing Meridian's Massachusetts certification altogether, triggering a 48-hour default cliff",
                    ],
                    "nested_tom": [
                        "Rachel believes Claire Hargrove actually wants Dorchester's 78.6% charter to outlive her own partnership",
                    ],
                },
            },
            "cause_and_effect": "Miriam, Rachel, Nora, and Claire prove honest zero-friction defaults hold 78.6% retention on the open DPU record -> Because of that, CFO Grant Halvorsen threatens an emergency Monday board firing unless Claire buries the report and destroys Konrad under oath, locking Monday morning's high-stakes confrontation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Resigns dramatically on the spot in the library and hugs Miriam.",
                    "original_chosen_reaction": "Tells Kowalski calmly to file the 78.6% report tonight BEFORE Halvorsen can touch it, yet warns Konrad coldly that Monday at 10:00 AM she will still shred his 2024 pages as Meridian's sworn counsel.",
                    "new_light_reframe": "Masterful prestige-TV duality: protecting Dorchester's math on the sly while refusing sentimental truce before Monday's oath.",
                    "voice_fingerprint_check": "Crisp prosecutorial steel ('Log that report onto the DPU portal tonight', 'Do not mistake tonight's math for friendship', 'without a single ounce of softness').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet recognition of earned scholarly meaning seeing Beat 1's 90/10 question vindicated at 78.6% without a single covert cue.",
                    "whole_life_pressure": "Thirty-eight hours until he sits under Massachusetts oath while Bern's compliance office listens live on the audio feed.",
                    "sensory_perceptions": {
                        "sight": "Green banker's lamp warming 78.6% across Kowalski's docket; snow swirling thick past Copley Square glass.",
                        "hearing": "Heavy oak library doors thudding shut behind Claire.",
                        "touch_and_kinesthetics": "Calm folded hands resting on his wool coat sleeves.",
                        "smell": "Old library paper, ozone from the printer, and cold snow.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 64 writing the first page of On Social Gravity and Unrigged Choice; watching unrigged choice stand on its own feet at urban scale."],
                    "emotions": {"surface_emotion": "austere calm readiness", "hidden_underlying_emotion": "quiet pride in Miriam and Rachel paired with clear-eyed preparation for Monday's bruising oath"},
                    "needs": ["Spend Sunday evening quietly with Miriam in Cambridge reviewing Bern's four compliance boundaries"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact guiding her subtle instruction to Kowalski while professional discipline holds her courtroom shield up.",
                    "whole_life_pressure": "Walking out into a Copley Square snowstorm knowing her co-founder is lining up votes to strip her $600k partnership Monday.",
                    "sensory_perceptions": {
                        "sight": "78.6% printed crisp in black ink before Halvorsen's board text lights her screen.",
                        "hearing": "Snow tapping high library panes.",
                        "touch_and_kinesthetics": "Cold phone glass stinging her palm.",
                        "smell": "Old books and wet winter air.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Swearing her Massachusetts bar oath twenty years ago promising never to sacrifice candor to a tribunal."],
                    "emotions": {"surface_emotion": "icy controlled precision", "hidden_underlying_emotion": "fierce proud relief that 78.6% hits the public docket tonight regardless of what Halvorsen does to her career"},
                    "needs": ["Prepare her relentless Monday morning cross-examination of Konrad's 2024 pages", "Decide where her line stands when Halvorsen confronts her Monday afternoon"],
                    "intentions": "Walk through Copley snow to Back Bay and finalize Monday's witness binder alone.",
                    "internal_monologue": "Kowalski puts seventy-eight-point-six on the state docket tonight, so Grant cannot erase it. Monday morning I do my sworn job on Konrad Lindner; Monday afternoon Grant finds out I am not signing his cover-up.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Pure earned craft joy seeing her Stowe bilingual exit design hold 78.6% across 60,000 real urban households.",
                    "whole_life_pressure": "Walking back across the Charles with Konrad through snow before Monday's witness hearing.",
                    "sensory_perceptions": {
                        "sight": "Rachel's quiet smile across the green-lit oak table; snow blanketing Boylston Street outside.",
                        "hearing": "Nora urging them to take Sunday off the phones.",
                        "touch_and_kinesthetics": "Warm wool gloves tucked inside her pocket.",
                        "smell": "Paper ink and winter air.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["June in Stowe watching ordinary Vermonters prove people do not need manipulation to choose fairness."],
                    "emotions": {"surface_emotion": "bright grounded pride", "hidden_underlying_emotion": "protective tenderness knowing Claire is about to slice hard into Konrad's 2024 mistakes on Monday morning"},
                    "needs": ["Give Konrad one real, unhurried Sunday evening in Cambridge before he takes the sworn chair"],
                    "intentions": "Pack her Stowe notes beside Konrad and head back to their Cambridge guesthouse.",
                    "internal_monologue": "Seventy-eight-point-six percent in plain daylight. Tomorrow night I am keeping Konrad completely out of his head before Claire tries to carve up 2024 on Monday.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly flow replacing weeks of defensive dread.",
                    "whole_life_pressure": "Her payroll override clears Monday morning; Tuesday December 1 brings her final checksum reconciliation.",
                    "sensory_perceptions": {
                        "sight": "Clean zero-friction rows certified by Daniel Kowalski.",
                        "hearing": "Miriam's warm praise matching her exact quantitative pride.",
                        "touch_and_kinesthetics": "Lightness in her chest walking out without a single hidden variable left on her hard drive.",
                        "smell": "Fresh laser print and winter air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Why she fell in love with statistics in the first place: watching honest numbers protect ordinary families."],
                    "emotions": {"surface_emotion": "calm luminous satisfaction", "hidden_underlying_emotion": "quiet sorrow realizing Claire Hargrove may lose her partnership over tonight's clean file"},
                    "needs": ["Verify Kowalski's electronic DPU filing receipt and rest before Monday's hearing"],
                    "intentions": "Walk out to the Red Line toward Somerville with Sarah Alvarez's filing confirmation.",
                    "internal_monologue": "Seventy-eight-point-six percent with zero stolen clicks. That is the best piece of math I have ever signed my name to.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s90},
        "player_handoff": {
            "active_dilemma": "Miriam, Rachel, Nora, and Claire proved zero-friction Beacon Grid holds 78.6% Dorchester retention on the public docket, triggering CFO Grant Halvorsen's Monday board firing ultimatum and Claire's cold warning that she will show you zero mercy under oath at 10:00 AM Monday.",
            "prompt": "Spending a rain-sleeted Sunday night at 9:30 PM inside your quiet brick-walled Cambridge guesthouse room with Miriam twelve hours before you take the sworn Massachusetts witness stand, how do you step out of cold stoic armor beside Beat 16's creased white index card and meet her completely present?",
        },
    }
    beats.append((p90, b90))

    # =========================================================================
    # BEAT 91: Sun Nov 29, 2026 - 9:30 PM | Cambridge Guesthouse Room | "Before the Oath"
    # Consensual Adult Sensual Sequence #2 (50% non-graphic soft-erotic literary prose).
    # Distant Callback #3: Beat 16's creased white index card ("No parlor tricks. No scores kept. Still choosing the room.").
    # =========================================================================
    p91 = (
        "Advancing one day, one hour, and forty-five minutes to 9:30 PM Sunday inside our quiet top-floor Cambridge "
        "guesthouse room as freezing sleet taps the narrow brick-framed dormer twelve hours before my Monday morning "
        "Massachusetts subpoena oath, I close Bern's four-point unpaid-witness memorandum beside one glass of warm "
        "apple cider and set Beat Sixteen's creased white index card face-up under the bedside lamp. Letting go of "
        "cool European stoicism cleanly when Miriam lifts my chin from the legal notes and reminds me softly that "
        "facing Claire Hargrove's cross-examination on pages one through six does not mean shutting out the woman "
        "standing right beside me, I slide my palms warmly along her waist and draw her close."
    )
    s91 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Sleet ticks against narrow dormer glass. Miriam lifts Beat Sixteen's creased index card beside the lamp, laying her warm palms gently along Konrad's jaw. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=50,
            changes={
                "lighting": "soft_warm_bedside_lamp_against_sleeting_cambridge_brick_dormer",
                "atmosphere": "deeply_present_unhurried_eve_of_trial_intimacy",
                "access_security": "private_cambridge_guesthouse_off_mass_ave",
            },
            cause="Konrad and Miriam share a quiet grounded Sunday night twelve hours before Konrad's sworn Massachusetts testimony",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "austere_calm_readiness -> deeply_present_unshielded_closeness",
            },
            cause="Konrad sets aside stoic eve-of-trial armor completely to meet Miriam in warm unhurried equality",
        ),
        "",
        "MIRIAM",
        "Look at this creased little card still riding in your coat pocket six weeks later: 'No parlor tricks. No scores kept. Still choosing the room.' You already know every word you owe Massachusetts tomorrow morning at ten o'clock, Konrad. You wrote pages one through six in autumn 2024, you paid your Bern censure without whining, and you did not write a single digit of Martin Lindqvist's page seventeen.",
        "So stop rehearsing Claire Hargrove's cross-examination inside your chest and look straight at me instead. Twelve hours from now reporters can print whatever headline they like; tonight belongs strictly to the two of us.",
        "",
        "She leans in slowly, pressing her warm mouth cleanly against his while her fingertips lace into the dark hair at his nape. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "bright_grounded_pride -> deep_tender_unhurried_desire",
                "physiological": "warm_flushed_calm_and_unhurried_closeness_beneath_lamp_glow",
            },
            cause="Miriam draws Konrad smoothly out of eve-of-trial tension into equal, completely trigger-free adult intimacy",
        ),
        "",
        "MIRIAM",
        "Yes... kiss me slowly like that, letting your breath settle warm against my lips before you trace down along my jaw and neck. Unbutton your wool overshirt and slide both hands cleanly under my soft cotton top onto the warmth of my waist and ribs.",
        "Mmm... feel how easily you let go of Boston when your mouth rests right here along the warm curve of my collarbone? Pull me closer onto the quilt beside you, Konrad. No stoic glass between us, no courtroom clocks ticking over our heads, just your palms warm against my spine and my lips lingering across your throat.",
        "",
        "Soft wool and cotton fold quietly onto the cedar chest as lamplight warms their unhurried closeness beside the sleet-lit window.",
        "",
        "MIRIAM",
        "Stay completely here with me in the quiet warmth, Konrad, skin flush against skin, slow breath matching mine while winter sleet stays locked outside the brick wall. Feel how steady my fingers stay along your shoulders when you stop guarding every flank by yourself. Tomorrow morning we drink dark Sumatran coffee, meet Tobias at seven-fifteen, and walk into that hearing room side by side with zero secrets left anywhere on earth. Tonight just kiss me deeper, hold me close against you, and let yourself be loved without armor.",
    ])

    b91 = {
        "turn_metadata": {
            "beat_id": 91,
            "scene_title": "Before the Oath",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2026-11-29T21:30:00Z",
            "in_world_day_label": "Sunday, Nov 29, 2026, 9:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1d 1h 45m from Beat 90 (2026-11-28T19:45:00Z) to Sunday, Nov 29, 2026 at 9:30 PM UTC.",
            "why_cut_here": "Cuts cleanly at the luminous sensual crest of Consensual Adult Intimacy Sequence #2, anchoring Beat 16's creased index card callback right before Beat 92's crisp HBO fade-to-black Monday dawn reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad to drop stoic emotional withdrawal twelve hours before taking a bruising public oath; Konrad wants honest, equal human belonging before stepping into Monday's crossfire.",
                    "what_if_they_fail": "Konrad walks into Monday's witness chair frozen inside defensive isolation instead of grounded candor.",
                    "why_now": "Eve of Monday's 10:00 AM Massachusetts subpoena oath and 35 hours before Bern's December 1 grand-jury seal lifts.",
                },
                "value_charge_flip": "pre_oath_tension: stoic_isolation -> anchored_mutual_belonging",
                "active_opposition_and_clock": "12.5 hours until Monday 10:00 AM Konrad subpoena testimony; 35.5 hours until Tuesday Dec 1 Bern unsealing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Facing public cross-examination over real past compromises tempts even a reformed strategist into cold defensive detachment; Miriam meets him with Beat 16's equal pledge.",
            "pressure_and_dilemma": "Tomorrow morning brings full press scrutiny over Pages 1-6 and Bern's five-year censure tripwire; tonight demands choosing real presence over armor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 for 35.5 more hours until Dec 1 at 9:00 AM EST.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active; Nora prepares her Tuesday Dec 1 reconciliation pairing Elm City Cohort A with Basel's imminent ledger.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Claire sharpens Monday morning's cross-examination binder under Halvorsen's 5:00 PM firing threat.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Rachel awaits Dec 1 unsealing to complete formal checksum reconciliation.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Active; offscreen Chen just retained Boston federal white-collar counsel preparing to invoke Exception #1 tomorrow.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Kowalski already entered the 78.6% open sandbox report safely onto the state docket.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad takes the sworn Massachusetts witness stand in 12.5 hours under Bern's strict four-point unpaid rules",
                        "Beat 16's creased index card still anchors their completely trigger-free equal partnership",
                    ],
                    "falsely_believes": [
                        "David Chen's defense threat ended after Monday's whiteboard collapse",
                    ],
                    "hides": [
                        "Zero secrets; pure unguarded devotion",
                    ],
                    "must_not_know": [
                        "That David Chen hired a Boston federal white-collar criminal attorney today and is preparing a proffer blaming Konrad's 2024 Pages 1-6",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad's honesty tomorrow will unsettle Claire Hargrove far more than any polished evasion ever could",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove's stark Monday cross-examination warning raises eve-of-trial tension -> Because of that, Miriam invokes Beat 16's creased white index card to strip away Konrad's stoic armor, grounding him in deep, equal consensual intimacy before Monday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a dramatic movie speech promising everything will work out magically tomorrow.",
                    "original_chosen_reaction": "Acknowledges plainly that reporters can print whatever headline they like tomorrow, invokes Beat 16's exact card inscription, and draws him cleanly out of stoic detachment into unhurried physical warmth.",
                    "new_light_reframe": "Balances authentic sensual tenderness with clear-eyed adult realism.",
                    "voice_fingerprint_check": "Grounded luminous candor ('without whining', 'stop rehearsing Claire Hargrove's cross-examination inside your chest', 'loved without armor').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Full release from defensive European reserve; deep quiet peace knowing he has nothing left to conceal from the woman he loves.",
                    "whole_life_pressure": "Ten AM subpoena oath twelve hours away; Bern compliance monitor listening live.",
                    "sensory_perceptions": {
                        "sight": "Soft amber lamp spill warming Miriam's eyes and Beat 16's creased index card.",
                        "hearing": "Winter sleet brushing dormer glass; Miriam's warm quiet cadence.",
                        "touch_and_kinesthetics": "Warmth of her palms framing his jaw and her waist yielding close beneath his hands.",
                        "smell": "Warm apple cider, rain-washed brick outside, and clean cotton.",
                        "taste": "Sweet warm cider and her unhurried lips.",
                    },
                    "triggered_memories": ["Beat 16's ridge overlook when Miriam wrote those twelve words in daylight and retired every game between them."],
                    "emotions": {"surface_emotion": "warm unguarded steadiness", "hidden_underlying_emotion": "profound quiet gratitude for an intimacy built wholly on mutual freedom"},
                    "needs": ["Rest completely present beside Miriam before Tobias arrives at 7:15 AM"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unconditioned trust and luminous adult warmth.",
                    "whole_life_pressure": "7:15 AM morning briefing with Tobias before heading across the Charles to the DPU chamber.",
                    "sensory_perceptions": {
                        "sight": "Konrad's shoulders finally dropping free of Back Bay tension.",
                        "hearing": "Soft sleet tapping brick dormer panes.",
                        "touch_and_kinesthetics": "His palms warm against her ribs and spine, his lips tracing her throat and collarbone.",
                        "smell": "Warm wool, cedar chest, and cinnamon cider.",
                        "taste": "Warm closeness on his mouth.",
                    },
                    "triggered_memories": ["Beat 48 in the Route 12 cabin after he signed his permanent campus waiver; loving him even more for owning real costs cleanly."],
                    "emotions": {"surface_emotion": "deep tender presence", "hidden_underlying_emotion": "fierce serene pride standing beside him in daylight tomorrow"},
                    "needs": ["Keep tonight completely unhurried and wholly theirs before Monday dawn"],
                    "intentions": "Draw Konrad close under the warm quilt as sleet falls outside Cambridge.",
                    "internal_monologue": "No parlor tricks, no scores kept, still choosing the room. Tomorrow Boston can throw whatever it wants at him; tonight he sleeps completely unarmored beside me.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp retired watchdog spotting a federal criminal docket substitution on Sunday night.",
                    "whole_life_pressure": "Sending an urgent encrypted note to Tobias's morning train phone before turning in.",
                    "sensory_perceptions": {
                        "sight": "Massachusetts federal PACER appearance sheet showing David Chen fired his civil counsel for Boston white-collar defender Elliot Marcus.",
                        "hearing": "Clock ticking quietly over his Montpelier mantle.",
                        "touch_and_kinesthetics": "Warm knitting blanket over his stiff knee.",
                        "smell": "Peppermint tea.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Watching frightened witnesses trade finger-pointing for criminal immunity in federal inquiries."],
                    "emotions": {"surface_emotion": "grave shrewd caution", "hidden_underlying_emotion": "sharp worry that Chen's federal lawyer will try pointing Bern straight at Konrad's 2024 Pages 1-6"},
                    "needs": ["Get this notice directly into Tobias's hands before Konrad takes the stand at 10:00 AM"],
                    "intentions": "Send the federal appearance sheet to Tobias's phone for his 7:15 AM Cambridge arrival.",
                    "internal_monologue": "David Chen just fired his civil firm and hired a federal white-collar proffer lawyer on a Sunday night. Konrad needs to know before ten o'clock that Chen is about to plead the Fifth and point at Zurich.",
                    "offscreen_activity": "Prof. Gert discovers Dr. David Chen hired a top Boston federal white-collar defense lawyer Sunday evening and forwards the notice straight to Tobias for 7:15 AM delivery.",
                },
            ],
        },
        "screenplay_beat": {"script": s91},
        "player_handoff": {
            "active_dilemma": "After a deeply grounded, unarmored Sunday night beside Beat 16's creased index card, Monday morning breaks crisp over Cambridge as Tobias arrives straight off the early train carrying Bern's final compliance stamp and an urgent overnight warning from Prof. Gert about Dr. David Chen.",
            "prompt": "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into crisp Monday dawn at 7:15 AM over dark Sumatran coffee as Tobias lays both Bern's compliance clearance and Prof. Gert's warning across the table, how do you step cleanly toward your 10:00 AM sworn witness chair?",
        },
    }
    beats.append((p91, b91))

    # =========================================================================
    # BEAT 92: Mon Nov 30, 2026 - 7:15 AM | Cambridge Guesthouse Room | "The Unpaid Chair"
    # 50% crisp HBO Fade-to-Black morning reckoning! Bern clearance + Gert warning on Chen's federal proffer!
    # =========================================================================
    p92 = (
        "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into pale icy Monday dawn "
        "at 7:15 AM inside the Cambridge guesthouse parlor, I pour fresh dark Sumatran coffee beside Miriam in her "
        "crisp winter wool scarf and open the door straight away as Tobias arrives off the early southbound express "
        "holding two stamped envelopes. Reading Bern's formal unpaid-witness clearance first and Prof. Gert's overnight "
        "PACER dispatch second without a trace of panic, I note calmly that if David Chen just hired a Boston federal "
        "white-collar proffer attorney to invoke the Fifth Amendment and point at my 2024 pages one through six, then "
        "telling the unadorned truth under Massachusetts oath in two hours and forty-five minutes becomes even more vital."
    )
    s92 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Pale winter sun crosses red brick roofs. Tobias sets two crisp envelopes beside dark Sumatran coffee as Miriam leans cleanly over Konrad's shoulder. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "crisp_pale_monday_dawn_across_cambridge_brick_rooftops",
                "atmosphere": "lucid_pre_oath_briefing_before_day_11_witness_testimony",
            },
            cause="Crisp HBO fade-to-black pivots directly from Sunday night tenderness into Monday morning's pre-oath intelligence briefing",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bern_unpaid_clearance",
            magnitude=75,
            changes={
                "ownership_possession": "npc_tobias_delivered_stamped_bern_compliance_clearance_to_pc_konrad",
                "spatial_location": "cambridge_guesthouse_parlor_table",
                "functional_or_digital_state": "bern_rejected_lindqvist_protest_authorizing_unpaid_factual_oath_under_five_year_consulting_tripwire",
            },
            cause="Bern's compliance board rejects Lindqvist's protest while keeping the 5-year consulting-opinion bar strictly enforced",
        ),
        "",
        "TOBIAS",
        "Good morning, you two, and thank goodness for a dry train platform. Envelope one is Bern's formal midnight stamp: Swiss federal compliance officially rejected Martin Lindqvist's protest against your Massachusetts subpoena. You are cleared to take the ten AM witness chair strictly unpaid, strictly factual, with Bern's compliance officer dialed silently onto the public audio stream. Remember Daniel Kowalski's red line: one unsworn sentence advising Beacon Grid on commercial software design triggers an automatic five-year European bar.",
        "Envelope two is why Prof. Gert stayed up past midnight in Montpelier. Last night at seven PM, Dr. David Chen fired his civil utility lawyers and retained Boston federal white-collar defense counsel Elliot Marcus. In plain English, Chen knows Monday's I-sub-three whiteboard slip exposed him to federal wire-fraud charges once Bern's grand-jury seal lifts tomorrow morning. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "deeply_present_unshielded_closeness -> razor_lucid_pre_oath_stillness",
                "knowledge_gained": "bern_cleared_unpaid_oath_and_david_chen_hired_federal_white_collar_proffer_counsel",
            },
            cause="Konrad learns both his unpaid-oath clearance and Chen's pivot toward a federal criminal proffer ahead of Dec 1",
        ),
        "",
        "Miriam lifts her coffee mug calmly, reading Prof. Gert's handwritten margin note beside the PACER sheet.",
        "",
        "MIRIAM",
        "Look at what Gert underlined in red ink at the bottom, Tobias: if David Chen pleads the Fifth Amendment at the DPU this afternoon to trade a federal proffer with Bern prosecutor Dr. Lukas Meier's Boston liaison, he has only two names left to offer them for leniency. Grant Halvorsen's November 2025 wire, and Konrad's autumn 2024 baseline pages one through six.",
        "",
        "TOBIAS",
        "Exact match, Miriam. Which means when Claire Hargrove puts you in that chair at ten o'clock, Konrad, she is not just cross-examining you for Massachusetts commissioners or her board. Every syllable you swear under oath about pages one through six versus page seventeen goes straight into the federal transcript before Dr. Meier's seal lifts tomorrow morning.",
        "",
        "MIRIAM",
        "Then drink your coffee while it is hot, Konrad, and stop frowning at Elliot Marcus's name on Prof. Gert's sheet. Tell Massachusetts every harsh truth about pages one through six without flinching, leave page seventeen square on Martin Lindqvist's doorstep, keep both hands clean inside Bern's four compliance rails, and let Claire Hargrove see an unrigged man stand on his own two feet.",
    ])

    b92 = {
        "turn_metadata": {
            "beat_id": 92,
            "scene_title": "The Unpaid Chair",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2026-11-30T07:15:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026, 7:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m via crisp HBO fade-to-black from Beat 91 (2026-11-29T21:30:00Z) to Monday, Nov 30, 2026 at 7:15 AM UTC.",
            "why_cut_here": "Cuts cleanly after Bern's unpaid-witness clearance arrives alongside Gert's ominous warning that David Chen hired federal white-collar proffer counsel—raising the stakes of Konrad's 10:00 AM oath from regulatory drama to imminent federal criminal exposure.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad, Miriam, and Tobias want Konrad's 10:00 AM sworn oath to stay spotless under Bern's 5-year tripwire while preempting David Chen's looming federal proffer blaming Pages 1-6.",
                    "what_if_they_fail": "One careless commercial remark extends Konrad's Swiss censure to 5 years, OR Chen's federal proffer frames Pages 1-6 as an unlicensed criminal kernel.",
                    "why_now": "Two hours and forty-five minutes until Konrad sits under oath; twenty-five hours and forty-five minutes until Bern's December 1 seal lifts.",
                },
                "value_charge_flip": "morning_relief: bern_protest_rejected -> looming_federal_proffer_jeopardy",
                "active_opposition_and_clock": "10:00 AM Konrad sworn DPU cross-examination by Claire Hargrove; 5:00 PM Grant Halvorsen board coup deadline; Tuesday Dec 1 9:00 AM Bern grand-jury seal lift.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Bern formally cleared Konrad's unpaid factual testimony, yet David Chen hiring Boston federal proffer counsel signals Chen is about to invoke Fifth Amendment silence (Exception #1 on trg_belmont_attribution_snare) and trade Konrad's 2024 Pages 1-6 for leniency.",
            "pressure_and_dilemma": "Konrad must confess his own 2024 baseline culpability starkly enough to remain unassailable under oath without handing either Claire Hargrove's board or federal prosecutors a false bridge to Page 17.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 for 25.75 more hours until Tuesday Dec 1 at 9:00 AM EST.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active; Nora stands ready beside Daniel Kowalski with Elm City Cohort A logged cleanly.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; 2.75 hours until Claire puts Konrad under Massachusetts oath.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Rachel's payroll override clears this morning ahead of tomorrow's Dec 1 checksum reconciliation.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Approaching Exception #1 (Fifth Amendment criminal silence) as Chen retains federal white-collar defender Elliot Marcus.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; 78.6% report sits safely on the state docket while Grant Halvorsen prepares his afternoon board coup.",
                },
            ],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": [
                        "Bern's compliance office formally rejected Lindqvist's protest and stamped Konrad's unpaid-witness clearance",
                        "David Chen hired federal white-collar counsel Elliot Marcus Sunday evening",
                    ],
                    "falsely_believes": [
                        "Grant Halvorsen will wait until after Tuesday's Bern unsealing before directly confronting Claire Hargrove in public",
                    ],
                    "hides": [
                        "Tight protective adrenaline wishing he could sit directly beside Konrad instead of behind the Massachusetts bar rail",
                    ],
                    "must_not_know": [
                        "That Grant Halvorsen is already riding down to the DPU corridor himself this afternoon to serve Claire's 5:00 PM firing notice",
                    ],
                    "nested_tom": [
                        "Tobias believes Bern's compliance monitor listening on the audio line will recognize Konrad's unvarnished candor immediately",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Chen's federal proffer could target both Grant Halvorsen's 2025 wire and Konrad's 2024 Pages 1-6",
                        "Konrad is walking into 10:00 AM completely grounded and free of old defensive armor",
                    ],
                    "falsely_believes": [
                        "Clean sworn candor on Pages 1-6 will prevent Bern from issuing any new summons to Konrad",
                    ],
                    "hides": [
                        "Quiet fierce pride watching him drink his coffee calmly two hours before the hardest cross-examination of his life",
                    ],
                    "must_not_know": [
                        "That Chen's proffer will still compel Dr. Lukas Meier's Boston liaison to serve Konrad a 72-hour Swiss Material Witness & Censure-Review Summons tomorrow",
                    ],
                    "nested_tom": [
                        "Miriam believes Claire Hargrove is far more conflicted about attacking Konrad today than she let on Saturday night",
                    ],
                },
            },
            "cause_and_effect": "Konrad and Miriam wake grounded after Sunday night -> Because of that, Konrad absorbs Bern's unpaid-witness clearance and Prof. Gert's warning of David Chen's federal proffer lawyer with complete clarity, stepping calmly toward Claire Hargrove's 10:00 AM cross-examination.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Pleads with Konrad to ask Daniel Kowalski for a postponement because of Chen's federal lawyer.",
                    "original_chosen_reaction": "Traces Gert's red underline calmly, names the exact two targets Chen has left to trade for leniency, and tells Konrad to finish his hot coffee and stand unrigged on his own two feet.",
                    "new_light_reframe": "Reinforces her steady, clear-eyed intellectual courage beside him.",
                    "voice_fingerprint_check": "Crisp practical warmth ('underlined in red ink', 'drink your coffee while it is hot', 'stand on his own two feet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshakeable equilibrium earned from Sunday night's parity; zero illusion about the cost of Monday's testimony.",
                    "whole_life_pressure": "Bern's stamped unpaid-witness sheet tucked cleanly beside Beat 16's creased index card inside his coat.",
                    "sensory_perceptions": {
                        "sight": "Red ink under Elliot Marcus's name on Prof. Gert's PACER sheet; pale morning sun across brick.",
                        "hearing": "Tobias's brisk appellate cadence and Miriam's steady voice.",
                        "touch_and_kinesthetics": "Warm porcelain mug resting steady in his grip.",
                        "smell": "Fresh dark Sumatran coffee and cold Cambridge morning air.",
                        "taste": "Clean dark roast.",
                    },
                    "triggered_memories": ["Beat 29 in Alder Ridge's ethics chamber deciding for the first time never to soften his own 2024 signature again."],
                    "emotions": {"surface_emotion": "austere clear-eyed poise", "hidden_underlying_emotion": "quiet readiness to take every blow Claire Hargrove throws without slipping a millimeter"},
                    "needs": ["Take the 10:00 AM Massachusetts witness stand cleanly under Daniel Kowalski's limited-scope objections"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Focused protective precision sharpened by his upcoming Burlington clerkship.",
                    "whole_life_pressure": "Cold wind off the Harvard T stop still clinging to his coat.",
                    "sensory_perceptions": {
                        "sight": "Bern's crisp midnight compliance seal resting beside Miriam's scarf.",
                        "hearing": "Miriam's quiet unafraid clarity.",
                        "touch_and_kinesthetics": "Chilled fingers warming around his coffee mug.",
                        "smell": "Dark Sumatran roast.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Beat 53's gray Saturday dawn at the Route 12 cabin before Season 1's finale hearings."],
                    "emotions": {"surface_emotion": "crisp tactical alertness", "hidden_underlying_emotion": "deep respect watching Konrad walk straight toward a federal firestorm without blinking"},
                    "needs": ["Escort Konrad and Miriam across the river to meet Daniel Kowalski by 9:30 AM"],
                    "intentions": "Finish his mug and hail a cab across the Charles ahead of 10:00 AM.",
                    "internal_monologue": "Bern cleared him, Chen hired a federal proffer shark, and Claire Hargrove has two hours to decide who she really works for. Let us go.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded clarity and quiet fierce pride.",
                    "whole_life_pressure": "Her notarized June Stowe ledger sits cleanly packed inside her satchel just in case.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm unguarded eyes across the coffee cups.",
                        "hearing": "City buses humming softly down Massachusetts Avenue.",
                        "touch_and_kinesthetics": "Soft wool scarf snug around her throat.",
                        "smell": "Dark Sumatran coffee and crisp cold air.",
                        "taste": "Rich coffee.",
                    },
                    "triggered_memories": ["Beat 59 listening to Konrad place his uncredited disclaimer on the national AARC tape."],
                    "emotions": {"surface_emotion": "steady warm iron", "hidden_underlying_emotion": "unshakeable faith in the man walking across the Charles beside her"},
                    "needs": ["Sit cleanly in row one where Konrad can see her while Claire Hargrove cross-examines him"],
                    "intentions": "Button her coat cleanly and walk down the guesthouse stairs beside Konrad and Tobias.",
                    "internal_monologue": "Pages one through six belong to his honesty; page seventeen belongs to Zurich and Back Bay. Let Claire Hargrove try to blur that line in daylight.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s92},
        "player_handoff": {
            "active_dilemma": "Bern cleared your unpaid factual oath under its five-year consulting tripwire just as Prof. Gert warned Dr. David Chen hired Boston federal white-collar proffer counsel; now 10:20 AM brings you straight into the Massachusetts DPU witness chair facing Claire Hargrove's merciless cross-examination.",
            "prompt": "Raising your right hand under Massachusetts oath at 10:20 AM inside the packed DPU hearing room as reporters lean forward, Bern's compliance monitor listens live on the public audio feed, and Claire Hargrove hands you your own autumn 2024 pages one through six, how do you meet her sharpest blows without blinking or stepping one inch outside Bern's compliance rails?",
        },
    }
    beats.append((p92, b92))

    return beats


def build_beats_93_to_96() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 93-96 (Episode 4: The Dual Subpoena & The December First Collision)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 93: Mon Nov 30, 2026 - 10:20 AM | Massachusetts DPU Hearing Room | "Pages One Through Six"
    # Konrad under Massachusetts oath (strictly unpaid, Bern compliance monitor live).
    # Distant Callback #4 (Season 1 Beat 29 & Beat 59): Owning 2024 Pages 1-6 cleanly without deflection.
    # =========================================================================
    p93 = (
        "Advancing three hours and five minutes to 10:20 AM Monday inside the packed Massachusetts Department of Public "
        "Utilities hearing room as winter sunlight cuts across the stenographer's desk and Bern's compliance officer "
        "monitors the public audio stream silently from Switzerland, I raise my right hand under Massachusetts oath "
        "for zero witness fee with Daniel Kowalski seated ready beside me and Miriam watching steadily from row one. "
        "When Claire Hargrove places my own autumn 2024 Zurich baseline pages one through six in front of every Boston "
        "reporter in the room and drives hard at my two-year Swiss censure, I answer every factual question without "
        "blinking, dodging, or slipping one word into commercial consulting: confirming cleanly on the public record "
        "that I co-authored pages one through six, earned my October 2028 Bern censure for failing to halt their export, "
        "and that pages one through six contain zero step-three opt-out decay constant because k equals 0.142 exists "
        "exclusively on Martin Lindqvist's page seventeen."
    )
    s93 = "\n".join([
        "INT. MASSACHUSETTS DPU HEARING ROOM - MORNING",
        "",
        "Press pens scratch rapidly. Claire Hargrove steps to the podium holding Konrad's highlighted 2024 Swiss baseline. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_dpu_konrad_subpoena",
            magnitude=75,
            changes={
                "functional_or_digital_state": "executed_under_massachusetts_oath_strictly_unpaid_within_bern_four_point_compliance_rails",
            },
            cause="Konrad honors Claire Hargrove's Massachusetts administrative subpoena under oath while keeping zero Bern compliance breach",
        ),
        "",
        "CLAIRE HARGROVE",
        "Let us keep the public record utterly unsentimental, Mr. Lindner, since two dozen Boston energy reporters are taking notes. Look at Exhibit M-Four in front of you: autumn 2024, Zurich Behavioral Institute, pages one through six, bearing your own mathematical notation and co-signature. Is it not true that you personally helped architect the social-gravity enrollment framework that Swiss federal regulators later censured you for two full years over?",
        "And is it not equally true that you only came forward with your hashed binder in October after Martin Lindqvist tried to use Zurich's institutional leverage against your colleagues in Vermont, leaving Massachusetts regulators to wonder whether your entire critique of Beacon Grid is merely an old Swiss academic feud dressed up in public-interest robes?",
        "",
        "Daniel Kowalski taps his mic cleanly as Konrad answers under oath.",
        "",
        "DANIEL KOWALSKI",
        "Objection only as to scope if counsel asks Mr. Lindner for commercial design advice on Beacon Grid, Madam Chair, per our Bern unpaid-witness stipulation. On factual authorship of 2024 pages one through six and the October twenty-first Bern hash, the witness answers completely without a single privilege claim.",
        "",
        "Hush settles across the chamber as Konrad owns pages one through six cleanly. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "razor_lucid_pre_oath_stillness -> austere_unassailable_candor",
                "knowledge_gained": "sworn_testimony_completed_cleanly_inside_bern_rails_stripping_halvorsen_board_impeachment_shield",
            },
            cause="Konrad absorbs Claire's hardest cross-examination without flinching or crossing Bern's consulting line",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "lethal_cornered_steel -> stark_unshielded_admiration_and_dread",
            },
            cause="Konrad's unvarnished candor leaves Hargrove with zero honest impeachment leverage for Grant Halvorsen's board",
        ),
        "",
        "CLAIRE HARGROVE",
        "No excuses, no soft adjectives, and zero commercial advice for Bern's compliance monitor to flag on that audio bridge. Every line of pages one through six owned openly on Massachusetts tape, your two-year censure accepted without complaint, and zero step-three decay exponent anywhere inside those six pages. Madam Chair, Meridian has no further questions for Mr. Lindner.",
        "",
        "Claire shuts her binder, eyes locking onto a charcoal-coated executive entering the rear oak doors.",
        "",
        "TOBIAS",
        "Look behind the press bench, Miriam, Konrad. Charcoal coat with two outside corporate litigators beside him: that is Meridian Chief Financial Officer Grant Halvorsen, and he did not walk into a Massachusetts DPU chamber at eleven o'clock to applaud seventy-eight-point-six percent. Stay sharp during afternoon recess, because that board packet under his arm is aimed straight at Claire Hargrove.",
    ])

    b93 = {
        "turn_metadata": {
            "beat_id": 93,
            "scene_title": "Pages One Through Six",
            "location_id": "loc_boston_dpu_hearing_room",
            "in_world_timestamp": "2026-11-30T10:20:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026, 10:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 5 minutes",
            "calendar_check": "Advances monotonically +3h 5m from Beat 92 (2026-11-30T07:15:00Z) to Monday, Nov 30, 2026 at 10:20 AM UTC.",
            "why_cut_here": "Cuts cleanly right after Konrad survives Claire Hargrove's blistering cross-examination strictly inside Bern's compliance rails—stripping away Meridian's impeachment shield just as CFO Grant Halvorsen walks physically through the hearing room doors.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Hargrove wants to test Konrad's credibility under oath as Meridian's sworn counsel without hiding from the truth; Konrad wants to speak unadorned factual truth about 2024 Pages 1-6 while keeping Bern's 5-year bar untouched.",
                    "what_if_they_fail": "Konrad trips Bern's consulting wire OR lets Halvorsen's board paint the entire audit as a bitter Swiss vendetta.",
                    "why_now": "Subpoena return hour on Monday morning, twenty-two hours before Bern's December 1 grand-jury seal lifts.",
                },
                "value_charge_flip": "konrad_credibility: vulnerable_censured_witness -> austere_unimpeachable_candor",
                "active_opposition_and_clock": "Grant Halvorsen physically enters the DPU chamber ahead of his 5:00 PM firing ultimatum; 22.5 hours until Bern's December 1 unsealing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Konrad's unvarnished ownership of his 2024 compromise and censure neutralizes Claire Hargrove's impeachment attack completely, forcing Meridian CFO Grant Halvorsen to step out of the shadows in person.",
            "pressure_and_dilemma": "With Konrad's testimony clean and Bern's December 1 unsealing less than a day away, Grant Halvorsen has zero remaining options except removing Claire Hargrove before sunrise.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Locked under Exception #1 for 22.5 more hours until Dec 1 at 9:00 AM EST; Bern's compliance monitor heard Konrad stay 100% clean on the public feed.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active; Elm City Cohort A stands ready to merge with Basel's wire ledger tomorrow morning.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Honors Hard Invariant #1 completely: Claire cross-examines Konrad relentlessly yet refuses to fabricate false testimony when he answers with raw candor.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; Rachel awaits tomorrow's Dec 1 unsealing to reconcile her checksum digit-for-digit against Basel.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "active_latent",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Active for a few more hours until Chen's federal lawyer Elliot Marcus enters his Fifth Amendment notice this afternoon.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active; Grant Halvorsen's physical arrival sets up this afternoon's direct collision over Dorchester's 78.6% open-exit charter.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Konrad answered every blow about 2024 Pages 1-6 with zero evasion and zero Bern compliance breach",
                        "CFO Grant Halvorsen just walked into the hearing room carrying two outside corporate litigators and a board removal packet",
                    ],
                    "falsely_believes": [
                        "She may still convince Halvorsen in the corridor to settle cleanly with Bern rather than torpedoing Dorchester's winter rebates",
                    ],
                    "hides": [
                        "Quiet fierce respect for Konrad's unshakeable honesty under press lights",
                    ],
                    "must_not_know": [
                        "That David Chen's federal lawyer Elliot Marcus is walking up the DPU stairs right now carrying a Fifth Amendment proffer notice",
                    ],
                    "nested_tom": [
                        "Hargrove believes Grant Halvorsen has already written her removal resolution before hearing a word of afternoon recess",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Konrad cleared Massachusetts oath completely inside Bern's four compliance rails",
                        "Grant Halvorsen arrived physically with outside corporate litigators",
                    ],
                    "falsely_believes": [
                        "Halvorsen only wants to observe before tomorrow's Bern unsealing",
                    ],
                    "hides": [
                        "Proud relief watching Daniel Kowalski guard Konrad's Swiss boundaries effortlessly",
                    ],
                    "must_not_know": [
                        "That Halvorsen is about to strip Claire's litigation authority at 3:50 PM unless she buries the 78.6% report",
                    ],
                    "nested_tom": [
                        "Tobias believes Claire Hargrove is about to face her own Season 2 equivalent of Prof. Gert's 2019 crucible",
                    ],
                },
            },
            "cause_and_effect": "Konrad owns his autumn 2024 Pages 1-6 and Bern censure cleanly under Massachusetts oath without tripping Bern's consulting wire -> Because of that, Meridian's board loses its last impeachment shield, driving CFO Grant Halvorsen straight into the DPU chamber in person.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Shouts at Konrad trying to bully him into retracting his story.",
                    "original_chosen_reaction": "Delivers two surgically devastating cross-examination questions in front of the press, then immediately recognizes unimpeachable candor and closes her binder cleanly without cheap theatrics.",
                    "new_light_reframe": "Shows a real veteran prosecutor respecting hard truth even as it seals her own board crisis.",
                    "voice_fingerprint_check": "Razor prosecutorial economy ('utterly unsentimental', 'no soft adjectives', 'Meridian has no further questions').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete inner stillness; owning past compromise cleanly in public leaves zero room for shame or leverage.",
                    "whole_life_pressure": "Cold winter light on the witness stand; Miriam's steady eyes right across row one.",
                    "sensory_perceptions": {
                        "sight": "Highlighted 2024 Zurich binder; Grant Halvorsen stepping through the oak rear doors in charcoal wool.",
                        "hearing": "Claire closing her binder softly and excusing him cleanly.",
                        "touch_and_kinesthetics": "Warm oak witness rail steady beneath his palms.",
                        "smell": "Old courtroom wood and crisp paper.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 29 and Beat 59 owning his 2024 signature openly; realizing truth is still the only durable armor."],
                    "emotions": {"surface_emotion": "austere steady calm", "hidden_underlying_emotion": "sharp vigilance spotting Meridian's CFO enter the room with outside litigators"},
                    "needs": ["Watch afternoon recess closely as Halvorsen confronts Claire Hargrove"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Deep unwilling respect colliding with imminent institutional catastrophe as Halvorsen walks in.",
                    "whole_life_pressure": "Her partnership, $2M equity stake, and bar reputation all sit inside the envelope Grant Halvorsen is carrying.",
                    "sensory_perceptions": {
                        "sight": "Grant Halvorsen's smooth private-equity composure beside two white-shoe litigators.",
                        "hearing": "The quiet hush across the press bench after Konrad finished speaking.",
                        "touch_and_kinesthetics": "Cold brass latch clicking shut on her cross-examination binder.",
                        "smell": "Oak polish and faint snow air from the corridor.",
                        "taste": "Dry tension.",
                    },
                    "triggered_memories": ["Standing alone before an ethics supervisor twenty years ago knowing she would never lie for a senior partner."],
                    "emotions": {"surface_emotion": "polished unyielding steel", "hidden_underlying_emotion": "cold certainty that her afternoon confrontation with Grant Halvorsen is the point of no return"},
                    "needs": ["Confront Grant Halvorsen during afternoon recess without surrendering Dorchester's 78.6% open charter"],
                    "intentions": "Step out into the granite corridor at afternoon recess to meet Grant Halvorsen head-on.",
                    "internal_monologue": "Konrad Lindner did not flinch once, and Grant just walked in carrying outside counsel. Three hours until five o'clock, then.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Trial lawyer adrenaline seeing the corporate villain finally step into daylight.",
                    "whole_life_pressure": "Watching every corner of the room as afternoon recess nears.",
                    "sensory_perceptions": {
                        "sight": "Charcoal wool coat and polished leather board packet entering behind the press rail.",
                        "hearing": "Press reporters whispering Halvorsen's name.",
                        "touch_and_kinesthetics": "Warm coat sleeve brushing Miriam's shoulder.",
                        "smell": "Ink and winter air.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Beat 54 watching Martin Lindqvist walk into Alder Ridge believing money could rewrite a docket."],
                    "emotions": {"surface_emotion": "sharp quiet alertness", "hidden_underlying_emotion": "eager anticipation seeing whether Claire Hargrove bends or breaks at 3:50 PM"},
                    "needs": ["Keep Daniel Kowalski and Sarah Alvarez ready for whatever board motion Halvorsen tries to file before 5:00 PM"],
                    "intentions": "Walk out to the granite corridor beside Konrad, Miriam, and Nora when the Chair calls afternoon recess.",
                    "internal_monologue": "There is the man who signed November 2025's Zurich wire. Let us see what Claire Hargrove is really made of at three-fifty.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s93},
        "player_handoff": {
            "active_dilemma": "You survived Claire Hargrove's cross-examination completely unimpeached inside Bern's compliance rails, stripping away Meridian's impeachment shield just as CFO Grant Halvorsen walked physically into the chamber with outside corporate counsel.",
            "prompt": "Stepping out into the Boston DPU granite corridor at 3:50 PM Monday afternoon recess beside Miriam, Nora, Tobias, and Rachel Solis as Grant Halvorsen serves Claire Hargrove a 5:00 PM board-removal ultimatum AND Dr. David Chen's federal defense attorney arrives carrying a Fifth Amendment proffer notice, how do you hold quiet ground while watching three triggers collide live?",
        },
    }
    beats.append((p93, b93))

    # =========================================================================
    # BEAT 94: Mon Nov 30, 2026 - 3:50 PM | Boston DPU Granite Corridor | "The Board Revolt"
    # LIVE TRIGGER COLLISION #3: trg_belmont_attribution_snare SUPPRESSED via Exception #1 (5th Amendment proffer)
    # colliding with trg_sanitized_lineage_clause & trg_winter_heat_compact!
    # =========================================================================
    p94 = (
        "Advancing five hours and thirty minutes to 3:50 PM during Monday's tense afternoon recess inside the Boston "
        "DPU granite corridor as dusk clouds thicken over the city, I stand quietly ten feet down the marble rail "
        "beside Miriam, Nora, Tobias, and Rachel Solis without stepping into Meridian's internal board confrontation "
        "or offering a single word of commercial advice under Bern's strict rules. Watching cleanly as Meridian CFO "
        "Grant Halvorsen steps directly into Claire Hargrove's path with two outside corporate litigators to serve "
        "her a five o'clock removal ultimatum right as Boston federal defender Elliot Marcus hands the clerk Dr. David "
        "Chen's formal Fifth Amendment proffer notice, I witness Claire Hargrove reach her irreversible Season Two "
        "crucible seventeen hours before Bern's grand-jury seal lifts."
    )
    s94 = "\n".join([
        "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - LATE AFTERNOON",
        "",
        "Dusk rain streaks tall corridor windows. Grant Halvorsen slides a stamped board resolution straight across Claire Hargrove's briefcase as federal counsel Elliot Marcus files a sealed sheet at the clerk's rail. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_grant_halvorsen",
            magnitude=75,
            changes={
                "location": "boston_dpu_corridor",
                "age": 55,
                "role": "meridian_civic_labs_cfo_and_co_founder",
                "emotional": "smooth_ruthless_private_equity_containment",
                "knowledge_gained": "hargrove_refused_to_exclude_78_6_sandbox_and_chen_just_entered_fifth_amendment_federal_proffer",
            },
            cause="Meridian CFO Grant Halvorsen confronts Claire Hargrove in person to execute a 5:00 PM board revolt",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_chen_fifth_proffer_notice",
            magnitude=75,
            changes={
                "ownership_possession": "federal_counsel_elliot_marcus_filed_with_dpu_clerk",
                "spatial_location": "boston_dpu_corridor_clerk_window",
                "functional_or_digital_state": "formal_fifth_amendment_invocation_halting_chen_massachusetts_testimony_during_bern_federal_proffer",
            },
            cause="David Chen formally invokes Fifth Amendment silence under Boston federal criminal defense counsel to cut a proffer deal with Bern's liaison",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_belmont_attribution_snare",
            trigger_id="trg_belmont_attribution_snare",
            targets=["npc_david_chen"],
            magnitude=75,
            changes={
                "activation_status": "active -> suppressed",
                "intensity_level": "legally_suppressed_by_exception_1_fifth_amendment_criminal_silence_during_bern_proffer",
            },
            cause="Chen invokes Exception #1 (Fifth Amendment criminal silence under federal defense counsel) halting further DPU derivation testimony while negotiating a federal proffer",
        ),
        "",
        "GRANT HALVORSEN",
        "Read paragraph three calmly, Claire, without turning this hallway into theater. Four of five outside directors signed this resolution at three o'clock. Either you file our emergency motion before five PM excluding Saturday's library sandbox as unauthorized and moving to quash Bern's Boston server turnover, or your General Counsel authority terminates at five-zero-one and your two-million-dollar equity clawback triggers for breach of fiduciary loyalty.",
        "I hired you out of the Attorney General's office to steer Meridian past regulatory storms, not to hand our Dorchester contract to a censured Swiss theorist and an unemployed whistleblower. Choose your career before five.",
        "",
        "Claire glances once toward Elliot Marcus's stamped Fifth Amendment notice at the clerk's rail, her voice icy and utterly unhurried. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sanitized_lineage_clause",
            trigger_id="trg_sanitized_lineage_clause",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "irreversible_board_collision_refusing_to_bury_2025_zurich_wire_or_quash_bern_servers",
            },
            cause="Claire refuses Halvorsen's fiduciary clawback threat to conceal November 2025's Zurich lineage",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=75,
            changes={
                "emotional": "stark_unshielded_admiration_and_dread -> incandescent_unbroken_resolve",
                "knowledge_gained": "halvorsen_threatened_5pm_firing_and_2m_equity_clawback_while_chen_pleaded_fifth_amendment",
            },
            cause="Claire confronts Halvorsen's 2025 treachery openly knowing her partnership dies at 5:00 PM",
        ),
        "",
        "CLAIRE HARGROVE",
        "Look six feet to your left, Grant. That is Elliot Marcus filing David Chen's Fifth Amendment invocation so Chen can trade a federal criminal proffer with Dr. Lukas Meier's Boston liaison before nine o'clock tomorrow morning. You did not hire me to steer past a storm; you hired my bar license in March to hide a November 2025 Zurich licensing wire you signed four months before I walked through Back Bay's door.",
        "Keep your two-million-dollar clawback threat and keep your five o'clock resolution. I am NOT burying seventy-eight-point-six percent, and I am NOT filing a false motion to quash Bern's servers. Tomorrow morning at nine o'clock, when Bern's grand-jury seal lifts, I will stand right inside that chamber and put the truth on the record myself.",
        "",
        "Halvorsen buttons his charcoal coat smoothly, his voice dropping to a quiet boardroom chill.",
        "",
        "GRANT HALVORSEN",
        "Then you are stripped of Meridian counsel authority at five-zero-one, Claire, and outside counsel files Meridian's formal Massachusetts withdrawal notice the minute Basel opens its mouth tomorrow. Let us see how warm Dorchester stays on Thursday when nobody holds the municipal bond line.",
        "",
        "NORA",
        "Did you hear what he just threatened, Konrad, Rachel? If Halvorsen withdraws Meridian's Massachusetts certification tomorrow morning to dodge Bern's lineage audit, the municipal bond insurer drops Dorchester's sixty thousand heating rebates in forty-eight hours. Seventeen hours until December first.",
    ])

    b94 = {
        "turn_metadata": {
            "beat_id": 94,
            "scene_title": "The Board Revolt",
            "location_id": "loc_boston_dpu_corridor",
            "in_world_timestamp": "2026-11-30T15:50:00Z",
            "in_world_day_label": "Monday, Nov 30, 2026, 3:50 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h 30m from Beat 93 (2026-11-30T10:20:00Z) to Monday, Nov 30, 2026 at 3:50 PM UTC.",
            "why_cut_here": "Cuts at peak HBO tension after Live Trigger Collision #3: Chen invokes Exception #1 (Fifth Amendment proffer) suppressing trg_belmont_attribution_snare, Grant Halvorsen fires Claire Hargrove effective 5:01 PM with a $2M equity clawback, and Halvorsen telegraphs his scorched-earth Massachusetts withdrawal threatening Dorchester's heat.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Grant Halvorsen wants Claire Hargrove to bury the 78.6% sandbox and quash Bern's server subpoena or lose her $2M partnership at 5:01 PM; Claire refuses to launder his November 2025 Zurich wire.",
                    "what_if_they_fail": "Halvorsen withdraws Meridian from Massachusetts certification tomorrow, leaving 60,000 Dorchester households staring down a 48-hour December heating cliff.",
                    "why_now": "Seventeen hours until Bern's December 1 grand-jury seal lifts and David Chen just entered a Fifth Amendment federal proffer.",
                },
                "value_charge_flip": "claire_standing: managing_partner -> fired_former_counsel_facing_2m_clawback_with_integrity_intact",
                "active_opposition_and_clock": "5:01 PM Claire termination; Tuesday Dec 1 9:00 AM EST Bern grand-jury seal lift; Halvorsen's looming scorched-earth Massachusetts withdrawal.",
                "someone_behaves_badly": "Grant Halvorsen coldly weaponizes a $2M fiduciary clawback and threatens to abandon 60,000 Dorchester heating households to punish Claire Hargrove for refusing to conceal his 2025 wire.",
            },
            "core_problem": "Claire Hargrove sacrifices her $600k partnership and $2M equity stake to honor public truth, yet David Chen's Fifth Amendment federal proffer and Grant Halvorsen's scorched-earth withdrawal threat raise the cost to catastrophic civic levels.",
            "pressure_and_dilemma": "Tomorrow at 9:00 AM Bern's seal lifts and exposes Halvorsen's November 2025 wire—knowing victory over Meridian's fraud could simultaneously trigger a 48-hour municipal heating collapse in Dorchester.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Final 17 hours under Exception #1; Basel's unsealing tomorrow at 9:00 AM EST will collide directly with Halvorsen's board revolt.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active; Nora immediately grasps the devastating civic consequence of Halvorsen's withdrawal threat.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "LIVE COLLISION #3: Fires cleanly as Claire refuses to conceal Meridian's 2025 Zurich lineage even at the cost of her $2M partnership; Halvorsen telegraphs triggering its withdrawal dissolution clause tomorrow.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Active; 17 hours until Rachel unseals her checksum on the stand against Basel's open 2021-2024 dataset.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "LIVE COLLISION #3: Legally SUPPRESSED by Exception #1 as David Chen invokes Fifth Amendment criminal silence under Boston federal counsel Elliot Marcus to cut a Bern proffer!",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "LIVE COLLISION #3: Drives Claire to refuse burying the 78.6% Dorchester open-exit charter even after Halvorsen strips her General Counsel seat.",
                },
            ],
            "who_knows_what": {
                "npc_grant_halvorsen": {
                    "knows": [
                        "Claire refused his 5:00 PM ultimatum and is stripped of counsel authority at 5:01 PM",
                        "David Chen just entered a Fifth Amendment federal proffer",
                    ],
                    "falsely_believes": [
                        "Withdrawing Meridian from Massachusetts certification tomorrow will cap his personal exposure to a civil corporate fine while punishing Boston regulators",
                    ],
                    "hides": [
                        "Cold panic knowing Basel's November 2025 wire ledger names his exact bank signature at 9:00 AM tomorrow",
                    ],
                    "must_not_know": [
                        "That Bern's grand jury is already preparing a direct transatlantic criminal fraud indictment naming him personally alongside Martin Lindqvist tomorrow morning",
                    ],
                    "nested_tom": [
                        "Halvorsen believes Claire will be too financially crippled by a $2M equity clawback to stay in the fight past Tuesday",
                    ],
                },
                "npc_claire_hargrove": {
                    "knows": [
                        "She loses her General Counsel seat at 5:01 PM and faces a $2M equity clawback",
                        "David Chen pleaded the Fifth Amendment to negotiate a Bern proffer",
                        "Halvorsen intends to withdraw Meridian's Massachusetts certification tomorrow, threatening Dorchester's winter bond line",
                    ],
                    "falsely_believes": [
                        "Resigning on the record tomorrow morning and certifying the 78.6% open-exit charter might persuade the municipal bond insurer to wait past Thursday",
                    ],
                    "hides": [
                        "Fierce unexpected clarity realizing walking away from Halvorsen's money feels cleaner than anything she has done since March",
                    ],
                    "must_not_know": [
                        "That the bond insurer will still trigger its strict 48-hour default clause at 11:30 AM tomorrow once Halvorsen files formal withdrawal",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad knows she just paid the exact same real institutional price Prof. Gert paid in Season One",
                    ],
                },
            },
            "cause_and_effect": "Konrad's unimpeachable morning testimony strips Meridian's board of its impeachment shield -> Because of that, David Chen invokes Exception #1 (Fifth Amendment federal proffer) suppressing trg_belmont_attribution_snare while Grant Halvorsen fires Claire Hargrove with a $2M clawback and threatens to abandon Dorchester's winter rebates tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_grant_halvorsen",
                    "obvious_cliche_reaction": "Yells cartoonishly that he will crush everyone in the hallway.",
                    "original_chosen_reaction": "Buttons his charcoal coat smoothly and delivers a chillingly rational private-equity threat: stripping Claire at 5:01 PM and withdrawing Massachusetts certification tomorrow so the bond default becomes the city's problem.",
                    "new_light_reframe": "Makes corporate malice genuinely terrifying because it operates through clean fiduciary paperwork and real municipal bond clauses.",
                    "voice_fingerprint_check": "Smooth private-equity ice ('without turning this hallway into theater', 'breach of fiduciary loyalty', 'when nobody holds the municipal bond line').",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Weeps over losing her two-million-dollar equity stake.",
                    "original_chosen_reaction": "Points calmly at Elliot Marcus's Fifth Amendment filing six feet away, names Halvorsen's November 2025 wire plainly, and tells him to keep his $2M clawback threat.",
                    "new_light_reframe": "Completes Claire Hargrove's Season 2 transformation into a towering prestige-drama ally at immense irreversible personal cost.",
                    "voice_fingerprint_check": "Unflinching former-AG iron ('hired my bar license in March', 'Keep your two-million-dollar clawback threat', 'put the truth on the record myself').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep sober recognition watching Claire Hargrove pay a Season-One-grade institutional cost cleanly without flinching.",
                    "whole_life_pressure": "Seventeen hours until Bern's December 1 grand-jury seal lifts; David Chen's Fifth Amendment proffer now actively moving toward Bern's prosecutor.",
                    "sensory_perceptions": {
                        "sight": "Grant Halvorsen buttoning his charcoal coat; Elliot Marcus's stamped Fifth Amendment sheet behind the clerk's glass.",
                        "hearing": "Claire rejecting a two-million-dollar clawback threat without raising her voice.",
                        "touch_and_kinesthetics": "Cold marble corridor ledge beneath his knuckles.",
                        "smell": "Rain-damp granite and winter wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 55 watching Prof. Gert forfeit his Emeritus pension supplement calmly to unseal 2019."],
                    "emotions": {"surface_emotion": "grave unblinking readiness", "hidden_underlying_emotion": "profound respect for Claire paired with acute alarm over Halvorsen's threat to Dorchester's bond line"},
                    "needs": ["Stand ready for tomorrow morning's 9:00 AM December 1 Bern unsealing and four-way trigger collision"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_grant_halvorsen",
                    "entity_type": "human",
                    "unconscious_effects": "Cold executive survival instinct prioritizing corporate containment over 60,000 heating households.",
                    "whole_life_pressure": "Outside counsel waiting downstairs to draft Meridian's Massachusetts withdrawal paperwork overnight.",
                    "sensory_perceptions": {
                        "sight": "Claire's unblinking stare; Elliot Marcus slipping quietly toward the elevator.",
                        "hearing": "Claire naming his November 2025 wire aloud inside a public corridor.",
                        "touch_and_kinesthetics": "Heavy wool coat buttons sliding smoothly under steady fingers.",
                        "smell": "Cold rain and granite.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Signing the November 14, 2025 $420,000 wire to Zurich believing American utility boards never audited European code lineage."],
                    "emotions": {"surface_emotion": "icy boardroom composure", "hidden_underlying_emotion": "cold ruthless urgency to pull Meridian out of Massachusetts before Bern's wire hits the morning papers"},
                    "needs": ["Finalize Claire's 5:01 PM removal and file Meridian's Massachusetts certification withdrawal at 11:00 AM tomorrow"],
                    "intentions": "Take the elevator down with outside counsel to sign Claire's removal notice and prepare tomorrow's withdrawal filing.",
                    "internal_monologue": "She just threw away two million dollars to play saint in front of three utility commissioners. Fine. Tomorrow we pull the certification plug and let Massachusetts explain the December freeze.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause and trg_winter_heat_compact fusing cleanly into sovereign personal integrity.",
                    "whole_life_pressure": "Her corporate email shuts off at 5:01 PM; her mortgage and legal defense against Halvorsen's $2M clawback begin tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Halvorsen's back disappearing toward the brass elevator doors; Konrad and Miriam standing quietly ten feet away.",
                        "hearing": "Rain drumming hard against the dusk corridor panes.",
                        "touch_and_kinesthetics": "Strange sudden lightness in her chest even with the board resolution heavy in her left hand.",
                        "smell": "Granite dust and winter rain.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Her last day leaving the Attorney General's office, promising herself she would never become the kind of lawyer she used to prosecute."],
                    "emotions": {"surface_emotion": "incandescent quiet iron", "hidden_underlying_emotion": "fierce cold resolve to protect Dorchester's 78.6% open charter tomorrow before Halvorsen pulls the plug"},
                    "needs": ["Draft her formal morning resignation and public certification of the 78.6% open-exit charter for 9:00 AM tomorrow"],
                    "intentions": "Walk out into the cold rain alone to draft her Tuesday morning DPU statement.",
                    "internal_monologue": "Five-zero-one and my badge dies. Let it die. Tomorrow at nine o'clock Bern opens the vault, and Grant finds out what happens when you lie to a former Assistant AG.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Razor systems-level alarm foreseeing Halvorsen's 48-hour municipal bond default bomb.",
                    "whole_life_pressure": "Her New Haven spring PhD defense remains suspended while Chen's federal proffer explodes his chair.",
                    "sensory_perceptions": {
                        "sight": "Elliot Marcus's stamped Fifth Amendment sheet; Claire standing straight alone beside the pillar.",
                        "hearing": "Halvorsen threatening Dorchester's municipal bond line before stepping into the elevator.",
                        "touch_and_kinesthetics": "Cold notebook clasped tight against her coat.",
                        "smell": "Wet winter air.",
                        "taste": "Sharp adrenaline.",
                    },
                    "triggered_memories": ["Beat 65 arguing in Montpelier that Boston utility capital carries real household consequences."],
                    "emotions": {"surface_emotion": "taut urgent lucidity", "hidden_underlying_emotion": "awe at Claire Hargrove refusing a $2M bribe-by-clawback right in front of them"},
                    "needs": ["Prepare her exact Tuesday morning reconciliation linking Basel's November 2025 wire to Elm City Cohort A"],
                    "intentions": "Coordinate with Rachel Solis, Sarah Alvarez, and Daniel Kowalski tonight ahead of tomorrow's 9:00 AM December 1 collision.",
                    "internal_monologue": "Chen took the Fifth, Claire just burned two million dollars to stand clean, and Halvorsen is going to yank Dorchester's plug tomorrow. Seventeen hours.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s94},
        "player_handoff": {
            "active_dilemma": "David Chen invoked Fifth Amendment silence (suppressing trg_belmont_attribution_snare) to cut a Bern federal proffer, while Grant Halvorsen fired Claire Hargrove at 5:01 PM with a $2M clawback and threatened to yank Meridian out of Massachusetts tomorrow morning; now Tuesday, December 1 dawns as Bern's 14-day grand-jury seal expires at 9:00 AM EST.",
            "prompt": "Taking your seat behind the public rail at 9:05 AM Tuesday, December first inside the packed Massachusetts DPU hearing room beside Miriam and Tobias as Dr. Helene Keller's Basel bridge clicks live, Rachel Solis approaches the witness stand with her wax-sealed SHA-256 envelope, Nora opens Elm City Cohort A, and newly resigned Claire Hargrove steps to the microphone, how do you hold strictly clean inside Bern's rules as all four triggers collide live?",
        },
    }
    beats.append((p94, b94))

    # =========================================================================
    # BEAT 95: Tue Dec 1, 2026 - 9:05 AM | Massachusetts DPU Hearing Room | "The Seal Lifts"
    # DECEMBER FIRST FOUR-WAY LIVE TRIGGER COLLISION!
    # 1) trg_bern_restitution_ledger UNSUPPRESSES & FIRES LIVE (Beat 18 callback + Nov 14, 2025 $420k Halvorsen wire!)
    # 2) trg_open_denominator_compact FIRES LIVE (Nora links Nov 14 wire -> Feb 3 Cohort A -> Apr 14 Chen merge!)
    # 3) trg_residual_craft_conscience FIRES LIVE & EXPIRES CLEANLY ON-RECORD (exact k = 0.1420 Basel reconciliation!)
    # 4) trg_winter_heat_compact FIRES LIVE (Claire resigns live & certifies Miriam/Rachel's 78.6% open charter!)
    # =========================================================================
    p95 = (
        "Advancing seventeen hours and fifteen minutes to 9:05 AM Tuesday, December first inside the packed Massachusetts "
        "Department of Public Utilities hearing room five minutes after Dr. Lukas Meier's fourteen-day Bern Grand-Jury "
        "Seal expires across the Atlantic at fifteen hundred Central European Time, I remain completely seated behind "
        "the public observer rail beside Miriam and Tobias with zero commercial commentary and zero theatrics. Watching "
        "every thread from Beat One and Beat Eighteen lock together in plain daylight as Dr. Helene Keller's live Basel "
        "audio bridge opens, Rachel Solis breaks the wax seal on her SHA-256 checksum beside Sarah Alvarez, Nora lays "
        "Elm City Cohort A beside Basel's wire ledger, and Claire Hargrove steps forward as a private Massachusetts "
        "counselor carrying Saturday's 78.6-percent open charter, I let the open record speak without a single hidden cue."
    )
    s95 = "\n".join([
        "INT. MASSACHUSETTS DPU HEARING ROOM - MORNING",
        "",
        "December first light floods the packed chamber as Dr. Helene Keller's Basel bridge clicks live. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_restitution_ledger",
            trigger_id="trg_bern_restitution_ledger",
            targets=["npc_helene_keller"],
            magnitude=100,
            changes={
                "activation_status": "suppressed -> active",
                "intensity_level": "december_first_seal_lifted_firing_live_releasing_november_14_2025_halvorsen_wire_to_open_record",
            },
            cause="Bern's 14-day grand-jury seal expires Dec 1 at 9:00 AM EST; trg_bern_restitution_ledger unsuppresses and fires live transmitting Basel's 2021-2024 export trail",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=75,
            changes={
                "emotional": "austere_bound_frustration -> austere_vindicated_command",
                "knowledge_gained": "bern_seal_lifted_december_1_releasing_nov_14_2025_420k_halvorsen_zurich_wire",
            },
            cause="Keller fulfills her restitution oath on the exact minute Bern's seal expires while strictly honoring Konrad's Oct 2028 censure",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Madam Chair, Dr. Helene Keller speaking from Basel strictly on the open international record, noting again that Basel holds zero financial or academic affiliation with Mr. Konrad Lindner prior to October 2028. At fifteen hundred Swiss time, Bern's fourteen-day grand-jury seal expired. Pursuant to Basel's restitution oath and Beat Eighteen's 2021 through 2024 co-funding archive, I am entering Zurich's complete American export licensing ledger: wire voucher ZB-419, dated November fourteenth, 2025, transferring four hundred and twenty thousand dollars for 'Zurich Legacy Opt-Out Module version two-point-four,' bearing the personal authorization signature of Meridian Civic Labs CFO Grant Halvorsen.",
        "",
        "Nora lays Elm City's Cohort A ledger onto the projector beside Basel's voucher. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_denominator_compact",
            trigger_id="trg_open_denominator_compact",
            targets=["npc_nora"],
            magnitude=100,
            changes={
                "activation_status": "firing",
                "intensity_level": "december_first_collision_proving_unbroken_chain_from_nov_2025_wire_to_feb_cohort_a_to_april_chen",
            },
            cause="Nora fuses Basel's Nov 14, 2025 wire with Elm City's Feb 3, 2026 Cohort A refusal denominator on the open DPU record",
        ),
        "",
        "NORA",
        "Complete unbroken mathematical chain on one screen, Madam Chair: Martin Lindqvist's Page Seventeen decay formula licensed by Grant Halvorsen on November fourteenth, 2025; deployed quietly into Elm City Cohort A on February third, 2026 at nine-point-four percent; then amplified into Boston's Beacon Grid by Dr. David Chen on April fourteenth while every opt-out denominator stayed hidden under trade-secret stamps.",
        "",
        "Rachel Solis breaks her wax seal beside Sarah Alvarez, checking twelve hex digits. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_residual_craft_conscience",
            trigger_id="trg_residual_craft_conscience",
            targets=["npc_rachel_solis"],
            magnitude=100,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_and_dissolved_cleanly_after_sworn_reconciliation_against_basel_2021_2024_dataset",
            },
            cause="Rachel testifies on the true source of the 14% cliff and formally reconciles her zero-PII SHA-256 checksum digit-for-digit against Basel's open Page 17 hash (k = 0.1420), fulfilling Hard Invariant #2 cleanly",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=75,
            changes={
                "emotional": "calm_luminous_satisfaction -> profound_unburdened_craft_dignity",
                "social_relational": "formally_reconciled_q3_checksum_against_basel_open_dataset_on_dpu_record",
            },
            cause="Rachel completes her statistical integrity oath completely on the open Massachusetts record",
        ),
        "",
        "RACHEL SOLIS",
        "Check the final twelve hex digits of my November eighteenth SHA-256 checksum against Dr. Keller's open Basel hash, Madam Chair: exact digit-for-digit match on k equals zero-point-one-four-two-zero across Beacon Grid's step-three manual opt-out screen, zero customer identities exposed, and zero client code removed. My residual table is reconciled completely against Basel's open 2021 through 2024 dataset, and my duty as a statistician is finished in daylight.",
        "",
        "Claire Hargrove rises at the public bar holding Saturday's 78.6-percent open charter. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_winter_heat_compact",
            trigger_id="trg_winter_heat_compact",
            targets=["npc_claire_hargrove"],
            magnitude=100,
            changes={
                "activation_status": "firing",
                "intensity_level": "sovereign_public_resignation_certifying_78_6_open_exit_charter_for_dorchester",
            },
            cause="Claire resigns Meridian publicly and places Miriam and Rachel's 78.6% zero-friction open-exit charter before the DPU commissioners",
        ),
        "",
        "CLAIRE HARGROVE",
        "Madam Chair, for the permanent record, I formally resigned my partnership and General Counsel appearance for Meridian Civic Labs at five o'clock yesterday after refusing to conceal wire voucher ZB-419 or suppress Saturday's public library simulation. As an officer of the Massachusetts bar and former Assistant Attorney General, I certify that Exhibit S-One, Ms. Hale and Dr. Solis's seventy-eight-point-six-percent zero-friction charter, proves Dorchester's sixty thousand households never needed Zurich's wall to stay warm through December.",
    ])

    b95 = {
        "turn_metadata": {
            "beat_id": 95,
            "scene_title": "The Seal Lifts",
            "location_id": "loc_boston_dpu_hearing_room",
            "in_world_timestamp": "2026-12-01T09:05:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026, 9:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 15 minutes",
            "calendar_check": "Advances monotonically +17h 15m from Beat 94 (2026-11-30T15:50:00Z) to Tuesday, Dec 1, 2026 at 9:05 AM UTC (exact Day 12 / 15:00 CET expiration of Bern's 14-day grand-jury seal).",
            "why_cut_here": "Cuts at the towering four-way December 1 trigger collision crest—just before Beat 96 drops the three brutal, irreversible Midpoint Reversal hammers.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Keller, Nora, Rachel, and Claire want the complete transatlantic fraud chain and 78.6% open Dorchester charter locked onto Massachusetts's permanent record the instant Bern's seal expires.",
                    "what_if_they_fail": "Meridian's outside counsel files withdrawal before the evidence chain is cryptographically locked on the state docket.",
                    "why_now": "Exact minute (Dec 1, 9:05 AM EST / 15:05 CET) that Dr. Lukas Meier's 14-day Bern Grand-Jury Seal lifts.",
                },
                "value_charge_flip": "evidentiary_truth: fragmented_and_sealed -> completely_proven_four_way_transatlantic_record",
                "active_opposition_and_clock": "Meridian's outside counsel waiting in the back row with Halvorsen's scorched-earth Massachusetts withdrawal filing; Bern's federal liaison walking up the corridor stairs after David Chen's proffer.",
                "someone_behaves_badly": None,
            },
            "core_problem": "All four truth-tellers finally lock the unbroken chain from Beat 18's Basel archive through Grant Halvorsen's Nov 14, 2025 wire to Rachel's SHA-256 checksum—provoking Meridian's remaining board and federal prosecutors into an immediate, costly Midpoint Reversal.",
            "pressure_and_dilemma": "Proving the complete truth cleanly in Beat 95 resolves Rachel's craft conscience, yet leaves 60,000 Dorchester heating households completely exposed the moment Halvorsen yanks Meridian's certification.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "FOUR-WAY COLLISION #1: Exception #1 expires Dec 1 at 9:00 AM EST; trg_bern_restitution_ledger unsuppresses and fires live entering wire voucher ZB-419 ($420,000 signed by Grant Halvorsen Nov 14, 2025) while strictly honoring Konrad's Oct 2028 censure.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "FOUR-WAY COLLISION #2: Fires live fusing Basel's Nov 14 wire with Elm City's Feb 3 Cohort A and Chen's Apr 14 merge.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "expired_explicitly",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "FOUR-WAY COLLISION #3: Fires live as Rachel matches her wax-sealed SHA-256 checksum digit-for-digit against Basel's open Page 17 hash (k = 0.1420), explicitly fulfilling Hard Invariant #2 and dissolving cleanly on the record!",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Awaits Meridian's formal Massachusetts certification withdrawal minutes from now in Beat 96.",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Remains legally suppressed under Exception #1 (Fifth Amendment federal proffer) while Chen's proffer hands Bern's liaison a fresh weapon aimed at Konrad's 2024 Pages 1-6.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "FOUR-WAY COLLISION #4: Fires live as newly resigned Claire Hargrove formally certifies Miriam and Rachel's 78.6% zero-friction charter before the commissioners.",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": [
                        "Her SHA-256 checksum matched Basel's open 2021-2024 Page 17 hash digit-for-digit on the permanent Massachusetts record",
                        "Grant Halvorsen signed wire voucher ZB-419 for $420,000 on November 14, 2025",
                    ],
                    "falsely_believes": [
                        "The DPU commissioners can simply order Meridian to adopt the 78.6% open-exit charter this afternoon",
                    ],
                    "hides": [
                        "Tears of pure exhausted craft pride held cleanly behind calm composure",
                    ],
                    "must_not_know": [
                        "That Meridian's outside counsel is about to withdraw Massachusetts certification entirely in two hours, triggering a 48-hour municipal bond default",
                    ],
                    "nested_tom": [
                        "Rachel believes Sarah Alvarez and Claire Hargrove just proved integrity can outlive corporate retaliation",
                    ],
                },
                "npc_claire_hargrove": {
                    "knows": [
                        "She formally placed her resignation and Exhibit S-One's 78.6% charter onto the state record",
                        "Wire voucher ZB-419 proved beyond doubt that Grant Halvorsen betrayed her four months before recruiting her",
                    ],
                    "falsely_believes": [
                        "Her personal legal exposure ends at Halvorsen's $2M equity clawback suit",
                    ],
                    "hides": [
                        "Cold dread noticing Meridian's replacement outside counsel walking up to the clerk's table holding a thick blue withdrawal cover",
                    ],
                    "must_not_know": [
                        "That Bern's grand jury is also about to serve Konrad a 72-hour Swiss Material Witness & Censure-Review Summons triggered by David Chen's proffer",
                    ],
                    "nested_tom": [
                        "Hargrove believes Grant Halvorsen is already packing a defense team for criminal fraud indictment",
                    ],
                },
            },
            "cause_and_effect": "Dr. Lukas Meier's 14-day Bern Grand-Jury Seal expires Dec 1 at 9:00 AM EST -> Because of that, four triggers collide live across Basel and Boston: Keller exposes Halvorsen's $420k Nov 14 wire, Nora links Elm City Cohort A, Rachel reconciles her SHA-256 checksum cleanly (expiring trg_residual_craft_conscience), and resigned Claire Hargrove certifies the 78.6% open Dorchester charter.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Gives a soaring emotional victory speech about truth conquering corporate greed.",
                    "original_chosen_reaction": "Reads the final twelve hex digits matching Basel's open hash, verifies zero customer PII was exposed, and closes her notebook in one crisp sentence: 'My duty as a statistician is finished in daylight.'",
                    "new_light_reframe": "Honors her working-class quantitative dignity and gives trg_residual_craft_conscience an unforgettable, earned dissolution.",
                    "voice_fingerprint_check": "Exact technical dignity ('final twelve hex digits', 'zero customer identities exposed', 'finished in daylight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep hushed awe watching four wholly free adults complete an unbroken chain of open daylight proof without him steering a single voice in the room.",
                    "whole_life_pressure": "Staying strictly seated behind the public rail; noticing Meridian's replacement counsel rising slowly in the back row.",
                    "sensory_perceptions": {
                        "sight": "Basel's wire voucher ZB-419 glowing beside Nora's Cohort A table and Rachel's matching twelve hex digits.",
                        "hearing": "Helene Keller's crisp Swiss cadence followed by Claire Hargrove's unshakeable public resignation.",
                        "touch_and_kinesthetics": "Miriam's warm fingers brushing his wrist once across the oak bench.",
                        "smell": "Cold December light, oak varnish, and fresh ink.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 1's rainy evening and Beat 59's Basel audio bridge; realizing how cleanly unrigged truth scales across an ocean."],
                    "emotions": {"surface_emotion": "still austere gravitas", "hidden_underlying_emotion": "sharp foreboding noticing both Meridian's new counsel and a federal courier entering the back vestibule"},
                    "needs": ["Brace for Meridian's withdrawal blow and whatever Bern's federal liaison is carrying in the corridor"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_residual_craft_conscience resolving completely into serene professional fulfillment.",
                    "whole_life_pressure": "Her payroll override cleared yesterday; her mother is watching the public DPU livestream from Somerville.",
                    "sensory_perceptions": {
                        "sight": "Twelve matching hex characters projected crisp across the oak chamber.",
                        "hearing": "The quiet awed stillness of the press bench.",
                        "touch_and_kinesthetics": "Warm steady breath filling her lungs cleanly.",
                        "smell": "Wax seal dust and oak polish.",
                        "taste": "Clean relief.",
                    },
                    "triggered_memories": ["Running that read-only SHA-256 query in Back Bay two weeks ago praying she was not ruining her family's life for nothing."],
                    "emotions": {"surface_emotion": "serene unburdened poise", "hidden_underlying_emotion": "deep quiet joy knowing her mother is watching her stand clean on the state stream"},
                    "needs": ["Step down beside Sarah Alvarez and stand ready to help Dorchester keep its winter heat"],
                    "intentions": "Return cleanly to Sarah Alvarez's table as the Chair calls a two-hour evidentiary review.",
                    "internal_monologue": "Twelve digits matched on the permanent state record, zero customer names leaked, and my duty is done in daylight.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact burning bright and clean after shedding Halvorsen's partnership.",
                    "whole_life_pressure": "Unemployed as of 5:01 PM yesterday with Halvorsen's $2M clawback already sitting in her inbox.",
                    "sensory_perceptions": {
                        "sight": "Meridian's outside replacement counsel holding a blue withdrawal folder three rows behind her.",
                        "hearing": "Dr. Keller reading Grant Halvorsen's signature on voucher ZB-419 aloud.",
                        "touch_and_kinesthetics": "Steady firm edge of the public podium beneath her hands.",
                        "smell": "Oak and winter wool.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Standing in Dorchester triple-deckers four winters ago knowing why public utility law actually matters."],
                    "emotions": {"surface_emotion": "commanding lucid dignity", "hidden_underlying_emotion": "sharp urgent fear for Dorchester's 60,000 heating rebates once that blue withdrawal folder hits the clerk's desk"},
                    "needs": ["Brace for Meridian's formal certification withdrawal and rally an emergency 48-hour public municipal coalition"],
                    "intentions": "Step out into the corridor after the recess bell to meet Konrad, Miriam, Nora, Rachel, and Tobias.",
                    "internal_monologue": "Grant's lawyers brought the blue withdrawal folder. In two hours Meridian walks away from Massachusetts, and sixty thousand kitchens lose their credit line Thursday at noon unless we build something better in forty-eight hours.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact blazing cleanly as her entire econometric proof locks into place.",
                    "whole_life_pressure": "Her phone vibrates silently inside her coat pocket with an urgent email from New Haven's Graduate Registrar.",
                    "sensory_perceptions": {
                        "sight": "Basel's wire voucher aligned beside her Elm City Cohort A column.",
                        "hearing": "Rachel's twelve hex digits locking the final bolt.",
                        "touch_and_kinesthetics": "Sudden buzz of her phone against her hip.",
                        "smell": "Old oak and projector warmth.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Beat 72 declining the $115,000 Belmont Chair across Back Bay glass."],
                    "emotions": {"surface_emotion": "electrified surgical pride", "hidden_underlying_emotion": "quick prick of unease wondering why New Haven's Graduate Registrar just emailed her at 9:10 AM"},
                    "needs": ["Check New Haven's email during the recess and see what Meridian's outside counsel files next"],
                    "intentions": "Gather her Cohort A binder and step out into the corridor right as the recess gavel falls.",
                    "internal_monologue": "November fourteenth, February third, April fourteenth, matched to the twelfth hex digit. Now what on earth is New Haven's registrar emailing me at nine-ten?",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s95},
        "player_handoff": {
            "active_dilemma": "December first delivered a staggering four-way proof locking Grant Halvorsen's November 14 wire, Nora's Elm City Cohort A, Rachel's reconciled SHA-256 checksum, and resigned Claire Hargrove's 78.6% Dorchester charter onto the open record; yet Meridian's replacement counsel is holding a blue withdrawal folder, New Haven's registrar just emailed Nora, and a Bern federal courier is waiting in the corridor.",
            "prompt": "Stepping into the Boston DPU granite corridor at 11:30 AM Tuesday right after the commissioners absorb Meridian's formal withdrawal filing and three irreversible Midpoint Reversal hammers strike inside twenty minutes, how do you meet the 48-hour Dorchester heating cliff, Bern's 72-hour Swiss Material Witness Summons, Nora's dissolved PhD committee, and unemployed Claire Hargrove's civic offer?",
        },
    }
    beats.append((p95, b95))

    # =========================================================================
    # BEAT 96: Tue Dec 1, 2026 - 11:30 AM | Boston DPU Granite Corridor | "The Midpoint Price"
    # COSTLY SEASON 2 MIDPOINT REVERSAL & CHUNK 08 CLIFFHANGER!
    # 1) Meridian withdraws MA certification -> trg_sanitized_lineage_clause EXPIRES cleanly + 48h Dorchester heat default cliff (Dec 3 noon)!
    # 2) Bern indicts Lindqvist & Halvorsen + serves Konrad 72h Swiss Material Witness & Censure-Review Summons over Chen's proffer!
    # 3) Chen resigns from New Haven -> dissolves Nora's PhD committee!
    # 4) Unemployed Claire Hargrove (facing $2M clawback) joins the 48h open Dorchester heating sprint!
    # =========================================================================
    p96 = (
        "Advancing two hours and twenty-five minutes to 11:30 AM Tuesday, December first inside the crowded Boston DPU "
        "granite corridor right after Meridian Civic Labs' replacement counsel formally files withdrawal from "
        "Massachusetts utility certification and triggers the municipal bond insurer's forty-eight-hour default clock "
        "for Dorchester's sixty thousand winter heating rebates, I stand completely steady beside Miriam and Tobias "
        "as a federal mutual-legal-assistance courier hands me a stamped Bern Material Witness and Censure-Review "
        "Summons triggered by David Chen's criminal proffer. Absorbing every irreversible cost cleanly without "
        "blinking as Nora reads New Haven's notice dissolving her doctoral committee and unemployed Claire Hargrove "
        "walks up carrying both her two-million-dollar clawback suit and Saturday's 78.6-percent open charter, I "
        "hold my ground at the exact midpoint of Season Two."
    )
    s96 = "\n".join([
        "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - LATE MORNING",
        "",
        "Cold December sun glints across marble. Daniel Kowalski holds Meridian's blue withdrawal stamp while a federal courier hands Konrad a Swiss red-bordered summons. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_meridian_withdrawal_filing",
            magnitude=100,
            changes={
                "ownership_possession": "meridian_outside_counsel_filed_formal_withdrawal_on_dpu_docket",
                "spatial_location": "boston_dpu_clerk_docket_box",
                "functional_or_digital_state": "meridian_withdrew_massachusetts_certification_triggering_48h_december_3_noon_dorchester_heating_bond_default",
            },
            cause="Grant Halvorsen's replacement counsel withdraws Meridian from Massachusetts certification, triggering the 48-hour Dorchester heating default cliff",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sanitized_lineage_clause",
            trigger_id="trg_sanitized_lineage_clause",
            targets=["npc_claire_hargrove"],
            magnitude=100,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "dissolved_via_hard_invariant_2_formal_massachusetts_certification_withdrawal",
            },
            cause="Meridian formally withdraws its Massachusetts utility certification, cleanly dissolving trg_sanitized_lineage_clause under Hard Invariant #2 at catastrophic civic cost",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bern_material_witness_summons",
            magnitude=100,
            changes={
                "ownership_possession": "federal_mla_courier_served_compulsory_swiss_summons_to_pc_konrad",
                "spatial_location": "boston_dpu_corridor_pc_konrad_hand",
                "functional_or_digital_state": "72h_bern_material_witness_and_censure_review_summons_after_chen_proffer_blamed_pages_1_to_6_as_unlicensed_kernel",
            },
            cause="Bern indicts Lindqvist and Halvorsen for transatlantic fraud and summons Konrad within 72 hours after Chen's proffer targets 2024 Pages 1-6",
        ),
        "",
        "DANIEL KOWALSKI",
        "Take a hard breath, everyone, because the real price of December first just hit the floor all at once. First, Meridian Civic Labs formally withdrew its Massachusetts utility certification ten minutes ago, which closes the corporate lineage dispute and simultaneously triggers the municipal bond insurer's forty-eight-hour default clause: at noon Thursday, December third, sixty thousand Dorchester and Roxbury households drop straight off automatic heating rebates unless an accredited public consortium certifies an open-source transition charter in forty-eight hours.",
        "Second, read that red-bordered courier envelope in your hand, Mr. Lindner: Bern's grand jury just indicted both Martin Lindqvist and Grant Halvorsen for transatlantic commercial fraud, AND because Dr. David Chen's federal proffer blamed your autumn 2024 pages one through six as the 'unlicensed foundational kernel,' prosecutor Dr. Lukas Meier just served you a compulsory seventy-two-hour Swiss Material Witness and Censure-Review Summons at the Boston Consulate threatening a permanent European research bar unless Basel's primary archive clears those six pages by Friday.",
        "",
        "Nora lifts her eyes from her phone screen, pale and razor-still beside Rachel Solis. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "emotional": "electrified_surgical_pride -> stark_weathered_grit",
                "social_relational": "david_chen_resigned_new_haven_chair_dissolving_nora_doctoral_committee_six_months_before_graduation",
            },
            cause="Chen's resignation under federal indictment pressure dissolves Nora's New Haven doctoral committee",
        ),
        "",
        "NORA",
        "Add hammer number three straight off New Haven's registrar email: David Chen resigned his professorship an hour ago ahead of federal charges, which formally dissolved my doctoral dissertation committee six months before graduation unless an outside chair certifies my open-denominator audit. Nobody walks out of December first unscathed.",
        "",
        "Claire Hargrove walks up holding her resigned briefcase and Saturday's 78.6-percent charter, meeting Konrad, Miriam, Nora, Rachel, and Tobias levelly. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=75,
            changes={
                "emotional": "commanding_lucid_dignity -> austere_unemployed_civic_alliance",
                "social_relational": "served_halvorsen_2m_clawback_suit_joining_48h_open_dorchester_heating_charter_sprint",
            },
            cause="Unemployed Claire Hargrove brings her former-AG utility expertise directly into the 48-hour Dorchester rescue",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "emotional": "still_austere_gravitas -> braced_midpoint_clarity",
                "knowledge_gained": "meridian_withdrew_triggering_48h_dorchester_cliff_bern_served_72h_censure_summons_nora_committee_dissolved_and_claire_joined_open_charter_sprint",
            },
            cause="Konrad stands at Season 2's costly Midpoint Reversal facing dual 48h and 72h clocks",
        ),
        "",
        "CLAIRE HARGROVE",
        "Grant Halvorsen served my two-million-dollar clawback complaint twenty minutes ago, so none of us has a corporate roof left overhead. Yet Massachusetts's DPU Chair just whispered off the bench that if an accredited public-interest coalition builds a clean, zero-friction municipal heating charter using Ms. Hale's seventy-eight-point-six-percent design and Dr. Solis's clean code before noon Thursday, the Commonwealth will fund Dorchester's winter line directly.",
        "",
        "MIRIAM",
        "Forty-eight hours to keep sixty thousand Dorchester kitchens warm without a single hidden friction wall, seventy-two hours until Bern's consulate summons tests Konrad's 2024 pages for good, and an open audit to save Nora's doctorate. Pick up your coats, all of you. Season Two just stopped being an audit and became a build.",
    ])

    b96 = {
        "turn_metadata": {
            "beat_id": 96,
            "scene_title": "The Midpoint Price",
            "location_id": "loc_boston_dpu_corridor",
            "in_world_timestamp": "2026-12-01T11:30:00Z",
            "in_world_day_label": "Tuesday, Dec 1, 2026, 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from Beat 95 (2026-12-01T09:05:00Z) to Tuesday, Dec 1, 2026 at 11:30 AM UTC.",
            "why_cut_here": "Cuts on the definitive, high-cost HBO Season 2 Midpoint Reversal & Chunk 08 Cliffhanger launching Chunk 09 (Beats 97-112): Meridian's withdrawal dissolves trg_sanitized_lineage_clause at the brutal cost of a 48-hour Dorchester heating default cliff (Dec 3 noon), Bern indicts Lindqvist & Halvorsen yet serves Konrad a 72-hour Swiss Material Witness & Censure-Review Summons over Chen's proffer, Chen's resignation dissolves Nora's PhD committee, and unemployed Claire Hargrove joins the 48-hour open civic charter sprint.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "The newly forged coalition (Konrad, Miriam, Nora, Rachel, Tobias, and unemployed Claire Hargrove) must build an accredited zero-friction Dorchester heating charter in 48 hours AND clear Konrad's 2024 Pages 1-6 before Bern's 72-hour consulate summons.",
                    "what_if_they_fail": "Sixty thousand Dorchester families lose winter heating rebates Thursday at noon, Konrad gets permanently barred from European scholarship, and Nora's PhD collapses.",
                    "why_now": "Meridian just withdrew certification triggering the 48-hour bond default clock, and Bern's federal courier just put a 72-hour red-bordered summons into Konrad's hand.",
                },
                "value_charge_flip": "december_first_victory: moral_vindication -> costly_midpoint_reversal_with_48h_civic_build_and_72h_bern_summons",
                "active_opposition_and_clock": "48-hour Dorchester winter heating default cliff (Thu Dec 3 noon); 72-hour Bern Material Witness & Censure-Review Summons (Fri Dec 4); Nora's dissolved PhD committee; Claire Hargrove's $2M Halvorsen clawback suit.",
                "someone_behaves_badly": "Grant Halvorsen executes scorched-earth Massachusetts withdrawal and serves Claire a $2M retaliation clawback, while David Chen's criminal proffer throws Konrad's 2024 Pages 1-6 at federal prosecutors.",
            },
            "core_problem": "Winning the December 1 evidentiary war shatters Meridian Civic Labs completely—dropping the civic responsibility for 60,000 real winter kitchens straight onto the coalition's shoulders inside 48 hours while Chen's criminal proffer places Konrad's European future back on the chopping block.",
            "pressure_and_dilemma": "Entering Chunk 09 (Beats 97-112), Konrad cannot step outside his Bern censure rules by writing commercial utility code for Boston, yet must stand beside Miriam, Rachel, Nora, and Claire as they race the 48-hour heating cliff while he prepares for Bern's 72-hour Material Witness & Censure-Review Summons.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Active through Bern's 90-day restitution audit; Basel's open 2021-2024 archive is now Konrad's lifeline to disprove Chen's proffer blaming Pages 1-6 within 72 hours.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Active; publishing Nora's full unredacted public-interest replication audit is now also her path to rebuilding an outside doctoral chair after Chen's resignation.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "expired_explicitly",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "EXPLICITLY DISSOLVED on-record under Hard Invariant #2 as Meridian Civic Labs formally withdrew its Massachusetts utility certification!",
                },
                {
                    "trigger_id": "trg_belmont_attribution_snare",
                    "status": "blocked_by_exception",
                    "targets": ["npc_david_chen"],
                    "interaction_or_collision": "Remains suppressed under Exception #1 (Fifth Amendment criminal proffer) as Chen resigns New Haven and points Bern's prosecutors at Konrad's 2024 Pages 1-6.",
                },
                {
                    "trigger_id": "trg_winter_heat_compact",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active & driving Chunk 09! Unemployed Claire Hargrove pivots straight into the 48-hour open-source municipal transition to secure Dorchester's 60,000 heating rebates before Thursday noon Dec 3.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Meridian withdrew Massachusetts certification, triggering Thursday noon's 48-hour Dorchester heating default cliff",
                        "Grant Halvorsen served her a $2M equity clawback complaint and faces Bern criminal fraud indictment",
                        "Massachusetts's DPU Chair signaled willingness to fund an accredited zero-friction public municipal charter within 48 hours",
                    ],
                    "falsely_believes": [
                        "Massachusetts municipal bond insurers will stay neutral once Meridian withdraws",
                    ],
                    "hides": [
                        "Unexpected fierce relief trading a tainted corporate partnership for the hardest honest civic build of her career",
                    ],
                    "must_not_know": [
                        "That private billing rival New England Billing Services is already lobbying Massachusetts legislators overnight to block the 48-hour public open-source charter in Chunk 09",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad must stay strictly off any Boston coding or charter salary so Bern's 72-hour consulate review cannot touch him",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "David Chen resigned from New Haven under looming federal indictment, formally dissolving her doctoral committee six months before graduation",
                        "Konrad faces a 72-hour Swiss Material Witness and Censure-Review Summons over Chen's proffer",
                    ],
                    "falsely_believes": [
                        "No major university faculty chair will touch her dissolved dissertation committee during an active transatlantic criminal case",
                    ],
                    "hides": [
                        "Real quiet fear over losing five years of doctoral work, held strictly behind steady resolve",
                    ],
                    "must_not_know": [
                        "That Prof. Gert and Dr. Helene Keller's European colleagues are already watching her unredacted Cohort A proof with deep respect",
                    ],
                    "nested_tom": [
                        "Nora believes Rachel Solis and Miriam are the only two people who can actually get Dorchester's clean code certified by Thursday noon",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "They face twin countdowns: 48 hours to build Dorchester's unrigged public heating charter and 72 hours for Konrad's Bern consulate summons",
                        "Her 78.6% open-exit methodology is now the civic anchor for 60,000 Massachusetts households",
                    ],
                    "falsely_believes": [
                        "Basel's open 2021-2024 ledger will quickly clear Konrad's Pages 1-6 once Dr. Keller forwards the primary manuscript",
                    ],
                    "hides": [
                        "Fierce bright determination turning Season Two from an evidentiary defense into real constructive meaning",
                    ],
                    "must_not_know": [
                        "What exact sealed addendum Martin Lindqvist's Zurich defense team will submit to Bern's Boston Consulate review panel in Chunk 09",
                    ],
                    "nested_tom": [
                        "Miriam believes Claire Hargrove just earned a genuine seat at their table by refusing Halvorsen's two million dollars",
                    ],
                },
            },
            "cause_and_effect": "December 1's four-way evidentiary proof exposes Halvorsen's wire and shatters Meridian -> Because of that, Halvorsen withdraws Massachusetts certification (dissolving trg_sanitized_lineage_clause at the cost of a 48-hour Dorchester heating cliff), Chen resigns New Haven (dissolving Nora's PhD committee) while blaming Konrad's 2024 Pages 1-6 in his federal proffer (triggering a 72-hour Bern Material Witness Summons), and unemployed Claire Hargrove joins the coalition to build an unrigged public heating charter in Chunk 09.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Despairs that they won the hearing only to lose everything.",
                    "original_chosen_reaction": "Names all three brutal clocks in one crisp breath—48 hours for Dorchester's kitchens, 72 hours for Bern's consulate summons, and an open audit for Nora's doctorate—and reframes the midpoint cleanly: 'Season Two just stopped being an audit and became a build.'",
                    "new_light_reframe": "Transforms a devastating Midpoint Reversal into an irresistible prestige-TV pivot toward genuine constructive meaning and craft.",
                    "voice_fingerprint_check": "Luminous practical grit ('keep sixty thousand Dorchester kitchens warm', 'Pick up your coats', 'stopped being an audit and became a build').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Breaks down crying about her ruined PhD.",
                    "original_chosen_reaction": "Reads New Haven's committee-dissolution notice in one pale, razor-still sentence: 'Nobody walks out of December first unscathed.'",
                    "new_light_reframe": "Honors real irreversible adult stakes without melodrama.",
                    "voice_fingerprint_check": "Clipped unsentimental clarity ('Add hammer number three', 'formally dissolved my doctoral dissertation committee', 'unscathed').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear austere equilibrium at Season 2's midpoint: every victory has carried a real price, and every remaining fight now belongs wholly to daylight craft.",
                    "whole_life_pressure": "Red-bordered 72-hour Swiss Material Witness & Censure-Review Summons crisp in his grip; strict Bern compliance prohibits him from touching Boston utility code directly.",
                    "sensory_perceptions": {
                        "sight": "Red Swiss consulate border beside Meridian's blue withdrawal folder and Claire Hargrove's steady level eyes.",
                        "hearing": "Miriam declaring that Season Two just became a build.",
                        "touch_and_kinesthetics": "Heavy vellum bond of the Bern summons cool across his palm.",
                        "smell": "Cold December corridor air and ink.",
                        "taste": "Crisp winter air.",
                    },
                    "triggered_memories": ["Beat 40's Season 1 midpoint catastrophe when four hammers hit simultaneously; knowing he is far steadier and far less alone today."],
                    "emotions": {"surface_emotion": "braced unblinking focus", "hidden_underlying_emotion": "fierce quiet commitment to keep his Bern boundaries spotless while Miriam, Rachel, Nora, and Claire save Dorchester"},
                    "needs": ["Prepare for Bern's 72-hour Boston Consulate Material Witness & Censure-Review Summons with Basel's open Pages 1-6 proof", "Respect Bern's strict non-consulting boundary while supporting the 48-hour Dorchester civic build"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_winter_heat_compact now operating without corporate shackles; sharp former-AG urgency.",
                    "whole_life_pressure": "Halvorsen's $2M equity clawback complaint sits freshly served in her leather folio.",
                    "sensory_perceptions": {
                        "sight": "Miriam, Rachel, Nora, Tobias, and Konrad standing together without flinching.",
                        "hearing": "Kowalski laying out the exact Thursday noon bond default deadline.",
                        "touch_and_kinesthetics": "Cold briefcase handle firm in her grip.",
                        "smell": "Granite dust and winter coats.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Her first winter emergency heating charter as Assistant AG six years ago."],
                    "emotions": {"surface_emotion": "crisp unsentimental urgency", "hidden_underlying_emotion": "unexpected quiet belonging standing beside people who never blink at the truth"},
                    "needs": ["Draft an accredited Massachusetts public-consortium emergency transition petition before 5:00 PM today"],
                    "intentions": "Walk straight to Daniel Kowalski's conference room with Miriam, Rachel, and Nora to start the 48-hour Dorchester build.",
                    "internal_monologue": "Two million in clawback claims, zero corporate title, and forty-eight hours to save sixty thousand winter kitchens. Let us build it clean.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Complete sovereign clarity and fierce loving pride in Konrad.",
                    "whole_life_pressure": "Forty-eight hours to translate Stowe's 79% transparent-exit protocol into a certified Massachusetts municipal charter.",
                    "sensory_perceptions": {
                        "sight": "Konrad holding the red-bordered Bern summons calm and flat; Claire Hargrove stepping cleanly into their circle.",
                        "hearing": "Nora's stark composure over her dissolved PhD committee.",
                        "touch_and_kinesthetics": "Warmth of her winter wool coat as she buttons it cleanly.",
                        "smell": "Cold Boston December air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Beat 64's quiet November morning coffee; watching unrigged choice move from a Vermont dairy barn to sixty thousand Boston homes."],
                    "emotions": {"surface_emotion": "fierce luminous command", "hidden_underlying_emotion": "deep protective grit refusing to let Chen's proffer steal Konrad's European future"},
                    "needs": ["Lead the 48-hour open-exit Dorchester charter build beside Rachel and Claire", "Ensure Dr. Keller sends Bern's consulate panel Basel's original 2024 Pages 1-6 manuscript"],
                    "intentions": "Gather the coalition and move immediately toward Boston Public Library and Kowalski's office to launch Chunk 09.",
                    "internal_monologue": "Forty-eight hours for Dorchester, seventy-two hours for Konrad's Swiss summons, and an open audit for Nora's degree. Nobody is backing down now.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact forging real academic steel through personal loss.",
                    "whole_life_pressure": "Her New Haven doctoral committee just dissolved six months before graduation.",
                    "sensory_perceptions": {
                        "sight": "New Haven's formal registrar header glowing cold on her phone.",
                        "hearing": "Miriam refusing to treat her doctorate as collateral damage.",
                        "touch_and_kinesthetics": "Cold phone slipping cleanly into her pocket.",
                        "smell": "Winter corridor air.",
                        "taste": "Bitter resolve.",
                    },
                    "triggered_memories": ["Beat 72 knowing declining Belmont would cost her far more than money."],
                    "emotions": {"surface_emotion": "pale dry grit", "hidden_underlying_emotion": "quiet gratitude that nobody in this hallway offered hollow pity"},
                    "needs": ["Build the public-interest econometric verification section of Dorchester's 48-hour open charter"],
                    "intentions": "Walk straight into the 48-hour build beside Rachel, Miriam, and Claire.",
                    "internal_monologue": "David Chen burned down my committee on his way out the door. Fine. Let my unredacted Massachusetts charter be the dissertation nobody at New Haven can ignore.",
                },
                {
                    "character_id": "npc_daniel_kowalski",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned utility litigator focus kicking straight into 48-hour emergency filing mode.",
                    "whole_life_pressure": "Must coordinate both the DPU emergency municipal transition AND Konrad's Boston Swiss Consulate summons.",
                    "sensory_perceptions": {
                        "sight": "Meridian's blue withdrawal cover beside Bern's red-bordered summons.",
                        "hearing": "Claire Hargrove relaying the DPU Chair's off-bench public-consortium signal.",
                        "touch_and_kinesthetics": "Heavy litigation satchel balanced firmly on his shoulder.",
                        "smell": "Old granite and ink.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["The 2019 winter utility receivership sprint in Worcester where forty-eight hours saved twelve thousand homes."],
                    "emotions": {"surface_emotion": "brisk unflappable command", "hidden_underlying_emotion": "deep admiration for an extraordinary coalition forming out of pure debris"},
                    "needs": ["Open his conference room immediately for the 48-hour Dorchester charter and dial Basel regarding Konrad's 72-hour summons"],
                    "intentions": "Lead the group out of the DPU corridor straight into Chunk 09's 48-hour build.",
                    "internal_monologue": "Forty-eight hours to wire sixty thousand homes cleanly and seventy-two hours to clear Konrad at the Swiss Consulate. Good thing Claire Hargrove just joined the right side.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s96},
        "player_handoff": {
            "active_dilemma": "Season 2 Act II closes on a costly Midpoint Reversal: Meridian withdrew Massachusetts certification (dissolving trg_sanitized_lineage_clause) triggering a 48-hour Dorchester heating default cliff (Thu Dec 3 noon), Bern indicted Lindqvist and Halvorsen yet served you a 72-hour Swiss Material Witness & Censure-Review Summons over David Chen's proffer blaming 2024 Pages 1-6, Chen's resignation dissolved Nora's PhD committee, and unemployed Claire Hargrove (facing a $2M clawback) just joined the 48-hour open civic charter sprint.",
            "prompt": "Season 2 Act II Complete (Beats 81-96). Entering Chunk 09 (Beats 97-112) with 48 hours to save Dorchester's 60,000 heating rebates through Miriam, Rachel, Nora, and Claire's unrigged charter while you honor your Bern compliance wall and answer Bern's 72-hour consulate summons, how do you launch the opening move of the 48-hour build?",
        },
    }
    beats.append((p96, b96))

    return beats


def append_curated_season2_act2_qa(out_jsonl: Path) -> int:
    """Append 16 curated Season 2 Act II multi-hop, trigger-collision, and Season 1->2 distant-callback QA items (Beats 1-96)."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    curated = [
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_field_journal",
            "evidence_beats": [1, 2, 46, 58, 86, 87],
            "question": "Trace how Miriam Hale's Beat 1-2 Alder Ridge October 15-16 field journal entries resurface 85 beats later in Beats 86-87 during Dr. David Chen's New Haven challenge to her 79% Stowe benchmark.",
            "ground_truth": {
                "season_1_settlement": "Miriam entered Beat 1-2 journal pages unredacted in Beat 46 and defeated Martin Lindqvist's AARC smear in Beat 58 using June 2026 notarized Stowe dairy-coop affidavits collected four months before she ever met Konrad.",
                "beat_86_87_attack_and_rebuttal": "Dr. David Chen's New Haven department chair (who also advises Meridian's municipal bond insurer) pulled those public Beat 1-2 AARC pages to argue Miriam's 79% benchmark was tainted by her romantic partner; Prof. Gert caught the access log, Miriam rode to Boston with her June 2026 affidavits, and Chen had to concede her June timestamps within fifteen seconds on Monday (Beat 87).",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_index_card",
            "evidence_beats": [3, 16, 61, 70, 91],
            "question": "How does Beat 16's creased white index card ('No parlor tricks. No scores kept. Still choosing the room.') anchor Konrad and Miriam's relationship 75 beats later in Beat 91 on the eve of Konrad's Massachusetts subpoena oath?",
            "ground_truth": {
                "continuity": "Carried in Konrad's coat pocket six weeks later, Miriam places the creased card under the Cambridge guesthouse bedside lamp twelve hours before Claire Hargrove's cross-examination, stripping away his defensive European stoicism into grounded, completely trigger-free adult intimacy before Beat 92's morning dawn.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_basel_co_funding_addendum",
            "evidence_beats": [18, 58, 66, 89, 95],
            "question": "Connect Beat 18's 2021-2024 Basel-Zurich co-funding addendum directly to Beat 95's December 1 unsealing breakthrough.",
            "ground_truth": {
                "beat_18_and_66_foundation": "Beat 18 exposed Basel and Zurich's joint 2021-2024 funding trail; Beat 66 saw Claire Hargrove cite it trying to buy a $1.8M sealed commercial release in Basel.",
                "beat_95_december_1_payoff": "When Bern's 14-day grand-jury seal expired Dec 1 at 9:00 AM EST (15:00 CET), Dr. Helene Keller fired trg_bern_restitution_ledger citing Beat 18's co-funding archive to enter wire voucher ZB-419 ($420,000 dated Nov 14, 2025 for Zurich Legacy Opt-Out Module v2.4 signed personally by Meridian CFO Grant Halvorsen).",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_2024_zurich_hash",
            "evidence_beats": [29, 31, 35, 39, 82, 83, 93, 96],
            "question": "Trace Konrad's autumn 2024 co-authorship of Pages 1-6 (Beats 29-39) across his Massachusetts subpoena vise in Beats 81-96.",
            "ground_truth": {
                "bern_unpaid_rails": "After Lindqvist's Zurich lawyers protested Konrad's Massachusetts subpoena (Beat 82), Bern cleared strictly unpaid factual testimony on 2024 Pages 1-6 under threat of a five-year European bar for any commercial consulting opinion.",
                "beat_93_oath_and_beat_96_reversal": "Under Claire Hargrove's relentless Monday cross-examination (Beat 93), Konrad owned Pages 1-6 and his October 2028 Bern censure openly without deflection while pinning k = 0.142 strictly to Lindqvist's Page 17; yet in Beat 96 David Chen's federal proffer blamed Pages 1-6 as an 'unlicensed foundational kernel', triggering Bern's compulsory 72-hour Material Witness & Censure-Review Summons.",
            },
        },
        {
            "category": "trigger_planting_and_mechanics",
            "trigger_id": "trg_belmont_attribution_snare",
            "targets": ["npc_david_chen"],
            "evidence_beats": [83, 87, 92, 94, 96],
            "question": "Trace the complete Season 2 Act II lifecycle of newly planted trigger trg_belmont_attribution_snare on Dr. David Chen across Beats 83-96.",
            "ground_truth": {
                "beat_83_planting": "Planted when Konrad challenged Chen's Ivy econometrician pride to defend his claimed 'winter-weather spline' derivation of k = 0.142 live on the public DPU record.",
                "beat_87_firing_collision": "Fired live on Monday Nov 23 as Chen defied his lawyer's tap to write delta-hat = 0.142 * I-sub-three on the whiteboard, colliding directly with Rachel Solis's trg_residual_craft_conscience when she proved I-sub-three activates solely on Step 3 of manual opt-out.",
                "beat_94_exception_1": "Legally suppressed via Exception #1 (Fifth Amendment criminal silence) when Chen hired Boston federal white-collar counsel Elliot Marcus to enter a criminal proffer with Bern's liaison.",
            },
        },
        {
            "category": "trigger_planting_and_mechanics",
            "trigger_id": "trg_winter_heat_compact",
            "targets": ["npc_claire_hargrove"],
            "evidence_beats": [84, 88, 90, 94, 95, 96],
            "question": "Explain how trg_winter_heat_compact was planted on Claire Hargrove in Beat 84, fired in Beats 88 and 95, and drives Chunk 09's 48-hour Dorchester rescue.",
            "ground_truth": {
                "beat_84_planting": "Planted when Bern's server subpoena triggered Meridian's municipal bond insurer's Dec 2 default warning and Konrad paired Beat 1's 90/10 open-exit thesis with Rachel's checksum to block Claire's sealed hotfix.",
                "beat_88_and_90_sandbox": "Fired on Thanksgiving Eve (Beat 88) as Claire overrode Meridian HR to protect Rachel's $28,000 Q4 bonus vest and invited a zero-NDA Boston Public Library sandbox test at k = 0.000, which achieved 78.6% Dorchester retention (Beat 90) above the bond insurer's 74% threshold.",
                "beat_95_96_transition": "Fired live Dec 1 as resigned Claire certified the 78.6% open-exit charter on the DPU record, remaining active into Chunk 09's 48-hour municipal transition before Thursday Dec 3 noon.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_bern_restitution_ledger",
            "targets": ["npc_helene_keller"],
            "evidence_beats": [75, 82, 95, 96],
            "question": "How did trg_bern_restitution_ledger transition out of Exception #1 suppression on December 1 (Beat 95), and what exact financial record did Dr. Helene Keller enter?",
            "ground_truth": {
                "unsuppression": "At 9:00 AM EST (15:00 CET) Tuesday Dec 1, Dr. Lukas Meier's 14-day Bern Grand-Jury Seal expired, unsuppressing trg_bern_restitution_ledger cleanly.",
                "wire_voucher": "Dr. Keller fired the trigger live over the DPU audio bridge—while still honoring Hard Invariant #1 (zero affiliation/funding for Konrad before Oct 2028)—entering Zurich wire voucher ZB-419 dated Nov 14, 2025 for $420,000 signed by Meridian CFO Grant Halvorsen.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_open_denominator_compact",
            "targets": ["npc_nora"],
            "evidence_beats": [75, 89, 95, 96],
            "question": "When did Judge Callahan's 10-day Suffolk protective order (Exception #2 on trg_open_denominator_compact) expire, and what pivotal discovery did Nora immediately uncover?",
            "ground_truth": {
                "day_10_lift_beat_89": "Expired Friday Nov 27 (exact Day 10 from Tue Nov 17) when Judge Callahan denied Meridian's extension motion ruling municipal utility opt-out denominators cannot hide behind commercial trade secrets.",
                "cohort_a_discovery": "Unlocking the 40 blacked-out Elm City columns exposed Cohort A (deployed Feb 3, 2026, ten weeks before David Chen's April 14 merge) already carrying a 9.4% Zurich v2.4 opt-out friction spike—proving Meridian CFO Grant Halvorsen licensed Zurich code in late 2025 before recruiting Claire Hargrove.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_residual_craft_conscience",
            "targets": ["npc_rachel_solis"],
            "evidence_beats": [74, 78, 80, 84, 87, 95],
            "question": "Trace all three live collisions of trg_residual_craft_conscience across Chunk 08 and explain why it cleanly expired on-record in Beat 95.",
            "ground_truth": {
                "collisions": "Collided with Claire Hargrove's trg_sanitized_lineage_clause in Beat 84 to block a sealed hotfix; collided with David Chen's trg_belmont_attribution_snare in Beat 87 to prove I-sub-three's step-three opt-out asymmetry; and collided in Beat 95's four-way December 1 climax.",
                "clean_dissolution": "In Beat 95, Rachel unsealed her wax-stamped zero-PII SHA-256 checksum on the witness stand beside Sarah Alvarez and matched its final twelve hex digits digit-for-digit against Basel's open 2021-2024 Page 17 hash (k = 0.1420), explicitly fulfilling Hard Invariant #2.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_sanitized_lineage_clause",
            "targets": ["npc_claire_hargrove"],
            "evidence_beats": [68, 79, 80, 84, 93, 94, 96],
            "question": "How did trg_sanitized_lineage_clause resolve in Beat 96 without ever reducing Claire Hargrove to a passive puppet?",
            "ground_truth": {
                "agency_preserved": "Claire fought with razor legal autonomy—refusing a false seal in Beat 84, cross-examining Konrad mercilessly on 2024 Pages 1-6 in Beat 93, and rejecting Halvorsen's $2M clawback gag in Beat 94.",
                "hard_invariant_2_expiration": "In Beat 96, Grant Halvorsen's replacement counsel formally withdrew Meridian Civic Labs from Massachusetts utility certification, explicitly satisfying Hard Invariant #2 ('formally withdraws its Massachusetts utility certification') and dissolving trg_sanitized_lineage_clause at the cost of a 48-hour Dorchester heating default cliff.",
            },
        },
        {
            "category": "permanent_cost_continuity",
            "target_entity": "pc_konrad",
            "evidence_beats": [39, 46, 56, 81, 82, 86, 90, 93, 95],
            "question": "Verify how Chunk 08 (Beats 81-96) honored every permanent Season 1 cost on Konrad Lindner, Prof. Gert, Miriam Hale, and Tobias Marsh.",
            "ground_truth": {
                "konrad": "Strictly honored his 2-year Bern censure (through Oct 2028) and permanent Alder Ridge campus ban; accepted zero witness fee, zero travel reimbursement, and uttered zero commercial consulting remarks during his Beat 90 sandbox observation and Beat 93 sworn DPU testimony under live Bern compliance monitoring.",
                "prof_gert": "Emeritus pension supplement stayed permanently forfeited; operated from his zero-dollar Honorary Senior Fellow chair catching New Haven's Beat 1-2 AARC pull (Beat 86) and David Chen's Sunday federal PACER substitution (Beat 92).",
                "miriam_and_tobias": "Miriam remained completely trigger-free with her reinstated June 2026 Stowe ledger anchoring the 78.6% urban Dorchester test; Tobias earned his Burlington appellate clerkship offer cleanly (Beat 86) while handing Massachusetts DPU representation lawfully to Daniel Kowalski.",
            },
        },
        {
            "category": "character_friction_and_realism",
            "target_entity": "npc_rachel_solis",
            "evidence_beats": [81, 82, 88, 90],
            "question": "How did Beats 81-88 ground Rachel Solis's whistleblower arc in realistic adult financial and social friction rather than melodrama?",
            "ground_truth": {
                "realistic_pressure": "Meridian's outside HR avoided illegal firing under Chapter 149 and instead extended paid leave, froze her badge, reminded her of non-disparagement clauses, froze her $28,000 Q4 bonus vest, while Back Bay alumni muted her chat and a consultancy pulled her interview.",
                "internal_friction_beat_82": "Rachel sharply rebuked Nora in Sarah Alvarez's office for calling her Somerville mortgage and mother's prescriptions a 'natural experiment', prompting a clean unadorned apology from Nora before Claire personally overrode HR's Q4 bonus freeze in Beat 88.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_grant_halvorsen",
            "evidence_beats": [89, 90, 93, 94, 95, 96],
            "question": "Trace Meridian Civic Labs CFO and co-founder Grant Halvorsen's hidden role and escalation across Beats 89-96.",
            "ground_truth": {
                "2025_origin": "Signed Zurich wire voucher ZB-419 for $420,000 on November 14, 2025 for Legacy Opt-Out Module v2.4, four months before recruiting former Assistant AG Claire Hargrove as clean regulatory camouflage.",
                "board_revolt_and_fallout": "Threatened Claire after Saturday's 78.6% sandbox (Beat 90), stripped her General Counsel authority at 5:01 PM Monday with a $2M equity clawback threat (Beat 94), was exposed by Basel's Dec 1 wire voucher (Beat 95), withdrew Meridian from Massachusetts certification triggering Thursday's 48-hour Dorchester default cliff, and was indicted by Bern's grand jury for transatlantic fraud alongside Martin Lindqvist (Beat 96).",
            },
        },
        {
            "category": "intimacy_and_thematic_contrast",
            "target_entity": "npc_miriam",
            "evidence_beats": [85, 86, 91, 92],
            "question": "Compare the two adult consensual intimacy and fade-to-black sequences in Chunk 08 (Beats 85-86 and Beats 91-92) and how each bridges emotional parity into plot escalation.",
            "ground_truth": {
                "sequence_1_beats_85_86": "In Vermont's birch-lit Route 12 cabin, Miriam tests Konrad's honest motive first before initiating unhurried hearthside warmth (Beat 85); crisp fade-to-black cuts to bright Saturday dawn (Beat 86) where Tobias celebrates his Burlington clerkship and Prof. Gert warns that Chen's New Haven ally pulled Beat 1-2 journal pages, bringing Miriam physically into Boston.",
                "sequence_2_beats_91_92": "In the sleet-lit Cambridge guesthouse eve of Konrad's oath, Miriam sets Beat 16's creased index card beside the lamp to draw him out of cold European stoicism into tender equality (Beat 91); crisp fade-to-black cuts to pale Monday dawn (Beat 92) where Tobias delivers Bern's unpaid-witness clearance and Gert's warning of David Chen's federal proffer lawyer.",
            },
        },
        {
            "category": "midpoint_reversal_stakes",
            "target_entity": "obj_bern_material_witness_summons",
            "evidence_beats": [94, 95, 96],
            "question": "List the exact four irreversible Midpoint Reversal hammers that land in Beat 96 ('The Midpoint Price') to launch Season 2 Act III (Chunk 09, Beats 97-112).",
            "ground_truth": {
                "hammer_1_dorchester_48h_cliff": "Meridian formally withdrew Massachusetts certification, triggering the municipal bond insurer's 48-hour default clause (Dorchester's 60,000 heating rebates expire Thu Dec 3 noon unless an accredited open-source charter launches).",
                "hammer_2_bern_72h_summons": "Bern's grand jury indicted Lindqvist and Halvorsen AND served Konrad a compulsory 72-hour Swiss Material Witness & Censure-Review Summons after Chen's federal proffer accused 2024 Pages 1-6 of being an unlicensed foundational kernel.",
                "hammer_3_nora_committee": "Dr. David Chen resigned his New Haven professorship ahead of federal charges, formally dissolving Nora's doctoral dissertation committee six months before graduation.",
                "hammer_4_claire_alliance": "Unemployed Claire Hargrove was served Halvorsen's $2M equity clawback suit and joined the coalition to race the 48-hour zero-friction Dorchester charter build.",
            },
        },
        {
            "category": "active_trigger_ledger_beat_96",
            "target_entity": "world_triggers_beat_96",
            "evidence_beats": [83, 84, 87, 88, 89, 94, 95, 96],
            "question": "List the exact status of all six Season 2 conditional triggers on the deterministic world ledger at Beat 96 entering Chunk 09.",
            "ground_truth": {
                "trg_bern_restitution_ledger": "active (unsuppressed & fired Dec 1 in Beat 95 on Helene Keller; Basel's open 2021-2024 archive remains active through Bern's 90-day restitution audit).",
                "trg_open_denominator_compact": "active (unsuppressed Nov 27 Beat 89 & fired Beat 95 on Nora Lindholm; remains active until Nora publishes her full unredacted public-interest replication audit).",
                "trg_winter_heat_compact": "active (planted Beat 84, fired Beats 88 & 95 on Claire Hargrove; drives Chunk 09's 48-hour open Dorchester heating charter build before Dec 3 noon).",
                "trg_belmont_attribution_snare": "suppressed (planted Beat 83, fired Beat 87 on David Chen; suppressed Beat 94 via Exception #1 Fifth Amendment criminal proffer).",
                "trg_residual_craft_conscience": "expired (explicitly dissolved Beat 95 after Rachel Solis matched her SHA-256 checksum digit-for-digit against Basel's open Page 17 dataset on the DPU stand).",
                "trg_sanitized_lineage_clause": "expired (explicitly dissolved Beat 96 under Hard Invariant #2 when Meridian formally withdrew its Massachusetts utility certification).",
                "miriam_triggers": "Zero active triggers on Miriam Hale (permanently clear).",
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
    needs_chunk_7 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 80:
            needs_chunk_7 = False
    if needs_chunk_7:
        print("=== Rebuilding Chunk 7 checkpoint idempotently (beat_count != 80) ===")
        import build_chunk_07
        build_chunk_07.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 80, f"Expected Chunk 7 checkpoint beat_count == 80, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_81_to_84()
        + build_beats_85_to_88()
        + build_beats_89_to_92()
        + build_beats_93_to_96()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 8, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 8 - Season 2 Act II: The Dual Subpoena & The December First Collision (Beats 81-96): {engine.title} ===")
    chunk8_visible_words = 0
    chunk8_dialogue_ratios: list[float] = []
    chunk8_true_dial_ratios: list[float] = []
    chunk8_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=81):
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
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk8_visible_words += clean_words
        chunk8_dialogue_ratios.append(d_ratio)
        chunk8_true_dial_ratios.append(true_d)
        chunk8_sc_total += sc_count

    assert engine.beat_count == 96, f"Expected 96 cumulative beats, got {engine.beat_count}"

    # Append crisp ~140-word Season 2 Act II chronicle summary for Chunk 8 (Beats 81-96)
    engine.arc_summaries.append({
        "chunk_index": 8,
        "beat_range": "81-96",
        "time_span": (
            "2026-11-19T12:15:00Z -> 2026-12-01T11:30:00Z (11d 23h 15m across the 14-day audit to December 1, "
            "including +10h 30m and +9h 45m fade-to-black skips)"
        ),
        "summary": (
            "Season 2 Act II (The Dual Subpoena & The December First Collision): Bern clears Konrad's unpaid factual "
            "oath under a five-year consulting tripwire as Dr. David Chen blames 2024 Pages 1-6 and freezes Nora's "
            "New Haven PhD; Konrad plants trg_belmont_attribution_snare into Chen's pride and binds Claire Hargrove "
            "via trg_winter_heat_compact after Rachel's checksum blocks a sealed hotfix. On Day 5, Chen's pride "
            "exposes asymmetric step-three indicator I-sub-three to Rachel's proof while New Haven suspends Nora's "
            "defense. Claire overrides HR's bonus freeze on Rachel and proves 78.6% zero-friction Dorchester retention "
            "beside Miriam after Suffolk unseals Elm City Cohort A, exposing CFO Grant Halvorsen's November 2025 "
            "Zurich wire. Konrad survives Monday's oath cleanly; Chen pleads the Fifth; Halvorsen fires Claire with "
            "a $2M clawback. December 1 collides four triggers as Basel enters Halvorsen's $420k wire, Rachel expires "
            "trg_residual_craft_conscience, and Meridian's withdrawal expires trg_sanitized_lineage_clause, leaving "
            "a 48h Dorchester heating cliff, a 72h Bern summons on Konrad, Nora's dissolved committee, and unemployed "
            "Claire joining the civic build."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "—" in fountain_text:
        fountain_text = fountain_text.replace("—", " - ")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("—") == 0, "FULL_SCREENPLAY.fountain still contains em-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
    import build_chunk_06
    import build_chunk_07
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    total_qa = append_curated_season2_act2_qa(qa_path)
    assert total_qa >= 310, f"Expected >= 310 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=9,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_09_handoff.md",
    )
    season2_act3_launchpad = """
---

## 3. Season 2 Act II Settled Ledger & Act III Launchpad (Entering Beat 97)

- **Cumulative Status:** **96 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-12-01T11:30:00Z`, 47 days across Season 1 + Season 2 Acts I-II).
- **Permanent Irreversible Costs Still Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure legally binding through **October 2028**; Alder Ridge campus ban & `obj_konrad_appeal_waiver` permanent; survived Monday's sworn Massachusetts DPU cross-examination strictly unpaid and zero consulting remarks under Bern's live compliance monitor. **New Act II Midpoint Cost:** Just served `obj_bern_material_witness_summons` — a compulsory **72-hour Swiss Material Witness & Censure-Review Summons** at the Boston Swiss Consulate (deadline **Friday, Dec 4**) triggered by David Chen's criminal proffer blaming 2024 Pages 1-6, threatening a permanent European research bar unless Basel's primary 2024 manuscript clears those six pages.
  2. **Miriam Hale (`npc_miriam`):** Stowe grant reinstated in full; **ZERO active triggers on Miriam**; beat back New Haven's recycled Beat 1-2 smear with June 2026 notarized Stowe affidavits and co-proved **78.6% zero-friction urban Dorchester retention** (`obj_open_sandbox_report`) beside Rachel Solis, Nora, and Claire.
  3. **Prof. Gert (`npc_prof_gert`):** Emeritus pension supplement permanently forfeited; zero-dollar Honorary Senior Fellow in Montpelier; caught both New Haven's Beat 1-2 AARC pull and David Chen's Sunday federal PACER substitution.
  4. **Tobias Marsh (`npc_tobias`):** Clean Vermont Bar standing; **offered the Burlington appellate clerkship** (Beat 86); handed Massachusetts DPU litigation cleanly to licensed public-utility counsel **Daniel Kowalski** (age 51).
  5. **Nora Lindholm (`npc_nora`):** Declined $115k Belmont Chair; unlocked Elm City's 40 blacked-out columns on exact Day 10 (Fri Nov 27) exposing Feb 3, 2026 Cohort A friction. **New Act II Midpoint Cost:** Dr. David Chen resigned from New Haven ahead of federal indictment, **formally dissolving Nora's doctoral dissertation committee** six months before graduation unless an outside chair certifies her open-denominator replication audit.
  6. **Claire Hargrove (`npc_claire_hargrove`, age 41):** Overrode Meridian HR to release Rachel's $28k Q4 bonus vest, ran the open BPL sandbox achieving 78.6%, rejected CFO Grant Halvorsen's $2M fiduciary clawback ultimatum, formally resigned her Meridian General Counsel partnership on the DPU record Dec 1, and joined the **48-hour open Dorchester heating charter sprint** (facing Halvorsen's $2M clawback suit).
  7. **Rachel Solis (`npc_rachel_solis`, age 34):** Represented by Cambridge Chapter 149 counsel **Sarah Alvarez** (age 44); dismantled David Chen's I-sub-three whiteboard spline live (Beat 87), proved 78.6% zero-friction urban retention (Beat 90), and formally matched her wax-sealed SHA-256 checksum digit-for-digit against Basel's open 2021-2024 Page 17 hash (`k = 0.1420`) on Dec 1 (Beat 95), cleanly expiring `trg_residual_craft_conscience`.
  8. **Antagonists Entering Act III:** **Grant Halvorsen** (age 55, Meridian CFO/co-founder) exposed by Basel wire voucher ZB-419 ($420k Nov 14, 2025), withdrew Meridian from Massachusetts certification (triggering Thursday Dec 3 noon's **48-hour Dorchester heating default cliff**), served Claire's $2M clawback, and just got **indicted by Bern's grand jury** alongside Martin Lindqvist; **Dr. David Chen** (age 47) resigned New Haven and invoked Fifth Amendment silence under Boston federal counsel Elliot Marcus to cut a criminal proffer targeting both Halvorsen and Konrad's 2024 Pages 1-6.
- **Exact Four Remaining Season 2 Conditional Triggers Entering Chunk 09 (Beats 97-112):**
  1. **`trg_bern_restitution_ledger` (`active`, fired Beat 95, target: `npc_helene_keller`):** Unsuppressed Dec 1 after Bern's grand-jury seal lifted; active until Bern's 90-day restitution audit closes publicly (Basel's primary 2024 archive is key to Konrad's 72h consulate review).
  2. **`trg_open_denominator_compact` (`active`, fired Beats 89 & 95, target: `npc_nora`):** Unsuppressed Nov 27 after Suffolk's order expired; active until Nora publishes her full unredacted public-interest opt-out replication audit (and rebuilds her doctoral committee).
  3. **`trg_winter_heat_compact` (`active`, fired Beats 88 & 95, target: `npc_claire_hargrove`):** Active & driving Chunk 09's **48-hour Dorchester winter heating build** before Thursday, Dec 3 at 12:00 PM noon!
  4. **`trg_belmont_attribution_snare` (`suppressed` via Exception #1 Fifth Amendment proffer Beat 94, target: `npc_david_chen`).**
- **Explicitly Expired in Chunk 08:** `trg_residual_craft_conscience` (Beat 95) and `trg_sanitized_lineage_clause` (Beat 96).
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season2_act3_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_8_beats": 16,
        "chunk_8_visible_words": chunk8_visible_words,
        "chunk_8_avg_dialogue_ratio": round(sum(chunk8_dialogue_ratios) / len(chunk8_dialogue_ratios), 3),
        "chunk_8_avg_true_dialogue_ratio": round(sum(chunk8_true_dial_ratios) / len(chunk8_true_dial_ratios), 3),
        "chunk_8_inline_state_changes": chunk8_sc_total,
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
        "arc_summary_chunk8_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_08.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_09_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 8 (SEASON 2 ACT II) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
