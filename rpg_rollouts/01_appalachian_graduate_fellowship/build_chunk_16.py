"""Build, validate, fold, and export Chunk 16 - Season 4 Act II: Federal ERISA
& The Open-Review Vote (Beats 209-224) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 15 checkpoint (beat_count == 208), rebuilding Chunk 15 first
if world_state.json is absent or not at beat 208.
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


def build_beats_209_to_212() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 209-212 (Friday Mar 12 -> Saturday Mar 13)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 209: Fri Mar 12, 2027 - 2:35 PM | Massachusetts Open Audit Board Office | "The Hybrid Wrapper"
    # =========================================================================
    p209 = (
        "Crossing back over the Charles River from Cambridge to State Street in brisk March wind to 2:35 PM Friday, "
        "March twelfth, I leave my winter coat buttoned and take my familiar plain wooden chair two feet outside the "
        "open frosted-glass doorway of Massachusetts's Open Civic Utility Audit Board beside my self-paid T receipt "
        "and intact October 2028 Bern censure order (nineteen honest months remaining, zero consulting or fee). "
        "Staying strictly silent behind the glass threshold while Claire Hargrove, Dr. Rachel Solis, Dr. Nora "
        "Lindholm, and wholly trigger-free Miriam meet Chief Examiner Martha Delgado over Northstar's emergency "
        "Suffolk Business Litigation Session ERISA injunction and the three-hospital eleven-point-eight-percent "
        "rate-hike notice, I watch Rachel zero in on the hidden stop-loss sleeve buried on page six."
    )
    s209 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - AFTERNOON",
        "",
        "Cold March sun angles across scuffed linoleum and four thriving city utility charts. Konrad sits outside the open frosted doorway beside his intact Bern slip as Chief Examiner Martha Delgado slaps two crimson-tabbed filings onto steel desks opposite Claire, Rachel, Nora, and Miriam. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_audit_board",
            magnitude=25,
            changes={
                "lighting": "sharp_march_afternoon_glare_across_state_street_linoleum",
                "atmosphere": "high_voltage_erisa_and_hospital_rate_crisis_triage",
            },
            cause="Act II opens on State Street eighty-five minutes after Beat 208 as Delgado brings Northstar's ERISA injunction and the 3-hospital 11.8% warning",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_erisa_injunction",
            magnitude=75,
            changes={
                "ownership_possession": "northstar_actuarial_counsel_served_onto_npc_martha_delgado",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "suffolk_bls_emergency_erisa_preemption_motion_set_tuesday_march_16_930am_bundled_with_three_hospital_11_8_percent_rate_notice",
            },
            cause="Northstar seeks federal ERISA preemption over hybrid employer-bridge Health Connector plans while three hospital networks threaten an 11.8% mid-year rate hike",
        ),
        "",
        "MARTHA DELGADO",
        "Close your utility charts and listen to me without interrupting, Ms. Hargrove! The Governor's Health Secretary has already called my cell phone FOUR TIMES since twelve-forty! Three major Massachusetts hospital-network plan partners, led by Baystate Regional CEO Victor Castellano out of Springfield, just put an eleven-point-eight-percent mid-year Health Connector rate-hike amendment onto Beacon Hill's desk threatening three hundred eighty thousand consenting working adults by June!",
        "And stop smiling about catching Julian Ferrara citing page one-eighteen this morning, Dr. Lindholm! Page one-eighteen helped your Cambridge press editor; it does NOT stop Judge Raymond Cho in Suffolk Business Litigation Session on Tuesday morning if federal ERISA preemption strips my Chapter One-Seventy-Six-J authority clean out from under me! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martha_delgado",
            magnitude=25,
            changes={
                "emotional": "flinty_veteran_calm -> brusque_cornered_statutory_urgency",
            },
            cause="Governor's Health Secretary pressure and the 11.8% 3-hospital threat push Delgado into blunt impatience",
        ),
        "",
        "CLAIRE HARGROVE",
        "Take a breath, Martha, because nobody in this office is celebrating! I surrendered utility-board turf onto your record yesterday so you own Chapter One-Seventy-Six-J cleanly. Now hand me Northstar's ERISA brief so we can see how Julian Ferrara is claiming state-subsidized Health Connector pools suddenly turned into federal self-insured corporate trusts overnight!",
        "",
        "Rachel flips straight to page six of Northstar's injunction packet, tapping a highlighted exhibit footer with sharp precision.",
        "",
        "RACHEL SOLIS",
        "Wait a second, Martha and Claire! Look at Exhibit B on page six of Northstar's brief: they are NOT claiming regular subsidized Health Connector pools are self-insured ERISA plans! They stapled a hybrid 'Employer-Bridge Stop-Loss Reinsurance Wrapper' onto the three hospital-network plans covering small-business shift workers aged twenty-five to sixty-four, hoping Judge Cho treats the stop-loss wrapper as federal ERISA territory and throws out your entire Section Six-B verification!",
        "",
        "MIRIAM",
        "And notice who signed the top of that eleven-point-eight-percent hospital threat, Martha: Baystate Regional Health CEO Victor Castellano, who runs safety-net hospitals in Springfield and Worcester! Ask yourself why a safety-net hospital chief suddenly stood shoulder to shoulder with Julian Ferrara two hours after our Worcester and Lowell baseline hit the record. Call Prof. Gert in Montpelier tonight; if Castellano is tied to Northstar's stop-loss wrapper, those three hospital networks are NOT holding hands out of love!",
        "",
        "NORA",
        "Meanwhile I am walking back across the river with Konrad and Miriam at five-forty-five to check what Dr. Evelyn Park's editorial board looks like before Friday March nineteenth. Hold Causeway Street until Monday, Martha; Tuesday morning Judge Cho sees every seam in that wrapper! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Delgado commits to fighting Northstar's hybrid ERISA stop-loss wrapper in Suffolk BLS Tuesday morning",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_health_tier_sunlight_rule",
            trigger_id="trg_health_tier_sunlight_rule",
            magnitude=25,
            changes={"activation_status": "active -> firing"},
            cause="Claire mobilizes public-interest opposition under Delgado's exclusive DOI lead",
        ),
    ])
    beats.append((p209, {
        "turn_metadata": {
            "beat_id": 209,
            "scene_title": "The Hybrid Wrapper",
            "location_id": "loc_ma_audit_board",
            "in_world_timestamp": "2027-03-12T14:35:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 2:35 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from 2027-03-12T13:10:00Z to 2027-03-12T14:35:00Z (Fri Mar 12 afternoon on State Street).",
            "why_cut_here": "Opens Season 4 Act II with genuine non-polite regulatory friction from Delgado while exposing the exact legal mechanism behind Northstar's ERISA injunction and introducing Baystate CEO Victor Castellano as the real fracture point.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado wants an airtight statutory weapon before Tuesday 9:30 AM against both ERISA preemption and Beacon Hill's panic; Claire, Rachel, and Miriam want to dissect Northstar's stop-loss wrapper without crossing DOI turf or Bern's rail.",
                    "what_if_they_fail": "Judge Raymond Cho enjoins Delgado's May 1 freeze Tuesday morning, or Beacon Hill forces Delgado to fold before three hospital networks file 11.8% June rate hikes.",
                    "why_now": "Tuesday March 16 at 9:30 AM in Suffolk BLS is less than four days away, and the Governor's Health Secretary is already pressing Delgado.",
                },
                "value_charge_flip": "regulatory_leverage: post_page_118_surge -> split_open_by_erisa_wrapper_and_hospital_pressure",
                "active_opposition_and_clock": "Tuesday March 16 9:30 AM Suffolk BLS ERISA injunction + 3-hospital 11.8% June rate-hike threat + Governor's Health Secretary pressure.",
                "someone_behaves_badly": "Martha Delgado snaps sharply at Claire and Nora over Beacon Hill pressure, refusing to indulge post-Page-118 triumphalism.",
            },
            "core_problem": "Northstar did not merely argue generic ERISA preemption; it stapled a hybrid employer-bridge stop-loss reinsurance wrapper onto three hospital networks' subsidized plans while leveraging an 11.8% mid-year rate-hike warning to panic Beacon Hill.",
            "pressure_and_dilemma": "Delgado cannot ignore a 380,000-adult 11.8% June rate-hike threat, yet folding to Northstar's hybrid wrapper permanently breaks Massachusetts's Chapter 176J rate transparency power.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora prepares to return to Cambridge at 5:45 PM for NEUP's March 19 board count.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire honors Delgado's exclusive DOI lead while dissecting Northstar's Exhibit B stop-loss wrapper.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Evelyn Park is counting NEUP Editorial Board votes back in Cambridge ahead of Friday March 19.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's statutory pride resists both Governor's office panic and Northstar's hybrid ERISA stop-loss gambit.",
                },
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Northstar filed a Suffolk BLS ERISA injunction heard Tuesday March 16 at 9:30 AM before Judge Raymond Cho", "Baystate CEO Victor Castellano leads three hospital networks warning of 11.8% mid-year hikes", "Rachel spotted the hybrid Employer-Bridge Stop-Loss Reinsurance Wrapper on Exhibit B page 6"],
                    "falsely_believes": ["Baystate CEO Victor Castellano enthusiastically supports Julian Ferrara's adherence-tier bonus"],
                    "hides": ["Genuine exhaustion from four back-to-back calls from the Governor's Health Secretary"],
                    "must_not_know": ["That Prof. Bernard Kowalczyk is simultaneously circulating a 12-month deferral memo at NEUP in Cambridge"],
                    "nested_tom": ["Delgado believes Claire understands the political blast radius of 380,000 working adults facing June rate hikes"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Konrad sits cleanly two feet outside the frosted door honoring Bern's October 2028 rail", "Northstar's ERISA claim hinges on a hybrid stop-loss wrapper covering small-business shift workers aged 25-64", "Baystate Regional CEO Victor Castellano signed top billing on the 11.8% warning"],
                    "falsely_believes": ["Tuesday's Suffolk BLS hearing will resolve the ERISA question permanently inside Massachusetts state court"],
                    "hides": ["Flash of irritation at Delgado snapping before remembering Beat 202's hard-won jurisdictional peace"],
                    "must_not_know": ["That Northstar's parent holding group holds a $34M stop-loss credit corridor over Baystate Regional"],
                    "nested_tom": ["Claire believes Miriam's instinct about Castellano's Springfield/Worcester footprint is worth checking with Prof. Gert tonight"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Victor Castellano runs safety-net hospitals in Springfield and Worcester, overlapping Rachel's zero-PII shift-work data", "Konrad stays strictly silent outside the glass rail"],
                    "falsely_believes": ["NEUP's March 19 open-review vote is already safely in Evelyn Park's pocket after Page 118"],
                    "hides": ["Quiet concern about how thin everyone's sleep margin is getting before next week's twin deadlines"],
                    "must_not_know": ["That Evelyn Park is about to bring bad news from NEUP Chair Prof. Bernard Kowalczyk at 5:45 PM"],
                    "nested_tom": ["Miriam believes safety-net hospital executives rarely sign joint vendor warnings without financial pressure behind the curtain"],
                },
            },
            "cause_and_effect": "Beat 208 twin Act I cliffhanger -> Because Claire and Rachel inspect Northstar's Suffolk BLS injunction under Delgado's lead -> They expose the hybrid stop-loss wrapper on page 6 and identify Baystate CEO Victor Castellano as the real leverage seam before Tuesday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha_delgado",
                    "obvious_cliche_reaction": "Cheerfully forms a warm alliance with Claire and vows to crush Northstar together.",
                    "original_chosen_reaction": "Snaps sharply at Claire and Nora under real Beacon Hill political heat while demanding concrete statutory ammunition for Judge Raymond Cho.",
                    "new_light_reframe": "Keeps regulatory politics sharp, unromantic, and realistic rather than easy wish fulfillment.",
                    "voice_fingerprint_check": "Blunt twenty-four-year Boston insurance regulator cadence ('Close your utility charts', 'Governor's Health Secretary called four times').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-clear institutional focus anchored strictly behind his unpaid October 2028 Bern compliance wall.",
                    "whole_life_pressure": "Cold March draft along State Street's hallway tiles; waiting to cross back to Cambridge for Evelyn Park's 5:45 PM update.",
                    "sensory_perceptions": {"sight": "Delgado's red-tabbed ERISA folder spread beside four municipal utility charts", "hearing": "Fluorescent ballast hum over Delgado's clipped Boston cadence", "touch_and_kinesthetics": "Hard wooden hallway chair beneath buttoned wool coat", "smell": "State office toner and wet pavement", "taste": "Clean dark roast linger"},
                    "triggered_memories": ["Beat 97 sitting two feet outside Daniel Kowalski's frosted glass door during Boston's Dorchester sprint"],
                    "emotions": {"surface_emotion": "austere watchful stillness", "hidden_underlying_emotion": "sharp analytical curiosity about why a safety-net hospital CEO signed Northstar's threat"},
                    "needs": ["Keep Bern's unpaid author rail spotless while heading back across the Charles for Park's 5:45 PM briefing"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath bracing against Beacon Hill panic.",
                    "whole_life_pressure": "Four missed voicemails from the Governor's Health Secretary plus an overdue DOI actuarial filing review.",
                    "sensory_perceptions": {"sight": "Rachel's pen pointing squarely at Exhibit B page 6", "hearing": "Claire refusing to rise to her sharp tone", "touch_and_kinesthetics": "Reading glasses swinging hard on their black cord", "smell": "Black coffee and carbon paper", "taste": "Dry espresso"},
                    "triggered_memories": ["2018 Massachusetts hospital rate standoff where two networks bluffed a 9% mid-year filing"],
                    "emotions": {"surface_emotion": "brusque veteran impatience", "hidden_underlying_emotion": "genuine respect for Rachel's speed catching the stop-loss wrapper"},
                    "needs": ["Build an airtight ERISA opposition brief for Judge Raymond Cho before Tuesday 9:30 AM"],
                    "intentions": "Send Exhibit B to DOI litigation counsel immediately and wait on Prof. Gert's Baystate public filings.",
                    "internal_monologue": "An Employer-Bridge Stop-Loss Reinsurance Wrapper stapled onto subsidized Connector plans so Ferrara can cry federal ERISA preemption. Clever bastard. Let us see what Judge Cho thinks on Tuesday.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule driving disciplined coalition strategy under DOI statutory lead.",
                    "whole_life_pressure": "Three newly unfrozen city utility boards still needing Monday staffing sign-off.",
                    "sensory_perceptions": {"sight": "Konrad's calm, silent outline beyond the frosted threshold", "hearing": "Miriam naming Baystate CEO Victor Castellano", "touch_and_kinesthetics": "Cool metal desk edge under her fingertips", "smell": "Office ink and winter wind", "taste": "Faint tea"},
                    "triggered_memories": ["Beat 168 resisting panic when New Hampshire hesitated before Providence"],
                    "emotions": {"surface_emotion": "steady former-AG composure", "hidden_underlying_emotion": "fierce determination not to let a 3-hospital threat scare Beacon Hill into folding"},
                    "needs": ["Coordinate with Prof. Gert tonight on Baystate's public hospital filings and check federal ERISA precedent"],
                    "intentions": "Keep Delgado steady, ask Prof. Gert to pull Baystate's public MHA and CMS filings, and prepare Tuesday's amicus exhibits.",
                    "internal_monologue": "Rachel just found the hinge on page six, and Miriam spotted the human seam in Springfield. If Victor Castellano is getting squeezed by Northstar's stop-loss line, that three-hospital wall can crack before Tuesday.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Quantitative craft discipline locking instantly onto the hybrid stop-loss mechanism.",
                    "whole_life_pressure": "Mother's pharmacy refill reminder set for 5:00 PM on her phone.",
                    "sensory_perceptions": {"sight": "Fine print of Exhibit B stop-loss attachment thresholds", "hearing": "Delgado's sudden pause when she names the wrapper", "touch_and_kinesthetics": "Paper edge crisp between thumb and forefinger", "smell": "Fresh laser print", "taste": "Lukewarm coffee"},
                    "triggered_memories": ["Beat 182 cracking Thomas Vermeer's Section 7 telemetry gate on the Amtrak tray table"],
                    "emotions": {"surface_emotion": "crisp analytical urgency", "hidden_underlying_emotion": "quiet anger at insurers turning shift workers' copays into reinsurance leverage"},
                    "needs": ["Cross-match Worcester and Springfield Q4 ER utilization directly against Baystate's public trauma filings"],
                    "intentions": "Pull public Massachusetts Hospital Association Q4 ER counts for Springfield and Worcester tonight.",
                    "internal_monologue": "Every time a vendor loses on math, they staple a legal wrapper onto the denominator. Wait until we compare Baystate's Springfield and Worcester ER surges against Ferrara's sixty-five-dollar copay tier.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause staying disciplined after Claire's Wednesday reprimand.",
                    "whole_life_pressure": "Monday morning Six-University open-econometrics lecture slides still needing footnotes.",
                    "sensory_perceptions": {"sight": "Delgado's irritated glance across her variance folder", "hearing": "Miriam steering the room back to facts", "touch_and_kinesthetics": "Warm wool scarf still tucked at her neck", "smell": "Rain-chilled wool", "taste": "Sharp black coffee"},
                    "triggered_memories": ["Beat 200 promising Claire not to fire solo without a phone call first"],
                    "emotions": {"surface_emotion": "cool clipped focus", "hidden_underlying_emotion": "stung urgency to make sure NEUP's March 19 board vote stays locked"},
                    "needs": ["Cross back to Harvard Square at 5:45 PM and check Dr. Evelyn Park's editorial board tally"],
                    "intentions": "Meet Dr. Evelyn Park beside Konrad and Miriam before evening.",
                    "internal_monologue": "Fine, Page One-Eighteen does not stop Judge Cho on Tuesday, yet it sure as hell better lock Evelyn Park's board on Friday. Let us see what Cambridge looks like at five-forty-five.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp ethnographic instinct spotting institutional coercion behind a joint statement.",
                    "whole_life_pressure": "Final Stowe dissertation bibliography revisions due to her Alder Ridge reader next Thursday.",
                    "sensory_perceptions": {"sight": "Victor Castellano's bold signature atop the three-hospital press sheet", "hearing": "Delgado's tone shifting from anger to tactical attention", "touch_and_kinesthetics": "Cool air drifting through the propped hallway door near Konrad", "smell": "Cold rain and paper", "taste": "Clean air"},
                    "triggered_memories": ["Beat 147 watching Amherst President Richard Halstead defend a real $3.8M budget wound before flipping on proof"],
                    "emotions": {"surface_emotion": "calm lucid focus", "hidden_underlying_emotion": "deep respect for how naturally everyone holds their own ethical lines now"},
                    "needs": ["Get Prof. Gert searching Baystate's public filings and cross to Harvard Square for Evelyn Park"],
                    "intentions": "Text Prof. Gert right after leaving State Street and walk with Konrad and Nora to Harvard Square.",
                    "internal_monologue": "Safety-net hospital CEOs do not love sixty-five-dollar copays that bounce diabetic shift workers back into their own emergency rooms. Something is leaning hard on Victor Castellano's neck.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror braced against sudden internal NEUP Editorial Board pushback.",
                    "whole_life_pressure": "Just received NEUP Editorial Board Chair Prof. Bernard Kowalczyk's four-page deferral memo calling for a 12-month Swiss-censure freeze.",
                    "sensory_perceptions": {"sight": "Kowalczyk's calm, impeccably footnoted deferral memo under her desk lamp", "hearing": "Rain tapping Cambridge brick outside NEUP", "touch_and_kinesthetics": "Cold fountain pen tapped against mahogany", "smell": "Old book cloth", "taste": "Cold Earl Grey"},
                    "triggered_memories": ["Kowalczyk saving NEUP from a $1.4M libel suit in 2019 through cautious delay"],
                    "emotions": {"surface_emotion": "grim professional vigilance", "hidden_underlying_emotion": "frustration realizing Kowalczyk is genuinely principled and therefore twice as hard to beat as a paid advisor"},
                    "needs": ["Brief Konrad, Miriam, and Nora at Harvard Square at 5:45 PM before Nora blows up on the weekend"],
                    "intentions": "Bring Kowalczyk's deferral memo to Harvard Square Bookstore Cafe at 5:45 PM.",
                    "internal_monologue": "Bernard Kowalczyk does not take a dime from Northstar, which makes his twelve-month deferral memo ten times more dangerous than two resigning editors.",
                    "offscreen_activity": "Prints Prof. Bernard Kowalczyk's 4-page 12-month deferral memo and walks toward Harvard Square Bookstore Cafe for her 5:45 PM briefing.",
                },
            ],
        },
        "screenplay_beat": {"script": s209},
        "player_handoff": {
            "active_dilemma": "Rachel uncovered Northstar's hybrid Employer-Bridge Stop-Loss Reinsurance Wrapper on page 6 of the Tuesday ERISA injunction while Miriam flagged Baystate CEO Victor Castellano as the safety-net fracture point, and Evelyn Park asked to meet across the river at 5:45 PM.",
            "prompt": "Cross back to Harvard Square Bookstore Cafe at 5:45 PM beside Miriam and Nora, keeping your intact October 2028 Bern rail spotless, and hear what just blindsided Dr. Evelyn Park ahead of Friday's NEUP Editorial Board vote.",
        },
    }))

    # =========================================================================
    # BEAT 210: Fri Mar 12, 2027 - 5:45 PM | Harvard Square Bookstore Cafe | "Twelve Months of Silence"
    # =========================================================================
    p210 = (
        "Advancing three hours and ten minutes back across the wind-chilled Charles River to 5:45 PM inside the warm "
        "cedar-shelved Harvard Square bookstore cafe, I set my bound monograph proofs beside my intact October 2028 "
        "Bern censure order and two plain mugs of hot black tea without asking Dr. Evelyn Park for a single editorial "
        "favor. Reading the four-page memorandum from NEUP Editorial Board Chair Prof. Bernard Kowalczyk that Park "
        "slides across oak opposite Miriam and Dr. Nora Lindholm, I stay wholly composed as Park warns us that "
        "Kowalczyk is neither bought nor intimidated, right as Miriam checks a brief, strictly off-clock Burlington "
        "library note from Tobias Marsh."
    )
    s210 = "\n".join([
        "INT. HARVARD SQUARE BOOKSTORE CAFE - EARLY EVENING",
        "",
        "Dusk mist grays tall bookshop panes. Dr. Evelyn Park slides a neat four-page campus memorandum across oak between Konrad, Miriam, and Nora, her horn-rimmed spectacles angled flat beside her untouched tea. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_harvard_bookshop_cafe",
            magnitude=25,
            changes={
                "lighting": "warm_cedar_lamps_against_friday_march_dusk",
                "atmosphere": "sober_editorial_board_reality_check_ahead_of_march_19",
            },
            cause="Evelyn Park briefs Konrad, Miriam, and Nora on Chair Prof. Bernard Kowalczyk's surprise 12-month deferral motion",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_kowalczyk_deferral_memo",
            magnitude=50,
            changes={
                "ownership_possession": "npc_bernard_kowalczyk_circulated_to_neup_board_shared_by_npc_evelyn_park",
                "spatial_location": "harvard_bookshop_cafe_oak_table",
                "functional_or_digital_state": "four_page_chair_memorandum_proposing_12_month_publication_deferral_pending_oct_2028_bern_censure_expiration",
            },
            cause="Board Chair Kowalczyk proposes deferring Chapters 3-4 for twelve months to shield NEUP from federal commercial crossfire",
        ),
        "",
        "DR. EVELYN PARK",
        "Before Dr. Lindholm starts hunting for secret Northstar bank wires, put your pen down and listen cleanly! Editorial Board Chair Professor Bernard Kowalczyk is sixty-four, a medical-ethics historian who has served this press for thirty years, and he does NOT take one nickel from Julian Ferrara or any actuarial vendor. At four o'clock he circulated that four-page memorandum to all thirteen voting board members proposing a 'Twelve-Month Institutional Deferral Pending Swiss Censure Resolution.'",
        "Read his argument honestly, Mr. Lindner, because it is smart and it is going to split my board right down the middle next Friday! He says printing Chapters Three and Four while your October 2028 Swiss censure still has nineteen months left AND while Northstar is suing Massachusetts in court turns a university press into a partisan litigation instrument. Deferring one year lets him look utterly reasonable while quietly burying your empirical utility and healthcare chapters past every 2027 rate cycle! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=25,
            changes={
                "emotional": "crisp_controlled_resolve -> taut_principled_alarm",
                "knowledge_gained": "kowalczyk_12_month_deferral_motion_threatens_march_19_board_majority",
            },
            cause="Kowalczyk's principled institutional conservatism threatens to stall Bylaw 7's open-review push",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Kowalczyk's 12-month deferral memo triggers Park's Bylaw 7 commitment to secure a real open-forum vote",
        ),
        "",
        "NORA",
        "Wait a minute! Twelve months?! That is an editorial pocket veto dressed in tweed, Dr. Park! Julian Ferrara just admitted on certified Massachusetts state tape that he read unpublished page one-eighteen of a blind-reviewed book, and Professor Kowalczyk's bold institutional answer is rewarding commercial sabotage with a one-year timeout?!",
        "",
        "DR. EVELYN PARK",
        "Talk to Bernard Kowalczyk in that exact tone next week, Dr. Lindholm, and you will hand him eight votes by Thursday! He steered this press past a one-point-four-million-dollar pharmaceutical libel suit in 2019 by staying cautious. If we win March nineteenth, we win it by proving a twelve-month delay destroys academic neutrality faster than publishing verified equations with signed open counter-critiques. I will ask Bernard for a recorded pre-board inquiry next Thursday morning after your Tuesday court storm clears.",
        "",
        "Miriam glances down at a two-line text chime on her phone, then sets the screen face-up between Konrad and Nora with dry appreciation.",
        "",
        "MIRIAM",
        "Strictly off-clock note from Tobias in Burlington, honoring Judge Morales's First Circuit appellate clerkship firewall to the letter: zero case commentary, zero federal ERISA advice, strictly reminding Claire that the United States Supreme Court's 2020 decision in Rutledge versus Pharmaceutical Care Management Association sits in every public law library in Massachusetts. Forward that single public case name to Claire right now, Nora, and leave Tobias completely off every Boston phone line! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=10,
            changes={
                "social_relational": "maintaining_strict_first_circuit_firewall_zero_erisa_case_involvement",
            },
            cause="Tobias strictly upholds Judge Morales's federal appellate clerkship firewall, offering zero legal representation or advice",
        ),
        "",
        "NORA",
        "Rutledge versus PCMA! Forwarding the public citation to Claire now! Thank you for telling us the unvarnished truth about Professor Kowalczyk tonight, Dr. Park. Let us survive Tuesday's courthouse first, then meet your historian on pure scholarly ground Thursday.",
    ])
    beats.append((p210, {
        "turn_metadata": {
            "beat_id": 210,
            "scene_title": "Twelve Months of Silence",
            "location_id": "loc_harvard_bookshop_cafe",
            "in_world_timestamp": "2027-03-12T17:45:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 5:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 10 minutes",
            "calendar_check": "Advances monotonically +3h 10m from 2027-03-12T14:35:00Z to 2027-03-12T17:45:00Z (Fri Mar 12 dusk in Harvard Square).",
            "why_cut_here": "Elevates the March 19 NEUP Editorial Board vote from an easy slam dunk into a genuine prestige-drama clash against an incorruptible conservative historian (Prof. Bernard Kowalczyk) while keeping Tobias Marsh 100% spotless inside Judge Morales's First Circuit ethics firewall.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evelyn Park wants Nora and Konrad to grasp that Chair Prof. Bernard Kowalczyk cannot be defeated with outrage; Nora wants open math to win immediately without a 12-month pocket veto.",
                    "what_if_they_fail": "Kowalczyk's 12-month deferral passes March 19, effectively silencing Chapters 3-4 across the entire 2027 healthcare rate cycle.",
                    "why_now": "Kowalczyk circulated his four-page deferral memo to all 13 voting board members at 4:00 PM today.",
                },
                "value_charge_flip": "neup_board_outlook: page_118_momentum -> endangered_by_principled_12_month_deferral",
                "active_opposition_and_clock": "Prof. Bernard Kowalczyk's 12-month deferral motion ahead of Friday March 19 + Tuesday March 16 Suffolk BLS ERISA hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Uncovering two paid Northstar editors was not enough to lock the NEUP board, because honest institutional caution (Kowalczyk's 12-month deferral) is far harder to beat than crude corruption.",
            "pressure_and_dilemma": "Attacking Kowalczyk's motives alienates the exact moderate faculty votes needed on March 19, yet accepting a 12-month delay hands Northstar a free victory over peer review.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora's open-econometrics pride bristles at Kowalczyk's pocket veto while Park tempers her tactic.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire receives the public Supreme Court Rutledge v. PCMA library reference across the river.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park refuses to let a 12-month deferral sidestep Bylaw 7 and moves to schedule a recorded pre-board inquiry with Kowalczyk next Thursday.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's DOI litigation team prepares Massachusetts's Tuesday ERISA brief on Causeway Street.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["Prof. Bernard Kowalczyk circulated a 4-page 12-month deferral memo at 4:00 PM", "Kowalczyk has zero financial ties to Northstar and saved NEUP from a $1.4M libel suit in 2019", "She will request a Thursday pre-board scholarly inquiry with Kowalczyk"],
                    "falsely_believes": ["Konrad might hesitate if Kowalczyk demands printing signed adversarial counter-critiques beside Chapters 3-4"],
                    "hides": ["Quiet respect for Miriam's steadiness keeping Nora grounded"],
                    "must_not_know": ["That Julian Ferrara will eventually waive anonymity himself to enter an open forum"],
                    "nested_tom": ["Park believes Kowalczyk respects unvarnished scholarly rigor far more than angry activist rhetoric"],
                },
                "npc_nora": {
                    "knows": ["Kowalczyk's 12-month deferral threatens to bury Chapters 3-4 past 2027", "Tobias strictly maintained his First Circuit clerkship firewall while pointing to public Supreme Court precedent Rutledge v. PCMA"],
                    "falsely_believes": ["Once Tuesday's ERISA hearing settles, Kowalczyk will automatically drop his deferral memo"],
                    "hides": ["Stung pride hearing Park warn her not to lecture Kowalczyk"],
                    "must_not_know": ["That Prof. Gert is pulling Baystate's $34M stop-loss reinsurance filings in Montpelier tonight"],
                    "nested_tom": ["Nora believes Park is genuinely fighting to publish the book unredacted rather than hedging"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Tobias honored Judge Morales's First Circuit firewall cleanly", "Thursday's pre-board inquiry with Kowalczyk is the real hinge for March 19"],
                    "falsely_believes": ["Friday evening can close cleanly once they get back to the guesthouse"],
                    "hides": ["Quiet relief that Tobias stayed miles clear of any improper judicial contact"],
                    "must_not_know": ["That Baystate CEO Victor Castellano's hospital network sits under a $34M Northstar stop-loss corridor"],
                    "nested_tom": ["Miriam believes Konrad already sees the exact scholarly nerve Kowalczyk cares about"],
                },
            },
            "cause_and_effect": "Beat 208 two Northstar editor resignations -> Because NEUP Chair Prof. Bernard Kowalczyk fears federal commercial crossfire while Konrad's Bern censure has 19 months left -> Kowalczyk circulates a 12-month deferral memo, setting up Thursday's recorded scholarly reckoning while Tobias keeps his First Circuit firewall spotless.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_park",
                    "obvious_cliche_reaction": "Accuses Chair Kowalczyk of secretly working for Northstar too.",
                    "original_chosen_reaction": "Defends Kowalczyk's integrity honestly while warning Nora that lecturing a thirty-year press historian will cost them Friday's vote.",
                    "new_light_reframe": "Establishes Kowalczyk as a formidable, intelligent institutional guardian rather than a cartoon obstacle.",
                    "voice_fingerprint_check": "Dry Cambridge editorial realism ('steered this press past a one-point-four-million-dollar pharmaceutical libel suit in 2019').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Calm analytical appreciation for an adversary whose objection is rooted in genuine institutional caution rather than greed.",
                    "whole_life_pressure": "March rain chilling Harvard Square sidewalks; overdue quiet evening alone with Miriam after a relentless five-day sprint.",
                    "sensory_perceptions": {"sight": "Kowalczyk's crisp four-page deferral memo beside his intact October 2028 Bern slip", "hearing": "Park's dry warning cutting across Nora's heat", "touch_and_kinesthetics": "Warm ceramic mug resting against cold knuckles", "smell": "Bookshop cedar, damp wool, and black tea", "taste": "Clean malty tea"},
                    "triggered_memories": ["Beat 44 meeting Dr. Hannah Okafor's unsentimental twenty-year institutional standards without flinching"],
                    "emotions": {"surface_emotion": "composed scholarly attentiveness", "hidden_underlying_emotion": "quiet readiness to meet Kowalczyk on pure academic ground next week"},
                    "needs": ["Leave Cambridge's memos behind tonight and step into an unhurried evening with Miriam"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror steady under pressure from her own board chair.",
                    "whole_life_pressure": "Three other spring catalog manuscripts waiting on her desk while NEUP counsel panics.",
                    "sensory_perceptions": {"sight": "Konrad studying Kowalczyk's memo without a flicker of resentment", "hearing": "Bookstore door chime ringing into evening rain", "touch_and_kinesthetics": "Spectacles folded neatly between thumb and forefinger", "smell": "Wet pavement and Earl Grey", "taste": "Dry citrus tea"},
                    "triggered_memories": ["Twenty years sitting beside Bernard Kowalczyk watching him protect NEUP from reckless lawsuits"],
                    "emotions": {"surface_emotion": "cool tactical frankness", "hidden_underlying_emotion": "quiet relief seeing Konrad grasp Kowalczyk's integrity instantly"},
                    "needs": ["Lock a recorded Thursday morning inquiry with Kowalczyk once Tuesday's Suffolk BLS hearing concludes"],
                    "intentions": "Email Kowalczyk tonight proposing a Thursday 10:45 AM recorded pre-board inquiry.",
                    "internal_monologue": "At least Lindner did not roll his eyes at Bernard's name. If he meets Bernard with that exact unsentimental candor on Thursday, we might actually pull seven votes.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause checked by Miriam and Park's discipline.",
                    "whole_life_pressure": "Needs to forward Rutledge v. PCMA to Claire and verify weekend travel back to Montpelier or west to Springfield.",
                    "sensory_perceptions": {"sight": "Kowalczyk's clean serif margins on page one", "hearing": "Park's sharp warning about handing Kowalczyk eight votes", "touch_and_kinesthetics": "Phone buzzing softly as Claire acknowledges Rutledge", "smell": "Espresso and wet wool", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 147 watching Richard Halstead respond to clean arithmetic instead of indignation"],
                    "emotions": {"surface_emotion": "clipped restrained impatience", "hidden_underlying_emotion": "reluctant recognition that Park knows her own board better than she does"},
                    "needs": ["Send Claire the public Rutledge citation and prep clean empirical exhibits for both Tuesday and Thursday"],
                    "intentions": "Forward Rutledge v. PCMA cleanly and check in with Rachel tonight.",
                    "internal_monologue": "Twelve months of silence dressed up as prudence. Fine, Evelyn, I will keep my voice cool on Thursday and let four-decimal math do the talking.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; protective warmth toward Konrad after a bruising week.",
                    "whole_life_pressure": "Waiting on Prof. Gert's Montpelier archive sweep on Baystate Regional tomorrow morning.",
                    "sensory_perceptions": {"sight": "Amber bookshop lamps glowing against wet Harvard Square brick", "hearing": "Konrad's quiet steadiness across from Park", "touch_and_kinesthetics": "Phone slipping cleanly into her coat pocket", "smell": "Cedar shelves and rain", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 198 shutting Boston outside their Cambridge guesthouse door to breathe cleanly"],
                    "emotions": {"surface_emotion": "steady wry warmth", "hidden_underlying_emotion": "deep longing for an unguarded night beside Konrad before Saturday's push"},
                    "needs": ["Walk back to their Cambridge guesthouse with Konrad and shut every dossier until dawn"],
                    "intentions": "Leave Park and Nora at the Square and take Konrad home for a quiet Friday night.",
                    "internal_monologue": "Tobias kept his First Circuit wall spotless, Evelyn gave us the real map of her board, and tomorrow morning Arthur calls from Montpelier. Tonight belongs strictly to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Granite archival grit honoring his permanently forfeited Emeritus pension without a trace of self-pity.",
                    "whole_life_pressure": "Ruth insisting he eat hot chowder before staring at Massachusetts Hospital Association PDFs past 9:00 PM.",
                    "sensory_perceptions": {"sight": "Baystate Regional Health Network's 2026 audited financial footnote glowing on Montpelier's public terminal", "hearing": "Snowmelt dripping outside the municipal reading room", "touch_and_kinesthetics": "Stiff left knee propped beside the radiator", "smell": "Old library oak and Ruth's soup thermos", "taste": "Warm broth"},
                    "triggered_memories": ["Beat 77 finding Massachusetts's unsealed 2025 Grant Appendix D on an open public server"],
                    "emotions": {"surface_emotion": "dry archival satisfaction", "hidden_underlying_emotion": "fierce indignation seeing a commercial reinsurer squeeze a safety-net hospital CEO"},
                    "needs": ["Print Baystate's $19.2M uncompensated ER footnote and $34M stop-loss corridor disclosure for Saturday 8:10 AM"],
                    "intentions": "Finish pulling Baystate's public MHA and CMS filings tonight and dial Cambridge at 8:10 AM sharp.",
                    "internal_monologue": "Thirty-four-million-dollar Stop-Loss Reinsurance Corridor underwritten by Northstar's own parent holding group, right beside nineteen-point-two million in safety-net ER losses. Wait until Claire and Miriam hear this at eight-ten tomorrow.",
                    "offscreen_activity": "Extracts Baystate Regional Health Network's public 2026 Massachusetts Hospital Association financial footnotes and CMS Q4 trauma counts at Montpelier's municipal terminal.",
                },
            ],
        },
        "screenplay_beat": {"script": s210},
        "player_handoff": {
            "active_dilemma": "NEUP Chair Prof. Bernard Kowalczyk circulated a principled 12-month deferral memo threatening Friday's March 19 vote, while Tobias stayed 100% inside his First Circuit firewall and flagged public Supreme Court precedent Rutledge v. PCMA for Claire.",
            "prompt": "Return with Miriam to your warm Cambridge guesthouse room at 10:15 PM Friday night, set Beat 16's creased white card beside your intact Bern slip, and close the door on Boston's twin clocks until dawn.",
        },
    }))

    # =========================================================================
    # BEAT 211: Fri Mar 12, 2027 - 10:15 PM | Cambridge Guesthouse Room | "Unheld Ground"
    # CONSENSUAL ADULT INTIMACY #1 (50% non-graphic soft-erotic adult prose -> Beat 212 FADE TO BLACK)
    # =========================================================================
    p211 = (
        "Advancing four hours and thirty minutes into rain-hushed Friday night at 10:15 PM inside our top-floor "
        "Cambridge guesthouse room after picking up dark Sumatran beans and warm sourdough along Mass Ave, I latch "
        "the painted oak door and lay Beat Sixteen's creased white index card cleanly beside my intact October 2028 "
        "Bern censure order and Prof. Kowalczyk's closed deferral memorandum under the shaded amber lamp. Telling "
        "wholly trigger-free Miriam quietly that fighting an honest historian like Bernard Kowalczyk and a squeezed "
        "hospital chief like Victor Castellano feels truer than chasing cartoon villains because real craft only "
        "proves itself against people with real burdens, I turn the desk lamp dark and gather her close when she "
        "steps out of her wool cardigan beside the quilt."
    )
    s211 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "March drizzle brushes brick-framed dormer glass. Amber bedside light warms Beat Sixteen's creased white card beside Konrad's intact Bern slip as Miriam drops her wool cardigan onto the oak chair and steps smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bedside_lamp_over_rain_hushed_cambridge_dormer",
                "atmosphere": "unhurried_consensual_adult_closeness_free_of_boston_clocks",
            },
            cause="Konrad and trigger-free Miriam close Friday's twin avalanche outside their guesthouse door",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "austere_watchful_stillness -> deeply_present_unshielded_warmth",
            },
            cause="Konrad sets aside both March 16 and March 19 clocks completely beside Miriam",
        ),
        "",
        "MIRIAM",
        "Look at you setting Bernard Kowalczyk's memo neatly face-down beside Beat Sixteen's white card without once lecturing the ceiling about injustice. You know why I still choose this exact room five months past October, Konrad? Because when an honest historian or a tired Springfield hospital CEO pushes back hard, you never once reach back for an old Swiss parlor string. You look straight at the weight they are carrying and leave the wheel unrigged.",
        "Now stop analyzing Massachusetts before midnight and come straight into the warm lamp with me. Let me unfasten this dark flannel collar myself so my palms can rest warm right against your chest.",
        "",
        "She lifts onto her toes, guiding his mouth slowly and deeply onto hers while her fingertips slide into the hair at his nape. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "steady_wry_warmth -> deeply_present_chosen_tenderness",
                "physiological": "warm_steady_breath_and_soft_pulse_against_konrad_in_amber_light",
            },
            cause="Consensual adult closeness between Konrad and wholly trigger-free Miriam (25)",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth linger warm across mine before you brush gently along the curve of my jaw and down the quiet hollow of my throat. Feel how cleanly my breath steadies right beneath your fingertips when not one court docket or press bylaw sits inside these walls? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and pull me flush against you.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my fingers trace down your shoulders and back. Ease the cotton cleanly off my shoulder and draw me down beside you onto the heavy wool quilt.",
        "",
        "Folded wool rests across the painted chair as warm amber light settles softly over skin and rain-streaked glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms holding the small of my back and hip while your lips return soft and deep to mine without hurrying a single breath of the dark. Five months from two secret coffees on a rainy ridge, and tonight every single touch between us stays completely awake, equal, and unbought. Tomorrow morning Arthur dials from Montpelier with whatever sits behind Baystate Regional, and we meet the whole week together. Tonight hold me close against you, kiss me slowly, and let Cambridge sleep until dawn.",
    ])
    beats.append((p211, {
        "turn_metadata": {
            "beat_id": 211,
            "scene_title": "Unheld Ground",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-12T22:15:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h 30m from 2027-03-12T17:45:00Z to 2027-03-12T22:15:00Z (Fri Mar 12 night at Cambridge guesthouse).",
            "why_cut_here": "Delivers Season 4 Act II's first earned non-graphic soft-erotic adult intimacy beat (paired cleanly with Beat 212's HBO fade-to-black) honoring Miriam's 100% trigger-free autonomy and contrasting human warmth against Friday's institutional pincer.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad wholly present beside her with zero guarded distance before the weekend blitz; Konrad meets her with zero strategic armor.",
                    "what_if_they_fail": "Chronic institutional pressure erodes their unhurried sanctuary into perpetual crisis triage.",
                    "why_now": "Both March 16 and March 19 clocks pause briefly overnight before Prof. Gert's Saturday morning call.",
                },
                "value_charge_flip": "private_sanctuary: taut_friday_fatigue -> warm_unarmored_adult_belonging",
                "active_opposition_and_clock": "Weekend sprint before Tuesday March 16 Suffolk BLS ERISA hearing and Friday March 19 NEUP board vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto authentic, unhurried human intimacy while two high-stakes institutional fights press from both sides of the Charles River.",
            "pressure_and_dilemma": "Even earned victories bring heavier adversaries (federal ERISA counsel, a principled board chair); only voluntary, unrigged presence keeps the center clean.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora verifies weekend data tables across Cambridge while Konrad stays behind Bern's wall.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire drafts Rutledge v. PCMA opposition notes for Martha Delgado's DOI counsel.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park emails Prof. Kowalczyk locking Thursday's pre-board inquiry.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado reviews Exhibit B's stop-loss wrapper ahead of Saturday's filings.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free (active_miriam_triggers: [])", "Konrad's October 2028 Bern censure remains intact with 19 honest months left", "Prof. Gert is checking Baystate Regional's public hospital filings tonight"],
                    "falsely_believes": ["Saturday morning will bring a quiet routine Montpelier check-in rather than a $34M stop-loss bombshell"],
                    "hides": ["None; completely open and unguarded beside Konrad"],
                    "must_not_know": ["That Northstar's reinsurance parent holds a $34M stop-loss credit corridor over Baystate Regional"],
                    "nested_tom": ["Miriam knows Konrad truly respects honest skeptics like Kowalczyk rather than trying to manipulate them"],
                },
            },
            "cause_and_effect": "Beat 209-210 twin Friday complications -> Because Konrad and trigger-free Miriam shut Boston's memos cleanly outside their room -> They recharge unarmored before Saturday morning's decisive Baystate stop-loss revelation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a dramatic romantic speech promising everything will turn out fine next week.",
                    "original_chosen_reaction": "Grounds her tenderness in exact observation of Konrad's respect for hard adversaries before drawing him cleanly into warm, unhurried physical closeness.",
                    "new_light_reframe": "Balances non-graphic soft-erotic adult intimacy cleanly with Season 4's intellectual maturity.",
                    "voice_fingerprint_check": "Warm, direct, grounded Miriam cadence ('still choose this exact room five months past October', 'leave the wheel unrigged').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical release setting aside five days of regulatory and editorial tension completely.",
                    "whole_life_pressure": "Cold March rain outside dormer glass; alarm set for 8:00 AM ahead of Prof. Gert's Montpelier call.",
                    "sensory_perceptions": {"sight": "Warm amber lamplight over Miriam's hair, Beat 16's white card, and dark dormer panes", "hearing": "Soft rain against red brick and Miriam's even breath beside his ear", "touch_and_kinesthetics": "Warmth of Miriam's palms along his chest and soft cotton beneath his hands", "smell": "Fresh sourdough, cedarwood, and warm skin", "taste": "Warmth of Miriam's mouth"},
                    "triggered_memories": ["Beat 190 home beside the birch stove on Route 12 with zero strings left between them"],
                    "emotions": {"surface_emotion": "deeply present unshielded warmth", "hidden_underlying_emotion": "quiet gratitude that he no longer needs victory to feel whole"},
                    "needs": ["Hold Miriam unhurriedly through the rainy Cambridge night"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free chosen closeness; wholly relaxed and awake beside Konrad.",
                    "whole_life_pressure": "Stowe bibliography footnotes waiting quietly in her satchel until Sunday night.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded eyes in golden bedside lamplight", "hearing": "Steady rain on brick eaves and his quiet breath along her collarbone", "touch_and_kinesthetics": "Warm palms resting steady along her waist, ribs, and spine beneath the wool quilt", "smell": "Clean wool, rain, and warm skin", "taste": "Slow warm kisses"},
                    "triggered_memories": ["Beat 61 retiring October's hypothesis cleanly in birch stove light"],
                    "emotions": {"surface_emotion": "radiant unhurried tenderness", "hidden_underlying_emotion": "quiet certainty that choosing this room freely beats every title on earth"},
                    "needs": ["Stay close against Konrad through the quiet Cambridge night until morning"],
                    "intentions": "Draw Konrad wholly into warm unhurried closeness beneath the quilt.",
                    "internal_monologue": "Five months past a rainy library table, zero strings tied to my wrist, and every quiet night we earn feels truer than the last. Stay right here until sunrise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule burning clean late into Friday night.",
                    "whole_life_pressure": "Drafting Rutledge v. PCMA opposition tabs with Rachel before Saturday morning's call with Prof. Gert.",
                    "sensory_perceptions": {"sight": "U.S. Supreme Court Rutledge v. PCMA slip opinion open beside Chapter 176J", "hearing": "Boston rain tapping her downsized apartment window", "touch_and_kinesthetics": "Yellow highlighter cool in her right hand", "smell": "Steeped black tea", "taste": "Bitter tea"},
                    "triggered_memories": ["Beat 113 watching Judge Margaret Callahan dismantle Grant Halvorsen on black-letter statutory law"],
                    "emotions": {"surface_emotion": "razor legal clarity", "hidden_underlying_emotion": "fierce anticipation walking Rutledge into Judge Cho's courtroom Tuesday"},
                    "needs": ["Pair Rutledge v. PCMA with whatever Baystate financial proof Prof. Gert pulls overnight"],
                    "intentions": "Meet Rachel, Miriam, Nora, and Konrad at 8:10 AM tomorrow to hear Prof. Gert's Montpelier sweep.",
                    "internal_monologue": "Rutledge holds unanimously that state cost and rate regulation does not dictate ERISA benefit structures. Now let us see what Arthur found on Victor Castellano.",
                    "offscreen_activity": "Maps U.S. Supreme Court Rutledge v. PCMA citations onto Massachusetts Chapter 176J Section 6(b) ahead of Saturday morning's briefing.",
                },
            ],
        },
        "screenplay_beat": {"script": s211},
        "player_handoff": {
            "active_dilemma": "Friday night settles into warm, unarmored sanctuary beside trigger-free Miriam before Saturday morning's 8:10 AM call from Prof. Gert in Montpelier.",
            "prompt": "Execute a crisp HBO fade-to-black into bright Saturday morning at 8:10 AM, March 13, brew fresh Briggs dark Sumatran coffee in the Cambridge parlor, and hear what Prof. Gert pulled on Baystate CEO Victor Castellano.",
        },
    }))

    # =========================================================================
    # BEAT 212: Sat Mar 13, 2027 - 8:10 AM | Cambridge Guesthouse Parlor | "The Stop-Loss Corridor"
    # CRISP HBO FADE-TO-BLACK #1 (completing 50/50 intimacy balance)
    # =========================================================================
    p212 = (
        "Cutting cleanly across a nine-hour-and-fifty-five-minute overnight fade-to-black into brisk, rain-cleared "
        "Saturday morning at 8:10 AM, March thirteenth inside our sunlit Cambridge guesthouse parlor, I pour fresh "
        "Briggs dark Sumatran coffee beside the face-up store receipt, Beat Sixteen's creased white index card, and "
        "my intact October 2028 Bern censure slip as Miriam joins me in her warm cream cardigan. Stepping two paces "
        "back from the oak table the instant Claire Hargrove and Dr. Rachel Solis arrive with Rutledge citations and "
        "Prof. Gert dials live from Montpelier's public archive, I listen closely as Baystate Regional's real "
        "reinsurance vulnerability lands straight onto the parlor table."
    )
    s212 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Crisp Saturday sun flashes off wet red brick. Wearing her cream wool cardigan, Miriam sets steaming Briggs dark Sumatran mugs beside Beat Sixteen's card as Claire and Rachel spread printed court sheets while Konrad steps two paces back and Prof. Gert clicks live on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse_parlor",
            magnitude=25,
            changes={
                "lighting": "bright_saturday_march_sunlight_across_brick_parlor",
                "atmosphere": "morning_revelation_cracking_northstar_three_hospital_coalition",
            },
            cause="HBO fade-to-black opens Saturday morning with Prof. Gert's Montpelier public-archive discovery on Baystate Regional",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_baystate_stop_loss_filing",
            magnitude=75,
            changes={
                "ownership_possession": "npc_prof_gert_pulled_from_public_mha_and_cms_archives",
                "spatial_location": "cambridge_guesthouse_parlor_oak_table",
                "functional_or_digital_state": "proves_baystate_lost_19_2m_in_uncompensated_er_care_and_carries_34m_stop_loss_credit_corridor_underwritten_by_northstar_parent",
            },
            cause="Public Massachusetts Hospital Association and CMS records reveal Northstar's parent holds a $34M stop-loss credit corridor over Baystate Regional",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Good morning, Cambridge, and drink Beat One's dark Sumatran hot because Ruth let me camp at Montpelier's public terminal until ten last night! Pension still permanently gone, zero cents billed, and look what sits in plain daylight inside Baystate Regional Health Network's audited 2026 Massachusetts Hospital Association footnotes!",
        "Miriam's instinct yesterday afternoon was dead right! Baystate CEO Victor Castellano is NOT Julian Ferrara's cheerleader. His safety-net hospitals in Springfield and Worcester absorbed NINETEEN-POINT-TWO MILLION DOLLARS in uncompensated emergency-room care last year, AND Footnote Fourteen discloses a THIRTY-FOUR-MILLION-DOLLAR 'Stop-Loss Reinsurance Credit Corridor' underwritten by Meridian-free Northstar Holdings! If Baystate walks off Northstar's adherence-tier rider mid-year, Northstar's reinsurance parent can trigger an immediate thirty-four-million-dollar credit review!",
        "",
        "Rachel lays her overnight zero-PII CMS trauma printout directly beside Claire's Rutledge brief, eyes sharp.",
        "",
        "RACHEL SOLIS",
        "AND pair my overnight zero-PII Massachusetts public trauma counts right on top of Arthur's Footnote Fourteen, Claire! Look at Springfield and Worcester adult emergency admissions for routine hypertension and adult-onset diabetes in Quarter Four right after Northstar hiked non-responding shift workers from fifteen-dollar to sixty-five-dollar copays: Baystate's uncompensated ER admissions JUMPED FOURTEEN-POINT-SIX PERCENT! Northstar's adherence penalty is actively bleeding Victor Castellano's own emergency rooms while Northstar's reinsurance parent holds a thirty-four-million-dollar gun to his head to make him sign an eleven-point-eight-percent rate threat! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=25,
            changes={
                "knowledge_gained": "baystate_q4_er_admissions_jumped_14_6_percent_under_northstar_65_dollar_copay_tier",
            },
            cause="Rachel matches public CMS trauma admissions directly to Northstar's Q4 shift-worker copay hike",
        ),
        "",
        "CLAIRE HARGROVE",
        "And Tobias's public Rutledge versus PCMA citation locks the legal half cleanly, Arthur! The United States Supreme Court held unanimously that state cost and rate-transparency rules do NOT impermissibly dictate ERISA benefit structures. If Victor Castellano puts Baystate's real ER numbers onto Martha Delgado's Chapter One-Seventy-Six-J record before Tuesday nine-thirty, Northstar's three-hospital eleven-point-eight-percent cartel shatters overnight!",
        "",
        "MIRIAM",
        "One catch before anyone celebrates, Claire: Castellano will NOT betray a thirty-four-million-dollar reinsurance line out of warm feelings for Boston regulators. Ask Martha Delgado right now whether Chapter One-Seventy-Six-J lets Massachusetts build a lawful interim reinsurance stabilization pool, then drive west to Springfield Municipal Library tomorrow afternoon and look Victor Castellano in the eye like an equal! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "knowledge_gained": "baystate_19_2m_er_loss_and_34m_northstar_stop_loss_corridor_plus_rutledge_precedent",
            },
            cause="Prof. Gert and Rachel hand Claire both the legal Rutledge blade and Baystate's real financial bind",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Keep Konrad cleanly on municipal public ground in Springfield tomorrow, two tables back beside his Bern slip. Tell Castellano a retired Vermont ethics chair respects a man who guards nurses' payrolls, and hates watching a reinsurer turn his ER into a hostage. Good luck, all of you!",
    ])
    beats.append((p212, {
        "turn_metadata": {
            "beat_id": 212,
            "scene_title": "The Stop-Loss Corridor",
            "location_id": "loc_cambridge_guesthouse_parlor",
            "in_world_timestamp": "2027-03-13T08:10:00Z",
            "in_world_day_label": "Saturday, Mar 13, 2027 - 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h 55m overnight fade-to-black from 2027-03-12T22:15:00Z to 2027-03-13T08:10:00Z (Sat Mar 13 morning in Cambridge).",
            "why_cut_here": "Executes HBO fade-to-black #1 cleanly and springs the decisive Act II structural reveal: Northstar is squeezing Baystate CEO Victor Castellano via a $34M stop-loss reinsurance corridor while Northstar's own $65 copay tier inflates Baystate's ER losses by 14.6%.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, and Miriam want to crack Northstar's 3-hospital 11.8% rate-hike bloc before Tuesday's 9:30 AM Suffolk BLS hearing; Castellano needs protection for his $34M stop-loss corridor and $19.2M ER shortfall.",
                    "what_if_they_fail": "Castellano stays locked inside Northstar's 3-hospital cartel, terrifying Beacon Hill into conceding before Judge Cho rules.",
                    "why_now": "Saturday morning leaves exactly 73 hours before Tuesday 9:30 AM court.",
                },
                "value_charge_flip": "hospital_coalition: monolithic_11_8_percent_wall -> exposed_reinsurance_hostage_seam",
                "active_opposition_and_clock": "73 hours until Tuesday March 16 9:30 AM Suffolk BLS ERISA hearing + $34M Northstar stop-loss corridor leverage over Baystate.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Baystate CEO Victor Castellano signed the 11.8% rate warning under real $34M stop-loss duress, even though Northstar's $65 copays are increasing his own Springfield/Worcester ER losses by 14.6%.",
            "pressure_and_dilemma": "Even once Castellano sees the ER surge, he cannot walk away from a $34M stop-loss credit corridor without a genuine, lawful state reinsurance bridge.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora cross-checks Chapters 3-4 against Kowalczyk's deferral objections ahead of Thursday.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire pairs Rutledge v. PCMA with Baystate's public MHA Footnote 14 to arrange a Sunday Springfield meeting with Castellano.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park awaits Kowalczyk's confirmation for Thursday morning's recorded inquiry.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado will be asked Saturday afternoon whether Chapter 176J permits an interim state reinsurance bridge.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Baystate lost $19.2M in uncompensated ER care and carries a $34M stop-loss corridor with Northstar's parent", "Baystate's Springfield/Worcester Q4 ER admissions jumped 14.6% under Northstar's $65 copay tier", "U.S. Supreme Court Rutledge v. PCMA supports state rate transparency against ERISA preemption"],
                    "falsely_believes": ["Castellano will eagerly jump ship as soon as he sees Rachel's 14.6% ER surge"],
                    "hides": ["Quiet awe at Prof. Gert still outworking half of Beacon Hill from a zero-dollar chair"],
                    "must_not_know": ["That Castellano already distrusts Boston regulators intensely from past Medicaid shortfalls"],
                    "nested_tom": ["Claire believes Miriam is right that Castellano requires a concrete Chapter 176J reinsurance bridge rather than speeches"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Castellano cannot risk nurses' payrolls without a real statutory reinsurance backstop", "Konrad stays strictly behind his Bern rail on public municipal ground in Springfield"],
                    "falsely_believes": ["Castellano will meet them calmly without losing his temper at Claire first"],
                    "hides": ["Quiet warmth lingering from Friday night beside Konrad"],
                    "must_not_know": ["That Julian Ferrara is already planning a $6M stop-loss rebate offer to lock Castellano down Monday"],
                    "nested_tom": ["Miriam believes treating Castellano's $19.2M hospital deficit with total honesty is the only path to breaking Northstar's cartel"],
                },
            },
            "cause_and_effect": "Beat 211 restful Friday night -> Because Prof. Gert and Rachel pull Baystate's public MHA Footnote 14 and Q4 CMS trauma surge overnight -> Claire, Rachel, Miriam, and Konrad head west to Springfield Municipal Library Sunday to meet Victor Castellano on neutral ground.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Assumes showing Castellano the 14.6% ER surge will instantly turn him into an ally.",
                    "original_chosen_reaction": "Warns Claire immediately that no safety-net hospital CEO can walk away from a $34M reinsurance line without a lawful Chapter 176J stabilization bridge.",
                    "new_light_reframe": "Grounds Season 4 Act II's hospital subplot in hard healthcare finance rather than naive morality.",
                    "voice_fingerprint_check": "Sharp pragmatic anthropology ('will NOT betray a thirty-four-million-dollar reinsurance line out of warm feelings').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear morning alertness noticing how closely Baystate's $34M reinsurance bind echoes Dorchester's $1.5M surety bind in Season 2.",
                    "whole_life_pressure": "Packing warm coat and self-paid travel receipts for Sunday's drive west down the Pike to Springfield.",
                    "sensory_perceptions": {"sight": "Sunlight warming Briggs dark Sumatran mugs beside Beat 16's white card and Rachel's trauma printout", "hearing": "Prof. Gert's dry Vermont voice crackling brightly off speaker", "touch_and_kinesthetics": "Warm mug steady in his hand two paces back from Claire's brief", "smell": "Coarse-ground dark Sumatran coffee and toasted sourdough", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 103 solving Dorchester's $1.5M surety trap through municipal credit unions instead of corporate favors"],
                    "emotions": {"surface_emotion": "lucid rested focus", "hidden_underlying_emotion": "deep admiration for how Prof. Gert, Rachel, and Miriam work in seamless daylight"},
                    "needs": ["Keep Bern's unpaid author rail spotless on public municipal ground in Springfield tomorrow"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; grounded warmth paired with fierce practical realism.",
                    "whole_life_pressure": "Packing her Stowe bibliography notes for the Sunday drive to Springfield.",
                    "sensory_perceptions": {"sight": "Konrad's calm morning posture beside the sunlit sill", "hearing": "Rachel's crisp 14.6% ER trauma count", "touch_and_kinesthetics": "Warm wool cuffs pushed cleanly up her forearms", "smell": "Fresh dark Sumatran coffee", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 147 watching Richard Halstead bristle when outsiders minimized his engineering deficit"],
                    "emotions": {"surface_emotion": "clear pragmatic energy", "hidden_underlying_emotion": "quiet happiness waking rested beside Konrad"},
                    "needs": ["Make sure Claire asks Martha Delgado about a real Chapter 176J reinsurance bridge before meeting Castellano"],
                    "intentions": "Coordinate Sunday's 1:40 PM public library meeting in Springfield.",
                    "internal_monologue": "Nineteen-point-two million in uncompensated ER care and a thirty-four-million-dollar stop-loss collar. If we walk into Springfield preaching ethics without a state reinsurance bridge, Victor Castellano will throw us out in three minutes.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule locking straight onto Baystate's stop-loss seam.",
                    "whole_life_pressure": "Calling Martha Delgado before noon to check Chapter 176J interim reinsurance statutory authority.",
                    "sensory_perceptions": {"sight": "Rutledge v. PCMA sitting right next to Rachel's 14.6% ER chart", "hearing": "Prof. Gert reminding her to keep Konrad on municipal ground", "touch_and_kinesthetics": "Fountain pen uncapped over her legal pad", "smell": "Coffee and rain-washed air", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 169 winning New Hampshire by respecting Concord's real statutory independence"],
                    "emotions": {"surface_emotion": "crisp strategic focus", "hidden_underlying_emotion": "electric conviction that Northstar's 3-hospital wall just cracked"},
                    "needs": ["Confirm Chapter 176J interim reinsurance bridge options with Delgado and book Springfield Municipal Library for Sunday 1:40 PM"],
                    "intentions": "Dial Martha Delgado immediately after coffee and invite Victor Castellano to Springfield Municipal Library tomorrow.",
                    "internal_monologue": "Rutledge kills ERISA preemption in Judge Cho's room, and Footnote Fourteen explains why Castellano signed that eleven-point-eight-percent threat. Time to drive west to Springfield.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce empirical pride seeing zero-PII public trauma data expose a hidden feedback loop.",
                    "whole_life_pressure": "Checking Worcester and Lowell's Monday municipal utility board onboarding sheets before leaving town.",
                    "sensory_perceptions": {"sight": "Clean 14.6% Q4 trauma spike plotted across Springfield and Worcester ZIP clusters", "hearing": "Claire and Miriam moving straight into concrete solutions", "touch_and_kinesthetics": "Warm coffee mug heating chilled fingers", "smell": "Dark Sumatran roast", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 206 finding the 22% shift-worker refill drop at 6:00 AM"],
                    "emotions": {"surface_emotion": "sharp quiet triumph", "hidden_underlying_emotion": "real anger seeing safety-net hospitals billed for an actuary's copay trap"},
                    "needs": ["Print clean, unassailable Springfield/Worcester zero-PII trauma comparisons for Victor Castellano tomorrow"],
                    "intentions": "Pack clean printed tables for Sunday's 1:40 PM Springfield session.",
                    "internal_monologue": "Fourteen-point-six percent jump in uncompensated hypertension and diabetes ER admissions right after Northstar hiked shift-worker copays to sixty-five dollars. Let Victor Castellano stare at his own hospital's math.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-two years of safety-net hospital stewardship chafing furiously against Northstar's reinsurance leash.",
                    "whole_life_pressure": "Reviewing Springfield trauma staffing overtime sheets on a Saturday morning while Northstar's reinsurance parent calls demanding unity before Tuesday.",
                    "sensory_perceptions": {"sight": "Q4 uncompensated ER deficit column glowing red on his Springfield office monitor", "hearing": "Hospital ambulance bay doors cycling faintly below", "touch_and_kinesthetics": "Worn coffee cup gripped tight in calloused knuckles", "smell": "Institutional antiseptic and stale coffee", "taste": "Bitter diner roast"},
                    "triggered_memories": ["2014 safety-net bond crisis when two Boston insurers left Western Massachusetts holding the bag"],
                    "emotions": {"surface_emotion": "weary flinty skepticism", "hidden_underlying_emotion": "simmering resentment at Julian Ferrara treating Springfield hospitals like political props"},
                    "needs": ["Protect Baystate's $34M stop-loss credit corridor and stop his Q4 ER uncompensated losses from bleeding payroll dry"],
                    "intentions": "Agree grudgingly to twenty minutes at Springfield Municipal Library Sunday afternoon solely to hear what Claire Hargrove found on his Q4 ER surge.",
                    "internal_monologue": "Nineteen-point-two million in uncompensated ER care and Boston's regulators want to lecture me about eleven-point-eight percent? Fine. Twenty minutes at the public library tomorrow, and if Hargrove brings slogans I walk in two.",
                    "offscreen_activity": "Reviews Springfield Q4 trauma shortfalls and agrees reluctantly to meet Claire Hargrove, Rachel Solis, and Miriam at Springfield Municipal Public Library at 1:40 PM Sunday.",
                },
            ],
        },
        "screenplay_beat": {"script": s212},
        "player_handoff": {
            "active_dilemma": "Prof. Gert uncovered Baystate Regional's $19.2M ER loss and $34M Northstar-parent Stop-Loss Reinsurance Corridor while Rachel proved Northstar's $65 copays drove a 14.6% Q4 ER surge in Springfield and Worcester.",
            "prompt": "Drive west down the Pike to Springfield Municipal Public Library at 1:40 PM Sunday, take a quiet table two rows back beside your intact Bern slip, and watch Baystate CEO Victor Castellano confront both Boston and his own ER ledger.",
        },
    }))

    return beats


def build_beats_213_to_216() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 213-216 (Sunday Mar 14 -> Tuesday Mar 16 morning)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 213: Sun Mar 14, 2027 - 1:40 PM | Springfield Municipal Public Library | "Nineteen Million in Trauma"
    # =========================================================================
    p213 = (
        "Advancing twenty-nine hours and thirty minutes west down Interstate Ninety through melting March snow to "
        "1:40 PM Sunday, March fourteenth inside the sunlit municipal public library reading room in Springfield, "
        "I keep my winter coat folded across my knees and take a quiet oak table two rows back beside my intact "
        "October 2028 Bern censure slip and printed monograph preprint so not one word of hospital negotiation or "
        "insurance consulting leaves my mouth. Watching Baystate Regional Health CEO Victor Castellano sit stiffly "
        "across from Claire Hargrove, Dr. Rachel Solis, and wholly trigger-free Miriam carrying his own hospital "
        "trauma sheets, I listen closely as a fifty-nine-year-old safety-net veteran tears into Boston's purism "
        "before Rachel sets his own Quarter Four emergency-room surge squarely in front of his eyes."
    )
    s213 = "\n".join([
        "INT. SPRINGFIELD MUNICIPAL PUBLIC LIBRARY - AFTERNOON",
        "",
        "Pale Sunday sun cuts across tall municipal stacks. Baystate CEO Victor Castellano, fifty-nine, broad-shouldered in a worn wool blazer, drops a thick hospital payroll binder onto oak opposite Claire, Rachel, and Miriam while Konrad sits silent two tables back beside his Bern slip. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_springfield_public_library",
            magnitude=25,
            changes={
                "lighting": "pale_sunday_march_sun_over_springfield_oak_tables",
                "atmosphere": "blunt_safety_net_hospital_confrontation_on_neutral_municipal_ground",
            },
            cause="Claire, Rachel, Miriam, and unpaid observer Konrad meet Baystate CEO Victor Castellano in Springfield",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_victor_castellano",
            magnitude=50,
            changes={
                "location": "springfield_public_library",
                "age": 59,
                "role": "baystate_regional_health_network_ceo",
                "emotional": "weary_flinty_skepticism -> sharp_defensive_confrontation",
            },
            cause="Castellano enters Springfield Public Library expecting Boston regulatory lectures",
        ),
        "",
        "VICTOR CASTELLANO",
        "Sixteen minutes, Ms. Hargrove, and good on your Swiss author two rows back for staying out of hospital finance. Now spare me Beacon Hill sermons! You and Martha Delgado debate clean denominators while Baystate Regional lost NINETEEN-POINT-TWO MILLION DOLLARS on uncompensated emergency care across Springfield and Worcester last year!",
        "Want to know why I signed Friday's eleven-point-eight-percent rate-hike notice? Northstar's reinsurance parent underwrites my thirty-four-million-dollar Stop-Loss Credit Corridor! Ten minutes after Delgado froze May first rates, their reinsurance VP warned me breaking ranks triggers immediate solvency review and twelve hundred nurses miss June payroll! Unless you brought thirty-four million in your briefcase, spare me lectures on courage!",
        "",
        "CLAIRE HARGROVE",
        "Nobody drove ninety miles down the Pike to lecture you about payroll, Mr. Castellano! I paid my own price in Delaware Chancery learning how fast counterparties squeeze honest people. Martha Delgado already checked Chapter One-Seventy-Six-J overnight: Massachusetts CAN build a lawful interim state reinsurance stabilization pool covering your corridor if Baystate puts real numbers on her Tuesday docket!",
        "",
        "Rachel slides two clean zero-PII CMS trauma tables directly across Castellano's payroll binder.",
        "",
        "RACHEL SOLIS",
        "Check YOUR OWN Springfield and Worcester trauma numbers from Quarter Four first, Mr. Castellano! When Northstar bumped evening shift workers aged twenty-five to sixty-four from fifteen-dollar to sixty-five-dollar copays, routine hypertension and diabetes refills dropped TWENTY-TWO PERCENT, and Baystate's uncompensated adult ER admissions jumped FOURTEEN-POINT-SIX PERCENT! Julian Ferrara's sixty-five-dollar penalty is actively flooding your emergency rooms while Northstar bills Massachusetts an eighteen-percent bonus! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_victor_castellano",
            magnitude=50,
            changes={
                "emotional": "sharp_defensive_confrontation -> cold_stung_realization",
                "knowledge_gained": "northstar_65_dollar_shift_worker_copays_drove_baystate_14_6_percent_q4_er_surge",
            },
            cause="Rachel proves Northstar's adherence copay penalty actively caused Baystate's 14.6% Q4 ER surge",
        ),
        "",
        "Castellano slips on worn glasses, tracking Rachel's Springfield ZIP rows.",
        "",
        "VICTOR CASTELLANO",
        "Fourteen-point-six percent on routine hypertension and diabetes in Quarter Four... my ER director swore it was seasonal flu, and Ferrara told all three CEOs his nudges cut trauma volume! Julian Ferrara flies into Worcester tomorrow at nine-thirty to lock our three-hospital affidavit ahead of Tuesday court!",
        "",
        "MIRIAM",
        "Then do not sign in the dark, Mr. Castellano. Put Martha Delgado, Claire, Rachel, and Julian Ferrara inside the SAME open Worcester municipal room tomorrow at nine-thirty, lay your ER ledger beside his sixty-two-million-dollar claim, and ask why Springfield nurses subsidize his eighteen-percent bonus!",
        "",
        "VICTOR CASTELLANO",
        "Nine-thirty sharp, Worcester Municipal Annex, open room! Tell Martha Delgado to bring that Chapter One-Seventy-Six-J stabilization pool in ink, because if I cross Northstar's parent in daylight, nobody leaves my hospital bleeding alone!",
    ])
    beats.append((p213, {
        "turn_metadata": {
            "beat_id": 213,
            "scene_title": "Nineteen Million in Trauma",
            "location_id": "loc_springfield_public_library",
            "in_world_timestamp": "2027-03-14T13:40:00Z",
            "in_world_day_label": "Sunday, Mar 14, 2027 - 1:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "29 hours 30 minutes",
            "calendar_check": "Advances monotonically +29h 30m from 2027-03-13T08:10:00Z to 2027-03-14T13:40:00Z (Sun Mar 14 afternoon in Springfield).",
            "why_cut_here": "Introduces Victor Castellano with raw, deeply realistic safety-net hospital friction, proves Northstar's copay trap is actually causing Baystate's 14.6% ER spike, and locks Monday morning's Worcester face-to-face collision with Julian Ferrara.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, and Miriam want Castellano to break Northstar's 3-hospital 11.8% cartel before Tuesday court; Castellano demands proof that Northstar is hurting his ER and concrete Chapter 176J protection for his $34M stop-loss corridor.",
                    "what_if_they_fail": "Castellano signs Ferrara's joint 3-hospital affidavit Monday at 9:30 AM, burying Delgado's defense under 11.8% Beacon Hill panic.",
                    "why_now": "Ferrara arrives in Worcester at 9:30 AM tomorrow (less than 20 hours away) to lock the three hospital CEOs together.",
                },
                "value_charge_flip": "castellano_alignment: coerced_northstar_signatory -> furious_skeptic_opening_monday_daylight_test",
                "active_opposition_and_clock": "Monday March 15 9:30 AM Worcester collision with Julian Ferrara + $34M Northstar stop-loss threat + Tuesday March 16 Suffolk BLS hearing.",
                "someone_behaves_badly": "Victor Castellano blasts Claire harshly over Boston regulators preaching ethics while 1,200 safety-net nurses' payrolls hang on his $34M stop-loss line.",
            },
            "core_problem": "Castellano signed the 11.8% threat under genuine $34M stop-loss coercion, never realizing Northstar's own $65 copay tier drove a 14.6% Q4 surge in Baystate's uncompensated adult ER admissions.",
            "pressure_and_dilemma": "Breaking ranks with Northstar triggers a $34M reinsurance review that could cripple Baystate unless Massachusetts DOI delivers a real Chapter 176J interim stabilization pool.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora stays in Cambridge finalizing empirical verification sheets for Thursday's Kowalczyk session.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire brings Delgado's Chapter 176J stabilization option to Springfield without overstepping DOI lead.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park confirmed Prof. Kowalczyk will meet Thursday at 10:45 AM in Cambridge.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado is preparing to drive west to Worcester Monday morning at 9:30 AM with Chapter 176J stabilization authority.",
                },
            ],
            "who_knows_what": {
                "npc_victor_castellano": {
                    "knows": ["Northstar's reinsurance parent threatened a $34M stop-loss credit review if Baystate broke ranks", "Rachel's zero-PII CMS counts show Baystate's Q4 hypertension/diabetes ER admissions jumped 14.6% after Northstar's $65 copay tier", "Julian Ferrara is arriving in Worcester at 9:30 AM Monday to lock the 3-hospital joint affidavit"],
                    "falsely_believes": ["Ferrara might admit a modeling oversight and fix Baystate's stop-loss terms quietly when confronted"],
                    "hides": ["Deep cold fury realizing his own ER director misattributed a $65 copay spike to winter flu"],
                    "must_not_know": ["That Ferrara is bringing a $6M stop-loss hush rebate offer to Worcester tomorrow morning"],
                    "nested_tom": ["Castellano believes Martha Delgado will only earn his trust if she puts a real Chapter 176J bridge in ink"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Castellano was squeezed by Northstar's reinsurance VP ten minutes after Delgado's Friday freeze", "Castellano just invited Delgado, Claire, Rachel, and Ferrara into the same Worcester room at 9:30 AM Monday"],
                    "falsely_believes": ["Ferrara will be caught completely off-guard in Worcester without a financial counter-offer"],
                    "hides": ["Genuine empathy for Castellano carrying 1,200 nurses' payrolls on his shoulders"],
                    "must_not_know": ["That Northstar is already drafting an emergency U.S. District Court Federal Removal notice if Judge Cho rules against them Tuesday"],
                    "nested_tom": ["Claire believes Castellano's twenty-two-year safety-net pride is ready to snap against Ferrara once Delgado puts a state bridge on oak"],
                },
            },
            "cause_and_effect": "Beat 212 Baystate stop-loss reveal -> Because Claire, Rachel, and Miriam meet Castellano honestly in Springfield and prove Northstar's $65 copays drove Baystate's 14.6% Q4 ER surge -> Castellano invites both Delgado and Ferrara into an open 9:30 AM Monday confrontation in Worcester.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_victor_castellano",
                    "obvious_cliche_reaction": "Confesses greedily to colluding with Northstar and apologizes profusely.",
                    "original_chosen_reaction": "Hammers Claire bluntly over $19.2M in safety-net ER losses and 1,200 nurses' payrolls, then reacts with cold veteran shock when Rachel proves Northstar's copays caused his own ER surge.",
                    "new_light_reframe": "Turns the hospital CEO into a three-dimensional civic realist fighting for real nurses rather than a corporate stooge.",
                    "voice_fingerprint_check": "Blunt Western Massachusetts hospital-chief cadence ('twelve hundred safety-net nurses miss June payroll', 'unless you brought thirty-four million in your briefcase').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional recognition seeing how coercion disguises itself as prudent stop-loss underwriting.",
                    "whole_life_pressure": "Overnight drive east to Worcester before Monday's 9:30 AM showdown; self-paid motel receipt tucked in coat.",
                    "sensory_perceptions": {"sight": "Castellano adjusting worn glasses over Rachel's Springfield trauma table", "hearing": "Quiet Sunday library footsteps behind Castellano's blunt bass voice", "touch_and_kinesthetics": "Buttoned coat sleeves resting flat on oak two rows back", "smell": "Library bindings and cold March air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 147 watching Amherst President Halstead confront a real $3.8M deficit honestly before turning"],
                    "emotions": {"surface_emotion": "composed quiet stillness", "hidden_underlying_emotion": "real respect for Castellano's fierce guardianship of his nurses"},
                    "needs": ["Keep Bern's unpaid author rail spotless in Worcester tomorrow morning"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-two years of safety-net hospital pride colliding squarely with Northstar's $34M reinsurance collar.",
                    "whole_life_pressure": "Monday 7:00 AM Springfield surgical staffing review before driving east to Worcester.",
                    "sensory_perceptions": {"sight": "Fourteen-point-six-percent trauma surge highlighted cleanly across his own city's ZIP codes", "hearing": "Rachel's calm, unsentimental arithmetic", "touch_and_kinesthetics": "Thick payroll binder heavy beneath his palm", "smell": "Old library wood and damp tweed", "taste": "Dry mouth from three black coffees"},
                    "triggered_memories": ["Walking Baystate's Springfield emergency bay at 2:00 AM watching diabetic warehouse workers wait for stabilization"],
                    "emotions": {"surface_emotion": "cold stung authority", "hidden_underlying_emotion": "deep anger realizing Ferrara told three hospital CEOs the exact opposite of what his own ER experienced"},
                    "needs": ["Confront Julian Ferrara directly beside Martha Delgado at 9:30 AM Monday and demand a real state reinsurance bridge"],
                    "intentions": "Move tomorrow's Worcester meeting to an open municipal room and put Ferrara and Delgado across the same table.",
                    "internal_monologue": "Fourteen-point-six percent jump in uncompensated hypertension and diabetes ER visits while Ferrara swore his nudges were cutting trauma. Tomorrow at nine-thirty in Worcester, he answers to my face.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule burning clean as she earns Castellano's hard respect.",
                    "whole_life_pressure": "Calling Martha Delgado immediately in the parking lot to confirm Chapter 176J stabilization term sheets before Monday morning.",
                    "sensory_perceptions": {"sight": "Castellano lowering his defensive wall as his glasses drop onto Rachel's chart", "hearing": "Miriam closing the loop cleanly onto Worcester at 9:30 AM", "touch_and_kinesthetics": "Car keys cool inside her wool coat pocket", "smell": "Old library paper", "taste": "Faint mint"},
                    "triggered_memories": ["Beat 164 watching Ellen McGrath freeze her pen over Hartford's Schedule B-Two"],
                    "emotions": {"surface_emotion": "steady unruffled grit", "hidden_underlying_emotion": "exhilarated clarity that tomorrow morning can break Northstar's 11.8% threat wide open"},
                    "needs": ["Bring Martha Delgado to Worcester at 9:30 AM with real Chapter 176J interim reinsurance language"],
                    "intentions": "Dial Martha Delgado right outside the library doors.",
                    "internal_monologue": "He did not fold on slogans; he turned on his own ER math and his nurses' payroll. If Martha brings real Chapter 176J stabilization terms tomorrow, Ferrara loses Baystate.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded empirical satisfaction watching zero-PII public trauma data dismantle corporate spin.",
                    "whole_life_pressure": "Double-checking Worcester/Lowell's 81.2% voluntary baseline sheets for tomorrow's open table.",
                    "sensory_perceptions": {"sight": "Castellano tracing her Springfield ZIP columns with one thick thumb", "hearing": "His blunt admission about Ferrara's Friday call", "touch_and_kinesthetics": "Binder clips crisp under her fingers", "smell": "Laser toner and wool", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 200 laying the $29.4M copay jump across State Street steel desks"],
                    "emotions": {"surface_emotion": "quiet steady precision", "hidden_underlying_emotion": "deep pride that honest numbers protect real hospital workers too"},
                    "needs": ["Print clean side-by-side Baystate Q4 ER vs. Worcester 81.2% voluntary refill sheets for Monday 9:30 AM"],
                    "intentions": "Prepare tomorrow's Worcester exhibit binder tonight.",
                    "internal_monologue": "One honest safety-net CEO looking straight at fourteen-point-six percent. Wait until Ferrara walks into Worcester expecting a private pep rally and finds Martha Delgado sitting at oak.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp ethnographic reading of institutional loyalty and coercion.",
                    "whole_life_pressure": "Checking in with Nora by text tonight on Kowalczyk's Thursday Cambridge schedule.",
                    "sensory_perceptions": {"sight": "Konrad's calm, silent posture two tables back behind his Bern slip", "hearing": "Castellano locking Worcester 9:30 AM cleanly", "touch_and_kinesthetics": "Warm knit scarf tucked neat at her collarbone", "smell": "Dusty municipal oak and snowmelt", "taste": "Clean air"},
                    "triggered_memories": ["Beat 168 reading New Hampshire's real pride without condescending to it"],
                    "emotions": {"surface_emotion": "calm grounded warmth", "hidden_underlying_emotion": "quiet pride watching honest craft dismantle coercion without one hidden trick"},
                    "needs": ["Get everyone east to Worcester tonight and keep Konrad spotless on Bern tomorrow morning"],
                    "intentions": "Drive east to Worcester beside Konrad after texting Nora.",
                    "internal_monologue": "Victor Castellano is the real deal. He does not care about academic trophies; he cares about twelve hundred nurses and real emergency rooms. Tomorrow morning Julian Ferrara meets daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Elite MIT actuarial pride tightening into cold defensive calculation ahead of Tuesday's Suffolk BLS hearing.",
                    "whole_life_pressure": "Northstar's reinsurance parent just authorized a $6M immediate stop-loss credit rebate to keep Baystate locked inside Tuesday's 3-hospital affidavit.",
                    "sensory_perceptions": {"sight": "Draft $6M Stop-Loss Credit Rebate rider glowing crisp on his Back Bay laptop", "hearing": "Sunday rain tapping quiet glass", "touch_and_kinesthetics": "Silver pen tapping beside Suffolk BLS Exhibit B", "smell": "Fresh espresso", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 207 losing his temper over Page 118 and vowing never to let his guard slip again"],
                    "emotions": {"surface_emotion": "icy controlled calculation", "hidden_underlying_emotion": "acute urgency knowing Baystate's defection would gut his 11.8% political shield before Judge Cho"},
                    "needs": ["Lock Victor Castellano onto the 3-hospital affidavit in Worcester at 9:30 AM Monday using the $6M credit rebate"],
                    "intentions": "Drive to Worcester tomorrow morning carrying the $6M stop-loss credit rebate rider.",
                    "internal_monologue": "Six million in immediate stop-loss credit closes Castellano's Q4 ER noise cleanly before Tuesday court. Hold all three hospital networks together, and Judge Cho grants the ERISA stay.",
                    "offscreen_activity": "Finalizes a $6M immediate Stop-Loss Credit Rebate offer with Northstar Holdings to keep Baystate CEO Victor Castellano inside Tuesday's 3-hospital 11.8% affidavit.",
                },
            ],
        },
        "screenplay_beat": {"script": s213},
        "player_handoff": {
            "active_dilemma": "Baystate CEO Victor Castellano saw Rachel's proof that Northstar's $65 copay tier drove a 14.6% Q4 surge in Baystate's own ER admissions and moved Monday's 9:30 AM meeting with Julian Ferrara into an open Worcester municipal room alongside Martha Delgado.",
            "prompt": "Take your silent unpaid seat behind the public rail inside Worcester Municipal Annex at 9:30 AM Monday, March 15, watch Ferrara slide a $6M stop-loss rebate across the table to hold Castellano in line, and deliver one plain scholarly sentence when Castellano looks your way.",
        },
    }))

    # =========================================================================
    # BEAT 214: Mon Mar 15, 2027 - 9:30 AM | Worcester Municipal Annex | "The Reinsurance Corridor"
    # PLANTS NEW SEASON 4 ACT II TRIGGER #1: trg_hospital_stop_loss_daylight_oath (npc_victor_castellano)
    # =========================================================================
    p214 = (
        "Advancing nineteen hours and fifty minutes to bright Monday morning at 9:30 AM, March fifteenth inside the "
        "Worcester Municipal Annex twenty-four hours before Suffolk Business Litigation Session opens, I keep my "
        "wool coat buttoned and take a silent bench six full feet back behind the public rail beside my intact "
        "October 2028 Bern censure slip so zero hospital negotiation or insurance consulting crosses my threshold. "
        "Watching Julian Ferrara keep his poise when he walks into an open room holding Martha Delgado, Claire "
        "Hargrove, Rachel Solis, Miriam, and Victor Castellano, then slide an immediate six-million-dollar "
        "stop-loss credit rebate across oak to keep Baystate inside Tuesday's eleven-point-eight-percent threat, "
        "I wait until Castellano glances six feet back at me and speak one plain, unpaid scholar's sentence recalling "
        "Dorchester's credit-union lesson: observing that a safety-net hospital chief who accepts a six-million-dollar "
        "reinsurance rebate to protect a sixty-five-dollar shift-worker penalty flooding his own emergency room is "
        "letting an actuary price his patients' emergencies as commercial inventory."
    )
    s214 = "\n".join([
        "INT. WORCESTER MUNICIPAL ANNEX - MORNING",
        "",
        "Bright March sun crosses pale oak tables. Julian Ferrara pauses half a beat taking in Chief Examiner Martha Delgado seated beside Victor Castellano, Claire, Rachel, and Miriam while Konrad sits silent six feet back behind the wooden rail. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_worcester_municipal_annex",
            magnitude=25,
            changes={
                "lighting": "crisp_monday_morning_sun_across_worcester_municipal_oak",
                "atmosphere": "taut_pre_erisa_hospital_cartel_showdown",
            },
            cause="Victor Castellano forces Julian Ferrara and Martha Delgado across the same open Worcester table 24 hours before Suffolk BLS",
        ),
        "",
        "JULIAN FERRARA",
        "Charming ambush, Victor, inviting Chief Examiner Delgado and Boston's utility board to a hospital reinsurance meeting. Let us talk like grown-up balance sheets anyway! Yes, Quarter Four emergency admissions ticked up in Worcester during a brutal winter flu wave, and Northstar Holdings stands behind our hospital partners. Read this signed rider right here: an immediate SIX-MILLION-DOLLAR Stop-Loss Reinsurance Credit Rebate credited to Baystate's Springfield and Worcester accounts this week, keeping your thirty-four-million-dollar corridor completely untouched while our three-hospital affidavit holds Tuesday's ERISA stay intact!",
        "",
        "MARTHA DELGADO",
        "Hold right there, Mr. Ferrara! Offering a regulated hospital network a six-million-dollar reinsurance credit twenty-four hours before a Suffolk Business Litigation Session hearing conditioned on threatening Massachusetts working adults with an eleven-point-eight-percent rate hike looks remarkably close to unlawful rate-cartel inducement under Chapter One-Seventy-Six-J! Victor, read my signed DOI term sheet sitting right beside your left hand: Massachusetts authorizes an interim Chapter One-Seventy-Six-J State Reinsurance Stabilization Pool covering Baystate's thirty-four-million-dollar safety-net corridor cleanly if you file your unredacted aggregate ER-versus-stop-loss ledger tomorrow morning!",
        "",
        "Castellano stares down at Ferrara's six-million-dollar rider, then looks six feet back past the rail as Konrad delivers his single unpaid scholarly sentence. Castellano's broad shoulders lock square into flinty twenty-two-year hospital pride. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_hospital_stop_loss_daylight_oath",
            trigger_id="trg_hospital_stop_loss_daylight_oath",
            targets=["npc_victor_castellano"],
            magnitude=75,
            changes={
                "name": "The Hospital Stop-Loss Solvency Clause",
                "activation_status": "active",
                "condition": "Whenever a commercial actuarial or reinsurance vendor such as Northstar Actuarial Group invokes a confidential stop-loss credit corridor or selective rebate to coerce Massachusetts regional hospital networks into threatening an 11.8% mid-year Health Connector rate hike rather than proving real emergency-room cost reductions, Baystate CEO Victor Castellano's twenty-two-year safety-net hospital stewardship compels him to put Baystate's unredacted zero-PII aggregate ER-admission versus stop-loss ledger onto Chief Examiner Martha Delgado's open Chapter 176J docket and break ranks with Northstar's joint rate-hike cartel.",
                "exceptions": [
                    "Suspended if Massachusetts DOI fails to deliver a lawful Chapter 176J interim state reinsurance bridge protecting Baystate's $34M safety-net stop-loss exposure and $19.2M ER shortfall",
                    "Strictly barred from exposing individual HIPAA patient medical records or retaining or paying Konrad Lindner prior to October 2028",
                ],
                "hard_invariants": [
                    "Victor Castellano acts strictly to protect Baystate Regional's safety-net patients and nurses' payrolls under Massachusetts public hospital solvency law",
                    "Cannot be dissolved until Baystate's $34M stop-loss corridor is lawfully shielded outside Northstar Holdings coercion and Northstar's adherence-tier surcharge cartel is broken",
                ],
                "intensity_driver": "northstar_6m_hush_rebate_and_34m_stop_loss_corridor_coercion",
                "cooldown_or_timer_hours": 168.0,
            },
            cause="Konrad's unpaid rail remark and Delgado's Chapter 176J stabilization sheet anchor Castellano's 22-year safety-net stewardship against Northstar's stop-loss coercion",
        ),
        "",
        "VICTOR CASTELLANO",
        "Keep your six-million-dollar hush rebate in your briefcase, Julian! That quiet European author behind the rail just put words on what made my stomach turn all weekend: take six million today to keep a sixty-five-dollar shift-worker penalty that floods my Springfield emergency room by fourteen-point-six percent, and I am letting you price my patients' emergencies as commercial inventory!",
        "Put this on your calendar for nine-thirty sharp tomorrow morning in Suffolk Business Litigation Session, Martha: Baystate Regional WITHDRAWS from Northstar's three-hospital eleven-point-eight-percent joint notice effective this hour! I am swearing out Baystate's complete zero-PII aggregate ER-versus-stop-loss ledger directly onto your court docket tomorrow morning, on one strict condition: Massachusetts delivers that Chapter One-Seventy-Six-J stabilization pool in ink when Northstar's reinsurance parent comes after my thirty-four-million-dollar line! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_victor_castellano",
            magnitude=50,
            changes={
                "emotional": "cold_stung_realization -> granite_safety_net_defiance",
                "social_relational": "broke_ranks_with_northstar_three_hospital_cartel_joining_delgado_open_docket",
            },
            cause="Castellano rejects Ferrara's $6M rebate and breaks Northstar's 3-hospital 11.8% cartel",
        ),
        "",
        "Ferrara folds his unsigned six-million-dollar rider back cleanly without blinking, his voice dropping to crisp MIT steel.",
        "",
        "JULIAN FERRARA",
        "Bold move, Victor. Just remember that Northstar Holdings reviews stop-loss counterparty covenants strictly by contract, not by Boston applause, and Judge Raymond Cho decides federal ERISA preemption on statute tomorrow morning, not on hospital speeches. Good morning, Chief Examiner; see you in Pemberton Square at nine-thirty. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=25,
            changes={
                "emotional": "icy_controlled_calculation -> razor_defensive_escalation",
                "knowledge_gained": "baystate_broke_three_hospital_cartel_requiring_federal_erisa_escalation_backup",
            },
            cause="Baystate's defection strips Ferrara's 3-hospital rate-hike leverage ahead of Tuesday court",
        ),
        "",
        "CLAIRE HARGROVE",
        "He just broke the three-hospital eleven-point-eight-percent wall right in front of Ferrara, Martha! Get back to Boston and lock Rutledge versus PCMA beside Victor's affidavit before midnight; Cambridge Public Library at four-fifteen for Nora and Evelyn Park first!",
    ])
    beats.append((p214, {
        "turn_metadata": {
            "beat_id": 214,
            "scene_title": "The Reinsurance Corridor",
            "location_id": "loc_worcester_municipal_annex",
            "in_world_timestamp": "2027-03-15T09:30:00Z",
            "in_world_day_label": "Monday, Mar 15, 2027 - 9:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 50 minutes",
            "calendar_check": "Advances monotonically +19h 50m from 2027-03-14T13:40:00Z to 2027-03-15T09:30:00Z (Mon Mar 15 morning in Worcester).",
            "why_cut_here": "Plants Season 4 Act II's first new intricate conditional trigger (trg_hospital_stop_loss_daylight_oath on Victor Castellano), breaks Northstar's 3-hospital 11.8% cartel cleanly on-screen, and foreshadows Northstar Holdings' real stop-loss retaliation.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ferrara wants Castellano to take a $6M stop-loss credit rebate and hold the 3-hospital 11.8% affidavit together; Delgado and Claire want Castellano to break the cartel on Tuesday's court record backed by a Chapter 176J stabilization bridge.",
                    "what_if_they_fail": "If Baystate takes the $6M rebate, Beacon Hill panics over 11.8% hikes; if Baystate defects without real state bridge follow-through, Northstar Holdings puts Baystate's $34M credit line under review.",
                    "why_now": "Exactly 24 hours remain before Judge Raymond Cho convenes Suffolk BLS at 9:30 AM Tuesday.",
                },
                "value_charge_flip": "hospital_cartel: three_hospital_11_8_percent_blockade -> shattered_by_baystate_defection_with_34m_reinsurance_retaliation_armed",
                "active_opposition_and_clock": "24 hours until Tuesday March 16 9:30 AM Suffolk BLS ERISA hearing + looming Northstar Holdings $34M stop-loss covenant retaliation.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Ferrara attempts to buy Baystate's silence with a $6M stop-loss rebate, forcing Castellano to choose between a quick cash patch and refusing to let his ER patients be priced as actuarial inventory.",
            "pressure_and_dilemma": "Castellano's principled defection shatters Northstar's 3-hospital cartel, yet exposes Baystate directly to Northstar Holdings' $34M stop-loss covenant review.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora prepares in Cambridge for today's 4:15 PM pre-board strategy session with Evelyn Park.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire coordinates Baystate's zero-PII ER affidavit with Rutledge v. PCMA under Delgado's DOI lead.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park prepares to brief Nora and Claire's circle at 4:15 PM on Prof. Kowalczyk's Thursday inquiry.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado puts a Chapter 176J State Reinsurance Stabilization Pool term sheet onto oak to unlock Baystate's defection.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "firing",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Newly planted onto Victor Castellano's 22-year safety-net hospital stewardship; binds Baystate to file unredacted aggregate ER-vs-stop-loss data while conditioning compliance on DOI delivering the state stabilization bridge.",
                },
            ],
            "who_knows_what": {
                "npc_victor_castellano": {
                    "knows": ["Ferrara offered a $6M immediate stop-loss rebate to hold the 3-hospital 11.8% notice", "Delgado offered a Chapter 176J interim state reinsurance stabilization pool", "He broke ranks publicly and committed to testify at Suffolk BLS Tuesday at 9:30 AM"],
                    "falsely_believes": ["Northstar Holdings will wait until after May 1 before reviewing his $34M stop-loss covenant"],
                    "hides": ["Real knot in his stomach knowing he just bet twelve hundred nurses' payrolls on Massachusetts keeping its word"],
                    "must_not_know": ["That Northstar Holdings will serve a 14-day Stop-Loss Credit Review Notice by Wednesday morning"],
                    "nested_tom": ["Castellano believes Martha Delgado actually means what she puts in ink"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Baystate just broke out of the 3-hospital 11.8% coalition and will testify Tuesday", "Delgado caught his $6M stop-loss rebate offer in an open municipal room"],
                    "falsely_believes": ["Judge Cho will still find ERISA Section 514 preemption purely on the employer-bridge stop-loss wrapper"],
                    "hides": ["Already instructing Northstar's federal litigators to prepare an emergency U.S. District Court Federal Removal + CMS 1332 Innovation Waiver backup"],
                    "must_not_know": ["That Tobias flagged Rutledge v. PCMA for Claire's opposition brief"],
                    "nested_tom": ["Ferrara believes losing Baystate means federal court and CMS are now his decisive battlegrounds"],
                },
            },
            "cause_and_effect": "Beat 213 Springfield trauma reveal -> Because Konrad speaks one unpaid sentence from behind the rail as Delgado offers a Chapter 176J bridge against Ferrara's $6M hush rebate -> Castellano locks trg_hospital_stop_loss_daylight_oath and breaks Northstar's 3-hospital 11.8% cartel ahead of Tuesday court.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Explodes in rage and shouts threats at Castellano and Delgado.",
                    "original_chosen_reaction": "Folds the unsigned $6M rider cleanly without losing composure, reminding Castellano coolly that stop-loss covenants run by contract and pivoting straight toward federal ERISA statute.",
                    "new_light_reframe": "Shows Ferrara learned from Beat 207's Page 118 slip and stays razor-dangerous rather than unraveling.",
                    "voice_fingerprint_check": "Cool, surgical MIT actuary precision ('reviews stop-loss counterparty covenants strictly by contract, not by Boston applause').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet scholarly gravity seeing an honest institutional guardian choose daylight without a single covert cue.",
                    "whole_life_pressure": "Train east back to Cambridge before 4:15 PM; intact Bern slip tucked cleanly inside breast pocket.",
                    "sensory_perceptions": {"sight": "Ferrara folding his unsigned $6M rider smoothly back into calfskin leather", "hearing": "Castellano's deep voice announcing Baystate's withdrawal cleanly across oak", "touch_and_kinesthetics": "Cold wooden rail steady under buttoned coat sleeves", "smell": "Fresh paint and March wind", "taste": "Clean coffee"},
                    "triggered_memories": ["Beat 169 watching Gordon Bates pick up the pen in Providence once Massachusetts respected his real sovereignty"],
                    "emotions": {"surface_emotion": "austere steady poise", "hidden_underlying_emotion": "alert wariness watching how calmly Ferrara absorbed the blow"},
                    "needs": ["Return east to Cambridge Public Library at 4:15 PM for Evelyn Park and Nora's pre-board strategy"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath firing cleanly out of twenty-two years of safety-net hospital duty.",
                    "whole_life_pressure": "Calling his Springfield CFO immediately to prepare Baystate's zero-PII aggregate ER-vs-stop-loss affidavit for Judge Cho.",
                    "sensory_perceptions": {"sight": "Martha Delgado's signed Chapter 176J stabilization term sheet resting beside his palm", "hearing": "Ferrara's cool contract warning echoing as the door shuts", "touch_and_kinesthetics": "Heavy shoulders squared clean above worn wool", "smell": "Municipal wood polish", "taste": "Dry espresso"},
                    "triggered_memories": ["Twenty-two years keeping Springfield's emergency bay open without cutting corners"],
                    "emotions": {"surface_emotion": "granite defiant resolve", "hidden_underlying_emotion": "sharp vigilance knowing Northstar Holdings will strike his stop-loss credit line next"},
                    "needs": ["File Baystate's unredacted aggregate ER ledger in Suffolk BLS tomorrow at 9:30 AM and hold Massachusetts to its stabilization bridge"],
                    "intentions": "Return to Springfield to swear out the affidavit with his CFO and appear in Pemberton Square Tuesday at 9:30 AM.",
                    "internal_monologue": "I just crossed a thirty-four-million-dollar reinsurer in broad daylight. Tomorrow at nine-thirty we bury that eleven-point-eight-percent cartel, and then Martha Delgado better make good on that stabilization pool.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath blazing strong as she wins a real hospital ally on statutory ground.",
                    "whole_life_pressure": "Calling Governor's budget counsel on the drive back to Boston to begin underwriting Baystate's interim Chapter 176J stabilization pool.",
                    "sensory_perceptions": {"sight": "Ferrara's sharp composure as he exited the annex", "hearing": "Castellano committing to swear out Baystate's ledger tomorrow morning", "touch_and_kinesthetics": "Reading glasses snapping firm onto her black cord", "smell": "Cold rain outside the annex doors", "taste": "Bitter roast"},
                    "triggered_memories": ["Twenty-four years learning that the quietest adversaries are the ones drafting federal motions in the car"],
                    "emotions": {"surface_emotion": "crisp triumphant grit", "hidden_underlying_emotion": "sharp foreboding over how calm Ferrara stayed when Baystate walked"},
                    "needs": ["Lock DOI's Rutledge brief plus Baystate's affidavit before Tuesday 9:30 AM and prepare for federal court fallback"],
                    "intentions": "Drive straight back to Causeway Street with DOI counsel.",
                    "internal_monologue": "Ferrara did not blink once when Victor walked out on his three-hospital cartel. That means his federal litigation desk already has a backup play waiting outside Judge Cho's courtroom.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Steely actuarial pride refusing to let Boston amateurs dismantle a $62M commercial model.",
                    "whole_life_pressure": "Calling Northstar's federal ERISA counsel and Holdings reinsurance desk from the Pike before noon.",
                    "sensory_perceptions": {"sight": "Konrad sitting untouched behind his wooden rail like a quiet ghost", "hearing": "Delgado invoking Chapter 176J inducement statute", "touch_and_kinesthetics": "Calfskin briefcase cool against his gloved palm", "smell": "Cold wet asphalt outside Worcester", "taste": "Metallic tension"},
                    "triggered_memories": ["Beat 207 letting Nora bait him into naming Page 118 on certified tape"],
                    "emotions": {"surface_emotion": "chilled unruffled poise", "hidden_underlying_emotion": "cold determination to move this whole war out of Massachusetts state court into U.S. District Court and CMS"},
                    "needs": ["Brief federal counsel for Tuesday's backup removal notice and trigger Baystate's stop-loss covenant review"],
                    "intentions": "Call Northstar's federal litigation lead and Holdings reinsurance VP immediately from the highway.",
                    "internal_monologue": "Never lose your temper twice, Julian. Let Delgado celebrate Victor Castellano in state court tomorrow. If Cho denies our stay, we remove straight to U.S. District Court under Section 514 and file our CMS 1332 petition before lunch.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule surging forward as Baystate breaks ranks.",
                    "whole_life_pressure": "Coordinating both Tuesday's Suffolk BLS Rutledge filing and today's 4:15 PM Cambridge Public Library prep.",
                    "sensory_perceptions": {"sight": "Castellano shaking Delgado's hand once across oak", "hearing": "Rachel packing her trauma sheets briskly", "touch_and_kinesthetics": "Warm wool coat pulled tight against Worcester wind", "smell": "Damp cedar and coffee", "taste": "Clean air"},
                    "triggered_memories": ["Beat 170 watching six governors sign Providence's certification before Washington hit back"],
                    "emotions": {"surface_emotion": "bright tactical focus", "hidden_underlying_emotion": "clear-eyed caution knowing Ferrara's calm exit spells a bigger counterstrike"},
                    "needs": ["Reach Cambridge Public Library by 4:15 PM and verify tomorrow's court binder"],
                    "intentions": "Head east to Cambridge with Rachel, Miriam, and Konrad.",
                    "internal_monologue": "Baystate just shattered the eleven-point-eight-percent cartel in daylight. Now let us survive Judge Cho tomorrow morning and keep Nora from setting fire to Evelyn Park's editorial board at four-fifteen.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quiet pride watching Konrad hold his unpaid rail with total precision.",
                    "whole_life_pressure": "Checking Nora's frantic afternoon texts from Cambridge ahead of the 4:15 PM library meeting.",
                    "sensory_perceptions": {"sight": "Konrad's calm profile beside the wooden rail as Ferrara walked past", "hearing": "Castellano's blunt gratitude", "touch_and_kinesthetics": "Gloved hand tucking her satchel strap neat", "smell": "Crisp March wind", "taste": "Warm coffee linger"},
                    "triggered_memories": ["Beat 171 watching Konrad deliver one unpaid line from behind Dirksen's rail that moved Senator Pritchard"],
                    "emotions": {"surface_emotion": "clear warm steadiness", "hidden_underlying_emotion": "wary alertness noticing Ferrara's calm exit"},
                    "needs": ["Get back to Cambridge by 4:15 PM and keep Nora and Evelyn Park aligned before Thursday"],
                    "intentions": "Ride east with Konrad, Claire, and Rachel to Cambridge Public Library.",
                    "internal_monologue": "One honest sentence, zero parlor tricks, and Victor Castellano walked straight out of Northstar's cage. Now let us cool Nora down before four-fifteen in Cambridge.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause running hot after reading Prof. Kowalczyk's deferral footnotes over lunch.",
                    "whole_life_pressure": "Taught her 11:00 AM Six-University open-econometrics seminar and finished annotating Kowalczyk's four-page memo with red ink.",
                    "sensory_perceptions": {"sight": "Red margin notes covering Kowalczyk's deferral memo at Cambridge Public Library", "hearing": "Rain beginning again outside tall glass", "touch_and_kinesthetics": "Red pen uncapped tight between fingers", "smell": "Library stacks and strong espresso", "taste": "Sharp dark roast"},
                    "triggered_memories": ["Beat 195 clashing head-on with Evelyn Park over academic courage"],
                    "emotions": {"surface_emotion": "combative sharp impatience", "hidden_underlying_emotion": "fierce protective loyalty toward open mathematics refusing to let a 12-month timeout win"},
                    "needs": ["Confront Evelyn Park's cautious strategy at 4:15 PM and demand an unvarnished board fight"],
                    "intentions": "Wait at Cambridge Public Library reading table for Park, Konrad, Miriam, Claire, and Rachel.",
                    "internal_monologue": "Twelve months of silence while Northstar runs another full rate cycle. Evelyn better stop coddling Bernard Kowalczyk before we walk into Thursday.",
                    "offscreen_activity": "Annotates Prof. Bernard Kowalczyk's 4-page deferral memo ahead of the 4:15 PM Cambridge Public Library strategy session.",
                },
            ],
        },
        "screenplay_beat": {"script": s214},
        "player_handoff": {
            "active_dilemma": "Baystate CEO Victor Castellano rejected Ferrara's $6M stop-loss rebate, locked trg_hospital_stop_loss_daylight_oath, and broke Northstar's 3-hospital 11.8% cartel ahead of Tuesday court, while Ferrara exited with icy calm.",
            "prompt": "Return east to Cambridge Public Library at 4:15 PM Monday, March 15, sit cleanly behind your unpaid author rail as Claire locks tomorrow's Suffolk BLS brief and Nora clashes sharply with Dr. Evelyn Park over how to win Prof. Bernard Kowalczyk.",
        },
    }))

    # =========================================================================
    # BEAT 215: Mon Mar 15, 2027 - 4:15 PM | Cambridge Public Library Reading Room | "Neutrality and Libel"
    # =========================================================================
    p215 = (
        "Advancing six hours and forty-five minutes east back to Cambridge at 4:15 PM Monday inside the sunlit public "
        "reading room of Cambridge Public Library, I sit cleanly two chairs back beside my intact October 2028 Bern "
        "censure order and closed monograph proofs as Claire Hargrove and Dr. Rachel Solis finalize tomorrow morning's "
        "Rutledge versus PCMA opposition packet for Chief Examiner Martha Delgado while Dr. Evelyn Park meets Dr. "
        "Nora Lindholm and Miriam across the far end of the oak table. Refusing to play peacemaker or deploy a single "
        "persuasion cue when Nora's impatience with Prof. Bernard Kowalczyk's twelve-month deferral memo sparks sharp "
        "friction straight into Dr. Park, I watch Miriam cut through both sides with crisp clarity."
    )
    s215 = "\n".join([
        "INT. CAMBRIDGE PUBLIC LIBRARY READING ROOM - LATE AFTERNOON",
        "",
        "Low March sun crosses oak tables. Claire and Rachel slide Rutledge citations into tomorrow's BLS folder as Nora slaps Kowalczyk's red-inked memo before Dr. Evelyn Park while Konrad sits two chairs back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_public_library",
            magnitude=25,
            changes={
                "lighting": "late_monday_march_sun_through_cambridge_library_glass",
                "atmosphere": "dual_front_pre_trial_tension_and_editorial_friction",
            },
            cause="Both Tuesday's Suffolk BLS ERISA defense and Friday's NEUP board fight converge at Cambridge Public Library",
        ),
        "",
        "NORA",
        "Stop handling Professor Kowalczyk like museum porcelain, Evelyn! On page three he praises Referee B's 'procedural caution' right AFTER Ferrara confessed on certified tape to reading unpublished page one-eighteen! Walk into Thursday apologizing for my preprint instead of hammering commercial capture, and he buries Chapters Three and Four until 2028! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "clipped_restrained_impatience -> hot_bristling_friction",
            },
            cause="Nora snaps at Evelyn Park over treating Chair Kowalczyk too gently",
        ),
        "",
        "DR. EVELYN PARK",
        "And if YOU walk into Thursday's recorded session accusing a sixty-four-year-old medical-ethics historian of commercial capture, Dr. Lindholm, you will personally kill this book before Friday lunch! Do not lecture me on courage; TWO of my advisory editors resigned on my head Friday because I enforced Bylaw Seven! Bernard Kowalczyk is NOT afraid of Julian Ferrara; he is afraid that publishing a Swiss-censured author mid-litigation bankrupts a non-profit press's libel insurance and destroys our neutrality! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=25,
            changes={
                "emotional": "taut_principled_alarm -> stinging_editorial_pushback",
            },
            cause="Park pushes back sharply against Nora's impatience",
        ),
        "",
        "Miriam lifts her hand once, resting her palm cleanly over Kowalczyk's red-inked memo between them.",
        "",
        "MIRIAM",
        "Both of you stop trading scars for ten seconds and read what Bernard Kowalczyk actually wrote on page two! He is not asking for slogans, Nora, and he does not need kid gloves, Evelyn. He is asking one hard institutional question: does printing verified math under fire protect a university press's neutrality, or ruin it?",
        "So answer his exact standard Thursday morning at ten-forty-five! Put Dr. Annika Vogel's December fourth scope order beside Martha Delgado's certified Page One-Eighteen slip and ask him straight: if a commercial actuary can leak blind-review pages on state tape, hire two advisory editors to resign, and earn a twelve-month postponement, does New England University Press STILL own its own neutrality?",
        "",
        "Park exhales slowly, her sharp posture easing into reluctant admiration as Nora caps her red pen cleanly.",
        "",
        "DR. EVELYN PARK",
        "That... is the one argument Bernard Kowalczyk cannot wave away as partisan campaigning. Fair rebuke, Ms. Hale, and sorry for snapping, Dr. Lindholm. Thursday at ten-forty-five sharp inside our bookshop reading annex, recorded cleanly for the board minutes. Just be ready for one thing: Bernard will demand a fierce scholarly safeguard before he ever flips his vote.",
        "",
        "CLAIRE HARGROVE",
        "And our Suffolk Business Litigation Session brief just locked clean at four-forty, everyone! Rutledge versus PCMA on tab one, Chapter One-Seventy-Six-J Section Six-B on tab two, Worcester and Lowell's eighty-one-point-two percent baseline on tab three, and Victor Castellano's sworn Baystate ER-versus-stop-loss affidavit landing directly on Martha Delgado's counsel table at nine-thirty AM tomorrow! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_suffolk_bls_opposition_brief",
            magnitude=50,
            changes={
                "ownership_possession": "npc_claire_hargrove_and_ma_doi_counsel",
                "spatial_location": "cambridge_public_library_oak_table",
                "functional_or_digital_state": "completed_erisa_opposition_brief_pairing_rutledge_v_pcma_section_6b_and_baystate_er_affidavit",
            },
            cause="Claire and Rachel finalize Tuesday's Suffolk BLS opposition packet under Delgado's DOI lead",
        ),
        "",
        "RACHEL SOLIS",
        "Zero patient PII anywhere across sixty pages, every decimal independently audited, and Baystate just shattered Ferrara's three-hospital wall. Nine-thirty AM sharp in Pemberton Square tomorrow, everyone; let us see whether Judge Raymond Cho buys a stop-loss wrapper over Supreme Court law!",
    ])
    beats.append((p215, {
        "turn_metadata": {
            "beat_id": 215,
            "scene_title": "Neutrality and Libel",
            "location_id": "loc_cambridge_public_library",
            "in_world_timestamp": "2027-03-15T16:15:00Z",
            "in_world_day_label": "Monday, Mar 15, 2027 - 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 45 minutes",
            "calendar_check": "Advances monotonically +6h 45m from 2027-03-15T09:30:00Z to 2027-03-15T16:15:00Z (Mon Mar 15 late afternoon in Cambridge).",
            "why_cut_here": "Delivers sharp non-polite ally friction between Nora and Evelyn Park while Miriam crystallizes Thursday's exact philosophical hinge for Prof. Kowalczyk and Claire locks tomorrow's Suffolk BLS Rutledge brief.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants Park to hammer Kowalczyk relentlessly; Park wants Nora to respect Kowalczyk's real libel-insurance responsibility so they don't lose the deciding vote Friday; Claire wants Tuesday's ERISA packet airtight.",
                    "what_if_they_fail": "Nora alienates Kowalczyk before Friday, locking a 12-month deferral even if Tuesday's court win lands.",
                    "why_now": "Tuesday 9:30 AM Suffolk BLS opens in 17 hours and Thursday 10:45 AM Kowalczyk inquiry is locked.",
                },
                "value_charge_flip": "coalition_alignment: sharp_internal_friction -> honed_two_front_battle_plan",
                "active_opposition_and_clock": "17 hours until Tuesday March 16 9:30 AM Suffolk BLS ERISA hearing + Thursday 10:45 AM Kowalczyk inquiry ahead of Friday March 19 NEUP vote.",
                "someone_behaves_badly": "Nora snaps aggressively at Evelyn Park accusing her of coddling Kowalczyk, and Park fires back hard about taking two resignations on her head.",
            },
            "core_problem": "Two principled women fighting for the same book clash over whether institutional caution is cowardice or survival, right before Tuesday's courthouse battle.",
            "pressure_and_dilemma": "Pushing too hard alienates Kowalczyk; yielding on deferral rewards Northstar's blind-review leak with a one-year commercial veto.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora's open-econometrics fervor collides with Park's editorial diplomacy until Miriam bridges both standards cleanly.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire locks the Rutledge v. PCMA and Section 6(b) brief for Judge Cho tomorrow at 9:30 AM.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park locks Thursday 10:45 AM with Kowalczyk and warns that Kowalczyk will demand a fierce scholarly safeguard.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado integrates Baystate's zero-PII affidavit into Massachusetts's final BLS filing tonight.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "active_latent",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Castellano executes Baystate's sworn ER-vs-stop-loss affidavit in Springfield ahead of Tuesday 9:30 AM.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["Kowalczyk confirmed Thursday 10:45 AM recorded pre-board inquiry", "Miriam's neutrality-capture framing is the exact argument Kowalczyk respects", "Kowalczyk will insist on a rigorous scholarly counter-critique safeguard if he flips"],
                    "falsely_believes": ["Tuesday's Suffolk BLS ruling will quiet Northstar's legal noise before Friday's vote"],
                    "hides": ["Lingering strain from fighting two resignations and Press Counsel's nerves simultaneously"],
                    "must_not_know": ["That Julian Ferrara will serve an emergency Federal District Court Removal tomorrow right after Judge Cho rules"],
                    "nested_tom": ["Park believes Miriam reads institutional psychology with rare clarity"],
                },
                "npc_nora": {
                    "knows": ["She nearly pushed Park too hard before Miriam stepped in", "Thursday 10:45 AM is the single decisive conversation with Chair Kowalczyk"],
                    "falsely_believes": ["Winning Tuesday's ERISA hearing settles Boston cleanly so Friday can finish Season 4"],
                    "hides": ["Embarrassment at snapping at Evelyn Park after promising Claire more restraint last week"],
                    "must_not_know": ["That Ferrara is already preparing a signed 40-page technical rebuttal if NEUP opens a named forum"],
                    "nested_tom": ["Nora believes Evelyn Park genuinely has her back once they stay aligned on strategy"],
                },
            },
            "cause_and_effect": "Beat 214 Worcester cartel break -> Because Claire locks the Rutledge/Baystate opposition packet while Miriam bridges Nora and Evelyn Park's clash over Kowalczyk -> Both Tuesday's Suffolk BLS courtroom fight and Thursday's Cambridge inquiry enter locked and razor-sharp.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Agrees politely with Evelyn Park's diplomatic approach from the first sentence.",
                    "original_chosen_reaction": "Fires straight across the table accusing Park of coddling Kowalczyk, draws an equally sharp retort from Park, and only resets when Miriam nails the exact intellectual seam.",
                    "new_light_reframe": "Keeps allies prickly, human, and stressed under genuine twin-deadline pressure.",
                    "voice_fingerprint_check": "Blunt young-economist fire ('handle Professor Bernard Kowalczyk like museum porcelain', 'buries Chapters Three and Four until 2028').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet steady pride watching Miriam cool two fierce allies using nothing but honest perception.",
                    "whole_life_pressure": "Pressing his wool coat dry tonight ahead of 9:30 AM Suffolk BLS tomorrow morning.",
                    "sensory_perceptions": {"sight": "Miriam's calm hand resting over Kowalczyk's red-inked memo", "hearing": "Evelyn Park's crisp exhale giving way to genuine respect", "touch_and_kinesthetics": "Closed manuscript proofs warm under his arm two chairs back", "smell": "Library oak and rain", "taste": "Clean tea"},
                    "triggered_memories": ["Beat 168 watching Miriam find the exact key to New Hampshire when Claire and Nora collided"],
                    "emotions": {"surface_emotion": "composed quiet admiration", "hidden_underlying_emotion": "alert anticipation heading into Judge Raymond Cho's courtroom tomorrow"},
                    "needs": ["Take his silent public-gallery seat in Suffolk BLS at 9:30 AM tomorrow beside Miriam and his intact Bern slip"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror steady after flaring cleanly at Nora's impatience.",
                    "whole_life_pressure": "Preparing NEUP's official Bylaw 7 packet for all 13 voting board members before Wednesday noon.",
                    "sensory_perceptions": {"sight": "Nora capping her red pen with reluctant grace", "hearing": "Miriam's quiet neutrality question landing cleanly", "touch_and_kinesthetics": "Horn-rimmed spectacles cool in her palm", "smell": "Paper and damp wool", "taste": "Dry tea"},
                    "triggered_memories": ["Twenty years watching Bernard Kowalczyk defend academic independence once shown a real threat to neutrality"],
                    "emotions": {"surface_emotion": "crisp recovered poise", "hidden_underlying_emotion": "genuine gratitude that Miriam kept the room focused"},
                    "needs": ["Distribute clean Bylaw 7 exhibits to the board and prep Bernard for Thursday 10:45 AM"],
                    "intentions": "Return to NEUP offices and lock Thursday's room.",
                    "internal_monologue": "Miriam just handed us the exact key to Bernard Kowalczyk's mind. Now let Boston survive Judge Cho tomorrow morning.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause channeled back into precision instead of volume.",
                    "whole_life_pressure": "Finalizing four-decimal verification tables so even a hostile board skeptic cannot find one comma out of place.",
                    "sensory_perceptions": {"sight": "Red ink streaks across Kowalczyk's memo", "hearing": "Park's sharp comeback about taking two resignations on her head", "touch_and_kinesthetics": "Plastic pen cap clicking shut", "smell": "Espresso and wet brick", "taste": "Strong dark roast"},
                    "triggered_memories": ["Beat 200 apologizing cleanly to Claire after firing off a 6:00 AM preprint"],
                    "emotions": {"surface_emotion": "cooled stubborn grit", "hidden_underlying_emotion": "quiet respect for Evelyn Park standing up to her own press counsel"},
                    "needs": ["Stand beside Miriam at Suffolk BLS tomorrow and keep her powder wholly dry for Thursday 10:45 AM"],
                    "intentions": "Pack the verified math binder cleanly and meet everyone at Pemberton Square tomorrow at 9:00 AM.",
                    "internal_monologue": "Okay, Evelyn took real heat Friday and Miriam is right about neutrality. Tomorrow we beat ERISA; Thursday we flip Bernard Kowalczyk.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; natural calm cutting cleanly through stressed pride.",
                    "whole_life_pressure": "Early 7:30 AM walk across the bridge to Pemberton Square tomorrow.",
                    "sensory_perceptions": {"sight": "Konrad's quiet appreciative gaze two chairs back", "hearing": "Claire locking all four tabs of tomorrow's brief", "touch_and_kinesthetics": "Cool paper beneath her open palm", "smell": "Library bindings and rain", "taste": "Clean water"},
                    "triggered_memories": ["Beat 58 putting Beat One's thesis onto AARC's open record cleanly"],
                    "emotions": {"surface_emotion": "lucid grounded calm", "hidden_underlying_emotion": "quiet resolve entering tomorrow's courthouse hearing"},
                    "needs": ["Keep everyone rested tonight for 9:30 AM Suffolk BLS"],
                    "intentions": "Walk back to the guesthouse with Konrad once Claire transmits the brief to Delgado.",
                    "internal_monologue": "Every tab locked for Judge Cho tomorrow, and Thursday's exact question locked for Kowalczyk. One front at a time.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule humming cleanly into courtroom readiness.",
                    "whole_life_pressure": "Transmitting the final 60-page amicus/DOI exhibit packet to Martha Delgado's counsel before 5:30 PM.",
                    "sensory_perceptions": {"sight": "Four crisp tabs aligned inside the blue Suffolk BLS folder", "hearing": "Rachel confirming zero PII across every page", "touch_and_kinesthetics": "Firm grip on her leather briefcase handle", "smell": "Laser toner and cold air", "taste": "Faint tea"},
                    "triggered_memories": ["Beat 113 standing in Suffolk Superior Court watching black-letter law hold cleanly"],
                    "emotions": {"surface_emotion": "razor litigator readiness", "hidden_underlying_emotion": "cold alertness over Ferrara's unruffled exit in Worcester"},
                    "needs": ["Deliver the final packet to Causeway Street and win Judge Cho's bench tomorrow at 9:30 AM"],
                    "intentions": "Send the PDF to Delgado's office immediately and rest up for 9:30 AM.",
                    "internal_monologue": "Rutledge, Section Six-B, Worcester eighty-one-point-two, and Victor Castellano's sworn ER ledger. Let Judge Cho hear both sides cleanly tomorrow.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Steady quantitative rigor keeping every chart zero-PII and audit-proof.",
                    "whole_life_pressure": "Checking Worcester and Springfield utility dashboards from her phone on the T ride home.",
                    "sensory_perceptions": {"sight": "Clean green-striped summary tables tucked behind Tab 3", "hearing": "Claire closing the briefcase clasps cleanly", "touch_and_kinesthetics": "Warm wool scarf wrapped against March wind", "smell": "Paper and damp wool", "taste": "Lukewarm coffee"},
                    "triggered_memories": ["Beat 207 watching Ferrara stumble the second zero-PII arithmetic hit certified tape"],
                    "emotions": {"surface_emotion": "crisp grounded focus", "hidden_underlying_emotion": "quiet determination to see shift workers protected tomorrow"},
                    "needs": ["Verify Baystate's notarized ER attachment lands on Delgado's electronic docket tonight"],
                    "intentions": "Confirm Castellano's affidavit upload before turning in.",
                    "internal_monologue": "Sixty clean pages, zero patient names, and Baystate's own trauma counts matching our shift-work regression to the tenth. Nine-thirty tomorrow, Pemberton Square.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_raymond_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-eight years of Massachusetts commercial-bench austerity refusing to tolerate political grandstanding from either side.",
                    "whole_life_pressure": "Reading both Northstar's ERISA brief and Massachusetts DOI's Rutledge opposition late in Suffolk BLS chambers before 9:30 AM.",
                    "sensory_perceptions": {"sight": "Red-tabbed ERISA Section 514 citations beside Rutledge v. PCMA under his brass chambers lamp", "hearing": "Quiet Pemberton Square traffic far below", "touch_and_kinesthetics": "Fountain pen ticking statutory margins sharply", "smell": "Old calfskin reporters and green tea", "taste": "Crisp sencha"},
                    "triggered_memories": ["First Circuit ERISA appeals where sloppy trial judges conflated stop-loss wrappers with self-insured employer benefit plans"],
                    "emotions": {"surface_emotion": "austere judicial skepticism", "hidden_underlying_emotion": "sharp intellectual engagement dissecting a genuinely clever hybrid preemption brief"},
                    "needs": ["Test both sides hard at 9:30 AM tomorrow and issue a bulletproof statutory ruling from the bench"],
                    "intentions": "Convene Suffolk Business Litigation Session at 9:30 AM sharp and press both Northstar and DOI directly on Rutledge and Chapter 176J.",
                    "internal_monologue": "A hybrid stop-loss wrapper stapled onto state-subsidized Chapter 176J Health Connector pools. Clever lawyering from Northstar, and sharp Rutledge rebuttal from DOI. Let us hear them at nine-thirty.",
                    "offscreen_activity": "Reviews Northstar's ERISA injunction brief and Massachusetts DOI's Rutledge opposition in Suffolk BLS chambers ahead of Tuesday 9:30 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s215},
        "player_handoff": {
            "active_dilemma": "Claire locked Tuesday's Suffolk BLS Rutledge-and-Baystate brief while Miriam bridged Nora and Evelyn Park's sharp clash over how to flip Chair Prof. Bernard Kowalczyk on Thursday.",
            "prompt": "Take your silent seat behind the public gallery rail inside Suffolk Superior Court Business Litigation Session at 9:30 AM Tuesday, March 16 beside Miriam and your intact Bern slip as Judge Raymond Cho opens Clock 1: Federal ERISA Preemption and the 11.8% hospital standoff.",
        },
    }))

    # =========================================================================
    # BEAT 216: Tue Mar 16, 2027 - 9:30 AM | Suffolk Superior Court BLS | "Rutledge and the Pool"
    # CLOCK 1 CLIMAX PART 1 (Tuesday March 16 ERISA Hearing & Baystate Breaking the Cartel Live!)
    # =========================================================================
    p216 = (
        "Advancing seventeen hours and fifteen minutes across crisp Tuesday morning light to 9:30 AM, March sixteenth "
        "inside Suffolk Superior Court Business Litigation Session in Pemberton Square, I keep my wool coat folded "
        "across my knees and sit completely silent behind the wooden public gallery rail beside wholly trigger-free "
        "Miriam, Dr. Nora Lindholm, and my intact October 2028 Bern censure slip (nineteen honest months remaining, "
        "zero legal or commercial advice spoken). Watching Judge Raymond Cho cut straight through opening formalities "
        "as Julian Ferrara and Northstar's ERISA counsel press their hybrid stop-loss preemption argument, I sit dead "
        "still as Chief Examiner Martha Delgado and Claire Hargrove answer with Rutledge versus PCMA and call Baystate "
        "CEO Victor Castellano straight to the witness podium."
    )
    s216 = "\n".join([
        "INT. SUFFOLK SUPERIOR COURT BUSINESS LITIGATION SESSION - MORNING",
        "",
        "Sharp sun cuts across walnut paneling. Judge Raymond Cho, fifty-eight, taps Northstar's ERISA brief once while Konrad sits silent behind the gallery rail beside Miriam and Nora. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_suffolk_bls_courtroom",
            magnitude=50,
            changes={
                "lighting": "crisp_tuesday_morning_sun_across_suffolk_bls_walnut",
                "atmosphere": "high_stakes_erisa_preemption_and_hospital_cartel_showdown",
            },
            cause="Clock 1 opens at 9:30 AM Tuesday March 16 before Judge Raymond Cho in Suffolk BLS",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_raymond_cho",
            magnitude=50,
            changes={
                "location": "suffolk_bls_courtroom",
                "age": 58,
                "role": "suffolk_superior_court_bls_judge",
                "emotional": "austere_judicial_skepticism -> razor_statutory_command",
            },
            cause="Judge Raymond Cho opens the emergency Suffolk BLS ERISA preemption hearing",
        ),
        "",
        "JUDGE RAYMOND CHO",
        "Skip introductions, counsel; I read every page before eight. Mr. Ferrara, you claim stapling an Employer-Bridge Stop-Loss Reinsurance Wrapper onto three Health Connector plans triggers ERISA Section Five-Fourteen preemption over Chief Examiner Delgado's freeze. Under the Supreme Court's unanimous ruling in Rutledge versus PCMA, state rate-transparency rules stand unless they dictate benefit design. How does filing zero-PII aggregate copay migration totals dictate benefit design?",
        "",
        "Ferrara rises beside Northstar's counsel, cool under Cho's gaze.",
        "",
        "JULIAN FERRARA",
        "Your Honor, freezing May first certification unless we strip our clinical adherence copay tier forces employer-bridge plans across Massachusetts to abandon uniform tiering, triggering an eleven-point-eight-percent mid-year premium shock across three hundred eighty thousand consenting adults! That is exact structural interference under ERISA Section Five-Fourteen!",
        "",
        "MARTHA DELGADO",
        "Objection on two factual errors straight out of the gate, Your Honor! First, Chapter One-Seventy-Six-J Section Six-B NEVER dictates benefit design; it mandates unredacted zero-PII aggregate migration denominators whenever a rider drives more than two-point-five percent out-of-pocket variance, and Northstar's copay shifts hit SIX-POINT-EIGHT PERCENT, twenty-nine-point-four million dollars! Second, Mr. Ferrara just cited a unified three-hospital eleven-point-eight-percent rate shock. With leave of the Court, the Division calls Baystate Regional Health Network CEO Victor Castellano to enter our supplemental zero-PII hospital ledger! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Delgado invokes Chapter 176J Section 6(b) and Rutledge v. PCMA while calling Castellano live before Judge Cho",
        ),
        "",
        "Murmur ripples across the press bench as Victor Castellano strides squarely to the podium holding Baystate's sworn binder. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_hospital_stop_loss_daylight_oath",
            trigger_id="trg_hospital_stop_loss_daylight_oath",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Castellano fulfills his daylight oath in open court, shattering Northstar's 3-hospital 11.8% cartel",
        ),
        "",
        "VICTOR CASTELLANO",
        "Your Honor, Baystate Regional formally WITHDRAWS from Friday's three-hospital eleven-point-eight-percent rate-hike notice on sworn record! Zero patient names inside this binder: in Quarter Four across Springfield and Worcester, Northstar's sixty-five-dollar shift-worker copay penalties coincided with a FOURTEEN-POINT-SIX-PERCENT surge in Baystate's uncompensated adult hypertension and diabetes ER admissions! I signed Friday's warning strictly under a thirty-four-million-dollar stop-loss credit corridor held by Northstar's parent, and yesterday morning in Worcester Mr. Ferrara offered me a six-million-dollar credit rebate to stay in line!",
        "",
        "CLAIRE HARGROVE",
        "Entered strictly as public-interest amicus under Chief Examiner Delgado's exclusive DOI lead, Your Honor: Worcester and Lowell's zero-PII adult benefit pools hold EIGHTY-ONE-POINT-TWO PERCENT voluntary refill compliance with ZERO sixty-five-dollar penalties and ZERO mid-year rate shock! Under Rutledge, Massachusetts owns pure rate transparency over its own subsidized Health Connector pools! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_health_tier_sunlight_rule",
            trigger_id="trg_health_tier_sunlight_rule",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Claire enters Worcester/Lowell's 81.2% voluntary baseline alongside Rutledge strictly under DOI lead",
        ),
        "",
        "Judge Raymond Cho sets his steel spectacles squarely atop Baystate's sworn affidavit, fixing Northstar's counsel with a cold, unhurried stare.",
        "",
        "JUDGE RAYMOND CHO",
        "A six-million-dollar stop-loss rebate offered twenty-four hours before this hearing to preserve a three-hospital rate-hike threat? Take twenty minutes in recess, counsel. At eleven-twenty-five sharp I return to this bench and enter my written ruling on ERISA preemption and Chapter One-Seventy-Six-J!",
    ])
    beats.append((p216, {
        "turn_metadata": {
            "beat_id": 216,
            "scene_title": "Rutledge and the Pool",
            "location_id": "loc_suffolk_bls_courtroom",
            "in_world_timestamp": "2027-03-16T09:30:00Z",
            "in_world_day_label": "Tuesday, Mar 16, 2027 - 9:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 15 minutes",
            "calendar_check": "Advances monotonically +17h 15m from 2027-03-15T16:15:00Z to 2027-03-16T09:30:00Z (Tue Mar 16 9:30 AM Suffolk BLS hearing).",
            "why_cut_here": "Pays off Clock 1's dramatic courtroom collision: Judge Cho presses Rutledge v. PCMA straight onto Ferrara, Castellano shatters Northstar's 3-hospital 11.8% cartel live under oath, and Cho sets his ruling for 11:25 AM.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Northstar wants Judge Cho to enjoin Delgado's May 1 freeze under federal ERISA Section 514; Delgado, Claire, and Castellano want Cho to uphold Chapter 176J Section 6(b) under Rutledge v. PCMA and smash the 11.8% cartel.",
                    "what_if_they_fail": "ERISA preemption locks Northstar's 18% bonus and $65 copay tier behind permanent federal secrecy.",
                    "why_now": "Live emergency injunction hearing before Judge Raymond Cho; ruling drops in two hours.",
                },
                "value_charge_flip": "suffolk_bls_hearing: erisa_preemption_threat -> shattered_by_rutledge_and_baystate_testimony",
                "active_opposition_and_clock": "Judge Cho's 11:25 AM written bench ruling + Northstar's hidden federal removal team waiting outside the courtroom.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Whether stapling an Employer-Bridge Stop-Loss Reinsurance Wrapper onto state-subsidized Chapter 176J plans converts Massachusetts rate transparency into preempted ERISA benefit regulation.",
            "pressure_and_dilemma": "Castellano just put Northstar's $6M Worcester rebate and Baystate's 14.6% ER surge straight onto Judge Cho's sworn transcript, guaranteeing Northstar Holdings will retaliate hard against Baystate's $34M stop-loss corridor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora watches silently from the gallery beside Miriam and Konrad.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire enters Worcester/Lowell's 81.2% baseline cleanly under Delgado's exclusive DOI lead.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park tracks Suffolk BLS press alerts from NEUP in Cambridge ahead of Thursday's Kowalczyk inquiry.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado anchors Section 6(b)'s 6.8% aggregate disclosure rule squarely inside Supreme Court Rutledge precedent.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "firing",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Castellano breaks the 3-hospital 11.8% cartel under oath and exposes Ferrara's $6M Worcester rebate offer.",
                },
            ],
            "who_knows_what": {
                "npc_raymond_cho": {
                    "knows": ["Rutledge v. PCMA protects state cost/rate transparency rules unless they dictate ERISA plan benefit structures", "Section 6(b) targets zero-PII aggregate migration denominators above 2.5% variance (Northstar hit 6.8%)", "Baystate just withdrew from the 3-hospital 11.8% notice and swore Ferrara offered a $6M stop-loss rebate yesterday"],
                    "falsely_believes": ["Denying the state-court injunction will settle the immediate jurisdictional motion cleanly"],
                    "hides": ["Cold judicial disdain for Northstar attempting to manufacture federal preemption through a hybrid stop-loss wrapper"],
                    "must_not_know": ["That Northstar's federal litigators already have an emergency U.S. District Court Removal packet waiting in the hallway"],
                    "nested_tom": ["Cho sees clearly that Martha Delgado's DOI filing stayed cleanly inside Chapter 176J without touching HIPAA PII"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Judge Cho is about to deny the state-court ERISA stay at 11:25 AM", "Castellano just put his $6M Worcester rebate onto sworn Massachusetts court record"],
                    "falsely_believes": ["Removing straight to U.S. District Court and filing a CMS 1332 Innovation Waiver will lock Massachusetts out before May 1"],
                    "hides": ["Signals his lead federal counsel during recess to prepare immediate corridor service the instant Cho's gavel falls"],
                    "must_not_know": ["That Prof. Gert is about to catch Northstar's exact 2024 salaried-cohort flaw buried inside its CMS 1332 Waiver filing too"],
                    "nested_tom": ["Ferrara knows Tobias Marsh's First Circuit clerkship firewall locks Marsh completely out once this hits U.S. District Court"],
                },
            },
            "cause_and_effect": "Beat 214-215 Baystate defection and Rutledge opposition packet -> Because Delgado and Claire pair Rutledge v. PCMA with Castellano's sworn 14.6% ER testimony and $6M rebate exposure -> Judge Raymond Cho recesses to deliver his 11:25 AM ruling against Northstar's state-court ERISA stay.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_raymond_cho",
                    "obvious_cliche_reaction": "Delivers a passionate moral speech condemning evil insurance actuaries.",
                    "original_chosen_reaction": "Cuts off all rhetoric immediately, pins Ferrara on the exact statutory test of Rutledge v. PCMA, registers the $6M rebate with icy precision, and recesses cleanly to write his ruling.",
                    "new_light_reframe": "Maintains authentic Massachusetts Business Litigation Session realism.",
                    "voice_fingerprint_check": "Dry, razor-terse commercial jurist ('Skip the public-relations introductions', 'How does filing zero-PII aggregate copay migration totals dictate benefit design?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet discipline behind the public wooden gallery rail honoring Bern's October 2028 boundary to the millimeter.",
                    "whole_life_pressure": "Watching Julian Ferrara's federal counsel quietly whisper to a courier by the courtroom rear doors during Cho's recess.",
                    "sensory_perceptions": {"sight": "Northstar's second attorney checking a stamped federal blue-backed folder by the aisle", "hearing": "Judge Cho's dry statutory precision echoing across walnut", "touch_and_kinesthetics": "Folded wool coat steady over his knees beside Miriam's sleeve", "smell": "Old courtroom polish and March air", "taste": "Clean air"},
                    "triggered_memories": ["Beat 159 watching Owen Gallagher spot K Street's Appropriations end-run seconds after Dirksen Room 253 won"],
                    "emotions": {"surface_emotion": "austere watchful stillness", "hidden_underlying_emotion": "sharp foreboding noticing that blue-backed federal folder at the rear bench"},
                    "needs": ["Hear Judge Cho's 11:25 AM ruling cleanly without flinching at whatever Ferrara serves in the corridor"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_raymond_cho",
                    "entity_type": "human",
                    "unconscious_effects": "Strict Massachusetts judicial craft stripping spin straight down to Supreme Court text.",
                    "whole_life_pressure": "Afternoon commercial arbitration calendar starting at 1:30 PM.",
                    "sensory_perceptions": {"sight": "Castellano's sworn ER binder open flat beside Rutledge v. PCMA", "hearing": "Press murmurs fading behind the recess bell", "touch_and_kinesthetics": "Steel spectacles folded crisp onto chambers pad", "smell": "Walnut and legal pads", "taste": "Clean water"},
                    "triggered_memories": ["Twenty-eight years on Massachusetts commercial dockets spotting pretextual preemption arguments"],
                    "emotions": {"surface_emotion": "icy judicial neutrality", "hidden_underlying_emotion": "cold disapproval of a $6M pre-hearing rebate disguised as routine reinsurance"},
                    "needs": ["Draft a clean, appeal-proof bench ruling denying Northstar's injunction under Rutledge and Chapter 176J"],
                    "intentions": "Draft written order in chambers and return at 11:25 AM sharp.",
                    "internal_monologue": "Rutledge controls squarely: zero-PII aggregate copay migration totals are pure state rate transparency over Massachusetts Chapter 176J pools. Motion denied at eleven-twenty-five.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath blazing steady across the courtroom floor.",
                    "whole_life_pressure": "Beacon Hill press desk already texting for her reaction once Cho rules.",
                    "sensory_perceptions": {"sight": "Judge Cho's unmistakable displeasure at Ferrara's $6M Worcester rebate", "hearing": "Press pens flying behind the rail", "touch_and_kinesthetics": "Fingers steady on her Chapter 176J binder", "smell": "Courtroom oak and coffee", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 202 deciding Claire had earned real respect by surrendering Utility Board turf cleanly"],
                    "emotions": {"surface_emotion": "flinty veteran poise", "hidden_underlying_emotion": "fierce satisfaction seeing Chapter 176J hold under Supreme Court precedent"},
                    "needs": ["Lock Judge Cho's 11:25 AM order onto the permanent record and protect Baystate's stabilization bridge"],
                    "intentions": "Wait cleanly in the courtroom through recess beside Victor Castellano and Claire.",
                    "internal_monologue": "Judge Cho saw right through that stop-loss wrapper in five minutes flat. Keep your guard up, Martha; Ferrara is not packing his briefcase yet.",
                },
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath fulfilled cleanly under Massachusetts oath.",
                    "whole_life_pressure": "His phone already buzzing inside his blazer pocket with Springfield board alerts.",
                    "sensory_perceptions": {"sight": "Ferrara staring straight ahead without turning as he stepped down from the podium", "hearing": "Cho repeating 'a six-million-dollar stop-loss rebate' in icy quiet", "touch_and_kinesthetics": "Heavy relief settling into his broad shoulders", "smell": "Old walnut", "taste": "Dry coffee"},
                    "triggered_memories": ["Twenty-two years standing up for Baystate's Springfield emergency bay"],
                    "emotions": {"surface_emotion": "granite settled grit", "hidden_underlying_emotion": "taut readiness for Northstar Holdings' inevitable stop-loss credit review"},
                    "needs": ["Hear Cho's ruling at 11:25 AM and hold Martha Delgado to Massachusetts's stabilization pool"],
                    "intentions": "Remain beside Delgado until Cho's 11:25 AM order issues.",
                    "internal_monologue": "It is on sworn court tape now. The three-hospital cartel is broken. Now hold your breath for Holdings' letter.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule humming clean beside Delgado's statutory lead.",
                    "whole_life_pressure": "Noticing Northstar's federal litigator stepping quietly out into the Pemberton corridor with a blue-backed filing.",
                    "sensory_perceptions": {"sight": "Judge Cho carrying Baystate's affidavit cleanly into chambers", "hearing": "Subdued hum of press whispers", "touch_and_kinesthetics": "Steady hand resting beside Rachel's binder", "smell": "Courtroom wood", "taste": "Clean air"},
                    "triggered_memories": ["Beat 114 watching Grant Halvorsen's counter-move hit ten minutes after Judge Callahan's gavel"],
                    "emotions": {"surface_emotion": "sharp courtroom calm", "hidden_underlying_emotion": "wary instinct watching Northstar's second counsel slip into the hall"},
                    "needs": ["Lock Judge Cho's written denial at 11:25 AM and brace for whatever Northstar serves outside"],
                    "intentions": "Alert Martha quietly about Northstar's federal counsel waiting in the hall.",
                    "internal_monologue": "Cho is denying the stay. Look at Northstar's second lawyer slipping out with a blue federal folder, though. Eleven-twenty-five is not the end of today.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp awareness matching Konrad's silent vigilance.",
                    "whole_life_pressure": "Keeping track of Evelyn Park's Cambridge texts ahead of Thursday's Kowalczyk session.",
                    "sensory_perceptions": {"sight": "Konrad's steady eyes tracking the rear courtroom aisle", "hearing": "Castellano's deep voice dismantling the 11.8% threat cleanly", "touch_and_kinesthetics": "Wool sleeve resting light beside Konrad's arm", "smell": "Warm wool and polished walnut", "taste": "Clean air"},
                    "triggered_memories": ["Beat 179 sitting beside Konrad behind the Senate gallery rail watching honest arithmetic hold"],
                    "emotions": {"surface_emotion": "clear attentive stillness", "hidden_underlying_emotion": "deep pride in Castellano and sharp readiness for Northstar's next blow"},
                    "needs": ["See Judge Cho's 11:25 AM order land cleanly before bracing for Ferrara's counterstrike"],
                    "intentions": "Stay beside Konrad through Cho's 11:25 AM ruling.",
                    "internal_monologue": "Victor Castellano just tore the three-hospital cartel in half in open daylight. Still, look how calm Julian Ferrara sits. Something bigger is waiting right outside those oak doors.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Absolute First Circuit appellate ethics rigor keeping zero contact with Boston ERISA dockets.",
                    "whole_life_pressure": "Drafting a routine commercial contract bench memo in Burlington chambers under Judge Morales.",
                    "sensory_perceptions": {"sight": "Vermont appellate briefs stacked neat on his Burlington desk", "hearing": "Quiet snowmelt dripping outside chambers glass", "touch_and_kinesthetics": "Phone deliberately left switched to Do Not Disturb inside his coat", "smell": "Fresh chambers coffee", "taste": "Clean roast"},
                    "triggered_memories": ["Beat 188 Judge Morales signing his spotless ethics conflict log"],
                    "emotions": {"surface_emotion": "disciplined jurist focus", "hidden_underlying_emotion": "quiet hope his friends hold the line cleanly without ever needing him near a federal ERISA docket"},
                    "needs": ["Keep his federal clerkship firewall 100% impenetrable as Northstar escalates toward federal court"],
                    "intentions": "Maintain total zero-contact ethics firewall on all Boston/federal ERISA litigation.",
                    "internal_monologue": "Not one text, not one peek at PACER if Northstar goes federal. Judge Morales's firewall stays granite.",
                    "offscreen_activity": "Works strictly on unrelated Vermont appellate bench memos in Burlington, maintaining an absolute ethics firewall away from Northstar's ERISA litigation.",
                },
            ],
        },
        "screenplay_beat": {"script": s216},
        "player_handoff": {
            "active_dilemma": "Victor Castellano broke Northstar's 3-hospital 11.8% cartel under oath and exposed Ferrara's $6M Worcester rebate as Judge Cho recessed until 11:25 AM, while Northstar's federal litigator quietly exited with a blue-backed filing.",
            "prompt": "Remain silently behind the gallery rail as Judge Raymond Cho returns at 11:25 AM to deliver his written Suffolk BLS verdict, then step into Pemberton Square's marble corridor to absorb Northstar's federal counterstrike.",
        },
    }))

    return beats


def build_beats_217_to_220() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 217-220 (Tuesday Mar 16 midday -> Thursday Mar 18 morning)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 217: Tue Mar 16, 2027 - 11:25 AM | Suffolk BLS Courtroom & Corridor | "The Federal Removal"
    # CLOCK 1 VERDICT + COSTLY FEDERAL COUNTERSTRIKE ("YES, BUT WORSE")
    # =========================================================================
    p217 = (
        "Remaining silently behind the wooden public gallery rail beside Miriam and Nora as Judge Raymond Cho "
        "returns from recess at 11:25 AM Tuesday, March sixteenth, I keep my wool coat folded across my knees and "
        "my intact October 2028 Bern censure slip tucked cleanly inside my breast pocket without uttering a single "
        "word of triumph as Judge Cho reads his bench order denying Northstar's state-court ERISA injunction. "
        "Stepping out into the sunlit granite corridor of Pemberton Square beside Miriam, Claire Hargrove, Rachel "
        "Solis, Victor Castellano, and Chief Examiner Martha Delgado ten minutes later, I stay wholly unruffled "
        "the exact instant Julian Ferrara's federal litigation team steps out of the stairwell carrying two "
        "freshly stamped federal blue-backed packets."
    )
    s217 = "\n".join([
        "INT. SUFFOLK SUPERIOR COURT BLS COURTROOM & CORRIDOR - LATE MORNING",
        "",
        "Judge Raymond Cho raps oak once and signs his bench order with crisp finality as press notebooks snap shut across the gallery. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_cho_bls_erisa_denial",
            magnitude=75,
            changes={
                "ownership_possession": "npc_raymond_cho_entered_onto_suffolk_bls_record",
                "spatial_location": "suffolk_bls_courtroom_clerk_desk",
                "functional_or_digital_state": "denies_northstar_erisa_injunction_under_rutledge_v_pcma_upholds_delgado_may_1_freeze_and_stalls_remaining_two_hospital_rate_filing",
            },
            cause="Judge Cho rules Massachusetts Chapter 176J aggregate migration disclosure is pure rate transparency under Rutledge",
        ),
        "",
        "JUDGE RAYMOND CHO",
        "Order entered at eleven-twenty-six AM. Under Rutledge versus PCMA, Massachusetts General Laws Chapter One-Seventy-Six-J Section Six-B mandates zero-PII aggregate rate-migration transparency over state-subsidized Health Connector pools and does NOT impermissibly dictate ERISA benefit design. Northstar Actuarial Group's emergency injunction is DENIED! Chief Examiner Delgado's May first certification freeze stands in full, and following Baystate Regional's sworn withdrawal, the remaining two hospital networks' joint eleven-point-eight-percent amendment is stalled for lack of market quorum. Court adjourned!",
        "",
        "Ten minutes later in the echoing marble corridor outside Session Four, Julian Ferrara steps calmly beside his lead federal litigator, sliding two stamped federal filings squarely onto Martha Delgado's briefcase while Konrad stands six feet back beside Miriam. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_federal_erisa_removal_and_cms_1332",
            magnitude=75,
            changes={
                "ownership_possession": "northstar_federal_counsel_served_onto_npc_martha_delgado",
                "spatial_location": "pemberton_square_marble_corridor",
                "functional_or_digital_state": "emergency_us_district_court_boston_erisa_section_514_removal_hearing_monday_march_29_plus_cms_federal_1332_innovation_waiver_petition",
            },
            cause="Northstar immediately escalates past Suffolk BLS into U.S. District Court Boston and federal CMS",
        ),
        "",
        "JULIAN FERRARA",
        "Well argued in state court, Chief Examiner Delgado, Ms. Hargrove, and bold testimony, Victor. Now read both federal stamps before the afternoon press runs! Packet one: our Emergency Notice of Federal Declaratory Action and ERISA Section Five-Fourteen Preemption Complaint filed five minutes ago in the United States District Court for the District of Massachusetts, expedited hearing already calendared for MONDAY, MARCH TWENTY-NINTH!",
        "Packet two: Northstar's joint CMS Federal Section Thirteen-Thirty-Two Innovation Waiver Petition alerting Washington that Chief Examiner Delgado's May first freeze jeopardizes federal Health Connector subsidy pass-through compliance! Let a federal district judge and Washington decide whether Massachusetts gets to rewrite national employer-bridge actuarial standards from Causeway Street. Good morning, everyone. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martha_delgado",
            magnitude=50,
            changes={
                "emotional": "flinty_veteran_poise -> stark_federal_battle_alertness",
                "knowledge_gained": "northstar_filed_us_district_court_erisa_complaint_march_29_and_cms_1332_waiver_petition",
            },
            cause="Northstar counters Judge Cho's denial with federal District Court ERISA litigation and a CMS 1332 subsidy threat",
        ),
        "",
        "Ferrara strides smoothly toward the revolving brass doors. Victor Castellano stares grimly at the federal blue seal beside Claire.",
        "",
        "VICTOR CASTELLANO",
        "U.S. District Court on March twenty-ninth AND a CMS subsidy waiver threat?! Martha, tell me straight: does your Governor's office still sign my Chapter One-Seventy-Six-J stabilization bridge once Washington's federal subsidy threat hits Beacon Hill by lunch?!",
        "",
        "MARTHA DELGADO",
        "My word stays my word, Victor! Judge Cho just handed Massachusetts an appeal-proof Rutledge ruling, and federal judges read Supreme Court precedent just as closely as state judges! I am walking straight into the Attorney General's federal litigation room and Governor's budget counsel right now!",
        "",
        "CLAIRE HARGROVE",
        "And notice one hard boundary effective this exact second, everyone: now that Northstar filed in United States District Court inside the First Circuit, Tobias Marsh goes to ABSOLUTE ZERO CONTACT on anything touching Boston or health law! Not one text, not one library title, not one hallway greeting! His federal clerkship firewall stays granite! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "social_relational": "absolute_zero_contact_first_circuit_firewall_locked_upon_us_district_court_filing",
            },
            cause="Northstar's filing inside U.S. District Court (First Circuit) locks Tobias Marsh onto total zero-contact ethics isolation",
        ),
        "",
        "MIRIAM",
        "We broke the three-hospital eleven-point-eight-percent threat, we won Judge Cho's bench cleanly on Rutledge, and Julian Ferrara just escalated the war to federal court on March twenty-ninth! One battle won in daylight, and two days until Bernard Kowalczyk in Cambridge. Catch your breath tonight, everyone.",
    ])
    beats.append((p217, {
        "turn_metadata": {
            "beat_id": 217,
            "scene_title": "The Federal Removal",
            "location_id": "loc_suffolk_bls_courtroom",
            "in_world_timestamp": "2027-03-16T11:25:00Z",
            "in_world_day_label": "Tuesday, Mar 16, 2027 - 11:25 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h 55m from 2027-03-16T09:30:00Z to 2027-03-16T11:25:00Z (Tue Mar 16 late morning at Suffolk BLS).",
            "why_cut_here": "Pays off Clock 1 with a crisp 'yes, but worse' HBO turn: Judge Cho denies Northstar's state-court ERISA stay and collapses the 11.8% 3-hospital hike, while Ferrara immediately escalates into U.S. District Court (March 29) and CMS 1332, slamming Tobias Marsh's First Circuit firewall to absolute zero contact.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado and Claire want Judge Cho's Rutledge ruling to hold Northstar inside state Section 6(b) verification; Ferrara wants federal U.S. District Court and CMS to override Massachusetts completely before May 1.",
                    "what_if_they_fail": "If federal court or CMS freezes Massachusetts's Health Connector subsidy pass-through on March 29, Governor's budget counsel abandons Baystate's stabilization bridge and forces Delgado to fold.",
                    "why_now": "Cho's 11:25 AM ruling triggers Ferrara's pre-staged corridor service locking the March 29 federal court date.",
                },
                "value_charge_flip": "erisa_front: state_court_victory_and_cartel_collapse -> escalated_to_federal_district_court_and_cms_1332_clock",
                "active_opposition_and_clock": "Monday March 29 U.S. District Court Federal ERISA hearing + CMS 1332 Waiver Petition + Friday March 19 NEUP Board Vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning cleanly in Suffolk BLS under Rutledge v. PCMA did not end the fight; it pushed a disciplined adversary straight into U.S. District Court and federal CMS while isolating Tobias Marsh completely.",
            "pressure_and_dilemma": "Delgado must simultaneously defend federal ERISA litigation, answer CMS 1332, and deliver Baystate's Chapter 176J stabilization bridge before Northstar Holdings calls Castellano's $34M stop-loss line.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora notes how Ferrara's federal filing immediately increases the press-counsel libel pressure Prof. Kowalczyk worries about.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire enforces zero-contact First Circuit isolation on Tobias while backing Delgado's federal defense.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park will see Northstar's federal filing hit Boston press wires before Thursday's Kowalczyk session.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's May 1 freeze survives Suffolk BLS intact and now faces U.S. District Court on March 29.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "firing",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Castellano broke the 3-hospital cartel cleanly and now demands Governor's budget counsel sign Massachusetts's stabilization pool.",
                },
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Judge Cho denied Northstar's state-court ERISA injunction under Rutledge v. PCMA and stalled the 2-hospital minority rate notice", "Northstar just served an Emergency U.S. District Court ERISA Complaint (hearing Monday March 29) and CMS 1332 Innovation Waiver Petition"],
                    "falsely_believes": ["Northstar Holdings will wait a week before retaliating against Baystate's stop-loss credit corridor"],
                    "hides": ["Sharp strain knowing Governor's budget counsel will flinch when CMS 1332 hits the news"],
                    "must_not_know": ["That Northstar Holdings is already preparing a 14-day Stop-Loss Credit Review Notice hitting Castellano's Springfield desk tomorrow morning"],
                    "nested_tom": ["Delgado knows Castellano will hold his line ONLY if she fights like hell for his state stabilization pool"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Judge Cho upheld Section 6(b) cleanly under Rutledge", "Northstar just entered First Circuit federal territory, requiring absolute zero contact with Tobias Marsh", "Monday March 29 is the new federal court clock"],
                    "falsely_believes": ["Prof. Bernard Kowalczyk's NEUP board already holds a clear majority for Open Review after Judge Cho's ruling"],
                    "hides": ["Quiet awe at how ruthless and composed Julian Ferrara remains under pressure"],
                    "must_not_know": ["That Dr. Evelyn Park's NEUP board whip count is deadlocked 6 to 6 heading into tomorrow morning"],
                    "nested_tom": ["Claire believes keeping Tobias 100% isolated protects both his federal clerkship and their own credibility"],
                },
            },
            "cause_and_effect": "Beat 216 Rutledge and Castellano testimony -> Because Judge Cho denies Northstar's state injunction and stalls the 11.8% hospital filing -> Ferrara serves immediate U.S. District Court Federal Removal (March 29) and a CMS 1332 Waiver Petition, locking Tobias Marsh's First Circuit firewall to absolute zero contact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Storms out of Pemberton Square cursing Judge Cho and threatening reporters.",
                    "original_chosen_reaction": "Compliments Cho's courtroom opponents with chilling composure while serving pre-staged U.S. District Court and CMS 1332 papers ten minutes after the gavel.",
                    "new_light_reframe": "Elevates Season 4 Act II into a true federal-state prestige thriller rather than a quick local victory.",
                    "voice_fingerprint_check": "Cool, lethal institutional precision ('read both federal stamps before the afternoon press runs', 'rewrite national employer-bridge actuarial standards from Causeway Street').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-clear unsentimental realism seeing his earlier glance at Northstar's rear-bench blue folder confirmed to the minute.",
                    "whole_life_pressure": "Crossing back over the Charles to Cambridge tonight to prep cleanly for Thursday's Kowalczyk session without breaking his Bern wall.",
                    "sensory_perceptions": {"sight": "Stamped U.S. District Court blue cover resting squarely atop Delgado's briefcase", "hearing": "Claire locking Tobias onto absolute zero contact without half a second's hesitation", "touch_and_kinesthetics": "Cold marble column beside his coat shoulder six feet back", "smell": "Courtroom stone and wet pavement", "taste": "Clean air"},
                    "triggered_memories": ["Beat 159 Dirksen marble corridor right after winning Subcommittee Room 253 when Appropriations struck back"],
                    "emotions": {"surface_emotion": "austere unblinking composure", "hidden_underlying_emotion": "deep respect for how cleanly Claire protected Tobias's federal clerkship on instinct"},
                    "needs": ["Step out of Boston's courthouse dust tonight with Miriam and rest before Wednesday's NEUP board count"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath hardening into steel against federal escalation.",
                    "whole_life_pressure": "Immediate 1:00 PM emergency briefing with Massachusetts Attorney General's federal litigation division and Governor's budget counsel.",
                    "sensory_perceptions": {"sight": "Monday March 29 federal hearing date stamped bold across packet one", "hearing": "Castellano pressing straight to the heart of Beacon Hill's spine", "touch_and_kinesthetics": "Heavy briefcase gripped tight in both hands", "smell": "Marble dust and sharp March air", "taste": "Dry espresso"},
                    "triggered_memories": ["Twenty-four years refusing to let federal venue shopping scare Massachusetts examiners off state law"],
                    "emotions": {"surface_emotion": "flinty unyielding command", "hidden_underlying_emotion": "real worry over how fast CMS 1332 will rattle Governor's budget aides"},
                    "needs": ["Brief the AG's office immediately and lock Baystate's Chapter 176J stabilization term sheet in ink"],
                    "intentions": "Head straight to the Attorney General's office and Governor's budget counsel.",
                    "internal_monologue": "Cho just gave us an appeal-proof Rutledge record. Now I keep my word to Victor Castellano and tear Northstar's CMS 1332 filing apart before March twenty-ninth.",
                },
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath standing firm even as the ground shifts under his feet.",
                    "whole_life_pressure": "Driving back to Springfield to brief his hospital trustees before Northstar Holdings' reinsurance call lands.",
                    "sensory_perceptions": {"sight": "Ferrara vanishing calmly through Pemberton Square's brass revolving doors", "hearing": "Delgado promising her word stays her word", "touch_and_kinesthetics": "Thick sworn ER binder tucked tight under his left arm", "smell": "Cold stone corridor", "taste": "Bitter coffee"},
                    "triggered_memories": ["Standing alone before Springfield's bond board during the 2014 safety-net crunch"],
                    "emotions": {"surface_emotion": "grim watchful resolve", "hidden_underlying_emotion": "sharp tension waiting for Northstar Holdings' inevitable credit-review letter"},
                    "needs": ["Secure Baystate's Chapter 176J state stabilization pool before Holdings pulls his $34M stop-loss corridor"],
                    "intentions": "Drive back to Springfield and stay on Delgado's phone line until the stabilization bridge is inked.",
                    "internal_monologue": "We broke the eleven-point-eight-percent cartel in open court, and Ferrara did not even break stride walking to federal court. Holdings is going to hit my desk by morning.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule sharpening onto both federal ERISA and CMS 1332.",
                    "whole_life_pressure": "Calling Prof. Gert in Montpelier to check public CMS 1332 waiver filings while keeping Tobias 100% isolated.",
                    "sensory_perceptions": {"sight": "Blue federal removal stamp gleaming under corridor lamps", "hearing": "Miriam grounding the room cleanly without panic", "touch_and_kinesthetics": "Phone buzzing already with Boston Globe healthcare reporter queries", "smell": "Wet wool and marble", "taste": "Clean air"},
                    "triggered_memories": ["Beat 159 realizing real power changes the legal room the moment it loses on math"],
                    "emotions": {"surface_emotion": "razor tactical poise", "hidden_underlying_emotion": "quiet pride watching Judge Cho vindicate Rutledge and Baystate in plain daylight"},
                    "needs": ["Support Delgado's federal AG response, get Prof. Gert auditing CMS 1332, and keep Tobias 100% firewalled"],
                    "intentions": "Return to State Street with Rachel to pull the public CMS 1332 docket and alert Prof. Gert.",
                    "internal_monologue": "Judge Cho crushed the state stay and stalled the eleven-point-eight-percent hike, and now we have thirteen days until U.S. District Court on March twenty-ninth. Zero contact with Tobias, full speed on CMS.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; calm perspective balancing victory and escalation cleanly.",
                    "whole_life_pressure": "Noticing how exhausted Konrad's eyes look behind his quiet poise after a relentless morning.",
                    "sensory_perceptions": {"sight": "Bright Pemberton Square sun breaking across the granite steps outside", "hearing": "Claire locking Tobias's First Circuit firewall tight", "touch_and_kinesthetics": "Warm fingers grazing Konrad's wool coat cuff once in passing", "smell": "Cold coastal salt breeze off Boston Harbor", "taste": "Crisp March air"},
                    "triggered_memories": ["Beat 183 unwinding quietly beside Konrad in Washington after the Senate gavel"],
                    "emotions": {"surface_emotion": "clear steady courage", "hidden_underlying_emotion": "warm desire to take Konrad back across the river tonight before Thursday's NEUP reckoning"},
                    "needs": ["Cross back to Cambridge with Konrad and shut every courthouse file outside their bedroom door tonight"],
                    "intentions": "Walk down to the Red Line beside Konrad once Nora heads back to her Six-University desk.",
                    "internal_monologue": "Judge Cho upheld Rutledge, Baystate broke the cartel, Tobias's firewall stays granite, and Thursday we meet Bernard Kowalczyk. Tonight we breathe.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror colliding directly with sudden NEUP board nerves over Northstar's federal filing.",
                    "whole_life_pressure": "Two moderate NEUP board members just emailed her after seeing Boston's U.S. District Court ERISA headline, freezing her Friday tally dead at 6 to 6.",
                    "sensory_perceptions": {"sight": "Yellow legal pad tally reading 6 YES / 6 DEFERRAL / 1 CHAIR UNDECIDED on her Cambridge desk", "hearing": "Press General Counsel pacing outside her glass partition", "touch_and_kinesthetics": "Fountain pen pressed hard beside Prof. Kowalczyk's name", "smell": "Old mahogany and black tea", "taste": "Cold Earl Grey"},
                    "triggered_memories": ["1999 university press board tie where a single chair vote decided a landmark public-health monograph"],
                    "emotions": {"surface_emotion": "taut flinty resolve", "hidden_underlying_emotion": "acute tension realizing the entire March 19 vote now rests squarely on Bernard Kowalczyk's deciding 7th chair"},
                    "needs": ["Call Konrad, Miriam, and Nora first thing Wednesday morning with the exact 6-to-6 whip count ahead of Thursday's inquiry"],
                    "intentions": "Lock down her 6 firm YES votes tonight and call Cambridge guesthouse at 8:20 AM tomorrow.",
                    "internal_monologue": "Six votes for Open Review, six votes for Bernard's twelve-month deferral, and Northstar's federal court headline just scared my two moderates stiff. Everything rides on Bernard Kowalczyk Thursday morning.",
                    "offscreen_activity": "Completes her NEUP Editorial Board whip count after Northstar's federal filing hits Boston press, discovering a dead 6-to-6 tie hinging on Chair Prof. Bernard Kowalczyk.",
                },
            ],
        },
        "screenplay_beat": {"script": s217},
        "player_handoff": {
            "active_dilemma": "Judge Cho denied Northstar's ERISA injunction under Rutledge and collapsed the 3-hospital 11.8% hike, yet Ferrara immediately filed in U.S. District Court (March 29) and petitioned federal CMS 1332, locking Tobias Marsh's First Circuit firewall to absolute zero contact.",
            "prompt": "Cross back over the river to your quiet Cambridge guesthouse room at 10:15 PM Tuesday night beside trigger-free Miriam, lay Judge Cho's ruling beside Beat 16's creased card and your intact Bern slip, and let Boston wait outside until dawn.",
        },
    }))

    # =========================================================================
    # BEAT 218: Tue Mar 16, 2027 - 10:15 PM | Cambridge Guesthouse Room | "Salt Air and Stillness"
    # CONSENSUAL ADULT INTIMACY #2 (50% non-graphic soft-erotic adult prose -> Beat 219 FADE TO BLACK)
    # =========================================================================
    p218 = (
        "Advancing ten hours and fifty minutes back across the Charles River into a crisp, wind-cleared Tuesday night "
        "at 10:15 PM inside our top-floor Cambridge guesthouse room, I set Judge Raymond Cho's stamped Suffolk BLS "
        "denial neatly beside Beat Sixteen's creased white index card and my intact October 2028 Bern censure slip "
        "under the warm bedside lamp, clicking both phones onto silent until morning. Telling wholly trigger-free "
        "Miriam softly that watching Victor Castellano break a thirty-four-million-dollar reinsurance collar out of "
        "pure love for his Springfield nurses without a single covert cue reminded me why honest rooms outlast every "
        "courtroom weapon, I turn into her warmth as she sets her closed Stowe notebook aside and reaches for my collar."
    )
    s218 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Starlit wind brushes dormer glass. Warm lamp light glows over Beat Sixteen's card, Cho's order, and Konrad's Bern slip as Miriam steps into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "amber_bedside_lamp_against_starlit_cambridge_dormer_glass",
                "atmosphere": "deep_unhurried_consensual_adult_closeness_after_courthouse_storm",
            },
            cause="Konrad and trigger-free Miriam step into quiet Tuesday night sanctuary after Judge Cho's ruling and Northstar's federal removal",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "austere_unblinking_composure -> deeply_present_unarmored_tenderness",
            },
            cause="Konrad sets aside federal court clocks completely to meet Miriam in equal warmth",
        ),
        "",
        "MIRIAM",
        "Judge Raymond Cho upheld Rutledge in ten crisp minutes, Victor Castellano broke Northstar's three-hospital cartel standing on his own two feet, Tobias's federal clerkship firewall stayed pure granite, and you never once stepped an inch past your October 2028 rail. Even with Julian Ferrara marching straight into federal court on March twenty-ninth, look how clean our side of the ledger stays tonight.",
        "Now stop counting federal dockets for ten hours, Konrad, and look straight at me instead. Come closer to the bed lamp and let me slide this dark wool sweater cleanly over your shoulders so my palms can rest warm along your chest.",
        "",
        "She rises lightly, kissing him slowly and deeply while her fingertips lace into his hair. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "clear_steady_courage -> radiant_unhurried_tenderness",
                "physiological": "warm_even_breath_and_soft_pulse_against_konrad_under_amber_lamp",
            },
            cause="Earned non-graphic consensual adult intimacy between Konrad and wholly trigger-free Miriam (25)",
        ),
        "",
        "MIRIAM",
        "Mmm... slower like that, Konrad, letting your mouth linger warm over mine before you trace gently along the line of my jaw and down the quiet curve of my throat. Feel how steady and alive my breath turns beneath your fingertips when not one federal complaint or editorial ballot gets a key to this door? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and draw me flush against you.",
        "Yes... kiss right along the warm hollow below my collarbone again, unhurried while my hands glide slowly down your shoulders and back. Ease the cotton cleanly off my shoulder and pull me down beside you onto the heavy wool quilt.",
        "",
        "Wool folds over the chair in amber lamplight beside starlit glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady at my waist and hip while your mouth returns soft and deep to mine without hurrying a single breath of the night. Five months since two secret coffees on a rainy Vermont ridge, and every single hour we share inside this room stays wholly chosen, wide awake, and unbought. Tomorrow morning we pour fresh dark Sumatran and see where Evelyn Park's board stands ahead of Thursday. Tonight hold me close against you, kiss me slowly, and let the whole harbor sleep until sunrise.",
    ])
    beats.append((p218, {
        "turn_metadata": {
            "beat_id": 218,
            "scene_title": "Salt Air and Stillness",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-16T22:15:00Z",
            "in_world_day_label": "Tuesday, Mar 16, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 50 minutes",
            "calendar_check": "Advances monotonically +10h 50m from 2027-03-16T11:25:00Z to 2027-03-16T22:15:00Z (Tue Mar 16 night in Cambridge).",
            "why_cut_here": "Delivers Season 4 Act II's second earned non-graphic soft-erotic adult intimacy beat (paired cleanly with Beat 219's crisp HBO fade-to-black) honoring the exact 50/50 adult intimacy rhythm and Miriam's 100% trigger-free equality.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad completely unguarded beside her after a bruising courthouse day; Konrad drops all tactical vigilance cleanly.",
                    "what_if_they_fail": "Unrelenting federal and academic battles turn their partnership into purely operational survival.",
                    "why_now": "Clock 1 just flipped into a 13-day federal countdown while Clock 2 (NEUP board) peaks in 72 hours.",
                },
                "value_charge_flip": "private_sanctuary: post_court_adrenaline -> warm_restored_mutual_belonging",
                "active_opposition_and_clock": "72 hours until Friday March 19 NEUP Editorial Board vote + Wednesday morning stop-loss retaliation waiting off-screen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Preserving unbought human warmth and chosen closeness between two consenting adults in the exact eye of a federal-state storm.",
            "pressure_and_dilemma": "Even tonight's sanctuary is framed by tomorrow's twin blows (Baystate's stop-loss review notice and NEUP's 6-to-6 tie), making unhurried presence doubly precious.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora double-checks Chapter 3-4 verification proofs ahead of Thursday's Kowalczyk inquiry.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire prepares State Street's public-interest support for Martha Delgado's federal ERISA defense.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park prepares to report her 6-to-6 board deadlock first thing Wednesday morning.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado lobbies Governor's budget counsel overnight on Baystate's Chapter 176J stabilization pool.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "active_latent",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Castellano braces in Springfield for Northstar Holdings' stop-loss credit review notice.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free (active_miriam_triggers: [])", "Judge Cho upheld Rutledge and broke Northstar's 3-hospital 11.8% hike", "Northstar removed to U.S. District Court for March 29 and Tobias is on absolute zero contact"],
                    "falsely_believes": ["Evelyn Park's NEUP board already holds a comfortable cushion after Judge Cho's Rutledge victory"],
                    "hides": ["None; wholly unguarded and present beside Konrad"],
                    "must_not_know": ["That Northstar Holdings is serving Baystate a 14-day Stop-Loss Credit Review Notice at dawn and Park's board is tied 6-to-6"],
                    "nested_tom": ["Miriam knows Konrad truly left all parlor games behind in October and meets her purely as an equal"],
                },
            },
            "cause_and_effect": "Beat 217 Suffolk BLS verdict and federal removal -> Because Konrad and trigger-free Miriam shut Boston's federal clocks outside their room cleanly -> They wake clear-eyed Wednesday morning to meet twin Act II crises (Baystate's 14-day stop-loss review and NEUP's 6-to-6 deadlock).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Worries anxiously all evening about whether federal court will undo today's win.",
                    "original_chosen_reaction": "Names every clean achievement of Tuesday honestly, shuts both federal and academic clocks cleanly outside the door, and meets Konrad in unhurried adult warmth.",
                    "new_light_reframe": "Sustains authentic adult intimacy without letting plot anxiety swallow human closeness.",
                    "voice_fingerprint_check": "Warm, direct Miriam intimacy ('five months since two secret coffees', 'wholly chosen, wide awake, and unbought').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical stillness letting five days of courtroom and editorial pressure melt cleanly away beside Miriam.",
                    "whole_life_pressure": "Starlit March chill outside dormer glass; Wednesday morning coffee and Evelyn Park's board tally waiting at 8:20 AM.",
                    "sensory_perceptions": {"sight": "Amber bedside glow across Miriam's face, Beat 16's creased card, and Judge Cho's folded order", "hearing": "Crisp March breeze past brick eaves and Miriam's even warm breath", "touch_and_kinesthetics": "Warmth of Miriam's hands along his chest and shoulders beneath soft wool", "smell": "Clean cotton, cedarwood, and warm skin", "taste": "Warm slow kisses"},
                    "triggered_memories": ["Beat 123 coming home to Vermont snow after Bern closed cleanly with zero armor left"],
                    "emotions": {"surface_emotion": "deeply present unarmored tenderness", "hidden_underlying_emotion": "settled peace knowing every ethical wall stayed unbroken today"},
                    "needs": ["Hold Miriam unhurriedly through the quiet Cambridge night"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free chosen tenderness; completely relaxed and awake beside Konrad.",
                    "whole_life_pressure": "Final Stowe dissertation chapter proof sitting neatly clasped on the corner desk.",
                    "sensory_perceptions": {"sight": "Konrad's unshielded gaze in warm amber lamplight", "hearing": "His quiet breath along her throat and collarbone", "touch_and_kinesthetics": "Warm palms steady along her waist, ribs, and spine beneath the wool quilt", "smell": "Fresh wool, cedar, and warm skin", "taste": "Slow warm kisses"},
                    "triggered_memories": ["Beat 190 beside the Route 12 birch stove choosing the room wholly free"],
                    "emotions": {"surface_emotion": "radiant unhurried tenderness", "hidden_underlying_emotion": "quiet joy feeling completely met by an equal partner"},
                    "needs": ["Stay flush against Konrad through the quiet Cambridge night until morning"],
                    "intentions": "Draw Konrad wholly into warm unhurried closeness until dawn.",
                    "internal_monologue": "Cho upheld Rutledge, Baystate stood tall, Tobias stayed spotless, and tonight nobody holds a single clock inside this room. Hold me close until morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath braced for Holdings' morning retaliation.",
                    "whole_life_pressure": "Checking his Springfield hospital email at 6:00 AM Wednesday expecting Northstar Holdings' contract notice.",
                    "sensory_perceptions": {"sight": "Dark Springfield courtyard outside his office window", "hearing": "Quiet hospital intercom tones", "touch_and_kinesthetics": "Tightly folded coffee cup in his palm", "smell": "Hospital corridor air", "taste": "Dry coffee"},
                    "triggered_memories": ["Julian Ferrara warning calmly in Worcester that stop-loss covenants run strictly by contract"],
                    "emotions": {"surface_emotion": "flinty guarded readiness", "hidden_underlying_emotion": "real anxiety over whether Governor's budget counsel will move fast enough for his nurses"},
                    "needs": ["Alert Martha Delgado and Claire the second Holdings serves a stop-loss review notice"],
                    "intentions": "Call Cambridge and State Street immediately tomorrow morning once Holdings' letter lands.",
                    "internal_monologue": "Ferrara never bluffs about contracts. If Holdings hits my inbox at seven AM, Delgado better have that stabilization pool ready before next week.",
                    "offscreen_activity": "Awaits Northstar Holdings' overnight reinsurance covenant letter at Baystate Regional in Springfield.",
                },
            ],
        },
        "screenplay_beat": {"script": s218},
        "player_handoff": {
            "active_dilemma": "Tuesday night settles into quiet, unarmored sanctuary beside trigger-free Miriam before Wednesday morning brings twin shocks from Springfield and Cambridge.",
            "prompt": "Execute a crisp HBO fade-to-black into Wednesday morning at 8:20 AM, March 17, brew Briggs dark Sumatran coffee in the Cambridge parlor, and take urgent back-to-back calls from Victor Castellano and Dr. Evelyn Park.",
        },
    }))

    # =========================================================================
    # BEAT 219: Wed Mar 17, 2027 - 8:20 AM | Cambridge Guesthouse Parlor | "Six to Six"
    # CRISP HBO FADE-TO-BLACK #2 (completing 50/50 intimacy balance)
    # =========================================================================
    p219 = (
        "Cutting cleanly across a ten-hour-and-five-minute overnight fade-to-black into frost-sharp Wednesday morning "
        "at 8:20 AM, March seventeenth inside our sunlit Cambridge guesthouse parlor, I pour fresh Briggs dark "
        "Sumatran coffee beside the face-up paper receipt, Beat Sixteen's creased white index card, Judge Cho's "
        "folded ruling, and my intact October 2028 Bern censure slip as Miriam joins me in her warm cream cardigan. "
        "Stepping two paces back from the parlor table cleanly the instant Claire Hargrove, Dr. Rachel Solis, and "
        "Dr. Nora Lindholm walk in carrying urgent morning messages from Springfield and NEUP, I put both Victor "
        "Castellano and Dr. Evelyn Park straight onto speaker without flinching."
    )
    s219 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Crisp Wednesday sunlight flashes across wet Cambridge brick. Wearing her thick cream wool cardigan, Miriam sets steaming dark Sumatran mugs beside Judge Cho's order as Claire, Rachel, and Nora gather around the humming speakerphone while Konrad steps two paces back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse_parlor",
            magnitude=25,
            changes={
                "lighting": "bright_wednesday_march_sunlight_across_cambridge_parlor",
                "atmosphere": "twin_act_two_pinch_hitting_baystate_and_neup_simultaneously",
            },
            cause="HBO fade-to-black opens Wednesday morning with back-to-back emergencies from Baystate and NEUP",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_baystate_14day_credit_review",
            magnitude=75,
            changes={
                "ownership_possession": "northstar_holdings_served_onto_npc_victor_castellano",
                "spatial_location": "springfield_baystate_ceo_desk_read_live_over_speaker",
                "functional_or_digital_state": "formal_14_day_stop_loss_credit_review_notice_threatening_baystate_34m_reinsurance_corridor_by_march_31",
            },
            cause="Northstar Holdings retaliates against Baystate's Suffolk BLS testimony with a 14-day Stop-Loss Credit Review Notice",
        ),
        "",
        "VICTOR CASTELLANO (OVER SPEAKER)",
        "Seven-oh-five AM in my Springfield inbox, Claire, right on Julian Ferrara's contract clock! Northstar Holdings just served Baystate Regional a formal FOURTEEN-DAY STOP-LOSS CREDIT REVIEW NOTICE citing 'material counterparty variance' after my Suffolk testimony! That puts my thirty-four-million-dollar safety-net reinsurance line on the chopping block by March thirty-first! Tell Martha Delgado I kept my oath in Judge Cho's courtroom yesterday; now Massachusetts better deliver that Chapter One-Seventy-Six-J stabilization pool in ink before my trustees panic, or Exception One on my own promise ties my hands completely! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_victor_castellano",
            magnitude=25,
            changes={
                "emotional": "granite_settled_grit -> urgent_cornered_stewardship",
                "knowledge_gained": "northstar_holdings_served_14_day_stop_loss_credit_review_expiring_march_31",
            },
            cause="Northstar Holdings targets Baystate's $34M stop-loss corridor with a 14-day review notice",
        ),
        "",
        "CLAIRE HARGROVE",
        "Delgado is already walking into Governor's budget counsel at ten sharp today, Victor, carrying Judge Cho's Rutledge ruling AND Dorchester's transparent municipal surety template! Meet us on speaker at State Street tomorrow afternoon at four-thirty; Massachusetts is NOT leaving Baystate holding the bag alone!",
        "",
        "Castellano clicks off; line two rings crisp immediately with Dr. Evelyn Park's taut Cambridge voice.",
        "",
        "DR. EVELYN PARK (OVER SPEAKER)",
        "Good morning, everyone, and brace for our Friday March nineteenth board count! The instant Northstar's U.S. District Court ERISA complaint hit Boston news last night, two of my moderate humanities editors got nervous about federal litigation spillovers! As of eight AM today, out of thirteen voting Editorial Board members, I have SIX FIRM VOTES for Unredacted Open Review, SIX VOTES backing Professor Bernard Kowalczyk's Twelve-Month Deferral, and ONE UNDECIDED CHAIR HOLDING VOTE NUMBER SEVEN: Bernard Kowalczyk himself! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=25,
            changes={
                "emotional": "crisp_recovered_poise -> razor_6_to_6_deadlock_focus",
                "knowledge_gained": "neup_editorial_board_deadlocked_6_to_6_with_chair_kowalczyk_holding_deciding_7th_vote",
            },
            cause="Northstar's federal court press coverage locks NEUP's 13-member board into a 6-to-6 tie hinging on Chair Kowalczyk",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Deadlocked 6-to-6 board count puts maximum pressure on Thursday's pre-board inquiry with Chair Kowalczyk",
        ),
        "",
        "NORA",
        "Six to six?! So even after Julian Ferrara leaked unpublished page one-eighteen on certified Massachusetts state tape, two Northstar advisors resigned, and Judge Cho crushed their state injunction, Friday's entire publication vote still hangs on ONE sixty-four-year-old historian?!",
        "",
        "DR. EVELYN PARK (OVER SPEAKER)",
        "Yes, Dr. Lindholm, which is why tomorrow morning at ten-forty-five inside the Harvard Square bookshop reading annex is the whole game! Bernard agreed to a recorded forty-five-minute scholarly inquiry with Mr. Lindner sitting strictly unpaid beside his October 2028 Bern slip. Bring zero outrage, bring Annika Vogel's December fourth scope ruling beside Martha Delgado's certified Page One-Eighteen slip, and be prepared for Bernard to test Mr. Lindner's integrity down to the bone!",
        "",
        "MIRIAM",
        "Six to six with Bernard Kowalczyk holding chair seven tomorrow at ten-forty-five, and a fourteen-day stop-loss clock ticking on Baystate's nurses by afternoon. Drink your dark Sumatran warm, Konrad; tomorrow we put every honest scar face-up on Bernard Kowalczyk's table.",
    ])
    beats.append((p219, {
        "turn_metadata": {
            "beat_id": 219,
            "scene_title": "Six to Six",
            "location_id": "loc_cambridge_guesthouse_parlor",
            "in_world_timestamp": "2027-03-17T08:20:00Z",
            "in_world_day_label": "Wednesday, Mar 17, 2027 - 8:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 5 minutes",
            "calendar_check": "Advances monotonically +10h 5m overnight fade-to-black from 2027-03-16T22:15:00Z to 2027-03-17T08:20:00Z (Wed Mar 17 morning in Cambridge).",
            "why_cut_here": "Executes HBO fade-to-black #2 cleanly and drops two authentic Act II pinch-point blows simultaneously: Northstar Holdings' 14-day stop-loss retaliation against Baystate AND NEUP's deadlocked 6-to-6 board count hinging entirely on Chair Prof. Bernard Kowalczyk.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Castellano demands Massachusetts deliver his Chapter 176J stabilization bridge before Holdings cuts his $34M stop-loss line; Park wants Konrad to persuade deciding-vote Chair Prof. Bernard Kowalczyk tomorrow at 10:45 AM.",
                    "what_if_they_fail": "Baystate's Exception One fires forcing Castellano back under Northstar's collar, AND Kowalczyk casts vote 7 for a 12-month deferral burying Chapters 3-4.",
                    "why_now": "Both the 14-day Baystate stop-loss clock (March 31) and Thursday 10:45 AM Kowalczyk inquiry are live.",
                },
                "value_charge_flip": "act_two_momentum: post_cho_relief -> twin_squeezes_baystate_stop_loss_and_6_to_6_board_tie",
                "active_opposition_and_clock": "14-day Baystate Stop-Loss Credit Review (March 31) + Thursday 10:45 AM Kowalczyk inquiry + Friday March 19 6-to-6 NEUP vote + Monday March 29 U.S. District Court.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning in Suffolk BLS triggered real financial retaliation against Baystate AND scared two moderate NEUP board members into creating a 6-to-6 tie before Friday.",
            "pressure_and_dilemma": "Everything on both fronts now depends on proving institutional integrity under fire: Massachusetts keeping its word to Baystate, and Konrad earning Bernard Kowalczyk's deciding 7th vote without hiding his 2024 Swiss scars.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora prepares her verified mathematical tables for Thursday's 10:45 AM Kowalczyk session without partisan heat.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire coordinates with Martha Delgado on the emergency Chapter 176J State Reinsurance Stabilization Pool.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park's Bylaw 7 push faces a dead 6-to-6 board tie hinging on Kowalczyk's deciding 7th chair.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado meets Governor's budget counsel at 10:00 AM to underwrite Baystate's stabilization bridge.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "firing",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Northstar Holdings' 14-day Stop-Loss Credit Review Notice directly tests Exception One of Castellano's trigger unless DOI delivers the state bridge.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["NEUP Editorial Board is deadlocked 6-to-6 after Northstar's federal court press coverage rattled two moderates", "Chair Prof. Bernard Kowalczyk holds the deciding 7th vote and agreed to a recorded 10:45 AM Thursday inquiry"],
                    "falsely_believes": ["Kowalczyk only wants reassurance about press libel insurance"],
                    "hides": ["Quiet awe at how calm Konrad stays facing a 6-to-6 tie"],
                    "must_not_know": ["That Kowalczyk plans to test Konrad by demanding a 10-day Open Named Peer-Review Forum open even to Julian Ferrara himself"],
                    "nested_tom": ["Park believes Konrad's unvarnished candor on Bern's October 2028 censure is the only thing that can move Kowalczyk"],
                },
                "npc_victor_castellano": {
                    "knows": ["Northstar Holdings served a formal 14-day Stop-Loss Credit Review Notice expiring March 31", "Delgado is meeting Governor's budget counsel at 10:00 AM today on Baystate's Chapter 176J stabilization pool"],
                    "falsely_believes": ["The other two Massachusetts hospital networks are safely locked behind Northstar forever"],
                    "hides": ["Real worry over his Springfield board meeting tonight"],
                    "must_not_know": ["That one of the two remaining hospital networks is about to quietly call him Thursday asking for his Q4 ER numbers"],
                    "nested_tom": ["Castellano knows Claire and Delgado will move heaven and earth before tomorrow's 4:30 PM State Street call"],
                },
            },
            "cause_and_effect": "Beat 217 Suffolk BLS victory and federal removal -> Because Northstar Holdings strikes Baystate with a 14-day credit review AND federal court headlines lock NEUP's board 6-to-6 -> Thursday becomes a twin-hinge day: 10:45 AM facing Chair Kowalczyk, and 4:30 PM locking Baystate's state stabilization pool.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_victor_castellano",
                    "obvious_cliche_reaction": "Regrets testifying and threatens to retract his Suffolk BLS affidavit immediately.",
                    "original_chosen_reaction": "Stands squarely on his sworn testimony while bluntly holding Delgado and Claire to Massachusetts's stabilization bridge under his own Exception One.",
                    "new_light_reframe": "Shows a grown-up civic ally enforcing real mutual accountability rather than collapsing or acting saintly.",
                    "voice_fingerprint_check": "Blunt, unsentimental hospital CFO grit ('seven-oh-five AM in my Springfield inbox', 'Exception One on my own promise ties my hands').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear rested focus recognizing that a 6-to-6 tie hinging on an honest historian is the exact right test for his monograph.",
                    "whole_life_pressure": "Assembling Dr. Annika Vogel's December 4 written ruling, Martha Delgado's certified Page 118 transcript, and his intact Bern censure order cleanly for Thursday 10:45 AM.",
                    "sensory_perceptions": {"sight": "Morning sun warming dark Sumatran coffee beside Beat 16's card and Judge Cho's folded ruling", "hearing": "Evelyn Park's crisp 6-to-6 count ringing over speaker", "touch_and_kinesthetics": "Warm ceramic mug steady in his hand two paces from the table", "smell": "Fresh Briggs dark Sumatran coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 116 placing his October 21 Bern censure face-up before Dr. Annika Vogel without asking for one day off"],
                    "emotions": {"surface_emotion": "austere rested clarity", "hidden_underlying_emotion": "quiet readiness to let Bernard Kowalczyk test every line of his record tomorrow"},
                    "needs": ["Prepare an unvarnished, zero-self-pity case for Thursday 10:45 AM inside Harvard Square's bookshop reading annex"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; steady warmth supporting Konrad cleanly without steering a syllable.",
                    "whole_life_pressure": "Keeping her Thursday schedule wholly clear to sit beside Konrad and Nora during Kowalczyk's inquiry.",
                    "sensory_perceptions": {"sight": "Konrad's steady, unhurried gaze across the sunlit parlor", "hearing": "Nora exhaling slowly instead of flaring up at the 6-to-6 count", "touch_and_kinesthetics": "Warm wool sleeves pushed neat to her wrists", "smell": "Dark Sumatran roast and wet brick", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 176 facing a 59-vote Senate knife-edge knowing one honest chair decides everything"],
                    "emotions": {"surface_emotion": "clear calm steadiness", "hidden_underlying_emotion": "quiet pride noticing how much calmer Nora already sounds since Monday"},
                    "needs": ["Walk beside Konrad into tomorrow's 10:45 AM recorded inquiry with Bernard Kowalczyk"],
                    "intentions": "Help Konrad gather Vogel's December 4 ruling and Delgado's Page 118 transcript cleanly tonight.",
                    "internal_monologue": "Six to six, with one honest historian holding chair seven, and fourteen days to shield Baystate's nurses. We have held narrower rooms than this.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule racing straight into statehouse budget triage.",
                    "whole_life_pressure": "Meeting Martha Delgado outside Governor's budget counsel at 9:45 AM to model Baystate's Chapter 176J stabilization pool on Dorchester's surety framework.",
                    "sensory_perceptions": {"sight": "Rachel already sketching municipal reinsurance reserve tables on a yellow pad", "hearing": "Castellano's sharp reminder about his trustees panicking by March 31", "touch_and_kinesthetics": "Briefcase latch snapping crisp", "smell": "Strong coffee", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 103 building Dorchester's $1.5M municipal credit-union surety commitment overnight"],
                    "emotions": {"surface_emotion": "crisp decisive energy", "hidden_underlying_emotion": "fierce determination never to let an ally who spoke truth in court get bled dry by a reinsurer"},
                    "needs": ["Help Delgado lock Baystate's Chapter 176J stabilization term sheet by Thursday 4:30 PM and call Prof. Gert on CMS 1332"],
                    "intentions": "Head straight downtown to State Street and Governor's budget counsel with Rachel.",
                    "internal_monologue": "Victor kept his oath in front of Judge Cho; now Massachusetts builds that stabilization pool in daylight before March thirty-first. And Arthur is digging into CMS 1332 in Montpelier right now.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Steady quantitative grit turning reinsurance panic into clean solvency numbers.",
                    "whole_life_pressure": "Pulling Massachusetts Health Connector statutory reserve ratios before Claire's 10:00 AM budget session.",
                    "sensory_perceptions": {"sight": "Dorchester's transparent credit-union pool math sitting cleanly on her tablet", "hearing": "Claire locking tomorrow's 4:30 PM State Street call", "touch_and_kinesthetics": "Stylus moving briskly over her screen", "smell": "Coffee and rain-washed air", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 107 fixing Boston's triple-decker pipe under a ten-hour clock"],
                    "emotions": {"surface_emotion": "sharp practical focus", "hidden_underlying_emotion": "real admiration for Castellano standing his ground under a $34M review"},
                    "needs": ["Build the exact Chapter 176J reserve bridge math for Delgado's 10:00 AM meeting"],
                    "intentions": "Ride downtown with Claire and pull public Health Connector reserve sheets.",
                    "internal_monologue": "Massachusetts already holds statutory reserve authority under Chapter 176J. Give Governor's budget counsel clean zero-kickback numbers, and Baystate's thirty-four-million-dollar corridor holds.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause disciplined cleanly into four-decimal precision.",
                    "whole_life_pressure": "Preparing a crisp two-page empirical verification summary for Prof. Kowalczyk with zero rhetorical heat.",
                    "sensory_perceptions": {"sight": "Judge Cho's folded order resting beside Konrad's intact Bern slip", "hearing": "Park reminding her to bring zero outrage tomorrow", "touch_and_kinesthetics": "Warm ceramic mug steady between both palms", "smell": "Dark Sumatran roast", "taste": "Clean coffee"},
                    "triggered_memories": ["Beat 215 promising Evelyn Park to let four-decimal math speak for itself"],
                    "emotions": {"surface_emotion": "cool disciplined focus", "hidden_underlying_emotion": "fierce quiet determination to win Bernard Kowalczyk cleanly tomorrow"},
                    "needs": ["Finalize the retired MIT econometrician's verification cover sheet for Thursday 10:45 AM"],
                    "intentions": "Spend Wednesday perfecting the mathematical appendix for Kowalczyk's recorded session.",
                    "internal_monologue": "Six to six. Fine. Tomorrow morning at ten-forty-five I hand Bernard Kowalczyk four-decimal verification without raising my voice once, and let Konrad meet him scholar to scholar.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_bernard_kowalczyk",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of austere academic-press stewardship torn sharply between protecting NEUP's endowment and refusing to let commercial actuaries dictate peer review.",
                    "whole_life_pressure": "Reading Konrad's actual Chapters 3 and 4 late into Wednesday night beside Dr. Annika Vogel's December 4 Swiss ruling.",
                    "sensory_perceptions": {"sight": "Dense empirical equations on Chapter 4 page 118 under his green study lamp", "hearing": "Quiet Cambridge rain against study glass", "touch_and_kinesthetics": "Dry pencil tapping the margin beside Konrad's 2028 Bern censure", "smell": "Aged clothbound monographs and pipe-free cedar", "taste": "Warm chamomile"},
                    "triggered_memories": ["1994 Harvard press debate over publishing a controversial tobacco-pricing study while facing corporate litigation threats"],
                    "emotions": {"surface_emotion": "austere scholarly skepticism", "hidden_underlying_emotion": "deep reluctant discomfort realizing a 12-month deferral might look like bowing to Northstar's blind-review leak"},
                    "needs": ["Test Konrad Lindner face-to-face at 10:45 AM tomorrow and see whether Konrad will submit Chapters 3-4 to a brutal signed open peer-review forum"],
                    "intentions": "Press Konrad mercilessly on his 2024 Swiss censure tomorrow morning and propose the 10-day Open Named Peer-Review Forum test.",
                    "internal_monologue": "If Lindner begs for sympathy or asks us to shield his equations from signed actuarial rebuttal, I vote deferral Friday. If he stands open to signed mathematical counter-critique even from Julian Ferrara himself, that is real scholarship.",
                    "offscreen_activity": "Reads Chapters 3 and 4 of Konrad's monograph line by line overnight ahead of Thursday's 10:45 AM recorded pre-board inquiry.",
                },
            ],
        },
        "screenplay_beat": {"script": s219},
        "player_handoff": {
            "active_dilemma": "Northstar Holdings served Baystate a 14-day Stop-Loss Credit Review Notice threatening Castellano's $34M line while NEUP's Editorial Board locked dead at 6 to 6 with Chair Prof. Bernard Kowalczyk holding the deciding 7th vote.",
            "prompt": "Meet NEUP Chair Prof. Bernard Kowalczyk at 10:45 AM Thursday, March 18 inside the Harvard Square bookshop reading annex strictly behind your unpaid author rail with Annika Vogel's December 4 ruling and Martha Delgado's certified Page 118 transcript.",
        },
    }))

    # =========================================================================
    # BEAT 220: Thu Mar 18, 2027 - 10:45 AM | Harvard Square Bookshop Reading Annex | "The Seventh Chair"
    # PLANTS NEW SEASON 4 ACT II TRIGGER #2: trg_editorial_board_open_forum_standard (npc_bernard_kowalczyk)
    # =========================================================================
    p220 = (
        "Advancing twenty-six hours and twenty-five minutes to crisp Thursday morning at 10:45 AM, March eighteenth "
        "inside the quiet wood-paneled reading annex behind the Harvard Square bookshop, I place my intact October "
        "2028 Bern censure order (nineteen honest months remaining, zero waiver or press fee sought) directly beside "
        "Senior Deputy Prosecutor Dr. Annika Vogel's December fourth written provenance ruling and Chief Examiner "
        "Martha Delgado's ribbon-certified Page One-Eighteen transcript opposite NEUP Editorial Board Chair Prof. "
        "Bernard Kowalczyk, Dr. Evelyn Park, Dr. Nora Lindholm, and wholly trigger-free Miriam. Refusing to beg, "
        "soften my 2024 Swiss pages one through six, or flatter Kowalczyk when he challenges me bluntly on libel "
        "risk and federal press crossfire, I put one plain scholarly question straight across the mahogany table: "
        "if a commercial actuary can leak confidential double-blind manuscript pages onto certified state tape, "
        "prompt two paid advisory editors to resign, and purchase a twelve-month postponement of verified math, "
        "what remains of a university press's neutrality? When Kowalczyk counters with a brutal condition demanding "
        "that Chapters Three and Four publish ONLY inside a ten-day Open Named Peer-Review Forum printing signed "
        "mathematical counter-critiques from any qualified actuary, including Julian Ferrara himself, directly beside "
        "my text, I accept without a second's hesitation and pledge zero personal press royalties prior to October 2028."
    )
    s220 = "\n".join([
        "INT. HARVARD SQUARE BOOKSHOP READING ANNEX - MORNING",
        "",
        "Pale Thursday sunlight crosses tall bookshelves and a humming board tape recorder. Prof. Bernard Kowalczyk, sixty-four, trim silver beard above worn charcoal tweed, rests his spectacles cleanly over Konrad's intact Bern censure order beside Evelyn Park, Miriam, and Nora. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_harvard_bookshop_cafe",
            magnitude=25,
            changes={
                "lighting": "crisp_thursday_morning_sun_over_recorded_pre_board_inquiry",
                "atmosphere": "austere_scholarly_crucible_deciding_neup_seventh_vote",
            },
            cause="Chair Prof. Bernard Kowalczyk convenes a recorded pre-board inquiry 26 hours before Friday's 6-to-6 NEUP vote",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_bernard_kowalczyk",
            magnitude=50,
            changes={
                "location": "harvard_bookshop_cafe",
                "age": 64,
                "role": "neup_editorial_board_chair_medical_ethics_historian",
                "emotional": "austere_scholarly_skepticism -> flinty_direct_examination",
            },
            cause="Prof. Bernard Kowalczyk opens his unsparing pre-board examination of Konrad Lindner",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Keep the tape running, Evelyn, and thank you for bringing zero lawyers, Mr. Lindner. Let us speak like historians who dislike pious fog. I read Chapters Three and Four until one AM last night, AND I read Dr. Annika Vogel's December fourth ruling restricting your Swiss censure to autumn 2024 Pages One through Six. Still, nineteen months remain on that federal sanction, and Northstar Actuarial Group just moved into United States District Court forty-eight hours ago!",
        "Thirty years on this editorial board taught me one brutal lesson: courageous gestures look magnificent in faculty minutes until a two-million-dollar commercial defamation suit drains a non-profit press's endowment dry. Why should I cast vote number seven tomorrow risking this press's solvency instead of letting emotions cool for twelve months until October 2028 clears?",
        "",
        "NORA",
        "Strict arithmetic only, Professor Kowalczyk, zero rhetoric: a retired MIT econometrician independently verified all eighty pages of Chapters Three and Four to four decimals, and Judge Raymond Cho already confirmed under Supreme Court Rutledge precedent that Northstar's copay-migration denominator belongs in public daylight. Not one line of those chapters touches defamation; every equation is reproducible public math!",
        "",
        "Kowalczyk looks down at Martha Delgado's ribbon-certified Page 118 transcript beside Konrad's unvarnished neutrality question. Slowly, his silver brows draw tight as thirty years of academic-publishing conscience lock cleanly into place. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_editorial_board_open_forum_standard",
            trigger_id="trg_editorial_board_open_forum_standard",
            targets=["npc_bernard_kowalczyk"],
            magnitude=75,
            changes={
                "name": "The Open-Forum Peer-Review Standard",
                "activation_status": "active",
                "condition": "Whenever commercial litigation threats or coordinated advisory-board resignations attempt to censor or postpone mathematically verified chapters of a university-press monograph by weaponizing an author's separate, already-adjudicated external disciplinary sanction such as Konrad Lindner's intact October 2028 Bern censure, NEUP Editorial Board Chair Prof. Bernard Kowalczyk's thirty-year academic-publishing conscience compels him to defend an unredacted Open Named Peer-Review Forum publishing verified chapters alongside signed mathematical counter-critiques in full daylight.",
                "exceptions": [
                    "Suspended if an independent MIT or Six-University mathematical verifier uncovers a reproducible derivation flaw inside Chapters 3-4",
                    "Strictly barred if Konrad Lindner claims Swiss institutional clearance, alters his October 2028 Bern censure, or accepts personal press royalties or consulting fees prior to October 2028",
                ],
                "hard_invariants": [
                    "Prof. Bernard Kowalczyk acts strictly to safeguard university-press neutrality and fearless empirical peer review, never as Konrad Lindner's personal champion",
                    "Cannot be dissolved until the 10-day Open Named Peer-Review Forum closes cleanly on mathematical merits and Chapters 3-4 clear final unredacted print lock",
                ],
                "intensity_driver": "page_118_certified_confidentiality_breach_and_two_paid_advisor_resignations",
                "cooldown_or_timer_hours": 240.0,
            },
            cause="Konrad's unvarnished neutrality challenge and unconditional acceptance of open signed rebuttal anchor Kowalczyk's 30-year academic conscience",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Touché, Mr. Lindner. Read that certified Boston transcript beside two paid advisory resignations, and my twelve-month postponement stops looking like prudence and starts looking like letting a commercial actuary rent a one-year veto over double-blind peer review. You owned your 2024 Pages One through Six without whining, you waived every dime of royalties into open-data escrow until October 2028, AND you did not flinch when I proposed printing signed mathematical rebuttals straight beside your text, even from Julian Ferrara himself!",
        "Hear my exact motion for tomorrow at one-fifteen PM, Evelyn: I will NOT ask my board to print Chapters Three and Four as an uncontested triumph. I am putting forward an Unredacted Open Named Peer-Review Forum Mandate with a ten-day signed mathematical counter-reply window before final print lock! If our remaining skeptic, Professor Patricia Brennan, sees you standing wholly open to signed actuarial refutation with zero personal royalties, we have a real fight tomorrow. Good morning, all of you. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_bernard_kowalczyk",
            magnitude=50,
            changes={
                "emotional": "flinty_direct_examination -> austere_principled_resolve",
                "social_relational": "abandoned_12_month_deferral_to_champion_open_named_peer_review_forum",
            },
            cause="Kowalczyk withdraws his 12-month deferral and commits to championing an Open Named Peer-Review Forum Mandate",
        ),
        "",
        "DR. EVELYN PARK",
        "One-fifteen PM sharp tomorrow inside our assembly chamber, Bernard! And thank you for holding the true standard of this press! Now get back across the river, Ms. Hale and Mr. Lindner; Claire Hargrove needs you outside State Street's glass at four-thirty to save Victor Castellano's hospital!",
    ])
    beats.append((p220, {
        "turn_metadata": {
            "beat_id": 220,
            "scene_title": "The Seventh Chair",
            "location_id": "loc_harvard_bookshop_cafe",
            "in_world_timestamp": "2027-03-18T10:45:00Z",
            "in_world_day_label": "Thursday, Mar 18, 2027 - 10:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 25 minutes",
            "calendar_check": "Advances monotonically +26h 25m from 2027-03-17T08:20:00Z to 2027-03-18T10:45:00Z (Thu Mar 18 morning in Harvard Square).",
            "why_cut_here": "Plants Season 4 Act II's second new intricate conditional trigger (trg_editorial_board_open_forum_standard on Prof. Bernard Kowalczyk), converts his 12-month deferral into a razor-sharp 10-day Open Named Peer-Review Forum test, and sets up Friday's 7-to-6 board climax and Julian Ferrara's Act III mathematical duel.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad, Miriam, Nora, and Park want Chair Kowalczyk to reject a 12-month commercial veto; Kowalczyk demands proof that Konrad will face signed adversarial mathematical rebuttal with zero personal royalties before October 2028.",
                    "what_if_they_fail": "Kowalczyk votes deferral Friday, locking a 7-to-6 defeat that buries Chapters 3-4 for a year.",
                    "why_now": "Exactly 26.5 hours remain before Friday March 19's 1:15 PM full NEUP Editorial Board vote.",
                },
                "value_charge_flip": "neup_seventh_chair: cautious_deferral_author -> fierce_open_named_peer_review_guardian",
                "active_opposition_and_clock": "Friday March 19 1:15 PM contested NEUP Editorial Board vote (with skeptic Prof. Patricia Brennan leading the 6 deferral votes) + Baystate's 4:30 PM stabilization session.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Convincing an incorruptible thirty-year university-press historian that delaying verified math after a commercial leak destroys institutional neutrality without asking him to abandon rigorous editorial safeguards.",
            "pressure_and_dilemma": "Winning Kowalczyk's 7th chair requires opening Chapters 3-4 to a brutal 10-day Open Named Peer-Review Forum where Julian Ferrara himself can attack every equation in print, while waiving all royalties into public open-data escrow until October 2028.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora keeps her tone pure four-decimal verification, reinforcing Kowalczyk's scholarly respect cleanly.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire and Rachel finalize Massachusetts's Chapter 176J stabilization pool term sheet ahead of 4:30 PM.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park's Bylaw 7 conflict standard converges cleanly with Kowalczyk's newly planted Open-Forum Peer-Review Standard.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado meets Claire and Rachel at State Street at 4:30 PM with Governor's budget counsel's verdict on Baystate.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "active_latent",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Castellano waits in Springfield for Massachusetts's 4:30 PM stabilization term sheet.",
                },
                {
                    "trigger_id": "trg_editorial_board_open_forum_standard",
                    "status": "firing",
                    "targets": ["npc_bernard_kowalczyk"],
                    "interaction_or_collision": "Newly planted onto Chair Kowalczyk's 30-year academic-press conscience; commits him to champion a 10-day Open Named Peer-Review Forum Mandate tomorrow at 1:15 PM.",
                },
            ],
            "who_knows_what": {
                "npc_bernard_kowalczyk": {
                    "knows": ["Konrad owned his 2024 Pages 1-6 cleanly, waived personal royalties into public escrow until Oct 2028, and accepted printing signed mathematical counter-critiques even from Julian Ferrara", "Delgado's certified Page 118 slip proves commercial breach of blind review", "Board skeptic Prof. Patricia Brennan will still press hard for 12-month deferral tomorrow"],
                    "falsely_believes": ["Julian Ferrara would never dare waive double-blind anonymity to debate Chapters 3-4 under his own name"],
                    "hides": ["Quiet exhilaration remembering why he first joined an academic editorial board thirty years ago"],
                    "must_not_know": ["That Ferrara is already drafting a 40-page signed actuarial counter-rebuttal ready to register the instant the board votes"],
                    "nested_tom": ["Kowalczyk believes Evelyn Park was right to stand her ground under Bylaw 7"],
                },
                "npc_evelyn_park": {
                    "knows": ["Kowalczyk abandoned his 12-month deferral and will champion an Open Named Peer-Review Forum Mandate tomorrow at 1:15 PM", "Prof. Patricia Brennan remains the fiercest voice among the six skeptical board members"],
                    "falsely_believes": ["Once the board votes 7-to-6 tomorrow, NEUP's publication path is completely smooth"],
                    "hides": ["Deep relief seeing her thirty-year colleague stand back on the side of fearless peer review"],
                    "must_not_know": ["That Julian Ferrara will file an overnight anonymity waiver and register as Named Mathematical Opponent #1 right after tomorrow's vote"],
                    "nested_tom": ["Park knows Konrad's royalty waiver and open-rebuttal pledge removed every ethical objection Brennan can raise"],
                },
            },
            "cause_and_effect": "Beat 219 6-to-6 board tie -> Because Konrad meets Chair Kowalczyk without begging, pairs Annika Vogel's Dec 4 scope order with Page 118, waives all press royalties until Oct 2028, and embraces a 10-day Open Named Peer-Review Forum -> Kowalczyk locks trg_editorial_board_open_forum_standard and flips to champion Open Review at Friday's 1:15 PM vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_bernard_kowalczyk",
                    "obvious_cliche_reaction": "Melts immediately at Nora's numbers and promises unanimous victory tomorrow.",
                    "original_chosen_reaction": "Demands Konrad waive personal royalties until Oct 2028 and accept a rigorous 10-day Open Named Peer-Review Forum open even to Julian Ferrara himself, while warning honestly that Prof. Patricia Brennan will still fight them tomorrow.",
                    "new_light_reframe": "Makes the board victory genuinely earned and plants the exact structural launchpad for Act III's signed mathematical duel.",
                    "voice_fingerprint_check": "Crisp, seasoned Cambridge historian ('speak like historians who dislike pious fog', 'letting a commercial actuary rent a one-year veto').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere scholarly satisfaction watching an uncompromising press chair hold real academic craft above fear.",
                    "whole_life_pressure": "Crossing back to State Street by 4:30 PM to sit cleanly outside Claire's glass door for Baystate's stabilization bridge.",
                    "sensory_perceptions": {"sight": "Kowalczyk tapping his spectacles firmly atop Vogel's December 4 ruling and Page 118", "hearing": "Quiet hum of the NEUP board tape recorder capturing every word", "touch_and_kinesthetics": "Intact Bern slip resting cool beneath his thumb", "smell": "Old cedar bookshelves and tea", "taste": "Clean water"},
                    "triggered_memories": ["Beat 138 offering Thomas Vermeer a live falsifiable benchmark with a pledge to print a correction if disproved"],
                    "emotions": {"surface_emotion": "austere calm precision", "hidden_underlying_emotion": "quiet thrill at the prospect of defending Chapters 3-4 openly on pure math"},
                    "needs": ["Get back across the river for 4:30 PM at State Street while keeping Bern's unpaid rail spotless"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_bernard_kowalczyk",
                    "entity_type": "human",
                    "unconscious_effects": "trg_editorial_board_open_forum_standard firing with the force of thirty years of academic stewardship.",
                    "whole_life_pressure": "Rewriting his board agenda packet before 3:00 PM so all thirteen voting members receive the Open Named Peer-Review Forum Mandate tonight.",
                    "sensory_perceptions": {"sight": "Konrad accepting signed actuarial rebuttal without half a second of hesitation", "hearing": "Nora's remarkably restrained four-decimal summary", "touch_and_kinesthetics": "Silver beard brushed once as he closes his tweed jacket", "smell": "Bookshop paper and damp wool", "taste": "Warm tea"},
                    "triggered_memories": ["1994 Harvard press vote standing firm for open scientific publication against commercial legal intimidation"],
                    "emotions": {"surface_emotion": "austere decisive resolve", "hidden_underlying_emotion": "quiet respect for a censured author who refused to ask for a single special favor"},
                    "needs": ["Draft the formal 10-day Open Named Peer-Review Forum Mandate and prepare to meet Prof. Patricia Brennan tomorrow at 1:15 PM"],
                    "intentions": "Walk straight back to NEUP with Evelyn Park to distribute the revised motion before 3:00 PM.",
                    "internal_monologue": "Zero royalties until October 2028, full acceptance of signed actuarial rebuttal, and certified proof of commercial breach. Patricia Brennan is going to fight hard tomorrow, and I am proud to hold chair seven.",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror soaring as Bylaw 7 aligns cleanly with her chair's open-forum standard.",
                    "whole_life_pressure": "Distributing the revised board motion and securing room setup for tomorrow's 1:15 PM vote.",
                    "sensory_perceptions": {"sight": "Bernard's shoulders straightening with unmistakable thirty-year pride", "hearing": "The tape recorder clicking shut cleanly", "touch_and_kinesthetics": "Bylaw 7 folder firm under her arm", "smell": "Bookshop cedar", "taste": "Dry Earl Grey"},
                    "triggered_memories": ["Beat 197 daring to launch Bylaw 7 without knowing whether her own board would hold"],
                    "emotions": {"surface_emotion": "crisp triumphant poise", "hidden_underlying_emotion": "deep gratitude toward Miriam and Konrad for reading Bernard accurately"},
                    "needs": ["Lock every procedural notice for tomorrow's 1:15 PM full board assembly"],
                    "intentions": "Walk back to NEUP beside Kowalczyk and circulate the revised motion.",
                    "internal_monologue": "Bernard flipped cleanly on pure scholarly principle. Tomorrow at one-fifteen we face Patricia Brennan and lock the seven-to-six vote in daylight.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause gleaming with disciplined pride.",
                    "whole_life_pressure": "Preparing her concise four-minute verification presentation for tomorrow's 1:15 PM board assembly.",
                    "sensory_perceptions": {"sight": "Kowalczyk nodding appreciatively at her restrained mathematical summary", "hearing": "Evelyn Park's warm tone replacing Monday's sharp clash", "touch_and_kinesthetics": "Closed replication binder light in her hand", "smell": "Paper and crisp March air", "taste": "Clean espresso"},
                    "triggered_memories": ["Beat 148 watching President Richard Halstead flip in Amherst on pure engineering math"],
                    "emotions": {"surface_emotion": "bright controlled satisfaction", "hidden_underlying_emotion": "quiet pride realizing she kept her cool and helped flip the deciding chair"},
                    "needs": ["Polish tomorrow's four-minute empirical readout and head to State Street at 4:30 PM"],
                    "intentions": "Cross to Boston with Miriam and Konrad after lunch.",
                    "internal_monologue": "A ten-day Open Named Peer-Review Forum where any actuary has to sign their own name to attack the math? Bring it on.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quiet radiant pride watching Konrad win an honest historian purely by waiving shelter.",
                    "whole_life_pressure": "Checking her phone for Claire's State Street update ahead of 4:30 PM.",
                    "sensory_perceptions": {"sight": "Konrad gathering Annika Vogel's December 4 order cleanly beside his Bern slip", "hearing": "Kowalczyk's resonant approval of the royalty escrow", "touch_and_kinesthetics": "Warm wool collar pulled snug against March wind", "smell": "Cedarwood and coffee", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 58 standing unscripted before AARC trusting plain daylight over velvet tactics"],
                    "emotions": {"surface_emotion": "clear warm pride", "hidden_underlying_emotion": "deep joy seeing Konrad's book earn a real fight on pure open craft"},
                    "needs": ["Cross to State Street at 4:30 PM so Massachusetts secures Baystate's stabilization bridge before Friday"],
                    "intentions": "Walk out into Harvard Square sunshine beside Konrad and Nora.",
                    "internal_monologue": "Bernard Kowalczyk just chose fearless peer review over a twelve-month commercial veto. Now let us make sure Victor Castellano's nurses stay protected at four-thirty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless unpaid archival instinct digging straight through public CMS Federal Register dockets.",
                    "whole_life_pressure": "Printing Northstar's public CMS 1332 Innovation Waiver filing at Montpelier's terminal before calling State Street at 4:30 PM.",
                    "sensory_perceptions": {"sight": "Appendix C of Northstar's CMS 1332 Waiver glowing crisp on the municipal monitor", "hearing": "Quiet Montpelier library radiator ticking", "touch_and_kinesthetics": "Left knee propped up beside Ruth's thermos", "smell": "Warm library oak", "taste": "Ginger tea"},
                    "triggered_memories": ["Beat 165 pulling page 19 of Senate Appropriations' omnibus text out of public records in Montpelier"],
                    "emotions": {"surface_emotion": "dry delighted amazement", "hidden_underlying_emotion": "sharp satisfaction catching Northstar recycling its disproved 2024 salaried tech/finance cohort straight onto a federal CMS petition"},
                    "needs": ["Deliver the CMS 1332 Appendix C catch live on State Street's 4:30 PM speakerphone"],
                    "intentions": "Call Claire Hargrove's State Street desk at 4:30 PM sharp with Northstar's public CMS 1332 footnote.",
                    "internal_monologue": "Unbelievable! Northstar pasted the EXACT SAME 2024 salaried tech-and-finance baseline Rachel disproved in Boston straight into Appendix C of their federal CMS 1332 waiver petition. Wait until Martha Delgado hears this at four-thirty.",
                    "offscreen_activity": "Downloads Northstar's public federal CMS 1332 Innovation Waiver Appendix C from Montpelier's reading-room terminal and discovers they recycled the disproved 2024 salaried cohort.",
                },
            ],
        },
        "screenplay_beat": {"script": s220},
        "player_handoff": {
            "active_dilemma": "Prof. Bernard Kowalczyk locked trg_editorial_board_open_forum_standard, abandoning his 12-month deferral to champion a 10-day Open Named Peer-Review Forum Mandate tomorrow at 1:15 PM after Konrad accepted signed actuarial rebuttals and zero royalties until Oct 2028.",
            "prompt": "Cross back to State Street at 4:30 PM Thursday, March 18, take your silent hallway chair outside the frosted door, and listen as Martha Delgado locks Baystate's Chapter 176J stabilization pool while Prof. Gert drops his federal CMS 1332 bombshell.",
        },
    }))

    return beats


def build_beats_221_to_224() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 221-224 (Thursday Mar 18 afternoon -> Friday Mar 19 evening)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 221: Thu Mar 18, 2027 - 4:30 PM | Massachusetts Open Audit Board Office | "The State Reinsurance Pool"
    # =========================================================================
    p221 = (
        "Advancing five hours and forty-five minutes across the river to 4:30 PM Thursday, March eighteenth inside the "
        "fluorescent-lit corridor outside Massachusetts's Open Civic Utility Audit Board suite on State Street, I keep "
        "my winter coat buttoned and take my familiar wooden chair cleanly two feet outside the open frosted-glass "
        "threshold beside my self-paid T receipt and intact October 2028 Bern censure slip so zero Massachusetts "
        "insurance or utility consulting crosses my rail. Listening silently as Chief Examiner Martha Delgado places "
        "Governor's budget counsel's counter-signed Chapter One-Seventy-Six-J State Reinsurance Stabilization Pool "
        "term sheet onto oak for Victor Castellano on speaker from Springfield, I watch Claire Hargrove and Dr. "
        "Rachel Solis light up the exact instant Prof. Gert breaks onto line two from Montpelier's public archive "
        "with Appendix C of Northstar's federal CMS Thirteen-Thirty-Two Waiver petition."
    )
    s221 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - LATE AFTERNOON",
        "",
        "Late March sun cuts across State Street steel desks and four open utility charts. Konrad sits outside the open frosted doorway beside his intact Bern slip as Chief Examiner Martha Delgado lays a blue-ribboned term sheet beside Claire, Rachel, Nora, and Miriam while Victor Castellano and Prof. Gert connect live on speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_audit_board",
            magnitude=25,
            changes={
                "lighting": "late_thursday_march_sunlight_across_state_street_steel_desks",
                "atmosphere": "stabilization_pool_breakthrough_and_cms_1332_revelation",
            },
            cause="Delgado delivers the counter-signed Chapter 176J State Reinsurance Stabilization Pool term sheet while Prof. Gert calls from Montpelier",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ch176j_reinsurance_stabilization_pool",
            magnitude=75,
            changes={
                "ownership_possession": "npc_martha_delgado_and_governors_budget_counsel_transmitted_to_npc_victor_castellano",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "counter_signed_chapter_176j_state_reinsurance_stabilization_pool_covering_baystate_34m_safety_net_corridor_with_zero_vendor_kickbacks",
            },
            cause="Massachusetts delivers a lawful Chapter 176J stabilization pool protecting Baystate's $34M stop-loss corridor through March 31",
        ),
        "",
        "MARTHA DELGADO",
        "Ink dry from Governor's budget counsel twenty minutes ago, Victor! Modeled cleanly off Dorchester's transparent municipal reserve math that Dr. Solis built yesterday, zero private vendor kickbacks, zero hidden surcharges: Massachusetts hereby authorizes a Chapter One-Seventy-Six-J Interim State Reinsurance Stabilization Pool backstopping Baystate Regional's thirty-four-million-dollar safety-net corridor cleanly past March thirty-first! Exception One on your hospital promise stays locked shut; twelve hundred Springfield nurses keep every cent of payroll!",
        "",
        "VICTOR CASTELLANO (OVER SPEAKER)",
        "My Springfield CFO just confirmed the PDF hit our inbox, Martha; you kept your word down to the decimal, and my board trustees just voted unanimously to stand firm! Wait until you hear what landed on my private line an hour ago, Claire: the CEO of ONE of Northstar's two remaining Boston hospital networks called me off the record asking how fast Baystate got out of Holdings' stop-loss collar and asking to see Dr. Solis's fourteen-point-six-percent ER table! Their cartel is cracking from inside! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_victor_castellano",
            magnitude=50,
            changes={
                "emotional": "urgent_cornered_stewardship -> fierce_vindicated_resolve",
                "knowledge_gained": "ma_ch176j_stabilization_pool_signed_and_second_hospital_network_quietly_reaching_out",
            },
            cause="Massachusetts delivers Baystate's $34M stabilization bridge and a second hospital CEO quietly inquiries about defecting",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_hospital_stop_loss_daylight_oath",
            trigger_id="trg_hospital_stop_loss_daylight_oath",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Signed stabilization pool keeps Exception One closed and strengthens Castellano's daylight stand",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Hold onto your hats on State Street, because Montpelier's unpaid senior fellow just cracked Northstar's federal Washington front wide open! Pension still permanently gone, Tobias still at absolute zero contact in Burlington chambers honoring Judge Morales's First Circuit wall, and read Appendix C of Northstar's public federal CMS Section Thirteen-Thirty-Two Innovation Waiver petition I just pulled off the Federal Register!",
        "Julian Ferrara's federal attorneys told Washington that Massachusetts's May first freeze risks sixty-two million dollars in federal ER-avoidance savings! Look at Footnote Four of their federal Appendix C: Northstar pasted the EXACT SAME 2024 salaried tech-and-finance employer cohort with paid daytime clinic leave that Dr. Solis already disproved in Boston, WITHOUT disclosing Baystate's fourteen-point-six-percent shift-worker ER surge or Judge Cho's Rutledge ruling! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_cms_1332_appendix_c_catch",
            magnitude=75,
            changes={
                "ownership_possession": "npc_prof_gert_extracted_from_public_federal_register",
                "spatial_location": "montpelier_reading_room_transmitted_to_ma_doi",
                "functional_or_digital_state": "proves_northstar_federal_cms_1332_waiver_recycled_disproved_2024_salaried_cohort_omitting_baystate_er_surge",
            },
            cause="Prof. Gert exposes Northstar recycling its disproved 2024 salaried baseline straight onto a federal CMS 1332 waiver petition",
        ),
        "",
        "RACHEL SOLIS",
        "They pasted the 2024 salaried tech cohort straight onto a federal CMS Thirteen-Thirty-Two filing?! Martha, under federal waiver completeness rules, submitting an unadjusted commercial salaried baseline while concealing a fourteen-point-six-percent shift-worker ER spike gets their entire federal subsidy threat bounced before March twenty-ninth!",
        "",
        "CLAIRE HARGROVE",
        "Every line wholly public, zero HIPAA records touched, and Tobias stays completely clear of federal dockets! Send Appendix C straight to the Massachusetts Attorney General's federal team tonight, Martha! And tomorrow at one-fifteen PM in Cambridge, Miriam, Nora, and Konrad walk into New England University Press's mahogany horseshoe for Chair Kowalczyk's seven-to-six floor vote!",
        "",
        "MIRIAM",
        "Baystate's nurses protected in ink, a second hospital network wobbling, Northstar caught recycling a disproved baseline at CMS, and thirteen editors waiting tomorrow at one-fifteen. Thank you, Arthur; see you on speaker after the gavel drops tomorrow!",
    ])
    beats.append((p221, {
        "turn_metadata": {
            "beat_id": 221,
            "scene_title": "The State Reinsurance Pool",
            "location_id": "loc_ma_audit_board",
            "in_world_timestamp": "2027-03-18T16:30:00Z",
            "in_world_day_label": "Thursday, Mar 18, 2027 - 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h 45m from 2027-03-18T10:45:00Z to 2027-03-18T16:30:00Z (Thu Mar 18 late afternoon on State Street).",
            "why_cut_here": "Pays off Baystate's Chapter 176J stabilization pool cleanly (closing Exception One on Castellano's trigger), reveals a second hospital CEO quietly wobbling, and hands Massachusetts DOI a lethal public-record weapon against Northstar's federal CMS 1332 waiver ahead of March 29.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado and Claire want to shield Baystate's $34M stop-loss corridor and dismantle Northstar's CMS 1332 federal subsidy threat; Castellano wants concrete state budget signatures before his board panics.",
                    "what_if_they_fail": "If Baystate loses its $34M stop-loss line or CMS freezes federal subsidies, Beacon Hill caves before March 29.",
                    "why_now": "Baystate's 14-day credit review ticks toward March 31 and tomorrow at 1:15 PM NEUP's full editorial board votes.",
                },
                "value_charge_flip": "reinsurance_and_cms_front: baystate_under_14day_threat -> shielded_by_ch176j_pool_with_cms_appendix_c_exposed",
                "active_opposition_and_clock": "Tomorrow Friday March 19 1:15 PM NEUP full board vote + Monday March 29 U.S. District Court ERISA hearing + March 31 Baystate stop-loss review.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Delivering real fiscal protection to an ally who risked twelve hundred nurses' payrolls while building an unassailable federal record completely without touching Tobias Marsh's First Circuit firewall.",
            "pressure_and_dilemma": "Even with Baystate shielded and CMS Appendix C cracked, tomorrow's 1:15 PM NEUP board vote still hangs on holding 7 votes against Prof. Patricia Brennan's fierce deferral push.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora stands ready to deliver her four-decimal verification readout before NEUP's 13-member board tomorrow.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire routes Prof. Gert's public CMS Appendix C catch straight to Massachusetts AG federal counsel.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park prepares final Bylaw 7 packets for Friday 1:15 PM assembly.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado delivers the counter-signed Chapter 176J stabilization pool and arms Massachusetts against Northstar's CMS 1332 filing.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "firing",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Massachusetts's signed stabilization pool locks Exception One closed and emboldens a second hospital network to call Castellano.",
                },
                {
                    "trigger_id": "trg_editorial_board_open_forum_standard",
                    "status": "active_latent",
                    "targets": ["npc_bernard_kowalczyk"],
                    "interaction_or_collision": "Kowalczyk circulates the Open Named Peer-Review Forum Mandate to all 13 NEUP board members tonight.",
                },
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Governor's budget counsel signed Baystate's Chapter 176J State Reinsurance Stabilization Pool", "A second hospital network CEO quietly contacted Castellano asking for Rachel's 14.6% ER table", "Northstar's CMS 1332 Appendix C recycled the disproved 2024 salaried tech/finance baseline"],
                    "falsely_believes": ["Julian Ferrara will stay strictly focused on federal court and CMS rather than stepping personally into NEUP's academic peer-review forum"],
                    "hides": ["Quiet veteran satisfaction watching Massachusetts's statutory integrity outlast corporate coercion"],
                    "must_not_know": ["That Ferrara is signing a written waiver of double-blind anonymity tonight to register as NEUP's Named Mathematical Opponent #1"],
                    "nested_tom": ["Delgado believes Claire and Rachel gave the AG's federal team a devastating CMS rebuttal"],
                },
                "npc_victor_castellano": {
                    "knows": ["Baystate's $34M safety-net corridor is backed in ink by Massachusetts's Chapter 176J stabilization pool", "A second hospital network CEO just reached out privately"],
                    "falsely_believes": ["Northstar Holdings will quietly back off once the stabilization pool is announced"],
                    "hides": ["Immense relief calling his Springfield CFO tonight with nurses' payrolls secure"],
                    "must_not_know": ["That Julian Ferrara is simultaneously preparing a 40-page technical rebuttal for NEUP's open forum"],
                    "nested_tom": ["Castellano respects Martha Delgado completely for honoring her Worcester commitment"],
                },
            },
            "cause_and_effect": "Beat 219 Baystate 14-day stop-loss threat -> Because Martha Delgado delivers the counter-signed Chapter 176J stabilization pool while Prof. Gert catches Northstar recycling its disproved 2024 salaried cohort inside CMS 1332 Appendix C -> Baystate's nurses stay protected, a second hospital wobbles, and Massachusetts enters tomorrow's NEUP board climax with massive momentum.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha_delgado",
                    "obvious_cliche_reaction": "Boasts that Northstar is finished across both state and federal law.",
                    "original_chosen_reaction": "Delivers the exact Chapter 176J stabilization pool cleanly without grandstanding and immediately routes Gert's CMS catch straight to the Attorney General's federal team.",
                    "new_light_reframe": "Maintains realistic regulatory discipline where every gain is concrete paperwork rather than rhetoric.",
                    "voice_fingerprint_check": "Crisp Boston statutory cadence ('Ink dry from Governor's budget counsel twenty minutes ago', 'zero private vendor kickbacks').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet grounded poise watching every piece of Massachusetts's civic machinery hold clean without crossing Bern's wall by a millimeter.",
                    "whole_life_pressure": "Preparing his brief, unvarnished opening statement for Friday 1:15 PM inside NEUP's mahogany assembly chamber.",
                    "sensory_perceptions": {"sight": "Delgado's blue-ribboned Chapter 176J term sheet glowing under State Street fluorescent light", "hearing": "Castellano's deep voice steadying with unmistakable relief over speaker", "touch_and_kinesthetics": "Hard wooden hallway chair two feet outside the glass door", "smell": "State office toner and cool corridor air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 108 Dorchester clearing noon cleanly on open arithmetic and local surety"],
                    "emotions": {"surface_emotion": "austere steady calm", "hidden_underlying_emotion": "deep quiet pride watching Prof. Gert still strike gold from Montpelier's public terminal"},
                    "needs": ["Return to Cambridge with Miriam and Nora and prepare cleanly for tomorrow's 1:15 PM full NEUP Editorial Board vote"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath firing smoothly into federal coordination.",
                    "whole_life_pressure": "5:30 PM meeting with the Assistant Attorney General handling March 29's U.S. District Court ERISA brief.",
                    "sensory_perceptions": {"sight": "Prof. Gert's faxed CMS Appendix C page printing out crisp beside Rachel's binder", "hearing": "Castellano reporting a second hospital CEO quietly calling Springfield", "touch_and_kinesthetics": "Reading glasses tapping crisp against her legal pad", "smell": "Fresh laser print and black coffee", "taste": "Bitter roast"},
                    "triggered_memories": ["Twenty-four years watching cartels crack the instant a second player asks for the exit numbers"],
                    "emotions": {"surface_emotion": "flinty veteran satisfaction", "hidden_underlying_emotion": "sharp anticipation handing CMS Appendix C to the Attorney General at 5:30 PM"},
                    "needs": ["Transmit CMS Appendix C to the AG's federal team immediately and guard Baystate's pool"],
                    "intentions": "Walk straight over to the Attorney General's office at 5:15 PM.",
                    "internal_monologue": "Recycling a disproved 2024 salaried tech cohort onto a federal CMS 1332 filing after Judge Cho ruled on Rutledge? The Attorney General's federal team is going to frame Appendix C on their wall.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule humming steadily with zero jurisdictional friction.",
                    "whole_life_pressure": "Ensuring Worcester, Springfield, and Lowell utility teams close Week Four smoothly on Friday.",
                    "sensory_perceptions": {"sight": "Konrad's calm buttoned-coat silhouette outside her frosted glass", "hearing": "Prof. Gert's dry cheerfulness confirming Tobias stays 100% isolated", "touch_and_kinesthetics": "Steel desk cool beneath her fingers", "smell": "Office ink and March breeze", "taste": "Faint tea"},
                    "triggered_memories": ["Beat 185 countersigning Worcester, Springfield, and Lowell after Washington broke sixty to forty"],
                    "emotions": {"surface_emotion": "crisp tactical clarity", "hidden_underlying_emotion": "deep quiet gratitude that Baystate's nurses are safe"},
                    "needs": ["Back Delgado's federal AG prep and cheer on tomorrow's 1:15 PM NEUP board vote from Boston"],
                    "intentions": "Package CMS Appendix C alongside Rachel's shift-work tables for Delgado tonight.",
                    "internal_monologue": "Baystate shielded, a second hospital wobbling, CMS Appendix C cracked wide open, and Tobias spotless in Burlington. Now Cambridge wins seven to six tomorrow.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Razor empirical focus watching her 2024 salaried-cohort catch hit federal CMS.",
                    "whole_life_pressure": "Uploading the zero-PII CMS comparison annex cleanly before evening.",
                    "sensory_perceptions": {"sight": "Footnote Four of Northstar's federal Appendix C matching her Beat 200 discovery word for word", "hearing": "Castellano reporting another hospital CEO wants her 14.6% ER table", "touch_and_kinesthetics": "Pen flying across summary tabs", "smell": "Toner and strong coffee", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 200 spotting footnote eleven in Health Connector's archive at midnight"],
                    "emotions": {"surface_emotion": "electric analytical satisfaction", "hidden_underlying_emotion": "quiet awe that honest public arithmetic reaches all the way to Washington"},
                    "needs": ["Attach the clean zero-PII CMS Appendix C comparison sheet for Delgado's 5:30 PM AG session"],
                    "intentions": "Print and transmit the comparison sheet immediately.",
                    "internal_monologue": "Another hospital CEO asking for our fourteen-point-six-percent ER table, and Ferrara pasted the salaried tech cohort straight into federal CMS. Arithmetic never forgets.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quiet warmth seeing both fronts align honestly.",
                    "whole_life_pressure": "Checking her Friday afternoon schedule so she sits cleanly beside Konrad and Nora inside NEUP's assembly chamber.",
                    "sensory_perceptions": {"sight": "Konrad resting quietly outside the glass partition beside his intact Bern slip", "hearing": "Castellano's genuine relief over speakerphone", "touch_and_kinesthetics": "Warm wool scarf folded neat over her coat", "smell": "March air drifting down the stairwell", "taste": "Clean air"},
                    "triggered_memories": ["Beat 56 sitting through Dr. Okafor's final report knowing every real scar stayed honored"],
                    "emotions": {"surface_emotion": "bright grounded steadiness", "hidden_underlying_emotion": "deep quiet pride walking beside Konrad into tomorrow's mahogany chamber"},
                    "needs": ["Get Konrad and Nora across the river to rest cleanly before tomorrow's 1:15 PM NEUP board vote"],
                    "intentions": "Ride back to Cambridge with Konrad and Nora once Delgado heads to the AG's office.",
                    "internal_monologue": "Victor's nurses are safe, CMS Appendix C is wide open, and tomorrow at one-fifteen thirteen editors decide whether On Social Gravity and Unrigged Choice lives in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_patricia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty-two years of legal-bioethics caution convinced that publishing Chapters 3-4 mid-federal-litigation invites avoidable fiduciary harm.",
                    "whole_life_pressure": "Reading Prof. Kowalczyk's newly circulated Open Named Peer-Review Forum motion in her Cambridge law study while drafting her fierce Friday rebuttal.",
                    "sensory_perceptions": {"sight": "Kowalczyk's revised board packet open beside Northstar's federal ERISA docket summary", "hearing": "Cambridge twilight rain ticking against study glass", "touch_and_kinesthetics": "Fountain pen underlining '19 remaining months on Bern censure'", "smell": "Old law reporters and Earl Grey", "taste": "Dry tea"},
                    "triggered_memories": ["2019 pharmaceutical press libel threat that nearly forced NEUP to mortgage its backlist"],
                    "emotions": {"surface_emotion": "stern fiduciary conviction", "hidden_underlying_emotion": "genuine surprise that Bernard Kowalczyk flipped off his own deferral memo"},
                    "needs": ["Hold all six deferral votes together at 1:15 PM Friday and test whether Kowalczyk's open-forum safeguard truly insulates NEUP"],
                    "intentions": "Challenge Konrad Lindner and Bernard Kowalczyk sharply at tomorrow's 1:15 PM board assembly.",
                    "internal_monologue": "Bernard flipped off his own twelve-month deferral in twenty-four hours? Fine. Tomorrow at one-fifteen I hold all six votes on the fiduciary standard and see whether Lindner actually means zero royalties and open rebuttal.",
                    "offscreen_activity": "Prepares her formal fiduciary case for the 12-month deferral motion ahead of Friday's 1:15 PM NEUP Editorial Board assembly.",
                },
            ],
        },
        "screenplay_beat": {"script": s221},
        "player_handoff": {
            "active_dilemma": "Massachusetts delivered Baystate's counter-signed Chapter 176J stabilization pool, a second hospital network quietly reached out to Castellano, and Prof. Gert caught Northstar recycling its disproved 2024 salaried cohort inside federal CMS 1332 Appendix C.",
            "prompt": "Enter New England University Press's mahogany assembly chamber at 1:15 PM Friday, March 19 beside Miriam and Nora with your intact October 2028 Bern censure slip face-up, face all thirteen voting board members and conservative skeptic Prof. Patricia Brennan, and put your zero-royalty open-forum commitment onto the permanent record.",
        },
    }))

    # =========================================================================
    # BEAT 222: Fri Mar 19, 2027 - 1:15 PM | NEUP Assembly Chamber | "The Mahogany Horseshoe"
    # CLOCK 2 CLIMAX PART 1 (Contested Full NEUP Editorial Board Open-Review Vote!)
    # =========================================================================
    p222 = (
        "Advancing twenty hours and forty-five minutes into crisp, sunlit Friday afternoon at 1:15 PM, March nineteenth "
        "inside New England University Press's dark-mahogany assembly chamber in Cambridge, I take the single unpaid "
        "author witness seat opposite the thirteen-member Editorial Board horseshoe beside wholly trigger-free Miriam "
        "and Dr. Nora Lindholm, laying my intact October 2028 Bern censure order cleanly face-up beside my bound "
        "Chapters Three and Four proofs. Listening without flinching as senior board skeptic Prof. Patricia Brennan "
        "presses the strongest principled fiduciary case for a twelve-month deferral citing federal court crossfire "
        "and my nineteen remaining months on Bern, I answer plainly when Chair Prof. Bernard Kowalczyk recognizes me "
        "on the permanent minutes: confirming that I ask zero days off October 2028, waive one hundred percent of "
        "personal press royalties prior to October 2028 into public open-data library escrow, and consent wholly to "
        "printing signed mathematical counter-critiques directly beside Chapters Three and Four in full daylight."
    )
    s222 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON",
        "",
        "Bright March sunlight angles through leaded glass over a thirteen-seat mahogany horseshoe. Chair Prof. Bernard Kowalczyk presides beside Dr. Evelyn Park as board skeptic Prof. Patricia Brennan, sixty-one, crisp charcoal suit above silver reading spectacles, taps Konrad's intact Bern order opposite Konrad, Miriam, and Nora. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_neup_assembly_chamber",
            magnitude=50,
            changes={
                "lighting": "crisp_friday_march_sunlight_across_neup_mahogany_horseshoe",
                "atmosphere": "contested_full_editorial_board_open_review_showdown",
            },
            cause="Clock 2 opens at 1:15 PM Friday March 19 before all 13 voting members of the NEUP Editorial Board",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_patricia_brennan",
            magnitude=50,
            changes={
                "location": "neup_assembly_chamber",
                "age": 61,
                "role": "neup_editorial_board_law_and_bioethics_skeptic",
                "emotional": "stern_fiduciary_conviction -> sharp_cross_examining_focus",
            },
            cause="Prof. Patricia Brennan leads the six skeptical board members arguing for a 12-month deferral",
        ),
        "",
        "PROF. PATRICIA BRENNAN",
        "Let us keep sentiment out of this horseshoe, Bernard and Evelyn. I do not take one dime from Northstar Actuarial Group, and I find Referee B's Page One-Eighteen leak just as offensive as you do. That does NOT erase my fiduciary duty to this press's endowment! Three days ago Northstar filed federal ERISA litigation in United States District Court, AND Mr. Lindner STILL carries nineteen real months on an active Swiss federal censure! Why rush Chapters Three and Four into print during live federal litigation when a clean twelve-month deferral lets every court docket settle without risking libel bankruptcy?",
        "",
        "DR. EVELYN PARK",
        "Answer your own question under Press Bylaw Seven, Patricia! Entered into your packets are Martha Delgado's ribbon-certified Massachusetts transcript proving Northstar's Chief Actuary cited unpublished page one-eighteen from our confidential blind-review packet, PLUS our accounting ledger proving BOTH resigning medical-policy editors sat on Northstar's paid advisory council, PLUS Suffolk Superior Court's anti-SLAPP docket showing Northstar's own defamation firm lost fee sanctions two years ago! Postpone twelve months right after a commercial vendor breaks double-blind secrecy, and every regulated industry in America learns that two paid advisors buy a one-year editorial pocket veto! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Evelyn Park enters certified Page 118 and Northstar's paid advisory ledger directly onto the full board record",
        ),
        "",
        "NORA",
        "And on pure empirical verification, Professor Brennan, zero rhetoric: a retired MIT econometrician independently replicated every equation across eighty pages of Chapters Three and Four to four decimal places, right beside twenty-one thousand open downloads on our Six-University ledger and Judge Raymond Cho's Rutledge ruling confirming aggregate denominators belong in public daylight! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_monograph_open_referee_clause",
            trigger_id="trg_monograph_open_referee_clause",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Nora anchors the open-review vote in independent 4-decimal MIT verification",
        ),
        "",
        "Silence settles across the thirteen seats as Konrad places his zero-royalty escrow and unconditional signed-rebuttal pledge cleanly onto the permanent minutes. Prof. Bernard Kowalczyk removes his spectacles and surveys the horseshoe.",
        "",
        "PROF. BERNARD KOWALCZYK",
        "Let the permanent minutes record Mr. Lindner's binding stipulations verbatim: zero days sought off October 2028, one hundred percent of personal press royalties waived into public open-data library escrow prior to October 2028, and unconditional consent to print signed mathematical counter-critiques directly beside Chapters Three and Four inside a ten-day Open Named Peer-Review Forum! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_editorial_board_open_forum_standard",
            trigger_id="trg_editorial_board_open_forum_standard",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Chair Kowalczyk enters Konrad's zero-royalty escrow and 10-day Open Named Peer-Review Forum stipulations directly onto the board roll",
        ),
        "",
        "PROF. PATRICIA BRENNAN",
        "An ironclad royalty waiver and ten days open for signed actuarial refutation... fair enough, Bernard, that removes personal gain, though I still fear federal crossfire and my vote stays NO. Call the roll, Chair, and let every member put their name on the page!",
        "",
        "PROF. BERNARD KOWALCZYK",
        "Clerk, call the roll on Motion One: Unredacted Publication of On Social Gravity and Unrigged Choice under a Ten-Day Open Named Peer-Review Forum Mandate. Chair votes last.",
    ])
    beats.append((p222, {
        "turn_metadata": {
            "beat_id": 222,
            "scene_title": "The Mahogany Horseshoe",
            "location_id": "loc_neup_assembly_chamber",
            "in_world_timestamp": "2027-03-19T13:15:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 45 minutes",
            "calendar_check": "Advances monotonically +20h 45m from 2027-03-18T16:30:00Z to 2027-03-19T13:15:00Z (Fri Mar 19 1:15 PM NEUP full board assembly).",
            "why_cut_here": "Delivers Clock 2's high-tension board debate against an intelligent, unbought fiduciary skeptic (Prof. Patricia Brennan), locks Konrad's zero-royalty escrow and open-rebuttal stipulation onto the minutes, and cuts cleanly right as the Clerk calls the 13-member roll.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evelyn Park, Nora, and Kowalczyk want 7 votes for the Open Named Peer-Review Forum Mandate; Prof. Patricia Brennan wants 7 votes for a cautious 12-month deferral protecting NEUP's endowment.",
                    "what_if_they_fail": "Chapters 3-4 are buried for twelve months right as Northstar fights federal ERISA and CMS 1332.",
                    "why_now": "Live Friday March 19 full Editorial Board roll call; Chair Kowalczyk votes 13th.",
                },
                "value_charge_flip": "neup_assembly_floor: tense_fiduciary_challenge -> roll_call_called_with_zero_royalty_and_open_rebuttal_stipulated",
                "active_opposition_and_clock": "Live 13-member roll call vote right now + Prof. Patricia Brennan holding six skeptical chairs.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Weighing a university press's real endowment vulnerability during live federal litigation against the irreversible institutional rot of rewarding commercial blind-review sabotage with a 12-month deferral.",
            "pressure_and_dilemma": "Even with Konrad waiving 100% of pre-2028 royalties and opening his equations to signed actuarial rebuttal, six honest scholars still vote NO out of genuine fiduciary caution.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora anchors the board debate in independent 4-decimal MIT verification and 21,000 open downloads.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire awaits Cambridge's vote tally from State Street while Massachusetts AG preps March 29's federal ERISA brief.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park enters certified Page 118 and Northstar's paid advisory ledger onto the full board record, driving Bylaw 7 straight to its vote.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's certified Page 118 transcript sits directly at the center of NEUP's board packet.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "active_latent",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Castellano secures Baystate's Springfield trustees under Massachusetts's signed stabilization pool.",
                },
                {
                    "trigger_id": "trg_editorial_board_open_forum_standard",
                    "status": "firing",
                    "targets": ["npc_bernard_kowalczyk"],
                    "interaction_or_collision": "Chair Kowalczyk locks the 10-day Open Named Peer-Review Forum Mandate onto the floor and calls the roll.",
                },
            ],
            "who_knows_what": {
                "npc_patricia_brennan": {
                    "knows": ["Konrad waived 100% of personal royalties before Oct 2028 into public escrow and accepted signed mathematical rebuttal", "Delgado's certified Page 118 slip proves commercial breach", "She still votes NO honestly out of endowment caution"],
                    "falsely_believes": ["All six deferral votes might pull one undecided member before Chair Kowalczyk votes"],
                    "hides": ["Genuine reluctant respect for Konrad waiving royalties without a trace of self-pity"],
                    "must_not_know": ["That NEUP General Counsel is already receiving an overnight written waiver from Julian Ferrara in the outer corridor"],
                    "nested_tom": ["Brennan knows Kowalczyk is about to break a 6-to-6 tie if the roll holds"],
                },
                "npc_bernard_kowalczyk": {
                    "knows": ["All 6 YES votes and all 6 NO votes appear locked, putting the deciding 7th vote squarely in his own hand", "Konrad's zero-royalty and signed-rebuttal stipulations make the board's record bulletproof"],
                    "falsely_believes": ["No commercial actuary will have the nerve to sign their own name into a 10-day open mathematical forum"],
                    "hides": ["Steady exhilaration preparing to cast the proudest vote of his thirty-year chairmanship"],
                    "must_not_know": ["That Julian Ferrara is about to register as Named Mathematical Opponent #1 five minutes after the gavel falls"],
                    "nested_tom": ["Kowalczyk knows Brennan will respect a clean 7-to-6 vote once the board speaks"],
                },
            },
            "cause_and_effect": "Beat 220 Kowalczyk flip -> Because Evelyn Park enters certified Page 118, Nora presents independent 4-decimal MIT verification, and Konrad stipulates zero pre-2028 royalties plus unconditional signed rebuttal against Prof. Patricia Brennan's fiduciary challenge -> Chair Kowalczyk calls the decisive 13-member roll call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_brennan",
                    "obvious_cliche_reaction": "Dramatically changes her mind mid-speech and switches to YES for a unanimous standing ovation.",
                    "original_chosen_reaction": "Credits Konrad's royalty waiver and open-rebuttal stipulation fairly while STILL holding her NO vote out of authentic endowment caution.",
                    "new_light_reframe": "Preserves real institutional friction and makes the 7-to-6 margin genuinely earned rather than cheap consensus.",
                    "voice_fingerprint_check": "Sharp legal-bioethics faculty voice ('removes personal gain, though I still fear federal crossfire and my vote stays NO').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total calm equilibrium putting his book's survival squarely on unshielded verification and zero personal profit.",
                    "whole_life_pressure": "Watching twelve faculty hands raise one by one across the mahogany horseshoe.",
                    "sensory_perceptions": {"sight": "Thirteen serious faces around dark gleaming mahogany beneath leaded glass", "hearing": "Patricia Brennan's honest NO followed by the clerk's crisp roll call", "touch_and_kinesthetics": "Bound Chapters 3-4 proofs resting flat beside his intact Bern order", "smell": "Aged mahogany, clothbound books, and March air", "taste": "Clean air"},
                    "triggered_memories": ["Beat 56 listening from Route 12 as Alder Ridge's trustees tallied four to five on Bylaw Fourteen"],
                    "emotions": {"surface_emotion": "austere unblinking stillness", "hidden_underlying_emotion": "quiet admiration for Patricia Brennan holding an honest dissent without malice"},
                    "needs": ["Hear the final roll call cleanly and accept whatever verdict lands"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_bernard_kowalczyk",
                    "entity_type": "human",
                    "unconscious_effects": "trg_editorial_board_open_forum_standard steadying his chair as the clerk calls names.",
                    "whole_life_pressure": "Keeping the assembly decorous so NEUP emerges united regardless of a 7-to-6 split.",
                    "sensory_perceptions": {"sight": "Six YES ballots and six NO ballots ticking onto the clerk's tally sheet", "hearing": "Each faculty member stating their vote aloud cleanly", "touch_and_kinesthetics": "Brass gavel warm beneath his right palm", "smell": "Polished mahogany", "taste": "Dry water"},
                    "triggered_memories": ["Thirty years defending academic presses against external silencing"],
                    "emotions": {"surface_emotion": "austere chairman dignity", "hidden_underlying_emotion": "deep resolve preparing to cast vote seven cleanly"},
                    "needs": ["Cast the deciding 7th vote cleanly once the clerk reaches 6 to 6"],
                    "intentions": "Wait for the clerk to call his name 13th and cast the tie-breaking YES.",
                    "internal_monologue": "Six to six right down the line, exactly as Evelyn predicted. Call my name, Clerk.",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror reaching its climactic resolution.",
                    "whole_life_pressure": "Press General Counsel waiting just outside the heavy mahogany doors with an urgent courier envelope.",
                    "sensory_perceptions": {"sight": "Tally marks marching dead even down the clerk's legal sheet", "hearing": "Brennan respecting Konrad's royalty waiver even while voting NO", "touch_and_kinesthetics": "Fingers folded steady atop her Bylaw 7 folder", "smell": "Old mahogany and tea", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 197 issuing Bylaw 7 in Harvard Square rain"],
                    "emotions": {"surface_emotion": "razor poised tension", "hidden_underlying_emotion": "fierce pride seeing twenty years of editorial integrity culminate cleanly"},
                    "needs": ["See Bernard cast vote 7 cleanly so Bylaw 7 fulfills its mandate"],
                    "intentions": "Hold motionless through the final roll call.",
                    "internal_monologue": "Six to six. Come on, Bernard. Put vote seven on the permanent record.",
                },
                {
                    "character_id": "npc_patricia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Fiduciary caution balanced cleanly with academic fairness.",
                    "whole_life_pressure": "Law school faculty seminar starting at 3:15 PM.",
                    "sensory_perceptions": {"sight": "Konrad sitting completely ungrasping beside Miriam and Nora", "hearing": "The clerk reading off six YES and six NO votes", "touch_and_kinesthetics": "Silver reading spectacles folded cleanly", "smell": "Mahogany polish", "taste": "Clean air"},
                    "triggered_memories": ["2019 libel insurance renewal battle"],
                    "emotions": {"surface_emotion": "stern principled firmness", "hidden_underlying_emotion": "quiet relief that if the motion passes, the royalty escrow and open forum actually give NEUP real armor"},
                    "needs": ["Record her honest NO vote cleanly and abide by the board's final majority"],
                    "intentions": "Respect the 7-to-6 vote once Kowalczyk casts his chair ballot.",
                    "internal_monologue": "My vote stays NO on fiduciary risk, yet credit where due: waving royalties until 2028 and opening the pages to signed rebuttal makes this defensible.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause poised right at the edge of open-forum victory.",
                    "whole_life_pressure": "Watching the clerk's pen tick down to six-all.",
                    "sensory_perceptions": {"sight": "Kowalczyk resting his palm calmly beside his gavel", "hearing": "Every faculty member's voice ringing crisp across oak", "touch_and_kinesthetics": "Hands clasped tight over her MIT verification binder", "smell": "Old books and March sun", "taste": "Clean espresso"},
                    "triggered_memories": ["Beat 186 listening to Belgium break Brussels's seven-to-seven deadlock"],
                    "emotions": {"surface_emotion": "taut electric poise", "hidden_underlying_emotion": "fierce triumph rising as Kowalczyk prepares to speak"},
                    "needs": ["Watch vote 7 lock the Open Named Peer-Review Forum into board law"],
                    "intentions": "Hold completely still until Kowalczyk casts vote seven.",
                    "internal_monologue": "Six to six. Not one cheap trick, pure four-decimal verification, and Bernard Kowalczyk holds the gavel.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quiet radiant steadiness beside Konrad.",
                    "whole_life_pressure": "None; wholly present in the chamber beside Konrad.",
                    "sensory_perceptions": {"sight": "March sunlight warming Konrad's intact Bern slip beside his bound proofs", "hearing": "Brennan's fair acknowledgment before the clerk calls roll", "touch_and_kinesthetics": "Still seated beside Konrad without touching his sleeve", "smell": "Cedar, mahogany, and spring air", "taste": "Clean air"},
                    "triggered_memories": ["Beat 180 watching Senator Paula Sorenson rise to break the fifty-nine-vote wall"],
                    "emotions": {"surface_emotion": "calm luminous steadiness", "hidden_underlying_emotion": "deep pride in Konrad accepting open refutation and zero royalties without blinking"},
                    "needs": ["Witness the 7-to-6 verdict cleanly beside Konrad"],
                    "intentions": "Listen steadily as Kowalczyk breaks the 6-to-6 tie.",
                    "internal_monologue": "Look at him sitting there with zero royalties and total openness to signed refutation. That is the real scholar behind those pages.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Formidable MIT actuarial pride deciding that if NEUP opens a named peer-review forum, he will step straight into the daylight himself and fight Chapters 3-4 equation for equation.",
                    "whole_life_pressure": "Just couriered his signed written waiver of double-blind anonymity and his 40-page technical actuarial counter-rebuttal straight to NEUP General Counsel's desk outside the chamber.",
                    "sensory_perceptions": {"sight": "Courier delivery confirmation ping glowing green on his Back Bay phone", "hearing": "Boston traffic humming below his glass suite", "touch_and_kinesthetics": "Silver pen clipped crisp inside charcoal suit pocket", "smell": "Fresh espresso", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 207 realizing hiding behind anonymity failed and deciding to fight Konrad Lindner directly on open mathematics"],
                    "emotions": {"surface_emotion": "icy fearless audacity", "hidden_underlying_emotion": "electric competitive thrill stepping onto the exact open mathematical floor Konrad asked for"},
                    "needs": ["Register formally as Named Mathematical Opponent #1 the instant Kowalczyk's 7-to-6 gavel drops"],
                    "intentions": "Meet Konrad Lindner and Nora Lindholm head-on in the 10-day Open Named Peer-Review Forum while simultaneously pressing U.S. District Court on March 29.",
                    "internal_monologue": "You wanted open named peer review, Lindner? Careful what you wish for. My signed waiver and forty pages of actuarial elasticity proofs just hit NEUP General Counsel's desk. See you on March twenty-ninth on BOTH fronts.",
                    "offscreen_activity": "Couriers his signed double-blind anonymity waiver and 40-page actuarial rebuttal directly to NEUP General Counsel outside the assembly chamber.",
                },
            ],
        },
        "screenplay_beat": {"script": s222},
        "player_handoff": {
            "active_dilemma": "The 13-member NEUP Editorial Board roll call just locked dead at 6 to 6 with Chair Prof. Bernard Kowalczyk voting 13th, while NEUP General Counsel waits just outside the mahogany doors holding an urgent couriered filing.",
            "prompt": "Sit completely still as Chair Prof. Bernard Kowalczyk casts the deciding 7th vote settling Clock 2 and retiring Dr. Evelyn Park's Bylaw 7 conflict trigger, then brace for the overnight filing NEUP General Counsel carries through the mahogany doors.",
        },
    }))

    # =========================================================================
    # BEAT 223: Fri Mar 19, 2027 - 2:40 PM | NEUP Assembly Chamber | "Seven to Six"
    # CLOCK 2 VERDICT (7-6) + EXPLICIT RETIREMENT OF trg_blind_referee_conflict_mirror + FERRARA'S OPEN DUEL!
    # =========================================================================
    p223 = (
        "Holding wholly motionless beside Miriam and Dr. Nora Lindholm across the taut final minutes to 2:40 PM "
        "Friday, March nineteenth as the Clerk tallies six Ayes and six Nays down the mahogany horseshoe, I keep "
        "my gaze level on Chair Prof. Bernard Kowalczyk as he casts the deciding seventh vote passing the Unredacted "
        "Open Named Peer-Review Forum Publication Mandate and fulfilling Dr. Evelyn Park's Bylaw Seven standard in "
        "full. Turning calmly toward the heavy oak double doors five minutes after the gavel drops as NEUP General "
        "Counsel steps inside carrying a freshly couriered red-sealed waiver and a thick forty-page technical "
        "manuscript, I absorb Julian Ferrara's boldest Season Four counter-move without flinching."
    )
    s223 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON",
        "",
        "Silence holds the horseshoe at six all. Chair Kowalczyk sets his pen atop the roll sheet. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_neup_7_to_6_open_forum_mandate",
            magnitude=75,
            changes={
                "ownership_possession": "npc_bernard_kowalczyk_and_npc_evelyn_park_entered_into_neup_record",
                "spatial_location": "neup_assembly_chamber_chair_blotter",
                "functional_or_digital_state": "passed_7_to_6_mandating_unredacted_publication_of_chapters_3_and_4_via_10_day_open_named_peer_review_forum_closing_march_29",
            },
            cause="Chair Kowalczyk breaks the 6-to-6 deadlock casting vote 7 for the Unredacted Open Named Peer-Review Forum Mandate",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Six Ayes, six Nays. Chair votes AYE! By a margin of SEVEN TO SIX, the twelve-month deferral fails, and the Editorial Board hereby ADOPTS the Unredacted Open Named Peer-Review Forum Publication Mandate for On Social Gravity and Unrigged Choice! Chapters Three and Four proceed to unredacted print following a mandatory ten-day signed Open Named Peer-Review Forum closing MONDAY, MARCH TWENTY-NINTH at five PM, with one hundred percent of Mr. Lindner's pre-October-2028 royalties held in public open-data library escrow!",
        "",
        "The gavel raps once. Brennan nods cleanly as Evelyn Park shuts her Bylaw Seven binder. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            magnitude=75,
            changes={"activation_status": "active -> expired"},
            cause="NEUP Editorial Board's 7-to-6 Open Named Peer-Review Forum Publication Decision fulfills Dr. Evelyn Park's Bylaw 7 conflict trigger in full",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=50,
            changes={
                "emotional": "razor_6_to_6_deadlock_focus -> austere_fulfilled_editorial_pride",
                "social_relational": "bylaw_7_conflict_mandate_fulfilled_by_7_to_6_board_decree",
            },
            cause="Park's Bylaw 7 conflict standard completes cleanly with the 7-to-6 open-forum decree",
        ),
        "",
        "DR. EVELYN PARK",
        "Seven to six on the permanent minutes, Bernard, and my Bylaw Seven conflict mandate stands completely fulfilled in daylight! Thank you, Patricia, for an honest dissent. Now... hold on, everyone. Why is Press General Counsel walking through those doors carrying a red-sealed courier box?",
        "",
        "NEUP Counsel sets a signed waiver atop a forty-page treatise stamped JULIAN FERRARA, FSA. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ferrara_named_rebuttal_40pp",
            magnitude=75,
            changes={
                "ownership_possession": "npc_julian_ferrara_served_to_neup_editorial_board",
                "spatial_location": "neup_assembly_chamber_chair_blotter",
                "functional_or_digital_state": "signed_double_blind_anonymity_waiver_registering_ferrara_as_named_opponent_1_with_40_page_actuarial_elasticity_rebuttal_for_march_29_forum",
            },
            cause="Julian Ferrara waives anonymity in writing and registers as Named Mathematical Opponent #1 in NEUP's 10-day Open Named Peer-Review Forum",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Well... speak of the devil's nerve! Read the signed cover sheet delivered five minutes ago, Evelyn, Dr. Lindholm, and Mr. Lindner! Julian Ferrara, Fellow of the Society of Actuaries, has formally WAIVED double-blind anonymity in writing and registered under our brand-new board decree as NAMED MATHEMATICAL OPPONENT NUMBER ONE!",
        "Attached is a forty-page signed technical rebuttal titled 'On Solvency Pooling and Behavioral Adherence Elasticity,' challenging Chapters Three and Four's core derivations equation by equation and demanding full side-by-side inclusion before our ten-day forum closes MONDAY, MARCH TWENTY-NINTH! If he proves ONE reproducible mathematical flaw inside your chapters under our open-forum standard, print lock halts cleanly! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_bernard_kowalczyk",
            magnitude=25,
            changes={
                "emotional": "austere_principled_resolve -> sharp_electrified_scholarly_gravity",
                "knowledge_gained": "ferrara_waived_anonymity_and_filed_40_page_signed_mathematical_rebuttal_for_march_29_forum",
            },
            cause="Ferrara accepts Kowalczyk's open-forum challenge head-on as Named Mathematical Opponent #1",
        ),
        "",
        "NORA",
        "He actually waived anonymity and put forty pages of signed MIT actuarial math straight onto our ten-day clock?! Good! No more anonymous macros, no more hidden advisors, no more press threats! Ten days to dissect Julian Ferrara's own equations in broad daylight right alongside his March twenty-ninth federal court date!",
        "",
        "MIRIAM",
        "Seven to six in Cambridge, your Bylaw Seven mandate fulfilled cleanly, Evelyn, and Julian Ferrara just stepped straight out of the shadows into the exact daylight test Konrad asked for! Grab your bound proofs and that forty-page rebuttal, Konrad; let us call Montpelier and State Street from the parlor right now!",
    ])
    beats.append((p223, {
        "turn_metadata": {
            "beat_id": 223,
            "scene_title": "Seven to Six",
            "location_id": "loc_neup_assembly_chamber",
            "in_world_timestamp": "2027-03-19T14:40:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 2:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 25 minutes",
            "calendar_check": "Advances monotonically +1h 25m from 2027-03-19T13:15:00Z to 2027-03-19T14:40:00Z (Fri Mar 19 afternoon at NEUP).",
            "why_cut_here": "Pays off Clock 2 with Chair Kowalczyk's 7-to-6 victory, explicitly retires trg_blind_referee_conflict_mirror cleanly on-screen, and springs Season 4 Act II's jaw-dropping 'yes, and now the real duel' turn: Julian Ferrara waives anonymity and registers as Named Mathematical Opponent #1 with a 40-page signed actuarial rebuttal targeting March 29!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Kowalczyk and Park want to pass the 7-to-6 Open Named Peer-Review Forum Mandate; Julian Ferrara seizes that exact forum to challenge Chapters 3-4 equation-for-equation under his own name before March 29.",
                    "what_if_they_fail": "If Ferrara's 40-page signed rebuttal exposes a reproducible mathematical error in Chapters 3-4, Exception One of Kowalczyk's trigger halts unredacted print lock cleanly.",
                    "why_now": "Both the 10-day Open Named Peer-Review Forum AND U.S. District Court Federal ERISA hearing now lock squarely onto Monday, March 29!",
                },
                "value_charge_flip": "neup_publication: seven_to_six_open_forum_victory -> transformed_into_signed_head_to_head_mathematical_duel_with_ferrara",
                "active_opposition_and_clock": "Twin Monday March 29 deadlines: Julian Ferrara's 40-page signed actuarial rebuttal inside NEUP's 10-day Open Forum + U.S. District Court Federal ERISA hearing + March 31 Baystate Stop-Loss Review.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning the 7-to-6 vote ended anonymous sabotage cleanly, only to bring a formidable MIT actuary straight into open daylight challenging Konrad's Chapters 3-4 math equation by equation.",
            "pressure_and_dilemma": "Konrad and Nora now face a genuine scholarly crucible: defending eighty pages of empirical derivations against forty pages of top-flight signed actuarial math while simultaneously fighting U.S. District Court ERISA and CMS 1332 on March 29.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains active to audit Julian Ferrara's 40-page signed rebuttal cleanly across the 10-day Open Named Peer-Review Forum.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire awaits the 7-to-6 vote report while preparing Massachusetts's March 29 federal response.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "expired_explicitly",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "EXPLICITLY RETIRED ON-SCREEN: NEUP Editorial Board's 7-to-6 Open Named Peer-Review Forum Publication Decision fulfills Evelyn Park's Bylaw 7 conflict standard in full.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's March 29 federal ERISA court date now shares the exact calendar day as Ferrara's NEUP open-forum cutoff.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "active_latent",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Castellano monitors Baystate's March 31 stop-loss credit review under Massachusetts's stabilization bridge.",
                },
                {
                    "trigger_id": "trg_editorial_board_open_forum_standard",
                    "status": "firing",
                    "targets": ["npc_bernard_kowalczyk"],
                    "interaction_or_collision": "Kowalczyk immediately admits Ferrara's 40-page signed rebuttal into the 10-day Open Named Peer-Review Forum closing March 29, holding both sides to pure reproducible math.",
                },
            ],
            "who_knows_what": {
                "npc_bernard_kowalczyk": {
                    "knows": ["The board passed the Open Named Peer-Review Forum Mandate 7-to-6", "Julian Ferrara waived anonymity in writing and registered as Named Mathematical Opponent #1 with a 40-page rebuttal", "The 10-day forum closes Monday March 29 at 5:00 PM"],
                    "falsely_believes": ["Ferrara's 40-page rebuttal is strictly clean MIT solvency math without hidden synthetic assumptions"],
                    "hides": ["Genuine exhilaration seeing a real high-level scholarly duel unfold in daylight under his chair"],
                    "must_not_know": ["What specific empirical assumption inside Ferrara's 40-page treatise will collide with Baystate and Worcester's real numbers in Act III"],
                    "nested_tom": ["Kowalczyk knows Konrad and Nora welcome an honest open-forum test far more than anonymous smears"],
                },
                "npc_evelyn_park": {
                    "knows": ["Her Bylaw 7 conflict trigger is cleanly fulfilled and retired on the 7-to-6 decree", "Julian Ferrara just transformed the 10-day Open Named Peer-Review Forum into the most watched academic-actuarial debate of 2027"],
                    "falsely_believes": ["Her hardest ten days are already behind her now that the board voted"],
                    "hides": ["Deep satisfaction watching Patricia Brennan nod with genuine institutional respect"],
                    "must_not_know": ["How aggressively Ferrara's federal ERISA and CMS counsel will cite his NEUP rebuttal inside U.S. District Court on March 29"],
                    "nested_tom": ["Park knows Konrad's zero-royalty escrow protected NEUP's reputation completely"],
                },
            },
            "cause_and_effect": "Beat 222 contested board roll call -> Because Chair Kowalczyk casts deciding vote 7 passing the 10-day Open Named Peer-Review Forum Mandate (explicitly retiring trg_blind_referee_conflict_mirror) -> Julian Ferrara immediately waives anonymity and serves a 40-page signed mathematical rebuttal locking both the open forum and U.S. District Court onto Monday, March 29.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Slinks away in disgrace after losing the 7-to-6 board vote.",
                    "original_chosen_reaction": "Waives double-blind anonymity in writing and enters Kowalczyk's 10-day Open Named Peer-Review Forum head-on as Named Mathematical Opponent #1 with a 40-page signed actuarial rebuttal.",
                    "new_light_reframe": "Elevates Ferrara into an unforgettable intellectual rival worthy of Season 4's climax and fuses the Cambridge press arc directly onto March 29's Boston federal court arc.",
                    "voice_fingerprint_check": "Unmistakable academic-actuarial audacity ('On Solvency Pooling and Behavioral Adherence Elasticity', 'Named Mathematical Opponent Number One').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Razor electric scholarly clarity welcoming a real, signed mathematical adversary after months of anonymous shadows.",
                    "whole_life_pressure": "Carrying both NEUP's stamped 7-to-6 decree and Ferrara's 40-page treatise back to the Cambridge parlor for a 5:15 PM full-circle call.",
                    "sensory_perceptions": {"sight": "Red-sealed waiver and forty crisp spiral-bound pages stamped JULIAN FERRARA, FSA", "hearing": "Kowalczyk's gavel cracking mahogany at seven to six", "touch_and_kinesthetics": "Heavy spiral rebuttal resting real and solid beside his bound proofs", "smell": "Fresh laser print and warm mahogany", "taste": "Clean air"},
                    "triggered_memories": ["Beat 138 inviting Thomas Vermeer onto falsifiable daylight ground, now raised to a pure mathematical duel"],
                    "emotions": {"surface_emotion": "austere electric stillness", "hidden_underlying_emotion": "genuine respect for Ferrara stepping out of anonymity to fight on equations"},
                    "needs": ["Return to the Cambridge guesthouse parlor with Miriam and Nora to brief Montpelier and State Street on both March 29 clocks"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_bernard_kowalczyk",
                    "entity_type": "human",
                    "unconscious_effects": "trg_editorial_board_open_forum_standard standing vigilant as impartial arbiter of the 10-day open forum.",
                    "whole_life_pressure": "Assigning two independent MIT and Six-University verifiers to adjudicate both Chapters 3-4 and Ferrara's 40-page rebuttal before March 29.",
                    "sensory_perceptions": {"sight": "Patricia Brennan nodding cleanly across the horseshoe", "hearing": "Nora welcoming Ferrara's signed filing without fear", "touch_and_kinesthetics": "Heavy spiral treatise resting under his steady hand", "smell": "Mahogany and March sun", "taste": "Clean water"},
                    "triggered_memories": ["Classic twentieth-century open scientific debates published side-by-side in flagship university monographs"],
                    "emotions": {"surface_emotion": "austere electrified gravity", "hidden_underlying_emotion": "deep pride that NEUP just chose fearless intellectual daylight over cowardly delay"},
                    "needs": ["Ensure absolute fairness and mathematical rigor across the 10-day Open Named Peer-Review Forum closing March 29"],
                    "intentions": "Transmit copies of Ferrara's 40-page rebuttal to Konrad, Nora, and the independent verifiers immediately.",
                    "internal_monologue": "Julian Ferrara stepped out of double-blind armor and signed his own name to forty pages of math. Now THIS is what a university press exists to host.",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "Deep clean exhale as trg_blind_referee_conflict_mirror completes and retires cleanly.",
                    "whole_life_pressure": "Managing NEUP production schedules for a live March 29 open-forum close.",
                    "sensory_perceptions": {"sight": "Her closed Bylaw 7 folder sitting beside the stamped 7-to-6 decree", "hearing": "Kowalczyk declaring the mandate adopted cleanly", "touch_and_kinesthetics": "Spectacles lifted softly off her nose", "smell": "Aged mahogany and tea", "taste": "Clean air"},
                    "triggered_memories": ["Beat 195 defending double-blind review before realizing open daylight is even stronger when blind review gets abused"],
                    "emotions": {"surface_emotion": "austere fulfilled editorial pride", "hidden_underlying_emotion": "thrilled curiosity watching how Konrad and Nora answer Ferrara's 40 pages"},
                    "needs": ["Support Chair Kowalczyk's 10-day Open Named Peer-Review Forum cleanly through March 29"],
                    "intentions": "Hand Konrad and Nora certified copies of both the 7-to-6 decree and Ferrara's rebuttal and dial in at 5:15 PM.",
                    "internal_monologue": "Seven to six, Bylaw Seven fulfilled cleanly, and Julian Ferrara just put his own name on forty pages of math. Ten days to March twenty-ninth.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause locking cleanly onto Julian Ferrara's signed 40-page rebuttal.",
                    "whole_life_pressure": "Already mentally scanning page one of Ferrara's treatise for where he hid the 2024 salaried cohort.",
                    "sensory_perceptions": {"sight": "Bold type reading 'On Solvency Pooling and Behavioral Adherence Elasticity'", "hearing": "Kowalczyk naming March 29 at 5:00 PM", "touch_and_kinesthetics": "Fingers itching to flip straight to Ferrara's appendix", "smell": "Fresh print and old oak", "taste": "Sharp coffee linger"},
                    "triggered_memories": ["Beat 87 watching David Chen write indicator I-sub-three onto the whiteboard"],
                    "emotions": {"surface_emotion": "razor competitive relish", "hidden_underlying_emotion": "pure joy facing signed open math instead of cowardly backroom memos"},
                    "needs": ["Take Ferrara's 40-page rebuttal straight back to the parlor and tear into his equations cleanly"],
                    "intentions": "Walk back to the Cambridge guesthouse beside Konrad and Miriam for the 5:15 PM full-circle call.",
                    "internal_monologue": "Named Mathematical Opponent Number One! Thank you, Julian Ferrara. Now we get to dissect your elasticity equations in front of every economist and actuary in America.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; bright quiet admiration for every person who kept this room honest.",
                    "whole_life_pressure": "Getting hot Briggs dark Sumatran coffee brewing in the parlor before the 5:15 PM full-circle call.",
                    "sensory_perceptions": {"sight": "Konrad lifting Ferrara's 40-page treatise with zero dread and pure calm focus", "hearing": "Patricia Brennan offering Evelyn a quiet nod of respect across oak", "touch_and_kinesthetics": "Satchel strap warm over her wool coat", "smell": "Old books and bright March sun", "taste": "Clean air"},
                    "triggered_memories": ["Beat 192 clinking mugs beside Beat 16's white card ready for honest work"],
                    "emotions": {"surface_emotion": "bright clear-eyed poise", "hidden_underlying_emotion": "deep quiet joy seeing Konrad's book earn unredacted daylight on pure craft"},
                    "needs": ["Walk back to the Cambridge guesthouse parlor beside Konrad and Nora and connect Montpelier, State Street, and NEUP at 5:15 PM"],
                    "intentions": "Walk home with Konrad and Nora in crisp Friday sunlight.",
                    "internal_monologue": "Seven to six, Bylaw Seven retired cleanly, and Julian Ferrara stepped out of the dark straight onto March twenty-ninth. Time to brew Sumatran coffee and open Act Three.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule humming steadily while awaiting Cambridge's vote tally.",
                    "whole_life_pressure": "Wrapping up Friday's four-city Massachusetts utility audit report alongside Rachel before dialing Cambridge at 5:15 PM.",
                    "sensory_perceptions": {"sight": "Dorchester, Worcester, Springfield, and Lowell charts holding steady at 79.5% on State Street wall", "hearing": "Phone chiming with Miriam's quick '7-6 YES! Calling at 5:15!' text", "touch_and_kinesthetics": "Warm coffee cup set beside Massachusetts AG's federal ERISA brief", "smell": "Office paper and coffee", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 188 closing Season 3 knowing every scar stayed real and every board stood clean"],
                    "emotions": {"surface_emotion": "bright steady grit", "hidden_underlying_emotion": "fierce anticipation hearing what happened right after the 7-to-6 gavel"},
                    "needs": ["Dial into the 5:15 PM Cambridge parlor call beside Rachel to lock both March 29 fronts"],
                    "intentions": "Connect live at 5:15 PM with Konrad, Miriam, Nora, Prof. Gert, and Evelyn Park.",
                    "internal_monologue": "Seven to six in Cambridge! Wait until we dial in at five-fifteen and coordinate March twenty-ninth across both federal court and NEUP.",
                    "offscreen_activity": "Finishes Friday's four-city utility audit check with Rachel Solis at State Street and prepares for the 5:15 PM full-circle call.",
                },
            ],
        },
        "screenplay_beat": {"script": s223},
        "player_handoff": {
            "active_dilemma": "NEUP passed the Unredacted Open Named Peer-Review Forum Mandate 7-to-6 (explicitly retiring Evelyn Park's Bylaw 7 trigger), AND Julian Ferrara immediately waived anonymity to register as Named Mathematical Opponent #1 with a 40-page signed actuarial rebuttal closing Monday, March 29!",
            "prompt": "Return to your sunlit Cambridge guesthouse parlor at 5:15 PM Friday, March 19, pour steaming Briggs dark Sumatran coffee beside Beat 16's creased card and your intact Bern slip, connect Prof. Gert, Claire, Rachel, and Dr. Evelyn Park on speaker, and lock onto Season 4 Act III's twin March 29 clocks.",
        },
    }))

    # =========================================================================
    # BEAT 224: Fri Mar 19, 2027 - 5:15 PM | Cambridge Guesthouse Parlor | "March Twenty-Nine"
    # SEASON 4 ACT II FINALE CLIFFHANGER (Twin March 29 Clocks + 5 Active Triggers + 0 on Miriam!)
    # =========================================================================
    p224 = (
        "Advancing two hours and thirty-five minutes into golden late-Friday sunlight at 5:15 PM, March nineteenth "
        "inside our Cambridge guesthouse parlor, I pour two steaming mugs of openly bought Briggs dark Sumatran "
        "coffee and set the plain paper store receipt squarely face-up beside Beat Sixteen's creased white index "
        "card, my intact October 2028 Bern censure slip (nineteen honest months remaining, zero campus access "
        "sought, zero royalties taken before October 2028), Judge Raymond Cho's Suffolk BLS denial, and NEUP's "
        "stamped seven-to-six Open-Forum decree right next to Julian Ferrara's forty-page signed actuarial rebuttal "
        "and Northstar's March twenty-ninth U.S. District Court notice. Stepping cleanly two paces back from Claire "
        "and Rachel's speakerphone utility lines while Prof. Gert dials live from Montpelier's public archive and "
        "Dr. Evelyn Park checks in from Cambridge, I lift my dark Sumatran mug quietly toward wholly trigger-free "
        "Miriam as both ten-day Season Four Act Three clocks lock onto Monday, March twenty-ninth."
    )
    s224 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - LATE AFTERNOON",
        "",
        "Golden sun warms two Briggs dark Sumatran mugs, the face-up receipt, Beat Sixteen's card, Konrad's Bern slip, Cho's order, NEUP's decree, and Ferrara's treatise beside the live speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse_parlor",
            magnitude=25,
            changes={
                "lighting": "golden_late_friday_march_sun_across_cambridge_parlor_oak",
                "atmosphere": "season_4_act_ii_finale_locking_twin_march_29_clocks",
            },
            cause="Season 4 Act II closes with both Monday March 29 fronts locked cleanly in daylight",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse_parlor",
                "emotional": "austere_electric_stillness -> lucid_unarmored_act_iii_readiness",
                "knowledge_gained": "twin_season_4_act_iii_clocks_locked_monday_march_29_us_district_court_erisa_and_cms_1332_plus_10_day_neup_open_forum_duel_with_ferrara",
            },
            cause="Konrad enters Season 4 Act III facing Julian Ferrara simultaneously in federal court/CMS (through DOI/Claire) and head-to-head on open mathematics",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Cheers from Montpelier, all of you! Our honest Act Two ledger stays spotless: pension still gone, Konrad's Bern censure untouched at nineteen months, Alder Ridge ban intact, Amherst's two fellows honestly deferred, AND Tobias Marsh keeping Judge Morales's First Circuit firewall at absolute zero contact! Beside those scars: Judge Cho upheld Rutledge, Victor Castellano broke the three-hospital cartel under Massachusetts's stabilization pool, CMS Appendix C is open, AND Cambridge passed seven to six!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Our four-city Open Utility Audit Board closed Friday steady at seventy-nine-point-five percent across Dorchester, Worcester, Springfield, and Lowell while Massachusetts's Attorney General just filed Arthur's CMS Appendix C catch in Washington! Ten days from today, MONDAY, MARCH TWENTY-NINTH: Clock One hits U.S. District Court on federal ERISA and CMS Thirteen-Thirty-Two right before Baystate's March thirty-first stop-loss review!",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "And Victor Castellano just texted: that second Boston hospital CEO asked to meet Martha Delgado next week over Baystate's stabilization pool! One more hospital walks, and Northstar's entire Massachusetts adherence tier collapses!",
        "",
        "DR. EVELYN PARK (OVER SPEAKER)",
        "And Clock Two closes MONDAY, MARCH TWENTY-NINTH at five PM, Konrad and Dr. Lindholm! Bernard Kowalczyk seated two independent verifiers for our ten-day Open Named Peer-Review Forum. Refute Julian Ferrara's forty signed pages cleanly in daylight, and On Social Gravity and Unrigged Choice locks unredacted print!",
        "",
        "NORA",
        "I skimmed page twenty-two of Ferrara's treatise on the walk home, Evelyn: his solvency proof relies on a synthetic 'symmetric shift-worker adherence elasticity' assumption that Baystate's fourteen-point-six-percent ER surge tears straight in half! Give me one weekend with my Six-University notebook, and we answer all forty pages to four decimals!",
        "",
        "The speaker clicks off. Miriam clinks her warm dark Sumatran mug gently against Konrad's beside Beat Sixteen's card. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse_parlor",
                "emotional": "bright_clear_eyed_poise -> radiant_grounded_act_iii_certainty",
            },
            cause="Trigger-free Miriam closes Season 4 Act II beside Konrad facing twin March 29 clocks",
        ),
        "",
        "MIRIAM",
        "Judge Cho's order on the left, seven to six on the right, forty signed pages from Julian Ferrara straight down the center, nineteen honest months still untouched on Bern, and not one string ever tied to my wrist. Ten days to Monday, March twenty-ninth across both federal court and open peer review, Konrad. Drink your Sumatran coffee while it is hot. Act Three starts right now.",
    ])
    beats.append((p224, {
        "turn_metadata": {
            "beat_id": 224,
            "scene_title": "March Twenty-Nine",
            "location_id": "loc_cambridge_guesthouse_parlor",
            "in_world_timestamp": "2027-03-19T17:15:00Z",
            "in_world_day_label": "Friday, Mar 19, 2027 - 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from 2027-03-19T14:40:00Z to 2027-03-19T17:15:00Z (Fri Mar 19 late afternoon in Cambridge).",
            "why_cut_here": "Closes Season 4 Act II on an electric, cleanly audited Act III launchpad locking both ten-day Monday March 29 fronts (U.S. District Court ERISA + CMS 1332 + March 31 Baystate Stop-Loss vs. NEUP's 10-day Open Named Peer-Review Forum duel against Ferrara's 40-page signed treatise) while honoring every permanent Season 1-4 scar and keeping Miriam 100% trigger-free.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition wants to defeat Northstar's federal ERISA/CMS 1332 play AND refute Julian Ferrara's 40-page signed actuarial rebuttal cleanly by Monday March 29; Ferrara wants to win federal preemption and prove a reproducible flaw in Chapters 3-4 before final print lock.",
                    "what_if_they_fail": "Federal court or CMS breaks Massachusetts's Chapter 176J solvency freeze, OR Ferrara's 40-page treatise triggers Kowalczyk's Exception One halting unredacted print.",
                    "why_now": "Both ten-day clocks converge onto Monday, March 29, 2027.",
                },
                "value_charge_flip": "season_4_act_ii_close: dual_act_ii_clocks_settled -> twin_march_29_act_iii_showdowns_ignited",
                "active_opposition_and_clock": "Monday March 29 U.S. District Court Federal ERISA Hearing & CMS 1332 + Monday March 29 5:00 PM NEUP Open Named Peer-Review Forum close + March 31 Baystate Stop-Loss Credit Review.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Both fronts of Season 4 have converged onto a single ten-day collision on Monday, March 29, where every anonymous mask is gone and only reproducible arithmetic and statutory law survive.",
            "pressure_and_dilemma": "Konrad and Nora must refute 40 pages of signed MIT actuarial equations while honoring Konrad's intact October 2028 Bern censure (zero royalties, zero paid consulting), while Delgado, Claire, Rachel, and Castellano defend Chapter 176J in U.S. District Court without a single word touching Tobias Marsh's First Circuit clerkship firewall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Locked onto dissecting page 22 of Ferrara's 40-page treatise ('symmetric shift-worker adherence elasticity') ahead of March 29.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Active supporting Massachusetts AG and DOI ahead of Monday March 29 U.S. District Court and CMS 1332.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Active through March 29 federal ERISA court and May 1 rate certification; CMS Appendix C strengthens her hand.",
                },
                {
                    "trigger_id": "trg_hospital_stop_loss_daylight_oath",
                    "status": "active_latent",
                    "targets": ["npc_victor_castellano"],
                    "interaction_or_collision": "Active through March 31 stop-loss credit review with a second Boston hospital CEO now quietly seeking Delgado's stabilization terms.",
                },
                {
                    "trigger_id": "trg_editorial_board_open_forum_standard",
                    "status": "active_latent",
                    "targets": ["npc_bernard_kowalczyk"],
                    "interaction_or_collision": "Active governing the 10-day Open Named Peer-Review Forum closing Monday March 29 at 5:00 PM.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free (active_miriam_triggers: [])", "Judge Cho denied Northstar's state ERISA stay, Baystate broke the 3-hospital cartel backed by Massachusetts's stabilization pool, and NEUP voted 7-to-6 retiring Park's Bylaw 7 trigger", "Both U.S. District Court ERISA and NEUP's Open Forum against Julian Ferrara's 40-page rebuttal lock onto Monday March 29"],
                    "falsely_believes": ["None; clear-eyed readiness entering Act III"],
                    "hides": ["Quiet radiant pride at how uncorrupted every ally and every permanent boundary remains across 224 beats"],
                    "must_not_know": ["What final federal motion or editorial counter-play Ferrara will drop inside the ten days leading to March 29"],
                    "nested_tom": ["Miriam knows Konrad enters the 10-day mathematical duel wholly unarmored, wholly honest, and wholly free"],
                },
                "npc_nora": {
                    "knows": ["Ferrara's page 22 rests on a synthetic 'symmetric shift-worker adherence elasticity' assumption contradicted by Baystate's 14.6% ER surge and Worcester/Lowell's 81.2% baseline", "March 29 at 5:00 PM closes the 10-day Open Named Peer-Review Forum"],
                    "falsely_believes": ["Disproving page 22 will immediately settle Ferrara's rebuttal without him firing back a second empirical layer"],
                    "hides": ["Fierce intellectual excitement heading into the cleanest open-math duel of her young career"],
                    "must_not_know": ["How Ferrara will attempt to cross-cite his NEUP mathematical rebuttal directly inside U.S. District Court on March 29"],
                    "nested_tom": ["Nora knows Kowalczyk's independent verifiers will judge purely on four-decimal truth"],
                },
            },
            "cause_and_effect": "Beat 223 7-to-6 NEUP victory and Ferrara's 40-page signed waiver -> Because Prof. Gert, Claire, Rachel, Evelyn Park, Nora, Miriam, and Konrad tally every real scar and breakthrough across the parlor table -> Season 4 Act II locks cleanly onto twin Monday, March 29 Act III clocks with 5 active triggers and 0 triggers on Miriam.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Dismisses Ferrara's 40-page rebuttal as worthless corporate nonsense without reading it.",
                    "original_chosen_reaction": "Identifies the exact mathematical assumption on page 22 ('symmetric shift-worker adherence elasticity') and welcomes a rigorous weekend verification duel.",
                    "new_light_reframe": "Sets up Season 4 Act III as a genuine high-IQ econometric/actuarial duel rather than a strawman fight.",
                    "voice_fingerprint_check": "Sharp empirical economist precision ('synthetic symmetric shift-worker adherence elasticity assumption', 'answer all forty pages to four decimal places').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, deeply settled scholarly craft entering Act III with zero illusions, zero shortcuts, and full readiness for signed open math.",
                    "whole_life_pressure": "Ten days to co-audit every line of Ferrara's 40-page treatise cleanly inside his unpaid author rail while keeping October 2028 spotless.",
                    "sensory_perceptions": {"sight": "Golden Friday sunlight catching the face-up Briggs receipt, Beat 16's card, Cho's order, NEUP's 7-to-6 decree, and Ferrara's 40-page spiral treatise", "hearing": "Porcelain clink of Miriam's mug meeting his cleanly after the speaker clicks dark", "touch_and_kinesthetics": "Warm ceramic mug steady in his palm", "smell": "Fresh coarse-ground Briggs dark Sumatran coffee", "taste": "Rich clean dark roast"},
                    "triggered_memories": ["Beat 1's rainy library table five months ago contrasted against today's wholly unrigged room in golden March sun"],
                    "emotions": {"surface_emotion": "lucid unarmored Act III readiness", "hidden_underlying_emotion": "deep quiet joy sharing this exact sunlit table with Miriam"},
                    "needs": ["Prepare his signed author reply to Ferrara's 40-page rebuttal while honoring October 2028 to the letter"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; radiant grounded certainty beside Konrad.",
                    "whole_life_pressure": "Final Stowe dissertation committee copy due next Friday right ahead of March 29.",
                    "sensory_perceptions": {"sight": "Golden sun lighting Konrad's calm face across the steaming Sumatran mugs", "hearing": "Prof. Gert's dry honest tally echoing softly in the quiet room", "touch_and_kinesthetics": "Warm stoneware mug chiming softly against Konrad's", "smell": "Dark Sumatran coffee and March air", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 192 clinking mugs in Vermont frost promising to meet Season 4 on their own two feet"],
                    "emotions": {"surface_emotion": "radiant grounded Act III certainty", "hidden_underlying_emotion": "deep serene love for an equal partner who never bent his standards once"},
                    "needs": ["Step cleanly into the ten-day March 29 sprint beside Konrad, Nora, Claire, and Rachel"],
                    "intentions": "Enjoy one unhurried hour of golden coffee with Konrad before opening Ferrara's treatise tomorrow morning.",
                    "internal_monologue": "Nineteen honest months still untouched on Bern, zero strings on my wrist, Judge Cho's ruling on the left, seven to six on the right, and ten days to March twenty-ninth. Still choosing the room.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause gleaming sharp on Ferrara's page 22.",
                    "whole_life_pressure": "Packing her Six-University seminar laptop to spend Saturday dissecting all forty pages of Ferrara's rebuttal.",
                    "sensory_perceptions": {"sight": "Ferrara's dense elasticity proofs open beside her own MIT verification sheets", "hearing": "Evelyn Park confirming two independent verifiers seated under Kowalczyk", "touch_and_kinesthetics": "Mechanical pencil tapping crisp against her notebook", "smell": "Briggs dark Sumatran coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 189 noticing Referee B's alpha subscript m macro five weeks ago"],
                    "emotions": {"surface_emotion": "electric scholarly zest", "hidden_underlying_emotion": "fierce quiet pride standing wholly unbought beside the sharpest circle in New England"},
                    "needs": ["Refute Ferrara's synthetic symmetry assumption on page 22 cleanly to four decimals before March 29"],
                    "intentions": "Begin line-by-line econometric verification of Ferrara's 40-page treatise tomorrow morning.",
                    "internal_monologue": "Page twenty-two assumes symmetric shift-worker adherence elasticity. Wait until two independent MIT verifiers compare that against Baystate's fourteen-point-six-percent ER surge and Worcester eighty-one-point-two.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Formidable MIT actuarial pride locked onto winning BOTH Monday March 29 arenas in daylight.",
                    "whole_life_pressure": "Coordinating Northstar's U.S. District Court federal ERISA brief while preparing his oral/written rejoinder for NEUP's Open Named Peer-Review Forum.",
                    "sensory_perceptions": {"sight": "March 29 circled twice in black ink on his Back Bay desk calendar", "hearing": "Boston harbor twilight wind past thirty-second-floor glass", "touch_and_kinesthetics": "Silver pen resting beside his copy of On Social Gravity and Unrigged Choice", "smell": "Strong black espresso", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 203 warning Claire that municipal gas meters do not face eight-percent hospital cost inflation"],
                    "emotions": {"surface_emotion": "icy laser focus", "hidden_underlying_emotion": "grudging respect for Konrad Lindner standing open to a real signed mathematical fight"},
                    "needs": ["Hold Northstar's remaining two hospital networks and win either U.S. District Court ERISA or NEUP's mathematical forum on March 29"],
                    "intentions": "Prepare Northstar's federal ERISA reply brief and monitor NEUP's independent verifiers closely.",
                    "internal_monologue": "Ten days to March twenty-ninth. State court went their way, Baystate walked, and seven to six opened the forum. Now we test whose elasticity equations survive both federal court and open review.",
                    "offscreen_activity": "Prepares Northstar's U.S. District Court ERISA reply brief and monitors NEUP's newly opened 10-day peer-review forum ahead of Monday, March 29.",
                },
            ],
        },
        "screenplay_beat": {"script": s224},
        "player_handoff": {
            "active_dilemma": "Season 4 Act II Finale Cliffhanger (Beat 224): Judge Cho denied Northstar's state ERISA stay under Rutledge, Baystate broke the 3-hospital 11.8% cartel backed by Massachusetts's signed Chapter 176J stabilization pool, Prof. Gert cracked Northstar's CMS 1332 Appendix C, and NEUP passed the 7-to-6 Open Named Peer-Review Forum Mandate (retiring Park's Bylaw 7 trigger) - locking twin Monday, March 29 Act III clocks: U.S. District Court Federal ERISA + CMS 1332 + March 31 Baystate Stop-Loss AND a 10-day Open Named Peer-Review Forum duel against Julian Ferrara's signed 40-page actuarial rebuttal!",
            "prompt": "Enter Season 4 Act III (Chunk 17, Beat 225) racing both Monday, March 29 clocks - dissecting Julian Ferrara's 40-page signed actuarial rebuttal inside NEUP's 10-day Open Forum while Martha Delgado, Claire, Rachel, and Victor Castellano defend Chapter 176J in U.S. District Court and CMS with Tobias Marsh strictly inside Judge Morales's zero-contact First Circuit firewall, Konrad strictly inside his intact October 2028 Bern rail, and Miriam 100% trigger-free.",
        },
    }))

    return beats


def append_curated_season4_act2_qa(out_jsonl: Path) -> int:
    """Append high-signal Season 4 Act II (Beats 1-224 cross-season multi-hop & trigger-evolution) QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season4_act2_erisa_rutledge_and_baystate_stop_loss",
            "target_entity": "suffolk_bls_erisa_and_baystate_stop_loss_beats_103_to_221",
            "evidence_beats": [103, 169, 206, 208, 209, 210, 212, 213, 214, 216, 217, 219, 221],
            "question": "Trace how Northstar's Tuesday March 16 Suffolk BLS Federal ERISA Preemption injunction and 3-hospital 11.8% rate-hike standoff were dismantled, what role Tobias Marsh's First Circuit ethics firewall played, and how Northstar retaliated across Beats 209-221.",
            "ground_truth": {
                "erisa_wrapper_and_rutledge": "At Beat 209, Dr. Rachel Solis spotted Exhibit B page 6 of Northstar's ERISA brief showing Northstar stapled a hybrid 'Employer-Bridge Stop-Loss Reinsurance Wrapper' onto three hospital networks' subsidized Health Connector plans. At Beat 210, Tobias Marsh strictly honored Judge Morales's First Circuit clerkship firewall (zero case advice) while noting that U.S. Supreme Court precedent Rutledge v. PCMA sits on public law library shelves. At Beat 216-217, Judge Raymond Cho denied Northstar's state-court ERISA injunction under Rutledge v. PCMA, ruling Chapter 176J Section 6(b) aggregate migration disclosure is pure rate transparency rather than impermissible ERISA benefit design.",
                "baystate_stop_loss_and_cartel_break": "At Beat 212, Prof. Gert pulled Baystate Regional Health Network's audited 2026 MHA footnotes proving CEO Victor Castellano absorbed $19.2M in uncompensated ER care and carried a $34M Stop-Loss Credit Corridor underwritten by Northstar Holdings, while Rachel proved Baystate's Springfield/Worcester Q4 adult ER admissions jumped 14.6% right after Northstar's $65 shift-worker copay tier. After confronting Castellano in Springfield (Beat 213), Konrad spoke one unpaid scholarly sentence from behind the Worcester rail (Beat 214) as Ferrara offered a $6M stop-loss hush rebate and Delgado offered a Chapter 176J State Reinsurance Stabilization Pool, planting trg_hospital_stop_loss_daylight_oath. Castellano withdrew from the 3-hospital 11.8% notice and testified live before Judge Cho (Beat 216), stalling the remaining two hospitals' rate filing.",
                "federal_counterstrike_and_cms_catch": "Ten minutes after Cho's ruling (Beat 217), Ferrara served an Emergency U.S. District Court Boston ERISA Complaint (hearing Monday, March 29) and a CMS Federal 1332 Innovation Waiver Petition, snapping Tobias Marsh onto absolute zero-contact First Circuit isolation. At Beat 219, Northstar Holdings served Baystate a 14-day Stop-Loss Credit Review Notice (expiring March 31). At Beat 221, Delgado delivered Governor's budget counsel's counter-signed Chapter 176J Stabilization Pool (echoing Beat 103's Dorchester surety model), a second hospital CEO quietly reached out to Castellano, and Prof. Gert caught Northstar recycling its disproved 2024 salaried tech/finance baseline straight onto CMS 1332 Appendix C.",
            },
        },
        {
            "category": "season4_act2_neup_7_to_6_vote_and_ferrara_open_duel",
            "target_entity": "neup_kowalczyk_7_to_6_and_ferrara_40pp_rebuttal_beats_120_to_224",
            "evidence_beats": [120, 138, 197, 207, 208, 210, 215, 219, 220, 222, 223, 224],
            "question": "Explain how NEUP Editorial Board Chair Prof. Bernard Kowalczyk shifted from circulating a 12-month deferral memo to casting the tie-breaking 7th vote on March 19, which Season 4 Act I trigger retired on-screen, and what Act III escalation Julian Ferrara triggered immediately after the gavel.",
            "ground_truth": {
                "kowalczyk_deferral_and_6_to_6_tie": "At Beat 210, Dr. Evelyn Park warned that incorruptible thirty-year NEUP Board Chair Prof. Bernard Kowalczyk (age 64, zero Northstar ties) circulated a 4-page memo recommending a 12-month deferral pending expiration of Konrad's intact Oct 2028 Bern censure to shield NEUP from libel bankruptcy. After Northstar's federal ERISA filing hit Boston press, two moderate editors wavered, locking NEUP's 13-member board 6-to-6 with Kowalczyk holding chair seven (Beat 219).",
                "seventh_chair_and_board_verdict": "At Thursday's recorded Harvard Square inquiry (Beat 220), Konrad owned his 2024 Swiss Pages 1-6 cleanly, laid Dr. Annika Vogel's Dec 4 scope order (Beat 120) beside Martha Delgado's certified Page 118 transcript (Beat 207), waived 100% of personal pre-October-2028 press royalties into public open-data library escrow, and accepted printing signed mathematical counter-critiques even from Julian Ferrara himself, planting trg_editorial_board_open_forum_standard. At Friday's March 19 full assembly (Beats 222-223), despite conservative skeptic Prof. Patricia Brennan holding six NO votes on fiduciary caution, Chair Kowalczyk broke the 6-to-6 tie casting vote 7 for the Unredacted Open Named Peer-Review Forum Mandate (closing March 29 at 5:00 PM) and explicitly retiring trg_blind_referee_conflict_mirror.",
                "ferrara_open_duel_cliffhanger": "Five minutes after the 7-to-6 gavel fell (Beat 223), NEUP General Counsel delivered Julian Ferrara's signed written waiver of double-blind anonymity registering him as Named Mathematical Opponent #1 with a 40-page actuarial rebuttal ('On Solvency Pooling and Behavioral Adherence Elasticity'). At Beat 224, Nora identified page 22's synthetic 'symmetric shift-worker adherence elasticity' assumption, locking both U.S. District Court ERISA/CMS 1332 and NEUP's Open Forum squarely onto Monday, March 29.",
            },
        },
        {
            "category": "season4_act2_trigger_evolution_and_permanent_invariants_beats_1_to_224",
            "target_entity": "five_active_triggers_one_retired_zero_miriam_beat_224",
            "evidence_beats": [1, 16, 55, 120, 180, 188, 197, 202, 214, 220, 223, 224],
            "question": "Audit the exact Season 4 conditional trigger state at Beat 224 (including newly planted and explicitly retired triggers), verify Miriam Hale's trigger-free invariant, and confirm every permanent Season 1-4 cost preserved intact.",
            "ground_truth": {
                "retired_in_chunk_16": [
                    "trg_blind_referee_conflict_mirror (expired_explicitly at Beat 223, target: npc_evelyn_park) - fulfilled in full when NEUP's Editorial Board passed the 7-to-6 Open Named Peer-Review Forum Publication Mandate.",
                ],
                "active_triggers_entering_chunk_17": [
                    "trg_monograph_open_referee_clause (active, target: npc_nora, planted Beat 189)",
                    "trg_health_tier_sunlight_rule (active, target: npc_claire_hargrove, planted Beat 189)",
                    "trg_actuarial_solvency_denominator_oath (active, target: npc_martha_delgado, planted Beat 202)",
                    "trg_hospital_stop_loss_daylight_oath (active, target: npc_victor_castellano, planted Beat 214)",
                    "trg_editorial_board_open_forum_standard (active, target: npc_bernard_kowalczyk, planted Beat 220)",
                ],
                "active_miriam_triggers": [],
                "permanent_costs_preserved": "Konrad's Oct 2028 Bern censure (~19 months remaining as of March 19, 2027) and permanent Alder Ridge campus ban stay 100% intact (strictly unpaid/unaffiliated author rail plus 100% of pre-Oct-2028 press royalties waived into public open-data escrow); Miriam Hale (age 25) stays 100% trigger-free; Prof. Gert's Emeritus pension supplement stays permanently forfeited; Amherst's 2 deferred fellows stay deferred to Autumn 2027; Dr. Nora Lindholm teaches on her NDA-free Six-University Lectureship; Tobias Marsh maintains absolute zero-contact First Circuit clerkship isolation under Judge Morales once Northstar enters U.S. District Court; Claire & Rachel operate Massachusetts's four-city Open Audit Board (Dorchester, Worcester, Springfield, Lowell) strictly covering consenting working adults aged 25-64 with zero minors or disabled populations.",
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
    needs_chunk_15 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 208:
            needs_chunk_15 = False
    if needs_chunk_15:
        print("=== Rebuilding Chunk 15 checkpoint idempotently (beat_count != 208) ===")
        import build_chunk_15
        build_chunk_15.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 208, f"Expected Chunk 15 checkpoint beat_count == 208, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_209_to_212()
        + build_beats_213_to_216()
        + build_beats_217_to_220()
        + build_beats_221_to_224()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 16, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 16 - Season 4 Act II: Federal ERISA "
        f"& The Open-Review Vote (Beats 209-224): {engine.title} ==="
    )
    chunk16_visible_words = 0
    chunk16_dialogue_ratios: list[float] = []
    chunk16_true_dial_ratios: list[float] = []
    chunk16_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=209):
        raw_json_str = json.dumps(beat_json, ensure_ascii=False)
        assert "\u2014" not in raw_json_str, f"Beat {offset} JSON contains em-dash"
        assert "\u2013" not in raw_json_str, f"Beat {offset} JSON contains en-dash"
        assert "\u2014" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert "\u2013" not in player_input, f"Beat {offset} player_input contains en-dash"

        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        clean_txt, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        true_d = _true_dialogue_ratio(clean_txt)
        print(
            f"Beat {offset:03d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:36s} | "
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
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk16_visible_words += clean_words
        chunk16_dialogue_ratios.append(d_ratio)
        chunk16_true_dial_ratios.append(true_d)
        chunk16_sc_total += sc_count

    assert engine.beat_count == 224, f"Expected 224 cumulative beats, got {engine.beat_count}"

    # Verify exact 5 active Season 4 triggers entering Chunk 17, 1 retired on-screen, and ZERO triggers on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_monograph_open_referee_clause",
        "trg_health_tier_sunlight_rule",
        "trg_actuarial_solvency_denominator_oath",
        "trg_hospital_stop_loss_daylight_oath",
        "trg_editorial_board_open_forum_standard",
    }, f"Unexpected active/suppressed triggers at Beat 224: {[t.trigger_id for t in active_tr]}"
    assert engine.triggers["trg_blind_referee_conflict_mirror"].status == "expired", (
        "Expected trg_blind_referee_conflict_mirror to be expired at Beat 223"
    )
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append Season 4 Act II chronicle summary for Chunk 16 (Beats 209-224)
    engine.arc_summaries.append({
        "chunk_index": 16,
        "beat_range": "209-224",
        "time_span": (
            "2027-03-12T13:10:00Z -> 2027-03-19T17:15:00Z (7d 4h 5m across Boston, Cambridge, Springfield, "
            "and Worcester with two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)"
        ),
        "summary": (
            "Season 4 Act II (Federal ERISA & The Open-Review Vote): Honoring Konrad's intact Oct 2028 Bern censure "
            "(19 months left, zero royalties accepted before Oct 2028), campus ban, Gert's forfeited pension, Amherst's "
            "2 deferred fellows, Tobias's spotless First Circuit firewall, and trigger-free Miriam, Rachel exposes "
            "Northstar's hybrid Employer-Bridge Stop-Loss Reinsurance Wrapper while Prof. Gert uncovers Baystate CEO "
            "Victor Castellano's $19.2M ER loss and $34M Northstar Holdings stop-loss corridor alongside a 14.6% Q4 "
            "shift-worker ER surge. Rejecting Ferrara's $6M Worcester rebate, Castellano locks "
            "trg_hospital_stop_loss_daylight_oath and breaks the 3-hospital 11.8% cartel before Judge Raymond Cho, who "
            "denies Northstar's ERISA stay under Rutledge v. PCMA. Ferrara immediately escalates into U.S. District "
            "Court (March 29) and CMS 1332 (locking Tobias onto absolute zero contact) while Holdings hits Baystate "
            "with a 14-day review; Delgado answers with Massachusetts's signed Chapter 176J Stabilization Pool as Gert "
            "catches Northstar recycling its disproved 2024 salaried cohort inside CMS Appendix C. In Cambridge, "
            "Konrad flips deciding Chair Prof. Bernard Kowalczyk off a 12-month deferral into "
            "trg_editorial_board_open_forum_standard, winning NEUP's March 19 board vote 7-to-6 (explicitly retiring "
            "trg_blind_referee_conflict_mirror) right as Ferrara waives anonymity and serves a 40-page signed actuarial "
            "rebuttal locking twin Monday, March 29 Act III clocks."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "\u2014" in fountain_text or "\u2013" in fountain_text:
        fountain_text = fountain_text.replace("\u2014", " - ").replace("\u2013", "-")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("\u2014") == 0, "FULL_SCREENPLAY.fountain contains em-dashes"
    assert fountain_path.read_text(encoding="utf-8").count("\u2013") == 0, "FULL_SCREENPLAY.fountain contains en-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
    import build_chunk_06
    import build_chunk_07
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11
    import build_chunk_12
    import build_chunk_13
    import build_chunk_14
    import build_chunk_15
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    build_chunk_11.append_curated_season3_act1_qa(qa_path)
    build_chunk_12.append_curated_season3_act2_qa(qa_path)
    build_chunk_13.append_curated_season3_act3_qa(qa_path)
    build_chunk_14.append_curated_season3_finale_qa(qa_path)
    build_chunk_15.append_curated_season4_act1_qa(qa_path)
    total_qa = append_curated_season4_act2_qa(qa_path)
    assert total_qa >= 700, f"Expected >= 700 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=17,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_17_handoff.md",
    )
    season4_act3_launchpad = """
---

## 3. Season 4 Act II Complete Ledger & Act III Launchpad (Entering Beat 225)

- **Cumulative Status:** **224 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-03-19T17:15:00Z`, 155 days across Seasons 1-3 + Season 4 Acts I-II).
- **Season 4 Act II Breakthroughs & Twin Monday, March 29 Act III Clocks:**
  1. **Boston Federal ERISA / CMS 1332 / Baystate Stop-Loss Front (`Monday, March 29` U.S. District Court & `March 31` Stop-Loss Review):** After Rachel Solis uncovered Northstar's hybrid Employer-Bridge Stop-Loss Reinsurance Wrapper and Prof. Gert pulled Baystate Regional's audited $19.2M ER loss and $34M Northstar Holdings stop-loss corridor alongside Rachel's 14.6% Q4 shift-worker ER surge, Baystate CEO Victor Castellano rejected Julian Ferrara's $6M Worcester stop-loss rebate (`trg_hospital_stop_loss_daylight_oath`) and testified live before Judge Raymond Cho in Suffolk BLS. Judge Cho DENIED Northstar's ERISA stay under U.S. Supreme Court *Rutledge v. PCMA* and stalled the remaining two hospitals' 11.8% rate filing. Ferrara countered immediately by filing in **U.S. District Court (Boston)** (hearing **Monday, March 29**) plus a **CMS Federal 1332 Innovation Waiver Petition** (locking Tobias Marsh onto absolute zero-contact First Circuit isolation!), while Northstar Holdings hit Baystate with a 14-day Stop-Loss Credit Review Notice (March 31). Martha Delgado delivered Massachusetts's counter-signed Chapter 176J State Reinsurance Stabilization Pool, a second hospital network CEO quietly reached out to Castellano, and Prof. Gert caught Northstar recycling its disproved 2024 salaried tech/finance baseline straight inside CMS 1332 Appendix C!
  2. **Cambridge Open Named Peer-Review Forum Front (`Monday, March 29, 5:00 PM` Forum Close):** Facing incorruptible NEUP Editorial Board Chair Prof. Bernard Kowalczyk's 12-month deferral memo and a 6-to-6 board tie, Konrad laid Dr. Annika Vogel's Dec 4 ruling beside Martha Delgado's certified Page 118 transcript, waived 100% of pre-Oct-2028 personal press royalties into public open-data escrow, and accepted signed mathematical rebuttal (`trg_editorial_board_open_forum_standard`). On Friday March 19, despite conservative skeptic Prof. Patricia Brennan holding 6 NO votes, Chair Kowalczyk broke the tie 7-to-6 passing the Unredacted Open Named Peer-Review Forum Mandate and explicitly retiring Dr. Evelyn Park's `trg_blind_referee_conflict_mirror`! Five minutes later, **Julian Ferrara, FSA waived double-blind anonymity in writing and registered as Named Mathematical Opponent #1**, filing a 40-page signed actuarial rebuttal (*On Solvency Pooling and Behavioral Adherence Elasticity*, resting on page 22's synthetic 'symmetric shift-worker adherence elasticity' assumption) closing **Monday, March 29 at 5:00 PM**!
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  - **Konrad Lindner (`pc_konrad`):** October 2028 Swiss censure intact (**~19 months remaining**); permanent Alder Ridge campus ban honored; strictly unpaid/unaffiliated author rail plus **100% of pre-Oct-2028 press royalties waived into public open-data library escrow**.
  - **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 224 beats.
  - **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement remains permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly deferred to Autumn 2027 on bridge stipends.
  - **Dr. Nora Lindholm (`npc_nora`, age 24):** Sovereign NDA-free Six-University Visiting Open-Econometrics Lecturer (>21,000 downloads).
  - **Tobias Marsh (`npc_tobias`, age 26):** **ABSOLUTE ZERO-CONTACT First Circuit appellate clerkship firewall** under Judge Morales once Northstar entered U.S. District Court (Boston).
  - **Consenting Adults Only:** Zero minors, zero disabled characters anywhere in Season 4 (health-plan cohorts strictly consenting working adults aged 25-64).
- **Trigger Registry Entering Chunk 17 (5 Active, 1 Retired On-Screen, ZERO on Miriam!):**
  - Retired cleanly on-screen at Beat 223: `trg_blind_referee_conflict_mirror` (`expired`, target: `npc_evelyn_park`)
  - Active entering Beat 225:
    - `trg_monograph_open_referee_clause` (`active`, target: `npc_nora`)
    - `trg_health_tier_sunlight_rule` (`active`, target: `npc_claire_hargrove`)
    - `trg_actuarial_solvency_denominator_oath` (`active`, target: `npc_martha_delgado`)
    - `trg_hospital_stop_loss_daylight_oath` (`active`, target: `npc_victor_castellano`, 168h clock -> March 31 Stop-Loss Review)
    - `trg_editorial_board_open_forum_standard` (`active`, target: `npc_bernard_kowalczyk`, 240h clock -> March 29 5:00 PM Open Forum Close)
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season4_act3_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_16_beats": 16,
        "chunk_16_visible_words": chunk16_visible_words,
        "chunk_16_avg_dialogue_ratio": round(sum(chunk16_dialogue_ratios) / len(chunk16_dialogue_ratios), 3),
        "chunk_16_avg_true_dialogue_ratio": round(sum(chunk16_true_dial_ratios) / len(chunk16_true_dial_ratios), 3),
        "chunk_16_inline_state_changes": chunk16_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "active_miriam_triggers": [t.trigger_id for t in active_triggers if "npc_miriam" in t.targets],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "fountain_en_dashes": fountain_path.read_text(encoding="utf-8").count("\u2013"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk16_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_16.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_17_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 16 (SEASON 4 ACT II) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
