"""Build, validate, fold, and export Chunk 21 - Season 5 (Final Season) Act III:
Two States, One Court, Six Hundred Thousand Francs (Beats 289-304) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 20 checkpoint (beat_count == 288), rebuilding Chunk 20 first
if world_state.json is absent or not at beat 288.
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


def build_beats_289_to_292() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 289-292 (Fri May 21 night -> Tue May 25 afternoon, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 289: Fri May 21, 2027 - 10:15 PM | Route 12 Cabin | "Boxes in the Corner"
    # =========================================================================
    p289 = (
        "Advancing five hours and forty-five minutes into a warm, pine-scented Friday night at 10:15 PM, "
        "May twenty-first inside our Route 12 cedar cabin after Prof. Gert, off-clock Tobias, and Nora head "
        "back toward Montpelier, I latch the screen door against the valley breeze and leave two flattened "
        "cardboard shipping cartons marked BASEL - SEPT 1 resting cleanly beside the hall bench without "
        "pretending they are invisible. Setting Beat Sixteen's creased white index card beside NEUP's clothbound "
        "hardcover, Dr. Miriam Hale's signed Basel-Geneva contract, and my intact October 2028 Bern censure slip "
        "(seventeen honest months still untouched, one hundred percent pre-October-2028 royalties escrowed), "
        "I tell wholly trigger-free Miriam softly that seeing actual cardboard boxes against pine planks makes "
        "September real without taking one ounce away from tonight, and draw her unhurriedly into my arms under "
        "the amber bedside lamp."
    )
    s289 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Cool May air drifts past open casements. Two flattened cartons marked BASEL - SEPT 1 lean by the bench beside Beat Sixteen's card and Konrad's intact Bern slip as Miriam steps into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_may_21_amber_lamp_beside_open_spring_casements",
                "atmosphere": "grounded_unarmored_intimacy_facing_concrete_september_cartons",
            },
            cause="Konrad and Miriam settle alone after Act II's four-day crucible with Basel shipping cartons plainly in view",
        ),
        "",
        "MIRIAM",
        "You noticed the two flat cartons I brought up from the hardware store before dinner and did not make one polite joke to soften them. Thank you for that, Konrad. Seven months ago we started across two secret cups of dark Sumatran wondering whether smart adults ever escape social gravity. Tonight Harrisburg held by two votes, Julian Ferrara buried cropped math under federal oath, Christoph Baumann put build hash v2.4-HR-one-three-eight straight onto Bern's screen, and those two cardboard boxes still sit right there by the pine wall reminding both of us that September first is fourteen weeks away.",
        "I am NOT hiding those boxes in the shed to pretend thirteen months of ocean do not exist, and I am NOT letting Monday's Texas toolkit or St. Gallen's court docket steal one minute of tonight either. Come closer into the warm lamp, Konrad, and stop standing half an inch back like you are inspecting a fragile exhibit.",
        "",
        "She slides both warm palms smoothly up his linen collar, guiding his mouth slowly onto hers with unhurried adult certainty. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "radiant_unwavering_season_5_act_2_curtain_resolve -> deeply_present_unarmored_tenderness",
                "physiological": "warm_even_breath_and_steady_pulse_against_konrads_mouth",
            },
            cause="Wholly trigger-free Miriam chooses unhurried closeness without denying September's real distance",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your mouth linger warm over mine before you trace gently along the curve of my jaw and down the quiet hollow of my throat. Slide this soft dark shirt cleanly off your shoulders so I can press my palms flush against the warmth of your chest and feel how steady your pulse runs when neither Austin nor Zurich holds a key to our door.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Slip both warm hands smoothly beneath the cotton along my waist and ribs and pull me flush against you.",
        "",
        "Folded linen settles across the wooden chair as they sink together onto the heavy quilt beside starlit pines. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "deeply_present_unarmored_tenderness -> quiet_anchored_mutual_belonging",
            },
            cause="Konrad meets Miriam completely free of stoic distance or covert cues beside the open May windows",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this May night. No parlor games, no scores kept, and fourteen real Vermont summer weeks still ours before salt water starts. Hold me close against you, kiss me slowly, and let Monday wait past the ridge until morning.",
    ])
    beats.append((p289, {
        "turn_metadata": {
            "beat_id": 289,
            "scene_title": "Boxes in the Corner",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-21T22:15:00Z",
            "in_world_day_label": "Friday, May 21, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h 45m from Beat 288 (Fri May 21 4:30 PM) to Fri May 21 10:15 PM EDT.",
            "why_cut_here": "Opens Season 5 Act III with grounded, wholly trigger-free adult intimacy framing the concrete physical countdown to September 1 before Monday's twin transatlantic launches.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want honest, unarmored physical presence without denying the concrete fourteen-week countdown to Basel/Geneva",
                    "what_if_they_fail": "Stoic denial or premature mourning would hollow out their final Vermont summer together",
                    "why_now": "Friday night right after Act II's four-day crucible closes and before Monday May 24's open-source launch and St. Gallen docket open",
                },
                "value_charge_flip": "atlantic_countdown: abstract_calendar -> concrete_tangible_presence_met_without_armor",
                "active_opposition_and_clock": "Mon May 24 Rachel's open-source toolkit release + Thu May 27 Texas & Fri May 28 Illinois floor votes + St. Gallen stay hearing & Zurich June 15 600k CHF cliff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Loving deeply inside a cabin where flattened cardboard cartons marked BASEL - SEPT 1 already sit against the pine wall.",
            "pressure_and_dilemma": "Stay completely present across fourteen Vermont weeks without wishing away October 2028 or asking Bern for one unearned day off.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares Zurich provenance defense ahead of Helvetia-Rhein's St. Gallen stay appeal."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire coordinates multi-state briefings ahead of Thursday May 27 Texas and Friday May 28 Illinois floor votes."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann guards v2.4-HR-138 while hunting 600,000 CHF in public European consortium grants ahead of June 15."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel packages open-denominator-audit v1.0 for Monday morning public release to Houston and Chicago hospitals."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Signed Basel/Geneva autonomously for Sept 1, 2027", "Konrad's Oct 2028 Bern censure stays 100% intact with ~17 months remaining", "Stowe community feedback wrap-up is scheduled Tuesday morning"],
                    "falsely_believes": ["Monday's open-source toolkit may still sway Texas alongside Illinois before Thursday"],
                    "hides": ["A brief quiet sting whenever she catches sight of the flat shipping cartons"],
                    "must_not_know": ["That Texas Senate Commerce Chair Dale Whitaker has already locked 18 votes behind NHAA regardless of hospital audit cost"],
                    "nested_tom": ["Miriam knows Konrad feels the fourteen-week clock in his bones yet trusts him completely not to press her toward staying"],
                },
            },
            "cause_and_effect": "Beat 288 Act II porch close -> Because Miriam bought flat shipping cartons making September 1 physical -> Konrad meets the tangible countdown with zero stoic armor before Act III's twin fronts ignite Monday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Weeps dramatically over the packing boxes or apologizes for choosing Europe.",
                    "original_chosen_reaction": "Points directly at the hardware-store cardboard cartons with clear-eyed warmth, refusing to hide them in the shed while claiming tonight wholly without haste.",
                    "new_light_reframe": "Grounds their love in ordinary physical objects rather than romantic platitudes.",
                    "voice_fingerprint_check": "Grounded, direct ethnographer cadence ('not hiding those boxes in the shed to pretend thirteen months of ocean do not exist').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, unarmored gratitude holding Miriam beside real cardboard cartons without reaching for stoic distance.",
                    "whole_life_pressure": "Monday morning Montpelier Reading Room bridge on Rachel's open-source release and St. Gallen's appeal schedule.",
                    "sensory_perceptions": {"sight": "Two flat cardboard cartons marked BASEL - SEPT 1 against sunlit-warmed pine walls", "hearing": "May breeze moving through spruce needles outside", "touch_and_kinesthetics": "Warm linen and Miriam's steady fingers lacing into his hair", "smell": "Cedar planks, spring air, and faint roasted coffee", "taste": "Warmth of her mouth"},
                    "triggered_memories": ["Beat 279 watching Miriam sign Prof. Simone Deschamps's contract in blinding Tuesday noon sun"],
                    "emotions": {"surface_emotion": "calm unhurried tenderness", "hidden_underlying_emotion": "sharp clear love sharpened rather than diminished by the fourteen-week clock"},
                    "needs": ["Be completely present with Miriam across the quiet May weekend before Monday's twin clocks strike"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; serene, fully awake adult desire paired with honest acknowledgment of September's countdown.",
                    "whole_life_pressure": "Final Stowe dairy-coop community copy drop-off Tuesday morning and drafting her Basel/Geneva seminar syllabus.",
                    "sensory_perceptions": {"sight": "Beat Sixteen's white index card and Konrad's intact Bern slip resting beside NEUP's hardcover", "hearing": "Konrad's steady even breath beside her ear", "touch_and_kinesthetics": "Warm palms resting steady along her waist and ribs", "smell": "Pine resin and clean cotton", "taste": "Warm skin and May air"},
                    "triggered_memories": ["Beat 61 retiring October's parlor riddle beside this same cedar hearth"],
                    "emotions": {"surface_emotion": "warm luminous certainty", "hidden_underlying_emotion": "fierce gratitude that neither of them needs to pretend away real distance"},
                    "needs": ["Hold onto tonight completely free of Austin, Springfield, and St. Gallen"],
                    "intentions": "Rest close beside Konrad through the quiet Vermont weekend.",
                    "internal_monologue": "Fourteen weeks until September first, two cardboard boxes by the wall, and not one ounce of false stoicism left between us. Still choosing this exact room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard humming in crisp late-night engineering focus.",
                    "whole_life_pressure": "Finalizing Docker verification scripts and zero-PII schema guards before Monday 9:00 AM public release.",
                    "sensory_perceptions": {"sight": "Terminal green test passes on State Street", "hearing": "Quiet hum of server fans", "touch_and_kinesthetics": "Warm ceramic mug beside mechanical keyboard", "smell": "Mint tea", "taste": "Clean peppermint"},
                    "triggered_memories": ["Baystate's $81,000 and Merrimack Valley's $78,000 open filing logs"],
                    "emotions": {"surface_emotion": "sharp builder pride", "hidden_underlying_emotion": "quiet determination to kill Reynolds's $1.9M compliance myth before Thursday"},
                    "needs": ["Ship bug-free open-source zero-PII hospital denominator toolkit Monday at 9:00 AM"],
                    "intentions": "Run final synthetic stress checks and email repository keys to Houston and Chicago CFOs Monday morning.",
                    "internal_monologue": "Zero HIPAA columns, zero proprietary vendor fees, under eighty-five thousand dollars out of the box. Let Meredith O'Sullivan explain that to Houston and Chicago.",
                    "offscreen_activity": "Completes final zero-PII validation tests on open-denominator-audit v1.0 for Monday morning public release.",
                },
            ],
        },
        "screenplay_beat": {"script": s289},
        "player_handoff": {
            "active_dilemma": "After an unhurried May weekend in Vermont, Monday morning arrives with Rachel Solis's open-source hospital audit release and St. Gallen's appeal schedule hitting simultaneously.",
            "prompt": "How do you transition across the weekend fade-to-black into Monday morning, May 24 at Montpelier Public Reading Room?",
        },
    }))

    # =========================================================================
    # BEAT 290: Mon May 24, 2027 - 9:15 AM | Montpelier Public Reading Room | "Open Code at Nine"
    # =========================================================================
    p290 = (
        "Cutting cleanly across a fifty-nine-hour weekend fade-to-black into bright Monday morning at 9:15 AM, "
        "May twenty-fourth inside Montpelier's sunlit municipal public reading room wholly off Alder Ridge campus "
        "grounds, I set openly bought Briggs dark Sumatran coffee with the store receipt face-up beside NEUP's "
        "clothbound hardcover and my intact October 2028 Bern censure slip (seventeen honest months still untouched, "
        "one hundred percent pre-October-2028 royalties escrowed, strictly unpaid author rail). Taking my quiet "
        "seat two chairs back while Prof. Gert, Dr. Miriam Hale, and Dr. Nora Lindholm open dual conference lines "
        "connecting Claire Hargrove and Dr. Rachel Solis in Boston alongside Dr. Christoph Baumann and Dr. Sabine "
        "Hofstetter across the Atlantic, I listen closely as both Act III timelines lock onto hard dates."
    )
    s290 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Bright May sun warms tall oak tables. Konrad sits cleanly two chairs back beside his intact Bern slip and NEUP hardcover as Miriam, Nora, and Prof. Gert open dual speaker lines to Boston and Switzerland. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_monday_may_24_morning_sun_across_municipal_oak",
                "atmosphere": "crisp_synchronized_launch_of_us_open_toolkit_and_swiss_consortium_sprint",
            },
            cause="Monday morning Act III war room opens off campus connecting Boston, Zurich, and Geneva",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Nine-zero-one Eastern on Massachusetts's public open-audit repository, everyone: open-denominator-audit version one-point-zero is LIVE under MIT public license! Zero HIPAA fields, zero commercial vendor lock-in, and complete Baystate and Merrimack replication scripts running clean under eighty-five thousand dollars! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Rachel releases free open-source <$85k zero-PII hospital audit pipeline publicly ahead of Texas and Illinois votes",
        ),
        "Ten minutes ago Gulf Coast Community Hospital CFO Luis Navarro in Houston AND West Side Safety-Net Medical Center CFO Derrick Lawson in Chicago both pulled the build! Both hospitals run live zero-PII tests against their own 2026 claims ledgers tomorrow afternoon before Texas votes Thursday and Illinois votes Friday!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Keep both eyes wide open on Austin before anyone cheers, though: Meredith O'Sullivan spent all weekend inside Texas Senate Commerce Chair Dale Whitaker's office framing preemption as free-market employer protection rather than paperwork cost! Our four Massachusetts Open Utility cities opened Monday steady at seventy-nine-point-six percent, and tomorrow at four-forty State Street hosts Luis Navarro and Derrick Lawson live off their test runs!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Now take Europe's hard clock straight off St. Gallen's electronic registry at fifteen-twenty Swiss time, everyone, strictly honoring Mr. Lindner's intact October 2028 wall with zero franc touching his name. Swiss Federal Administrative Court Presiding Judge Dr. Ursula Weber just calendared Dieter Brandt's emergency stay appeal on Helvetia-Rhein's 2024 export unsealing for THURSDAY, JUNE THIRD at fourteen-fifteen Swiss time, eight-fifteen Eastern! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=25,
            changes={
                "knowledge_gained": "st_gallen_judge_ursula_weber_calendared_helvetia_rhein_stay_hearing_for_thu_june_3",
            },
            cause="St. Gallen Swiss Federal Administrative Court sets expedited June 3 hearing date",
        ),
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "That gives Zurich twenty-two days until June fifteenth payroll for my six unbridged PhD fellows, Dr. Lindholm! Good news first: ETH Zurich Open-Science Vice-Rector Dr. Andreas Hofer agreed to review a strictly public inter-university European methodology exchange alongside Professor Simone Deschamps in Basel and Provost Carolyne Ostrowski's Six-University Charter! Bad news: Hofer hates blank checks and demands open governance terms before touching one franc! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_rectorate_payroll_shield",
            trigger_id="trg_zurich_rectorate_payroll_shield",
            targets=["npc_christoph_baumann"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Baumann actively pursues strictly public inter-university European consortium grants to bridge 600,000 CHF without donor strings",
        ),
        "",
        "PROF. GERT",
        "June third in St. Gallen, June fifteenth on Zurich payroll, Thursday May twenty-seventh in Austin, Friday May twenty-eighth in Springfield, and my Emeritus pension still proudly gone! Miriam, finish your Stowe dairy-coop community drop-off tomorrow morning first; Nora and I spend tonight drafting public consortium terms with Zurich and Amherst!",
    ])
    beats.append((p290, {
        "turn_metadata": {
            "beat_id": 290,
            "scene_title": "Open Code at Nine",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-05-24T09:15:00Z",
            "in_world_day_label": "Monday, May 24, 2027 - 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "59 hours",
            "calendar_check": "Advances monotonically +59h via crisp weekend FADE TO BLACK from Beat 289 (Fri May 21 10:15 PM) to Mon May 24 9:15 AM EDT (15:15 CEST in Switzerland).",
            "why_cut_here": "Fires Rachel's open-source <$85k hospital audit release and locks both exact Act III judicial/legislative dates (Thu May 27 Texas, Fri May 28 Illinois, Thu June 3 St. Gallen, June 15 Zurich payroll).",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rachel and Claire need Houston and Chicago hospitals to verify <$85k open auditing before Thu/Fri votes while Baumann and Nora need public European consortia to bridge 600,000 CHF before June 15",
                    "what_if_they_fail": "NHAA sweeps Texas and Illinois ahead of NAIC June Plenary AND six innocent Zurich PhD fellows lose payroll June 15",
                    "why_now": "Monday May 24 morning - 72 hours before Texas floor vote and 10 days before St. Gallen",
                },
                "value_charge_flip": "act_3_initiative: poised -> live_two_front_race",
                "active_opposition_and_clock": "Texas Senate Thu May 27 + Illinois House Fri May 28 + St. Gallen Thu June 3 + Zurich June 15 600k CHF payroll cliff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving <$85k open-source auditing and assembling 600,000 CHF of unbought public university bridge grants under synchronized transatlantic deadlines.",
            "pressure_and_dilemma": "Deliver empirical verification fast without taking private bailouts, touching Konrad's escrowed royalties, or stepping across Konrad's October 2028 Bern rail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora aligns her Six-University provenance record with St. Gallen's June 3 stay hearing."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire warns that Texas's Dale Whitaker is pushing ideology over paperwork cost ahead of Thursday."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann fires his shield pursuing strictly public ETH/Basel/Six-University bridge terms for his 6 unbridged fellows."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel fires her replication standard publishing open-denominator-audit v1.0 live for Houston and Chicago CFOs."},
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": ["open-denominator-audit v1.0 is live under MIT license", "Houston CFO Luis Navarro and Chicago CFO Derrick Lawson downloaded the build for Tuesday live runs"],
                    "falsely_believes": ["Proving sub-$85k cost in Houston will give Texas moderates enough cover to pause Whitaker's bill"],
                    "hides": ["Exhaustion from coding through Sunday night"],
                    "must_not_know": ["That Texas Senator Dale Whitaker already has 18 hard caucus commitments locked"],
                    "nested_tom": ["Rachel knows Claire suspects Texas is steeper than paperwork arithmetic alone"],
                },
                "npc_christoph_baumann": {
                    "knows": ["St. Gallen Presiding Judge Dr. Ursula Weber set Thursday June 3 for Brandt's stay hearing", "ETH Vice-Rector Dr. Andreas Hofer demanded strict public open-governance conditions"],
                    "falsely_believes": ["Provost Carolyne Ostrowski can easily match ETH from Amherst's consortium funds"],
                    "hides": ["Anxiety over facing six unbridged PhD fellows each morning"],
                    "must_not_know": ["That Ostrowski will fiercely guard Amherst's budget because two Amherst fellows remain honestly deferred to autumn"],
                    "nested_tom": ["Baumann realizes Sabine Hofstetter and Nora are treating Zurich's 600,000 CHF shortfall as an authentic obligation, not an afterthought"],
                },
            },
            "cause_and_effect": "Beat 289 weekend close -> Because Rachel publishes open-denominator-audit v1.0 at 9:01 AM and Judge Weber sets June 3 in St. Gallen -> Both American hospital tests and European public consortium negotiations lock onto hard deadlines.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Celebrates that open-source software instantly defeats Texas and Illinois.",
                    "original_chosen_reaction": "Immediately tempers optimism by warning Austin's Dale Whitaker is selling ideology rather than paperwork overhead, keeping stakes razor-real.",
                    "new_light_reframe": "Prepares the audience honestly for Texas's realistic legislative resistance.",
                    "voice_fingerprint_check": "Unsentimental former Massachusetts AAG cadence ('framing preemption as free-market employer protection rather than paperwork cost').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, calm focus staying strictly two chairs back while two continents test unrigged math against real political and institutional friction.",
                    "whole_life_pressure": "Driving down to Boston Tuesday afternoon after Miriam's morning Stowe community wrap-up.",
                    "sensory_perceptions": {"sight": "Morning sun across municipal oak and NEUP's hardcover beside his Bern slip", "hearing": "Rachel's crisp pride and Baumann's weathered Swiss pragmatism over twin speakers", "touch_and_kinesthetics": "Warm ceramic Briggs mug beside folded hands", "smell": "Fresh roasted coffee and old library paper", "taste": "Clean dark Sumatran"},
                    "triggered_memories": ["Beat 283 suggesting open-source <$85k hospital code from six feet behind Rayburn's stone column"],
                    "emotions": {"surface_emotion": "steady attentive poise", "hidden_underlying_emotion": "quiet pride watching honest public tools move without his hand on any lever"},
                    "needs": ["Honor his October 2028 Bern rail and escrowed royalties completely while supporting Miriam's Stowe wrap-up"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule driving sharp focus toward ETH, Basel, and Amherst consortium governance.",
                    "whole_life_pressure": "Drafting the joint European open-methodology exchange charter tonight before calling Provost Ostrowski.",
                    "sensory_perceptions": {"sight": "Baumann's 600,000 CHF spreadsheet open on her laptop", "hearing": "Sabine naming St. Gallen Presiding Judge Ursula Weber", "touch_and_kinesthetics": "Fingers poised crisp over keyboard", "smell": "Coffee and library cedar", "taste": "Sharp black espresso"},
                    "triggered_memories": ["Beat 182 Claire refusing quiet side contracts for Amherst's two deferred fellows"],
                    "emotions": {"surface_emotion": "brisk analytical energy", "hidden_underlying_emotion": "impatient determination to close Baumann's gap before June 15"},
                    "needs": ["Draft clean public-consortium governance language for ETH, Basel, and Six-University"],
                    "intentions": "Call Provost Carolyne Ostrowski and Vice-Rector Andreas Hofer before Tuesday midday.",
                    "internal_monologue": "June third in St. Gallen leaves twelve days before Zurich payroll. If ETH and Six-University argue over paperwork while six kids lose rent, I am going to lose my temper.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; warm grounded purpose looking ahead to tomorrow morning's Stowe community return.",
                    "whole_life_pressure": "Packing twelve bound plain-paper copies of her Stowe dissertation for tomorrow morning's dairy-coop return visit.",
                    "sensory_perceptions": {"sight": "Konrad's steady silhouette two chairs back honoring Bern effortlessly", "hearing": "Prof. Gert reminding everyone Stowe comes first tomorrow", "touch_and_kinesthetics": "Canvas satchel resting beside her boots", "smell": "Spring grass through open municipal windows", "taste": "Warm dark Sumatran"},
                    "triggered_memories": ["June 2026 sitting at Stowe kitchen tables collecting notarized dairy-coop consent sheets"],
                    "emotions": {"surface_emotion": "composed sunlit clarity", "hidden_underlying_emotion": "deep quiet joy closing the circle with Stowe before heading to Basel in September"},
                    "needs": ["Deliver Stowe's finished plain-paper report back to the neighbors who trusted her, then meet Konrad and Tobias across from Briggs"],
                    "intentions": "Pack her Stowe community binders and catch up with Nora at 11:30 AM Tuesday.",
                    "internal_monologue": "Before Austin, Springfield, or Geneva, I owe Stowe's dairy co-op their own findings in plain English and Spanish. That is where ninety-ten actually began.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Warm ordinary pride wrapping up his Burlington appellate clerkship transition cleanly ahead of First Circuit onboarding.",
                    "whole_life_pressure": "Packing his Burlington desk boxes while keeping Judge Morales's non-legal friendship boundary spotless.",
                    "sensory_perceptions": {"sight": "Lake Champlain sunlight through appellate chamber blinds", "hearing": "Stapler clicks and friendly clerk chatter", "touch_and_kinesthetics": "Cardboard banker's box under one arm", "smell": "Old calfskin reporters", "taste": "Morning drip coffee"},
                    "triggered_memories": ["Beat 253 walking back into Montpelier Reading Room with Judge Morales's clearance slip"],
                    "emotions": {"surface_emotion": "buoyant unhurried warmth", "hidden_underlying_emotion": "bittersweet awareness that Miriam leaves for Europe in three months"},
                    "needs": ["Stop by Montpelier Corner Cafe tomorrow morning strictly off-clock to wish Miriam well after her Stowe return"],
                    "intentions": "Drop in across from Briggs at 11:30 AM Tuesday for ninety non-legal seconds.",
                    "internal_monologue": "Zero legal cases, zero shop talk, just a clean First Circuit start and one warm Vermont summer left before Miriam boards that flight to Basel.",
                    "offscreen_activity": "Completes Burlington appellate clerkship desk handoff ahead of Tuesday's non-legal coffee stop in Montpelier.",
                },
            ],
        },
        "screenplay_beat": {"script": s290},
        "player_handoff": {
            "active_dilemma": "Tuesday morning brings Miriam's Stowe community wrap-up, a brief off-clock visit from Tobias, and Nora's collision with ETH Zurich and Amherst over Zurich's 600,000 CHF public bridge.",
            "prompt": "How do you meet Miriam, Tobias, and Nora at 11:30 AM Tuesday across from Briggs Coffee Roasters?",
        },
    }))

    # =========================================================================
    # BEAT 291: Tue May 25, 2027 - 11:30 AM | Montpelier Corner Cafe | "Stowe's Plain Paper"
    # =========================================================================
    p291 = (
        "Advancing twenty-six hours and fifteen minutes into bright Tuesday morning light at 11:30 AM, May "
        "twenty-fifth inside the warm wooden back booth of Montpelier's corner cafe directly across the street "
        "from Briggs Coffee Roasters, I set two steaming mugs of openly bought dark Sumatran coffee with the "
        "plain paper store receipt face-up beside Beat Sixteen's creased white index card as Dr. Miriam Hale "
        "returns glowing from her final Stowe dairy-coop community drop-off and lawfully cleared off-clock "
        "Tobias Marsh stops by for ninety strictly non-legal seconds. Once Tobias heads back into May sun, "
        "I watch Dr. Nora Lindholm slide into the booth flushed with raw frustration after colliding with both "
        "ETH Zurich's Vice-Rector and Amherst's Provost Carolyne Ostrowski over Zurich's six-hundred-thousand-franc "
        "bridge - keeping my own hands off every consortium ledger so neither my Bern censure nor my escrowed "
        "NEUP royalties ever muddy public university governance."
    )
    s291 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - LATE MORNING",
        "",
        "May sunlight hits Briggs Coffee Roasters opposite tall glass. Miriam sets a worn Stowe dairy-coop notebook beside the face-up store receipt as Tobias Marsh pauses briefly by the booth with his canvas tote. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=25,
            changes={
                "lighting": "bright_tuesday_may_25_morning_sun_across_from_briggs",
                "atmosphere": "warm_stowe_closure_colliding_with_sharp_european_consortium_friction",
            },
            cause="Miriam returns from her final Stowe community return visit as Tobias drops by off-clock before Nora arrives",
        ),
        "",
        "TOBIAS",
        "Ninety seconds flat, zero legal shop talk under Judge Morales's spotless ethics rail, and strictly personal news: my First Circuit federal clerkship orientation starts June fourteenth in Boston, which means Ruth already promised to bake me off-duty travel biscuits! Miriam, hearing you drove up to Stowe at seven AM to hand bound plain-English and Spanish copies straight back to the farm co-op members beats any graduation hood on earth. Keep your summer unhurried, both of you!",
        "",
        "Tobias waves once and exits into crisp sunlight. Miriam smiles warmly across her dark Sumatran mug before Nora slides into the booth slamming her laptop half-shut. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "quiet_anchored_mutual_belonging -> serene_completed_stowe_gratitude",
                "knowledge_gained": "completed_final_stowe_dairy_coop_community_plain_paper_return_visit",
            },
            cause="Miriam closes her Stowe fieldwork circle directly with the rural neighbors who signed June 2026 consent sheets",
        ),
        "",
        "NORA",
        "Congratulations on closing Stowe cleanly, Miriam, truly, and forgive my manners because I just got off the most maddening three-way call of the year! ETH Zurich Vice-Rector Dr. Andreas Hofer refused to authorize a straight emergency grant for Baumann's six PhD fellows because Zurich's 2024 export scandal still sits under St. Gallen appeal! He wants a formal multi-university open-methodology exchange charter with co-signatories!",
        "So I dialed Amherst five minutes ago expecting Provost Carolyne Ostrowski to jump in under our Six-University Charter, and she flatly snapped back at me! Said Amherst STILL has two honestly deferred Autumn 2027 fellows sitting on partial bridge stipends from February, and she refuses to touch one dollar of Amherst student aid to bail out Zurich! Honestly, everybody loves open science until it is time to sign a budget sheet! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "brisk_analytical_energy -> stinging_impatient_consortium_frustration",
                "knowledge_gained": "eth_hofer_requires_multi_university_exchange_and_ostrowski_refuses_to_divert_amherst_student_dollars",
            },
            cause="ETH Vice-Rector Hofer and Amherst Provost Ostrowski both enforce strict institutional fiduciary walls",
        ),
        "",
        "Miriam sets her mug down cleanly, meeting Nora's hot frustration with calm, unyielding clarity. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "serene_completed_stowe_gratitude -> crisp_grounded_institutional_clarity",
            },
            cause="Miriam checks Nora's impatience by defending Amherst's honest scar and proposing clean European-partner grant architecture",
        ),
        "",
        "MIRIAM",
        "Hold on, Nora, stop swinging at Carolyne Ostrowski for keeping her word! In February you apologized to Claire Hargrove for asking Massachusetts to quietly bail out Amherst's two deferred students. Carolyne is RIGHT not to steal a single Amherst dollar off her own students, and Konrad's escrowed NEUP royalties stay one hundred percent locked in public U.S. open-data libraries where they belong!",
        "Look at the actual clean door sitting right in front of you: do NOT ask Amherst for student money! Ask Simone Deschamps in Basel-Geneva and Carolyne's dedicated European-partner public exchange fund to pair with ETH Zurich strictly on public cross-border visiting methodology fellowships! Zero private bailouts, zero Amherst student dollars touched, and six Zurich fellows earn their stipends teaching open replication across three European universities! Put that exact split on Monday's table, and let us drive down to Boston now before Houston and Chicago's test runs report at four-forty!",
    ])
    beats.append((p291, {
        "turn_metadata": {
            "beat_id": 291,
            "scene_title": "Stowe's Plain Paper",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-05-25T11:30:00Z",
            "in_world_day_label": "Tuesday, May 25, 2027 - 11:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 15 minutes",
            "calendar_check": "Advances monotonically +26h 15m from Beat 290 (Mon May 24 9:15 AM) to Tue May 25 11:30 AM EDT.",
            "why_cut_here": "Completes Miriam's grounded Vermont Stowe community circle, checks in cleanly with off-clock Tobias, and delivers genuine character-grounded friction as Nora rails against Amherst's honest fiduciary wall before Miriam identifies the unbought European-partner consortium split.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants ETH and Amherst to fund Zurich's 600,000 CHF gap immediately without bureaucratic friction",
                    "what_if_they_fail": "Zurich misses June 15 payroll for 6 PhD fellows OR Nora burns goodwill with Amherst and ETH",
                    "why_now": "Tuesday May 25 midday - right after Miriam's Stowe wrap-up and 5 hours before Boston's Houston/Chicago hospital test call",
                },
                "value_charge_flip": "consortium_architecture: stalled_in_anger -> principled_zero_bailout_blueprint",
                "active_opposition_and_clock": "ETH Vice-Rector Hofer's governance bar + Amherst's 2 honestly deferred Autumn 2027 fellows + June 15 Zurich payroll cliff.",
                "someone_behaves_badly": "Nora slams her laptop half-shut and snaps bitterly at Provost Carolyne Ostrowski for protecting Amherst's budget before Miriam calls her straight back to Beat 182's anti-bailout standard.",
            },
            "core_problem": "Solving Zurich's 600,000 CHF gap honestly without looting Amherst's deferred students, touching Konrad's escrowed NEUP royalties, or accepting private donor strings.",
            "pressure_and_dilemma": "Respect every institution's genuine scars (Amherst's 2 deferred fellows, ETH's reputational prudence) while still assembling 600,000 CHF of transparent public European exchange funds.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora's fierce urgency to defend Zurich's open-archive stand collides with ETH's and Amherst's legitimate institutional walls."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire prepares State Street's 4:40 PM live verification review with Houston and Chicago CFOs."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann awaits ETH Vice-Rector Hofer's formal multi-university exchange term sheet."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Houston's Luis Navarro and Chicago's Derrick Lawson are mid-run on open-denominator-audit v1.0."},
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["ETH Vice-Rector Hofer requires a multi-university exchange charter", "Provost Ostrowski refuses to divert Amherst student funds while 2 fellows remain deferred to autumn", "Miriam finished returning Stowe's plain-paper findings to the dairy co-op"],
                    "falsely_believes": ["Ostrowski was merely hiding behind caution until Miriam reminded her of Beat 182"],
                    "hides": ["Guilt that pushing Baumann onto v2.4-HR-138 left six young scholars exposed"],
                    "must_not_know": ["Exact Houston and Chicago dollar outputs ($79,400 and $82,100) before 4:40 PM"],
                    "nested_tom": ["Nora realizes Miriam caught her drifting toward the exact backroom bailout logic Claire shut down in February"],
                },
                "npc_tobias": {
                    "knows": ["First Circuit clerkship orientation starts June 14 in Boston", "Miriam returned Stowe's bound copies to the co-op this morning"],
                    "falsely_believes": ["Nothing legal - intentionally stays wholly clear of Boston health/insurance dockets"],
                    "hides": ["Quiet sadness that his closest Montpelier circle is spreading across Boston and Basel"],
                    "must_not_know": ["Internal legal strategy regarding Texas, Illinois, or St. Gallen"],
                    "nested_tom": ["Tobias knows Konrad and Miriam treasure ordinary non-legal friendship untouched by court calendars"],
                },
            },
            "cause_and_effect": "Beat 290 ETH governance bar -> Because Nora lashes out at Ostrowski's refusal to divert Amherst student funds -> Miriam anchors the honest three-partner public European methodology exchange blueprint before they head south to Boston.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Calmly praises Amherst's budget wisdom right away.",
                    "original_chosen_reaction": "Slams her laptop half-shut and vents stinging impatience at 'everyone loving open science until it is time to sign a budget sheet,' forcing Miriam to call her back to Beat 182.",
                    "new_light_reframe": "Keeps Nora prickly, fiercely loyal to young scholars, and fallible even in Season 5.",
                    "voice_fingerprint_check": "Clipped, impatient econometrician cadence ('everybody loves open science until it is time to sign a budget sheet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded respect watching Miriam protect Amherst's honest scar and his own escrowed-royalty boundary without needing him to step in.",
                    "whole_life_pressure": "Driving south to Boston right after coffee for the 4:40 PM Houston/Chicago hospital verification call.",
                    "sensory_perceptions": {"sight": "Face-up Briggs receipt beside Miriam's worn Stowe dairy-coop notebook", "hearing": "Tobias's easy warmth followed by Nora's sharp laptop snap", "touch_and_kinesthetics": "Warm pine booth edge under his forearm", "smell": "Fresh dark roast and bakery lemon glaze", "taste": "Clean dark Sumatran"},
                    "triggered_memories": ["Beat 182 sitting two tables back in Washington while Claire refused quiet state contracts for Amherst"],
                    "emotions": {"surface_emotion": "composed observant calm", "hidden_underlying_emotion": "deep admiration for Miriam's moral clarity on both Stowe and Zurich"},
                    "needs": ["Keep every cent of his escrowed pre-Oct-2028 NEUP royalties untouched and honor his Bern rail cleanly on the drive south"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; serene grounding after returning Stowe's finished work to real farmers.",
                    "whole_life_pressure": "Three-hour drive south to Boston while beginning her Basel/Geneva seminar syllabus notes.",
                    "sensory_perceptions": {"sight": "Nora's tight posture easing as the European-partner split clicks", "hearing": "Storefront bell fading behind Tobias", "touch_and_kinesthetics": "Worn linen cover of her Stowe notebook under her fingertips", "smell": "Briggs coffee drifting across the street", "taste": "Warm dark Sumatran"},
                    "triggered_memories": ["Stowe dairy co-op members flipping straight to the plain-language exit appendix this morning"],
                    "emotions": {"surface_emotion": "warm grounded firmness", "hidden_underlying_emotion": "quiet certainty that honest systems only hold when nobody cuts corners for friends"},
                    "needs": ["Get Nora refocused on clean European-partner grant math and reach Boston before 4:40 PM"],
                    "intentions": "Drive south with Konrad and Nora to State Street.",
                    "internal_monologue": "Amherst's two deferred fellows are real people too, Nora. You do not rob one honest ledger to patch another; you build a clean European methodology exchange from scratch.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule cooling from hot impatience into surgical institutional design.",
                    "whole_life_pressure": "Emailing Simone Deschamps, Andreas Hofer, and Carolyne Ostrowski before Monday's joint call.",
                    "sensory_perceptions": {"sight": "Miriam's steady eyes across the booth", "hearing": "Her own angry remark echoing smaller than it felt two minutes ago", "touch_and_kinesthetics": "Laptop cool beneath her wrist", "smell": "Roasted Sumatran beans", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 182 apologizing to Claire when quiet bailouts threatened clean governance"],
                    "emotions": {"surface_emotion": "chastened sharp focus", "hidden_underlying_emotion": "quiet relief that Miriam spotted the exact clean European-partner grant channel"},
                    "needs": ["Draft the ETH/Basel/Six-University public exchange split so zero Amherst student aid is touched"],
                    "intentions": "Send the revised European-partner charter outline from Boston tonight.",
                    "internal_monologue": "Miriam caught me cold. Separate European-partner public exchange lines with ETH and Basel touch zero Amherst student aid and give those six Zurich fellows real visiting posts.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard locked onto real-time telemetry logs arriving from Houston and Chicago.",
                    "whole_life_pressure": "Auditing both hospitals' zero-PII outputs ahead of 4:40 PM State Street briefing.",
                    "sensory_perceptions": {"sight": "Two live SHA-256 verification hashes clearing on State Street monitors", "hearing": "Claire pacing briskly beside the speakerphone", "touch_and_kinesthetics": "Ballpoint pen tapping clean summary numbers", "smell": "Office toner and cold rain", "taste": "Lukewarm black coffee"},
                    "triggered_memories": ["Chief Examiner Martha Delgado certifying under-$85k reporting in Rayburn Room 2123"],
                    "emotions": {"surface_emotion": "crisp empirical triumph", "hidden_underlying_emotion": "braced realism about Austin's legislative vote count"},
                    "needs": ["Present Houston's $79,400 and Chicago's $82,100 verified runs cleanly at 4:40 PM"],
                    "intentions": "Connect Luis Navarro and Derrick Lawson live onto State Street speakerphone at 4:40 PM.",
                    "internal_monologue": "Seventy-nine thousand four hundred in Houston, eighty-two thousand one hundred in Chicago, zero HIPAA touched. Now let us hear whether Texas politics actually cares about math.",
                    "offscreen_activity": "Completes independent SHA-256 verification of Houston and Chicago hospitals' live open-source audit runs.",
                },
            ],
        },
        "screenplay_beat": {"script": s291},
        "player_handoff": {
            "active_dilemma": "Driving south to Boston ahead of the 4:40 PM State Street live test review, Houston and Chicago's independent safety-net hospitals are about to report both their verified dollar totals and the brutal political reality on the Austin Senate floor.",
            "prompt": "How do you take your seat outside State Street's frosted glass at 4:40 PM Tuesday as Houston and Chicago report in?",
        },
    }))

    # =========================================================================
    # BEAT 292: Tue May 25, 2027 - 4:40 PM | Massachusetts Open Audit Board Office | "Seventy-Nine Thousand Four Hundred"
    # =========================================================================
    p292 = (
        "Advancing five hours and ten minutes south to Boston at 4:40 PM Tuesday, May twenty-fifth inside the "
        "fluorescent-lit State Street corridor outside Massachusetts's Open Civic Utility Audit Board suite, "
        "I keep my light wool jacket buttoned and take my familiar plain wooden hallway chair cleanly two feet "
        "outside the open frosted-glass doorway beside my intact October 2028 Bern censure slip and NEUP hardcover "
        "so zero state insurance or legislative consulting crosses my rail. Listening silently as Dr. Rachel Solis, "
        "Claire Hargrove, Chief Examiner Martha Delgado, Dr. Miriam Hale, and Dr. Nora Lindholm connect live with "
        "Commissioner Harold Bellamy, Houston CFO Luis Navarro, and Chicago CFO Derrick Lawson, I measure both "
        "hospitals' verified open-source dollar totals against the blunt warning Luis Navarro brings straight "
        "out of Austin."
    )
    s292 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - LATE AFTERNOON",
        "",
        "May clouds dim State Street glass above four city utility charts holding 79.6%. Konrad sits cleanly outside the open frosted doorway beside his Bern slip as Claire, Rachel, Delgado, Miriam, and Nora gather around Bellamy, Luis Navarro, and Derrick Lawson on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_audit_board_office",
            magnitude=25,
            changes={
                "lighting": "late_tuesday_may_25_overcast_state_street_glare",
                "atmosphere": "verified_sub_85k_replication_colliding_with_hard_texas_political_math",
            },
            cause="Houston and Chicago safety-net CFOs report live open-source audit runs 48 hours before Texas floor vote",
        ),
        "",
        "RACHEL SOLIS",
        "Zero patient HIPAA identifiers touched anywhere on either run, everyone, and both SHA-256 verification receipts just cleared! Mr. Navarro and Mr. Lawson, put your real annualized hospital cost totals straight onto our open public ledger right now! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Rachel verifies sub-$85,000 open-source zero-PII replication independently across Texas and Illinois safety-net hospitals",
        ),
        "",
        "CFO LUIS NAVARRO (OVER SPEAKER)",
        "Gulf Coast Community Hospital in Houston, Dr. Solis, complete 2026 commercial and subsidized claims ledger audited start to finish in twenty-eight hours: total annualized compliance overhead came in at SEVENTY-NINE THOUSAND FOUR HUNDRED DOLLARS! Not one-point-nine million, zero parent-vendor fees, and zero patient names left our server! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_luis_navarro",
            magnitude=50,
            changes={
                "emotional": "cautious_hospital_skepticism -> stark_austin_realism",
                "knowledge_gained": "houston_gulf_coast_hospital_replicated_zero_pii_audit_at_79400_dollars",
            },
            cause="Houston safety-net hospital verifies $79,400 open-source compliance cost while confronting Austin floor politics",
        ),
        "Before Boston pops champagne, though, hear cold Texas reality straight from Austin's Capitol basement: I hand-delivered that seventy-nine-thousand-four-hundred-dollar sheet to Texas Senate Commerce Chair Dale Whitaker an hour ago. He did not dispute one cent of Dr. Solis's math, and he STILL told me he holds EIGHTEEN LOCKED FLOOR VOTES for Meredith O'Sullivan's Safe Harbor Compact on Thursday! Austin is voting commercial trade-secret ideology, not paperwork spreadsheets!",
        "",
        "CFO DERRICK LAWSON (OVER SPEAKER)",
        "West Side Safety-Net Medical Center in Chicago checking in right behind Houston, Ms. Hargrove: our complete Cook County zero-PII test run closed at EIGHTY-TWO THOUSAND ONE HUNDRED DOLLARS, cleanly under eighty-five thousand! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_derrick_lawson",
            magnitude=50,
            changes={
                "emotional": "pragmatic_midwest_caution -> steady_civic_resolve",
                "knowledge_gained": "chicago_west_side_hospital_replicated_zero_pii_audit_at_82100_dollars",
            },
            cause="Chicago safety-net hospital verifies $82,100 open-source replication ahead of Friday's Springfield vote",
        ),
        "Difference in Springfield, Illinois: our suburban and downstate moderates are NOT ideological lockstep! Illinois Insurance Director Carla Mendez agreed to take a blunt pre-vote session with your team tomorrow afternoon at two-twenty, though fair warning, she is hopping mad that coastal regulators expect Springfield to clean up Austin's mess!",
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Eighteen locked votes in Texas means Meredith O'Sullivan probably takes Austin Thursday, Claire, which turns Friday in Illinois into the hinge of NAIC's entire June plenary! Put Houston's seventy-nine-four and Chicago's eighty-two-one straight onto public record tonight, and meet Carla Mendez at Copley Square tomorrow at two-twenty without one drop of Boston arrogance!",
        "",
        "CLAIRE HARGROVE",
        "Understood cleanly, Harold. Zero fairy tales about Texas, every verified dollar live in daylight tonight, and tomorrow at two-twenty we face Carla Mendez squarely on Midwest ground!",
    ])
    beats.append((p292, {
        "turn_metadata": {
            "beat_id": 292,
            "scene_title": "Seventy-Nine Thousand Four Hundred",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-05-25T16:40:00Z",
            "in_world_day_label": "Tuesday, May 25, 2027 - 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 10 minutes",
            "calendar_check": "Advances monotonically +5h 10m from Beat 291 (Tue May 25 11:30 AM) to Tue May 25 4:40 PM EDT.",
            "why_cut_here": "Proves Rachel's open-source pipeline works under $85k in both Texas ($79,400) and Illinois ($82,100) while refusing a cheap fairy-tale sweep by revealing Texas Senate Chair Dale Whitaker holds 18 ideological votes anyway.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rachel and Claire want sub-$85k empirical proof to stop both Texas and Illinois preemption bills",
                    "what_if_they_fail": "Texas passes preemption Thursday and triggers a domino stampede across Illinois Friday into NAIC's June plenary",
                    "why_now": "Tuesday May 25 late afternoon - 48 hours before Texas votes and 22 hours before facing skeptical Illinois Director Carla Mendez",
                },
                "value_charge_flip": "empirical_proof_leverage: triumphant_math -> sober_political_asymmetry",
                "active_opposition_and_clock": "Senator Dale Whitaker's 18 locked Texas votes (Thu May 27) + skeptical Illinois Director Carla Mendez (Wed May 26 2:20 PM) + Fri May 28 Illinois floor vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning the mathematical argument cleanly in Houston ($79,400) and Chicago ($82,100) does NOT automatically defeat an ideological legislative majority in Texas.",
            "pressure_and_dilemma": "Publish Houston's and Chicago's verified runs openly anyway while pivoting instantly to win skeptical Illinois Insurance Director Carla Mendez without sounding like lecturing coastal elites.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora sits in Boston tracking St. Gallen filings while drafting the clean ETH/Basel/Six-University exchange split."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire pivots Massachusetts's Multi-State Compact toward Illinois Director Carla Mendez knowing Texas leans strongly toward preemption."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann prepares ETH and Basel consortium terms ahead of Monday May 31 review."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's open-source pipeline clears Exception 3 cleanly: both Houston ($79,400) and Chicago ($82,100) hold strictly under $85,000 zero-PII overhead."},
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": ["Houston verified $79,400 and Chicago verified $82,100 with zero HIPAA exposure", "Texas Senator Dale Whitaker still holds 18 locked floor votes regardless of cost"],
                    "falsely_believes": ["Maybe two Texas moderates could still balk once Houston's number hits Texas papers"],
                    "hides": ["Bitter frustration that clean proof cannot pierce ideological votes in Austin"],
                    "must_not_know": ["That Texas will pass cleanly 18-13 Thursday without losing a single Whitaker vote"],
                    "nested_tom": ["Rachel knows Claire and Harold Bellamy are already pricing a Texas loss into Friday's Illinois firewall"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Both sub-$85k test runs passed", "Illinois Director Carla Mendez is annoyed at coastal regulators and meets them Wednesday at 2:20 PM"],
                    "falsely_believes": ["Carla Mendez's irritation is mostly procedural until Wednesday's clash tests her directly"],
                    "hides": ["Sharp worry that losing BOTH Texas and Illinois breaks NAIC in June"],
                    "must_not_know": ["That O'Sullivan is already drafting a Texas Safe Harbor substitute for NAIC's June 17 plenary"],
                    "nested_tom": ["Claire realizes Bellamy's warning about Boston arrogance echoes Miriam's Concord Clause lesson from February"],
                },
            },
            "cause_and_effect": "Beat 290 open-source launch -> Because Houston ($79,400) and Chicago ($82,100) prove sub-$85k compliance yet Whitaker holds 18 Texas votes anyway -> Illinois Director Carla Mendez becomes the existential pivot before Thursday's Austin roll call.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_luis_navarro",
                    "obvious_cliche_reaction": "Promises his $79,400 report will instantly flip the Texas Senate unanimously.",
                    "original_chosen_reaction": "Delivers clean $79,400 proof and immediately warns Boston not to pop champagne because Dale Whitaker accepted the math and still holds 18 ideological votes.",
                    "new_light_reframe": "Elevates American statehouse politics into grounded *The Wire* / HBO realism.",
                    "voice_fingerprint_check": "Blunt Texas hospital CFO cadence ('Austin is voting commercial trade-secret ideology, not paperwork spreadsheets').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sober, unsentimental recognition that arithmetic breaks myths yet never forces free legislatures to vote one way.",
                    "whole_life_pressure": "Staying overnight in Cambridge ahead of Wednesday's 2:20 PM Boston Public Library bridge with Carla Mendez.",
                    "sensory_perceptions": {"sight": "Rachel's green SHA-256 verification screen glowing through the frosted doorway", "hearing": "Luis Navarro's blunt Texas cadence over speaker", "touch_and_kinesthetics": "Cool wooden chair back beneath his jacket shoulders", "smell": "State Street floor wax and damp wool", "taste": "Clean air"},
                    "triggered_memories": ["Beat 251 Commonwealth Metro Health lawfully keeping Northstar rather than handing Massachusetts a fairy-tale sweep"],
                    "emotions": {"surface_emotion": "austere watchful steadiness", "hidden_underlying_emotion": "deep respect for real political friction that refuses tidy victories"},
                    "needs": ["Keep his October 2028 Bern rail spotless outside State Street's glass"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard fulfilled on pure engineering craft while colliding against Texas politics.",
                    "whole_life_pressure": "Publishing both Houston and Chicago audit receipts tonight before Wednesday press.",
                    "sensory_perceptions": {"sight": "79,400 and 82,100 aligned clean on two state sheets", "hearing": "Bellamy warning Austin probably passes Thursday", "touch_and_kinesthetics": "Pen gripped firm over her legal pad", "smell": "Cold coffee", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 281 dismantling Thomas Reynolds's $1.9M figure via CHIA Footnote 9"],
                    "emotions": {"surface_emotion": "crisp empirical steel", "hidden_underlying_emotion": "stung realism seeing Texas shrug past clean math"},
                    "needs": ["Arm Derrick Lawson and Carla Mendez with airtight Illinois proof for Wednesday 2:20 PM"],
                    "intentions": "Upload Houston and Chicago verification logs onto the open repository tonight.",
                    "internal_monologue": "Seventy-nine-four in Houston and Whitaker still holds eighteen votes. Fine. Put it in daylight anyway, and let Chicago see what actual open reporting costs.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; sharp anthropological radar already hearing the regional pride cue inside Derrick Lawson's warning about Carla Mendez.",
                    "whole_life_pressure": "Evening train/walk back across to Cambridge guesthouse to work on her Basel/Geneva syllabus.",
                    "sensory_perceptions": {"sight": "Claire's posture straightening as Harold Bellamy warns against Boston arrogance", "hearing": "Derrick Lawson describing Illinois's suburban and downstate moderates", "touch_and_kinesthetics": "Satchel resting warm against her hip", "smell": "Rain-damp concrete outside State Street", "taste": "Clean water"},
                    "triggered_memories": ["Beat 168 solving New Hampshire's Concord Clause by letting Gordon Bates hold the pen"],
                    "emotions": {"surface_emotion": "alert calm clarity", "hidden_underlying_emotion": "quiet appreciation for how honestly messy federalism really is"},
                    "needs": ["Help keep tomorrow's Carla Mendez bridge grounded in Midwest sovereignty rather than Boston preaching"],
                    "intentions": "Attend Wednesday 2:20 PM at Copley Square beside Konrad behind the public rail.",
                    "internal_monologue": "Carla Mendez does not want Massachusetts lecturing Illinois any more than Gordon Bates did. Hand her Chicago's own eighty-two-thousand-dollar proof and let Springfield own its own floor.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_carla_mendez",
                    "entity_type": "human",
                    "unconscious_effects": "Nineteen years of Illinois regulatory independence bristling at both NHAA lobbyists and coastal Massachusetts assumptions.",
                    "whole_life_pressure": "Three Illinois legislative leadership briefings stacked before tomorrow's 2:20 PM Boston conference call.",
                    "sensory_perceptions": {"sight": "Springfield Capitol dome framed beyond her fifth-floor blinds", "hearing": "Phone ringing nonstop with trade-association lobbyists citing Texas", "touch_and_kinesthetics": "Thick red binder of Cook County hospital claims under her palm", "smell": "Midwest spring rain and stale office coffee", "taste": "Sharp dark roast"},
                    "triggered_memories": ["Twenty years fighting both Chicago ward politics and out-of-state insurance lobbies on straight numbers"],
                    "emotions": {"surface_emotion": "clipped protective impatience", "hidden_underlying_emotion": "genuine worry that a Texas Thursday win stampedes Illinois Friday unless Chicago's math holds rock-solid"},
                    "needs": ["Test whether Claire Hargrove and Rachel Solis bring real Illinois arithmetic or coastal press-release slogans tomorrow"],
                    "intentions": "Grill Claire and Bellamy bluntly at 2:20 PM Wednesday before deciding whether to stake her office on Friday's Springfield floor.",
                    "internal_monologue": "Austin hands O'Sullivan a trophy Thursday, and every trade lobbyist in Springfield will scream that Illinois is next. Show me clean Cook County math tomorrow, Boston, or stay out of my chamber.",
                    "offscreen_activity": "Reviews Derrick Lawson's $82,100 West Side Medical Center replication log ahead of Wednesday's 2:20 PM session.",
                },
            ],
        },
        "screenplay_beat": {"script": s292},
        "player_handoff": {
            "active_dilemma": "Houston ($79,400) and Chicago ($82,100) proved sub-$85k open-source auditing, yet Texas still leans heavily toward passing preemption Thursday, making tomorrow's 2:20 PM session with bristling Illinois Insurance Director Carla Mendez make-or-break.",
            "prompt": "How do you observe Wednesday afternoon's 2:20 PM Boston Public Library bridge with Illinois Insurance Director Carla Mendez?",
        },
    }))

    return beats


def build_beats_293_to_296() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 293-296 (Wed May 26 -> Fri May 28 night, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 293: Wed May 26, 2027 - 2:20 PM | Boston Public Library Civic Annex | "The Austin Margin"
    # =========================================================================
    p293 = (
        "Advancing twenty-one hours and forty minutes to 2:20 PM Wednesday, May twenty-sixth inside Boston Public "
        "Library's green-lamped Civic Annex overlooking Copley Square twenty-four hours before Texas calls roll, "
        "I honor my intact October 2028 Bern censure strictly by taking my silent seat six full feet back along "
        "the cold stone windowsill beside my self-paid T receipt, NEUP's clothbound hardcover, and my Bern slip "
        "(zero state insurance lobbying or consulting spoken). Sitting completely still beside wholly trigger-free "
        "Dr. Miriam Hale and Dr. Nora Lindholm as Claire Hargrove, Dr. Rachel Solis, and Chief Examiner Martha "
        "Delgado open the transatlantic-grade public bridge to Commissioner Harold Bellamy and Illinois Insurance "
        "Director Carla Mendez, I watch sharp coastal-versus-Midwest friction erupt head-on before Claire puts "
        "Chicago's own verified eighty-two-thousand-dollar ledger cleanly onto Springfield's table."
    )
    s293 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON",
        "",
        "Green lamps glow across wet Copley arches. Konrad sits silent six full feet back on the stone sill beside his Bern slip and NEUP hardcover while Claire, Rachel, Delgado, Miriam, and Nora face Bellamy and Illinois Director Carla Mendez on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_public_library_annex",
            magnitude=25,
            changes={
                "lighting": "wednesday_may_26_green_lamps_against_overcast_copley_glass",
                "atmosphere": "sharp_midwest_versus_coastal_friction_twenty_four_hours_before_texas_vote",
            },
            cause="Illinois Director Carla Mendez confronts coastal regulators directly ahead of Thursday Texas and Friday Illinois votes",
        ),
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Cut the Massachusetts victory tour short, Ms. Hargrove, and you too, Harold! Nineteen years regulating Illinois insurers, and I am sick to death of coastal panels handing Springfield press releases after Texas already locked the exits! Look at my Springfield House floor count right now: fifty-seven Yes, fifty-five No, six undecided suburban moderates! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carla_mendez",
            magnitude=50,
            changes={
                "emotional": "clipped_protective_impatience -> flinty_midwest_defensive_fire",
                "knowledge_gained": "illinois_house_preemption_whip_sits_57_yes_to_55_no_with_6_undecided_moderates",
            },
            cause="Mendez snaps openly at Boston and Harrisburg regulators over Springfield's razor-tight whip count ahead of Austin",
        ),
        "When Senator Dale Whitaker passes Meredith O'Sullivan's Safe Harbor Compact in Austin tomorrow afternoon, NHAA is going to flood every Illinois commuter district radio station by six PM screaming that Illinois hospitals lose commercial insurers unless we match Texas Friday! Why on earth should I burn my bipartisan credibility on an Illinois floor fight drafted inside Boston?",
        "",
        "CLAIRE HARGROVE",
        "Fair hit on our tone, Director Mendez, and hear one straight sentence without one ounce of Beacon Hill pride: Illinois is NOT fighting Boston's bill! We learned that exact lesson from New Hampshire's Gordon Bates in February! Keep Massachusetts's Audit Board completely out of Springfield! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire strips coastal framing cleanly and anchors Illinois strictly on Cook County's own audited data",
        ),
        "Put ONLY two Illinois-relevant public sheets onto your own House floor Friday: first, West Side Safety-Net Medical Center CFO Derrick Lawson's own verified EIGHTY-TWO-THOUSAND-ONE-HUNDRED-DOLLAR Cook County zero-PII run; second, Julian Ferrara's uncropped MIT-verified page two-sixty-one confirming hidden sixty-five-dollar shift-worker copays spike emergency admissions THIRTEEN-POINT-EIGHT PERCENT!",
        "",
        "RACHEL SOLIS",
        "And every line of code Mr. Lawson ran in Chicago is MIT-licensed free public software, Director Mendez! Not one penny of Massachusetts software fees, zero HIPAA patient identifiers, and zero proprietary vendor lock-in! Even if Austin passes preemption tomorrow on ideology, O'Sullivan cannot tell Springfield hospitals open auditing costs one-point-nine million when Chicago's own safety-net CFO ran it yesterday for eighty-two thousand!",
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Fine. Drop Boston's letterhead off the packet, put Derrick Lawson beside me in Springfield's House Insurance witness chair Friday morning, and add Chief Examiner Martha Delgado's plain May first Health Connector stability chart showing zero small-group shock! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carla_mendez",
            magnitude=25,
            changes={
                "emotional": "flinty_midwest_defensive_fire -> hard_eyed_pragmatic_readiness",
                "social_relational": "agrees_to_anchor_friday_springfield_floor_strictly_on_chicago_data_and_uncropped_math",
            },
            cause="Claire drops coastal framing cleanly and hands Mendez Chicago's own $82,100 empirical proof",
        ),
        "Hear me clearly, though: if Austin passes big tomorrow and Meredith O'Sullivan flips two more suburban chairs overnight, Friday in Springfield turns into raw trench warfare. Watch Texas's live roll call at three tomorrow, and do not blink!",
    ])
    beats.append((p293, {
        "turn_metadata": {
            "beat_id": 293,
            "scene_title": "The Austin Margin",
            "location_id": "loc_boston_public_library_annex",
            "in_world_timestamp": "2027-05-26T14:20:00Z",
            "in_world_day_label": "Wednesday, May 26, 2027 - 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 40 minutes",
            "calendar_check": "Advances monotonically +21h 40m from Beat 292 (Tue May 25 4:40 PM) to Wed May 26 2:20 PM EDT.",
            "why_cut_here": "Delivers sharp non-polite Midwest vs. coastal friction from Illinois Director Carla Mendez, reveals Springfield's genuinely trailing 57-55 whip count, and puts Chicago's own $82,100 proof onto Friday's table right before Texas votes Thursday.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Rachel need skeptical Illinois Director Carla Mendez to stake her bipartisan office on defeating preemption Friday even after Texas likely passes Thursday",
                    "what_if_they_fail": "Illinois's 57-55 preemption lead holds Friday, handing NHAA back-to-back statehouse sweeps ahead of NAIC's June plenary",
                    "why_now": "Wednesday May 26 afternoon - 24 hours before Texas's Senate vote and 48 hours before Illinois's floor vote",
                },
                "value_charge_flip": "illinois_coalition: coastal_distrust -> grounded_midwest_alliance_still_trailing_57_55",
                "active_opposition_and_clock": "Texas Senate Thu May 27 + Illinois House 57-Yes to 55-No deficit (Fri May 28) + St. Gallen Thu June 3.",
                "someone_behaves_badly": "Director Carla Mendez cuts sharply across Claire and Harold Bellamy ('Cut the Massachusetts victory tour short... sick to death of coastal panels handing Springfield press releases') before Claire strips Boston's letterhead cleanly.",
            },
            "core_problem": "Illinois currently trails 57-55 on preemption while Texas is poised to hand NHAA massive Thursday momentum.",
            "pressure_and_dilemma": "Win Carla Mendez's genuine partnership without lecturing her, accepting that Thursday's Austin loss will test all six undecided Illinois moderates overnight.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora monitors St. Gallen filings alongside the American legislative briefing."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire fires her compact stripping coastal branding to anchor Illinois cleanly on Cook County's $82,100 audit and Ferrara's uncropped page 261."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann refines the three-university European exchange terms ahead of Monday May 31."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's MIT-licensed open-source software removes every Boston fee objection for Illinois hospitals."},
            ],
            "who_knows_what": {
                "npc_carla_mendez": {
                    "knows": ["Illinois House preemption currently leads 57 Yes to 55 No with 6 undecided moderates", "Chicago CFO Derrick Lawson ran open-denominator-audit v1.0 for $82,100 zero-PII", "Julian Ferrara confirmed 13.8% shift-worker ER spikes on NEUP page 261"],
                    "falsely_believes": ["Texas might still narrow to a one- or two-vote margin Thursday"],
                    "hides": ["Genuine worry that an aggressive Austin sweep could spook suburban Illinois lawmakers"],
                    "must_not_know": ["That Texas will pass decisively 18-13 tomorrow afternoon"],
                    "nested_tom": ["Mendez respects Claire for absorbing her blunt rebuke without getting defensive or pulling Massachusetts rank"],
                },
            },
            "cause_and_effect": "Beat 292 Chicago $82,100 run & Texas warning -> Because Claire drops coastal ego when Carla Mendez snaps -> Mendez commits to put Derrick Lawson's $82,100 Cook County proof onto Springfield's floor Friday regardless of Austin.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carla_mendez",
                    "obvious_cliche_reaction": "Enthusiastically applauds Massachusetts's brave national leadership.",
                    "original_chosen_reaction": "Interrupts Claire and Bellamy sharply over coastal arrogance, lays out Illinois's real 57-55 deficit, and demands Boston's letterhead stay off Springfield's packet.",
                    "new_light_reframe": "Gives Illinois a crisp, independent regulatory voice who refuses to be anyone's sidekick.",
                    "voice_fingerprint_check": "Sharp Midwest regulator cadence ('Drop Boston's letterhead off the packet, put Derrick Lawson beside me in Springfield').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet appreciation watching Claire apply New Hampshire's Concord Clause humility effortlessly under live fire.",
                    "whole_life_pressure": "Waiting on tomorrow's 3:10 PM Texas Senate roll call while keeping his October 2028 Bern rail spotless.",
                    "sensory_perceptions": {"sight": "Green lamps reflecting off Copley rain glass and Claire's composed posture", "hearing": "Carla Mendez's brisk Chicago-inflected steel over speaker", "touch_and_kinesthetics": "Cool stone sill beneath his palms beside his Bern slip", "smell": "Old library oak and damp stone", "taste": "Clean afternoon air"},
                    "triggered_memories": ["Beat 169 watching Gordon Bates pick up his black pen once Massachusetts left Section One blank"],
                    "emotions": {"surface_emotion": "composed attentive stillness", "hidden_underlying_emotion": "braced awareness that tomorrow in Austin will hurt"},
                    "needs": ["Keep six full feet behind his public rail tomorrow as Texas votes"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact operating cleanly without territorial ego.",
                    "whole_life_pressure": "Getting Chicago's clean Illinois-letterhead packet to Derrick Lawson before midnight.",
                    "sensory_perceptions": {"sight": "Rachel highlighting $82,100 beside Martha Delgado's May 1 stability sheet", "hearing": "Mendez's crisp 'watch Texas at three tomorrow'", "touch_and_kinesthetics": "Warm wool cuff resting on open binder", "smell": "Library dust and wet pavement", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 202 surrendering utility-board turf cleanly onto Martha Delgado's DOI record"],
                    "emotions": {"surface_emotion": "steady litigator poise", "hidden_underlying_emotion": "taut focus knowing losing Illinois Friday would break NAIC"},
                    "needs": ["Strip every Massachusetts logo off Springfield's verification sheet tonight and prepare for Austin's Thursday fallout"],
                    "intentions": "Finalize Illinois's zero-PII dossier with Rachel and Delgado before evening.",
                    "internal_monologue": "Fifty-seven to fifty-five against us in Springfield before Austin even votes. Good thing Carla Mendez told us the truth instead of polite numbers.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; crisp satisfaction watching Claire honor local sovereignty instinctively.",
                    "whole_life_pressure": "Drafting Week Four of her Basel/Geneva seminar syllabus back at the Cambridge guesthouse tonight.",
                    "sensory_perceptions": {"sight": "Konrad sitting wholly unbothered six feet back beside NEUP's hardcover", "hearing": "Mendez's blunt Midwest voice cutting through coastal politeness", "touch_and_kinesthetics": "Notebook tucked neatly under her elbow", "smell": "Rain air through the annex doors", "taste": "Cool water"},
                    "triggered_memories": ["Beat 168 telling Claire and Nora to let New Hampshire hold the pen"],
                    "emotions": {"surface_emotion": "quiet sharp respect", "hidden_underlying_emotion": "sober anticipation of tomorrow's Texas floor vote"},
                    "needs": ["Stand beside Konrad and the team through Austin's Thursday roll call cleanly"],
                    "intentions": "Walk back across the river with Konrad and Nora for a quiet Cambridge evening before Thursday.",
                    "internal_monologue": "Fifty-seven to fifty-five in Illinois and Austin voting tomorrow. Real federalism does not hand out sweeps; you earn every single chamber.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_meredith_osullivan",
                    "entity_type": "human",
                    "unconscious_effects": "Cool, razor-focused Chicago corporate-litigation satisfaction knowing Austin's 18 votes are bolted down for Thursday.",
                    "whole_life_pressure": "Coordinating simultaneous Texas press releases and Thursday evening Illinois commuter-radio buys.",
                    "sensory_perceptions": {"sight": "Texas State Capitol pink granite glowing in hot Austin afternoon sun", "hearing": "Senator Dale Whitaker's chief of staff confirming 18 solid caucus votes", "touch_and_kinesthetics": "Slim leather portfolio resting cool against her forearm", "smell": "Warm Texas cedar and chilled hotel air", "taste": "Iced sparkling water"},
                    "triggered_memories": ["Beat 282 sitting stone-still in Rayburn Room 2123 while Julian Ferrara testified against her"],
                    "emotions": {"surface_emotion": "polished executive serenity", "hidden_underlying_emotion": "sharp competitive relish preparing to hand Massachusetts its first real legislative defeat"},
                    "needs": ["Lock an 18-13 Texas floor win Thursday afternoon and immediately hammer Springfield's 6 undecided moderates before Friday"],
                    "intentions": "Stand outside the Texas Senate gallery tomorrow at 3:00 PM and flood Illinois airwaves by 6:00 PM.",
                    "internal_monologue": "They won Harrisburg by two votes and won Washington on Julian's theatrics. Tomorrow afternoon Austin hands me eighteen to thirteen in broad daylight, and let us see if Carla Mendez holds Springfield after that.",
                    "offscreen_activity": "Confirms Senator Dale Whitaker's 18-vote Texas floor count and queues Thursday evening radio blitz targeting Illinois's 6 undecided moderates.",
                },
            ],
        },
        "screenplay_beat": {"script": s293},
        "player_handoff": {
            "active_dilemma": "Twenty-four hours later, Texas Senate Commerce Chair Dale Whitaker calls the live floor vote on NHAA's Algorithmic Commerce Safe Harbor Compact in Austin as Springfield watches closely.",
            "prompt": "How do you hold your quiet six-foot post inside Boston Public Library's Civic Annex at 3:10 PM Thursday, May 27 as Texas calls the roll?",
        },
    }))

    # =========================================================================
    # BEAT 294: Thu May 27, 2027 - 3:10 PM | Boston Public Library Civic Annex | "Eighteen to Thirteen in Austin"
    # =========================================================================
    p294 = (
        "Advancing twenty-four hours and fifty minutes to 3:10 PM Thursday, May twenty-seventh inside Boston Public "
        "Library's green-lamped Civic Annex as Texas's live public Senate webcast fills the oak table monitor, "
        "I keep my coat folded across my knees six full feet back along the cold stone windowsill beside my "
        "intact October 2028 Bern censure slip and NEUP hardcover without offering cheap reassurance while "
        "Claire Hargrove, Dr. Rachel Solis, Chief Examiner Martha Delgado, Dr. Miriam Hale, and Dr. Nora Lindholm "
        "watch Senator Dale Whitaker gavel NHAA's preemption bill straight through Austin eighteen to thirteen. "
        "When bitter shock hits the room and Meredith O'Sullivan's immediate national wire release lands right "
        "on top of Illinois Director Carla Mendez's frantic call, I speak one plain unpaid scholar's sentence "
        "from six feet behind my rail: observing that real federalism never hands anyone a fifty-state sweep, "
        "that Houston's seventy-nine-thousand-four-hundred-dollar record still stands unrefuted in daylight, and "
        "that losing Texas cleanly today only proves why Springfield tomorrow decides whether NAIC splits or holds."
    )
    s294 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON",
        "",
        "Green lamps frame the muted Austin webcast board flashing EIGHTEEN AYES, THIRTEEN NAYS. Silence hits oak hard as Claire, Rachel, Delgado, Miriam, and Nora stare at the red Texas gavel while Konrad sits six feet back on the stone sill. "
        + sc(
            layer="W",
            entity_type="group_or_faction",
            entity_id="fac_nhaa_preemption_coalition",
            magnitude=75,
            changes={
                "external_stance": "texas_senate_passes_algorithmic_commerce_safe_harbor_compact_18_to_13",
                "resources": "high_momentum_heading_into_friday_illinois_vote_and_naic_june_plenary",
            },
            cause="Texas Senate passes Meredith O'Sullivan's commercial trade-secret preemption statute 18-13 despite Houston's $79,400 proof",
        ),
        "",
        "RACHEL SOLIS",
        "Eighteen to thirteen! Luis Navarro handed Austin a certified seventy-nine-thousand-four-hundred-dollar zero-PII audit straight from a Houston safety-net hospital, zero HIPAA touched, and Senator Dale Whitaker did not lose ONE SINGLE CAUCUS VOTE! What is the point of open code if a legislature just shrugs past arithmetic and votes trade secrecy anyway?! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "emotional": "crisp_empirical_steel -> stung_bitter_legislative_shock",
                "knowledge_gained": "texas_passed_preemption_18_to_13_despite_houston_79400_dollar_proof",
            },
            cause="Texas passes NHAA preemption decisively 18-13, delivering the coalition's first major legislative defeat",
        ),
        "",
        "Claire's phone flashes red across oak; she taps speaker immediately as Commissioner Harold Bellamy and Illinois Director Carla Mendez break through simultaneously.",
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Take that Austin blow standing up, everyone! Meredith O'Sullivan already blasted every state capitol wire in America two minutes after Whitaker dropped the gavel: 'Texas Enacts Commercial Safe Harbor Model, Rebuke to Massachusetts Patchwork!' She just handed every trade lobbyist at NAIC's June plenary a real signed state statute to wave in my face!",
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "And my Springfield phone line is melting right now, Claire! Two of our six undecided suburban Illinois reps just called my deputy asking whether blocking preemption tomorrow makes Illinois look anti-employer next to Texas! O'Sullivan's radio spots hit Chicago and Peoria drive-time traffic in two hours! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carla_mendez",
            magnitude=25,
            changes={
                "emotional": "hard_eyed_pragmatic_readiness -> taut_under_fire_urgency",
            },
            cause="Texas's 18-13 victory immediately pressures Illinois's 6 undecided suburban moderates",
        ),
        "",
        "Silence steadies across the annex as Konrad speaks his single plain unpaid sentence from six feet behind the rail. Claire exhales sharp and cold, turning squarely back toward the speakerphone. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "steady_litigator_poise -> flinty_unbroken_counterpunch_resolve",
            },
            cause="Konrad's reminder that real federalism never sweeps fifty states grounds the room for Friday's Illinois firewall",
        ),
        "",
        "CLAIRE HARGROVE",
        "Konrad is dead right from six feet back, Rachel: we are NOT living in a fairy tale where fifty states surrender to one spreadsheet! Texas voted commercial protection honestly on its own floor, and nobody in Boston pretends otherwise! Now look at what Austin did NOT erase: Luis Navarro's seventy-nine-thousand-four-hundred-dollar Houston proof is STILL true, Derrick Lawson's eighty-two-thousand-one-hundred-dollar Chicago proof is STILL true, and Julian Ferrara's thirteen-point-eight-percent ER surge is STILL printed in ink!",
        "",
        "MARTHA DELGADO",
        "Director Mendez, put Derrick Lawson straight into Springfield's morning hearing beside our zero-shock May first small-group stability file! Ask those two wavering Illinois suburban reps ONE blunt question: if Texas wants to let insurers hide sixty-five-dollar shift-worker copay traps behind trade secrecy, do Illinois nurses and families really want to pay Texas's emergency-room bill?!",
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Now THAT cuts straight through drive-time radio! Send me Julian Ferrara's uncropped page two-sixty-one formatted for every Illinois desk by eight AM! Tomorrow at one-thirty Eastern, Springfield answers Austin in daylight!",
    ])
    beats.append((p294, {
        "turn_metadata": {
            "beat_id": 294,
            "scene_title": "Eighteen to Thirteen in Austin",
            "location_id": "loc_boston_public_library_annex",
            "in_world_timestamp": "2027-05-27T15:10:00Z",
            "in_world_day_label": "Thursday, May 27, 2027 - 3:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "24 hours 50 minutes",
            "calendar_check": "Advances monotonically +24h 50m from Beat 293 (Wed May 26 2:20 PM) to Thu May 27 3:10 PM EDT.",
            "why_cut_here": "Executes an authentic, unretconned legislative defeat (Texas passes NHAA preemption 18-13!), proving real-world American political friction and raising white-knuckle stakes for Friday's Illinois vote and NAIC's June plenary.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "O'Sullivan uses a genuine 18-13 Texas floor win to stampede Illinois's 6 undecided moderates before Friday while Claire and Carla Mendez fight to hold Springfield's line",
                    "what_if_they_fail": "Illinois falls tomorrow, giving NHAA back-to-back state preemption wins that shatter NAIC's June Model Transparency Floor",
                    "why_now": "Thursday May 27 3:10 PM - minutes after Texas passes preemption 18-13 and 22 hours before Illinois calls roll",
                },
                "value_charge_flip": "us_legislative_momentum: rising -> slammed_by_real_texas_defeat",
                "active_opposition_and_clock": "Texas enacted 18-13 preemption statute + O'Sullivan's Chicago/Peoria drive-time radio blitz + Illinois Fri May 28 floor vote in 22 hours.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Texas genuinely enacted commercial trade-secret preemption 18-13 despite verified $79,400 open-source proof, handing NHAA live statutory momentum before Illinois votes tomorrow.",
            "pressure_and_dilemma": "Absorb a real political defeat without despair or cheap spin, reframing Friday's Illinois vote around Illinois hospital ER budgets and Cook County's $82,100 audit rather than coastal pride.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora watches Austin's defeat soberly while prepping Monday's European public consortium call."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Texas's 18-13 defeat intensifies Claire's multi-state verification drive straight onto Springfield's Friday floor."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann awaits Monday May 31's joint ETH/Basel/Six-University review ahead of St. Gallen June 3."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's sub-$85k toolkit cleared empirical testing ($79,400 TX / $82,100 IL) yet could not stop ideological votes in Austin, focusing all empirical leverage onto Illinois."},
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": ["Texas passed preemption 18-13 despite Houston's $79,400 proof", "O'Sullivan is hitting Chicago/Peoria airwaves ahead of Friday's Illinois vote"],
                    "falsely_believes": ["Briefly fears empirical math might fail in Springfield just like Austin"],
                    "hides": ["Sharp personal sting seeing her 72-hour open-source sprint brushed aside in Austin"],
                    "must_not_know": ["That Illinois's suburban moderates will actually break 64-51 against preemption tomorrow"],
                    "nested_tom": ["Rachel hears in Konrad's single calm sentence that losing one state cleanly is the price of honest democratic fights"],
                },
            },
            "cause_and_effect": "Beat 293 Texas floor countdown -> Because Texas passes NHAA's Safe Harbor Compact 18-13 -> O'Sullivan immediately hammers Illinois's 6 undecided moderates, forcing Mendez, Lawson, and Delgado to turn Friday's Springfield vote into a referendum on Cook County ER costs.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Shrugs heroically and announces they did not need Texas anyway.",
                    "original_chosen_reaction": "Breaks out in real stung disbelief ('What is the point of open code if a legislature just shrugs past arithmetic?!'), letting the Texas defeat actually land with weight.",
                    "new_light_reframe": "Honors real institutional setbacks instead of minimizing them.",
                    "voice_fingerprint_check": "Raw empirical-builder frustration ('did not lose ONE SINGLE CAUCUS VOTE!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded European realism; losing Texas 18-13 feels truer than any spotless fantasy sweep.",
                    "whole_life_pressure": "Waiting on Friday's Illinois vote before driving north with Miriam to Route 12 tomorrow night.",
                    "sensory_perceptions": {"sight": "Red 18-13 Austin tally glowing on the laptop beside green library lamps", "hearing": "Rachel's sharp exhale and Bellamy's gravelly radio warning", "touch_and_kinesthetics": "Intact Bern slip resting flat in his jacket pocket", "smell": "Library timber and rain-cool air", "taste": "Clean air"},
                    "triggered_memories": ["Beat 248 Commonwealth Metro lawfully keeping Northstar reminding everyone real institutions split"],
                    "emotions": {"surface_emotion": "grave unhurried clarity", "hidden_underlying_emotion": "sober respect for how hard Illinois will have to fight tomorrow"},
                    "needs": ["Keep six feet behind his unpaid rail without steering Massachusetts or Illinois officials"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard stung by Austin's political wall yet hardening for Illinois.",
                    "whole_life_pressure": "Formatting Julian Ferrara's page 261 alongside Derrick Lawson's $82,100 Cook County proof before 8:00 AM.",
                    "sensory_perceptions": {"sight": "Houston's $79,400 printout sitting useless beside Austin's red tally", "hearing": "Martha Delgado cutting straight to Illinois hospital ER bills", "touch_and_kinesthetics": "Warm pen rolling steady between her fingers", "smell": "Paper and cooling tea", "taste": "Bitter black coffee"},
                    "triggered_memories": ["Beat 88 watching her Q4 bonus freeze before Claire overrode it"],
                    "emotions": {"surface_emotion": "bruised fierce focus", "hidden_underlying_emotion": "determination not to let Austin's defeat demoralize Chicago tomorrow"},
                    "needs": ["Send Carla Mendez a razor-clean two-page Illinois desk brief before sunrise"],
                    "intentions": "Pair Cook County's $82,100 log with Ferrara's 13.8% ER page for every Springfield desk.",
                    "internal_monologue": "Texas shrugged past seventy-nine thousand four hundred. Fine. Let Austin live with what it passed, and let Illinois see what hidden copays actually do to Chicago emergency rooms.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; sober appreciation for Konrad's grounded honesty about democratic federalism.",
                    "whole_life_pressure": "Packing up Cambridge notes tomorrow right after Illinois votes so they can drive home to Route 12.",
                    "sensory_perceptions": {"sight": "Rachel's shoulders squaring back up after Claire meets her frustration plainly", "hearing": "Carla Mendez locking onto Martha Delgado's ER question", "touch_and_kinesthetics": "Warm linen sleeve resting beside Konrad's coat six feet back", "smell": "Old cedar tables", "taste": "Cool water"},
                    "triggered_memories": ["Beat 1's ninety-ten observation: free rooms mean people genuinely choose differently"],
                    "emotions": {"surface_emotion": "steady unshaken poise", "hidden_underlying_emotion": "quiet pride watching the room absorb a genuine loss without panicking"},
                    "needs": ["Stand beside the team tomorrow at 1:45 PM as Springfield calls the roll"],
                    "intentions": "Watch Illinois's floor vote cleanly tomorrow before returning to Vermont.",
                    "internal_monologue": "Eighteen to thirteen in Texas. Nobody promised a clean sweep across fifty states. Tomorrow Springfield shows whether honest proof still moves a split room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_derrick_lawson",
                    "entity_type": "human",
                    "unconscious_effects": "Protective safety-net CFO resolve guarding Cook County's working-adult shift workers from hidden $65 copay walls.",
                    "whole_life_pressure": "Catching the 6:15 AM Amtrak from Chicago Union Station down to Springfield with his audited $82,100 binder.",
                    "sensory_perceptions": {"sight": "West Side Medical Center evening shift nurses crossing the rainy courtyard", "hearing": "Local radio already running NHAA's Texas Safe Harbor spot", "touch_and_kinesthetics": "Thick green audit binder strapped tight in his leather bag", "smell": "Hospital disinfectant and rain", "taste": "Black cafeteria coffee"},
                    "triggered_memories": ["Quarter Four hypertension readmissions packing his West Side ER bays"],
                    "emotions": {"surface_emotion": "weathered pragmatic grit", "hidden_underlying_emotion": "quiet anger hearing Texas ads tell Chicago hospitals what compliance costs"},
                    "needs": ["Put his real $82,100 audit straight onto Springfield's witness record beside Carla Mendez tomorrow morning"],
                    "intentions": "Testify cleanly alongside Director Carla Mendez before Illinois's midday floor vote.",
                    "internal_monologue": "Austin can vote whatever it likes. Nobody on Chicago radio gets to tell my nurses open reporting costs two million when I ran it yesterday for eighty-two thousand.",
                    "offscreen_activity": "Packs West Side Safety-Net Medical Center's $82,100 zero-PII audit binder for the early morning train to Springfield.",
                },
            ],
        },
        "screenplay_beat": {"script": s294},
        "player_handoff": {
            "active_dilemma": "After Texas's real 18-13 defeat and O'Sullivan's overnight radio blitz across Chicago and Peoria, Friday's Illinois House floor vote becomes the hinge for NAIC's June Plenary.",
            "prompt": "How do you watch Friday afternoon's 1:45 PM Illinois floor vote unfold from behind your six-foot public rail at Boston Public Library?",
        },
    }))

    # =========================================================================
    # BEAT 295: Fri May 28, 2027 - 1:45 PM | Boston Public Library Civic Annex | "Sixty-Four to Fifty-One in Springfield"
    # =========================================================================
    p295 = (
        "Advancing twenty-two hours and thirty-five minutes to bright Friday afternoon at 1:45 PM, May twenty-eighth "
        "inside Boston Public Library's green-lamped Civic Annex as Illinois's live Springfield House chamber "
        "tally closes on screen, I sit completely silent six full feet back along the stone windowsill beside "
        "my intact October 2028 Bern censure slip and NEUP hardcover (zero state lobbying or insurance advice "
        "spoken). Watching Chicago CFO Derrick Lawson's eighty-two-thousand-one-hundred-dollar zero-PII proof "
        "and Julian Ferrara's uncropped thirteen-point-eight-percent ER page carry Illinois sixty-four Nays to "
        "fifty-one Ayes right in the teeth of Texas's eighteen-to-thirteen wave, I stay still as Illinois "
        "Director Carla Mendez dials live from Springfield's granite rotunda beside Commissioner Harold Bellamy "
        "and confronts Meredith O'Sullivan's immediate pivot straight onto NAIC's June seventeenth plenary."
    )
    s295 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON",
        "",
        "Bright Friday sun strikes green lamps as Springfield's House board locks crimson and emerald: FIFTY-ONE AYES, SIXTY-FOUR NAYS! Seconds later, Springfield's rotunda rings crisp over speakerphone beside Claire, Rachel, Delgado, Miriam, and Nora while Konrad sits six feet back. "
        + sc(
            layer="W",
            entity_type="group_or_faction",
            entity_id="fac_naic_open_actuarial_coalition",
            magnitude=75,
            changes={
                "cohesion": "bipartisan_illinois_64_to_51_preemption_defeat_anchors_midwest_wing",
                "external_stance": "one_state_lost_tx_one_state_won_il_heading_straight_into_naic_june_17_plenary",
            },
            cause="Illinois House defeats NHAA preemption 64-51 using Chicago's $82,100 open-source audit and Ferrara's uncropped ER proof",
        ),
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Sixty-four Nays to fifty-one Ayes in Springfield, everyone! Every single one of our six undecided suburban moderates AND three downstate fiscal conservatives broke straight off NHAA's radio script the second West Side CFO Derrick Lawson laid his certified EIGHTY-TWO-THOUSAND-ONE-HUNDRED-DOLLAR zero-PII run beside Julian Ferrara's uncropped page two-sixty-one! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Rachel's free open-source <$85k zero-PII audit toolkit breaks NHAA's compliance-cost myth on Illinois's floor",
        ),
        "Nobody in Illinois bought Texas's commercial blackout once Derrick asked live on chamber audio why Chicago emergency nurses should subsidize hidden sixty-five-dollar shift-worker copays! Wait before anyone opens sparkling cider, though: Meredith O'Sullivan caught me right outside the chamber doors ninety seconds ago smiling like she still holds the high cards!",
        "",
        "CLAIRE HARGROVE",
        "Let me guess, Carla: she reminded you Texas ACTUALLY PASSED eighteen to thirteen yesterday, and Texas's insurance delegation is bringing a Texas-style 'Commercial Safe Harbor' floor substitute straight onto NAIC's fifty-state JUNE SEVENTEENTH PLENARY! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Claire locks Illinois's 64-51 hold straight into Massachusetts's multi-state NAIC June 17 Plenary campaign",
        ),
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Word for word, Claire! O'Sullivan literally told me Pennsylvania and Illinois are nice regional footnotes while Texas gives twenty-plus commercial states legal cover to gut Harold's Model Floor at NAIC on June seventeenth! Hear my binding nineteen-year Midwest commitment right onto this open record, Harold, Martha, Claire, and Dr. Solis, zero consulting touching Mr. Lindner's intact October 2028 wall: "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_bipartisan_floor_parity_lock",
            trigger_id="trg_naic_bipartisan_floor_parity_lock",
            targets=["npc_carla_mendez"],
            magnitude=75,
            changes={
                "name": "The Bipartisan Floor Parity Lock",
                "activation_status": "active",
                "condition": "Whenever NHAA or Texas commercial trade-secret preemption sponsors lobby NAIC's June 17 Plenary to adopt a weak voluntary safe harbor modeled on Texas's May 27 statute to neutralize Illinois's and Pennsylvania's rejection, Illinois Insurance Director Carla Mendez's nineteen-year Midwest regulatory independence compels her to co-anchor a binding NAIC Zero-PII Model Floor alongside Commissioner Harold Bellamy and Massachusetts's Martha Delgado requiring sub-$85,000 open-source denominator auditing across adopting states.",
                "exceptions": [
                    "Strictly barred from touching individual HIPAA patient medical charts; audits zero-PII aggregate denominators only",
                    "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028",
                    "Suspended if Dr. Rachel Solis's open-source pipeline fails independent Cook County or Midwest safety-net audit verification before June 17",
                ],
                "hard_invariants": [
                    "Director Carla Mendez acts strictly under lawful Illinois Department of Insurance authority",
                    "Cannot be dissolved until NAIC's June 17 Plenary casts its final roll-call vote on the Model Zero-PII Aggregate Transparency Floor",
                ],
                "intensity_driver": "texas_may_27_18_to_13_preemption_law_vs_illinois_64_to_51_hold_heading_into_naic_june_17_plenary",
                "cooldown_or_timer_hours": 480.0,
            },
            cause="Illinois's 64-51 victory against Texas's 18-13 momentum binds Carla Mendez to co-anchor NAIC's June 17 Zero-PII Model Floor",
        ),
        "Whenever Texas sponsors try to sell NAIC a fake trade-secret safe harbor on June seventeenth, Illinois co-chairs your binding Zero-PII Model Floor straight alongside Pennsylvania and Massachusetts, backed by Chicago's sub-eighty-five-thousand open-source audit!",
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Welcome to the front row, Carla! One state lost honestly in Texas, one huge Midwest state won sixty-four to fifty-one in Illinois, and twenty days until NAIC's fifty-state plenary settles the whole map! Drive home to Vermont tonight, Dr. Hale, Konrad, and Nora; Monday belongs to Zurich's six hundred thousand francs and St. Gallen!",
        "",
        "RACHEL SOLIS",
        "Sixty-four to fifty-one off eighty-two thousand one hundred dollars! Thank you, Derrick Lawson and Director Mendez; Texas hurt yesterday, and today Cook County just saved the June table!",
    ])
    beats.append((p295, {
        "turn_metadata": {
            "beat_id": 295,
            "scene_title": "Sixty-Four to Fifty-One in Springfield",
            "location_id": "loc_boston_public_library_annex",
            "in_world_timestamp": "2027-05-28T13:45:00Z",
            "in_world_day_label": "Friday, May 28, 2027 - 1:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "22 hours 35 minutes",
            "calendar_check": "Advances monotonically +22h 35m from Beat 294 (Thu May 27 3:10 PM) to Fri May 28 1:45 PM EDT.",
            "why_cut_here": "Delivers the hard-fought Illinois 64-51 midpoint victory off Chicago's $82,100 open-source run and plants Season 5 Act III Trigger #1 (`trg_naic_bipartisan_floor_parity_lock` on Director Carla Mendez) aimed straight at NAIC's June 17 Plenary!",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Carla Mendez and Derrick Lawson must flip Illinois's 57-55 preemption lead in the teeth of Texas's 18-13 win and lock a bipartisan Midwest wall ahead of NAIC's June 17 Plenary",
                    "what_if_they_fail": "NHAA sweeps both states and steamrolls NAIC's June 17 Plenary unopposed",
                    "why_now": "Friday May 28 1:45 PM - final Illinois House roll call 22 hours after Austin passed preemption",
                },
                "value_charge_flip": "national_actuarial_map: texas_domino_panic -> split_one_to_one_bipartisan_showdown_for_naic_june_17",
                "active_opposition_and_clock": "Texas's enacted 18-13 statute + O'Sullivan's NAIC June 17 Texas Safe Harbor substitute (20 days) + St. Gallen Thu June 3.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding Illinois 64-51 stops NHAA's sweep, yet Texas's genuine 18-13 statute still hands O'Sullivan a live commercial Safe Harbor template for NAIC's June 17 fifty-state plenary.",
            "pressure_and_dilemma": "Turn Illinois's win into a binding bipartisan Midwest-Northeast alliance under Director Carla Mendez while pivoting immediately back to Europe's St. Gallen and 600,000 CHF clocks.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares to return north to Vermont ahead of Monday's European public consortium bridge."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire anchors Illinois's 64-51 win directly onto NAIC's June 17 fifty-state campaign."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann awaits Monday May 31's joint ETH/Basel/Six-University review ahead of St. Gallen June 3."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's open-source <$85k pipeline breaks O'Sullivan's compliance-cost myth in Springfield via Cook County's $82,100 audit."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "firing", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Newly planted on Illinois Director Carla Mendez, binding Midwest regulatory sovereignty directly onto NAIC's June 17 Zero-PII Model Floor."},
            ],
            "who_knows_what": {
                "npc_carla_mendez": {
                    "knows": ["Illinois defeated preemption 64-51 after all 6 undecided suburban moderates and 3 downstate conservatives broke off NHAA", "Meredith O'Sullivan is bringing a Texas Safe Harbor substitute straight onto NAIC's June 17 Plenary"],
                    "falsely_believes": ["NAIC's fifty-state plenary whip count will break cleanly in favor of Illinois and Pennsylvania once Chicago's $82,100 log circulates"],
                    "hides": ["Exhilaration mixed with sharp awareness of how close June 17 will be"],
                    "must_not_know": ["That NAIC's early June whip count will deadlock 23-22 with 5 undecided swing states"],
                    "nested_tom": ["Mendez knows O'Sullivan respects Illinois's fight and intends to test Midwest resolve directly on June 17"],
                },
            },
            "cause_and_effect": "Beat 294 Texas 18-13 defeat -> Because Derrick Lawson and Carla Mendez put Chicago's $82,100 zero-PII run and Ferrara's 13.8% ER page onto Springfield's floor -> Illinois rejects preemption 64-51 and Carla Mendez binds trg_naic_bipartisan_floor_parity_lock ahead of NAIC's June 17 Plenary.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carla_mendez",
                    "obvious_cliche_reaction": "Declares total national victory and forgets about Texas.",
                    "original_chosen_reaction": "Celebrates 64-51 crisply and immediately warns Boston that O'Sullivan walked out of Springfield smiling because Texas's 18-13 statute arms twenty-plus states for NAIC June 17.",
                    "new_light_reframe": "Locks a realistic, high-stakes 1-1 split launching directly toward Chunk 22's Series Finale plenary.",
                    "voice_fingerprint_check": "Unsentimental Midwest commissioner cadence ('Wait before anyone opens sparkling cider, though: Meredith O'Sullivan caught me right outside the chamber doors smiling').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, deep satisfaction watching a genuine 1-1 federalist split prove honest open craft holds real ground without fantasy sweeps.",
                    "whole_life_pressure": "Driving north up Interstate 89 to Route 12 tonight with Miriam and Nora ahead of Monday's European consortium call.",
                    "sensory_perceptions": {"sight": "Rachel's relief breaking across the oak table beside Springfield's 64-51 green tally", "hearing": "Carla Mendez pledging Illinois straight onto NAIC's June 17 floor", "touch_and_kinesthetics": "Warm sunlight across his wool sleeve on the stone sill", "smell": "Old library oak and May air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 276 PA's 26-24 margin showing every real vote is won inch by inch"],
                    "emotions": {"surface_emotion": "austere steady poise", "hidden_underlying_emotion": "warm pride watching Rachel Solis's open-source craft vindicated in Chicago"},
                    "needs": ["Drive north cleanly with Miriam and Nora and rest before Monday's Zurich consortium bridge"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard humming with fierce, hard-earned vindication after Thursday's Texas sting.",
                    "whole_life_pressure": "Preparing Cook County and Baystate comparative slides for NAIC's June 17 plenary packet.",
                    "sensory_perceptions": {"sight": "51 Ayes, 64 Nays shining on her laptop screen", "hearing": "Carla Mendez naming Derrick Lawson's $82,100 audit", "touch_and_kinesthetics": "Fingers uncurling off her pen with genuine ease", "smell": "Warm coffee and paper", "taste": "Clean mint"},
                    "triggered_memories": ["Beat 294 twenty-two hours ago staring bitterly at Texas's 18-13 tally"],
                    "emotions": {"surface_emotion": "bright unguarded vindication", "hidden_underlying_emotion": "sober respect knowing June 17 will still be a razor-thin fight"},
                    "needs": ["Support Carla Mendez, Harold Bellamy, and Claire across the next three weeks into NAIC"],
                    "intentions": "Package open-denominator-audit v1.1 with Cook County's live benchmark log.",
                    "internal_monologue": "Austin shrugged past math yesterday, and Springfield just blew preemption out of the water sixty-four to fifty-one on eighty-two thousand one hundred dollars. Worth every sleepless hour.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, grounded appreciation watching Texas's real loss and Illinois's real win settle into honest proportion.",
                    "whole_life_pressure": "Driving north to Route 12 tonight to draft her Basel/Geneva seminar syllabus and enjoy one quiet May weekend.",
                    "sensory_perceptions": {"sight": "Konrad's quiet nod from the stone sill beside his intact Bern slip", "hearing": "Bellamy welcoming Illinois to the front row", "touch_and_kinesthetics": "Satchel warm against her knee", "smell": "Spring breeze off Copley Square", "taste": "Clean afternoon air"},
                    "triggered_memories": ["Beat 271 answering Simone Deschamps on why honest rooms never hide hard ceilings"],
                    "emotions": {"surface_emotion": "warm luminous calm", "hidden_underlying_emotion": "deep eagerness for one quiet Vermont night beside Konrad before Europe's St. Gallen week"},
                    "needs": ["Ride home up Interstate 89 beside Konrad and leave both continents outside the cabin door tonight"],
                    "intentions": "Head north with Konrad and Nora as soon as Boston's call closes.",
                    "internal_monologue": "One state lost honestly, one huge Midwest state held on open code, and now Monday brings Zurich's six hundred thousand francs. Let us go home to Vermont tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_rectorate_payroll_shield pulling taut six days ahead of St. Gallen's June 3 stay hearing.",
                    "whole_life_pressure": "Preparing Zurich's open-methodology exchange budget for Monday May 31's joint call with ETH, Basel, and Six-University.",
                    "sensory_perceptions": {"sight": "Late Zurich evening shadows over Limmat bridges", "hearing": "Quiet chime of ETH Vice-Rector Andreas Hofer's draft charter email", "touch_and_kinesthetics": "Six PhD fellows' payroll folders stacked neat under one palm", "smell": "Swiss pine desk polish and black tea", "taste": "Dry herbal tea"},
                    "triggered_memories": ["Beat 287 holding build hash v2.4-HR-138 up to the Bern camera"],
                    "emotions": {"surface_emotion": "weathered academic grit", "hidden_underlying_emotion": "sharp dread over what happens if St. Gallen stalls past June 15"},
                    "needs": ["Win ETH, Basel, and Six-University onto a clean 600,000 CHF public exchange Monday without private bailouts"],
                    "intentions": "Review Vice-Rector Hofer's governance terms over the weekend ahead of Monday 10:30 AM EDT.",
                    "internal_monologue": "ETH wants clean multi-university governance, Amherst has its own two deferred students, and St. Gallen sits six days away. Nobody rescues Zurich for free; we build it clean Monday.",
                    "offscreen_activity": "Reviews ETH Vice-Rector Dr. Andreas Hofer's strict public-consortium governance terms ahead of Monday's transatlantic bridge.",
                },
            ],
        },
        "screenplay_beat": {"script": s295},
        "player_handoff": {
            "active_dilemma": "After a bruising 1-1 week across Austin (18-13 loss) and Springfield (64-51 win), you drive north to your Route 12 cedar cabin with Miriam ahead of Europe's St. Gallen and 600,000 CHF week.",
            "prompt": "How do you spend Friday night, May 28 at 10:20 PM back inside your quiet Route 12 cedar cabin with Dr. Miriam Hale?",
        },
    }))

    # =========================================================================
    # BEAT 296: Fri May 28, 2027 - 10:20 PM | Route 12 Cabin | "One State Lost, One State Held"
    # =========================================================================
    p296 = (
        "Advancing eight hours and thirty-five minutes north up green Interstate Eighty-Nine into a warm, "
        "cricket-filled Friday night at 10:20 PM, May twenty-eighth inside our Route 12 cedar cabin, I set two "
        "glasses of cold water beside Beat Sixteen's creased white index card, NEUP's clothbound hardcover, "
        "and my intact October 2028 Bern censure slip (sixteen and a half honest months still untouched, "
        "permanent Alder Ridge campus ban honored to the foot, one hundred percent pre-October-2028 royalties "
        "escrowed). Sitting quietly beside wholly trigger-free Dr. Miriam Hale as she caps her fountain pen "
        "over her drafted Basel-Geneva European Civic-Anthropology syllabus beside the two flattened shipping "
        "cartons, I tell her softly that losing Texas honestly and holding Illinois sixty-four to fifty-one "
        "felt truer than any spotless triumph, and gather her smoothly into my arms when she sets her syllabus "
        "aside under the low amber lamp."
    )
    s296 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Spring crickets murmur beyond open casements. Amber light warms Miriam's drafted Basel-Geneva syllabus beside Beat Sixteen's card and Konrad's intact Bern slip as she caps her pen and steps into his reach. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_may_28_amber_lamp_with_cricket_night_air_through_open_sash",
                "atmosphere": "grounded_post_springfield_tenderness_beside_drafted_european_syllabus",
            },
            cause="Konrad and Miriam return to Vermont after the bruised Texas-loss and Illinois-win week",
        ),
        "",
        "MIRIAM",
        "Week One through Week Eight of my Basel-Geneva European Civic-Anthropology syllabus drafted clean in ink, Konrad, starting with June 2026 Stowe and ending with Cook County's eighty-two-thousand-one-hundred-dollar open audit! Look how honest this week actually turned out: Texas passed preemption eighteen to thirteen right in front of Houston's math, Illinois held sixty-four to fifty-one in the teeth of O'Sullivan's radio blitz, and neither of us needed a fairy-tale sweep to know the work is real.",
        "Now close that syllabus folder cleanly beside my two flat cartons until Monday morning. Thirteen weeks until September first, and I am NOT spending one minute of this warm May night staring across an ocean while your hands are right here in front of me.",
        "",
        "She slides warm fingers cleanly inside his linen collar, guiding his mouth slowly onto hers with unhurried adult certainty. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "warm_luminous_calm -> deeply_warm_unhurried_intimacy",
                "physiological": "soft_even_breath_warming_against_konrads_lips",
                "knowledge_gained": "completed_first_eight_weeks_of_basel_geneva_autumn_seminar_syllabus",
            },
            cause="Wholly trigger-free Miriam sets aside work and distance anxieties to share unarmored intimacy with Konrad",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your lips linger warm across mine before you trace gently along the curve of my jaw and down the quiet hollow of my throat. Slip this dark cotton shirt cleanly off your shoulders so my palms can rest flush against your chest while spring wind moves through the valley pines outside.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Slide both warm hands smoothly beneath the light linen along my waist and ribs and draw me flush against you.",
        "",
        "Folded linen rests across the cedar bench as warm lamplight holds their closeness beside open starlit glass. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_steady_poise -> deeply_present_unarmored_warmth",
            },
            cause="Konrad meets Miriam completely open and present after returning from Boston's legislative week",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this May night. Seven and a half months from two secret coffees on a rainy ridge, and not one trick, score, or string left anywhere between us. Monday brings Zurich's six hundred thousand francs and St. Gallen's court; tonight belongs wholly to this room. Hold me close against you, kiss me slowly, and let Vermont keep watch until dawn.",
    ])
    beats.append((p296, {
        "turn_metadata": {
            "beat_id": 296,
            "scene_title": "One State Lost, One State Held",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-05-28T22:20:00Z",
            "in_world_day_label": "Friday, May 28, 2027 - 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 35 minutes",
            "calendar_check": "Advances monotonically +8h 35m from Beat 295 (Fri May 28 1:45 PM) to Fri May 28 10:20 PM EDT.",
            "why_cut_here": "Provides earned mid-chunk adult intimacy and emotional breath back in Vermont after the bruising Texas-loss / Illinois-win week before Monday May 31 launches Act III's European climax.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want an unhurried, wholly unarmored night home in Vermont honoring both the 1-1 American week and Miriam's real September syllabus",
                    "what_if_they_fail": "Letting transatlantic fatigue or pre-grieving September erode their ordinary summer nights",
                    "why_now": "Friday night May 28 after driving back from Boston and 60 hours before Monday's Zurich consortium bridge",
                },
                "value_charge_flip": "post_battle_fatigue: taut_legislative_adrenaline -> deeply_settled_present_belonging",
                "active_opposition_and_clock": "Mon May 31 ETH/Basel/Six-University 600k CHF consortium review + Thu June 3 St. Gallen stay hearing + June 15 Zurich payroll + June 17 NAIC Plenary.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding quiet joy inside a cabin where Miriam's Basel-Geneva seminar syllabus now sits inked beside two flattened shipping cartons.",
            "pressure_and_dilemma": "Savor thirteen honest Vermont summer weeks fully without shrinking Europe or rushing past the present room.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora rests in Montpelier ahead of Monday's 10:30 AM European consortium call."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire and Bellamy begin fifty-state NAIC June 17 Plenary whip outreach."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann prepares Zurich's Monday May 31 consortium pitch ahead of St. Gallen June 3."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel packages Cook County's $82,100 log for NAIC's June 17 Plenary binder."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "active_latent", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez mobilizes Midwest insurance commissioners behind the Zero-PII Model Floor."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Texas passed preemption 18-13 and Illinois blocked it 64-51", "Drafted Weeks 1-8 of her Basel/Geneva European Civic-Anthropology syllabus", "Monday May 31 launches Zurich's public consortium negotiation"],
                    "falsely_believes": ["St. Gallen's June 3 stay hearing will turn primarily on BaFin's 13.8% statistical proof"],
                    "hides": ["Nothing - wholly unguarded and open beside Konrad"],
                    "must_not_know": ["That Dieter Brandt is drafting a Swiss private-arbitration contract-breach ambush for St. Gallen"],
                    "nested_tom": ["Miriam knows Konrad honors every inch of her Basel syllabus without a flicker of possessiveness"],
                },
            },
            "cause_and_effect": "Beat 295 Illinois 64-51 hold -> Because they drive north leaving Boston's split week cleanly behind -> Miriam completes her Basel/Geneva syllabus draft and shares unhurried trigger-free closeness before Monday's European sprint.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Doubts her Europe choice because leaving feels sad.",
                    "original_chosen_reaction": "Shows Konrad her inked Weeks 1-8 European syllabus with clear-eyed pride, closes it cleanly beside the shipping cartons, and claims tonight wholeheartedly without mourning early.",
                    "new_light_reframe": "Reinforces her complete autonomous adulthood (zero triggers, zero regret, deep love).",
                    "voice_fingerprint_check": "Direct, unarmored warmth ('not spending one minute of this warm May night staring across an ocean while your hands are right here').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded peace watching Miriam build her European syllabus right beside Beat Sixteen's white index card.",
                    "whole_life_pressure": "Monday 10:30 AM Montpelier Reading Room transatlantic bridge on Zurich's 600,000 CHF public consortium.",
                    "sensory_perceptions": {"sight": "Miriam's inked syllabus resting beside NEUP's hardcover and his intact Bern slip", "hearing": "May crickets outside open cedar casements", "touch_and_kinesthetics": "Warm linen and Miriam's steady breath against his mouth", "smell": "Cedar wood and night pines", "taste": "Warmth of her lips"},
                    "triggered_memories": ["Beat 279 watching her sign Simone Deschamps's contract in bright Tuesday noon light"],
                    "emotions": {"surface_emotion": "warm unhurried presence", "hidden_underlying_emotion": "deep serene certainty that their bond holds cleanly across salt water"},
                    "needs": ["Hold onto this quiet Vermont weekend cleanly before Europe's St. Gallen week opens Monday"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; serene adult joy balancing her inked Basel syllabus with full physical presence tonight.",
                    "whole_life_pressure": "Finishing Weeks 9-12 of her syllabus next week while supporting Nora and Baumann through St. Gallen.",
                    "sensory_perceptions": {"sight": "Amber lamp glow warming pine beams and Konrad's unguarded face", "hearing": "Valley breeze and steady pulse beneath her palm", "touch_and_kinesthetics": "Konrad's warm hands steady along her waist and ribs", "smell": "Pine air and clean cotton", "taste": "Warm skin"},
                    "triggered_memories": ["Beat 289 refusing to hide the shipping cartons in the shed"],
                    "emotions": {"surface_emotion": "radiant unhurried tenderness", "hidden_underlying_emotion": "quiet wonder at how completely unrigged their life together feels"},
                    "needs": ["Rest wholly present with Konrad across the quiet Memorial Day weekend"],
                    "intentions": "Sleep close beside Konrad and wake unhurried into Vermont May.",
                    "internal_monologue": "One state lost honestly, one huge state held on clean code, eight weeks of Basel inked on pine, and not one hidden lever left anywhere in this cabin.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_dieter_brandt",
                    "entity_type": "human",
                    "unconscious_effects": "Icy Swiss corporate-litigation precision pivoting from Article 47 straight onto private contract arbitration law ahead of St. Gallen.",
                    "whole_life_pressure": "Filing Helvetia-Rhein's supplemental contract-breach stay brief with Presiding Judge Dr. Ursula Weber before Monday noon CEST.",
                    "sensory_perceptions": {"sight": "Zurich Bahnhofstrasse glass tower lights reflecting off rain", "hearing": "Quiet click of Swiss appellate counsel stapling Exhibit C", "touch_and_kinesthetics": "Heavy cream 2024 license contract under his cuff", "smell": "Leather upholstery and cold espresso", "taste": "Sharp ristretto"},
                    "triggered_memories": ["Beat 287 watching Baumann hold v2.4-HR-138 up to the camera and costing Zurich 2.4M CHF"],
                    "emotions": {"surface_emotion": "velvet commercial calm", "hidden_underlying_emotion": "cold determination to force a 90-day stay that starves ETH's bridge past June 15"},
                    "needs": ["Freeze Bern's unsealing via St. Gallen stay so FINMA and BaFin cannot compel consumer restitution"],
                    "intentions": "File the private non-publication breach brief Monday and prepare a fallback fine-only settlement proposal for FINMA/BaFin.",
                    "internal_monologue": "Baumann thinks academic IP beats Article Forty-Seven. Wait until Judge Weber reads Clause Nine of his own 2024 signed license agreement, and wait until ETH watches June fifteenth pass under stay.",
                    "offscreen_activity": "Finalizes Helvetia-Rhein's supplemental St. Gallen appellate brief claiming Zurich's build-hash upload violated a binding 2024 private arbitration and non-publication clause.",
                },
            ],
        },
        "screenplay_beat": {"script": s296},
        "player_handoff": {
            "active_dilemma": "After a quiet Vermont weekend, Monday May 31 opens the decisive European push: assembling 600,000 CHF strictly via public inter-university consortia before Zurich's June 15 cliff while St. Gallen looms three days away.",
            "prompt": "How do you transition across the weekend fade-to-black into Monday morning, May 31 at Montpelier Public Reading Room?",
        },
    }))

    return beats


def build_beats_297_to_300() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 297-300 (Mon May 31 -> Thu June 3 morning, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 297: Mon May 31, 2027 - 10:30 AM | Montpelier Public Reading Room | "The Public Consortium Ledger"
    # =========================================================================
    p297 = (
        "Cutting cleanly across a sixty-hour-and-ten-minute weekend fade-to-black into bright Monday morning at "
        "10:30 AM, May thirty-first inside Montpelier's sunlit municipal public reading room wholly off Alder Ridge "
        "campus grounds, I set openly bought Briggs dark Sumatran coffee with the store receipt face-up beside "
        "NEUP's clothbound hardcover and my intact October 2028 Bern censure slip (sixteen and a half honest "
        "months still untouched, one hundred percent pre-October-2028 NEUP royalties permanently locked in public "
        "U.S. open-data library escrow, zero private bailout or Swiss franc touching my name). Sitting silent "
        "two chairs back while Prof. Gert, Dr. Miriam Hale, and Dr. Nora Lindholm open the five-way transatlantic "
        "consortium bridge linking Zurich Rector Dr. Matthias Kopp, Chair Dr. Christoph Baumann, ETH Zurich "
        "Vice-Rector Dr. Andreas Hofer, Prof. Simone Deschamps in Basel, and Provost Carolyne Ostrowski in Amherst, "
        "I watch sharp institutional friction over Amherst's two deferred fellows and ETH's governance wall hammer "
        "out a wholly transparent six-hundred-thousand-franc public European exchange."
    )
    s297 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Bright late-May sun crosses municipal oak. Konrad sits silent two chairs back beside his intact Bern slip and NEUP hardcover as Miriam, Nora, and Prof. Gert open the five-way speaker bridge across Zurich, Basel, and Amherst. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_monday_may_31_morning_sun_across_montpelier_oak",
                "atmosphere": "taut_transatlantic_public_university_consortium_negotiation",
            },
            cause="Five public academic institutions convene to architect a zero-donor-string 600,000 CHF bridge ahead of June 15",
        ),
        "",
        "PROVOST CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "Let me put Amherst's red line onto this tape first so Dr. Lindholm does not repeat Tuesday's phone call! Two real Amherst doctoral fellows STILL sit honestly deferred until Autumn 2027 from February's nine-hundred-thousand-dollar pullout! Not ONE penny of Amherst domestic graduate aid crosses the Atlantic today! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=25,
            changes={
                "emotional": "firm_protective_provost_candor -> steady_principled_consortium_resolve",
            },
            cause="Ostrowski enforces strict separation between Amherst domestic student aid and European-partner public grant funds",
        ),
        "What Amherst CAN lawfully contribute is ONE HUNDRED TWENTY THOUSAND SWISS FRANCS strictly from our Six-University Consortium's dedicated European-Partner Open-Methodology Exchange fund, zero domestic student dollars touched, zero private bailout, and zero francs anywhere near Mr. Lindner's intact October 2028 wall!",
        "",
        "VICE-RECTOR DR. ANDREAS HOFER (OVER SPEAKER)",
        "And hear ETH Zurich's exact standard right beside Amherst, Rector Kopp and Dr. Baumann! ETH does NOT write charity checks to clean up another department's 2024 commercial contract! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_andreas_hofer",
            magnitude=50,
            changes={
                "emotional": "guarded_swiss_academic_skepticism -> crisp_conditional_consortium_commitment",
                "knowledge_gained": "basel_and_six_university_co_underwrite_european_open_methodology_exchange",
            },
            cause="ETH Vice-Rector Hofer sets strict open-governance and St. Gallen survival terms for 300,000 CHF public match",
        ),
        "We commit THREE HUNDRED THOUSAND SWISS FRANCS strictly from ETH's Public Open-Science Replication Reserve ONLY on two binding conditions: first, all six Zurich PhD fellows hold cross-border open-audit teaching posts published in daylight with zero donor hush strings; second, Zurich survives Helvetia-Rhein's St. Gallen stay hearing THIS THURSDAY, JUNE THIRD, so ETH funds never tie up inside frozen litigation!",
        "",
        "PROF. SIMONE DESCHAMPS (OVER SPEAKER)",
        "Basel and Geneva's Public Civic-Anthropology Seminar Consortium closes the final tranche cleanly, Andreas and Matthias: ONE HUNDRED EIGHTY THOUSAND SWISS FRANCS in public visiting methodology exchanges pairing Zurich's young economists straight alongside our post-charter European consent labs this autumn! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_simone_deschamps",
            magnitude=25,
            changes={
                "social_relational": "commits_180k_chf_basel_geneva_public_methodology_exchange_closing_zurich_600k_gap",
            },
            cause="Basel/Geneva public seminar consortium commits 180,000 CHF completing the exact 600,000 CHF public bridge",
        ),
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Three hundred thousand from ETH, one hundred eighty thousand from Basel-Geneva, one hundred twenty thousand from Six-University European exchange funds... EXACTLY SIX HUNDRED THOUSAND SWISS FRANCS! Paired with Sabine's one-point-eight million SNSF bridge, all eighteen innocent Zurich PhD fellows stay whole past June fifteenth without taking one private franc or touching Mr. Lindner's escrowed royalties! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_rectorate_payroll_shield",
            trigger_id="trg_zurich_rectorate_payroll_shield",
            targets=["npc_christoph_baumann"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Baumann locks conditional 600,000 CHF public inter-university consortium commitments contingent on defeating St. Gallen stay June 3",
        ),
        "",
        "NORA",
        "Fair rebuke earlier, Carolyne, and thank you for keeping every line spotless! Hear the catch clearly, everyone: Andreas Hofer just put ALL SIX HUNDRED THOUSAND FRANCS squarely on Thursday's St. Gallen gavel! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Nora aligns Zurich's 600,000 CHF public bridge directly onto defeating Helvetia-Rhein's June 3 St. Gallen stay appeal",
        ),
        "We drive back to Cambridge Wednesday afternoon to meet Sabine on St. Gallen's full appellate brief!",
    ])
    beats.append((p297, {
        "turn_metadata": {
            "beat_id": 297,
            "scene_title": "The Public Consortium Ledger",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-05-31T10:30:00Z",
            "in_world_day_label": "Monday, May 31, 2027 - 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "60 hours 10 minutes",
            "calendar_check": "Advances monotonically +60h 10m via crisp weekend FADE TO BLACK from Beat 296 (Fri May 28 10:20 PM) to Mon May 31 10:30 AM EDT (16:30 CEST in Switzerland).",
            "why_cut_here": "Assembles the exact 600,000 CHF strictly via transparent public inter-university open-science consortia (300k ETH + 180k Basel/Geneva + 120k Six-University European-partner fund, zero Amherst student dollars, zero Konrad money) while binding execution squarely onto Thursday June 3's St. Gallen stay ruling!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Baumann and Nora need ETH, Basel, and Six-University to underwrite 600,000 CHF of transparent public bridge funding ahead of June 15 without private bailouts or robbing Amherst's deferred fellows",
                    "what_if_they_fail": "Six innocent Zurich PhD fellows lose stipends June 15",
                    "why_now": "Monday May 31 - 3 days before St. Gallen's June 3 stay hearing and 15 days before Zurich's June 15 payroll cutoff",
                },
                "value_charge_flip": "zurich_600k_bridge: unfinanced_shortfall -> conditionally_assembled_hinging_on_st_gallen",
                "active_opposition_and_clock": "ETH's St. Gallen survival condition + Dieter Brandt's Thu June 3 stay hearing + June 15 Zurich payroll cutoff.",
                "someone_behaves_badly": "Provost Carolyne Ostrowski snaps firmly at Nora upfront ('so Dr. Lindholm does not repeat Tuesday's phone call!') and ETH Vice-Rector Andreas Hofer bluntly refuses to write charity checks for Zurich's 2024 sins before both commit on strict public terms.",
            },
            "core_problem": "Closing a 600,000 CHF public gap honestly requires three skeptical universities to lock governance terms that all evaporate if St. Gallen grants Helvetia-Rhein a stay on Thursday.",
            "pressure_and_dilemma": "Honor Amherst's two deferred fellows, ETH's governance rigor, and Konrad's untouched US royalty escrow simultaneously while winning St. Gallen outright on June 3.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora binds her Six-University provenance record straight onto Thursday's St. Gallen stay hearing so Zurich's 600,000 CHF public exchange clears."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire works NAIC swing commissioners ahead of June 17 Plenary."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann locks conditional 600,000 CHF public inter-university commitments (300k ETH + 180k Basel + 120k Six-University), still awaiting St. Gallen clearance to execute before June 15."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel updates open-denominator-audit with Houston and Chicago verification logs for NAIC."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "active_latent", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez builds Midwest commissioner coalition ahead of June 17."},
            ],
            "who_knows_what": {
                "npc_andreas_hofer": {
                    "knows": ["Zurich lost 2.4M CHF permanently and secured 1.8M CHF SNSF", "Basel commits 180k CHF and Six-University commits 120k CHF from European-partner funds", "St. Gallen hears Brandt's stay appeal Thu June 3"],
                    "falsely_believes": ["Brandt's St. Gallen appeal rests solely on Swiss Article 47 banking secrecy"],
                    "hides": ["Quiet respect for Christoph Baumann's courage despite his stern ETH tone"],
                    "must_not_know": ["That Brandt just filed a private-arbitration Clause 9 contract-breach brief targeting Zurich's 2024 license"],
                    "nested_tom": ["Hofer knows Rector Kopp and Baumann will only hold Zurich's faculty together if ETH's funds clear clean before June 15"],
                },
            },
            "cause_and_effect": "Beat 291 Miriam's European-partner exchange blueprint -> Because Ostrowski, Hofer, and Deschamps lock exact transparent public tranches totaling 600,000 CHF contingent on St. Gallen -> Thursday June 3 now determines BOTH Helvetia-Rhein's unsealing AND Zurich's 6 innocent PhD fellows' survival.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_andreas_hofer",
                    "obvious_cliche_reaction": "Immediately writes a warm unconditional rescue check for Zurich.",
                    "original_chosen_reaction": "Flatly declares ETH does not write charity checks for 2024 errors and binds ETH's 300,000 CHF strictly to open cross-border teaching posts and surviving Thursday's St. Gallen gavel.",
                    "new_light_reframe": "Fuses Zurich's payroll cliff and St. Gallen's legal showdown into one white-knuckle hinge.",
                    "voice_fingerprint_check": "Crisp Swiss university vice-rector cadence ('ETH does NOT write charity checks to clean up another department's 2024 commercial contract!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, austere pride watching three public universities assemble 600,000 CHF honestly without one private hush string or one dollar of his escrowed royalties.",
                    "whole_life_pressure": "Driving down to Cambridge Wednesday ahead of Thursday morning's St. Gallen video hearing at Kendall Square Consulate.",
                    "sensory_perceptions": {"sight": "Nora's apologetic nod toward Ostrowski's speaker line beside his intact Bern slip", "hearing": "Three exact public tranches adding to 600,000 CHF across two oceans", "touch_and_kinesthetics": "Warm porcelain mug beside folded hands two chairs back", "smell": "Briggs dark roast and cedar shelves", "taste": "Clean Sumatran coffee"},
                    "triggered_memories": ["Beat 222 signing his irrevocable 100% pre-Oct-2028 royalty escrow into public US open-data libraries"],
                    "emotions": {"surface_emotion": "composed observant stillness", "hidden_underlying_emotion": "deep satisfaction seeing honest institutions solve hard bills without heroics"},
                    "needs": ["Keep his October 2028 Bern rail spotless while traveling south to Cambridge Wednesday"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule locked squarely onto St. Gallen's Thursday docket.",
                    "whole_life_pressure": "Reviewing Dieter Brandt's full St. Gallen appellate brief the instant Geneva transmits it Wednesday.",
                    "sensory_perceptions": {"sight": "300k + 180k + 120k = 600k CHF inked bold in her notebook", "hearing": "Hofer tying ETH's 300k strictly to Thursday's St. Gallen gavel", "touch_and_kinesthetics": "Fountain pen clicking sharp", "smell": "Old bindings and fresh coffee", "taste": "Sharp espresso"},
                    "triggered_memories": ["Beat 291 Miriam pulling her back from snapping at Amherst"],
                    "emotions": {"surface_emotion": "focused humbled grit", "hidden_underlying_emotion": "intense urgency to crush Brandt's stay cleanly Thursday"},
                    "needs": ["Dissect Helvetia-Rhein's complete St. Gallen filing in Cambridge Wednesday at 2:15 PM"],
                    "intentions": "Drive south to Cambridge with Konrad and Miriam Wednesday ahead of Thursday's Consulate session.",
                    "internal_monologue": "Three hundred thousand ETH, one-eighty Basel, one-twenty Six-University, zero Amherst student aid touched. Everything now hangs on Judge Ursula Weber Thursday morning.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; warm admiration hearing Simone Deschamps fold Zurich's young fellows straight into Basel-Geneva's autumn consent labs.",
                    "whole_life_pressure": "Finishing Weeks 9-12 of her Basel/Geneva syllabus before Wednesday's drive to Cambridge.",
                    "sensory_perceptions": {"sight": "Konrad's calm profile beside NEUP's clothbound book", "hearing": "Simone Deschamps linking Zurich's fellows to her own autumn seminar", "touch_and_kinesthetics": "Notebook open beside her mug", "smell": "Spring pine breeze through open reading-room windows", "taste": "Warm dark Sumatran"},
                    "triggered_memories": ["Beat 258 Simone telling her Europe needs boots on the ground starting September 1"],
                    "emotions": {"surface_emotion": "serene bright clarity", "hidden_underlying_emotion": "growing excitement imagining teaching alongside Zurich's bridged fellows in Basel this autumn"},
                    "needs": ["Support Nora cleanly in Cambridge Wednesday and Thursday without neglecting her own summer prep"],
                    "intentions": "Travel to Cambridge Wednesday for St. Gallen's hearing prep.",
                    "internal_monologue": "Simone just folded Baumann's bridged fellows right into our Basel-Geneva autumn labs. No fairy tales, just public science catching its own people.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Austere Swiss-European governance rigor auditing Helvetia-Rhein's freshly docketed St. Gallen appellate brief.",
                    "whole_life_pressure": "Preparing her Geneva observer brief ahead of Wednesday 2:15 PM Cambridge prep and Thursday's St. Gallen hearing.",
                    "sensory_perceptions": {"sight": "St. Gallen electronic docket PDF flashing Exhibit C: 2024 License Clause Nine", "hearing": "Quiet Geneva ministry corridor outside her glass door", "touch_and_kinesthetics": "Red pen underlining 'Private Arbitration Non-Publication Covenant'", "smell": "Clean alpine rain and paper", "taste": "Dry mineral water"},
                    "triggered_memories": ["Beat 186 breaking Brussels 8-7 by stripping away commercial privacy screens"],
                    "emotions": {"surface_emotion": "icy judicial alertness", "hidden_underlying_emotion": "sharp respect for how clever Dieter Brandt's Clause 9 ambush actually is"},
                    "needs": ["Warn Baumann, Hofer, and Nora Wednesday afternoon about Brandt's Clause 9 contract-breach trap"],
                    "intentions": "Transmit Exhibit C and join Cambridge Public Library's 2:15 PM Wednesday prep call.",
                    "internal_monologue": "Brandt stopped arguing Article Forty-Seven alone and pulled Clause Nine out of Zurich's own 2024 contract. If he gets even a ninety-day stay, ETH's three hundred thousand lapses past June fifteenth.",
                    "offscreen_activity": "Downloads Helvetia-Rhein's newly filed St. Gallen Clause 9 contract-breach brief and prepares Wednesday's emergency legal briefing.",
                },
            ],
        },
        "screenplay_beat": {"script": s297},
        "player_handoff": {
            "active_dilemma": "Three public European consortia conditionally assembled Zurich's exact 600,000 CHF bridge, yet ETH's 300,000 CHF depends strictly on defeating Dieter Brandt's St. Gallen stay appeal on Thursday - and Brandt just filed a surprise Clause 9 contract-breach brief.",
            "prompt": "How do you attend Wednesday afternoon's 2:15 PM St. Gallen emergency prep session at Cambridge Public Library?",
        },
    }))

    # =========================================================================
    # BEAT 298: Wed June 2, 2027 - 2:15 PM | Cambridge Public Library | "Twenty Hours to St. Gallen"
    # =========================================================================
    p298 = (
        "Advancing fifty-one hours and forty-five minutes south to rain-bright Cambridge at 2:15 PM Wednesday, "
        "June second inside the municipal public reading room of Cambridge Public Library eighteen hours before "
        "St. Gallen Swiss Federal Administrative Court convenes, I sit cleanly two chairs back beside my intact "
        "October 2028 Bern censure slip (sixteen and a half honest months still untouched, zero Swiss consulting "
        "or fee) and NEUP's clothbound hardcover while Dr. Nora Lindholm and Dr. Miriam Hale open the conference "
        "speaker linking Dr. Sabine Hofstetter in Geneva, Dr. Christoph Baumann and ETH Vice-Rector Dr. Andreas "
        "Hofer in Zurich, and Prof. Gert in Montpelier. Listening stone-still as Sabine reads Dieter Brandt's "
        "brand-new Clause Nine private-arbitration stay brief and Hofer warns that even a ninety-day judicial "
        "freeze kills Zurich's June fifteenth payroll bridge, I stay strictly behind my rail as Nora and Gert "
        "find the public-law seam buried inside Swiss administrative precedent."
    )
    s298 = "\n".join([
        "INT. CAMBRIDGE PUBLIC LIBRARY READING ROOM - AFTERNOON",
        "",
        "June sun cuts across municipal oak. Konrad sits cleanly two chairs back beside his intact Bern slip as Nora spreads Helvetia-Rhein's crimson-tabbed St. Gallen appellate brief before Miriam while Sabine Hofstetter, Baumann, Andreas Hofer, and Prof. Gert ring live on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_public_library",
            magnitude=25,
            changes={
                "lighting": "bright_wednesday_june_2_afternoon_glare_over_cambridge_oak",
                "atmosphere": "high_tension_st_gallen_contract_breach_ambush_eighteen_hours_before_court",
            },
            cause="Dieter Brandt's surprise Clause 9 non-publication brief threatens both St. Gallen unsealing and ETH's 300k CHF bridge",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Eighteen hours until St. Gallen convenes, Cambridge and Zurich, so skip comfort and read Exhibit C of Dieter Brandt's supplemental brief! Brandt stopped claiming build hash v2.4-HR-one-three-eight is fake or falls under bank secrecy! Instead, he attached Clause Nine of Zurich's OWN signed 2024 commercial license agreement carrying a binding private arbitration and non-publication covenant! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "knowledge_gained": "brandt_invoked_clause_9_2024_private_arbitration_non_publication_covenant_seeking_90_day_stay",
            },
            cause="Brandt pivots from banking secrecy to claiming Zurich breached a private 2024 non-publication contract clause",
        ),
        "He is telling Presiding Judge Dr. Ursula Weber that Dr. Baumann committed an ultra vires contract breach on May twenty-first, demanding a routine NINETY-DAY ADMINISTRATIVE STAY while private commercial arbitrators rule on Clause Nine!",
        "",
        "VICE-RECTOR DR. ANDREAS HOFER (OVER SPEAKER)",
        "And hear the clock kill all six PhD fellows if Judge Weber grants even a routine ninety-day stay tomorrow morning, Christoph! ETH Zurich's public reserve charter FORBIDS disbursing three hundred thousand francs onto a department sitting under an active federal court stay! A ninety-day stay carries straight past JUNE FIFTEENTH payroll, leaving your six fellows unpaid on June sixteenth!",
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Damn Brandt's bloodless precision... he does not even need to win the merits in St. Gallen; a ninety-day procedural pause starves six students out of my hallway by June fifteenth! Clause Nine WAS in Martin Lindqvist's 2024 boilerplate, Sabine! How on earth does Bern answer a signed university contract tomorrow at eight-fifteen?",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Slow down in Zurich, Christoph, pension still permanently gone and still reading Swiss public-law footnotes better than commercial litigators! Check Bern's December fourth Beat One-Twenty unsealing right beside German BaFin's 2027 thirteen-point-eight-percent consumer-harm bulletin! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "knowledge_gained": "swiss_federal_administrative_law_voids_private_nda_clauses_shielding_cross_border_regulatory_harm",
            },
            cause="Prof. Gert identifies Swiss public-law supremacy voiding private non-publication clauses over active regulatory consumer harm",
        ),
        "Under Swiss Federal Administrative Procedure, a private commercial non-publication clause NEVER binds a federal regulatory commission once two independent public authorities already document active cross-border consumer harm! Clause Nine cannot gag a public university from authenticating software hashes matching an already-public Basel export manifest!",
        "",
        "NORA",
        "Exact surgical match, Arthur! Tomorrow morning at eight-fifteen inside Kendall Square Consulate, Dr. Claudia Steiner lays Basel's already-public December fourth manifest straight beside German BaFin's public thirteen-point-eight-percent harm curve AND Zurich's internal academic build hash v2.4-HR-one-three-eight! Judge Ursula Weber will have to rule in broad daylight whether private commercial clauses outrank Swiss public law!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Cleanest public-law blade we could hand Judge Weber, Nora. Sleep six real hours, Cambridge; eight-fifteen Eastern, fourteen-fifteen St. Gallen tomorrow decides BOTH Helvetia-Rhein's archive AND six innocent scholars' June fifteenth payroll!",
    ])
    beats.append((p298, {
        "turn_metadata": {
            "beat_id": 298,
            "scene_title": "Twenty Hours to St. Gallen",
            "location_id": "loc_cambridge_public_library",
            "in_world_timestamp": "2027-06-02T14:15:00Z",
            "in_world_day_label": "Wednesday, June 2, 2027 - 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "51 hours 45 minutes",
            "calendar_check": "Advances monotonically +51h 45m from Beat 297 (Mon May 31 10:30 AM) to Wed June 2 2:15 PM EDT (20:15 CEST in Switzerland).",
            "why_cut_here": "Drops Dieter Brandt's lethal Clause 9 private-arbitration stay trap 18 hours before St. Gallen, raising stakes because even a routine 90-day stay kills ETH's 300k CHF bridge past June 15!",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Brandt only needs a routine 90-day procedural stay under Clause 9 to starve Zurich's 6 PhD fellows past June 15 while Baumann, Steiner, and Nora must defeat the stay outright on Swiss public-law supremacy",
                    "what_if_they_fail": "ETH's 300,000 CHF freezes past June 15, six innocent Zurich fellows lose payroll, and BaFin/FINMA enforcement stalls",
                    "why_now": "Wednesday June 2 afternoon - 18 hours before Judge Ursula Weber opens St. Gallen's hearing",
                },
                "value_charge_flip": "st_gallen_outlook: confident_on_v24 -> acutely_threatened_by_clause_9_90_day_stay_trap",
                "active_opposition_and_clock": "Dieter Brandt's Clause 9 contract-breach brief + ETH's no-active-stay charter rule + Thu June 3 8:15 AM EDT St. Gallen hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Even without winning on the merits, a routine 90-day St. Gallen stay over Lindqvist's 2024 Clause 9 contract boilerplate kills ETH's 300,000 CHF before Zurich's June 15 payroll cliff.",
            "pressure_and_dilemma": "Convince austere Swiss Federal Administrative Judge Ursula Weber to reject a private commercial non-publication clause outright in one morning session without eroding Swiss commercial secrecy for the 6 clean scrubbed clients.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora aligns Basel's public Dec 4 manifest, German BaFin's 13.8% harm curve, and v2.4-HR-138 to defeat Brandt's Clause 9 stay."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire prepares early June NAIC swing-state briefings ahead of June 17 Plenary."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann's 600,000 CHF public bridge now hinges completely on defeating Brandt's 90-day stay tomorrow morning."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's open-source pipeline sits active across Midwest NAIC packets."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "active_latent", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez whips Midwest commissioners ahead of June 17."},
            ],
            "who_knows_what": {
                "npc_christoph_baumann": {
                    "knows": ["Brandt attached 2024 Clause 9 seeking a 90-day stay", "Even a 90-day stay blocks ETH's 300,000 CHF past June 15", "Prof. Gert's public-law supremacy argument pairs Basel's public manifest with BaFin's 13.8% harm proof"],
                    "falsely_believes": ["If St. Gallen denies the stay tomorrow, Helvetia-Rhein's fight ends immediately"],
                    "hides": ["Cold exhaustion carrying six students' rent on one judge's morning gavel"],
                    "must_not_know": ["That Brandt already has a quiet fine-only FINMA/BaFin settlement fallback ready if the stay fails"],
                    "nested_tom": ["Baumann realizes Brandt deliberately targeted June 15 rather than hoping to win on merits"],
                },
            },
            "cause_and_effect": "Beat 297 ETH conditional 300k CHF match -> Because Brandt files Clause 9 seeking a 90-day procedural stay that freezes ETH past June 15 -> Prof. Gert and Nora arm Bern Chair Steiner with Swiss public-law supremacy ahead of tomorrow's 8:15 AM St. Gallen hearing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_andreas_hofer",
                    "obvious_cliche_reaction": "Softens ETH's charter out of sympathy for the students.",
                    "original_chosen_reaction": "States bluntly that ETH's public charter legally forbids disbursing 300,000 CHF under an active federal stay, making tomorrow's ruling strictly binary.",
                    "new_light_reframe": "Maintains institutional realism and razor-sharp tension going into Beat 299.",
                    "voice_fingerprint_check": "Dry Swiss institutional realism ('FORBIDS disbursing three hundred thousand francs onto a department sitting under an active federal court stay').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition of Martin Lindqvist's 2024 boilerplate still reaching out from behind bars through Clause 9.",
                    "whole_life_pressure": "Eighteen hours until Kendall Square Swiss Consulate connects live to St. Gallen.",
                    "sensory_perceptions": {"sight": "Red-tabbed Exhibit C resting beside NEUP's clothbound book", "hearing": "Prof. Gert's dry Montpelier voice slicing straight through Clause 9", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip resting flat beside his folded hands", "smell": "Cambridge library paper and June sun", "taste": "Clean water"},
                    "triggered_memories": ["Beat 120 Dr. Annika Vogel authenticating Basel's notary hash against Zurich's doctored relay"],
                    "emotions": {"surface_emotion": "austere steady focus", "hidden_underlying_emotion": "quiet admiration for Arthur Gert's relentless unpaid mind"},
                    "needs": ["Hold his unpaid censured-scholar rail cleanly inside Kendall Square Consulate tomorrow at 8:15 AM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule sharpening onto St. Gallen's morning oral argument.",
                    "whole_life_pressure": "Printing clean cross-matched Basel Beat 120 + BaFin 13.8% + v2.4-HR-138 packets before 8:00 AM.",
                    "sensory_perceptions": {"sight": "Clause 9 highlighted beside Basel's public December 4 manifest", "hearing": "Sabine endorsing Arthur's public-law supremacy argument", "touch_and_kinesthetics": "Pen moving crisp across margin notes", "smell": "Library timber", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 287 watching Steiner verify v2.4-HR-138 in thirty seconds flat"],
                    "emotions": {"surface_emotion": "razor tactical readiness", "hidden_underlying_emotion": "fierce resolve to keep Baumann's six innocent fellows funded"},
                    "needs": ["Walk into Kendall Square Consulate at 8:00 AM armed strictly with public Swiss law and clean hashes"],
                    "intentions": "Sync final exhibits with Claudia Steiner and Christoph Baumann tonight.",
                    "internal_monologue": "Brandt tried to weaponize Martin Lindqvist's 2024 boilerplate to run out Zurich's June fifteenth clock. Tomorrow Judge Weber decides whether private NDAs outrank BaFin.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; sober poise sitting beside Konrad as Europe's judicial climax closes in.",
                    "whole_life_pressure": "Driving north to Vermont with Konrad straight after tomorrow's St. Gallen ruling.",
                    "sensory_perceptions": {"sight": "Konrad's steady silhouette two chairs back", "hearing": "Baumann's strained voice turning firm again after Gert speaks", "touch_and_kinesthetics": "Satchel resting by her chair", "smell": "Warm June air", "taste": "Clean tea"},
                    "triggered_memories": ["Beat 286 sitting inside Kendall Square Consulate two weeks ago"],
                    "emotions": {"surface_emotion": "quiet focused steadiness", "hidden_underlying_emotion": "deep pride in how cleanly Arthur, Nora, and Sabine work without shortcuts"},
                    "needs": ["Stand quietly beside Konrad tomorrow at Kendall Square Consulate"],
                    "intentions": "Share an early quiet dinner in Cambridge tonight so everyone sleeps before 8:15 AM.",
                    "internal_monologue": "Eighteen hours until St. Gallen rules on Clause Nine. One honest morning session settles both Helvetia-Rhein's archive and six young scholars' future.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_ursula_weber",
                    "entity_type": "human",
                    "unconscious_effects": "Thirty-year Swiss Federal Administrative Court rigor wholly immune to both corporate intimidation and activist rhetoric.",
                    "whole_life_pressure": "Finalizing her St. Gallen hearing bench notes for tomorrow's 14:15 CEST emergency stay session.",
                    "sensory_perceptions": {"sight": "Twin folders in St. Gallen chambers: Brandt's Clause 9 brief vs. Steiner's BaFin/v2.4-HR-138 record", "hearing": "Evening church bells across St. Gallen old town", "touch_and_kinesthetics": "Heavy steel fountain pen resting atop Swiss administrative statute book", "smell": "Old vellum and alpine dusk", "taste": "Black chamomile tea"},
                    "triggered_memories": ["Swiss Supreme Court administrative-law precedents refusing private gag clauses over public regulatory harm"],
                    "emotions": {"surface_emotion": "austere judicial detachment", "hidden_underlying_emotion": "sharp intolerance for parties using procedural stays to manufacture de facto victories"},
                    "needs": ["Test both Brandt's Clause 9 claim and Baumann's 2024 contract text with unsparing Swiss precision tomorrow"],
                    "intentions": "Convene St. Gallen's stay hearing promptly at 14:15 CEST Thursday and rule cleanly before afternoon recess.",
                    "internal_monologue": "Brandt wants ninety days off a private arbitration clause, and Zurich wants an immediate unsealing off a foreign regulator's bulletin. Tomorrow at fourteen-fifteen both sides answer my questions without speeches.",
                    "offscreen_activity": "Completes judicial bench review of Helvetia-Rhein's Clause 9 stay motion and Bern Docket 2028-09 ahead of Thursday's St. Gallen hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s298},
        "player_handoff": {
            "active_dilemma": "Eighteen hours later, Swiss Federal Administrative Court Presiding Judge Dr. Ursula Weber opens the live St. Gallen stay hearing with both Helvetia-Rhein's 2024 unsealing and Zurich's 600,000 CHF public bridge riding on her gavel.",
            "prompt": "How do you take your silent unpaid seat inside Kendall Square Swiss Consulate at 8:15 AM Thursday, June 3 as St. Gallen convenes?",
        },
    }))

    # =========================================================================
    # BEAT 299: Thu June 3, 2027 - 8:15 AM | Swiss Consulate Hearing Room (Cambridge) | "The St. Gallen Stay"
    # =========================================================================
    p299 = (
        "Advancing eighteen hours to crisp Thursday morning at 8:15 AM Eastern, June third (2:15 PM St. Gallen "
        "time) inside the pale-birch hearing room of the Swiss Consulate General in Kendall Square, I place my "
        "intact October 2028 Bern censure slip (sixteen and a half honest months still untouched, zero early "
        "commutation or Swiss franc sought) squarely beside Dr. Annika Vogel's December fourth provenance ruling "
        "and sit completely silent behind my unpaid censured-scholar rail beside Dr. Nora Lindholm and wholly "
        "trigger-free Dr. Miriam Hale. Watching Swiss Federal Administrative Court Presiding Judge Dr. Ursula "
        "Weber convene the live St. Gallen appellate bridge opposite Helvetia-Rhein Compliance Director Dieter "
        "Brandt, Bern Chair Dr. Claudia Steiner, Zurich Chair Dr. Christoph Baumann, and Geneva observer "
        "Dr. Sabine Hofstetter, I stay motionless as Judge Weber grills BOTH Brandt's Clause Nine brief AND "
        "Baumann's 2024 university signature with unsparing Swiss precision."
    )
    s299 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Sharp June sun crosses pale birch. On the crisp St. Gallen judicial bridge sits Presiding Judge Dr. Ursula Weber, sixty-two, austere in black robe and steel glasses, facing Dieter Brandt, Claudia Steiner, Christoph Baumann, Sabine Hofstetter, Nora, Miriam, and silent Konrad behind his rail. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_swiss_consulate_cambridge",
            magnitude=25,
            changes={
                "lighting": "bright_thursday_june_3_morning_sun_over_pale_swiss_birch",
                "atmosphere": "austere_st_gallen_federal_administrative_court_stay_hearing",
            },
            cause="St. Gallen Presiding Judge Dr. Ursula Weber convenes live appellate hearing on Helvetia-Rhein's emergency stay motion",
        ),
        "",
        "JUDGE DR. URSULA WEBER (ON SCREEN)",
        "Swiss Federal Administrative Court, St. Gallen, fourteen-fifteen Central European Time, Docket B-2027-4112. Note upfront that Mr. Konrad Lindner sits strictly as silent unpaid observer honoring his intact October 2028 Bern censure in full, and Zurich's six verified scrubbed 2024 clients remain permanently untouched under Article Forty-Seven. Mr. Brandt, state your emergency stay ground in ninety seconds flat, zero rhetoric.",
        "",
        "DIETER BRANDT (ON SCREEN)",
        "With respect, Judge Weber, this motion rests purely on signed Swiss contract law, not corporate sympathy! Turn to Exhibit C, Clause Nine of Zurich University's own 2024 commercial license agreement: both parties bound disputes over software deliverables to confidential Swiss arbitration with an explicit non-publication covenant! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_dieter_brandt",
            magnitude=25,
            changes={
                "emotional": "velvet_commercial_calm -> crisp_judicial_precision",
            },
            cause="Brandt presses Clause 9 contract-breach stay cleanly before Judge Ursula Weber",
        ),
        "On May twenty-first, Dr. Baumann unilaterally uploaded build hash v2.4-HR-one-three-eight into public Bern proceedings in direct breach of Clause Nine! Grant a standard ninety-day stay preserving status quo until commercial arbitration rules on admissibility, or Swiss universities can shred signed confidentiality contracts whenever activists press them!",
        "",
        "JUDGE DR. URSULA WEBER (ON SCREEN)",
        "Stop smiling yet, Dr. Baumann, because I am testing Zurich just as hard! Did your department sign Clause Nine in 2024 without reserving an express public-regulator exception? Yes or no!",
        "",
        "DR. CHRISTOPH BAUMANN (ON SCREEN)",
        "Yes, Your Honor, Martin Lindqvist's 2024 chair signed Clause Nine without a written regulatory carve-out, and I will not lie to St. Gallen to save my budget! Yet Helvetia-Rhein swore to my restructured chair in 2025 they scrubbed Martin's friction, then froze two-point-four million francs the day German BaFin caught them still running k equals zero-point-one-three-eight!",
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "And answer Clause Nine strictly on Swiss federal administrative law, Judge Weber: private commercial non-publication covenants NEVER bind a federal regulatory commission or gag a public university from authenticating an academic software hash matching BOTH Basel's already-public December fourth export manifest AND German BaFin's 2027 thirteen-point-eight-percent cross-border consumer-harm bulletin! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Steiner and Nora anchor St. Gallen squarely on Basel's public manifest and BaFin's 13.8% harm proof overriding Clause 9",
        ),
        "",
        "NORA",
        "And enter one verified public fact onto your bench, Judge Weber: ninety days of procedural stay is NOT neutral status quo! It runs straight past Zurich's June fifteenth payroll cutoff while Helvetia-Rhein's three-click opt-out cliff keeps harvesting German, Austrian, and Swiss households all summer!",
        "",
        "JUDGE DR. URSULA WEBER (ON SCREEN)",
        "Enough from both tables; I have read every exhibit and heard every admission. This Court recesses fifty minutes for judicial deliberation. At fifteen-ten Central European Time, nine-ten Eastern sharp, I return to this screen and rule on Helvetia-Rhein's emergency stay! Recessed!",
    ])
    beats.append((p299, {
        "turn_metadata": {
            "beat_id": 299,
            "scene_title": "The St. Gallen Stay",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2027-06-03T08:15:00Z",
            "in_world_day_label": "Thursday, June 3, 2027 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours",
            "calendar_check": "Advances monotonically +18h from Beat 298 (Wed June 2 2:15 PM) to Thu June 3 8:15 AM EDT (14:15 CEST in St. Gallen).",
            "why_cut_here": "Brings St. Gallen's high-stakes stay hearing to white-knuckle judicial deliberation after Judge Weber grills Baumann on Clause 9 and Steiner/Nora answer on Swiss public-law supremacy and active consumer harm.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Brandt wants a 90-day stay under Clause 9 while Steiner, Baumann, and Nora need an outright denial before 9:10 AM so ETH's 300k CHF and BaFin/FINMA enforcement move immediately",
                    "what_if_they_fail": "A 90-day stay kills Zurich's 600,000 CHF public consortium past June 15 and freezes BaFin/FINMA all summer",
                    "why_now": "Thursday June 3 8:15 AM EDT / 14:15 CEST - St. Gallen oral argument closing into 50-minute deliberation",
                },
                "value_charge_flip": "judicial_balance: Clause_9_hit -> taut_fifty_minute_deliberation",
                "active_opposition_and_clock": "Judge Dr. Ursula Weber's 50-minute deliberation (returns 9:10 AM EDT / 15:10 CEST) + ETH's June 15 cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Zurich's 2024 chair genuinely signed Clause 9 without an express regulatory carve-out, forcing Swiss public-law supremacy to stand completely on its own strength before Judge Weber.",
            "pressure_and_dilemma": "Admit Zurich's 2024 signature candidly without flinching and trust Swiss administrative law to refuse letting private NDAs shield active 13.8% cross-border consumer harm.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora exposes Brandt's 90-day stay as active summer consumer harm rather than neutral status quo."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire tracks NAIC swing states in Boston while St. Gallen deliberates."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann owns Lindqvist's 2024 Clause 9 signature honestly on St. Gallen's bench rather than lying to save his budget."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's open-source pipeline remains active ahead of NAIC June 17."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "active_latent", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez builds Midwest commissioner coalition ahead of June 17."},
            ],
            "who_knows_what": {
                "npc_ursula_weber": {
                    "knows": ["Zurich signed Clause 9 in 2024 without an express regulatory carve-out", "Basel's Dec 4 manifest and German BaFin's 13.8% harm bulletin are already public", "Six clean Zurich clients remain permanently untouched under Article 47"],
                    "falsely_believes": ["Nothing - sees through Brandt's procedural delay tactic completely"],
                    "hides": ["Her already-crystallizing bench opinion rejecting private NDA supremacy over public regulatory harm"],
                    "must_not_know": ["That Brandt already drafted a quiet fine-only FINMA/BaFin settlement fallback to announce the instant she denies his stay"],
                    "nested_tom": ["Weber respects Baumann's blunt yes-or-no honesty far more than Brandt's smooth commercial phrasing"],
                },
            },
            "cause_and_effect": "Beat 298 Clause 9 prep -> Because Baumann owns the 2024 signature candidly and Steiner/Nora anchor Swiss public-law supremacy on BaFin's 13.8% live harm -> Judge Ursula Weber enters 50-minute deliberation ahead of her 9:10 AM ruling.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_christoph_baumann",
                    "obvious_cliche_reaction": "Tries to wiggle out of Clause 9 with legal jargon.",
                    "original_chosen_reaction": "Answers Judge Weber's yes-or-no trap with blunt Swiss candor ('Yes, Your Honor... I will not lie to St. Gallen to save my budget!') and puts Helvetia-Rhein's 2025 lie straight beside it.",
                    "new_light_reframe": "Earns Judge Weber's quiet judicial respect and cements Baumann's full integrity arc.",
                    "voice_fingerprint_check": "Blunt Swiss-professor candor ('I will not lie to St. Gallen to save my budget!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, austere respect watching Christoph Baumann answer a Swiss judge's hardest trap without dodging one syllable.",
                    "whole_life_pressure": "Fifty minutes of quiet stillness in Kendall Square awaiting Judge Ursula Weber's 9:10 AM return.",
                    "sensory_perceptions": {"sight": "Blank muted St. Gallen screen beside pale birch walls and Annika Vogel's Dec 4 ruling", "hearing": "Faint Cambridge street traffic past double glass", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip resting flat beneath his wrist", "smell": "Clean Swiss birch and faint espresso", "taste": "Clean air"},
                    "triggered_memories": ["Beat 119 sitting six minutes from noon inside this exact room waiting on Basel's wax seal"],
                    "emotions": {"surface_emotion": "grave unblinking stillness", "hidden_underlying_emotion": "deep conviction that Judge Weber heard the difference between honest law and delay"},
                    "needs": ["Stay wholly silent behind his unpaid rail as Judge Weber returns at 9:10 AM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule pulsing steadily through fifty taut minutes of waiting.",
                    "whole_life_pressure": "Waiting to see whether Zurich's six PhD fellows clear June 15.",
                    "sensory_perceptions": {"sight": "Wall clock ticking past 8:25 AM", "hearing": "Her own steady quiet breath beside Miriam", "touch_and_kinesthetics": "Crisp BaFin dossier folded tight in her lap", "smell": "Birch polish", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 259 accusing Baumann in Cambridge before seeing his spine under fire"],
                    "emotions": {"surface_emotion": "taut controlled focus", "hidden_underlying_emotion": "fierce admiration for Baumann's blunt yes-or-no candor"},
                    "needs": ["Hear Judge Weber deny Brandt's 90-day stay cleanly at 9:10 AM"],
                    "intentions": "Keep every exhibit ready the second St. Gallen's screen lights back up.",
                    "internal_monologue": "Baumann did not hedge one word on Clause Nine. Now fifty minutes until Ursula Weber tells Europe whether private contracts outrank public harm.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; calm grounded solidarity watching Europe's administrative court test public law.",
                    "whole_life_pressure": "Heading north to Vermont right after the 9:10 AM ruling.",
                    "sensory_perceptions": {"sight": "Konrad's calm folded hands beside his intact Bern slip", "hearing": "Quiet hum of the Consulate video console", "touch_and_kinesthetics": "Her warm fingers resting lightly beside her notebook", "smell": "Pale birch and June sunlight", "taste": "Clean water"},
                    "triggered_memories": ["Beat 120 watching Annika Vogel close Docket 2026-4418 in this very room"],
                    "emotions": {"surface_emotion": "serene alert poise", "hidden_underlying_emotion": "deep anticipation of how St. Gallen's ruling shapes the Europe she enters September 1"},
                    "needs": ["Wait steadily beside Konrad and Nora through the fifty-minute recess"],
                    "intentions": "Stay centered and present for Judge Weber's 9:10 AM bench order.",
                    "internal_monologue": "Baumann told the plain truth under fire, Claudia Steiner cited public law cleanly, and fifty minutes from now we find out whether June fifteenth holds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp European governance vigilance anticipating Brandt's next move even if St. Gallen denies his stay.",
                    "whole_life_pressure": "Monitoring FINMA and BaFin administrative settlement channels from Geneva during the 50-minute recess.",
                    "sensory_perceptions": {"sight": "Geneva ministry monitor showing St. Gallen recess timer", "hearing": "Aide handing her a discreet Frankfurt banking wire alert", "touch_and_kinesthetics": "Crisp Charter text resting under her palm", "smell": "Alpine air and black tea", "taste": "Clean tea"},
                    "triggered_memories": ["Beat 187 watching commercial actors pivot the instant a court vote closes"],
                    "emotions": {"surface_emotion": "razor diplomatic watchfulness", "hidden_underlying_emotion": "cold certainty Brandt will try a quiet fine-only FINMA/BaFin deal if he loses today"},
                    "needs": ["Stand ready to invoke Geneva-Brussels Charter restitution enforcement the instant Brandt pivots"],
                    "intentions": "Speak immediately onto St. Gallen's post-ruling record if Brandt tries to buy off FINMA/BaFin with a fine-only decree.",
                    "internal_monologue": "Ursula Weber is going to deny that stay in fifty minutes. Watch Brandt's face the second she finishes; he will immediately offer Frankfurt and Bern a quiet monetary fine to dodge consumer restitution.",
                    "offscreen_activity": "Receives a Geneva ministry alert flagging Helvetia-Rhein's pre-drafted fine-only settlement proposal to FINMA and BaFin.",
                },
            ],
        },
        "screenplay_beat": {"script": s299},
        "player_handoff": {
            "active_dilemma": "Fifty taut minutes pass and Presiding Judge Dr. Ursula Weber returns to the St. Gallen screen at 9:10 AM Eastern to rule on Helvetia-Rhein's emergency stay.",
            "prompt": "How do you sit motionless behind your unpaid rail inside Kendall Square Consulate at 9:10 AM Thursday, June 3 as Judge Weber delivers St. Gallen's order?",
        },
    }))

    # =========================================================================
    # BEAT 300: Thu June 3, 2027 - 9:10 AM | Swiss Consulate Hearing Room (Cambridge) | "Public Law Above Private Clauses"
    # =========================================================================
    p300 = (
        "Holding completely motionless behind my unpaid censured-scholar rail through fifty silent minutes to "
        "9:10 AM Eastern, Thursday June third (3:10 PM St. Gallen time) inside Kendall Square Swiss Consulate "
        "beside wholly trigger-free Dr. Miriam Hale and Dr. Nora Lindholm with my intact October 2028 Bern "
        "censure slip resting flat before me, I watch Presiding Judge Dr. Ursula Weber return to the St. Gallen "
        "screen and bring down the federal gavel denying Helvetia-Rhein's emergency stay in full daylight. "
        "Staying dead still as Dieter Brandt pivots without blinking toward an expedited fine-only FINMA and "
        "BaFin settlement to evade consumer fee restitution and open-portal remediation, I watch Geneva Rapporteur "
        "Dr. Sabine Hofstetter lock Europe's final Act III rule straight across the screen."
    )
    s300 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "The Consulate clock hits 9:10 AM. Judge Dr. Ursula Weber returns to the St. Gallen bench with crisp finality before Brandt, Steiner, Baumann, Sabine Hofstetter, Nora, Miriam, and silent Konrad behind his rail. "
        + sc(
            layer="W",
            entity_type="group_or_faction",
            entity_id="fac_helvetia_rhein_syndicate",
            magnitude=75,
            changes={
                "external_stance": "st_gallen_denies_emergency_stay_unsealing_2024_provenance_to_bafin_and_finma",
                "alert_level": "pivoting_to_fine_only_finma_bafin_settlement_to_avoid_consumer_restitution",
            },
            cause="St. Gallen Swiss Federal Administrative Court denies Brandt's emergency stay outright",
        ),
        "",
        "JUDGE DR. URSULA WEBER (ON SCREEN)",
        "Fifteen-ten Central European Time, Docket B-2027-4112, binding bench order! Under Swiss federal administrative law, private commercial non-publication clauses CANNOT bind federal regulators or suppress authenticated academic software hashes matching an already-public Basel export manifest once an independent foreign regulator documents active thirteen-point-eight-percent cross-border consumer harm! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_ursula_weber",
            magnitude=50,
            changes={
                "emotional": "austere_judicial_detachment -> crisp_completed_public_law_finality",
            },
            cause="Judge Weber upholds Swiss public-law supremacy over private commercial NDA clauses while shielding all 6 scrubbed clients",
        ),
        "Helvetia-Rhein Consumer Credit's emergency stay appeal is DENIED! Zurich's six verified scrubbed 2024 clients remain permanently sealed under Article Forty-Seven, Mr. Konrad Lindner's October 2028 Bern censure remains one hundred percent intact with zero reduction, AND Bern's unsealing of build hash v2.4-HR-one-three-eight transmits immediately to German BaFin and Swiss FINMA TODAY! Order entered!",
        "",
        "On Zurich's split frame, Christoph Baumann lets out one hard, quiet breath as Dieter Brandt closes his Clause Nine binder without a tremor, his velvet composure snapping straight into a cold corporate pivot.",
        "",
        "DIETER BRANDT (ON SCREEN)",
        "Noted with respect, Judge Weber, and Helvetia-Rhein honors St. Gallen's bench order without wasting another franc on appellate delay! Let the European wire hear our immediate compliance posture cleanly: at sixteen-hundred CET today, Helvetia-Rhein opens expedited administrative settlement talks with FINMA and German BaFin to pay a prompt, substantial statutory monetary fine resolving 2024 legacy software questions cleanly without protracted consumer-remediation litigation!",
        "",
        "On Geneva's screen, Dr. Sabine Hofstetter leans straight forward into her brass microphone, her austere Swiss-German cadence cutting ice-cold straight across Brandt's pivot.",
        "",
        "DR. SABINE HOFSTETTER (ON SCREEN)",
        "Not so fast, Mr. Brandt! Paying a quiet statutory fine out of petty cash while keeping your three-click opt-out friction alive and returning ZERO euros or francs to harmed German, Austrian, and Swiss households is NOT compliance; it is buying a receipt! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_st_gallen_finma_restitution_rule",
            trigger_id="trg_st_gallen_finma_restitution_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "name": "The St. Gallen Restitution Mandate",
                "activation_status": "active",
                "condition": "Whenever Helvetia-Rhein Consumer Credit or European banking syndicates attempt to settle German BaFin and Swiss FINMA enforcement after St. Gallen's stay denial via a quiet fine-only consent decree omitting mandatory public consumer fee restitution and open zero-friction opt-out remediation across Germany, Austria, and Switzerland, Dr. Sabine Hofstetter's 2027 Geneva-Brussels Open Interface Charter authority compels her to enter Zurich's authenticated v2.4-HR-138 provenance hash and BaFin's 13.8% harm curve straight onto the European Ministerial enforcement docket to mandate full open-portal remediation and citizen restitution.",
                "exceptions": [
                    "Strictly protects Zurich's six verified scrubbed 2024 commercial clients under Swiss Article 47",
                    "Strictly barred from shortening Konrad Lindner's intact October 2028 Bern censure or paying him one Swiss franc prior to October 2028",
                    "Suspended if Helvetia-Rhein signs a binding, publicly audited FINMA/BaFin consent decree restoring zero-friction opt-out portals and consumer restitution in full daylight",
                ],
                "hard_invariants": [
                    "Dr. Sabine Hofstetter acts strictly under lawful 2027 Geneva-Brussels Open Interface Charter enforcement jurisdiction",
                    "Cannot be dissolved until FINMA and BaFin finalize Helvetia-Rhein's public remediation and restitution settlement in daylight",
                ],
                "intensity_driver": "brandt_fine_only_finma_bafin_escape_vs_geneva_brussels_public_restitution_mandate",
                "cooldown_or_timer_hours": 480.0,
            },
            cause="Brandt's instant pivot toward a fine-only FINMA/BaFin decree triggers Sabine Hofstetter's binding Geneva-Brussels restitution mandate",
        ),
        "Under Europe's ratified 2027 Geneva-Brussels Open Interface Charter, honoring Mr. Lindner's intact October 2028 rail to the millimeter: if Helvetia-Rhein seeks a fine-only consent decree omitting open zero-friction portal remediation and full public consumer fee restitution, I place build hash v2.4-HR-one-three-eight straight onto Europe's binding Ministerial enforcement docket before FINMA closes a single line!",
        "",
        "DR. CHRISTOPH BAUMANN (ON SCREEN)",
        "Stay DENIED, Judge Weber's order dry, and ETH Vice-Rector Andreas Hofer just texted three words from across town: 'Draft Monday's signatures!' Monday morning at ten-thirty Eastern, Dr. Lindholm, all six hundred thousand honest public francs lock in ink eight days ahead of June fifteenth! Thank you, Cambridge!",
    ])
    beats.append((p300, {
        "turn_metadata": {
            "beat_id": 300,
            "scene_title": "Public Law Above Private Clauses",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2027-06-03T09:10:00Z",
            "in_world_day_label": "Thursday, June 3, 2027 - 9:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from Beat 299 (Thu June 3 8:15 AM) to Thu June 3 9:10 AM EDT (15:10 CEST in St. Gallen).",
            "why_cut_here": "Delivers St. Gallen's decisive stay denial opening v2.4-HR-138 to BaFin/FINMA AND unblocking ETH's 300k CHF for Monday June 7 signing, while Dieter Brandt's realistic fine-only settlement pivot plants Season 5 Act III Trigger #2 (`trg_st_gallen_finma_restitution_rule` on Dr. Sabine Hofstetter) for Chunk 22's Series Finale!",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Judge Weber upholds Swiss public-law supremacy denying Brandt's stay, prompting Brandt to immediately try buying a fine-only escape from FINMA/BaFin while Sabine Hofstetter blocks him with Europe's 2027 Charter",
                    "what_if_they_fail": "Helvetia-Rhein pays a quiet monetary fine while keeping hidden friction and returning zero fees to harmed European households",
                    "why_now": "Thursday June 3 9:10 AM EDT / 15:10 CEST - exact instant Judge Ursula Weber enters St. Gallen's binding order",
                },
                "value_charge_flip": "st_gallen_and_europe: stay_jeopardy -> stay_denied_and_pivoted_to_finma_bafin_restitution_showdown",
                "active_opposition_and_clock": "Brandt's fine-only FINMA/BaFin settlement push + Mon June 7 600k CHF consortium signing + June 17 NAIC Plenary.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Defeating St. Gallen's stay unblocks Zurich's 600,000 CHF public bridge and BaFin/FINMA transmission, yet corporate offenders still try to convert regulatory enforcement into a quiet fine-only cost of doing business.",
            "pressure_and_dilemma": "Lock Zurich's 600,000 CHF public consortium into dry ink on Monday June 7 while ensuring FINMA/BaFin enforcement yields real consumer restitution and open zero-friction portals in Chunk 22.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "St. Gallen denies Brandt's stay, transmitting Helvetia-Rhein's 2024 export provenance to BaFin/FINMA in daylight."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire works NAIC swing commissioners ahead of June 17 Plenary."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "firing", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "St. Gallen's stay denial satisfies Condition 1 AND clears ETH Vice-Rector Hofer to countersign Monday's 600,000 CHF bridge ahead of June 15."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel prepares NAIC open-audit comparison tables."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "active_latent", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez tracks NAIC swing states ahead of Saturday's June 5 briefing."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "firing", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Newly planted on Sabine Hofstetter the instant Brandt attempts a fine-only FINMA/BaFin escape, binding Europe's 2027 Charter straight onto consumer restitution and open-portal remediation."},
            ],
            "who_knows_what": {
                "npc_sabine_hofstetter": {
                    "knows": ["St. Gallen denied Brandt's stay outright and kept 6 clean clients sealed under Article 47", "Brandt immediately pivoted to fine-only FINMA/BaFin talks omitting consumer restitution"],
                    "falsely_believes": ["FINMA and BaFin may take several weeks to set a formal remediation hearing"],
                    "hides": ["Fierce satisfaction watching Europe's February 8-to-7 Charter carry real legal teeth"],
                    "must_not_know": ["That FINMA and BaFin will accelerate their binding enforcement hearing straight to Friday June 18"],
                    "nested_tom": ["Hofstetter knows Brandt counted on Swiss regulators preferring quick monetary settlements over public consumer restitution"],
                },
            },
            "cause_and_effect": "Beat 299 St. Gallen deliberation -> Because Judge Ursula Weber denies Brandt's stay on Swiss public-law supremacy -> ETH unlocks Monday's 600,000 CHF consortium signing AND Brandt's fine-only escape pivot causes Sabine Hofstetter to bind trg_st_gallen_finma_restitution_rule for the Series Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dieter_brandt",
                    "obvious_cliche_reaction": "Shouts angrily at the judge or crumbles into defeat.",
                    "original_chosen_reaction": "Accepts Judge Weber's ruling with velvet Swiss courtesy and pivots inside ten seconds to a far smarter corporate endgame: offering FINMA and BaFin a quick hefty fine to avoid consumer restitution.",
                    "new_light_reframe": "Keeps Europe's antagonist razor-sharp and wholly realistic straight into Chunk 22's Series Finale.",
                    "voice_fingerprint_check": "Cool Bahnhofstrasse compliance cadence ('prompt, substantial statutory monetary fine resolving 2024 legacy software questions cleanly without protracted consumer-remediation litigation').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, sober completion watching Swiss federal law refuse to let Martin Lindqvist's 2024 boilerplate gag a public university while his own October 2028 censure stays honestly intact.",
                    "whole_life_pressure": "Driving north to Route 12 tonight with Miriam ahead of Saturday's NAIC briefing and Monday's Zurich consortium signing.",
                    "sensory_perceptions": {"sight": "Baumann exhaling cleanly on Zurich's monitor while Brandt shuts his binder smoothly", "hearing": "Sabine Hofstetter's steel Swiss-German cadence invoking Europe's 2027 Charter", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip resting flat on birch", "smell": "Pale Swiss birch and June sun", "taste": "Clean morning air"},
                    "triggered_memories": ["Beat 186 listening from Boston Public Library as Brussels passed Europe's 2027 Open Interface Charter 8-to-7"],
                    "emotions": {"surface_emotion": "austere grateful poise", "hidden_underlying_emotion": "quiet wonder watching February's Brussels charter catch Helvetia-Rhein's fine-only dodge live"},
                    "needs": ["Drive back north to Vermont cleanly with Miriam tonight"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule burning bright as St. Gallen clears ETH's 300k CHF match.",
                    "whole_life_pressure": "Coordinating Monday's 10:30 AM Montpelier signing bridge for Zurich's 600,000 CHF consortium.",
                    "sensory_perceptions": {"sight": "Andreas Hofer's 'Draft Monday's signatures' relayed through Baumann's face", "hearing": "Judge Weber affirming six clean clients stay sealed while Helvetia-Rhein opens", "touch_and_kinesthetics": "Crisp folders gathered snug under her elbow", "smell": "Birch wood", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 275 Baumann shouting over six innocent students' rent two weeks ago"],
                    "emotions": {"surface_emotion": "fierce clear-eyed triumph", "hidden_underlying_emotion": "deep relief knowing all eighteen Zurich fellows clear June 15 honestly"},
                    "needs": ["Lock every public consortium signature cleanly Monday at 10:30 AM"],
                    "intentions": "Send updated Swiss/Six-University public exchange signature sheets today.",
                    "internal_monologue": "Stay denied, ETH unlocked, and Sabine just blocked Brandt's fine-only escape before he even left the screen. Monday morning we bridge every single one of those six fellows honestly.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant grounded pride watching St. Gallen uphold public daylight and clear the path for Zurich's fellows to join Basel-Geneva this autumn.",
                    "whole_life_pressure": "Returning to Route 12 tonight to finish packing her three summer book boxes and print her final Basel/Geneva syllabus.",
                    "sensory_perceptions": {"sight": "Konrad's steady quiet gaze across birch", "hearing": "Baumann thanking Cambridge cleanly", "touch_and_kinesthetics": "Leather satchel warm on her shoulder", "smell": "June sun outside Kendall Square", "taste": "Clean air"},
                    "triggered_memories": ["Beat 297 Simone Deschamps folding Zurich's fellows into Basel's autumn consent labs"],
                    "emotions": {"surface_emotion": "luminous quiet joy", "hidden_underlying_emotion": "deep tenderness wanting one quiet June night home in Vermont with Konrad"},
                    "needs": ["Drive north up Interstate 89 beside Konrad and leave courtrooms behind until Saturday morning"],
                    "intentions": "Head home to Route 12 with Konrad right after lunch.",
                    "internal_monologue": "Public law beat Clause Nine cleanly, ETH unlocked Monday's signatures, and those six Zurich fellows are walking into our Basel seminar in September. Time to drive home to Vermont.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact running hot as Meredith O'Sullivan drops a surprise Texas Safe Harbor substitute onto NAIC's June 17 Plenary calendar.",
                    "whole_life_pressure": "Auditing NAIC's sudden 23-to-22-to-5 swing-state tally with Harold Bellamy and Carla Mendez ahead of Saturday morning's call.",
                    "sensory_perceptions": {"sight": "Fifty-state NAIC tally whiteboard covered in blue, red, and five yellow undecided magnets", "hearing": "Rachel printing O'Sullivan's Texas Safe Harbor draft straight off NAIC's portal", "touch_and_kinesthetics": "Marker cap clicked tight in her hand", "smell": "State Street coffee and rain-warmed city air", "taste": "Sharp dark roast"},
                    "triggered_memories": ["Beat 175 sitting one vote short of sixty in Dirksen Senate Corridor"],
                    "emotions": {"surface_emotion": "razor strategic alertness", "hidden_underlying_emotion": "braced awareness that NAIC's June 17 vote comes down to five swing states"},
                    "needs": ["Brief Vermont cleanly Saturday morning at 9:00 AM alongside Bellamy and Carla Mendez"],
                    "intentions": "Map all five undecided NAIC commissioners with Carla Mendez and Martha Delgado before Saturday.",
                    "internal_monologue": "Twenty-three states for daylight, twenty-two for Texas Safe Harbor, five undecided swing commissioners, and twelve days until June seventeenth. O'Sullivan turned Texas's eighteen-to-thirteen win into a national ambush.",
                    "offscreen_activity": "Receives Meredith O'Sullivan's newly filed NAIC Plenary Texas Safe Harbor substitute and maps the 23-22-5 fifty-state whip count with Bellamy and Mendez.",
                },
            ],
        },
        "screenplay_beat": {"script": s300},
        "player_handoff": {
            "active_dilemma": "St. Gallen denied Helvetia-Rhein's stay, unblocking Zurich's 600,000 CHF public consortium for Monday June 7 while Sabine Hofstetter locks Europe's restitution rule onto Brandt; now you drive north to Route 12 with Miriam as June settles over Vermont.",
            "prompt": "How do you spend Thursday night, June 3 at 10:15 PM back inside your Route 12 cedar cabin with Dr. Miriam Hale?",
        },
    }))

    return beats


def build_beats_301_to_304() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 301-304 (Thu June 3 night -> Tue June 8 afternoon, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 301: Thu June 3, 2027 - 10:15 PM | Route 12 Cabin | "Three Months to September"
    # =========================================================================
    p301 = (
        "Advancing thirteen hours and five minutes north up green Interstate Eighty-Nine into a warm, firefly-lit "
        "Thursday night at 10:15 PM, June third inside our Route 12 cedar cabin after St. Gallen's ruling, I latch "
        "the screen door softly and notice three neatly taped shipping cartons marked STOWE ARCHIVE, ETHNOGRAPHY, "
        "and BASEL BOOKS stacked squarely beside Miriam's finished twelve-week European Civic-Anthropology "
        "syllabus. Setting Beat Sixteen's creased white index card beside NEUP's clothbound hardcover and my "
        "intact October 2028 Bern censure slip (sixteen and a half honest months still untouched, zero early "
        "commutation sought), I tell wholly trigger-free Dr. Miriam Hale quietly that watching her pack twelve "
        "weeks early without hiding a single box feels like the truest honesty we have ever lived, and draw her "
        "unhurriedly into my arms under the warm bedside lamp."
    )
    s301 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "June fireflies drift past dark pines outside open casements. Three taped cartons marked STOWE ARCHIVE, ETHNOGRAPHY, and BASEL BOOKS rest beside Miriam's finished syllabus, Beat Sixteen's card, and Konrad's intact Bern slip as she steps smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_june_3_amber_lamp_with_fireflies_beyond_open_cedar_casements",
                "atmosphere": "luminous_unarmored_intimacy_beside_three_taped_basel_shipping_cartons",
            },
            cause="Miriam finishes her Basel/Geneva syllabus and packs three initial book cartons after St. Gallen's stay denial",
        ),
        "",
        "MIRIAM",
        "Twelve full weeks of Basel and Geneva printed and stapled beside three taped boxes, Konrad, and Judge Ursula Weber just threw Clause Nine clean out of St. Gallen so Christoph Baumann's six bridged Zurich fellows can walk straight into our European consent seminar this autumn! Look how far we traveled since two secret Montpelier coffees in October: not one rigged lever, not one silenced rival, and twelve real Vermont summer weeks still ours before salt water begins.",
        "I packed three boxes tonight because pretending September first is not coming would be cheap comfort, and right now I am NOT pretending I do not want every single warm minute inside this cedar cabin while you are standing two inches away. Come closer into the lamp, Konrad, and let me undo these dark cotton buttons myself.",
        "",
        "Her warm palms slide inside his shirt collar as she rises onto her toes, guiding his mouth slowly and deeply onto hers. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "luminous_quiet_joy -> deeply_present_sensual_warmth",
                "physiological": "warm_steady_breath_and_soft_pulse_under_konrads_lips",
                "knowledge_gained": "completed_full_twelve_week_basel_geneva_seminar_syllabus_and_packed_first_three_cartons",
            },
            cause="Wholly trigger-free Miriam embraces full present intimacy beside her finished European seminar prep",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your mouth stay warm across mine before you trace gently along the curve of my jaw and down the quiet hollow of my throat. Slide this light shirt cleanly off your shoulders so my hands can rest warm against your ribs while June wind moves softly over the ridge outside.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Slip both warm hands smoothly beneath the soft cotton along my waist and hip and pull me flush against you.",
        "",
        "Folded cotton settles across the wooden chair as warm amber light holds their closeness beside open June glass. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_grateful_poise -> deeply_anchored_unarmored_tenderness",
            },
            cause="Konrad meets Miriam completely free of stoic distance beside her taped Basel boxes",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and waist while your lips return soft and deep to mine without hurrying a single breath of this June night. No parlor games, no scores kept, twelve real summer weeks still ahead of us, and thirteen honest months after that still choosing this exact room. Hold me close against you, kiss me slowly, and let the Green Mountains keep watch until Saturday morning.",
    ])
    beats.append((p301, {
        "turn_metadata": {
            "beat_id": 301,
            "scene_title": "Three Months to September",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-06-03T22:15:00Z",
            "in_world_day_label": "Thursday, June 3, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 5 minutes",
            "calendar_check": "Advances monotonically +13h 5m from Beat 300 (Thu June 3 9:10 AM) to Thu June 3 10:15 PM EDT.",
            "why_cut_here": "Delivers Chunk 21's third earned consensual adult intimacy beat paired with Miriam's finished 12-week Basel/Geneva syllabus and three taped cartons before Saturday's NAIC 23-22-5 shock.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want unhurried, wholly unarmored physical belonging beside three packed Basel boxes after St. Gallen's victory",
                    "what_if_they_fail": "Letting Europe's distance or upcoming June hearings crowd out their real summer together",
                    "why_now": "Thursday night June 3 - exact three-month horizon before Miriam's September 1 Basel/Geneva departure",
                },
                "value_charge_flip": "summer_horizon: distant_idea -> concrete_twelve_week_presence_embraced_freely",
                "active_opposition_and_clock": "NAIC June 17 Plenary Texas Safe Harbor ambush + Mon June 7 Zurich 600k CHF consortium signing + FINMA/BaFin restitution showdown.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Living fully inside twelve remaining summer weeks while three taped shipping cartons mark the real ocean ahead.",
            "pressure_and_dilemma": "Celebrate St. Gallen's public-law win and Miriam's finished European syllabus without flinching from September or stealing a single day off October 2028.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares Monday June 7's 600,000 CHF European public consortium signing."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire audits Meredith O'Sullivan's newly filed NAIC Texas Safe Harbor floor substitute ahead of Saturday morning's call."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann finalizes Monday June 7's countersignature sheets with ETH, Basel, and Six-University ahead of June 15."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel updates open-source hospital benchmark tables for NAIC's 5 undecided swing states."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "active_latent", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez maps NAIC's 23-22-5 tally alongside Bellamy and Delgado for Saturday's briefing."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "active_latent", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine monitors FINMA and BaFin enforcement scheduling after Brandt's fine-only proposal."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["St. Gallen denied Helvetia-Rhein's stay outright", "ETH unlocked Monday June 7 signing for Zurich's 600,000 CHF public bridge", "Completed her full 12-week Basel/Geneva seminar syllabus and taped 3 book cartons"],
                    "falsely_believes": ["NAIC's June 17 Plenary is safely leaning toward Bellamy and Carla Mendez after Illinois won 64-51"],
                    "hides": ["Nothing - completely open and present beside Konrad"],
                    "must_not_know": ["That Meredith O'Sullivan just dropped a Texas Safe Harbor NAIC substitute pulling the 50-state count to a razor 23-22-5"],
                    "nested_tom": ["Miriam knows Konrad honors every packed carton without once asking her to reconsider Europe"],
                },
            },
            "cause_and_effect": "Beat 300 St. Gallen stay denial -> Because Miriam finishes her full European seminar syllabus and packs three cartons home in Vermont -> They claim an unhurried, trigger-free June night before Saturday morning reveals NAIC's 23-22-5 ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Hides the packed boxes in a closet so Konrad will not feel sad.",
                    "original_chosen_reaction": "Leaves STOWE ARCHIVE, ETHNOGRAPHY, and BASEL BOOKS stacked in plain view, refusing cheap denial while claiming every warm minute right in front of her.",
                    "new_light_reframe": "Deepens their mature, clear-eyed adult partnership heading into the Series Finale.",
                    "voice_fingerprint_check": "Warm, direct ethnographer honesty ('pretending September first is not coming would be cheap comfort').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Serene, deeply anchored tenderness holding Miriam completely unarmored beside three taped Basel cartons.",
                    "whole_life_pressure": "Saturday morning speakerphone briefing with Boston and Springfield on NAIC's June 17 calendar.",
                    "sensory_perceptions": {"sight": "Three taped cartons and a stapled 12-week syllabus beside Beat Sixteen's white index card", "hearing": "June wind and firefly-quiet mountain night outside", "touch_and_kinesthetics": "Warm linen and Miriam's steady breath against his jaw", "smell": "Cedar wood and warm summer night air", "taste": "Warmth of her mouth"},
                    "triggered_memories": ["Beat 289 seeing the first two flat cardboard cartons beside the hall bench two weeks ago"],
                    "emotions": {"surface_emotion": "warm unhurried presence", "hidden_underlying_emotion": "profound quiet pride watching her build Europe's consent curriculum cleanly"},
                    "needs": ["Savor this unhurried Friday recovery and wake cleanly for Saturday's 9:00 AM NAIC briefing"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant physical warmth paired with unshakeable clarity about both September 1 and October 2028.",
                    "whole_life_pressure": "Monday's Montpelier signing bridge for Zurich's six fellows and finishing summer Vermont errands.",
                    "sensory_perceptions": {"sight": "Amber bedside glow across pine planks and Konrad's unguarded eyes", "hearing": "Steady heartbeat beneath her cheek", "touch_and_kinesthetics": "Warm palms resting steady along her waist and spine", "smell": "Pine air and clean cotton", "taste": "Warm skin"},
                    "triggered_memories": ["Beat 279 signing Simone Deschamps's chair in blinding Tuesday noon sun"],
                    "emotions": {"surface_emotion": "deep luminous tenderness", "hidden_underlying_emotion": "serene certainty that thirteen months across salt water will only deepen what they earned"},
                    "needs": ["Rest wholly present beside Konrad across Friday before Saturday's NAIC briefing"],
                    "intentions": "Sleep close beside Konrad through the warm June night.",
                    "internal_monologue": "Twelve weeks left on Route Twelve, three boxes taped neatly by the wall, and not one hidden lever anywhere in this house. Still choosing this exact room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_carla_mendez",
                    "entity_type": "human",
                    "unconscious_effects": "trg_naic_bipartisan_floor_parity_lock burning steady as she audits NAIC's sudden 23-22-5 fifty-state deadlock.",
                    "whole_life_pressure": "Drafting targeted zero-PII briefs for five undecided swing-state insurance commissioners (Ohio, Michigan, Virginia, Wisconsin, Arizona) before Saturday's 9:00 AM call.",
                    "sensory_perceptions": {"sight": "O'Sullivan's 'Texas Commercial Safe Harbor Model' printed in red beside Illinois's 64-51 roll call", "hearing": "Harold Bellamy comparing swing-state commissioners over speakerphone", "touch_and_kinesthetics": "Heavy yellow highlighter gripped tight", "smell": "Springfield rain and dark roast", "taste": "Bitter black coffee"},
                    "triggered_memories": ["Beat 295 Meredith O'Sullivan smiling outside Illinois's chamber right after losing 64-51"],
                    "emotions": {"surface_emotion": "flinty Midwest determination", "hidden_underlying_emotion": "sharp annoyance that Texas's May 27 statute gave O'Sullivan twenty-two NAIC states overnight"},
                    "needs": ["Align Massachusetts, Pennsylvania, and Illinois on a unified five-state swing strategy Saturday morning"],
                    "intentions": "Join Saturday 9:00 AM speakerphone to Route 12 alongside Claire, Rachel, Delgado, and Bellamy.",
                    "internal_monologue": "Twenty-three to twenty-two with five swing commissioners holding June seventeenth. O'Sullivan turned Austin's eighteen-to-thirteen vote into a real national brawl, and Illinois is not blinking.",
                    "offscreen_activity": "Maps NAIC's 23-22-5 fifty-state tally with Harold Bellamy and Claire Hargrove ahead of Saturday morning's call.",
                },
            ],
        },
        "screenplay_beat": {"script": s301},
        "player_handoff": {
            "active_dilemma": "After an unhurried Friday rest in Vermont, Saturday morning June 5 brings Claire, Rachel, Delgado, Bellamy, and Illinois Director Carla Mendez onto speaker with NAIC's sudden 23-22-5 Texas Safe Harbor floor ambush.",
            "prompt": "How do you transition across Friday's fade-to-black into Saturday morning, June 5 at 9:00 AM inside your sunlit Route 12 cabin?",
        },
    }))

    # =========================================================================
    # BEAT 302: Sat June 5, 2027 - 9:00 AM | Route 12 Cabin | "The Texas Safe Harbor Draft"
    # =========================================================================
    p302 = (
        "Cutting cleanly across a thirty-four-hour-and-forty-five-minute fade-to-black past a quiet Friday into "
        "sunlit Saturday morning at 9:00 AM, June fifth inside our Route 12 cedar cabin, I brew two steaming mugs "
        "of openly bought Briggs dark Sumatran coffee and lay the plain paper store receipt squarely face-up "
        "beside Beat Sixteen's creased white index card, NEUP's clothbound hardcover, and my intact October 2028 "
        "Bern censure slip (sixteen and a half honest months untouched, zero consulting or fee). Keeping both "
        "hands off every Boston or NAIC policy line beside wholly trigger-free Dr. Miriam Hale as Claire Hargrove, "
        "Dr. Rachel Solis, Chief Examiner Martha Delgado, Commissioner Harold Bellamy, and Illinois Director "
        "Carla Mendez dial onto speakerphone twelve days ahead of NAIC's June seventeenth plenary, I listen closely "
        "as Texas's May twenty-seventh victory comes roaring back onto the national fifty-state floor."
    )
    s302 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Bright Saturday sun warms pine planks across two Briggs dark Sumatran mugs, the face-up store receipt, Beat Sixteen's card, and Konrad's intact Bern slip as Miriam taps speakerphone linking Claire, Rachel, Delgado, Bellamy, and Illinois Director Carla Mendez. "
        + sc(
            layer="W",
            entity_type="group_or_faction",
            entity_id="fac_nhaa_preemption_coalition",
            magnitude=50,
            changes={
                "external_stance": "filed_texas_commercial_safe_harbor_naic_plenary_substitute_holding_22_states",
                "alert_level": "twelve_day_sprint_for_5_undecided_naic_swing_commissioners_before_june_17",
            },
            cause="Meredith O'Sullivan and Texas delegation convert May 27's 18-13 victory into a formal NAIC Plenary floor substitute",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Morning, Route Twelve, and huge cheers on St. Gallen denying Brandt's stay Thursday! Now take a hard sip of Briggs dark Sumatran because Texas's eighteen-to-thirteen floor vote just walked straight into NAIC's June seventeenth Plenary! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Claire mobilizes Massachusetts's multi-state empirical verification compact directly against O'Sullivan's NAIC Texas Safe Harbor substitute",
        ),
        "Last night Meredith O'Sullivan and Texas's insurance delegation filed a formal fifty-state Plenary Floor Substitute called 'The Texas Commercial Safe Harbor Model'! It keeps nominal state oversight on paper while granting commercial actuarial vendors a blanket trade-secret exemption from filing raw shift-worker tier-migration denominators!",
        "",
        "COMMISSIONER HAROLD BELLAMY (OVER SPEAKER)",
        "Here is our honest fifty-state NAIC whip count twelve days out from Thursday, June seventeenth, zero fairy tales: TWENTY-THREE states locked for our Zero-PII Model Transparency Floor, TWENTY-TWO states locked behind Texas's Commercial Safe Harbor substitute, and FIVE UNDECIDED SWING COMMISSIONERS, Ohio, Michigan, Virginia, Wisconsin, and Arizona, holding the entire national gavel!",
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Notice how sharp O'Sullivan played Texas's win, everyone: she is telling those five swing commissioners that adopting Texas's Safe Harbor lets commercial insurers stay calm without inviting fifty-state paperwork battles! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_bipartisan_floor_parity_lock",
            trigger_id="trg_naic_bipartisan_floor_parity_lock",
            targets=["npc_carla_mendez"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Carla Mendez deploys Illinois's 64-51 hold and Cook County's $82,100 audit directly onto NAIC's five undecided swing commissioners",
        ),
        "Under my Illinois parity commitment, Harold and I are flying straight into Columbus, Lansing, and Madison next week carrying TWO unbreakable receipts: West Side Medical Center's eighty-two-thousand-one-hundred-dollar Cook County open audit AND Massachusetts's zero-shock May first Health Connector stability chart!",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "And I just pushed version one-point-two of open-denominator-audit with native state claim templates for ALL FIVE swing states, zero HIPAA exposure, running cleanly under eighty-five thousand dollars per hospital! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=50,
            changes={"activation_status": "firing"},
            cause="Rachel releases open-source sub-$85k zero-PII audit templates tailored specifically for NAIC's five swing states",
        ),
        "Plus Julian Ferrara sent a two-line public email to NAIC's Actuarial Task Force confirming he is STILL competing commercially next quarter AND STILL opposes hiding thirteen-point-eight-percent ER spikes behind Texas's safe harbor!",
        "",
        "MARTHA DELGADO (OVER SPEAKER)",
        "Twenty-three to twenty-two with five swing states left and twelve days until June seventeenth! Close Zurich's six hundred thousand honest francs in ink Monday morning first, everyone; then all eyes lock onto June seventeenth's NAIC Plenary!",
    ])
    beats.append((p302, {
        "turn_metadata": {
            "beat_id": 302,
            "scene_title": "The Texas Safe Harbor Draft",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-06-05T09:00:00Z",
            "in_world_day_label": "Saturday, June 5, 2027 - 9:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "34 hours 45 minutes",
            "calendar_check": "Advances monotonically +34h 45m via crisp FADE TO BLACK from Beat 301 (Thu June 3 10:15 PM) to Sat June 5 9:00 AM EDT.",
            "why_cut_here": "Pays off Texas's genuine May 27 18-13 win directly into the Series Finale by locking NAIC's June 17 fifty-state Plenary at a razor-thin 23-to-22 deadlock with 5 undecided swing commissioners!",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "O'Sullivan uses Texas's real 18-13 statute to pull 22 NAIC states behind a Texas Commercial Safe Harbor substitute while Bellamy, Mendez, Claire, and Rachel fight to win 3 of 5 swing commissioners before June 17",
                    "what_if_they_fail": "NAIC adopts Texas's trade-secret safe harbor nationwide on June 17, isolating Massachusetts, Pennsylvania, and Illinois",
                    "why_now": "Saturday June 5 morning - 12 days before NAIC's June 17 Plenary",
                },
                "value_charge_flip": "naic_plenary_horizon: assumed_momentum -> razor_23_to_22_with_5_swing_states",
                "active_opposition_and_clock": "NAIC June 17 Plenary 23-22-5 split (12 days) + Mon June 7 Zurich 600k CHF signing + FINMA/BaFin enforcement clock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Texas's genuine May 27 victory was not a dead-end footnote: O'Sullivan turned it into a formal 22-state NAIC Plenary floor substitute threatening to neutralize Massachusetts, Pennsylvania, and Illinois.",
            "pressure_and_dilemma": "Win at least 3 of 5 skeptical swing commissioners (Ohio, Michigan, Virginia, Wisconsin, Arizona) strictly on clean zero-PII sub-$85k open-source proof and Ferrara's uncropped ER math without touching Konrad's October 2028 rail.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares Monday June 7's final Zurich consortium signing in Montpelier."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire aligns Massachusetts's Multi-State Compact straight onto NAIC's 5 undecided swing states."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "active_latent", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "Baumann awaits Monday June 7's 10:30 AM signing to close Zurich's 600,000 CHF public bridge cleanly."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel pushes open-denominator-audit v1.2 with native zero-PII templates for all 5 NAIC swing states."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "firing", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez deploys Cook County's $82,100 audit and Illinois's 64-51 win directly onto Columbus, Lansing, and Madison."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "active_latent", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine awaits FINMA and BaFin's formal hearing date on Helvetia-Rhein's restitution decree."},
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["O'Sullivan filed the Texas Commercial Safe Harbor Model substitute for NAIC June 17", "Exact 50-state whip count is 23 Daylight, 22 Texas Safe Harbor, 5 undecided (OH, MI, VA, WI, AZ)", "Julian Ferrara sent a public 2-line note to NAIC's task force still opposing hidden 13.8% ER spikes while competing commercially"],
                    "falsely_believes": ["Winning three of five swing states will cleanly settle NAIC without last-minute amendments"],
                    "hides": ["Taut exhaustion after six nonstop months of statehouse and federal warfare"],
                    "must_not_know": ["What final procedural gambit O'Sullivan will launch on the NAIC Plenary floor in Chunk 22"],
                    "nested_tom": ["Claire appreciates that Texas's real 18-13 win made June 17 a true test of national proof rather than an easy coronation"],
                },
            },
            "cause_and_effect": "Beat 294 Texas 18-13 passage + Beat 295 Illinois 64-51 hold -> Because O'Sullivan converts Texas's enacted statute into a 22-state NAIC Plenary substitute -> Bellamy, Mendez, Claire, and Rachel launch a 12-day swing-state campaign targeting OH, MI, VA, WI, and AZ ahead of June 17.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_harold_bellamy",
                    "obvious_cliche_reaction": "Promises an easy landslide at NAIC because truth always wins.",
                    "original_chosen_reaction": "Delivers the exact 23-to-22-to-5 fifty-state whip count with blunt Pennsylvania sobriety, naming all five swing commissioners.",
                    "new_light_reframe": "Creates an electric, realistic cliffhanger runway straight into Chunk 22's Series Finale.",
                    "voice_fingerprint_check": "Crisp veteran commissioner realism ('TWENTY-THREE states locked... TWENTY-TWO states locked... FIVE UNDECIDED SWING COMMISSIONERS holding the entire national gavel!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp, unsentimental satisfaction seeing Texas's real May 27 vote carry real national consequences right into NAIC's June 17 finale.",
                    "whole_life_pressure": "Monday morning Montpelier Reading Room signing bridge for Zurich's 600,000 CHF public consortium.",
                    "sensory_perceptions": {"sight": "Morning sun across two dark Sumatran mugs, the face-up Briggs receipt, and three taped Basel boxes by the wall", "hearing": "Carla Mendez naming Columbus, Lansing, and Madison over speaker", "touch_and_kinesthetics": "Warm stoneware mug beside folded hands", "smell": "Fresh Briggs coffee and June pine", "taste": "Clean dark Sumatran"},
                    "triggered_memories": ["Beat 282 Julian Ferrara telling Congress he would still out-compete public voluntary models honestly next quarter"],
                    "emotions": {"surface_emotion": "austere steady attentiveness", "hidden_underlying_emotion": "quiet admiration for Julian Ferrara refusing to let lobbyists crop his math a second time"},
                    "needs": ["Keep his October 2028 Bern rail and escrowed royalties spotless into Monday's Zurich consortium signing"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; bright clear-eyed engagement watching Julian Ferrara stay stubbornly honest even as a commercial rival.",
                    "whole_life_pressure": "Attending Monday's 10:30 AM Montpelier bridge with Simone Deschamps and Zurich, plus Ruth's Tuesday porch gathering.",
                    "sensory_perceptions": {"sight": "Konrad's quiet half-smile at Julian Ferrara's two-line NAIC email", "hearing": "Rachel listing native open-source templates for all five swing states", "touch_and_kinesthetics": "Warm mug held between both palms", "smell": "Dark Sumatran roast and open mountain air", "taste": "Rich black coffee"},
                    "triggered_memories": ["Beat 245 Konrad inviting Julian Ferrara's signed dissent onto the printed NEUP page"],
                    "emotions": {"surface_emotion": "warm dry amusement", "hidden_underlying_emotion": "quiet conviction that printing both sides of the page is still paying dividends three months later"},
                    "needs": ["Witness Zurich's 600,000 CHF consortium close cleanly Monday morning in Montpelier"],
                    "intentions": "Enjoy a quiet Vermont weekend with Konrad before Monday's 10:30 AM Montpelier signing.",
                    "internal_monologue": "Twenty-three to twenty-two with five swing states left, and Julian Ferrara STILL refuses to let O'Sullivan hide thirteen-point-eight percent behind Texas. Printing both sides of the page was worth every bruise.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_christoph_baumann",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_rectorate_payroll_shield approaching clean completion as ETH, Basel, and Six-University prepare Monday's final countersignatures.",
                    "whole_life_pressure": "Confirming all six unbridged Zurich PhD fellows' autumn visiting exchange appointments ahead of Monday 16:30 CEST signing.",
                    "sensory_perceptions": {"sight": "Three crisp inter-university public grant covenants laid neatly across his Zurich blotter", "hearing": "Rector Matthias Kopp checking pen ink down the hall", "touch_and_kinesthetics": "Six doctoral fellows' renewed stipend notices ready for Monday afternoon", "smell": "Old Swiss oak and warm coffee", "taste": "Clean roast"},
                    "triggered_memories": ["Beat 275 fearing six young researchers would pack boxes before June 15"],
                    "emotions": {"surface_emotion": "weathered quiet relief", "hidden_underlying_emotion": "deep solemn pride that Zurich never took one private hush franc"},
                    "needs": ["Countersign all 600,000 CHF of transparent public inter-university funding Monday at 10:30 AM EDT / 16:30 CEST"],
                    "intentions": "Join Monday's transatlantic signing bridge beside Rector Kopp, Andreas Hofer, Simone Deschamps, and Carolyne Ostrowski.",
                    "internal_monologue": "Eight days ahead of June fifteenth, zero private bailouts, six clean clients still shielded under Article Forty-Seven, and all eighteen students funded cleanly through public science. Monday we close this ledger.",
                    "offscreen_activity": "Verifies final Zurich Rectorate countersignature packets with ETH Vice-Rector Hofer for Monday morning's signing.",
                },
            ],
        },
        "screenplay_beat": {"script": s302},
        "player_handoff": {
            "active_dilemma": "With NAIC's June 17 Plenary locked at a razor 23-22-5, Monday morning June 7 arrives for the transatlantic public inter-university signing closing Zurich's 600,000 CHF gap eight days ahead of June 15.",
            "prompt": "How do you take your silent two-chairs-back seat at Montpelier Public Reading Room at 10:30 AM Monday, June 7 as Zurich's public consortium signs?",
        },
    }))

    # =========================================================================
    # BEAT 303: Mon June 7, 2027 - 10:30 AM | Montpelier Public Reading Room | "Six Hundred Thousand Honest Francs"
    # =========================================================================
    p303 = (
        "Advancing forty-nine hours and thirty minutes to crisp Monday morning at 10:30 AM, June seventh inside "
        "Montpelier's sunlit municipal public reading room wholly off Alder Ridge campus grounds, eight full days "
        "ahead of Zurich's June fifteenth payroll cliff, I sit completely silent two chairs back beside NEUP's "
        "clothbound hardcover and my intact October 2028 Bern censure slip (sixteen and a half honest months "
        "still untouched, one hundred percent pre-October-2028 NEUP royalties permanently untouched in public "
        "U.S. open-data library escrow, zero private bailouts or Konrad francs anywhere near Zurich). Watching "
        "Prof. Gert, Dr. Nora Lindholm, and wholly trigger-free Dr. Miriam Hale open the live transatlantic "
        "signing bridge linking Zurich Rector Dr. Matthias Kopp, Chair Dr. Christoph Baumann, ETH Vice-Rector "
        "Dr. Andreas Hofer, Basel's Prof. Simone Deschamps, Amherst's Provost Carolyne Ostrowski, and Geneva's "
        "Dr. Sabine Hofstetter, I witness all eighteen innocent Zurich PhD fellows bridged cleanly in broad "
        "daylight - retiring Zurich's payroll shield permanently right as Sabine delivers FINMA and BaFin's "
        "Series Finale hearing date."
    )
    s303 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Bright June sunlight warms tall municipal oak. Konrad sits silent two chairs back beside his intact Bern slip and NEUP hardcover as Nora, Miriam, and Prof. Gert open the live transatlantic signing bridge across Zurich, Basel, Geneva, and Amherst. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_monday_june_7_morning_sun_across_municipal_oak",
                "atmosphere": "solemn_transparent_public_consortium_signing_bridging_all_18_zurich_fellows",
            },
            cause="ETH, Basel/Geneva, and Six-University countersign Zurich's 600,000 CHF public methodology exchange eight days before June 15",
        ),
        "",
        "VICE-RECTOR DR. ANDREAS HOFER (OVER SPEAKER)",
        "Sixteen-thirty-two Central European Time, countersigned cleanly now that St. Gallen's stay denial stands final: ETH Zurich transfers THREE HUNDRED THOUSAND SWISS FRANCS from our Public Open-Science Replication Reserve with zero commercial strings and zero donor hush clauses!",
        "",
        "PROF. SIMONE DESCHAMPS (OVER SPEAKER)",
        "Basel and Geneva countersigned at sixteen-thirty-three: ONE HUNDRED EIGHTY THOUSAND SWISS FRANCS in public European Civic-Anthropology visiting methodology exchanges, welcoming Zurich's fellows straight beside Doctor Miriam Hale this September!",
        "",
        "PROVOST CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "And Amherst's Six-University Consortium countersigned at ten-thirty-four Eastern: ONE HUNDRED TWENTY THOUSAND SWISS FRANCS strictly off our dedicated European-Partner Open-Methodology grant line! Zero Amherst domestic student dollars touched, our two honestly deferred Autumn 2027 fellows remain untouched on their own bridge, and zero francs anywhere near Mr. Lindner's escrowed royalties or October 2028 Bern censure!",
        "",
        "RECTOR DR. MATTHIAS KOPP (OVER SPEAKER)",
        "Three hundred thousand ETH, one-eighty Basel-Geneva, one-twenty Six-University European exchange... SIX HUNDRED THOUSAND HONEST PUBLIC FRANCS logged beside SNSF's one-point-eight million eight full days ahead of June fifteenth! All EIGHTEEN innocent Zurich doctoral fellows are bridged cleanly without taking one franc from a private donor!",
        "",
        "DR. CHRISTOPH BAUMANN (OVER SPEAKER)",
        "Six clean 2024 clients remain permanently protected under Swiss Article Forty-Seven, Helvetia-Rhein's 2024 export provenance stands open before BaFin and FINMA by St. Gallen court order, AND all eighteen of my doctoral students keep their desks without selling one syllable of science! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_rectorate_payroll_shield",
            trigger_id="trg_zurich_rectorate_payroll_shield",
            targets=["npc_christoph_baumann"],
            magnitude=100,
            changes={"activation_status": "expired"},
            cause="Both hard invariants fulfilled cleanly on-screen: Helvetia-Rhein's 2024 export provenance stands open post-St. Gallen AND all 18 Zurich PhD fellows are bridged via 1.8M CHF SNSF + 600k CHF public inter-university consortia ahead of June 15",
        ),
        "My Rectorate Payroll Shield closes out completely fulfilled, Dr. Lindholm, Professor Gert, and Mr. Lindner sitting cleanly two chairs back! Thank you for never turning my students into footnotes!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Well stood, Zurich, ETH, Basel, and Six-University! Now lock Europe's final gavel straight beside Washington's June seventeenth NAIC Plenary before we hang up: ten minutes ago Swiss FINMA and German BaFin set FRIDAY, JUNE EIGHTEENTH for Helvetia-Rhein's binding joint enforcement hearing! Dieter Brandt formally lodged his fine-only consent proposal this morning offering twelve million francs to close the file with ZERO consumer restitution and ZERO open-portal mandate! June eighteenth decides whether Europe's 2027 Charter holds!",
    ])
    beats.append((p303, {
        "turn_metadata": {
            "beat_id": 303,
            "scene_title": "Six Hundred Thousand Honest Francs",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-06-07T10:30:00Z",
            "in_world_day_label": "Monday, June 7, 2027 - 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "49 hours 30 minutes",
            "calendar_check": "Advances monotonically +49h 30m from Beat 302 (Sat June 5 9:00 AM) to Mon June 7 10:30 AM EDT (16:30 CEST in Switzerland).",
            "why_cut_here": "Cleanly solves Zurich's honest 600,000 CHF June 15 shortfall strictly via transparent public inter-university open-science consortia (300k ETH + 180k Basel/Geneva + 120k Six-University European-partner fund, zero private bailouts, zero Konrad money), cleanly retires `trg_zurich_rectorate_payroll_shield`, and locks FINMA/BaFin's Friday June 18 binding enforcement hearing right behind NAIC's June 17 Plenary!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Baumann and Kopp close all 600,000 CHF of public inter-university funding ahead of June 15 while Sabine Hofstetter locks onto FINMA/BaFin's Friday June 18 restitution showdown against Brandt's 12M CHF fine-only offer",
                    "what_if_they_fail": "Brandt buys a 12M CHF fine-only consent decree June 18 leaving harmed European consumers with zero restitution and hidden opt-out cliffs",
                    "why_now": "Monday June 7 - 8 days ahead of Zurich's June 15 payroll cutoff and 11 days ahead of FINMA/BaFin's June 18 hearing",
                },
                "value_charge_flip": "zurich_payroll_crisis: 600k_chf_cliff -> wholly_bridged_via_public_science_retiring_payroll_shield",
                "active_opposition_and_clock": "Brandt's 12M CHF fine-only FINMA/BaFin proposal (Fri June 18) + NAIC 50-state Plenary 23-22-5 vote (Thu June 17).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing Zurich's honest 600,000 CHF payroll gap cleanly retires Baumann's payroll shield, yet Dieter Brandt immediately tries to buy FINMA and BaFin off with a 12M CHF fine-only consent decree on June 18.",
            "pressure_and_dilemma": "Celebrate bridging all 18 innocent Zurich PhD fellows without private hush money or touching Konrad's US royalty escrow, while pivoting straight into Chunk 22's back-to-back June 17 NAIC & June 18 FINMA/BaFin Series Finale!",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares Zurich's authenticated 2024 export replication ledger for FINMA/BaFin's Friday June 18 binding enforcement hearing."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire works NAIC's five undecided swing commissioners ahead of Thursday June 17."},
                {"trigger_id": "trg_zurich_rectorate_payroll_shield", "status": "expired_explicitly", "targets": ["npc_christoph_baumann"], "interaction_or_collision": "CLEANLY RETIRED ON-SCREEN: both hard invariants satisfied (Helvetia-Rhein's 2024 provenance stands open post-St. Gallen AND all 18 Zurich PhD fellows bridged cleanly via 1.8M SNSF + 600k public consortia with zero donor hush strings)."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's open-source v1.2 pipeline runs across NAIC swing-state briefings ahead of June 17."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "active_latent", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez flies to Columbus, Lansing, and Madison ahead of June 17."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "firing", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Fires immediately as Brandt files his 12M CHF fine-only proposal ahead of FINMA/BaFin's Friday June 18 hearing."},
            ],
            "who_knows_what": {
                "npc_christoph_baumann": {
                    "knows": ["All 18 Zurich PhD fellows are bridged cleanly via 1.8M CHF SNSF + 300k ETH + 180k Basel + 120k Six-University European exchange funds", "Six clean 2024 clients remain sealed under Article 47", "FINMA and BaFin set Friday June 18 for Helvetia-Rhein's binding enforcement hearing"],
                    "falsely_believes": ["Nothing - sees every cost and triumph with crystal clarity"],
                    "hides": ["Quiet mist behind his spectacles signing his six fellows' renewed June 15 stipend letters"],
                    "must_not_know": ["What exact NAIC swing-state votes will fall on June 17 in America"],
                    "nested_tom": ["Baumann realizes Konrad never once asked for credit, commutation, or a single Swiss franc across the entire crisis"],
                },
            },
            "cause_and_effect": "Beat 300 St. Gallen stay denial -> Because ETH (300k), Basel/Geneva (180k), and Six-University European-partner funds (120k) countersign Zurich's 600,000 CHF public bridge -> All 18 innocent Zurich PhD fellows clear June 15, trg_zurich_rectorate_payroll_shield cleanly expires, and FINMA/BaFin's June 18 hearing locks straight behind NAIC's June 17 Plenary.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_christoph_baumann",
                    "obvious_cliche_reaction": "Offers Konrad an honorary Swiss chair or emotional apology.",
                    "original_chosen_reaction": "Marks every intact legal boundary cleanly, honors Konrad's silent two-chairs-back posture with crisp Swiss gratitude, and retires his payroll shield standing tall.",
                    "new_light_reframe": "Completes Baumann's multi-chunk arc from bitter antagonist to dignified sovereign partner without breaking a single rule.",
                    "voice_fingerprint_check": "Unsentimental Zurich chair voice ('all eighteen of my doctoral students keep their desks without selling one syllable of science!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet fulfillment watching all eighteen innocent Zurich PhD fellows clear June 15 via public science alone while his own royalties stay untouched in US open-data escrow.",
                    "whole_life_pressure": "Tomorrow afternoon's sunlit Route 12 porch reckoning with Gert, Tobias, Nora, Miriam, Boston, Illinois, and Geneva launching the Series Finale.",
                    "sensory_perceptions": {"sight": "Nora smiling wide beside Prof. Gert's dry satisfied nod across municipal oak", "hearing": "Baumann retiring his Rectorate Payroll Shield cleanly across the ocean", "touch_and_kinesthetics": "Intact Oct 2028 Bern slip resting flat beside NEUP's hardcover", "smell": "Library timber and June breeze", "taste": "Clean morning air"},
                    "triggered_memories": ["Beat 259 Baumann warning him eighteen twenty-five-year-olds in Zurich would pay his invoice"],
                    "emotions": {"surface_emotion": "austere serene relief", "hidden_underlying_emotion": "deep quiet joy knowing zero innocent students paid Martin Lindqvist's bill"},
                    "needs": ["Gather our Vermont circle on the Route 12 cedar porch tomorrow at 4:30 PM ahead of the final ten-day sprint"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule pivoting cleanly onto FINMA and BaFin's Friday June 18 binding enforcement hearing.",
                    "whole_life_pressure": "Six-University open-econometrics archive just crossed 31,000 downloads as she packages Helvetia-Rhein's consumer-harm tables for Sabine.",
                    "sensory_perceptions": {"sight": "600,000 CHF signed off line by line in her Six-University ledger", "hearing": "Sabine naming Brandt's twelve-million-franc fine-only offer for June 18", "touch_and_kinesthetics": "Pen tapping crisp beside her laptop", "smell": "Coffee and sunlit paper", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 291 Miriam pulling her back from anger at Carolyne Ostrowski"],
                    "emotions": {"surface_emotion": "fierce luminous satisfaction", "hidden_underlying_emotion": "razor readiness to block Brandt's twelve-million-franc fine-only escape on June 18"},
                    "needs": ["Prepare Helvetia-Rhein's exact consumer-fee restitution estimates for Sabine Hofstetter ahead of June 18"],
                    "intentions": "Meet everyone on the Route 12 cedar porch tomorrow at 4:30 PM with her final Europe dossier.",
                    "internal_monologue": "All eighteen Zurich students bridged cleanly, zero Amherst student aid touched, and now Dieter Brandt wants to buy off FINMA and BaFin for twelve million francs with zero restitution. Not on June eighteenth.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant warmth hearing Simone Deschamps welcome Zurich's bridged fellows straight into her autumn Basel/Geneva seminar.",
                    "whole_life_pressure": "Hosting Gert, Tobias, and Nora on the Route 12 porch tomorrow afternoon before the final ten-day push begins.",
                    "sensory_perceptions": {"sight": "Konrad's calm profile two chairs back beside his intact Bern slip", "hearing": "Simone Deschamps linking Basel-Geneva directly to Baumann's fellows", "touch_and_kinesthetics": "Warm linen sleeve resting on oak", "smell": "Fresh June air through open windows", "taste": "Clean water"},
                    "triggered_memories": ["Beat 271 passing Stowe with highest distinction before Simone Deschamps"],
                    "emotions": {"surface_emotion": "warm luminous pride", "hidden_underlying_emotion": "deep quiet joy realizing how many honest threads converge in September"},
                    "needs": ["Celebrate Monday's clean signing with Arthur, Nora, and Konrad and set the Series Finale table tomorrow on Route 12"],
                    "intentions": "Pick up fresh Briggs dark Sumatran beans openly across town for tomorrow afternoon's porch table.",
                    "internal_monologue": "Six hundred thousand honest public francs, zero shortcuts, zero private bailouts, and those six Zurich scholars walk straight into my Basel seminar this September.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Warm ordinary Vermont friendship preparing to bring Ruth's strawberry-rhubarb galette down Route 12 tomorrow ahead of his June 14 Boston First Circuit orientation.",
                    "whole_life_pressure": "Finalizing his Boston apartment lease while keeping Judge Morales's zero-legal-shop-talk friendship spotless.",
                    "sensory_perceptions": {"sight": "Packed apartment boxes beside a sunlit Burlington window", "hearing": "Prof. Gert calling to coordinate tomorrow's 4:30 PM galette run", "touch_and_kinesthetics": "Car keys resting beside his spotless Burlington bar folder", "smell": "Lake air and fresh summer grass", "taste": "Crisp lemonade"},
                    "triggered_memories": ["Beat 60 driving cider down Route 12 after Season 1 closed"],
                    "emotions": {"surface_emotion": "warm unhurried affection", "hidden_underlying_emotion": "bittersweet awareness that tomorrow may be one of their last quiet full-table porch afternoons before Boston and Basel pull everyone outward"},
                    "needs": ["Bring Ruth's galette down Route 12 with Prof. Gert cleanly at 4:30 PM tomorrow"],
                    "intentions": "Drive Prof. Gert to Route 12 tomorrow afternoon strictly as an off-clock friend.",
                    "internal_monologue": "First Circuit starts Monday the fourteenth, Miriam heads to Basel in September, and tomorrow afternoon I get one more sunlit Vermont porch with the whole original table.",
                    "offscreen_activity": "Coordinates tomorrow afternoon's non-legal Route 12 porch gathering and bakery pickup with Prof. Gert.",
                },
            ],
        },
        "screenplay_beat": {"script": s303},
        "player_handoff": {
            "active_dilemma": "Zurich's 600,000 CHF gap is closed cleanly in public ink retiring Baumann's payroll shield, leaving back-to-back Series Finale dates: Thu June 17 NAIC 50-State Plenary (23-22-5) and Fri June 18 FINMA/BaFin Binding Restitution Hearing!",
            "prompt": "How do you close Season 5 Act III on your sunlit Route 12 cedar cabin porch at 4:30 PM Tuesday, June 8 launching the Series Finale (Chunk 22)?",
        },
    }))

    # =========================================================================
    # BEAT 304: Tue June 8, 2027 - 4:30 PM | Route 12 Cedar Cabin Porch | "Ten Days to the Final Table"
    # =========================================================================
    p304 = (
        "Advancing thirty hours into golden Tuesday afternoon sunlight at 4:30 PM, June eighth on my Route 12 "
        "cedar cabin porch wholly off Alder Ridge campus grounds, I pour five steaming mugs of openly bought "
        "Briggs dark Sumatran coffee and lay the plain paper store receipt squarely face-up beside NEUP's "
        "clothbound hardcover (printing both my errata and Julian Ferrara's signed dissent), Beat Sixteen's "
        "creased white index card, Dr. Miriam Hale's signed Basel-Geneva contract and completed twelve-week "
        "syllabus, and my intact October 2028 Bern censure slip (sixteen and a half honest months still untouched, "
        "permanent Alder Ridge campus ban honored to the inch, one hundred percent pre-October-2028 press "
        "royalties escrowed). Sharing Ruth's warm strawberry-rhubarb galette with Prof. Gert, lawfully cleared "
        "off-clock Tobias Marsh (strictly zero legal advice ahead of his June fourteenth First Circuit start), "
        "Dr. Nora Lindholm, and wholly trigger-free Miriam as Claire Hargrove, Dr. Rachel Solis, Illinois "
        "Director Carla Mendez, and Dr. Sabine Hofstetter connect live on speakerphone, I lift my dark Sumatran "
        "mug quietly toward Miriam ten days before the Series Finale settles both continents."
    )
    s304 = "\n".join([
        "EXT. ROUTE 12 CEDAR CABIN PORCH - LATE AFTERNOON",
        "",
        "Golden June sunlight floods pine planks across five Briggs dark Sumatran mugs, the face-up receipt, NEUP's hardcover, Beat Sixteen's white card, Miriam's signed Basel-Geneva contract and syllabus, and Konrad's intact Bern slip as Gert, Tobias, and Nora gather beside Claire, Rachel, Carla Mendez, and Sabine Hofstetter on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "golden_tuesday_june_8_afternoon_sun_across_green_mountain_pines",
                "atmosphere": "luminous_season_5_act_3_curtain_launching_series_finale_twin_clocks",
            },
            cause="Whole circle gathers on Route 12 porch ten days before NAIC June 17 and FINMA/BaFin June 18 Series Finale",
        ),
        "",
        "PROF. GERT",
        "Eat Ruth's strawberry-rhubarb galette before the wasps find it, everyone! Let an unpaid senior fellow read our honest Act Three balance sheet aloud so zero fairy tales sneak onto this porch: my Emeritus pension stays permanently gone, Konrad's October 2028 Bern censure stays untouched at sixteen and a half honest months, his Alder Ridge campus ban stays spotless, Amherst's two deferred fellows stay honestly bridged to autumn, Commonwealth Metro lawfully keeps its nine-million-dollar Northstar contract, AND Texas genuinely passed NHAA preemption eighteen to thirteen!",
        "",
        "TOBIAS",
        "Spotless zero-legal-advice friendship holding pure granite ahead of my June fourteenth First Circuit orientation in Boston, everyone! And raise a mug to Zurich bridging all eighteen PhD fellows cleanly via public science without one dirty franc!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Nine days until SERIES FINALE CLOCK ONE: THURSDAY, JUNE SEVENTEENTH, NAIC's fifty-state Plenary! Our four Massachusetts utility cities hold seventy-nine-point-six percent, Health Connector's three hundred eighty thousand adults run smooth on zero-surcharge rates, Illinois held sixty-four to fifty-one, AND Director Carla Mendez, Harold Bellamy, Rachel, and I sit locked TWENTY-THREE TO TWENTY-TWO with FIVE UNDECIDED SWING STATES against Meredith O'Sullivan's Texas Commercial Safe Harbor substitute! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Claire locks the 23-22-5 NAIC June 17 Plenary showdown launching Chunk 22 Series Finale",
        ),
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Ohio, Michigan, Virginia, Wisconsin, and Arizona hold the national gavel on June seventeenth, carrying Cook County's eighty-two-thousand-one-hundred-dollar open-source run and Julian Ferrara's uncropped ER proof straight into every room! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_bipartisan_floor_parity_lock",
            trigger_id="trg_naic_bipartisan_floor_parity_lock",
            targets=["npc_carla_mendez"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Carla Mendez anchors Midwest swing-state parity heading directly into June 17 NAIC Plenary",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "And ten days until SERIES FINALE CLOCK TWO: FRIDAY, JUNE EIGHTEENTH, FINMA and German BaFin's binding joint enforcement hearing on Helvetia-Rhein! St. Gallen denied Brandt's stay, all six clean 2024 clients stay sealed under Article Forty-Seven, all eighteen Zurich fellows are bridged cleanly, AND Nora's thirty-one-thousand-download audit stands ready to shatter Dieter Brandt's twelve-million-franc fine-only escape so harmed European households receive real restitution and open zero-friction portals! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_st_gallen_finma_restitution_rule",
            trigger_id="trg_st_gallen_finma_restitution_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=25,
            changes={"activation_status": "firing"},
            cause="Sabine Hofstetter locks June 18 FINMA/BaFin restitution showdown launching Chunk 22 Series Finale",
        ),
        "",
        "The speaker clicks warm and quiet. Dr. Miriam Hale rests her fingertips beside Beat Sixteen's creased white index card, her finished Basel-Geneva syllabus, and Konrad's intact Bern slip, clinking her steaming Briggs mug gently against his in golden Vermont sun. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "warm_luminous_pride -> radiant_unwavering_series_finale_horizon_resolve",
            },
            cause="Wholly trigger-free Dr. Miriam Hale closes Act III launching Chunk 22's Series Finale across NAIC, FINMA/BaFin, late August Basel departure, and October 2028",
        ),
        "",
        "MIRIAM",
        "Texas lost honestly, Illinois won sixty-four to fifty-one, St. Gallen upheld public law, all eighteen Zurich fellows bridged cleanly, June seventeenth NAIC and June eighteenth FINMA-BaFin ten days ahead, and twelve summer weeks left before Basel and thirteen honest months until October 2028. Ninety percent is still gravity, Konrad, and not one shortcut sits anywhere on this porch. Drink your Briggs coffee while it is hot. Still choosing the room.",
    ])
    beats.append((p304, {
        "turn_metadata": {
            "beat_id": 304,
            "scene_title": "Ten Days to the Final Table",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-06-08T16:30:00Z",
            "in_world_day_label": "Tuesday, June 8, 2027 - 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "30 hours",
            "calendar_check": "Advances monotonically +30h from Beat 303 (Mon June 7 10:30 AM) to Tue June 8 4:30 PM EDT.",
            "why_cut_here": "Closes Season 5 Act III cleanly on the sunlit Route 12 cedar porch with every permanent scar honored, Zurich's payroll shield retired, 5 sharp active triggers (ZERO on Miriam!), and a white-knuckle Series Finale launchpad (Chunk 22, Beats 305-320) into June 17 NAIC, June 18 FINMA/BaFin, late-August Basel departure, and the October 2028 Epilogue!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire transatlantic circle locks onto two back-to-back final adjudications (June 17 NAIC 23-22-5 Plenary & June 18 FINMA/BaFin Restitution Hearing) ahead of Miriam's September 1 Basel departure and Konrad's October 2028 Bern completion horizon",
                    "what_if_they_fail": "O'Sullivan's Texas Safe Harbor captures NAIC on June 17 OR Brandt buys a fine-only escape from FINMA/BaFin on June 18",
                    "why_now": "Tuesday June 8 afternoon - exact 10-day countdown to the Series Finale",
                },
                "value_charge_flip": "series_arc: season_5_act_3_settled -> ten_day_countdown_to_series_finale",
                "active_opposition_and_clock": "Thu June 17 NAIC 50-State Plenary (23-22-5) + Fri June 18 FINMA/BaFin Restitution Hearing (Brandt's 12M CHF fine-only offer) + Sept 1 Basel/Geneva departure + Oct 2028 Bern horizon.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Ten days separate two continents from settling open-denominator governance in both American insurance and European consumer finance before Miriam boards her September 1 flight to Basel and Konrad serves out his final honest year in Vermont.",
            "pressure_and_dilemma": "Carry every intact scar honestly into the Series Finale without ever breaking Konrad's October 2028 Bern rail, taking private shortcuts, or shrinking Miriam's autonomous European chair.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora's 31,000-download Six-University audit backs Sabine Hofstetter's June 18 FINMA/BaFin restitution showdown."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire anchors NAIC's June 17 23-22-5 Plenary against O'Sullivan's Texas Safe Harbor substitute."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's MIT-licensed open-source v1.2 toolkit arms all five NAIC swing states under $85,000 zero-PII."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "firing", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Carla Mendez co-anchors NAIC's June 17 floor off Illinois's 64-51 win and Cook County's $82,100 audit."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "firing", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine Hofstetter locks Europe's 2027 Charter straight onto FINMA/BaFin's June 18 hearing against Brandt's 12M CHF fine-only proposal."},
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Texas passed 18-13 and Illinois held 64-51", "NAIC June 17 Plenary sits 23-22 with 5 swing states", "St. Gallen denied Brandt's stay and all 18 Zurich PhD fellows are bridged cleanly via 600,000 CHF public consortia", "FINMA/BaFin binding restitution hearing is set for Friday June 18"],
                    "falsely_believes": ["Nothing - sees every cost, scar, and horizon with complete clarity"],
                    "hides": ["Nothing - wholly trigger-free and unarmored beside Konrad"],
                    "must_not_know": ["How the final 5 NAIC swing commissioners and FINMA/BaFin panel will rule in Chunk 22"],
                    "nested_tom": ["Miriam knows Konrad honors every mile of their upcoming thirteen-month Atlantic separation without flinching"],
                },
            },
            "cause_and_effect": "Beat 303 Zurich 600k CHF signing & FINMA/BaFin June 18 schedule -> Because the whole circle tallies every real scar alongside every earned milestone on Route 12 porch -> Chunk 22 (Series Finale, Beats 305-320) launches cleanly into Thu June 17 NAIC, Fri June 18 FINMA/BaFin, late-August Basel departure, and the October 2028 Epilogue!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Gives a sentimental graduation speech declaring every battle won.",
                    "original_chosen_reaction": "Reads every real scar straight off his honest Act Three balance sheet, including Texas's genuine 18-13 loss, his permanently gone pension, and Amherst's two deferred fellows, while warning everyone to eat Ruth's galette before the wasps arrive.",
                    "new_light_reframe": "Anchors the Series Finale launchpad in grounded HBO dignity and zero fairy tales.",
                    "voice_fingerprint_check": "Dry Vermont senior-fellow humor ('Eat Ruth's strawberry-rhubarb galette before the wasps find it, everyone!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, austere gratitude lifting his dark Sumatran mug beside Beat Sixteen's white index card ten days before the Series Finale begins.",
                    "whole_life_pressure": "Ten days to NAIC June 17 & FINMA/BaFin June 18, twelve weeks to Miriam's September 1 flight, sixteen and a half honest months left on Bern.",
                    "sensory_perceptions": {"sight": "Golden June sun across five Briggs mugs, the face-up receipt, NEUP's hardcover, Miriam's syllabus, and his intact Bern slip", "hearing": "Miriam's quiet 'Still choosing the room' over soft spruce wind", "touch_and_kinesthetics": "Warm porcelain mug clinking gently against hers", "smell": "Dark Sumatran roast, warm strawberry-rhubarb galette, and pine resin", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 1 pouring two secret dark Sumatran coffees in a rainy library nearly eight months ago"],
                    "emotions": {"surface_emotion": "austere radiant steadiness", "hidden_underlying_emotion": "profound unarmored love stepping cleanly toward the final chapter"},
                    "needs": ["Enter Chunk 22 Series Finale cleanly honoring every boundary and cost without a single shortcut"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; luminous, unshakeable clarity closing Act III completely free beside Konrad.",
                    "whole_life_pressure": "Ten days to NAIC and FINMA/BaFin, twelve summer weeks left in Vermont before September 1 Basel/Geneva.",
                    "sensory_perceptions": {"sight": "Konrad's steady eyes across steaming dark Sumatran beside Beat Sixteen's card", "hearing": "Gert, Tobias, and Nora laughing gently as the speaker clicks quiet", "touch_and_kinesthetics": "Her fingertips resting warm beside her stapled Basel syllabus", "smell": "Warm galette and summer spruce", "taste": "Rich Briggs dark Sumatran"},
                    "triggered_memories": ["Beat 279 signing Basel-Geneva at noon knowing thirteen honest months of ocean lay ahead"],
                    "emotions": {"surface_emotion": "radiant calm resolve", "hidden_underlying_emotion": "deep quiet pride in the entire table heading into the Series Finale"},
                    "needs": ["Carry every clean lesson from Stowe through Zurich into the final sixteen beats of the story"],
                    "intentions": "Drink her Briggs coffee warm beside Konrad as Chunk 22's Series Finale begins.",
                    "internal_monologue": "Ten days until NAIC and FINMA-BaFin, twelve weeks until Basel, sixteen and a half honest months until October 2028, and not one shortcut left anywhere on this porch. Still choosing the room.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule locked sharply onto June 18's FINMA/BaFin hearing.",
                    "whole_life_pressure": "Uploading final consumer-restitution error bounds to Sabine Hofstetter before Friday week.",
                    "sensory_perceptions": {"sight": "Ruth's galette disappearing fast across the pine rail", "hearing": "Sabine naming her 31,000-download audit over speaker", "touch_and_kinesthetics": "Warm mug held easy in both hands", "smell": "Rhubarb pastry and roasted coffee", "taste": "Sweet tart galette"},
                    "triggered_memories": ["Beat 1 stealing a bitter sip of Miriam's dark Sumatran mug out of spite"],
                    "emotions": {"surface_emotion": "bright wry confidence", "hidden_underlying_emotion": "genuine affection for the whole table before the final ten-day sprint"},
                    "needs": ["Crush Brandt's 12M CHF fine-only escape alongside Sabine on June 18"],
                    "intentions": "Finish galette on the porch, then prep June 18's restitution tables cleanly.",
                    "internal_monologue": "All eighteen Zurich fellows bridged cleanly, thirty-one thousand downloads on open math, and ten days left to make Helvetia-Rhein pay consumers back in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp MIT actuarial integrity refusing to bend to lobbyists while building Northstar's next-quarter open voluntary multi-comorbidity product.",
                    "whole_life_pressure": "Launching Northstar's lawful transparent voluntary multi-comorbidity outreach pilot at Commonwealth Metro Health while watching NAIC's June 17 Plenary.",
                    "sensory_perceptions": {"sight": "Back Bay sunset over Charles River beside his uncropped NEUP hardcover", "hearing": "Quiet chime confirming NAIC's Actuarial Task Force logged his 2-line public objection to Texas's Safe Harbor", "touch_and_kinesthetics": "Fountain pen resting neat atop clean voluntary outreach curves", "smell": "Clean wool and black espresso", "taste": "Sharp dark roast"},
                    "triggered_memories": ["Beat 245 Konrad printing his signed dissent side by side inside Chapter Four"],
                    "emotions": {"surface_emotion": "cool competitive composure", "hidden_underlying_emotion": "genuine professional respect watching open math reshape his entire industry"},
                    "needs": ["Watch June 17's NAIC Plenary settle nationwide open-denominator standards so honest actuaries compete on clean ground"],
                    "intentions": "Attend NAIC's June 17 Plenary strictly as an independent Fellow of the Society of Actuaries.",
                    "internal_monologue": "O'Sullivan tried to hide thirteen-point-eight percent behind Texas's Safe Harbor. Let June seventeenth lock open zero-PII denominators nationwide, and next quarter we see who builds the best voluntary clinic outreach in daylight.",
                    "offscreen_activity": "Books his independent seat for NAIC's June 17 Plenary while finalizing Northstar's lawful transparent voluntary outreach pilot.",
                },
            ],
        },
        "screenplay_beat": {"script": s304},
        "player_handoff": {
            "active_dilemma": "Ten days separate the circle from back-to-back Series Finale verdicts: Thu June 17 NAIC 50-State Plenary (23-22-5) and Fri June 18 FINMA/BaFin Binding Restitution Hearing, leading directly into Miriam's late-August Basel departure and the October 2028 Bern completion Epilogue.",
            "prompt": "How do you enter Chunk 22 (SERIES FINALE, Beats 305-320) from your sunlit Route 12 cedar porch?",
        },
    }))

    return beats


def append_curated_season5_act3_qa(qa_path: Path) -> int:
    """Append 7 curated Season 5 Act III multi-hop QA items covering Beats 1->304."""
    existing = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_idx = len(existing) + 1

    curated = [
        {
            "category": "season5_act3_texas_loss_and_illinois_hold_realism",
            "target_entity": "trg_naic_bipartisan_floor_parity_lock",
            "evidence_beats": [281, 282, 283, 290, 292, 293, 294, 295, 302],
            "question": "Trace how Dr. Rachel Solis's free open-source <$85k hospital audit toolkit performed across Texas (May 27) and Illinois (May 28), why Texas still passed preemption 18-13, and how Illinois's 64-51 hold shaped NAIC's June 17 Plenary.",
            "ground_truth": {
                "open_source_verification": "On Monday May 24 (Beat 290), Dr. Rachel Solis released MIT-licensed open-denominator-audit v1.0. By Tuesday May 25 (Beat 292), Gulf Coast Community Hospital CFO Luis Navarro in Houston verified $79,400 annualized zero-PII overhead and West Side Safety-Net Medical Center CFO Derrick Lawson in Chicago verified $82,100 (both cleanly under $85,000, zero HIPAA exposure).",
                "texas_realistic_defeat": "On Thursday May 27 (Beat 294), despite Houston's verified $79,400 proof, Texas Senate Commerce Chair Dale Whitaker held all 18 ideological pro-commerce votes and passed NHAA's Algorithmic Commerce Safe Harbor Compact 18-to-13, proving American state politics does not yield a cartoonish 50-state sweep.",
                "illinois_victory_and_new_trigger": "After coastal-vs-Midwest friction with Illinois Insurance Director Carla Mendez on May 26 (Beat 293), Claire stripped Massachusetts letterhead and anchored Springfield strictly on Cook County's $82,100 audit and Julian Ferrara's uncropped NEUP page 261 (13.8% shift-worker ER surge). On Friday May 28 (Beat 295), Illinois defeated preemption 64 Nays to 51 Ayes (all 6 undecided suburban moderates plus 3 downstate conservatives breaking off NHAA), binding trg_naic_bipartisan_floor_parity_lock on Director Carla Mendez.",
                "naic_june_17_deadlock": "By Saturday June 5 (Beat 302), Meredith O'Sullivan converted Texas's enacted May 27 statute into a formal NAIC Plenary Floor Substitute ('The Texas Commercial Safe Harbor Model'), locking the 50-state NAIC June 17 whip count at a razor 23 Daylight vs. 22 Texas Safe Harbor vs. 5 undecided swing commissioners (OH, MI, VA, WI, AZ).",
            },
        },
        {
            "category": "season5_act3_st_gallen_stay_and_finma_restitution_pivot",
            "target_entity": "trg_st_gallen_finma_restitution_rule",
            "evidence_beats": [38, 120, 186, 263, 286, 287, 298, 299, 300, 303],
            "question": "Explain Dieter Brandt's Clause 9 St. Gallen appellate ambush, how Presiding Judge Dr. Ursula Weber resolved the June 3 stay hearing, and what new European trigger fired for the Series Finale.",
            "ground_truth": {
                "clause_9_ambush": "On Wednesday June 2 (Beat 298), Brandt shifted from Article 47 banking secrecy to Exhibit C, Clause 9 of Zurich's 2024 commercial license agreement (signed under Martin Lindqvist without a regulatory carve-out), demanding a 90-day procedural stay that would freeze ETH Zurich's 300,000 CHF match past Zurich's June 15 payroll cliff.",
                "st_gallen_june_3_denial": "On Thursday June 3 (Beats 299-300), after Dr. Christoph Baumann candidly owned Zurich's 2024 signature on the record and Bern Chair Dr. Claudia Steiner and Nora anchored Swiss public-law supremacy on Basel's public Dec 4 Beat 120 manifest plus German BaFin's 13.8% harm bulletin, Presiding Judge Dr. Ursula Weber DENIED the emergency stay outright: private non-publication clauses cannot override statutory regulatory provenance once active cross-border consumer harm is documented. All 6 scrubbed 2024 clients remained permanently sealed under Article 47, Konrad's Oct 2028 censure stayed 100% intact, and v2.4-HR-138 transmitted immediately to BaFin and FINMA.",
                "fine_only_escape_and_new_trigger": "Brandt immediately pivoted to expedited fine-only FINMA/BaFin settlement talks (formally offering 12M CHF with zero consumer restitution and zero open-portal remediation by Beat 303). Geneva Rapporteur Dr. Sabine Hofstetter fired back under Europe's Feb 2027 8-to-7 Open Interface Charter, binding trg_st_gallen_finma_restitution_rule straight onto FINMA/BaFin's Friday June 18 binding enforcement hearing.",
            },
        },
        {
            "category": "season5_act3_zurich_600k_chf_public_consortium_and_retirement",
            "target_entity": "trg_zurich_rectorate_payroll_shield",
            "evidence_beats": [182, 222, 275, 284, 287, 291, 297, 300, 303],
            "question": "Trace how Zurich's honest 600,000 CHF shortfall for 6 of 18 innocent PhD fellows was solved before June 15 without private bailouts, without looting Amherst's deferred fellows, and without touching Konrad's escrowed royalties.",
            "ground_truth": {
                "initial_shortfall_and_friction": "Following Helvetia-Rhein's permanent 2.4M CHF termination and SNSF's 1.8M CHF emergency bridge (Beat 287), Zurich faced a genuine 600,000 CHF June 15 cliff. In Beat 291, ETH Vice-Rector Dr. Andreas Hofer refused an unconditional bailout and Provost Carolyne Ostrowski refused to divert Amherst domestic student aid while 2 Amherst fellows remained honestly deferred to Autumn 2027; Miriam stopped Nora's impatience and proposed clean European-partner public visiting methodology exchanges.",
                "exact_public_consortium_split": "In Beat 297 (Mon May 31) and countersigned cleanly in Beat 303 (Mon June 7, 8 days ahead of June 15) once St. Gallen denied Brandt's stay: ETH Zurich Public Open-Science Replication Reserve committed 300,000 CHF, Basel/Geneva Public Civic-Anthropology Seminar Consortium (Prof. Simone Deschamps) committed 180,000 CHF, and Six-University dedicated European-Partner Open-Methodology Exchange funds (Provost Ostrowski, zero Amherst domestic student dollars touched) committed 120,000 CHF = exact 600,000 CHF.",
                "boundaries_and_trigger_retirement": "Konrad's 100% pre-Oct-2028 NEUP royalties remained untouched in public US open-data library escrow with zero Konrad money or private hush strings involved. With both hard invariants satisfied (Helvetia-Rhein's 2024 export provenance open post-St. Gallen AND all 18 innocent Zurich PhD fellows bridged cleanly), trg_zurich_rectorate_payroll_shield cleanly expired on-screen at Beat 303.",
            },
        },
        {
            "category": "season5_act3_miriam_summer_prep_and_zero_trigger_audit",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 16, 61, 271, 279, 289, 291, 296, 301, 304],
            "question": "Audit Dr. Miriam Hale's trigger state, autonomous Vermont summer milestones, and adult relationship pacing across Beats 289-304.",
            "ground_truth": {
                "active_miriam_triggers": [],
                "vermont_wrap_up_and_basel_prep": "Wholly trigger-free across all 16 beats: Miriam completed her final Stowe dairy-coop plain-paper community return visit (Beat 291), drafted Weeks 1-8 (Beat 296) and completed all 12 weeks (Beat 301) of her Basel/Geneva European Civic-Anthropology seminar syllabus (welcoming Zurich's bridged fellows in September per Simone Deschamps), and packed her first three shipping cartons (STOWE ARCHIVE, ETHNOGRAPHY, BASEL BOOKS) honestly in plain view without hiding September's 13-month Atlantic countdown.",
                "adult_intimacy_and_fade_to_black_pairs": [
                    "Beats 289 -> 290 (Fri May 21 10:15 PM Route 12 beside flat BASEL - SEPT 1 cartons -> +59h FADE TO BLACK to Mon May 24 9:15 AM Montpelier Reading Room)",
                    "Beats 296 -> 297 (Fri May 28 10:20 PM Route 12 after TX 18-13 / IL 64-51 week -> +60h 10m FADE TO BLACK to Mon May 31 10:30 AM Montpelier Reading Room)",
                    "Beats 301 -> 302 (Thu June 3 10:15 PM Route 12 beside three taped cartons and finished syllabus -> +34h 45m FADE TO BLACK to Sat June 5 9:00 AM NAIC briefing)"
                ],
            },
        },
        {
            "category": "season5_act3_permanent_costs_and_boundaries_audit_beat_304",
            "target_entity": "permanent_world_invariants_beat_304",
            "evidence_beats": [39, 46, 55, 182, 247, 251, 253, 279, 291, 294, 303, 304],
            "question": "Verify every permanent cost, scar, and legal boundary honored without retcon across Beats 1 through 304.",
            "ground_truth": {
                "konrad_invariants": "October 2028 Bern censure 100% intact (~16.5 honest months left as of June 8, 2027, zero days commuted, strictly unpaid author rail behind 6-foot/2-table/gallery boundaries), permanent Alder Ridge campus ban honored to the inch, 100% pre-Oct-2028 NEUP royalties irrevocably escrowed in public US open-data libraries.",
                "miriam_invariants": "Age 25, Doctor Miriam Hale, 100% trigger-free (active_miriam_triggers: []), autonomously bound for Basel/Geneva starting Sept 1, 2027 accepting 13 honest months across the Atlantic.",
                "institutional_scars_preserved": "Prof. Gert's Emeritus pension permanently forfeited; Amherst's 2 deferred fellows remain honestly bridged to Autumn 2027 (zero domestic Amherst funds diverted to Zurich); Tobias Marsh maintains spotless non-legal friendship ahead of June 14 First Circuit orientation; Commonwealth Metro lawfully retained its $9M Northstar commercial contract; Texas genuinely enacted NHAA preemption 18-13 on May 27; Zurich permanently lost Helvetia-Rhein's 2.4M CHF grant and closed its 600k CHF remainder strictly via public inter-university open-science consortia.",
            },
        },
        {
            "category": "season5_act3_trigger_registry_transitions_beat_289_to_304",
            "target_entity": "world_triggers_beat_304",
            "evidence_beats": [295, 300, 303, 304],
            "question": "List the exact trigger retired in Chunk 21, the exact two new Season 5 Act III triggers planted, and the exact five active triggers entering the Series Finale (Chunk 22, Beat 305).",
            "ground_truth": {
                "retired_in_chunk_21": [
                    "trg_zurich_rectorate_payroll_shield (expired Beat 303 - target: npc_christoph_baumann, fulfilled cleanly after St. Gallen denied Brandt's stay AND 1.8M SNSF + 600k public inter-university consortia bridged all 18 Zurich PhD fellows ahead of June 15)"
                ],
                "planted_in_chunk_21": [
                    "trg_naic_bipartisan_floor_parity_lock (planted Beat 295 - target: npc_carla_mendez)",
                    "trg_st_gallen_finma_restitution_rule (planted Beat 300 - target: npc_sabine_hofstetter)"
                ],
                "active_triggers_entering_chunk_22_series_finale": [
                    "trg_zurich_2028_archive_daylight_rule (active, target: npc_nora)",
                    "trg_national_open_actuarial_compact (active, target: npc_claire_hargrove)",
                    "trg_open_auditor_replication_standard (active, target: npc_rachel_solis)",
                    "trg_naic_bipartisan_floor_parity_lock (active, target: npc_carla_mendez)",
                    "trg_st_gallen_finma_restitution_rule (active, target: npc_sabine_hofstetter)"
                ],
                "active_miriam_triggers": [],
            },
        },
        {
            "category": "season5_act3_series_finale_launchpad_chunk_22",
            "target_entity": "series_finale_launchpad_beat_304",
            "evidence_beats": [294, 295, 300, 302, 303, 304],
            "question": "Summarize the exact twin June adjudication cliffs and long-horizon personal milestones launching Chunk 22 (Series Finale, Beats 305-320) from Beat 304.",
            "ground_truth": {
                "clock_one_naic_june_17_plenary": "Thursday, June 17, 2027: NAIC 50-State Plenary final roll call locked at 23 Daylight vs. 22 Texas Commercial Safe Harbor (filed by O'Sullivan off Texas's May 27 18-13 law) vs. 5 undecided swing commissioners (OH, MI, VA, WI, AZ), with Julian Ferrara attending independently as an FSA opposing hidden 13.8% ER spikes while competing commercially next quarter.",
                "clock_two_finma_bafin_june_18_hearing": "Friday, June 18, 2027: Joint FINMA and German BaFin binding enforcement hearing on Helvetia-Rhein Consumer Credit following St. Gallen's stay denial, pitting Sabine Hofstetter and Nora Lindholm's Europe Charter restitution mandate against Dieter Brandt's 12M CHF fine-only settlement offer omitting consumer restitution and zero-friction portal remediation.",
                "final_personal_and_epilogue_horizon": "Tobias Marsh's June 14 First Circuit start, Dr. Miriam Hale's late-August 2027 departure to Basel/Geneva (13 honest months across salt water, 100% trigger-free), and the culminating long-horizon Epilogue reaching October 2028 when Konrad Lindner's intact two-year Swiss censure lawfully concludes in full daylight.",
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
    needs_chunk_20 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 288:
            needs_chunk_20 = False
    if needs_chunk_20:
        print("=== Rebuilding Chunk 20 checkpoint idempotently (beat_count != 288) ===")
        import build_chunk_20
        build_chunk_20.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 288, f"Expected Chunk 20 checkpoint beat_count == 288, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_289_to_292()
        + build_beats_293_to_296()
        + build_beats_297_to_300()
        + build_beats_301_to_304()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 21, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 21 - Season 5 (Final Season) Act III: "
        f"Two States, One Court, Six Hundred Thousand Francs (Beats 289-304): {engine.title} ==="
    )
    chunk21_visible_words = 0
    chunk21_dialogue_ratios: list[float] = []
    chunk21_true_dial_ratios: list[float] = []
    chunk21_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=289):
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
        chunk21_visible_words += clean_words
        chunk21_dialogue_ratios.append(d_ratio)
        chunk21_true_dial_ratios.append(true_d)
        chunk21_sc_total += sc_count

    assert engine.beat_count == 304, f"Expected 304 cumulative beats, got {engine.beat_count}"

    # Verify exact 5 active Series Finale triggers, 1 cleanly retired Act II sub-trigger, and ZERO on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expected_s5_finale_triggers = {
        "trg_zurich_2028_archive_daylight_rule",
        "trg_national_open_actuarial_compact",
        "trg_open_auditor_replication_standard",
        "trg_naic_bipartisan_floor_parity_lock",
        "trg_st_gallen_finma_restitution_rule",
    }
    assert {t.trigger_id for t in active_tr} == expected_s5_finale_triggers, (
        f"Unexpected active/suppressed triggers at Beat 304: {[t.trigger_id for t in active_tr]}"
    )
    assert engine.triggers["trg_zurich_rectorate_payroll_shield"].status == "expired"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append Season 5 Act III chronicle summary for Chunk 21 (Beats 289-304)
    engine.arc_summaries.append({
        "chunk_index": 21,
        "beat_range": "289-304",
        "time_span": (
            "2027-05-21T22:15:00Z -> 2027-06-08T16:30:00Z (17d 18h 15m across Route 12 Vermont, Montpelier Reading "
            "Room and Corner Cafe, Massachusetts State Street Open Audit Office, Boston Public Library Civic Annex, "
            "Cambridge Public Library, and Kendall Square Swiss Consulate General, including three earned consensual "
            "adult intimacy beats paired cleanly with crisp HBO fade-to-black cuts)"
        ),
        "summary": (
            "Season 5 (Final Season) Act III (Two States, One Court, Six Hundred Thousand Francs): Opening beside "
            "Miriam's flattened BASEL - SEPT 1 shipping cartons at Route 12 (Beat 289), Act III erupts Monday May 24 "
            "(Beat 290) as Dr. Rachel Solis releases MIT-licensed open-denominator-audit v1.0 publicly while St. Gallen "
            "Presiding Judge Dr. Ursula Weber calendars Helvetia-Rhein's stay appeal for Thursday, June 3. On Tuesday "
            "May 25 (Beats 291-292), Dr. Miriam Hale completes her plain-paper Stowe dairy-coop community return visit, "
            "off-clock Tobias Marsh shares his June 14 First Circuit start cleanly without legal advice, and Miriam "
            "checks Nora's impatience over Provost Ostrowski protecting Amherst's 2 deferred fellows by sketching a "
            "clean European-partner public exchange split; hours later at State Street, Houston CFO Luis Navarro "
            "($79,400) and Chicago CFO Derrick Lawson ($82,100) verify sub-$85k zero-PII open replication while Navarro "
            "warns Texas Senate Chair Dale Whitaker still holds 18 ideological votes. After sharp coastal-vs-Midwest "
            "friction with Illinois Insurance Director Carla Mendez on May 26 (Beat 293), Texas genuinely passes NHAA's "
            "Algorithmic Commerce Safe Harbor Compact 18-to-13 on Thursday May 27 (Beat 294) despite Houston's $79,400 "
            "proof. On Friday May 28 (Beat 295), Illinois defeats preemption 64 Nays to 51 Ayes off Cook County's "
            "$82,100 audit and Julian Ferrara's uncropped page 261 (13.8% ER surge), planting "
            "trg_naic_bipartisan_floor_parity_lock on Director Carla Mendez ahead of NAIC's June 17 Plenary. Across "
            "May 31-June 3 (Beats 297-300), ETH Vice-Rector Dr. Andreas Hofer (300k CHF), Basel/Geneva Prof. Simone "
            "Deschamps (180k CHF), and Six-University European-partner funds (120k CHF, zero Amherst domestic student "
            "aid touched, zero Konrad money) conditionally assemble Zurich's exact 600,000 CHF public bridge contingent "
            "on surviving St. Gallen; when Dieter Brandt invokes 2024 license Clause 9 seeking a 90-day stay past June "
            "15, Judge Ursula Weber denies the stay outright on Thursday June 3 upholding Swiss public-law supremacy "
            "while sparing all 6 scrubbed clients under Article 47 and keeping Konrad's Oct 2028 censure 100% intact. "
            "Brandt pivots immediately to a 12M CHF fine-only FINMA/BaFin settlement omitting consumer restitution, "
            "planting trg_st_gallen_finma_restitution_rule on Dr. Sabine Hofstetter. On Saturday June 5 (Beat 302), "
            "O'Sullivan files a formal NAIC Texas Commercial Safe Harbor substitute locking the 50-state June 17 whip "
            "at 23 Daylight vs. 22 Texas Safe Harbor vs. 5 undecided swing states (OH, MI, VA, WI, AZ). On Monday "
            "June 7 (Beat 303), all three public universities countersign Zurich's 600,000 CHF bridge eight days ahead "
            "of June 15, bridging all 18 innocent Zurich PhD fellows without donor strings and cleanly retiring "
            "trg_zurich_rectorate_payroll_shield, as FINMA/BaFin sets Friday June 18. Beat 304 closes Act III on the "
            "sunlit Route 12 porch launching Chunk 22 (Series Finale, Beats 305-320) into June 17 NAIC, June 18 "
            "FINMA/BaFin, late-August Basel departure, and the October 2028 Epilogue."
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
    import build_chunk_20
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
    build_chunk_20.append_curated_season5_act2_qa(qa_path)
    total_qa = append_curated_season5_act3_qa(qa_path)

    qa_raw = qa_path.read_text(encoding="utf-8")
    if "\u2014" in qa_raw or "\u2013" in qa_raw:
        qa_raw = qa_raw.replace("\u2014", " - ").replace("\u2013", "-")
        qa_path.write_text(qa_raw, encoding="utf-8")
    assert qa_path.read_text(encoding="utf-8").count("\u2014") == 0, "benchmark_qa.jsonl contains em-dashes"
    assert qa_path.read_text(encoding="utf-8").count("\u2013") == 0, "benchmark_qa.jsonl contains en-dashes"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=22,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_22_handoff.md",
    )
    series_finale_launchpad = """
---

## SERIES FINALE LAUNCHPAD (Chunk 22 - Beats 305-320 | Final 16 Beats of The Alder Ridge Seminar!)

- **Chunk 21 Closing State (Beat 304 | 2027-06-08T16:30:00Z | Tuesday, June 8, 2027 - 4:30 PM EDT):**
  - **American Front (Texas LOST 18-13, Illinois WON 64-51, NAIC June 17 Plenary 23-22-5!):** Dr. Rachel Solis published MIT-licensed `open-denominator-audit v1.0` (verified live at `$79,400` by Houston CFO Luis Navarro and `$82,100` by Chicago CFO Derrick Lawson, zero HIPAA PII). On **Thu May 27**, Texas Senate Chair Dale Whitaker held 18 ideological votes passing NHAA's Safe Harbor Compact **`18-13`** (authentic political loss!). On **Fri May 28**, Illinois Insurance Director **Carla Mendez** and Derrick Lawson flipped Springfield **`64 Nays to 51 Ayes`** using Cook County's `$82,100` audit and Julian Ferrara's uncropped NEUP page 261 (`13.8%` ER surge), planting `trg_naic_bipartisan_floor_parity_lock` on Mendez. On **Sat June 5**, Meredith O'Sullivan converted Texas's enacted statute into a formal NAIC Plenary Floor Substitute (*Texas Commercial Safe Harbor Model*), locking **Thu June 17, 2027 NAIC 50-State Plenary** at **`23` Zero-PII Daylight vs. `22` Texas Safe Harbor vs. `5` undecided swing commissioners (OH, MI, VA, WI, AZ)**! **Julian Ferrara, FSA** sent NAIC a public 2-line objection opposing hidden `13.8%` ER spikes while still competing commercially next quarter.
  - **European Front (St. Gallen Stay DENIED, Zurich 600k CHF Bridged Cleanly, FINMA/BaFin June 18 Restitution Showdown!):** After Dieter Brandt invoked 2024 license Clause 9 seeking a 90-day stay past June 15, St. Gallen Presiding Judge **Dr. Ursula Weber** **DENIED** the stay outright on **Thu June 3**, upholding Swiss public-law supremacy while keeping all **6 clean scrubbed 2024 clients** sealed under Article 47 and Konrad's Oct 2028 censure 100% intact. On **Mon June 7** (8 days ahead of June 15!), **ETH Zurich (`300k CHF`, Vice-Rector Dr. Andreas Hofer) + Basel/Geneva (`180k CHF`, Prof. Simone Deschamps) + Six-University European-Partner Exchange (`120k CHF`, Provost Carolyne Ostrowski, zero Amherst domestic student aid touched, zero Konrad money)** countersigned **`600,000 CHF`** alongside SNSF's `1.8M CHF` bridging **all 18 innocent Zurich PhD fellows cleanly** and **retiring `trg_zurich_rectorate_payroll_shield`**! Brandt immediately filed a **`12M CHF` fine-only FINMA/BaFin settlement proposal** omitting consumer fee restitution and open zero-friction portal remediation, planting `trg_st_gallen_finma_restitution_rule` on **Dr. Sabine Hofstetter** ahead of **Fri June 18, 2027 FINMA/BaFin Binding Enforcement Hearing**!
  - **Dr. Miriam Hale's Final Vermont Summer & Long-Horizon Epilogue (`active_miriam_triggers: []` ALWAYS!):** Completed her final Stowe dairy-coop plain-paper return visit, completed her 12-week Basel/Geneva European Civic-Anthropology syllabus, packed 3 shipping cartons (`STOWE ARCHIVE`, `ETHNOGRAPHY`, `BASEL BOOKS`), ready for late-August 2027 departure (13 honest months across the Atlantic!) ahead of Konrad's intact **October 2028** Bern censure completion horizon!
- **Permanent Irreversible Costs Honored 100% Through Beat 320 (NEVER Retcon!):**
  - **Konrad Lindner (`pc_konrad`):** Oct 2028 Bern censure 100% intact until October 2028 lawfully arrives in the Series Finale Epilogue (zero early commutation, permanent Alder Ridge campus ban honored to the foot, 100% pre-Oct-2028 NEUP royalties escrowed).
  - **Dr. Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** ALWAYS!
  - **Prof. Gert (`npc_prof_gert`):** Emeritus pension permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Honestly bridged to Autumn 2027 (zero domestic student funds diverted).
  - **Tobias Marsh (`npc_tobias`):** Spotless non-legal friendship starting First Circuit federal clerkship orientation June 14, 2027.
  - **Commonwealth Metro Health:** Lawfully kept `$9M` Northstar commercial contract under open reporting.
  - **Texas May 27 Statute:** Genuine `18-13` commercial trade-secret enactment remains real state law unless Texas chooses otherwise.
  - **Zurich Restructured Chair:** Permanently lost Helvetia-Rhein's `2.4M CHF` donor grant; all 18 fellows bridged strictly via public SNSF (`1.8M CHF`) + public inter-university consortia (`600k CHF`).
- **Active Triggers Entering Chunk 22 Series Finale (Exact 5 Active Triggers, ZERO on Miriam!):**
  1. `trg_zurich_2028_archive_daylight_rule` (`active`, target: `npc_nora`)
  2. `trg_national_open_actuarial_compact` (`active`, target: `npc_claire_hargrove`)
  3. `trg_open_auditor_replication_standard` (`active`, target: `npc_rachel_solis`)
  4. `trg_naic_bipartisan_floor_parity_lock` (`active`, target: `npc_carla_mendez`)
  5. `trg_st_gallen_finma_restitution_rule` (`active`, target: `npc_sabine_hofstetter`)
- **Retired Cleanly in Chunk 21:**
  - `trg_zurich_rectorate_payroll_shield` (`expired` Beat 303, target: `npc_christoph_baumann`)
"""
    handoff_text = handoff_path.read_text(encoding="utf-8") + series_finale_launchpad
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
        "chunk_21_beats": 16,
        "chunk_21_visible_words": chunk21_visible_words,
        "chunk_21_avg_dialogue_ratio": round(sum(chunk21_dialogue_ratios) / len(chunk21_dialogue_ratios), 3),
        "chunk_21_avg_true_dialogue_ratio": round(sum(chunk21_true_dial_ratios) / len(chunk21_true_dial_ratios), 3),
        "chunk_21_inline_state_changes": chunk21_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "retired_in_chunk_21": [
            "trg_zurich_rectorate_payroll_shield (expired Beat 303, target npc_christoph_baumann)",
        ],
        "planted_in_chunk_21": [
            "trg_naic_bipartisan_floor_parity_lock (planted Beat 295, target npc_carla_mendez)",
            "trg_st_gallen_finma_restitution_rule (planted Beat 300, target npc_sabine_hofstetter)",
        ],
        "expired_triggers_total": len(expired_triggers),
        "active_miriam_triggers": [t.trigger_id for t in active_triggers if "npc_miriam" in t.targets],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "fountain_en_dashes": fountain_path.read_text(encoding="utf-8").count("\u2013"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk21_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_21.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_22_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 21 (SEASON 5 ACT III) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
