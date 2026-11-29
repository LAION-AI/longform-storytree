"""Build, validate, fold, and export Chunk 20 - Season 5 (Final Season) Act II:
The Four-Day Crucible (Beats 273-288) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 19 checkpoint (beat_count == 272), rebuilding Chunk 19 first
if world_state.json is absent or not at beat 272.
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


def build_beats_273_to_276() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 273-276 (Fri May 14 -> Mon May 17, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 273: Fri May 14, 2027 - 10:15 PM | Route 12 Cabin | "After the Distinction"
    # =========================================================================
    p273 = (
        "Advancing six hours past the sunlit maple-cake toast to 10:15 PM Friday, May fourteenth inside our "
        "quiet Route 12 cedar cabin after Prof. Gert, Tobias, and Nora head back toward Montpelier, I latch "
        "the pine door against cool spring air and set Miriam's freshly signed doctoral commendation sheet "
        "beside NEUP's clothbound hardcover, Beat Sixteen's creased white index card, and my intact October "
        "2028 Bern censure slip (seventeen honest months still untouched, zero early commutation sought). "
        "Leaving both Burlington and Basel-Geneva folders closed on the far sill without hinting half a word "
        "toward Tuesday's noon choice, I tell newly minted, wholly trigger-free Dr. Miriam Hale softly that "
        "listening to her own that hilltop seminar room over a public webcast without bending a single rule "
        "made every mile of this valley worth walking, and draw her unhurriedly into my arms beside the lamp."
    )
    s273 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Cool May air drifts through open casements over pine planks. Amber lamplight warms Miriam's signed doctoral commendation beside NEUP's hardcover, Beat Sixteen's card, and Konrad's intact Bern slip while both fellowship folders sit closed on the far sill. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_may_14_amber_lamplight_after_doctorate_celebration",
                "atmosphere": "unhurried_sovereign_intimacy_between_two_free_adults",
            },
            cause="Doctorate celebration concludes cleanly leaving Konrad and newly minted Dr. Miriam Hale alone",
        ),
        "",
        "MIRIAM",
        "Doctor Miriam Hale. Say it once more so I stop expecting Arthur Gert to hand me a red pencil across the porch. Seven months ago we sat under rain on that exact ridge while you poured secret dark roast behind my back and wondered whether ninety percent of human choice simply bends to gravity. Today I stood in that same second-floor oak room completely on my own two feet while you kept every inch of your campus ban spotless down here on our cedar steps.",
        "And look at that far sill: both Burlington and Basel sitting untouched until next week because you still refuse to lean one ounce onto my scale. Come closer into the warm lamp, Konrad, and stop holding yourself two polite inches back as if a newly minted doctor needs extra room.",
        "",
        "She slips both palms smoothly up his linen collar, guiding his mouth slowly onto hers with unhurried adult certainty. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "radiant_grounded_season_5_act_1_curtain_poise -> deeply_warm_unarmored_closeness",
                "physiological": "slow_even_pulse_and_warm_breath_against_konrads_collar",
            },
            cause="Miriam meets Konrad completely free of every institutional clock on her defense night",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your mouth linger warm over mine before you trace softly across my jaw and down the quiet hollow of my throat. Slide this dark linen shirt off your shoulders so I can press my palms flush against the warmth of your chest and feel how steady your pulse stays when neither Harrisburg nor Bern has a key to our door.",
        "Yes... right there along the warm curve below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Slip both warm hands smoothly beneath the cotton along my waist and ribs and draw me all the way against you.",
        "",
        "Folded linen settles across the wooden bench as they sink together onto the heavy hearth quilt beneath May starlight. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_radiant_off_campus_pride -> deeply_present_unarmored_warmth",
            },
            cause="Konrad shares unhurried defense-night intimacy without steering Tuesday's fellowship choice",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this spring night. No parlor games, no scores kept, no schedules waiting on the table until sunrise. Monday brings Harrisburg and Zurich, Tuesday brings my own pen at noon, and tonight belongs wholly to the two of us. Hold me close against you, kiss me slowly, and let May night air keep watch until morning.",
    ])
    beats.append((p273, {
        "turn_metadata": {
            "beat_id": 273,
            "scene_title": "After the Distinction",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-14T22:15:00Z",
            "in_world_day_label": "Friday, May 14, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours",
            "calendar_check": "Advances monotonically +6h from Beat 272 (Fri May 14 4:15 PM) to Fri May 14 10:15 PM.",
            "why_cut_here": "Honors Miriam's unanimous doctorate with earned, trigger-free adult intimacy before Season 5 Act II's four-day transatlantic crucible ignites.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want one wholly unsteered, unclocked night of mutual belonging before Monday's Harrisburg, Zurich, and Tuesday noon fellowship crossroads",
                    "what_if_they_fail": "Institutional urgency or subtle steering would poison Miriam's wholly free Tuesday noon choice",
                    "why_now": "Friday May 14 night - the exact evening Miriam earned Dr. Miriam Hale unanimously with highest distinction",
                },
                "value_charge_flip": "intimacy_and_autonomy: celebratory_public_pride -> deeply_grounded_private_parity",
                "active_opposition_and_clock": "Mon May 17 PA Senate floor vote & Zurich Rectorate meeting + Tue May 18 noon fellowship deadline + Wed May 19 Congress + Fri May 21 Bern.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto complete mutual presence on a triumphant night while knowing Tuesday noon could place an ocean between them for thirteen months.",
            "pressure_and_dilemma": "Celebrate Miriam's earned doctorate with zero steering while respecting every intact cost: seventeen honest months left on Bern and permanent campus exile.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora's German BaFin 13.8% proof stands filed on Bern Docket 2028-09 ahead of Zurich's Monday rectorate meeting."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire prepares final six-state stability sheets for Harrisburg Monday and Congress Wednesday."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's Bern Open Archive Provenance Hearing stands calendared for May 21 with 6 clean clients shielded."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy whips his razor-thin Pennsylvania Senate floor margin ahead of Monday May 17."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She unanimously earned Dr. Miriam Hale with highest distinction today", "Konrad honored his permanent campus ban cleanly from Route 12", "Both Burlington and Basel-Geneva remain wholly unsteered until Tuesday May 18 noon"],
                    "falsely_believes": ["She still has a quiet Saturday morning before Bern's clerk adjusts the hearing day-of-week slip"],
                    "hides": ["How strongly Simone Deschamps's defense question pulled her imagination toward Europe's fifteen ministries"],
                    "must_not_know": ["What Zurich's Rectorate will vote Monday morning over Helvetia-Rhein's 2.4M CHF freeze"],
                    "nested_tom": ["Miriam knows Konrad feels the potential 13-month ocean ache deeply and respects him doubly for refusing to tilt her pen"],
                },
            },
            "cause_and_effect": "Beat 272 porch maple-cake celebration -> Because guests depart cleanly and both fellowship folders remain untouched on the sill -> Konrad and wholly trigger-free Dr. Miriam Hale share an unhurried, unarmored night ahead of Saturday morning's multi-continent briefing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Promises impulsively to stay in Vermont forever out of romantic gratitude after her defense.",
                    "original_chosen_reaction": "Savors earning Dr. Miriam Hale in full adult warmth while explicitly keeping both Burlington and Basel-Geneva untouched on the sill until Tuesday noon.",
                    "new_light_reframe": "Proves her deep love and her complete intellectual independence coexist without either erasing the other.",
                    "voice_fingerprint_check": "Grounded, ironic, unflinching academic candor ('stop expecting Arthur Gert to hand me a red pencil across the porch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet gratitude watching Miriam wear her earned doctorate without a trace of covert leverage anywhere in their lives.",
                    "whole_life_pressure": "Seventeen honest months remaining on Bern's October 2028 censure and Monday's twin transatlantic escalations waiting past the weekend.",
                    "sensory_perceptions": {"sight": "Amber lamplight on Miriam's signed doctoral commendation and Beat 16's creased card", "hearing": "Spring crickets and soft pine wind past open casements", "touch_and_kinesthetics": "Warmth of Miriam's palms along his chest and steady breath beside his throat", "smell": "Cedar planks, lilac air, and faint maple spice", "taste": "Clean mountain night air"},
                    "triggered_memories": ["Beat 1's rainy seminar library table where she first defined the remaining ten percent"],
                    "emotions": {"surface_emotion": "unhurried tender stillness", "hidden_underlying_emotion": "fierce quiet pride tempered by honest awareness of Tuesday noon's stakes"},
                    "needs": ["Be completely present with Miriam tonight without steering a single ounce of her future"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; complete sovereign joy grounded in seven months of unrigged scholarly work and equal adult partnership.",
                    "whole_life_pressure": "Three and a half days until Tuesday May 18 noon when she must sign either Burlington or Basel-Geneva.",
                    "sensory_perceptions": {"sight": "Konrad's unarmored face in warm amber lamp glow", "hearing": "Even breathing and distant spring water in the hollow", "touch_and_kinesthetics": "Warm hands curving steadily along her waist and ribs beneath soft cotton", "smell": "Clean linen and cedar hearth smoke", "taste": "Warmth of his mouth"},
                    "triggered_memories": ["Standing at Alder Ridge's oak lectern this morning knowing Konrad watched lawfully from Route 12"],
                    "emotions": {"surface_emotion": "radiant sensual warmth", "hidden_underlying_emotion": "deep quiet resolve to honor both her own craft and this love honestly come Tuesday"},
                    "needs": ["Hold one completely unclocked night before May's four-day crucible breaks"],
                    "intentions": "Stay wholly present in his arms until dawn.",
                    "internal_monologue": "Doctor Miriam Hale. No parlor strings, no campus favors, and both cities still resting clean on the sill until I hold the pen myself. Tonight nobody owns a minute of this cabin except us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule humming sharply as Zurich's Monday rectorate session nears.",
                    "whole_life_pressure": "Double-checking BaFin cross-tabulations before Saturday's Montpelier check-in.",
                    "sensory_perceptions": {"sight": "Two glowing spreadsheet monitors", "hearing": "Quiet Montpelier street", "touch_and_kinesthetics": "Wool socks curled on desk chair", "smell": "Mint tea", "taste": "Dry herbal finish"},
                    "triggered_memories": ["Christoph Baumann's grim voice announcing Helvetia-Rhein's 2.4M CHF freeze"],
                    "emotions": {"surface_emotion": "focused determination", "hidden_underlying_emotion": "real reluctance to see 18 innocent Zurich students hurt by Helvetia-Rhein's retaliation"},
                    "needs": ["Verify whether Zurich's Rectorate has public Swiss bridge options Monday"],
                    "intentions": "Prepare clean docket citations for Saturday morning's call.",
                    "internal_monologue": "Baumann thinks I want to burn his department down. I want Helvetia-Rhein off live consumers without letting a bank blackmail a university.",
                    "offscreen_activity": "Downloads Bern's corrected Friday May 21 calendar notice and checks Swiss National Science Foundation emergency bridge statutes.",
                },
            ],
        },
        "screenplay_beat": {"script": s273},
        "player_handoff": {
            "active_dilemma": "Friday night belongs wholly to Dr. Miriam Hale, while Saturday morning brings final weekend intelligence ahead of Monday's twin Harrisburg and Zurich showdowns.",
            "prompt": "How do you transition cleanly across the night into Saturday morning?",
        },
    }))

    # =========================================================================
    # BEAT 274: Sat May 15, 2027 - 8:30 AM | Route 12 Cabin | "The Weekend Ledger"
    # =========================================================================
    p274 = (
        "Cutting cleanly across a ten-hour-and-fifteen-minute overnight fade-to-black into sunlit Saturday "
        "morning at 8:30 AM, May fifteenth inside our Route 12 cedar cabin, I brew two steaming mugs of openly "
        "bought Briggs dark Sumatran coffee with the store receipt face-up beside Beat Sixteen's creased white "
        "index card, NEUP's hardcover, Miriam's doctoral commendation, and my intact October 2028 Bern censure "
        "slip. Sitting across the sunlit pine planks from Dr. Miriam Hale in her cream cardigan, I tap the "
        "speakerphone cleanly as Prof. Gert and Dr. Nora Lindholm connect from Montpelier's public reading room "
        "alongside Claire Hargrove and Dr. Rachel Solis dialing in ahead of their Sunday evening train to Harrisburg."
    )
    s274 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "May sunlight floods pine planks over two steaming Briggs dark Sumatran mugs, the face-up receipt, Beat Sixteen's card, and Miriam's doctoral commendation as Prof. Gert, Nora, Claire, and Rachel click live on speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "crisp_saturday_may_15_morning_sun_over_green_ridge",
                "atmosphere": "clear_weekend_briefing_locking_verified_may_17_to_21_calendar",
            },
            cause="Overnight fade-to-black transitions cleanly into Saturday morning operational coordination",
        ),
        "",
        "MIRIAM",
        "Eight-thirty, fresh Briggs pouring clean, and zero hurry anywhere on this ridge until Monday morning. Good morning, Montpelier and Boston. Tell us what landed overnight before Arthur eats the last slice of Ruth's maple cake.",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Too late on the maple cake, Doctor Hale; Ruth hid the final corner for my Saturday reading shift! Pension still proudly forfeited, Amherst's two fellows still honestly bridged to autumn, and one crisp procedural housecleaning item from Bern's clerk at seven AM: Docket 2028-09 formally corrected its day-of-week typo on Dr. Claudia Steiner's summons. May twenty-first is FRIDAY, NOT Thursday, so Bern's Open Archive Provenance Hearing convenes FRIDAY, MAY TWENTY-FIRST at fourteen-hundred Central European Time, eight AM Eastern! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bern_docket_2028_09_notice",
            magnitude=25,
            changes={
                "functional_or_digital_state": "clerk_corrected_summons_locking_open_archive_provenance_hearing_for_friday_may_21_2027_1400_cet",
            },
            cause="Bern Commission clerk issues formal calendar correction confirming Friday May 21 2027 at 14:00 CET",
        ),
        "",
        "NORA (OVER SPEAKER)",
        "That extra twenty-four hours actually matters, Konrad and Miriam, because Zurich's Rectorate does NOT wait until Friday! Rector Dr. Matthias Kopp, sixty-one, just convened Zurich's emergency executive vote for MONDAY, MAY SEVENTEENTH at fourteen-fifteen Swiss time, eight-fifteen our morning! Helvetia-Rhein Consumer Credit's syndicate sent Kopp a weekend ultimatum demanding Zurich denounce my public German BaFin bulletin as a sampling error or lose TWO-POINT-FOUR MILLION SWISS FRANCS permanently! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "knowledge_gained": "zurich_rector_matthias_kopp_convened_mon_may_17_1415_cet_vote_over_helvetia_rhein_2_4m_chf_ultimatum",
            },
            cause="Nora receives Zurich emergency rectorate schedule ahead of Monday morning",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "And lock our exact American sequence right beside Zurich, everyone! Rachel and I board the Sunday evening train to Harrisburg to stand behind Pennsylvania Insurance Commissioner Harold Bellamy when PA Senate Commerce Chair Senator William Rourke calls NHAA's Four-State Preemption Bill to the floor MONDAY at eleven-fifteen AM! Right now Harrisburg sits TWENTY-FIVE TO TWENTY-FIVE with two undecided central-Pennsylvania moderates holding the gavel!",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Our four Massachusetts Open Utility cities closed Friday at seventy-nine-point-six percent, Health Connector's three hundred eighty thousand adults sit smooth on zero-surcharge May first rates, AND we finished packaging our six-state zero-PII small-group stability proof alongside Julian Ferrara's own public DOI objection letter for every undecided Harrisburg senator! Zero HIPAA records touched, zero consulting across Konrad's October 2028 rail!",
        "",
        "MIRIAM",
        "Eight-fifteen Monday morning at Montpelier Reading Room for Zurich's rectorate call, eleven-fifteen Monday for Harrisburg's floor vote, Tuesday noon my own pen right here on pine, Wednesday Congress, and Friday May twenty-first Bern! Now hang up both phones cleanly; Saturday afternoon belongs strictly to Vermont woods before Monday breaks.",
    ])
    beats.append((p274, {
        "turn_metadata": {
            "beat_id": 274,
            "scene_title": "The Weekend Ledger",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-15T08:30:00Z",
            "in_world_day_label": "Saturday, May 15, 2027 - 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 15 minutes",
            "calendar_check": "Advances monotonically +10h 15m across overnight FADE TO BLACK from Beat 273 (Fri May 14 10:15 PM) to Sat May 15 8:30 AM; explicitly verifies Friday May 21, 2027 calendar math.",
            "why_cut_here": "Locks the exact verified five-day schedule (Mon May 17 Zurich/Harrisburg, Tue May 18 Miriam noon, Wed May 19 Congress, Fri May 21 Bern) cleanly after the fade-to-black.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition needs exact weekend alignment ahead of Monday's twin Zurich and Harrisburg votes while opposing forces accelerate donor blackmail and floor calendars",
                    "what_if_they_fail": "Zurich capitulates on BaFin Monday morning and Harrisburg passes preemption before Wednesday Congress",
                    "why_now": "Saturday May 15 morning - 48 hours before Monday's twin morning deadlines",
                },
                "value_charge_flip": "weekend_calm: celebratory_rest -> taut_synchronized_countdown",
                "active_opposition_and_clock": "Mon May 17 8:15 AM EDT (14:15 CET) Zurich Rectorate vote + Mon May 17 11:15 AM PA Senate floor vote (25-25 tie!) + Tue May 18 noon + Wed May 19 Congress + Fri May 21 Bern.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Both continents synchronized their hardest institutional squeeze onto the exact same Monday morning three hours apart.",
            "pressure_and_dilemma": "Support Zurich and Harrisburg lawfully strictly off-campus and unpaid without letting Monday's pressure spill onto Miriam's unsteered Tuesday noon choice.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Helvetia-Rhein's syndicate demands Zurich denounce Nora's BaFin audit before Monday's rectorate vote."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire heads to Harrisburg Sunday night carrying Massachusetts's clean May 1 health and utility data."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's Bern hearing officially locked for Friday, May 21, 2027 at 14:00 CET."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy faces a 25-25 Harrisburg floor tie with Senator William Rourke pushing NHAA's bill Monday at 11:15 AM."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Bern's clerk verified Friday May 21 at 14:00 CET", "Zurich Rector Dr. Matthias Kopp chairs Monday's 8:15 AM EDT vote over Helvetia-Rhein's 2.4M CHF ultimatum", "PA Senate stands 25-25 ahead of Monday 11:15 AM under Senator William Rourke"],
                    "falsely_believes": ["He cannot yet know whether Zurich's Rectorate will hold against donor blackmail"],
                    "hides": ["Quiet tension over what Tuesday noon's decision will mean for September"],
                    "must_not_know": ["What choice Miriam will sign Tuesday at noon"],
                    "nested_tom": ["Konrad knows Claire and Rachel are walking into a razor-thin Harrisburg floor ambush"],
                },
            },
            "cause_and_effect": "Beat 273 unclocked defense night -> Because Bern's clerk issues a verified Friday May 21 notice and Zurich/Harrisburg both lock Monday morning -> Act II compresses cleanly onto Monday May 17.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Delivers a solemn speech about impending doom across two continents.",
                    "original_chosen_reaction": "Jokes dryly about Ruth hiding the last slice of maple cake before dropping Bern's exact Friday May 21 calendar verification cleanly onto the table.",
                    "new_light_reframe": "Grounds a high-stakes multi-continent thriller in real lived Vermont warmth and procedural exactness.",
                    "voice_fingerprint_check": "Dry, warm Montpelier senior-fellow cadence ('Too late on the maple cake, Doctor Hale').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Steady morning clarity anchored by unhurried intimacy and clear respect for every intact boundary.",
                    "whole_life_pressure": "Keeping his unpaid October 2028 Bern rail spotless across Monday's calls and Wednesday's Washington trip.",
                    "sensory_perceptions": {"sight": "Face-up Briggs receipt beside Miriam's doctoral commendation", "hearing": "Gert, Nora, Claire, and Rachel crisp across the pine table speaker", "touch_and_kinesthetics": "Warm ceramic mug resting steady in his palm", "smell": "Dark Sumatran coffee and pine breeze", "taste": "Rich coarse-ground roast"},
                    "triggered_memories": ["Beat 256 Sunday morning coffee before Season 5 even began"],
                    "emotions": {"surface_emotion": "composed alert focus", "hidden_underlying_emotion": "quiet appreciation for one clean weekend afternoon in Vermont woods"},
                    "needs": ["Give Miriam an unpressured Saturday and Sunday before Monday's gauntlet"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; clear, grounded equilibrium balancing Monday's stakes against her sovereign Tuesday noon pen.",
                    "whole_life_pressure": "Seventy-five hours remaining before Tuesday May 18 noon.",
                    "sensory_perceptions": {"sight": "Morning light across green pines outside the window", "hearing": "Claire detailing Harrisburg's 25-25 split", "touch_and_kinesthetics": "Soft cream cardigan cuffs warm around her wrists", "smell": "Fresh dark Sumatran coffee", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 1's first Montpelier roast compared to this open sunlit receipt"],
                    "emotions": {"surface_emotion": "bright poised steadiness", "hidden_underlying_emotion": "quiet clarity crystallizing about which city she will sign Tuesday"},
                    "needs": ["Protect Saturday afternoon in the woods with Konrad before Monday's clocks fire"],
                    "intentions": "Take a quiet walk along the ridge trail with Konrad after breakfast.",
                    "internal_monologue": "Monday Zurich and Harrisburg, Tuesday noon my own pen, Wednesday Congress, Friday Bern. Let us walk the woods today while Vermont is green and quiet.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "Acute departmental dread colliding with twenty-eight years of Swiss scholarly integrity.",
                    "whole_life_pressure": "Eighteen Zurich doctoral students' autumn payroll hanging on Monday's Rectorate vote.",
                    "sensory_perceptions": {"sight": "Helvetia-Rhein's weekend syndicate ultimatum on his study desk", "hearing": "Zurich tram bells below Limmatquai", "touch_and_kinesthetics": "Stiff neck from reading 2024 export logs until 2 AM", "smell": "Black espresso", "taste": "Bitter roast"},
                    "triggered_memories": ["Voting to strip Martin Lindqvist's chair in 2026 believing Zurich was finally clean"],
                    "emotions": {"surface_emotion": "weathered academic defiance", "hidden_underlying_emotion": "cold rage realizing Helvetia-Rhein lied to him about scrubbing k = 0.138"},
                    "needs": ["Survive Rector Kopp's Monday meeting without letting a bank write university truth"],
                    "intentions": "Confront Helvetia-Rhein's syndicate terms directly before the Rectorate Monday afternoon.",
                    "internal_monologue": "They swore to my face they retired Martin's code in 2025. Now they hold eighteen young scholars' rent hostage to make me call German federal regulators liars.",
                    "offscreen_activity": "Pulls Zurich's internal 2024 software-build compliance logs ahead of Monday's 14:15 CET Rectorate vote.",
                },
            ],
        },
        "screenplay_beat": {"script": s274},
        "player_handoff": {
            "active_dilemma": "Weekend calm gives way to Monday morning's synchronized double crunch: Zurich's 8:15 AM EDT Rectorate vote over 2.4M CHF and Harrisburg's 11:15 AM PA Senate floor vote.",
            "prompt": "How do you step into Monday morning at Montpelier's public reading room?",
        },
    }))

    # =========================================================================
    # BEAT 275: Mon May 17, 2027 - 8:15 AM | Montpelier Public Reading Room | "Two-Point-Four Million in Zurich"
    # =========================================================================
    p275 = (
        "Advancing forty-seven hours and forty-five minutes past a quiet Vermont weekend to 8:15 AM Monday, "
        "May seventeenth (2:15 PM Zurich time) inside Montpelier's sunlit municipal public reading room wholly "
        "off Alder Ridge campus grounds, I sit cleanly two chairs back beside my intact October 2028 Bern "
        "censure slip (seventeen honest months still untouched, zero early commutation or Swiss fee sought) "
        "and NEUP's clothbound hardcover while Prof. Gert, Dr. Miriam Hale, and Dr. Nora Lindholm open the "
        "recorded municipal bridge straight to Zurich Chair Dr. Christoph Baumann and Rector Dr. Matthias Kopp "
        "emerging from Zurich's emergency Rectorate session. Holding completely still as Baumann turns sharp, "
        "raw anger onto Nora and me over six innocent PhD students' bridge-funding cliff, I answer strictly as "
        "an unpaid censured scholar once Baumann challenges my Vermont silence: reminding him plainly of "
        "Basel's 2021 freeze and Amherst's two honestly deferred fellows, and asking whether a twenty-eight-year "
        "Zurich chair lets a commercial lender use graduate rent to bury a verified 2027 consumer-harm archive "
        "rather than protecting his six clean clients and fighting for open Swiss public bridge funds in daylight."
    )
    s275 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Bright Monday sun crosses municipal oak. Konrad sits cleanly two chairs back beside his intact Bern slip as Nora, Miriam, and Prof. Gert lean over the speakerphone linking Zurich Chair Dr. Christoph Baumann and Rector Dr. Matthias Kopp in Switzerland. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "crisp_monday_may_17_morning_sun_over_municipal_tables",
                "atmosphere": "taut_transatlantic_confrontation_after_zurich_rectorate_vote",
            },
            cause="Monday May 17 crucible opens with Zurich Rectorate emergency decision at 14:15 CET",
        ),
        "",
        "RECTOR DR. MATTHIAS KOPP (OVER SPEAKER)",
        "Fourteen-eighteen Zurich time, Dr. Lindholm and Professor Gert, strictly on open administrative record confirming zero financial or institutional tie to Mr. Konrad Lindner prior to October 2028. Two minutes ago Zurich's Executive Rectorate voted FOUR TO THREE rejecting Helvetia-Rhein Consumer Credit's demand that this university denounce German BaFin's public bulletins or withdraw from Bern's Friday hearing!",
        "Hear the real invoice before anyone in Vermont applauds, however: Helvetia-Rhein's syndicate immediately converted their freeze into a formal thirty-day payroll suspension! Our reserves cover twelve of Dr. Baumann's eighteen doctoral researchers cleanly, leaving SIX INNOCENT PHD FELLOWS staring straight at a SIX-HUNDRED-THOUSAND-FRANC bridge cliff on June fifteenth!",
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Do you hear that number across an ocean, Dr. Lindholm?! Six twenty-five-year-olds in my hallway right now who never wrote one line of Martin Lindqvist's code, packing budget spreadsheets because Helvetia-Rhein just held their rent hostage! And Mr. Lindner sits quietly two chairs back in Vermont polishing his noble October 2028 halo while my restructured department bleeds six hundred thousand francs!",
        "",
        "NORA",
        "Watch where you aim that anger, Dr. Baumann! My Six-University audit cleared SIX of your seven 2024 clients so Article Forty-Seven shields them cleanly! I did NOT freeze your students' payroll; Helvetia-Rhein Consumer Credit froze it because they lied to your face in 2025 and are still harvesting German and Austrian workers at k equals zero-point-one-three-eight today! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Nora holds firm on open provenance while defending the 6 clean scrubbed clients",
        ),
        "",
        "Silence stretches across the Swiss bridge as Konrad delivers his single unpaid scholarly question naming Basel's 2021 freeze and Amherst's honest cost. On the Zurich line, Baumann's sharp anger drops cleanly into grim, unmistakable academic iron. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_rectorate_payroll_shield",
            trigger_id="trg_zurich_rectorate_payroll_shield",
            targets=["npc_christoph_baumann"],
            magnitude=75,
            changes={
                "name": "The Rectorate Payroll Shield",
                "activation_status": "active",
                "condition": "Whenever a commercial donor freezes graduate stipends to compel Zurich's restructured Behavioral Economics Chair to seal verified 2027 consumer-harm archives, Dr. Christoph Baumann's twenty-eight-year Swiss academic-independence pride compels him to place Zurich's authenticated 2024 internal build-hash provenance onto Bern's open record and secure public Swiss science bridge grants for innocent PhD fellows rather than surrendering to donor blackmail.",
                "exceptions": [
                    "Strictly protects Zurich's six verified scrubbed 2024 commercial clients under Swiss Article 47",
                    "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure or paying him any Swiss franc prior to October 2028",
                    "Suspended if Bern's Commission formally dismisses German BaFin's 13.8% harm proof as statistically unverified on Friday May 21"
                ],
                "hard_invariants": [
                    "Dr. Christoph Baumann acts strictly as Zurich's independent department chair defending academic sovereignty and innocent doctoral payroll",
                    "Cannot be dissolved until both Helvetia-Rhein's 2024 export provenance is resolved in public daylight and Zurich's 18 innocent PhD fellows are bridged without donor hush conditions"
                ],
                "intensity_driver": "helvetia_rhein_2_4m_chf_payroll_freeze_and_600k_chf_six_fellow_bridge_cliff",
                "cooldown_or_timer_hours": 336.0,
            },
            cause="Konrad's unpaid scholarly reminder of Basel's 2021 freeze and Amherst's honest deferrals hooks Baumann's 28-year Swiss academic-independence pride",
        ),
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Damn it, Lindner... stop being right from two chairs back! You are right: Helvetia-Rhein's director swore to my face last year they scrubbed Martin's friction in 2025, and today they tried to buy my Rectorate's tongue with graduate rent! Hear my word on Rector Kopp's own record, Dr. Lindholm: Zurich is NOT calling BaFin liars, and we are NOT sealing live consumer harm for two-point-four million francs! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_christoph_baumann",
            magnitude=50,
            changes={
                "emotional": "hostile_protective_anger -> flinty_sovereign_academic_resolve",
                "social_relational": "refuses_helvetia_rhein_donor_blackmail_after_4_to_3_rectorate_vote",
                "knowledge_gained": "six_of_eighteen_zurich_phd_fellows_face_600k_chf_june_15_bridge_cliff",
            },
            cause="Baumann aligns with academic sovereignty against Helvetia-Rhein's retaliatory payroll freeze",
        ),
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Keep my six clean scrubbed clients sealed under Article Forty-Seven, keep your October 2028 censure untouched, and help me bridge six innocent young scholars cleanly through public Swiss science funds! Friday at fourteen-hundred in Bern, Helvetia-Rhein meets an unbought Zurich chair. Good morning!",
    ])
    beats.append((p275, {
        "turn_metadata": {
            "beat_id": 275,
            "scene_title": "Two-Point-Four Million in Zurich",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-05-17T08:15:00Z",
            "in_world_day_label": "Monday, May 17, 2027 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "47 hours 45 minutes",
            "calendar_check": "Advances monotonically +47h 45m from Beat 274 (Sat May 15 8:30 AM) to Mon May 17 8:15 AM EDT (14:15 CET in Zurich).",
            "why_cut_here": "Delivers genuine institutional friction and plants Season 5 Act II Trigger #1 (`trg_zurich_rectorate_payroll_shield` on Dr. Christoph Baumann) while locking a real 600,000 CHF bridge scar onto six innocent Zurich PhD students.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Baumann and Kopp need to protect 18 innocent Zurich PhD students without bowing to Helvetia-Rhein's donor censorship demand",
                    "what_if_they_fail": "Six innocent PhD fellows lose payroll June 15 OR Zurich sells out BaFin's 13.8% public harm proof",
                    "why_now": "Monday May 17 8:15 AM EDT / 14:15 CET - minutes after Zurich's 4-to-3 Rectorate vote",
                },
                "value_charge_flip": "zurich_chair_stance: adversarial_defensive -> reluctant_sovereign_ally_under_600k_chf_fire",
                "active_opposition_and_clock": "Helvetia-Rhein's 2.4M CHF suspension & June 15 600k CHF cliff + Harrisburg PA Senate floor vote in 3 hours + Fri May 21 Bern hearing.",
                "someone_behaves_badly": "Dr. Christoph Baumann snaps bitterly at Nora and Konrad from Zurich over six innocent students' payroll before recognizing Helvetia-Rhein betrayed him first.",
            },
            "core_problem": "Refusing donor blackmail saves Zurich's scholarly soul on a 4-to-3 vote while immediately exposing six innocent graduate fellows to a real 600,000 CHF June 15 cliff.",
            "pressure_and_dilemma": "Hold Helvetia-Rhein accountable on Friday without abandoning six clean 2024 clients or pretending Zurich's payroll wound disappears magically.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora stands firm on BaFin's 13.8% proof while affirming the 6 scrubbed clients stay sealed under Article 47."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire stands three hours from Harrisburg's 11:15 AM PA Senate floor vote."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Zurich's 4-to-3 vote keeps Bern's Friday May 21 Open Archive Provenance Hearing fully contested."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy enters the Harrisburg capitol ahead of Senator William Rourke's 11:15 AM roll call."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Newly planted on Baumann via Konrad's unpaid scholarly reminder; binds Baumann to defend academic sovereignty and shield innocent PhD students via public bridge funds."},
            ],
            "who_knows_what": {
                "npc_christoph_baumann": {
                    "knows": ["Zurich's Rectorate voted 4-to-3 against Helvetia-Rhein's ultimatum", "Six of eighteen PhD fellows face a 600,000 CHF June 15 cliff", "Six of seven 2024 clients scrubbed friction cleanly while Helvetia-Rhein lied to him"],
                    "falsely_believes": ["Friday's Bern hearing may still leave Helvetia-Rhein room to keep partial funding alive if settled cleanly"],
                    "hides": ["Quiet terror about looking six young scholars in the eye this afternoon"],
                    "must_not_know": ["That Helvetia-Rhein is already drafting a German-Swiss cross-border injunction to block BaFin linkage in Bern"],
                    "nested_tom": ["Baumann realizes Nora's surgical sparing of the 6 clean clients means she is not out to burn Zurich down"],
                },
            },
            "cause_and_effect": "Beat 274 Zurich emergency schedule -> Because Rector Kopp holds a 4-to-3 vote against Helvetia-Rhein and Konrad invokes Basel/Amherst's unbought standard -> Baumann binds trg_zurich_rectorate_payroll_shield while Zurich absorbs a real 600,000 CHF six-fellow bridge cliff.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_christoph_baumann",
                    "obvious_cliche_reaction": "Instantly apologizes humbly to Nora and promises eternal friendship.",
                    "original_chosen_reaction": "Snaps fiercely over six innocent students' rent first, then pivots out of sheer proud Swiss anger at Helvetia-Rhein lying to him, demanding real public bridge work rather than applause.",
                    "new_light_reframe": "Turns a Season 5 Act I antagonist into a deeply human, sharply voiced institutional counterweight carrying real budget blood.",
                    "voice_fingerprint_check": "Blunt Swiss-academic precision ('polishing his noble October 2028 halo while my restructured department bleeds six hundred thousand francs').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere respect watching a fifty-four-year-old Swiss chair choose academic independence despite a real 600,000 CHF payroll wound.",
                    "whole_life_pressure": "Three hours until Harrisburg's PA Senate preemption vote and twenty-eight hours until Miriam's Tuesday noon decision.",
                    "sensory_perceptions": {"sight": "Nora's steady posture opposite the glowing red speakerphone lamp", "hearing": "Baumann's clipped Zurich voice cracking with proud defiance", "touch_and_kinesthetics": "Cool oak chair arm beneath his folded hands", "smell": "Library bindings and fresh dark coffee", "taste": "Clean morning roast"},
                    "triggered_memories": ["Beat 151 President Richard Halstead choosing academic integrity in Amherst despite two fellows deferring"],
                    "emotions": {"surface_emotion": "grave unhurried calm", "hidden_underlying_emotion": "deep recognition of how steep honest independence actually costs"},
                    "needs": ["Keep his October 2028 Bern rail spotless while monitoring Harrisburg at 11:15 AM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule burning clean alongside unexpected respect for Baumann's 4-to-3 stand.",
                    "whole_life_pressure": "Need to call Sabine Hofstetter immediately about Swiss National Science Foundation emergency bridge grants.",
                    "sensory_perceptions": {"sight": "Her BaFin 13.8% printouts beside Konrad's clothbound hardcover", "hearing": "Baumann declaring Helvetia-Rhein meets an unbought chair Friday", "touch_and_kinesthetics": "Pen capped tight between her fingers", "smell": "Paper and rain-washed air", "taste": "Dry espresso"},
                    "triggered_memories": ["Amherst's six-university charter holding without cheap bailouts in February"],
                    "emotions": {"surface_emotion": "razor-sharp vigilance", "hidden_underlying_emotion": "fierce relief that Zurich did not cave to bank money"},
                    "needs": ["Coordinate with Sabine Hofstetter on lawful SNSF bridge eligibility before Friday"],
                    "intentions": "Call Geneva right after Harrisburg's 11:15 AM roll call finishes.",
                    "internal_monologue": "Baumann hated admitting Konrad was right, and he still stood up to two-point-four million francs. Now we make sure six innocent kids do not starve for telling the truth.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; sober empathy watching real institutional costs land cleanly in Zurich.",
                    "whole_life_pressure": "Twenty-eight hours until Tuesday May 18 noon.",
                    "sensory_perceptions": {"sight": "Konrad's hands quiet beside his intact Bern slip", "hearing": "Rector Kopp tallying four to three", "touch_and_kinesthetics": "Leather satchel resting beside her knee", "smell": "Old cedar library shelves", "taste": "Warm black coffee"},
                    "triggered_memories": ["Simone Deschamps explaining how Europe's fifteen ministries watch every Swiss archive test"],
                    "emotions": {"surface_emotion": "sober attentive poise", "hidden_underlying_emotion": "growing conviction that Europe's post-charter fight needs boots on the ground"},
                    "needs": ["Monitor Harrisburg cleanly with Arthur and Nora, then meet Tobias and Konrad across from Briggs at 4:40 PM"],
                    "intentions": "Stay steady through Monday's 11:15 AM PA Senate vote.",
                    "internal_monologue": "Four to three in Zurich, six fellows on a June fifteenth cliff, and nobody blinked. That is the exact continent asking me to show up in September.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_harold_bellamy",
                    "entity_type": "human",
                    "unconscious_effects": "trg_naic_model_transparency_floor locked tight three hours ahead of Harrisburg's floor roll call.",
                    "whole_life_pressure": "Two undecided central-Pennsylvania senators still weighing Pittsburgh hospital letters.",
                    "sensory_perceptions": {"sight": "Pennsylvania Capitol rotunda marble", "hearing": "Buzzing legislative caucus hall", "touch_and_kinesthetics": "Heavy briefcase gripping Rachel's six-state stability binders", "smell": "Floor wax and dark coffee", "taste": "Sharp diner roast"},
                    "triggered_memories": ["Twenty-five years protecting Pennsylvania small-group policyholders from rate shocks"],
                    "emotions": {"surface_emotion": "granite caucus focus", "hidden_underlying_emotion": "taut awareness that losing home-state PA torpedoes Congress Wednesday"},
                    "needs": ["Hold 26 votes against Senator William Rourke at 11:15 AM"],
                    "intentions": "Walk both undecided senators straight through Rachel's NY 6.4% debunking and Ferrara's DOI letter.",
                    "internal_monologue": "Rourke thinks Meredith O'Sullivan bought this chamber. Wait until central Pennsylvania reads Julian Ferrara's own letter calling their hardcover stunt a crop.",
                    "offscreen_activity": "Briefs two undecided Pennsylvania senators alongside Claire Hargrove and Dr. Rachel Solis outside the Senate floor doors.",
                },
            ],
        },
        "screenplay_beat": {"script": s275},
        "player_handoff": {
            "active_dilemma": "Zurich's 4-to-3 stand just held at the steep cost of a 600,000 CHF six-fellow cliff, and three hours later Pennsylvania's Senate calls roll on NHAA's Four-State Preemption Bill.",
            "prompt": "How do you monitor Monday's 11:15 AM Harrisburg floor vote from Montpelier's public reading room?",
        },
    }))

    # =========================================================================
    # BEAT 276: Mon May 17, 2027 - 11:25 AM | Montpelier Public Reading Room | "Twenty-Six to Twenty-Four"
    # =========================================================================
    p276 = (
        "Advancing three hours and ten minutes inside Montpelier's sunlit municipal public reading room to "
        "11:25 AM Monday, May seventeenth while remaining strictly behind my unpaid author rail beside my "
        "intact October 2028 Bern censure slip and NEUP's clothbound hardcover (zero Harrisburg lobbying or "
        "insurance consulting spoken), I watch Pennsylvania's live public Senate chamber broadcast beside Prof. "
        "Gert, Dr. Miriam Hale, and Dr. Nora Lindholm as Commerce Chair Senator William Rourke calls the final "
        "roll on NHAA's Four-State Algorithmic Trade-Secret Preemption Bill. Listening closely as Commissioner "
        "Harold Bellamy, Claire Hargrove, and Dr. Rachel Solis patch straight onto our municipal speakerphone "
        "from the Harrisburg rotunda the instant the clerk announces the two-vote margin, I absorb Meredith "
        "O'Sullivan's immediate multi-state and Congressional counter-strike without blinking."
    )
    s276 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - LATE MORNING",
        "",
        "Pennsylvania's public Senate tally flashes red and green on Nora's muted laptop screen: TWENTY-FOUR AYES, TWENTY-SIX NAYS. Seconds later, Harrisburg's granite rotunda echoes crisp over the reading-room speakerphone as Konrad stays silent two chairs back beside his intact Bern slip. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_model_transparency_floor",
            trigger_id="trg_naic_model_transparency_floor",
            targets=["npc_harold_bellamy"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Harold Bellamy's Six-State Model Transparency Floor and uncropped Ferrara proof defeat PA Senate preemption 26-24",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Twenty-six Nays, twenty-four Ayes! By TWO VOTES, Pennsylvania just killed Senator William Rourke's Algorithmic Trade-Secret Preemption Bill right on his own Senate floor! Do you know what flipped both undecided central-Pennsylvania moderates five minutes before roll call? Not speeches, Claire! Rachel's single-page audit proving NHAA's six-point-four-percent New York reserve deficit came from ONE out-of-network private-equity hospital dispute, laid right beside Julian Ferrara's own public letter blasting Meredith O'Sullivan for cropping his hardcover dissent!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Every single row zero-PII, every decimal open, and Massachusetts's May first zero-surcharge rate lock standing unbroken beside Pennsylvania, Connecticut, Minnesota, Vermont, and Colorado! Now wipe every smile clean off your faces in Montpelier, because Meredith O'Sullivan did NOT wait for the gavel to cool! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire pivots straight from Harrisburg's 26-24 hold into O'Sullivan's synchronized Illinois, Texas, and Wednesday Congress counter-strike",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Two minutes after Harrisburg hit twenty-six Nays, NHAA's wire exploded on THREE fronts! First, Illinois's House Insurance Committee just advanced their mirror trade-secret preemption bill ELEVEN TO SEVEN! Second, Texas's Senate calendar locked a late-May floor slot! Third, O'Sullivan just lodged her pre-filed Wednesday House Energy and Commerce witness list placing Commonwealth Metro Health CFO Thomas Reynolds squarely in SLOT ONE! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_house_ec_witness_list_may_19",
            magnitude=50,
            changes={
                "ownership_possession": "filed_with_house_energy_and_commerce_health_subcommittee",
                "functional_or_digital_state": "places_commonwealth_metro_cfo_thomas_reynolds_in_slot_one_for_wed_may_19_with_new_federal_preemption_draft",
            },
            cause="O'Sullivan responds to PA 26-24 defeat by advancing Illinois 11-7 and locking Commonwealth Metro CFO Thomas Reynolds in slot one for Wednesday Congress",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Worse still, Claire and Nora: Thomas Reynolds is NOT claiming Massachusetts kicked Commonwealth Metro off their nine-million-dollar Northstar contract! He is coming to Rayburn Room Twenty-One-Twenty-Three Wednesday morning to swear that fifty-state denominator filings cost hospitals millions in compliance overhead and widen commercial stop-loss spreads! We catch the afternoon train to Washington tomorrow; Dr. Hale, Konrad, if you ride south after Tuesday noon, meet us at Capitol Hill coffee at five-thirty sharp! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_harold_bellamy",
            magnitude=25,
            changes={
                "emotional": "granite_caucus_focus -> grim_hard_won_vigilance",
                "knowledge_gained": "pa_preemption_defeated_26_to_24_while_illinois_advanced_11_to_7_and_cfo_thomas_reynolds_locked_slot_one_wednesday",
            },
            cause="Bellamy wins Harrisburg by 2 votes only to face immediate Illinois/Texas escalation and CFO Reynolds's compliance-cost testimony Wednesday",
        ),
        "",
        "PROF. GERT",
        "Twenty-six to twenty-four in Harrisburg and four to three in Zurich inside one single Monday morning, and NOT ONE easy victory on either ocean! Nora, call Sabine Hofstetter on Swiss bridge funds now; Konrad and Miriam, you have an afternoon coffee across from Briggs with Tobias at four-forty, and tomorrow noon belongs strictly to Doctor Miriam Hale.",
    ])
    beats.append((p276, {
        "turn_metadata": {
            "beat_id": 276,
            "scene_title": "Twenty-Six to Twenty-Four",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-05-17T11:25:00Z",
            "in_world_day_label": "Monday, May 17, 2027 - 11:25 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 10 minutes",
            "calendar_check": "Advances monotonically +3h 10m from Beat 275 (Mon May 17 8:15 AM) to Mon May 17 11:25 AM.",
            "why_cut_here": "Delivers Harrisburg's razor-thin 26-24 defeat of PA preemption AND immediately answers with 'yes, but at a steep cost' via Illinois 11-7, Texas floor scheduling, and Commonwealth Metro CFO Thomas Reynolds's Wednesday compliance-cost ambush.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bellamy, Claire, and Rachel need to convert their 2-vote PA survival into a Congressional floor block before Illinois, Texas, and CFO Thomas Reynolds shatter their six-state model",
                    "what_if_they_fail": "Congress buys Reynolds's compliance-overhead argument Wednesday and preempts Chapter 176J and Rutledge across all 50 states",
                    "why_now": "Monday May 17 11:25 AM - minutes after Harrisburg votes 26-24 and 46 hours before Rayburn Room 2123 opens",
                },
                "value_charge_flip": "preemption_fight: pennsylvania_saved_by_two_votes -> multi_state_and_federal_compliance_ambush",
                "active_opposition_and_clock": "Tue May 18 noon Miriam choice + Tue May 18 5:30 PM DC briefing + Wed May 19 9:30 AM House Energy & Commerce + Illinois/Texas + Fri May 21 Bern.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning Pennsylvania by two votes exposes NHAA's deeper resilience: Illinois advances 11-7 and CFO Thomas Reynolds shifts the federal attack from trade secrecy to credible hospital compliance overhead.",
            "pressure_and_dilemma": "Prepare an airtight zero-PII empirical rebuttal to CFO Reynolds's compliance-overhead testimony before Wednesday morning while keeping Tuesday noon 100% unpressured for Miriam.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora pivots to Geneva bridge outreach for Zurich's six fellows while keeping BaFin's 13.8% proof locked for Friday Bern."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire anchors Massachusetts's clean May 1 proof through Harrisburg's 26-24 win into Wednesday's federal hearing."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Bern Docket 2028-09 stays set for Friday May 21 14:00 CET."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "firing", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy's Six-State Model Floor just survived Harrisburg 26-24; Wednesday Congress is its decisive empirical test."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann prepares Zurich's internal 2024 compliance chain while confronting the 600,000 CHF June 15 six-fellow cliff."},
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["PA Senate defeated preemption 26-24", "Illinois House committee passed mirror preemption 11-7", "Commonwealth Metro CFO Thomas Reynolds sits slot one Wednesday citing hospital compliance overhead"],
                    "falsely_believes": ["Reynolds's overhead figure is probably inflated guesswork rather than an audited line item"],
                    "hides": ["Exhaustion from riding trains across three states on a civil-servant salary"],
                    "must_not_know": ["That Reynolds's exact $1.9M figure hides $1.4M in Northstar parent proprietary integration fees inside CHIA filings"],
                    "nested_tom": ["Claire knows Harold Bellamy is walking into Wednesday knowing a single federal slip erases his Harrisburg triumph"],
                },
            },
            "cause_and_effect": "Beat 275 Zurich 4-to-3 stand -> Because Harrisburg votes 26-24 against preemption off Rachel's debunking and Ferrara's DOI letter -> O'Sullivan immediately advances Illinois 11-7 and deploys Commonwealth Metro CFO Thomas Reynolds's compliance-overhead weapon for Wednesday Congress.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harold_bellamy",
                    "obvious_cliche_reaction": "Declares victory over national preemption and celebrates his home-state triumph.",
                    "original_chosen_reaction": "Marks the two-vote Harrisburg save briskly and immediately flags the exact danger of CFO Thomas Reynolds's credible compliance-cost angle Wednesday.",
                    "new_light_reframe": "Elevates Meredith O'Sullivan and CFO Reynolds into genuinely smart, non-cartoonish policy adversaries.",
                    "voice_fingerprint_check": "Crisp, practical actuary-commissioner shorthand ('Not speeches, Claire!', 'two undecided central-Pennsylvania moderates').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp strategic alertness noticing how O'Sullivan shifted the battleground from hidden copays to administrative compliance friction.",
                    "whole_life_pressure": "Respecting his unpaid Bern rail while leaving Tuesday morning wholly clear for Miriam's unsteered choice.",
                    "sensory_perceptions": {"sight": "Green 26-Nay tally on Nora's laptop beside his clothbound hardcover", "hearing": "Bellamy's Harrisburg triumph immediately shadowed by Illinois and Reynolds", "touch_and_kinesthetics": "Hands folded calm on oak two chairs back", "smell": "Spring breeze off municipal grass", "taste": "Cooled dark coffee"},
                    "triggered_memories": ["Beat 251 Commonwealth Metro lawfully keeping its $9M Northstar contract under open rules"],
                    "emotions": {"surface_emotion": "composed observant focus", "hidden_underlying_emotion": "admiration for how clean a lawful opponent's counter-move can be"},
                    "needs": ["Keep Tuesday morning completely open for Miriam, then buy two self-paid Amtrak coach tickets south to DC after noon"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; sharp appreciation for how Season 4's honest non-sweep of Commonwealth Metro now echoes straight into Congress.",
                    "whole_life_pressure": "Twenty-four hours and thirty-five minutes until Tuesday noon.",
                    "sensory_perceptions": {"sight": "Prof. Gert's dry approving nod across the reading table", "hearing": "Bellamy inviting them to DC at 5:30 PM tomorrow", "touch_and_kinesthetics": "Warm linen sleeve resting over her satchel strap", "smell": "Old library oak", "taste": "Clean air"},
                    "triggered_memories": ["Judge Takahashi confirming Commonwealth Metro stayed free to keep Northstar under neutral law"],
                    "emotions": {"surface_emotion": "lucid grounded focus", "hidden_underlying_emotion": "tender anticipation of meeting Konrad across from Briggs at 4:40 PM"},
                    "needs": ["Have one completely unarmored conversation with Konrad this afternoon before signing Tuesday at noon"],
                    "intentions": "Meet Tobias and Konrad across from Briggs at 4:40 PM.",
                    "internal_monologue": "Harrisburg held by two votes, Zurich held by one, and now Commonwealth Metro walks into Congress. And right in the middle of both oceans sits my own pen tomorrow at noon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_meredith_osullivan",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, unsentimental chess discipline shrugging off PA's two-vote loss by accelerating Illinois, Texas, and CFO Reynolds.",
                    "whole_life_pressure": "Prepping CFO Thomas Reynolds's exact numbers for Wednesday 9:30 AM in Rayburn Room 2123.",
                    "sensory_perceptions": {"sight": "Illinois 11-7 committee alert on her tablet", "hearing": "Capitol Hill car horns outside her K Street office", "touch_and_kinesthetics": "Crisp suit cuff aligned beside Reynolds's testimony binder", "smell": "Fresh ink and espresso", "taste": "Sparkling water"},
                    "triggered_memories": ["Losing a state round in 2022 and winning the federal preemption floor four days later"],
                    "emotions": {"surface_emotion": "icy unruffled command", "hidden_underlying_emotion": "sharp satisfaction locking Commonwealth Metro's CFO into slot one"},
                    "needs": ["Make House Energy & Commerce believe 50-state denominator compliance drains hospital budgets"],
                    "intentions": "Rehearse Reynolds's $1.9M compliance and 3.2% spread testimony without mentioning punitive copays once.",
                    "internal_monologue": "Harold Bellamy won Harrisburg by two votes on an old NY report. Wednesday morning he has to argue with a Massachusetts hospital CFO who lawfully kept his contract and still bled one point nine million in paperwork.",
                    "offscreen_activity": "Finalizes CFO Thomas Reynolds's pre-filed Wednesday House Energy & Commerce written testimony and confirms Thursday May 27 Texas Senate floor calendaring.",
                },
            ],
        },
        "screenplay_beat": {"script": s276},
        "player_handoff": {
            "active_dilemma": "Both Monday morning votes survived on razor margins while Illinois, Texas, and Wednesday's Congressional ambush surge forward; now Monday afternoon turns straight toward Dr. Miriam Hale's Tuesday noon crossroads.",
            "prompt": "How do you meet Tobias and Miriam at 4:40 PM across from Briggs Coffee Roasters?",
        },
    }))

    return beats


def build_beats_277_to_280() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 277-280 (Mon May 17 PM -> Tue May 18 PM, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 277: Mon May 17, 2027 - 4:40 PM | Montpelier Corner Cafe | "The Eve of Noon"
    # =========================================================================
    p277 = (
        "Advancing five hours and fifteen minutes into warm Monday afternoon sunlight at 4:40 PM, May seventeenth "
        "inside the wooden back booth of Montpelier's corner cafe directly across from Briggs Coffee Roasters, "
        "I set two steaming mugs of openly bought dark Sumatran coffee with the store receipt face-up beside "
        "Beat Sixteen's creased white index card and my intact October 2028 Bern censure slip as lawfully "
        "cleared off-clock Tobias Marsh stops by for two warm, strictly non-legal minutes to toast newly "
        "minted Dr. Miriam Hale before driving north to Burlington. Once Tobias steps out into May sun and "
        "wholly trigger-free Miriam spreads both Tuesday noon contracts across pine, pressing straight past "
        "calm poise to confront whether thirteen months across an ocean quietly turns two lovers into polite "
        "Sunday phone calls, I answer with zero parlor distance and zero steering: admitting bluntly that an "
        "ocean will ache every dark winter evening down Route Twelve, AND refusing to let fear make either of "
        "us pretend a smaller room stays honest."
    )
    s277 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - LATE AFTERNOON",
        "",
        "Late May gold slants across Briggs Coffee Roasters opposite tall glass. Tobias Marsh stands briefly beside the pine booth holding a paper pastry bag before sliding both hands cleanly into his jacket pockets. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=25,
            changes={
                "lighting": "warm_monday_may_17_afternoon_gold_opposite_briggs",
                "atmosphere": "raw_unarmored_adult_honesty_nineteen_hours_before_miriams_choice",
            },
            cause="Tobias offers brief non-legal friendship farewell leaving Konrad and Miriam alone before Tuesday noon",
        ),
        "",
        "TOBIAS",
        "Ninety seconds flat, zero legal shop talk under Judge Morales's spotless clearance, and strictly one personal delivery: lemon tarts from Montpelier's bakery for newly minted Doctor Miriam Hale! Burlington appellate chambers wraps my spring docket Friday before First Circuit onboarding, so whatever city your pen picks tomorrow at noon, Miriam, just promise you do not forget two old Vermont friends who knew you back when rain leaked over North Hall!",
        "",
        "MIRIAM",
        "Never a chance, Tobias, and thank you for driving me up that hill Friday morning without one piece of unsolicited advice. Drive safe north along the lake!",
        "",
        "The storefront bell chimes shut behind Tobias. Miriam sets both NDA-free contracts flat beside Beat Sixteen's creased card and the face-up Briggs receipt, her voice dropping raw and unguarded across pine. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "sober_attentive_poise -> raw_unshielded_pre_decision_vulnerability",
                "cognitive_beliefs": "refuses_stoic_comfort_and_confronts_real_cost_of_13_month_atlantic_distance_head_on",
            },
            cause="Miriam names her deepest adult fear directly nineteen hours before Tuesday noon",
        ),
        "",
        "MIRIAM",
        "Stop looking so calm and noble across that coffee cup for sixty seconds, Konrad, because right now calm dignity is driving me slightly crazy! Nineteen hours from this minute I put black ink onto either Burlington or Basel-Geneva, and do you want to hear the ugliest honest fear sitting inside my chest?",
        "It is NOT failing fifteen European ministries, and it is NOT missing snowstorms on Route Twelve. It is wondering whether thirteen real months across an ocean while you finish October 2028 cleanly in Vermont quietly turns two people who fought off three courts into polite fifteen-minute Sunday phone calls! Do not hand me a polished Swiss proverb about distance making love stronger; tell me straight whether you are afraid of that too!",
        "",
        "Miriam watches Konrad's unguarded face closely as he admits the raw winter ache cleanly without putting half a gram onto either folder. Her shoulders drop half an inch out of sharp tension into fierce, luminous clarity. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "composed_observant_focus -> unarmored_honest_vulnerability",
            },
            cause="Konrad drops European stoicism to admit real fear of 13 months of distance while still refusing to steer Miriam's choice",
        ),
        "",
        "MIRIAM",
        "There. Thank you for letting me see it actually scares you too instead of standing behind marble glass. Look at what you still refused to do even while admitting it hurts: you never once touched Burlington's folder, never once asked Bern for a single day off October 2028, and never once suggested a smaller room stays honest.",
        "I am NOT signing tonight, Konrad. Put both folders back inside my satchel, buy two fresh pounds of dark Sumatran across the street, and take me home to Route Twelve before sunset. Tomorrow at noon I hold the pen in bright daylight with both eyes wide open.",
    ])
    beats.append((p277, {
        "turn_metadata": {
            "beat_id": 277,
            "scene_title": "The Eve of Noon",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-05-17T16:40:00Z",
            "in_world_day_label": "Monday, May 17, 2027 - 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m from Beat 276 (Mon May 17 11:25 AM) to Mon May 17 4:40 PM.",
            "why_cut_here": "Delivers raw, unvarnished adult relational friction nineteen hours before Tuesday noon without a shred of manipulation or steering.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam demands Konrad drop stoic armor and confess his real fear of 13 months across an ocean without tilting her Tuesday choice",
                    "what_if_they_fail": "Polite stoicism hides real human cost and turns an honest decision into silent resentment",
                    "why_now": "Monday May 17 4:40 PM - nineteen hours before Tuesday May 18 noon deadline",
                },
                "value_charge_flip": "relational_candor: stoic_restraint -> raw_shared_truth_without_steering",
                "active_opposition_and_clock": "19 hours 20 minutes until Tue May 18 noon fellowship deadline + Wed May 19 Congress + Fri May 21 Bern.",
                "someone_behaves_badly": "Miriam snaps sharply at Konrad's calm poise ('right now calm dignity is driving me slightly crazy!'), refusing polished nobility when real fear is in the room.",
            },
            "core_problem": "Refusing to steer someone you love can accidentally look like emotional distance unless you are willing to show the real ache without using it as leverage.",
            "pressure_and_dilemma": "Name the real terror of thirteen months across an ocean honestly while keeping zero grams of pressure on Miriam's pen.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora coordinates with Geneva on SNSF bridge grants ahead of Friday's Bern hearing."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel pack Harrisburg files for Tuesday's afternoon train to Washington."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's Friday May 21 Bern hearing stands four days away."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy travels from Harrisburg toward Washington carrying six-state data and a quiet Wednesday surprise."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann audits Zurich's 2024 internal build logs while six fellows face June 15."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad genuinely fears 13 months of ocean distance AND still refuses to shrink her work or touch Bern's clock", "Tobias remains spotless and off-legal-case"],
                    "falsely_believes": ["Nothing hidden here; she sees both horns clearly"],
                    "hides": ["That in her own mind, Basel-Geneva has already pulled cleanly ahead of Burlington"],
                    "must_not_know": ["What exact $1.9M compliance figure Commonwealth Metro CFO Thomas Reynolds pre-filed for Wednesday Congress"],
                    "nested_tom": ["Miriam knows Konrad will keep his word whether she picks Vermont or Switzerland"],
                },
                "npc_tobias": {
                    "knows": ["Miriam earned Dr. Miriam Hale unanimously and faces Tuesday noon", "His own First Circuit onboarding stays spotless"],
                    "falsely_believes": ["Miriam is probably leaning toward Burlington to stay close to Route 12"],
                    "hides": ["Quiet awe at how cleanly Konrad honored every permanent cost since October"],
                    "must_not_know": ["Any pending federal litigation strategy in Boston or Washington"],
                    "nested_tom": ["Tobias assumes Konrad and Miriam need space without a third chair at the booth"],
                },
            },
            "cause_and_effect": "Beat 276 Monday's twin institutional cliffhangers -> Because Tobias drops off lemon tarts and leaves them alone before Tuesday noon -> Miriam breaks past stoic calm and receives Konrad's completely unarmored, unsteering truth.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Weeps gently and asks Konrad to tell her which city to choose.",
                    "original_chosen_reaction": "Snaps directly at Konrad's calm dignity, forces him to own his real fear of 13 months of Sunday phone calls, and still refuses to hand over her pen.",
                    "new_light_reframe": "Deepens their adult parity: honest vulnerability replaces both manipulation and performative stoicism.",
                    "voice_fingerprint_check": "Unsparing ethnographic candor ('Do not hand me a polished Swiss proverb about distance making love stronger').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Relief mixed with raw ache dropping the last piece of calm marble armor without leaning half a gram on Miriam's pen.",
                    "whole_life_pressure": "Nineteen hours until Tuesday noon and an afternoon train south to Washington right afterward.",
                    "sensory_perceptions": {"sight": "Two cream fellowship folders flat beside Beat 16's white card and lemon tarts", "hearing": "Storefront bell fading behind Tobias and quiet espresso steam", "touch_and_kinesthetics": "Warm porcelain mug resting steady between open palms", "smell": "Fresh lemon pastry and dark Sumatran coffee across the street", "taste": "Rich black roast"},
                    "triggered_memories": ["Beat 258 when Miriam first asked him not to hide behind European stoicism when May 18 arrived"],
                    "emotions": {"surface_emotion": "unarmored quiet honesty", "hidden_underlying_emotion": "real fear of thirteen months apart balanced by deep pride in who she has become"},
                    "needs": ["Hold tonight completely clean and let Miriam choose freely at noon tomorrow"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; sharp emotional relief seeing Konrad answer her fear without armor or subtle steering.",
                    "whole_life_pressure": "Nineteen hours to make the largest career and life decision of her twenties.",
                    "sensory_perceptions": {"sight": "Afternoon gold on Briggs Coffee Roasters across State Street", "hearing": "Konrad's unguarded answer across the scarred pine", "touch_and_kinesthetics": "Fingertips sliding both folders cleanly back into her satchel", "smell": "Lemon glaze and warm dark coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 16 writing 'No parlor tricks. No scores kept. Still choosing the room.' on the granite bench"],
                    "emotions": {"surface_emotion": "fierce luminous clarity", "hidden_underlying_emotion": "deep certainty that choosing Basel-Geneva does not mean losing this room"},
                    "needs": ["Spend Monday night wholly close with Konrad down Route 12 before signing at noon"],
                    "intentions": "Buy fresh Briggs beans together and return home to the cedar cabin.",
                    "internal_monologue": "He actually let me see it scares him too, and he still kept his hands off my pen. That is how I know thirteen months of ocean will not turn us into polite strangers.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Razor quantitative alertness tearing into CFO Thomas Reynolds's pre-filed House testimony on the Amtrak south.",
                    "whole_life_pressure": "Less than forty hours before Rayburn Room 2123 opens Wednesday at 9:30 AM.",
                    "sensory_perceptions": {"sight": "Massachusetts CHIA public hospital financial spreadsheets glowing on her tray table", "hearing": "Rhythmic Amtrak rail clicks south of Philadelphia", "touch_and_kinesthetics": "Typing rapid formulas on her lap", "smell": "Train coffee", "taste": "Mint gum"},
                    "triggered_memories": ["Cracking David Chen's I-sub-three indicator overnight in November"],
                    "emotions": {"surface_emotion": "electric forensic curiosity", "hidden_underlying_emotion": "quiet joy spotting a $1.4M vendor-fee line buried inside Commonwealth Metro's CHIA filing"},
                    "needs": ["Verify every zero-PII decimal of Commonwealth Metro's CHIA administrative expense breakout before Tuesday 5:30 PM"],
                    "intentions": "Cross-check Baystate and Merrimack Valley's actual Chapter 176J compliance spend ($81k and $78k) against Commonwealth Metro's $1.9M claim.",
                    "internal_monologue": "Wait a second... one point four million of Commonwealth Metro's one-point-nine-million compliance bill went straight to Northstar's own reinsurance parent for proprietary IT licensing! Wait until Harold Bellamy sees this.",
                    "offscreen_activity": "Audits Commonwealth Metro Health's public 2026 Massachusetts CHIA financial filing on the southbound train toward Washington.",
                },
            ],
        },
        "screenplay_beat": {"script": s277},
        "player_handoff": {
            "active_dilemma": "Both of you have dropped every last mask about what thirteen months across an ocean would cost, leaving one final quiet night down Route 12 before Tuesday noon.",
            "prompt": "How do you spend Monday night beside Dr. Miriam Hale before Tuesday noon arrives?",
        },
    }))

    # =========================================================================
    # BEAT 278: Mon May 17, 2027 - 10:10 PM | Route 12 Cabin | "Thirteen Hours to the Pen"
    # =========================================================================
    p278 = (
        "Advancing five hours and thirty minutes into a star-clear Monday night at 10:10 PM, May seventeenth "
        "inside our Route 12 cedar cabin thirteen hours and fifty minutes before Tuesday noon, I leave both "
        "Burlington and Basel-Geneva folders resting untouched beside our openly bought Briggs beans on the "
        "far pine sill, placing Beat Sixteen's creased white index card squarely next to my intact October "
        "2028 Bern censure slip under the amber bedside lamp. Telling wholly trigger-free Dr. Miriam Hale "
        "quietly that whatever city carries her name at twelve-zero-one tomorrow, not one mile of road or "
        "water changes what sits unrigged in this cabin, I turn off the reading lamp and draw her warmly "
        "against me when she crosses the pine planks into my arms."
    )
    s278 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "May starlight silvers dark pine needles outside open casements. Warm amber lamp light softens across Beat Sixteen's creased white index card and Konrad's intact Bern slip while both fellowship folders sit untouched on the far sill. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "hushed_amber_lamplight_on_eve_of_tuesday_noon_choice",
                "atmosphere": "deep_tender_unhurried_intimacy_free_of_every_string",
            },
            cause="Konrad and Miriam share the final quiet night before Tuesday noon's autonomous choice",
        ),
        "",
        "MIRIAM",
        "Thirteen hours and fifty minutes until noon, both folders sitting completely untouched by that window, and neither of us pretending an ocean is small or pretending fear is a flaw. Look how quiet this whole ridge turns when you stop trying to outrun tomorrow and just stand inside tonight with both eyes open.",
        "Come here to me slowly, Konrad. Undo these light cotton buttons yourself and slide your warm palms smoothly along my ribs so I can feel every steady breath you take against my skin.",
        "",
        "She rises onto her toes to meet his mouth, lips warm, unhurried, and deeply certain as her fingers slide into the hair at his nape. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "raw_unshielded_pre_decision_vulnerability -> deeply_anchored_sensual_clarity",
                "physiological": "warm_steady_breath_against_konrads_throat_in_may_night_air",
            },
            cause="Miriam meets Konrad completely unguarded on the night before her autonomous decision",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your mouth linger warm across mine before you brush gently along my jaw and down the quiet hollow of my throat. Feel how cleanly my pulse answers right beneath your lips? Slide both warm hands smoothly down the curve of my waist and hip and draw me flush against your chest.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my hands glide across your shoulders and down your spine. Ease the soft linen cleanly off my shoulder and pull me down beside you onto the warm wool quilt.",
        "",
        "Soft cotton and linen settle neatly across the wooden chair as warm amber light holds their unhurried closeness beside the starlit pines. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "unarmored_honest_vulnerability -> deeply_present_devoted_stillness",
            },
            cause="Konrad holds Miriam completely present through the eve of Tuesday noon without a trace of steering",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my waist and back while your lips return soft and deep to mine without hurrying a single breath of this May night. Seven months from two secret coffees on a rainy ridge, and tonight every touch between us stays wholly awake, wholly equal, and wholly unbought. Hold me close against you, kiss me slowly, and let Tuesday noon arrive in its own clean daylight.",
    ])
    beats.append((p278, {
        "turn_metadata": {
            "beat_id": 278,
            "scene_title": "Thirteen Hours to the Pen",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-17T22:10:00Z",
            "in_world_day_label": "Monday, May 17, 2027 - 10:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h 30m from Beat 277 (Mon May 17 4:40 PM) to Mon May 17 10:10 PM.",
            "why_cut_here": "Delivers earned, non-graphic soft-erotic intimacy on the eve of Tuesday noon's irreversible choice before executing a crisp HBO fade-to-black straight into 11:55 AM.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath" if False else "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want one wholly unsteered, unhurried night together before Miriam commits her next academic year at Tuesday noon",
                    "what_if_they_fail": "Unspoken pressure or defensive distance would cloud the truest autonomous choice of the entire series",
                    "why_now": "Monday May 17 10:10 PM - thirteen hours and fifty minutes before Tuesday noon",
                },
                "value_charge_flip": "eve_of_choice: aching_uncertainty -> deep_settled_mutual_belonging",
                "active_opposition_and_clock": "13h 50m until Tue May 18 noon fellowship deadline + Tue 5:30 PM DC briefing + Wed May 19 Congress + Fri May 21 Bern.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Loving someone completely enough to hold them close all night while leaving tomorrow noon's pen one hundred percent free.",
            "pressure_and_dilemma": "Stay completely present tonight knowing tomorrow's fade-to-black cuts directly to an irreversible signature.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares Bern's Friday docket and SNSF bridge citations from Montpelier."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel reach Washington D.C. ahead of Tuesday's 5:30 PM Capitol Hill briefing."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's Bern hearing remains locked for Friday May 21 at 14:00 CET."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy confirms his surprise Wednesday rebuttal witness in Washington."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann pulls Zurich's authenticated 2024 internal software build hash (v2.4-HR-138)."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Konrad loves her cleanly without armor or subtle steering", "Both folders stay untouched until noon tomorrow"],
                    "falsely_believes": ["Nothing distorted here; her head and heart are completely clear"],
                    "hides": ["The exact gracious wording she will send Burlington right after signing Basel-Geneva at noon"],
                    "must_not_know": ["What exact CHIA vendor-fee proof Rachel Solis just uncovered on the southbound Amtrak"],
                    "nested_tom": ["Miriam knows Konrad will meet her Tuesday noon signature with proud, unselfish love"],
                },
            },
            "cause_and_effect": "Beat 277 raw Montpelier candor -> Because Konrad dropped marble stoicism without leaning on her pen -> Miriam and Konrad share a deeply unarmored night leading cleanly into Tuesday noon's fade-to-black.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Blurts out her fellowship choice mid-embrace to reassure Konrad.",
                    "original_chosen_reaction": "Keeps both folders wholly untouched on the sill until noon sunlight, insisting intimacy stay completely separate from career bargains.",
                    "new_light_reframe": "Protects the complete moral and emotional purity of Beat 279's autonomous noon signature.",
                    "voice_fingerprint_check": "Grounded, lyrical, clear-eyed Miriam ('neither of us pretending an ocean is small or pretending fear is a flaw').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet stillness accepting that real love means never tying a single invisible string to the woman in his arms.",
                    "whole_life_pressure": "Tuesday noon's irreversible choice followed immediately by self-paid Amtrak travel south to Washington.",
                    "sensory_perceptions": {"sight": "Warm amber light across Miriam's face and pine beams", "hearing": "Soft night wind and even breathing", "touch_and_kinesthetics": "Warm skin flush against his palms beneath the quilt", "smell": "Cedar wood and clean spring air", "taste": "Warmth of her lips"},
                    "triggered_memories": ["Beat 61 retiring October 15's very first parlor hypothesis beside this exact woodstove"],
                    "emotions": {"surface_emotion": "unhurried tender devotion", "hidden_underlying_emotion": "quiet readiness to honor whichever city she chooses at noon"},
                    "needs": ["Hold Miriam close tonight without a single subtle pull"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; serene adult sovereignty knowing her choice tomorrow comes strictly from her own feet.",
                    "whole_life_pressure": "Less than fourteen hours until she signs Basel-Geneva and declines Burlington cleanly.",
                    "sensory_perceptions": {"sight": "Starlit pines beyond the open window and Beat 16's card on the bedside table", "hearing": "Konrad's quiet breath beside her ear", "touch_and_kinesthetics": "Warm palms resting steady along her waist and hip", "smell": "Clean linen and pine resin", "taste": "Warm sweetness of his mouth"},
                    "triggered_memories": ["Seven months of choosing the exact same room without a single cue"],
                    "emotions": {"surface_emotion": "deep sensual warmth", "hidden_underlying_emotion": "fierce quiet certainty that she is taking Basel-Geneva and keeping this love alive across every mile"},
                    "needs": ["Savor tonight completely before Tuesday's pen touches ink"],
                    "intentions": "Sleep deeply beside Konrad and sign cleanly in noon sunlight tomorrow.",
                    "internal_monologue": "Tomorrow at noon I sign Basel-Geneva on my own two feet, knowing thirteen months of Atlantic water will ache and knowing this man will still be waiting in honest daylight when October 2028 clears.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone_deschamps",
                    "entity_type": "human",
                    "unconscious_effects": "Warm scholarly anticipation preparing for Tuesday 18:00 CET (noon Vermont) without pushing Miriam once.",
                    "whole_life_pressure": "Finalizing Europe's fifteen-ministry September fieldwork syllabus in Geneva.",
                    "sensory_perceptions": {"sight": "Lake Geneva predawn lights", "hearing": "Quiet lakeside tram", "touch_and_kinesthetics": "Porcelain espresso cup warming her palms", "smell": "Swiss dark roast", "taste": "Crisp espresso"},
                    "triggered_memories": ["Miriam's dazzling Friday defense answer on multi-comorbidity daylight"],
                    "emotions": {"surface_emotion": "poised academic expectation", "hidden_underlying_emotion": "quiet hope Miriam chooses Geneva without shrinking her own life"},
                    "needs": ["Receive Miriam's unsteered noon answer cleanly"],
                    "intentions": "Keep her Geneva office line open at 18:00 CET sharp.",
                    "internal_monologue": "Whether she picks Vermont or Geneva, Dr. Miriam Hale proved Friday she belongs in any seminar room on earth.",
                    "offscreen_activity": "Waits cleanly in Geneva for Dr. Miriam Hale's Tuesday noon EDT / 6:00 PM CET call.",
                },
            ],
        },
        "screenplay_beat": {"script": s278},
        "player_handoff": {
            "active_dilemma": "Tuesday, May 18 at noon has arrived, the moment wholly trigger-free Dr. Miriam Hale puts black ink onto her own future.",
            "prompt": "How do you cut cleanly across the night into Tuesday noon sunlight beside the pine table?",
        },
    }))

    # =========================================================================
    # BEAT 279: Tue May 18, 2027 - 11:55 AM | Route 12 Cabin | "The Pen at Noon"
    # =========================================================================
    p279 = (
        "Cutting cleanly across a thirteen-hour-and-forty-five-minute overnight fade-to-black past a quiet "
        "morning into blazing Tuesday noon sunlight at 11:55 AM, May eighteenth inside our Route 12 cedar cabin, "
        "I set two fresh steaming mugs of openly bought Briggs dark Sumatran coffee with the store receipt "
        "face-up beside Beat Sixteen's creased white index card and my intact October 2028 Bern censure slip "
        "(seventeen honest months still untouched, zero early commutation sought). Keeping both hands folded "
        "quietly on my side of the pine planks without a glance toward either cream folder, I meet wholly "
        "trigger-free Dr. Miriam Hale's bright, steady gaze as she uncaps her black fountain pen five minutes "
        "before noon and makes her completely autonomous choice."
    )
    s279 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - NOON",
        "",
        "Blazing May noon sunlight floods pine planks across two Briggs dark Sumatran mugs, the face-up receipt, Beat Sixteen's white card, and Konrad's intact Bern slip. Dr. Miriam Hale uncaps her black fountain pen cleanly, draws Prof. Simone Deschamps's NDA-free Basel-Geneva contract square before her, and signs her full name in steady black ink. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_miriam_basel_geneva_contract",
            magnitude=100,
            changes={
                "ownership_possession": "signed_autonomously_by_dr_miriam_hale_at_tuesday_may_18_noon",
                "spatial_location": "route12_cabin_sunlit_pine_table",
                "functional_or_digital_state": "accepted_nda_free_visiting_european_civic_anthropology_chair_starting_sept_1_2027_wholly_independent_of_konrad_bern_calendar",
            },
            cause="Wholly trigger-free Dr. Miriam Hale autonomously chooses Basel/Geneva at Tuesday May 18 noon with zero steering from Konrad",
        ),
        "",
        "MIRIAM",
        "Eleven-fifty-eight AM, black ink dry, zero strings attached anywhere on earth. I am taking Basel and Geneva starting September first, Konrad. Ten minutes ago I sent Burlington's chair a gracious, honest decline recommending two brilliant New England rural ethnographers who deserve that seat, and now let us put Simone Deschamps on speaker so both of us hear the real calendar out loud. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=100,
            changes={
                "emotional": "deeply_anchored_sensual_clarity -> luminous_sovereign_bittersweet_resolve",
                "social_relational": "accepted_basel_geneva_chair_starting_sept_1_2027_facing_13_honest_months_across_atlantic_while_choosing_konrad_freely",
                "knowledge_gained": "signed_basel_geneva_autonomously_and_graciously_declined_burlington_at_may_18_noon",
            },
            cause="Dr. Miriam Hale exercises 100% unsteered autonomy choosing fifteen European ministries' consent fieldwork while honoring real Atlantic distance",
        ),
        "",
        "Miriam taps speaker cleanly; Prof. Simone Deschamps's warm, crisp Geneva voice fills the sunlit pine cabin. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "emotional": "deeply_present_devoted_stillness -> aching_fiercely_proud_unselfish_love",
                "knowledge_gained": "miriam_autonomously_chose_basel_geneva_starting_sept_1_2027_bringing_13_honest_months_of_atlantic_distance_until_oct_2028",
            },
            cause="Konrad receives Miriam's wholly free Basel/Geneva decision with full unselfish pride and zero attempt to bargain Bern's clock",
        ),
        "",
        "PROF. SIMONE DESCHAMPS (OVER SPEAKER)",
        "Twelve noon Vermont, eighteen-hundred Geneva, and welcome to Europe, Doctor Miriam Hale! Your signed contract just hit my desk, one hundred percent NDA-free, wholly independent of Bern's 2028 Commission and Mr. Lindner's calendar. Fifteen European ministries start rewriting citizen consent law on September first, and Stowe's minus-eighteen proof just walked straight through the front door! Enjoy Vermont this summer, Miriam; Geneva waits in September!",
        "",
        "The speaker clicks warm and quiet. Bright moisture glints cleanly along Miriam's lashes as she reaches across the pine planks to clasp both of Konrad's hands beside Beat Sixteen's creased white card.",
        "",
        "MIRIAM",
        "Look at you smiling straight through the ache without trying to hide one drop of it, and still never once asking Bern to shave a single week off October 2028. Hear me say this in blinding Tuesday noon sun so neither of us ever doubts it across an ocean: I did NOT pick Basel and Geneva to run away from this cedar cabin. I picked it because fifteen countries are writing real consent law, and because the man sitting across from my Briggs coffee cup taught me never to shrink a room out of fear.",
        "Thirteen honest months from September 2027 through October 2028 is going to hurt like hell, Konrad. Summer travel, honest letters, real miles of salt water, and zero fairy tales. And I am STILL choosing this room, every single mile of it. Now grab our two self-paid coach tickets before we miss the train south to Washington; Meredith O'Sullivan thinks she owns Congress tomorrow morning.",
    ])
    beats.append((p279, {
        "turn_metadata": {
            "beat_id": 279,
            "scene_title": "The Pen at Noon",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-18T11:55:00Z",
            "in_world_day_label": "Tuesday, May 18, 2027 - 11:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 45 minutes",
            "calendar_check": "Advances monotonically +13h 45m across overnight FADE TO BLACK from Beat 278 (Mon May 17 10:10 PM) to Tue May 18 11:55 AM.",
            "why_cut_here": "Delivers the emotional centerpiece of Season 5 Act II: wholly trigger-free Dr. Miriam Hale's completely unsteered autonomous decision to accept Basel/Geneva starting Sept 1, 2027, embracing 13 honest months of Atlantic distance while Konrad faithfully serves out October 2028.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam must sign her own future at Tuesday noon without shrinking her craft OR abandoning the love they built cleanly across seven months",
                    "what_if_they_fail": "Choosing out of fear or covert steering would betray Beat 1's remaining ten percent",
                    "why_now": "Tuesday May 18 11:55 AM - five minutes before Simone Deschamps's noon deadline",
                },
                "value_charge_flip": "future_geometry: open_crossroads -> basel_geneva_signed_with_13_months_honest_distance",
                "active_opposition_and_clock": "13 honest months across the Atlantic (Sept 2027 -> Oct 2028 Bern completion) + Tue 5:30 PM DC briefing + Wed May 19 Congress + Fri May 21 Bern.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Choosing the truest intellectual calling means accepting thirteen real, un-erased months of Atlantic distance while Konrad finishes his intact October 2028 Swiss censure in Vermont.",
            "pressure_and_dilemma": "Honor real love and real autonomy simultaneously without inventing a cheap commutation rescue or shrinking Miriam's European chair.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares Bern's Friday docket in Montpelier while confirming SNSF bridge rules with Geneva."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire, Martha Delgado, and Rachel Solis assemble in Washington D.C. for 5:30 PM briefing."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Bern Docket 2028-09 convenes Friday May 21 at 14:00 CET."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "active_latent", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy enters Washington with CFO Thomas Reynolds's pre-filed testimony already on his tablet."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann locks Zurich's 2024 internal build-hash provenance while protecting 6 clean clients."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She signed Basel/Geneva starting Sept 1, 2027 wholly unsteered", "She declined Burlington graciously recommending two New England ethnographers", "13 honest months of Atlantic distance sit ahead until Oct 2028"],
                    "falsely_believes": ["Nothing hidden here; she walks into Washington completely clear"],
                    "hides": ["How fiercely she plans to spend every summer week on Route 12 before September"],
                    "must_not_know": ["What exact $1.9M compliance figure CFO Reynolds pre-filed for Congress tomorrow"],
                    "nested_tom": ["Miriam sees Konrad's real ache AND his fierce unselfish pride straight through his smile"],
                },
            },
            "cause_and_effect": "Beat 278 unsteered Monday night -> Because Konrad refused to put half a gram on her scale -> Dr. Miriam Hale autonomously signs Basel/Geneva at 11:58 AM, embracing 13 honest months across the Atlantic before boarding the afternoon train south to Washington.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Picks Burlington so the couple never faces geographic distance, OR picks Basel and dramatically breaks up with Konrad.",
                    "original_chosen_reaction": "Signs Basel/Geneva cleanly at 11:58 AM, sends Burlington a generous decline recommending two peers, names the 13-month ache plainly without fairy tales, and chooses Konrad across every mile.",
                    "new_light_reframe": "The single purest proof of Season 1->5's thematic thesis: authentic adult love refuses both coercion and self-shrinking.",
                    "voice_fingerprint_check": "Luminous, unvarnished Miriam ('Thirteen honest months from September 2027 through October 2028 is going to hurt like hell, Konrad... And I am STILL choosing this room, every single mile of it.').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Simultaneous sharp ache at September's approaching ocean AND overwhelming quiet pride watching Miriam choose her largest life wholly unsteered.",
                    "whole_life_pressure": "Seventeen honest months still left on Bern's October 2028 censure and an immediate southbound train to Washington D.C.",
                    "sensory_perceptions": {"sight": "Fresh black ink on Simone Deschamps's Basel-Geneva contract beside Beat 16's card", "hearing": "Simone Deschamps welcoming Doctor Miriam Hale to Europe", "touch_and_kinesthetics": "Miriam's warm fingers gripping both of his hands across sunlit pine", "smell": "Fresh dark Sumatran coffee and warm spring cedar", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 1's rainy library when he first realized she was the sharpest mind on the ridge"],
                    "emotions": {"surface_emotion": "fierce proud tenderness", "hidden_underlying_emotion": "honest grief for empty winter evenings ahead paired with deep certainty she chose right"},
                    "needs": ["Stand cleanly beside Miriam through Wednesday Congress and Friday Bern while cherishing this Vermont summer"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; sovereign adult peace having signed her own destiny in full noon light.",
                    "whole_life_pressure": "Catching the afternoon southbound train to Washington D.C. right behind her biggest personal decision.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded pride across the sunlit pine planks", "hearing": "Spring birds outside the open cedar door", "touch_and_kinesthetics": "Weight of her black fountain pen capped neatly beside her satchel", "smell": "Briggs dark Sumatran coffee", "taste": "Warm black coffee"},
                    "triggered_memories": ["Beat 271 answering Simone Deschamps in Alder Ridge's sunlit oak chamber"],
                    "emotions": {"surface_emotion": "luminous clear-eyed resolve", "hidden_underlying_emotion": "aching gratitude that she never had to choose between loving him and belonging to her own work"},
                    "needs": ["Board the southbound train cleanly with Konrad and meet Claire, Rachel, and Harold Bellamy at 5:30 PM"],
                    "intentions": "Pack her satchel and head for Montpelier Junction.",
                    "internal_monologue": "Black ink dry at eleven-fifty-eight. Fifteen countries in September, thirteen real months of salt water until October 2028, and not one shortcut taken by either of us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact running hot as she reads CFO Thomas Reynolds's pre-filed House testimony in Washington.",
                    "whole_life_pressure": "Sixteen hours before Rayburn Room 2123 opens Wednesday at 9:30 AM.",
                    "sensory_perceptions": {"sight": "CFO Reynolds's pre-filed $1.9M compliance claim highlighted in yellow", "hearing": "Capitol Hill coffee shop chatter", "touch_and_kinesthetics": "Pen tapping beside Martha Delgado's DOI binder", "smell": "Roasted espresso", "taste": "Dry tea"},
                    "triggered_memories": ["Judge Takahashi confirming Commonwealth Metro kept Northstar lawfully in March"],
                    "emotions": {"surface_emotion": "sharp strategic urgency", "hidden_underlying_emotion": "real respect for how dangerous Reynolds's compliance-overhead angle looks to Congress"},
                    "needs": ["Let Rachel lay Commonwealth Metro's CHIA breakout straight in front of Harold Bellamy at 5:30 PM"],
                    "intentions": "Meet Bellamy, Delgado, Rachel, Miriam, and Konrad at 5:30 PM.",
                    "internal_monologue": "Reynolds is not lying about keeping his contract, which makes his one-point-nine-million paperwork cry twice as deadly unless Rachel's CHIA numbers hold.",
                    "offscreen_activity": "Secures the back corner booth at the Capitol Hill coffeehouse two blocks from Rayburn House Office Building.",
                },
            ],
        },
        "screenplay_beat": {"script": s279},
        "player_handoff": {
            "active_dilemma": "Dr. Miriam Hale has signed Basel/Geneva wholly unsteered; now five and a half hours later you step off the southbound Amtrak in Washington D.C. straight into Harold Bellamy's pre-hearing storm over Commonwealth Metro CFO Thomas Reynolds.",
            "prompt": "How do you arrive at the Capitol Hill coffeehouse at 5:30 PM honoring your intact October 2028 Bern rail?",
        },
    }))

    # =========================================================================
    # BEAT 280: Tue May 18, 2027 - 5:30 PM | Capitol Hill Coffeehouse | "The Compliance Ledger"
    # =========================================================================
    p280 = (
        "Advancing five hours and thirty-five minutes south on self-paid Amtrak coach tickets to 5:30 PM "
        "Tuesday, May eighteenth inside a bustling Capitol Hill public coffeehouse two blocks from Rayburn "
        "House Office Building, I take a quiet window seat cleanly two tables back beside my self-paid rail "
        "stub, NEUP's clothbound hardcover, and my intact October 2028 Bern censure slip (zero Congressional "
        "lobbying or insurance consulting spoken) while Dr. Miriam Hale joins Claire Hargrove, Chief Examiner "
        "Martha Delgado, Dr. Rachel Solis, and freshly arrived Pennsylvania Commissioner Harold Bellamy around "
        "the oak booth. Staying completely silent behind my two-table rail as Bellamy arrives frayed off the "
        "Harrisburg train and snaps hard at Claire over Commonwealth Metro Health CFO Thomas Reynolds's "
        "pre-filed House testimony, I watch Rachel lay Commonwealth Metro's own audited public CHIA ledger "
        "straight across the table and hear Bellamy reveal who agreed to sit in Rayburn's rebuttal chair tomorrow."
    )
    s280 = "\n".join([
        "INT. CAPITOL HILL PUBLIC COFFEEHOUSE - EARLY EVENING",
        "",
        "May twilight gathers beyond steamed brick-framed glass. Konrad sits cleanly two tables back beside his self-paid coach stub and intact Bern slip as Commissioner Harold Bellamy slaps CFO Thomas Reynolds's pre-filed House testimony flat onto oak opposite Claire Hargrove, Martha Delgado, Rachel Solis, and Miriam. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_hill_coffeehouse",
            magnitude=25,
            changes={
                "lighting": "warm_may_18_dusk_over_capitol_hill_glass",
                "atmosphere": "taut_pre_congressional_friction_over_cfo_reynolds_compliance_testimony",
            },
            cause="Coalition convenes in Washington D.C. sixteen hours before House Energy & Commerce opens",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "First, warm congratulations on Basel and Geneva, Doctor Hale; Europe just got smarter! Second, Claire, quit smiling about yesterday's twenty-six-to-twenty-four Harrisburg survival and read page four of Commonwealth Metro CFO Thomas Reynolds's pre-filed House testimony! This is NOT Meredith O'Sullivan waving a fake New York deficit!",
        "Reynolds admits under oath that Massachusetts let Commonwealth Metro keep its nine-million-dollar Northstar contract! Then he drops a grenade straight onto Subcommittee Chair Representative Sandra Whitman's desk: he swears complying with Chapter One-Seventy-Six-J Section Six-B denominator reporting cost Commonwealth Metro ONE-POINT-NINE MILLION DOLLARS in administrative overhead and widened commercial stop-loss spreads by THREE-POINT-TWO PERCENT! If Congress buys that compliance-cost story tomorrow at nine-thirty, my Six-State Model Floor dies on live television!",
        "",
        "CLAIRE HARGROVE",
        "Lower your voice two notches, Harold; I read page four before lunch, and snapping at Massachusetts will NOT audit a hospital balance sheet! We did NOT miss a compliance cost; Rachel spent four hours on the Amtrak tearing straight through Commonwealth Metro's OWN audited 2026 Massachusetts Center for Health Information and Analysis public filing! Show him column seven, Rachel!",
        "",
        "Rachel slides two crisp zero-PII public CHIA hospital balance sheets cleanly over Reynolds's pre-filed packet. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_chia_compliance_audit_sheet",
            magnitude=50,
            changes={
                "ownership_possession": "dr_rachel_solis_prepared_for_may_19_house_ec_hearing",
                "spatial_location": "capitol_hill_coffeehouse_oak_table",
                "functional_or_digital_state": "proves_1_4m_of_commonwealth_metro_1_9m_claim_was_northstar_parent_proprietary_it_fees_while_baystate_and_merrimack_spent_under_85k",
            },
            cause="Rachel Solis audits Commonwealth Metro's public CHIA filing isolating $1.4M in proprietary vendor integration fees from actual <$85k Chapter 176J reporting",
        ),
        "",
        "RACHEL SOLIS",
        "Zero HIPAA records touched, Commissioner Bellamy, one hundred percent public Massachusetts CHIA hospital filings! Yes, Commonwealth Metro booked one-point-nine million under 'Regulatory IT and Reinsurance Administration.' Look at footnote nine of THEIR OWN audited state ledger: ONE-POINT-FOUR MILLION of that bill was proprietary software integration fees paid straight to Northstar Holdings' reinsurance parent! Meanwhile Baystate Regional and Merrimack Valley filed complete unredacted Chapter One-Seventy-Six-J Section Six-B zero-PII aggregate denominators for EIGHTY-ONE THOUSAND and SEVENTY-EIGHT THOUSAND dollars respectively!",
        "",
        "MARTHA DELGADO",
        "Under eighty-five thousand dollars each on clean open reporting, Harold, AND Baystate and Merrimack's verified May stabilization logs show shift-worker ER drops right behind their exit from punitive walls! Now tell us what you have been holding inside your coat pocket since Harrisburg!",
        "",
        "Bellamy's frayed impatience dissolves cleanly into a dry, sharp Harrisburg grin as he taps one folded House witness subpoena. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_harold_bellamy",
            magnitude=25,
            changes={
                "emotional": "grim_hard_won_vigilance -> razor_tactical_readiness",
                "knowledge_gained": "chia_public_filing_proves_1_4m_of_reynolds_1_9m_was_northstar_parent_fees_and_julian_ferrara_confirmed_for_wednesday_rebuttal",
            },
            cause="Bellamy pairs Rachel's CHIA proof with Julian Ferrara's independent sworn appearance tomorrow morning",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "Fair apology on my tone, Claire; eighty-one thousand versus one-point-four million in vendor fees blows Reynolds's compliance halo clean off the dais! And here is what Meredith O'Sullivan does NOT know yet: Representative Sandra Whitman just cleared my surprise sworn rebuttal slot for tomorrow morning! No backroom deals, zero favors traded: JULIAN FERRARA HIMSELF rides the early train down from Boston tomorrow to tell Congress under federal oath why NHAA cropped his own published pages!",
    ])
    beats.append((p280, {
        "turn_metadata": {
            "beat_id": 280,
            "scene_title": "The Compliance Ledger",
            "location_id": "loc_capitol_hill_coffeehouse",
            "in_world_timestamp": "2027-05-18T17:30:00Z",
            "in_world_day_label": "Tuesday, May 18, 2027 - 5:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 35 minutes",
            "calendar_check": "Advances monotonically +5h 35m from Beat 279 (Tue May 18 11:55 AM) to Tue May 18 5:30 PM.",
            "why_cut_here": "Delivers sharp pre-hearing friction, unveils Rachel's devastating CHIA public-filing discovery ($1.4M Northstar parent fees vs. <$85k actual reporting), and sets up Julian Ferrara's independent sworn Congressional appearance tomorrow.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Bellamy, Claire, Delgado, and Rachel need airtight zero-PII proof dismantling CFO Thomas Reynolds's credible $1.9M compliance claim before 9:30 AM tomorrow",
                    "what_if_they_fail": "Chair Rep. Sandra Whitman moves NHAA's federal preemption act straight to markup",
                    "why_now": "Tuesday May 18 5:30 PM - sixteen hours before Rayburn Room 2123 opens",
                },
                "value_charge_flip": "congressional_readiness: rattled_by_reynolds_1_9m_claim -> armed_with_chia_proof_and_ferrara_rebuttal",
                "active_opposition_and_clock": "16 hours until Wed May 19 9:30 AM House Energy & Commerce hearing + Fri May 21 Bern Open Archive hearing.",
                "someone_behaves_badly": "Commissioner Harold Bellamy arrives frayed off the Harrisburg train and snaps sharply at Claire Hargrove over Reynolds's pre-filed testimony before apologizing once Rachel lays out the CHIA math.",
            },
            "core_problem": "CFO Thomas Reynolds's non-cartoonish $1.9M compliance-cost argument threatens to win moderate members of Congress unless disproved with his own hospital's public state ledger.",
            "pressure_and_dilemma": "Disprove Reynolds cleanly on zero-PII CHIA filings without attacking his hospital's lawful commercial contract or pulling Konrad past his unpaid Bern rail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora monitors Bern Docket 2028-09 from Montpelier ahead of Thursday's Cambridge prep."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire integrates Rachel's CHIA compliance breakdown directly into Massachusetts's multi-state defense."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Bern Docket 2028-09 stays set for Friday May 21 at 14:00 CET."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "firing", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy secures Julian Ferrara as an independent sworn rebuttal witness to defend the Six-State Model Floor tomorrow."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann faces Helvetia-Rhein's lawyers in Zurich ahead of Thursday's bridge call."},
            ],
            "who_knows_what": {
                "npc_harold_bellamy": {
                    "knows": ["Miriam signed Basel/Geneva autonomously at noon", "CHIA proves $1.4M of Reynolds's $1.9M claim went to Northstar parent fees vs. <$85k actual reporting", "Julian Ferrara will appear independently under federal oath tomorrow"],
                    "falsely_believes": ["Defeating federal preemption in Congress tomorrow will stall NHAA's statehouse push through NAIC's June plenary"],
                    "hides": ["Exhaustion from three days of non-stop legislative whipping"],
                    "must_not_know": ["That Meredith O'Sullivan already locked Texas May 27 and Illinois May 28 floor calendars as her fallback"],
                    "nested_tom": ["Bellamy knows Meredith O'Sullivan has zero idea Julian Ferrara accepted Whitman's rebuttal invitation"],
                },
                "npc_meredith_osullivan": {
                    "knows": ["CFO Thomas Reynolds's pre-filed $1.9M testimony rattled Harrisburg"],
                    "falsely_believes": ["Julian Ferrara will stay quietly in Boston servicing Northstar's commercial clients"],
                    "hides": ["Her already-drafted Texas and Illinois 'Algorithmic Commerce Safe Harbor Compact' backup"],
                    "must_not_know": ["That Rachel Solis cracked CHIA Footnote 9 OR that Julian Ferrara is boarding the early Acela tomorrow"],
                    "nested_tom": ["O'Sullivan expects Massachusetts to look defensive against a lawful Massachusetts hospital CFO"],
                },
            },
            "cause_and_effect": "Beat 279 Miriam's autonomous Basel/Geneva choice -> Because Konrad and Miriam ride south on self-paid tickets to meet Bellamy's team -> Rachel cracks CFO Reynolds's $1.9M claim via public CHIA Footnote 9 and Bellamy unveils Julian Ferrara's surprise Wednesday oath.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harold_bellamy",
                    "obvious_cliche_reaction": "Remains serenely confident and praises everyone around the booth.",
                    "original_chosen_reaction": "Arrives edgy and sharp-tongued off Harrisburg's train, snaps at Claire over Reynolds's credible numbers, owns his apology cleanly once Rachel shows CHIA Footnote 9, and drops Ferrara's surprise calmly.",
                    "new_light_reframe": "Makes Bellamy feel like a flesh-and-blood 57-year-old commissioner carrying real political strain.",
                    "voice_fingerprint_check": "Direct Pennsylvania veteran bluntness ('quit smiling about yesterday's twenty-six-to-twenty-four Harrisburg survival', 'Fair apology on my tone, Claire').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, clear-eyed admiration watching Julian Ferrara's scientific integrity echo cleanly out of Season 4's printed dissent without a single nudge.",
                    "whole_life_pressure": "Keeping two tables clear behind his unpaid October 2028 Bern rail while still carrying the bittersweet glow of Miriam's noon Basel/Geneva signature.",
                    "sensory_perceptions": {"sight": "Rachel's green-tabbed CHIA sheets spreading across oak two tables away", "hearing": "Bellamy naming Julian Ferrara for tomorrow's Rayburn dais", "touch_and_kinesthetics": "Self-paid Amtrak stub tucked flat beside his Bern slip", "smell": "Capitol Hill espresso and warm rain", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 245 inviting Julian Ferrara's signed dissent straight onto NEUP's published page"],
                    "emotions": {"surface_emotion": "composed quiet alertness", "hidden_underlying_emotion": "profound validation that printing both sides of the page created an unbought ally in Congress"},
                    "needs": ["Watch Rayburn Room 2123 cleanly behind the public gallery rail tomorrow beside Miriam"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep statistical satisfaction dismantling a $1.9M compliance myth using purely public state accounting footnotes.",
                    "whole_life_pressure": "Getting five hours of real sleep before testifying in Rayburn Room 2123 at 9:30 AM.",
                    "sensory_perceptions": {"sight": "Bellamy's tension melting the second he reads CHIA Footnote 9", "hearing": "Martha Delgado verifying Baystate's $81k and Merrimack's $78k figures", "touch_and_kinesthetics": "Chalk-dry fingertips resting on her clean ledger", "smell": "Coffeehouse steam", "taste": "Cooled tea"},
                    "triggered_memories": ["Running Beacon Grid's diagnostic at 7 AM in November refusing to smooth a residual"],
                    "emotions": {"surface_emotion": "crisp empirical confidence", "hidden_underlying_emotion": "quiet pride realizing Massachusetts's open-auditor model can scale nationwide"},
                    "needs": ["Lock every zero-PII citation cleanly for Rep. Sandra Whitman's committee clerk tonight"],
                    "intentions": "Transmit CHIA Footnote 9 to Whitman's subcommittee staff before 8:00 PM.",
                    "internal_monologue": "One point four million to Northstar's own parent versus eighty-one thousand for clean open reporting. Wait until Thomas Reynolds sees his own hospital's CHIA sheet projected in Rayburn.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; buoyant clarity watching Julian Ferrara defend his own printed words in Congress.",
                    "whole_life_pressure": "Balancing post-decision calm with tomorrow's House hearing and Friday's Bern climax.",
                    "sensory_perceptions": {"sight": "Konrad's calm profile two tables back beside his clothbound book", "hearing": "Bellamy congratulating her warmly on Basel and Geneva", "touch_and_kinesthetics": "Her signed Basel-Geneva contract resting safe inside her satchel", "smell": "Roasted coffee beans", "taste": "Warm black tea"},
                    "triggered_memories": ["Beat 256's table toast: 'Good thing we print both sides of the page'"],
                    "emotions": {"surface_emotion": "bright poised amusement", "hidden_underlying_emotion": "deep quiet joy sharing one more Washington evening beside Konrad"},
                    "needs": ["Support Claire, Rachel, Martha, and Harold tomorrow from the public gallery beside Konrad"],
                    "intentions": "Walk back to their Capitol Hill guesthouse with Konrad after dinner.",
                    "internal_monologue": "Printing Julian Ferrara's dissent in daylight just brought him onto a Congressional witness chair to bury NHAA's crop himself. Beat One really did grow up.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce MIT actuarial pride refusing to let Washington lobbyists weaponize a cropped excerpt of his signed six-page NEUP dissent.",
                    "whole_life_pressure": "Managing Northstar's lawful $9M Commonwealth Metro commercial contract honestly while testifying strictly as an individual actuary tomorrow.",
                    "sensory_perceptions": {"sight": "His own six-page published NEUP dissent beside a morning Acela ticket", "hearing": "Back Bay evening traffic", "touch_and_kinesthetics": "Cufflinks laid neat on his dresser", "smell": "Cedar closet", "taste": "Dry scotch"},
                    "triggered_memories": ["Beat 245 watching Konrad hand him six unedited pages inside NEUP's hardcover"],
                    "emotions": {"surface_emotion": "cool unsentimental integrity", "hidden_underlying_emotion": "genuine irritation at Meredith O'Sullivan treating actuaries like hired props"},
                    "needs": ["Put his uncropped arithmetic onto the Congressional Record tomorrow without apologizing for competing in open markets"],
                    "intentions": "Board the 5:15 AM Acela from Boston South Station to Washington.",
                    "internal_monologue": "I beat nobody by hiding pages, and Meredith O'Sullivan is not turning my name into a shield for opaque billing walls. Let Congress hear both halves of my paper straight from the author.",
                    "offscreen_activity": "Packs his uncropped NEUP hardcover and six-page dissent ahead of the pre-dawn Acela to Washington D.C.",
                },
            ],
        },
        "screenplay_beat": {"script": s280},
        "player_handoff": {
            "active_dilemma": "Wednesday morning brings House Energy & Commerce in Rayburn Room 2123: CFO Thomas Reynolds's $1.9M compliance claim versus Rachel's CHIA proof and Julian Ferrara's surprise sworn rebuttal.",
            "prompt": "How do you take your silent seat behind the public gallery rail in Rayburn Room 2123 at 9:40 AM?",
        },
    }))

    return beats


def build_beats_281_to_284() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 281-284 (Wed May 19 -> Thu May 20, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 281: Wed May 19, 2027 - 9:40 AM | Rayburn Room 2123 | "Rayburn Room 2123"
    # =========================================================================
    p281 = (
        "Advancing sixteen hours and ten minutes into bright Wednesday morning light at 9:40 AM, May nineteenth "
        "inside the packed oak-paneled Rayburn House Office Building Room 2123 for the House Energy and Commerce "
        "Health Subcommittee hearing on the Federal Algorithmic Trade-Secret Preemption Act, I sit completely "
        "silent and unpaid behind the wooden public gallery rail beside wholly trigger-free Dr. Miriam Hale with "
        "my intact October 2028 Bern censure slip and self-paid Amtrak stub flat inside my coat pocket (zero "
        "lobbying or insurance advice spoken). Watching Subcommittee Chair Representative Sandra Whitman swear "
        "in Meredith O'Sullivan's slot-one witness, Commonwealth Metro Health CFO Thomas Reynolds, as Reynolds "
        "presents his calm one-point-nine-million-dollar compliance-cost warning, I keep my face still while "
        "Claire Hargrove, Chief Examiner Martha Delgado, and Dr. Rachel Solis answer straight off Commonwealth "
        "Metro's own audited public Massachusetts CHIA ledger."
    )
    s281 = "\n".join([
        "INT. RAYBURN HOUSE HEARING ROOM 2123 - MORNING",
        "",
        "Television lights glare across polished mahogany and brass microphones. Konrad sits silent behind the public gallery rail beside Dr. Miriam Hale as Chair Rep. Sandra Whitman, fifty-six, presides opposite CFO Thomas Reynolds, Meredith O'Sullivan, Claire Hargrove, Martha Delgado, Rachel Solis, and Harold Bellamy. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_rayburn_hearing_room",
            magnitude=50,
            changes={
                "lighting": "bright_cspan_hearing_lights_over_mahogany_dais",
                "atmosphere": "high_stakes_federal_preemption_clash_over_hospital_compliance_math",
            },
            cause="House Energy & Commerce Health Subcommittee convenes May 19 preemption hearing",
        ),
        "",
        "CFO THOMAS REYNOLDS",
        "Madam Chair, let me keep my hospital's testimony utterly plain and free of politics. Massachusetts's neutral-access rule lawfully permitted Commonwealth Metro Health to retain our nine-million-dollar commercial Northstar stop-loss contract, and we complied with every open filing line. That is precisely why Congress must pass uniform federal preemption today!",
        "Complying with Chapter One-Seventy-Six-J Section Six-B aggregate denominator verification across commercial employer-bridge pools added ONE-POINT-NINE MILLION DOLLARS to Commonwealth Metro's administrative overhead and forced two regional stop-loss reinsurers to widen our spread by THREE-POINT-TWO PERCENT! Multiply that fifty-state paperwork burden nationwide, and non-profit hospitals bleed cash that belongs in patient wards!",
        "",
        "REP. SANDRA WHITMAN",
        "One point nine million in paperwork overhead at a single Boston hospital is NOT an ideological talking point, Ms. Hargrove! Under oath, answer Mr. Reynolds's number right now without changing the subject!",
        "",
        "CLAIRE HARGROVE",
        "Answering directly on zero-PII public state record, Madam Chair, honoring HIPAA completely! Massachusetts never questioned Mr. Reynolds's lawful commercial contract; we audited his OWN hospital's 2026 Massachusetts Center for Health Information and Analysis public ledger! Dr. Rachel Solis, place CHIA Footnote Nine straight onto the committee screen! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire enters Commonwealth Metro's own public CHIA ledger against CFO Reynolds's $1.9M compliance claim",
        ),
        "",
        "RACHEL SOLIS",
        "Look at line nine of Commonwealth Metro's OWN audited CHIA filing, Madam Chair: ONE-POINT-FOUR MILLION of that one-point-nine-million-dollar administrative line was proprietary IT licensing fees billed BY Northstar Holdings' reinsurance parent! Meanwhile Baystate Regional and Merrimack Valley filed complete unredacted Chapter One-Seventy-Six-J zero-PII aggregate denominators for EIGHTY-ONE THOUSAND and SEVENTY-EIGHT THOUSAND dollars respectively! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_thomas_reynolds",
            magnitude=50,
            changes={
                "emotional": "calm_executive_credibility -> stiff_blindsided_defensiveness",
                "knowledge_gained": "rachel_solis_entered_commonwealth_metro_public_chia_footnote_9_separating_1_4m_vendor_fees_from_81k_reporting",
            },
            cause="Rachel breaks down Reynolds's $1.9M figure on sworn House record using his own hospital's public CHIA filing",
        ),
        "",
        "MARTHA DELGADO",
        "Under eighty-five thousand dollars per hospital network on daylight reporting, Madam Chair, paired with verified May stabilization numbers across three hundred eighty thousand Massachusetts working adults and ZERO small-group rate shock! Private vendor integration fees are NOT state paperwork costs!",
        "",
        "Meredith O'Sullivan leans smoothly toward her brass microphone, lifting a pink-tabbed copy of NEUP's clothbound hardcover straight into the television cameras.",
        "",
        "MEREDITH O'SULLIVAN",
        "Cute accounting split, Ms. Delgado, yet paperwork is NOT why four states moved preemption bills! Open page two-sixty-four of New England University Press's brand-new hardcover right here: MIT-verified math showing plain voluntary reminders drop chronic multi-comorbidity adherence straight to SEVENTY-FOUR-POINT-SIX PERCENT! Strip proprietary scoring walls, and sick working adults get hurt!",
    ])
    beats.append((p281, {
        "turn_metadata": {
            "beat_id": 281,
            "scene_title": "Rayburn Room 2123",
            "location_id": "loc_rayburn_hearing_room",
            "in_world_timestamp": "2027-05-19T09:40:00Z",
            "in_world_day_label": "Wednesday, May 19, 2027 - 9:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 10 minutes",
            "calendar_check": "Advances monotonically +16h 10m from Beat 280 (Tue May 18 5:30 PM) to Wed May 19 9:40 AM.",
            "why_cut_here": "Dismantles CFO Thomas Reynolds's credible $1.9M claim cleanly via public CHIA Footnote 9 right as O'Sullivan plays her final pink-tabbed NEUP page 264 card, setting up Julian Ferrara's sworn entrance.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Delgado, and Rachel must disprove CFO Reynolds's $1.9M compliance claim before Rep. Sandra Whitman moves NHAA's bill to markup",
                    "what_if_they_fail": "Congress treats Chapter 176J as a multi-million-dollar hospital burden and passes nationwide preemption",
                    "why_now": "Wednesday May 19 9:40 AM - live televised House Energy & Commerce Health Subcommittee session",
                },
                "value_charge_flip": "subcommittee_credibility: reynolds_1_9m_surge -> chia_footnote_9_reversal_then_osullivan_page_264_counter",
                "active_opposition_and_clock": "Live Rayburn hearing gavel + Fri May 21 Bern Open Archive hearing in 46 hours.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Even after Rachel strips $1.4M of vendor fees out of Reynolds's $1.9M figure, O'Sullivan pivots smoothly straight onto Konrad's own printed NEUP page 264 (74.6%) to scare Congress.",
            "pressure_and_dilemma": "Answer O'Sullivan's cropped citation of page 264 with unassailable actuarial authority without Konrad breaking his silent gallery rail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora travels down to Cambridge ahead of Thursday's Bern prep while tracking Rayburn live."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Rachel put Massachusetts's public CHIA and May 1 proof straight onto the Congressional Record."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Bern Docket 2028-09 stays set for Friday May 21 at 14:00 CET."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "firing", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Bellamy waits on the dais to introduce his surprise rebuttal witness answering page 264."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann confronts Helvetia-Rhein's legal filing in Zurich."},
            ],
            "who_knows_what": {
                "npc_meredith_osullivan": {
                    "knows": ["Rachel's CHIA Footnote 9 just punctured Reynolds's $1.9M headline"],
                    "falsely_believes": ["Waving NEUP's MIT-validated 74.6% multi-comorbidity table will still rescue her federal preemption markup"],
                    "hides": ["Immediate irritation at Reynolds for failing to warn her about CHIA Footnote 9"],
                    "must_not_know": ["That Julian Ferrara is already seated in the witness anteroom waiting for Rep. Whitman to call his name"],
                    "nested_tom": ["O'Sullivan assumes nobody at the table holds higher actuarial standing than her cited MIT paper"],
                },
            },
            "cause_and_effect": "Beat 280 CHIA discovery -> Because Rachel isolates $1.4M of Northstar parent fees from <$85k actual reporting -> O'Sullivan falls back onto cropping Julian Ferrara's NEUP page 264, walking straight into Bellamy's surprise rebuttal trap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_reynolds",
                    "obvious_cliche_reaction": "Confesses corruptly that Northstar bribed him to lie to Congress.",
                    "original_chosen_reaction": "Testifies cleanly and respectfully as a real hospital CFO who lawfully kept his contract and genuinely resents IT/reinsurance overhead, letting public CHIA accounting prove where the money actually went.",
                    "new_light_reframe": "Preserves Season 4's honest non-sweep of Commonwealth Metro while showing how vendor-parent fee structures distort hospital perception.",
                    "voice_fingerprint_check": "Measured Boston hospital-finance prose ('Multiply that fifty-state paperwork burden nationwide, and non-profit hospitals bleed cash that belongs in patient wards').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Still, unblinking clarity watching his own clothbound hardcover held up on national television right before Julian Ferrara answers for himself.",
                    "whole_life_pressure": "Keeping complete gallery silence beside Miriam honoring every millimeter of Bern's October 2028 censure.",
                    "sensory_perceptions": {"sight": "Pink tabs fluttering on his navy hardcover in O'Sullivan's hand", "hearing": "Rachel's crisp $81k and $78k CHIA contrast echoing across mahogany", "touch_and_kinesthetics": "Intact Bern slip resting flat inside his wool coat", "smell": "Wood polish and warm broadcast lights", "taste": "Clean water"},
                    "triggered_memories": ["Beat 247 NEUP's five-o'clock print lock putting both sides of the page into permanent ink"],
                    "emotions": {"surface_emotion": "austere calm stillness", "hidden_underlying_emotion": "quiet awe watching open peer review defend itself in Congress"},
                    "needs": ["Watch Julian Ferrara take the brass microphone in the next minute"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Razor statistical pride watching CHIA Footnote 9 land dead center on Rep. Sandra Whitman's dais.",
                    "whole_life_pressure": "Staying calm under television cameras while waiting for Bellamy's rebuttal play.",
                    "sensory_perceptions": {"sight": "Reynolds's posture stiffening behind his brass mic", "hearing": "O'Sullivan pivoting sharply onto page 264", "touch_and_kinesthetics": "Warm palms flat beside her open CHIA binder", "smell": "Bright lamp heat", "taste": "Dry air"},
                    "triggered_memories": ["Standing beside Sarah Alvarez at Suffolk Superior Court last December"],
                    "emotions": {"surface_emotion": "crisp poised focus", "hidden_underlying_emotion": "quiet thrill watching O'Sullivan walk straight into Ferrara's entrance"},
                    "needs": ["Hold steady while Harold Bellamy calls Julian Ferrara onto the dais"],
                    "intentions": "Keep her open zero-PII spreadsheets ready for Rep. Whitman's questions.",
                    "internal_monologue": "She just waved page two-sixty-four right in front of twenty television cameras. Call him in, Harold.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule pulling taut as she arrives in Cambridge ahead of Thursday's Bern prep.",
                    "whole_life_pressure": "Monitoring Bern's electronic docket while streaming Rayburn Room 2123 on muted earphones.",
                    "sensory_perceptions": {"sight": "Freshly filed Helvetia-Rhein German-Swiss injunction alert flashing on Bern Docket 2028-09", "hearing": "Harvard Square traffic outside the guesthouse", "touch_and_kinesthetics": "Cold fingertips hovering over her trackpad", "smell": "Fresh rain", "taste": "Black espresso"},
                    "triggered_memories": ["Suffolk Superior Court's protective order freezing Elm City in November"],
                    "emotions": {"surface_emotion": "sudden icy forensic alarm", "hidden_underlying_emotion": "fierce determination to crack Helvetia-Rhein's Article 47 catch-22 tomorrow"},
                    "needs": ["Call Sabine Hofstetter and Christoph Baumann for 9:30 AM Thursday at Cambridge Public Library"],
                    "intentions": "Download Helvetia-Rhein's full German-Swiss injunction brief immediately.",
                    "internal_monologue": "Helvetia-Rhein just filed a German-Swiss cross-border injunction claiming BaFin cannot bridge to Zurich without breaking Article 47 first. Fine. Baumann has one internal build hash that blows their wall open.",
                    "offscreen_activity": "Downloads Helvetia-Rhein's newly filed German-Swiss Data-Protection Injunction off Bern Docket 2028-09 in Cambridge.",
                },
            ],
        },
        "screenplay_beat": {"script": s281},
        "player_handoff": {
            "active_dilemma": "Meredith O'Sullivan just staked NHAA's entire federal preemption push on pink-tabbed NEUP page 264 in front of Rep. Sandra Whitman, right as Harold Bellamy signals the witness anteroom.",
            "prompt": "How do you watch the decisive rebuttal hour unfold behind Rayburn's public gallery rail?",
        },
    }))

    # =========================================================================
    # BEAT 282: Wed May 19, 2027 - 11:15 AM | Rayburn Room 2123 | "The Uncropped Witness"
    # =========================================================================
    p282 = (
        "Holding completely motionless behind the wooden public gallery rail beside wholly trigger-free Dr. "
        "Miriam Hale through ninety-five taut minutes of subcommittee questioning to 11:15 AM Wednesday, May "
        "nineteenth with my intact October 2028 Bern censure slip flat inside my coat pocket, I watch Chair "
        "Representative Sandra Whitman recognize Commissioner Harold Bellamy's unannounced sworn rebuttal "
        "witness straight off the anteroom steps: Julian Ferrara, Fellow of the Society of Actuaries, carrying "
        "his own uncropped clothbound copy of On Social Gravity and Unrigged Choice. Sitting in still, "
        "unarmored focus as Ferrara dismantles Meredith O'Sullivan's cropped citation under federal oath "
        "without asking for a single ounce of sympathy or surrendering his commercial independence, I watch "
        "Representative Whitman drop the gavel pulling federal preemption from markup and fulfilling Harold "
        "Bellamy's NAIC Model Transparency Floor cleanly in daylight."
    )
    s282 = "\n".join([
        "INT. RAYBURN HOUSE HEARING ROOM 2123 - LATE MORNING",
        "",
        "Dead hush snaps across the bright mahogany chamber as Julian Ferrara, FSA takes the sworn witness chair beside Harold Bellamy, laying his uncropped NEUP hardcover flat beside O'Sullivan's pink-tabbed copy while Konrad watches silent from the gallery beside Miriam. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_meredith_osullivan",
            magnitude=50,
            changes={
                "emotional": "cold_calculating_escalation -> ice_cold_blindsided_recalculation",
                "knowledge_gained": "julian_ferrara_appeared_under_sworn_congressional_oath_to_repudiate_nhaa_cropping_of_his_dissent",
            },
            cause="O'Sullivan is blindsided as Julian Ferrara takes the Congressional witness chair in person",
        ),
        "",
        "JULIAN FERRARA",
        "Let me put zero fairy tales onto the Congressional Record first, Madam Chair. I am NOT an ally of Massachusetts's Audit Board; Northstar Actuarial Group lawfully holds our nine-million-dollar commercial stop-loss contract with Commonwealth Metro Health under open reporting, and I plan to out-compete public voluntary models honestly next quarter!",
        "Yet I am a Fellow of the Society of Actuaries before I am anyone's talking point! Ms. O'Sullivan just waved page two-sixty-four of my published six-page New England University Press dissent citing seventy-four-point-six-percent voluntary adherence on complex dual-condition patients! Turn THREE PAGES LEFT to page two-sixty-one under federal oath, Madam Chair: my OWN signed statement confirms that hiding punitive sixty-five-dollar shift-worker copays behind opaque trade-secret walls drove a THIRTEEN-POINT-EIGHT-PERCENT emergency-room surge! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=50,
            changes={
                "emotional": "cool_unsentimental_integrity -> austere_unassailable_actuarial_candor",
                "social_relational": "publicly_repudiated_nhaa_crop_under_congressional_oath_and_endorsed_naic_zero_pii_floor",
            },
            cause="Ferrara defends both sides of his published NEUP dissent under federal oath in Congress",
        ),
        "",
        "JULIAN FERRARA",
        "Complex multi-comorbidity patients need real clinic navigation in daylight, NOT secret billing traps! And if Congress wants uniform interstate stability without fifty conflicting spreadsheets, do NOT pass a trade-secret blackout: adopt Commissioner Harold Bellamy's bipartisan NAIC Model Zero-PII Aggregate Transparency Floor across all six states and let actuaries compete on honest math!",
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "Entered onto permanent Congressional print right beside Mr. Ferrara's oath, Madam Chair: Pennsylvania, Massachusetts, Connecticut, Minnesota, Vermont, and Colorado have verified zero-PII aggregate daylight with ZERO nine-to-twelve-percent small-group shock, under eighty-five thousand dollars in clean hospital filing cost, AND Monday's twenty-six-to-twenty-four defeat of preemption right on my own Pennsylvania Senate floor! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_model_transparency_floor",
            trigger_id="trg_naic_model_transparency_floor",
            targets=["npc_harold_bellamy"],
            magnitude=100,
            changes={"activation_status": "expired"},
            cause="Bellamy's Six-State empirical pool and Ferrara's uncropped Congressional oath defeat federal markup and fulfill NAIC Model Transparency Floor in full",
        ),
        "",
        "Rep. Sandra Whitman lays her spectacles cleanly atop NHAA's preemption draft and raises her walnut gavel.",
        "",
        "REP. SANDRA WHITMAN",
        "When the chief actuary whose own book chapter lobbyists waved at this dais rides a morning train to Washington to tell Congress under oath that his math was cropped, this subcommittee listens! Effective immediately, the Federal Algorithmic Trade-Secret Preemption Act is PULLED FROM MARKUP pending formal NAIC Model Zero-PII Aggregate Transparency Floor adoption in June! Commissioner Bellamy, Ms. Delgado, Ms. Hargrove, Dr. Solis, and Mr. Ferrara: thank you for uncropped arithmetic. Hearing adjourned! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_federal_preemption_bill_2027",
            magnitude=100,
            changes={
                "functional_or_digital_state": "pulled_from_house_energy_and_commerce_markup_pending_naic_june_plenary_model_floor",
            },
            cause="Chair Rep. Sandra Whitman pulls NHAA's federal preemption bill from markup after Ferrara's uncropped testimony and CHIA Footnote 9",
        ),
        "",
        "The gavel drops sharp across Rayburn. In row one, Meredith O'Sullivan snaps her slim leather portfolio shut with cool, razor-still Chicago composure and exits briskly into the marble corridor.",
    ])
    beats.append((p282, {
        "turn_metadata": {
            "beat_id": 282,
            "scene_title": "The Uncropped Witness",
            "location_id": "loc_rayburn_hearing_room",
            "in_world_timestamp": "2027-05-19T11:15:00Z",
            "in_world_day_label": "Wednesday, May 19, 2027 - 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 281 (Wed May 19 9:40 AM) to Wed May 19 11:15 AM.",
            "why_cut_here": "Pays off Season 4's 'print both sides of the page' directly in Congress via Julian Ferrara's unbought sworn integrity, pulls NHAA's federal bill from markup, and cleanly retires Trigger #1 (`trg_naic_model_transparency_floor`).",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ferrara and Bellamy need Rep. Whitman to reject NHAA's cropped citation and pull federal preemption from markup",
                    "what_if_they_fail": "Congress advances federal trade-secret preemption killing Chapter 176J and Rutledge nationwide",
                    "why_now": "Wednesday May 19 11:15 AM - closing minutes of House Energy & Commerce Health Subcommittee",
                },
                "value_charge_flip": "federal_preemption: imminent_markup -> pulled_pending_naic_june_plenary",
                "active_opposition_and_clock": "Meredith O'Sullivan immediately pivoting toward Texas/Illinois statehouses + Fri May 21 Bern Open Archive hearing in 45 hours.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Stopping federal preemption in Washington still leaves NHAA's four-state legislative machine fully loaded ahead of NAIC's June plenary.",
            "pressure_and_dilemma": "Receive a real Congressional victory cleanly without imagining Meredith O'Sullivan just folded her hand.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora tracks Helvetia-Rhein's new Bern cross-border injunction from Cambridge."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire anchors Massachusetts's zero-PII proof cleanly as Congress defers to NAIC's June plenary."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's Bern hearing opens in 45 hours on Friday May 21."},
                {"trigger_id": "trg_naic_model_transparency_floor", "status": "expired_explicitly", "targets": ["npc_harold_bellamy"], "interaction_or_collision": "Cleanly fulfilled and retired on sworn six-state Congressional record as Rep. Whitman pulls the federal preemption bill pending NAIC adoption."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann prepares for Thursday's Cambridge-Geneva-Zurich emergency bridge."},
            ],
            "who_knows_what": {
                "npc_julian_ferrara": {
                    "knows": ["He destroyed O'Sullivan's cropped citation under federal oath", "House pulled federal preemption pending NAIC June adoption", "He still competes lawfully in Massachusetts's open market"],
                    "falsely_believes": ["NHAA may back off state preemption after taking a televised black eye in Rayburn"],
                    "hides": ["Quiet, wry satisfaction watching Konrad's open-review gamble pay off in Congress"],
                    "must_not_know": ["What exact May 27 Texas and May 28 Illinois floor dates O'Sullivan is about to serve in the corridor"],
                    "nested_tom": ["Ferrara knows Claire respects him far more as an honest rival than as a fake convert"],
                },
            },
            "cause_and_effect": "Beat 281 O'Sullivan waving cropped NEUP page 264 -> Because Bellamy swears in Julian Ferrara to read page 261 alongside page 264 -> Rep. Whitman pulls federal preemption pending NAIC adoption, cleanly retiring trg_naic_model_transparency_floor.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Repents tearfully for ever working in private insurance and joins Claire's public audit board.",
                    "original_chosen_reaction": "Opens bluntly declaring he is NOT Claire's ally and plans to out-compete public voluntary pools next quarter, then shreds NHAA's crop purely out of fierce MIT actuarial integrity.",
                    "new_light_reframe": "One of the finest prestige-HBO payoffs across all five seasons: Season 4's decision to print Ferrara's dissent pays off strictly because he stayed himself.",
                    "voice_fingerprint_check": "Razor-crisp MIT actuarial pride ('I am a Fellow of the Society of Actuaries before I am anyone's talking point!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, still vindication realizing that refusing to silence an adversary in March became the exact lever that protected open math in May without a single covert string.",
                    "whole_life_pressure": "Staying silent behind Rayburn's rail before catching the afternoon train north to Cambridge for Bern's final 45-hour sprint.",
                    "sensory_perceptions": {"sight": "Rep. Whitman's walnut gavel coming down beside Ferrara's uncropped hardcover", "hearing": "Ferrara endorsing Bellamy's zero-PII floor while swearing to beat Claire fairly next quarter", "touch_and_kinesthetics": "Miriam's warm fingertips brushing briefly against his coat sleeve beside the gallery rail", "smell": "Polished oak and studio lights", "taste": "Clean air"},
                    "triggered_memories": ["Beat 245 handing Julian Ferrara six unedited pages in NEUP's assembly chamber"],
                    "emotions": {"surface_emotion": "composed quiet stillness", "hidden_underlying_emotion": "profound, unboastful pride in open scholarship"},
                    "needs": ["Step quietly into the corridor beside Miriam and watch how Meredith O'Sullivan counter-strikes"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; luminous quiet joy watching Season 4's open-page principle shatter federal preemption on live television.",
                    "whole_life_pressure": "Less than forty-eight hours until Bern's Friday May 21 Open Archive hearing.",
                    "sensory_perceptions": {"sight": "O'Sullivan's razor-calm exit through Rayburn's tall doors", "hearing": "Committee gavel ringing clean across the packed gallery", "touch_and_kinesthetics": "Warmth of Konrad's sleeve beneath her knuckles", "smell": "Warm marble and oak", "taste": "Clean spring air"},
                    "triggered_memories": ["Beat 271 conceding Ferrara's 74.6% complexity variance cleanly during her own defense"],
                    "emotions": {"surface_emotion": "radiant grounded composure", "hidden_underlying_emotion": "sharp alert instinct that O'Sullivan's calm exit means a statehouse counter-move awaits outside"},
                    "needs": ["Follow Claire, Rachel, and Harold out into the marble corridor and catch the northbound train to Cambridge"],
                    "intentions": "Stand beside Konrad six feet back in Rayburn's marble corridor.",
                    "internal_monologue": "Julian Ferrara did not become a saint; he stayed an honest actuary and buried NHAA's crop on C-SPAN. Now watch Meredith O'Sullivan's next move in the hallway.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, delighted emeritus amusement watching C-SPAN from Montpelier's public reading room.",
                    "whole_life_pressure": "Cross-checking Swiss Federal Administrative Court St. Gallen appeal timelines for Nora ahead of Friday.",
                    "sensory_perceptions": {"sight": "C-SPAN gavel flash on the municipal screen", "hearing": "Quiet Montpelier bookshelves", "touch_and_kinesthetics": "Warm tea mug beside Swiss legal statutes", "smell": "Maple wood and Earl Grey", "taste": "Crisp tea"},
                    "triggered_memories": ["Forfeiting his Emeritus pension in Beat 55 so open truth could outlast quiet deals"],
                    "emotions": {"surface_emotion": "dry chuckling satisfaction", "hidden_underlying_emotion": "sharp foreboding over Helvetia-Rhein's German-Swiss injunction filed in Bern"},
                    "needs": ["Send Nora the exact Swiss Federal Administrative Court statutory text before tomorrow morning"],
                    "intentions": "Transmit Zurich's internal IP exception citation cleanly to Nora in Cambridge.",
                    "internal_monologue": "Ha! Julian Ferrara rode an early train to Congress just to defend his own footnotes. Now if only Zurich holds half as cleanly on Friday.",
                    "offscreen_activity": "Researches Swiss Article 47 academic-IP carve-outs in Montpelier's public reading room for Nora's Thursday Cambridge call.",
                },
            ],
        },
        "screenplay_beat": {"script": s282},
        "player_handoff": {
            "active_dilemma": "Congress just pulled federal preemption pending NAIC's June plenary, cleanly retiring Harold Bellamy's trigger, yet Meredith O'Sullivan walked straight into the Rayburn marble corridor without flinching.",
            "prompt": "How do you step out into Rayburn's marble corridor beside Dr. Miriam Hale at 12:20 PM?",
        },
    }))

    # =========================================================================
    # BEAT 283: Wed May 19, 2027 - 12:20 PM | Rayburn Marble Corridor | "The Statehouse Pivot"
    # =========================================================================
    p283 = (
        "Advancing sixty-five minutes into the echoing pale marble corridor outside Rayburn Room 2123 at 12:20 PM "
        "Wednesday, May nineteenth, I take my familiar quiet stance six full feet back beside a fluted limestone "
        "column with wholly trigger-free Dr. Miriam Hale, my self-paid Amtrak stub and intact October 2028 Bern "
        "censure slip flat inside my coat pocket (zero consulting or lobbying fee sought). Watching Julian "
        "Ferrara exchange a crisp, wholly unsentimental competitor's nod with Claire Hargrove before catching "
        "his northbound train and Commissioner Harold Bellamy close out his NAIC commitment cleanly alongside "
        "Martha Delgado, I stay still as Meredith O'Sullivan steps into Claire and Dr. Rachel Solis's path "
        "carrying two crimson-tabbed statehouse dockets for Texas and Illinois. When Rachel glances six feet "
        "back at me after O'Sullivan mocks state legislatures facing one-point-nine-million-dollar hospital "
        "paperwork costs before NAIC's June plenary, I speak one plain, unpaid scholar's observation from "
        "behind my rail: that a compliance-cost myth only survives in Texas and Illinois as long as clean "
        "zero-PII hospital auditing stays locked inside Massachusetts's desks instead of open-source code any "
        "state auditor can run for under eighty-five thousand dollars."
    )
    s283 = "\n".join([
        "INT. RAYBURN MARBLE CORRIDOR - MIDDAY",
        "",
        "Bright May sun slashes tall marble columns. Julian Ferrara snaps his briefcase shut beside Claire Hargrove and Harold Bellamy while Konrad stands six clear feet back beside Dr. Miriam Hale. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_rayburn_corridor",
            magnitude=25,
            changes={
                "lighting": "bright_midday_sun_over_rayburn_marble_columns",
                "atmosphere": "crisp_post_hearing_pivot_into_texas_and_illinois_statehouse_showdown",
            },
            cause="Hearing ends cleanly in Washington as NHAA immediately shifts onto Texas and Illinois floor calendars",
        ),
        "",
        "JULIAN FERRARA",
        "Keep the applause short, Ms. Hargrove and Dr. Solis; I caught a five AM train to defend my own six pages, not to join Massachusetts's payroll! Next quarter Northstar builds open voluntary multi-comorbidity outreach that beats your eighty-one-point-two percent fair and square. Good afternoon, Commissioner Bellamy; keep the floor honest in June.",
        "",
        "Ferrara strides briskly toward the South Capitol doors. Two paces behind him, Meredith O'Sullivan halts opposite Claire, Delgado, Bellamy, and Rachel holding two crimson-tabbed legislative calendars, wholly unruffled.",
        "",
        "MEREDITH O'SULLIVAN",
        "Magnificent theater inside Room Twenty-One-Twenty-Three, Harold, truly. You bought yourself twenty-five days before NAIC's June plenary! Now read both statehouse stamps hitting wire desks this minute before you celebrate on the Acela!",
        "Because Congress deferred to NAIC, our coalition is NOT waiting for Washington! Texas's Senate locked our 'Algorithmic Commerce Safe Harbor Compact' for a floor vote THURSDAY, MAY TWENTY-SEVENTH, and Illinois locked its floor vote FRIDAY, MAY TWENTY-EIGHTH! Even with CHIA Footnote Nine, fifty hospitals in Houston and Chicago still look at Mr. Reynolds's one-point-nine-million-dollar compliance headline and vote preemption BEFORE June arrives! See you in Austin and Springfield, Claire. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_texas_illinois_safe_harbor_dockets",
            magnitude=75,
            changes={
                "ownership_possession": "nhaa_meredith_osullivan_fast_tracked_in_austin_and_springfield",
                "functional_or_digital_state": "texas_may_27_and_illinois_may_28_floor_votes_on_algorithmic_commerce_safe_harbor_compact_ahead_of_naic_june_plenary",
            },
            cause="O'Sullivan pivots NHAA's preemption push directly into May 27 Texas and May 28 Illinois floor votes",
        ),
        "",
        "O'Sullivan clicks smoothly away down the marble hall. Bellamy exhales dryly beside Martha Delgado as Rachel Solis turns six feet back toward Konrad's quiet unpaid remark about open-source hospital audit code. Instantly, Rachel's quiet Michigan-statistician pride catches fire with crystal clarity. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=75,
            changes={
                "name": "The Open Auditor Replication Standard",
                "activation_status": "active",
                "condition": "Whenever state preemption coalitions in Texas, Illinois, or national trade lobbies cite inflated multi-million-dollar compliance-overhead projections to block zero-PII aggregate denominator review ahead of NAIC's June plenary, Lead Quantitative Auditor Dr. Rachel Solis's open-craft pride compels her to publish an open-source, zero-PII, under-$85,000 hospital-and-state denominator replication toolkit audited live across Baystate, Merrimack Valley, and Massachusetts's four cities so no state legislature can pass preemption off a compliance-cost myth.",
                "exceptions": [
                    "Strictly barred from exposing individual patient HIPAA medical records; processes zero-PII aggregate denominators only",
                    "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028",
                    "Suspended if open replication fails to hold sub-$85,000 hospital audit overhead across independent Texas or Illinois safety-net test runs before May 27"
                ],
                "hard_invariants": [
                    "Dr. Rachel Solis publishes strictly under lawful Massachusetts Open Audit Board open-source public-interest authority",
                    "Cannot be dissolved until Texas (May 27), Illinois (May 28), and NAIC's June plenary settle the Algorithmic Commerce Safe Harbor Compact in public daylight"
                ],
                "intensity_driver": "texas_may_27_and_illinois_may_28_safe_harbor_compact_floor_votes_before_naic_june_plenary",
                "cooldown_or_timer_hours": 240.0,
            },
            cause="Konrad's unpaid six-foot observation on replacing compliance-cost myths with open-source <$85k tooling hooks Rachel Solis's quantitative craft pride",
        ),
        "",
        "RACHEL SOLIS",
        "Stay spotless behind that stone pillar, Konrad, because you just handed us the exact wrench that breaks Texas and Illinois! Meredith O'Sullivan is counting on Houston and Chicago hospitals fearing one-point-nine-million-dollar vendor lock-in! By Monday morning, Claire and Martha, I am releasing our complete Baystate and Merrimack zero-PII Chapter One-Seventy-Six-J denominator audit pipeline as FREE OPEN-SOURCE PUBLIC SOFTWARE running under eighty-five thousand dollars per hospital, zero HIPAA identifiers, zero proprietary parent fees! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "emotional": "crisp_empirical_confidence -> luminous_sovereign_builder_resolve",
                "knowledge_gained": "nhaa_locked_may_27_texas_and_may_28_illinois_floor_votes_ahead_of_naic_june_plenary",
            },
            cause="Rachel Solis commits to publishing an open-source sub-$85k zero-PII denominator toolkit before May 27/28",
        ),
        "",
        "CLAIRE HARGROVE",
        "Free open-source zero-PII audit software straight onto Texas and Illinois desks before May twenty-seventh! Harold, take your six-state floor back to Harrisburg cleanly; Rachel, Martha, and I catch the north train to build that release tonight, and Konrad and Miriam, Nora just texted urgent red from Cambridge about Helvetia-Rhein filing a Bern injunction! Go finish Europe on Friday!",
    ])
    beats.append((p283, {
        "turn_metadata": {
            "beat_id": 283,
            "scene_title": "The Statehouse Pivot",
            "location_id": "loc_rayburn_corridor",
            "in_world_timestamp": "2027-05-19T12:20:00Z",
            "in_world_day_label": "Wednesday, May 19, 2027 - 12:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 5 minutes",
            "calendar_check": "Advances monotonically +1h 05m from Beat 282 (Wed May 19 11:15 AM) to Wed May 19 12:20 PM.",
            "why_cut_here": "Transforms Congress's victory immediately into Season 5 Act III's American cliff (Texas May 27 / Illinois May 28 / NAIC June) and plants Season 5 Act II Trigger #2 (`trg_open_auditor_replication_standard` on Dr. Rachel Solis) while launching Konrad and Miriam north toward Bern's Friday showdown.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "O'Sullivan wants Texas (May 27) and Illinois (May 28) to break open-denominator parity before NAIC's June plenary while Rachel and Claire need open-source <$85k proof to disarm hospital compliance fear",
                    "what_if_they_fail": "Texas and Illinois pass the Algorithmic Commerce Safe Harbor Compact, fracturing NAIC before June",
                    "why_now": "Wednesday May 19 12:20 PM - eight days before Texas votes May 27 and 44 hours before Bern convenes Friday May 21",
                },
                "value_charge_flip": "post_congress_momentum: fleeting_relief -> dual_front_sprint_to_austin_springfield_and_bern",
                "active_opposition_and_clock": "Thu May 27 Texas floor + Fri May 28 Illinois floor + NAIC June plenary + Fri May 21 Bern Open Archive hearing (44 hours!).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Beating federal preemption in Congress simply pushes NHAA straight into two massive statehouses banking on hospital compliance-cost fear before NAIC meets in June.",
            "pressure_and_dilemma": "Launch Rachel's open-source sub-$85k toolkit cleanly under zero-PII rules while Konrad and Miriam race back to Cambridge for Helvetia-Rhein's new Bern injunction.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora's urgent Cambridge text flags Helvetia-Rhein's newly filed German-Swiss cross-border injunction."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire pivots Massachusetts's Multi-State Compact straight onto Texas (May 27) and Illinois (May 28)."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Bern Docket 2028-09 faces Helvetia-Rhein's eleventh-hour cross-border injunction ahead of Friday May 21."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann awaits Thursday's emergency Cambridge-Geneva-Zurich bridge."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Newly planted on Dr. Rachel Solis via Konrad's unpaid six-foot observation; commits her to release an open-source <$85k zero-PII hospital audit toolkit ahead of May 27/28."},
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": ["O'Sullivan locked May 27 Texas and May 28 Illinois floor votes", "Open-source <$85k zero-PII hospital audit code strips Reynolds's compliance myth cleanly", "Zero HIPAA PII and zero Konrad consulting prior to Oct 2028"],
                    "falsely_believes": ["Texas hospital CFOs will welcome open-source software smoothly without political pushback"],
                    "hides": ["Fierce thrill stepping from whistleblower to national open-infrastructure builder"],
                    "must_not_know": ["What exact commercial pressure NHAA will deploy against Texas safety-net test hospitals next week"],
                    "nested_tom": ["Rachel knows Claire trusts her open-source engineering enough to stake Massachusetts's national compact on it"],
                },
            },
            "cause_and_effect": "Beat 282 federal preemption pulled -> Because O'Sullivan immediately pivots to May 27 Texas and May 28 Illinois citing $1.9M compliance costs -> Konrad's unpaid six-foot observation plants trg_open_auditor_replication_standard on Dr. Rachel Solis while Nora's urgent text pulls Konrad and Miriam back to Cambridge for Bern.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_meredith_osullivan",
                    "obvious_cliche_reaction": "Threatens Claire angrily or storms out humiliated after losing Congress.",
                    "original_chosen_reaction": "Compliments Bellamy smoothly on buying twenty-five days and drops already-calendared May 27 Texas and May 28 Illinois floor votes right onto Claire's lap without raising her voice.",
                    "new_light_reframe": "Maintains Meredith O'Sullivan as a formidable, grounded Season 5 antagonist all the way into Act III.",
                    "voice_fingerprint_check": "Velvet Chicago-K-Street chill ('You bought yourself twenty-five days before NAIC's June plenary!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp satisfaction watching Rachel Solis step into full architectural sovereignty while his own Bern compliance wall remains untouched.",
                    "whole_life_pressure": "Catching the northbound Amtrak back to Cambridge with Miriam ahead of Thursday's 9:30 AM Bern prep.",
                    "sensory_perceptions": {"sight": "Rachel's sudden focused spark beside Claire and Martha Delgado", "hearing": "O'Sullivan naming Austin May 27 and Springfield May 28 without a tremor", "touch_and_kinesthetics": "Phone buzzing once inside his coat with Nora's Cambridge Bern alert", "smell": "Cool Capitol marble", "taste": "Clean air"},
                    "triggered_memories": ["Beat 74 meeting Rachel Solis in a rainy Back Bay stairwell alcove when her Somerville mortgage rode on one residual table"],
                    "emotions": {"surface_emotion": "composed strategic calm", "hidden_underlying_emotion": "quiet pride seeing how completely Rachel now owns her craft"},
                    "needs": ["Get north to Cambridge with Miriam tonight and face Helvetia-Rhein's Bern injunction tomorrow morning"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard ignited cleanly across her Michigan quantitative pride.",
                    "whole_life_pressure": "Five days to package, document, and publish a spotless zero-PII open-source hospital denominator toolkit before May 27.",
                    "sensory_perceptions": {"sight": "O'Sullivan's back disappearing smoothly down Rayburn marble", "hearing": "Konrad's plain six-foot sentence unlocking the exact engineering answer", "touch_and_kinesthetics": "Fingers already mentally sketching clean open-source schema modules", "smell": "Marble floor polish", "taste": "Dry air"},
                    "triggered_memories": ["Patching Boston's 2009 triple-decker CSV collision overnight at Copley Square"],
                    "emotions": {"surface_emotion": "luminous engineering resolve", "hidden_underlying_emotion": "deep quiet joy turning her statistical craft into free public infrastructure"},
                    "needs": ["Catch the northbound train with Claire and start packaging the sub-$85k zero-PII toolkit tonight"],
                    "intentions": "Ship the open-source hospital denominator repository before Monday morning.",
                    "internal_monologue": "One point nine million in vendor lock-in versus eighty-five thousand in open-source zero-PII code. Let Houston and Chicago hospitals test it themselves before May twenty-seventh.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; brisk readiness pivoting straight from Washington's corridor back toward Europe's Friday Bern hearing.",
                    "whole_life_pressure": "Helping Nora and Arthur navigate Helvetia-Rhein's new Bern injunction tomorrow morning in Cambridge.",
                    "sensory_perceptions": {"sight": "Nora's red-flagged Cambridge message glowing on her phone", "hearing": "Ferrara's brisk, honest goodbye echoing off marble", "touch_and_kinesthetics": "Satchel strap warm over her linen blazer", "smell": "Bright Capitol sun", "taste": "Clean spring air"},
                    "triggered_memories": ["Beat 279 signing Basel-Geneva knowing Europe's consent fight is already live"],
                    "emotions": {"surface_emotion": "alert poised focus", "hidden_underlying_emotion": "keen personal investment in watching Bern resolve Zurich's archive cleanly before September"},
                    "needs": ["Ride north to Cambridge beside Konrad and meet Nora at 9:30 AM tomorrow"],
                    "intentions": "Book two self-paid northbound coach seats right outside Union Station.",
                    "internal_monologue": "Washington held, Rachel is building open infrastructure for Texas and Illinois, and now Helvetia-Rhein just fired a cross-border injunction in Bern. Back to Cambridge.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_rectorate_payroll_shield wrestling hard against brutal departmental fear in Zurich.",
                    "whole_life_pressure": "Knowing entering Zurich's internal 2024 build hash (v2.4-HR-138) turns a 30-day freeze into permanent 2.4M CHF termination.",
                    "sensory_perceptions": {"sight": "Zurich's sealed 2024 internal build-hash certificate open under his study lamp", "hearing": "Six junior doctoral fellows chatting quietly down the corridor", "touch_and_kinesthetics": "Heavy silver pen resting beside Rector Kopp's memo", "smell": "Old Zurich oak and cold coffee", "taste": "Bitter espresso"},
                    "triggered_memories": ["Promising eighteen young scholars their Zurich stipends were safe when he took the restructured chair"],
                    "emotions": {"surface_emotion": "granite sleepless dread", "hidden_underlying_emotion": "growing certainty that Helvetia-Rhein's injunction leaves him only one honest choice"},
                    "needs": ["Hear whether Sabine Hofstetter actually secured Swiss National Science Foundation emergency bridge money before Friday"],
                    "intentions": "Join Nora, Gert, and Sabine on tomorrow's 9:30 AM EDT / 15:30 CET bridge.",
                    "internal_monologue": "If I put build hash v2.4-HR-138 onto Claudia Steiner's screen Friday, Helvetia-Rhein kills two-point-four million francs on the spot. Sabine better bring real Swiss science francs tomorrow.",
                    "offscreen_activity": "Verifies Zurich's internal 2024 build-hash certificate v2.4-HR-138 in his Zurich study ahead of Thursday's bridge call.",
                },
            ],
        },
        "screenplay_beat": {"script": s283},
        "player_handoff": {
            "active_dilemma": "Washington is held until May 27/28, and back in Cambridge Nora has Helvetia-Rhein's newly filed German-Swiss cross-border injunction waiting twenty-two hours before Friday's Bern hearing.",
            "prompt": "How do you step into Cambridge Public Library at 9:30 AM Thursday for the emergency Zurich-Geneva-Montpelier bridge?",
        },
    }))

    # =========================================================================
    # BEAT 284: Thu May 20, 2027 - 9:30 AM | Cambridge Public Library | "The Catch-Twenty-Two"
    # =========================================================================
    p284 = (
        "Advancing twenty-one hours and ten minutes north back to rain-bright Cambridge at 9:30 AM Thursday, "
        "May twentieth (3:30 PM Zurich and Geneva time) inside the municipal public reading room of Cambridge "
        "Public Library twenty-two and a half hours before Bern's Friday May twenty-first Open Archive "
        "Provenance Hearing, I take my quiet seat cleanly two chairs back beside my intact October 2028 Bern "
        "censure slip (seventeen honest months still untouched, zero Swiss fee or commutation sought) and "
        "NEUP's hardcover while Dr. Nora Lindholm and Dr. Miriam Hale open the conference speaker linking Prof. "
        "Gert in Montpelier, Dr. Sabine Hofstetter in Geneva, and Zurich Chair Dr. Christoph Baumann. Staying "
        "completely silent behind my rail as Helvetia-Rhein's German-Swiss cross-border injunction sparks fierce "
        "friction straight between Nora and Baumann over entering Zurich's internal 2024 build-hash certificate "
        "v2.4-HR-138, I listen closely as Sabine Hofstetter lays the real, unvarnished Swiss public bridge math "
        "straight onto the table."
    )
    s284 = "\n".join([
        "INT. CAMBRIDGE PUBLIC LIBRARY READING ROOM - MORNING",
        "",
        "May rain beads tall municipal glass. Konrad sits cleanly two chairs back beside his intact Bern slip as Nora spreads Helvetia-Rhein's crimson-bordered injunction before Miriam while Prof. Gert, Dr. Sabine Hofstetter, and Dr. Christoph Baumann speak live across the conference bridge. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_helvetia_rhein_bern_injunction",
            magnitude=50,
            changes={
                "ownership_possession": "filed_by_helvetia_rhein_counsel_on_bern_docket_2028_09",
                "spatial_location": "cambridge_public_library_oak_table",
                "functional_or_digital_state": "german_swiss_cross_border_data_protection_injunction_blocking_direct_bafin_linkage_without_internal_zurich_build_hash",
            },
            cause="Helvetia-Rhein attempts an eleventh-hour German-Swiss Article 47 catch-22 ahead of Friday's Bern hearing",
        ),
        "",
        "NORA",
        "Read paragraph four of Helvetia-Rhein's brand-new German-Swiss Data-Protection Injunction before tomorrow eight AM hits us blind, everyone! Their compliance director, Dieter Brandt, is NOT denying German BaFin's thirteen-point-eight-percent public bulletin exists! He is claiming Dr. Claudia Steiner has ZERO legal bridge connecting aggregate German BaFin data to Helvetia-Rhein's 2024 Zurich contract WITHOUT breaking Swiss Article Forty-Seven first!",
        "There is ONLY ONE document wholly outside Swiss banking secrecy that shatters Brandt's catch-twenty-two tomorrow morning, Dr. Baumann: Zurich's OWN 2024 internal university software build-hash certificate, version two-point-four-HR-one-three-eight! That hash is university academic IP matching Basel's open December fourth export manifest! Put it onto Claudia Steiner's screen tomorrow!",
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Stop shouting commands across the Atlantic like my eighteen doctoral students are footnotes in your audit, Dr. Lindholm! Do you have ANY idea what happens sixty seconds after I lay Zurich's internal build hash onto Bern's screen tomorrow?! Helvetia-Rhein's syndicate does NOT extend a thirty-day freeze: they PERMANENTLY TERMINATE TWO-POINT-FOUR MILLION SWISS FRANCS on the spot! And unlike Amherst, I do not have three American statehouses standing behind my hallway!",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Easy on both ends of the wire, Christoph and Nora! My pension stays permanently forfeited up here in Montpelier, so I know what real bills look like. Christoph, Nora's statutory catch is right: university build-hash IP sits one hundred percent outside Article Forty-Seven client banking secrecy, AND protects your six clean scrubbed clients untouched! Sabine, tell Zurich straight what public Swiss funds actually exist before tomorrow morning!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Zero fairy tales from Geneva, Christoph, and strictly honoring Mr. Lindner's intact October 2028 wall with zero franc touching his name. Last night I sat three hours with the Director of the Swiss National Science Foundation emergency integrity fund. If Zurich enters build hash v2.4-HR-one-three-eight cleanly in public daylight tomorrow and Helvetia-Rhein retaliates, SNSF can open an immediate merit-based emergency payroll bridge covering ONE-POINT-EIGHT MILLION SWISS FRANCS! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_christoph_baumann",
            magnitude=25,
            changes={
                "emotional": "flinty_sovereign_academic_resolve -> grim_calculating_crucible_strain",
                "knowledge_gained": "snsf_emergency_bridge_covers_1_8m_chf_leaving_real_600k_chf_permanent_gap_if_helvetia_rhein_terminates",
            },
            cause="Sabine Hofstetter confirms 1.8M CHF SNSF bridge leaving Zurich a real 600,000 CHF deficit if Baumann enters v2.4-HR-138",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Hear the honest scar cleanly: one-point-eight million STILL leaves your department a genuine SIX-HUNDRED-THOUSAND-FRANC shortfall to bridge through open European consortium grants this summer! Nobody in Geneva is promising a painless tomorrow, Christoph!",
        "",
        "MIRIAM",
        "Eighteen innocent students shielded seventy-five percent cleanly by Swiss public science, six clean 2024 clients protected under Article Forty-Seven, and six hundred thousand honest francs left to fight for in daylight instead of bowing to a bank that lied to your face. Twenty-two hours until Friday eight AM Eastern at Kendall Square Consulate, Dr. Baumann. Sleep on what kind of chair you want Zurich to be.",
    ])
    beats.append((p284, {
        "turn_metadata": {
            "beat_id": 284,
            "scene_title": "The Catch-Twenty-Two",
            "location_id": "loc_cambridge_public_library",
            "in_world_timestamp": "2027-05-20T09:30:00Z",
            "in_world_day_label": "Thursday, May 20, 2027 - 9:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 10 minutes",
            "calendar_check": "Advances monotonically +21h 10m from Beat 283 (Wed May 19 12:20 PM) to Thu May 20 9:30 AM EDT (15:30 CET).",
            "why_cut_here": "Sets up Friday's Bern climax with an airtight legal catch-22 (German-Swiss injunction vs. Zurich build hash v2.4-HR-138), sharp friction between Nora and Baumann, and a brutally honest 1.8M CHF vs. 600k CHF shortfall.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora needs Baumann to enter Zurich's internal 2024 build hash v2.4-HR-138 tomorrow to shatter Helvetia-Rhein's Article 47 catch-22 while Baumann fears permanent 2.4M CHF termination",
                    "what_if_they_fail": "Dr. Claudia Steiner's hands are tied by Helvetia-Rhein's cross-border injunction and Helvetia-Rhein keeps harvesting workers at k = 0.138 in the dark",
                    "why_now": "Thursday May 20 9:30 AM EDT - 22.5 hours before Friday May 21 8:00 AM EDT / 14:00 CET Bern hearing",
                },
                "value_charge_flip": "bern_provenance_leverage: bafin_breakthrough -> cross_border_catch_22_hinging_on_baumanns_spine",
                "active_opposition_and_clock": "22.5 hours to Fri May 21 8:00 AM EDT / 14:00 CET Bern Open Archive Provenance Hearing + 600,000 CHF shortfall + May 27/28 TX/IL.",
                "someone_behaves_badly": "Dr. Christoph Baumann snaps furiously across the Swiss line at Nora ('Stop shouting commands across the Atlantic like my eighteen doctoral students are footnotes in your audit!') over the permanent 2.4M CHF risk.",
            },
            "core_problem": "Breaking Helvetia-Rhein's Article 47 catch-22 lawfully requires Baumann to enter Zurich's own build hash v2.4-HR-138, guaranteeing permanent termination of 2.4M CHF and leaving a genuine 600,000 CHF shortfall even with SNSF's 1.8M CHF bridge.",
            "pressure_and_dilemma": "Put the honest 1.8M CHF / 600k CHF numbers squarely in front of Baumann without coercing him or promising fake bailouts.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora identifies Zurich's internal build hash v2.4-HR-138 as the exact non-Article-47 key breaking Helvetia-Rhein's injunction."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire aligns Massachusetts's open compact with Rachel's toolkit build ahead of May 27 Texas."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner's Friday May 21 hearing now hinges on whether an authenticated Zurich build hash bridges BaFin's 13.8% proof."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann stands squarely on the horns of his trigger: bow to 2.4M CHF donor blackmail or enter v2.4-HR-138 and carry a real 600,000 CHF shortfall."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel codes the open-source <$85k zero-PII hospital audit pipeline on State Street."},
            ],
            "who_knows_what": {
                "npc_christoph_baumann": {
                    "knows": ["Helvetia-Rhein filed a German-Swiss injunction creating an Article 47 catch-22", "Zurich's internal build hash v2.4-HR-138 breaks it cleanly while sparing 6 clean clients", "SNSF emergency bridge covers 1.8M CHF leaving a real 600,000 CHF shortfall"],
                    "falsely_believes": ["Entering v2.4-HR-138 tomorrow will settle Helvetia-Rhein's archive permanently without further Swiss court appeals"],
                    "hides": ["That he already placed the notarized v2.4-HR-138 sheet inside his Zurich briefcase"],
                    "must_not_know": ["That Dieter Brandt already prepared an emergency Swiss Federal Administrative Court stay appeal in St. Gallen"],
                    "nested_tom": ["Baumann realizes Miriam and Sabine refused to lie about the 600,000 CHF shortfall, which makes him trust them"],
                },
            },
            "cause_and_effect": "Beat 283 Nora's Cambridge Bern alert -> Because Helvetia-Rhein's German-Swiss injunction blocks direct BaFin linkage without Zurich's internal IP hash -> Nora and Sabine lay both v2.4-HR-138 and the honest 1.8M/600k CHF SNSF math onto Baumann's shoulders 22 hours before Bern.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "obvious_cliche_reaction": "Announces a miraculous full 2.4M CHF Swiss government bailout erasing all financial risk.",
                    "original_chosen_reaction": "Secures a real 1.8M CHF SNSF emergency bridge AND bluntly names the remaining 600,000 CHF summer deficit without softening one franc.",
                    "new_light_reframe": "Keeps Season 5 Act II's prestige-HBO realism spotless: honest courage still leaves real institutional work for Act III.",
                    "voice_fingerprint_check": "Austere, exact Geneva constitutional brevity ('Zero fairy tales from Geneva, Christoph... one-point-eight million STILL leaves your department a genuine SIX-HUNDRED-THOUSAND-FRANC shortfall').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, sharp recognition watching Christoph Baumann face the exact moral hinge Konrad himself failed in 2024 and honored in October 2026.",
                    "whole_life_pressure": "Twenty-two hours until Bern Docket 2028-09 convenes at Kendall Square Consulate while honoring his intact Oct 2028 rail.",
                    "sensory_perceptions": {"sight": "Rain streaking municipal windows beside Helvetia-Rhein's crimson injunction header", "hearing": "Baumann's fierce snap giving way to heavy silence over Sabine's 1.8M/600k CHF honesty", "touch_and_kinesthetics": "Hands calm on oak two chairs back", "smell": "Rain-damp wool and library stacks", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 35 signing his sworn Bern attestation knowing it would cost his own shelter"],
                    "emotions": {"surface_emotion": "austere watchful steadiness", "hidden_underlying_emotion": "deep empathy for the weight sitting on Baumann's shoulders tonight"},
                    "needs": ["Keep his October 2028 censure spotless tomorrow morning and hold one quiet night with Miriam in Cambridge first"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule razor-focused while cooling down from Baumann's earned pushback.",
                    "whole_life_pressure": "Formatting Basel's Beat 120 export hashes cleanly beside BaFin's 13.8% tables for 8:00 AM tomorrow.",
                    "sensory_perceptions": {"sight": "Her printed BaFin regression table next to Helvetia-Rhein's injunction", "hearing": "Sabine Hofstetter securing 1.8M CHF from SNSF", "touch_and_kinesthetics": "Warm knuckles tapping the edge of her binder", "smell": "Library oak", "taste": "Dry espresso"},
                    "triggered_memories": ["Rachel Solis rebuking her in Beat 82 for calling real people's paychecks a natural experiment"],
                    "emotions": {"surface_emotion": "taut disciplined focus", "hidden_underlying_emotion": "quiet guilt softened by relief that SNSF covers 75% of Baumann's payroll"},
                    "needs": ["Give Baumann space tonight and nail every decimal before Claudia Steiner at 8:00 AM tomorrow"],
                    "intentions": "Double-check all 6 clean clients' Article 47 protection footnotes tonight.",
                    "internal_monologue": "Fair rebuke from Christoph; eighteen kids' rent is never a footnote. Eighteen hundred thousand from SNSF gives him a bridge, and tomorrow morning we see if he walks across it.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; calm lucid grasp of the exact European scholarly world she is joining in September.",
                    "whole_life_pressure": "Twenty-two hours until Bern's Friday climax and one quiet Cambridge night beside Konrad first.",
                    "sensory_perceptions": {"sight": "Konrad's steady posture two chairs back beside NEUP's clothbound book", "hearing": "Sabine refusing fairy tales cleanly across the Atlantic", "touch_and_kinesthetics": "Signed Basel-Geneva letter resting flat inside her satchel", "smell": "Spring rain and old books", "taste": "Warm tea"},
                    "triggered_memories": ["Prof. Gert giving up his Emeritus pension cleanly without theatrics"],
                    "emotions": {"surface_emotion": "clear-eyed compassion", "hidden_underlying_emotion": "quiet certainty Baumann will bring that build hash tomorrow"},
                    "needs": ["Spend Thursday night warmly with Konrad before Friday morning's 7:55 AM Consulate session"],
                    "intentions": "Walk back through the May rain to their Cambridge guesthouse with Konrad.",
                    "internal_monologue": "Sabine told Christoph the exact shortfall without sugarcoating one franc. That is the exact standard I signed up for in Geneva.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claudia_steiner",
                    "entity_type": "human",
                    "unconscious_effects": "trg_bern_third_party_harm_threshold running crisp and impartial eighteen hours before Docket 2028-09 convenes.",
                    "whole_life_pressure": "Reviewing Helvetia-Rhein's German-Swiss injunction strictly on Swiss federal statutory text.",
                    "sensory_perceptions": {"sight": "Bern Federal Chancellery courtyard rain", "hearing": "Distant Zytglogge chimes", "touch_and_kinesthetics": "Steel fountain pen resting atop Docket 2028-09", "smell": "Old Swiss paper and stone", "taste": "Crisp mineral water"},
                    "triggered_memories": ["Dr. Annika Vogel's December 4 ruling proving primary cryptographic provenance beats corporate cover stories"],
                    "emotions": {"surface_emotion": "austere judicial impartiality", "hidden_underlying_emotion": "cold disdain for commercial lenders who hide behind Article 47 while harming consumers"},
                    "needs": ["Require lawful non-Article-47 provenance linking BaFin's 13.8% proof to 2024 tomorrow at 14:00 CET"],
                    "intentions": "Open Friday May 21 Docket 2028-09 on the exact second.",
                    "internal_monologue": "Brandt's cross-border injunction is legally clever. Unless Zurich itself produces authenticated university build provenance outside client banking secrecy, my statute ties my pen.",
                    "offscreen_activity": "Finalizes Friday's May 21 14:00 CET Bern Open Archive Provenance Hearing agenda with her commission clerk.",
                },
            ],
        },
        "screenplay_beat": {"script": s284},
        "player_handoff": {
            "active_dilemma": "Twenty-two hours remain before Bern's Friday May 21 Open Archive Provenance Hearing, hinging on whether Christoph Baumann risks permanent 2.4M CHF loss to enter Zurich's build hash v2.4-HR-138.",
            "prompt": "How do you spend Thursday night with Dr. Miriam Hale in Cambridge before Friday morning's Consulate session?",
        },
    }))

    return beats


def build_beats_285_to_288() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 285-288 (Thu May 20 PM -> Fri May 21 PM, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 285: Thu May 20, 2027 - 9:45 PM | Cambridge Guesthouse Room | "Across an Ocean, Still Chosen"
    # =========================================================================
    p285 = (
        "Advancing twelve hours and fifteen minutes into rain-softened Thursday night at 9:45 PM, May twentieth "
        "inside our quiet top-floor Cambridge guesthouse room ten hours before Bern Docket 2028-09 convenes at "
        "Kendall Square Consulate, I close my fountain pen cleanly and lay Dr. Miriam Hale's signed NDA-free "
        "Basel-Geneva chair contract right beside Beat Sixteen's creased white index card, NEUP's clothbound "
        "hardcover, and my intact October 2028 Bern censure slip (seventeen honest months still untouched, zero "
        "early commutation sought) under the warm bedside lamp. Telling wholly trigger-free Miriam softly that "
        "seeing her signed Geneva letter resting next to my intact Bern calendar makes September's ocean real "
        "for the first time and still leaves me prouder than any title I ever lost, I click the reading desk "
        "dark and gather her unhurriedly into my arms when she crosses the braided rug."
    )
    s285 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Soft May rain taps narrow brick dormer glass. Warm amber lamplight glows over Miriam's signed Basel-Geneva contract, Beat Sixteen's creased white card, NEUP's hardcover, and Konrad's intact Bern slip as Miriam slips her light wool cardigan onto the painted chair and steps smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "warm_amber_may_20_lamplight_against_rain_streaked_dormer",
                "atmosphere": "deep_unarmored_intimacy_honoring_septembers_approaching_ocean",
            },
            cause="Konrad and Miriam share the quiet eve of Friday's Bern hearing after Basel/Geneva is signed",
        ),
        "",
        "MIRIAM",
        "Look at those two sheets sitting side by side under one quiet Cambridge lamp, Konrad: my signed Basel-Geneva chair starting September first, and your intact October 2028 Bern order with not one day shaved off for convenience. Harrisburg held by two votes, Julian Ferrara buried NHAA's crop under Congressional oath, and tomorrow at eight AM Christoph Baumann decides whether Zurich belongs to science or to a lender.",
        "Yet tonight neither Washington nor Bern gets a foot past this oak door. Come close to me right here under the warm lamp and let me undo these dark linen buttons myself so my palms rest warm against your chest.",
        "",
        "She rises onto her toes to meet his mouth slowly, lips warm and certain against his while her fingers slide softly into the hair at his nape. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "clear_eyed_compassion -> deeply_present_devoted_warmth",
                "physiological": "warm_even_breath_and_soft_pulse_against_konrads_mouth",
            },
            cause="Miriam meets Konrad wholly unguarded on the eve of Bern's Friday hearing",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before tracing softly along the line of my jaw and down the quiet curve of my throat. Feel how steady and alive my breath turns right beneath your fingertips when every schedule across two continents waits cleanly outside in the May rain? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and draw me flush against you.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my hands glide across your shoulders and down your spine. Ease the light cotton cleanly off my shoulder and pull me down beside you onto the warm quilt.",
        "",
        "Folded linen rests across the wooden chair as warm amber light holds their unhurried closeness beside the rainy Cambridge glass. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_watchful_steadiness -> deeply_present_unarmored_tenderness",
            },
            cause="Konrad holds Miriam close honoring both her signed Basel/Geneva future and their unrigged room",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my waist and hip while your mouth returns soft and deep to mine without hurrying a single breath of this night. Thirteen honest months of salt water start in September, and tonight every single hour we hold each other stays wholly chosen, wholly awake, and wholly ours. Hold me close against you, kiss me slowly, and let morning find us ready for Bern.",
    ])
    beats.append((p285, {
        "turn_metadata": {
            "beat_id": 285,
            "scene_title": "Across an Ocean, Still Chosen",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-05-20T21:45:00Z",
            "in_world_day_label": "Thursday, May 20, 2027 - 9:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 15 minutes",
            "calendar_check": "Advances monotonically +12h 15m from Beat 284 (Thu May 20 9:30 AM) to Thu May 20 9:45 PM.",
            "why_cut_here": "Balances Chunk 20's adult intimacy rhythm cleanly (Pair 3 of 3) on the eve of Friday morning's Bern Open Archive Provenance Hearing before cutting via FADE TO BLACK straight into Kendall Square Consulate at 7:55 AM.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want one unhurried, deeply present night together honoring her signed Basel/Geneva future before Friday's Bern climax",
                    "what_if_they_fail": "Anxiety over Bern or September's distance would rob them of the honest summer they chose cleanly",
                    "why_now": "Thursday May 20 9:45 PM - ten hours before Bern Docket 2028-09 opens at 8:00 AM EDT / 14:00 CET",
                },
                "value_charge_flip": "eve_of_bern: transatlantic_strain -> serene_unarmored_mutual_steadiness",
                "active_opposition_and_clock": "10 hours 15 minutes until Fri May 21 8:00 AM EDT / 14:00 CET Bern Open Archive Provenance Hearing + May 27/28 TX/IL.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Living wholly inside tonight's warmth while both the signed Basel/Geneva letter and the intact October 2028 Bern slip lie face-up under the same lamp.",
            "pressure_and_dilemma": "Rest completely before Friday's high-wire Bern session knowing Baumann's decision tomorrow will either break Helvetia-Rhein's Article 47 wall or lock it shut.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora finishes checking every BaFin and Basel Beat 120 hash footnote for 8:00 AM tomorrow."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire coordinates with Texas and Illinois safety-net hospitals ahead of Rachel's open-source release."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "active_latent", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner convenes Bern Docket 2028-09 in ten hours at 14:00 CET / 8:00 AM EDT."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann faces his final Swiss night weighing v2.4-HR-138 against permanent 2.4M CHF loss."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel codes the open-source <$85k zero-PII hospital audit pipeline in Boston."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Basel/Geneva is signed and starts Sept 1, 2027", "Tomorrow's Bern hearing hinges on Baumann entering build hash v2.4-HR-138"],
                    "falsely_believes": ["Nothing distorted here; she faces Friday clear-eyed"],
                    "hides": ["How fiercely she wants Zurich's 18 students bridged cleanly before she lands in Switzerland this autumn"],
                    "must_not_know": ["That Dieter Brandt will serve a St. Gallen Swiss Federal Administrative Court emergency stay appeal tomorrow morning"],
                    "nested_tom": ["Miriam knows Konrad is deeply at peace keeping every day of October 2028 untouched"],
                },
            },
            "cause_and_effect": "Beat 284 Cambridge library prep -> Because Baumann is left to decide freely overnight and both sides of the lamp lie open -> Konrad and Miriam share a deeply anchored Cambridge night before cutting via FADE TO BLACK to Kendall Square Consulate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Second-guesses her Basel/Geneva signature out of sentimental pre-hearing anxiety.",
                    "original_chosen_reaction": "Sets her signed Basel/Geneva letter squarely beside Konrad's intact Bern slip with zero regret, savoring both tonight's warmth and September's approaching ocean.",
                    "new_light_reframe": "Affirms that their partnership thrives on full daylight rather than fragile dependence.",
                    "voice_fingerprint_check": "Warm, direct, unsentimental Miriam ('Thirteen honest months of salt water start in September, and tonight every single hour we hold each other stays wholly chosen').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded peace seeing Miriam's Basel/Geneva letter beside his Bern slip without a single phantom urge to bargain away October 2028.",
                    "whole_life_pressure": "Ten hours until Bern Docket 2028-09 opens at Kendall Square Consulate.",
                    "sensory_perceptions": {"sight": "Amber lamplight across Miriam's signed Geneva contract and Beat 16's card", "hearing": "Soft Cambridge rain on brick eaves", "touch_and_kinesthetics": "Warmth of Miriam's skin and steady hands along his shoulders", "smell": "Rain air and clean linen", "taste": "Warmth of her mouth"},
                    "triggered_memories": ["Beat 120 Dr. Annika Vogel telling him Europe would still have room for honest work when October 2028 arrives"],
                    "emotions": {"surface_emotion": "deep calm tenderness", "hidden_underlying_emotion": "quiet unshakable faith in their shared room across every mile"},
                    "needs": ["Hold Miriam close tonight and stand spotless inside Kendall Square Consulate at 7:55 AM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; serene, grounded love wholly free of guilt or hesitation.",
                    "whole_life_pressure": "Early 7:55 AM arrival at Kendall Square Consulate before driving north to Vermont afternoon.",
                    "sensory_perceptions": {"sight": "Konrad's steady gaze under amber lamplight", "hearing": "May rain brushing dormer glass", "touch_and_kinesthetics": "Warm palms holding her waist flush against him", "smell": "Clean cotton and rain", "taste": "Warmth of his lips"},
                    "triggered_memories": ["Beat 279 signing Basel/Geneva in blazing Tuesday noon sun"],
                    "emotions": {"surface_emotion": "deep sensual tenderness", "hidden_underlying_emotion": "luminous quiet certainty that tomorrow morning's Bern truth will stand"},
                    "needs": ["Rest deeply beside Konrad until dawn"],
                    "intentions": "Wake early with Konrad, brew Briggs coffee, and walk into Kendall Square beside Nora.",
                    "internal_monologue": "Both papers sit face-up under one lamp, thirteen honest months of ocean ahead, and not one shadow left anywhere in this room. Tomorrow morning Bern finishes the archive.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dieter_brandt",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, polished Swiss banking-counsel arrogance expecting his Article 47 catch-22 and 2.4M CHF club to lock Docket 2028-09 shut.",
                    "whole_life_pressure": "Protecting Helvetia-Rhein Consumer Credit from German BaFin and Swiss FINMA enforcement penalties.",
                    "sensory_perceptions": {"sight": "Two crisp folders on his Bern hotel desk: the 2.4M CHF termination notice and his pre-drafted St. Gallen stay appeal", "hearing": "Early morning Bern traffic", "touch_and_kinesthetics": "Silver cufflinks snapped shut cleanly", "smell": "Hotel espresso", "taste": "Crisp coffee"},
                    "triggered_memories": ["Closing three prior cross-border compliance disputes quietly behind Article 47"],
                    "emotions": {"surface_emotion": "silken corporate composure", "hidden_underlying_emotion": "calculating certainty that no Swiss chair sacrifices 2.4M CHF for an American lecturer"},
                    "needs": ["Keep Helvetia-Rhein's 2024 export dossier sealed today or immediately file his St. Gallen emergency stay"],
                    "intentions": "Hold 2.4M CHF cleanly over Baumann's head in front of Claudia Steiner at 14:00 CET.",
                    "internal_monologue": "Dr. Baumann is a rational department chair with eighteen students to feed. He will read my catch-twenty-two, look at two-point-four million francs, and keep his briefcase closed.",
                    "offscreen_activity": "Checks his St. Gallen Swiss Federal Administrative Court emergency stay filing on standby before entering Bern's Commission chamber.",
                },
            ],
        },
        "screenplay_beat": {"script": s285},
        "player_handoff": {
            "active_dilemma": "Friday morning, May 21 arrives in Kendall Square, five minutes before Bern Docket 2028-09 convenes live across the Atlantic.",
            "prompt": "How do you transition across the night into the Swiss Consulate General hearing room at 7:55 AM?",
        },
    }))

    # =========================================================================
    # BEAT 286: Fri May 21, 2027 - 7:55 AM EDT / 13:55 CET | Swiss Consulate Cambridge | "Article Forty-Seven in Daylight"
    # =========================================================================
    p286 = (
        "Cutting cleanly across a ten-hour-and-ten-minute overnight fade-to-black into crisp, rain-cleared Friday "
        "morning at 7:55 AM Eastern, May twenty-first (1:55 PM Bern time) inside the stark pale-birch hearing "
        "room of the Swiss Consulate General in Kendall Square five minutes before Docket 2028-09 convenes, I "
        "lay my intact October 2028 Bern censure slip (seventeen honest months still untouched, zero early "
        "commutation sought) squarely beside Dr. Annika Vogel's December fourth written provenance ruling and "
        "sit calmly next to Dr. Nora Lindholm and wholly trigger-free Dr. Miriam Hale. Watching Chair Dr. "
        "Claudia Steiner open Bern's verified Friday May twenty-first session live across the wall screen beside "
        "observer Dr. Sabine Hofstetter in Geneva and Dr. Christoph Baumann in Zurich, I sit motionless as "
        "Helvetia-Rhein Consumer Credit Compliance Director Dieter Brandt springs his German-Swiss Article "
        "Forty-Seven catch-twenty-two and dangles instant two-point-four-million-franc payroll restoration right "
        "in front of Baumann's eyes."
    )
    s286 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Sharp Friday sun crosses pale Swiss birch. Konrad's intact October 2028 Bern slip rests beside Annika Vogel's December fourth ruling as Chair Dr. Claudia Steiner presides live on screen from Bern opposite Dr. Christoph Baumann, Helvetia-Rhein Director Dieter Brandt, fifty-one, and observer Dr. Sabine Hofstetter. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_swiss_consulate_cambridge",
            magnitude=50,
            changes={
                "lighting": "crisp_friday_may_21_morning_light_across_pale_swiss_birch",
                "atmosphere": "razor_taut_transatlantic_bern_open_archive_provenance_hearing",
            },
            cause="Bern 2028 Censure-Review Commission Docket 2028-09 convenes on verified Friday May 21, 2027 at 14:00 CET",
        ),
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "Record open on verified calendar Friday, May twenty-first, 2027, fourteen-hundred Central European Time, Bern Censure-Review Commission Docket 2028-09. Note three bedrock parameters upfront: first, Mr. Konrad Lindner's October 2028 Swiss censure remains one hundred percent intact with zero reduction and zero Swiss affiliation; second, Zurich's six verified scrubbed 2024 clients remain permanently shielded under Swiss Article Forty-Seven; third, this session addresses SOLELY Helvetia-Rhein Consumer Credit's 2024 export provenance. Mr. Brandt, state your preliminary objection cleanly.",
        "",
        "DIETER BRANDT (ON SCREEN)",
        "Thank you, Madam Chair, for keeping European law above American academic theater. Helvetia-Rhein Consumer Credit respects German BaFin completely, AND we filed our German-Swiss Cross-Border Data-Protection Injunction yesterday on one unassailable statutory bar!",
        "Dr. Nora Lindholm's Six-University filing cites aggregate German BaFin installment-dispute bulletins showing a thirteen-point-eight-percent drop-off. Under Swiss Commercial Secrecy Article Forty-Seven, aggregate foreign statistical bulletins create ZERO lawful bridge to inspect a private Swiss lender's 2024 university contract WITHOUT an independent, authenticated Zurich software provenance hash! Until someone breaks Swiss banking secrecy illegally, Dr. Steiner has zero statutory authority to lift Article Forty-Seven! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_third_party_harm_threshold",
            trigger_id="trg_bern_third_party_harm_threshold",
            targets=["npc_claudia_steiner"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Brandt triggers the exact statutory provenance threshold inside Steiner's Article 47 harm test",
        ),
        "",
        "Brandt tilts his polished gaze smoothly toward Dr. Christoph Baumann's split-screen Zurich frame, his voice dropping to velvet commercial realism.",
        "",
        "DIETER BRANDT (ON SCREEN)",
        "Let us be sensible adults for eighteen young scholars' sake, Dr. Baumann. Close Docket 2028-09 sealed under Article Forty-Seven right now, and Helvetia-Rhein's syndicate wires every franc of our frozen TWO-POINT-FOUR MILLION SWISS FRANCS back onto Zurich's doctoral payroll before five o'clock today! Zero students hurt, zero careers ruined. Otherwise, our termination notice sits uncapped right beside my left hand.",
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "Spare my chamber thinly veiled funding ultimatums, Mr. Brandt; this Commission answers to Swiss federal law, not syndicate wire transfers. Yet on narrow statutory text, Dr. Lindholm, his provenance objection stands squarely on my desk: Basel's Beat One-Twenty export manifest proves Martin Lindqvist licensed code in 2024, and German BaFin proves a thirteen-point-eight-percent cliff in 2027. Give me one lawful, authenticated non-Article-Forty-Seven bridge locking those two files together right now, OR Swiss law forces me to close Docket 2028-09 sealed!",
    ])
    beats.append((p286, {
        "turn_metadata": {
            "beat_id": 286,
            "scene_title": "Article Forty-Seven in Daylight",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2027-05-21T07:55:00Z",
            "in_world_day_label": "Friday, May 21, 2027 - 7:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h 10m across overnight FADE TO BLACK from Beat 285 (Thu May 20 9:45 PM) to Fri May 21 7:55 AM EDT / 13:55 CET.",
            "why_cut_here": "Brings Bern's Open Archive Provenance Hearing to its razor edge: Steiner validates Brandt's statutory provenance requirement while Brandt holds 2.4M CHF live over Baumann's 18 PhD students.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Brandt wants Steiner to close Docket 2028-09 sealed on his Article 47 catch-22 while dangling 2.4M CHF to keep Baumann silent",
                    "what_if_they_fail": "Helvetia-Rhein escapes German BaFin and Swiss FINMA enforcement while continuing to harvest consumers at k = 0.138",
                    "why_now": "Friday May 21 8:00 AM EDT / 14:00 CET - live opening of Bern Docket 2028-09",
                },
                "value_charge_flip": "bern_hearing: legal_impasse -> all_eyes_locked_on_zurichs_chair",
                "active_opposition_and_clock": "Live Bern gavel + 2.4M CHF termination notice beside Brandt's left hand + St. Gallen stay appeal waiting in Brandt's briefcase.",
                "someone_behaves_badly": "Dieter Brandt blatantly dangles instant 2.4M CHF doctoral payroll restoration across a live Swiss federal hearing room to keep Christoph Baumann's briefcase closed.",
            },
            "core_problem": "Swiss federal statute genuinely bars Steiner from bridging aggregate German BaFin tables to a 2024 client contract without an authenticated non-Article-47 university provenance hash.",
            "pressure_and_dilemma": "Everything now rides on whether Christoph Baumann lets 2.4M CHF buy silence or enters Zurich's internal academic build hash v2.4-HR-138 in full daylight.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares to present her Six-University cross-border provenance matching Basel's Beat 120 hashes to BaFin."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire works State Street coordinating Texas/Illinois hospital partners ahead of May 27."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "firing", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Steiner demands one lawful non-Article-47 bridge linking 2024 export to 2027 BaFin harm."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Brandt puts 2.4M CHF straight across Baumann's conscience, testing his 28-year Swiss academic-independence pride to the breaking point."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel builds the open-source <$85k zero-PII hospital audit toolkit in Boston."},
            ],
            "who_knows_what": {
                "npc_dieter_brandt": {
                    "knows": ["Steiner just confirmed aggregate BaFin tables alone cannot pierce Article 47", "He holds a signed 2.4M CHF termination notice AND a pre-drafted St. Gallen emergency stay"],
                    "falsely_believes": ["Christoph Baumann will never throw away 2.4M CHF in front of live cameras"],
                    "hides": ["The pre-drafted St. Gallen Federal Administrative Court emergency stay inside his leather folder"],
                    "must_not_know": ["That Sabine Hofstetter already lined up 1.8M CHF in SNSF emergency bridge funding for Zurich"],
                    "nested_tom": ["Brandt believes Steiner's strict statutory ruling just handed him a clean victory"],
                },
            },
            "cause_and_effect": "Beat 285 quiet Cambridge eve -> Because Brandt springs his Article 47 catch-22 and Steiner requires a non-Article-47 provenance bridge -> The entire Bern hearing narrows onto Nora's proof and Christoph Baumann's briefcase.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claudia_steiner",
                    "obvious_cliche_reaction": "Ignores Swiss commercial secrecy law out of moral outrage and immediately unseals Helvetia-Rhein.",
                    "original_chosen_reaction": "Rebukes Brandt's funding ultimatum coldly AND strictly enforces Swiss federal statutory text requiring a lawful non-Article-47 provenance bridge.",
                    "new_light_reframe": "Makes Beat 287's build-hash breakthrough genuinely earned under real Swiss constitutional law.",
                    "voice_fingerprint_check": "Severe Bernese judicial exactness ('Spare my chamber thinly veiled funding ultimatums... Yet on narrow statutory text, his provenance objection stands squarely on my desk').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-clear stillness watching Brandt play the exact patronage script Martin Lindqvist once ran in Zurich.",
                    "whole_life_pressure": "Speaking strictly within his unpaid censured-scholar rail without asking Bern for a single day off October 2028.",
                    "sensory_perceptions": {"sight": "Baumann's pale, tight profile on Zurich's split screen beside Brandt's silken composure", "hearing": "Steiner laying down the exact non-Article-47 statutory threshold", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip resting flat beneath his fingertips on pale birch", "smell": "Clean Swiss birch polish and morning rain", "taste": "Briggs coffee"},
                    "triggered_memories": ["Beat 120 Dr. Annika Vogel authenticating primary cryptographic hashes at twelve noon"],
                    "emotions": {"surface_emotion": "austere unblinking poise", "hidden_underlying_emotion": "quiet readiness to put one plain question straight onto Baumann's conscience"},
                    "needs": ["Let Nora lay out the 6 clean clients and BaFin's 13.8% proof, then speak one unpaid truth straight to Baumann"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule locked razor-sharp on Steiner's statutory bridge requirement.",
                    "whole_life_pressure": "Delivering her Six-University cross-border provenance proof without alienating Baumann.",
                    "sensory_perceptions": {"sight": "Her clean tabbed provenance folder beneath the Kendall Square document camera", "hearing": "Brandt dangling 2.4M CHF over eighteen students", "touch_and_kinesthetics": "Steady fingers resting flat on Basel's Beat 120 export ledger", "smell": "Cool birch air", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 38 reading Zurich's eleven-minute deletion gap live onto Bern's speakerphone"],
                    "emotions": {"surface_emotion": "cold surgical command", "hidden_underlying_emotion": "fierce hope Baumann opens his briefcase in the next five minutes"},
                    "needs": ["Enter all 6 scrubbed clients' clearance alongside BaFin's 13.8% proof cleanly"],
                    "intentions": "Present the Six-University provenance audit and hand the floor straight to Baumann's conscience.",
                    "internal_monologue": "Brandt actually waved two-point-four million francs in front of Claudia Steiner. Look at Christoph's face on screen; he hates being bought.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; fierce quiet attention watching European institutional law work in daylight.",
                    "whole_life_pressure": "Driving north to Vermont with Konrad right after Bern gavels closed.",
                    "sensory_perceptions": {"sight": "Sabine Hofstetter seated calm and ready in Geneva's frame", "hearing": "Steiner holding both sides to Swiss federal text", "touch_and_kinesthetics": "Hands folded still beside her satchel holding her signed Basel-Geneva chair", "smell": "Clean birch wood", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 58 standing under Alder Ridge's projector facing Lindqvist"],
                    "emotions": {"surface_emotion": "lucid watchful calm", "hidden_underlying_emotion": "deep admiration for Steiner's incorruptible impartiality"},
                    "needs": ["Witness Bern's verdict cleanly beside Konrad and Nora"],
                    "intentions": "Stay completely still while Nora and Konrad meet Brandt's catch-22.",
                    "internal_monologue": "This is the real Europe I signed up for Tuesday noon: strict law, zero cheap theater, and one honest chair deciding whether a bank owns his university.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact driving intense preparation for Texas May 27 and Illinois May 28.",
                    "whole_life_pressure": "Reviewing Rachel Solis's first open-source <$85k zero-PII hospital audit build on State Street.",
                    "sensory_perceptions": {"sight": "Rachel's clean terminal passing zero-PII verification on Baystate and Merrimack sample sets", "hearing": "Boston harbor foghorn", "touch_and_kinesthetics": "Phone ready for Montpelier's afternoon porch check-in", "smell": "State Street coffee", "taste": "Black tea"},
                    "triggered_memories": ["Signing Worcester, Springfield, and Lowell into daylight in February"],
                    "emotions": {"surface_emotion": "brisk strategic focus", "hidden_underlying_emotion": "quiet excitement watching Rachel's open-source pipeline compile clean under $85k"},
                    "needs": ["Get two Texas and Illinois safety-net hospital CFOs testing Rachel's open toolkit before Monday"],
                    "intentions": "Call Montpelier's Route 12 porch with Rachel at 4:30 PM once Bern closes.",
                    "internal_monologue": "Rachel's open-source build runs clean in under two hours with zero HIPAA PII. Let Meredith O'Sullivan explain one-point-nine million in Austin next week.",
                    "offscreen_activity": "Coordinates with Rachel Solis on State Street to publish the open-source <$85k zero-PII hospital denominator toolkit before Monday.",
                },
            ],
        },
        "screenplay_beat": {"script": s286},
        "player_handoff": {
            "active_dilemma": "Dieter Brandt just boxed Bern's Commission inside Swiss Article 47 while dangling 2.4M CHF over Christoph Baumann's 18 PhD students, and only Zurich's own internal build hash v2.4-HR-138 can break the lock lawfully.",
            "prompt": "How do you and Nora answer Brandt's catch-22 and speak one unpaid truth across the screen to Christoph Baumann?",
        },
    }))

    # =========================================================================
    # BEAT 287: Fri May 21, 2027 - 8:45 AM EDT / 14:45 CET | Swiss Consulate Cambridge | "The Build Hash"
    # =========================================================================
    p287 = (
        "Advancing fifty taut minutes inside the sunlit Swiss Consulate hearing room to 8:45 AM Eastern (2:45 PM "
        "Bern time) while Nora presents her Six-University cross-border provenance replication clearing all six "
        "scrubbed 2024 Zurich clients cleanly and matching German BaFin's public thirteen-point-eight-percent "
        "cliff to Basel's open Beat One-Twenty export ledger, I wait until Dieter Brandt smiles coldly citing "
        "zero authenticated Zurich build hash and Chair Dr. Claudia Steiner asks whether I wish to place one "
        "unpaid factual remark onto Docket 2028-09 honoring my intact October 2028 Bern censure. Speaking "
        "plainly without asking for one day off October 2028 or one Swiss franc, I invoke Dr. Annika Vogel's "
        "December fourth primary-provenance ruling and put one quiet sentence straight across the Zurich screen "
        "to Dr. Christoph Baumann: telling him I learned in autumn 2024 what it costs to sit silent beside "
        "Martin Lindqvist's friction while calling it departmental stability, and asking whether two-point-four "
        "million francs buys Martin Lindqvist's shadow over Zurich's chair forever."
    )
    s287 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Hush locks across Bern, Zurich, Geneva, and Kendall Square after Konrad's single unpaid sentence crosses the screen. On Zurich's monitor, Dr. Christoph Baumann stares down at his leather briefcase for two stark seconds, then clicks both brass latches open cleanly and lifts a notarized Swiss university software certificate straight up to his document camera. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_rectorate_payroll_shield",
            trigger_id="trg_zurich_rectorate_payroll_shield",
            targets=["npc_christoph_baumann"],
            magnitude=75,
            changes={"activation_status": "firing"},
            cause="Baumann fires his Rectorate Payroll Shield refusing donor blackmail and entering Zurich's authenticated 2024 internal build hash v2.4-HR-138",
        ),
        "",
        "DR. CHRISTOPH BAUMANN (ON SCREEN)",
        "No, Mr. Lindner; two-point-four million francs does NOT buy Martin Lindqvist's shadow over my department! Enter Zurich University Internal Software Provenance Certificate v2.4-HR-one-three-eight onto Docket 2028-09 right now, Madam Chair! Wholly university academic intellectual property outside Swiss Article Forty-Seven client banking secrecy, SHA-256 matched straight to Basel's open Beat One-Twenty manifest AND to Helvetia-Rhein Consumer Credit's active 2027 k-equals-zero-point-one-three-eight installment module! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_zurich_build_hash_v24_hr138",
            magnitude=100,
            changes={
                "ownership_possession": "entered_by_dr_christoph_baumann_onto_bern_docket_2028_09",
                "functional_or_digital_state": "authenticated_zurich_internal_academic_ip_hash_bridging_2024_export_to_2027_bafin_13_8_percent_harm_outside_article_47",
            },
            cause="Dr. Christoph Baumann submits notarized internal build hash v2.4-HR-138 piercing Brandt's Article 47 catch-22 lawfully",
        ),
        "",
        "DIETER BRANDT (ON SCREEN)",
        "You just cost your own department its future, Dr. Baumann! Effective fourteen-forty-seven CET, Helvetia-Rhein's syndicate PERMANENTLY TERMINATES our two-point-four-million-franc Zurich payroll grant! And Madam Chair, note for your minutes that Helvetia-Rhein is filing an emergency Administrative Stay Appeal in the Swiss Federal Administrative Court in St. Gallen before five o'clock today to freeze any public unsealing prior to judicial review! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_st_gallen_emergency_stay_appeal",
            magnitude=75,
            changes={
                "ownership_possession": "helvetia_rhein_dieter_brandt_filing_in_st_gallen_federal_administrative_court",
                "functional_or_digital_state": "emergency_stay_appeal_attempting_to_freeze_bern_unsealing_before_bafin_and_finma_enforcement_and_terminating_2_4m_chf_grant",
            },
            cause="Brandt permanently terminates Zurich's 2.4M CHF grant and launches a St. Gallen emergency stay appeal",
        ),
        "",
        "Dr. Claudia Steiner verifies the SHA-256 match on her Bern terminal in crisp silence, uncapping her steel pen with unmistakable federal finality.",
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "Cryptographic provenance verified! Four binding rulings enter Bern Docket 2028-09 right now: First, all SIX scrubbed 2024 Zurich clients remain permanently sealed under Article Forty-Seven! Second, my Third-Party Harm Threshold is satisfied in full: Swiss Article Forty-Seven secrecy is hereby LIFTED ON HELVETIA-RHEIN CONSUMER CREDIT'S 2024 EXPORT LINEAGE, with immediate regulatory referral to German BaFin and Swiss FINMA, subject strictly to St. Gallen's emergency appellate docket! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_third_party_harm_threshold",
            trigger_id="trg_bern_third_party_harm_threshold",
            targets=["npc_claudia_steiner"],
            magnitude=100,
            changes={"activation_status": "expired"},
            cause="Steiner lifts Article 47 surgically on Helvetia-Rhein while sparing 6 clean clients and keeping Oct 2028 intact, fulfilling her Third-Party Harm Threshold in full",
        ),
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "Third, Mr. Konrad Lindner's intact October 2028 Swiss censure stands wholly unaltered, zero days commuted and zero franc paid! Fourth, let Swiss Federal Administrative Court in St. Gallen review our authenticated build hash in full daylight! Session closed!",
        "",
        "DR. SABINE HOFSTETTER (ON SCREEN)",
        "And entering Geneva's counter-stroke straight onto the record before you leave that room, Christoph: Swiss National Science Foundation's emergency integrity bridge just cleared ONE-POINT-EIGHT MILLION SWISS FRANCS for your eighteen doctoral fellows! Twelve fellows stay wholly funded, and together we fight for the remaining honest SIX-HUNDRED-THOUSAND-FRANC open-consortium bridge AND crush Brandt's St. Gallen stay appeal cleanly! Well stood, Zurich!",
        "",
        "NORA",
        "Six scrubbed clients spared, Helvetia-Rhein unmasked to BaFin and FINMA, and one-point-eight million cleared by SNSF! Now let us drive north to Vermont; six hundred thousand honest francs in Zurich and Texas and Illinois are waiting on Monday!",
    ])
    beats.append((p287, {
        "turn_metadata": {
            "beat_id": 287,
            "scene_title": "The Build Hash",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2027-05-21T08:45:00Z",
            "in_world_day_label": "Friday, May 21, 2027 - 8:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m from Beat 286 (Fri May 21 7:55 AM EDT) to Fri May 21 8:45 AM EDT / 14:45 CET.",
            "why_cut_here": "Delivers Season 5 Act II's European climax: Baumann fires his Rectorate Payroll Shield entering v2.4-HR-138, Steiner lifts Article 47 surgically on Helvetia-Rhein while sparing 6 clean clients and keeping Oct 2028 intact (cleanly retiring `trg_bern_third_party_harm_threshold`), AND Brandt lands two genuine Act III scars (permanent 2.4M CHF termination leaving a 600k CHF shortfall + St. Gallen emergency stay appeal).",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Baumann must choose academic sovereignty over 2.4M CHF so Steiner can lift Article 47 on Helvetia-Rhein's live k = 0.138 harm",
                    "what_if_they_fail": "Helvetia-Rhein locks its 2024 export dossier dark forever behind Swiss banking secrecy",
                    "why_now": "Friday May 21 8:45 AM EDT / 14:45 CET - decisive closing minutes of Bern Docket 2028-09",
                },
                "value_charge_flip": "bern_open_archive: article_47_deadlock -> unsealed_and_referred_to_bafin_finma_at_600k_chf_and_st_gallen_cost",
                "active_opposition_and_clock": "Helvetia-Rhein's St. Gallen Federal Administrative Court emergency stay appeal + Zurich's 600,000 CHF summer bridge gap + Thu May 27 Texas & Fri May 28 Illinois floor votes.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning Bern cleanly in daylight still triggers Helvetia-Rhein's permanent 2.4M CHF termination (leaving a real 600,000 CHF gap even after SNSF's 1.8M CHF bridge) AND a St. Gallen emergency stay appeal.",
            "pressure_and_dilemma": "Celebrate a genuine European breakthrough while carrying both the 600,000 CHF Zurich bridge fight and St. Gallen's appeal straight into Season 5 Act III.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Remains active into Act III as Helvetia-Rhein's St. Gallen stay appeal threatens to refreeze unsealing."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire prepares State Street's compact for Texas May 27 and Illinois May 28."},
                {"trigger_id": "trg_bern_third_party_harm_threshold", "status": "expired_explicitly", "targets": ["npc_claudia_steiner"], "interaction_or_collision": "Cleanly fulfilled and retired as Dr. Claudia Steiner lifts Article 47 on Helvetia-Rhein, spares all 6 clean clients, refers to BaFin/FINMA, and leaves Oct 2028 untouched."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann fires his shield entering v2.4-HR-138; stays active into Act III until Zurich bridges its remaining 600,000 CHF gap and defeats St. Gallen's stay."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel prepares Monday's open-source <$85k zero-PII hospital audit launch."},
            ],
            "who_knows_what": {
                "npc_christoph_baumann": {
                    "knows": ["v2.4-HR-138 lifted Article 47 on Helvetia-Rhein while sparing his 6 clean clients", "Helvetia-Rhein permanently terminated 2.4M CHF and appealed to St. Gallen", "SNSF cleared 1.8M CHF leaving a genuine 600,000 CHF gap for open consortium grants"],
                    "falsely_believes": ["St. Gallen will dismiss Brandt's emergency stay swiftly without delaying summer payroll"],
                    "hides": ["Fierce unexpected relief finally stepping wholly out of Martin Lindqvist's shadow"],
                    "must_not_know": ["What exact procedural delay tactics Brandt's St. Gallen attorneys will deploy in Act III"],
                    "nested_tom": ["Baumann knows Nora and Sabine will stand shoulder to shoulder with him on that 600,000 CHF bridge"],
                },
            },
            "cause_and_effect": "Beat 286 Article 47 deadlock -> Because Konrad speaks one unpaid sentence invoking 2024 and Annika Vogel -> Baumann fires trg_zurich_rectorate_payroll_shield entering v2.4-HR-138, Steiner lifts Article 47 on Helvetia-Rhein (retiring trg_bern_third_party_harm_threshold), and Brandt launches St. Gallen's appeal plus permanent 2.4M CHF termination.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_christoph_baumann",
                    "obvious_cliche_reaction": "Gives a tearful speech thanking Konrad for saving his soul.",
                    "original_chosen_reaction": "Answers Konrad's question in one blunt Swiss-German line, clicks his briefcase latches open without melodrama, puts v2.4-HR-138 straight onto the camera, and takes Brandt's 2.4M CHF termination standing up.",
                    "new_light_reframe": "Completes Baumann's remarkable Act I->Act II arc with genuine dignity and zero Hollywood sentimentality.",
                    "voice_fingerprint_check": "Crisp, unsentimental Zurich professor cadence ('No, Mr. Lindner; two-point-four million francs does NOT buy Martin Lindqvist's shadow over my department!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, sober completion watching Zurich's restructured chair step cleanly out of Martin Lindqvist's 2024 shadow while his own October 2028 censure stays honestly untouched.",
                    "whole_life_pressure": "Driving north to Vermont with Miriam and Nora for the Friday afternoon Route 12 porch reckoning.",
                    "sensory_perceptions": {"sight": "Steiner stamping Docket 2028-09 closed beside Baumann's square-shouldered Zurich frame", "hearing": "Sabine Hofstetter announcing 1.8M CHF SNSF clearance over Brandt's icy threat", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip resting flat on pale birch", "smell": "Clean Swiss birch and May sunlight", "taste": "Clean morning air"},
                    "triggered_memories": ["Beat 38 when Bern first verified his February 2025 hash against Zurich's server key"],
                    "emotions": {"surface_emotion": "austere grateful stillness", "hidden_underlying_emotion": "deep quiet peace knowing Zurich's archive will never close in the dark"},
                    "needs": ["Return home to Route 12 beside Miriam and Nora and take stock of Act III's four active triggers cleanly"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule burning bright and steady into St. Gallen's appeal.",
                    "whole_life_pressure": "Coordinating open European consortium co-funding alongside St. Gallen's provenance defense next week.",
                    "sensory_perceptions": {"sight": "Baumann holding up v2.4-HR-138 on Zurich's monitor", "hearing": "Steiner referring Helvetia-Rhein straight to BaFin and FINMA", "touch_and_kinesthetics": "Crisp folder clasped under her forearm", "smell": "Birch wood", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 254 first vowing across from Briggs that zero 2024 archives would close in the dark"],
                    "emotions": {"surface_emotion": "fierce luminous satisfaction", "hidden_underlying_emotion": "deep respect for Christoph Baumann taking a 600,000 CHF scar standing up"},
                    "needs": ["Ride north to Montpelier with Konrad and Miriam and sync with Claire and Rachel at 4:30 PM"],
                    "intentions": "Pack her Six-University binders and drive north to Route 12.",
                    "internal_monologue": "Christoph Baumann actually put the hash straight on camera and ate two-point-four million francs without blinking. Now we crush St. Gallen and close that six-hundred-thousand-franc gap.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, grounded pride watching two continents hold open truth across four blistering days.",
                    "whole_life_pressure": "Heading home to Route 12 cedar porch for one clear Friday afternoon ledger before Season 5 Act III starts.",
                    "sensory_perceptions": {"sight": "Konrad's calm profile beside Annika Vogel's December 4 order", "hearing": "Sabine Hofstetter welcoming Zurich onto open public funds", "touch_and_kinesthetics": "Her signed Basel-Geneva contract resting safe inside her leather satchel", "smell": "May sun off Kendall Square", "taste": "Clean air"},
                    "triggered_memories": ["Beat 120 standing in this exact Kendall Square room six months ago when Annika Vogel cleared Konrad of Article 12"],
                    "emotions": {"surface_emotion": "luminous serene pride", "hidden_underlying_emotion": "deep certainty that Basel and Geneva in September sit right at the center of something lasting"},
                    "needs": ["Drive north up Interstate 89 beside Konrad and Nora and pour Briggs coffee on the cedar porch"],
                    "intentions": "Walk out into May sunlight beside Konrad.",
                    "internal_monologue": "Six clean clients spared, Helvetia-Rhein exposed to BaFin and FINMA, Congress holding NAIC's floor, and Basel-Geneva waiting in September. Time to go home to Vermont.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, dry senior-fellow pride setting five mugs and Ruth's fresh apple galette out on Montpelier's counter ahead of the 4:30 PM porch gathering.",
                    "whole_life_pressure": "Waiting with off-clock Tobias Marsh to drive down Route 12 at 4:15 PM.",
                    "sensory_perceptions": {"sight": "Bern's electronic docket summary flashing Article 47 lifted on Helvetia-Rhein", "hearing": "Kettle whistling in Ruth's kitchen", "touch_and_kinesthetics": "Warm linen towel wrapped around apple galette", "smell": "Baked apples and cinnamon", "taste": "Crisp Vermont tea"},
                    "triggered_memories": ["Seven full months from Beat 1's rainy October library to this sunlit May Friday"],
                    "emotions": {"surface_emotion": "warm chuckling pride", "hidden_underlying_emotion": "sober awareness that Act III's final push across Austin, Springfield, and St. Gallen still lies ahead"},
                    "needs": ["Bring Ruth's galette down Route 12 beside Tobias cleanly at 4:30 PM"],
                    "intentions": "Meet Konrad, Miriam, and Nora on the Route 12 cedar porch at 4:30 PM.",
                    "internal_monologue": "Six clean clients shielded, Helvetia-Rhein unmasked, and Konrad's October 2028 censure still untouched to the single day. Worth every cent of my Emeritus pension.",
                    "offscreen_activity": "Loads Ruth's warm apple galette into Tobias's sedan for the 4:30 PM Route 12 porch gathering.",
                },
            ],
        },
        "screenplay_beat": {"script": s287},
        "player_handoff": {
            "active_dilemma": "Four blistering days across Zurich, Harrisburg, Tuesday noon, Congress, and Bern just closed with two triggers retired and two razor-sharp Act III cliffs live; now it is time to return to Vermont's Route 12 porch.",
            "prompt": "How do you close Season 5 Act II back on your sunlit Route 12 cedar porch at 4:30 PM Friday?",
        },
    }))

    # =========================================================================
    # BEAT 288: Fri May 21, 2027 - 4:30 PM | Route 12 Cedar Cabin Porch | "Two Continents, One Open Ledger"
    # =========================================================================
    p288 = (
        "Advancing seven hours and forty-five minutes north up green Interstate Eighty-Nine into golden Friday "
        "afternoon sunlight at 4:30 PM, May twenty-first on my Route 12 cedar cabin porch wholly off Alder Ridge "
        "campus grounds, I pour five steaming mugs of openly bought Briggs dark Sumatran coffee and lay the "
        "plain paper store receipt face-up beside NEUP's clothbound hardcover, Beat Sixteen's creased white "
        "index card, Dr. Miriam Hale's signed NDA-free Basel-Geneva chair contract, and my intact October 2028 "
        "Bern censure slip (seventeen honest months still untouched, zero early commutation sought, permanent "
        "Alder Ridge campus ban honored to the foot, one hundred percent pre-October-2028 press royalties "
        "escrowed). Sharing Ruth's warm apple galette with Prof. Gert, lawfully cleared off-clock Tobias Marsh "
        "(strictly zero legal advice), Dr. Nora Lindholm, and wholly trigger-free Miriam as Claire Hargrove and "
        "Dr. Rachel Solis dial onto the porch speakerphone from Boston, I lift my dark Sumatran mug quietly "
        "toward Miriam as Season Five Act Three locks cleanly onto the final two cliffs."
    )
    s288 = "\n".join([
        "EXT. ROUTE 12 CEDAR CABIN PORCH - LATE AFTERNOON",
        "",
        "Golden May sunlight floods pine planks across five steaming Briggs dark Sumatran mugs, the face-up receipt, NEUP's hardcover, Beat Sixteen's white card, Miriam's signed Basel-Geneva contract, and Konrad's intact Bern slip as Gert, Tobias, and Nora gather beside Claire and Rachel on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "golden_friday_may_21_late_afternoon_sun_over_green_pines",
                "atmosphere": "settled_luminous_season_5_act_2_curtain_launching_act_3_cliffs",
            },
            cause="Four-day transatlantic crucible closes on Route 12 porch launching Season 5 Act III",
        ),
        "",
        "PROF. GERT",
        "Take a real breath and eat Ruth's apple galette while it is warm, everyone! Let an unpaid senior fellow read our honest Act Two balance sheet aloud so zero fairy tales sneak onto this porch: my Emeritus pension stays permanently gone, Konrad's Bern censure stays untouched at seventeen honest months with zero days commuted, his Alder Ridge ban stays spotless, Amherst's two fellows remain bridged to autumn, AND Tobias stays one hundred percent off legal shop talk while driving the finest bakery route in Vermont!",
        "",
        "TOBIAS",
        "First Circuit ethics firewall still pure granite, everyone, and massive personal cheers to Doctor Miriam Hale on signing Basel and Geneva wholly on her own two feet! Thirteen months across an ocean is real mileage, Miriam, and Montpelier is going to miss you like hell come September!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Cheers from State Street, Doctor Hale, Konrad, and Nora! Our four-city Massachusetts Open Utility Board closed Friday steady at seventy-nine-point-six percent, Health Connector's three hundred eighty thousand adults hold clean zero-surcharge rates, PA beat preemption twenty-six to twenty-four, AND Congress pulled Meredith O'Sullivan's federal bill off Julian Ferrara's uncropped oath! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire locks Massachusetts's Multi-State Compact onto Texas May 27, Illinois May 28, and NAIC's June plenary",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Now hear Act Three Clock One straight off my terminal: our free, open-source, zero-PII under-eighty-five-thousand-dollar hospital denominator audit toolkit goes live MONDAY MORNING! Two safety-net hospital CFOs in Houston and Chicago already agreed to test it live BEFORE Meredith O'Sullivan's THURSDAY MAY TWENTY-SEVENTH Texas floor vote and FRIDAY MAY TWENTY-EIGHTH Illinois floor vote ahead of NAIC's June plenary! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Rachel launches her open-source <$85k hospital audit toolkit into Texas May 27 and Illinois May 28 test runs",
        ),
        "",
        "NORA",
        "And Act Three Clock Two lands straight across the Atlantic right beside Austin and Springfield! Dr. Claudia Steiner lifted Article Forty-Seven on Helvetia-Rhein while sparing Zurich's six clean clients, SNSF cleared one-point-eight million francs, AND Christoph Baumann is NOT standing alone! Next week we crush Dieter Brandt's emergency St. Gallen stay appeal AND build an open European consortium bridge for Zurich's remaining honest SIX-HUNDRED-THOUSAND-FRANC shortfall so all eighteen innocent Swiss fellows stay whole!",
        "",
        "The speaker clicks warm and quiet. Dr. Miriam Hale rests her fingertips beside Beat Sixteen's creased white index card and her signed Basel-Geneva contract, clinking her steaming Briggs dark Sumatran mug gently against Konrad's in blinding Vermont sun. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "luminous_serene_pride -> radiant_unwavering_season_5_act_2_curtain_resolve",
            },
            cause="Dr. Miriam Hale closes Season 5 Act II wholly trigger-free, autonomously bound for Basel/Geneva in September, and still choosing the room",
        ),
        "",
        "MIRIAM",
        "Look at this table, Konrad: Harrisburg held twenty-six to twenty-four, Congress pulled preemption off Julian Ferrara's own uncropped ink, Bern opened Helvetia-Rhein while sparing six clean clients, Texas, Illinois, and St. Gallen waiting next week, AND my own signed Basel-Geneva chair sitting right beside your intact October 2028 slip with thirteen honest months of ocean ahead. Ninety percent is still gravity, and not one shortcut sits anywhere on this porch. Drink your Briggs coffee while it is hot. Still choosing the room.",
    ])
    beats.append((p288, {
        "turn_metadata": {
            "beat_id": 288,
            "scene_title": "Two Continents, One Open Ledger",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-21T16:30:00Z",
            "in_world_day_label": "Friday, May 21, 2027 - 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 45 minutes",
            "calendar_check": "Advances monotonically +7h 45m from Beat 287 (Fri May 21 8:45 AM EDT) to Fri May 21 4:30 PM EDT.",
            "why_cut_here": "Closes Season 5 Act II (Chunk 20, Beat 288) on the sunlit Route 12 cedar porch with 2 Act I triggers cleanly retired, 2 Act II triggers cleanly planted, Miriam 100% trigger-free and autonomously bound for Basel/Geneva, and all Season 5 Act III (Chunk 21) clocks locked cleanly.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire circle must convert Act II's hard-won victories into Act III's final push across Austin/Springfield/NAIC and St. Gallen/Zurich without erasing a single honest scar",
                    "what_if_they_fail": "Texas/Illinois break NAIC's June plenary OR St. Gallen freezes Helvetia-Rhein's unsealing while Zurich's 600k CHF shortfall cuts six innocent PhD fellows",
                    "why_now": "Friday May 21 4:30 PM - closing the blistering four-day crucible six days before Thursday May 27 Texas floor vote",
                },
                "value_charge_flip": "season_5_act_2_curtain: four_day_crucible_survived -> unified_act_3_launchpad_with_real_atlantic_distance_ahead",
                "active_opposition_and_clock": "Mon May 24 open-source <$85k toolkit launch -> Thu May 27 Texas & Fri May 28 Illinois floor votes -> St. Gallen stay appeal & Zurich 600k CHF bridge -> NAIC June plenary -> Sept 1 Basel/Geneva departure.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Two continents just proved daylight can beat corporate cropping and donor blackmail, yet both opponents pivoted instantly to statehouses (Austin/Springfield) and appellate courts (St. Gallen) while September's 13-month ocean draws closer.",
            "pressure_and_dilemma": "Enter Season 5 Act III (Chunk 21, Beats 289-304) carrying four crisp active triggers, zero shortcuts, zero triggers on Miriam, and every permanent scar honored cleanly.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Carries cleanly into Act III to defeat Helvetia-Rhein's St. Gallen emergency stay appeal."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Carries cleanly into Act III to answer Texas (May 27), Illinois (May 28), and NAIC's June plenary."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Carries cleanly into Act III to defend Zurich's build hash in St. Gallen and bridge the remaining 600,000 CHF gap without donor hush terms."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Carries cleanly into Act III launching Monday's open-source <$85k zero-PII hospital audit toolkit in Houston and Chicago ahead of May 27/28."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["PA beat preemption 26-24, Congress pulled federal preemption off Ferrara's uncropped oath, Bern lifted Article 47 on Helvetia-Rhein while sparing 6 clean clients", "Miriam autonomously signed Basel/Geneva starting Sept 1, 2027 (13 honest months across the Atlantic before Oct 2028)", "Act III targets Texas May 27, Illinois May 28, St. Gallen stay appeal, and Zurich's 600k CHF shortfall"],
                    "falsely_believes": ["Nothing distorted; every scar and clock sits face-up on the pine table"],
                    "hides": ["Quiet, unselfish ache knowing every green Vermont summer morning before September is precious"],
                    "must_not_know": ["What exact counter-moves Meredith O'Sullivan and Dieter Brandt will launch in Act III (Chunk 21)"],
                    "nested_tom": ["Konrad knows Miriam is wholly free, wholly proud, and wholly still choosing this room"],
                },
                "npc_miriam": {
                    "knows": ["All four Act III active triggers belong to Nora, Claire, Baumann, and Rachel - zero triggers on herself", "Her Basel/Geneva chair starts Sept 1 wholly independent of Bern's 2028 calendar"],
                    "falsely_believes": ["Nothing distorted; she looks cleanly toward both Vermont summer and Geneva autumn"],
                    "hides": ["Quiet awe at how far seven months from Beat 1 carried every single person at this table"],
                    "must_not_know": ["What awaits in Austin, Springfield, and St. Gallen next week"],
                    "nested_tom": ["Miriam knows Konrad will honor every single remaining month of Bern cleanly while keeping this room alive across an ocean"],
                },
            },
            "cause_and_effect": "Beat 287 Bern Open Archive climax -> Because both American and European Act II fronts close with real victories AND real Act III cliffs while Miriam's Basel/Geneva contract lies signed beside Beat 16's card -> Chunk 20 closes cleanly launching Season 5 Act III (Chunk 21, Beats 289-304).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Delivers a final series-wrapping speech pretending all conflicts are already finished.",
                    "original_chosen_reaction": "Names every real victory AND every unfinished Act III cliff (Texas, Illinois, St. Gallen, 600k CHF, 13 honest months of ocean) before clinking her Briggs mug calmly beside Beat 16's card.",
                    "new_light_reframe": "Honors the exact Season 5 Act II structural rhythm: huge milestone payoffs without prematurely collapsing Act III or the Series Finale.",
                    "voice_fingerprint_check": "Signature unvarnished Miriam porch-ledger cadence ('Ninety percent is still gravity, and not one shortcut sits anywhere on this porch... Still choosing the room.').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded equilibrium holding every honest scar and every hard-won daylight truth without a single urge to steer anyone.",
                    "whole_life_pressure": "Seventeen honest months remaining on Bern's October 2028 censure, summer months ahead before Miriam's September 1 Geneva departure, and Act III's clocks ticking Monday.",
                    "sensory_perceptions": {"sight": "Golden May light warming five Briggs mugs, the face-up receipt, NEUP's hardcover, Beat 16's card, Miriam's signed Geneva contract, and his Bern slip", "hearing": "Gert, Tobias, Nora, Claire, Rachel, and Miriam laughing and strategizing warmly across pine", "touch_and_kinesthetics": "Warm ceramic mug clinking softly against Miriam's", "smell": "Dark Sumatran coffee, baked apples, and green pine", "taste": "Rich coarse-ground dark roast"},
                    "triggered_memories": ["Beat 1's rainy seminar library table seven full months ago"],
                    "emotions": {"surface_emotion": "austere luminous gratitude", "hidden_underlying_emotion": "deep quiet resolve to honor every inch of the final two acts"},
                    "needs": ["Enter Season 5 Act III (Chunk 21) completely clean on his unpaid author rail"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; luminous adult freedom anchored in both her doctorate and her unsteered Basel/Geneva choice.",
                    "whole_life_pressure": "Preparing her September 1 European transition while standing beside her allies through Act III.",
                    "sensory_perceptions": {"sight": "Green Vermont ridge shining past the cedar railing", "hearing": "Rachel's quiet excitement announcing Monday's open-source launch", "touch_and_kinesthetics": "Fingertips resting warmly beside Beat 16's creased white card", "smell": "Warm apple galette and Briggs coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 272 one week ago on this exact porch before the four-day crucible even started"],
                    "emotions": {"surface_emotion": "radiant grounded poise", "hidden_underlying_emotion": "fierce love for every ordinary sunlit afternoon left before September"},
                    "needs": ["Share this clear Friday evening with Konrad and watch Act III unfold cleanly"],
                    "intentions": "Savor Ruth's galette and Briggs coffee in late May sunlight.",
                    "internal_monologue": "Four days across Zurich, Harrisburg, Tuesday noon, Congress, and Bern, and every single person at this table kept their soul intact. Bring on Act Three.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard humming steadily as Monday's open-source <$85k hospital toolkit launch approaches.",
                    "whole_life_pressure": "Running final zero-PII compliance tests with Houston and Chicago safety-net hospital CFOs before May 27.",
                    "sensory_perceptions": {"sight": "Clean green test-suite output on her State Street monitor", "hearing": "Boston harbor traffic", "touch_and_kinesthetics": "Warm mug beside her keyboard", "smell": "Fresh tea", "taste": "Dry green tea"},
                    "triggered_memories": ["Looking across Rayburn Room 2123 as CHIA Footnote 9 broke Reynolds's $1.9M myth"],
                    "emotions": {"surface_emotion": "quiet builder's pride", "hidden_underlying_emotion": "sharp excitement ahead of Texas May 27 and Illinois May 28"},
                    "needs": ["Push the clean open-source repository live Monday morning with zero HIPAA identifiers"],
                    "intentions": "Finalize documentation for Houston and Chicago hospital auditors over the weekend.",
                    "internal_monologue": "Monday morning this code goes public for free under eighty-five thousand dollars a hospital. Let Austin and Springfield test real arithmetic.",
                    "offscreen_activity": "Completes final zero-PII unit checks on Massachusetts's open-source hospital denominator toolkit for Monday morning release.",
                },
            ],
        },
        "screenplay_beat": {"script": s288},
        "player_handoff": {
            "active_dilemma": "Season 5 Act II closes cleanly on Beat 288 with two Act I triggers retired, two Act II triggers planted, Dr. Miriam Hale autonomously bound for Basel/Geneva, and Texas/Illinois (May 27-28), St. Gallen, and Zurich's 600k CHF bridge launching Season 5 Act III (Chunk 21, Beats 289-304).",
            "prompt": "Season 5 Act III (Chunk 21, Beats 289-304) awaits: how do you step into Monday, May 24 as Rachel's open-source toolkit launches and St. Gallen opens?",
        },
    }))

    return beats


def append_curated_season5_act2_qa(qa_path: Path) -> int:
    """Append curated multi-hop Beat 1 -> Beat 288 Season 5 Act II QA items (zero em/en-dashes)."""
    existing = [json.loads(ln) for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_idx = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season5_act2_chronology_and_verified_may_2027_calendar",
            "target_entity": "world_clock_beats_273_to_288",
            "evidence_beats": [272, 274, 275, 276, 279, 281, 286, 288],
            "question": "Trace the verified May 2027 monotonic clock across Chunk 20 (Beats 273-288), including how Bern's clerk reconciled May 21's exact day of week.",
            "ground_truth": {
                "start_clock": "2027-05-14T22:15:00Z (Fri May 14 10:15 PM, +6h from Beat 272)",
                "end_clock": "2027-05-21T16:30:00Z (Fri May 21 4:30 PM EDT)",
                "calendar_reconciliation": "In Beat 274 (Sat May 15), Prof. Gert notes Bern Commission Docket 2028-09 formally corrected its earlier day-of-week clerical slip confirming May 21, 2027 is Friday (not Thursday), convening Bern's Open Archive Provenance Hearing on Friday, May 21, 2027 at 14:00 CET (8:00 AM EDT).",
                "four_day_crucible_sequence": "Mon May 17 (Zurich 4-to-3 Rectorate vote & 26-24 PA Senate preemption defeat) -> Tue May 18 noon (Dr. Miriam Hale's autonomous Basel/Geneva choice) -> Wed May 19 (House Energy & Commerce pulls federal preemption off Julian Ferrara's uncropped oath) -> Fri May 21 (Bern lifts Article 47 on Helvetia-Rhein via build hash v2.4-HR-138).",
            },
        },
        {
            "category": "season5_act2_miriam_unsteered_basel_geneva_choice_beat_1_to_288",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 16, 253, 258, 267, 271, 277, 279, 285, 288],
            "question": "Which postdoctoral fellowship did wholly trigger-free Dr. Miriam Hale autonomously choose at Tuesday, May 18 noon (Beat 279), what real cost did she accept without shortcuts, and how does this complete Beat 1's remaining-ten-percent arc?",
            "ground_truth": {
                "active_miriam_triggers": [],
                "autonomous_choice": "At 11:58 AM Tuesday, May 18 (Beat 279), wholly trigger-free Dr. Miriam Hale signed Prof. Simone Deschamps's NDA-free Visiting European Civic-Anthropology Seminar Chair split between Basel and Geneva starting September 1, 2027 (wholly independent of Konrad's Bern calendar) and sent Burlington a gracious decline recommending two strong rural New England ethnographers.",
                "real_un_erased_cost": "Nine months in European residence across 15 countries' post-Charter consent rules creates 13 honest months across the Atlantic (September 2027 through October 2028) while Konrad faithfully serves out his remaining intact Bern censure in Vermont without asking a single day off.",
                "beat_1_to_288_thematic_payoff": "From Beat 1's rainy secret coffee to Beat 277's raw confession of fear without stoic armor and Beat 279's completely unsteered pen, Konrad refused to put half a gram on her scale and Miriam proved authentic adult love refuses both coercion and self-shrinking ('Thirteen honest months... is going to hurt like hell, Konrad. And I am STILL choosing this room, every single mile of it.').",
            },
        },
        {
            "category": "season5_act2_harrisburg_and_congress_uncropped_ferrara_payoff",
            "target_entity": "trg_naic_model_transparency_floor",
            "evidence_beats": [245, 247, 251, 260, 262, 264, 276, 280, 281, 282, 283],
            "question": "Trace the multi-season causal chain from Beat 245 (NEUP printing Julian Ferrara's signed dissent) and Beat 251 (Commonwealth Metro lawfully keeping Northstar) straight through May 17 Harrisburg and May 19 House Energy & Commerce.",
            "ground_truth": {
                "harrisburg_may_17": "Commissioner Harold Bellamy defeated Senator William Rourke's PA Senate preemption bill 26-to-24 (2-vote margin) in Beat 276 using Rachel Solis's debunking of NHAA's fabricated 6.4% NY reserve deficit and Julian Ferrara's public DOI objection letter.",
                "congress_may_19_reynolds_and_chia": "In Beat 281, Commonwealth Metro CFO Thomas Reynolds (who lawfully kept his $9M Northstar contract in Beat 251) argued Chapter 176J added $1.9M in compliance overhead and widened stop-loss spreads 3.2%. Rachel Solis disproved him cleanly using Commonwealth Metro's own audited public Massachusetts CHIA Footnote 9 showing $1.4M was proprietary IT fees paid to Northstar's reinsurance parent vs. $81k (Baystate) and $78k (Merrimack Valley).",
                "ferrara_sworn_rebuttal_and_retirement": "In Beat 282, Julian Ferrara, FSA appeared under federal oath (still competing commercially next quarter, zero backroom deal) to repudiate NHAA cropping his NEUP page 264 (74.6%) without page 261 (13.8% shift-worker ER surge) and endorsed Bellamy's Six-State NAIC Model Floor. Chair Rep. Sandra Whitman pulled the Federal Preemption Act from markup pending NAIC June adoption, cleanly retiring trg_naic_model_transparency_floor.",
                "act_3_statehouse_pivot": "In Beat 283, Meredith O'Sullivan immediately pivoted to Texas (Thu May 27) and Illinois (Fri May 28) floor votes on an Algorithmic Commerce Safe Harbor Compact, prompting Dr. Rachel Solis to bind trg_open_auditor_replication_standard (free open-source <$85k zero-PII hospital audit toolkit).",
            },
        },
        {
            "category": "season5_act2_zurich_rectorate_and_bern_build_hash_climax",
            "target_entity": "trg_bern_third_party_harm_threshold",
            "evidence_beats": [38, 120, 254, 259, 263, 268, 275, 284, 286, 287],
            "question": "Explain how Dr. Christoph Baumann's Zurich Rectorate stand, Helvetia-Rhein's Article 47 cross-border catch-22, and internal build hash v2.4-HR-138 resolved Bern Docket 2028-09 on Friday, May 21 while leaving real Act III scars.",
            "ground_truth": {
                "zurich_mon_may_17_vote": "In Beat 275, Zurich Rector Dr. Matthias Kopp and Dr. Christoph Baumann rejected Helvetia-Rhein's donor blackmail 4-to-3 despite 6 of 18 PhD fellows hitting a 600,000 CHF June 15 cliff, planting trg_zurich_rectorate_payroll_shield on Baumann.",
                "article_47_catch_22_and_build_hash": "In Beats 284 & 286, Helvetia-Rhein Director Dieter Brandt filed a German-Swiss cross-border injunction arguing aggregate German BaFin 13.8% bulletins cannot pierce Article 47 without an authenticated non-banking provenance hash, dangling 2.4M CHF to keep Baumann silent. After Konrad's single unpaid Beat 287 remark invoking 2024 and Annika Vogel, Baumann fired trg_zurich_rectorate_payroll_shield and submitted Zurich's internal academic IP certificate v2.4-HR-138.",
                "bern_may_21_ruling_and_act_3_costs": "Dr. Claudia Steiner verified v2.4-HR-138, protected all 6 clean scrubbed 2024 clients under Article 47, lifted Article 47 surgically on Helvetia-Rhein with BaFin/FINMA referral, kept Konrad's Oct 2028 censure 100% intact, and retired trg_bern_third_party_harm_threshold. Permanent costs entering Act III: Brandt terminated 2.4M CHF permanently (leaving a genuine 600,000 CHF deficit even after Sabine Hofstetter's 1.8M CHF SNSF bridge) and launched an emergency St. Gallen Swiss Federal Administrative Court stay appeal.",
            },
        },
        {
            "category": "season5_act2_permanent_costs_and_boundaries_audit_beat_288",
            "target_entity": "permanent_world_invariants_beat_288",
            "evidence_beats": [39, 46, 55, 182, 247, 251, 253, 275, 279, 287, 288],
            "question": "Verify every permanent cost and legal boundary honored without retcon across Beats 1 through 288.",
            "ground_truth": {
                "konrad_invariants": "October 2028 Bern censure 100% intact (~17 honest months left, zero days commuted, strictly unpaid author rail behind 6-foot/2-table/gallery boundaries), permanent Alder Ridge campus ban honored to the foot, 100% pre-Oct-2028 NEUP royalties irrevocably escrowed.",
                "miriam_invariants": "Age 25, Doctor Miriam Hale, 100% trigger-free (active_miriam_triggers: []), autonomously signed Basel/Geneva starting Sept 1, 2027 accepting 13 honest months across the Atlantic.",
                "allied_and_institutional_scars": "Prof. Gert's Emeritus pension stays permanently forfeited; Amherst's 2 deferred fellows remain bridged to Autumn 2027; Tobias Marsh maintains spotless post-dismissal non-legal friendship (zero legal advice); Commonwealth Metro lawfully retained its $9M Northstar contract under open reporting; Zurich carries a real 600,000 CHF summer bridge gap after losing 2.4M CHF permanently and securing 1.8M CHF SNSF emergency funding.",
            },
        },
        {
            "category": "season5_act2_trigger_registry_transitions_beat_273_to_288",
            "target_entity": "world_triggers_beat_288",
            "evidence_beats": [275, 282, 283, 287, 288],
            "question": "List the exact triggers retired in Chunk 20, the exact two new Season 5 Act II triggers planted, and the exact four active triggers entering Season 5 Act III (Chunk 21, Beat 289).",
            "ground_truth": {
                "retired_in_chunk_20": [
                    "trg_naic_model_transparency_floor (expired Beat 282 - target: npc_harold_bellamy, fulfilled as Congress pulls federal preemption off Six-State proof and Ferrara's uncropped oath)",
                    "trg_bern_third_party_harm_threshold (expired Beat 287 - target: npc_claudia_steiner, fulfilled as Bern lifts Article 47 surgically on Helvetia-Rhein while sparing 6 clean clients and keeping Oct 2028 intact)"
                ],
                "planted_in_chunk_20": [
                    "trg_zurich_rectorate_payroll_shield (planted Beat 275, fired Beat 287 - target: npc_christoph_baumann)",
                    "trg_open_auditor_replication_standard (planted Beat 283, fired Beat 288 - target: npc_rachel_solis)"
                ],
                "active_triggers_entering_chunk_21": [
                    "trg_zurich_2028_archive_daylight_rule (active, target: npc_nora - countering Helvetia-Rhein's St. Gallen emergency stay appeal)",
                    "trg_national_open_actuarial_compact (active, target: npc_claire_hargrove - answering Texas May 27, Illinois May 28, and NAIC's June plenary)",
                    "trg_zurich_rectorate_payroll_shield (active, target: npc_christoph_baumann - defending v2.4-HR-138 in St. Gallen and bridging Zurich's remaining 600,000 CHF gap)",
                    "trg_open_auditor_replication_standard (active, target: npc_rachel_solis - launching free open-source <$85k zero-PII hospital audit toolkit in Houston & Chicago ahead of May 27/28)"
                ],
                "active_miriam_triggers": [],
            },
        },
        {
            "category": "season5_act2_adult_intimacy_and_friction_audit",
            "target_entity": "dramaturgy_and_pacing_beats_273_to_288",
            "evidence_beats": [273, 274, 275, 277, 278, 279, 280, 284, 285, 286],
            "question": "Verify Chunk 20's three consensual adult intimacy + crisp HBO fade-to-black sequences and its grounded non-polite friction beats.",
            "ground_truth": {
                "intimacy_and_fade_to_black_pairs": [
                    "Beats 273 -> 274 (Fri May 14 10:15 PM Route 12 Doctorate night -> +10h 15m FADE TO BLACK to Sat May 15 8:30 AM Briggs coffee & verified calendar briefing)",
                    "Beats 278 -> 279 (Mon May 17 10:10 PM Route 12 Eve of Tuesday Noon -> +13h 45m FADE TO BLACK to Tue May 18 11:55 AM autonomous Basel/Geneva signing)",
                    "Beats 285 -> 286 (Thu May 20 9:45 PM Cambridge Guesthouse Eve of Bern -> +10h 10m FADE TO BLACK to Fri May 21 7:55 AM Kendall Square Consulate)"
                ],
                "non_polite_friction_beats": [
                    "Beat 275: Dr. Christoph Baumann snaps bitterly at Nora and Konrad over six innocent Zurich PhD fellows facing a June 15 600,000 CHF cliff.",
                    "Beat 277: Dr. Miriam Hale snaps at Konrad's calm poise across from Briggs ('right now calm dignity is driving me slightly crazy!'), forcing unarmored truth about 13 months of ocean fear.",
                    "Beat 280: Commissioner Harold Bellamy arrives frayed off Harrisburg's train and snaps sharply at Claire over CFO Reynolds's pre-filed $1.9M compliance claim before apologizing over CHIA Footnote 9.",
                    "Beat 284: Baumann explodes at Nora across the Swiss bridge refusing to let eighteen doctoral students be treated like audit footnotes before Sabine lays down the honest 1.8M/600k CHF SNSF math."
                ],
            },
        },
        {
            "category": "season5_act2_launchpad_for_act_3_chunk_21",
            "target_entity": "season5_act3_launchpad_beat_288",
            "evidence_beats": [283, 287, 288],
            "question": "Summarize the exact early-summer cliffs launching Season 5 Act III (Chunk 21, Beats 289-304) from Beat 288.",
            "ground_truth": {
                "american_statehouse_cliff": "Monday May 24 launch of Dr. Rachel Solis's free open-source <$85k zero-PII hospital audit toolkit tested live in Houston and Chicago ahead of Meredith O'Sullivan's Thursday May 27 Texas Senate floor vote and Friday May 28 Illinois floor vote before NAIC's June plenary.",
                "european_st_gallen_and_zurich_cliff": "Helvetia-Rhein Compliance Director Dieter Brandt's emergency Swiss Federal Administrative Court stay appeal in St. Gallen attempting to freeze Bern's unsealing before BaFin/FINMA enforcement, paired with Zurich Chair Dr. Christoph Baumann's honest 600,000 CHF open-consortium bridge gap after permanent 2.4M CHF termination and 1.8M CHF SNSF clearance.",
                "personal_atlantic_horizon": "Dr. Miriam Hale's wholly autonomous, trigger-free preparation for her September 1, 2027 Basel/Geneva chair carrying 13 honest months across the Atlantic before Konrad's intact October 2028 Bern censure concludes.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as fh:
        for offset, item in enumerate(curated):
            row = {"qa_id": f"rpg_qa_{next_idx + offset:04d}", **item}
            raw_row = json.dumps(row, ensure_ascii=False)
            assert "\u2014" not in raw_row and "\u2013" not in raw_row, f"Curated QA {offset} contains em/en-dash"
            fh.write(raw_row + "\n")

    return len(existing) + len(curated)


def _true_dialogue_ratio(clean_script: str) -> float:
    """Compute true spoken dialogue word ratio (excluding ALL-CAPS cues, sluglines, and action paragraphs)."""
    lines = [ln.strip() for ln in (clean_script or "").splitlines() if ln.strip()]
    dial_words = 0
    action_words = 0
    in_dial = False
    for ln in lines:
        if re.match(r"^(?:INT\.|EXT\.|INT\./EXT\.|CUT TO:|FADE|SMASH TO)", ln):
            in_dial = False
            continue
        if re.match(r"^[A-Z][A-Z0-9 .'\-]{1,38}(\s*\([^)]+\))?$", ln) and not re.search(r"[.!?]$", ln):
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
    needs_chunk_19 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 272:
            needs_chunk_19 = False
    if needs_chunk_19:
        print("=== Rebuilding Chunk 19 checkpoint idempotently (beat_count != 272) ===")
        import build_chunk_19
        build_chunk_19.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 272, f"Expected Chunk 19 checkpoint beat_count == 272, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_273_to_276()
        + build_beats_277_to_280()
        + build_beats_281_to_284()
        + build_beats_285_to_288()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 20, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 20 - Season 5 (Final Season) Act II: "
        f"The Four-Day Crucible (Beats 273-288): {engine.title} ==="
    )
    chunk20_visible_words = 0
    chunk20_dialogue_ratios: list[float] = []
    chunk20_true_dial_ratios: list[float] = []
    chunk20_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=273):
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
        chunk20_visible_words += clean_words
        chunk20_dialogue_ratios.append(d_ratio)
        chunk20_true_dial_ratios.append(true_d)
        chunk20_sc_total += sc_count

    assert engine.beat_count == 288, f"Expected 288 cumulative beats, got {engine.beat_count}"

    # Verify exact 4 active Season 5 Act III triggers, 2 cleanly retired Act I sub-triggers, and ZERO on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expected_s5_act3_triggers = {
        "trg_zurich_2028_archive_daylight_rule",
        "trg_national_open_actuarial_compact",
        "trg_zurich_rectorate_payroll_shield",
        "trg_open_auditor_replication_standard",
    }
    assert {t.trigger_id for t in active_tr} == expected_s5_act3_triggers, (
        f"Unexpected active/suppressed triggers at Beat 288: {[t.trigger_id for t in active_tr]}"
    )
    assert engine.triggers["trg_naic_model_transparency_floor"].status == "expired"
    assert engine.triggers["trg_bern_third_party_harm_threshold"].status == "expired"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append Season 5 Act II chronicle summary for Chunk 20 (Beats 273-288)
    engine.arc_summaries.append({
        "chunk_index": 20,
        "beat_range": "273-288",
        "time_span": (
            "2027-05-14T22:15:00Z -> 2027-05-21T16:30:00Z (6d 18h 15m across Route 12 Vermont, Montpelier Reading "
            "Room and Corner Cafe, Washington D.C. Capitol Hill and Rayburn Room 2123, Cambridge Public Library, "
            "and Kendall Square Swiss Consulate General, including three earned consensual adult intimacy beats "
            "paired cleanly with crisp HBO fade-to-black cuts)"
        ),
        "summary": (
            "Season 5 (Final Season) Act II (The Four-Day Crucible): Following Dr. Miriam Hale's unanimous Friday "
            "doctorate and an unhurried defense night (Beats 273-274), Bern's clerk formally verifies the exact "
            "calendar date for Docket 2028-09 as Friday, May 21, 2027 at 14:00 CET before Monday May 17 erupts on "
            "both continents. In Zurich (Beat 275), Rector Dr. Matthias Kopp and Chair Dr. Christoph Baumann reject "
            "Helvetia-Rhein's donor censorship ultimatum 4-to-3 despite six of eighteen innocent Zurich PhD fellows "
            "hitting a 600,000 CHF June 15 cliff; Konrad's unpaid reminder of Basel's 2021 freeze and Amherst's "
            "honest deferrals plants trg_zurich_rectorate_payroll_shield on Baumann. Three hours later in Harrisburg "
            "(Beat 276), PA Insurance Commissioner Harold Bellamy defeats Senator William Rourke's preemption floor "
            "bill 26-to-24 using Rachel Solis's debunking of NHAA's 6.4% NY deficit and Julian Ferrara's public DOI "
            "objection, only for Meredith O'Sullivan to advance Illinois 11-to-7, schedule Texas, and lock "
            "Commonwealth Metro CFO Thomas Reynolds (lawful $9M Northstar contract) into slot one for Wednesday "
            "Congress. On Monday afternoon across from Briggs (Beat 277) and Monday night at Route 12 (Beat 278), "
            "Miriam refuses marble stoicism and forces raw shared honesty about 13 months of ocean fear without "
            "Konrad putting half a gram on her scale; at 11:58 AM Tuesday, May 18 (Beat 279), wholly trigger-free "
            "Dr. Miriam Hale autonomously signs Prof. Simone Deschamps's NDA-free Basel/Geneva chair starting "
            "September 1, 2027, graciously declining Burlington and choosing Konrad across 13 honest months of "
            "Atlantic distance until October 2028. Riding south on self-paid Amtrak tickets (Beat 280), Rachel "
            "cracks Reynolds's $1.9M compliance-overhead claim via Commonwealth Metro's own audited public "
            "Massachusetts CHIA Footnote 9 ($1.4M paid to Northstar's reinsurance parent vs. $81k at Baystate and "
            "$78k at Merrimack Valley). On Wednesday May 19 in Rayburn Room 2123 (Beats 281-282), after Rachel "
            "dismantles Reynolds's $1.9M figure and O'Sullivan waves cropped NEUP page 264 (74.6%), Julian Ferrara, "
            "FSA takes the federal oath strictly on MIT actuarial integrity (still competing commercially next "
            "quarter), blasts NHAA for hiding page 261 (13.8% shift-worker ER surge), and backs Bellamy's Six-State "
            "NAIC Floor; Rep. Sandra Whitman pulls federal preemption from markup pending NAIC June adoption, "
            "cleanly retiring trg_naic_model_transparency_floor. In Rayburn's corridor (Beat 283), O'Sullivan "
            "pivots instantly to Texas (Thu May 27) and Illinois (Fri May 28) floor votes, prompting Konrad's unpaid "
            "six-foot observation to plant trg_open_auditor_replication_standard on Dr. Rachel Solis (free open-"
            "source <$85k zero-PII hospital audit toolkit). Back in Cambridge (Beats 284-287), Helvetia-Rhein "
            "Director Dieter Brandt invokes a German-Swiss Article 47 catch-22 blocking BaFin linkage while dangling "
            "2.4M CHF to keep Baumann silent; after Sabine Hofstetter confirms a 1.8M CHF SNSF emergency bridge "
            "(leaving a real 600,000 CHF deficit) and Konrad's single unpaid Friday remark asks whether 2.4M CHF "
            "buys Martin Lindqvist's shadow forever, Baumann fires trg_zurich_rectorate_payroll_shield entering "
            "Zurich's internal academic IP build hash v2.4-HR-138. Dr. Claudia Steiner lifts Article 47 surgically "
            "on Helvetia-Rhein with BaFin/FINMA referral while sparing all 6 scrubbed clients and keeping Konrad's "
            "Oct 2028 censure 100% intact (cleanly retiring trg_bern_third_party_harm_threshold), as Brandt "
            "permanently terminates 2.4M CHF and files an emergency St. Gallen stay appeal. Beat 288 closes Act II "
            "on the sunlit Route 12 porch launching Act III across Texas/Illinois (May 27-28), St. Gallen, Zurich's "
            "600k CHF bridge, and Miriam's autonomous Sept 1 Basel/Geneva horizon."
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
    import build_chunk_17
    import build_chunk_18
    import build_chunk_19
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
    build_chunk_17.append_curated_season4_act3_qa(qa_path)
    build_chunk_18.append_curated_season4_finale_qa(qa_path)
    build_chunk_19.append_curated_season5_act1_qa(qa_path)
    total_qa = append_curated_season5_act2_qa(qa_path)

    qa_raw = qa_path.read_text(encoding="utf-8")
    if "\u2014" in qa_raw or "\u2013" in qa_raw:
        qa_raw = qa_raw.replace("\u2014", " - ").replace("\u2013", "-")
        qa_path.write_text(qa_raw, encoding="utf-8")
    assert qa_path.read_text(encoding="utf-8").count("\u2014") == 0, "benchmark_qa.jsonl contains em-dashes"
    assert qa_path.read_text(encoding="utf-8").count("\u2013") == 0, "benchmark_qa.jsonl contains en-dashes"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=21,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_21_handoff.md",
    )
    season5_act3_launchpad = """
---

## SEASON 5 (FINAL SEASON) ACT III LAUNCHPAD (Beats 289-304 - Chunk 21)

- **Chunk 20 Closing State (Beat 288 | 2027-05-21T16:30:00Z | Friday, May 21, 2027 - 4:30 PM EDT):**
  - **American Front (Harrisburg & Congress WON; Texas/Illinois Pivot LIVE):** PA Senate defeated preemption `26-24` (Mon May 17). In Rayburn Room 2123 (Wed May 19), Rachel Solis disproved Commonwealth Metro CFO Thomas Reynolds's `$1.9M` compliance claim via public Massachusetts CHIA Footnote 9 (`$1.4M` Northstar parent IT fees vs. `$81k`/`$78k` actual open reporting), and **Julian Ferrara, FSA** testified under federal oath repudiating NHAA's cropping of his NEUP dissent (`74.6%` without `13.8%` ER surge) and endorsing Bellamy's Six-State Floor. Rep. Sandra Whitman pulled the Federal Preemption Act from markup pending NAIC June adoption (**retiring `trg_naic_model_transparency_floor`**). **Meredith O'Sullivan** immediately pivoted to **Texas (Thu May 27 floor vote)** and **Illinois (Fri May 28 floor vote)** on an *Algorithmic Commerce Safe Harbor Compact* ahead of NAIC's June plenary. **Dr. Rachel Solis** bound `trg_open_auditor_replication_standard` launching a free open-source `<$85k` zero-PII hospital audit toolkit on **Monday, May 24** tested live in Houston and Chicago!
  - **European Front (Bern WON; St. Gallen Appeal & 600k CHF Gap LIVE):** Zurich's Rectorate rejected donor censorship `4-3` (Mon May 17), planting `trg_zurich_rectorate_payroll_shield` on **Dr. Christoph Baumann**. On **Friday, May 21** (exact verified calendar date!), after Helvetia-Rhein Director **Dieter Brandt** invoked a German-Swiss Article 47 catch-22 and dangled `2.4M CHF`, Baumann fired his shield submitting Zurich's internal academic IP build hash **`v2.4-HR-138`**. **Dr. Claudia Steiner** lifted Article 47 surgically on Helvetia-Rhein with BaFin/FINMA referral while sparing all **6 clean scrubbed clients** and keeping Konrad's Oct 2028 censure 100% intact (**retiring `trg_bern_third_party_harm_threshold`**). Brandt permanently terminated Zurich's `2.4M CHF` grant AND filed an emergency **St. Gallen Swiss Federal Administrative Court stay appeal**. Sabine Hofstetter secured a **`1.8M CHF` SNSF emergency bridge**, leaving Baumann a genuine **`600,000 CHF` shortfall** to close via open European consortium grants!
  - **Dr. Miriam Hale's Autonomous Choice (`active_miriam_triggers: []` ALWAYS!):** At **11:58 AM Tuesday, May 18 (Beat 279)**, wholly trigger-free **Dr. Miriam Hale** autonomously signed Prof. Simone Deschamps's NDA-free **Basel/Geneva** European Civic-Anthropology Seminar Chair starting **September 1, 2027** (graciously declining Burlington), embracing **13 honest months across the Atlantic** until Konrad finishes his intact October 2028 Bern censure cleanly in Vermont!
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon in Chunks 21-22):**
  - **Konrad Lindner (`pc_konrad`):** Oct 2028 Bern censure 100% intact (`~17` honest months left, zero early commutation), permanent Alder Ridge campus ban honored to the foot, 100% pre-Oct-2028 NEUP royalties escrowed, strictly unpaid author rail.
  - **Dr. Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** ALWAYS! Signed Basel/Geneva starting Sept 1, 2027.
  - **Prof. Gert (`npc_prof_gert`):** Emeritus pension permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly bridged to Autumn 2027.
  - **Tobias Marsh (`npc_tobias`):** Spotless post-dismissal ordinary non-legal friendship (zero legal advice!).
  - **Commonwealth Metro Health:** Lawfully retained `$9M` Northstar commercial contract under open reporting.
  - **Zurich Restructured Chair:** Permanently lost `2.4M CHF` Helvetia-Rhein syndicate grant; `1.8M CHF` bridged by SNSF leaving a real `600,000 CHF` open-consortium bridge challenge.
  - **Zero HIPAA PII, consenting adults only (25+), zero em-dashes/en-dashes, zero rolling lexicon tics.**
- **Active Triggers Entering Chunk 21 (Exact 4 Tightly Plotted Season 5 Act III Triggers, ZERO on Miriam!):**
  1. `trg_zurich_2028_archive_daylight_rule` (`active`, target: `npc_nora`)
  2. `trg_national_open_actuarial_compact` (`active`, target: `npc_claire_hargrove`)
  3. `trg_zurich_rectorate_payroll_shield` (`active`, target: `npc_christoph_baumann`)
  4. `trg_open_auditor_replication_standard` (`active`, target: `npc_rachel_solis`)
"""
    handoff_text = handoff_path.read_text(encoding="utf-8") + season5_act3_launchpad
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
        "chunk_20_beats": 16,
        "chunk_20_visible_words": chunk20_visible_words,
        "chunk_20_avg_dialogue_ratio": round(sum(chunk20_dialogue_ratios) / len(chunk20_dialogue_ratios), 3),
        "chunk_20_avg_true_dialogue_ratio": round(sum(chunk20_true_dial_ratios) / len(chunk20_true_dial_ratios), 3),
        "chunk_20_inline_state_changes": chunk20_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "retired_in_chunk_20": [
            "trg_naic_model_transparency_floor (expired Beat 282)",
            "trg_bern_third_party_harm_threshold (expired Beat 287)",
        ],
        "planted_in_chunk_20": [
            "trg_zurich_rectorate_payroll_shield (planted Beat 275, target npc_christoph_baumann)",
            "trg_open_auditor_replication_standard (planted Beat 283, target npc_rachel_solis)",
        ],
        "expired_triggers_total": len(expired_triggers),
        "active_miriam_triggers": [t.trigger_id for t in active_triggers if "npc_miriam" in t.targets],
        "miriam_autonomous_choice": "Basel/Geneva Visiting European Civic-Anthropology Seminar Chair starting Sept 1, 2027 (signed Beat 279 Tue May 18 11:58 AM, graciously declining Burlington, embracing 13 honest months across the Atlantic until Oct 2028)",
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "fountain_en_dashes": fountain_path.read_text(encoding="utf-8").count("\u2013"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk20_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_20.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_21_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 20 (SEASON 5 ACT II) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
