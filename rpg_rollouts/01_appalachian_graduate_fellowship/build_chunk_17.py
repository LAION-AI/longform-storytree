"""Build, validate, fold, and export Chunk 17 - Season 4 Act III: The Symmetry
Proof & The Second Hospital (Beats 225-240) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 16 checkpoint (beat_count == 224), rebuilding Chunk 16 first
if world_state.json is absent or not at beat 224.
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


def build_beats_225_to_228() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 225-228 (Saturday Mar 20 -> Sunday Mar 21)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 225: Sat Mar 20, 2027 - 9:40 AM | Cambridge Public Library | "Page Twenty-Two"
    # =========================================================================
    p225 = (
        "Advancing sixteen hours and twenty-five minutes into bright, brisk Saturday morning at 9:40 AM, "
        "March twentieth inside the sunlit reading room of Cambridge Public Library on municipal ground, "
        "I spread Julian Ferrara's forty-page signed actuarial treatise squarely beside my bound Chapters "
        "Three and Four proofs, my intact October 2028 Bern censure order (nineteen honest months remaining, "
        "zero royalties taken before October 2028), and two plain paper coffees. Staying strictly on my unpaid "
        "author side of the oak table while Dr. Nora Lindholm, Dr. Rachel Solis, and wholly trigger-free Miriam "
        "audit Ferrara's page twenty-two symmetry assumption, I ask Nora bluntly not to stop at what Ferrara "
        "got wrong, and tell me straight where his forty pages actually hit bone inside my own monograph."
    )
    s225 = "\n".join([
        "INT. CAMBRIDGE PUBLIC LIBRARY READING ROOM - MORNING",
        "",
        "Crisp Saturday sun floods oak tables. Nora taps red ink across page twenty-two and page thirty-one of Ferrara's treatise beside Konrad's open monograph proofs as Prof. Gert rings on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_public_library",
            magnitude=25,
            changes={
                "lighting": "bright_saturday_march_sunlight_across_municipal_oak",
                "atmosphere": "focused_actuarial_dissection_of_ferrara_40_page_rebuttal",
            },
            cause="Day 1 of NEUP's 10-day Open Named Peer-Review Forum begins on public municipal ground",
        ),
        "",
        "NORA",
        "Thank you for asking the hard question first instead of fishing for cheers, Konrad. Page twenty-two is where Julian Ferrara tries to bury us in plain sight: his entire solvency-pooling theorem assumes symmetric shift-worker adherence elasticity, treating overnight hospital aides and salaried office staff as one identical response curve under parameter alpha subscript m.",
        "Once Rachel plugs Baystate's fourteen-point-six-percent Quarter Four emergency surge and Worcester's eighty-one-point-two-percent voluntary baseline into his variance matrix, page twenty-two shatters to four decimals. Now flip nine pages right to page thirty-one, because Julian Ferrara is NOT an amateur! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "electric_scholarly_zest -> razor_sober_mathematical_respect",
                "knowledge_gained": "ferrara_page_31_spots_real_adverse_selection_tail_covariance_edge_case_in_chapter_4_section_4_3",
            },
            cause="Nora identifies both Ferrara's synthetic page-22 flaw and his legitimate page-31 critique of Chapter 4 Section 4.3",
        ),
        "",
        "RACHEL SOLIS",
        "Look straight at Equation Twelve in your own Chapter Four, Section Four-Point-Three, Konrad. When you derived unrigged opt-out pooling for consenting adults aged twenty-five to sixty-four, you assumed zero adverse-selection tail correlation among low-utilizer adults under forty if copay tiers disappear overnight.",
        "Ferrara caught that exact boundary assumption on page thirty-one! He argues that even a three-percent tail drift in young healthy enrollees inflates base Health Connector premiums by eleven percent. If we walk into NEUP's independent MIT verifier this afternoon pretending Section Four-Point-Three has no boundary flaw, Bernard Kowalczyk's open-forum standard halts print lock cleanly! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ferrara_named_rebuttal_40pp",
            magnitude=50,
            changes={
                "functional_or_digital_state": "audited_showing_synthetic_page_22_symmetry_flaw_paired_with_genuine_page_31_edge_case_critique_of_chapter_4_3",
            },
            cause="Nora and Rachel confirm Ferrara's 40-page treatise combines a fatal page-22 flaw with a real page-31 technical edge case",
        ),
        "",
        "MIRIAM",
        "Good. That means we do not hide behind excuses at three-fifteen; you prove whether real Massachusetts variance bounds Section Four-Point-Three honestly, or you publish a clean signed erratum in broad daylight. Arthur, you are live from Montpelier: did Washington answer Massachusetts's CMS filing?",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Morning, Cambridge! Pension still permanently gone, Tobias still on absolute zero contact in Burlington chambers honoring Judge Morales's First Circuit wall, and Washington just moved fast! Thirty minutes ago CMS Federal Waiver Review issued a formal seventy-two-hour Completeness Deficiency Notice on Northstar's Appendix C, citing Massachusetts's catch of their recycled 2024 salaried tech cohort! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_cms_deficiency_notice",
            magnitude=75,
            changes={
                "ownership_possession": "cms_federal_waiver_desk_served_onto_northstar_and_massachusetts_ag",
                "spatial_location": "federal_register_and_state_street_docket",
                "functional_or_digital_state": "72_hour_completeness_deficiency_notice_requiring_northstar_to_cure_recycled_2024_salaried_baseline_by_tuesday_march_23",
            },
            cause="CMS responds to Prof. Gert's Appendix C catch with a 72-hour completeness deficiency clock",
        ),
        "Northstar has until Tuesday noon to cure Appendix C or lose federal subsidy cover ahead of March twenty-ninth. Keep your math cleaner than his at three-fifteen, Konrad; real scholars welcome an honest edge case!",
    ])
    beats.append((p225, {
        "turn_metadata": {
            "beat_id": 225,
            "scene_title": "Page Twenty-Two",
            "location_id": "loc_cambridge_public_library",
            "in_world_timestamp": "2027-03-20T09:40:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 9:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 25 minutes",
            "calendar_check": "Advances monotonically +16h 25m from Beat 224 (Fri Mar 19 5:15 PM) to Sat Mar 20 9:40 AM; municipal library keeps Konrad off Alder Ridge.",
            "why_cut_here": "Cuts immediately after the twin reveal: CMS hits Northstar with a 72-hour Appendix C deficiency clock, while Ferrara's page 31 exposes a real edge-case boundary in Konrad's own Chapter 4 Section 4.3.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants unvarnished mathematical truth from Nora and Rachel about where Ferrara's 40 pages actually threaten Chapters 3-4",
                    "what_if_they_fail": "NEUP's independent MIT verifier halts unredacted print lock under Chair Kowalczyk's open-forum standard",
                    "why_now": "Day 1 of the 10-day Open Forum with NEUP's recorded procedural opening set for 3:15 PM today",
                },
                "value_charge_flip": "mathematical_confidence: + -> tested_sharply",
                "active_opposition_and_clock": "Julian Ferrara's formidable page-31 edge-case attack on Chapter 4.3 AND CMS's new 72-hour Tuesday noon cure window.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Treating Julian Ferrara as a strawman fails because while page 22's synthetic symmetry breaks on real data, page 31 catches a genuine unverified boundary assumption inside Konrad's own Chapter 4.3.",
            "pressure_and_dilemma": "Hide or minimize the Section 4.3 boundary assumption and risk losing NEUP's MIT verifier outright, OR concede the edge case in open daylight and risk handing Ferrara ammunition before federal court.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora audits Ferrara's 40 pages honestly to four decimal places on both page 22 and page 31."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire coordinates downtown with Massachusetts AG federal litigation staff after CMS's 72-hour notice."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado monitors CMS's Tuesday noon completeness clock ahead of March 29."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Baystate's 14.6% Q4 ER surge anchors Rachel's variance check while Castellano coordinates off-screen with Merrimack Valley."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk's open-forum exception states any reproducible derivation flaw halts print lock, making page 31 genuinely dangerous."},
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Ferrara's page 22 assumes synthetic symmetric shift-worker adherence elasticity", "Ferrara's page 31 caught a real zero-tail-correlation assumption in Chapter 4.3", "CMS issued a 72-hour Appendix C deficiency notice closing Tuesday noon"],
                    "falsely_believes": ["NEUP's independent verifier will automatically prioritize page 22 over page 31"],
                    "hides": ["Stung pride that her own Beat 195 replication missed the healthy-tail boundary condition"],
                    "must_not_know": ["How sharply MIT verifier Prof. Samuel Osei will grill BOTH sides at 3:15 PM"],
                    "nested_tom": ["Nora knows Konrad refuses to fake a clean proof when an edge case is real"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Konrad stays strictly on his unpaid author rail with Bern Oct 2028 intact", "Tobias Marsh stays at absolute zero contact in Burlington chambers"],
                    "falsely_believes": ["CMS's 72-hour deficiency notice forces Northstar to retreat on its federal waiver"],
                    "hides": ["Quiet fatigue juggling final Stowe dissertation edits due next Friday"],
                    "must_not_know": ["That Northstar Holdings is simultaneously pressuring a second Massachusetts hospital CEO over a $28M stop-loss line"],
                    "nested_tom": ["Miriam believes admitting an honest boundary condition in daylight disarms Ferrara's moral attack"],
                },
            },
            "cause_and_effect": "Beat 224 Act II cliffhanger -> Because Konrad insists Nora and Rachel audit Ferrara's 40 pages honestly without ego -> They expose page 22's symmetry error, discover a genuine page-31 edge case in Chapter 4.3, and learn CMS served Northstar a 72-hour Appendix C deficiency notice.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Declares Ferrara's entire 40-page rebuttal complete garbage and promises an easy sweep.",
                    "original_chosen_reaction": "Credits Ferrara's real mathematical catch on page 31 honestly, forcing Konrad and herself to confront Chapter 4.3's boundary assumption.",
                    "new_light_reframe": "Elevates the Open Forum into an authentic, high-stakes scholarly duel where truth cuts both ways.",
                    "voice_fingerprint_check": "Dry quantitative precision ('symmetric shift-worker adherence elasticity', 'plugs into his variance matrix', 'shatters to four decimals').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear scientific honesty valuing real falsifiability over protective ego, strictly inside his unpaid October 2028 author rail.",
                    "whole_life_pressure": "Three-fifteen PM NEUP procedural opening looms five hours away.",
                    "sensory_perceptions": {"sight": "Red ink underlining both page 22 and page 31 of Ferrara's treatise beside his monograph proofs", "hearing": "Prof. Gert's dry chuckle crackling from Montpelier over library quiet", "touch_and_kinesthetics": "Warm paper coffee cup resting beside intact Bern censure slip", "smell": "Old library binding glue and dark roast", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 138 offering Thomas Vermeer a genuine correction pledge if open data beat his thesis"],
                    "emotions": {"surface_emotion": "steady analytical composure", "hidden_underlying_emotion": "sharp respect for facing a real mathematical opponent instead of a sloppy fraud"},
                    "needs": ["Decide how to meet Prof. Samuel Osei and Julian Ferrara cleanly at 3:15 PM on Chapter 4.3"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause demanding four-decimal intellectual honesty even when it stings.",
                    "whole_life_pressure": "Monday's Six-University seminar lecture notes still half-finished in her satchel.",
                    "sensory_perceptions": {"sight": "Equation 12 on Konrad's proof sheet next to Ferrara's page 31 matrix", "hearing": "Rachel confirming the 3% young-enrollee tail covariance gap", "touch_and_kinesthetics": "Red pen gripped crisp against library oak", "smell": "Fresh ink and March air", "taste": "Sharp espresso"},
                    "triggered_memories": ["Beat 195 defending Chapters 3-4 before Evelyn Park with total confidence"],
                    "emotions": {"surface_emotion": "razor sober focus", "hidden_underlying_emotion": "fierce determination to bound Section 4.3 empirically before Wednesday"},
                    "needs": ["Prepare empirical variance bounds ahead of 3:15 PM at NEUP"],
                    "intentions": "Cross-check Worcester and Lowell's 25-40 age-band variance with Rachel before afternoon.",
                    "internal_monologue": "Ferrara missed the shift-worker ER cliff on page twenty-two, yet he actually found a real boundary gap on page thirty-one. Good thing I hate handwaving more than I hate admitting he can do math.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "First-generation quantitative discipline refusing to smooth any residual on either side.",
                    "whole_life_pressure": "Somerville grocery run and her mother's Sunday check-in on her mind.",
                    "sensory_perceptions": {"sight": "Green-striped Massachusetts variance rows beside Equation 12", "hearing": "Miriam grounding the room calmly", "touch_and_kinesthetics": "Mechanical pencil tapping light against her clipboard", "smell": "Paper coffee and wool", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 74 swearing never to smooth an honest residual for anyone's slide deck"],
                    "emotions": {"surface_emotion": "crisp empirical clarity", "hidden_underlying_emotion": "quiet pride working with people who face hard numbers straight"},
                    "needs": ["Verify Massachusetts's 25-40 voluntary-tier variance cleanly on zero-PII data"],
                    "intentions": "Pull zero-PII age-stratified aggregate retention variances from Worcester and Lowell.",
                    "internal_monologue": "If we only audit enemies' numbers and gloss over our own boundary conditions, we turn into David Chen. Let us bound Equation Twelve on real public numbers.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; grounded adult parity beside Konrad.",
                    "whole_life_pressure": "Final Stowe dissertation committee copy due Friday March 26.",
                    "sensory_perceptions": {"sight": "Konrad listening without a single defensive flinch as Rachel names Equation 12", "hearing": "Arthur's cheerful Montpelier report about CMS's 72-hour notice", "touch_and_kinesthetics": "Warm wool cuff resting on oak beside her closed notebook", "smell": "Briggs coffee and sunlit paper", "taste": "Warm roast"},
                    "triggered_memories": ["Beat 16 writing 'No parlor tricks. No scores kept.' on the overlook card"],
                    "emotions": {"surface_emotion": "clear calm steadiness", "hidden_underlying_emotion": "deep quiet admiration watching Konrad welcome real mathematical rigor"},
                    "needs": ["Walk beside Konrad into NEUP's 3:15 PM procedural opening without flinching"],
                    "intentions": "Attend NEUP's 3:15 PM recorded opening and support honest bounded proof.",
                    "internal_monologue": "Ferrara found one real edge case and missed the whole human reality of night-shift workers. Watching Konrad refuse to hide behind ego is half the reason I still choose this room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Absolute zero-contact First Circuit judicial ethics discipline under Judge Morales.",
                    "whole_life_pressure": "Drafting an unrelated Vermont property-easement bench memo in Burlington.",
                    "sensory_perceptions": {"sight": "Burlington chambers law books", "hearing": "Lake Champlain wind", "touch_and_kinesthetics": "Cold coffee mug", "smell": "Old case reporters", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 217 locking absolute zero contact once Northstar entered U.S. District Court"],
                    "emotions": {"surface_emotion": "disciplined quiet", "hidden_underlying_emotion": "trusting his friends completely"},
                    "needs": ["Keep his federal clerkship firewall 100% spotless"],
                    "intentions": "Remain completely out of contact on all Boston and health-law matters.",
                    "internal_monologue": "Not one text, not one query. Judge Morales's firewall stays granite.",
                    "offscreen_activity": "Works strictly on unrelated Vermont appellate bench memos in Burlington with zero contact with anyone in Boston or Cambridge.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Zero-dollar Honorary Senior Fellow archival tenacity in Montpelier.",
                    "whole_life_pressure": "Stiff left knee in damp March air; Ruth's Saturday market list.",
                    "sensory_perceptions": {"sight": "Federal Register CMS 1332 deficiency notice glowing on his public terminal", "hearing": "Library clock ticking", "touch_and_kinesthetics": "Tweed sleeve over warm mug", "smell": "Dusty statutes", "taste": "Ginger tea"},
                    "triggered_memories": ["Beat 55 forfeiting his Emeritus pension to put truth in sunlight"],
                    "emotions": {"surface_emotion": "dry archival satisfaction", "hidden_underlying_emotion": "sharp vigilance watching for Northstar's CMS pivot"},
                    "needs": ["Track Northstar's 72-hour CMS reply closely through Tuesday noon"],
                    "intentions": "Watch the Federal Register docket continuously from Montpelier's public archive.",
                    "internal_monologue": "Seventy-two hours for Ferrara's Washington lawyers to explain why they pasted salaried tech workers onto shift workers. They will not fold quietly; watch Tuesday noon.",
                    "offscreen_activity": "Monitors the Federal Register CMS 1332 portal from Montpelier's public reading room.",
                },
            ],
        },
        "screenplay_beat": {"script": s225},
        "player_handoff": {
            "active_dilemma": "CMS just served Northstar a 72-hour Appendix C deficiency clock, yet Julian Ferrara's page 31 caught a genuine unverified boundary assumption in Konrad's Chapter 4 Section 4.3 hours before NEUP's MIT verifier opens the 10-day Open Forum.",
            "prompt": "Enter NEUP's 3:15 PM recorded Open Named Peer-Review Forum opening across from Chair Kowalczyk, skeptic Patricia Brennan, MIT verifier Prof. Samuel Osei, and Julian Ferrara himself.",
        },
    }))

    # =========================================================================
    # BEAT 226: Sat Mar 20, 2027 - 3:15 PM | NEUP Reading Annex | "The MIT Verifier"
    # =========================================================================
    p226 = (
        "Advancing five hours and thirty-five minutes to 3:15 PM inside the wood-paneled Harvard Square "
        "bookshop reading annex where NEUP Chair Prof. Bernard Kowalczyk and Dr. Evelyn Park convene the "
        "recorded procedural opening of the ten-day Open Named Peer-Review Forum, I place my intact October "
        "2028 Bern censure slip squarely beside my bound Chapters Three and Four proofs and my zero-royalty "
        "escrow stipulation. Facing MIT Lead Verifier Prof. Samuel Osei, board skeptic Prof. Patricia Brennan, "
        "and Named Mathematical Opponent Number One Julian Ferrara in person, I neither dodge nor minimize "
        "page thirty-one: speaking strictly as an unpaid scholar, I concede openly on the recorded tape that "
        "Section Four-Point-Three's young-enrollee covariance boundary requires explicit empirical bounding "
        "by Wednesday's midterm session, and ask Prof. Osei to hold Ferrara's page twenty-two symmetric "
        "shift-worker elasticity assumption to the exact same primary-data bar."
    )
    s226 = "\n".join([
        "INT. HARVARD SQUARE BOOKSHOP READING ANNEX - AFTERNOON",
        "",
        "Afternoon glare hits mahogany. MIT verifier Prof. Samuel Osei sets red tabs on Konrad's proofs before Ferrara, Kowalczyk, Park, Brennan, Miriam, and Nora. "
        + sc(
            layer="W",
            entity_type="person_or_agent",
            entity_id="npc_samuel_osei",
            magnitude=50,
            changes={
                "location": "neup_reading_annex",
                "age": 57,
                "role": "mit_independent_open_forum_lead_verifier",
                "emotional": "austere_neutral_rigor -> sharpened_empirical_engagement",
                "social_relational": "seated_by_kowalczyk_to_adjudicate_neup_10_day_open_forum_strictly_on_math",
            },
            cause="MIT biostatistician Prof. Samuel Osei opens the recorded 10-day Open Named Peer-Review Forum",
        ),
        "",
        "PROF. SAMUEL OSEI",
        "Let the recorded minutes open at three-fifteen PM with zero tolerance for courtroom theater from either chair. I am not here to adjudicate Swiss administrative censures or Boston insurance politics. I am here to verify two competing mathematical claims before Monday, March twenty-ninth at five PM.",
        "First, Dr. Lindholm, put your hand down until I finish! Before I inspect one line of Mr. Ferrara's page twenty-two, my panel noticed the exact edge case he flagged on page thirty-one: Equation Twelve in Chapter Four, Section Four-Point-Three assumes zero adverse-selection tail correlation among healthy adults under forty. That is an unproved assumption, not a theorem! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "razor_sober_mathematical_respect -> bristling_interrupted_friction",
            },
            cause="Osei cuts Nora off cleanly and puts Chapter 4.3's boundary gap straight onto the recorded tape first",
        ),
        "",
        "NORA",
        "Wait a second, Professor Osei! You are really starting with a sub-one-percent boundary assumption while Mr. Ferrara's page twenty-two wipes fourteen-point-six percent of Springfield shift-worker ER spikes off the planet?! Both equations belong on the exact same balance sheet before anyone threatens print lock!",
        "",
        "PROF. PATRICIA BRENNAN",
        "Sit back in your chair, Dr. Lindholm! I voted NO yesterday specifically because I feared this forum would turn into partisan advocacy! Professor Osei holds independent MIT authority here, and if Mr. Lindner's Equation Twelve carries an unproved boundary flaw, my twelve-month deferral returns to the floor! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_patricia_brennan",
            magnitude=25,
            changes={
                "emotional": "fiduciary_caution -> icy_unyielding_procedural_enforcement",
            },
            cause="Brennan rebukes Nora sharply to enforce strict mathematical symmetry across the open forum",
        ),
        "",
        "Hush settles as Konrad concedes Section 4.3 plainly. Osei turns onto Ferrara.",
        "",
        "JULIAN FERRARA",
        "Credit where credit is due, Mr. Lindner: most academics spend twenty minutes denying a clean hit, and you just owned Equation Twelve in thirty seconds flat. Bring your empirical covariance bound Wednesday at one-thirty, and I will gladly stake page twenty-two's symmetric adherence elasticity against your Massachusetts public tables right beside it. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=25,
            changes={
                "emotional": "icy_laser_focus -> sharp_competitive_intellectual_respect",
                "knowledge_gained": "konrad_conceded_section_4_3_boundary_test_publicly_forcing_equal_empirical_bar_onto_page_22",
            },
            cause="Konrad's unarmored concession strips Ferrara of defensive leverage and locks both equations onto Wednesday's chalkboard",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Now THAT is what an open named peer-review forum sounds like, Patricia! Recorded cleanly: Mr. Lindner's unpaid author status and full pre-October-2028 royalty escrow remain intact, and neither party gets to hide behind excuses. Wednesday, March twenty-fourth at one-thirty PM in our assembly chamber: bounded empirical proof on Equation Twelve versus primary heteroskedastic verification of page twenty-two! Adjourned! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_editorial_board_open_forum_standard",
            trigger_id="trg_editorial_board_open_forum_standard",
            targets=["npc_bernard_kowalczyk"],
            magnitude=25,
            changes={
                "activation_status": "firing",
                "intensity_level": "wednesday_midterm_chalkboard_duel_equation_12_vs_page_22",
            },
            cause="Kowalczyk locks Wednesday's midterm empirical duel under strict mathematical neutrality",
        ),
    ])
    beats.append((p226, {
        "turn_metadata": {
            "beat_id": 226,
            "scene_title": "The MIT Verifier",
            "location_id": "loc_neup_reading_annex",
            "in_world_timestamp": "2027-03-20T15:15:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 3:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h 35m from Beat 225 (Sat Mar 20 9:40 AM) to Sat Mar 20 3:15 PM.",
            "why_cut_here": "Cuts right as Chair Kowalczyk locks Wednesday's 1:30 PM midterm empirical duel pitting Equation 12 directly against Ferrara's page 22 before MIT Verifier Prof. Samuel Osei.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants strict reciprocal empirical testing from MIT verifier Prof. Samuel Osei and Julian Ferrara",
                    "what_if_they_fail": "Patricia Brennan revives the 12-month deferral citing an unproved boundary flaw in Chapter 4.3",
                    "why_now": "Opening procedural session of NEUP's 10-day Open Named Peer-Review Forum",
                },
                "value_charge_flip": "forum_standing: threatened -> symmetric_duel_locked",
                "active_opposition_and_clock": "MIT verifier Prof. Samuel Osei's unsparing neutrality, Patricia Brennan's vigilant skepticism, and Julian Ferrara's sharp MIT poise racing Wednesday 1:30 PM.",
                "someone_behaves_badly": "Nora interrupts Prof. Samuel Osei mid-sentence out of stung impatience, drawing a crisp public rebuke from Prof. Patricia Brennan.",
            },
            "core_problem": "Nora wants Osei to dismiss Ferrara's page 22 immediately, while neutral peer review requires Konrad to answer Equation 12's real boundary flaw first.",
            "pressure_and_dilemma": "Defend Equation 12 defensively and lose Osei and Brennan on the spot, OR concede the boundary gap publicly on tape and bet everything on proving both bounds empirically by Wednesday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora's impatience sparks real friction with Brennan before Konrad's clean concession pulls the room back onto four-decimal proof."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire works downtown on federal ERISA/CMS 1332 filings while Cambridge runs the academic forum."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado watches Northstar's Tuesday CMS cure window from Boston."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano coordinates privately with Merrimack Valley CEO Gregory Novak in Springfield."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk enforces strict mutual falsifiability, locking Wednesday 1:30 PM as the midterm chalkboard test."},
            ],
            "who_knows_what": {
                "npc_samuel_osei": {
                    "knows": ["Konrad conceded Equation 12's boundary gap without excuses", "Ferrara accepted equal empirical scrutiny of page 22's symmetry assumption for Wednesday 1:30 PM", "Konrad takes zero pre-Oct-2028 royalties"],
                    "falsely_believes": ["Ferrara will submit clean untruncated empirical data next week"],
                    "hides": ["Quiet respect for Konrad owning an edge case in thirty seconds flat"],
                    "must_not_know": ["What Northstar Holdings is threatening behind closed doors to Merrimack Valley Health Network"],
                    "nested_tom": ["Osei knows Patricia Brennan will accept print lock only if every equation survives unsparing MIT scrutiny"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Konrad did not flinch on Equation 12", "Wednesday 1:30 PM puts page 22 under Osei's microscope", "CMS issued a 72-hour Appendix C deficiency notice this morning"],
                    "falsely_believes": ["Konrad and Nora cannot bound young-enrollee tail covariance below 3% using public Massachusetts data alone"],
                    "hides": ["A brief chill realizing Konrad fights cleanest when he concedes a real flaw openly"],
                    "must_not_know": ["That Baystate CEO Victor Castellano is already arranging a Lowell meeting with Merrimack Valley CEO Gregory Novak"],
                    "nested_tom": ["Ferrara believes Northstar's Tuesday federal ERISA counter-strike will freeze Massachusetts's Stabilization Pool before Wednesday's forum even starts"],
                },
            },
            "cause_and_effect": "Beat 225 discovery of Equation 12's boundary gap -> Because Konrad concedes the edge case honestly on tape instead of posturing -> Prof. Osei and Chair Kowalczyk lock a symmetric Wednesday 1:30 PM empirical duel putting both Equation 12 and Ferrara's page 22 under identical MIT scrutiny.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Sneers villainously and refuses to submit page 22 to Professor Osei's audit.",
                    "original_chosen_reaction": "Pays Konrad crisp, genuine intellectual respect for owning Equation 12 in thirty seconds and accepts Wednesday's head-to-head empirical test with cool MIT confidence.",
                    "new_light_reframe": "Keeps Ferrara formidable, intelligent, and psychologically dangerous rather than cartoonish.",
                    "voice_fingerprint_check": "Cool executive actuary precision ('Credit where credit is due', 'stake page twenty-two's symmetric adherence elasticity').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Unarmored scientific pride wholly divorced from Beat 1's old need to win rooms through clever control.",
                    "whole_life_pressure": "Four days to derive and verify the bounded Section 4.3 erratum cleanly while honoring October 2028.",
                    "sensory_perceptions": {"sight": "Prof. Osei's twin red paper tabs resting evenly on both manuscripts", "hearing": "Patricia Brennan's crisp rebuke to Nora followed by Ferrara's cool concession", "touch_and_kinesthetics": "Cool oak armrest beneath steady forearms", "smell": "Old book cloth and faint tea", "taste": "Clean water"},
                    "triggered_memories": ["Beat 29 owning his autumn 2024 pages 1-6 without softening a syllable"],
                    "emotions": {"surface_emotion": "austere unruffled steadiness", "hidden_underlying_emotion": "quiet exhilaration at competing strictly on verifiable truth"},
                    "needs": ["Draft the clean empirical covariance bound for Wednesday 1:30 PM with zero ego"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_samuel_osei",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty years of MIT biostatistical neutrality refusing to bend for either press politics or corporate retainers.",
                    "whole_life_pressure": "Two graduate thesis defenses at MIT scheduled Tuesday morning.",
                    "sensory_perceptions": {"sight": "Both men facing him cleanly across mahogany", "hearing": "Tape recorder reel clicking soft under the silence", "touch_and_kinesthetics": "Heavy steel fountain pen balanced cleanly between knuckles", "smell": "Cedar shelving and March mist", "taste": "Black coffee"},
                    "triggered_memories": ["1999 biostatistics peer-review dispute where an unverified tail bound invalidated a whole clinical guideline"],
                    "emotions": {"surface_emotion": "austere neutrality", "hidden_underlying_emotion": "genuine intellectual pleasure seeing an author own an edge case openly"},
                    "needs": ["Keep Wednesday's midterm session strictly empirical and free of ideology"],
                    "intentions": "Review both parties' zero-PII empirical covariance bounds on Wednesday at 1:30 PM.",
                    "internal_monologue": "Lindner owned Equation Twelve in thirty seconds flat, and Ferrara actually stepped onto the scale with page twenty-two. Wednesday afternoon is going to be proper mathematics.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "MIT actuarial pride convinced that real-world hospital solvency math ultimately vindicates adherence tiering.",
                    "whole_life_pressure": "Steven Alcott waiting across the river to finalize Tuesday's Amended CMS Supplement and federal ERISA motion.",
                    "sensory_perceptions": {"sight": "Konrad's intact Bern censure order lying face-up without shame", "hearing": "Kowalczyk locking Wednesday 1:30 PM onto tape", "touch_and_kinesthetics": "Leather briefcase latch smooth under his thumb", "smell": "Bookshop cedar and rain-damp wool", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 203 warning Claire that eight-percent hospital inflation does not care about academic purity"],
                    "emotions": {"surface_emotion": "polished MIT poise", "hidden_underlying_emotion": "sharp calculation over how fast Tuesday's federal ERISA motion will tilt the board"},
                    "needs": ["Win Tuesday's federal motion while preparing a five-state pooled dataset for Osei"],
                    "intentions": "Return across the river to finalize Tuesday's Amended CMS Supplement and ERISA strike with Steven Alcott.",
                    "internal_monologue": "He conceded Equation Twelve without blinking, which stripped my easiest moral shot. Fine. Tuesday we hit Massachusetts's Stabilization Pool in federal court, and Wednesday we test his variance bound live.",
                },
                {
                    "character_id": "npc_patricia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Fiduciary press caution watching for any partisan shortcut.",
                    "whole_life_pressure": "Endowment audit subcommittee briefing Monday morning.",
                    "sensory_perceptions": {"sight": "Nora's flushed composure settling back into her chair", "hearing": "Konrad waiving zero-royalty excuses cleanly", "touch_and_kinesthetics": "Silver spectacles resting cool in her hand", "smell": "Old paper and Earl Grey", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 222 casting her principled NO vote out of fiduciary caution"],
                    "emotions": {"surface_emotion": "icy procedural vigilance", "hidden_underlying_emotion": "grudging respect for Konrad not whining when Osei flagged Equation 12"},
                    "needs": ["Verify Wednesday's math stays utterly airtight before trusting print lock"],
                    "intentions": "Sit front row Wednesday at 1:30 PM and hold Osei to strict neutrality.",
                    "internal_monologue": "At least the author did not whine when Osei caught Equation Twelve. If that variance bound holds honestly on Wednesday, even I will have to look again.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause chafing under Brennan's rebuke before locking back into clean math.",
                    "whole_life_pressure": "Still stinging slightly from missing Equation 12's boundary condition earlier.",
                    "sensory_perceptions": {"sight": "Ferrara's composed smile across the table", "hearing": "Brennan snapping 'Sit back in your chair'", "touch_and_kinesthetics": "Heat rising briefly along her neck before cooling", "smell": "Bookshop paper", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 215 Miriam reminding her not to treat conservative editors like enemies"],
                    "emotions": {"surface_emotion": "checked stung impatience", "hidden_underlying_emotion": "fierce resolve to nail Equation 12's empirical bound to four decimals by Tuesday night"},
                    "needs": ["Work with Rachel and Konrad cleanly to derive the exact age-band covariance bound"],
                    "intentions": "Run Massachusetts's public 25-40 voluntary-pool covariance check tonight.",
                    "internal_monologue": "Stupid of me to interrupt Osei before Konrad even spoke. Fine, Patricia Brennan wants four decimals without attitude? Wednesday afternoon she gets four decimals.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quiet pride watching Konrad command a room without a single cue.",
                    "whole_life_pressure": "Stowe dissertation proof pages waiting back at the guesthouse.",
                    "sensory_perceptions": {"sight": "Ferrara's subtle flicker of genuine respect when Konrad owned Equation 12", "hearing": "Kowalczyk's satisfied baritone closing the session", "touch_and_kinesthetics": "Warm fingers folded calmly in her lap", "smell": "Cedar shelves and damp wool", "taste": "Clean air"},
                    "triggered_memories": ["Beat 1's library table where Konrad still tested social gravity behind a coffee cup"],
                    "emotions": {"surface_emotion": "serene observant poise", "hidden_underlying_emotion": "deep warmth for the unarmored man beside her"},
                    "needs": ["Walk back through Harvard Square with Konrad and let Saturday night breathe"],
                    "intentions": "Share a quiet evening with Konrad away from spreadsheets and dockets.",
                    "internal_monologue": "Thirty seconds of plain truth disarmed both Julian Ferrara and Patricia Brennan without one parlor trick. That is real mastery.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath steady behind Baystate's signed stabilization pool.",
                    "whole_life_pressure": "Reviewing Springfield ER staffing schedules while taking a tense private phone call from Merrimack Valley CEO Gregory Novak.",
                    "sensory_perceptions": {"sight": "Springfield hospital dusk", "hearing": "Novak's strained voice on his private line", "touch_and_kinesthetics": "Coffee cup on oak desk", "smell": "Hospital corridor air", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 219 receiving Northstar Holdings' 14-day Stop-Loss Credit Review Notice"],
                    "emotions": {"surface_emotion": "grim veteran steadiness", "hidden_underlying_emotion": "sharp urgency seeing Holdings run the exact same stop-loss threat on Novak"},
                    "needs": ["Arrange an off-site Monday morning meeting in Lowell between Novak, Delgado, Claire, and Rachel"],
                    "intentions": "Call Claire and Rachel first thing Sunday morning with Lowell's 10:15 AM library time.",
                    "internal_monologue": "Northstar Holdings just threatened Gregory Novak's twenty-eight-million-dollar corridor unless he signs a federal ERISA affidavit. He is scared, and he is listening.",
                    "offscreen_activity": "Speaks privately by phone with Merrimack Valley CEO Gregory Novak and arranges an off-site Monday morning meeting at Lowell Public Library.",
                },
            ],
        },
        "screenplay_beat": {"script": s226},
        "player_handoff": {
            "active_dilemma": "Konrad's unarmored concession on Equation 12 locked Wednesday's 1:30 PM MIT chalkboard duel pitting Chapter 4.3's empirical covariance bound head-to-head against Ferrara's page 22 symmetry assumption.",
            "prompt": "Step out of the Harvard Square annex with wholly trigger-free Miriam into Saturday night before Sunday morning brings Boston's hospital news.",
        },
    }))

    # =========================================================================
    # BEAT 227: Sat Mar 20, 2027 - 10:15 PM | Cambridge Guesthouse Room | "The Bounded Margin"
    # =========================================================================
    p227 = (
        "Advancing seven hours into quiet, rain-washed Saturday night at 10:15 PM inside our top-floor "
        "Cambridge guesthouse room after Nora and Rachel finish pulling the initial Massachusetts age-band "
        "variance tables downtown, I close my fountain pen over my draft Section Four-Point-Three covariance "
        "bound and set Beat Sixteen's creased white index card cleanly beside my intact October 2028 Bern "
        "censure slip under the shaded amber lamp. Telling wholly trigger-free Miriam quietly that letting "
        "Julian Ferrara find a real boundary gap in front of an MIT verifier without flinching felt cleaner "
        "than any room I ever steered in Zurich, I click the desk lamp dark and gather her smoothly into my "
        "arms when she sets her Stowe proof pages aside and crosses the braided rug."
    )
    s227 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Soft March rain brushes narrow brick dormer glass. Warm amber bedside light glows over Beat Sixteen's creased white card, Konrad's intact Bern slip, and Miriam's Stowe proof stack as Miriam crosses the rug into his reach. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse_room",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bedside_lamp_against_rain_washed_march_dormer",
                "atmosphere": "unhurried_consensual_adult_warmth_after_honest_open_forum_opening",
            },
            cause="Konrad and trigger-free Miriam close Saturday's notebooks cleanly for an unarmored night",
        ),
        "",
        "MIRIAM",
        "You really have no idea how different you looked inside that bookshop annex today from the man who brought secret Montpelier dark roast to a library table five months ago, do you? Ten minutes into a recorded MIT hearing, Julian Ferrara handed you a genuine flaw in Equation Twelve, and instead of defending your pride or angling for leverage, you owned it cleanly in thirty seconds flat.",
        "Patricia Brennan actually forgot to glare for five whole seconds. Now leave Equation Twelve, Harvard Square, and Wednesday's chalkboard neatly shut on that desk until sunrise. Come right here under the warm lamp and let me undo this dark wool collar myself. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "serene_observant_poise -> warm_unguarded_chosen_closeness",
                "physiological": "soft_even_breath_and_warm_pulse_against_konrad_in_amber_light",
            },
            cause="Miriam meets Konrad wholly free of triggers or armor beside the bedside lamp",
        ),
        "",
        "Her warm fingertips slide inside his shirt collar as she rises onto her toes, guiding his mouth slowly and deeply onto hers.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your lips linger warm across mine before you trace smoothly along the curve of my jaw and down the quiet hollow of my throat. Feel how cleanly my breath steadies beneath your fingertips when not one equation, courtroom, or press vote has a key to this door? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and draw me flush against your chest.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my fingers weave gently into the hair at your nape. Ease the soft knit cleanly off my shoulder and pull me down beside you onto the heavy wool quilt. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_unruffled_steadiness -> deeply_present_unarmored_warmth",
            },
            cause="Konrad drops every scholarly clock to meet Miriam in complete mutual adult presence",
        ),
        "",
        "Folded wool rests across the painted chair as warm amber light settles softly over skin and rain-streaked glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your mouth returns soft and deep to mine without hurrying one breath of the night. Five months from two secret coffees on a rainy ridge, and every single touch inside this room stays wholly chosen, wide awake, and unbought. Tomorrow morning we brew dark Sumatran coffee and meet whatever Sunday brings from Boston together. Tonight hold me close against you, kiss me slowly, and let Cambridge sleep until dawn.",
    ])
    beats.append((p227, {
        "turn_metadata": {
            "beat_id": 227,
            "scene_title": "The Bounded Margin",
            "location_id": "loc_cambridge_guesthouse_room",
            "in_world_timestamp": "2027-03-20T22:15:00Z",
            "in_world_day_label": "Saturday, Mar 20, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours",
            "calendar_check": "Advances monotonically +7h from Beat 226 (Sat Mar 20 3:15 PM) to Sat Mar 20 10:15 PM.",
            "why_cut_here": "Cuts cleanly at the warm sensual threshold to execute an HBO fade-to-black into Sunday morning's hospital bombshell.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad wholly present beside her without rehearsing Wednesday's MIT chalkboard in the dark",
                    "what_if_they_fail": "They let the 10-day twin sprint turn their shared sanctuary back into an extension of the courtroom",
                    "why_now": "Night of Day 1 after Konrad publicly conceded a real boundary gap without ego",
                },
                "value_charge_flip": "mental_armor: tense -> completely_released",
                "active_opposition_and_clock": "Nine days remaining until Monday March 29 twin clocks; Baystate and Merrimack Valley hospital pressure building off-screen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Preserving genuine unhurried human warmth and chosen presence in the middle of a ten-day two-front institutional sprint.",
            "pressure_and_dilemma": "Keep grinding Equation 12 past midnight out of defensive anxiety, OR trust honest craft enough to rest completely beside an equal partner.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora rests after pulling initial Massachusetts age-band variance files."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire prepares to take Victor Castellano's Sunday morning Lowell update."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado's DOI team monitors Northstar's Tuesday CMS cure clock."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano finalizes Monday's Lowell meeting with Gregory Novak off-screen."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk's Wednesday 1:30 PM midterm session stands locked."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Konrad conceded Equation 12's boundary condition honestly before Osei and Ferrara", "Her Stowe dissertation submission sits six days away on Friday March 26"],
                    "falsely_believes": ["Sunday will give them at least a quiet morning for Stowe proofs before Monday"],
                    "hides": ["Nothing; completely unarmored and equal beside Konrad"],
                    "must_not_know": ["That Merrimack Valley CEO Gregory Novak just received a Northstar Holdings stop-loss threat"],
                    "nested_tom": ["Miriam knows Konrad truly left Beat 1's old need to control rooms behind"],
                },
            },
            "cause_and_effect": "Beat 226 honest concession before Prof. Osei -> Because Konrad sets aside every scholarly clock cleanly beside Miriam -> Both step into Sunday's second-hospital escalation completely anchored and unarmored.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a melodramatic speech praising Konrad as a flawless hero.",
                    "original_chosen_reaction": "Pinpoints the exact contrast between Beat 1's secret Montpelier coffee and today's unarmored 30-second concession on Equation 12 before drawing him into warm, unhurried adult intimacy.",
                    "new_light_reframe": "Grounds erotic closeness directly in earned mutual equality and authentic freedom rather than melodrama.",
                    "voice_fingerprint_check": "Warm, dry, clear-eyed anthropologist intimacy ('Patricia Brennan actually forgot to glare for five whole seconds', 'wholly chosen, wide awake, and unbought').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deeply grounded mutual belonging completely free of performance or parlor control.",
                    "whole_life_pressure": "March rain ticking against the Cambridge dormer; Wednesday's chalkboard waiting three days out.",
                    "sensory_perceptions": {"sight": "Warm amber lamp glow softening across Miriam's face and Beat 16's creased card", "hearing": "Rain hushed against brick eaves and Miriam's low warm voice", "touch_and_kinesthetics": "Warm fingertips undoing his wool collar and soft skin beneath his palms", "smell": "Clean wool, cedar soap, and rain", "taste": "Warm lingering kiss"},
                    "triggered_memories": ["Beat 218 choosing unhurried presence after Judge Cho's courtroom ruling"],
                    "emotions": {"surface_emotion": "deeply present unarmored warmth", "hidden_underlying_emotion": "profound quiet gratitude for an equal partner"},
                    "needs": ["Hold Miriam close through the quiet March night"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; effortless adult desire rooted in total mutual candor.",
                    "whole_life_pressure": "Final Stowe dissertation bibliography check waiting Monday.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded eyes in golden bedside light", "hearing": "Quiet steady breathing matching hers against the rain", "touch_and_kinesthetics": "Warm palms steady along her waist, ribs, and spine", "smell": "Dark Sumatran trace and warm skin", "taste": "Slow warm kiss"},
                    "triggered_memories": ["Beat 1's rainy table transformed cleanly into chosen belonging"],
                    "emotions": {"surface_emotion": "warm unguarded chosen closeness", "hidden_underlying_emotion": "radiant certainty that neither of them guards an exit anymore"},
                    "needs": ["Stay close against Konrad through the quiet Cambridge night"],
                    "intentions": "Share unhurried warmth until Sunday sunrise.",
                    "internal_monologue": "Five months since Beat One, and every single hour we choose this room feels wider awake and freer than the last.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule locking onto Merrimack Valley's sudden opening.",
                    "whole_life_pressure": "Drafting Monday's State Street briefing memo in her smaller Boston apartment.",
                    "sensory_perceptions": {"sight": "Victor Castellano's late-evening text confirming Lowell Public Library at 10:15 AM Monday", "hearing": "Boston rain on apartment glass", "touch_and_kinesthetics": "Cold mug beside her laptop", "smell": "Paper and tea", "taste": "Mint tea"},
                    "triggered_memories": ["Beat 213 driving down the Pike to Springfield to meet Castellano face-to-face"],
                    "emotions": {"surface_emotion": "razor tactical focus", "hidden_underlying_emotion": "fierce hope that a second hospital breaking ranks shatters Northstar's cartel for good"},
                    "needs": ["Brief Rachel, Delgado, Miriam, and Konrad Sunday morning at 8:10 AM"],
                    "intentions": "Meet Rachel at Konrad's Cambridge parlor Sunday morning with Castellano on speaker.",
                    "internal_monologue": "Gregory Novak carries a twenty-eight-million-dollar Holdings corridor and just got hit with a federal hardship affidavit demand. Monday morning in Lowell is our chance to break the cartel.",
                    "offscreen_activity": "Confirms Monday 10:15 AM Lowell Public Library logistics with Victor Castellano and Martha Delgado.",
                },
            ],
        },
        "screenplay_beat": {"script": s227},
        "player_handoff": {
            "active_dilemma": "Konrad and trigger-free Miriam close Saturday night in warm, unhurried adult closeness before Sunday morning's hospital briefing arrives.",
            "prompt": "Execute a crisp HBO fade-to-black into Sunday morning at 8:10 AM inside the Cambridge guesthouse parlor as Claire, Rachel, and Victor Castellano bring Merrimack Valley's news.",
        },
    }))

    # =========================================================================
    # BEAT 228: Sun Mar 21, 2027 - 8:10 AM | Cambridge Guesthouse Parlor | "Merrimack's Silence"
    # =========================================================================
    p228 = (
        "Cutting cleanly across a nine-hour-and-fifty-five-minute overnight fade-to-black into crisp, "
        "rain-cleared Sunday morning at 8:10 AM, March twenty-first inside our sunlit Cambridge guesthouse "
        "parlor, I brew two steaming mugs of openly bought Briggs dark Sumatran coffee and set the plain "
        "paper store receipt face-up beside Beat Sixteen's creased white index card and my intact October "
        "2028 Bern censure slip as Miriam joins me in her thick cream wool cardigan. Stepping cleanly two "
        "paces back from the oak parlor table the instant Claire Hargrove and Dr. Rachel Solis arrive with "
        "Victor Castellano live on speaker from Springfield, I listen quietly as Northstar Holdings' move "
        "against Massachusetts's second wavering hospital CEO lands across the table."
    )
    s228 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Bright Sunday sun glints across wet red brick. Wearing her thick cream cardigan, Miriam sets dark Sumatran mugs beside Beat Sixteen's card as Claire and Rachel gather around Victor Castellano on speaker while Konrad steps two paces back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse_parlor",
            magnitude=25,
            changes={
                "lighting": "crisp_sunday_march_sunlight_across_wet_cambridge_brick",
                "atmosphere": "sharp_morning_briefing_on_merrimack_valley_stop_loss_squeeze",
            },
            cause="Crisp HBO fade-to-black cuts from Beat 227 straight into Sunday morning's second-hospital alert",
        ),
        "",
        "VICTOR CASTELLANO (OVER SPEAKER)",
        "Good morning, Cambridge, and drink that coffee hot because Northstar Holdings just ran my exact Springfield playbook on Merrimack Valley Health Network! Their CEO, Gregory Novak, fifty-six, oversees safety-net hospitals across Lawrence, Lowell, and Haverhill covering forty-two thousand working adults aged twenty-five to sixty-four.",
        "Yesterday afternoon Holdings warned Novak they will trigger an immediate stop-loss review on his TWENTY-EIGHT-MILLION-DOLLAR reinsurance corridor unless Merrimack Valley signs a sworn federal ERISA hardship affidavit by Thursday backing Northstar's adherence copay tiers in U.S. District Court! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_merrimack_hardship_demand",
            magnitude=75,
            changes={
                "ownership_possession": "northstar_holdings_delivered_to_npc_gregory_novak",
                "spatial_location": "merrimack_valley_executive_office_lowell",
                "functional_or_digital_state": "threatens_28m_stop_loss_corridor_unless_novak_signs_federal_erisa_hardship_affidavit_by_thursday",
            },
            cause="Northstar Holdings squeezes Merrimack Valley CEO Gregory Novak to lock up its remaining two Massachusetts hospital networks before March 29",
        ),
        "",
        "CLAIRE HARGROVE",
        "And here is why we are driving north to Lowell Municipal Public Library at ten-fifteen tomorrow morning, Miriam and Konrad: Gregory Novak did NOT sign yesterday! He called Victor off the record asking whether Martha Delgado's Chapter One-Seventy-Six-J Stabilization Pool is actually real ink or Beacon Hill vapor.",
        "One strict ground rule from Novak: zero reporters, zero television cameras, and Konrad stays cleanly two tables back on public library ground honoring his October 2028 Bern rail so Northstar's federal lawyers cannot whisper outside tampering! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "razor_tactical_focus -> taut_high_stakes_coalition_resolve",
            },
            cause="Claire locks Monday 10:15 AM Lowell meeting with strict public-ground and zero-press boundaries",
        ),
        "",
        "RACHEL SOLIS",
        "Wait until Gregory Novak sees what I pulled overnight off Massachusetts's wholly public, zero-PII Quarter Four hospital trauma tables for Lawrence and Lowell! Right after Northstar bumped non-responding shift workers from fifteen-dollar to sixty-five-dollar copays, Merrimack Valley's uncompensated adult hypertension and diabetes ER admissions jumped THIRTEEN-POINT-ONE PERCENT!",
        "Meanwhile, Nora and I finished our first pass on Konrad's Chapter Four Section Four-Point-Three covariance bound across Worcester and Lowell's twenty-five-to-forty voluntary adult pool: adverse-selection tail correlation lands at ZERO-POINT-EIGHT-FOUR PERCENT, less than a tenth of Ferrara's claimed eleven-percent cliff! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=25,
            changes={
                "knowledge_gained": "merrimack_q4_adult_er_jumped_13_1_percent_and_section_4_3_tail_correlation_bounded_at_0_84_percent",
            },
            cause="Rachel pairs Merrimack Valley's 13.1% ER surge with the empirical 0.84% bound for Chapter 4.3",
        ),
        "",
        "MIRIAM",
        "Zero-point-eight-four percent on Section Four-Point-Three, thirteen-point-one percent ER spikes inside Gregory Novak's own Lowell emergency rooms, and Tobias staying at absolute zero contact up in Burlington chambers! Finish your dark Sumatran warm, Konrad; tomorrow at ten-fifteen we meet a skeptical hospital chief who holds twenty-eight million dollars in his hands.",
    ])
    beats.append((p228, {
        "turn_metadata": {
            "beat_id": 228,
            "scene_title": "Merrimack's Silence",
            "location_id": "loc_cambridge_guesthouse_parlor",
            "in_world_timestamp": "2027-03-21T08:10:00Z",
            "in_world_day_label": "Sunday, Mar 21, 2027 - 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h 55m from Beat 227 (Sat Mar 20 10:15 PM) to Sun Mar 21 8:10 AM via crisp HBO fade-to-black.",
            "why_cut_here": "Cuts cleanly after locking both dual breakthroughs: Rachel's 0.84% empirical bound on Section 4.3 AND Monday 10:15 AM in Lowell with squeezed Merrimack Valley CEO Gregory Novak.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, and Victor Castellano want Merrimack Valley CEO Gregory Novak to refuse Northstar's federal ERISA hardship affidavit",
                    "what_if_they_fail": "Northstar locks its remaining two hospital networks onto sworn federal ERISA affidavits before March 29",
                    "why_now": "Northstar Holdings gave Novak until Thursday to sign or face a $28M stop-loss corridor review",
                },
                "value_charge_flip": "hospital_front: stalled_at_one_ally -> second_hospital_window_open",
                "active_opposition_and_clock": "Northstar Holdings' Thursday federal-affidavit ultimatum over Novak's $28M stop-loss corridor AND Tuesday's CMS 72-hour cure clock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Merrimack Valley CEO Gregory Novak is bleeding 13.1% Q4 adult ER admissions under Northstar's $65 copays yet faces $28M in immediate stop-loss retaliation if he breaks ranks.",
            "pressure_and_dilemma": "Meet Novak in Lowell without press or Beacon Hill theater and show him hard proof his own ER is bleeding, knowing he will demand concrete Chapter 176J stabilization guarantees before trusting anyone.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora's overnight covariance check with Rachel bounds Section 4.3's tail correlation at 0.84% ahead of Wednesday's MIT chalkboard."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire organizes Monday's zero-PII Lowell briefing strictly under Martha Delgado's DOI lead."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado prepares to join Monday's 10:15 AM Lowell meeting carrying Chapter 176J stabilization math."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "firing", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano reaches across hospital lines to help Novak see the exact $28M stop-loss squeeze Holdings used on Baystate."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk's Wednesday 1:30 PM midterm session awaits the formal 0.84% bounded erratum."},
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Gregory Novak carries a $28M Northstar Holdings stop-loss line and a Thursday hardship-affidavit ultimatum", "Merrimack Valley Q4 adult ER admissions jumped 13.1%", "Lowell Public Library meeting is set for Monday 10:15 AM"],
                    "falsely_believes": ["Governor's budget counsel can smoothly expand Delgado's Chapter 176J Stabilization Pool to Merrimack Valley without federal interference"],
                    "hides": ["Quiet tension wondering whether the third Boston hospital network will fold quietly"],
                    "must_not_know": ["That Steven Alcott and Julian Ferrara are preparing a Tuesday federal ERISA motion targeting the Chapter 176J Stabilization Pool itself"],
                    "nested_tom": ["Claire believes Novak will listen only to Victor Castellano's hard hospital numbers and Martha Delgado's written pool terms"],
                },
                "npc_rachel_solis": {
                    "knows": ["Merrimack Valley Q4 adult hypertension/diabetes ER admissions surged 13.1%", "Konrad's Section 4.3 young-adult tail covariance bounds cleanly at 0.84%"],
                    "falsely_believes": ["Tuesday's CMS 72-hour notice forces Northstar onto pure defense"],
                    "hides": ["Fatigue from two consecutive overnight variance runs"],
                    "must_not_know": ["That Ferrara is building a truncated five-state pooled covariance file to challenge Osei"],
                    "nested_tom": ["Rachel knows Gregory Novak will check every Lawrence and Lowell ZIP row before believing a word"],
                },
            },
            "cause_and_effect": "Beat 227 restful night + Castellano's off-screen Springfield call -> Because Holdings runs the exact stop-loss threat on Merrimack Valley CEO Gregory Novak -> Claire, Rachel, Delgado, and Castellano lock a Monday 10:15 AM Lowell library briefing backed by Merrimack's 13.1% ER surge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Boasts that Equation 12 is proved flawless and Merrimack Valley is already won.",
                    "original_chosen_reaction": "Reports the exact empirical figure (0.84% bounded tail correlation, NOT zero) alongside Merrimack's 13.1% zero-PII ER spike with brisk quantitative honesty.",
                    "new_light_reframe": "Honors scientific precision: an empirical bound of 0.84% is far more believable and rigorous than pretending tail correlation is identically zero.",
                    "voice_fingerprint_check": "Crisp biostatistical economist cadence ('zero-point-eight-four percent', 'wholly public, zero-PII Quarter Four hospital trauma tables').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Rested, wholly unarmored clarity paired with strict compliance discipline behind his intact October 2028 Bern rail.",
                    "whole_life_pressure": "Writing the formal signed Section 4.3 Bounded Covariance Erratum today before Monday's Lowell trip.",
                    "sensory_perceptions": {"sight": "Sunday sunlight over the face-up Briggs receipt, Beat 16's card, and Rachel's green variance sheet", "hearing": "Victor Castellano's gravelly Springfield baritone over speakerphone", "touch_and_kinesthetics": "Warm ceramic mug steady in his hand two paces back from Claire's papers", "smell": "Fresh coarse-ground dark Sumatran coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 212 hearing Prof. Gert expose Baystate's $34M corridor right at this same parlor table"],
                    "emotions": {"surface_emotion": "lucid morning alertness", "hidden_underlying_emotion": "quiet satisfaction seeing 0.84% hold honestly on public data"},
                    "needs": ["Draft his clean Section 4.3 bounded erratum today and stay strictly two tables back in Lowell tomorrow"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; radiant rested calm pivoting smoothly into Monday's Lowell test.",
                    "whole_life_pressure": "Packing her Stowe dissertation footnotes to finish Wednesday ahead of Friday's submission.",
                    "sensory_perceptions": {"sight": "Konrad stepping neatly two paces back without needing a reminder", "hearing": "Rachel reciting 0.84% and 13.1% cleanly", "touch_and_kinesthetics": "Warm cream cardigan cuffs resting on oak", "smell": "Briggs Sumatran coffee and spring air", "taste": "Rich black coffee"},
                    "triggered_memories": ["Beat 213 watching Castellano freeze over his own Springfield ZIP rows"],
                    "emotions": {"surface_emotion": "bright grounded readiness", "hidden_underlying_emotion": "warm lingering ease from last night beside Konrad"},
                    "needs": ["Join Monday's 10:15 AM Lowell meeting and help ground Gregory Novak in plain human reality"],
                    "intentions": "Review Merrimack Valley's Lawrence/Lowell shift-work profiles with Rachel before Monday.",
                    "internal_monologue": "Zero-point-eight-four percent on Equation Twelve and thirteen-point-one percent ER spikes in Lowell. Gregory Novak is about to look at his own hospital's math.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule pushing crisp disciplined execution under Delgado's exclusive DOI lead.",
                    "whole_life_pressure": "Monday morning four-city utility payroll check due at 8:00 AM before driving up to Lowell.",
                    "sensory_perceptions": {"sight": "Rachel's crisp Lawrence/Lowell trauma columns", "hearing": "Castellano laying out Novak's $28M pressure", "touch_and_kinesthetics": "Leather briefcase strap taut over her wrist", "smell": "Dark coffee and wet spring wool", "taste": "Hot black coffee"},
                    "triggered_memories": ["Beat 169 winning Gordon Bates by respecting his sovereignty instead of lecturing him"],
                    "emotions": {"surface_emotion": "taut coalition resolve", "hidden_underlying_emotion": "sharp anticipation at cracking Northstar's remaining hospital support"},
                    "needs": ["Keep Novak's Lowell meeting strictly off-press and centered on real hospital solvency"],
                    "intentions": "Coordinate with Martha Delgado and drive north to Lowell Municipal Public Library Monday morning.",
                    "internal_monologue": "Two out of three Massachusetts hospital networks breaking ranks before March twenty-ninth would rip the heart right out of Ferrara's federal ERISA emergency claim.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Empirical pride verifying both Merrimack's 13.1% ER jump and Konrad's 0.84% tail bound cleanly.",
                    "whole_life_pressure": "Calling her mother after leaving Cambridge to confirm Sunday lunch in Somerville.",
                    "sensory_perceptions": {"sight": "Clean zero-PII columns laid flat on parlor oak", "hearing": "Miriam catching both numbers instantly", "touch_and_kinesthetics": "Warm mug easing stiff typing fingers", "smell": "Dark roast coffee", "taste": "Clean roast"},
                    "triggered_memories": ["Beat 206 splitting Massachusetts ZIP tables by shift-work hours"],
                    "emotions": {"surface_emotion": "brisk satisfied precision", "hidden_underlying_emotion": "quiet pride that honest numbers keep winning rooms"},
                    "needs": ["Print clean bound Lawrence/Lowell trauma sheets for Gregory Novak Monday morning"],
                    "intentions": "Finalize Novak's zero-PII packet and hand Nora the 0.84% covariance appendix for Wednesday.",
                    "internal_monologue": "Zero-point-eight-four percent is not zero, which is why Professor Osei will trust it. Wait until Gregory Novak sees Lawrence and Lowell's Quarter Four ER counts.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-year regional hospital stewardship torn between $14.1M in uncompensated ER losses and $28M in Holdings stop-loss leverage.",
                    "whole_life_pressure": "Nine hundred nurses and aides across Lawrence, Lowell, and Haverhill waiting on spring staffing rosters.",
                    "sensory_perceptions": {"sight": "Northstar's unsigned federal ERISA hardship affidavit resting beside his Merrimack Valley balance sheet", "hearing": "Quiet Sunday hospital hallway outside his office", "touch_and_kinesthetics": "Heavy glass paperweight resting over the unsigned signature line", "smell": "Antiseptic soap and stale office coffee", "taste": "Dry coffee"},
                    "triggered_memories": ["2024 Lawrence emergency room diversion crisis when credit lines tightened"],
                    "emotions": {"surface_emotion": "grim defensive caution", "hidden_underlying_emotion": "deep anger at being cornered by both a reinsurer and Boston regulators"},
                    "needs": ["Find out Monday morning whether Massachusetts's Chapter 176J Stabilization Pool can actually shield his $28M line"],
                    "intentions": "Meet Castellano, Delgado, Claire, and Rachel off-site at Lowell Municipal Public Library at 10:15 AM Monday and grill them ruthlessly.",
                    "internal_monologue": "Victor Castellano took a brave stand in Suffolk court and got slapped with a fourteen-day stop-loss review the next morning. Tomorrow at ten-fifteen, Martha Delgado had better show me real state money, not speeches.",
                    "offscreen_activity": "Reviews Merrimack Valley's $28M stop-loss covenants and prepares sharp solvency questions for Monday's 10:15 AM Lowell library meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": s228},
        "player_handoff": {
            "active_dilemma": "Rachel bounded Konrad's Section 4.3 tail correlation at an honest 0.84% AND uncovered a 13.1% Q4 adult ER surge inside Merrimack Valley Health Network, setting up Monday 10:15 AM in Lowell with squeezed CEO Gregory Novak.",
            "prompt": "Travel north to Lowell Municipal Public Library Monday morning, staying strictly two tables back on public ground while Delgado, Castellano, Claire, Rachel, and Miriam face skeptical CEO Gregory Novak.",
        },
    }))

    return beats


def build_beats_229_to_232() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 229-232 (Monday Mar 22 -> Wednesday Mar 24)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 229: Mon Mar 22, 2027 - 10:15 AM | Lowell Municipal Public Library | "Twenty-Eight Million in Lowell"
    # =========================================================================
    p229 = (
        "Advancing twenty-six hours and five minutes north through gray spring drizzle to 10:15 AM Monday, "
        "March twenty-second inside the quiet municipal reading room of Lowell Public Library, I keep my "
        "winter coat buttoned and take an oak table cleanly two rows back beside my intact October 2028 "
        "Bern censure slip (nineteen honest months remaining, zero hospital negotiation or insurance "
        "consulting spoken). Watching Chief Examiner Martha Delgado, Baystate CEO Victor Castellano, "
        "Claire Hargrove, Dr. Rachel Solis, and wholly trigger-free Miriam sit across from Merrimack Valley "
        "Health Network CEO Gregory Novak, I stay silent behind my rail as Novak blasts Beacon Hill optimism "
        "and Rachel lays his own Lawrence and Lowell Quarter Four adult emergency-room surge across his ledger."
    )
    s229 = "\n".join([
        "INT. LOWELL MUNICIPAL PUBLIC LIBRARY - MORNING",
        "",
        "Gray March rain beads tall municipal glass. Merrimack Valley CEO Gregory Novak, fifty-six, sharp-eyed in a dark wool coat, slaps his unsigned hospital affidavit onto oak opposite Martha Delgado, Victor Castellano, Claire, Rachel, and Miriam while Konrad sits silent two rows back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_lowell_public_library",
            magnitude=25,
            changes={
                "lighting": "flat_monday_rainlight_over_lowell_municipal_oak",
                "atmosphere": "taut_off_press_hospital_solvency_confrontation",
                "access_security": "municipal_public_library_wholly_outside_alder_ridge_and_statehouse_press",
            },
            cause="Off-press Monday morning briefing brings Merrimack Valley CEO Gregory Novak face-to-face with Delgado, Castellano, Claire, and Rachel",
        )
        + " "
        + sc(
            layer="W",
            entity_type="person_or_agent",
            entity_id="npc_gregory_novak",
            magnitude=50,
            changes={
                "location": "lowell_public_library",
                "age": 56,
                "role": "merrimack_valley_health_network_ceo",
                "emotional": "grim_defensive_caution -> blistering_cornered_skepticism",
                "social_relational": "second_massachusetts_hospital_ceo_squeezed_by_28m_northstar_holdings_stop_loss_line",
            },
            cause="Gregory Novak arrives carrying $14.1M uncompensated ER losses and Northstar Holdings' Thursday federal-affidavit ultimatum",
        ),
        "",
        "GREGORY NOVAK",
        "Keep the doors shut and spare me the Springfield hero speech, Victor! You won a nice applause line from Judge Cho Tuesday and woke up facing a fourteen-day stop-loss review on thirty-four million! Merrimack Valley absorbed FOURTEEN-POINT-ONE MILLION in uncompensated adult ER care last year, and Holdings holds my twenty-eight-million-dollar corridor!",
        "Ms. Hargrove, you left private equity on principle and good for you, yet nine hundred Merrimack Valley nurses do not pay rent on Massachusetts press releases! Why on earth should I refuse Northstar's federal ERISA hardship affidavit by Thursday when I do not even know if Ms. Delgado's state stabilization pool survives next week?! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gregory_novak",
            magnitude=25,
            changes={
                "emotional": "blistering_cornered_skepticism -> sharp_confrontational_heat",
            },
            cause="Novak vents genuine executive anger at being asked to gamble 900 nursing payrolls on an untested state bridge",
        ),
        "",
        "VICTOR CASTELLANO",
        "Check your tone with Claire and listen to a fellow hospital chief, Greg! I did NOT walk into Judge Cho's room for applause; I walked in because Martha Delgado delivered Governor's budget counsel's counter-signed stabilization pool in ink, AND because Dr. Solis showed me my own Springfield ER was bleeding fourteen-point-six percent off Julian Ferrara's sixty-five-dollar shift-worker penalty!",
        "",
        "Rachel slides two clean zero-PII Lawrence and Lowell trauma spreadsheets straight onto Novak's balance sheet.",
        "",
        "RACHEL SOLIS",
        "Zero patient names, zero HIPAA lines, Mr. Novak: wholly public Quarter Four Massachusetts trauma totals for Lawrence, Lowell, and Haverhill adults aged twenty-five to sixty-four! The exact quarter Northstar bumped non-responding evening shift workers from fifteen-dollar to sixty-five-dollar copays, YOUR uncompensated adult hypertension and diabetes ER admissions jumped THIRTEEN-POINT-ONE PERCENT!",
        "Every single shift worker who skips a sixty-five-dollar refill at ten PM walks straight into your Lawrence emergency bay three weeks later while Northstar bills an eighteen-percent performance bonus! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gregory_novak",
            magnitude=50,
            changes={
                "knowledge_gained": "merrimack_valley_q4_adult_er_admissions_jumped_13_1_percent_under_northstar_65_dollar_copay_tier",
                "emotional": "sharp_confrontational_heat -> stark_chilled_recognition",
            },
            cause="Novak verifies Rachel's 13.1% Q4 adult ER jump directly against his own Lawrence and Lowell hospital ZIP codes",
        ),
        "",
        "Novak goes still over the Lawrence ZIP column, sliding his glasses slowly down his nose before lifting a cold warning straight at Martha Delgado.",
        "",
        "GREGORY NOVAK",
        "Thirteen-point-one percent across my own Lowell and Lawrence bays... Ferrara swore our winter spike was hospital flu admissions. Now hear the nasty piece my CFO learned at eight-thirty this morning, Martha, before anyone writes my name on a docket!",
        "Northstar Holdings' federal ERISA litigator, Steven Alcott, told my general counsel they are NOT retreating over your CMS notice tomorrow. Tomorrow morning Alcott files a federal motion in U.S. District Court arguing Massachusetts's Chapter One-Seventy-Six-J Stabilization Pool ITSELF violates federal ERISA preemption! If Washington freezes your pool before Monday, who catches my twenty-eight million?!",
        "",
        "MARTHA DELGADO",
        "Alcott is going straight after my Stabilization Pool in federal court tomorrow? Good; I would rather know at ten-thirty Monday than read it off PACER at noon Tuesday! Do NOT sign Northstar's hardship affidavit tonight, Greg; give me twenty-four hours to see Alcott's brief in daylight and meet us right back here tomorrow afternoon!",
    ])
    beats.append((p229, {
        "turn_metadata": {
            "beat_id": 229,
            "scene_title": "Twenty-Eight Million in Lowell",
            "location_id": "loc_lowell_public_library",
            "in_world_timestamp": "2027-03-22T10:15:00Z",
            "in_world_day_label": "Monday, Mar 22, 2027 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 5 minutes",
            "calendar_check": "Advances monotonically +26h 5m from Beat 228 (Sun Mar 21 8:10 AM) to Mon Mar 22 10:15 AM.",
            "why_cut_here": "Cuts right as Novak reveals Northstar's federal litigator Steven Alcott plans to attack Massachusetts's Chapter 176J Stabilization Pool itself in U.S. District Court tomorrow.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado, Castellano, Claire, and Rachel want Gregory Novak to hold off signing Northstar's federal ERISA hardship affidavit",
                    "what_if_they_fail": "Novak signs before Thursday, giving Northstar a two-hospital federal hardship shield ahead of Monday March 29",
                    "why_now": "Northstar Holdings gave Novak a Thursday deadline while Alcott prepares tomorrow's federal motion against the State Stabilization Pool",
                },
                "value_charge_flip": "stabilization_pool_certainty: + -> directly_targeted",
                "active_opposition_and_clock": "Steven Alcott's imminent Tuesday federal ERISA attack on Massachusetts's Stabilization Pool AND Novak's Thursday $28M stop-loss deadline.",
                "someone_behaves_badly": "Gregory Novak lashes out bluntly at Victor Castellano and Claire Hargrove over risking 900 Merrimack Valley nurses' payrolls for Boston headlines.",
            },
            "core_problem": "Rachel proves Northstar's $65 copays are bleeding Novak's own ER by 13.1%, yet Alcott's impending federal attack on Massachusetts's Stabilization Pool threatens the exact safety net Novak needs to break ranks.",
            "pressure_and_dilemma": "Novak cannot sign a federal affidavit praising a surcharge bleeding his own emergency rooms, yet cannot walk off a $28M stop-loss line if a federal court freezes Delgado's bridge.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora stays in Cambridge finalizing the 0.84% Section 4.3 erratum and heteroskedastic Wald test for Wednesday 1:30 PM."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire keeps strictly to zero-PII public trauma data under Delgado's lead."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado learns her Chapter 176J Stabilization Pool is Alcott's Tuesday federal target."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "firing", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano stands straight beside Delgado defending Baystate's break against Novak's sharpest pushback."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Wednesday's 1:30 PM NEUP midterm session stands 51 hours away."},
            ],
            "who_knows_what": {
                "npc_gregory_novak": {
                    "knows": ["Merrimack Valley Q4 adult hypertension/diabetes ER admissions jumped 13.1% after Northstar's $65 copay tier", "Steven Alcott plans to challenge Massachusetts's Chapter 176J Stabilization Pool in federal court tomorrow", "Konrad stayed strictly two rows back honoring Bern Oct 2028"],
                    "falsely_believes": ["Delgado's Stabilization Pool will fold immediately if a federal ERISA complaint challenges it"],
                    "hides": ["Genuine rage at Ferrara for blaming Merrimack's 13.1% Q4 ER surge on seasonal flu"],
                    "must_not_know": ["What exact CMS 1332 supplement Ferrara is filing alongside Alcott's motion tomorrow"],
                    "nested_tom": ["Novak believes Delgado needs his hospital badly enough to fight Beacon Hill for real written protection"],
                },
                "npc_martha_delgado": {
                    "knows": ["Alcott plans to attack her Chapter 176J Stabilization Pool under ERISA Section 514 tomorrow", "Novak agreed not to sign Northstar's affidavit tonight and will reconvene tomorrow afternoon"],
                    "falsely_believes": ["Governor's budget counsel will expand the Stabilization Pool to Merrimack Valley before Tuesday's federal filing lands"],
                    "hides": ["Cold knot in her stomach realizing Beacon Hill counsel will freeze any expansion the second federal ERISA papers hit"],
                    "must_not_know": ["That Alcott's Tuesday motion will also pair with an Amended CMS 1332 Supplement recycling page 22's symmetry assumption"],
                    "nested_tom": ["Delgado knows Novak will break with Northstar only if Massachusetts proves real solvency backbone tomorrow"],
                },
            },
            "cause_and_effect": "Beat 228 Lowell briefing setup -> Because Rachel proves Merrimack's 13.1% ER surge while Novak warns Delgado of Alcott's Tuesday federal ERISA attack on the Stabilization Pool -> Both sides brace for Tuesday's synchronized federal counter-strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gregory_novak",
                    "obvious_cliche_reaction": "Instantly joins the heroes in outraged solidarity after seeing one spreadsheet.",
                    "original_chosen_reaction": "Blasts Castellano and Claire for risking 900 nursing payrolls, verifies his own 13.1% ER surge with chilled pragmatism, and drops the brutal warning about Alcott attacking the Stabilization Pool tomorrow.",
                    "new_light_reframe": "Makes Novak a three-dimensional, fiercely responsible hospital CEO whose institutional terror is completely rational.",
                    "voice_fingerprint_check": "Blunt regional hospital CEO pragmatism ('nine hundred Merrimack Valley nurses do not pay rent on press releases', 'who catches my twenty-eight million').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional diagnosis held strictly silent two rows back behind his October 2028 Bern rail.",
                    "whole_life_pressure": "Watching the exact architecture of Ferrara and Alcott's synchronized federal counter-strike take shape.",
                    "sensory_perceptions": {"sight": "Novak's broad fingers stopping dead over Lawrence's 13.1% ER row", "hearing": "Rain tapping tall Lowell glass over Novak's sharp warning about Alcott", "touch_and_kinesthetics": "Buttoned wool coat over folded intact Bern censure slip", "smell": "Wet wool and library paper", "taste": "Faint black coffee"},
                    "triggered_memories": ["Beat 147 watching Amherst President Richard Halstead test real budget pain before trusting math"],
                    "emotions": {"surface_emotion": "austere watchful stillness", "hidden_underlying_emotion": "admiration for Novak's refusal to gamble his nurses blindly"},
                    "needs": ["Keep Bern's unpaid author rail spotless while preparing for Tuesday's federal pivot and Wednesday's MIT chalkboard"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-year safety-net stewardship fiercely protective of Merrimack Valley's nursing payroll and adult ER patients.",
                    "whole_life_pressure": "Board finance committee waiting on his Thursday solvency update.",
                    "sensory_perceptions": {"sight": "13.1% Q4 adult ER jump printed cleanly beside Lawrence and Lowell ZIP codes", "hearing": "Victor Castellano standing firm without flinching", "touch_and_kinesthetics": "Cold reading glasses sliding down his nose", "smell": "Rain-damp library air", "taste": "Dry bitter coffee"},
                    "triggered_memories": ["Julian Ferrara smoothly blaming Lawrence's winter trauma spike on seasonal flu"],
                    "emotions": {"surface_emotion": "stark chilled recognition", "hidden_underlying_emotion": "furious betrayal at being lied to about his own emergency bays while squeezed by a reinsurer"},
                    "needs": ["See whether Martha Delgado and Massachusetts can actually survive Alcott's Tuesday federal ERISA strike"],
                    "intentions": "Hold his pen off Northstar's affidavit for 24 hours and test Delgado's mettle tomorrow afternoon.",
                    "internal_monologue": "Thirteen-point-one percent on routine hypertension and diabetes, and Ferrara told us it was flu. Still, if Alcott freezes Delgado's state pool tomorrow, courage does not pay nine hundred nurses.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath bracing against a direct federal ERISA attack on her Stabilization Pool.",
                    "whole_life_pressure": "Assistant AG Catherine Walsh waiting back in Boston for her noon briefing.",
                    "sensory_perceptions": {"sight": "Novak's grim posture shifting the instant he sees Lawrence's numbers", "hearing": "Alcott's name paired with Chapter 176J Stabilization Pool", "touch_and_kinesthetics": "Spectacles cord pulled taut over her tweed lapel", "smell": "Old library oak", "taste": "Dry air"},
                    "triggered_memories": ["Beat 217 watching Ferrara serve federal papers ten minutes after Judge Cho ruled"],
                    "emotions": {"surface_emotion": "flinty veteran command", "hidden_underlying_emotion": "acute urgency to warn Assistant AG Catherine Walsh before Alcott files Tuesday morning"},
                    "needs": ["Alert Massachusetts AG federal counsel immediately and hold Novak steady until tomorrow afternoon"],
                    "intentions": "Drive straight back to Boston and prepare for Alcott's Tuesday federal ERISA motion.",
                    "internal_monologue": "Going after my Chapter One-Seventy-Six-J Stabilization Pool itself under ERISA Five-Fourteen. Clever bastards. Wait until Catherine Walsh and I pull Rutledge apart tonight.",
                },
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath standing rock-steady beside a wavering peer.",
                    "whole_life_pressure": "Baystate's March 31 stop-loss credit review nine days away.",
                    "sensory_perceptions": {"sight": "Novak staring straight through Ferrara's winter flu lie", "hearing": "Novak calling out his Suffolk testimony bluntly", "touch_and_kinesthetics": "Calloused hospital-administrator palm steady on oak", "smell": "Rain and black coffee", "taste": "Clean water"},
                    "triggered_memories": ["Beat 213 his own gut twisting over Springfield's 14.6% ER column"],
                    "emotions": {"surface_emotion": "steady fraternal grit", "hidden_underlying_emotion": "deep relief seeing Novak pause his signature for 24 hours"},
                    "needs": ["Back Delgado tomorrow so Merrimack Valley has a real bridge off Northstar's collar"],
                    "intentions": "Stay on standby to return to Lowell tomorrow afternoon with Baystate's reserve schedules.",
                    "internal_monologue": "He did not sign, and he saw the thirteen-point-one-percent flu lie with his own eyes. If Martha holds off Beacon Hill panic tomorrow, Greg Novak walks.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule disciplined under Delgado's lead.",
                    "whole_life_pressure": "Worcester and Lowell utility audit board staffing sign-offs waiting at State Street.",
                    "sensory_perceptions": {"sight": "Novak's hand pulling back from Northstar's unsigned affidavit", "hearing": "Steven Alcott's ERISA counter-strategy revealed early", "touch_and_kinesthetics": "Cool leather binder clasped beneath her wrist", "smell": "Wet pavement air", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 216 Rutledge v. PCMA cutting through Northstar's state-court ERISA motion"],
                    "emotions": {"surface_emotion": "sharp litigator alertness", "hidden_underlying_emotion": "quiet worry about Governor's budget counsel blinking tomorrow"},
                    "needs": ["Prepare State Street for tomorrow's synchronized CMS and federal ERISA storm"],
                    "intentions": "Return to State Street with Rachel and coordinate with Prof. Gert on CMS's Tuesday noon clock.",
                    "internal_monologue": "Alcott is attacking the Stabilization Pool itself to scare Beacon Hill into freezing Merrimack Valley before Thursday. Tomorrow at noon is going to hit hard.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Quantitative clarity hitting Novak straight where it counts: his own patients.",
                    "whole_life_pressure": "Cross-checking Nora's final heteroskedastic Wald test for Wednesday's MIT forum tonight.",
                    "sensory_perceptions": {"sight": "Novak's eyes locked onto Lawrence's 13.1% surge", "hearing": "Delgado taking instant command over Alcott's threat", "touch_and_kinesthetics": "Dry pen tucked neatly inside her blazer", "smell": "Fresh laser print", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 213 laying Springfield's 14.6% surge across Castellano's payroll binder"],
                    "emotions": {"surface_emotion": "crisp empirical focus", "hidden_underlying_emotion": "quiet anger at Ferrara selling the exact same flu lie to every hospital CEO in Massachusetts"},
                    "needs": ["Run the final four-decimal Wald test with Nora tonight and stand ready for CMS Tuesday"],
                    "intentions": "Return to Boston with Claire and prepare for Tuesday's CMS and ERISA filings.",
                    "internal_monologue": "Fourteen-point-six in Springfield, thirteen-point-one in Lawrence and Lowell, and Ferrara told both CEOs it was seasonal flu. Wait until Professor Osei sees that on Wednesday.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; calm ethnographic clarity reading Novak's genuine burden.",
                    "whole_life_pressure": "Four days left until Friday's final Stowe dissertation submission.",
                    "sensory_perceptions": {"sight": "Konrad's calm silhouette two rows back honoring every millimeter of October 2028", "hearing": "Novak's voice dropping cold when he reads 13.1%", "touch_and_kinesthetics": "Warm wool scarf folded neatly in her lap", "smell": "Rain and cedar paper", "taste": "Clean air"},
                    "triggered_memories": ["Beat 178 telling Senator Sorenson that plain truth beats hidden surcharges in real communities"],
                    "emotions": {"surface_emotion": "quiet steady empathy", "hidden_underlying_emotion": "respect for Novak's protective instinct toward his nurses"},
                    "needs": ["Return to Cambridge with Konrad and prepare for Tuesday's twin federal and academic deadlines"],
                    "intentions": "Support tomorrow's return to Lowell while keeping her Stowe proofs on track.",
                    "internal_monologue": "Gregory Novak is no coward; he is a man guarding nine hundred salaries while someone tries to weaponize his own emergency room. Tomorrow afternoon decides whether he breaks free.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause locked onto Wednesday's MIT chalkboard.",
                    "whole_life_pressure": "Delivering her Monday Six-University open-econometrics lecture at 11:00 AM.",
                    "sensory_perceptions": {"sight": "Heteroskedastic Wald test p-value < 0.0001 glowing on her seminar monitor", "hearing": "Chalk tapping cleanly against slate", "touch_and_kinesthetics": "Warm espresso mug beside her notebook", "smell": "Chalk dust and coffee", "taste": "Dark espresso"},
                    "triggered_memories": ["Beat 226 Patricia Brennan rebuking her impatience"],
                    "emotions": {"surface_emotion": "icy mathematical discipline", "hidden_underlying_emotion": "fierce anticipation of Wednesday 1:30 PM"},
                    "needs": ["Verify every line of the 0.84% Section 4.3 bound and Wald test before Wednesday"],
                    "intentions": "Finish Monday's lecture and double-check Konrad's bounded erratum tonight.",
                    "internal_monologue": "Zero attitude Wednesday, pure four-decimal proof. Let Julian Ferrara argue with p below zero-point-zero-zero-zero-one.",
                    "offscreen_activity": "Teaches her NDA-free Six-University open-econometrics lecture and finalizes the heteroskedastic Wald test of Ferrara's page 22.",
                },
            ],
        },
        "screenplay_beat": {"script": s229},
        "player_handoff": {
            "active_dilemma": "Rachel's 13.1% Q4 ER surge shook Merrimack Valley CEO Gregory Novak's trust in Ferrara, yet Novak revealed Steven Alcott will attack Massachusetts's Chapter 176J Stabilization Pool itself in U.S. District Court tomorrow.",
            "prompt": "Take your compliant hallway chair outside State Street's frosted glass Tuesday morning at 11:20 AM as Northstar's 72-hour CMS cure clock and Steven Alcott's federal ERISA strike hit simultaneously.",
        },
    }))

    # =========================================================================
    # BEAT 230: Tue Mar 23, 2027 - 11:20 AM | MA Open Audit Board Office | "The Amended Waiver"
    # =========================================================================
    p230 = (
        "Advancing twenty-five hours and five minutes to 11:20 AM Tuesday, March twenty-third inside the "
        "fluorescent-lit corridor outside Massachusetts's Open Civic Utility Audit Board suite on State Street, "
        "I keep my winter coat buttoned and take my familiar wooden hallway chair cleanly two feet outside the "
        "open frosted-glass doorway beside my self-paid T receipt and intact October 2028 Bern censure slip "
        "(zero Massachusetts insurance consulting spoken). Staying strictly silent behind the glass threshold "
        "as Chief Examiner Martha Delgado, Claire Hargrove, Dr. Rachel Solis, Dr. Nora Lindholm, and wholly "
        "trigger-free Miriam absorb Northstar's synchronized federal ERISA and Amended CMS Thirteen-Thirty-Two "
        "strike alongside Beacon Hill's sudden forty-eight-hour legal hold, I listen closely when Prof. Gert "
        "breaks live onto speaker from Montpelier's public archive with what Ferrara buried inside his new federal pages."
    )
    s230 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - LATE MORNING",
        "",
        "Sharp Tuesday clouds dim State Street windows. Konrad sits outside the open frosted doorway beside his Bern slip as Martha Delgado drops two freshly stamped federal court and CMS packets onto steel desks opposite Claire, Rachel, Nora, and Miriam while Prof. Gert rings live on speaker. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_amended_cms_and_pool_erisa_motion",
            magnitude=75,
            changes={
                "ownership_possession": "steven_alcott_and_npc_julian_ferrara_filed_in_us_district_court_and_cms",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "amended_cms_1332_supplement_plus_supplemental_erisa_motion_challenging_ch176j_stabilization_pool_triggering_48h_beacon_hill_expansion_hold",
            },
            cause="Ferrara and Alcott execute a dual federal counter-strike before CMS's Tuesday noon deadline",
        ),
        "",
        "MARTHA DELGADO",
        "Gregory Novak's CFO called it down to the hour! Thirty minutes before CMS's seventy-two-hour deficiency deadline closed, Julian Ferrara and federal ERISA litigator Steven Alcott hit us on BOTH flanks at once! First, they filed an Amended CMS Thirteen-Thirty-Two Actuarial Supplement gracefully conceding the 2024 salaried tech cohort as a 'preliminary baseline' and swapping in a multistate pooled model.",
        "Second, Alcott filed a Supplemental Federal ERISA Motion before U.S. District Judge Robert Takahashi claiming Massachusetts's Chapter One-Seventy-Six-J Interim State Reinsurance Stabilization Pool ITSELF violates ERISA Section Five-Fourteen by bribing hospitals to drop Northstar! Ten minutes ago Governor's budget counsel slapped a FORTY-EIGHT-HOUR LEGAL HOLD on expanding my stabilization pool to Merrimack Valley until Judge Takahashi hears Monday's docket! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martha_delgado",
            magnitude=50,
            changes={
                "emotional": "flinty_veteran_command -> fierce_cornered_statutory_focus",
                "knowledge_gained": "governors_budget_counsel_froze_merrimack_pool_expansion_for_48_hours_pending_takahashi_erisa_review",
            },
            cause="Beacon Hill's 48-hour expansion hold leaves Gregory Novak's $28M stop-loss line exposed just hours before Lowell reconvenes",
        ),
        "",
        "CLAIRE HARGROVE",
        "Wait a second, Martha! If Beacon Hill just put Merrimack Valley's stabilization expansion on a forty-eight-hour hold, Gregory Novak walks into Lowell Library at four-forty today knowing Massachusetts cannot hand him signed ink before Northstar's Thursday affidavit deadline! Baystate stays shielded under Thursday's signed sheet, yet Alcott just froze hospital number two cold! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "taut_high_stakes_coalition_resolve -> grim_urgent_recalculation",
            },
            cause="Claire sees Alcott's motion froze Merrimack's expansion bridge right before today's 4:40 PM Lowell session",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Hold onto your radiator on State Street before anyone hands Steven Alcott a trophy! Zero-dollar Honorary Senior Fellow speaking strictly off Montpelier's public Federal Register terminal, Tobias still on absolute zero contact under Judge Morales's First Circuit wall, and read Equation Four on page nine of Julian Ferrara's brand-new Amended CMS Thirteen-Thirty-Two Supplement!",
        "Yes, he quietly dropped the embarrassing 2024 salaried tech footnote. Yet his 'new multistate pooled actuarial model' STILL hard-codes the EXACT synthetic symmetric shift-worker adherence elasticity assumption, alpha subscript m invariant across daytime and night-shift schedules, straight off PAGE TWENTY-TWO of his Cambridge university-press rebuttal! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "knowledge_gained": "northstar_amended_cms_1332_supplement_hard_codes_ferrara_page_22_symmetric_shift_worker_elasticity",
            },
            cause="Prof. Gert links Northstar's Amended Federal CMS filing directly to page 22 of Ferrara's signed NEUP rebuttal",
        ),
        "",
        "NORA",
        "Stop everything, Arthur! Are you telling me Julian Ferrara just hard-coded page twenty-two of his signed NEUP treatise straight into a sworn federal CMS Thirteen-Thirty-Two filing?! That means tomorrow at one-thirty PM in Cambridge, when MIT Verifier Samuel Osei puts our heteroskedastic Wald test onto page twenty-two, we are not just winning a university press book! We are blowing the mathematical floor right out from under Northstar's federal Washington waiver!",
        "",
        "RACHEL SOLIS",
        "Both Monday March twenty-ninth fronts just fused onto ONE single equation! First, though, we have five hours until four-forty in Lowell before Gregory Novak panics over Beacon Hill's forty-eight-hour hold and signs Northstar's federal hardship affidavit!",
        "",
        "MIRIAM",
        "Then we do NOT hide Beacon Hill's hold from Gregory Novak at four-forty; you walk back into Lowell Library with Victor Castellano, lay the forty-eight-hour hold face-up beside Arthur's Equation Four catch, and let a proud hospital chief see who actually tells him the truth in daylight!",
    ])
    beats.append((p230, {
        "turn_metadata": {
            "beat_id": 230,
            "scene_title": "The Amended Waiver",
            "location_id": "loc_ma_audit_board",
            "in_world_timestamp": "2027-03-23T11:20:00Z",
            "in_world_day_label": "Tuesday, Mar 23, 2027 - 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "25 hours 5 minutes",
            "calendar_check": "Advances monotonically +25h 5m from Beat 229 (Mon Mar 22 10:15 AM) to Tue Mar 23 11:20 AM.",
            "why_cut_here": "Cuts cleanly at the exact structural convergence: Alcott's federal motion freezes Merrimack's pool expansion for 48 hours, while Prof. Gert discovers Northstar's Amended CMS Supplement hard-codes Ferrara's exact page-22 symmetry assumption, fusing Boston federal court and Cambridge peer review onto one equation.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado, Claire, Rachel, and Miriam must keep Gregory Novak from signing Northstar's federal affidavit despite Beacon Hill's 48-hour pool expansion hold",
                    "what_if_they_fail": "Novak folds at 4:40 PM in Lowell, handing Steven Alcott a sworn two-hospital ERISA hardship shield before Judge Takahashi",
                    "why_now": "Alcott and Ferrara just filed their synchronized federal ERISA + Amended CMS strike before Tuesday noon",
                },
                "value_charge_flip": "hospital_leverage: + -> sharply_compressed",
                "active_opposition_and_clock": "Steven Alcott's federal ERISA motion before Judge Robert Takahashi, Beacon Hill's 48-hour pool hold, and Lowell's 4:40 PM return session.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Steven Alcott's federal ERISA strike just froze Merrimack Valley's stabilization pool expansion for 48 hours right before Gregory Novak's 4:40 PM return meeting, yet Ferrara simultaneously fused his federal CMS filing to his Cambridge page-22 symmetry equation.",
            "pressure_and_dilemma": "Gloss over Beacon Hill's 48-hour hold to keep Novak onside and risk destroying trust permanently, OR put the hold face-up on oak in Lowell knowing Novak may walk straight back into Northstar's arms.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora realizes refuting page 22 before MIT verifier Osei tomorrow simultaneously undercuts Northstar's Amended CMS filing."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire confronts the political sting of Beacon Hill's 48-hour expansion hold."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado refuses to retreat even as Alcott challenges her Chapter 176J Stabilization Pool itself before Judge Takahashi."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Baystate's already-signed stabilization pool holds while Castellano prepares to join Lowell at 4:40 PM."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "NEUP's Wednesday 1:30 PM Open Forum now carries direct federal mathematical significance because Ferrara hard-coded page 22 into CMS."},
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Alcott filed a supplemental federal ERISA motion before Judge Robert Takahashi attacking Chapter 176J's Stabilization Pool", "Governor's budget counsel imposed a 48-hour expansion hold affecting Merrimack Valley", "Ferrara's Amended CMS Supplement embeds page 22's symmetric shift-worker elasticity assumption"],
                    "falsely_believes": ["All three Massachusetts hospital networks except Baystate are still undecided rather than the third already negotiating a $9M Holdings rebate"],
                    "hides": ["Sharp frustration with Governor's budget counsel for blinking before Judge Takahashi even held a hearing"],
                    "must_not_know": ["That Commonwealth Metro Health is quietly finalizing a $9M stop-loss guarantee with Northstar Holdings"],
                    "nested_tom": ["Delgado knows Novak will respect blunt honesty about the 48-hour hold far more than Beacon Hill spin"],
                },
                "npc_nora": {
                    "knows": ["Ferrara hard-coded page 22's symmetric shift-worker elasticity straight into Equation 4 of Northstar's Amended CMS Supplement", "Her heteroskedastic Wald test for tomorrow 1:30 PM now hits both NEUP and CMS at once"],
                    "falsely_believes": ["Ferrara will have no additional dataset left once Osei sees the Wald test tomorrow"],
                    "hides": ["Electric adrenaline at watching academic peer review and federal healthcare solvency converge onto one equation"],
                    "must_not_know": ["That Ferrara is already assembling a truncated five-state pooled covariance file to counter the Wald test"],
                    "nested_tom": ["Nora knows Patricia Brennan and Samuel Osei will listen doubly hard once they see pure empirical proof without hype"],
                },
            },
            "cause_and_effect": "Beat 229 Lowell warning -> Because Ferrara and Alcott file an Amended CMS Supplement and attack Chapter 176J's Stabilization Pool before Judge Takahashi -> Beacon Hill imposes a 48-hour expansion hold on Merrimack Valley while Prof. Gert exposes that both Monday March 29 fronts now rest on Ferrara's single page-22 equation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha_delgado",
                    "obvious_cliche_reaction": "Blames the Governor angrily and declares Massachusetts defeated.",
                    "original_chosen_reaction": "Absorbs Alcott's federal strike and Beacon Hill's 48-hour hold with crisp veteran realism, pivoting straight into exposing the Equation 4 / page-22 fusion and facing Novak honestly in Lowell.",
                    "new_light_reframe": "Shows why seasoned state regulators outlast corporate blitzes without melodrama.",
                    "voice_fingerprint_check": "Crisp Boston regulator grit ('Gregory Novak's CFO called it down to the hour', 'swapping in a multistate pooled model').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear architectural sight recognizing the exact moment two seemingly separate fronts fuse onto one mathematical hinge, kept wholly inside his unpaid October 2028 rail.",
                    "whole_life_pressure": "Five hours until Lowell's 4:40 PM crucible and twenty-six hours until MIT Verifier Osei's Wednesday chalkboard.",
                    "sensory_perceptions": {"sight": "Alcott's red-stamped U.S. District Court header gleaming past the frosted glass", "hearing": "Prof. Gert's dry Montpelier triumphant cadence naming Equation Four and page twenty-two", "touch_and_kinesthetics": "Buttoned wool coat over folded Bern censure slip on the hallway chair", "smell": "State Street office toner and damp coat wool", "taste": "Clean water"},
                    "triggered_memories": ["Beat 154 seeing European court records and Massachusetts revenue tables lock onto one arithmetic hinge"],
                    "emotions": {"surface_emotion": "austere focused stillness", "hidden_underlying_emotion": "deep intellectual charge seeing pure verifiable math bridge both March 29 arenas"},
                    "needs": ["Accompany the team to Lowell strictly two tables back and finalize his signed Section 4.3 bounded erratum tonight"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath hardening under direct federal fire.",
                    "whole_life_pressure": "Assistant AG Catherine Walsh calling in twenty minutes to map the Rutledge defense of Chapter 176J's Stabilization Pool.",
                    "sensory_perceptions": {"sight": "Beacon Hill's 48-hour hold email beside Alcott's motion", "hearing": "Prof. Gert proving Northstar recycled page 22 inside CMS", "touch_and_kinesthetics": "Steel desk cold under both palms", "smell": "Strong dark coffee", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 202 pledging twenty-four years of statutory solvency pride on Section 6(b)"],
                    "emotions": {"surface_emotion": "fierce cornered statutory focus", "hidden_underlying_emotion": "determined refusal to let Alcott bluff Beacon Hill off a lawful safety-net pool"},
                    "needs": ["Win Gregory Novak's trust honestly at 4:40 PM despite the 48-hour hold and build an appeal-proof Rutledge brief for Judge Takahashi"],
                    "intentions": "Brief Assistant AG Catherine Walsh on Alcott's motion, then drive back to Lowell at 4:40 PM.",
                    "internal_monologue": "Alcott thinks a forty-eight-hour Beacon Hill hold breaks Gregory Novak before Thursday. He forgot we still hold Baystate's fourteen-point-six-percent ER ledger and now Equation Four ties straight to Cambridge.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule driving disciplined coordination across federal and state fronts.",
                    "whole_life_pressure": "Four-city Open Utility Board spring compliance digest due Friday.",
                    "sensory_perceptions": {"sight": "Four thriving city utility charts glowing calmly beside federal health motions", "hearing": "Miriam insisting on laying the 48-hour hold face-up before Novak", "touch_and_kinesthetics": "Pen rolling brisk between fingers", "smell": "Office paper and rain", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 161 watching Beacon Hill freeze three utility cities until Washington's vote cleared"],
                    "emotions": {"surface_emotion": "grim urgent recalculation", "hidden_underlying_emotion": "steely veteran resolve knowing freezes can be broken cleanly on law"},
                    "needs": ["Help Delgado defend the Stabilization Pool under Rutledge while keeping Lowell wholly honest"],
                    "intentions": "Ride north to Lowell at 4:40 PM with Delgado, Rachel, Miriam, and Konrad two tables back.",
                    "internal_monologue": "Forty-eight-hour holds look terrifying on Tuesday morning, yet we broke a three-city freeze in February by refusing to blink. Let us tell Gregory Novak the unvarnished truth at four-forty.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause surging with pure quantitative focus.",
                    "whole_life_pressure": "Finalizing her heteroskedastic Wald test slides for Wednesday 1:30 PM at NEUP.",
                    "sensory_perceptions": {"sight": "Prof. Gert's transmitted PDF of Equation 4 matching page 22 symbol for symbol", "hearing": "Rachel echoing the fusion of both Monday fronts", "touch_and_kinesthetics": "Rapid typing on her laptop keyboard", "smell": "Paper coffee", "taste": "Cold espresso"},
                    "triggered_memories": ["Beat 194 spotting alpha subscript m for the first time across from Briggs Coffee Roasters"],
                    "emotions": {"surface_emotion": "electric laser precision", "hidden_underlying_emotion": "fierce satisfaction that four-decimal economics just became the hinge of federal health policy"},
                    "needs": ["Lock down the heteroskedastic Wald test and 0.84% Section 4.3 bound cleanly for tomorrow at 1:30 PM"],
                    "intentions": "Stay in Cambridge finishing the final MIT verification packet while Claire and Delgado return to Lowell.",
                    "internal_monologue": "Ferrara hard-coded alpha subscript m right into an Amended Federal CMS filing. Tomorrow afternoon in Cambridge, Samuel Osei sees both proofs side by side.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp statistical clarity balancing Lowell's human urgency with tomorrow's academic duel.",
                    "whole_life_pressure": "Packing clean printed packets for both Lowell today and NEUP tomorrow.",
                    "sensory_perceptions": {"sight": "Two twin piles of zero-PII binders on her metal desk", "hearing": "Delgado's brisk phone call dialing Assistant AG Walsh", "touch_and_kinesthetics": "Warm knuckles flexing over the mouse", "smell": "Fresh laser toner", "taste": "Black tea"},
                    "triggered_memories": ["Beat 185 building the 87% Antwerp postal re-identification proof overnight"],
                    "emotions": {"surface_emotion": "focused calm speed", "hidden_underlying_emotion": "deep protective urgency for Merrimack Valley's shift-worker families"},
                    "needs": ["Bring Novak the clean Equation 4 link beside his 13.1% Lowell ER ledger at 4:40 PM"],
                    "intentions": "Print Equation 4 beside Merrimack's trauma table and ride to Lowell.",
                    "internal_monologue": "One equation runs through Boston, Washington, and Cambridge. Let us make sure Gregory Novak sees it before he picks up Northstar's pen.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; fearless candor insisting on total transparency with Novak.",
                    "whole_life_pressure": "Three days left until Friday's final Stowe dissertation submission.",
                    "sensory_perceptions": {"sight": "Konrad seated calm and clear behind the open frosted door", "hearing": "Arthur's cheerful Montpelier voice breaking through the tension", "touch_and_kinesthetics": "Steady posture leaning against the doorway frame", "smell": "Office ink and spring damp", "taste": "Clean air"},
                    "triggered_memories": ["Beat 46 insisting on total unredacted honesty when hiding a single line destroys trust"],
                    "emotions": {"surface_emotion": "clear unyielding candor", "hidden_underlying_emotion": "quiet confidence that Novak will recognize honesty when he sees it"},
                    "needs": ["Put the 48-hour hold face-up in front of Novak at 4:40 PM rather than spinning it"],
                    "intentions": "Ride to Lowell at 4:40 PM alongside Claire, Rachel, Delgado, and Konrad.",
                    "internal_monologue": "If we try to gloss over Beacon Hill's forty-eight-hour hold, Gregory Novak walks out the door and signs Alcott's affidavit tonight. Lay it face-up.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic intensity synchronizing federal ERISA motion work with NEUP's Wednesday chalkboard.",
                    "whole_life_pressure": "Coordinating with federal litigator Steven Alcott while Northstar Holdings finalizes a $9M guarantee with Boston's third hospital network.",
                    "sensory_perceptions": {"sight": "Beacon Hill press bulletin reporting the 48-hour expansion hold on Merrimack Valley", "hearing": "Steven Alcott reviewing Judge Takahashi's Monday 9:30 AM briefing schedule", "touch_and_kinesthetics": "Silver fountain pen capped neat beside his five-state variance printout", "smell": "Dark Back Bay espresso", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 226 noting Konrad's clean 30-second concession on Equation 12"],
                    "emotions": {"surface_emotion": "cool tactical command", "hidden_underlying_emotion": "sharp focus ensuring his five-state pooled sample holds up if Osei presses page 22 tomorrow"},
                    "needs": ["Keep Merrimack Valley and Commonwealth Metro locked in before Judge Takahashi convenes Monday"],
                    "intentions": "Prepare his Wednesday 1:30 PM NEUP defense and monitor Lowell closely.",
                    "internal_monologue": "Beacon Hill froze Merrimack's expansion in forty minutes flat. Let us see how brave Gregory Novak feels at four-thirty without a signed state check.",
                    "offscreen_activity": "Coordinates with federal ERISA counsel Steven Alcott and prepares Northstar's pooled five-state sample for Wednesday's NEUP midterm forum.",
                },
            ],
        },
        "screenplay_beat": {"script": s230},
        "player_handoff": {
            "active_dilemma": "Steven Alcott's federal ERISA strike froze Beacon Hill's Merrimack Valley stabilization expansion for 48 hours right before Gregory Novak's 4:40 PM Lowell session, while Prof. Gert caught Ferrara hard-coding page 22 straight into Northstar's Amended CMS Supplement.",
            "prompt": "Return to Lowell Municipal Public Library at 4:40 PM, laying Beacon Hill's 48-hour hold face-up before Gregory Novak as he decides whether to sign Northstar's federal hardship affidavit or break ranks.",
        },
    }))

    # =========================================================================
    # BEAT 231: Tue Mar 23, 2027 - 4:40 PM | Lowell Municipal Public Library | "The Hardship Affidavit"
    # =========================================================================
    p231 = (
        "Advancing five hours and twenty minutes back north to 4:40 PM Tuesday inside Lowell Municipal Public "
        "Library as dusk rain gathers over the mill canals, I keep my winter coat on and sit cleanly two "
        "tables back beside my intact October 2028 Bern censure slip while Chief Examiner Martha Delgado, "
        "Victor Castellano, Claire Hargrove, Dr. Rachel Solis, and wholly trigger-free Miriam lay Beacon Hill's "
        "forty-eight-hour expansion hold honestly face-up before CEO Gregory Novak right beside Northstar's "
        "unsigned federal ERISA hardship affidavit. Staying completely silent until Novak looks straight back "
        "at me two tables away asking what an unaffiliated scholar sees in his impossible ledger, I speak one "
        "plain unpaid sentence honoring my Bern rail: observing that signing a sworn federal hardship affidavit "
        "praising Northstar's sixty-five-dollar shift-worker surcharge while his own Lawrence and Lowell "
        "emergency rooms absorbed a thirteen-point-one-percent admission surge does not rescue his hospital's "
        "solvency, it puts his own signature beneath the very penalty bleeding his beds dry."
    )
    s231 = "\n".join([
        "INT. LOWELL MUNICIPAL PUBLIC LIBRARY - LATE AFTERNOON",
        "",
        "Dusk rain streaks tall arched windows overlooking wet mill brick. Gregory Novak holds his uncapped pen half an inch above Northstar's federal ERISA hardship affidavit beside Beacon Hill's printed forty-eight-hour hold while Konrad sits cleanly two tables back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_lowell_public_library",
            magnitude=25,
            changes={
                "lighting": "late_tuesday_dusk_rain_under_warm_library_pendants",
                "atmosphere": "irreversible_second_hospital_crucible_over_28m_stop_loss_line",
            },
            cause="Novak confronts the stark choice between Northstar's federal affidavit and breaking ranks without immediate signed pool ink",
        ),
        "",
        "GREGORY NOVAK",
        "At least you had the decency to lay Beacon Hill's forty-eight-hour hold straight onto oak instead of feeding me political fairy tales, Martha. Still, look at what sits in front of my pen! Northstar Holdings' credit officer just called my CFO twenty minutes ago: either I sign this federal ERISA hardship affidavit by Thursday noon swearing Massachusetts's freeze hurts my hospital, or Holdings pulls my twenty-eight-million-dollar stop-loss review forward!",
        "Baystate already has your signed state stabilization sheet in Victor's safe. Right this second, I have ZERO signed ink from the Governor's budget office! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gregory_novak",
            magnitude=25,
            changes={
                "emotional": "stark_chilled_recognition -> taut_agonized_executive_reckoning",
            },
            cause="Beacon Hill's 48-hour hold strips away Novak's immediate safety net while Holdings' credit review looms",
        ),
        "",
        "MARTHA DELGADO",
        "Hear my exact statutory pledge on the table, Greg, with zero sugarcoating: Assistant AG Catherine Walsh and I are rewriting our stabilization access language right now so Massachusetts opens its Chapter One-Seventy-Six-J Reinsurance Pool to EVERY safety-net hospital on neutral uncompensated-ER metrics, killing Steven Alcott's coercion argument dead before Judge Robert Takahashi on Monday! Wait until Thursday afternoon, and we put Merrimack Valley onto that exact neutral bridge!",
        "",
        "VICTOR CASTELLANO",
        "And Baystate is opening our audited Springfield actuarial reserve schedules directly to your CFO tonight, Greg, so your trustees see every real dollar behind Martha's math. Remember how close I came to signing Julian Ferrara's six-million-dollar hush rebate in Worcester last week?",
        "",
        "Novak freezes above the signature line, turning his weathered gaze two tables back as Konrad delivers his single unpaid scholarly sentence cleanly from behind his Bern rail. Slowly, Novak snaps the black cap back onto his fountain pen and pushes Northstar's federal affidavit squarely aside.",
        "",
        "GREGORY NOVAK",
        "Damn it... that quiet European scholar behind the rail just put words on what kept me staring at my office ceiling since noon! If I put my name under a sworn federal hardship affidavit calling sixty-five-dollar shift-worker copays 'stabilizing' while Lawrence and Lowell ER beds jumped thirteen-point-one percent, I am signing my own nurses up to bleed for Northstar's eighteen-percent bonus!",
        "Here is my ironclad word on this table, Martha, Claire, and Victor: I am NOT signing Northstar's federal affidavit! I am swearing out Merrimack Valley's unredacted zero-PII thirteen-point-one-percent Quarter Four ER ledger straight onto Judge Robert Takahashi's Monday morning federal docket right beside Baystate! One hard condition, Martha: if Judge Takahashi enjoins your Chapter One-Seventy-Six-J Stabilization Pool Monday leaving my twenty-eight-million-dollar corridor naked, my fiduciary oath to nine hundred nurses ties my hands completely! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_second_hospital_stabilization_oath",
            trigger_id="trg_second_hospital_stabilization_oath",
            targets=["npc_gregory_novak"],
            magnitude=75,
            changes={
                "name": "The Merrimack Valley Stabilization Oath",
                "activation_status": "active",
                "condition": "Whenever Northstar Holdings invokes its confidential $28M stop-loss credit review or threatens Merrimack Valley's hospital credit line unless CEO Gregory Novak signs a federal ERISA hardship affidavit backing Northstar's adherence-tier copay surcharges, Novak's twenty-year regional hospital stewardship compels him to file Merrimack Valley's unredacted zero-PII 13.1% Q4 adult ER-admission surge onto U.S. District Court's open docket beside Baystate and break Northstar's remaining Massachusetts hospital cartel.",
                "exceptions": [
                    "Suspended if U.S. District Judge Robert Takahashi enjoins Massachusetts's Chapter 176J Interim State Reinsurance Stabilization Pool on Monday March 29 leaving Merrimack Valley's $28M stop-loss corridor unshielded",
                    "Strictly barred from exposing individual patient HIPAA medical records or retaining or paying Konrad Lindner prior to October 2028",
                ],
                "hard_invariants": [
                    "Gregory Novak acts strictly to protect Merrimack Valley's adult patients aged 25-64 and nine hundred nursing payrolls under Massachusetts public hospital solvency law",
                    "Cannot be dissolved until Merrimack Valley's $28M stop-loss corridor is lawfully shielded outside Northstar Holdings coercion and Northstar's Massachusetts hospital cartel collapses",
                ],
                "intensity_driver": "28m_holdings_stop_loss_review_and_13_1_percent_lawrence_lowell_er_surge",
                "cooldown_or_timer_hours": 144.0,
            },
            cause="Gregory Novak caps his pen, refuses Northstar's federal ERISA hardship affidavit, and pledges Merrimack Valley's 13.1% Q4 ER ledger onto Monday's federal docket",
        ),
        "",
        "CLAIRE HARGROVE",
        "Two of Northstar's three Massachusetts hospital networks now stand on sworn federal record against a sixty-five-dollar shift-worker penalty! Thank you, Greg; Massachusetts is NOT leaving Merrimack Valley naked on Monday!",
    ])
    beats.append((p231, {
        "turn_metadata": {
            "beat_id": 231,
            "scene_title": "The Hardship Affidavit",
            "location_id": "loc_lowell_public_library",
            "in_world_timestamp": "2027-03-23T16:40:00Z",
            "in_world_day_label": "Tuesday, Mar 23, 2027 - 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h 20m from Beat 230 (Tue Mar 23 11:20 AM) to Tue Mar 23 4:40 PM.",
            "why_cut_here": "Cuts on the triumphant yet steeply costed moment Gregory Novak caps his pen, rejects Northstar's federal ERISA affidavit, and locks New Season 4 Act III Trigger #1 (`trg_second_hospital_stabilization_oath`) with a real federal-injunction exception.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado, Castellano, Claire, and Miriam want Gregory Novak to reject Northstar's federal ERISA affidavit despite Beacon Hill's 48-hour hold",
                    "what_if_they_fail": "Novak signs, giving Steven Alcott two sworn hospital hardship affidavits for Judge Takahashi",
                    "why_now": "Holdings' credit officer just called Novak's CFO threatening to accelerate his $28M stop-loss review",
                },
                "value_charge_flip": "merrimack_valley_alignment: wavering -> sworn_docket_ally_at_high_risk",
                "active_opposition_and_clock": "Northstar Holdings' $28M stop-loss review clock AND Monday March 29 Judge Takahashi hearing deciding whether Chapter 176J's Stabilization Pool survives.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Novak faces real fiduciary peril without signed Beacon Hill ink yet, while signing Northstar's affidavit means endorsing the exact surcharge bleeding his own emergency rooms by 13.1%.",
            "pressure_and_dilemma": "Sign Northstar's affidavit to quiet Holdings while bleeding Lawrence and Lowell ER beds, OR break ranks beside Baystate on Delgado's pledge to rewrite neutral-access stabilization terms before Monday.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora stays in Cambridge locking down tomorrow's 1:30 PM MIT midterm presentation."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire keeps strictly to zero-PII public trauma evidence under Delgado's lead."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado commits to a neutral-access Chapter 176J stabilization rule stripping Alcott's coercion argument."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "firing", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano opens Baystate's audited actuarial reserve sheets to Merrimack Valley's CFO."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Tomorrow 1:30 PM midterm chalkboard duel looms 21 hours away."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Newly planted on Gregory Novak with explicit federal-injunction exception if Judge Takahashi enjoins Chapter 176J's Stabilization Pool."},
            ],
            "who_knows_what": {
                "npc_gregory_novak": {
                    "knows": ["Beacon Hill imposed a 48-hour hold on Merrimack's pool expansion pending neutral-access language", "Baystate is sharing its audited reserve sheets with his CFO tonight", "He just committed Merrimack's 13.1% ER ledger to Judge Takahashi's Monday docket"],
                    "falsely_believes": ["Northstar Holdings will wait until next week rather than accelerating his $28M credit review straight to Monday 6:00 PM"],
                    "hides": ["Cold adrenaline realizing he just bet nine hundred nursing payrolls on Martha Delgado winning Monday morning"],
                    "must_not_know": ["That Boston's third hospital network, Commonwealth Metro Health, is about to sign Northstar's affidavit in exchange for a $9M reinsurance guarantee"],
                    "nested_tom": ["Novak knows Konrad's single sentence from two tables back gave voice to his own clinical conscience without trying to manipulate him"],
                },
                "npc_martha_delgado": {
                    "knows": ["Novak refused Northstar's federal affidavit and pledged Merrimack's 13.1% Q4 ER ledger", "Her Neutral-Access Stabilization Rule must clear Governor's budget counsel by Friday to kill Alcott's ERISA coercion argument"],
                    "falsely_believes": ["The third hospital network may now hesitate as well"],
                    "hides": ["Fierce relief paired with sharp awareness of how high the stakes just climbed for Monday 9:30 AM"],
                    "must_not_know": ["That Commonwealth Metro Health will sign Northstar's affidavit Thursday morning for $9M"],
                    "nested_tom": ["Delgado knows Novak's Exception One is real: if Takahashi enjoins the Stabilization Pool, Novak cannot hold the line"],
                },
            },
            "cause_and_effect": "Beat 230 honest disclosure of Beacon Hill's 48-hour hold -> Because Delgado commits to a neutral-access Stabilization Rule, Castellano opens Baystate's reserves, and Konrad names the clinical contradiction plainly -> Gregory Novak refuses Northstar's federal affidavit, planting trg_second_hospital_stabilization_oath and shattering Northstar's hospital unanimity.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gregory_novak",
                    "obvious_cliche_reaction": "Gives a tearful speech thanking everyone and forgetting his $28M risk.",
                    "original_chosen_reaction": "Caps his pen with blunt, hard-nosed executive candor while explicitly putting a hard fiduciary exception onto the table: if Judge Takahashi enjoins Delgado's pool Monday, his duty to 900 nurses binds him.",
                    "new_light_reframe": "Grounds New Trigger #1 in ironclad institutional realism and raises Monday morning's courtroom stakes sky-high.",
                    "voice_fingerprint_check": "Blunt hospital CEO clarity ('my fiduciary oath to nine hundred nurses ties my hands completely', 'bleed for Northstar's eighteen-percent bonus').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clean, unforced ethical resonance replacing his old Beat 1 parlor craft, strictly honoring October 2028 two tables back.",
                    "whole_life_pressure": "Twenty-one hours until Wednesday 1:30 PM's MIT chalkboard duel in Cambridge.",
                    "sensory_perceptions": {"sight": "The crisp click of Novak capping his black pen over Northstar's pushed-aside affidavit", "hearing": "Dusk rain against tall Lowell arches", "touch_and_kinesthetics": "Warm wool sleeves folded still over his intact Bern slip", "smell": "Rain air and library wood", "taste": "Clean air"},
                    "triggered_memories": ["Beat 214 watching Victor Castellano push Ferrara's $6M hush rebate away in Worcester"],
                    "emotions": {"surface_emotion": "grave unruffled steadiness", "hidden_underlying_emotion": "deep quiet respect for a man choosing honest stewardship under real $28M danger"},
                    "needs": ["Return to Cambridge tonight and finalize every line of the Section 4.3 bounded erratum for Prof. Samuel Osei tomorrow"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "trg_second_hospital_stabilization_oath newly locked onto his twenty-year safety-net stewardship.",
                    "whole_life_pressure": "Calling his Merrimack Valley board chair tonight to brief them before Northstar Holdings retaliates.",
                    "sensory_perceptions": {"sight": "Northstar's unsigned affidavit pushed cleanly toward the table edge", "hearing": "Castellano offering Baystate's reserve sheets without hesitation", "touch_and_kinesthetics": "Plastic pen cap snapping firm between thumb and forefinger", "smell": "Wet pavement and old oak", "taste": "Metallic dry tension"},
                    "triggered_memories": ["Walking through Lawrence's overflowing emergency bay last November"],
                    "emotions": {"surface_emotion": "flinty sober resolve", "hidden_underlying_emotion": "cold knot of dread over what Holdings will do to his $28M credit line once they hear he refused"},
                    "needs": ["Get Baystate's actuarial reserve files tonight and hold his trustees steady until Monday morning"],
                    "intentions": "Swear out Merrimack Valley's zero-PII 13.1% ER affidavit for Delgado's federal filing.",
                    "internal_monologue": "Two hospitals out of three now stand on the record, and Northstar Holdings is going to come at my twenty-eight million with both barrels. Martha Delgado better win Judge Takahashi on Monday.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath burning sharp with renewed statutory momentum.",
                    "whole_life_pressure": "Drafting the Neutral-Access Stabilization Rule overnight with Assistant AG Catherine Walsh.",
                    "sensory_perceptions": {"sight": "Novak capping his pen cleanly", "hearing": "Claire exhaling sharply beside Rachel", "touch_and_kinesthetics": "Leather briefcase tucked tight under her forearm", "smell": "Rain and strong coffee", "taste": "Clean air"},
                    "triggered_memories": ["Beat 221 delivering Baystate's counter-signed stabilization pool"],
                    "emotions": {"surface_emotion": "steely veteran determination", "hidden_underlying_emotion": "fierce protective resolve not to let Novak regret trusting Massachusetts"},
                    "needs": ["Clear the Neutral-Access Stabilization Rule through Governor's budget counsel before Saturday"],
                    "intentions": "Return to Boston immediately and draft the neutral-access stabilization language with AG counsel.",
                    "internal_monologue": "Novak just put his career on my word. By Friday night, Governor's budget counsel signs a neutral-access stabilization rule Alcott cannot touch under Rutledge.",
                },
                {
                    "character_id": "npc_victor_castellano",
                    "entity_type": "human",
                    "unconscious_effects": "trg_hospital_stop_loss_daylight_oath strengthened by real hospital solidarity.",
                    "whole_life_pressure": "Sending Baystate's audited Springfield reserve schedules to Merrimack's CFO tonight.",
                    "sensory_perceptions": {"sight": "Novak meeting his eyes cleanly across the table", "hearing": "Rain falling steady outside Lowell's mill canals", "touch_and_kinesthetics": "Firm handshake shared cleanly with Novak", "smell": "Wool and damp brick", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 216 standing alone at Judge Cho's podium last Tuesday"],
                    "emotions": {"surface_emotion": "solid quiet pride", "hidden_underlying_emotion": "immense relief not standing alone against Northstar Holdings anymore"},
                    "needs": ["Share Baystate's reserve files tonight and prepare for Monday's federal docket"],
                    "intentions": "Brief Merrimack's CFO tonight and coordinate Monday morning arrival at Moakley Courthouse.",
                    "internal_monologue": "Baystate is not standing alone anymore. Now let Julian Ferrara explain to a federal judge why TWO safety-net hospital networks are swearing his sixty-five-dollar penalty flooded their emergency rooms.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule locking two hospital ledgers onto the federal record.",
                    "whole_life_pressure": "Preparing amicus exhibits for Moakley Courthouse while keeping four utility cities spotless.",
                    "sensory_perceptions": {"sight": "Both hospital CEOs clasping hands briefly across oak", "hearing": "Novak echoing Konrad's plain clinical sentence", "touch_and_kinesthetics": "Warm folder edges crisp under her palm", "smell": "Rain-damp wool", "taste": "Clean water"},
                    "triggered_memories": ["Beat 169 watching Gordon Bates pick up the pen in Providence"],
                    "emotions": {"surface_emotion": "crisp controlled exhilaration", "hidden_underlying_emotion": "clear-eyed vigilance knowing Northstar still has a third hospital and five days left"},
                    "needs": ["Support Delgado's neutral-access brief and attend Wednesday's NEUP chalkboard duel"],
                    "intentions": "Drive back to Boston with Rachel and prepare tomorrow's NEUP attendance.",
                    "internal_monologue": "Two out of three networks broken in broad daylight. Tomorrow afternoon in Cambridge, Nora and Konrad go straight at Ferrara's Equation Four.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep statistical satisfaction watching clean zero-PII trauma data move a hardened executive.",
                    "whole_life_pressure": "Joining Nora at NEUP tomorrow at 1:30 PM with the verified heteroskedastic Wald matrix.",
                    "sensory_perceptions": {"sight": "Merrimack's 13.1% table tucked squarely inside Novak's binder", "hearing": "Delgado promising neutral-access terms in ink", "touch_and_kinesthetics": "Cold library chair pushed smoothly back", "smell": "Fresh ink", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 213 Castellano freezing over Springfield's 14.6% row"],
                    "emotions": {"surface_emotion": "quiet grounded satisfaction", "hidden_underlying_emotion": "sharp focus shifting straight to tomorrow's MIT chalkboard"},
                    "needs": ["Finalize tomorrow's Wald test printout with Nora tonight"],
                    "intentions": "Meet Nora in Cambridge tonight to lock every decimal for Wednesday 1:30 PM.",
                    "internal_monologue": "Two hospitals down, one MIT chalkboard waiting tomorrow at one-thirty. Let us see how Julian Ferrara defends page twenty-two live.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; calm warmth watching honest candor carry a perilous room.",
                    "whole_life_pressure": "Finalizing her Stowe dissertation bibliography Wednesday evening ahead of Friday's submission.",
                    "sensory_perceptions": {"sight": "Konrad rising unhurriedly two tables back once Novak caps his pen", "hearing": "Novak's gruff respect for honest candor", "touch_and_kinesthetics": "Warm wool scarf draped smooth around her collar", "smell": "March rain outside the doors", "taste": "Clean air"},
                    "triggered_memories": ["Beat 192 reminding Konrad that unrigged rooms hold weight without pulling a single string"],
                    "emotions": {"surface_emotion": "calm luminous pride", "hidden_underlying_emotion": "deep fondness watching Konrad stay completely faithful to who he has become"},
                    "needs": ["Drive back to Cambridge with Konrad and rest ahead of Wednesday's NEUP midterm showdown"],
                    "intentions": "Sit beside Konrad cleanly inside NEUP's assembly chamber tomorrow at 1:30 PM.",
                    "internal_monologue": "Not one cue, not one trick, just plain truth laid beside a real risk. Tomorrow afternoon Julian Ferrara faces Professor Osei's chalkboard.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_bernard_kowalczyk",
                    "entity_type": "human",
                    "unconscious_effects": "trg_editorial_board_open_forum_standard standing watch over tomorrow's 1:30 PM midterm session.",
                    "whole_life_pressure": "Reviewing Prof. Samuel Osei's procedural ground rules with Evelyn Park and Patricia Brennan.",
                    "sensory_perceptions": {"sight": "NEUP assembly chamber slate chalkboard wiped spotless for Wednesday", "hearing": "Cambridge rain tapping leaded glass", "touch_and_kinesthetics": "Tweed cuff resting on oak", "smell": "Chalk and mahogany polish", "taste": "Black tea"},
                    "triggered_memories": ["Beat 223 casting the deciding 7th vote for open daylight peer review"],
                    "emotions": {"surface_emotion": "austere scholarly anticipation", "hidden_underlying_emotion": "quiet hope that open mathematics settles this cleanly without libel fallout"},
                    "needs": ["Ensure tomorrow's midterm session stays rigorously impartial and recorded verbatim"],
                    "intentions": "Convene NEUP's Day 5 Midterm Open Named Peer-Review Forum tomorrow at 1:30 PM sharp.",
                    "internal_monologue": "Equation Twelve versus page twenty-two under an MIT verifier with Patricia Brennan watching every decimal. Tomorrow tells us whether open review holds.",
                    "offscreen_activity": "Confirms Wednesday 1:30 PM NEUP Assembly Chamber recording setup with Dr. Evelyn Park and Prof. Samuel Osei.",
                },
            ],
        },
        "screenplay_beat": {"script": s231},
        "player_handoff": {
            "active_dilemma": "Gregory Novak refused Northstar's federal affidavit and planted trg_second_hospital_stabilization_oath, shattering Northstar's Massachusetts hospital cartel on condition Delgado's Stabilization Pool survives Monday - while tomorrow 1:30 PM brings the MIT chalkboard duel over Equation 12 vs. Page 22.",
            "prompt": "Enter NEUP's mahogany assembly chamber Wednesday afternoon at 1:30 PM for Day 5's Midterm Open Named Peer-Review Forum before Chair Kowalczyk, skeptic Patricia Brennan, MIT Verifier Prof. Samuel Osei, and Julian Ferrara, FSA.",
        },
    }))

    # =========================================================================
    # BEAT 232: Wed Mar 24, 2027 - 1:30 PM | NEUP Assembly Chamber | "Midterm on the Chalkboard"
    # =========================================================================
    p232 = (
        "Advancing twenty hours and fifty minutes to bright Wednesday afternoon at 1:30 PM, March twenty-fourth "
        "inside New England University Press's dark-mahogany assembly chamber for Day Five's recorded Midterm "
        "Open Named Peer-Review Forum, I place my signed Section Four-Point-Three Bounded Covariance Erratum "
        "squarely beside my intact October 2028 Bern censure order (zero days sought off Bern, one hundred "
        "percent of pre-October-2028 press royalties escrowed) in front of MIT Lead Verifier Prof. Samuel Osei, "
        "Chair Prof. Bernard Kowalczyk, Dr. Evelyn Park, board skeptic Prof. Patricia Brennan, and Julian "
        "Ferrara, FSA. Conceding straight up on the tape that healthy-enrollee tail correlation is empirically "
        "bounded at zero-point-eight-four percent rather than identically zero, I step cleanly aside so Dr. Nora "
        "Lindholm and Dr. Rachel Solis can put Ferrara's page twenty-two symmetry assumption, and his brand-new "
        "Amended CMS Equation Four, onto Prof. Osei's chalkboard under a live heteroskedastic Wald test."
    )
    s232 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS ASSEMBLY CHAMBER - AFTERNOON",
        "",
        "Crisp Wednesday sunlight crosses dark mahogany and a wide slate board. Prof. Samuel Osei checks Konrad's signed 0.84% erratum cleanly while Nora writes two variance matrices beside Julian Ferrara, Bernard Kowalczyk, Evelyn Park, Patricia Brennan, Rachel, and Miriam. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_section_4_3_bounded_erratum",
            magnitude=75,
            changes={
                "ownership_possession": "pc_konrad_signed_unpaid_author_erratum_submitted_to_npc_samuel_osei",
                "spatial_location": "neup_assembly_chamber_verifier_blotter",
                "functional_or_digital_state": "replaces_zero_correlation_idealization_with_0_84_percent_empirical_tail_bound_verified_across_ma_25_to_64_pools",
            },
            cause="Konrad honors Beat 226's concession by submitting a clean, reproducible 0.84% empirical covariance bound on Chapter 4 Section 4.3",
        ),
        "",
        "PROF. SAMUEL OSEI",
        "Logged at one-thirty-five PM: Mr. Lindner did NOT pretend zero tail correlation held identically. His signed Section Four-Point-Three Bounded Erratum replaces the idealization with an empirical Massachusetts twenty-five-to-forty ceiling of ZERO-POINT-EIGHT-FOUR PERCENT, verified cleanly across Worcester and Lowell's voluntary pools, twelve times smaller than Mr. Ferrara's claimed eleven-percent spiral.",
        "I will verify the raw zero-PII age-band replication script overnight, yet provisionally Equation Twelve holds bounded integrity. Now, Dr. Lindholm and Dr. Solis, show me your empirical test of Mr. Ferrara's page twenty-two symmetry assumption! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_samuel_osei",
            magnitude=25,
            changes={
                "emotional": "sharpened_empirical_engagement -> austere_provisional_approval",
                "knowledge_gained": "section_4_3_empirical_tail_covariance_bounded_cleanly_at_0_84_percent",
            },
            cause="Konrad's honest 0.84% erratum satisfies Osei's biostatistical bar provisionally",
        ),
        "",
        "NORA",
        "Zero speeches, Professor Brennan, strictly four decimals! On page twenty-two of his signed rebuttal, AND verbatim inside Equation Four of Northstar's Amended CMS Thirteen-Thirty-Two filing yesterday morning, Mr. Ferrara assumes symmetric shift-worker adherence elasticity, setting alpha subscript m identical for salaried daytime staff and overnight hourly shift workers.",
        "When Dr. Solis plugs Baystate's sworn fourteen-point-six-percent Quarter Four adult ER surge AND Merrimack Valley's newly sworn thirteen-point-one-percent ER surge straight into the heteroskedastic variance matrix against Worcester and Lowell's eighty-one-point-two-percent voluntary baseline, page twenty-two's symmetry hypothesis fails a Wald test at p BELOW ZERO-POINT-ZERO-ZERO-ZERO-ONE! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_monograph_open_referee_clause",
            trigger_id="trg_monograph_open_referee_clause",
            targets=["npc_nora"],
            magnitude=25,
            changes={
                "activation_status": "firing",
                "intensity_level": "page_22_and_cms_equation_4_refuted_by_wald_test_p_below_0_0001",
            },
            cause="Nora refutes Ferrara's page-22 symmetry assumption cleanly on Osei's chalkboard without rhetorical heat",
        ),
        "",
        "Patricia Brennan leans forward over the Wald printout, her cool fiduciary skepticism turning abruptly onto Julian Ferrara.",
        "",
        "PROF. PATRICIA BRENNAN",
        "Hold on a moment, Mr. Ferrara. Did you actually file page twenty-two's exact symmetric elasticity equation into a federal CMS waiver supplement yesterday while TWO Massachusetts safety-net hospital networks are documenting thirteen-to-fourteen-percent adult ER spikes?! Answer Professor Osei directly!",
        "",
        "JULIAN FERRARA",
        "Gladly, Professor Brennan, because two Massachusetts safety-net cities do NOT constitute a national actuarial sample! Baystate and Merrimack Valley experienced acute post-holiday flu confounding and regional shift turnover that skew a single-state Wald test upward.",
        "Professor Osei, before you enter a single falsification remark against page twenty-two, give me forty-eight hours until Friday afternoon at two-fifteen! I will submit Northstar's anonymized FIVE-STATE pooled shift-work covariance dataset covering four hundred ten thousand consenting working adults aged twenty-five to sixty-four! Test symmetry on a real multistate pool, not two cherry-picked Massachusetts cities! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=25,
            changes={
                "emotional": "sharp_competitive_intellectual_respect -> icy_high_stakes_counter_gambit",
                "knowledge_gained": "merrimack_valley_broke_ranks_alongside_baystate_with_13_1_percent_er_surge",
            },
            cause="Cornered by the Wald test and Brennan's question, Ferrara pivots to a five-state pooled sample due Friday 2:15 PM",
        ),
        "",
        "PROF. SAMUEL OSEI",
        "Friday, March twenty-sixth at two-fifteen PM sharp in the reading annex, Mr. Ferrara, complete zero-PII five-state covariance matrix with EVERY attrition flag intact so I can inspect the raw denominator myself! If your five-state sample passes my audit, page twenty-two lives. If it collapses, I enter formal mathematical falsification before Monday five PM! Adjourned!",
    ])
    beats.append((p232, {
        "turn_metadata": {
            "beat_id": 232,
            "scene_title": "Midterm on the Chalkboard",
            "location_id": "loc_neup_assembly_chamber",
            "in_world_timestamp": "2027-03-24T13:30:00Z",
            "in_world_day_label": "Wednesday, Mar 24, 2027 - 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 50 minutes",
            "calendar_check": "Advances monotonically +20h 50m from Beat 231 (Tue Mar 23 4:40 PM) to Wed Mar 24 1:30 PM.",
            "why_cut_here": "Cuts on Osei's razor-sharp Friday 2:15 PM ultimatum: Konrad's 0.84% erratum passes provisionally, Nora's Wald test (p < 0.0001) turns skeptic Patricia Brennan squarely onto Ferrara, and Ferrara bets everything on a five-state pooled sample due Friday.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Nora want Prof. Osei to validate the 0.84% Section 4.3 bound and expose page 22's symmetry error before Patricia Brennan",
                    "what_if_they_fail": "Brennan rallies six NO votes to halt print lock citing an unproved boundary condition",
                    "why_now": "Day 5 Midterm of the 10-day Open Named Peer-Review Forum closing Monday March 29 at 5:00 PM",
                },
                "value_charge_flip": "academic_momentum: contested -> reversed_onto_ferrara",
                "active_opposition_and_clock": "Ferrara's Friday 2:15 PM five-state pooled sample challenge AND Monday March 29 twin federal/academic clocks.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Konrad's honest 0.84% erratum and Nora's p < 0.0001 Wald test demolish single-state symmetry, yet Ferrara counters smoothly by challenging Massachusetts's two-hospital sample as confounded and staking a 410,000-adult five-state dataset due Friday.",
            "pressure_and_dilemma": "Accept Osei's 48-hour extension letting Ferrara submit a massive five-state dataset just 75 hours before Monday's twin deadlines, trusting Osei's biostatistical scrutiny to catch any hidden sleight-of-hand.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora delivers the four-decimal heteroskedastic Wald test without attitude, earning Brennan's sudden sharp attention."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire works downtown preparing neutral-access Rutledge filings with Delgado."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado monitors State Street and Governor's budget counsel while Cambridge audits Equation 4."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Baystate's 14.6% Q4 ER surge serves as primary empirical evidence on Osei's chalkboard."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk's open-forum standard holds both parties to strict empirical proof, locking Friday 2:15 PM."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Merrimack Valley's newly sworn 13.1% Q4 ER ledger hits Ferrara live on Osei's chalkboard for the first time."},
            ],
            "who_knows_what": {
                "npc_patricia_brennan": {
                    "knows": ["Konrad's 0.84% bounded erratum satisfied Osei provisionally", "Nora's Wald test broke page 22 at p < 0.0001 using both Baystate (14.6%) and Merrimack (13.1%)", "Ferrara embedded page 22 into Northstar's Amended CMS filing yesterday"],
                    "falsely_believes": ["Ferrara's five-state pooled sample will be an honest, untruncated actuarial dataset"],
                    "hides": ["Genuine surprise and sharpened respect for Nora's discipline and Konrad's zero-ego erratum"],
                    "must_not_know": ["That Ferrara's five-state sample silently truncates two-quarter non-responders as attrited non-participants"],
                    "nested_tom": ["Brennan realizes Kowalczyk's open forum is actually working exactly as a university press should"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Gregory Novak just broke ranks alongside Baystate with a 13.1% Q4 ER surge", "Osei accepted Konrad's 0.84% erratum provisionally and demands raw attrition flags on Friday at 2:15 PM"],
                    "falsely_believes": ["Standard actuarial attrition-exclusion cleaning in his five-state dataset will pass an academic verifier's inspection"],
                    "hides": ["A cold flash of alarm learning Gregory Novak jumped ship despite Beacon Hill's 48-hour hold"],
                    "must_not_know": ["That Osei specifically asked for raw attrition flags because he already suspects survival/truncation bias"],
                    "nested_tom": ["Ferrara knows Northstar Holdings must lock Boston's third hospital network immediately tomorrow morning to save Monday's federal brief"],
                },
            },
            "cause_and_effect": "Beat 231 Merrimack Valley breaking ranks + Beat 230 Equation 4 catch -> Because Konrad submits his honest 0.84% erratum and Nora hits page 22 with a p < 0.0001 Wald test -> Skeptic Patricia Brennan turns sharply onto Ferrara, forcing him to stake a five-state dataset due Friday 2:15 PM with raw attrition flags intact.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_brennan",
                    "obvious_cliche_reaction": "Stays stubbornly hostile to Konrad forever or instantly flips into an enthusiastic cheerleader.",
                    "original_chosen_reaction": "Stays icily analytical and pivots her skepticism straight onto Julian Ferrara the second she hears he filed page 22 into federal CMS while two hospitals show 13-14% ER spikes.",
                    "new_light_reframe": "Proves Brennan is a genuinely principled scholar whose mind moves strictly on verifiable evidence.",
                    "voice_fingerprint_check": "Crisp senior academic skeptic ('Hold on a moment, Mr. Ferrara', 'Answer Professor Osei directly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet scholarly equilibrium completely free of ego, standing squarely inside his unpaid author rail.",
                    "whole_life_pressure": "Waiting on Osei's overnight verification of his 0.84% script while Friday brings both Miriam's Stowe dissertation submission and Ferrara's five-state audit.",
                    "sensory_perceptions": {"sight": "Chalk dust hanging in bright afternoon sun over Nora's p < 0.0001 Wald matrix", "hearing": "Patricia Brennan turning her sharp question straight onto Ferrara", "touch_and_kinesthetics": "Warm oak chair steady beneath his palms beside his intact Bern slip", "smell": "Chalk and waxed mahogany", "taste": "Clean water"},
                    "triggered_memories": ["Beat 195 Evelyn Park warning that NEUP's skeptics only respect clean math"],
                    "emotions": {"surface_emotion": "composed quiet clarity", "hidden_underlying_emotion": "deep satisfaction watching Nora command the chalkboard without a trace of defensive heat"},
                    "needs": ["Keep every compliance line spotless and prepare for Thursday's Boston federal update"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_samuel_osei",
                    "entity_type": "human",
                    "unconscious_effects": "Biostatistical instinct immediately flagging potential attrition/truncation bias in a commercial multistate sample.",
                    "whole_life_pressure": "Running Konrad's 0.84% replication script tonight after MIT office hours.",
                    "sensory_perceptions": {"sight": "Ferrara's micro-hesitation when hearing 'Merrimack Valley' and 'attrition flag'", "hearing": "Brennan's crisp question echoing across the horseshoe", "touch_and_kinesthetics": "Steel pen tapping once against his pad", "smell": "Chalk dust", "taste": "Black coffee"},
                    "triggered_memories": ["Catching survivor-truncation bias in a commercial pharmaceutical trial in 2011"],
                    "emotions": {"surface_emotion": "austere provisional approval", "hidden_underlying_emotion": "razor suspicion that Ferrara's five-state sample cleans out non-responders"},
                    "needs": ["Verify Konrad's 0.84% script tonight and inspect Ferrara's raw attrition flags Friday at 2:15 PM"],
                    "intentions": "Run independent MIT verification on the 0.84% erratum tonight and audit Ferrara's five-state data Friday.",
                    "internal_monologue": "Lindner replaced an idealization with an honest zero-point-eight-four-percent ceiling, and Nora Lindholm did not waste one syllable of rhetoric. Friday at two-fifteen, I check every single attrition flag in Mr. Ferrara's five-state file.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause gleaming with disciplined maturity after Saturday's rebuke.",
                    "whole_life_pressure": "Six-University seminar papers waiting in her canvas satchel.",
                    "sensory_perceptions": {"sight": "Patricia Brennan leaning forward over her clean four-decimal printout", "hearing": "Osei calling for raw attrition flags Friday afternoon", "touch_and_kinesthetics": "Chalk dust dusted calmly off her fingers", "smell": "Chalk and dry mahogany", "taste": "Clean air"},
                    "triggered_memories": ["Beat 226 swearing she would bring four decimals with zero attitude"],
                    "emotions": {"surface_emotion": "cool victorious poise", "hidden_underlying_emotion": "sharp curiosity about what Ferrara's five-state file actually conceals"},
                    "needs": ["Check every detail of Ferrara's five-state file alongside Osei on Friday afternoon"],
                    "intentions": "Prepare attrition-bias diagnostic checks with Rachel before Friday 2:15 PM.",
                    "internal_monologue": "Zero attitude, p below zero-point-zero-zero-zero-one, and Patricia Brennan herself turned straight onto Ferrara. Now let us see what happens when Osei inspects those attrition flags Friday.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Formidable MIT pride refusing to fold even as Merrimack Valley's defection blindsides him.",
                    "whole_life_pressure": "Calling Northstar Holdings immediately to lock Commonwealth Metro Health's $9M guarantee before tomorrow morning.",
                    "sensory_perceptions": {"sight": "Osei writing 'raw attrition flags' underlined twice in black ink", "hearing": "Nora reading Merrimack Valley's 13.1% surge aloud", "touch_and_kinesthetics": "Briefcase handle gripped firm as he rises", "smell": "Mahogany polish", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 214 watching Victor Castellano push his $6M rebate back across oak"],
                    "emotions": {"surface_emotion": "icy controlled counter-attack", "hidden_underlying_emotion": "acute alarm that Gregory Novak broke ranks despite Beacon Hill's 48-hour hold"},
                    "needs": ["Lock Commonwealth Metro Health's affidavit tomorrow morning and package his five-state pooled covariance table for Friday"],
                    "intentions": "Call Northstar Holdings and Steven Alcott the moment he steps onto Massachusetts Avenue.",
                    "internal_monologue": "Gregory Novak actually refused the affidavit even with Beacon Hill frozen. Fine. Tomorrow morning Commonwealth Metro signs for nine million, Alcott hammers Rutledge coercion in federal court, and Friday I put four hundred ten thousand adults on Osei's desk.",
                },
                {
                    "character_id": "npc_patricia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Principled institutional vigilance pivoting strictly onto mathematical truth.",
                    "whole_life_pressure": "Board minutes review due to Kowalczyk Friday evening.",
                    "sensory_perceptions": {"sight": "Nora's clean Wald matrix laid flat beneath her spectacles", "hearing": "Ferrara deflecting to seasonal flu and a five-state sample", "touch_and_kinesthetics": "Silver pen tapping once beside her NO-vote notes", "smell": "Old library paper", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 222 warning Kowalczyk against partisan advocacy"],
                    "emotions": {"surface_emotion": "sharpened skeptical scrutiny", "hidden_underlying_emotion": "reluctant respect for Evelyn Park and Bernard Kowalczyk's open-forum design"},
                    "needs": ["See whether Ferrara's five-state sample actually survives Osei's attrition check Friday"],
                    "intentions": "Attend Friday 2:15 PM and hold both sides to Osei's raw-denominator standard.",
                    "internal_monologue": "The author owned an edge case cleanly, Dr. Lindholm dropped the attitude and brought real math, and Mr. Ferrara suddenly needed forty-eight hours. Friday at two-fifteen will tell us everything.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; radiant observant clarity beside Konrad.",
                    "whole_life_pressure": "Driving up to Vermont Friday morning to turn in her finished final Stowe dissertation copy cleanly before returning for Osei's 2:15 PM session.",
                    "sensory_perceptions": {"sight": "Ferrara's shoulders stiffening one millimeter at the name 'Merrimack Valley'", "hearing": "Osei demanding every raw attrition flag intact", "touch_and_kinesthetics": "Warm hand resting calmly over her closed Stowe folder", "smell": "Chalk and spring sun", "taste": "Clean air"},
                    "triggered_memories": ["Beat 58 standing unscripted before AARC while truth dismantled a polished narrative"],
                    "emotions": {"surface_emotion": "bright quiet certainty", "hidden_underlying_emotion": "pride watching Nora grow into a truly formidable scholar"},
                    "needs": ["Finish her final Stowe binding Thursday so Friday morning's dissertation hand-in goes spotless"],
                    "intentions": "Walk back with Konrad and prepare for Thursday's State Street federal update.",
                    "internal_monologue": "Did you see Patricia Brennan pivot straight onto Ferrara? And Osei specifically demanded raw attrition flags. Friday afternoon is going to be sharp.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule working beside Delgado and Assistant AG Catherine Walsh.",
                    "whole_life_pressure": "Monitoring Boston's third hospital network, Commonwealth Metro Health, whose CEO stopped returning calls at noon.",
                    "sensory_perceptions": {"sight": "Unreturned phone logs to Commonwealth Metro Health on her State Street desk", "hearing": "Delgado conferring with AG federal counsel next door", "touch_and_kinesthetics": "Cool coffee mug beside her legal pad", "smell": "Office paper", "taste": "Cold tea"},
                    "triggered_memories": ["Beat 168 watching New Hampshire hesitate over a bilateral Washington carve-out"],
                    "emotions": {"surface_emotion": "taut veteran vigilance", "hidden_underlying_emotion": "sharp suspicion that Northstar Holdings just bought Commonwealth Metro's affidavit"},
                    "needs": ["Prepare for Commonwealth Metro signing with Northstar and lock Delgado's Neutral-Access Stabilization Rule"],
                    "intentions": "Brief Konrad, Miriam, Rachel, and Nora at State Street Thursday at 10:20 AM.",
                    "internal_monologue": "Commonwealth Metro stopped answering calls at noon. Dollars to doughnuts Northstar Holdings just handed them a nine-million-dollar guarantee to lock one hospital onto Monday's federal brief.",
                    "offscreen_activity": "Works with Chief Examiner Martha Delgado and Assistant AG Catherine Walsh drafting the Neutral-Access Chapter 176J Stabilization Rule while tracking Commonwealth Metro Health.",
                },
            ],
        },
        "screenplay_beat": {"script": s232},
        "player_handoff": {
            "active_dilemma": "Konrad's 0.84% erratum passed Osei provisionally and Nora's p < 0.0001 Wald test turned skeptic Patricia Brennan straight onto Ferrara, forcing Ferrara to stake a 410,000-adult five-state sample due Friday 2:15 PM - while Boston's third hospital network just went silent.",
            "prompt": "Return to your compliant hallway chair outside State Street's frosted glass Thursday morning at 10:20 AM as Northstar's federal ERISA brief and Commonwealth Metro Health's signature hit Martha Delgado's desk.",
        },
    }))

    return beats


def build_beats_233_to_236() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 233-236 (Thursday Mar 25 -> Saturday Mar 27)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 233: Thu Mar 25, 2027 - 10:20 AM | MA Open Audit Board Office | "The Third Hospital Holds"
    # =========================================================================
    p233 = (
        "Advancing twenty hours and fifty minutes across Boston to 10:20 AM Thursday, March twenty-fifth inside "
        "the fluorescent-lit corridor outside Massachusetts's Open Civic Utility Audit Board suite on State "
        "Street, I keep my winter coat buttoned and take my plain wooden chair cleanly two feet outside the "
        "open frosted-glass threshold beside my self-paid T receipt and intact October 2028 Bern censure slip "
        "(zero Massachusetts insurance or legal consulting spoken). Watching Assistant Attorney General "
        "Catherine Walsh join Chief Examiner Martha Delgado, Claire Hargrove, Dr. Rachel Solis, and wholly "
        "trigger-free Miriam over Boston's third hospital network signing Northstar's federal hardship affidavit "
        "this morning, I listen still behind the glass as Walsh and Delgado dissect Steven Alcott's sharpest "
        "Rutledge coercion trap ahead of Monday morning."
    )
    s233 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - MORNING",
        "",
        "Pale Thursday glare crosses steel cabinets and four thriving utility charts. Konrad sits outside the open frosted doorway beside his intact Bern slip as Assistant AG Catherine Walsh, forty-eight, crisp in a dark navy suit, spreads Steven Alcott's newly filed federal brief opposite Martha Delgado, Claire, Rachel, and Miriam. "
        + sc(
            layer="W",
            entity_type="person_or_agent",
            entity_id="npc_catherine_walsh",
            magnitude=50,
            changes={
                "location": "ma_audit_board",
                "age": 48,
                "role": "massachusetts_assistant_attorney_general_federal_health_litigation",
                "emotional": "razor_appellate_discipline -> surgical_rutledge_focus",
                "social_relational": "leading_commonwealth_federal_erisa_defense_before_judge_takahashi",
            },
            cause="Assistant AG Catherine Walsh arrives on State Street with Steven Alcott's federal brief and Commonwealth Metro Health's signed affidavit",
        ),
        "",
        "CATHERINE WALSH",
        "No illusions this morning, everyone, because nobody ever sweeps three hospital networks in Massachusetts! At eight-forty AM, Commonwealth Metro Health, Northstar's third Boston hospital partner, signed Julian Ferrara's sworn federal ERISA hardship affidavit after Northstar Holdings extended them an immediate NINE-MILLION-DOLLAR stop-loss credit guarantee!",
        "Now read page fourteen of Steven Alcott's federal brief filed for Judge Robert Takahashi Monday at nine-thirty, Martha: Alcott is NOT repeating Northstar's sloppy state-court brief. He concedes Rutledge allows neutral rate transparency, AND argues Massachusetts's Chapter One-Seventy-Six-J Stabilization Pool crosses Rutledge's red line by selectively bailing out ONLY hospitals that dump Northstar's adherence rider! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_commonwealth_metro_erisa_affidavit",
            magnitude=75,
            changes={
                "ownership_possession": "steven_alcott_filed_in_us_district_court_boston",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "third_hospital_sworn_erisa_affidavit_backed_by_9m_holdings_guarantee_challenging_ch176j_pool_as_unlawful_benefit_coercion",
            },
            cause="Commonwealth Metro Health signs Northstar's federal ERISA affidavit for a $9M guarantee, giving Alcott a sharp Rutledge coercion hook",
        ),
        "",
        "MARTHA DELGADO",
        "Smart bastard... if Judge Takahashi thinks my stabilization pool rewards hospitals specifically for dropping Northstar, he calls it indirect coercion of ERISA benefit design, enjoins the pool Monday morning, and blows Exception One wide open on BOTH Victor Castellano and Gregory Novak! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martha_delgado",
            magnitude=25,
            changes={
                "emotional": "fierce_cornered_statutory_focus -> sharp_surgical_counter_design",
            },
            cause="Delgado immediately recognizes how Alcott's selective-bailout theory threatens both Baystate's and Merrimack's fiduciary exceptions",
        ),
        "",
        "CLAIRE HARGROVE",
        "Then kill Alcott's selective-bailout premise BEFORE Judge Takahashi opens court Monday! Rewrite the Chapter One-Seventy-Six-J Stabilization Pool into a strictly NEUTRAL-ACCESS Safety-Net Rule before Friday evening: open to EVERY Massachusetts safety-net hospital whose uncompensated adult ER volume exceeds twelve million dollars, REGARDLESS of which actuarial vendor or benefit tier they use! Even Commonwealth Metro can apply in daylight!",
        "",
        "CATHERINE WALSH",
        "A strictly vendor-neutral safety-net pool keyed solely to audited uncompensated ER losses?! Under Rutledge, a neutral state hospital solvency backstop cannot possibly coerce ERISA benefit design! Martha, walk into Governor's budget counsel with me at two o'clock today and get that Neutral-Access Rule signed in ink by tomorrow night, covering BOTH Baystate and Merrimack Valley cleanly! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "crisp_controlled_exhilaration -> clear_strategic_command",
            },
            cause="Claire's vendor-neutral access rewrite disarms Alcott's sharpest federal Rutledge trap",
        ),
        "",
        "RACHEL SOLIS",
        "And while you two lock Beacon Hill's signature by tomorrow night, tomorrow at two-fifteen PM in Cambridge MIT Verifier Samuel Osei puts Julian Ferrara's five-state pooled sample under an attrition microscope! One more night, Miriam; finish binding Stowe cleanly so tomorrow morning belongs to your doctorate first!",
        "",
        "MIRIAM",
        "Bound and packed cleanly before dawn, Rachel! I drive north to hand my final Stowe committee copy straight to Alder Ridge's registrar at nine sharp tomorrow morning while Konrad keeps every foot of his permanent campus ban spotless here in Cambridge, and I am back at Harvard Square by two sharp for Professor Osei!",
    ])
    beats.append((p233, {
        "turn_metadata": {
            "beat_id": 233,
            "scene_title": "The Third Hospital Holds",
            "location_id": "loc_ma_audit_board",
            "in_world_timestamp": "2027-03-25T10:20:00Z",
            "in_world_day_label": "Thursday, Mar 25, 2027 - 10:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 50 minutes",
            "calendar_check": "Advances monotonically +20h 50m from Beat 232 (Wed Mar 24 1:30 PM) to Thu Mar 25 10:20 AM.",
            "why_cut_here": "Cuts cleanly after Commonwealth Metro Health's $9M defection to Northstar exposes Alcott's Rutledge coercion trap AND Claire and Walsh lock onto the Neutral-Access Stabilization Rule counter-stroke right ahead of Miriam's Friday morning dissertation hand-in and Osei's 2:15 PM audit.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado, Walsh, and Claire need a legally bulletproof Rutledge defense before Judge Takahashi enjoins Chapter 176J's Stabilization Pool",
                    "what_if_they_fail": "Judge Takahashi finds selective benefit coercion, triggering Exception One on BOTH Castellano's and Novak's hospital oaths",
                    "why_now": "Commonwealth Metro Health just signed Northstar's federal ERISA affidavit for $9M this morning",
                },
                "value_charge_flip": "federal_rutledge_shield: vulnerable -> neutral_access_cure_forged",
                "active_opposition_and_clock": "Commonwealth Metro Health's sworn federal affidavit, Steven Alcott's Rutledge coercion brief, and Friday's 2:15 PM MIT verification showdown.",
                "someone_behaves_badly": None,
            },
            "core_problem": "No easy total sweep: Boston's third hospital network took Northstar Holdings' $9M guarantee and handed Alcott a razor-sharp Rutledge selective-coercion argument aimed straight at the Stabilization Pool.",
            "pressure_and_dilemma": "Leave the Stabilization Pool structured around hospitals breaking with Northstar and risk losing Judge Takahashi under ERISA Section 514, OR open it neutrally to every safety-net hospital including Commonwealth Metro.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora stays in Cambridge preparing attrition-bias diagnostic scripts for Friday 2:15 PM."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire designs the strictly vendor-neutral safety-net rule preserving zero-PII sunlight under Rutledge."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado marches to Governor's budget counsel with Assistant AG Walsh to convert the pool into an ironclad Neutral-Access Rule."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Baystate's Exception One depends directly on Delgado winning Judge Takahashi on the Stabilization Pool."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Prof. Osei runs overnight verification of Konrad's 0.84% erratum ahead of Friday 2:15 PM."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "active_latent", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak's Exception One hinges identically on Delgado clearing the Neutral-Access Stabilization Rule before Monday."},
            ],
            "who_knows_what": {
                "npc_catherine_walsh": {
                    "knows": ["Commonwealth Metro Health signed Northstar's federal ERISA affidavit for $9M this morning", "Alcott's brief targets selective stabilization access under Rutledge", "A strictly vendor-neutral ER-loss pool kills Alcott's coercion claim"],
                    "falsely_believes": ["Northstar Holdings will wait until next Wednesday March 31 to execute hospital stop-loss reviews"],
                    "hides": ["Genuine professional admiration for Claire's instant constitutional fix"],
                    "must_not_know": ["That Northstar Holdings is preparing to accelerate Merrimack Valley's $28M review to Monday 6:00 PM"],
                    "nested_tom": ["Walsh knows Judge Takahashi respects strictly neutral state solvency rules over partisan regulatory speeches"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "She drives north to Alder Ridge alone Friday morning to submit her final Stowe dissertation while Konrad honors his permanent campus ban in Cambridge", "Osei convenes Friday 2:15 PM on Ferrara's five-state sample"],
                    "falsely_believes": ["Friday's two milestones will leave Saturday morning relatively calm"],
                    "hides": ["Quiet, bright excitement at finally turning in her completed Stowe dissertation after six months of fire"],
                    "must_not_know": ["That Ferrara's five-state dataset deliberately truncates two-quarter non-responders"],
                    "nested_tom": ["Miriam knows Konrad will stay cleanly in Cambridge honoring his campus ban without a single bitter glance"],
                },
            },
            "cause_and_effect": "Beat 232 Ferrara alerting Holdings after Novak's defection -> Because Holdings buys Commonwealth Metro Health's affidavit for $9M and Alcott attacks selective stabilization access under Rutledge -> Claire, Delgado, and Assistant AG Walsh forge the vendor-neutral Chapter 176J Stabilization Rule to lock Monday's federal shield.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_catherine_walsh",
                    "obvious_cliche_reaction": "Dismisses Commonwealth Metro Health's affidavit as a trivial corrupt bribe that the judge will laugh out of court.",
                    "original_chosen_reaction": "Treats Steven Alcott's Rutledge selective-coercion argument with sober federal-appellate respect, forcing a genuine statutory redesign to vendor-neutral access.",
                    "new_light_reframe": "Keeps federal ERISA litigation razor-smart and earned rather than handwaved.",
                    "voice_fingerprint_check": "Crisp appellate litigator precision ('crosses Rutledge's red line', 'strictly vendor-neutral safety-net pool keyed solely to audited uncompensated ER losses').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined compliance behind the frosted threshold paired with quiet pride in Miriam's upcoming Stowe dissertation submission.",
                    "whole_life_pressure": "Respecting his permanent Alder Ridge campus ban tomorrow morning while Miriam drives north alone to submit her bound Stowe dissertation.",
                    "sensory_perceptions": {"sight": "Assistant AG Walsh highlighting page 14 of Alcott's federal brief", "hearing": "Miriam's bright steady voice confirming nine sharp at Alder Ridge's registrar", "touch_and_kinesthetics": "Hard wooden hallway chair beneath folded wool coat and intact Bern slip", "smell": "State Street office toner", "taste": "Clean air"},
                    "triggered_memories": ["Beat 59 claiming zero credit or authorship on national AARC tape so Stowe stayed 100% Miriam's"],
                    "emotions": {"surface_emotion": "composed attentive stillness", "hidden_underlying_emotion": "deep quiet joy that Miriam's spotless Stowe doctorate crosses its finish line tomorrow morning"},
                    "needs": ["Keep Bern's unpaid author rail spotless and meet Prof. Osei at Harvard Square at 2:15 PM tomorrow"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_catherine_walsh",
                    "entity_type": "human",
                    "unconscious_effects": "Appellate discipline zeroing straight onto the narrow constitutional distinction that wins Judge Takahashi.",
                    "whole_life_pressure": "Two o'clock meeting at the State House with Governor's budget counsel.",
                    "sensory_perceptions": {"sight": "Commonwealth Metro's fresh blue court stamp beside Rutledge citations", "hearing": "Claire framing the vendor-neutral safety-net rule cleanly in thirty seconds", "touch_and_kinesthetics": "Heavy appellate binder firm under her palm", "smell": "Paper and rain-chilled wool", "taste": "Dry espresso"},
                    "triggered_memories": ["Arguing an ERISA preemption appeal before the First Circuit in 2023"],
                    "emotions": {"surface_emotion": "surgical appellate focus", "hidden_underlying_emotion": "genuine respect for the sharpness of State Street's open audit team"},
                    "needs": ["Get Governor's budget counsel to sign the Neutral-Access Rule before Friday evening"],
                    "intentions": "Walk straight to Beacon Hill with Martha Delgado at 2:00 PM.",
                    "internal_monologue": "Vendor-neutral safety-net access keyed strictly to audited uncompensated ER losses. Steven Alcott will not be able to lay a finger on that under Rutledge.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath driving relentless statutory craftsmanship.",
                    "whole_life_pressure": "Clearing both Baystate and Merrimack Valley under one neutral signature before Friday closes.",
                    "sensory_perceptions": {"sight": "Walsh nodding briskly at Claire's rewrite", "hearing": "Office radiator hissing steadily behind steel cabinets", "touch_and_kinesthetics": "Reading glasses pushed firm onto her brow", "smell": "Coffee and paper", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 231 swearing to Gregory Novak she would bring him real neutral ink"],
                    "emotions": {"surface_emotion": "sharp counter-design grit", "hidden_underlying_emotion": "determined resolve to honor Novak's trust by Friday evening"},
                    "needs": ["Secure Governor's budget counsel sign-off on the Neutral-Access Stabilization Rule by Friday night"],
                    "intentions": "Meet Governor's budget counsel at 2:00 PM with Assistant AG Catherine Walsh.",
                    "internal_monologue": "Commonwealth Metro took nine million to sign Alcott's brief, and Claire just handed us the exact neutral rewrite that kills his coercion trap. Two o'clock at Beacon Hill.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule executing clean constitutional design without turf ego.",
                    "whole_life_pressure": "Worcester and Lowell utility audit board monthly report due Monday morning.",
                    "sensory_perceptions": {"sight": "Konrad seated wholly compliant two feet outside the open glass door", "hearing": "Walsh adopting the vendor-neutral rewrite on the spot", "touch_and_kinesthetics": "Cool metal desk edge steady beneath her fingertips", "smell": "Toner and spring damp", "taste": "Clean tea"},
                    "triggered_memories": ["Beat 169 crafting New Hampshire's neutral federalism clause in Providence"],
                    "emotions": {"surface_emotion": "clear strategic command", "hidden_underlying_emotion": "quiet pride seeing principled neutrality beat partisan pressure once again"},
                    "needs": ["Support Delgado through Friday's Beacon Hill sign-off and track Monday's Moakley docket"],
                    "intentions": "Coordinate zero-PII amicus exhibits with Rachel and await Friday's NEUP five-state audit.",
                    "internal_monologue": "Even Commonwealth Metro can apply under neutral ER-loss metrics. Try calling that coercion in front of Judge Robert Takahashi, Steven Alcott.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp statistical readiness waiting to inspect Ferrara's 410,000-adult five-state file tomorrow.",
                    "whole_life_pressure": "Checking her Somerville mother's weekend errands list before Friday's Cambridge audit.",
                    "sensory_perceptions": {"sight": "Miriam's quiet smile speaking about submitting Stowe tomorrow morning", "hearing": "Delgado and Walsh locking their 2:00 PM Beacon Hill session", "touch_and_kinesthetics": "Spiral notebook tucked snug beneath her forearm", "smell": "Fresh print paper", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 228 watching 0.84% clear clean on public Worcester/Lowell tables"],
                    "emotions": {"surface_emotion": "sharp eager focus", "hidden_underlying_emotion": "warm happiness for Miriam's dissertation milestone"},
                    "needs": ["Audit Ferrara's five-state attrition flags alongside Nora and Prof. Osei tomorrow at 2:15 PM"],
                    "intentions": "Prep diagnostic attrition scripts tonight and meet Nora at NEUP tomorrow.",
                    "internal_monologue": "Tomorrow Miriam hands in Stowe cleanly, and at two-fifteen Professor Osei opens Ferrara's five-state covariance matrix. I cannot wait to look at his non-responder column.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; radiant quiet pride at reaching her final Stowe dissertation milestone cleanly.",
                    "whole_life_pressure": "Early 6:00 AM drive up Interstate 89 tomorrow so she hands Stowe to Alder Ridge's registrar at 9:00 AM sharp and makes Harvard Square by 2:15 PM.",
                    "sensory_perceptions": {"sight": "Konrad's calm, proud eyes catching hers briefly through the open glass doorway", "hearing": "Rachel cheering her dissertation hand-in warmly", "touch_and_kinesthetics": "Warm fingers resting along her leather satchel strap", "smell": "Office ink and March breeze", "taste": "Clean air"},
                    "triggered_memories": ["Beat 16 standing on Alder Ridge Overlook promising honest work that belongs wholly to the people doing it"],
                    "emotions": {"surface_emotion": "serene grounded joy", "hidden_underlying_emotion": "deep tenderness that Konrad never once tried to cross his campus ban or claim an inch of Stowe"},
                    "needs": ["Submit her final bound Stowe dissertation tomorrow morning cleanly and return in time for Osei's 2:15 PM audit"],
                    "intentions": "Finish final page-number check tonight, drive to Vermont at dawn, and meet Konrad back in Harvard Square at 2:00 PM.",
                    "internal_monologue": "Six months after Martin Lindqvist tried to poison Stowe with Appendix C, tomorrow morning at nine sharp my bound dissertation sits cleanly on the registrar's counter.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_samuel_osei",
                    "entity_type": "human",
                    "unconscious_effects": "Austere MIT empirical rigor completing overnight replication of Konrad's 0.84% erratum.",
                    "whole_life_pressure": "Receiving Ferrara's encrypted five-state covariance archive twelve hours ahead of Friday's 2:15 PM session.",
                    "sensory_perceptions": {"sight": "Konrad's 0.84% Massachusetts script passing MIT verification cleanly at 0.838%, right beside Ferrara's newly arrived five-state CSV header", "hearing": "Quiet MIT office hum", "touch_and_kinesthetics": "Cold steel pen freezing halfway down Ferrara's column definitions", "smell": "Old textbooks and black coffee", "taste": "Strong dark roast"},
                    "triggered_memories": ["Beat 232 demanding raw attrition flags intact"],
                    "emotions": {"surface_emotion": "icy mathematical alarm", "hidden_underlying_emotion": "incandescent biostatistical offense discovering silent two-quarter non-responder truncation"},
                    "needs": ["Confront Julian Ferrara directly on the recorded NEUP tape tomorrow at 2:15 PM"],
                    "intentions": "Verify the exact count of truncated shift-worker rows tonight and put them straight onto NEUP's recorded minutes Friday at 2:15 PM.",
                    "internal_monologue": "Lindner's zero-point-eight-four-percent bound replicated cleanly to three decimals. And Mr. Ferrara's five-state file silently dropped every adult who missed two check-ins as an 'attrited non-participant.' Tomorrow at two-fifteen we end this nonsense.",
                    "offscreen_activity": "Replicates Konrad's 0.84% Section 4.3 erratum cleanly at MIT and discovers systematic two-quarter non-responder truncation inside Ferrara's newly transmitted five-state dataset.",
                },
            ],
        },
        "screenplay_beat": {"script": s233},
        "player_handoff": {
            "active_dilemma": "Commonwealth Metro Health signed Northstar's affidavit for $9M, forcing Delgado and Walsh to seek Beacon Hill's signature on a Neutral-Access Stabilization Rule by Friday night - while MIT Verifier Prof. Samuel Osei just received Ferrara's five-state dataset ahead of Friday 2:15 PM.",
            "prompt": "Greet wholly trigger-free Miriam back from submitting her final bound Stowe dissertation in Vermont, then enter NEUP's Harvard Square reading annex Friday at 2:15 PM as Prof. Samuel Osei unveils his audit of both Equation 12 and Ferrara's five-state sample.",
        },
    }))

    # =========================================================================
    # BEAT 234: Fri Mar 26, 2027 - 2:15 PM | NEUP Reading Annex | "The Five-State Sample"
    # =========================================================================
    p234 = (
        "Advancing twenty-seven hours and fifty-five minutes to crisp Friday afternoon at 2:15 PM, March "
        "twenty-sixth inside New England University Press's Harvard Square bookshop reading annex seventy-five "
        "hours before Monday's five PM forum close, I keep my intact October 2028 Bern censure slip and "
        "zero-royalty escrow order resting cleanly beside Miriam's freshly stamped Vermont dissertation "
        "submission receipt after she drove back south from Alder Ridge while I honored my permanent campus "
        "ban completely in Cambridge. Taking my unpaid author chair opposite MIT Lead Verifier Prof. Samuel "
        "Osei, Chair Prof. Bernard Kowalczyk, Dr. Evelyn Park, board skeptic Prof. Patricia Brennan, Dr. Nora "
        "Lindholm, Dr. Rachel Solis, and Julian Ferrara, FSA, I sit wholly still as Prof. Osei opens his red "
        "MIT verification folder and reads both verdicts straight onto the permanent recorded tape."
    )
    s234 = "\n".join([
        "INT. HARVARD SQUARE BOOKSHOP READING ANNEX - AFTERNOON",
        "",
        "Bright Friday sun strikes mahogany and the humming tape recorder. Prof. Samuel Osei lays two verified MIT folders square between Konrad and Julian Ferrara before Kowalczyk, Evelyn Park, Patricia Brennan, Nora, Rachel, and Miriam. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_miriam_stowe_submission_receipt",
            magnitude=50,
            changes={
                "ownership_possession": "npc_miriam_stamped_alder_ridge_registrar_receipt_9am_march_26",
                "spatial_location": "miriam_leather_satchel_neup_reading_annex",
                "functional_or_digital_state": "final_bound_stowe_dissertation_submitted_cleanly_while_konrad_honored_permanent_campus_ban",
            },
            cause="Miriam submitted her spotless final Stowe dissertation committee copy at Alder Ridge Friday morning without Konrad crossing his campus ban",
        ),
        "",
        "PROF. SAMUEL OSEI",
        "Recorded at two-fifteen PM, seventy-five hours before Monday close. Verdict One: my independent MIT replication confirmed Mr. Lindner's signed Section Four-Point-Three Bounded Covariance Erratum to three decimals, landing at ZERO-POINT-EIGHT-THREE-EIGHT PERCENT across Massachusetts's twenty-five-to-forty voluntary pools. Equation Twelve passes empirical audit cleanly.",
        "Now Verdict Two, Mr. Ferrara, because I checked every raw attrition flag inside your four-hundred-ten-thousand-adult five-state sample! Read column nineteen of your own preprocessing script aloud: your code silently EXCLUDED every consenting working adult who missed two consecutive quarterly check-ins as an 'attrited non-participant,' chopping SIXTY-ONE THOUSAND overnight and hourly shift workers clean out of the variance denominator! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_osei_truncation_audit",
            magnitude=75,
            changes={
                "ownership_possession": "npc_samuel_osei_entered_onto_recorded_neup_open_forum_minutes",
                "spatial_location": "neup_reading_annex_verifier_blotter",
                "functional_or_digital_state": "certifies_section_4_3_0_838_percent_bound_and_exposes_61000_adult_two_quarter_truncation_bias_in_ferrara_five_state_sample",
            },
            cause="MIT Verifier Prof. Samuel Osei exposes systematic 61,000-adult truncation bias inside Ferrara's five-state pooled dataset",
        ),
        "",
        "Dead quiet drops over the mahogany table. Conservative skeptic Prof. Patricia Brennan removes her silver spectacles, fixing Ferrara with cold, unyielding scholarly judgment.",
        "",
        "PROF. PATRICIA BRENNAN",
        "Sixty-one thousand non-responding shift workers stripped out of the denominator before testing whether shift-worker elasticity is symmetric?! Truncation bias is NOT an academic opinion, Mr. Ferrara! You did not refute Chapter Four; you deleted the exact patients who proved Chapter Four right! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_patricia_brennan",
            magnitude=50,
            changes={
                "emotional": "sharpened_skeptical_scrutiny -> flinty_convinced_scholarly_indignation",
                "knowledge_gained": "ferrara_five_state_sample_truncated_61000_shift_workers_while_konrad_section_4_3_bound_replicated_at_0_838_percent",
            },
            cause="Osei's discovery of 61,000 truncated shift workers turns NEUP's staunchest conservative skeptic decisively against Ferrara's rebuttal",
        ),
        "",
        "JULIAN FERRARA",
        "Standard actuarial survival cleaning excludes chronically lapsed accounts so inactive enrollees do not corrupt active pricing tiers, Professor Brennan! Professor Osei, our raw untruncated five-state archive still retains positive pooled solvency even when lapsed cohorts are re-weighted! Give me until Monday's closing forum at two PM to file a complete untruncated counter-appendix!",
        "",
        "PROF. SAMUEL OSEI",
        "You have until Monday, March twenty-ninth at two PM sharp, Mr. Ferrara, and hear my binding biostatistical falsification rule entered verbatim onto Chair Kowalczyk's permanent ledger right now: whenever either party relies on a synthetic or truncated parameter instead of untruncated zero-PII empirical denominators, I enter a formal mathematical falsification finding before five PM! Produce an UNTRUNCATED five-state covariance matrix reconciling page twenty-two by Monday at two, OR I certify formal mathematical falsification of your forty-page rebuttal and clear Chapters Three and Four for unredacted print lock! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_forum_empirical_falsification_bar",
            trigger_id="trg_open_forum_empirical_falsification_bar",
            targets=["npc_samuel_osei"],
            magnitude=75,
            changes={
                "name": "The MIT Empirical Falsification Bar",
                "activation_status": "active",
                "condition": "Whenever either Named Mathematical Opponent #1 Julian Ferrara, FSA or monograph author Konrad Lindner relies on an unverified synthetic parameter or truncated shift-worker denominator rather than untruncated reproducible zero-PII data inside NEUP's Open Named Peer-Review Forum, MIT Independent Lead Verifier Prof. Samuel Osei's thirty-year biostatistical rigor compels him to enter a binding mathematical falsification finding onto NEUP's public ledger ahead of Monday, March 29 at 5:00 PM, certifying unredacted print lock ONLY for equations surviving live untruncated empirical cross-examination.",
                "exceptions": [
                    "Suspended if any party introduces private unverified HIPAA patient records or attempts ex-parte academic pressure outside the recorded NEUP forum",
                    "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure or waiving his 100% pre-October-2028 open-data press royalty escrow",
                ],
                "hard_invariants": [
                    "Prof. Samuel Osei operates with strict mathematical neutrality toward both Konrad Lindner and Julian Ferrara",
                    "Cannot be dissolved until Monday, March 29 at 5:00 PM when NEUP's 10-day Open Named Peer-Review Forum issues its binding mathematical certification",
                ],
                "intensity_driver": "61000_shift_worker_truncation_bias_and_monday_2pm_untruncated_deadline",
                "cooldown_or_timer_hours": 74.75,
            },
            cause="Prof. Samuel Osei locks his binding empirical falsification bar onto NEUP's ledger giving Ferrara one final untruncated test at Monday 2:00 PM",
        ),
        "",
        "PROF. BERNARD KOWALCZYK",
        "Entered cleanly on our minutes at two-thirty PM, seventy-four and a half hours before print lock! And congratulations on submitting your final Stowe dissertation this morning, Ms. Hale; honest scholarship survived a very hard week in this room! Adjourned until Monday two PM!",
    ])
    beats.append((p234, {
        "turn_metadata": {
            "beat_id": 234,
            "scene_title": "The Five-State Sample",
            "location_id": "loc_neup_reading_annex",
            "in_world_timestamp": "2027-03-26T14:15:00Z",
            "in_world_day_label": "Friday, Mar 26, 2027 - 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "27 hours 55 minutes",
            "calendar_check": "Advances monotonically +27h 55m from Beat 233 (Thu Mar 25 10:20 AM) to Fri Mar 26 2:15 PM.",
            "why_cut_here": "Cuts on the seismic academic reversal: Osei validates Konrad's 0.838% Section 4.3 bound, catches Ferrara's 61,000-adult truncation bias, flips conservative skeptic Patricia Brennan, and plants New Season 4 Act III Trigger #2 (`trg_open_forum_empirical_falsification_bar`).",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Prof. Samuel Osei demands untruncated primary denominators from Julian Ferrara before certifying NEUP's 10-day Open Forum",
                    "what_if_they_fail": "Ferrara's 40-page rebuttal is formally certified mathematically falsified on NEUP's permanent record, clearing Chapters 3-4 for unredacted print AND gutting his Amended CMS Supplement",
                    "why_now": "Day 7 of the 10-day Open Forum, 75 hours before Monday March 29 5:00 PM close",
                },
                "value_charge_flip": "ferrara_mathematical_credibility: formidable -> caught_in_61000_row_truncation",
                "active_opposition_and_clock": "Ferrara's final Monday 2:00 PM untruncated counter-appendix deadline AND Monday 9:30 AM U.S. District Court ERISA showdown.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Ferrara's five-state defense of page 22 depended on silently deleting 61,000 two-quarter non-responding shift workers as 'attrited non-participants,' exposing the exact denominator distortion underlying both his academic rebuttal and Northstar's Amended CMS filing.",
            "pressure_and_dilemma": "Ferrara must either produce an untruncated five-state run by Monday 2:00 PM that risks exposing shift-worker harm directly in federal court, OR forfeit his academic rebuttal permanently.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora's four-decimal empirical verification stands fully vindicated beside Osei's 0.838% MIT replication."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire coordinates with Delgado and Walsh at Beacon Hill to lock the Neutral-Access Rule before tonight."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado is finalizing Governor's budget counsel sign-off on Neutral-Access Chapter 176J."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Baystate's 14.6% ER spike mirrors the exact 61,000 truncated shift workers Osei just uncovered."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk's open-forum standard wins over skeptic Patricia Brennan completely on mathematical merits."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "active_latent", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Merrimack Valley's 13.1% Q4 ER surge aligns identically with Osei's truncation catch."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "firing", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Newly planted on Prof. Samuel Osei locking Monday 2:00 PM untruncated proof vs. 5:00 PM formal mathematical falsification."},
            ],
            "who_knows_what": {
                "npc_samuel_osei": {
                    "knows": ["Konrad's Section 4.3 bound replicated at 0.838%", "Ferrara's five-state script truncated 61,000 two-quarter non-responders", "Monday 2:00 PM is Ferrara's final untruncated window before 5:00 PM print lock"],
                    "falsely_believes": ["Ferrara will treat NEUP's forum strictly as an academic audit without dragging Osei's preliminary report into federal court motions"],
                    "hides": ["Quiet professional anger at seeing a Fellow of the Society of Actuaries hide 61,000 shift workers behind 'survival cleaning'"],
                    "must_not_know": ["That Steven Alcott will move tomorrow morning in U.S. District Court to strike Osei's preliminary truncation audit as unverified commentary"],
                    "nested_tom": ["Osei knows Patricia Brennan will now back unredacted print lock Monday at 5:00 PM unless Ferrara produces an honest untruncated refutation"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Osei caught the 61,000-row truncation and flipped Patricia Brennan", "If Osei's truncation audit reaches Judge Robert Takahashi Monday at 9:30 AM, Northstar's Amended CMS Supplement collapses"],
                    "falsely_believes": ["An emergency Saturday federal motion to strike plus accelerating Merrimack Valley's credit review to Monday 6:00 PM can keep Osei's audit off Judge Takahashi's bench"],
                    "hides": ["Cold shock at how fast Osei isolated column nineteen of his preprocessing script"],
                    "must_not_know": ["That Governor's budget counsel is signing Delgado's Neutral-Access Chapter 176J Stabilization Rule tonight"],
                    "nested_tom": ["Ferrara knows he must hit federal court tomorrow morning before Delgado enters Osei's truncation finding onto Judge Takahashi's docket"],
                },
            },
            "cause_and_effect": "Beat 232 Friday five-state deadline -> Because Prof. Osei verifies Konrad's 0.838% erratum cleanly and exposes 61,000 truncated shift workers in column 19 of Ferrara's script -> Patricia Brennan turns decisively against Ferrara's rebuttal, planting trg_open_forum_empirical_falsification_bar and forcing Ferrara to scramble into a Saturday federal counter-motion.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_patricia_brennan",
                    "obvious_cliche_reaction": "Apologizes tearfully to Konrad for voting NO on March 19.",
                    "original_chosen_reaction": "Delivers one razor-clean academic guillotine ('Truncation bias is NOT an academic opinion, Mr. Ferrara') without retreating an inch from her fierce standards.",
                    "new_light_reframe": "Rewards Brennan's principled skepticism with authentic scholarly authority.",
                    "voice_fingerprint_check": "Crisp senior academic precision ('Truncation bias is NOT an academic opinion', 'deleted the exact patients who proved Chapter Four right').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deeply settled scholarly peace paired with quiet joy over Miriam's morning dissertation receipt resting beside his Bern slip.",
                    "whole_life_pressure": "Three days left until Monday's twin March 29 showdowns; tonight belongs cleanly to celebrating Miriam's finished Stowe doctorate.",
                    "sensory_perceptions": {"sight": "Patricia Brennan pulling off her silver spectacles straight onto Julian Ferrara", "hearing": "Prof. Osei reciting 'zero-point-eight-three-eight percent' and 'sixty-one thousand' cleanly onto tape", "touch_and_kinesthetics": "Warm oak chair beside Miriam's stamped Stowe receipt", "smell": "Bookshop cedar and March sunlight", "taste": "Clean air"},
                    "triggered_memories": ["Beat 73 Rachel Solis first uncovering Chen's hidden decay parameter in Back Bay"],
                    "emotions": {"surface_emotion": "austere luminous stillness", "hidden_underlying_emotion": "quiet awe watching transparent math win over even its toughest honest skeptic"},
                    "needs": ["Celebrate Miriam's submitted Stowe dissertation tonight with zero work binders open"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_samuel_osei",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_forum_empirical_falsification_bar newly locked onto his thirty-year biostatistical rigor.",
                    "whole_life_pressure": "Drafting his formal written verification memo over the weekend ahead of Monday 2:00 PM.",
                    "sensory_perceptions": {"sight": "Ferrara's composed mask straining under Brennan's rebuke", "hearing": "Tape reel turning steady beside Chair Kowalczyk", "touch_and_kinesthetics": "Red MIT folder squared crisp on mahogany", "smell": "Old book cloth", "taste": "Black coffee"},
                    "triggered_memories": ["Every commercial trial that tried to hide non-responders as 'attrited'"],
                    "emotions": {"surface_emotion": "unsparing biostatistical command", "hidden_underlying_emotion": "quiet satisfaction seeing real peer review protect honest science"},
                    "needs": ["Enforce Monday 2:00 PM untruncated submission strictly and certify print lock cleanly by 5:00 PM"],
                    "intentions": "Enter the written 0.838% replication and 61,000-row truncation audit onto NEUP's open forum ledger tonight.",
                    "internal_monologue": "Sixty-one thousand shift workers dropped in column nineteen. Monday at two, Mr. Ferrara brings untruncated truth or gets formally falsified in public print.",
                },
                {
                    "character_id": "npc_patricia_brennan",
                    "entity_type": "human",
                    "unconscious_effects": "Fiduciary press integrity aligning decisively with verified empirical truth.",
                    "whole_life_pressure": "Updating her six skeptical board colleagues before Monday evening.",
                    "sensory_perceptions": {"sight": "Column nineteen highlighted clean in Osei's red MIT printout", "hearing": "Ferrara attempting to call 61,000 missing workers 'survival cleaning'", "touch_and_kinesthetics": "Silver spectacles folded brisk against her palm", "smell": "Cedar shelves", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 222 warning Kowalczyk against partisan theater"],
                    "emotions": {"surface_emotion": "flinty scholarly indignation", "hidden_underlying_emotion": "genuine relief realizing Bernard Kowalczyk's 7-to-6 vote was right all along"},
                    "needs": ["Hold Monday's 2:00 PM session airtight so NEUP prints Chapters 3-4 with bulletproof mathematical backing"],
                    "intentions": "Brief the six board dissenters privately over the weekend on Osei's verification.",
                    "internal_monologue": "I voted NO because I feared libel without rock-solid math. Osei just gave this press an MIT-verified fortress. Monday at five, I stand squarely behind print lock.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered MIT pride switching rapidly into emergency federal litigation defense.",
                    "whole_life_pressure": "Calling Steven Alcott and Northstar Holdings' credit desk within ten minutes of walking out onto Harvard Square.",
                    "sensory_perceptions": {"sight": "Patricia Brennan's flinty eyes locking straight onto his", "hearing": "Osei's Monday 2:00 PM deadline echoing off the bookshelves", "touch_and_kinesthetics": "Briefcase handle tight in his fist", "smell": "Old cedar and cold spring air", "taste": "Bitter tension"},
                    "triggered_memories": ["Beat 207 slipping 'page one-eighteen' onto Martha Delgado's tape"],
                    "emotions": {"surface_emotion": "icy high-stakes poise", "hidden_underlying_emotion": "sharp dread that Osei's truncation memo will land on Judge Takahashi's Monday morning bench"},
                    "needs": ["File an emergency Saturday motion to strike Osei's audit in federal court and press Holdings to accelerate Novak's credit review to Monday 6:00 PM"],
                    "intentions": "Step straight out to meet Steven Alcott and draft Saturday's emergency federal strike motion.",
                    "internal_monologue": "If Delgado hands Osei's sixty-one-thousand-row memo to Judge Takahashi Monday morning, CMS Thirteen-Thirty-Two dies on the spot. Tomorrow morning Alcott moves to strike it, and Holdings pulls Merrimack's clock up to Monday six PM.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; glowing quiet triumph over submitting her spotless Stowe dissertation this morning AND witnessing Osei's verdict.",
                    "whole_life_pressure": "None left on Stowe for the first time in a year; her bound dissertation rests stamped on Alder Ridge's desk.",
                    "sensory_perceptions": {"sight": "Her stamped Stowe registrar receipt peeking neatly beside Beat 16's card", "hearing": "Chair Kowalczyk offering warm scholarly congratulations", "touch_and_kinesthetics": "Light relaxed shoulders leaning slightly toward Konrad's coat sleeve", "smell": "Fresh Vermont pine trace still clinging to her wool coat", "taste": "Clean air"},
                    "triggered_memories": ["Beat 1 sitting across from Konrad arguing about the remaining ten percent"],
                    "emotions": {"surface_emotion": "radiant unburdened joy", "hidden_underlying_emotion": "deep quiet longing to share tonight completely alone with Konrad"},
                    "needs": ["Walk back to the Cambridge guesthouse with Konrad and celebrate submitting Stowe properly"],
                    "intentions": "Spend Friday night wholly off phones and court clocks with Konrad.",
                    "internal_monologue": "Stowe submitted cleanly at nine sharp without one compromised comma, Equation Twelve verified at zero-point-eight-three-eight percent, and Patricia Brennan herself tore into Ferrara's truncation bias. Tonight belongs strictly to us.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause gleaming with quiet vindication.",
                    "whole_life_pressure": "Preparing to audit whatever untruncated counter-appendix Ferrara files Monday at 2:00 PM.",
                    "sensory_perceptions": {"sight": "Rachel smiling fiercely beside her as Osei reads column 19", "hearing": "Brennan's guillotine sentence silencing the whole annex", "touch_and_kinesthetics": "Mechanical pencil clicking shut cleanly", "smell": "Bookshop paper", "taste": "Clean coffee"},
                    "triggered_memories": ["Beat 189 noticing Referee B's alpha subscript m macro five weeks ago"],
                    "emotions": {"surface_emotion": "razor calm vindication", "hidden_underlying_emotion": "sharp vigilance wondering what Ferrara's lawyers will pull over the weekend"},
                    "needs": ["Archive Osei's verification sheet onto the Six-University ledger cleanly once Kowalczyk posts it"],
                    "intentions": "Walk out with Rachel to update Claire and Delgado on Osei's 61,000-row catch.",
                    "internal_monologue": "Sixty-one thousand deleted shift workers, caught cold by an MIT biostatistician. Wait until Martha Delgado and Catherine Walsh read Osei's memo tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath securing Governor's budget counsel signature on Beacon Hill.",
                    "whole_life_pressure": "Finalizing the Neutral-Access Chapter 176J Stabilization Rule beside Assistant AG Catherine Walsh.",
                    "sensory_perceptions": {"sight": "Governor's budget counsel signing the Neutral-Access Rule in black ink at 4:45 PM", "hearing": "State House bells outside tall arched glass", "touch_and_kinesthetics": "Blue-ribboned folder warm under her palm", "smell": "Ink and polished marble", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 231 pledging real neutral ink to Gregory Novak"],
                    "emotions": {"surface_emotion": "grim victorious relief", "hidden_underlying_emotion": "sharp battle readiness for Monday 9:30 AM before Judge Takahashi"},
                    "needs": ["Deliver the signed Neutral-Access Stabilization Rule to Claire, Rachel, Baystate, and Merrimack Valley first thing Saturday morning"],
                    "intentions": "Meet Claire and Rachel at Konrad's parlor Saturday 8:15 AM with signed Neutral-Access terms.",
                    "internal_monologue": "Neutral-Access Chapter One-Seventy-Six-J signed in ink, shielding both Baystate and Merrimack cleanly under Rutledge. Now let Steven Alcott try calling that coercion Monday morning.",
                    "offscreen_activity": "Secures Governor's budget counsel signature on the Neutral-Access Chapter 176J Stabilization Rule alongside Assistant AG Catherine Walsh.",
                },
            ],
        },
        "screenplay_beat": {"script": s234},
        "player_handoff": {
            "active_dilemma": "MIT Verifier Prof. Samuel Osei certified Konrad's 0.838% Section 4.3 bound, caught 61,000 truncated shift workers in Ferrara's five-state file, turned skeptic Patricia Brennan decisively, and planted trg_open_forum_empirical_falsification_bar - while Miriam submitted her final Stowe dissertation cleanly this morning.",
            "prompt": "Walk back into the quiet Cambridge guesthouse room Friday night at 10:20 PM with wholly trigger-free Miriam to celebrate her submitted Stowe dissertation before Saturday morning brings Ferrara's emergency federal counter-move.",
        },
    }))

    # =========================================================================
    # BEAT 235: Fri Mar 26, 2027 - 10:20 PM | Cambridge Guesthouse Room | "Bound in Daylight"
    # =========================================================================
    p235 = (
        "Advancing eight hours and five minutes into quiet, clear Friday night at 10:20 PM inside our top-floor "
        "Cambridge guesthouse room after sharing warm bread and dry cider down on Mass Ave to celebrate Miriam's "
        "morning dissertation submission, I set her freshly stamped Alder Ridge registrar receipt right beside "
        "Beat Sixteen's creased white index card and my intact October 2028 Bern censure slip (eighteen and a "
        "half honest months remaining, zero Alder Ridge soil stepped upon) under the shaded amber lamp. Telling "
        "wholly trigger-free Miriam quietly that watching her drive up to Vermont alone, turn in Stowe without "
        "one compromised syllable, and sit back beside me as an MIT verifier certified sixty-one thousand hidden "
        "denominators felt like watching the whole story come clean, I click off the desk lamp and draw her "
        "slowly against me when she crosses the braided rug into the golden glow."
    )
    s235 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Clear March starlight rests along the brick dormer sill. Warm amber bedside light gleams across Miriam's stamped Stowe registrar receipt, Beat Sixteen's creased white card, and Konrad's intact Bern slip as Miriam steps smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse_room",
            magnitude=25,
            changes={
                "lighting": "golden_amber_lamp_against_clear_march_starlight",
                "atmosphere": "deep_celebratory_consensual_adult_closeness_after_stowe_submission_and_osei_verdict",
            },
            cause="Konrad and trigger-free Miriam celebrate her finished Stowe dissertation and Osei's verification wholly unarmored",
        ),
        "",
        "MIRIAM",
        "Nine o'clock sharp this morning, Arthur met me on the Montpelier diner steps with warm rye bread, the registrar stamped my final bound Stowe dissertation in blue ink without one footnote altered, and you stayed right here in Cambridge honoring every foot of your campus ban without a single bitter word.",
        "Then five hours later we sat side by side watching an MIT biostatistician verify Equation Twelve at zero-point-eight-three-eight percent and catch sixty-one thousand deleted shift workers right in front of Patricia Brennan. Look at my registrar receipt lying beside Beat Sixteen's card, Konrad. Not one string ever tied to my wrist, and not one shortcut left anywhere in this room. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "radiant_unburdened_joy -> deep_unguarded_celebratory_tenderness",
                "physiological": "warm_even_breath_and_unhurried_pulse_flush_against_konrad",
            },
            cause="Miriam celebrates her completed Stowe dissertation wholly free and unarmored with Konrad",
        ),
        "",
        "She slides warm hands up his flannel collar, rising smoothly to meet his mouth in a slow, lingering kiss.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before you brush gently along the line of my jaw and down the quiet curve of my throat. Feel how light my shoulders finally feel tonight with Stowe stamped and settled? Slide both warm hands smoothly beneath the soft wool along my waist and ribs and pull me flush against your chest.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave gently into the hair at your nape. Ease the soft knit cleanly off my shoulder and draw me down beside you onto the heavy wool quilt. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_luminous_stillness -> deeply_present_unshielded_warmth",
            },
            cause="Konrad meets Miriam's milestone night completely present with zero clocks or defenses",
        ),
        "",
        "Folded wool settles across the painted chair as warm amber lamplight holds skin flush against warm skin beneath starlit glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your lips return soft and deep to mine without hurrying a single breath of the night. Five months since you brought two dark Sumatran cups to a rainy table, and tonight every single hour we choose this room belongs strictly to two free adults who earned the daylight. Tomorrow morning forty-eight hours to Monday starts for real. Tonight hold me close against you, kiss me slowly, and let Cambridge sleep until dawn.",
    ])
    beats.append((p235, {
        "turn_metadata": {
            "beat_id": 235,
            "scene_title": "Bound in Daylight",
            "location_id": "loc_cambridge_guesthouse_room",
            "in_world_timestamp": "2027-03-26T22:20:00Z",
            "in_world_day_label": "Friday, Mar 26, 2027 - 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 5 minutes",
            "calendar_check": "Advances monotonically +8h 5m from Beat 234 (Fri Mar 26 2:15 PM) to Fri Mar 26 10:20 PM.",
            "why_cut_here": "Cuts warmly at the intimate threshold to execute a crisp HBO fade-to-black straight into Saturday morning's twin bombshell 48 hours before Monday March 29.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want one unguarded celebratory night honoring her finished Stowe dissertation before the final 48-hour sprint into Moakley Courthouse",
                    "what_if_they_fail": "They let Monday's twin clocks steal the earned joy of Miriam's six-month academic milestone",
                    "why_now": "Friday night directly after Miriam turned in her bound Stowe dissertation and Osei certified 0.838%",
                },
                "value_charge_flip": "six_month_dissertation_weight: carried -> joyfully_released",
                "active_opposition_and_clock": "Less than 60 hours until Monday 9:30 AM Moakley Federal Courthouse and 5:00 PM NEUP print lock; Ferrara preparing Saturday's strike motion off-screen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Claiming authentic human celebration and unhurried presence right before the fiercest 48-hour institutional collision of Season 4.",
            "pressure_and_dilemma": "Spend Friday night anxious over what Steven Alcott files tomorrow, OR honor Miriam's completed Stowe doctorate completely beside the amber lamp.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora rests in Cambridge after Osei's 0.838% replication and 61,000-row catch."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire prepares to bring Delgado's signed Neutral-Access Rule Saturday at 8:15 AM."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado holds Governor's budget counsel's newly signed Neutral-Access Stabilization Rule."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Baystate's March 31 cliff sits five days away while Monday's federal court looms."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk's Monday 2:00 PM closing forum stands locked."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "active_latent", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak waits anxiously in Lowell unaware Holdings is about to accelerate his review to Monday 6:00 PM."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "active_latent", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei's 74-hour untruncated empirical clock ticks cleanly toward Monday 2:00 PM."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Her final Stowe dissertation sits stamped at Alder Ridge's registrar", "Konrad honored his permanent campus ban to the inch while Osei validated 0.838%"],
                    "falsely_believes": ["Saturday morning will bring mainly good news about Delgado's Neutral-Access Rule"],
                    "hides": ["Nothing; wholly open and celebratory beside Konrad"],
                    "must_not_know": ["That Alcott is filing a Saturday emergency federal motion to strike Osei's audit AND Holdings is accelerating Merrimack's $28M credit review to Monday 6:00 PM"],
                    "nested_tom": ["Miriam knows Konrad's quiet respect for her independent milestone proves their parity beyond any doubt"],
                },
            },
            "cause_and_effect": "Beat 234 Stowe dissertation hand-in + Osei's truncation catch -> Because Miriam and Konrad claim one whole unarmored celebratory night beside her stamped registrar receipt -> Both wake Saturday morning completely anchored for the final 48-hour sprint into Moakley Courthouse.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Weeps dramatically and credits Konrad for saving her doctorate.",
                    "original_chosen_reaction": "Celebrates her own independent morning drive to Montpelier and Alder Ridge alongside Konrad's disciplined respect for his campus ban, grounding sensual warmth directly in equal adult sovereignty.",
                    "new_light_reframe": "Completes Miriam's personal Stowe academic arc cleanly while reinforcing her 100% trigger-free parity.",
                    "voice_fingerprint_check": "Grounded, radiant, wholly autonomous voice ('Arthur met me on the Montpelier diner steps', 'belongs strictly to two free adults who earned the daylight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep unshielded tenderness and genuine pride celebrating Miriam's independent milestone without claiming one inch of credit.",
                    "whole_life_pressure": "Forty-eight hours left until Monday's twin clocks; tonight wholly surrendered to presence.",
                    "sensory_perceptions": {"sight": "Golden lamplight warming Miriam's stamped Stowe receipt beside Beat 16's card", "hearing": "Quiet starlit Cambridge breeze and Miriam's warm steady voice", "touch_and_kinesthetics": "Warm palms steady along her waist, ribs, and spine as wool folds away", "smell": "Clean cedar, warm skin, and faint Vermont pine off her wool coat", "taste": "Warm unhurried kiss"},
                    "triggered_memories": ["Beat 61 retiring October 15's original parlor loop cleanly beside the Vermont hearth"],
                    "emotions": {"surface_emotion": "deeply present unshielded warmth", "hidden_underlying_emotion": "profound quiet joy watching her wholly free and unburdened"},
                    "needs": ["Hold Miriam close through the starlit March night"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; effortless adult tenderness lifted by finally submitting her Stowe doctorate cleanly.",
                    "whole_life_pressure": "Stowe dissertation officially submitted; total lightness before Monday's courtroom.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded eyes catching warm amber lamp light", "hearing": "Steady matching breath in the hushed room", "touch_and_kinesthetics": "Warm fingertips weaving through the hair at his nape", "smell": "Warm flannel and night air", "taste": "Slow deep kiss"},
                    "triggered_memories": ["Beat 16 writing 'Still choosing the room' on the granite overlook"],
                    "emotions": {"surface_emotion": "deep unguarded celebratory tenderness", "hidden_underlying_emotion": "serene certainty that this chosen belonging outlasts every storm"},
                    "needs": ["Share unhurried warmth beside Konrad until Saturday morning"],
                    "intentions": "Rest deeply in Konrad's arms before Saturday's final 48-hour push.",
                    "internal_monologue": "Stowe is stamped in blue ink, not one string was ever tied to my wrist, and tonight I get to hold the man I chose without one clock ticking inside this room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Relentless tactical urgency executing his weekend emergency counter-strike.",
                    "whole_life_pressure": "Drafting Saturday's Emergency Federal Motion to Strike alongside Steven Alcott while Northstar Holdings signs Merrimack Valley's Monday 6:00 PM accelerated credit notice.",
                    "sensory_perceptions": {"sight": "Blue-backed federal emergency motion printing on Back Bay's 32nd floor", "hearing": "Steven Alcott dictating Rule 702 evidentiary exclusions", "touch_and_kinesthetics": "Cold espresso cup gripped beside his monitor", "smell": "Laser toner and stale espresso", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 234 Patricia Brennan saying 'Truncation bias is NOT an academic opinion'"],
                    "emotions": {"surface_emotion": "icy operational urgency", "hidden_underlying_emotion": "razor awareness that Monday's six-hour window decides his entire career"},
                    "needs": ["Keep Osei's truncation audit off Judge Takahashi's bench Monday morning and squeeze Gregory Novak at 6:00 PM Monday"],
                    "intentions": "File the Emergency Motion to Strike at 7:30 AM Saturday and trigger Merrimack Valley's accelerated 6:00 PM Monday review.",
                    "internal_monologue": "They celebrated tonight. Tomorrow morning at seven-thirty Alcott hits federal PACER to strike Osei's memo, and Holdings pulls Novak's twenty-eight million straight onto Monday at six PM.",
                    "offscreen_activity": "Finalizes Northstar's Emergency Saturday Motion to Strike with Steven Alcott while Holdings issues an accelerated Monday 6:00 PM credit review notice to Merrimack Valley.",
                },
            ],
        },
        "screenplay_beat": {"script": s235},
        "player_handoff": {
            "active_dilemma": "Konrad and trigger-free Miriam close Friday night in deep celebratory warmth honoring her submitted Stowe dissertation while Ferrara and Alcott prepare a Saturday dawn federal counter-strike.",
            "prompt": "Execute a crisp HBO fade-to-black into Saturday morning at 8:15 AM inside the Cambridge guesthouse parlor as Delgado's signed Neutral-Access Rule collides straight into Ferrara's weekend federal strike and Holdings' Monday 6:00 PM axe over Merrimack Valley.",
        },
    }))

    # =========================================================================
    # BEAT 236: Sat Mar 27, 2027 - 8:15 AM | Cambridge Guesthouse Parlor | "Forty-Eight Hours to Moakley"
    # =========================================================================
    p236 = (
        "Cutting cleanly across a nine-hour-and-fifty-five-minute overnight fade-to-black into bright, "
        "frost-washed Saturday morning at 8:15 AM, March twenty-seventh inside our sunlit Cambridge guesthouse "
        "parlor, I press two steaming mugs of openly bought Briggs dark Sumatran coffee beside the face-up "
        "store receipt, Miriam's stamped Stowe dissertation receipt, Beat Sixteen's creased white index card, "
        "and my intact October 2028 Bern censure slip as Miriam joins me in her thick cream cardigan. Stepping "
        "cleanly two paces back from the oak parlor table as Claire Hargrove, Dr. Rachel Solis, Dr. Nora "
        "Lindholm, and Chief Examiner Martha Delgado arrive carrying Beacon Hill's signed Neutral-Access Rule "
        "and Prof. Gert dials live from Montpelier, I absorb Julian Ferrara's Saturday dawn federal ambush "
        "without blinking."
    )
    s236 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Bright Saturday sun warms wet Cambridge brick. Wearing her thick cream cardigan beside her stamped Stowe receipt, Miriam sets steaming dark Sumatran mugs on oak as Delgado, Claire, Rachel, and Nora gather around Prof. Gert on speaker while Konrad steps two paces back. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_neutral_access_ch176j_rule",
            magnitude=75,
            changes={
                "ownership_possession": "npc_martha_delgado_and_governors_budget_counsel_signed_friday_evening",
                "spatial_location": "cambridge_guesthouse_parlor_oak_table",
                "functional_or_digital_state": "vendor_neutral_ch176j_stabilization_rule_shielding_both_baystate_34m_and_merrimack_28m_on_objective_er_loss_thresholds",
            },
            cause="Governor's budget counsel signs Delgado's Neutral-Access Chapter 176J Stabilization Rule disarming Alcott's selective-coercion argument",
        ),
        "",
        "MARTHA DELGADO",
        "Good news first before the coffee cools, and congratulations on stamping Stowe cleanly yesterday morning, Miriam! Governor's budget counsel signed our Neutral-Access Chapter One-Seventy-Six-J Stabilization Rule at five o'clock last night: strictly vendor-neutral safety-net access keyed solely to audited uncompensated ER losses over twelve million, shielding BOTH Baystate's thirty-four million AND Merrimack Valley's twenty-eight million cleanly under Rutledge!",
        "Now brace for what Steven Alcott and Julian Ferrara dropped onto federal PACER at seven-thirty this morning! First, an Emergency Federal Motion to Strike seeking to bar Judge Robert Takahashi from reading Professor Osei's sixty-one-thousand-row truncation audit AND Baystate and Merrimack's ER tables as 'unverified academic commentary' ahead of Monday nine-thirty! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_motion_to_strike_and_novak_6pm_clock",
            magnitude=75,
            changes={
                "ownership_possession": "steven_alcott_and_northstar_holdings_served_saturday_730am",
                "spatial_location": "us_district_court_pacer_and_merrimack_valley_cfo_inbox",
                "functional_or_digital_state": "emergency_motion_to_strike_osei_audit_plus_holdings_accelerating_merrimack_28m_stop_loss_review_to_monday_march_29_6pm",
            },
            cause="Ferrara and Alcott move to exclude Osei's truncation audit from Moakley Courthouse while Holdings accelerates Novak's $28M axe to Monday 6:00 PM",
        ),
        "",
        "CLAIRE HARGROVE",
        "And read the second hammer Gregory Novak just forwarded off his Lowell inbox at seven-forty-five, Martha! Northstar Holdings did NOT wait for Wednesday March thirty-first! They formally accelerated Merrimack Valley's twenty-eight-million-dollar stop-loss credit review straight to MONDAY, MARCH TWENTY-NINTH AT SIX-ZERO-ZERO PM, nine hours after Judge Takahashi opens court!",
        "If Judge Takahashi takes Monday morning under advisement for even forty-eight hours without denying Northstar's ERISA injunction from the bench, Holdings triggers Novak's credit freeze at six PM Monday night! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "clear_strategic_command -> razor_48_hour_countdown_urgency",
            },
            cause="Holdings' Monday 6:00 PM acceleration compresses the entire federal hearing into a single decisive day",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Morning, Cambridge! Pension still permanently gone, Tobias Marsh keeping Judge Morales's First Circuit clerkship firewall at one hundred percent absolute zero contact up in Burlington, and Assistant AG Catherine Walsh already called my Montpelier desk about Alcott's motion to strike!",
        "Alcott can whine about academic commentary all weekend, yet Professor Osei's sixty-one-thousand-row catch comes straight out of Northstar's OWN five-state file! Put Osei's recorded NEUP transcript right beside Baystate's fourteen-point-six and Merrimack's thirteen-point-one sworn hospital affidavits, and Judge Takahashi has zero legal excuse to keep that door shut!",
        "",
        "RACHEL SOLIS",
        "And notice what stays spotless across all of it: zero HIPAA patient names touched anywhere, our four-city Open Utility Board holding seventy-nine-point-five percent cleanly, and tomorrow afternoon at two-thirty inside Boston Public Library's Civic Annex we lock BOTH Monday fronts into one unified clock with Victor Castellano and Gregory Novak face-to-face!",
        "",
        "MIRIAM",
        "Neutral-Access Chapter One-Seventy-Six-J signed in ink on the left, Alcott's motion to strike and Novak's Monday six PM credit axe on the right, and forty-eight hours until Judge Robert Takahashi bangs the gavel at Moakley Courthouse! Drink your dark Sumatran hot, Konrad; Sunday afternoon at Copley Square we align every single row.",
    ])
    beats.append((p236, {
        "turn_metadata": {
            "beat_id": 236,
            "scene_title": "Forty-Eight Hours to Moakley",
            "location_id": "loc_cambridge_guesthouse_parlor",
            "in_world_timestamp": "2027-03-27T08:15:00Z",
            "in_world_day_label": "Saturday, Mar 27, 2027 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 55 minutes",
            "calendar_check": "Advances monotonically +9h 55m from Beat 235 (Fri Mar 26 10:20 PM) to Sat Mar 27 8:15 AM via crisp HBO fade-to-black.",
            "why_cut_here": "Cuts cleanly after compressing the entire Season 4 Act III countdown onto one brutal Monday timetable: 9:30 AM Moakley Courthouse -> 2:00-5:00 PM NEUP Open Forum -> 6:00 PM Novak's accelerated $28M stop-loss axe -> Wed Mar 31 Baystate's $34M cliff.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado, Claire, Walsh, and Rachel must defeat Alcott's Saturday Motion to Strike and win a Monday bench denial from Judge Takahashi before 6:00 PM",
                    "what_if_they_fail": "Even a 48-hour advisement delay lets Holdings pull Novak's $28M Merrimack Valley credit line at 6:00 PM Monday night",
                    "why_now": "Northstar filed its emergency Motion to Strike at 7:30 AM Saturday and accelerated Novak's stop-loss clock to Monday 6:00 PM",
                },
                "value_charge_flip": "monday_timeline: multi_day_runway -> compressed_to_single_day_cliff",
                "active_opposition_and_clock": "Alcott's Emergency Motion to Strike, Holdings' accelerated Monday 6:00 PM $28M credit review on Merrimack Valley, and Monday 2:00 PM NEUP untruncated deadline.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Governor's budget counsel signed Delgado's bulletproof Neutral-Access Stabilization Rule, yet Northstar Holdings weaponized time itself by moving Merrimack Valley's $28M credit review up to Monday at 6:00 PM so a routine judicial advisement delay destroys Novak.",
            "pressure_and_dilemma": "Hold Gregory Novak steady through Sunday's war council while convincing a cautious federal judge to confront Northstar's truncation bias directly from the bench Monday instead of taking the motion under advisement.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares final four-decimal response notes for Monday's 2:00 PM NEUP closing forum."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire aligns zero-PII public hospital ledgers against Alcott's Saturday Motion to Strike."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado brings Beacon Hill's signed Neutral-Access Stabilization Rule protecting both Baystate and Merrimack Valley."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano prepares to join Sunday's Copley war council beside Novak ahead of March 29 and March 31."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "NEUP's Monday 2:00-5:00 PM close now overlaps straight into Moakley Courthouse's afternoon recess."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Holdings' accelerated Monday 6:00 PM review drives Novak's intensity to razor edge."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "firing", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Alcott's federal Motion to Strike directly targets Osei's 61,000-row truncation finding."},
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Governor's budget counsel signed the vendor-neutral Chapter 176J Stabilization Rule Friday evening", "Alcott moved at 7:30 AM Saturday to strike Osei's audit and the hospital ER tables", "Holdings accelerated Novak's $28M credit review to Monday 6:00 PM"],
                    "falsely_believes": ["Judge Takahashi will see through Alcott's Motion to Strike without requiring an emergency midday evidentiary cure"],
                    "hides": ["Cold worry over whether Novak will hold his nerve at Sunday's 2:30 PM Copley war council"],
                    "must_not_know": ["That Ferrara is also arranging an emergency Washington CMS letter for Monday midday recess"],
                    "nested_tom": ["Delgado knows Novak will walk into Sunday's war council furious at the Monday 6:00 PM squeeze"],
                },
            },
            "cause_and_effect": "Beat 234 Osei exposing 61,000 truncated shift workers -> Because Delgado locks the Neutral-Access Rule while Alcott moves to strike Osei's audit and Holdings pulls Novak's $28M credit review to Monday 6:00 PM -> All seven active triggers compress onto one decisive Monday March 29 gauntlet.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha_delgado",
                    "obvious_cliche_reaction": "Celebrates Beacon Hill's signature as an instant total victory.",
                    "original_chosen_reaction": "Delivers Beacon Hill's signed Neutral-Access Rule cleanly in one breath, then immediately lays Alcott's 7:30 AM Motion to Strike onto oak with zero triumphalism.",
                    "new_light_reframe": "Maintains relentless prestige-HBO momentum where every tactical win triggers a sharper counter-stroke.",
                    "voice_fingerprint_check": "Crisp Boston regulator grit ('Good news first before the coffee cools', 'Brace for what Steven Alcott dropped onto federal PACER at seven-thirty').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear rested morning presence pivoting smoothly into 48-hour strategic readiness strictly behind his unpaid October 2028 Bern rail.",
                    "whole_life_pressure": "Preparing his final concise author notes for Monday 2:00 PM NEUP while honoring his zero-consulting wall for Moakley Courthouse.",
                    "sensory_perceptions": {"sight": "Delgado's blue-ribboned Neutral-Access Rule lying right beside Alcott's crisp federal Motion to Strike", "hearing": "Prof. Gert's dry Montpelier reminder of Tobias's spotless zero-contact firewall", "touch_and_kinesthetics": "Warm dark Sumatran mug resting beside Miriam's stamped Stowe receipt", "smell": "Fresh Briggs dark Sumatran coffee", "taste": "Rich clean dark roast"},
                    "triggered_memories": ["Beat 112 waking to Friday morning's compressed two-hour Season 2 Finale gauntlet"],
                    "emotions": {"surface_emotion": "lucid unblinking readiness", "hidden_underlying_emotion": "deep calm knowing every permanent cost has already been paid cleanly"},
                    "needs": ["Support Sunday afternoon's Copley war council strictly from six feet back and prepare for Monday's twin opening"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; light, clear morning energy after submitting Stowe.",
                    "whole_life_pressure": "Packing warm coats for Sunday afternoon at Copley and Monday morning at Moakley Courthouse.",
                    "sensory_perceptions": {"sight": "Her stamped Stowe receipt gleaming in morning sun beside Beat 16's white card", "hearing": "Delgado's warm congratulations before delivering Alcott's Saturday blow", "touch_and_kinesthetics": "Warm cream cardigan cuffs resting on oak", "smell": "Briggs coffee and spring air", "taste": "Hot dark roast"},
                    "triggered_memories": ["Beat 224 clinking mugs at the start of this exact ten-day countdown"],
                    "emotions": {"surface_emotion": "bright braced steadiness", "hidden_underlying_emotion": "quiet pride carrying zero dread into the final forty-eight hours"},
                    "needs": ["Help keep Gregory Novak steady at Sunday's 2:30 PM Copley war council"],
                    "intentions": "Attend Sunday's 2:30 PM Boston Public Library Civic Annex session beside Konrad.",
                    "internal_monologue": "Neutral-Access signed in ink, Alcott moving to strike Osei's audit, and Novak staring down Monday at six PM. Forty-eight hours to Moakley.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath braced for Moakley Courtroom Twelve.",
                    "whole_life_pressure": "Filing Massachusetts's opposition to Alcott's Motion to Strike with Assistant AG Walsh by 6:00 PM tonight.",
                    "sensory_perceptions": {"sight": "Blue-ribboned Neutral-Access Rule flat on oak", "hearing": "Claire summarizing Holdings' Monday 6:00 PM squeeze", "touch_and_kinesthetics": "Leather briefcase weighted with sworn affidavits", "smell": "Dark coffee", "taste": "Strong black coffee"},
                    "triggered_memories": ["Beat 216 watching Judge Cho cut straight through Northstar's ERISA motion in ten minutes"],
                    "emotions": {"surface_emotion": "flinty veteran focus", "hidden_underlying_emotion": "fierce protective anger at Holdings squeezing Merrimack Valley's clock to Monday 6:00 PM"},
                    "needs": ["File Walsh's opposition brief tonight and align Castellano and Novak at Copley tomorrow"],
                    "intentions": "Return to Boston with Catherine Walsh to file the opposition brief against Alcott's strike motion.",
                    "internal_monologue": "Six PM Monday on Novak's twenty-eight million. That means Monday morning in Courtroom Twelve, Catherine and I force Judge Takahashi to look straight at Northstar's truncated math before lunch.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule locking onto Monday's synchronized timetable.",
                    "whole_life_pressure": "Coordinating both hospital CEOs for Sunday 2:30 PM at Boston Public Library.",
                    "sensory_perceptions": {"sight": "Novak's forwarded 7:45 AM Holdings notice on her tablet", "hearing": "Arthur confirming Tobias remains 100% zero-contact in Burlington", "touch_and_kinesthetics": "Tablet edge cold in her palm", "smell": "Coffee and wet Cambridge brick", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 175 Senate Rule XXII compressing Washington's vote onto one morning"],
                    "emotions": {"surface_emotion": "razor 48-hour countdown urgency", "hidden_underlying_emotion": "steely confidence that vendor-neutral access beats Alcott on law"},
                    "needs": ["Keep Novak steady tomorrow afternoon and deliver clean zero-PII amicus binders for Monday 9:30 AM"],
                    "intentions": "Convene Sunday 2:30 PM war council at Boston Public Library Civic Annex.",
                    "internal_monologue": "Holdings accelerated Merrimack's clock to Monday six PM precisely because they know Delgado's Neutral-Access Rule just killed Alcott's coercion argument.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp statistical precision linking Osei's 61,000-row catch to Massachusetts's sworn hospital records.",
                    "whole_life_pressure": "Preparing unified zero-PII summary tables for Sunday's Copley war council.",
                    "sensory_perceptions": {"sight": "Baystate 14.6% and Merrimack 13.1% folders stacked beside Osei's memo", "hearing": "Delgado's brisk coffee-cup clink", "touch_and_kinesthetics": "Warm mug in both hands", "smell": "Dark Sumatran roast", "taste": "Clean roast"},
                    "triggered_memories": ["Beat 186 standing in Boston Public Library's Civic Annex before dawn breaking Brussels 8-to-7"],
                    "emotions": {"surface_emotion": "focused calm speed", "hidden_underlying_emotion": "quiet pride that four cities stay humming cleanly at 79.5% through all of this"},
                    "needs": ["Cross-index Osei's 61,000-row catch cleanly for Assistant AG Walsh's opposition brief today"],
                    "intentions": "Deliver the zero-PII reconciliation index to Walsh and meet everyone at Copley Sunday at 2:30 PM.",
                    "internal_monologue": "Alcott wants to strike Osei's audit as academic commentary because it exposes the exact same denominator distortion inside Northstar's Amended CMS filing.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause staying cool and razor-sharp ahead of Monday 2:00 PM.",
                    "whole_life_pressure": "Preparing rapid diagnostic scripts in case Ferrara drops a last-minute counter-appendix Monday afternoon.",
                    "sensory_perceptions": {"sight": "Her laptop screen showing 21,800 Six-University open audit downloads", "hearing": "Gert's dry Montpelier chuckle over speaker", "touch_and_kinesthetics": "Pen balanced light between her fingers", "smell": "Dark roast coffee", "taste": "Sharp black coffee"},
                    "triggered_memories": ["Beat 234 Patricia Brennan silencing Ferrara on truncation bias"],
                    "emotions": {"surface_emotion": "icy poised anticipation", "hidden_underlying_emotion": "fierce certainty that Ferrara cannot square an untruncated five-state sample with page 22"},
                    "needs": ["Prepare rapid verification scripts for whatever Ferrara delivers Monday at 2:00 PM"],
                    "intentions": "Join Sunday's 2:30 PM Copley war council and audit every equation ahead of Monday.",
                    "internal_monologue": "Wait until Monday afternoon when Ferrara has to show untruncated shift-worker rows to Samuel Osei AND face Judge Takahashi on the exact same morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "trg_second_hospital_stabilization_oath straining under Holdings' brutal Monday 6:00 PM acceleration.",
                    "whole_life_pressure": "Board chair demanding emergency Sunday evening teleconference in Lowell.",
                    "sensory_perceptions": {"sight": "Holdings' red-stamped Monday 6:00 PM acceleration letter glaring across his desk", "hearing": "Quiet Saturday rain along Merrimack Valley's roof", "touch_and_kinesthetics": "Cold coffee mug gripped hard", "smell": "Antiseptic corridor air", "taste": "Dry bitter roast"},
                    "triggered_memories": ["Beat 231 warning Martha Delgado his duty to nine hundred nurses leaves zero room for judicial delay"],
                    "emotions": {"surface_emotion": "seething executive pressure", "hidden_underlying_emotion": "cold terror that Judge Takahashi takes Monday morning under advisement while Holdings pulls the plug at 6:00 PM"},
                    "needs": ["Hear straight from Delgado and Walsh at Sunday 2:30 PM Copley how Massachusetts forces a Monday ruling before 6:00 PM"],
                    "intentions": "Drive straight into Boston Public Library Civic Annex Sunday at 2:30 PM and demand concrete answers.",
                    "internal_monologue": "Six PM Monday night. If Judge Takahashi says 'taken under advisement' at eleven AM, Northstar Holdings freezes twenty-eight million dollars before dinner. Tomorrow at Copley, Martha Delgado had better have an answer.",
                    "offscreen_activity": "Confers anxiously with Merrimack Valley's CFO over Holdings' Monday 6:00 PM acceleration notice ahead of Sunday's 2:30 PM Copley war council.",
                },
            ],
        },
        "screenplay_beat": {"script": s236},
        "player_handoff": {
            "active_dilemma": "Delgado locked Governor's budget counsel's signature on the vendor-neutral Chapter 176J Stabilization Rule, yet Alcott moved to strike Osei's audit and Holdings accelerated Merrimack Valley's $28M credit axe straight to Monday 6:00 PM.",
            "prompt": "Take your compliant seat six feet back along the stone sill of Boston Public Library's Civic Annex Sunday at 2:30 PM as Gregory Novak, Victor Castellano, Delgado, Claire, Rachel, Nora, and Miriam lock Monday's synchronized battle plan.",
        },
    }))

    return beats


def build_beats_237_to_240() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 237-240 (Sunday Mar 28 -> Monday Mar 29 Midday Cliffhanger)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 237: Sun Mar 28, 2027 - 2:30 PM | Boston Public Library Civic Annex | "The Neutrality Clause"
    # =========================================================================
    p237 = (
        "Advancing thirty hours and fifteen minutes into crisp, wind-swept Sunday afternoon at 2:30 PM, "
        "March twenty-eighth inside Boston Public Library's green-lamped Civic Annex overlooking Copley Square, "
        "I honor my intact October 2028 Bern censure strictly by taking my silent seat six full feet back "
        "along the cold stone windowsill beside my self-paid T receipt and closed Section Four-Point-Three "
        "erratum so zero federal litigation or hospital consulting crosses my rail. Listening completely still "
        "as Merrimack Valley CEO Gregory Novak vents raw executive fury over Northstar Holdings accelerating "
        "his twenty-eight-million-dollar credit freeze straight onto Monday at six PM, I watch Chief Examiner "
        "Martha Delgado, Assistant AG Catherine Walsh, Victor Castellano, Claire Hargrove, Dr. Rachel Solis, "
        "Dr. Nora Lindholm, and wholly trigger-free Miriam lock both Monday arenas into one disciplined timetable."
    )
    s237 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON",
        "",
        "Bright March sun cuts through arched Copley windows onto green bankers' lamps. Konrad sits silent six full feet back along the stone sill beside his Bern slip as Gregory Novak slams Holdings' Monday 6:00 PM acceleration letter flat onto oak opposite Martha Delgado, Catherine Walsh, Victor Castellano, Claire, Rachel, Nora, and Miriam. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_public_library_annex",
            magnitude=25,
            changes={
                "lighting": "bright_sunday_afternoon_march_sun_across_green_bankers_lamps",
                "atmosphere": "high_voltage_eve_of_monday_twin_front_war_council",
            },
            cause="All Boston and Cambridge principals convene at Copley Square nineteen hours before Moakley Courthouse opens",
        ),
        "",
        "GREGORY NOVAK",
        "Quit waving your neat vendor-neutral rule across oak for ten seconds, Claire and Rachel, and read the timestamp at the bottom of Holdings' fax! MONDAY, MARCH TWENTY-NINTH AT SIX-ZERO-ZERO PM! Not Wednesday March thirty-first! Nine hours after Judge Robert Takahashi bangs his gavel tomorrow morning!",
        "You lawyers all love saying 'we have a strong appellate posture'! Well, if Judge Takahashi listens politely tomorrow at nine-thirty and says 'taken under advisement, written opinion Thursday,' Northstar Holdings pulls my twenty-eight-million-dollar credit line at six o'clock Monday night and nine hundred Merrimack Valley nurses walk into Tuesday morning with frozen hospital payroll! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gregory_novak",
            magnitude=25,
            changes={
                "emotional": "seething_executive_pressure -> raw_cornered_fiduciary_fury",
            },
            cause="Novak confronts the team sharply over the lethal danger of a routine judicial advisement delay before 6:00 PM Monday",
        ),
        "",
        "CATHERINE WALSH",
        "Fair hit, Mr. Novak, and I am NOT selling you appellate slogans! Because Holdings served that Monday six PM acceleration letter in writing, I filed an emergency Cross-Motion for Same-Day Bench Disposition with Judge Takahashi's clerk at noon today, attaching Holdings' own fax as proof of imminent irreparable harm! And remember: under Martha's signed Neutral-Access Chapter One-Seventy-Six-J Rule, Massachusetts's stabilization backstop stands legally EFFECTIVE RIGHT NOW unless Judge Takahashi explicitly enjoins it!",
        "",
        "MARTHA DELGADO",
        "Hold steady, Greg. Tomorrow at nine-thirty in Moakley Courtroom Twelve, Catherine puts BOTH Baystate's fourteen-point-six-percent ER ledger AND your thirteen-point-one-percent Lowell ledger right beside Professor Osei's sixty-one-thousand-row truncation audit! Once Judge Takahashi sees Northstar deleted sixty-one thousand shift workers out of its own five-state file, Steven Alcott's ERISA injunction collapses before afternoon! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gregory_novak",
            magnitude=25,
            changes={
                "emotional": "raw_cornered_fiduciary_fury -> grim_steady_trial_resolve",
            },
            cause="Walsh's emergency same-day bench motion and Delgado's already-effective Neutral-Access Rule restore Novak's footing for Monday",
        ),
        "",
        "VICTOR CASTELLANO",
        "I am sitting right beside you in row one tomorrow at nine-thirty, Greg, carrying Baystate's sworn binder, and my March thirty-first stop-loss cliff rides on the exact same gavel. Neither of us blinks in front of Julian Ferrara.",
        "",
        "NORA",
        "And while Claire, Rachel, Victor, Greg, Martha, and Catherine hold Moakley Courthouse through midday recess, at two PM sharp in Cambridge Professor Bernard Kowalczyk, Patricia Brennan, Evelyn Park, and MIT Verifier Samuel Osei open our final three-hour NEUP Open Named Peer-Review Forum closing at five PM! If Julian Ferrara fails to hand Osei an untruncated five-state run reconciling page twenty-two, his forty-page rebuttal dies in daylight right as Judge Takahashi finishes Boston!",
        "",
        "MIRIAM",
        "Nine-thirty sharp at Moakley Courtroom Twelve, two PM sharp in Cambridge, six PM on Merrimack's corridor, and Tobias staying completely unreachable inside Judge Morales's First Circuit firewall! Rest tonight, everyone; tomorrow morning every single card lands face-up in Boston.",
    ])
    beats.append((p237, {
        "turn_metadata": {
            "beat_id": 237,
            "scene_title": "The Neutrality Clause",
            "location_id": "loc_boston_public_library_annex",
            "in_world_timestamp": "2027-03-28T14:30:00Z",
            "in_world_day_label": "Sunday, Mar 28, 2027 - 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "30 hours 15 minutes",
            "calendar_check": "Advances monotonically +30h 15m from Beat 236 (Sat Mar 27 8:15 AM) to Sun Mar 28 2:30 PM.",
            "why_cut_here": "Cuts cleanly after Novak's sharp payroll eruption forces Walsh's same-day bench motion onto the table and locks Monday's exact synchronized hour-by-hour battle plan.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Delgado, Walsh, and Castellano need Gregory Novak to stay rock-solid for Monday 9:30 AM despite Holdings' 6:00 PM axe",
                    "what_if_they_fail": "Novak cracks Sunday night and settles privately with Holdings, cutting the legs out from under Massachusetts's two-hospital testimony",
                    "why_now": "Nineteen hours before Moakley Courtroom Twelve opens and twenty-seven hours before Holdings' 6:00 PM credit review",
                },
                "value_charge_flip": "coalition_cohesion: strained_by_6pm_clock -> locked_for_monday_dawn",
                "active_opposition_and_clock": "Monday 9:30 AM Moakley Federal Courthouse, Monday 2:00-5:00 PM NEUP Print Lock, Monday 6:00 PM Novak $28M axe, Wednesday March 31 Castellano $34M cliff.",
                "someone_behaves_badly": "Gregory Novak snaps fiercely at Claire and Rachel over lawyers talking 'appellate posture' while 900 nurses face a 6:00 PM Monday payroll freeze.",
            },
            "core_problem": "Even with a legally bulletproof Neutral-Access Rule, Holdings' Monday 6:00 PM acceleration weaponizes ordinary federal judicial delay against Novak's 900 nurses.",
            "pressure_and_dilemma": "Convince Judge Takahashi to rule from the bench Monday rather than taking the ERISA injunction under advisement, while simultaneously winning Osei's 2:00-5:00 PM Cambridge forum.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora aligns Cambridge's 2:00 PM closing forum straight onto Monday's unified timetable."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire absorbs Novak's blunt anger cleanly and locks zero-PII amicus binders for Moakley."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado anchors Novak with the already-effective Neutral-Access Stabilization Rule."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "firing", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano sits straight beside Novak pledging row-one solidarity ahead of both March 29 and March 31."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares NEUP's assembly chamber for Monday 2:00-5:00 PM."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak holds firm on Walsh's same-day bench disposition motion despite Monday's 6:00 PM sword."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "active_latent", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei's 61,000-row truncation audit stands ready to hit both Moakley Courthouse and Cambridge Monday."},
            ],
            "who_knows_what": {
                "npc_gregory_novak": {
                    "knows": ["Walsh filed an emergency Cross-Motion for Same-Day Bench Disposition citing Holdings' 6:00 PM fax", "Delgado's Neutral-Access Stabilization Rule is already effective unless enjoined", "Castellano sits beside him in row one at 9:30 AM"],
                    "falsely_believes": ["Monday's federal fight turns solely on ERISA Section 514 and Osei's audit without a fresh CMS Washington letter"],
                    "hides": ["Quiet gratitude toward Castellano for not leaving him to face Moakley alone"],
                    "must_not_know": ["That Ferrara is arranging a midday Washington CMS pass-through letter for Monday's recess"],
                    "nested_tom": ["Novak realizes Walsh and Delgado truly priced his nurses' survival into their federal strategy"],
                },
            },
            "cause_and_effect": "Beat 236 Holdings accelerating Novak's $28M clock to Monday 6:00 PM -> Because Walsh files an emergency Same-Day Bench Disposition motion backed by the already-effective Neutral-Access Rule -> Novak holds firm beside Castellano, locking both Boston federal court and Cambridge peer review onto Monday March 29.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_gregory_novak",
                    "obvious_cliche_reaction": "Calmly delivers an inspirational pep talk about fighting corporate greed.",
                    "original_chosen_reaction": "Snaps bitterly at the lawyers for talking appellate posture while a routine judicial advisement delay would freeze 900 nurses' paychecks at 6:00 PM Monday, settling only when Walsh proves she filed an emergency Same-Day Bench motion.",
                    "new_light_reframe": "Keeps hospital leadership sharply pragmatic and grounds Monday's courtroom pacing in a real procedural clock.",
                    "voice_fingerprint_check": "Blunt stressed hospital CEO voice ('taken under advisement, written opinion Thursday', 'frozen hospital payroll').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, still compliance six full feet back along the stone sill honoring October 2028 completely.",
                    "whole_life_pressure": "Nineteen hours until Moakley Courtroom Twelve and twenty-three and a half hours until NEUP's final open-forum session.",
                    "sensory_perceptions": {"sight": "Green bankers' lamps gleaming over stacked federal binders and Novak's clenched shoulders easing slightly", "hearing": "Walsh's crisp appellate cadence calming Novak's storm", "touch_and_kinesthetics": "Cold granite sill beneath folded wool coat and intact Bern slip", "smell": "Old library stacks and spring rain", "taste": "Clean air"},
                    "triggered_memories": ["Beat 107 sitting six feet back on this exact stone sill during Dorchester's midnight billing crisis"],
                    "emotions": {"surface_emotion": "austere watchful steadiness", "hidden_underlying_emotion": "deep quiet pride watching this coalition hold without a single covert cue"},
                    "needs": ["Keep his unpaid author rail spotless through Monday's twin gauntlets"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "trg_second_hospital_stabilization_oath holding firm under immense $28M stress.",
                    "whole_life_pressure": "Calling his Lowell board chair at 5:00 PM to confirm Walsh's same-day bench motion.",
                    "sensory_perceptions": {"sight": "Walsh's freshly stamped same-day bench motion resting beside Delgado's signed Neutral-Access Rule", "hearing": "Castellano pledging row one beside him", "touch_and_kinesthetics": "Heavy palm uncurling slowly off Holdings' fax", "smell": "Library oak", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 231 capping his fountain pen in Lowell"],
                    "emotions": {"surface_emotion": "grim steady trial resolve", "hidden_underlying_emotion": "still tight dread over Monday's 6:00 PM clock balanced by real trust in Walsh and Delgado"},
                    "needs": ["Deliver unshakable sworn ER testimony before Judge Takahashi tomorrow at 9:30 AM"],
                    "intentions": "Review Merrimack Valley's 13.1% Q4 ER binder tonight and appear at Moakley Courtroom Twelve at 9:00 AM sharp.",
                    "internal_monologue": "An emergency same-day bench motion and an already-effective Neutral-Access Rule. Fine. Tomorrow morning at nine-thirty, Victor and I put twenty-seven percent combined ER spikes straight onto Judge Takahashi's desk.",
                },
                {
                    "character_id": "npc_catherine_walsh",
                    "entity_type": "human",
                    "unconscious_effects": "Razor federal-appellate preparation meeting Novak's real urgency squarely.",
                    "whole_life_pressure": "Final oral-argument rehearsal tonight ahead of Judge Takahashi's famously sharp questioning.",
                    "sensory_perceptions": {"sight": "Novak's jaw loosening slightly as he reads her cross-motion stamp", "hearing": "Nora mapping Cambridge's afternoon close cleanly", "touch_and_kinesthetics": "Tab dividers brisk under her thumb", "smell": "Fresh court paper", "taste": "Black espresso"},
                    "triggered_memories": ["Judge Robert Takahashi cutting off unprepared counsel within ninety seconds in a prior First Circuit case"],
                    "emotions": {"surface_emotion": "surgical courtroom command", "hidden_underlying_emotion": "sharp respect for Novak calling out the advisement trap before tomorrow"},
                    "needs": ["Keep Judge Takahashi focused on Rutledge, Neutral-Access solvency, and Northstar's 61,000 truncated shift workers"],
                    "intentions": "Finalize oral argument tabs tonight and open strong at 9:30 AM in Courtroom Twelve.",
                    "internal_monologue": "Judge Takahashi hates bluster and loves primary numbers. Tomorrow morning we hand him vendor-neutral solvency law, two sworn hospital CEOs, and sixty-one thousand truncated shift workers.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath steady as granite heading into Monday.",
                    "whole_life_pressure": "Confirming DOI's May 1 Health Connector certification stay logs before 8:00 AM Monday.",
                    "sensory_perceptions": {"sight": "Two hospital CEOs seated shoulder to shoulder under green lamps", "hearing": "Walsh laying out same-day bench mechanics cleanly", "touch_and_kinesthetics": "Spectacles resting cool on her bridge", "smell": "Paper and strong coffee", "taste": "Dry roast"},
                    "triggered_memories": ["Beat 196 snapping Claire's utility binder shut before they found Chapter 176J Section 6(b) together"],
                    "emotions": {"surface_emotion": "flinty calm command", "hidden_underlying_emotion": "quiet pride in the coalition forged across State Street, Springfield, and Lowell"},
                    "needs": ["Stand rock-solid under Judge Takahashi's sharpest questions tomorrow morning"],
                    "intentions": "Prepare her sworn DOI testimony tonight for 9:30 AM Monday.",
                    "internal_monologue": "Three weeks ago I threw Claire Hargrove's utility binder off my desk. Tomorrow morning we walk into federal court side by side with two hospital CEOs and a Neutral-Access Rule.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule wholly disciplined and unruffled under Novak's sharp snap.",
                    "whole_life_pressure": "Confirming four-city Open Utility Board operations stay smooth while she spends Monday at Moakley Courthouse.",
                    "sensory_perceptions": {"sight": "Rachel passing clean color-coded tabs to Walsh", "hearing": "Miriam reminding the room that Tobias stays completely clear of federal dockets", "touch_and_kinesthetics": "Smooth linen folder held steady", "smell": "Library dust and tea", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 180 watching sixty senators strip Section 914 cleanly on open proof"],
                    "emotions": {"surface_emotion": "composed seasoned poise", "hidden_underlying_emotion": "deep calm knowing every lawful stone has been set straight"},
                    "needs": ["Deliver spotless zero-PII amicus exhibits tomorrow morning at Moakley Courthouse"],
                    "intentions": "Walk through Moakley security at 8:45 AM Monday alongside Delgado, Walsh, Rachel, Castellano, and Novak.",
                    "internal_monologue": "Novak snapped because nine hundred real families depend on him. Now he has Walsh's same-day motion and Martha's signed rule. Tomorrow morning we finish what we started in January.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; calm luminous focus anchoring the room before Monday.",
                    "whole_life_pressure": "None on Stowe; wholly present for Konrad, Nora, and Boston's Monday reckoning.",
                    "sensory_perceptions": {"sight": "Konrad sitting quietly six feet back on the stone sill with zero ego", "hearing": "Nora lining up Cambridge's 2:00 PM close crisply", "touch_and_kinesthetics": "Warm wool sleeves folded on oak", "smell": "Old books and March breeze", "taste": "Clean air"},
                    "triggered_memories": ["Beat 186 sitting beside Konrad on this exact Copley windowsill pre-dawn"],
                    "emotions": {"surface_emotion": "serene clear readiness", "hidden_underlying_emotion": "quiet pride in every person around this oak table"},
                    "needs": ["Return to Cambridge with Konrad and Nora for one quiet eve-of-battle evening"],
                    "intentions": "Head back across the river with Konrad and Nora for Sunday supper and rest.",
                    "internal_monologue": "Nine-thirty Moakley, two PM Cambridge, six PM Lowell. Every person at this table chose the room freely. Let Monday come.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Absolute zero-contact First Circuit judicial ethics discipline under Judge Morales.",
                    "whole_life_pressure": "Reviewing Monday morning's unrelated Vermont criminal-procedure appellate calendar in Burlington.",
                    "sensory_perceptions": {"sight": "Burlington sunset over Lake Champlain", "hearing": "Quiet apartment radiator", "touch_and_kinesthetics": "Law clerk binder flat on desk", "smell": "Roasted coffee", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 217 locking absolute zero contact the moment Northstar entered U.S. District Court"],
                    "emotions": {"surface_emotion": "calm principled stillness", "hidden_underlying_emotion": "quiet unspoken pride in his friends down in Boston"},
                    "needs": ["Keep his federal clerkship firewall 100% unblemished through tomorrow's Moakley hearing"],
                    "intentions": "Remain strictly zero-contact on all Boston and health-law matters.",
                    "internal_monologue": "Tomorrow is March twenty-ninth in Boston, and Judge Morales's First Circuit firewall has not had a single mark on it. Trust them to carry the room.",
                    "offscreen_activity": "Prepares unrelated Vermont appellate briefs in Burlington maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s237},
        "player_handoff": {
            "active_dilemma": "Walsh's Same-Day Bench motion and Delgado's already-effective Neutral-Access Rule steadied Gregory Novak ahead of Holdings' Monday 6:00 PM axe, locking both Moakley Courthouse (9:30 AM) and NEUP (2:00-5:00 PM) onto tomorrow's timetable.",
            "prompt": "Return across the Charles River to the quiet Cambridge guesthouse parlor Sunday night at 8:15 PM with Nora, Miriam, and Prof. Gert on speaker on the eve of Monday, March 29.",
        },
    }))

    # =========================================================================
    # BEAT 238: Sun Mar 28, 2027 - 8:15 PM | Cambridge Guesthouse Parlor | "The Quiet Before Nine-Thirty"
    # =========================================================================
    p238 = (
        "Advancing five hours and forty-five minutes into hushed Sunday evening at 8:15 PM inside our "
        "lamp-lit Cambridge guesthouse parlor thirteen hours before Moakley Federal Courthouse opens, I brew "
        "three plain mugs of herbal tea and lay Beat Sixteen's creased white index card cleanly beside "
        "Miriam's stamped Stowe dissertation receipt, my intact October 2028 Bern censure slip (eighteen and "
        "a half honest months remaining, one hundred percent pre-October-2028 press royalties escrowed), and "
        "my MIT-verified Section Four-Point-Three erratum. Listening quietly as Prof. Gert checks in briefly "
        "from Montpelier and Dr. Nora Lindholm closes her final four-decimal diagnostic script for tomorrow "
        "afternoon's NEUP forum, I ask Nora softly without a single grand speech how this room feels compared "
        "to the rainy October library table where all three of us first met."
    )
    s238 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - NIGHT",
        "",
        "Amber light warms Beat Sixteen's card, Miriam's Stowe receipt, and Konrad's Bern slip beside Prof. Gert on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse_parlor",
            magnitude=25,
            changes={
                "lighting": "warm_amber_evening_lamp_against_dark_march_panes",
                "atmosphere": "still_unvarnished_eve_of_march_29_reckoning",
            },
            cause="Quiet Sunday evening pause thirteen hours before Season 4's twin March 29 clocks open",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Two minutes flat from Montpelier, everyone, before Ruth pulls the kettle off the stove! First, our honest balance sheet stands clean tonight: pension still permanently gone, Amherst's two deferred fellows still honestly bridged to autumn, Konrad's Bern order and Alder Ridge ban honored to the inch, AND Tobias Marsh keeping Judge Morales's First Circuit firewall one hundred percent spotless in Burlington!",
        "Second, I double-checked the Federal Register before supper: Northstar filed ZERO new CMS corrections over the weekend. Wait until Judge Robert Takahashi hears tomorrow morning that sixty-one thousand deleted shift workers sit straight underneath Equation Four! Sleep six real hours, all three of you; I will keep Montpelier's terminal awake from seven sharp. Good night! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "emotional": "dry_archival_satisfaction -> warm_granite_eve_of_trial_pride",
            },
            cause="Prof. Gert closes out the Sunday eve check-in honoring every permanent cost and Tobias's spotless zero-contact wall",
        ),
        "",
        "The speaker clicks off. Nora shuts her laptop with a dry smile.",
        "",
        "NORA",
        "You really want to compare tonight to October fifteenth in that rainy seminar library, Konrad? Five months ago I walked in furious over a sticky note, stole a sip straight out of Miriam's dark Sumatran coffee mug out of pure spite, and chased an eighteen-hour parlor wager just to prove I could read a room!",
        "Tonight I hold an NDA-free Six-University Lectureship, twenty-two thousand public audit downloads, and a heteroskedastic Wald test that made Patricia Brennan tell Julian Ferrara truncation bias is not an opinion. Zero parlor cues, zero bought chairs, and for the first time in my life the room does NOT feel empty after the hand closes. Get some real sleep, you two; eight-forty-five sharp at Moakley security tomorrow! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "icy_poised_anticipation -> warm_unarmored_scholarly_completeness",
            },
            cause="Nora reflects cleanly on her Beat 1-to-Beat 238 transformation from hollow status wagers to sovereign craft",
        ),
        "",
        "The latch clicks shut behind Nora. Miriam touches Beat Sixteen's card softly.",
        "",
        "MIRIAM",
        "Listen to what Nora just said walking out that door: the room does not feel empty anymore. Ninety percent of every institution still runs on gravity, hidden denominators, and polite pressure, Konrad. Tomorrow at nine-thirty in Moakley Courtroom Twelve, and tomorrow at two PM in Cambridge, we find out how far the remaining ten percent carries both rooms in daylight. Turn off the parlor lamp; tomorrow starts early.",
    ])
    beats.append((p238, {
        "turn_metadata": {
            "beat_id": 238,
            "scene_title": "The Quiet Before Nine-Thirty",
            "location_id": "loc_cambridge_guesthouse_parlor",
            "in_world_timestamp": "2027-03-28T20:15:00Z",
            "in_world_day_label": "Sunday, Mar 28, 2027 - 8:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h 45m from Beat 237 (Sun Mar 28 2:30 PM) to Sun Mar 28 8:15 PM.",
            "why_cut_here": "Cuts on Miriam's luminous Beat 1 callback right before jumping cleanly across Sunday night straight into Monday 9:45 AM's opening salvo inside Moakley Federal Courthouse.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad, Miriam, and Nora want one honest, unvarnished moment of perspective before Monday's twin clocks drop",
                    "what_if_they_fail": "They enter Moakley Courthouse and NEUP tomorrow running on frantic exhaustion instead of clear purpose",
                    "why_now": "Eve of Monday March 29, thirteen hours before Judge Robert Takahashi takes the bench",
                },
                "value_charge_flip": "pre_battle_tension: frayed -> settled_lucid_resolve",
                "active_opposition_and_clock": "Monday 9:30 AM Moakley Federal Courthouse, Monday 2:00-5:00 PM NEUP Close, Monday 6:00 PM Novak $28M axe.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Measuring five months of genuine human growth against the brutal institutional stakes waiting thirteen hours away without indulging in premature celebration.",
            "pressure_and_dilemma": "Stay awake tweaking scripts out of fear of Ferrara's last move, OR trust five months of honest preparation and meet Monday morning clear-eyed.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora locks her four-decimal diagnostic suite cleanly for tomorrow's 2:00 PM NEUP closing forum."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire finishes her zero-PII Moakley amicus tabs in Boston tonight."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "active_latent", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado rehearses Neutral-Access Chapter 176J arguments with Assistant AG Walsh."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "active_latent", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano packs Baystate's sworn 14.6% Q4 ER binder in Springfield for his dawn drive."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares NEUP's assembly chamber for Monday's final three-hour session."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "active_latent", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak prepares Merrimack's sworn 13.1% Q4 ER ledger in Lowell staring down Monday 6:00 PM."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "active_latent", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei awaits Ferrara's untruncated Monday 2:00 PM submission."},
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Prof. Gert confirmed zero new CMS weekend filings on the Federal Register", "Her Beat 1 status hunger has matured cleanly into NDA-free craft", "Moakley security opens at 8:45 AM and NEUP final session opens at 2:00 PM"],
                    "falsely_believes": ["Ferrara will arrive at NEUP empty-handed after Osei caught the 61,000-row truncation"],
                    "hides": ["Genuine affection for Konrad and Miriam beneath her brisk economist humor"],
                    "must_not_know": ["That Ferrara is drafting a sealed 12-page Final Untruncated Counter-Appendix to drop at NEUP right before 2:00 PM Monday"],
                    "nested_tom": ["Nora knows Miriam and Konrad need quiet space together before tomorrow's dawn"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Her Stowe dissertation stands stamped and submitted", "Konrad's Bern slip, Beat 16's card, and his 0.84% erratum sit cleanly on oak"],
                    "falsely_believes": ["Monday's biggest danger is solely Judge Takahashi taking the motion under advisement"],
                    "hides": ["Nothing; completely steady beside Konrad"],
                    "must_not_know": ["That Steven Alcott and Ferrara are coordinating an emergency Washington CMS pass-through letter for Monday midday recess"],
                    "nested_tom": ["Miriam knows Nora's quiet Beat 1 callback meant more to Konrad than any applause ever could"],
                },
            },
            "cause_and_effect": "Beat 237 Copley war council -> Because Prof. Gert confirms the weekend docket and Nora voices her genuine Beat 1-to-Beat 238 transformation -> Konrad and Miriam enter Monday March 29's twin gauntlets wholly grounded and free of armor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Gives a teary speech declaring Konrad and Miriam her chosen family.",
                    "original_chosen_reaction": "Recalls stealing a sip of Miriam's dark Sumatran coffee out of spite in Beat 1 and dryly notes that for the first time in her life the room does not feel empty after the hand closes.",
                    "new_light_reframe": "Pays off Beat 2 and Beat 6's exact emotional question ('how quiet a room gets after you win') across 232 beats without sentimentality.",
                    "voice_fingerprint_check": "Sharp, unsentimental, dryly warm Nora Lindholm voice ('furious over a sticky note', 'the room does NOT feel empty after the hand closes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet equilibrium listening to Nora answer the exact question he posed in Beat 6 five months ago.",
                    "whole_life_pressure": "Early 7:30 AM departure tomorrow for Moakley Courthouse security.",
                    "sensory_perceptions": {"sight": "Beat 16's card, Miriam's Stowe receipt, his Bern slip, and his 0.84% erratum lined cleanly under amber light", "hearing": "Nora's dry laugh echoing softly down the hall as the latch clicks shut", "touch_and_kinesthetics": "Warm ceramic mug resting between steady palms", "smell": "Herbal tea and quiet wood", "taste": "Clean warm tea"},
                    "triggered_memories": ["Beat 6 asking Nora quietly whether winning Tobias's keycard left the room empty five minutes later"],
                    "emotions": {"surface_emotion": "settled lucid resolve", "hidden_underlying_emotion": "profound quiet gratitude hearing Nora truly free of hollow wagers"},
                    "needs": ["Rest cleanly beside Miriam and step into Moakley Courtroom Twelve at 9:30 AM sharp"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause completely integrated with mature, unbought scholarly craft.",
                    "whole_life_pressure": "Setting two alarms so she hits Moakley security at 8:45 AM sharp.",
                    "sensory_perceptions": {"sight": "Konrad's quiet smile when she mentions Beat 1's stolen coffee sip", "hearing": "Prof. Gert's dry Montpelier sign-off", "touch_and_kinesthetics": "Warm leather laptop sleeve tucked secure under her arm", "smell": "Herbal tea and cool March air on the landing", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 1 stealing a sip of Miriam's dark Sumatran coffee and calling it burnt around the edges"],
                    "emotions": {"surface_emotion": "warm unarmored completeness", "hidden_underlying_emotion": "fierce loyalty to the truth and the people who earned it cleanly"},
                    "needs": ["Get six hours of solid sleep and stand ready for Moakley at 9:30 AM and NEUP at 2:00 PM"],
                    "intentions": "Return to her Cambridge flat, sleep cleanly, and meet everyone at Moakley security at 8:45 AM.",
                    "internal_monologue": "Five months ago I stole a sip of Miriam's coffee to prove how clever I was. Tomorrow afternoon I watch Samuel Osei bury a sixty-one-thousand-row truncation scam. Good trade.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; calm luminous poise on the threshold of Monday March 29.",
                    "whole_life_pressure": "Setting morning dark Sumatran beans beside the kettle before bed.",
                    "sensory_perceptions": {"sight": "Nora stepping cleanly out with bright calm shoulders", "hearing": "Hushed Cambridge street outside the parlor glass", "touch_and_kinesthetics": "Warm fingertips touching the corner of Beat 16's creased card", "smell": "Herbal tea and cedar", "taste": "Clean tea"},
                    "triggered_memories": ["Beat 1 telling Konrad the remaining ten percent is noticing the gravity and deciding where to put your feet"],
                    "emotions": {"surface_emotion": "serene clear readiness", "hidden_underlying_emotion": "deep quiet love for Konrad and genuine pride in Nora"},
                    "needs": ["Rest well tonight and stand beside Konrad cleanly through Monday's twin gauntlets"],
                    "intentions": "Click off the parlor lamp and wake early for Moakley Courthouse.",
                    "internal_monologue": "Nora finally does not feel empty when the room goes quiet. Tomorrow morning Boston and Cambridge both open in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_robert_takahashi",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty-year federal judicial skepticism allergic to both corporate evasion and state overreach.",
                    "whole_life_pressure": "Reading both Steven Alcott's Motion to Strike and Catherine Walsh's Same-Day Bench Cross-Motion late Sunday night in chambers.",
                    "sensory_perceptions": {"sight": "Red-tabbed Rutledge citations beside Osei's 61,000-row truncation memo on his chambers desk", "hearing": "Boston Harbor foghorn distant past Moakley glass", "touch_and_kinesthetics": "Heavy fountain pen underlining column 19 twice", "smell": "Old federal reporters", "taste": "Green tea"},
                    "triggered_memories": ["Hearing a prior ERISA preemption case where a vendor hid aggregate cost transfers behind self-insured wrappers"],
                    "emotions": {"surface_emotion": "austere judicial sharpness", "hidden_underlying_emotion": "cold impatience with Northstar's attempt to strike a verified MIT audit of its own file"},
                    "needs": ["Grill BOTH sides mercilessly at 9:30 AM sharp and demand untruncated numbers before deciding"],
                    "intentions": "Press Walsh on Neutral-Access neutrality, take sworn ER testimony from both hospital CEOs, and confront Ferrara directly on truncation.",
                    "internal_monologue": "First I test whether Massachusetts's Neutral-Access Rule truly treats every hospital equally. Then Mr. Ferrara explains where sixty-one thousand shift workers went.",
                    "offscreen_activity": "Reviews all weekend briefs, Walsh's Same-Day Cross-Motion, and Osei's truncation audit in chambers at Moakley Federal Courthouse ahead of Monday 9:30 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s238},
        "player_handoff": {
            "active_dilemma": "Sunday night closes in calm clarity thirteen hours before Monday, March 29's twin reckoning: 9:30 AM before Judge Robert Takahashi at Moakley Federal Courthouse, 2:00-5:00 PM at NEUP, and 6:00 PM on Novak's $28M stop-loss axe.",
            "prompt": "Pass through security into Judge Robert Takahashi's harbor-view Moakley Federal Courtroom Twelve Monday morning at 9:45 AM, taking your silent seat behind the public gallery rail as the opening salvo of Monday March 29 explodes.",
        },
    }))

    # =========================================================================
    # BEAT 239: Mon Mar 29, 2027 - 9:45 AM | Moakley Federal Courtroom 12 | "Moakley Courtroom Twelve"
    # =========================================================================
    p239 = (
        "Advancing thirteen hours and thirty minutes into blinding harbor sunlight at 9:45 AM Monday, March "
        "twenty-ninth inside U.S. District Judge Robert Takahashi's soaring Courtroom Twelve at Boston's "
        "Moakley Federal Courthouse, I keep my wool coat folded across my knees and sit completely silent "
        "behind the rear wooden public gallery rail beside wholly trigger-free Miriam and Dr. Nora Lindholm "
        "with my intact October 2028 Bern censure slip flat inside my breast pocket (honoring both Bern's "
        "unpaid author rail and Tobias Marsh's absolute zero-contact First Circuit isolation). Watching "
        "Northstar federal ERISA litigator Steven Alcott press Commonwealth Metro Health's nine-million-dollar "
        "affidavit and his Motion to Strike Osei's audit while Judge Takahashi slices straight through BOTH "
        "counsel tables, I stay stone-still as Assistant AG Catherine Walsh, Chief Examiner Martha Delgado, "
        "Victor Castellano, and Gregory Novak answer on sworn federal record and Takahashi turns his razor "
        "gaze directly onto Julian Ferrara."
    )
    s239 = "\n".join([
        "INT. MOAKLEY U.S. DISTRICT COURTHOUSE COURTROOM 12 - MORNING",
        "",
        "Harbor sun crosses pale oak. Konrad, Miriam, and Nora watch behind the rail as Judge Robert Takahashi cuts off Steven Alcott before Walsh, Delgado, Claire, Rachel, Castellano, Novak, and Ferrara. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_moakley_federal_courtroom",
            magnitude=50,
            changes={
                "lighting": "blinding_march_29_boston_harbor_sunlight_across_federal_oak",
                "atmosphere": "razor_high_iq_federal_erisa_opening_salvo",
                "access_security": "public_us_district_court_gallery_strictly_outside_tobias_first_circuit_firewall",
            },
            cause="Monday March 29 federal ERISA/CMS 1332 showdown opens in Moakley Courtroom Twelve before Judge Robert Takahashi",
        )
        + " "
        + sc(
            layer="W",
            entity_type="person_or_agent",
            entity_id="npc_robert_takahashi",
            magnitude=50,
            changes={
                "location": "moakley_federal_courtroom",
                "age": 62,
                "role": "us_district_judge_district_of_massachusetts",
                "emotional": "austere_judicial_sharpness -> incisive_skeptical_command",
            },
            cause="Judge Robert Takahashi presides over Northstar's ERISA injunction and Massachusetts's Same-Day Cross-Motion",
        ),
        "",
        "STEVEN ALCOTT",
        "Your Honor, Commonwealth Metro Health's sworn affidavit confirms Massachusetts's freeze threatens immediate market disruption across employer-bridge stop-loss plans! Even rewritten Friday night, Chief Examiner Delgado's Chapter One-Seventy-Six-J Stabilization Pool distorts federally protected ERISA reinsurance pricing! We urge the Court to strike Professor Osei's unverified Cambridge commentary and enjoin Massachusetts's May first freeze immediately! "
        + sc(
            layer="W",
            entity_type="person_or_agent",
            entity_id="npc_steven_alcott",
            magnitude=50,
            changes={
                "location": "moakley_federal_courtroom",
                "age": 53,
                "role": "northstar_federal_erisa_appellate_counsel",
                "emotional": "crisp_appellate_aggression -> taut_pressed_defense",
            },
            cause="Federal ERISA litigator Steven Alcott presses Commonwealth Metro's affidavit and his Motion to Strike before Judge Takahashi",
        ),
        "",
        "JUDGE ROBERT TAKAHASHI",
        "Sit down, Mr. Alcott; first let me grill the Commonwealth just as hard! Ms. Walsh and Chief Examiner Delgado, look me in the eye: if Commonwealth Metro Health applied for your Neutral-Access Chapter One-Seventy-Six-J Stabilization Pool tomorrow morning while KEEPING Northstar's adherence rider intact, would Massachusetts fund their audited uncompensated ER losses over twelve million on identical terms? Yes or no!",
        "",
        "MARTHA DELGADO",
        "Unqualified YES under oath, Your Honor! Strictly vendor-neutral audited uncompensated ER metrics under Rutledge versus PCMA, zero benefit-design coercion! And with the Court's leave, Massachusetts enters sworn zero-PII adult ER ledgers from TWO safety-net hospital networks breaking Northstar's cartel right here in row one: Baystate CEO Victor Castellano documenting a fourteen-point-six-percent Quarter Four shift-worker ER surge, AND Merrimack Valley CEO Gregory Novak documenting a thirteen-point-one-percent surge while staring down Holdings' accelerated six PM credit freeze tonight! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_second_hospital_stabilization_oath",
            trigger_id="trg_second_hospital_stabilization_oath",
            targets=["npc_gregory_novak"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "novak_sworn_13_1_percent_er_ledger_entered_before_judge_takahashi_facing_6pm_holdings_clock",
            },
            cause="Gregory Novak enters Merrimack Valley's sworn 13.1% Q4 ER ledger onto Judge Takahashi's federal docket beside Baystate",
        ),
        "",
        "Novak confirms his sworn binder beside Castellano. Takahashi taps Alcott's motion and turns onto Ferrara.",
        "",
        "JUDGE ROBERT TAKAHASHI",
        "Northstar's Motion to Strike is DENIED! Professor Samuel Osei's audit examined Northstar's OWN five-state file! Mr. Ferrara, step to the lectern: your Amended CMS Thirteen-Thirty-Two Supplement filed Tuesday relies verbatim on Equation Four's symmetric shift-worker elasticity while TWO Massachusetts hospitals swear adult ER admissions surged thirteen to fourteen percent AND an independent MIT biostatistician caught your preprocessing script deleting SIXTY-ONE THOUSAND two-quarter non-responders!",
        "This Court will NOT take a six PM hospital payroll axe under advisement blindly! We recess until ONE-THIRTY PM SHARP! At one-thirty, Mr. Ferrara, you place Northstar's UNTRUNCATED zero-PII shift-work ER-versus-copay reconciliation onto my bench, OR I enter an immediate bench order denying your ERISA injunction under Rutledge and referring CMS Appendix C to Washington! Recessed until one-thirty! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=50,
            changes={
                "emotional": "icy_operational_urgency -> razor_cornered_endgame_intensity",
                "knowledge_gained": "judge_takahashi_denied_motion_to_strike_and_ordered_130pm_untruncated_reconciliation_or_immediate_bench_denial",
            },
            cause="Judge Takahashi denies Alcott's Motion to Strike and sets a brutal 1:30 PM untruncated proof ultimatum",
        ),
    ])
    beats.append((p239, {
        "turn_metadata": {
            "beat_id": 239,
            "scene_title": "Moakley Courtroom Twelve",
            "location_id": "loc_moakley_federal_courtroom",
            "in_world_timestamp": "2027-03-29T09:45:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 9:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 30 minutes",
            "calendar_check": "Advances monotonically +13h 30m from Beat 238 (Sun Mar 28 8:15 PM) to Mon Mar 29 9:45 AM.",
            "why_cut_here": "Cuts on Judge Takahashi's thunderous 1:30 PM midday ultimatum: Motion to Strike DENIED, Neutral-Access Rule survives Takahashi's fiercest Rutledge test, BOTH Baystate and Merrimack Valley enter sworn federal ledgers, and Ferrara faces immediate 1:30 PM bench denial unless he produces untruncated shift-work reconciliation.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Walsh, Delgado, Castellano, and Novak need Judge Takahashi to deny Alcott's Motion to Strike and force a same-day federal ruling before Holdings' 6:00 PM axe",
                    "what_if_they_fail": "Takahashi strikes Osei's audit or takes ERISA under advisement, letting Holdings freeze Merrimack Valley's $28M credit line at 6:00 PM",
                    "why_now": "Opening salvo of Monday, March 29 inside Moakley Courtroom Twelve",
                },
                "value_charge_flip": "federal_courtroom_control: contested -> locked_onto_130pm_untruncated_cliff",
                "active_opposition_and_clock": "Judge Takahashi's 1:30 PM untruncated bench ultimatum, Holdings' 6:00 PM credit freeze clock, and NEUP's 2:00 PM closing forum.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Judge Takahashi refuses to let either side hide behind rhetoric: he tests Massachusetts's vendor-neutrality under oath first, then pins Ferrara straight against his 61,000 deleted shift workers with a 1:30 PM bench deadline.",
            "pressure_and_dilemma": "Ferrara has less than four hours before 1:30 PM (and 2:00 PM in Cambridge) to play his final hidden federal and mathematical cards simultaneously.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora watches from behind the gallery rail as Osei's 61,000-row catch enters federal court cleanly."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire sits at amicus counsel table as zero-PII aggregate denominators defeat Alcott's Motion to Strike."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado answers Judge Takahashi's sharpest Rutledge neutrality test cleanly under oath."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "firing", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano sits row one supporting Baystate's sworn 14.6% Q4 ER ledger."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "active_latent", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares Cambridge's 2:00 PM assembly chamber across the river."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak rises cleanly entering Merrimack Valley's sworn 13.1% Q4 ER ledger onto federal record against his 6:00 PM clock."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "firing", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei's 61,000-row truncation audit survives Alcott's Motion to Strike and drives Takahashi's 1:30 PM ultimatum."},
            ],
            "who_knows_what": {
                "npc_robert_takahashi": {
                    "knows": ["Massachusetts's Neutral-Access Rule covers Commonwealth Metro identically on audited ER losses over $12M", "Both Baystate (14.6%) and Merrimack Valley (13.1%) swore Q4 shift-worker ER surges", "MIT Verifier Osei caught 61,000 truncated shift workers in Northstar's own five-state file"],
                    "falsely_believes": ["Northstar's only remaining choice at 1:30 PM is producing untruncated numbers or accepting bench denial"],
                    "hides": ["Cold judicial distaste for Holdings trying to rush a federal bench via a 6:00 PM hospital credit threat"],
                    "must_not_know": ["That Alcott is about to present an emergency Washington CMS subsidy pass-through hold letter right ahead of 1:30 PM"],
                    "nested_tom": ["Takahashi knows giving Ferrara until 1:30 PM makes any afternoon bench denial completely appeal-proof at the First Circuit"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Takahashi denied the Motion to Strike and set a 1:30 PM untruncated bench ultimatum", "NEUP's closing forum opens thirty minutes later at 2:00 PM in Cambridge"],
                    "falsely_believes": ["His emergency Washington CMS pass-through letter plus his sealed 12-page Final Untruncated Counter-Appendix delivered to NEUP can still split Monday afternoon in his favor"],
                    "hides": ["Razor-sharp adrenaline calculating two simultaneous last stands across both sides of the Charles River"],
                    "must_not_know": ["How fast Nora and Rachel can tear into his sealed 12-page Final Untruncated Counter-Appendix once Osei breaks its seal at 2:00 PM"],
                    "nested_tom": ["Ferrara knows this afternoon's four-hour window between 1:30 PM and 5:00 PM decides everything"],
                },
            },
            "cause_and_effect": "Beat 237 same-day bench motion + Neutral-Access Rule -> Because Delgado passes Judge Takahashi's Rutledge neutrality test and both hospital CEOs enter sworn ER surges alongside Osei's 61,000-row catch -> Judge Takahashi denies Alcott's Motion to Strike and orders a brutal 1:30 PM untruncated evidentiary showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_robert_takahashi",
                    "obvious_cliche_reaction": "Lectures Northstar emotionally about corporate greed and rules immediately without testing the Commonwealth.",
                    "original_chosen_reaction": "Grills Assistant AG Walsh and Delgado ruthlessly first on whether Commonwealth Metro gets identical Neutral-Access funding, THEN denies Alcott's Motion to Strike and sets an appeal-proof 1:30 PM untruncated proof ultimatum.",
                    "new_light_reframe": "Makes Judge Takahashi an authentic, formidable First Circuit-tier federal jurist while setting up an electrifying midday cliffhanger.",
                    "voice_fingerprint_check": "Crisp, unsentimental federal bench command ('first let me grill the Commonwealth just as hard', 'NOT take a six PM hospital payroll axe under advisement blindly').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Absolute silent stillness behind the public wooden rail honoring October 2028 and Tobias's First Circuit firewall completely.",
                    "whole_life_pressure": "Three and a half hours until 1:30 PM reconvenes and four hours until Cambridge's 2:00 PM NEUP closing session.",
                    "sensory_perceptions": {"sight": "Blinding Boston Harbor glare pouring past Judge Takahashi's raised bench onto Julian Ferrara's rigid shoulders", "hearing": "The crisp crack of Takahashi's gavel calling 'Recessed until one-thirty!'", "touch_and_kinesthetics": "Folded wool coat steady across his knees over his intact Bern slip", "smell": "Polished federal oak and harbor air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 179 sitting behind the Senate public gallery rail watching truth break an institutional lock without speaking one word"],
                    "emotions": {"surface_emotion": "austere electric vigilance", "hidden_underlying_emotion": "sharp anticipation knowing Julian Ferrara does not go down quietly during recess"},
                    "needs": ["Regroup cleanly in the harbor corridor during recess and prepare for Cambridge's 2:00 PM closing forum"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_robert_takahashi",
                    "entity_type": "human",
                    "unconscious_effects": "Strict federal judicial craft demanding appeal-proof evidentiary rigor from both counsel tables.",
                    "whole_life_pressure": "Drafting a clean bench order outline during midday recess ahead of 1:30 PM.",
                    "sensory_perceptions": {"sight": "Both hospital CEOs standing steady in row one without theatrics", "hearing": "Delgado's unqualified YES on Commonwealth Metro neutrality", "touch_and_kinesthetics": "Heavy wooden gavel rapping once on oak", "smell": "Courtroom wood polish", "taste": "Dry mouth"},
                    "triggered_memories": ["Rutledge v. PCMA's clean distinction between rate transparency and benefit coercion"],
                    "emotions": {"surface_emotion": "incisive skeptical command", "hidden_underlying_emotion": "cool judicial readiness to deny ERISA preemption cleanly at 1:30 PM if Ferrara cannot reconcile his truncated rows"},
                    "needs": ["Give Ferrara a scrupulously fair 1:30 PM opportunity to produce untruncated numbers so the record holds at the First Circuit"],
                    "intentions": "Retire to chambers until 1:30 PM sharp.",
                    "internal_monologue": "Massachusetts answered Neutral-Access cleanly under oath, and two safety-net CEOs backed an MIT truncation audit. One-thirty sharp, Mr. Ferrara: show me the untruncated rows or lose from the bench.",
                },
                {
                    "character_id": "npc_steven_alcott",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned appellate urgency pivoting instantly to Northstar's Washington CMS hold fallback.",
                    "whole_life_pressure": "Coordinating courier delivery of Washington's emergency CMS subsidy pass-through letter to Judge Takahashi's clerk by 12:10 PM.",
                    "sensory_perceptions": {"sight": "Takahashi denying his Motion to Strike in one clipped sentence", "hearing": "Press notebooks scratching furiously behind the rail", "touch_and_kinesthetics": "Briefcase latches snapping crisp", "smell": "Leather and courtroom air", "taste": "Metallic tension"},
                    "triggered_memories": ["Prior federal hearings saved at recess by an administrative agency jurisdiction letter"],
                    "emotions": {"surface_emotion": "taut pressed defense", "hidden_underlying_emotion": "cold calculation betting Washington's CMS pass-through hold forces Takahashi to pause past 6:00 PM"},
                    "needs": ["Lodge Washington's emergency CMS pass-through letter with the clerk before 1:30 PM"],
                    "intentions": "Step straight to the clerk's window during recess and trigger Northstar's CMS pass-through card.",
                    "internal_monologue": "Takahashi bought Neutral-Access and denied our strike. Only one card stops a bench order before six PM now: Washington's CMS pass-through hold letter.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Formidable MIT resilience refusing surrender even pinned between Moakley 1:30 PM and Cambridge 2:00 PM.",
                    "whole_life_pressure": "His courier is simultaneously delivering his sealed 12-page Final Untruncated Counter-Appendix to NEUP in Cambridge ahead of 2:00 PM.",
                    "sensory_perceptions": {"sight": "Miriam and Nora watching calm and unblinking from behind the public gallery rail", "hearing": "Takahashi citing 'sixty-one thousand two-quarter non-responders'", "touch_and_kinesthetics": "Silver fountain pen clipped tight inside his suit breast pocket", "smell": "Cold harbor glass air", "taste": "Bitter espresso linger"},
                    "triggered_memories": ["Beat 223 signing his double-blind anonymity waiver to fight in daylight"],
                    "emotions": {"surface_emotion": "razor cornered intensity", "hidden_underlying_emotion": "grudging awe at how ruthlessly every piece converged onto this single afternoon"},
                    "needs": ["Hold Moakley at 1:30 PM via Washington's CMS letter AND shake Osei's certainty at 2:00 PM with his sealed 12-page counter-appendix"],
                    "intentions": "Confer rapidly with Steven Alcott during recess and dispatch his Cambridge courier confirmation.",
                    "internal_monologue": "One-thirty here, two o'clock across the river, six o'clock in Lowell. Let us see whether Massachusetts survives both Washington's CMS pass-through hold AND twelve pages of re-weighted five-state variance.",
                },
                {
                    "character_id": "npc_gregory_novak",
                    "entity_type": "human",
                    "unconscious_effects": "trg_second_hospital_stabilization_oath firing cleanly under federal oath.",
                    "whole_life_pressure": "Eight hours and fifteen minutes remaining until Holdings' 6:00 PM credit review axe.",
                    "sensory_perceptions": {"sight": "Takahashi locking straight onto Holdings' 6:00 PM fax", "hearing": "Delgado placing his 13.1% surge squarely onto federal tape", "touch_and_kinesthetics": "Steady breath easing tight shoulders beside Victor Castellano", "smell": "Polished oak", "taste": "Clean air"},
                    "triggered_memories": ["Beat 237 snapping at Claire fearing a routine advisement delay"],
                    "emotions": {"surface_emotion": "steely exhaled grit", "hidden_underlying_emotion": "fierce gratitude hearing Judge Takahashi refuse to take his 6:00 PM clock under advisement blindly"},
                    "needs": ["Stay rock-steady through recess and 1:30 PM's decisive ruling"],
                    "intentions": "Step into the harbor corridor beside Castellano, Delgado, Walsh, Claire, and Rachel during recess.",
                    "internal_monologue": "He heard the six PM axe, denied their strike, and pinned Ferrara straight to one-thirty. Hold the line for four more hours.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; razor-sharp observant poise beside Konrad behind the rail.",
                    "whole_life_pressure": "Coordinating the midday split between Moakley 1:30 PM and Cambridge NEUP 2:00 PM.",
                    "sensory_perceptions": {"sight": "Konrad completely calm beside her while federal court erupts ahead of the rail", "hearing": "Takahashi's gavel ringing crisp across harbor glass", "touch_and_kinesthetics": "Warm wool cuff brushing Konrad's sleeve lightly", "smell": "Sunlit oak", "taste": "Clean air"},
                    "triggered_memories": ["Beat 180 sitting behind the U.S. Senate gallery rail beside Konrad"],
                    "emotions": {"surface_emotion": "bright braced alertness", "hidden_underlying_emotion": "sharp certainty that Ferrara is about to throw one last counter-punch during recess"},
                    "needs": ["Step into the harbor corridor with Konrad and Nora to check both Moakley and Cambridge before 1:30 PM"],
                    "intentions": "Walk out into Moakley's harbor corridor with Konrad and Nora and call Evelyn Park in Cambridge.",
                    "internal_monologue": "Takahashi just cornered Ferrara for one-thirty, which means Ferrara is NOT sitting idle during recess. Let us see what lands before noon ends.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp editorial vigilance watching a courier walk into NEUP's assembly chamber at 12:05 PM.",
                    "whole_life_pressure": "Managing Chair Kowalczyk, Patricia Brennan, and Prof. Samuel Osei ahead of the 2:00 PM final session.",
                    "sensory_perceptions": {"sight": "A red-sealed 12-page Final Untruncated Counter-Appendix stamped JULIAN FERRARA, FSA landing on Osei's blotter", "hearing": "Patricia Brennan exhaling sharply beside Kowalczyk", "touch_and_kinesthetics": "Phone dialing Konrad and Nora immediately at 12:12 PM", "smell": "Cambridge cedar and book paper", "taste": "Hot Earl Grey"},
                    "triggered_memories": ["Beat 223 NEUP counsel carrying Ferrara's original 40-page treatise five minutes after the 7-to-6 gavel"],
                    "emotions": {"surface_emotion": "taut urgent focus", "hidden_underlying_emotion": "fierce readiness for Cambridge's final three-hour showdown"},
                    "needs": ["Warn Nora, Konrad, and Miriam immediately that Ferrara just delivered a sealed 12-page Final Untruncated Counter-Appendix for 2:00 PM"],
                    "intentions": "Dial Nora and Konrad live in Moakley's harbor corridor at 12:15 PM.",
                    "internal_monologue": "Twelve sealed pages stamped Final Untruncated Counter-Appendix claiming his re-weighted five-state variance still breaks Chapter Four. Calling Moakley corridor right now.",
                    "offscreen_activity": "Receives Julian Ferrara's sealed 12-page Final Untruncated Counter-Appendix beside Kowalczyk, Brennan, and Osei in Cambridge and calls Moakley Courthouse.",
                },
            ],
        },
        "screenplay_beat": {"script": s239},
        "player_handoff": {
            "active_dilemma": "Judge Robert Takahashi denied Alcott's Motion to Strike, validated Delgado's Neutral-Access testimony alongside Baystate and Merrimack Valley's sworn ER surges, and pinned Julian Ferrara to a 1:30 PM untruncated proof ultimatum.",
            "prompt": "Step out into Moakley Federal Courthouse's sunlit harbor corridor at 12:15 PM midday recess as BOTH of Julian Ferrara's final Season 4 counter-strikes hit simultaneously across Boston and Cambridge - launching the Season 4 Finale.",
        },
    }))

    # =========================================================================
    # BEAT 240: Mon Mar 29, 2027 - 12:15 PM | Moakley Federal Harbor Corridor | "Five Hours to Print Lock"
    # =========================================================================
    p240 = (
        "Advancing two hours and thirty minutes through tense midday preparations to 12:15 PM Monday, March "
        "twenty-ninth inside the soaring glass harbor corridor of Moakley Federal Courthouse seventy-five "
        "minutes before Judge Robert Takahashi reconvenes Courtroom Twelve and one hour and forty-five minutes "
        "before New England University Press's closing Open Forum opens in Cambridge, I stand cleanly six full "
        "feet back beside the sunlit harbor rail holding two plain paper cups of black coffee with Beat "
        "Sixteen's creased white index card, Miriam's stamped Stowe receipt, and my intact October 2028 Bern "
        "censure slip (eighteen and a half honest months untouched, zero royalties taken before October 2028) "
        "resting flat inside my coat. Watching Assistant AG Catherine Walsh hurry back from the federal clerk's "
        "desk toward Martha Delgado, Claire Hargrove, Dr. Rachel Solis, Victor Castellano, and Gregory Novak "
        "right as Dr. Evelyn Park rings live on Nora's speakerphone from Cambridge, I lift my plain paper cup "
        "quietly toward wholly trigger-free Miriam as Season Four's final five-hour gauntlet locks shut."
    )
    s240 = "\n".join([
        "INT. MOAKLEY U.S. DISTRICT COURTHOUSE HARBOR CORRIDOR - MIDDAY",
        "",
        "Dazzling noon light flashes across Boston Harbor beyond towering glass. Konrad stands six clear feet back beside Miriam with two plain coffee cups as Assistant AG Catherine Walsh strides briskly from the clerk's desk toward Delgado, Claire, Rachel, Castellano, and Novak while Dr. Evelyn Park rings live on Nora's speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_moakley_federal_corridor",
            magnitude=50,
            changes={
                "lighting": "blinding_march_29_noon_sun_off_boston_harbor_glass",
                "atmosphere": "razor_sharp_season_4_finale_five_hour_gauntlet_cliffhanger",
            },
            cause="Midday recess at Moakley Courthouse converges all seven active triggers onto Season 4 Finale's five-hour climax",
        ),
        "",
        "CATHERINE WALSH",
        "Brace yourselves, seventy-five minutes to one-thirty! Steven Alcott just notified Judge Takahashi's clerk that Julian Ferrara is lodging an emergency Washington CMS Subsidy Pass-Through Hold Letter right before one-thirty, warning that denying Northstar's ERISA stay triggers an immediate federal review of Massachusetts's Health Connector subsidy match! Alcott is trying to spook Judge Takahashi off a same-day bench ruling so Holdings' six PM credit axe still hits Merrimack Valley tonight! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_emergency_cms_passthrough_letter",
            magnitude=75,
            changes={
                "ownership_possession": "steven_alcott_and_npc_julian_ferrara_lodging_ahead_of_130pm_reconvene",
                "spatial_location": "moakley_federal_courthouse_clerks_desk",
                "functional_or_digital_state": "emergency_washington_cms_subsidy_pass_through_hold_threat_seeking_to_stall_takahashi_past_6pm_novak_credit_axe",
            },
            cause="Ferrara and Alcott play their final federal card to stall Judge Takahashi past Holdings' 6:00 PM Merrimack Valley credit axe",
        ),
        "",
        "MARTHA DELGADO",
        "Wait until Prof. Gert and Rachel pull the exact federal waiver docket signature off that Washington letter before one-thirty, Catherine! No acting CMS staff letter overrides Supreme Court Rutledge law when Northstar deleted sixty-one thousand shift workers from its own filing! Greg, Victor, stay glued to row one!",
        "",
        "DR. EVELYN PARK (OVER SPEAKER)",
        "And here is Clock Two across the Charles River right on top of Boston, Konrad, Nora, and Miriam! Five minutes ago Julian Ferrara's courier dropped a red-sealed TWELVE-PAGE FINAL UNTRUNCATED COUNTER-APPENDIX straight onto Professor Samuel Osei's desk beside Bernard Kowalczyk and Patricia Brennan!",
        "Ferrara claims that EVEN RE-WEIGHTING all sixty-one thousand non-responders back into his five-state pooled variance matrix STILL breaks Chapter Four's solvency bound! Professor Osei opens the final three-hour recorded forum at TWO-ZERO-ZERO PM SHARP, closing at FIVE-ZERO-ZERO PM PRINT LOCK! Split your team cleanly right now: Cambridge needs Konrad and Nora in that assembly chamber by one-forty-five! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ferrara_final_12pp_counter_appendix",
            magnitude=75,
            changes={
                "ownership_possession": "npc_julian_ferrara_couriered_to_npc_samuel_osei_at_neup_cambridge",
                "spatial_location": "neup_assembly_chamber_verifier_blotter",
                "functional_or_digital_state": "sealed_12_page_final_untruncated_counter_appendix_claiming_reweighted_five_state_variance_breaks_chapter_4_before_5pm_print_lock",
            },
            cause="Ferrara drops a sealed 12-page Final Untruncated Counter-Appendix into Cambridge's 2:00-5:00 PM forum simultaneously with Moakley's 1:30 PM reconvene",
        ),
        "",
        "CLAIRE HARGROVE",
        "Split clean right now! Martha, Catherine, Rachel, Victor, Greg, and I hold Moakley Courtroom Twelve at one-thirty against Alcott's CMS hold letter before Holdings' six PM axe falls! Nora, Konrad, and Miriam take the Red Line straight across the river to face Samuel Osei, Patricia Brennan, and Ferrara's twelve sealed pages at two sharp! And Tobias stays one hundred percent zero-contact in Burlington!",
        "",
        "NORA",
        "Twelve sealed pages claiming sixty-one thousand re-weighted shift workers STILL save page twenty-two?! I will bet my Six-University lectern Julian Ferrara swapped in a synthetic risk-weight multiplier on page eight! Grab your bound proofs, Konrad; we catch the twelve-thirty train to Harvard Square!",
        "",
        "The speaker clicks off. Against blazing harbor glass, Miriam clinks her plain paper coffee cup gently against Konrad's beside Beat Sixteen's creased card and her stamped Stowe receipt. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_electric_vigilance -> razor_lucid_season_4_finale_readiness",
                "knowledge_gained": "twin_season_4_finale_cliffs_locked_130pm_moakley_cms_letter_plus_2pm_to_5pm_neup_12pp_counter_appendix_plus_6pm_novak_and_mar31_baystate_clocks",
            },
            cause="All seven active triggers lock onto Monday afternoon's five-hour Season 4 Finale gauntlet",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "bright_braced_alertness -> luminous_unshakeable_finale_poise",
            },
            cause="Wholly trigger-free Miriam meets the five-hour Season 4 Finale runway completely grounded beside Konrad",
        ),
        "",
        "MIRIAM",
        "Seventy-five minutes to Judge Takahashi's gavel, one hundred minutes to Professor Osei breaking twelve sealed pages in Cambridge, five hours to print lock, six hours to Merrimack's credit axe, forty-eight hours to Baystate's March thirty-first cliff, eighteen honest months still untouched on Bern, and not one string ever tied to my wrist. Drink your coffee while it is hot, Konrad. Five hours to finish Season Four in daylight.",
    ])
    beats.append((p240, {
        "turn_metadata": {
            "beat_id": 240,
            "scene_title": "Five Hours to Print Lock",
            "location_id": "loc_moakley_federal_corridor",
            "in_world_timestamp": "2027-03-29T12:15:00Z",
            "in_world_day_label": "Monday, Mar 29, 2027 - 12:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 30 minutes",
            "calendar_check": "Advances monotonically +2h 30m from Beat 239 (Mon Mar 29 9:45 AM) to Mon Mar 29 12:15 PM.",
            "why_cut_here": "Razor-sharp Season 4 Act III Finale Cliffhanger! Splits our heroes across both sides of the Charles River into a breathless 5-hour Season 4 Finale (Chunk 18, Beats 241-256): 1:30 PM Moakley Courtroom Twelve (CMS pass-through letter vs. Takahashi bench ruling), 2:00-5:00 PM NEUP Assembly Chamber (Ferrara's sealed 12-page Final Untruncated Counter-Appendix before Osei, Brennan, and Kowalczyk), 6:00 PM Novak's $28M credit axe, and Wednesday March 31 Baystate's $34M cliff.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The split coalition must defeat BOTH Alcott's 1:30 PM CMS hold letter before Judge Takahashi AND Ferrara's sealed 12-page Final Untruncated Counter-Appendix before Prof. Osei closes print lock at 5:00 PM",
                    "what_if_they_fail": "Judge Takahashi stalls past Holdings' 6:00 PM Merrimack Valley credit freeze AND/OR NEUP halts unredacted print lock on Chapters 3-4",
                    "why_now": "12:15 PM Monday March 29 - seventy-five minutes to Moakley reconvene, 105 minutes to Cambridge 2:00 PM forum, 5 hours to print lock, 5h45m to Novak's $28M axe",
                },
                "value_charge_flip": "season_4_act_3_momentum: opening_salvo_won -> twin_five_hour_finale_gauntlet_locked",
                "active_opposition_and_clock": "1:30 PM Moakley Courtroom 12 CMS hold letter + 2:00-5:00 PM NEUP 12-page Final Counter-Appendix + 6:00 PM Novak $28M axe + March 31 Baystate $34M cliff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Ferrara and Alcott refuse to concede either arena, forcing the coalition to split across the Charles River simultaneously against an emergency Washington CMS pass-through hold and a sealed 12-page untruncated actuarial counter-appendix.",
            "pressure_and_dilemma": "Hold Moakley Courtroom Twelve for a same-day bench ruling before 6:00 PM while Konrad, Nora, and Miriam race across the Charles River to dissect twelve sealed pages live before Prof. Osei, Patricia Brennan, and Bernard Kowalczyk.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_monograph_open_referee_clause", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora races to Cambridge ready to expose any synthetic re-weighting hidden inside Ferrara's 12 sealed pages."},
                {"trigger_id": "trg_health_tier_sunlight_rule", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire stays at Moakley Courtroom Twelve beside Delgado, Walsh, and Rachel to defeat Alcott's CMS letter."},
                {"trigger_id": "trg_actuarial_solvency_denominator_oath", "status": "firing", "targets": ["npc_martha_delgado"], "interaction_or_collision": "Delgado anchors Massachusetts's 1:30 PM Rutledge defense against Northstar's Washington CMS hold threat."},
                {"trigger_id": "trg_hospital_stop_loss_daylight_oath", "status": "firing", "targets": ["npc_victor_castellano"], "interaction_or_collision": "Castellano stays glued to row one ahead of 1:30 PM and Baystate's March 31 cliff."},
                {"trigger_id": "trg_editorial_board_open_forum_standard", "status": "firing", "targets": ["npc_bernard_kowalczyk"], "interaction_or_collision": "Kowalczyk prepares to convene NEUP's final 2:00-5:00 PM session deciding unredacted print lock."},
                {"trigger_id": "trg_second_hospital_stabilization_oath", "status": "firing", "targets": ["npc_gregory_novak"], "interaction_or_collision": "Novak faces 5 hours 45 minutes until Holdings' 6:00 PM $28M credit axe if Alcott stalls Takahashi."},
                {"trigger_id": "trg_open_forum_empirical_falsification_bar", "status": "firing", "targets": ["npc_samuel_osei"], "interaction_or_collision": "Osei holds Ferrara's sealed 12-page Final Untruncated Counter-Appendix ready to break the seal at 2:00 PM sharp."},
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Alcott is lodging an emergency Washington CMS pass-through hold letter before 1:30 PM", "Ferrara couriered a sealed 12-page Final Untruncated Counter-Appendix to Osei in Cambridge", "The team splits across both sides of the Charles River while Tobias stays 100% zero-contact in Burlington"],
                    "falsely_believes": ["Both arenas can be settled cleanly before 6:00 PM if Walsh defeats the CMS letter and Osei breaks the 12-page appendix"],
                    "hides": ["Electric adrenaline knowing this single afternoon decides healthcare pricing transparency across New England"],
                    "must_not_know": ["What exact synthetic weighting parameter Ferrara hid inside page 8 of his sealed 12-page counter-appendix"],
                    "nested_tom": ["Claire knows Konrad and Nora are the exact pair to dissect twelve sealed pages live in front of Osei and Brennan"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Her Stowe dissertation stands submitted cleanly", "Five hours remain to print lock and 75 minutes to Moakley reconvene"],
                    "falsely_believes": ["Nothing hidden; enters the Season 4 Finale clear-eyed and ready"],
                    "hides": ["Nothing; wholly grounded and equal beside Konrad"],
                    "must_not_know": ["What exact Washington CMS signature sits on Alcott's emergency pass-through letter"],
                    "nested_tom": ["Miriam knows Konrad enters Cambridge's final three hours wholly unarmored, unpaid, and ready for pure truth"],
                },
            },
            "cause_and_effect": "Beat 239 Judge Takahashi's 1:30 PM untruncated ultimatum -> Because Alcott counters with an emergency Washington CMS hold letter AND Ferrara couriers a sealed 12-page Final Untruncated Counter-Appendix to NEUP -> The coalition splits cleanly across the Charles River into Season 4 Finale's breathless five-hour gauntlet (Chunk 18, Beats 241-256).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Panics over Ferrara's sealed 12-page counter-appendix threatening print lock.",
                    "original_chosen_reaction": "Immediately predicts with dry econometric instinct that Ferrara swapped in a synthetic risk-weight multiplier on page 8 and heads briskly for the 12:30 Red Line train.",
                    "new_light_reframe": "Turns a daunting last-minute ambush into an exhilarating intellectual launchpad for Season 4 Finale.",
                    "voice_fingerprint_check": "Crisp, razor-sharp economist poise ('bet my Six-University lectern', 'synthetic risk-weight multiplier on page eight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, deeply settled scholarly readiness launching into Season 4 Finale with zero shortcuts, zero royalties before Oct 2028, and zero armor.",
                    "whole_life_pressure": "Catching the 12:30 Red Line to Harvard Square to dissect twelve sealed actuarial pages live before MIT Verifier Osei closes print lock at 5:00 PM.",
                    "sensory_perceptions": {"sight": "Blazing noon glare off Boston Harbor glass framing Miriam's steady smile and Beat 16's creased white card", "hearing": "Evelyn Park's urgent Cambridge warning followed by the soft clink of Miriam's paper cup", "touch_and_kinesthetics": "Warm paper coffee cup steady in his hand six feet behind the federal rail", "smell": "Plain black courthouse coffee and salt harbor air", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 224 clinking Sumatran mugs ten days ago at the start of this exact March 29 countdown"],
                    "emotions": {"surface_emotion": "razor lucid Season 4 Finale readiness", "hidden_underlying_emotion": "quiet profound joy standing wholly unbought beside Miriam at the threshold of the final five hours"},
                    "needs": ["Cross to Cambridge with Miriam and Nora to face Osei, Brennan, Kowalczyk, and Ferrara's 12 sealed pages while Boston holds Moakley Courtroom Twelve"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; luminous unshakeable poise entering Season 4 Finale.",
                    "whole_life_pressure": "Stowe dissertation stamped and safe; wholly free to focus on Cambridge's 2:00-5:00 PM closing forum.",
                    "sensory_perceptions": {"sight": "Harbor sunlight bright across Konrad's calm face and her stamped Stowe receipt tucked in her satchel", "hearing": "Claire splitting both teams cleanly without one wasted word", "touch_and_kinesthetics": "Warm paper coffee rim touching Konrad's gently", "smell": "Black coffee and harbor glass warmth", "taste": "Hot black coffee"},
                    "triggered_memories": ["Beat 192 reminding Konrad where to put their feet across Season 4"],
                    "emotions": {"surface_emotion": "luminous unshakeable Finale poise", "hidden_underlying_emotion": "deep serene certainty in the unrigged life they built together"},
                    "needs": ["Ride the Red Line across the river with Konrad and Nora to witness NEUP's final verdict"],
                    "intentions": "Walk beside Konrad straight into Cambridge's 2:00 PM assembly chamber.",
                    "internal_monologue": "Seventy-five minutes to Judge Takahashi, five hours to print lock, six hours to Merrimack's credit axe, and not one string ever tied to my wrist. Let us finish Season Four in daylight.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause gleaming sharp on Ferrara's sealed 12 pages.",
                    "whole_life_pressure": "Running rapid mental checks on re-weighted survival models as they head for the Red Line.",
                    "sensory_perceptions": {"sight": "Claire's crisp nod splitting the coalition cleanly across the Charles", "hearing": "Evelyn Park confirming Brennan and Osei are seated in Cambridge", "touch_and_kinesthetics": "Laptop satchel slung taut across her shoulder", "smell": "Courthouse coffee", "taste": "Clean espresso"},
                    "triggered_memories": ["Beat 234 Osei catching 61,000 truncated shift workers in column 19"],
                    "emotions": {"surface_emotion": "electric forensic zest", "hidden_underlying_emotion": "fierce anticipation of tearing apart Ferrara's last twelve pages live before Osei"},
                    "needs": ["Reach Harvard Square by 1:45 PM and inspect every risk-weight parameter inside Ferrara's sealed appendix"],
                    "intentions": "Catch the 12:30 Red Line to Harvard Square with Konrad and Miriam.",
                    "internal_monologue": "Twelve sealed pages claiming sixty-one thousand re-weighted shift workers still save page twenty-two? Dollars to doughnuts he hid a synthetic multiplier inside the re-weighting step. Let us catch the train.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule locked tight onto Moakley's 1:30 PM reconvene.",
                    "whole_life_pressure": "Keeping four utility cities running smoothly while anchoring Moakley's federal amicus table.",
                    "sensory_perceptions": {"sight": "Walsh and Delgado already dialing Prof. Gert in Montpelier to check the Washington CMS letter signature", "hearing": "Novak and Castellano exhaling firm in row one", "touch_and_kinesthetics": "Zero-PII amicus folder gripped crisp under her arm", "smell": "Courthouse marble and black coffee", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 179 fighting Section 914-B on the Senate floor right ahead of cloture"],
                    "emotions": {"surface_emotion": "razor calm command", "hidden_underlying_emotion": "fierce determination to shield Merrimack Valley before 6:00 PM tonight"},
                    "needs": ["Help Walsh and Delgado dismantle Alcott's CMS pass-through hold letter at 1:30 PM sharp"],
                    "intentions": "Hold Moakley Courtroom Twelve with Delgado, Walsh, Rachel, Castellano, and Novak at 1:30 PM.",
                    "internal_monologue": "Konrad, Nora, and Miriam have Cambridge. Martha, Catherine, Rachel, Victor, Greg, and I have Moakley at one-thirty. Nobody blinks for the next five hours.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath blazing steady against Washington's last-minute hold threat.",
                    "whole_life_pressure": "Checking the federal CMS signatory line with Prof. Gert and Rachel before 1:30 PM.",
                    "sensory_perceptions": {"sight": "Walsh handing her a fresh printout of Alcott's CMS clerk notice", "hearing": "Harbor gulls crying faintly past tall glass", "touch_and_kinesthetics": "Spectacles steady on her bridge", "smell": "Paper and dark roast", "taste": "Strong black coffee"},
                    "triggered_memories": ["Beat 202 pledging twenty-four years of statutory solvency pride on Chapter 176J"],
                    "emotions": {"surface_emotion": "flinty unshakeable command", "hidden_underlying_emotion": "cold anger at Northstar pulling an eleventh-hour Washington staff letter after losing on math"},
                    "needs": ["Expose the non-binding status of Alcott's CMS letter and win Judge Takahashi's bench denial before 6:00 PM"],
                    "intentions": "Audit the CMS letter with Rachel, Walsh, and Prof. Gert over the next seventy minutes before 1:30 PM.",
                    "internal_monologue": "No acting staff letter out of Washington overrules Rutledge or hides sixty-one thousand deleted shift workers. Seventy-five minutes until Judge Takahashi finishes this.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_samuel_osei",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_forum_empirical_falsification_bar poised over twelve red-sealed pages.",
                    "whole_life_pressure": "Opening NEUP's final three-hour session at 2:00 PM sharp with Chair Kowalczyk, Evelyn Park, and Patricia Brennan.",
                    "sensory_perceptions": {"sight": "Ferrara's red-sealed 12-page Final Untruncated Counter-Appendix resting squarely on the mahogany blotter", "hearing": "Cambridge afternoon bells chiming across Harvard Square", "touch_and_kinesthetics": "Steel letter-opener resting beside his red MIT verification pad", "smell": "Mahogany polish and chalk", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 234 locking his binding falsification rule onto NEUP's recorded ledger"],
                    "emotions": {"surface_emotion": "austere biostatistical readiness", "hidden_underlying_emotion": "razor curiosity to see whether Ferrara actually ran clean untruncated math or hid a fresh multiplier"},
                    "needs": ["Break the red seal strictly on recorded tape at 2:00 PM sharp and deliver his binding 5:00 PM certification"],
                    "intentions": "Convene NEUP's closing Open Named Peer-Review Forum at 2:00 PM sharp.",
                    "internal_monologue": "Twelve sealed pages, three hours on the clock, and five PM locks print forever. Let us open the envelope in plain daylight.",
                    "offscreen_activity": "Waits beside Chair Kowalczyk, Dr. Evelyn Park, and Prof. Patricia Brennan inside NEUP's Assembly Chamber to break the seal on Ferrara's 12-page Final Untruncated Counter-Appendix at 2:00 PM.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "100% absolute zero-contact First Circuit firewall intact under Judge Morales.",
                    "whole_life_pressure": "Listening to oral argument on an unrelated Vermont municipal zoning appeal in Burlington.",
                    "sensory_perceptions": {"sight": "Burlington courtroom oak", "hearing": "Vermont counsel citing zoning statutes", "touch_and_kinesthetics": "Fountain pen taking clean judicial notes", "smell": "Old wood", "taste": "Plain water"},
                    "triggered_memories": ["Beat 217 locking absolute zero contact the second Northstar entered U.S. District Court"],
                    "emotions": {"surface_emotion": "spotless judicial focus", "hidden_underlying_emotion": "quiet confidence in his friends on March 29"},
                    "needs": ["Maintain 100% absolute zero contact throughout the entire Season 4 Finale"],
                    "intentions": "Complete Monday's Vermont appellate docket wholly isolated from Boston.",
                    "internal_monologue": "Spotless firewall from start to finish. Whatever happens in Boston and Cambridge today, Judge Morales's court stays clean.",
                    "offscreen_activity": "Clerks an unrelated Vermont appellate docket in Burlington maintaining 100% absolute zero-contact First Circuit isolation.",
                },
            ],
        },
        "screenplay_beat": {"script": s240},
        "player_handoff": {
            "active_dilemma": "Season 4 Act III Cliffhanger / Finale Runway (Beat 240): At 12:15 PM Monday March 29, the coalition splits across the Charles River into a breathless five-hour Season 4 Finale gauntlet: 1:30 PM Moakley Courtroom Twelve (Alcott's emergency Washington CMS pass-through hold letter vs. Judge Takahashi's bench ruling before Holdings' 6:00 PM Merrimack $28M axe and Baystate's March 31 $34M cliff) AND 2:00-5:00 PM NEUP Cambridge (Ferrara's sealed 12-page Final Untruncated Counter-Appendix before MIT Verifier Prof. Samuel Osei, Patricia Brennan, Evelyn Park, and Bernard Kowalczyk)!",
            "prompt": "Enter Season 4 Finale (Chunk 18, Beat 241) racing the final five hours of Monday, March 29 across BOTH Moakley Federal Courtroom Twelve and NEUP's Assembly Chamber - with all 7 active triggers hot, Miriam 100% trigger-free, Tobias Marsh 100% zero-contact in Burlington, and Konrad's October 2028 Bern censure and permanent costs completely intact.",
        },
    }))

    return beats


def append_curated_season4_act3_qa(out_jsonl: Path) -> int:
    """Append high-signal Season 4 Act III (Beats 1-240 cross-season multi-hop & trigger-evolution) QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season4_act3_symmetry_proof_and_61000_row_truncation",
            "target_entity": "neup_open_forum_osei_audit_beats_120_to_240",
            "evidence_beats": [120, 189, 220, 223, 224, 225, 226, 230, 232, 234, 239, 240],
            "question": "Trace the complete mathematical duel across NEUP's 10-day Open Named Peer-Review Forum in Beats 225-240, including the genuine boundary flaw Ferrara caught in Konrad's Chapter 4.3, how Konrad and Nora answered it, how Prof. Gert linked page 22 to federal CMS, and what 61,000-row sleight-of-hand MIT Verifier Prof. Samuel Osei uncovered.",
            "ground_truth": {
                "chapter_4_3_edge_case_and_0_84_erratum": "At Beat 225, Nora and Rachel confirmed that while page 22 of Julian Ferrara's signed 40-page rebuttal relied on a synthetic 'symmetric shift-worker adherence elasticity' assumption, page 31 caught a genuine unproved boundary assumption inside Konrad's own Chapter 4, Section 4.3 (Equation 12 assumed zero adverse-selection tail correlation among healthy adults aged 25-40). At Beat 226, Konrad conceded the edge case cleanly on tape before MIT Lead Verifier Prof. Samuel Osei and skeptic Prof. Patricia Brennan without defensiveness. At Beat 232, Konrad entered his formal signed Section 4.3 Bounded Covariance Erratum replacing the idealization with an empirical 0.84% Massachusetts ceiling (independently replicated by Osei at 0.838% at Beat 234).",
                "cms_equation_4_fusion_and_wald_test": "After CMS issued a 72-hour Appendix C completeness deficiency notice (Beat 225), Ferrara and Steven Alcott filed an Amended CMS 1332 Supplement on Tuesday March 23 conceding the 2024 salaried tech baseline as 'preliminary' (Beat 230). Prof. Gert immediately caught that Equation 4 of Northstar's newly filed Amended CMS Supplement STILL hard-coded page 22's exact synthetic symmetric shift-worker elasticity assumption, fusing NEUP's forum and federal court onto one equation. At Beat 232, Nora and Rachel refuted page 22 via a heteroskedastic Wald test (p < 0.0001) using Baystate's 14.6% and Merrimack Valley's 13.1% Q4 shift-worker ER surges.",
                "61000_truncation_and_brennan_flip": "Challenging Massachusetts's two-hospital sample, Ferrara staked a 410,000-adult five-state pooled shift-work dataset due Friday March 26 (Beat 232). At Beat 234, Prof. Samuel Osei inspected column 19 of Ferrara's preprocessing script and exposed that Northstar silently deleted 61,000 two-quarter non-responding shift workers as 'attrited non-participants.' Conservative skeptic Prof. Patricia Brennan turned decisively against Ferrara ('Truncation bias is NOT an academic opinion'), Osei planted trg_open_forum_empirical_falsification_bar, and Judge Robert Takahashi denied Alcott's Motion to Strike Osei's audit at Beat 239 right before Ferrara couriered a sealed 12-page Final Untruncated Counter-Appendix to Cambridge at Beat 240.",
            },
        },
        {
            "category": "season4_act3_second_hospital_neutral_access_and_moakley_salvo",
            "target_entity": "merrimack_valley_novak_and_takahashi_courtroom_12_beats_214_to_240",
            "evidence_beats": [214, 216, 217, 221, 228, 229, 230, 231, 233, 236, 237, 239, 240],
            "question": "Trace how Merrimack Valley Health Network CEO Gregory Novak broke ranks despite Beacon Hill's 48-hour hold, how Boston's third hospital network responded, how Claire, Martha Delgado, and Assistant AG Catherine Walsh defeated Steven Alcott's Rutledge coercion trap, and what twin Monday March 29 cliffs close Beat 240.",
            "ground_truth": {
                "merrimack_valley_defection": "Following Baystate CEO Victor Castellano's withdrawal (Beats 214-216), Northstar Holdings threatened Merrimack Valley CEO Gregory Novak's $28M stop-loss corridor unless he signed a federal ERISA hardship affidavit by Thursday (Beat 228). At Beat 229 in Lowell Public Library, Rachel proved Merrimack Valley's Lawrence/Lowell Q4 adult ER admissions jumped 13.1% under Northstar's $65 shift-worker copays. Even after Steven Alcott attacked Chapter 176J's Stabilization Pool in federal court triggering a 48-hour Beacon Hill expansion hold (Beat 230), Novak refused Northstar's affidavit at Beat 231 after Konrad's single unpaid scholarly sentence from two tables back, planting trg_second_hospital_stabilization_oath (with an explicit federal-injunction exception).",
                "third_hospital_and_neutral_access_cure": "Keeping realistic institutional friction, Boston's third hospital network (Commonwealth Metro Health) signed Northstar's federal ERISA affidavit Thursday morning in exchange for a $9M Holdings guarantee, while Steven Alcott argued Delgado's Stabilization Pool selectively coerced hospitals to drop Northstar under Rutledge v. PCMA (Beat 233). Claire Hargrove, Delgado, and Assistant AG Catherine Walsh neutralized Alcott's coercion argument by securing Governor's budget counsel's signature on a strictly vendor-neutral Neutral-Access Chapter 176J Stabilization Rule keyed solely to audited uncompensated ER losses over $12M (Beats 233, 236), covering Baystate, Merrimack Valley, and even Commonwealth Metro identically.",
                "moakley_opening_salvo_and_finale_cliffhanger": "Holdings retaliated Saturday by accelerating Novak's $28M stop-loss review to Monday March 29 at 6:00 PM, prompting Walsh's emergency Cross-Motion for Same-Day Bench Disposition (Beats 236-237). At Beat 239 in Moakley Courtroom 12, Judge Robert Takahashi tested Delgado's Neutral-Access oath directly, entered Baystate's 14.6% and Merrimack's 13.1% sworn ER ledgers, denied Alcott's Motion to Strike Osei's audit, and ordered Ferrara to produce untruncated reconciliation at 1:30 PM or face immediate bench denial. At Beat 240 (12:15 PM recess), Alcott moved to lodge an emergency Washington CMS Subsidy Pass-Through Hold Letter right as Evelyn Park warned Ferrara delivered a sealed 12-page Final Untruncated Counter-Appendix to Cambridge, splitting the coalition across the Charles River into Season 4 Finale's five-hour gauntlet.",
            },
        },
        {
            "category": "season4_act3_trigger_registry_and_permanent_invariants_beats_1_to_240",
            "target_entity": "seven_active_triggers_zero_miriam_zero_contact_tobias_beat_240",
            "evidence_beats": [1, 2, 6, 16, 55, 120, 189, 202, 214, 217, 220, 231, 234, 235, 238, 240],
            "question": "Audit the exact 7-trigger Season 4 state entering Chunk 18 (Beat 240), confirm Miriam Hale's 100% trigger-free invariant and Stowe milestone, confirm Tobias Marsh's absolute zero-contact First Circuit firewall, and verify every permanent cost preserved intact from Beat 1 to Beat 240.",
            "ground_truth": {
                "active_triggers_entering_chunk_18": [
                    "trg_monograph_open_referee_clause (active, target: npc_nora, planted Beat 189)",
                    "trg_health_tier_sunlight_rule (active, target: npc_claire_hargrove, planted Beat 189)",
                    "trg_actuarial_solvency_denominator_oath (active, target: npc_martha_delgado, planted Beat 202)",
                    "trg_hospital_stop_loss_daylight_oath (active, target: npc_victor_castellano, planted Beat 214)",
                    "trg_editorial_board_open_forum_standard (active, target: npc_bernard_kowalczyk, planted Beat 220)",
                    "trg_second_hospital_stabilization_oath (active, target: npc_gregory_novak, planted Beat 231)",
                    "trg_open_forum_empirical_falsification_bar (active, target: npc_samuel_osei, planted Beat 234)",
                ],
                "active_miriam_triggers": [],
                "miriam_and_nora_arcs_beats_1_to_240": "Wholly trigger-free Miriam Hale (age 25) drove north alone on Friday March 26 to submit her spotless final bound Stowe dissertation committee copy to Alder Ridge's registrar (Beats 234-235) while Konrad strictly honored his permanent Alder Ridge campus ban in Cambridge. At Beat 238, Dr. Nora Lindholm explicitly echoed Beat 1 and Beat 6, noting that five months after stealing a sip of Miriam's dark Sumatran coffee out of spite, her NDA-free craft finally leaves the room unempty after the hand closes.",
                "permanent_costs_and_ethics_invariants": "Konrad's intact Oct 2028 Bern censure (~18.5 months remaining as of March 29, 2027), permanent Alder Ridge campus ban, strictly unpaid/unaffiliated author rail, and 100% pre-Oct-2028 press royalty escrow remain completely unaltered; Prof. Gert's Emeritus pension supplement stays permanently forfeited; Amherst's 2 deferred fellows remain deferred to Autumn 2027; Tobias Marsh maintains 100% absolute zero-contact First Circuit clerkship isolation under Judge Morales across all 16 beats; Claire and Rachel's four-city Open Utility Board runs at 79.5%; and all healthcare cohorts cover strictly consenting working adults aged 25-64 with zero minors, zero disabled characters, and zero HIPAA PII exposed.",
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
    needs_chunk_16 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 224:
            needs_chunk_16 = False
    if needs_chunk_16:
        print("=== Rebuilding Chunk 16 checkpoint idempotently (beat_count != 224) ===")
        import build_chunk_16
        build_chunk_16.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 224, f"Expected Chunk 16 checkpoint beat_count == 224, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_225_to_228()
        + build_beats_229_to_232()
        + build_beats_233_to_236()
        + build_beats_237_to_240()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 17, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 17 - Season 4 Act III: The Symmetry Proof "
        f"& The Second Hospital (Beats 225-240): {engine.title} ==="
    )
    chunk17_visible_words = 0
    chunk17_dialogue_ratios: list[float] = []
    chunk17_true_dial_ratios: list[float] = []
    chunk17_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=225):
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
        chunk17_visible_words += clean_words
        chunk17_dialogue_ratios.append(d_ratio)
        chunk17_true_dial_ratios.append(true_d)
        chunk17_sc_total += sc_count

    assert engine.beat_count == 240, f"Expected 240 cumulative beats, got {engine.beat_count}"

    # Verify exact 7 active Season 4 triggers entering Chunk 18 (Season 4 Finale) and ZERO triggers on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_monograph_open_referee_clause",
        "trg_health_tier_sunlight_rule",
        "trg_actuarial_solvency_denominator_oath",
        "trg_hospital_stop_loss_daylight_oath",
        "trg_editorial_board_open_forum_standard",
        "trg_second_hospital_stabilization_oath",
        "trg_open_forum_empirical_falsification_bar",
    }, f"Unexpected active/suppressed triggers at Beat 240: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append Season 4 Act III chronicle summary for Chunk 17 (Beats 225-240)
    engine.arc_summaries.append({
        "chunk_index": 17,
        "beat_range": "225-240",
        "time_span": (
            "2027-03-19T17:15:00Z -> 2027-03-29T12:15:00Z (9d 19h across Cambridge, Boston, Lowell, "
            "and Moakley Federal Courthouse with two earned consensual adult intimacy beats paired with crisp HBO fade-to-black cuts)"
        ),
        "summary": (
            "Season 4 Act III (The Symmetry Proof & The Second Hospital): Across the intense ten-day countdown to "
            "Monday March 29, honoring Konrad's intact Oct 2028 Bern censure (~18.5 months left, 100% pre-Oct-2028 "
            "royalties escrowed), permanent Alder Ridge campus ban, Gert's forfeited pension, Amherst's 2 deferred "
            "fellows, Tobias Marsh's 100% absolute zero-contact First Circuit firewall under Judge Morales, and "
            "trigger-free Miriam (who submits her final bound Stowe dissertation cleanly on Friday March 26), Nora "
            "and Rachel expose both page 22's synthetic shift-worker symmetry flaw and a genuine page-31 edge case "
            "in Konrad's Chapter 4.3. Konrad concedes Equation 12 cleanly before MIT Lead Verifier Prof. Samuel Osei "
            "and skeptic Prof. Patricia Brennan, then submits a signed 0.84% Bounded Covariance Erratum independently "
            "replicated at MIT (0.838%). After CMS serves a 72-hour Appendix C deficiency notice, Ferrara and federal "
            "litigator Steven Alcott file an Amended CMS Supplement (which Gert catches still hard-coding page 22 in "
            "Equation 4) and attack Chapter 176J's Stabilization Pool under ERISA. Merrimack Valley CEO Gregory Novak "
            "(13.1% Q4 adult ER surge, $28M Holdings line) refuses Northstar's affidavit, planting "
            "trg_second_hospital_stabilization_oath, even as Boston's third hospital signs for $9M. Claire, Delgado, "
            "and Assistant AG Catherine Walsh disarm Alcott's Rutledge coercion trap with a signed Neutral-Access "
            "Chapter 176J Rule, while Osei catches Ferrara deleting 61,000 two-quarter non-responding shift workers "
            "in column 19, turning Patricia Brennan decisively and planting trg_open_forum_empirical_falsification_bar. "
            "Holdings accelerates Novak's $28M axe to Monday 6:00 PM; at Monday 9:45 AM in Moakley Courtroom 12, "
            "Judge Robert Takahashi denies Alcott's Motion to Strike and sets a 1:30 PM untruncated proof ultimatum, "
            "launching Beat 240's razor-sharp five-hour Season 4 Finale runway as Alcott lodges an emergency CMS "
            "pass-through hold letter AND Ferrara couriers a sealed 12-page Final Untruncated Counter-Appendix to NEUP."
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
    import build_chunk_16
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
    build_chunk_16.append_curated_season4_act2_qa(qa_path)
    total_qa = append_curated_season4_act3_qa(qa_path)
    assert total_qa >= 750, f"Expected >= 750 total QA items, got {total_qa}"

    qa_raw = qa_path.read_text(encoding="utf-8")
    if "\u2014" in qa_raw or "\u2013" in qa_raw:
        qa_raw = qa_raw.replace("\u2014", " - ").replace("\u2013", "-")
        qa_path.write_text(qa_raw, encoding="utf-8")
    assert "\u2014" not in qa_path.read_text(encoding="utf-8"), "benchmark_qa.jsonl contains em-dashes"
    assert "\u2013" not in qa_path.read_text(encoding="utf-8"), "benchmark_qa.jsonl contains en-dashes"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=18,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_18_handoff.md",
    )
    season4_finale_launchpad = """
---

## 3. Season 4 Act III Complete Ledger & Season 4 Finale Launchpad (Entering Beat 241)

- **Cumulative Status:** **240 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-03-29T12:15:00Z`, 165 days across Seasons 1-3 + Season 4 Acts I-III).
- **Season 4 Act III Breakthroughs & The Twin 5-Hour Monday, March 29 Finale Gauntlet:**
  1. **Boston Moakley Federal Courtroom 12 (`1:30 PM` Reconvene, `6:00 PM` Novak $28M Axe, `Wed Mar 31` Baystate $34M Cliff):** After CMS issued a 72-hour Appendix C deficiency notice, Julian Ferrara and federal ERISA litigator Steven Alcott filed an Amended CMS 1332 Supplement (which Prof. Gert caught STILL hard-coding page 22's synthetic symmetry in Equation 4!) and moved to strike Massachusetts's Chapter 176J Stabilization Pool as ERISA coercion. Merrimack Valley CEO **Gregory Novak** ($14.1M uncompensated ER, $28M Northstar Holdings corridor, 13.1% Q4 adult ER surge) refused Northstar's hardship affidavit even during Beacon Hill's 48-hour hold (`trg_second_hospital_stabilization_oath`), while Boston's third hospital network (Commonwealth Metro Health) signed with Northstar for a $9M guarantee. Claire Hargrove, Chief Examiner Martha Delgado, and Assistant AG **Catherine Walsh** disarmed Alcott's *Rutledge* coercion trap with Governor's budget counsel's signed **Neutral-Access Chapter 176J Stabilization Rule** (covering all safety-net hospitals with >$12M audited ER losses identically). Holdings retaliated by accelerating Novak's $28M review to **Monday 6:00 PM**, prompting Walsh's emergency Same-Day Bench Motion. At Monday 9:45 AM in Moakley Courtroom 12, **Judge Robert Takahashi** validated Delgado's Neutral-Access oath, admitted both Baystate's 14.6% and Merrimack's 13.1% sworn ER ledgers, DENIED Alcott's Motion to Strike Osei's audit, and ordered Ferrara to produce untruncated reconciliation at **1:30 PM sharp** or face immediate bench denial. At 12:15 PM recess, Alcott moved to lodge an emergency **Washington CMS Subsidy Pass-Through Hold Letter** trying to stall Takahashi past 6:00 PM!
  2. **Cambridge NEUP Open Named Peer-Review Forum (`2:00 PM -> 5:00 PM` Print Lock):** Dissecting Ferrara's 40-page signed rebuttal, Nora and Rachel exposed page 22's synthetic symmetry flaw AND a real page-31 boundary gap in Konrad's Chapter 4.3 (Equation 12). Konrad conceded the edge case cleanly before MIT Lead Verifier **Prof. Samuel Osei** and skeptic **Prof. Patricia Brennan**, then filed a signed **0.84% Bounded Covariance Erratum** independently replicated at MIT (0.838%). Nora refuted page 22 via a heteroskedastic Wald test (`p < 0.0001`). When Ferrara staked a 410,000-adult five-state dataset, Prof. Osei caught column 19 silently deleting **61,000 two-quarter non-responding shift workers** as 'attrited non-participants', flipping conservative skeptic Patricia Brennan decisively ('Truncation bias is NOT an academic opinion') and locking `trg_open_forum_empirical_falsification_bar`! At 12:15 PM Monday, Dr. Evelyn Park warned that Ferrara's courier just delivered a **sealed 12-page Final Untruncated Counter-Appendix** claiming re-weighted five-state variance still breaks Chapter Four before 5:00 PM print lock!
- **Permanent Irreversible Costs & Ethics Invariants Honored 100% (NEVER Retcon):**
  - **Konrad Lindner (`pc_konrad`):** October 2028 Swiss censure intact (**~18.5 months remaining**); permanent Alder Ridge campus ban honored (stayed in Cambridge while Miriam submitted Stowe Friday morning); strictly unpaid/unaffiliated author rail + **100% pre-Oct-2028 press royalties waived into public open-data library escrow**.
  - **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 240 beats; cleanly submitted her final bound Stowe dissertation committee copy to Alder Ridge's registrar Friday, March 26.
  - **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement remains permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly deferred to Autumn 2027 on bridge stipends.
  - **Dr. Nora Lindholm (`npc_nora`, age 24):** Sovereign NDA-free Six-University Open-Econometrics Lecturer (>22,000 downloads).
  - **Tobias Marsh (`npc_tobias`, age 26):** **100% ABSOLUTE ZERO-CONTACT First Circuit appellate clerkship firewall** under Judge Morales across all 16 beats.
  - **Consenting Adults Only:** Zero minors, zero disabled characters anywhere in Season 4 (cohorts strictly consenting working adults aged 25-64; zero individual HIPAA PII touched).
- **Trigger Registry Entering Chunk 18 / Season 4 Finale (7 Active, ZERO on Miriam!):**
  - `trg_monograph_open_referee_clause` (`active`, target: `npc_nora`)
  - `trg_health_tier_sunlight_rule` (`active`, target: `npc_claire_hargrove`)
  - `trg_actuarial_solvency_denominator_oath` (`active`, target: `npc_martha_delgado`)
  - `trg_hospital_stop_loss_daylight_oath` (`active`, target: `npc_victor_castellano`, March 31 Stop-Loss Cliff)
  - `trg_editorial_board_open_forum_standard` (`active`, target: `npc_bernard_kowalczyk`, Monday March 29 5:00 PM Print Lock)
  - `trg_second_hospital_stabilization_oath` (`active`, target: `npc_gregory_novak`, Monday March 29 6:00 PM Credit Axe)
  - `trg_open_forum_empirical_falsification_bar` (`active`, target: `npc_samuel_osei`, Monday March 29 2:00-5:00 PM Untruncated Audit)
"""
    handoff_text = handoff_path.read_text(encoding="utf-8") + season4_finale_launchpad
    if "\u2014" in handoff_text or "\u2013" in handoff_text:
        handoff_text = handoff_text.replace("\u2014", " - ").replace("\u2013", "-")
    handoff_path.write_text(handoff_text, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_17_beats": 16,
        "chunk_17_visible_words": chunk17_visible_words,
        "chunk_17_avg_dialogue_ratio": round(sum(chunk17_dialogue_ratios) / len(chunk17_dialogue_ratios), 3),
        "chunk_17_avg_true_dialogue_ratio": round(sum(chunk17_true_dial_ratios) / len(chunk17_true_dial_ratios), 3),
        "chunk_17_inline_state_changes": chunk17_sc_total,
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
        "arc_summary_chunk17_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_17.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_18_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 17 (SEASON 4 ACT III) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
