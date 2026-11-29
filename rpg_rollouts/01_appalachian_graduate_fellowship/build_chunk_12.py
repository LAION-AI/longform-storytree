"""Build, validate, fold, and export Chunk 12 - Season 3 Act II: The Seventy-Two-Hour Ballot
& Section 408 Washington (Beats 145-160) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 11 checkpoint (beat_count == 144), rebuilding Chunk 11 first
if world_state.json is absent or not at beat 144.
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


def build_beats_145_to_148() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 145-148 (Episode 5: The Rotterdam Dockets)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 145: Thu Jan 28, 2027 - 2:30 PM | Montpelier Public Reading Room | "The Dutch Anonymization Wall"
    # 5h 15m into the 72h sprint: Rotterdam's open 60-day housing-court dockets redact street names under GDPR,
    # creating a genuine obstacle ("no, and worse"). Friction between Nora and Hofstetter yields a clean
    # staggered-wave postal rollout natural experiment wholly outside EU Article 14.
    # =========================================================================
    p145 = (
        "Advancing five hours and fifteen minutes to 2:30 PM Thursday, January twenty-eighth inside Montpelier's public "
        "reading room wholly off Alder Ridge campus, I sit two chairs back beside my intact October 2028 Bern censure "
        "order and printed monograph preprint so zero Massachusetts consulting or European testing crosses my hands "
        "while Prof. Gert, Dr. Nora Lindholm, and Miriam download Rotterdam's open sixty-day municipal housing-court "
        "arrears dockets with Rachel Solis dialed in from Boston and Dr. Sabine Hofstetter live from Geneva. Watching "
        "Nora's frustration flare when Dutch GDPR privacy rules strip tenant names and street numbers down to four-digit "
        "postal codes, I wait quietly without steering her until Dr. Hofstetter points to the one public municipal table "
        "that breaks the impasse cleanly."
    )
    s145 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON",
        "",
        "Thin winter cloud dulls snow glare across tall municipal glass. Nora spins her laptop half-round toward Prof. Gert and Miriam, columns of four-digit Dutch postal codes glowing beside the red speakerphone lamp. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "flat_thursday_afternoon_winter_overcast_over_oak_desks",
                "atmosphere": "sharp_72_hour_data_impasse_over_dutch_gdpr_anonymization",
            },
            cause="Rotterdam open 60-day housing-court dockets hit European GDPR redaction limits during the 72-hour sprint",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_rotterdam_housing_dockets",
            magnitude=50,
            changes={
                "ownership_possession": "npc_nora_and_npc_prof_gert_pulled_from_public_dutch_court_index",
                "spatial_location": "montpelier_reading_room_oak_table",
                "functional_or_digital_state": "open_60_day_rotterdam_housing_court_arrears_files_anonymized_to_4_digit_postal_districts_under_gdpr",
            },
            cause="Nora and Prof. Gert pull Rotterdam's public 60-day municipal housing-court arrears dockets outside EU Article 14",
        ),
        "",
        "NORA",
        "Six hours straight pulling Dutch civil indexes, Dr. Hofstetter, and look what actually sits inside Rotterdam's open sixty-day housing-court dockets: zero account IDs, zero street numbers, zero tenant names, strictly four-digit postal districts stripped clean under European GDPR privacy rules! Even if arrears jump in February, Thomas Vermeer will smile at Carolyne Ostrowski's presidents on Sunday and blame generic winter rent inflation. Did nobody in Geneva check whether postal-level court tables can isolate Adaptive's forty-eight-hour pause?",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Check your tone before lecturing a Swiss constitutional rapporteur on privacy law, Dr. Lindholm. Citizens do not surrender basic GDPR dignity so American economists can win a weekend university ballot faster, and I will not touch one encrypted byte under EU Article Fourteen. Stop staring at individual rows like a prosecutor and think like the econometrician who just earned a Rule Nine doctorate on Friday.",
        "How did Rotterdam deploy Adaptive Civic Systems' portal across the municipality in late 2026? Not on one single night. Pull the open Rotterdam Municipal Procurement Gazette from October: they rolled Adaptive out in three staggered postal-district waves, November first, November fifteenth, and December first, while leaving two legacy control districts on plain municipal billing. If deferred fees spike strictly forty-five days after each separate wave date, winter rent inflation cannot move fourteen days three separate times. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=25,
            changes={
                "emotional": "razor_constitutional_breakthrough -> clipped_austere_command",
                "knowledge_gained": "rotterdam_staggered_three_wave_postal_rollout_gazette_enables_lawful_gdpr_compliant_identification",
            },
            cause="Hofstetter rebukes Nora's impatience over GDPR and identifies Rotterdam's public three-wave rollout gazette",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Oh, that is clean, Dr. Hofstetter! A textbook staggered difference-in-differences identification using purely public postal counts, zero PII, zero backend servers, and zero EU Article Fourteen overlap. Nora, remember how we nailed David Chen's indicator variable I-sub-three in Boston without touching sealed Connecticut names? Three rollout waves fourteen days apart give us an exact forty-five-day step signature no PR firm can explain away. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "icy_triumphant_lucidity -> humbled_razor_econometric_drive",
                "knowledge_gained": "rotterdam_three_wave_rollout_dates_isolate_day_45_arrears_under_gdpr",
            },
            cause="Nora recognizes the staggered-wave natural experiment breaks the GDPR anonymization wall cleanly",
        ),
        "",
        "PROF. GERT",
        "Fair rebuke taken cleanly, Dr. Hofstetter, and I already located Rotterdam's October Procurement Gazette on the Dutch open-parliament portal. Sixty-seven hours left before those four university presidents lock their electronic ballot, Nora. Shall we pull all three wave tables before supper?",
        "",
        "MIRIAM",
        "Pull Wave A first, Arthur, and keep Konrad right over there by the reading lamp with his coffee so nobody in Brussels can whisper Bern violation. Sorry about the snap earlier, Dr. Hofstetter; you just handed an anthropologist and two economists the cleanest public-law test of the winter. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "razor_daylight_focus -> steady_grounded_momentum",
            },
            cause="Trigger-free Miriam cools the room and backs the lawful staggered-wave public-court audit",
        ),
    ])
    beats.append((p145, {
        "turn_metadata": {
            "beat_id": 145,
            "scene_title": "The Dutch Anonymization Wall",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-01-28T14:30:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 - 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 15 minutes",
            "calendar_check": "Advances monotonically +5h 15m on Thu Jan 28, 2027 from 09:15Z to 14:30Z.",
            "why_cut_here": "Enters late right as GDPR anonymization stalls the 72-hour sprint, and cuts the instant Hofstetter's staggered-wave public procurement gazette unlocks a lawful identification design.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants granular Rotterdam court proof before Sunday noon; Hofstetter refuses any privacy shortcut and demands sharper econometric craft.",
                    "what_if_they_fail": "Vermeer dismisses postal-level arrears as generic winter inflation and six universities ratify the Stability Annex Sunday noon.",
                    "why_now": "Only 67.5 hours remain on the four-president electronic Consortium ballot.",
                },
                "value_charge_flip": "open_court_breakthrough: + -> obstructed -> newly viable",
                "active_opposition_and_clock": "67.5 hours until Sunday Jan 31 noon Consortium ballot; EU GDPR privacy redactions plus EU Article 14.",
                "someone_behaves_badly": "Nora snaps sharply at Dr. Sabine Hofstetter over GDPR redactions, and Hofstetter frostily dresses her down in front of the reading room.",
            },
            "core_problem": "IS: Open Dutch housing-court dockets redact tenant and address rows under GDPR; SHOULD: Proving Day-45 harm cleanly requires causal isolation without breaking European privacy or Article 14.",
            "pressure_and_dilemma": "Publishing crude district totals invites instant dismissal as winter inflation; waiting for individual records misses Sunday's noon cutoff completely.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Active under the 72-hour bypass clock; Ostrowski awaits verifiable Day-45 proof before confronting the four presidents.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Remains stayed on Beacon Hill sub-vendor tables under Suffolk's 7-day continuance through Tue Feb 2.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "suppressed_by_context",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Backend routing stays locked under EU Article 14 Exception #1; Hofstetter strictly honors both Article 14 and GDPR while pointing to public procurement wave dates.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Backend turnover stays paused under EU Article 14 Exception #1 while Vermeer prepares Washington talking points.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Rotterdam open housing-court dockets redact addresses to 4-digit postal codes under GDPR", "Rotterdam rolled Adaptive out in three staggered waves (Nov 1, Nov 15, Dec 1) plus two control districts"],
                    "falsely_believes": ["Staggered postal difference-in-differences alone will silence Vermeer's Brussels lawyers"],
                    "hides": ["Quick sting at Hofstetter's rebuke"],
                    "must_not_know": ["That four Consortium presidents will accelerate a Saturday Amherst pre-vote caucus"],
                    "nested_tom": ["Nora believes Hofstetter respects hard math more than apologies"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["Rotterdam's October Procurement Gazette lists three staggered postal waves wholly outside EU Article 14"],
                    "falsely_believes": ["Vermeer will not challenge postal-level matching until Wednesday's Washington hearing"],
                    "hides": ["Quiet approval seeing Nora pivot instantly from temper back to real econometrics"],
                    "must_not_know": ["That Brussels trade counsel is already preparing an Ecological Fallacy white paper"],
                    "nested_tom": ["Hofstetter believes Nora and Rachel can deliver clean wave math before Friday noon"],
                },
            },
            "cause_and_effect": "Because Beat 144's open Rotterdam housing-court dockets turn out to be GDPR-anonymized to four-digit postal codes, Hofstetter directs Nora and Rachel to Rotterdam's public three-wave rollout gazette for a lawful staggered difference-in-differences proof.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "obvious_cliche_reaction": "Apologizes for GDPR delays or hints at an off-record Dutch clerk leak.",
                    "original_chosen_reaction": "Rebukes Nora's impatience firmly in defense of citizen privacy law, then points her cleanly to public procurement rollout waves.",
                    "new_light_reframe": "Turns privacy compliance from an obstacle into a sharper methodological weapon.",
                    "voice_fingerprint_check": "Austere Swiss-German constitutional discipline.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Steady compliance discipline keeping two chairs back from operational spreadsheets.",
                    "whole_life_pressure": "Booking an unpaid personal coach ticket south once the Amherst and Washington schedules lock.",
                    "sensory_perceptions": {"sight": "Four-digit Dutch postal grids glowing on Nora's screen", "hearing": "Hofstetter's crisp Geneva rebuke over speaker", "touch_and_kinesthetics": "Cool stoneware rim in palm", "smell": "Old bindings and dark Sumatran coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 87 watching Nora and Rachel trap David Chen with clean public subscripts"],
                    "emotions": {"surface_emotion": "calm attentive stillness", "hidden_underlying_emotion": "quiet admiration for Hofstetter's rigor"},
                    "needs": ["Keep his Oct 2028 Bern rail unbroken while letting Nora and Rachel run the identification cleanly"],
                    "intentions": "Stay off the spreadsheets and listen for the causal seam.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Stung pride turning instantly into pure econometric flow.",
                    "whole_life_pressure": "Missed lunch and still carrying three days of Boston sleep debt.",
                    "sensory_perceptions": {"sight": "Redacted Dutch civil columns beside procurement wave dates", "hearing": "Rachel's excited confirmation from Boston", "touch_and_kinesthetics": "Quick keystrokes warming cold fingers", "smell": "Radiator dust and black coffee", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 14 stripping metadata off Lindqvist's Econometrica referee sheet"],
                    "emotions": {"surface_emotion": "bristling impatience -> razor focus", "hidden_underlying_emotion": "grudging respect for Hofstetter's refusal to cut legal corners"},
                    "needs": ["Run the three-wave Rotterdam difference-in-differences regression overnight"],
                    "intentions": "Download all three rollout wave tables with Gert and Rachel immediately.",
                    "internal_monologue": "She was right to snap back at me. Three staggered postal waves fourteen days apart beat raw names anyway because nobody can call a fourteen-day shift coincidence.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; attentive steadiness holding the room's temperature.",
                    "whole_life_pressure": "Drafting her concise sworn Senate testimony outline for Wednesday.",
                    "sensory_perceptions": {"sight": "Konrad resting both hands visibly beside his coffee mug", "hearing": "Gert's keyboard clacking on Dutch open-parliament pages", "touch_and_kinesthetics": "Warm wool sleeve along forearm", "smell": "Paper and dark roast", "taste": "Plain coffee"},
                    "triggered_memories": ["Beat 144 assuming Rotterdam dockets would match cleanly without redaction"],
                    "emotions": {"surface_emotion": "calm grounding warmth", "hidden_underlying_emotion": "quiet relief watching a real setback turn into stronger science"},
                    "needs": ["Keep the 72-hour sprint focused and clean"],
                    "intentions": "Help Prof. Gert collate Rotterdam's municipal rollout maps.",
                    "internal_monologue": "Of course European privacy law scrubbed the names. And thank goodness Sabine Hofstetter refuses to cheat, because a three-wave natural experiment is far harder for Vermeer to attack.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental satisfaction doing real archival craft at zero salary.",
                    "whole_life_pressure": "Left knee aching in overcast Vermont cold; promised Ruth home by seven.",
                    "sensory_perceptions": {"sight": "Dutch Procurement Gazette PDF loading crisp on municipal monitor", "hearing": "Radiator knocking quietly by the sill", "touch_and_kinesthetics": "Oak edge under elbows", "smell": "Old cloth covers and peppermint", "taste": "Mint lozenge"},
                    "triggered_memories": ["Pulling Massachusetts's 2025 Grant Appendix D in Beat 77"],
                    "emotions": {"surface_emotion": "dry archival relish", "hidden_underlying_emotion": "admiration for Hofstetter's constitutional spine"},
                    "needs": ["Pull Rotterdam's exact October wave boundaries cleanly before dusk"],
                    "intentions": "Export Wave A, B, and C postal lists straight to Nora and Rachel.",
                    "internal_monologue": "Sixty-seven hours on the clock and a Dutch procurement gazette beats a hundred thousand dollars of K Street retainers. Let us print Wave A.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Constitutional fidelity to GDPR and EU Article 14 driving surgical precision.",
                    "whole_life_pressure": "Eight-thirty PM Geneva evening desk stacked with Brussels ministry queries.",
                    "sensory_perceptions": {"sight": "Dark Lake Geneva sleet outside office glass", "hearing": "Montpelier speakerphone hum", "touch_and_kinesthetics": "Cool silver fountain pen", "smell": "Herbal tea", "taste": "Chamomile"},
                    "triggered_memories": ["Drafting EU open-interface clauses in 2025"],
                    "emotions": {"surface_emotion": "austere clinical poise", "hidden_underlying_emotion": "quiet confidence in Nora and Rachel's regression skill"},
                    "needs": ["Verify Antwerp's public court index next so Belgium backs Rotterdam"],
                    "intentions": "Request Antwerp's itemized municipal housing-court fee schedules cleanly through public clerk channels.",
                    "internal_monologue": "Americans always want raw names first. Wait until Antwerp's itemized municipal court columns arrive tomorrow morning.",
                    "offscreen_activity": "Files a formal public-record retrieval request with Antwerp's municipal civil-court clerk for itemized 60-day arrears schedules outside EU Article 14.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Provost's Reproducibility Mirror actively straining against her presidents' bypass.",
                    "whole_life_pressure": "Three department chairs emailing her hourly about February doctoral payroll.",
                    "sensory_perceptions": {"sight": "Amherst quad slush through provost window", "hearing": "Phone buzzing from President Richard Halstead's office", "touch_and_kinesthetics": "Tight grip on legal pad", "smell": "Stale office coffee", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 134 swearing Amherst will never repeat Basel's 2021 blind endorsement"],
                    "emotions": {"surface_emotion": "controlled executive tension", "hidden_underlying_emotion": "anger at four presidents accelerating behind her back"},
                    "needs": ["Hold off an early Amherst caucus until Nora finishes the Rotterdam proof"],
                    "intentions": "Take President Richard Halstead's afternoon call and buy twenty-four hours.",
                    "internal_monologue": "Richard Halstead is not corrupt; he is staring at a three-point-eight-million-dollar STEM lab hole. If Nora does not deliver ironclad numbers by tomorrow morning, he will close this vote early.",
                    "offscreen_activity": "Receives notice from President Richard Halstead that the four bypass presidents are calling a Saturday Amherst pre-vote caucus ahead of Sunday noon.",
                },
            ],
        },
        "screenplay_beat": {"script": s145},
        "player_handoff": {
            "active_dilemma": "GDPR anonymized Rotterdam's open 60-day housing-court dockets to four-digit postal codes, forcing Nora and Rachel into an overnight staggered three-wave difference-in-differences audit with 67 hours left.",
            "prompt": "Advance to Friday morning to inspect the overnight three-wave Rotterdam proof and see how Provost Ostrowski's Consortium board responds.",
        },
    }))

    # =========================================================================
    # BEAT 146: Fri Jan 29, 2027 - 10:15 AM | Montpelier Public Reading Room | "The Staggered Wave"
    # Overnight breakthrough: +11.8% Day 45-52 arrears cliff shifts exactly 14 days across all 3 Rotterdam waves!
    # Immediate counter-punch: Ostrowski warns President Richard Halstead accelerated a Saturday Amherst caucus
    # AND Vermeer's Brussels trade group dropped an "Ecological Fallacy" white paper on all six presidents.
    # =========================================================================
    p146 = (
        "Advancing nineteen hours and forty-five minutes across an intense overnight Montpelier and Boston regression run "
        "to 10:15 AM Friday, January twenty-ninth inside the sunlit public reading room, I set fresh stoneware mugs of "
        "openly bought Briggs dark Sumatran coffee on the side rail two chairs back from Nora's open spreadsheets so my "
        "October 2028 Bern censure remains spotless. Listening steadily as Nora and Rachel Solis present Rotterdam's "
        "three staggered postal-wave Day-Forty-Five arrears curves to Prof. Gert and Miriam, I watch Provost Carolyne "
        "Ostrowski break urgently onto the speakerphone from Amherst with both President Richard Halstead's accelerated "
        "caucus and Brussels's pre-emptive counter-paper."
    )
    s146 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Sharp Friday frost brightens oak tables. Nora lays three printed stair-step regression plots side by side as Rachel Solis's tired voice crackles beside Provost Carolyne Ostrowski's Amherst line. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_staggered_wave_proof",
            magnitude=75,
            changes={
                "ownership_possession": "npc_nora_and_npc_rachel_solis_printed_open_regression_dossier",
                "spatial_location": "montpelier_reading_room_oak_table",
                "functional_or_digital_state": "proves_11_8_percent_day_45_to_52_housing_court_arrears_spike_shifting_exact_14_days_across_rotterdam_waves_a_b_c",
            },
            cause="Nora and Rachel prove an 11.8% Day 45-52 housing-court arrears cliff across Rotterdam's three staggered waves without touching EU Article 14",
        ),
        "",
        "NORA",
        "Look at all three stair-step plots together, Carolyne, zero private data touched and zero EU Article Fourteen bytes opened. Wave A launched Adaptive Civic Systems on November first; housing-court arrears stayed flat through Day Thirty and jumped eleven-point-eight percent between December sixteenth and twenty-third. Wave B launched November fifteenth; flat through Day Thirty, then jumped eleven-point-eight percent exactly fourteen days later. Wave C launched December first; identical eleven-point-eight percent jump starting January fifteenth. Meanwhile Rotterdam's two plain-billing control districts stayed completely flat all winter. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "humbled_razor_econometric_drive -> exhausted_electric_certainty",
            },
            cause="Nora confirms the staggered three-wave causal signature across Rotterdam's public housing-court dockets",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "And every single decimal is open-source reproducible from Rotterdam's public court portal, Provost Ostrowski, p-value below zero-point-zero-zero-one. Thomas Vermeer's eighty-three-point-one percent Day-Thirty chart is purely an accounting shelf that dumps eleven-point-eight percent excess arrears onto working renters fifteen days after the ministry report closes.",
        "",
        "DEAN CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "Superb math, Dr. Lindholm and Dr. Solis, truly devastating, and now brace for why I called early. Twenty minutes ago, President Richard Halstead, who leads the four bypass presidents, moved our Consortium pre-vote caucus up to tomorrow night in Amherst ahead of Sunday's noon close. Worse, Thomas Vermeer's Brussels trade group just emailed all six university presidents a polished twelve-page 'Ecological Fallacy Rebuttal' arguing that district-level Dutch court totals merely reflect municipal January rent-index adjustments, NOT Adaptive's forty-eight-hour pause.",
        "Richard Halstead is sixty-two, a former engineering dean staring down a three-point-eight-million-dollar state STEM lab deficit and twelve unfunded doctoral seats. He is NOT a corrupt trustee, and he will NOT read an emailed PDF while K Street whispers about federal civic-AI infrastructure grants. If you want to stop Sunday's ballot, drive south to Amherst right now and meet Richard Halstead face-to-face at two-forty inside the public coffeehouse off Pleasant Street. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=25,
            changes={
                "emotional": "steel_academic_governance_resolve -> urgent_combative_focus",
                "knowledge_gained": "rotterdam_three_wave_11_8_percent_day_45_proof_and_brussels_ecological_fallacy_memo",
            },
            cause="Ostrowski sees the three-wave proof collide with Halstead's accelerated Amherst caucus and Brussels's Ecological Fallacy paper",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "knowledge_gained": "president_richard_halstead_leads_bypass_facing_3_8m_stem_deficit_and_vermeer_issued_ecological_fallacy_rebuttal",
            },
            cause="Konrad learns Halstead's real fiscal pressure and Vermeer's Ecological Fallacy counter-narrative",
        ),
        "",
        "PROF. GERT",
        "Keep Konrad wholly off university property in Amherst, Carolyne; Pleasant Street is municipal ground, two blocks outside campus lines, and he will not negotiate one comma of your grant. Go, Miriam and Nora. I will stay glued to Montpelier's terminal until Dr. Sabine Hofstetter's Belgian clerk records from Antwerp come through.",
        "",
        "MIRIAM",
        "Grab the printed wave charts and our travel thermos, Konrad. Three hours south down Interstate Ninety-One, and at two-forty we meet an engineering dean who actually knows how to read a graph.",
    ])
    beats.append((p146, {
        "turn_metadata": {
            "beat_id": 146,
            "scene_title": "The Staggered Wave",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-01-29T10:15:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 45 minutes",
            "calendar_check": "Advances monotonically +19h 45m from Thu Jan 28 14:30Z to Fri Jan 29 10:15Z.",
            "why_cut_here": "Cuts the instant Nora's 11.8% staggered-wave breakthrough meets Vermeer's Ecological Fallacy rebuttal and Halstead's accelerated Amherst caucus.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ostrowski needs Nora and Miriam in Amherst by 2:40 PM to reach President Richard Halstead before four presidents lock the vote Saturday night.",
                    "what_if_they_fail": "Halstead accepts Brussels's Ecological Fallacy rebuttal to plug his $3.8M STEM shortfall and ratifies the Interoperability Addendum Sunday noon.",
                    "why_now": "Halstead moved the pre-vote caucus up to Saturday evening and Vermeer's memo hit all six presidents' inboxes twenty minutes ago.",
                },
                "value_charge_flip": "empirical_proof: + -> immediately contested",
                "active_opposition_and_clock": "2:40 PM Pleasant Street meeting in Amherst; Saturday night Consortium caucus; Sunday Jan 31 noon close.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Hard 11.8% staggered-wave proof exists, yet Brussels pre-framed it as 'ecological fallacy' to four financially cornered university presidents; SHOULD: Scholarly governance cannot trade public denominators for a $3.8M budget patch.",
            "pressure_and_dilemma": "Calling Halstead corrupt drives him straight into K Street's arms; showing him dry tables without answering his $3.8M deficit loses his vote.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "firing",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Fires cleanly as Ostrowski arranges a direct face-to-face Amherst confrontation using Nora's raw staggered-wave proof.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk stay still locks Boston sub-vendor tables until Tuesday Feb 2 at 5:00 PM.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "suppressed_by_context",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Backend stays sealed under EU Article 14 Exception #1 while Hofstetter awaits Antwerp's itemized court fee schedules.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer's Brussels trade group fires pre-emptively with an Ecological Fallacy rebuttal while backend routing stays shielded under Article 14.",
                },
            ],
            "who_knows_what": {
                "npc_carolyne_ostrowski": {
                    "knows": ["Nora and Rachel proved an 11.8% Day-45 spike across three staggered Rotterdam waves", "Halstead moved the pre-vote caucus to Saturday night", "Vermeer's trade group sent an Ecological Fallacy rebuttal"],
                    "falsely_believes": ["Showing Halstead the printed curves at 2:40 will flip him cleanly in one hour"],
                    "hides": ["Genuine worry that Halstead's $3.8M STEM shortfall outweighs his academic skepticism"],
                    "must_not_know": ["What Antwerp's itemized Belgian heating-surcharge dockets will show tomorrow morning"],
                    "nested_tom": ["Ostrowski believes Halstead's engineering background makes him vulnerable to a clean staggered-wave chart"],
                },
                "npc_prof_gert": {
                    "knows": ["Pleasant Street sits safely off campus so Konrad's Bern and Alder Ridge bans remain spotless", "Hofstetter requested Antwerp's open court records"],
                    "falsely_believes": ["Antwerp will merely mirror Rotterdam's postal totals"],
                    "hides": ["Quiet pride watching his zero-dollar reading room outpace Brussels overnight"],
                    "must_not_know": ["That K Street is already drafting an omnibus backup clause in Washington"],
                    "nested_tom": ["Gert believes Halstead will respect Nora's math more than Ostrowski's memos"],
                },
            },
            "cause_and_effect": "Because Nora and Rachel confirm an 11.8% Day-45 spike shifting fourteen days across Rotterdam's three waves just as Halstead accelerates the Amherst caucus under Brussels's Ecological Fallacy paper, the team drives south to Amherst off-campus.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "obvious_cliche_reaction": "Calls President Halstead a corporate sellout and threatens to resign in protest.",
                    "original_chosen_reaction": "Explains Halstead's real $3.8M STEM lab deficit with unsentimental clarity and sets a direct off-campus Pleasant Street meeting.",
                    "new_light_reframe": "Grounds the four-president bypass in real public-university fiscal pressure rather than melodrama.",
                    "voice_fingerprint_check": "Crisp New England administrative realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Analytical recognition that an engineering dean's pride responds to falsifiable timing shifts, not slogans.",
                    "whole_life_pressure": "Three-hour icy drive south down I-91 to Amherst in Miriam's Subaru.",
                    "sensory_perceptions": {"sight": "Three identical stair-step curves printed crisp on bond paper", "hearing": "Ostrowski's brisk voice on speaker", "touch_and_kinesthetics": "Warm steel thermos cap", "smell": "Dark Sumatran steam and winter pine", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 130 hearing Ostrowski defend twelve doctoral stipends"],
                    "emotions": {"surface_emotion": "composed quiet alertness", "hidden_underlying_emotion": "sharp fascination with how Brussels framed the ecological fallacy"},
                    "needs": ["Remain strictly off campus and off grant negotiation while observing Halstead cleanly"],
                    "intentions": "Travel south to Pleasant Street keeping every Bern compliance rail intact.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Pure scholarly flow mixed with fierce irritation at Brussels misusing 'ecological fallacy.'",
                    "whole_life_pressure": "Zero sleep since Thursday morning; eyes dry behind spectacles.",
                    "sensory_perceptions": {"sight": "p < 0.001 printed clean at the bottom of Wave C", "hearing": "Ostrowski naming the Ecological Fallacy memo", "touch_and_kinesthetics": "Crisp cardstock binder edges", "smell": "Toner ink and black coffee", "taste": "Strong dark roast"},
                    "triggered_memories": ["Beat 87 putting David Chen's subscript on the Boston easel"],
                    "emotions": {"surface_emotion": "exhausted razor resolve", "hidden_underlying_emotion": "eager to face an actual engineer over real math"},
                    "needs": ["Put all three staggered waves in front of Richard Halstead before 3:00 PM"],
                    "intentions": "Drive to Amherst and dismantle Brussels's rent-inflation excuse.",
                    "internal_monologue": "Calling a fourteen-day staggered rollout shift an ecological fallacy is insulting to an engineering dean. Let Richard Halstead look at Wave A, B, and C with his own eyes.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; clear-eyed strategic calm.",
                    "whole_life_pressure": "Checking highway road-salt advisories down I-91 and packing for Washington.",
                    "sensory_perceptions": {"sight": "Bright frost over Montpelier rooftops", "hearing": "Gert's steady farewell", "touch_and_kinesthetics": "Car keys warm in coat pocket", "smell": "Coffee and cold wool", "taste": "Plain roast"},
                    "triggered_memories": ["Beat 134 watching Ostrowski wake up over Basel's 2021 lesson"],
                    "emotions": {"surface_emotion": "brisk confident steadiness", "hidden_underlying_emotion": "quiet appreciation for Prof. Gert holding the archive fort"},
                    "needs": ["Get Nora and Konrad safely to Amherst before 2:40 PM"],
                    "intentions": "Drive south and listen carefully to Halstead's real dilemma.",
                    "internal_monologue": "An engineering dean with a three-point-eight-million-dollar hole does not want a lecture. He wants to know whether signing Brussels's paper blows up his labs six months from now.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Protective vigilance guarding Konrad's off-campus boundary automatically.",
                    "whole_life_pressure": "Waiting on Hofstetter's Belgian clerk wire while keeping Montpelier's archive open.",
                    "sensory_perceptions": {"sight": "Wave charts vanishing neatly into Nora's satchel", "hearing": "Subaru engine starting outside in crisp snow", "touch_and_kinesthetics": "Warm teacup in hands", "smell": "Paper and tea", "taste": "Black tea"},
                    "triggered_memories": ["Beat 55 watching Arthur Caldwell squirm over 2019"],
                    "emotions": {"surface_emotion": "dry steadiness", "hidden_underlying_emotion": "quiet excitement for Antwerp's court files"},
                    "needs": ["Stay on Montpelier's line until Geneva transmits Belgium's clerk return"],
                    "intentions": "Monitor Hofstetter's inbox and K Street's federal filings while they drive south.",
                    "internal_monologue": "Pleasant Street keeps Konrad clean of campus soil, and if Sabine Hofstetter's Belgian clerk records arrive by tomorrow morning, Vermeer's ecological fallacy dies in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_richard_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-year public-university fiscal stewardship colliding with engineering skepticism.",
                    "whole_life_pressure": "Board of Regents finance subcommittee demanding a $3.8M STEM lab balance by Feb 1.",
                    "sensory_perceptions": {"sight": "Printed Brussels Ecological Fallacy memo on mahogany desk", "hearing": "Provost Ostrowski requesting a 2:40 off-campus coffee", "touch_and_kinesthetics": "Worn brass fountain pen", "smell": "Cedar desk polish", "taste": "Black coffee"},
                    "triggered_memories": ["Losing two federal infrastructure grants in 2024 over delayed consortium compliance"],
                    "emotions": {"surface_emotion": "weary decisive impatience", "hidden_underlying_emotion": "nagging unease over K Street lobbyists calling his office directly"},
                    "needs": ["Close the $900k Consortium grant cleanly without exposing his campus to federal audit blowback"],
                    "intentions": "Hear Ostrowski's economist out for thirty minutes at 2:40, then keep Saturday's caucus moving.",
                    "internal_monologue": "Carolyne thinks I enjoy taking calls from Washington trade reps. I have twelve doctoral students and a three-point-eight-million-dollar lab shortfall. Show me actual math at two-forty, or get out of my way.",
                    "offscreen_activity": "Reads Adaptive's Ecological Fallacy white paper and walks two blocks off campus toward Pleasant Street Coffeehouse.",
                },
            ],
        },
        "screenplay_beat": {"script": s146},
        "player_handoff": {
            "active_dilemma": "President Richard Halstead moved the Consortium caucus to Saturday night armed with Brussels's Ecological Fallacy memo while facing a real $3.8M STEM shortfall.",
            "prompt": "Arrive at Amherst's off-campus Pleasant Street Coffeehouse at 2:40 PM while keeping your October 2028 Bern censure and campus ban 100% spotless.",
        },
    }))

    # =========================================================================
    # BEAT 147: Fri Jan 29, 2027 - 2:40 PM | Amherst Pleasant Street Coffeehouse | "The Four-Million-Dollar Deficit"
    # Fresh grounded adult NPC President Richard Halstead (62). Genuine friction ("someone behaves badly"):
    # Halstead bluntly dresses down Ostrowski and Nora over real university payroll vs moral applause.
    # Ostrowski fires trg_provost_annex_mirror laying Rotterdam's staggered waves on the table.
    # =========================================================================
    p147 = (
        "Advancing four hours and twenty-five minutes down Interstate Ninety-One to 2:40 PM inside the public Pleasant "
        "Street Coffeehouse two full blocks off Amherst university grounds, I take a quiet corner table two tables back "
        "from the main booth with my winter coat folded across my knees and my October 2028 Bern censure order tucked "
        "visibly inside my open monograph preprint, saying not one word about university grants or contracts. Watching "
        "Provost Carolyne Ostrowski introduce Dr. Nora Lindholm and Miriam to Consortium bypass leader President Richard "
        "Halstead, I study the sixty-two-year-old former engineering dean closely as he cuts straight through polite "
        "academic courtesy and puts his three-point-eight-million-dollar lab shortfall squarely onto the pine table."
    )
    s147 = "\n".join([
        "INT. AMHERST PLEASANT STREET COFFEEHOUSE - AFTERNOON",
        "",
        "Afternoon sleet taps storefront glass two blocks off university land. President Richard Halstead, sixty-two, steel-gray hair clipped short above a worn tweed coat, sets Adaptive's glossy Ecological Fallacy memo beside his plain paper cup as Konrad sits silently two tables back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_amherst_coffeehouse",
            magnitude=25,
            changes={
                "lighting": "silver_january_sleet_light_over_maple_booths",
                "atmosphere": "blunt_fiscal_collision_between_university_budgets_and_open_denominators",
                "access_security": "public_municipal_amherst_coffeehouse_wholly_off_university_campus",
            },
            cause="President Richard Halstead meets Ostrowski, Nora, and Miriam off campus while Konrad observes silently two tables back",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_richard_halstead",
            magnitude=50,
            changes={
                "location": "amherst_coffeehouse",
                "age": 62,
                "role": "northeast_consortium_bypass_university_president",
                "emotional": "weary_decisive_impatience -> blunt_unsentimental_defiance",
            },
            cause="President Halstead enters Season 3 defending real public-university budgets against perceived Boston activism",
        ),
        "",
        "PRESIDENT RICHARD HALSTEAD",
        "Let me buy everyone ten minutes by being rude first, Carolyne. I know who is sitting two tables back with his coat on, and I appreciate Mr. Lindner staying off campus soil and out of our grant business. Now stop whispering about Washington lobbyists like I took an envelope in a parking garage. Nobody from K Street threatened me.",
        "They stated one plain budget fact every state-university president already knows: February's federal civic-AI infrastructure pool favors consortia running standardized interoperability terms. My engineering college is staring down a three-point-eight-million-dollar state shortfall on Monday morning, and Beacon Hill's nine hundred thousand dollars keeps twelve junior fellows paid across three campuses. Dr. Lindholm, I read Adaptive's Ecological Fallacy brief in the car. Tell me in ninety seconds why I should blow up twelve real salaries over anonymized Dutch postal totals. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=25,
            changes={
                "location": "amherst_coffeehouse",
                "emotional": "urgent_combative_focus -> flint_provost_pride",
            },
            cause="Halstead bluntly challenges Ostrowski's leadership in front of Nora and Miriam",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Because if you ratify Brussels's rewritten Interoperability Addendum on Sunday without raw attrition logs, Richard, you are not saving your engineering labs; you are signing six public universities onto a concealed consumer fee defect five days before a United States Senate hearing. Look at Dr. Lindholm's printed sheet, not Adaptive's slick cover page. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_provost_annex_mirror",
            trigger_id="trg_provost_annex_mirror",
            targets=["npc_carolyne_ostrowski"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "confronting_bypass_president_halstead_with_staggered_wave_proof",
            },
            cause="Provost Ostrowski fires trg_provost_annex_mirror placing raw Rotterdam wave proof directly before President Halstead",
        ),
        "",
        "NORA",
        "Skip the rhetoric, President Halstead, you were an engineering dean for fifteen years. Look at three curves from Rotterdam's open housing-court dockets: Wave A launched November first, Wave B November fifteenth, Wave C December first. Every single wave stays flat at Day Thirty and spikes eleven-point-eight percent between Day Forty-Five and Day Fifty-Two, shifting exactly fourteen days each time while Rotterdam's plain-billing control districts stay dead flat. Brussels's memo blames a January first municipal rent adjustment. Since when does a January first rent adjustment shift by fourteen days three times in a row to match Thomas Vermeer's rollout calendar?",
        "",
        "Halstead does not brush the page away. He pulls reading glasses from his tweed breast pocket and studies the three offset peaks with dry, unmistakably irritated attention. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_richard_halstead",
            magnitude=25,
            changes={
                "knowledge_gained": "rotterdam_three_wave_14_day_shift_contradicts_january_1_rent_index_excuse",
                "emotional": "blunt_unsentimental_defiance -> stung_engineering_skepticism",
            },
            cause="Nora's fourteen-day staggered wave offset catches Halstead's engineering eye immediately",
        ),
        "",
        "PRESIDENT RICHARD HALSTEAD",
        "Hmph. Clever chart, Dr. Lindholm, I grant you that much. Still, municipal court totals in Rotterdam combine rent, heating, and local water arrears into one bucket, and Adaptive's Boston counsel just texted me that they will send our caucus a European municipal reconciliation statement by six o'clock explaining that offset. I am NOT canceling tomorrow's caucus off one afternoon graph, Carolyne. Give me something by six-twenty tonight that survives a federal indirect-cost audit, or four presidents vote Sunday noon.",
        "",
        "MIRIAM",
        "Fair engineering standard, President Halstead: six-twenty tonight at the public veranda down the street, once you read whatever Boston sends you. Let us see whether Adaptive's reconciliation actually moves a fourteen-day clock.",
    ])
    beats.append((p147, {
        "turn_metadata": {
            "beat_id": 147,
            "scene_title": "The Four-Million-Dollar Deficit",
            "location_id": "loc_amherst_coffeehouse",
            "in_world_timestamp": "2027-01-29T14:40:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 - 2:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 25 minutes",
            "calendar_check": "Advances monotonically +4h 25m on Fri Jan 29, 2027 from 10:15Z to 14:40Z.",
            "why_cut_here": "Enters late as Halstead cuts through academic niceties with his $3.8M STEM shortfall, and cuts when he sets a 6:20 PM verification threshold awaiting Adaptive's European reconciliation memo.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ostrowski and Nora want Halstead to halt the bypass vote; Halstead wants ironclad proof that won't sacrifice $3.8M in STEM labs and 12 fellowships needlessly.",
                    "what_if_they_fail": "Halstead rallies the four bypass presidents Saturday night and signs Adaptive's Interoperability Addendum Sunday noon.",
                    "why_now": "Adaptive's Boston counsel is delivering a 6:00 PM reconciliation memo straight into Halstead's pre-caucus folder.",
                },
                "value_charge_flip": "halstead_certainty: + -> cracked_but_unfolded",
                "active_opposition_and_clock": "6:20 PM Amherst Inn veranda follow-up; Saturday evening Consortium caucus; Sunday Jan 31 noon ballot.",
                "someone_behaves_badly": "President Halstead brusquely cuts off Ostrowski in a public coffeehouse, mocking whispers of parking-garage bribes and demanding Nora justify costing twelve fellows their salaries in ninety seconds.",
            },
            "core_problem": "IS: Halstead is an honest pragmatist genuinely squeezed by a $3.8M STEM deficit who spotted Rotterdam's combined rent/utility court bucket; SHOULD: Federal-grant stewardship cannot ignore a 14-day staggered defect.",
            "pressure_and_dilemma": "Halstead cannot cancel the vote without risking twelve doctoral lines; he cannot sign blindly without exposing his university to federal audit liability.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "firing",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Fires cleanly as Ostrowski lays Nora's three-wave curves beside Adaptive's Ecological Fallacy brief.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Boston sub-vendor tables remain stayed until Tuesday Feb 2 at 5:00 PM.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "suppressed_by_context",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter's Belgian court clerk request is still processing overnight in Antwerp.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer's Boston counsel counters Nora's wave plot by exploiting Rotterdam's combined rent/utility court bucket.",
                },
            ],
            "who_knows_what": {
                "npc_richard_halstead": {
                    "knows": ["Nora's three-wave Rotterdam plot shifts 14 days three times", "Rotterdam's public housing-court docket combines rent, heat, and water", "Adaptive's Boston counsel promised a 6:00 PM reconciliation note"],
                    "falsely_believes": ["Adaptive's 6:00 PM memo will cleanly separate municipal rent increases from utility arrears"],
                    "hides": ["Genuine irritation at feeling cornered between K Street promises and Carolyne Ostrowski"],
                    "must_not_know": ["That Antwerp's public housing-court dockets itemize heating surcharges separately from rent"],
                    "nested_tom": ["Halstead believes Nora's math is real enough that Brussels's 6:00 PM reply had better be airtight"],
                },
                "npc_nora": {
                    "knows": ["Halstead noticed Rotterdam's combined rent/utility bucket immediately", "Halstead respects engineering evidence over moral lectures"],
                    "falsely_believes": ["Adaptive's 6:00 PM memo will be easy to refute on Rotterdam data alone"],
                    "hides": ["Genuine respect for how tough and unsentimental Halstead is"],
                    "must_not_know": ["That Antwerp's itemized heating column is about to arrive tomorrow morning"],
                    "nested_tom": ["Nora believes Halstead is one verifiable proof away from demanding a full roll-call disclosure"],
                },
            },
            "cause_and_effect": "Because Nora presents Rotterdam's 14-day staggered offset while Halstead spots Rotterdam's combined rent/utility court bucket, Halstead sets a 6:20 PM off-campus test awaiting Adaptive's reconciliation memo.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_richard_halstead",
                    "obvious_cliche_reaction": "Dismisses the chart angrily as fake news or caves instantly to Nora's speech.",
                    "original_chosen_reaction": "Concedes the fourteen-day offset catches his engineer's eye, then nails the real methodological weakness (Rotterdam's combined rent/utility bucket) and sets a 6:20 PM test.",
                    "new_light_reframe": "Elevates Halstead into a formidable, intelligent institutional gatekeeper.",
                    "voice_fingerprint_check": "Blunt former engineering dean grounded in budgets and error bars.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp psychological reading of Halstead's true vulnerability: federal indirect-cost audit exposure, not campus speeches.",
                    "whole_life_pressure": "Amherst inn check-in waiting down the snowy block before dark.",
                    "sensory_perceptions": {"sight": "Halstead lifting wire reading glasses to trace Wave A, B, and C", "hearing": "Espresso grinder humming behind the counter", "touch_and_kinesthetics": "Folded wool coat across knees", "smell": "Roast beans and wet wool", "taste": "Plain hot tea"},
                    "triggered_memories": ["Beat 18 Basel's 2021-2024 co-funding stain hitting Helene Keller's medical fellowships"],
                    "emotions": {"surface_emotion": "quiet detached poise", "hidden_underlying_emotion": "respect for Halstead's sharp methodological pushback"},
                    "needs": ["Keep Bern compliance spotless while spotting the exact fiduciary lever for 6:20 PM"],
                    "intentions": "Observe silently without crossing a single university grant rail.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_richard_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Deep protective pride over his engineering college's federal grant standing.",
                    "whole_life_pressure": "Regents finance chair expecting his signed consortium projection by Monday 8:00 AM.",
                    "sensory_perceptions": {"sight": "Three identical stair-step curves printed clean beside his paper cup", "hearing": "Sleet tapping Pleasant Street glass", "touch_and_kinesthetics": "Worn tweed cuff resting on table edge", "smell": "Coffee and damp cedar", "taste": "Black coffee"},
                    "triggered_memories": ["Auditing lab overhead compliance during his years as engineering dean"],
                    "emotions": {"surface_emotion": "brusque impatience", "hidden_underlying_emotion": "sharp unease that Brussels's rent-index memo did not explain a fourteen-day shift"},
                    "needs": ["Force Adaptive's Boston counsel to prove the offset comes from municipal rent, not hidden fees"],
                    "intentions": "Demand a clean reconciliation from Adaptive by 6:00 PM before meeting Ostrowski again at 6:20.",
                    "internal_monologue": "A January first rent adjustment does not hop fourteen days three times like a clock. If Brussels feeds me fluff at six o'clock, I have a much bigger problem than Carolyne Ostrowski.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Provost's Reproducibility Mirror firing steadily.",
                    "whole_life_pressure": "Phone buzzing with two undecided presidents asking how Halstead reacted.",
                    "sensory_perceptions": {"sight": "Halstead's brow creasing over Wave B", "hearing": "Nora's crisp fourteen-day question", "touch_and_kinesthetics": "Leather portfolio edge", "smell": "Espresso steam", "taste": "Tepid tea"},
                    "triggered_memories": ["Beat 130 telling Nora twelve stipends are not a cartoon bribe"],
                    "emotions": {"surface_emotion": "composed flint steadiness", "hidden_underlying_emotion": "surge of hope seeing Halstead actually put on his reading glasses"},
                    "needs": ["Hold Halstead to a real 6:20 PM audit test"],
                    "intentions": "Forward Halstead's 6:00 PM Adaptive reply straight to Nora and Miriam.",
                    "internal_monologue": "He put his glasses on. Richard never puts his glasses on unless the math actually rattled him.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Competitive respect meeting a sharp opponent.",
                    "whole_life_pressure": "Running on black coffee and adrenaline with 45 hours left to Sunday noon.",
                    "sensory_perceptions": {"sight": "Halstead tapping Rotterdam's combined court bucket note", "hearing": "Miriam locking 6:20 PM cleanly", "touch_and_kinesthetics": "Warm ceramic mug", "smell": "Coffee and sleet air", "taste": "Strong espresso"},
                    "triggered_memories": ["Beat 131 earning her Rule 9 doctorate without an NDA"],
                    "emotions": {"surface_emotion": "alert clinical respect", "hidden_underlying_emotion": "frustration that Rotterdam combines rent and heating in one civil docket"},
                    "needs": ["Find a way to separate heating surcharges from base rent before Sunday noon"],
                    "intentions": "Check in with Prof. Gert and Geneva about Antwerp's docket schema before 6:20.",
                    "internal_monologue": "He nailed the exact remaining confounder in sixty seconds flat. If Antwerp separates heating surcharges from rent, this entire caucus flips.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; grounded ethnographic attention to Halstead's genuine pride.",
                    "whole_life_pressure": "Needs to check into the Amherst guesthouse before sleet turns to freezing rain.",
                    "sensory_perceptions": {"sight": "Konrad sitting peacefully two tables back beside his Bern slip", "hearing": "Halstead's blunt engineering cadence", "touch_and_kinesthetics": "Warm wool scarf", "smell": "Roast coffee", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 129 Tobias warning them not to treat seasoned university leaders like cartoon villains"],
                    "emotions": {"surface_emotion": "calm grounded readiness", "hidden_underlying_emotion": "quiet pride in how cleanly Nora held the table"},
                    "needs": ["Keep 6:20 PM anchored strictly in public-audit stakes Halstead actually cares about"],
                    "intentions": "Walk back to the Amherst Inn veranda and wait for Adaptive's 6:00 PM response.",
                    "internal_monologue": "Halstead is not protecting Brussels; he is protecting his engineering labs. Show him that Brussels threatens his federal grant standing, and he stops fighting us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Technocratic conviction defending Adaptive Retention Scaffolding before Washington.",
                    "whole_life_pressure": "Arriving at Reagan National Airport ahead of Monday Senate briefings.",
                    "sensory_perceptions": {"sight": "Potomac rain through terminal glass", "hearing": "Boston counsel calling about Halstead's 6:00 PM request", "touch_and_kinesthetics": "Sleek leather folio", "smell": "Airport espresso", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 138 staking his pride against Konrad's monograph correction"],
                    "emotions": {"surface_emotion": "cool metropolitan assurance", "hidden_underlying_emotion": "sharp annoyance that Nora found Rotterdam's staggered waves"},
                    "needs": ["Hold Halstead's four presidents through Sunday noon without surrendering line twelve"],
                    "intentions": "Instruct Boston counsel to invoke EU Article 14 privacy limits on Rotterdam's municipal reconciliation rather than releasing Day-45 splits.",
                    "internal_monologue": "Staggered waves were clever, Dr. Lindholm, yet Rotterdam's civil court does not separate heating from rent. Keep Boston's letter polite, cite European privacy law, and close the six-campus vote Sunday.",
                    "offscreen_activity": "Directs Boston counsel to send Halstead a polite 6:00 PM letter citing European privacy limits instead of itemized Day-45 figures.",
                },
            ],
        },
        "screenplay_beat": {"script": s147},
        "player_handoff": {
            "active_dilemma": "President Richard Halstead conceded Rotterdam's 14-day offset rattled him, yet demanded proof by 6:20 PM that survives federal indirect-cost audit scrutiny once Adaptive sends its 6:00 PM reply.",
            "prompt": "Meet Halstead and Ostrowski on the off-campus Amherst Inn public veranda at 6:20 PM and plant a rigorous fiduciary mirror strictly within your October 2028 Bern rail.",
        },
    }))

    # =========================================================================
    # BEAT 148: Fri Jan 29, 2027 - 6:20 PM | Amherst Inn Public Veranda Lounge | "The Ecological Fallacy"
    # PLANTING NEW TRIGGER #1: trg_consortium_fiduciary_ledger_rule (target: npc_richard_halstead, 24h clock).
    # Adaptive's 6:00 PM reply dodges the 14-day shift citing EU privacy! Strictly as an unpaid author off campus,
    # Konrad cites Beat 18's Basel 2021-2024 audit & asks what happens to Halstead's federal NSF/civic-AI standing
    # if 6 presidents sign a gag hiding a staggered fee defect five days before Senate sworn testimony.
    # =========================================================================
    p148 = (
        "Advancing three hours and forty minutes into freezing dusk at 6:20 PM inside the glass-enclosed public veranda "
        "lounge of the Amherst Inn wholly off university grounds, I stay seated strictly at the adjacent maple table with "
        "my October 2028 Bern censure order untouched beside my closed preprint while President Richard Halstead reads "
        "Adaptive Civic Systems' six-o'clock reply aloud to Provost Carolyne Ostrowski, Nora, and Miriam. Seeing his "
        "mouth tighten as Brussels dodges the fourteen-day wave offset behind vague European privacy language, I wait "
        "until Halstead glances directly over at me and ask one plain, uncadenced scholar's question: recalling Basel's "
        "2021-to-2024 co-funding freeze, if six public universities sign a rewritten Interoperability Addendum without "
        "recorded roll-call disclosure of K Street's civic-AI calls and line twelve stripped, what happens to his "
        "engineering college's federal NSF indirect-cost audit standing the morning Rotterdam and Antwerp's court "
        "ledgers hit the United States Senate record, unless Adaptive produces certified European court reconciliations "
        "before Sunday noon proving municipal rent caused the offset?"
    )
    s148 = "\n".join([
        "INT. AMHERST INN PUBLIC VERANDA LOUNGE - NIGHT",
        "",
        "Freezing rain stipples tall veranda panes. President Richard Halstead sets his glowing tablet face-up beside Provost Ostrowski's teacup, his engineer's skepticism hardening into cold irritation as Konrad sits cleanly at the neighboring public table. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_amherst_inn_veranda",
            magnitude=25,
            changes={
                "lighting": "warm_amber_wall_sconces_against_freezing_amherst_rain",
                "atmosphere": "taut_fiduciary_reckoning_after_brussels_evasive_six_pm_letter",
                "access_security": "public_town_inn_lounge_outside_university_jurisdiction",
            },
            cause="Adaptive's 6:00 PM letter evades Halstead's fourteen-day staggered-wave question",
        ),
        "",
        "PRESIDENT RICHARD HALSTEAD",
        "Read paragraph two of Boston counsel's six-o'clock reply, Carolyne, because it insulted my intelligence. I asked Adaptive Civic Systems one straightforward engineering question: produce municipal reconciliation numbers proving Rotterdam's fourteen-day offset came from base rent rather than deferred heating fees. They wrote back three paragraphs of diplomatic velvet citing 'European privacy harmonization' and reminding me that Beacon Hill's nine hundred thousand dollars expires at noon Sunday.",
        "And Mr. Lindner, sitting cleanly at the next table without touching my grant paper, just hit the exact nerve my own general counsel missed. I read Basel's December fourth restitution docket last week after Beat Eighteen's 2021 co-funding freeze stalled three innocent Swiss medical fellowships. If I lead four public-university presidents into signing an interoperability muzzle on Sunday, and Wednesday morning a Senate Commerce panel enters certified European court records proving a concealed Day-Forty-Five fee defect, federal NSF indirect-cost auditors will tear my engineering college apart for five years. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_fiduciary_ledger_rule",
            trigger_id="trg_consortium_fiduciary_ledger_rule",
            targets=["npc_richard_halstead"],
            magnitude=75,
            changes={
                "name": "The President's Federal-Audit Mirror",
                "activation_status": "planted",
                "condition": "Whenever Provost Carolyne Ostrowski or Beacon Hill underwriters pitch the rewritten $900k Interoperability Addendum for electronic university ratification while Rotterdam and Antwerp open 60-day municipal housing-court dockets show verifiable Day-45 fee spikes contradicting Adaptive's Day-30 summary, President Richard Halstead's twenty-year public-audit and federal-grant compliance instinct compels him to demand recorded public roll-call disclosure of every K Street civic-AI call and complete removal of line twelve before casting any binding ratification vote.",
                "exceptions": [
                    "Suspended if Adaptive Civic Systems produces certified European municipal court reconciliations before Sunday Jan 31 noon proving the Day-45 arrears spike stems from unrelated municipal rent increases rather than Adaptive's 48-hour deferred tier",
                    "Voided immediately if Konrad Lindner attends campus governance sessions, advises trustees, or crosses his permanent Alder Ridge campus ban or October 2028 Swiss censure",
                ],
                "hard_invariants": [
                    "President Halstead guards his university's federal research standing and faculty payroll unsentimentally and never turns into a soft idealist",
                    "Cannot be dissolved until the six-university Consortium either strikes the confidentiality/interoperability muzzle publicly or formally rejects the $900k Beacon Hill charter",
                ],
                "cooldown_or_timer_hours": 24.0,
                "intensity_driver": "triggered_by_brussels_evasive_6pm_letter_and_nsf_indirect_cost_exposure",
            },
            cause="Konrad's unpaid off-campus Basel co-funding question plants trg_consortium_fiduciary_ledger_rule on President Halstead with a 24h Sunday-noon clock",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_richard_halstead",
            magnitude=50,
            changes={
                "location": "amherst_inn_veranda",
                "emotional": "stung_engineering_skepticism -> cold_fiduciary_resolve",
                "cognitive_beliefs": "refuses_to_expose_university_federal_nsf_audits_to_a_2021_basel_style_co_funding_scandal",
            },
            cause="Halstead locks onto the federal NSF indirect-cost audit risk exposed by Brussels's refusal to answer the 14-day wave shift",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Thank you, Richard. Hear me clearly: I am not asking you to cancel Sunday's vote tonight without giving Thomas Vermeer his fair chance. Call a formal public verification session before Sunday noon at Amherst Town Hall where Adaptive either lays certified municipal reconciliations onto the table proving rent caused that spike, OR all six presidents log every K Street civic-AI call onto our public minutes and vote on striking line twelve in daylight.",
        "",
        "PRESIDENT RICHARD HALSTEAD",
        "Done. Sunday morning at eleven-thirty inside Amherst Town Hall's municipal assembly room, open public observation gallery so Mr. Lindner stays wholly off university property and inside his Swiss order. I am emailing Thomas Vermeer in Washington right now: thirty-six hours to put certified European court numbers proving rent caused that offset onto the table. If he brings velvet instead of numbers, I flip my own vote in public roll call, even if Beacon Hill walks out with every dime of that nine hundred thousand dollars. Good night, all of you.",
        "",
        "Halstead buttons his tweed coat briskly and exits into the freezing rain. Nora lets out a sharp, tired laugh beside Miriam.",
        "",
        "NORA",
        "Did you just watch a sixty-two-year-old bypass leader hand Thomas Vermeer a thirty-six-hour audit ultimatum without one raised voice? Now all we need before Sunday eleven-thirty is Dr. Sabine Hofstetter's Belgian clerk records from Antwerp separating heating surcharges from base rent. Go check into your room upstairs, Miriam and Konrad; I am staying down here by the fireplace waiting on Geneva's wire.",
        "",
        "MIRIAM",
        "Get four hours of real sleep yourself, Dr. Lindholm, or you will miss half a decimal tomorrow. Come upstairs, Konrad; freezing rain just turned Route Nine to glass, and nobody is dialing us before morning.",
    ])
    beats.append((p148, {
        "turn_metadata": {
            "beat_id": 148,
            "scene_title": "The Ecological Fallacy",
            "location_id": "loc_amherst_inn_veranda",
            "in_world_timestamp": "2027-01-29T18:20:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 - 6:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 40 minutes",
            "calendar_check": "Advances monotonically +3h 40m on Fri Jan 29, 2027 from 14:40Z to 18:20Z.",
            "why_cut_here": "Cuts the instant Halstead plants his own 11:30 AM Sunday public Town Hall ultimatum on Vermeer, locking trg_consortium_fiduciary_ledger_rule onto the 24-hour weekend horizon.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Ostrowski want Halstead to test Adaptive's 6:00 PM dodge against federal-grant audit standards; Halstead wants certified proof rather than Brussels velvet.",
                    "what_if_they_fail": "If Vermeer actually produces clean rent reconciliations or Antwerp fails to separate heat from rent, Halstead still votes yes Sunday noon.",
                    "why_now": "Adaptive's 6:00 PM letter just failed Halstead's engineering test.",
                },
                "value_charge_flip": "bypass_coalition_unity: + -> fractured_into_daylight_test",
                "active_opposition_and_clock": "Sun Jan 31 11:30 AM Amherst Town Hall open verification before 12:00 PM ballot close; Antwerp court clerk records still pending.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Brussels dodged Halstead's direct engineering question with vague privacy velvet; SHOULD: Public universities cannot gamble five years of federal NSF audit standing on an unverified $900k annex.",
            "pressure_and_dilemma": "Halstead risks losing $900k and twelve real doctoral stipends on Sunday if he strikes line twelve; signing blindly risks a Basel-2021 federal audit disaster.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "firing",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Ostrowski locks the public Town Hall venue alongside Halstead's newly planted fiduciary trigger.",
                },
                {
                    "trigger_id": "trg_consortium_fiduciary_ledger_rule",
                    "status": "firing",
                    "targets": ["npc_richard_halstead"],
                    "interaction_or_collision": "Newly planted via Konrad's unpaid off-campus Beat 18 Basel co-funding parallel; carries explicit Rent-Reconciliation Exception #1 and Konrad-Ban Exception #2.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Boston sub-vendor tables stay frozen until Suffolk stay expires Tuesday Feb 2 at 5:00 PM.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "suppressed_by_context",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Rotterdam backend stays sealed under EU Article 14 Exception #1 while Antwerp's public clerk records approach morning delivery.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Halstead's email now puts Vermeer on a 36-hour public verification clock in Amherst.",
                },
            ],
            "who_knows_what": {
                "npc_richard_halstead": {
                    "knows": ["Adaptive's 6:00 PM letter dodged the 14-day wave shift behind vague privacy talk", "Signing a hidden fee defect threatens federal NSF indirect-cost audits like Basel's 2021 freeze"],
                    "falsely_believes": ["Vermeer might compromise and drop line twelve rather than lose six universities"],
                    "hides": ["Genuine dread at having to tell three department chairs Monday if Beacon Hill pulls $900k"],
                    "must_not_know": ["That Vermeer is fully prepared to pull the $900k to give K Street a Washington talking point"],
                    "nested_tom": ["Halstead believes Konrad respected his off-campus boundary precisely because he had nothing to hide"],
                },
                "npc_carolyne_ostrowski": {
                    "knows": ["Halstead moved the final verification to open Amherst Town Hall at 11:30 AM Sunday", "Halstead is willing to flip publicly if Vermeer fails to prove rent caused the offset"],
                    "falsely_believes": ["Winning Sunday's 5-1 vote solves the Consortium crisis cleanly"],
                    "hides": ["Profound relief mixed with real dread over losing twelve doctoral lines if Adaptive walks"],
                    "must_not_know": ["That K Street will weaponize Adaptive's $900k withdrawal on Capitol Hill Monday"],
                    "nested_tom": ["Ostrowski believes Halstead respects her far more tonight than he did at two-forty"],
                },
            },
            "cause_and_effect": "Because Adaptive's 6:00 PM letter evades the 14-day shift and Konrad cites Beat 18's Basel co-funding freeze strictly off campus, Halstead's federal-audit instinct locks onto trg_consortium_fiduciary_ledger_rule and sets an 11:30 AM Sunday public Town Hall reckoning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_richard_halstead",
                    "obvious_cliche_reaction": "Dramatically tears up the contract on the spot and vows loyalty to Nora.",
                    "original_chosen_reaction": "Gives Vermeer a fair, rigorous 36-hour chance to prove municipal rent caused the offset while openly preparing to eat the $900k loss if Brussels fails.",
                    "new_light_reframe": "Preserves Halstead's austere institutional integrity and makes Sunday's vote genuinely high-stakes.",
                    "voice_fingerprint_check": "Dry, unsentimental engineering-dean pragmatism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet scholarly satisfaction seeing pure factual accountability work without covert cues.",
                    "whole_life_pressure": "Cold winter night ahead in Amherst before Sunday's Town Hall session and southbound train.",
                    "sensory_perceptions": {"sight": "Freezing rain running down lit veranda glass", "hearing": "Halstead's crisp footsteps exiting into sleet", "touch_and_kinesthetics": "Warm brass mug handle", "smell": "Wet wool and fireplace birch", "taste": "Clean black tea"},
                    "triggered_memories": ["Beat 18 seeing Helene Keller face Basel's 2021-2024 ledger"],
                    "emotions": {"surface_emotion": "austere steady calm", "hidden_underlying_emotion": "warm closeness turning toward Miriam"},
                    "needs": ["Keep his Oct 2028 Bern rail spotless and rest beside Miriam before Saturday morning's Geneva wire"],
                    "intentions": "Step away from Amherst politics cleanly for the evening.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_richard_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Newly planted President's Federal-Audit Mirror locking cleanly onto NSF compliance.",
                    "whole_life_pressure": "Drafting an urgent evening note to three fellow presidents explaining Sunday's 11:30 AM Town Hall session.",
                    "sensory_perceptions": {"sight": "Brussels's evasive email glaring on tablet glass", "hearing": "Rain turning to sleet on the inn awning", "touch_and_kinesthetics": "Cold leather briefcase strap", "smell": "Cold rain and wool", "taste": "Dry winter air"},
                    "triggered_memories": ["Signing his first federal university indirect-cost certification twenty years ago"],
                    "emotions": {"surface_emotion": "icy decisive steadiness", "hidden_underlying_emotion": "heavy responsibility knowing twelve doctoral seats may lose funding Sunday"},
                    "needs": ["Get an honest answer from Thomas Vermeer before Sunday 11:30 AM"],
                    "intentions": "Send Vermeer the 36-hour certified municipal reconciliation demand tonight.",
                    "internal_monologue": "If Brussels actually has clean municipal rent numbers, let Vermeer put them on the Town Hall table Sunday. If not, I am not trading five years of NSF audits for nine hundred thousand dollars.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Provost's Reproducibility Mirror aligned cleanly with Halstead's newly locked fiduciary standard.",
                    "whole_life_pressure": "Reserving Amherst Town Hall municipal space on a Saturday morning.",
                    "sensory_perceptions": {"sight": "Halstead's brisk exit past the frosted door", "hearing": "Nora's tired laugh", "touch_and_kinesthetics": "Warm teacup in hands", "smell": "Cinnamon and rain", "taste": "Black tea"},
                    "triggered_memories": ["Beat 134 telling Claire four presidents would go around her chair"],
                    "emotions": {"surface_emotion": "composed quiet triumph", "hidden_underlying_emotion": "sober awareness of the $900k price tag if Adaptive walks"},
                    "needs": ["Secure Amherst Town Hall's audio bridge for Geneva and Washington Sunday at 11:30"],
                    "intentions": "Confirm logistics with Halstead's chief of staff before nine.",
                    "internal_monologue": "We have a fair daylight room at eleven-thirty Sunday, and Richard Halstead is finally asking Brussels the exact question I asked in Montpelier.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly exhilaration paired with genuine exhaustion.",
                    "whole_life_pressure": "Waiting on Hofstetter's Antwerp clerk return before morning.",
                    "sensory_perceptions": {"sight": "Birch logs snapping in the inn hearth", "hearing": "Sleet tapping veranda glass", "touch_and_kinesthetics": "Warm laptop shell on lap", "smell": "Woodsmoke and coffee", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 109 watching Margaret Hollis sign her Rule 9 defense charter"],
                    "emotions": {"surface_emotion": "wry tired glee", "hidden_underlying_emotion": "sharp focus waiting on Belgium's court records"},
                    "needs": ["Receive Antwerp's itemized court schema and run the clean table before Saturday noon"],
                    "intentions": "Monitor Geneva's encrypted email by the fireplace for two hours, then sleep.",
                    "internal_monologue": "Wait until Antwerp's court columns hit my inbox. Let Thomas Vermeer explain itemized Belgian heating surcharges to an engineering dean.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; warm grounded parity beside Konrad.",
                    "whole_life_pressure": "Freezing rain making local Amherst roads slick; glad their room is right upstairs.",
                    "sensory_perceptions": {"sight": "Amber hearth reflection across Konrad's calm profile", "hearing": "Nora settling beside the fire", "touch_and_kinesthetics": "Warm knit cuff over wrist", "smell": "Birch smoke and rain", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 132 watching Konrad sit contentedly behind the Montpelier civic hall rail"],
                    "emotions": {"surface_emotion": "warm unhurried affection", "hidden_underlying_emotion": "quiet longing for an unarmored evening away from every docket"},
                    "needs": ["Step upstairs into warm quiet privacy with Konrad before Saturday starts"],
                    "intentions": "Leave Nora to her fireplace vigil and close the door on Boston and Brussels for the night.",
                    "internal_monologue": "One plain question, zero parlor games, and a sixty-two-year-old president just put his own vote on the line. Now let us climb those stairs and leave every spreadsheet behind.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Austere methodical persistence following Antwerp's civil-court clerk queue.",
                    "whole_life_pressure": "Packing for her Monday night transatlantic flight to Washington D.C.",
                    "sensory_perceptions": {"sight": "Midnight Geneva desk lamp", "hearing": "Clerk delivery chime from Antwerp", "touch_and_kinesthetics": "Crisp printed Belgian docket index", "smell": "Cold winter night", "taste": "Plain water"},
                    "triggered_memories": ["Beat 144 pinpointing open municipal court dockets outside Article 14"],
                    "emotions": {"surface_emotion": "still clinical precision", "hidden_underlying_emotion": "razor satisfaction spotting Belgium's itemized heating-surcharge column"},
                    "needs": ["Verify the Antwerp civil-court stamp and transmit clean English translations at 8:30 AM Amherst time"],
                    "intentions": "Certify Antwerp's itemized heating-surcharge table for Saturday morning delivery.",
                    "internal_monologue": "Antwerp's municipal civil court separates deferred heating-tariff surcharges from base rent by statute. That ends Mr. Vermeer's ecological fallacy before Sunday morning.",
                    "offscreen_activity": "Receives Antwerp's official open-court civil arrears table separating heating-tariff reconciliation fees from base rent and prepares certified transmission for Saturday 8:30 AM EST.",
                },
            ],
        },
        "screenplay_beat": {"script": s148},
        "player_handoff": {
            "active_dilemma": "President Halstead locked a 36-hour public verification ultimatum for Sunday 11:30 AM at Amherst Town Hall while freezing rain seals the quiet inn around you.",
            "prompt": "Step upstairs to your quiet Amherst guesthouse room with Miriam cleanly off the clock before Saturday morning's Geneva wire arrives.",
        },
    }))

    return beats


def build_beats_149_to_152() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 149-152 (Episode 6: The Sunday Noon Vote)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 149: Fri Jan 29, 2027 - 10:15 PM | Amherst Guesthouse Room | "Before the Ballot Closes"
    # Earned Consensual Adult Intimacy Sequence #1 (50% non-graphic soft-erotic literary prose; strictly
    # consenting adults Miriam 25 [100% trigger-free] & Konrad; zero graphic pornography, zero tics).
    # =========================================================================
    p149 = (
        "Advancing three hours and fifty-five minutes to 10:15 PM Friday inside our quiet top-floor Amherst guesthouse "
        "room as freezing rain turns softly to snow against the clapboard eaves, I set Beat Sixteen's creased white "
        "index card cleanly beside my intact October 2028 Bern censure order on the oak washstand and turn off my phone "
        "until morning. Smiling quietly when Miriam teases me about watching a sixty-two-year-old engineering president "
        "freeze over a fourteen-day wave offset without one parlor cue leaving my lips, I let every campus and Senate "
        "clock fall away completely as she steps into the low amber lamplight and draws my hands straight to her waist."
    )
    s149 = "\n".join([
        "INT. AMHERST GUESTHOUSE ROOM - NIGHT",
        "",
        "Snow ticks on clapboard glass. Amber light warms Beat Sixteen's card beside Konrad's Bern slip as Miriam slides warm palms up his collar. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_amherst_guesthouse",
            magnitude=25,
            changes={
                "lighting": "low_amber_bedside_lamp_against_snowy_clapboard_window",
                "atmosphere": "unhurried_unarmored_sensual_closeness_before_weekend_reckoning",
                "access_security": "private_off_campus_amherst_guesthouse_room",
            },
            cause="Konrad and trigger-free Miriam leave Amherst's institutional pressures outside the door for the night",
        ),
        "",
        "MIRIAM",
        "Look at you setting both pieces of paper neatly side by side and clicking your phone dark without glancing once at Geneva's clock. Honestly, Konrad, watching a sixty-two-year-old engineering president put his reading glasses on after one plain off-campus question about Basel's 2021 freeze was almost unfair. Zero double-taps, zero velvet games, just clean arithmetic laid out in daylight.",
        "Now leave Richard Halstead and Thomas Vermeer downstairs in the snow where they belong and come right here into the warm lamp. Unbutton that heavy flannel collar slowly so my fingertips can feel the steady warmth along your throat. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "amherst_guesthouse",
                "emotional": "steady_grounded_momentum -> warm_unguarded_sensual_closeness",
                "physiological": "flushed_unhurried_warmth_under_amber_lamp",
            },
            cause="Miriam meets Konrad completely trigger-free in warm mutual adult parity",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "amherst_guesthouse",
                "emotional": "braced_luminous_act_1_resolve -> deeply_present_unarmored_tenderness",
            },
            cause="Konrad sets aside every institutional clock cleanly to meet Miriam in honest warmth",
        ),
        "",
        "She kisses him slowly as his warm palms settle along her waist.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your lips linger across the corner of my mouth before you move warm along my jaw and down the side of my neck. Feel how quiet and effortless my breathing turns right beside your ear when neither of us is bracing for an ambush or keeping a tally? Slide both warm hands smoothly beneath the cotton along my ribs and draw me flush against your chest.",
        "Yes... ease the wool cleanly off my shoulders and trace your lips slowly across the warm hollow of my collarbone while winter snow hushes the roof outside. Take every quiet minute we never get on trains or hearing floors, Konrad.",
        "",
        "Wool folds onto the cedar bench as they sink onto the quilt.",
        "",
        "MIRIAM",
        "Stay right here over me, skin warming smoothly against skin while my palms glide slowly down your shoulders and spine. I love how unhurried your touch turns once you stop carrying two continents on your own back, lips finding mine again soft and deep with zero hurry left anywhere in the room. Tomorrow morning Geneva sends Antwerp's records, Sunday noon six universities vote, and Wednesday we walk into Washington with our eyes wide open. Tonight belongs strictly to the warmth between us, Konrad. Hold me close against you, kiss me slowly, and let morning find us right here.",
    ])
    beats.append((p149, {
        "turn_metadata": {
            "beat_id": 149,
            "scene_title": "Before the Ballot Closes",
            "location_id": "loc_amherst_guesthouse",
            "in_world_timestamp": "2027-01-29T22:15:00Z",
            "in_world_day_label": "Friday, Jan 29, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 55 minutes",
            "calendar_check": "Advances monotonically +3h 55m on Fri Jan 29, 2027 from 18:20Z to 22:15Z.",
            "why_cut_here": "Provides earned HBO contrast breath of consensual adult intimacy and emotional parity right before Saturday's Antwerp breakthrough and Sunday's irreversible vote.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad completely unarmored and present away from Boston, Amherst, and Washington for one quiet winter night.",
                    "what_if_they_fail": "Institutional pressure swallows the genuine human belonging they fought through Seasons 1 and 2 to build.",
                    "why_now": "Both Antwerp's clerk wire and Sunday's 11:30 AM Town Hall clash begin at sunrise.",
                },
                "value_charge_flip": "amherst_tension: high -> warm_chosen_closeness",
                "active_opposition_and_clock": "37.75 hours until Sunday Jan 31 noon Consortium ballot; 5 days until Washington Section 408 Senate floor.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Three transatlantic institutional clocks press from outside; SHOULD: Authentic human connection survives pressure without becoming tactical.",
            "pressure_and_dilemma": "Staying guarded preserves tactical vigilance yet hollows out the meaning they are actually defending.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Locked onto Sunday 11:30 AM Amherst Town Hall open verification session.",
                },
                {
                    "trigger_id": "trg_consortium_fiduciary_ledger_rule",
                    "status": "active_latent",
                    "targets": ["npc_richard_halstead"],
                    "interaction_or_collision": "24-hour Sunday verification clock running cleanly while Halstead awaits Vermeer's certified municipal proof.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk stay runs through Tue Feb 2 5:00 PM.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "suppressed_by_context",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter certifies Antwerp's itemized court fee schedule overnight in Geneva.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer faces Halstead's Sunday 11:30 AM Town Hall deadline.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Halstead scheduled Sunday 11:30 AM Town Hall verification", "Nora is awaiting Antwerp's court file downstairs"],
                    "falsely_believes": ["Winning Sunday's Consortium vote will keep the $900k alive under clean terms"],
                    "hides": ["Deep quiet gratitude seeing Konrad completely free of his old Zurich restlessness"],
                    "must_not_know": ["That Adaptive will pull all $900k at 12:00 PM Sunday if the presidents strike line twelve"],
                    "nested_tom": ["Miriam believes Konrad's quietness tonight is genuine chosen peace, not strategic restraint"],
                },
            },
            "cause_and_effect": "Because Halstead locked Sunday's Town Hall test and freezing snow pauses Amherst overnight, Konrad and Miriam claim one unhurried, unarmored night before Antwerp's Saturday wire lands.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Spends the night anxiously rehearsing Senate speeches or melodramatically worrying about Konrad's past.",
                    "original_chosen_reaction": "Teases Konrad warmly over Halstead's reading glasses, then deliberately sets every clock aside to meet him with confident, unhurried sensual parity.",
                    "new_light_reframe": "Anchors the season's implicit theme of genuine belonging and earned meaning without ever lecturing about it.",
                    "voice_fingerprint_check": "Warm, direct, grounded ethnographer voice wholly free of parlor theatrics.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete absence of old Zurich manipulation habits; grounded physical presence.",
                    "whole_life_pressure": "Early Saturday morning call from Geneva expected by 8:30 AM.",
                    "sensory_perceptions": {"sight": "Amber lamplight across Beat 16's creased white card", "hearing": "Soft winter snow against clapboard glass", "touch_and_kinesthetics": "Warmth of Miriam's palms along his jaw and shoulders", "smell": "Cedar wood and clean cotton", "taste": "Warmth of Miriam's lips"},
                    "triggered_memories": ["Beat 61 retiring October 15's hypothesis permanently"],
                    "emotions": {"surface_emotion": "quiet unhurried warmth", "hidden_underlying_emotion": "deep settled certainty beside Miriam"},
                    "needs": ["Be wholly present with Miriam until sunrise"],
                    "intentions": "Meet her closeness cleanly with zero distance left.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; luminous adult ease and mutual desire.",
                    "whole_life_pressure": "Sworn Washington Senate testimony five days away.",
                    "sensory_perceptions": {"sight": "Golden bedside lamp catching Konrad's calm gaze", "hearing": "Steady quiet breath beside her ear", "touch_and_kinesthetics": "Warm hands curving along her waist and ribs", "smell": "Wool, winter air, and clean skin", "taste": "Trace of black tea and warmth"},
                    "triggered_memories": ["Beat 16 writing 'Still choosing the room' above the valley"],
                    "emotions": {"surface_emotion": "tender unguarded warmth", "hidden_underlying_emotion": "fierce certainty in the life they built honestly"},
                    "needs": ["Hold onto real unhurried intimacy before Sunday and Washington"],
                    "intentions": "Draw Konrad completely into the quiet winter night.",
                    "internal_monologue": "Zero cues, zero debts, zero glass walls between us. Just warm hands and snow on the roof until morning.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical anticipation waiting for Antwerp's civil court return.",
                    "whole_life_pressure": "Tired shoulders slumped beside the inn hearth before finally heading to bed at midnight.",
                    "sensory_perceptions": {"sight": "Fading hearth coals in inn parlor", "hearing": "Clock ticking past ten", "touch_and_kinesthetics": "Warm wool socks", "smell": "Birch smoke", "taste": "Decaf tea"},
                    "triggered_memories": ["Beat 140 catching Day 45 overnight beside Rachel"],
                    "emotions": {"surface_emotion": "dry focused patience", "hidden_underlying_emotion": "eager anticipation for Belgium's clerk file"},
                    "needs": ["Six solid hours of sleep before Geneva dials at 8:30 AM"],
                    "intentions": "Set an alarm for 8:00 AM and sleep cleanly.",
                    "internal_monologue": "Geneva is six hours ahead; Sabine will hit send over her afternoon coffee. Six hours of sleep first.",
                    "offscreen_activity": "Checks Geneva's secure inbox once more, sets an 8:00 AM alarm, and finally sleeps in her downstairs inn room.",
                },
            ],
        },
        "screenplay_beat": {"script": s149},
        "player_handoff": {
            "active_dilemma": "Morning approaches in Amherst with Dr. Sabine Hofstetter's Antwerp court return and Claire Hargrove's Suffolk update waiting at sunrise.",
            "prompt": "Execute a crisp HBO fade-to-black into Saturday morning at 8:30 AM to receive Geneva's Antwerp clerk certification.",
        },
    }))

    # =========================================================================
    # BEAT 150: Sat Jan 30, 2027 - 8:30 AM | Amherst Guesthouse Parlor | "The Antwerp Docket"
    # Crisp HBO Fade-to-Black (+10h 15m) straight into frost-bright Saturday morning reckoning!
    # Hofstetter delivers Antwerp's itemized Belgian housing-court heating-surcharge records (reactivating
    # trg_geneva_open_benchmark_rule cleanly outside EU Article 14!). Claire calls: Suffolk denied a second
    # continuance so the stay expires Tue Feb 2 5:00 PM, while K Street floods Washington trade press.
    # =========================================================================
    p150 = (
        "Cutting cleanly across a ten-hour-and-fifteen-minute overnight fade-to-black into frost-bright Saturday morning "
        "at 8:30 AM, January thirtieth inside the sunlit Amherst guesthouse parlor, I pour steaming mugs of openly bought "
        "Briggs dark Sumatran coffee from our travel thermos for Miriam and freshly rested Nora while keeping my hands "
        "strictly off their open audit folders to honor Bern's October 2028 rail. Listening intently as Dr. Sabine "
        "Hofstetter calls live from Geneva with Antwerp's certified municipal housing-court fee schedules and Claire "
        "Hargrove joins on speaker from Boston with Suffolk Superior Court's final stay ruling, I watch Vermeer's "
        "rent-index excuse collapse cleanly twenty-seven hours before Sunday's Town Hall session."
    )
    s150 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. AMHERST GUESTHOUSE PARLOR - MORNING",
        "",
        "Bright Saturday frost glints across snowy Amherst maples. Wearing her warm cream wool cardigan beside Beat Sixteen's creased card, Miriam opens Nora's freshly printed Belgian court packet as Dr. Sabine Hofstetter's crisp Geneva voice fills the parlor speaker beside Claire Hargrove in Boston. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_antwerp_itemized_docket",
            magnitude=75,
            changes={
                "ownership_possession": "npc_sabine_hofstetter_transmitted_certified_public_belgian_court_extract_to_nora",
                "spatial_location": "amherst_guesthouse_parlor_table",
                "functional_or_digital_state": "antwerp_open_60_day_housing_court_ledger_itemizing_deferred_heating_surcharges_separately_from_base_rent",
            },
            cause="Hofstetter obtains Antwerp's open public civil-court ledgers itemizing deferred heating surcharges separately from rent outside EU Article 14",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Good morning, Amherst and Boston, and let us bury Thomas Vermeer's 'Ecological Fallacy' memo cleanly before nine o'clock. Unlike Rotterdam's combined civil docket, Belgian municipal housing-court statute in Antwerp requires clerks to itemize utility heating-tariff reconciliation surcharges in a separate statutory column from base residential rent, wholly public and wholly outside EU Article Fourteen.",
        "I just transmitted the notarized Antwerp Municipal Court 60-Day Arrears Return directly to Dr. Nora Lindholm and Provost Carolyne Ostrowski, echoing Dr. Annika Vogel's December fourth primary-record standard. Across Antwerp's two Adaptive Civic Systems waves, base rent arrears stayed completely flat at two-point-one percent, while itemized deferred heating-tariff surcharges jumped twelve-point-four percent starting precisely on Day Forty-Five. My Geneva Open Baseline Standard is back in active daylight, wholly unblocked by Article Fourteen. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "activation_status": "active",
                "intensity_level": "antwerp_itemized_heating_surcharge_docket_pierces_article_14_lawfully",
            },
            cause="Antwerp's open statutory heating-surcharge court column reactivates trg_geneva_open_benchmark_rule wholly outside EU Article 14",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=25,
            changes={
                "emotional": "clipped_austere_command -> austere_surgical_triumph",
                "knowledge_gained": "antwerp_itemized_heating_surcharges_jump_12_4_percent_at_day_45_while_base_rent_stays_flat",
            },
            cause="Hofstetter confirms Belgian public-court proof destroying Vermeer's municipal rent-index defense",
        ),
        "",
        "NORA",
        "Twelve-point-four percent itemized deferred heating surcharges against two-point-one percent flat rent! Exception One on President Halstead's audit mirror just went up in smoke, Miriam. Thomas Vermeer cannot produce a single certified European court paper proving rent caused Rotterdam's shift because Antwerp's own clerk just proved it is heating fees.",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Brilliant work, Geneva, and here is Boston's morning half before you head down to Amherst Town Hall tomorrow. At eight o'clock, Suffolk Superior Court denied Adaptive Civic Systems' emergency motion for a second stay continuance. Their seven-day charitable-trust stay expires automatically Tuesday, February second at five-zero-zero PM Eastern, sixteen hours before our Wednesday Washington Senate hearing, freeing Rachel and me to publish Beacon Hill's sub-vendor dropout tables live on the Massachusetts portal.",
        "One cold warning before anyone cheers: K Street utility alliances just bought full-page Capitol Hill trade ads warning senators that Massachusetts's Open Audit Board is scaring philanthropic research money out of New England. If Adaptive pulls nine hundred thousand dollars out of Amherst tomorrow, Washington lobbyists will hang that headline around our necks on Monday morning. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "raw_exhausted_defiance -> razor_pre_washington_alertness",
                "knowledge_gained": "suffolk_stay_expires_tue_feb_2_5pm_and_k_street_bought_capitol_hill_trade_ads",
            },
            cause="Suffolk sets a hard Tuesday 5:00 PM stay expiration as K Street launches Washington press counter-fire",
        ),
        "",
        "MIRIAM",
        "Then we earn tomorrow's vote with our eyes wide open, Claire, knowing every cent it costs Amherst and every headline K Street buys for Monday. Pour Nora a second cup of dark Sumatran, Konrad; Carolyne Ostrowski wants us at Town Hall at eleven-thirty sharp tomorrow morning.",
    ])
    beats.append((p150, {
        "turn_metadata": {
            "beat_id": 150,
            "scene_title": "The Antwerp Docket",
            "location_id": "loc_amherst_guesthouse",
            "in_world_timestamp": "2027-01-30T08:30:00Z",
            "in_world_day_label": "Saturday, Jan 30, 2027 - 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 15 minutes",
            "calendar_check": "Advances monotonically +10h 15m via crisp HBO fade-to-black from Fri Jan 29 22:15Z to Sat Jan 30 08:30Z.",
            "why_cut_here": "Cuts cleanly from warm fade-to-black into morning daylight where Antwerp's itemized court column destroys Vermeer's rent-index defense while Claire warns K Street is poised to weaponize a $900k withdrawal.",
            "dramaturgy_pulse": {
                "beat_function": "information_reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter and Nora bring itemized Belgian court proof to break Halstead's Sunday vote; Claire warns winning Amherst could hand K Street ammunition for Washington.",
                    "what_if_they_fail": "Either six universities sign a concealed fee gag OR losing $900k fuels Section 408's passage on Capitol Hill.",
                    "why_now": "27.5 hours remain until Sunday noon's ballot close and Suffolk just set a hard Tuesday 5:00 PM stay expiration.",
                },
                "value_charge_flip": "antwerp_proof: locked -> unlocked_with_washington_backlash_cost",
                "active_opposition_and_clock": "Sun Jan 31 11:30 AM Amherst Town Hall vote; Tue Feb 2 5:00 PM Suffolk stay lift; K Street Washington trade ads.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Antwerp's itemized statutory column proves +12.4% Day-45 deferred heating fees vs flat 2.1% rent; SHOULD: Winning Amherst honestly will trigger real $900k fallout K Street intends to weaponize in Washington.",
            "pressure_and_dilemma": "Exposing Adaptive cleanly saves six universities' scholarly integrity at the direct risk of giving K Street a Capitol Hill talking point.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Reactivates cleanly to active/firing outside EU Article 14 using Antwerp's statutory itemized heating-surcharge court ledger.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Receives Antwerp's notarized table directly ahead of tomorrow's 11:30 AM Town Hall session.",
                },
                {
                    "trigger_id": "trg_consortium_fiduciary_ledger_rule",
                    "status": "active_latent",
                    "targets": ["npc_richard_halstead"],
                    "interaction_or_collision": "Antwerp's statutory separation of heating surcharges from base rent forecloses Halstead's Scope Exception #1 (municipal rent-index explanation).",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk denied a second continuance; suppression expires automatically Tue Feb 2 at 5:00 PM EST.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer's rent-index counter-narrative is gutted before Sunday's Town Hall bridge.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Suffolk stay expires automatically Tue Feb 2 at 5:00 PM", "Antwerp separates heating surcharges (+12.4% Day 45) from flat rent (2.1%)", "K Street bought Capitol Hill trade ads targeting Massachusetts's Audit Board"],
                    "falsely_believes": ["Defeating Section 408 in subcommittee Wednesday will permanently protect Massachusetts's Audit Board"],
                    "hides": ["Sharp tension knowing Adaptive's likely $900k pullout will hit Washington headlines Monday"],
                    "must_not_know": ["That K Street already has an omnibus fallback bill lined up behind Section 408"],
                    "nested_tom": ["Claire believes Owen Gallagher will respect unsealed Tuesday 5:01 PM sub-vendor tables"],
                },
                "npc_nora": {
                    "knows": ["Antwerp's open court column proves +12.4% Day-45 deferred heating fees", "Suffolk's stay lifts Tuesday at 5:00 PM"],
                    "falsely_believes": ["Thomas Vermeer will blink and strip line twelve tomorrow rather than burn six universities"],
                    "hides": ["Pure intellectual exhilaration seeing Belgium's statutory column finish Rotterdam's proof"],
                    "must_not_know": ["That Vermeer will coldly withdraw $900k at 12:00 PM tomorrow"],
                    "nested_tom": ["Nora believes Halstead now has zero excuse left to protect Adaptive"],
                },
            },
            "cause_and_effect": "Because Hofstetter retrieves Antwerp's open statutory heating-surcharge court records outside EU Article 14 and Suffolk sets a hard Tuesday 5:00 PM stay expiration, Halstead's rent-index exception collapses ahead of Sunday's Town Hall vote.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Celebrates Antwerp as total victory over Washington.",
                    "original_chosen_reaction": "Immediately calculates the Washington political backlash if Adaptive pulls $900k out of six New England universities tomorrow.",
                    "new_light_reframe": "Links Amherst's Sunday vote causally to Wednesday's Capitol Hill fight.",
                    "voice_fingerprint_check": "Unsentimental former-AG political and statutory realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear morning lucidity spotting how Vermeer can turn an Amherst loss into Washington leverage.",
                    "whole_life_pressure": "Booking his own unpaid Acela coach ticket from Boston to Washington Sunday afternoon.",
                    "sensory_perceptions": {"sight": "Frost glittering on Amherst maples beside steaming dark Sumatran", "hearing": "Hofstetter's crisp Belgian numbers over speaker", "touch_and_kinesthetics": "Warm ceramic mug", "smell": "Dark roast and cedar", "taste": "Clean dark Sumatran"},
                    "triggered_memories": ["Beat 120 Vogel's Swiss primary-record standard"],
                    "emotions": {"surface_emotion": "calm morning clarity", "hidden_underlying_emotion": "quiet pride watching Miriam and Nora operate at full stride"},
                    "needs": ["Remain strictly off campus and unpaid through Sunday's Town Hall vote"],
                    "intentions": "Prepare cleanly for tomorrow's 11:30 AM public gallery seat.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; warm rested clarity sharpening straight into daylight strategy.",
                    "whole_life_pressure": "Packing warm Washington courtroom wool alongside her June Stowe affidavits.",
                    "sensory_perceptions": {"sight": "Antwerp's clean two-column comparison on cream paper", "hearing": "Claire's crisp Boston warning", "touch_and_kinesthetics": "Warm knit cardigan sleeves", "smell": "Dark Sumatran steam", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 133 waking beside Konrad to face Ostrowski cleanly"],
                    "emotions": {"surface_emotion": "rested lucid resolve", "hidden_underlying_emotion": "warm leftover calm from last night"},
                    "needs": ["Keep Sunday's vote honest even if it carries real cost"],
                    "intentions": "Review Antwerp's notarized columns with Nora before meeting Ostrowski tomorrow.",
                    "internal_monologue": "Claire is right: winning Amherst cleanly is going to cost real money and trigger ugly ads on Monday. Still beats signing a dirty footnote.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly flow after finally getting six hours of sleep.",
                    "whole_life_pressure": "Checking train schedules from Boston South Station to Washington D.C. Sunday afternoon.",
                    "sensory_perceptions": {"sight": "+12.4% heating surcharges vs 2.1% base rent printed crisp", "hearing": "Hofstetter citing Vogel's Dec 4 standard", "touch_and_kinesthetics": "Warm mug between palms", "smell": "Dark coffee and fresh snow air", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 145 snapping at Hofstetter before learning why Europe's law held sharper cards"],
                    "emotions": {"surface_emotion": "bright focused vindication", "hidden_underlying_emotion": "gratitude toward Sabine Hofstetter"},
                    "needs": ["Print six clean packets for all six Consortium presidents before tomorrow 11:30 AM"],
                    "intentions": "Verify every Antwerp citation twice so zero typos survive Sunday.",
                    "internal_monologue": "Twelve-point-four percent itemized heating surcharges against flat rent. Let Thomas Vermeer try calling Belgian court statute an ecological fallacy tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Cool European technocratic pragmatism calculating Washington vs New England.",
                    "whole_life_pressure": "Drafting two versions of his Sunday 11:30 AM Town Hall statement inside a Georgetown hotel suite.",
                    "sensory_perceptions": {"sight": "Georgetown rain through double glass", "hearing": "Brussels counsel confirming Antwerp's statutory heating-surcharge column is public", "touch_and_kinesthetics": "Heavy porcelain espresso saucer", "smell": "Espresso", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 142 insisting deferring January bills protects vulnerable apartments"],
                    "emotions": {"surface_emotion": "icy metropolitan composure", "hidden_underlying_emotion": "stung respect for Hofstetter finding Antwerp's statutory split"},
                    "needs": ["Refuse line-twelve surrender and turn any Amherst pullout into Section 408 momentum in Washington"],
                    "intentions": "Defend winter mortality smoothing tomorrow at 11:30 AM and pull Beacon Hill's $900k cleanly at noon if Halstead strikes line twelve.",
                    "internal_monologue": "Sabine Hofstetter pulled Antwerp's statutory column. Fine. I will not surrender proprietary interoperability to an academic committee, and if six universities walk away from nine hundred thousand dollars, Capitol Hill will hear about it Monday morning.",
                    "offscreen_activity": "Prepares Beacon Hill Civic Innovation Fund's formal 12:00 PM Sunday $900k underwriting withdrawal notice in case Halstead strikes line twelve.",
                },
            ],
        },
        "screenplay_beat": {"script": s150},
        "player_handoff": {
            "active_dilemma": "Antwerp's itemized heating-surcharge court ledger destroys Vermeer's rent-index defense 27 hours before Sunday's Town Hall vote, while Claire warns Adaptive's pullout will fuel K Street's Washington ads.",
            "prompt": "Advance to Sunday, Jan 31 at 11:40 AM inside Amherst Town Hall's public observation gallery as all three Consortium and Geneva triggers collide live.",
        },
    }))

    # =========================================================================
    # BEAT 151: Sun Jan 31, 2027 - 11:40 AM | Amherst Town Hall Municipal Assembly Room | "Twenty Minutes to Noon"
    # LIVE TRIGGER COLLISION #1: trg_provost_annex_mirror (Ostrowski) x trg_consortium_fiduciary_ledger_rule
    # (Halstead) x trg_geneva_open_benchmark_rule (Hofstetter) vs Thomas Vermeer!
    # Halstead enters K Street calls on record and strikes the annex 5-1; at 12:00 PM sharp Vermeer withdraws
    # the entire $900,000 underwriting ("Yes, but at a steep cost" - 12 doctoral fellowships genuinely unfunded!).
    # Both trg_provost_annex_mirror and trg_consortium_fiduciary_ledger_rule resolve cleanly to expired!
    # =========================================================================
    p151 = (
        "Advancing twenty-seven hours and ten minutes to 11:40 AM Sunday, January thirty-first inside the public municipal "
        "observation gallery of Amherst Town Hall wholly off university grounds, I sit quietly in row three beside my "
        "intact October 2028 Bern censure order with zero words spoken toward the trustees' floor as Provost Carolyne "
        "Ostrowski and President Richard Halstead face Thomas Vermeer on the live Washington video screen beside Dr. "
        "Sabine Hofstetter's Geneva bridge and Dr. Nora Lindholm's notarized Antwerp court packets. Watching every "
        "fiduciary and reproducibility test lock together twenty minutes before the seventy-two-hour ballot closes, I "
        "observe both the five-to-one roll-call vote and the real, unvarnished cost that lands at twelve noon sharp."
    )
    s151 = "\n".join([
        "INT. AMHERST TOWN HALL ASSEMBLY ROOM - LATE MORNING",
        "",
        "Winter sun lights pine gallery benches as six presidents face Vermeer on screen and Hofstetter on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_amherst_town_hall",
            magnitude=25,
            changes={
                "lighting": "stark_sunday_morning_winter_sun_across_municipal_assembly_floor",
                "atmosphere": "irreversible_5_to_1_consortium_reckoning_and_900k_underwriting_withdrawal",
                "access_security": "open_municipal_town_hall_gallery_outside_university_campus",
            },
            cause="Six Consortium presidents convene publicly twenty minutes before the 72-hour Sunday noon ballot closes",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "For the permanent Consortium minutes at eleven-forty-one Eastern, President Halstead: Antwerp Municipal Civil Court separates deferred heating-tariff surcharges from base residential rent by statute. Base rent arrears stayed flat at two-point-one percent across both waves; itemized deferred heating surcharges jumped twelve-point-four percent starting on Day Forty-Five. Mr. Vermeer's municipal rent-index defense is empirically refuted on open European court records outside EU Article Fourteen. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "certified_antwerp_court_docket_entered_into_consortium_roll_call",
            },
            cause="Hofstetter enters certified Antwerp itemized heating-surcharge records live before the six Consortium presidents",
        ),
        "",
        "THOMAS VERMEER (ON SCREEN)",
        "I am not going to insult six university presidents by calling Belgian court clerks liars, Dr. Hofstetter. Yes, deferred reconciliation surcharges land in mid-February after our forty-eight-hour reflective pause, because shifting utility dispute friction out of January's lethal sub-zero snap protects elderly households from mid-winter shutoffs. Still, Adaptive Civic Systems will NOT strip line twelve's proprietary interoperability clause for an American academic board. Strike page three today, President Halstead, and Beacon Hill Civic Innovation Fund withdraws its nine-hundred-thousand-dollar underwriting at twelve-zero-one sharp.",
        "",
        "Silence drops heavy across the oak horseshoe. Provost Carolyne Ostrowski lays Nora's Rule Nine audit beside Antwerp's notarized sheet, turning squarely to Richard Halstead. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_provost_annex_mirror",
            trigger_id="trg_provost_annex_mirror",
            targets=["npc_carolyne_ostrowski"],
            magnitude=75,
            changes={
                "activation_status": "expired",
                "intensity_level": "resolved_cleanly_by_5_to_1_public_roll_call_and_adaptive_withdrawal",
            },
            cause="Provost Ostrowski's Reproducibility Mirror collides with Halstead's Federal-Audit Mirror and resolves via public 5-1 vote",
        ),
        "",
        "PRESIDENT RICHARD HALSTEAD",
        "First, enter onto our public Consortium record every phone call three fellow presidents and I received from K Street utility trade representatives linking this annex to February federal civic-AI grants. Second, Mr. Vermeer, twelve unfunded doctoral seats and my engineering shortfall hurt like hell tomorrow morning, yet I will not expose six public universities to a Basel-2021 federal indirect-cost audit over a concealed Day-Forty-Five surcharge. Clerk, call the public roll on striking the Interoperability Confidentiality Annex completely. My vote is AYE to strike! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_fiduciary_ledger_rule",
            trigger_id="trg_consortium_fiduciary_ledger_rule",
            targets=["npc_richard_halstead"],
            magnitude=75,
            changes={
                "activation_status": "expired",
                "intensity_level": "fired_entering_k_street_calls_and_striking_annex_5_to_1_with_900k_withdrawn",
            },
            cause="Halstead fires his Federal-Audit Mirror, logs K Street calls on record, and flips the Consortium 5-1 against line twelve",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_richard_halstead",
            magnitude=50,
            changes={
                "location": "amherst_town_hall",
                "emotional": "cold_fiduciary_resolve -> austere_bruised_integrity",
                "social_relational": "led_5_to_1_roll_call_striking_interoperability_annex_losing_900k_underwriting",
            },
            cause="Halstead honors federal audit standards publicly and absorbs the immediate $900k loss without theatrics",
        ),
        "",
        "Four presidents echo aye; one abstains. The Town Hall clock clicks onto 12:00 PM. On screen, Thomas Vermeer gives one cool, unruffled nod.",
        "",
        "THOMAS VERMEER (ON SCREEN)",
        "Five to one recorded cleanly at twelve noon. Effective immediately, Beacon Hill Civic Innovation Fund withdraws its nine-hundred-thousand-dollar fellowship charter in full. Enjoy explaining twelve vacant graduate lines on Monday morning, Provost Ostrowski; I will see Dr. Lindholm and Ms. Hale under oath in Washington Wednesday morning. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_interoperability_addendum",
            magnitude=100,
            changes={
                "functional_or_digital_state": "rejected_5_to_1_in_amherst_public_roll_call_triggering_immediate_900k_beacon_hill_withdrawal",
            },
            cause="Consortium strikes Interoperability Addendum 5-1 and Adaptive formally withdraws $900,000 at noon",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=50,
            changes={
                "location": "amherst_town_hall",
                "emotional": "urgent_combative_focus -> sober_costed_dignity",
            },
            cause="Ostrowski wins scholarly independence at the irreversible cost of twelve unfunded February doctoral seats",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Screen off. Thank you, Richard; that took real spine, and tomorrow morning we sit down with our deans to bridge those twelve students without selling our signature. Go catch your train to Washington, Dr. Lindholm and Ms. Hale. You saved six universities today, and K Street is already typing its press release.",
    ])
    beats.append((p151, {
        "turn_metadata": {
            "beat_id": 151,
            "scene_title": "Twenty Minutes to Noon",
            "location_id": "loc_amherst_town_hall",
            "in_world_timestamp": "2027-01-31T11:40:00Z",
            "in_world_day_label": "Sunday, Jan 31, 2027 - 11:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "27 hours 10 minutes",
            "calendar_check": "Advances monotonically +27h 10m from Sat Jan 30 08:30Z to Sun Jan 31 11:40Z, paying off the 72-hour Consortium ballot deadline right at 12:00 PM.",
            "why_cut_here": "Pays off Clock #1 with a triple trigger collision and cuts right after Vermeer executes the real $900,000 withdrawal leaving twelve fellowships unfunded.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ostrowski, Halstead, and Hofstetter demand open denominators; Vermeer defends winter deferral and holds $900k as leverage.",
                    "what_if_they_fail": "Six campuses sign a concealed fee gag OR lose $900k and twelve real doctoral stipends on Feb 1.",
                    "why_now": "The 72-hour electronic Consortium ratification ballot closes at 12:00 PM sharp.",
                },
                "value_charge_flip": "academic_independence: threatened -> preserved_at_900k_fiscal_cost",
                "active_opposition_and_clock": "12:00 PM Sunday ballot close; immediate Feb 1 fellowship funding cliff; Wed Feb 3 Washington Senate hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vermeer refuses to yield line twelve even when Antwerp proves Day-45 heating surcharges; SHOULD: Six universities choose scholarly integrity knowing it costs $900k immediately.",
            "pressure_and_dilemma": "Yes, they defeat the Stability Annex 5-1, BUT at the genuine irreversible cost of twelve unfunded graduate lines and K Street's Washington ammunition.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "expired_explicitly",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Collides live with Halstead and Hofstetter, resolving explicitly as the 5-1 vote strikes the annex and Adaptive withdraws $900k.",
                },
                {
                    "trigger_id": "trg_consortium_fiduciary_ledger_rule",
                    "status": "expired_explicitly",
                    "targets": ["npc_richard_halstead"],
                    "interaction_or_collision": "Fires cleanly entering K Street calls into public minutes and flipping the board 5-1, then expires explicitly upon Adaptive's $900k withdrawal.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Fires on Antwerp's certified public court ledger, refuting Vermeer's ecological fallacy without breaching EU Article 14.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk stay runs through Tue Feb 2 at 5:00 PM.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer concedes Antwerp's Day-45 heating surcharges verbally while pivoting straight to Washington's Wednesday Senate floor.",
                },
            ],
            "who_knows_what": {
                "npc_richard_halstead": {
                    "knows": ["Antwerp's open court docket proved +12.4% Day-45 heating surcharges", "He logged K Street's calls publicly and led a 5-1 strike vote", "Beacon Hill withdrew all $900k at noon"],
                    "falsely_believes": ["His board's fight with Adaptive Civic Systems is finished once they bridge those twelve students internally"],
                    "hides": ["Heavy sober ache facing Monday's budget meeting without $900k"],
                    "must_not_know": ["That K Street is already putting Amherst's $900k pullout into Senator Pritchard's briefing packet"],
                    "nested_tom": ["Halstead believes Carolyne Ostrowski proved herself the finest provost in New England today"],
                },
                "npc_thomas_vermeer": {
                    "knows": ["Antwerp's open court column broke his rent-index defense", "Six universities rejected line twelve 5-1", "Beacon Hill formally pulled $900k at noon"],
                    "falsely_believes": ["Suffolk's stay and K Street's Section 408 momentum will still shield Adaptive's U.S. revenue model Wednesday"],
                    "hides": ["Stung technocratic pride admitting Antwerp's Day-45 fee tier on public record"],
                    "must_not_know": ["That Claire Hargrove will publish Beacon Hill's U.S. sub-vendor prospectus showing 11.4% fee revenue at 5:01 PM Tuesday"],
                    "nested_tom": ["Vermeer believes Washington senators care more about $900k lost university grants than Dutch housing dockets"],
                },
            },
            "cause_and_effect": "Because Hofstetter enters Antwerp's itemized heating-surcharge court proof live, Halstead and Ostrowski collide to strike the Interoperability Annex 5-1, causing Adaptive to withdraw $900k at noon sharp and handing K Street its Monday Washington talking point.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Screams insults at Halstead or pretends Antwerp's court clerks forged the numbers.",
                    "original_chosen_reaction": "Concedes Belgian court facts calmly, defends mid-February deferral as winter mortality protection, and executes the $900k pullout to the exact second.",
                    "new_light_reframe": "Keeps Vermeer formidably intelligent, grounded, and dangerous heading into Wednesday's Senate floor.",
                    "voice_fingerprint_check": "Cool, polite Brussels technocratic poise.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sober grounded respect watching real integrity carry a real $900k bill without cheap rescue.",
                    "whole_life_pressure": "Three-hour drive back to Boston South Station for the 4:15 PM Acela southbound.",
                    "sensory_perceptions": {"sight": "Noon sunlight hitting the wooden Town Hall clock", "hearing": "Five clear 'aye' votes followed by Vermeer's crisp withdrawal", "touch_and_kinesthetics": "Bern censure slip folded flat in coat pocket", "smell": "Pine benches and cold wool", "taste": "Plain water"},
                    "triggered_memories": ["Beat 55 Prof. Gert forfeiting his Emeritus pension for clean governance"],
                    "emotions": {"surface_emotion": "grave unhurried stillness", "hidden_underlying_emotion": "sharp vigilance for how Vermeer uses this pullout in Washington"},
                    "needs": ["Keep his Oct 2028 compliance rail unbroken all the way to Washington's gallery"],
                    "intentions": "Leave Amherst cleanly with Miriam and Nora for South Station.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_richard_halstead",
                    "entity_type": "human",
                    "unconscious_effects": "Federal-Audit Mirror fulfilled cleanly at steep institutional cost.",
                    "whole_life_pressure": "Emergency Monday 7:30 AM meeting with his engineering and policy deans to cover twelve stipends.",
                    "sensory_perceptions": {"sight": "Blank dark video screen where Vermeer signed off", "hearing": "Quiet murmur of relieved faculty observers", "touch_and_kinesthetics": "Heavy wooden chair arm", "smell": "Old cedar and winter air", "taste": "Dry winter air"},
                    "triggered_memories": ["Swearing his university charter oath as president"],
                    "emotions": {"surface_emotion": "granite unsentimental steadiness", "hidden_underlying_emotion": "quiet pride knowing his campuses stayed unbought"},
                    "needs": ["Find clean stopgap university reserves for those twelve graduate students by Tuesday"],
                    "intentions": "Sit down with Ostrowski immediately to draft emergency campus bridge funding.",
                    "internal_monologue": "Nine hundred thousand dollars walked out the door at noon sharp, and my regents are going to howl tomorrow. Still better than explaining hidden Belgian fees to federal auditors.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Provost's Reproducibility Mirror fulfilled cleanly.",
                    "whole_life_pressure": "Drafting an honest memo to six campuses explaining the 5-1 vote and temporary fellowship shortfall.",
                    "sensory_perceptions": {"sight": "Antwerp's notarized docket beside Nora's Rule 9 audit", "hearing": "Halstead's steady voice", "touch_and_kinesthetics": "Warm clasp of her leather portfolio", "smell": "Paper and cold sleet air", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 130 telling Nora twelve stipends were never a cartoon bribe"],
                    "emotions": {"surface_emotion": "sober composed grace", "hidden_underlying_emotion": "deep respect for Richard Halstead"},
                    "needs": ["Protect those twelve junior fellows cleanly without touching corporate gags"],
                    "intentions": "Work with Halstead all week on an independent stopgap pool.",
                    "internal_monologue": "Twelve real seats just went unfunded at noon, and neither of us flinched. Now let Washington see what integrity actually costs.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Humbled awareness that winning on math still leaves twelve students needing bridge funding.",
                    "whole_life_pressure": "Four-fifteen PM South Station train to Washington D.C. with Claire and Rachel.",
                    "sensory_perceptions": {"sight": "Five presidents raising hands cleanly", "hearing": "Vermeer citing Wednesday morning in Washington", "touch_and_kinesthetics": "Tight strap of her heavy laptop bag", "smell": "Cold hall air", "taste": "Dry mouth from nerves"},
                    "triggered_memories": ["Beat 131 winning her own doctorate without selling an NDA"],
                    "emotions": {"surface_emotion": "sober clear resolve", "hidden_underlying_emotion": "fierce determination to win Washington for those twelve students too"},
                    "needs": ["Meet Claire and Rachel at South Station and prepare for Tuesday 5:01 PM unsealing"],
                    "intentions": "Pack Antwerp's certified records cleanly for Owen Gallagher.",
                    "internal_monologue": "Twelve fellows just paid a real price for clean science. That means we do not get to lose Wednesday in Washington.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; clear-eyed witness to genuine institutional courage.",
                    "whole_life_pressure": "Driving two hours east to Boston South Station ahead of snow flurries.",
                    "sensory_perceptions": {"sight": "Konrad's calm silhouette three rows back behind the public rail", "hearing": "Ostrowski thanking Halstead without sentimentality", "touch_and_kinesthetics": "Warm wool gloves", "smell": "Pine and winter frost", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 59 seeing Gert forfeit his pension cleanly"],
                    "emotions": {"surface_emotion": "quiet steady admiration", "hidden_underlying_emotion": "braced readiness for Capitol Hill"},
                    "needs": ["Get Konrad and Nora safely to South Station by 4:15 PM"],
                    "intentions": "Drive east to Boston and meet Claire, Rachel, and Tobias before boarding.",
                    "internal_monologue": "No magic millionaire rode in to replace nine hundred thousand dollars, and they still voted five to one. That is what the remaining ten percent actually looks like.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Hard-nosed Hill realism bracing for K Street's Monday blitz.",
                    "whole_life_pressure": "Sunday afternoon markup binder prep in Dirksen Senate Office Building.",
                    "sensory_perceptions": {"sight": "Press alert flashing Adaptive's $900k Amherst pullout", "hearing": "Phone vibrating from Senator Pritchard's chief of staff", "touch_and_kinesthetics": "Rolled oxford sleeve", "smell": "Office coffee", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 135 warning Claire how fast K Street moves on Capitol Hill"],
                    "emotions": {"surface_emotion": "grim Washington pragmatism", "hidden_underlying_emotion": "annoyed respect for Amherst's 5-1 vote"},
                    "needs": ["Warn Claire Hargrove immediately that K Street just weaponized Amherst's $900k withdrawal"],
                    "intentions": "Text Claire's board phone ahead of her South Station train.",
                    "internal_monologue": "Adaptive just turned a five-to-one defeat in Massachusetts into a Monday morning talking point for Senator Pritchard. Claire better have real firepower when she steps off that train.",
                    "offscreen_activity": "Texts Claire Hargrove warning that K Street utility lobbies are already circulating Adaptive's $900k Amherst pullout to Senate Commerce offices ahead of Wednesday's Section 408 markup.",
                },
            ],
        },
        "screenplay_beat": {"script": s151},
        "player_handoff": {
            "active_dilemma": "The six universities struck the Interoperability Annex 5-1, yet Adaptive withdrew all $900,000 at noon sharp, leaving twelve fellows unfunded as the team races to Boston South Station for Washington.",
            "prompt": "Advance to 4:15 PM at Boston South Station to meet Claire, Rachel, and off-duty clerk Tobias before boarding the southbound Acela to Washington D.C.",
        },
    }))

    # =========================================================================
    # BEAT 152: Sun Jan 31, 2027 - 4:15 PM | Boston South Station Concourse | "Six Hundred Dollars South"
    # Contrast breath + mounting Washington dread! Konrad pays his own unpaid coach fare strictly off state
    # travel funds (Oct 2028 Bern rail unbroken); Tobias observes Burlington clerkship neutrality strictly
    # off-docket delivering Prof. Gert's cider; Claire shares Gallagher's stark K Street warning.
    # =========================================================================
    p152 = (
        "Advancing four hours and fifteen minutes east to 4:15 PM Sunday inside the echoing granite concourse of Boston "
        "South Station as winter flurries blow across the track aprons, I tap my personal debit card at the kiosk for "
        "my own unpaid Amtrak coach seat south to Washington so not one dollar of Massachusetts Audit Board or Senate "
        "travel funds touches my name under Bern's October 2028 order. Joining Miriam, Dr. Nora Lindholm, Claire "
        "Hargrove, and Rachel Solis by Gate Nine just as Tobias Marsh walks up off-clock carrying a battered thermos of "
        "Prof. Gert's hot cider ahead of his drive back to Burlington court, I listen calmly as Claire reads Owen "
        "Gallagher's stark Capitol Hill warning."
    )
    s152 = "\n".join([
        "INT. BOSTON SOUTH STATION CONCOURSE - LATE AFTERNOON",
        "",
        "Departure boards clack beneath tall winter arches. Konrad pockets his personal coach stub beside Miriam as Tobias hands Nora a dented Montpelier thermos near Gate Nine while Claire scans a fresh Washington text beside Rachel Solis. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_south_station",
            magnitude=25,
            changes={
                "lighting": "pale_late_january_dusk_under_vaulted_station_lamps",
                "atmosphere": "braced_departure_southward_as_k_street_weaponizes_amherst_pullout",
                "access_security": "public_amtrak_concourse_gate_nine",
            },
            cause="The team departs Boston for Washington D.C. ahead of Tuesday's Suffolk stay expiration and Wednesday's Senate hearing",
        ),
        "",
        "TOBIAS",
        "Zero case memos, zero federal advice, strictly a Burlington clerk off the clock on Sunday afternoon bringing Prof. Gert and Ruth's spiced cider down from Montpelier so you do not drink six-dollar train water. Judge Morales's firewall stays spotless, Claire. Gert said to tell Dr. Lindholm he will stay camped at Montpelier's public lobbying terminal all week watching K Street's Washington filings while you are on the Hill. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=10,
            changes={
                "location": "boston_south_station",
                "emotional": "careful_judicial_clerk_poise -> warm_grounded_solidarity",
            },
            cause="Tobias maintains strict Burlington appellate clerkship neutrality while seeing his friends off cleanly",
        ),
        "",
        "CLAIRE HARGROVE",
        "Thank you, Tobias, and thank you for buying your own coach ticket cleanly at the kiosk, Konrad; every Washington staffer will check whether Massachusetts spent one cent on a censured Swiss scholar's fare. Now read what Senate Majority Counsel Owen Gallagher just texted me ten minutes ago before we board.",
        "Adaptive Civic Systems' nine-hundred-thousand-dollar Amherst pullout hit K Street before the Town Hall chairs were even stacked. Utility trade lobbies already dropped a two-page sheet onto Subcommittee Chair Senator Kenneth Pritchard's desk blaming Massachusetts's Open Audit Board for driving nine hundred thousand dollars of academic funding out of New England. Gallagher says Pritchard is leaning YES on Section Four-Oh-Eight Federal Preemption unless we bring overwhelming, unsealed proof by Wednesday morning. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "boston_south_station",
                "emotional": "razor_pre_washington_alertness -> grim_determined_steadiness",
                "knowledge_gained": "senator_kenneth_pritchard_leaning_yes_on_section_408_after_k_street_weaponized_amherst_900k_pullout",
            },
            cause="Gallagher warns Claire that K Street weaponized Adaptive's Amherst withdrawal directly with Subcommittee Chair Pritchard",
        ),
        "",
        "RACHEL SOLIS",
        "Let K Street wave Amherst's press release Monday morning, Claire. Tuesday at five-zero-zero PM Eastern, Suffolk's charitable-trust stay dies automatically, and at five-zero-one I hit publish on Massachusetts's Open Audit portal releasing every unredacted Beacon Hill sub-vendor dropout table right beside Antwerp's notarized court ledger and Dorchester's clean seventy-nine-point-five percent January record.",
        "",
        "NORA",
        "And Thomas Vermeer already admitted on Amherst's public video tape that his forty-eight-hour pause shunts accounts into mid-February deferred surcharges. Wait until Owen Gallagher asks him under federal penalty of perjury whether Adaptive's American revenue deck counts on those Day-Forty-Five fees.",
        "",
        "MIRIAM",
        "Gate Nine just lit up for boarding. Drive carefully back to Burlington chambers, Tobias, and tell Prof. Gert we will call the reading room from Washington. Keep your coach stub right beside your Bern order, Konrad; six hours south to Capitol Hill, and not one shortcut packed in our bags. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "location": "boston_south_station",
                "knowledge_gained": "senator_kenneth_pritchard_chairs_section_408_markup_leaning_yes_after_amherst_pullout",
            },
            cause="Konrad boards southbound coach wholly self-funded while tracking Senator Pritchard's Washington posture",
        ),
    ])
    beats.append((p152, {
        "turn_metadata": {
            "beat_id": 152,
            "scene_title": "Six Hundred Dollars South",
            "location_id": "loc_boston_south_station",
            "in_world_timestamp": "2027-01-31T16:15:00Z",
            "in_world_day_label": "Sunday, Jan 31, 2027 - 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m on Sun Jan 31, 2027 from 11:40Z to 16:15Z.",
            "why_cut_here": "Bridges Amherst's 5-1 cost directly into the Washington act as Boarding Gate 9 opens under K Street's counter-offensive.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Rachel need to survive K Street's Monday Capitol Hill blitz until Suffolk's stay expires Tuesday at 5:00 PM.",
                    "what_if_they_fail": "Senator Kenneth Pritchard passes Section 408 Wednesday morning and strips Massachusetts's Audit Board of authority.",
                    "why_now": "K Street already turned Sunday noon's $900k Amherst pullout into Pritchard's Monday morning brief.",
                },
                "value_charge_flip": "amherst_victory: + -> weaponized_in_washington",
                "active_opposition_and_clock": "Mon Feb 1 Washington pre-brief; Tue Feb 2 5:00 PM Suffolk stay expiration; Wed Feb 3 9:30 AM Section 408 Senate markup.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning Amherst 5-1 cost $900k and handed K Street a resonant Capitol Hill headline; SHOULD: Tuesday's 5:01 PM Massachusetts unsealing and Antwerp's court proof must break through Washington spin.",
            "pressure_and_dilemma": "Massachusetts's Audit Board cannot publish sub-vendor tables one minute before 5:00 PM Tuesday without risking contempt; waiting leaves K Street owning all of Monday on Capitol Hill.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Active with Antwerp's certified heating-surcharge ledger as Hofstetter boards her transatlantic flight to Washington.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk stay runs exactly 48.75 more hours until Tue Feb 2 5:00 PM.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer's Amherst admission primes him for live sworn questioning under 18 U.S.C. 1001 in Washington.",
                },
            ],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": ["Consortium struck line twelve 5-1 and Adaptive pulled $900k", "Prof. Gert is monitoring federal K Street lobbying filings from Montpelier"],
                    "falsely_believes": ["Winning Wednesday's subcommittee hearing will wrap Massachusetts's regulatory threat cleanly"],
                    "hides": ["Warm quiet pride seeing Konrad buy his own coach ticket without complaint"],
                    "must_not_know": ["What exact Section 914 omnibus play K Street is preparing in Washington"],
                    "nested_tom": ["Tobias believes Judge Morales would approve of how strictly he respected his clerk boundary today"],
                },
                "npc_rachel_solis": {
                    "knows": ["Suffolk stay expires automatically Tue Feb 2 at 5:00 PM", "She will publish Beacon Hill's sub-vendor dropout tables at 5:01 PM"],
                    "falsely_believes": ["The sub-vendor tables only confirm Rotterdam's Day-45 mechanics"],
                    "hides": ["Nerves riding into Washington D.C. for the first time since whistleblowing"],
                    "must_not_know": ["That Beacon Hill's unsealed U.S. prospectus contains an explicit 11.4% Deferred Reconciliation Fee Revenue projection"],
                    "nested_tom": ["Rachel believes Claire's calm hides deep dread about losing the Audit Board"],
                },
            },
            "cause_and_effect": "Because Adaptive's noon Amherst withdrawal immediately fuels K Street's pitch to Senator Kenneth Pritchard, the team boards the southbound Acela racing toward Tuesday's 5:00 PM Suffolk unsealing and Wednesday's Senate markup.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Breaks clerkship rules to ride to Washington and draft Senate motions.",
                    "original_chosen_reaction": "Honors Judge Morales's appellate neutrality firewall completely, arriving solely as a friend with Ruth's spiced cider.",
                    "new_light_reframe": "Reinforces real institutional boundaries and earned loyalty.",
                    "voice_fingerprint_check": "Warm, disciplined Vermont appellate clerk.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Unflinching discipline honoring Bern's October 2028 financial firewall down to a train stub.",
                    "whole_life_pressure": "Six-hour winter rail ride south to Washington Union Station.",
                    "sensory_perceptions": {"sight": "Track Nine green boarding lamp above damp stone", "hearing": "Departure chimes echoing off vaulted glass", "touch_and_kinesthetics": "Paper Amtrak receipt in wool pocket", "smell": "Diesel air and hot spiced cider", "taste": "Trace of clove cider"},
                    "triggered_memories": ["Beat 121 standing on Kendall Square after Vogel's noon bell"],
                    "emotions": {"surface_emotion": "steady quiet composure", "hidden_underlying_emotion": "protective vigilance watching Claire brace for Capitol Hill"},
                    "needs": ["Arrive in Washington completely clean of any state or federal funding overlap"],
                    "intentions": "Board coach beside Miriam and watch Capitol Hill's legal chessboard unfold.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Zero-conflict clerkship habit protecting both Judge Morales and his friends.",
                    "whole_life_pressure": "Three-and-a-half-hour drive back up I-89 to Burlington before Monday 8:30 AM chambers.",
                    "sensory_perceptions": {"sight": "Snow blowing across South Station's open tracks", "hearing": "Conductor calling Track Nine", "touch_and_kinesthetics": "Warm steel thermos handle passing cleanly to Nora", "smell": "Apple cider and damp wool", "taste": "Plain coffee"},
                    "triggered_memories": ["Beat 119 sprinting across Kendall snow with Brunner's wax seal"],
                    "emotions": {"surface_emotion": "warm grounded solidarity", "hidden_underlying_emotion": "small pang wishing he could sit in that Washington hearing room beside them"},
                    "needs": ["Reach Burlington rested for Judge Morales's Monday calendar"],
                    "intentions": "Wave them cleanly onto the southbound train and drive north.",
                    "internal_monologue": "My job is keeping Burlington clean while they take Washington. Gert has the lobbying ledger covered from Montpelier.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Former-AG litigation steel hardening under K Street pressure.",
                    "whole_life_pressure": "Running Massachusetts's new Audit Board on a state travel per diem while defending its existence.",
                    "sensory_perceptions": {"sight": "Gallagher's stark text glowing on phone glass", "hearing": "Train brakes hissing along platform nine", "touch_and_kinesthetics": "Heavy briefcase handle", "smell": "Cold iron and winter air", "taste": "Black tea"},
                    "triggered_memories": ["Beat 143 telling Owen Gallagher she paid $2M in Delaware Chancery for this board"],
                    "emotions": {"surface_emotion": "flint executive steadiness", "hidden_underlying_emotion": "quiet fear that losing Massachusetts's Audit Board would undo Dorchester's victory"},
                    "needs": ["Hold Owen Gallagher's respect Monday and publish Beacon Hill's unsealed tables Tuesday at 5:01 PM"],
                    "intentions": "Meet Gallagher near Dirksen tomorrow afternoon with every unsealed European exhibit ready.",
                    "internal_monologue": "K Street moved fast on Pritchard. Good thing Tuesday at five-zero-one comes sixteen hours before Wednesday's gavel.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Surgical statistical focus steadying pre-Washington nerves.",
                    "whole_life_pressure": "Called her mother before boarding to promise she will be home Thursday night.",
                    "sensory_perceptions": {"sight": "Encrypted Massachusetts Audit Board laptop secured inside canvas sleeve", "hearing": "Nora cracking a dry joke beside Gate Nine", "touch_and_kinesthetics": "Chilled fingers warming around paper cup", "smell": "Spiced cider and winter wind", "taste": "Warm cider"},
                    "triggered_memories": ["Beat 88 Claire overriding Meridian's bonus freeze before Christmas"],
                    "emotions": {"surface_emotion": "quiet focused readiness", "hidden_underlying_emotion": "fierce loyalty to Claire and Dorchester's 60,000 families"},
                    "needs": ["Verify every sub-vendor table Tuesday at 5:00 PM sharp with zero errors"],
                    "intentions": "Board south and double-check Dorchester's January 31 closing telemetry on the train.",
                    "internal_monologue": "Five-zero-one Tuesday afternoon, every single sub-vendor row goes live on Massachusetts's portal. Let K Street spin raw numbers.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp competitive eagerness entering Washington armed with real Belgian court data.",
                    "whole_life_pressure": "Polishing her concise five-minute Senate Commerce opening statement on the train.",
                    "sensory_perceptions": {"sight": "Gert's dented Montpelier thermos resting in her palm", "hearing": "Boarding announcement echoing", "touch_and_kinesthetics": "Heavy wool scarf", "smell": "Clove cider", "taste": "Hot spiced apple"},
                    "triggered_memories": ["Beat 129 reading Ostrowski's couriered envelope ten days ago"],
                    "emotions": {"surface_emotion": "razor dry humor", "hidden_underlying_emotion": "deep pride carrying Vermont and Belgium straight onto Capitol Hill"},
                    "needs": ["Sharpen her sworn Wednesday remarks to survive Owen Gallagher's toughest cuts"],
                    "intentions": "Work through Vermeer's Amherst video transcript on the six-hour ride south.",
                    "internal_monologue": "Vermeer already admitted mid-February deferred surcharges on tape. Wednesday morning we put that admission right under federal oath.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; luminous steady resolve stepping onto a national stage.",
                    "whole_life_pressure": "Carrying her notarized June 2026 Stowe dairy-coop ledger alongside Dorchester's 79.5% baseline.",
                    "sensory_perceptions": {"sight": "Konrad's personal coach ticket tucked neatly beside his Bern slip", "hearing": "Tobias wishing them well cleanly", "touch_and_kinesthetics": "Warm shoulder brushing Konrad's wool sleeve as they step toward the gate", "smell": "Cider and crisp winter snow", "taste": "Warm apple clove"},
                    "triggered_memories": ["Beat 1 pouring dark Sumatran coffee in a quiet Vermont library"],
                    "emotions": {"surface_emotion": "calm bright poise", "hidden_underlying_emotion": "quiet wonder at how far an honest question travels"},
                    "needs": ["Keep her Washington testimony grounded in real human choice, not abstractions"],
                    "intentions": "Board south beside Konrad and face Owen Gallagher Monday afternoon.",
                    "internal_monologue": "Four months ago we were arguing over two cups of coffee in the Vermont rain. Now six universities stayed clean and Washington is waiting.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dogged archival vigilance tracking Washington K Street filings from Montpelier.",
                    "whole_life_pressure": "Evening roast waiting with Ruth at six; bad knee propped beside radiator.",
                    "sensory_perceptions": {"sight": "Senate Lobbying Disclosure Act public portal glowing on reading-room screen", "hearing": "Snowplow rumbling down State Street", "touch_and_kinesthetics": "Worn oak desk edge", "smell": "Old bindings", "taste": "Peppermint lozenge"},
                    "triggered_memories": ["Beat 141 catching K Street's calls to two Consortium presidents"],
                    "emotions": {"surface_emotion": "dry watchful patience", "hidden_underlying_emotion": "nagging instinct that K Street is too quiet about Tuesday's stay expiration"},
                    "needs": ["Watch Senate Appropriations and Commerce lobbying logs nightly through Wednesday"],
                    "intentions": "Run fresh LDA midnight checks Monday and Tuesday night.",
                    "internal_monologue": "If K Street knows Suffolk's stay expires Tuesday at five, why are they not screaming in court? Watch the quiet committee doors, Arthur.",
                    "offscreen_activity": "Sets automated nightly watches on U.S. Senate Lobbying Disclosure Act filings covering Senator Pritchard and Senate Appropriations energy staff.",
                },
            ],
        },
        "screenplay_beat": {"script": s152},
        "player_handoff": {
            "active_dilemma": "K Street has turned Adaptive's $900k Amherst pullout directly into Section 408 momentum with Subcommittee Chair Senator Kenneth Pritchard ahead of Monday's Capitol Hill pre-brief.",
            "prompt": "Arrive in Washington D.C. on Monday afternoon to meet Senate Majority Counsel Owen Gallagher near Dirksen Senate Office Building while honoring your October 2028 Bern rail.",
        },
    }))

    return beats


def build_beats_153_to_156() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 153-156 (Episode 7: Washington & Section 408 Eve)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 153: Mon Feb 1, 2027 - 5:30 PM | Capitol Hill Public Coffeehouse near Dirksen | "The Majority Counsel's Line"
    # Expanding scope to Washington D.C.: Owen Gallagher lays out Senator Kenneth Pritchard's brutal Hill math
    # after Thomas Vermeer briefed four offices using Amherst's $900k loss. Friction check: Gallagher bluntly
    # challenges Miriam's rural Vermont credentials and Claire's stayed sub-vendor tables.
    # =========================================================================
    p153 = (
        "Advancing twenty-five hours and fifteen minutes down to rain-gray Washington D.C. at 5:30 PM Monday, February "
        "first inside a crowded Capitol Hill public coffeehouse two blocks from Dirksen Senate Office Building, I take "
        "a small rain-streaked window table cleanly two tables away from Claire Hargrove, Rachel Solis, Dr. Nora "
        "Lindholm, Miriam, and Senate Majority Counsel Owen Gallagher with my October 2028 Bern censure slip tucked "
        "visibly inside my open monograph preprint. Speaking zero words of legal or utility strategy so Bern's unpaid "
        "compliance rail remains spotless, I watch Gallagher lay out Subcommittee Chair Senator Kenneth Pritchard's "
        "hard Capitol Hill count and test Miriam's calm straight across the wet oak table."
    )
    s153 = "\n".join([
        "INT. CAPITOL HILL PUBLIC COFFEEHOUSE - EARLY EVENING",
        "",
        "Cold Washington rain blurs Capitol limestone outside storefront glass. Owen Gallagher taps a crisp yellow Senate markup sheet beside his black coffee while Konrad reads quietly two tables away by the wet pane. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_hill_coffeehouse",
            magnitude=25,
            changes={
                "lighting": "slate_february_rain_against_warm_capitol_hill_pendant_lamps",
                "atmosphere": "unsentimental_washington_vote_counting_ahead_of_section_408_markup",
                "access_security": "public_capitol_hill_coffeehouse_outside_senate_offices",
            },
            cause="The team arrives in Washington to meet Owen Gallagher two days before Wednesday's Section 408 markup",
        ),
        "",
        "OWEN GALLAGHER",
        "Let us drop the polite New England weather report and count noses before Wednesday nine-thirty, Claire. First, good on Mr. Lindner sitting cleanly two tables back by the rain glass; Thomas Vermeer already asked two committee aides this morning whether Massachusetts paid a censured Swiss scholar's train fare, and they came up empty.",
        "Second, your Amherst five-to-one vote was noble, and it just handed K Street a loaded cannon. Vermeer spent all morning briefing Subcommittee Chair Senator Kenneth Pritchard and three Midwest offices with two slides: Rotterdam's eighty-three-point-one percent Day-Thirty chart, and a headline reading 'Massachusetts Activist Board Drives Nine Hundred Thousand Dollars Out of Public Universities.' Pritchard is fifty-eight, pragmatic, allergic to academic theater, and leaning YES on Section Four-Oh-Eight Federal Preemption unless something harder than a Belgian court summary hits his desk tomorrow evening. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=25,
            changes={
                "location": "capitol_hill_coffeehouse",
                "emotional": "stung_hard_nosed_scrutiny -> blunt_washington_realism",
                "knowledge_gained": "vermeer_briefed_senator_pritchard_using_amherst_900k_withdrawal_and_day_30_chart",
            },
            cause="Gallagher confronts Claire, Nora, and Miriam with Senator Pritchard's actual Monday evening vote posture",
        ),
        "",
        "Gallagher turns brusquely toward Miriam, setting his pen down with sharp, unsparing Hill impatience.",
        "",
        "OWEN GALLAGHER",
        "And Ms. Hale, do not take this personally, because I liked your AARC transcript: Washington does NOT kill a federal interstate utility statute off a rural Vermont dairy co-op. If you walk into Dirksen Room Two-Fifty-Three Wednesday talking about quiet autonomy while Vermeer waves eighty-three-point-one percent and twelve unfunded graduate stipends, Senator Pritchard will gavel Section Four-Oh-Eight through before lunch. What exactly is Dr. Solis releasing when Suffolk's stay expires tomorrow at five?",
        "",
        "MIRIAM",
        "Thank you for skipping diplomatic flattery, Mr. Gallagher, because I did not ride six hours down here to give a pastoral sermon either. I am not citing Stowe alone on Wednesday; I am putting Stowe's seventy-nine percent rural transparent-exit curve right beside Dorchester's seventy-nine-point-five percent urban record across sixty thousand apartments and asking Thomas Vermeer under oath why he quoted my ninety-ten fieldwork to hide a Day-Forty-Five fee.",
        "",
        "CLAIRE HARGROVE",
        "And tomorrow at five-zero-zero PM Eastern sharp, Owen, Suffolk's seven-day stay dies by court order. Meet Rachel, Nora, Dr. Hofstetter, and me on the public Dirksen courtyard steps at five-fifteen once we break the seal on Beacon Hill's sub-vendor dropout files. If Adaptive Civic Systems merely ran compassionate winter smoothing, you will see it on page one. If they priced Day-Forty-Five deferred fees straight into their American revenue prospectus, you put that sheet under eighteen U.S.C. one-thousand-one Wednesday morning. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "capitol_hill_coffeehouse",
                "emotional": "grim_determined_steadiness -> razor_litigation_resolve",
            },
            cause="Claire pins Wednesday's Senate showdown squarely on Tuesday's 5:00 PM Suffolk stay expiration",
        ),
        "",
        "OWEN GALLAGHER",
        "Five-fifteen tomorrow on Dirksen's public steps, Claire, and bring Dr. Hofstetter's notarized Antwerp file right beside Massachusetts's unsealed tables. If you hand me real American fee arithmetic at five-fifteen, I will give Thomas Vermeer a morning he remembers all the way back to Brussels. Stay dry tonight, all of you.",
    ])
    beats.append((p153, {
        "turn_metadata": {
            "beat_id": 153,
            "scene_title": "The Majority Counsel's Line",
            "location_id": "loc_capitol_hill_coffeehouse",
            "in_world_timestamp": "2027-02-01T17:30:00Z",
            "in_world_day_label": "Monday, Feb 1, 2027 - 5:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "25 hours 15 minutes",
            "calendar_check": "Advances monotonically +25h 15m from Sun Jan 31 16:15Z to Mon Feb 1 17:30Z.",
            "why_cut_here": "Enters late in rainy Washington as Gallagher exposes Senator Pritchard's YES posture and cuts right as Claire locks a 5:15 PM Tuesday Dirksen courtyard handoff fifteen minutes after Suffolk's stay expires.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher wants indisputable American consumer-fee proof before Wednesday 9:30 AM; Claire needs him to hold Senator Pritchard open until Suffolk's stay lifts Tuesday at 5:00 PM.",
                    "what_if_they_fail": "Senator Pritchard gavels Section 408 through before lunch Wednesday, gutting Massachusetts's Audit Board.",
                    "why_now": "Vermeer already spent Monday morning pitching Pritchard with Amherst's $900k loss.",
                },
                "value_charge_flip": "washington_standing: uncertain -> steep_uphill_climb",
                "active_opposition_and_clock": "Tue Feb 2 5:00 PM Suffolk stay expiration; Wed Feb 3 9:30 AM Dirksen Room 253 markup.",
                "someone_behaves_badly": "Owen Gallagher bluntly dismisses Miriam's rural Vermont fieldwork across the table, warning her Washington does not legislate off a dairy co-op.",
            },
            "core_problem": "IS: Vermeer turned Amherst's $900k loss into Senate leverage with Chair Kenneth Pritchard; SHOULD: American statutory evidence unsealed Tuesday at 5:00 PM must break through K Street's framing.",
            "pressure_and_dilemma": "Everything rides on what sits inside Beacon Hill's sealed sub-vendor prospectus when Suffolk's stay lifts sixteen hours before the Senate gavel.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter arrives in Washington overnight carrying certified Antwerp itemized heating-surcharge records.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Exactly 23.5 hours left on Suffolk's charitable-trust stay before automatic expiration Tue Feb 2 at 5:00 PM.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer actively lobbies four Senate offices ahead of Wednesday's sworn testimony.",
                },
            ],
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": ["Vermeer pitched Senator Pritchard using Amherst's $900k loss and Rotterdam's Day-30 chart", "Konrad paid his own train fare cleanly", "Suffolk's stay expires Tuesday at 5:00 PM"],
                    "falsely_believes": ["Subcommittee Room 253 markup is the only legislative venue moving Section 408 this week"],
                    "hides": ["Genuine irritation at K Street trying to roll his committee chair before sworn testimony"],
                    "must_not_know": ["That Senate Appropriations leadership is preparing a stealth Section 914 omnibus backup"],
                    "nested_tom": ["Gallagher believes Miriam held her ground without flinching when he hit her Stowe credentials"],
                },
                "npc_miriam": {
                    "knows": ["Pritchard is leaning YES on Section 408", "Gallagher respects hard urban numbers over rural abstractions"],
                    "falsely_believes": ["Defeating Section 408 in Room 253 Wednesday saves Claire's Audit Board cleanly"],
                    "hides": ["Quiet amusement at Gallagher testing her composure like a cross-examiner"],
                    "must_not_know": ["What K Street and Appropriations staff will discuss tomorrow night at 11:48 PM"],
                    "nested_tom": ["Miriam believes Gallagher wants an excuse to nail Vermeer if Tuesday 5:01 PM delivers real numbers"],
                },
            },
            "cause_and_effect": "Because Vermeer spent Monday pitching Senator Pritchard off Amherst's $900k withdrawal, Gallagher warns Claire and Miriam bluntly that only hard unsealed American proof at Tuesday 5:15 PM can stop Section 408 Wednesday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Enthusiastically promises to kill Section 408 because he secretly supports the heroes.",
                    "original_chosen_reaction": "Counts actual Senate votes unsentimentally, brusquely tests Miriam's rural credentials, and demands real American fee arithmetic at 5:15 PM tomorrow.",
                    "new_light_reframe": "Makes Capitol Hill feel genuinely treacherous and earned.",
                    "voice_fingerprint_check": "Brisk, impatient Washington Majority Counsel cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp satisfaction noting Vermeer's staff checked his train ticket and found zero Bern breach.",
                    "whole_life_pressure": "Cold Washington rain soaking coat hem on the walk back to the Capitol Hill rowhouse.",
                    "sensory_perceptions": {"sight": "Rain streaking glass opposite Capitol limestone", "hearing": "Gallagher's brisk Washington voice", "touch_and_kinesthetics": "Dry paper edges of his monograph preprint", "smell": "Wet wool and dark roast", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 135 hearing Gallagher warn them how fast K Street moves"],
                    "emotions": {"surface_emotion": "calm detached observation", "hidden_underlying_emotion": "quiet pride watching Miriam answer Gallagher without blinking"},
                    "needs": ["Keep his Oct 2028 Bern rail 100% intact across every Capitol Hill step"],
                    "intentions": "Watch Tuesday's 5:00 PM stay lift cleanly from public ground.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Hill procedural pride resenting being rolled by Brussels PR before sworn evidence.",
                    "whole_life_pressure": "6:30 PM markup draft review with Senator Pritchard's chief of staff.",
                    "sensory_perceptions": {"sight": "Yellow Senate markup note beside Claire's worn leather briefcase", "hearing": "Miriam pairing Stowe 79% directly beside Dorchester 79.5%", "touch_and_kinesthetics": "Cool ceramic mug", "smell": "Coffee and rain", "taste": "Bitter roast"},
                    "triggered_memories": ["Watching a bad banking preemption rider embarrass his previous boss in 2023"],
                    "emotions": {"surface_emotion": "blunt impatient skepticism", "hidden_underlying_emotion": "genuine respect for Miriam's unflappable reply"},
                    "needs": ["Get hard unsealed American data tomorrow at 5:15 PM so Pritchard stops leaning YES"],
                    "intentions": "Meet Claire and Hofstetter at Dirksen steps at 5:15 PM sharp tomorrow.",
                    "internal_monologue": "She did not blink once when I hit her dairy co-op line. If Rachel Solis pulls real fee arithmetic out of Beacon Hill's files at five-oh-one tomorrow, Pritchard is going to listen.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Former-AG courtroom toughness matching Gallagher beat for beat.",
                    "whole_life_pressure": "Massachusetts Governor's policy office texting her hourly about Wednesday's preemption risk.",
                    "sensory_perceptions": {"sight": "Gallagher's yellow vote-count sheet", "hearing": "Rain drumming storefront glass", "touch_and_kinesthetics": "Warm teacup under fingers", "smell": "Espresso and damp tweed", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 67 facing Tobias and Nora across Montpelier pine before she ever switched sides"],
                    "emotions": {"surface_emotion": "cool unyielding poise", "hidden_underlying_emotion": "fierce impatience waiting twenty-three hours for Suffolk's stay to expire"},
                    "needs": ["Unseal Beacon Hill's sub-vendor files cleanly at 5:00 PM Tuesday without a single procedural slip"],
                    "intentions": "Prep Rachel's Massachusetts publication portal so every row lands live at 5:01 PM sharp.",
                    "internal_monologue": "Twenty-three hours and thirty minutes until Suffolk's stay dies. Not one minute early, not one minute late.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; grounded ethnographic confidence meeting Washington skepticism cleanly.",
                    "whole_life_pressure": "Reviewing her concise five-minute Wednesday Senate opening statement.",
                    "sensory_perceptions": {"sight": "Konrad's steady silhouette two tables back by the rain window", "hearing": "Gallagher conceding 5:15 PM tomorrow", "touch_and_kinesthetics": "Warm wool scarf", "smell": "Coffee and rain", "taste": "Plain roast"},
                    "triggered_memories": ["Beat 58 turning Lindqvist's condescension back on him at AARC"],
                    "emotions": {"surface_emotion": "calm dry poise", "hidden_underlying_emotion": "sharp readiness for Dirksen Room 253"},
                    "needs": ["Keep Wednesday's testimony crisp, empirical, and impossible to dismiss as idealism"],
                    "intentions": "Walk back with Konrad and refine her Stowe-plus-Dorchester witness outline tonight.",
                    "internal_monologue": "Good. I wanted to know what Senator Pritchard's sharpest objection sounded like before Wednesday morning, and Owen Gallagher just handed it to me straight.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Economist clarity focused squarely on Tuesday's 5:01 PM sub-vendor file.",
                    "whole_life_pressure": "Waiting on Dr. Sabine Hofstetter's Dulles landing confirmation tonight.",
                    "sensory_perceptions": {"sight": "Gallagher capping his yellow highlighter", "hearing": "Claire locking Dirksen courtyard 5:15 PM", "touch_and_kinesthetics": "Crisp Antwerp binder under palm", "smell": "Wet pavement and coffee", "taste": "Strong espresso"},
                    "triggered_memories": ["Beat 89 breaking the Suffolk unsealing order on Elm City Cohort A"],
                    "emotions": {"surface_emotion": "razor calm anticipation", "hidden_underlying_emotion": "keen eagerness to see what Adaptive fought seven days in Suffolk court to hide"},
                    "needs": ["Audit Beacon Hill's sub-vendor tables the instant Rachel breaks the seal tomorrow at 5:00 PM"],
                    "intentions": "Meet Hofstetter tomorrow morning and stand ready for 5:00 PM.",
                    "internal_monologue": "Adaptive paid expensive Boston lawyers to freeze those sub-vendor tables for seven days. Something far louder than Rotterdam is sitting inside that folder.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet surgical rigor protecting every compliance step.",
                    "whole_life_pressure": "Checking Dorchester's February 1 zero-deferred-fee report remotely from Washington.",
                    "sensory_perceptions": {"sight": "Dorchester holding clean at 79.5% on her tablet", "hearing": "Gallagher's crisp exit chime", "touch_and_kinesthetics": "Steady fingers on tablet bezel", "smell": "Coffee steam", "taste": "Black tea"},
                    "triggered_memories": ["Beat 95 reading her final twelve hex digits under DPU lights"],
                    "emotions": {"surface_emotion": "quiet steady concentration", "hidden_underlying_emotion": "determination not to let Section 408 erase Dorchester's model"},
                    "needs": ["Publish Beacon Hill's sub-vendor dropout files at 5:01 PM tomorrow with zero formatting defects"],
                    "intentions": "Verify her cryptographic release queue tonight at the rowhouse.",
                    "internal_monologue": "Tomorrow at five-zero-one Eastern, we finally see why Adaptive was terrified of Suffolk's docket.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard fully active as she lands in Washington.",
                    "whole_life_pressure": "Six-hour jet lag clearing Dulles diplomatic customs with Antwerp's notarized court ledger.",
                    "sensory_perceptions": {"sight": "Wet Dulles tarmac lights", "hearing": "Customs stamp clicking cleanly", "touch_and_kinesthetics": "Heavy leather diplomatic portfolio", "smell": "Jet fuel and winter rain", "taste": "Mineral water"},
                    "triggered_memories": ["Beat 151 hearing five New England presidents vote aye off Antwerp's court column"],
                    "emotions": {"surface_emotion": "austere composed resolve", "hidden_underlying_emotion": "quiet vigilance toward Brussels Trade Directorate chatter"},
                    "needs": ["Deliver certified Antwerp records beside Claire's 5:01 PM Massachusetts release tomorrow"],
                    "intentions": "Check into the Swiss Embassy guest quarters and meet the team at Dirksen steps tomorrow at 5:15 PM.",
                    "internal_monologue": "Antwerp broke Amherst cleanly. Tomorrow at five-fifteen we see what Massachusetts's unsealed files hand to the United States Senate.",
                    "offscreen_activity": "Clears Dulles diplomatic arrival with notarized Antwerp municipal housing-court filings ahead of Tuesday's 5:15 PM Dirksen courtyard handoff.",
                },
            ],
        },
        "screenplay_beat": {"script": s153},
        "player_handoff": {
            "active_dilemma": "Senator Kenneth Pritchard leans YES on Section 408 after Vermeer weaponized Amherst's $900k loss, leaving everything riding on Tuesday 5:00 PM when Suffolk's stay expires.",
            "prompt": "Advance twenty-three hours and forty-five minutes to Tuesday, Feb 2 at 5:15 PM on the public Dirksen Senate courtyard right after Claire and Rachel unseal Beacon Hill's sub-vendor files.",
        },
    }))

    # =========================================================================
    # BEAT 154: Tue Feb 2, 2027 - 5:15 PM | Dirksen Senate Public Courtyard | "Five-Zero-One Eastern"
    # SUFFOLK STAY EXPIRES AT 5:00 PM! trg_consortium_sunlight_covenant reactivates & FIRES as Claire & Rachel
    # publish Beacon Hill's sub-vendor prospectus exposing Adaptive's 11.4% "Deferred Reconciliation Fee Revenue"
    # projection! PLANTING NEW TRIGGER #2: trg_senate_preemption_record_test (target: npc_owen_gallagher, 48h,
    # explicit Exception #1: Committee Rule VII / must-pass omnibus energy appropriation bypass!).
    # Callback to Beat 107's six-foot compliance wall + Beat 87's indicator variable + Beat 120's Bern record.
    # =========================================================================
    p154 = (
        "Advancing twenty-three hours and forty-five minutes to 5:15 PM Tuesday, February second onto the cold wet "
        "granite courtyard outside Dirksen Senate Office Building fifteen minutes after Suffolk Superior Court's seven-"
        "day charitable-trust stay expired automatically at five sharp, I stand six full feet back beside the public "
        "stone balustrade honoring Beat One-Oh-Seven's exact compliance wall and my October 2028 Bern censure slip "
        "while Claire Hargrove, Rachel Solis, Dr. Nora Lindholm, Miriam, and newly arrived Dr. Sabine Hofstetter lay "
        "Massachusetts's newly published five-oh-one sub-vendor prospectus directly beside Antwerp's notarized court "
        "ledger in front of Senate Majority Counsel Owen Gallagher. When Gallagher glances six feet over at me after "
        "reading Adaptive's eleven-point-four-percent American deferred-fee revenue line, I speak one plain, unpaid "
        "scholar's sentence from behind the stone rail: recalling Boston's indicator-variable trial and Bern's December "
        "fourth record, if Section Four-Oh-Eight strips state boards from auditing eleven-point-four-percent Day-Forty-"
        "Five fee revenue under a Day-Thirty slide deck, the Senate is not preempting patchwork regulation, it is "
        "preempting arithmetic."
    )
    s154 = "\n".join([
        "EXT. DIRKSEN SENATE COURTYARD - DUSK",
        "",
        "Dusk mist halos Capitol lamps across wet granite. Konrad stands six clear feet back by the stone balustrade as Claire Hargrove and Dr. Sabine Hofstetter place three unsealed public dossiers onto the low parapet directly before Owen Gallagher. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_dirksen_courtyard",
            magnitude=25,
            changes={
                "lighting": "silver_dusk_capitol_floodlights_over_wet_granite_courtyard",
                "atmosphere": "explosive_5_01pm_unsealing_locking_senate_counsel_onto_sworn_comparison",
                "access_security": "open_public_senate_courtyard_konrad_six_feet_back",
            },
            cause="Suffolk's 7-day stay expires at 5:00 PM EST, unleashing Beacon Hill's U.S. sub-vendor prospectus outside Dirksen",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_adaptive_us_prospectus",
            magnitude=75,
            changes={
                "ownership_possession": "npc_claire_hargrove_and_npc_rachel_solis_published_live_on_massachusetts_audit_portal_at_1701_est",
                "spatial_location": "dirksen_courtyard_granite_parapet",
                "functional_or_digital_state": "unsealed_beacon_hill_sub_vendor_prospectus_modeling_11_4_percent_us_deferred_reconciliation_fee_revenue_from_day_45_rollovers",
            },
            cause="Suffolk stay expiration at 5:00 PM permits Massachusetts Open Audit Board to publish Adaptive's 11.4% U.S. fee-revenue model",
        ),
        "",
        "CLAIRE HARGROVE",
        "Five-zero-one Eastern, Owen, every line lawfully live on Massachusetts's public Open Civic Utility Audit portal with zero court stay left standing. Now you know why Adaptive Civic Systems spent seven days in Suffolk Superior Court hiding Beacon Hill's sub-vendor packet. Read schedule C-four of their American pilot prospectus: Adaptive Civic Systems did NOT design their forty-eight-hour pause solely to prevent January shutoffs. Their U.S. licensing model explicitly projects eleven-point-four percent gross 'Deferred Reconciliation Fee Revenue' harvested from Day-Forty-Five non-responder rollovers! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "active",
                "intensity_level": "suffolk_stay_expired_beacon_hill_sub_vendor_prospectus_published_live",
            },
            cause="Suffolk stay expires cleanly at 5:00 PM, reactivating and firing trg_consortium_sunlight_covenant on Beacon Hill's sub-vendor tables",
        ),
        "",
        "DR. SABINE HOFSTETTER",
        "And place my notarized Antwerp Municipal Civil Court ledger right beneath Schedule C-four, Mr. Gallagher, wholly outside EU Article Fourteen: twelve-point-four percent itemized deferred heating surcharges against two-point-one percent flat rent, paired with Dr. Lindholm's three staggered Rotterdam waves. Europe's open court dockets match Massachusetts's unsealed American revenue deck to the decimal. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "delivering_notarized_antwerp_court_docket_directly_to_senate_majority_counsel",
            },
            cause="Hofstetter pairs Antwerp's statutory heating-surcharge ledger directly beside Claire's 5:01 PM Massachusetts unsealing",
        ),
        "",
        "Gallagher stares at the eleven-point-four-percent line, glancing six feet over at Konrad's arithmetic remark. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_preemption_record_test",
            trigger_id="trg_senate_preemption_record_test",
            targets=["npc_owen_gallagher"],
            magnitude=75,
            changes={
                "name": "The Section 408 Empirical Threshold",
                "activation_status": "planted",
                "condition": "Whenever commercial utility trade witnesses or Adaptive Civic Systems invoke Section 408 Federal Civic-Interface Preemption to strip state audit boards like Massachusetts's Open Civic Utility Audit Board of oversight while claiming national interoperability reduces winter arrears, Owen Gallagher's hard-nosed Hill evidentiary pride compels him to enter every unsealed open-court municipal docket (Rotterdam and Antwerp 60-day housing-court filings), Massachusetts's 5:01 PM sub-vendor prospectus, and Dorchester's verified 79.5% zero-deferred-fee baseline directly into the formal Senate Commerce markup record and force a live sworn comparison under penalty of 18 U.S.C. 1001 before any committee vote proceeds.",
                "exceptions": [
                    "Suspended if Senate Commerce or Appropriations leadership invokes formal Committee Rule VII executive-session classification or merges Section 408 into a must-pass omnibus energy appropriation outside subcommittee markup",
                    "Strictly barred from granting Konrad Lindner any paid witness status, floor counsel access, or Swiss censure relief prior to October 2028",
                ],
                "hard_invariants": [
                    "Owen Gallagher remains an unsentimental Washington Majority Counsel loyal to bipartisan statutory durability, never becoming a partisan activist",
                    "Cannot be dissolved until Section 408 either clears/fails formal Senate Commerce markup or is stripped/amended publicly with a state-audit transparency carve-out",
                ],
                "cooldown_or_timer_hours": 48.0,
                "intensity_driver": "triggered_by_11_4_percent_us_fee_revenue_prospectus_and_antwerp_match",
            },
            cause="Claire's 5:01 PM unsealed 11.4% fee-revenue prospectus, Hofstetter's Antwerp ledger, and Konrad's unpaid arithmetic line plant trg_senate_preemption_record_test on Owen Gallagher",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=50,
            changes={
                "location": "dirksen_courtyard",
                "emotional": "blunt_washington_realism -> cold_stung_hill_fury",
                "knowledge_gained": "adaptive_us_prospectus_models_11_4_percent_day_45_deferred_reconciliation_fee_revenue",
            },
            cause="Gallagher realizes Vermeer pitched Senate offices on humanitarian smoothing while projecting 11.4% U.S. Day-45 fee revenue",
        ),
        "",
        "OWEN GALLAGHER",
        "Eleven-point-four percent projected American deferred-fee revenue sitting right inside Beacon Hill's own prospectus, and Thomas Vermeer stood in my boss's office yesterday morning lecturing us on elderly winter mortality? Preempting arithmetic is right, Mr. Lindner, and stay right behind that public gallery rail tomorrow morning so nobody touches your Bern order.",
        "Hear me clearly, Claire, Dr. Lindholm, Ms. Hale, and Dr. Hofstetter: unless leadership pulls this bill out of our subcommittee via an appropriations bypass, I am entering all three unsealed exhibits directly into Dirksen Room Two-Fifty-Three's sworn record at nine-thirty sharp tomorrow morning and pinning Thomas Vermeer under eighteen U.S.C. one-thousand-one before Senator Pritchard calls a single vote. Be through Dirksen security by eight-forty-five.",
        "",
        "RACHEL SOLIS",
        "Every SHA-256 verification log for Dorchester's clean seventy-nine-point-five percent zero-deferred-fee baseline is already indexed beside Schedule C-four, Mr. Gallagher. Zero surprise fees on our side of the ledger.",
        "",
        "MIRIAM",
        "Eight-forty-five sharp at Dirksen security, Mr. Gallagher. Come on, Konrad; let us get back to the rowhouse out of this cold rain and eat something warm before tomorrow's gavel.",
    ])
    beats.append((p154, {
        "turn_metadata": {
            "beat_id": 154,
            "scene_title": "Five-Zero-One Eastern",
            "location_id": "loc_dirksen_courtyard",
            "in_world_timestamp": "2027-02-02T17:15:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 - 5:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "23 hours 45 minutes",
            "calendar_check": "Advances monotonically +23h 45m from Mon Feb 1 17:30Z to Tue Feb 2 17:15Z, fifteen minutes after Suffolk's 5:00 PM stay expiration.",
            "why_cut_here": "Cuts the instant Claire's 5:01 PM unsealing exposes Adaptive's 11.4% U.S. fee-revenue projection and plants trg_senate_preemption_record_test on Owen Gallagher (explicitly foreshadowing his Omnibus Bypass Exception #1!).",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Hofstetter want Gallagher to put Adaptive's 11.4% fee-revenue prospectus under federal oath; Gallagher wants indisputable American evidence to stop his chair from being played.",
                    "what_if_they_fail": "Section 408 passes Wednesday morning shielding a concealed 11.4% U.S. fee harvest nationwide.",
                    "why_now": "Suffolk's 7-day stay just expired fifteen minutes ago at 5:00 PM sharp.",
                },
                "value_charge_flip": "vermeer_washington_shield: + -> blown_wide_open",
                "active_opposition_and_clock": "Wed Feb 3 9:30 AM Dirksen Room 253 sworn markup; unperceived K Street midnight counter-move brewing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Adaptive's own unsealed U.S. prospectus projects 11.4% Day-45 deferred-fee revenue while Vermeer sold Congress humanitarian smoothing; SHOULD: Federal preemption cannot pass on omitted arithmetic.",
            "pressure_and_dilemma": "Gallagher now has lethal ammunition for Room 253 tomorrow morning, yet his own remark about an appropriations bypass foreshadows the one Hill weapon outside his subcommittee's reach.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk's stay expired at 5:00 PM; reactivates and fires publishing Beacon Hill's U.S. sub-vendor prospectus live on Massachusetts's portal.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Pairs Antwerp's notarized statutory court ledger beside Massachusetts's 5:01 PM prospectus directly in Gallagher's hands.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Newly planted on Owen Gallagher with explicit 48h clock, Omnibus-Bypass Exception #1, and Konrad-Rail Exception #2.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer does not yet know Schedule C-four just hit Massachusetts's public portal at 5:01 PM.",
                },
            ],
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": ["Adaptive's unsealed U.S. prospectus projects 11.4% Deferred Reconciliation Fee Revenue", "Antwerp's notarized docket confirms +12.4% Day-45 heating surcharges", "Konrad stood six feet back unpaid honoring Bern"],
                    "falsely_believes": ["K Street will try to fight Schedule C-four inside Room 253 tomorrow morning"],
                    "hides": ["Genuine anger at realizing Thomas Vermeer played Senator Pritchard's office yesterday"],
                    "must_not_know": ["That utility trade counsel will meet Pritchard's legislative director and Senate Appropriations staff at 11:48 PM tonight"],
                    "nested_tom": ["Gallagher believes Vermeer cannot survive 18 U.S.C. 1001 questioning on Schedule C-four tomorrow"],
                },
                "npc_thomas_vermeer": {
                    "knows": ["Suffolk's stay expires at 5:00 PM today"],
                    "falsely_believes": ["His Washington K Street coalition can manage any Massachusetts sub-vendor press splash"],
                    "hides": ["Sharp tension knowing Schedule C-four's 11.4% fee projection is now live on the web"],
                    "must_not_know": ["That Gallagher already has Schedule C-four paired beside Antwerp's notarized ledger in hand"],
                    "nested_tom": ["Vermeer believes K Street's omnibus contingency will protect Adaptive even if Room 253 turns ugly"],
                },
            },
            "cause_and_effect": "Because Suffolk's stay expires at 5:00 PM freeing Claire and Rachel to publish Schedule C-four's 11.4% fee projection beside Hofstetter's Antwerp docket, Gallagher locks trg_senate_preemption_record_test onto tomorrow's 9:30 AM sworn hearing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Boasts that Section 408 is dead forever and shakes everyone's hand warmly.",
                    "original_chosen_reaction": "Responds with cold stung Hill professionalism, explicitly noting the one procedural escape hatch ('unless leadership pulls this bill via an appropriations bypass') before setting an 8:45 AM security deadline.",
                    "new_light_reframe": "Plants organic procedural foreshadowing for Beat 159's Season 3 Midpoint Reversal without feeling like a plot twist out of thin air.",
                    "voice_fingerprint_check": "Sharp, experienced Senate counsel voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition of Gallagher's offhand 'appropriations bypass' caveat.",
                    "whole_life_pressure": "Cold Washington drizzle soaking shoulders during the walk back to Capitol Hill rowhouse.",
                    "sensory_perceptions": {"sight": "Capitol floodlights reflecting across Schedule C-four's 11.4% column", "hearing": "Gallagher's cold crisp commitment for 9:30 AM", "touch_and_kinesthetics": "Wet stone balustrade six feet back from the table", "smell": "Cold rain and wet granite", "taste": "Rainy winter air"},
                    "triggered_memories": ["Beat 107 holding six feet back by Boston Public Library's windowsill"],
                    "emotions": {"surface_emotion": "austere watchful stillness", "hidden_underlying_emotion": "quiet pride watching Claire and Hofstetter lock the floor cleanly"},
                    "needs": ["Keep tomorrow's public gallery seat wholly unpaid and uncrossed while staying alert for legislative detours"],
                    "intentions": "Walk home with Miriam and rest cleanly ahead of 8:45 AM security.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Newly planted Section 408 Empirical Threshold firing hard against being misled by Brussels.",
                    "whole_life_pressure": "Briefing Senator Pritchard personally tonight at 7:00 PM with Schedule C-four.",
                    "sensory_perceptions": {"sight": "Schedule C-four 11.4% fee revenue highlighted clean", "hearing": "Konrad's quiet arithmetic line from six feet back", "touch_and_kinesthetics": "Raindrops on crisp legal bond paper", "smell": "Wet limestone", "taste": "Dry winter mist"},
                    "triggered_memories": ["Beat 142 realizing Vermeer omitted Day 45 in Boston"],
                    "emotions": {"surface_emotion": "icy prosecutorial command", "hidden_underlying_emotion": "stung professional fury at Vermeer lecturing his chair"},
                    "needs": ["Put Schedule C-four in front of Senator Pritchard tonight and trap Vermeer cleanly under oath tomorrow"],
                    "intentions": "Prepare tomorrow's 18 U.S.C. 1001 cross-examination outline immediately.",
                    "internal_monologue": "Eleven-point-four percent projected American deferred-fee revenue. Let us see Thomas Vermeer smile through that under federal oath at nine-thirty.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant fully reactivated and firing.",
                    "whole_life_pressure": "Massachusetts press inquiries already exploding onto her state phone since 5:01 PM.",
                    "sensory_perceptions": {"sight": "Gallagher's posture snapping straight over Schedule C-four", "hearing": "Capitol traffic humming past First Street", "touch_and_kinesthetics": "Cold briefcase handle", "smell": "Rain and wool", "taste": "Plain cold air"},
                    "triggered_memories": ["Beat 121 downsizing out of Back Bay to build an honest state board"],
                    "emotions": {"surface_emotion": "flint vindication", "hidden_underlying_emotion": "steady caution remembering K Street rarely loses quietly"},
                    "needs": ["Prepare her concise sworn testimony for 9:30 AM tomorrow"],
                    "intentions": "Walk back with Rachel and Nora to finalize tomorrow's printed Senate exhibit tabs.",
                    "internal_monologue": "Wait until Boston Globe and Politico pick up Schedule C-four before seven. Tomorrow morning we fight on open ground.",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard operating cleanly on both continents.",
                    "whole_life_pressure": "Brussels Trade Directorate sent two curt diplomatic inquiries to her Swiss Embassy desk this afternoon.",
                    "sensory_perceptions": {"sight": "Antwerp's statutory seal resting cleanly beneath Schedule C-four", "hearing": "Gallagher citing 18 U.S.C. 1001", "touch_and_kinesthetics": "Dry leather gloves", "smell": "Wet stone", "taste": "Plain water"},
                    "triggered_memories": ["Beat 126 promising Montpelier she would never audit polished vendor slides"],
                    "emotions": {"surface_emotion": "austere disciplined satisfaction", "hidden_underlying_emotion": "cool alertness toward Brussels Trade Directorate pressure"},
                    "needs": ["Sit cleanly in Dirksen's diplomatic observer row tomorrow morning"],
                    "intentions": "Return to the Swiss Embassy and answer Brussels's diplomatic cable calmly.",
                    "internal_monologue": "Schedule C-four proves what Antwerp's clerks already showed. Now let us see how quickly Brussels Trade reacts once Washington hears the number.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep statistical pride watching zero-PII math survive every legal wall.",
                    "whole_life_pressure": "Chilled fingers in wet gloves; craving hot soup back at the rowhouse.",
                    "sensory_perceptions": {"sight": "Green verified upload badge on her phone from Massachusetts's live portal", "hearing": "Claire's crisp delivery", "touch_and_kinesthetics": "Cold wet wind", "smell": "Rain", "taste": "Cold damp air"},
                    "triggered_memories": ["Beat 78 sealing her first SHA-256 checksum inside Sarah Alvarez's safe"],
                    "emotions": {"surface_emotion": "quiet steady relief", "hidden_underlying_emotion": "intense pride in Dorchester's spotless 79.5% record"},
                    "needs": ["Keep every exhibit hash spotless for tomorrow's 9:30 AM clerk desk"],
                    "intentions": "Print ten extra copies of Dorchester's SHA-256 table tonight.",
                    "internal_monologue": "Schedule C-four is public forever now. Nobody can seal it back up.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; grounded luminous clarity on the eve of federal oath.",
                    "whole_life_pressure": "Testifying before the United States Senate in sixteen hours.",
                    "sensory_perceptions": {"sight": "Konrad standing completely composed six feet back by wet granite", "hearing": "Gallagher committing to 9:30 AM sharp", "touch_and_kinesthetics": "Warm wool collar tucked around chin", "smell": "Rainy winter evening", "taste": "Cool rain air"},
                    "triggered_memories": ["Beat 136 watching Vermeer twist her 90/10 thesis in Copley Atrium"],
                    "emotions": {"surface_emotion": "calm bright poise", "hidden_underlying_emotion": "quiet exhilaration ahead of facing Vermeer under federal oath"},
                    "needs": ["Eat warm supper with Konrad and step cleanly off the Washington clock tonight"],
                    "intentions": "Walk back to their Capitol Hill rowhouse with Konrad for a quiet evening before dawn.",
                    "internal_monologue": "Eleven-point-four percent deferred fee revenue. Tomorrow morning Thomas Vermeer stops quoting my fieldwork like a bedtime story.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Hawk-eyed archival instinct watching Washington's nighttime lobbying feed.",
                    "whole_life_pressure": "Late Tuesday night Montpelier desk lamp burning past 11:00 PM while Ruth leaves tea beside his elbow.",
                    "sensory_perceptions": {"sight": "Live LDA late-evening disclosure feed refreshing on Montpelier terminal", "hearing": "Vermont snow ticking against glass", "touch_and_kinesthetics": "Warm china cup", "smell": "Peppermint tea", "taste": "Mint"},
                    "triggered_memories": ["Beat 141 spotting K Street's backchannel calls to Amherst"],
                    "emotions": {"surface_emotion": "quiet patient focus", "hidden_underlying_emotion": "rising suspicion as K Street goes strangely quiet about Suffolk's 5:00 PM lift"},
                    "needs": ["Catch any overnight lobbying disclosure linking utility trade counsel to Senate Appropriations"],
                    "intentions": "Stay up until midnight refreshing the federal LDA portal and call Washington at 7:45 AM.",
                    "internal_monologue": "Five-oh-one passed and K Street did not even file a press counter-motion. That means they are already walking down a quieter hallway.",
                    "offscreen_activity": "Monitors the Senate Lobbying Disclosure Act portal late into Tuesday night, catching an 11:48 PM meeting filing linking utility trade counsel to Senator Pritchard's legislative director and a senior Senate Appropriations clerk.",
                },
            ],
        },
        "screenplay_beat": {"script": s154},
        "player_handoff": {
            "active_dilemma": "Schedule C-four's 11.4% fee-revenue projection just locked Owen Gallagher onto a live 9:30 AM sworn Senate showdown tomorrow morning while Konrad keeps his six-foot Bern wall intact.",
            "prompt": "Return to your quiet Capitol Hill rowhouse room with Miriam for one unhurried, unarmored night before Wednesday's Senate gavel falls.",
        },
    }))

    # =========================================================================
    # BEAT 155: Tue Feb 2, 2027 - 10:20 PM | Capitol Hill Rowhouse Guestroom | "Behind the Gallery Rail"
    # Earned Consensual Adult Intimacy Sequence #2 (50% non-graphic soft-erotic literary prose; strictly
    # consenting adults Miriam 25 [100% trigger-free] & Konrad; zero graphic pornography, zero tics).
    # =========================================================================
    p155 = (
        "Advancing five hours and five minutes to 10:20 PM Tuesday inside our quiet second-floor Capitol Hill rowhouse "
        "guestroom as steady winter rain brushes the brick sill eleven hours before Miriam takes the United States "
        "Senate witness oath, I lay Beat Sixteen's creased white index card cleanly beside her bound Stowe-and-"
        "Dorchester witness folder and my intact October 2028 Bern censure slip under the warm bedside lamp. Telling "
        "her simply that sitting silent behind tomorrow's public gallery rail while she speaks completely in her own "
        "unscripted voice is the proudest seat I have ever held, I turn off the hall light and gather her smoothly "
        "against me when she sets her folder aside and reaches for my collar."
    )
    s155 = "\n".join([
        "INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT",
        "",
        "Rain whispers along brick sills. Amber light warms Beat Sixteen's card as Miriam draws Konrad close by his collar. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_hill_rowhouse",
            magnitude=25,
            changes={
                "lighting": "warm_bedside_amber_lamp_against_rainy_washington_brick",
                "atmosphere": "deep_unhurried_sensual_closeness_on_eve_of_sworn_senate_testimony",
                "access_security": "private_capitol_hill_guestroom",
            },
            cause="Konrad and trigger-free Miriam share an unguarded night together before Wednesday's Washington Senate hearing",
        ),
        "",
        "MIRIAM",
        "Eleven hours from now I swear in before a United States Senate subcommittee, Konrad, and you sit silently behind that wooden gallery rail keeping every millimeter of your Bern order spotless while Thomas Vermeer tries to explain eleven-point-four percent. Do you have any idea how rare it is to stand beside a man who never once needs to step in front of my microphone to feel tall?",
        "Stop standing three inches back looking composed and come straight into my reach. Let me slip this soft wool sweater cleanly over your head so I can feel the warmth of your chest beneath my palms. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "capitol_hill_rowhouse",
                "emotional": "calm_bright_poise -> deeply_present_sensual_warmth",
                "physiological": "warm_steady_breath_against_konrad_in_lamplight",
            },
            cause="Miriam steps into unhurried, wholly free adult closeness before taking federal oath",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "capitol_hill_rowhouse",
                "emotional": "deeply_present_unarmored_tenderness -> grounded_unhurried_devotion",
            },
            cause="Konrad meets Miriam completely free of armor or strategic distance on the eve of Washington's hearing",
        ),
        "",
        "She kisses him slowly as his palms warm her waist beneath cotton.",
        "",
        "MIRIAM",
        "Mmm... slower like that, Konrad, letting your mouth stay warm across mine before you trace down along my jaw and the quiet line of my throat. Feel how steady my heartbeat runs beneath your fingertips? No rehearsal notes left in my head, no Senate room waiting inside these walls, only winter rain on Capitol brick and your breath warm beside my neck.",
        "Yes... kiss right along my collarbone again, slow and unhurried while my fingers weave cleanly into the hair at your nape. Ease the cotton off my shoulder and pull me down beside you onto the warm quilt.",
        "",
        "Wool folds over the chair in warm lamplight beside rainy glass.",
        "",
        "MIRIAM",
        "Stay right here over me, palms warming smoothly down my waist and ribs while your lips return soft and deep to mine. Feel how clean and steady this room stays when neither of us is hiding a card or guarding an exit? Four months ago we began across two black cups wondering whether anyone in a warm room truly chooses freely. Look at us tonight in Washington with Beat Sixteen's card resting face-up beside a Senate binder and zero hidden leverage anywhere between us. Tomorrow morning we walk into Dirksen Room Two-Fifty-Three side by side. Tonight just hold me close against you, kiss me slowly, and let the whole city wait until dawn.",
    ])
    beats.append((p155, {
        "turn_metadata": {
            "beat_id": 155,
            "scene_title": "Behind the Gallery Rail",
            "location_id": "loc_capitol_hill_rowhouse",
            "in_world_timestamp": "2027-02-02T22:20:00Z",
            "in_world_day_label": "Tuesday, Feb 2, 2027 - 10:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 5 minutes",
            "calendar_check": "Advances monotonically +5h 05m on Tue Feb 2, 2027 from 17:15Z to 22:20Z.",
            "why_cut_here": "Delivers earned consensual adult intimacy and deep emotional parity right before Wednesday's Senate hearing climax and midpoint reversal.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants complete unhurried presence beside Konrad before walking onto the United States Senate floor tomorrow morning.",
                    "what_if_they_fail": "Capitol Hill's pressure turns them back into guarded tacticians rather than equal partners.",
                    "why_now": "In eleven hours she takes federal oath while Konrad sits strictly silent behind the public rail.",
                },
                "value_charge_flip": "pre_hearing_tension: high -> luminous_unarmored_parity",
                "active_opposition_and_clock": "Wed Feb 3 9:30 AM Dirksen Room 253 markup; Prof. Gert watching midnight LDA filings in Montpelier.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow tests both their empirical craft and Konrad's silent 2028 boundary before Congress; SHOULD: Mutual chosen belonging stands wholly separate from institutional podiums.",
            "pressure_and_dilemma": "Konrad cannot speak on the Senate floor to shield Miriam tomorrow; trusting her completely without steering is the exact growth his arc earned.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Schedule C-four is live on Massachusetts's portal and queued for 9:30 AM Senate entry.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Antwerp's notarized court ledger is queued alongside Schedule C-four for tomorrow's diplomatic observer floor.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Gallagher preps his 18 U.S.C. 1001 cross-examination for 9:30 AM tomorrow.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer learns of Massachusetts's 5:01 PM publication and coordinates urgently with K Street tonight.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Schedule C-four and Antwerp's court docket enter Room 253 at 9:30 AM tomorrow", "Konrad honors his Oct 2028 gallery rail cleanly"],
                    "falsely_believes": ["Winning Room 253 tomorrow morning finishes Section 408 cleanly"],
                    "hides": ["Deep quiet tenderness knowing Konrad has zero lingering hunger to control her voice"],
                    "must_not_know": ["That K Street is meeting Pritchard's legislative director and Appropriations staff at 11:48 PM tonight"],
                    "nested_tom": ["Miriam believes Konrad's quietness tonight is total trust in her independent scholarship"],
                },
            },
            "cause_and_effect": "Because Schedule C-four locked tomorrow's 9:30 AM Senate showdown cleanly, Konrad and Miriam claim one unarmored evening of mutual warmth before dawn breaks over Capitol Hill.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Asks Konrad to coach her Senate answers or fret nervously over Vermeer.",
                    "original_chosen_reaction": "Celebrates Konrad's effortless respect for her independent microphone and pulls him wholly into warm, unhurried intimacy.",
                    "new_light_reframe": "Completes the emotional arc from Beat 1's covert coffee to true adult parity right before the season's midpoint blow lands.",
                    "voice_fingerprint_check": "Grounded, intimate, unpretentious anthropologist voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep settled peace knowing he never needs a podium or cue to belong beside Miriam.",
                    "whole_life_pressure": "7:45 AM coffee with Claire and Nora before clearing Dirksen security at 8:45 AM.",
                    "sensory_perceptions": {"sight": "Warm bedside lamp catching Beat 16's card beside Miriam's witness binder", "hearing": "Steady Washington rain against brick glass", "touch_and_kinesthetics": "Warmth of Miriam's hands across his shoulders and chest", "smell": "Rain air and clean cotton", "taste": "Warmth of her lips"},
                    "triggered_memories": ["Beat 123 shedding every last ounce of Zurich armor beside the cedar stove"],
                    "emotions": {"surface_emotion": "deep quiet tenderness", "hidden_underlying_emotion": "fierce quiet pride in Miriam taking the Senate oath"},
                    "needs": ["Hold Miriam unhurriedly through the rainy night before morning arrives"],
                    "intentions": "Be completely present with zero clocks checked until dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; warm assured parity and mutual desire.",
                    "whole_life_pressure": "Sworn testimony before Senator Kenneth Pritchard in eleven hours.",
                    "sensory_perceptions": {"sight": "Amber glow across Konrad's calm face", "hearing": "Quiet breath beside her neck", "touch_and_kinesthetics": "Warm palms sliding smoothly beneath soft cotton along her waist", "smell": "Wool, rain, and skin warmth", "taste": "Warmth against her mouth"},
                    "triggered_memories": ["Beat 1's rainy library night four months ago"],
                    "emotions": {"surface_emotion": "warm unguarded closeness", "hidden_underlying_emotion": "deep calm certainty stepping into tomorrow"},
                    "needs": ["Savor unhurried closeness with Konrad before morning's Senate lights"],
                    "intentions": "Leave Capitol Hill outside the glass until sunrise.",
                    "internal_monologue": "Tomorrow belongs to the open record. Tonight belongs completely to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered technocratic pragmatism realizing Schedule C-four breaks his Room 253 defense.",
                    "whole_life_pressure": "Late-night call with K Street utility association counsel in Georgetown after seeing Massachusetts's 5:01 PM publication.",
                    "sensory_perceptions": {"sight": "Schedule C-four highlighted red on hotel laptop", "hearing": "K Street counsel confirming an 11:48 PM meeting with Appropriations staff", "touch_and_kinesthetics": "Cool glass of sparkling water", "smell": "Hotel linen", "taste": "Mineral water"},
                    "triggered_memories": ["Beat 138 thinking he could outlast Boston's purism on clean Day-30 numbers"],
                    "emotions": {"surface_emotion": "clipped calculating poise", "hidden_underlying_emotion": "sharp distaste for needing K Street's omnibus detour to survive Schedule C-four"},
                    "needs": ["Avoid perjury under 18 U.S.C. 1001 tomorrow morning while K Street moves Section 914 into Appropriations"],
                    "intentions": "Tell the literal truth on Schedule C-four tomorrow without apologizing for winter deferral, leaving Washington's real vote to the omnibus floor.",
                    "internal_monologue": "I will not commit perjury in Room Two-Fifty-Three over Schedule C-four. Let Gallagher win his subcommittee headline while Appropriations locks the winter energy omnibus.",
                    "offscreen_activity": "Reviews Massachusetts's newly published Schedule C-four with K Street utility counsel ahead of their 11:48 PM meeting with Senate Appropriations staff.",
                },
            ],
        },
        "screenplay_beat": {"script": s155},
        "player_handoff": {
            "active_dilemma": "Morning approaches on Capitol Hill as Prof. Gert catches a suspicious 11:48 PM K Street lobbying disclosure back in Montpelier.",
            "prompt": "Execute a crisp HBO fade-to-black into Wednesday morning at 7:45 AM to take Prof. Gert's urgent Montpelier warning before walking into Dirksen Room 253.",
        },
    }))

    # =========================================================================
    # BEAT 156: Wed Feb 3, 2027 - 7:45 AM | Capitol Hill Rowhouse Kitchen | "The Committee Morning"
    # Crisp HBO Fade-to-Black (+9h 25m) straight into Wednesday morning reckoning!
    # Over travel dark Sumatran coffee, Prof. Gert calls urgently from Montpelier's public archive: he caught
    # an 11:48 PM Senate Lobbying Disclosure Act filing showing utility-association counsels met privately with
    # Senator Pritchard's legislative director AND a senior Senate Appropriations clerk!
    # =========================================================================
    p156 = (
        "Cutting cleanly across a nine-hour-and-twenty-five-minute overnight fade-to-black into pale frost-washed "
        "Wednesday morning at 7:45 AM, February third inside our Capitol Hill rowhouse kitchen, I press hot Briggs dark "
        "Sumatran coffee from our travel bag beside Beat Sixteen's white card and my intact October 2028 Bern censure "
        "slip as Miriam checks her witness collar and Claire Hargrove, Rachel Solis, and Dr. Nora Lindholm arrive with "
        "stamped exhibit packets. Setting the kitchen phone squarely on speaker the instant Prof. Gert calls from "
        "Montpelier's public archive with an eleven-forty-eight PM lobbying alert, I listen closely as a much quieter "
        "shadow falls over today's nine-thirty Senate hearing."
    )
    s156 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAPITOL HILL ROWHOUSE KITCHEN - MORNING",
        "",
        "Crisp February sun breaks across wet brick yards. Steam rises from dark Sumatran mugs beside stamped Senate exhibit folders as Prof. Gert's dry Vermont voice rings out sharp over the kitchen speakerphone. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_lda_midnight_filing",
            magnitude=50,
            changes={
                "ownership_possession": "npc_prof_gert_flagged_on_public_senate_lda_portal_at_0710_est",
                "spatial_location": "montpelier_reading_room_and_washington_kitchen_speaker",
                "functional_or_digital_state": "1148pm_k_street_lobbying_disclosure_logging_private_meeting_with_pritchard_legislative_director_and_senate_appropriations_clerk",
            },
            cause="Prof. Gert catches an 11:48 PM K Street lobbying disclosure involving Senate Appropriations staff hours before Room 253",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Good morning, Washington, and drink that Briggs dark Sumatran fast because Ruth kept my kettle hot until midnight for a reason. At eleven-forty-eight last night, six hours after Claire's Audit Board published Adaptive's eleven-point-four-percent fee prospectus, two senior utility-trade counsels filed a mandatory Capitol Hill lobbying contact log. They did NOT meet with Owen Gallagher, and they did NOT file a single written rebuttal for Dirksen Room Two-Fifty-Three.",
        "They logged a forty-five-minute late-night session with Senator Kenneth Pritchard's legislative director AND a senior energy clerk from the Senate Appropriations Committee! Why does a utility trade lobby stop fighting a Commerce subcommittee markup and walk down the hall to Senate Appropriations at midnight, Claire? "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "emotional": "granite_season_3_steadiness -> razor_archival_alarm",
                "knowledge_gained": "k_street_met_pritchard_director_and_senate_appropriations_clerk_at_1148pm",
            },
            cause="Gert's zero-dollar Montpelier reading room spots K Street pivoting toward Senate Appropriations overnight",
        ),
        "",
        "CLAIRE HARGROVE",
        "Because they read Schedule C-four at five-zero-one yesterday and realized Thomas Vermeer cannot defend eleven-point-four-percent deferred fees under federal oath! Wait, Arthur, remember Owen Gallagher's exact side remark on the Dirksen steps yesterday: 'unless leadership pulls this bill via an appropriations bypass.' If K Street is building an appropriations fallback behind Room Two-Fifty-Three, we have to destroy Section Four-Oh-Eight so thoroughly on public television at nine-thirty that no senator wants their fingerprints on a stealth copy! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "capitol_hill_rowhouse",
                "emotional": "razor_litigation_resolve -> braced_high_alert_urgency",
                "knowledge_gained": "k_street_met_senate_appropriations_energy_clerk_at_1148pm",
            },
            cause="Claire connects Gert's 11:48 PM LDA catch directly to Gallagher's appropriations-bypass warning",
        ),
        "",
        "NORA",
        "Thank you for burning midnight oil in Montpelier snow, Prof. Gert; tell Ruth we owe her a whole crate of Vermont apples when we get back north. Rachel and I double-checked every single Antwerp and Dorchester footnote at six-thirty. If K Street plans an end-run, let us make Thomas Vermeer admit that eleven-point-four-percent revenue line under penalty of perjury first.",
        "",
        "RACHEL SOLIS",
        "Agreed. Dr. Sabine Hofstetter just texted from the Swiss Embassy that she is already seated in Dirksen's diplomatic observer row with Antwerp's wax-stamped original, and Owen Gallagher cleared our exhibit tabs with the Senate clerk ten minutes ago.",
        "",
        "MIRIAM",
        "Eight-fifteen leaves us thirty minutes to clear Dirksen security cleanly, everyone. Keep your October 2028 slip right in your coat pocket, Konrad, take your silent seat behind the public gallery rail, and watch what happens when ninety-ten meets federal oath. Thank you, Arthur; we will call you right after the gavel.",
    ])
    beats.append((p156, {
        "turn_metadata": {
            "beat_id": 156,
            "scene_title": "The Committee Morning",
            "location_id": "loc_capitol_hill_rowhouse",
            "in_world_timestamp": "2027-02-03T07:45:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 - 7:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 25 minutes",
            "calendar_check": "Advances monotonically +9h 25m via crisp HBO fade-to-black from Tue Feb 2 22:20Z to Wed Feb 3 07:45Z.",
            "why_cut_here": "Cuts cleanly from warm fade-to-black into icy morning dread as Prof. Gert catches K Street's 11:48 PM Senate Appropriations contact log one hour before Dirksen Room 253 opens.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Prof. Gert warns Washington that K Street already pivoted to Senate Appropriations overnight; Claire needs an overwhelming public victory at 9:30 AM to make any stealth rider toxic.",
                    "what_if_they_fail": "Even winning Room 253 leaves Massachusetts's Audit Board ambushed from behind by a must-pass Appropriations bill.",
                    "why_now": "Dirksen Room 253 opens in 105 minutes and security check-in starts at 8:45 AM.",
                },
                "value_charge_flip": "morning_confidence: + -> shadowed_by_appropriations_dread",
                "active_opposition_and_clock": "Wed Feb 3 9:30 AM Dirksen Room 253 sworn hearing; stealth Appropriations rider assembling off-screen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: K Street stopped fighting Commerce and met Senate Appropriations at 11:48 PM; SHOULD: Putting Vermeer's 11.4% fee model under federal oath on C-SPAN must burn down both tracks if possible.",
            "pressure_and_dilemma": "They cannot confront an unseen Appropriations text before it is filed; they must still win Room 253 decisively first.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire carries Schedule C-four straight into Dirksen Room 253.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter is already seated in Dirksen's diplomatic observer row with Antwerp's stamped original.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Gallagher cleared all three exhibits for 9:30 AM, unaware yet of the 11:48 PM Appropriations meeting.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer heads to Dirksen knowing Schedule C-four is public and preparing to avoid perjury.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["K Street met Pritchard's legislative director and a senior Senate Appropriations clerk at 11:48 PM", "Gallagher cleared all three unsealed exhibits for 9:30 AM"],
                    "falsely_believes": ["Crushing Section 408 publicly on C-SPAN at 9:30 AM will deter Appropriations leadership from touching a copycat rider"],
                    "hides": ["Cold knot in her stomach remembering how ruthless federal appropriations bills are"],
                    "must_not_know": ["That the stealth Section 914 text targets $48M in Massachusetts LIHEAP winter heating grants directly"],
                    "nested_tom": ["Claire believes Prof. Gert just earned his zero-dollar reading room another gold star"],
                },
                "npc_prof_gert": {
                    "knows": ["Two utility-trade counsels met Pritchard's director and an Appropriations clerk for 45 minutes at 11:48 PM"],
                    "falsely_believes": ["Warning Claire before 9:30 AM gives Gallagher time to block any appropriations detour"],
                    "hides": ["Quiet pride that his Montpelier terminal still out-reads K Street"],
                    "must_not_know": ["That Appropriations leadership already locked the Section 914 omnibus draft before sunrise"],
                    "nested_tom": ["Gert believes Claire caught the exact implications immediately"],
                },
            },
            "cause_and_effect": "Because Prof. Gert spots K Street's 11:48 PM Appropriations meeting on the public LDA portal, the team heads into Dirksen Room 253 knowing they must defeat Vermeer overwhelmingly under oath while watching their back.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Remains off-screen as a retired Vermont cheerleader while the action moves to Washington.",
                    "original_chosen_reaction": "Uses his zero-dollar Montpelier public archive to spot a genuine 11:48 PM federal LDA filing that foreshadows Washington's Appropriations ambush.",
                    "new_light_reframe": "Keeps Season 1's moral anchor actively vital to Season 3's Washington plot.",
                    "voice_fingerprint_check": "Dry, shrewd Vermont academic watchdog.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear rested morning alertness snapping immediately onto the Appropriations threat.",
                    "whole_life_pressure": "Passing through Dirksen public visitor screening without carrying any briefing notes.",
                    "sensory_perceptions": {"sight": "Morning sun hitting steaming Briggs dark Sumatran beside Beat 16's card", "hearing": "Prof. Gert's dry warning over speaker", "touch_and_kinesthetics": "Warm stoneware mug", "smell": "Dark Sumatran coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 141 Gert catching K Street calling Amherst presidents"],
                    "emotions": {"surface_emotion": "composed razor focus", "hidden_underlying_emotion": "steady dread recognizing Appropriations bypasses subcommittee testimony"},
                    "needs": ["Honor his silent gallery rail seat cleanly while watching Pritchard's face closely at 9:30 AM"],
                    "intentions": "Walk with Miriam to Dirksen security and observe Room 253 silently.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; calm fearless readiness stepping toward federal oath.",
                    "whole_life_pressure": "Five-minute sworn Senate testimony opposite Thomas Vermeer.",
                    "sensory_perceptions": {"sight": "Crisp white tabs along her witness folder", "hearing": "Gert's warm Vermont voice across the line", "touch_and_kinesthetics": "Neat wool blazer collar", "smell": "Dark coffee", "taste": "Clean black roast"},
                    "triggered_memories": ["Beat 58 taking the AARC microphone cleanly"],
                    "emotions": {"surface_emotion": "steady luminous calm", "hidden_underlying_emotion": "quiet resolve to make every word on C-SPAN count"},
                    "needs": ["Deliver an unassailable sworn account of Stowe, Dorchester, and honest choice"],
                    "intentions": "Clear Dirksen security by 8:45 AM beside Claire, Nora, and Rachel.",
                    "internal_monologue": "An eleven-forty-eight meeting with Appropriations means Room Two-Fifty-Three has to be unforgettable. Good. Let us put the remaining ten percent straight into the Congressional Record.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "High-alert litigation instinct bracing for a two-front Capitol Hill ambush.",
                    "whole_life_pressure": "Defending Massachusetts's entire Open Civic Utility Audit Board statute in 105 minutes.",
                    "sensory_perceptions": {"sight": "Stamped Schedule C-four exhibit tabs", "hearing": "Gert naming Senate Appropriations", "touch_and_kinesthetics": "Cold grip on porcelain mug", "smell": "Coffee and rain-washed air", "taste": "Strong coffee"},
                    "triggered_memories": ["Beat 154 hearing Gallagher mention an appropriations bypass"],
                    "emotions": {"surface_emotion": "braced steel focus", "hidden_underlying_emotion": "sharp foreboding over what Appropriations is drafting"},
                    "needs": ["Alert Owen Gallagher quietly before 9:30 AM and crush Section 408 publicly"],
                    "intentions": "Walk straight to Dirksen Room 253 and tip off Gallagher about the 11:48 PM LDA log.",
                    "internal_monologue": "If K Street walked down to Appropriations at midnight, we are not just fighting Vermeer today. Let us win nine-thirty cleanly first.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Focused economist sharpness ready for federal cross-examination.",
                    "whole_life_pressure": "Three hours of sleep checking Antwerp decimals.",
                    "sensory_perceptions": {"sight": "Rotterdam wave plots clipped behind Antwerp's statutory return", "hearing": "Claire locking their 8:15 departure", "touch_and_kinesthetics": "Warm coffee mug", "smell": "Dark Sumatran", "taste": "Bitter black coffee"},
                    "triggered_memories": ["Beat 131 winning her Rule 9 doctorate without an NDA"],
                    "emotions": {"surface_emotion": "crisp dry readiness", "hidden_underlying_emotion": "pride sitting beside Miriam and Claire under federal oath"},
                    "needs": ["Nail every decimal of Rotterdam, Antwerp, and Schedule C-four in Room 253"],
                    "intentions": "Walk into Dirksen and make Vermeer's Day-30 mirage collapse on television.",
                    "internal_monologue": "Let Appropriations try defending eleven-point-four-percent deferred fees after C-SPAN broadcasts Thomas Vermeer admitting it under oath.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet precision anchoring Dorchester's zero-deferred-fee proof.",
                    "whole_life_pressure": "Keeping her SHA-256 verification thumbdrive and printouts organized for Senate clerks.",
                    "sensory_perceptions": {"sight": "Neat gray binders stacked beside kitchen toaster", "hearing": "Hofstetter's text confirming diplomatic row seating", "touch_and_kinesthetics": "Warm wool scarf", "smell": "Coffee", "taste": "Black tea"},
                    "triggered_memories": ["Beat 95 placing Dorchester's checksum cleanly on Massachusetts's record"],
                    "emotions": {"surface_emotion": "calm quiet resolve", "hidden_underlying_emotion": "determination to protect sixty thousand Boston families"},
                    "needs": ["Enter Dorchester's spotless 79.5% baseline into the Senate Commerce record"],
                    "intentions": "Walk to Dirksen beside Claire and hand the clerk all ten exhibit sets.",
                    "internal_monologue": "Dorchester held seventy-nine-point-five percent with zero deferred fees. Nothing K Street writes at midnight can erase a working winter tariff.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic Midwest Senate Commerce Chair weighing constituent heating stability against party leadership pressure.",
                    "whole_life_pressure": "Appropriations leadership already informed his legislative director at midnight they have a backup omnibus vehicle if Room 253 blows up.",
                    "sensory_perceptions": {"sight": "Schedule C-four sitting atop his morning briefing binder in Dirksen Suite 240", "hearing": "Owen Gallagher summarizing Antwerp and Massachusetts's 5:01 PM release", "touch_and_kinesthetics": "Heavy wooden gavel resting inside folder", "smell": "Leather chair and black coffee", "taste": "Plain diner coffee"},
                    "triggered_memories": ["Seeing a Midwest utility scandal burn a colleague in 2022"],
                    "emotions": {"surface_emotion": "impassive senatorial gravitas", "hidden_underlying_emotion": "genuine irritation at Thomas Vermeer omitting 11.4% fee revenue during Monday's courtesy visit"},
                    "needs": ["Run a fair, disciplined 9:30 AM hearing without letting Vermeer embarrass his subcommittee on C-SPAN"],
                    "intentions": "Let Owen Gallagher pin Vermeer cleanly on Schedule C-four and table Section 408 if the numbers fail.",
                    "internal_monologue": "Vermeer sat in my office Monday talking about freezing grandmothers and forgot to mention eleven-point-four percent deferred fee revenue. Give Owen the floor at nine-thirty.",
                    "offscreen_activity": "Reviews Schedule C-four with Owen Gallagher in Dirksen Suite 240 and authorizes full sworn questioning under 18 U.S.C. 1001.",
                },
            ],
        },
        "screenplay_beat": {"script": s156},
        "player_handoff": {
            "active_dilemma": "Prof. Gert's 11:48 PM LDA catch warns K Street already met Senate Appropriations overnight, making an overwhelming sworn triumph in Dirksen Room 253 essential.",
            "prompt": "Take your silent, unpaid public gallery seat inside Dirksen Senate Commerce Hearing Room 253 at 9:35 AM as Section 408 goes under federal oath.",
        },
    }))

    return beats


def build_beats_157_to_160() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 157-160 (Episode 8: Senate Floor & Midpoint Reversal)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 157: Wed Feb 3, 2027 - 9:35 AM | Dirksen Senate Commerce Hearing Room 253 | "Under Federal Oath"
    # LIVE TRIGGER COLLISION #2: trg_senate_preemption_record_test (Gallagher) x trg_consortium_sunlight_covenant
    # (Claire) x trg_geneva_open_benchmark_rule (Hofstetter) x trg_scaffolding_falsifiability_duel (Vermeer)!
    # Konrad sits silent & unpaid behind the public gallery rail honoring Bern Oct 2028. Senator Kenneth Pritchard (58)
    # opens markup; Gallagher pins Vermeer under 18 U.S.C. 1001 with Schedule C-four (11.4% fee revenue) & Antwerp.
    # =========================================================================
    p157 = (
        "Advancing one hour and fifty minutes to 9:35 AM Wednesday, February third inside the packed oak-paneled Senate "
        "Commerce Hearing Room 253 in the Dirksen Building as television cameras pan across the dais, I sit completely "
        "silent and unpaid behind the public wooden gallery rail with my coat folded over my lap and my intact October "
        "2028 Bern censure order resting inside my breast pocket while Dr. Sabine Hofstetter observes from the diplomatic "
        "row. Watching Subcommittee Chair Senator Kenneth Pritchard swear in Thomas Vermeer beside Claire Hargrove, Dr. "
        "Nora Lindholm, and Miriam Hale under federal oath, I keep my face wholly still as Owen Gallagher drops "
        "Massachusetts's five-oh-one Schedule C-four and Antwerp's notarized court ledger directly onto Vermeer's lectern."
    )
    s157 = "\n".join([
        "INT. DIRKSEN SENATE COMMERCE HEARING ROOM 253 - MORNING",
        "",
        "Bright television lights gleam over dark walnut paneling and brass microphones. Senator Kenneth Pritchard, fifty-eight, trim steel-rimmed glasses sharp above a navy suit, raps the gavel once while Konrad sits silent behind the rear wooden gallery rail. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_dirksen_room_253",
            magnitude=50,
            changes={
                "lighting": "bright_c_span_overhead_lights_across_walnut_senate_dais",
                "atmosphere": "quadruple_trigger_collision_under_federal_senate_oath",
                "access_security": "open_us_senate_subcommittee_hearing_konrad_behind_gallery_rail",
            },
            cause="Senate Commerce Subcommittee opens sworn markup on Section 408 Federal Civic-Interface Preemption",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_kenneth_pritchard",
            magnitude=50,
            changes={
                "location": "dirksen_room_253",
                "age": 58,
                "role": "us_senate_commerce_subcommittee_chair",
                "emotional": "impassive_senatorial_gravitas -> sharp_displeased_scrutiny",
            },
            cause="Senator Pritchard presides over sworn Section 408 markup having just reviewed Schedule C-four",
        ),
        "",
        "THOMAS VERMEER",
        "Mr. Chairman, thank you for convening this hearing on Section Four-Oh-Eight Federal Civic-Interface Preemption. Our European winter telemetry in Rotterdam achieved eighty-three-point-one percent heating protection by giving stressed renters a forty-eight-hour reflective pause before losing winter coverage. Yet just three days ago, state-level activism out of Massachusetts drove nine hundred thousand dollars of philanthropic research funding straight out of six New England universities. Uniform federal interoperability standards prevent state boards from sabotaging proven winter safety tools.",
        "",
        "SENATOR KENNETH PRITCHARD",
        "Appreciate the opening, Mr. Vermeer, and remember every witness at that mahogany table sits under eighteen U.S.C. one-thousand-one federal oath today. Majority Counsel Owen Gallagher, enter your three certified exhibits and put your question cleanly. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_preemption_record_test",
            trigger_id="trg_senate_preemption_record_test",
            targets=["npc_owen_gallagher"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "entering_schedule_c4_antwerp_docket_and_dorchester_79_5_under_18_usc_1001",
            },
            cause="Owen Gallagher fires trg_senate_preemption_record_test entering all three unsealed exhibits into the Senate record",
        ),
        "",
        "OWEN GALLAGHER",
        "Mr. Vermeer, entered onto the permanent Senate record without objection are Exhibit One, Massachusetts Open Civic Utility Audit Board's five-zero-one PM publication of Beacon Hill's unsealed U.S. pilot prospectus, Schedule C-four; Exhibit Two, Dr. Sabine Hofstetter's notarized Antwerp Municipal Civil Court sixty-day arrears return wholly outside EU Article Fourteen; and Exhibit Three, Dr. Nora Lindholm's Rotterdam three-wave difference-in-differences ledger. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "schedule_c4_entered_into_us_senate_sworn_record",
            },
            cause="Claire Hargrove's 5:01 PM Massachusetts sunlight publication collides live with Vermeer on the Senate floor",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "antwerp_notarized_docket_entered_into_us_senate_record",
            },
            cause="Hofstetter's notarized Antwerp statutory heating-surcharge ledger enters the Senate record alongside Schedule C-four",
        ),
        "You sat in Chairman Pritchard's office Monday morning praising elderly winter protection and never once mentioned two numbers printed right in front of you. First, Antwerp's public court clerks show base rent arrears flat at two-point-one percent while itemized deferred heating surcharges jumped twelve-point-four percent on Day Forty-Five. Second, line fourteen of your own American pilot prospectus models eleven-point-four percent gross 'Deferred Reconciliation Fee Revenue' collected from Day-Forty-Five non-responder rollovers! Under penalty of perjury, Mr. Vermeer: did Adaptive Civic Systems price Day-Forty-Five deferred fees directly into your American licensing return?",
        "",
        "Every camera lens pivots straight onto Thomas Vermeer as his falsifiability undertaking locks squarely under federal oath. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_scaffolding_falsifiability_duel",
            trigger_id="trg_scaffolding_falsifiability_duel",
            targets=["npc_thomas_vermeer"],
            magnitude=75,
            changes={
                "activation_status": "active",
                "intensity_level": "pinned_under_18_usc_1001_between_schedule_c4_and_antwerp_open_court_docket",
            },
            cause="Unsealed Schedule C-four and Antwerp open court dockets bypass EU Article 14 and pin Vermeer live under federal oath",
        ),
        "",
        "CLAIRE HARGROVE",
        "And note for the Chairman before Mr. Vermeer answers: Massachusetts's Open Audit Board is NOT an activist group chasing nine hundred thousand dollars off campus. We run Dorchester's sixty-thousand-household winter heating charter at seventy-nine-point-five percent unforced retention with zero deferred fee buckets, zero mid-February surprise bills, and every verification checksum published open-access by Dr. Rachel Solis.",
        "",
        "SENATOR KENNETH PRITCHARD",
        "Answer Counsel Gallagher's question yes or no first, Mr. Vermeer, and then we hear directly from Dr. Lindholm and Ms. Hale before this chair touches a single markup line.",
    ])
    beats.append((p157, {
        "turn_metadata": {
            "beat_id": 157,
            "scene_title": "Under Federal Oath",
            "location_id": "loc_dirksen_room_253",
            "in_world_timestamp": "2027-02-03T09:35:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 - 9:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 50 minutes",
            "calendar_check": "Advances monotonically +1h 50m on Wed Feb 3, 2027 from 07:45Z to 09:35Z.",
            "why_cut_here": "Cuts on the exact razor edge after Gallagher fires all three unsealed exhibits into Vermeer's face under 18 U.S.C. 1001 and Chair Pritchard demands a yes-or-no answer.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gallagher and Claire force Vermeer to answer for Schedule C-four's 11.4% fee revenue under federal oath; Vermeer must survive without committing perjury.",
                    "what_if_they_fail": "If Vermeer deflects cleanly, Section 408 still passes and erases Massachusetts's Audit Board.",
                    "why_now": "Live C-SPAN cameras and federal oath lock the exact second before markup voting.",
                },
                "value_charge_flip": "vermeer_senate_control: + -> pinned_under_oath",
                "active_opposition_and_clock": "Live Senate Commerce Room 253 markup; stealth Appropriations rider still looming unseen off-screen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vermeer sold Congress humanitarian smoothing while his own U.S. prospectus priced 11.4% Day-45 deferred fee revenue; SHOULD: Sworn federal testimony must expose the discrepancy in daylight.",
            "pressure_and_dilemma": "Lying invites a federal felony under 18 U.S.C. 1001; telling the truth destroys Section 408 inside Subcommittee Room 253.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Fires entering Schedule C-four, Antwerp's notarized docket, and Rotterdam's staggered waves under 18 U.S.C. 1001.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Collides live on the Senate floor via Massachusetts's unsealed 5:01 PM sub-vendor prospectus.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Collides live via Antwerp's notarized statutory heating-surcharge ledger outside EU Article 14.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "firing",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "EU Article 14 can no longer shield Vermeer against open Belgian court records and Massachusetts's unsealed American prospectus.",
                },
            ],
            "who_knows_what": {
                "npc_kenneth_pritchard": {
                    "knows": ["Schedule C-four projects 11.4% U.S. deferred fee revenue", "Antwerp's open court records confirm +12.4% Day-45 heating surcharges", "Dorchester holds 79.5% with zero deferred fees"],
                    "falsely_believes": ["Tabling Section 408 here ends his personal involvement cleanly"],
                    "hides": ["Genuine irritation at Vermeer omitting Schedule C-four during Monday's courtesy visit"],
                    "must_not_know": ["How fiercely Appropriations leadership intends to push Section 914 before noon"],
                    "nested_tom": ["Pritchard believes Gallagher handed him the exact record needed to kill Section 408 safely"],
                },
                "npc_thomas_vermeer": {
                    "knows": ["Lying under 18 U.S.C. 1001 is a federal crime", "Schedule C-four sits printed directly in front of Chairman Pritchard"],
                    "falsely_believes": ["Admitting the fee line honestly while defending winter smoothing keeps his European technocratic reputation intact"],
                    "hides": ["Cold shock hearing how cleanly Antwerp and Massachusetts matched decimals"],
                    "must_not_know": ["How fast Brussels Trade Directorate will react to today's C-SPAN feed"],
                    "nested_tom": ["Vermeer believes K Street's Appropriations fallback is already locked regardless of Room 253"],
                },
            },
            "cause_and_effect": "Because Gallagher collides Claire's 5:01 PM Schedule C-four and Hofstetter's Antwerp court docket directly onto Vermeer's lectern under federal oath, Vermeer is trapped between perjury and admitting Adaptive's 11.4% fee revenue model live on television.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "obvious_cliche_reaction": "Defends K Street corruptly and cuts off Gallagher's microphone.",
                    "original_chosen_reaction": "Stays an unsentimental pragmatic senator who hates being blindsided on C-SPAN and forces Vermeer to answer yes or no under 18 U.S.C. 1001.",
                    "new_light_reframe": "Makes Room 253's victory feel authentic and makes Beat 159's Appropriations end-run twice as chilling.",
                    "voice_fingerprint_check": "Dry, measured Midwestern senatorial authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total unmoving poise honoring his silent public gallery seat behind Bern's 2028 line.",
                    "whole_life_pressure": "Watching Miriam's steady posture from row three as television cameras sweep the table.",
                    "sensory_perceptions": {"sight": "Walnut dais shining under C-SPAN lights while Schedule C-four sits open before Pritchard", "hearing": "Gallagher's crisp federal-oath question echoing cleanly", "touch_and_kinesthetics": "Folded wool coat across knees", "smell": "Polished walnut and wool", "taste": "Dry hearing-room air"},
                    "triggered_memories": ["Beat 117 watching Miriam hold Vogel's room completely on her own two feet"],
                    "emotions": {"surface_emotion": "austere still vigilance", "hidden_underlying_emotion": "quiet pride watching an unrigged coalition win on open arithmetic"},
                    "needs": ["Remain 100% silent behind the gallery rail while watching Vermeer's answer"],
                    "intentions": "Watch how Vermeer answers under oath and how Pritchard closes markup.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Falsifiability duel colliding directly with federal perjury law.",
                    "whole_life_pressure": "Three European ministry clients watching the live Washington stream from Brussels and The Hague.",
                    "sensory_perceptions": {"sight": "Schedule C-four printed stark beside Antwerp's red statutory seal", "hearing": "Chairman Pritchard demanding yes or no", "touch_and_kinesthetics": "Cool brass gooseneck mic beside fingers", "smell": "Warm television lights", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 136 disdaining Martin Lindqvist for forging timestamps"],
                    "emotions": {"surface_emotion": "icy composed technocratic pride", "hidden_underlying_emotion": "sharp humiliation realizing Schedule C-four stripped his moral high ground"},
                    "needs": ["Answer truthfully without collapsing into melodrama or committing perjury"],
                    "intentions": "Concede the 11.4% fee projection literally while defending winter deferral's safety intent.",
                    "internal_monologue": "I am not Martin Lindqvist; I will not lie under federal oath over a printed prospectus line. Admit the revenue share cleanly and let K Street finish this on the Appropriations floor.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Section 408 Empirical Threshold firing at peak precision.",
                    "whole_life_pressure": "Noticing Pritchard's legislative director texting rapidly from the back staff bench.",
                    "sensory_perceptions": {"sight": "Vermeer's knuckles resting flat on mahogany", "hearing": "Press pens scribbling behind him", "touch_and_kinesthetics": "Crisp exhibit binder edge", "smell": "Coffee and polished oak", "taste": "Plain water"},
                    "triggered_memories": ["Beat 154 promising Claire he would give Vermeer a morning he remembered to Brussels"],
                    "emotions": {"surface_emotion": "razor prosecutorial command", "hidden_underlying_emotion": "nagging curiosity why Pritchard's legislative director is texting nonstop in the back row"},
                    "needs": ["Lock Vermeer's sworn admission onto the Congressional Record before markup closes"],
                    "intentions": "Hold the floor cleanly as Nora and Miriam follow up.",
                    "internal_monologue": "Got him cold on Schedule C-four. Wait: why is Pritchard's legislative director staring at his phone like a countdown clock?",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant vindicated live in Congress.",
                    "whole_life_pressure": "Remembering Prof. Gert's 11:48 PM Appropriations warning even as Room 253 turns their way.",
                    "sensory_perceptions": {"sight": "Pritchard leaning forward over Dorchester's 79.5% ledger", "hearing": "Vermeer's silence stretching before his mic", "touch_and_kinesthetics": "Warm leather chair back", "smell": "Walnut polish", "taste": "Clean water"},
                    "triggered_memories": ["Beat 95 testifying as a newly resigned lawyer in Boston"],
                    "emotions": {"surface_emotion": "flint poised command", "hidden_underlying_emotion": "deep sober relief watching Massachusetts's board earn Senate respect"},
                    "needs": ["Keep Dorchester's 79.5% record immovable in Senate print"],
                    "intentions": "Let Miriam and Nora deliver the knockout comparison next.",
                    "internal_monologue": "Every penny I lost in Delaware Chancery just paid itself back on C-SPAN. Now stay sharp for what Appropriations tries after lunch.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; luminous steady focus awaiting her microphone.",
                    "whole_life_pressure": "Speaking directly after Nora to put Beat 1's 90/10 proof onto the U.S. Senate record.",
                    "sensory_perceptions": {"sight": "Red broadcast light glowing on the wall camera", "hearing": "Pritchard calling her name cleanly", "touch_and_kinesthetics": "Smooth linen edge of her Stowe binder", "smell": "Warm wood", "taste": "Clean water"},
                    "triggered_memories": ["Beat 1 saying ninety percent is gravity and ten percent is deciding where to put your feet"],
                    "emotions": {"surface_emotion": "quiet unflinching poise", "hidden_underlying_emotion": "deep steady gratitude glancing briefly back toward Konrad behind the rail"},
                    "needs": ["Answer Vermeer's paternalism clearly once he finishes answering Gallagher"],
                    "intentions": "Speak plain, grounded empirical truth straight into the Senate microphone.",
                    "internal_monologue": "Listen closely, Mr. Vermeer. In five minutes we put the remaining ten percent into the United States Congressional Record.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet statistical vigilance sitting directly behind Claire in the technical witness row.",
                    "whole_life_pressure": "Confirming Massachusetts's live portal didn't crash under sudden Washington press traffic.",
                    "sensory_perceptions": {"sight": "Live server health green on silent phone", "hearing": "Gallagher quoting her SHA-256 verification ledger", "touch_and_kinesthetics": "Crisp printed telemetry sheets", "smell": "Walnut and wool", "taste": "Plain water"},
                    "triggered_memories": ["Beat 140 finding Day 45 overnight beside Nora"],
                    "emotions": {"surface_emotion": "steady quiet satisfaction", "hidden_underlying_emotion": "pride hearing Dorchester's 79.5% read aloud before Congress"},
                    "needs": ["Stand ready if any senator challenges Dorchester's technical hashes"],
                    "intentions": "Hand Claire any supplemental SHA-256 sheets requested by the clerk.",
                    "internal_monologue": "Zero crashes on the Massachusetts portal and Schedule C-four is trending across Capitol Hill.",
                    "offscreen_activity": "Monitors Massachusetts's public audit portal traffic quietly from the technical witness row behind Claire.",
                },
            ],
        },
        "screenplay_beat": {"script": s157},
        "player_handoff": {
            "active_dilemma": "Thomas Vermeer sits pinned under 18 U.S.C. 1001 federal oath on Schedule C-four's 11.4% deferred fee revenue while Nora and trigger-free Miriam await the Senate microphone.",
            "prompt": "Remain silently behind the public Senate gallery rail at 10:25 AM as Vermeer answers under oath and Miriam delivers the empirical truth of the remaining ten percent.",
        },
    }))

    # =========================================================================
    # BEAT 158: Wed Feb 3, 2027 - 10:25 AM | Dirksen Senate Commerce Hearing Room 253 | "The Remaining Ten Percent Under Oath"
    # Vermeer refuses perjury and admits the 11.4% U.S. deferred-fee projection under federal oath while defending
    # winter smoothing (trg_scaffolding_falsifiability_duel resolves cleanly to expired!). Dr. Nora Lindholm pairs
    # Antwerp/Rotterdam beside Dorchester 79.5%, and 100%-trigger-free Miriam Hale pays off Beat 1's 90/10 thesis
    # & Beat 58's AARC floor directly on the U.S. Senate record! Chair Kenneth Pritchard TABLES Section 408!
    # =========================================================================
    p158 = (
        "Advancing fifty minutes to 10:25 AM inside Dirksen Room 253 as live cameras hold tight on the witness table "
        "and Dr. Sabine Hofstetter takes crisp notes in the diplomatic row, I remain completely silent and motionless "
        "behind the wooden public gallery rail honoring Bern's October 2028 wall to the millimeter. Watching Thomas "
        "Vermeer choose literal sworn candor over perjury on Schedule C-four before Dr. Nora Lindholm lays Rotterdam "
        "beside Dorchester and wholly unconditioned Miriam Hale steps cleanly into her Senate microphone to reclaim "
        "Beat One's ninety-ten thesis directly across the mahogany table, I watch Senator Kenneth Pritchard drop the "
        "gavel tabling Section Four-Oh-Eight in subcommittee."
    )
    s158 = "\n".join([
        "INT. DIRKSEN SENATE COMMERCE HEARING ROOM 253 - LATE MORNING",
        "",
        "Hush holds across the bright walnut chamber. Thomas Vermeer adjusts his brass microphone with cool, bruised technocratic poise, meeting Senator Kenneth Pritchard straight on. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_scaffolding_falsifiability_duel",
            trigger_id="trg_scaffolding_falsifiability_duel",
            targets=["npc_thomas_vermeer"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "resolved_under_federal_oath_vermeer_concedes_11_4_percent_us_fee_revenue_projection",
            },
            cause="Under 18 U.S.C. 1001 oath and Antwerp/Schedule C-four proof, Vermeer admits the 11.4% U.S. fee-revenue projection, shattering his proprietary IP shield",
        ),
        "",
        "THOMAS VERMEER",
        "Yes, Chairman Pritchard, under federal oath: Schedule C-four did model eleven-point-four percent gross U.S. revenue from Day-Forty-Five deferred reconciliation tiers, because commercial municipal infrastructure requires sustainable financing. I make zero false confession here, however: our engineers genuinely designed the forty-eight-hour pause to stop panicked January shutoffs, not to copy Martin Lindqvist's Zurich fraud. If this committee rejects proprietary stability tiers openly, so be it. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_thomas_vermeer",
            magnitude=50,
            changes={
                "location": "dirksen_room_253",
                "emotional": "granite_cornered_defense -> austere_unrepentant_concession",
                "social_relational": "admitted_11_4_percent_day_45_fee_revenue_under_18_usc_1001_shattering_ip_shield",
            },
            cause="Vermeer avoids federal perjury while holding his paternalistic conviction intact as his IP exemption collapses",
        ),
        "",
        "NORA",
        "Thank you for plain arithmetic under oath, Mr. Vermeer. Look at the two winter ledgers sitting side by side in Chairman Pritchard's binder: Adaptive Civic Systems' forty-eight-hour pause delivers eighty-three-point-one percent on Day Thirty ONLY by dumping twelve-point-four percent excess deferred heating surcharges onto Antwerp households on Day Forty-Five and pricing eleven-point-four percent fee revenue in America. Right beside it sits Massachusetts's open Dorchester charter, audited by Dr. Rachel Solis with zero trade-secret seals: seventy-nine-point-five percent unforced winter retention across sixty thousand urban apartments, zero deferred fee buckets, zero mid-February surprise bills.",
        "",
        "Miriam leans calmly toward her brass microphone, voice steady, warm, and wholly unscripted across the packed chamber.",
        "",
        "MIRIAM",
        "Chairman Pritchard, twice this winter Mr. Vermeer quoted my June 2026 Vermont fieldwork arguing that because ninety percent of stressed human choice bends to social gravity and fatigue, private vendors ought to add hidden friction to protect citizens from themselves. I answered that exact argument before the American Anthropological Review Council in October, and I will put it onto the United States Senate record today.",
        "Ninety percent is gravity, Mr. Chairman, yet the remaining ten percent is where democratic consent actually lives: when an ordinary renter sees the exit door clearly in plain language and still decides where to put their feet. Rural Stowe held seventy-nine percent honestly. Urban Dorchester held seventy-nine-point-five percent honestly. You do not need to hide an eleven-point-four-percent fee behind a forty-eight-hour delay to keep families warm in winter; you only need to treat citizens like consenting adults rather than balance-sheet inventory. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "dirksen_room_253",
                "emotional": "deeply_present_sensual_warmth -> luminous_unshakeable_clarity",
                "social_relational": "reclaimed_beat_1_90_10_thesis_on_us_senate_sworn_record_trigger_free",
            },
            cause="100% trigger-free Miriam Hale places the empirical proof of unrigged choice directly into the Congressional Record",
        ),
        "",
        "Pritchard removes his glasses, eyes Schedule C-four, and raps the gavel.",
        "",
        "SENATOR KENNETH PRITCHARD",
        "This chair is not asking the United States Senate to preempt Massachusetts's open utility audit board so an overseas vendor can collect eleven-point-four percent deferred fees in the dark. Section Four-Oh-Eight Federal Preemption is formally TABLED in subcommittee, effective immediately, with all three open exhibits entered into permanent Senate print. Hearing adjourned! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_section_408_markup",
            magnitude=100,
            changes={
                "functional_or_digital_state": "formally_tabled_in_senate_commerce_subcommittee_after_vermeer_sworn_11_4_percent_admission",
            },
            cause="Senator Pritchard tables Section 408 in subcommittee following Vermeer's sworn admission and Nora/Miriam's testimony",
        ),
        "",
        "Press murmur rises. By the staff door, Owen Gallagher freezes over a flashing phone.",
        "",
        "OWEN GALLAGHER",
        "Do not celebrate yet, Claire, Nora, Miriam. Meet me in the marble corridor after recess; Appropriations leadership just filed something.",
    ])
    beats.append((p158, {
        "turn_metadata": {
            "beat_id": 158,
            "scene_title": "The Remaining Ten Percent Under Oath",
            "location_id": "loc_dirksen_room_253",
            "in_world_timestamp": "2027-02-03T10:25:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 - 10:25 AM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m on Wed Feb 3, 2027 from 09:35Z to 10:25Z.",
            "why_cut_here": "Pays off Beat 1's 90/10 thesis on the U.S. Senate record, resolves Vermeer's falsifiability duel cleanly, tables Section 408, and cuts right on Owen Gallagher freezing over an ominous staff text.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Nora want Senator Pritchard to table Section 408 on open empirical grounds; Vermeer wants to avoid perjury without repudiating paternalistic winter design.",
                    "what_if_they_fail": "Section 408 strips state oversight nationwide.",
                    "why_now": "Pritchard's gavel decides Section 408's fate in subcommittee right now.",
                },
                "value_charge_flip": "section_408_threat: critical -> tabled_with_hidden_aftershock_incoming",
                "active_opposition_and_clock": "Immediate post-hearing Appropriations ambush flashing onto Owen Gallagher's phone.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Open arithmetic and unscripted adult testimony defeat Section 408 cleanly in Room 253; SHOULD: Winning a fair public hearing ought to settle the law, yet Washington rarely fights on only one track.",
            "pressure_and_dilemma": "Vermeer stays dignified and unrepentant even in subcommittee defeat, hinting he already knows Room 253 was never K Street's final floor.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "expired_explicitly",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer admits the 11.4% U.S. fee projection under federal oath, shattering Adaptive's proprietary IP exemption and explicitly expiring the falsifiability duel.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Successfully forces sworn comparison and tables Section 408 in subcommittee, right before Gallagher's phone flashes the Appropriations bypass.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Schedule C-four is permanently archived in Congressional print.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Antwerp's open court docket enters Congressional print as Brussels Trade Directorate prepares retaliation.",
                },
            ],
            "who_knows_what": {
                "npc_owen_gallagher": {
                    "knows": ["Section 408 is tabled in subcommittee", "His staff text just alerted him that Senate Appropriations inserted Section 914 into the Winter Energy Omnibus"],
                    "falsely_believes": ["He can still catch Claire before lunch and figure out a floor amendment before next week"],
                    "hides": ["White-hot fury at Appropriations leadership rolling his subcommittee chair"],
                    "must_not_know": ["That Brussels Trade Directorate is simultaneously moving against Sabine Hofstetter's inquiry"],
                    "nested_tom": ["Gallagher believes Thomas Vermeer knew about Section 914 the entire time he sat at that witness table"],
                },
                "npc_miriam": {
                    "knows": ["Vermeer admitted 11.4% deferred fee revenue under federal oath", "Senator Pritchard tabled Section 408 cleanly"],
                    "falsely_believes": ["Claire and Rachel's Massachusetts Audit Board is finally safe"],
                    "hides": ["Luminous quiet joy glancing back toward Konrad sitting silent behind the wooden rail"],
                    "must_not_know": ["What Appropriations leadership just slipped into the Federal Winter Energy Omnibus"],
                    "nested_tom": ["Miriam believes Gallagher's sudden stillness by the staff door means something ugly just broke"],
                },
            },
            "cause_and_effect": "Because Vermeer admits Adaptive's 11.4% U.S. fee-revenue projection under oath and Miriam reclaims Beat 1's 90/10 thesis before Congress, Pritchard tables Section 408 in subcommittee — triggering K Street's pre-loaded Appropriations omnibus bypass.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Breaks down sweating or shouts 'You cannot handle the truth!'",
                    "original_chosen_reaction": "Admits the literal 11.4% prospectus line calmly under 18 U.S.C. 1001 while standing firmly behind his winter deferral engineering.",
                    "new_light_reframe": "Preserves Vermeer's formidable intellectual dignity and explains why he looks eerily calm losing Room 253.",
                    "voice_fingerprint_check": "Cool, precise, unsentimental Brussels technocrat.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet pride watching Miriam claim Beat 1's thesis on the national stage, instantaneously tempered by spotting Gallagher freeze over his phone.",
                    "whole_life_pressure": "Waiting cleanly behind the wooden gallery rail until the chamber clears.",
                    "sensory_perceptions": {"sight": "Pritchard's gavel striking walnut and Gallagher's face turning flint by the staff door", "hearing": "Miriam's clear voice carrying through the room", "touch_and_kinesthetics": "Warmth of Beat 16's card inside his coat pocket", "smell": "Wood polish and warm broadcast lights", "taste": "Dry room air"},
                    "triggered_memories": ["Beat 1's rainy library night and Beat 58's AARC floor"],
                    "emotions": {"surface_emotion": "austere quiet pride", "hidden_underlying_emotion": "sharp alarm spotting Gallagher's frozen posture"},
                    "needs": ["Keep his Bern gallery boundary spotless and hear what just hit Gallagher's phone"],
                    "intentions": "Meet Miriam and Claire in the public corridor as soon as the doors open.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; pure authentic scholarly fulfillment.",
                    "whole_life_pressure": "Hands still steady collecting her June Stowe affidavits as press reporters surge toward the rail.",
                    "sensory_perceptions": {"sight": "Pritchard's nod of respect across walnut", "hearing": "Press murmurs breaking after the gavel", "touch_and_kinesthetics": "Cool brass mic base", "smell": "Polished oak", "taste": "Plain water"},
                    "triggered_memories": ["Beat 128 clinking dark Sumatran mugs beside Beat 16's card"],
                    "emotions": {"surface_emotion": "calm luminous grace", "hidden_underlying_emotion": "sudden prickle noticing Owen Gallagher's stony face by the side exit"},
                    "needs": ["Step into the corridor with Claire, Nora, Rachel, Hofstetter, and Konrad"],
                    "intentions": "Check in with Owen Gallagher before assuming Washington is finished.",
                    "internal_monologue": "We won Room Two-Fifty-Three completely cleanly. So why does Owen Gallagher look like someone just detonated a mine in his hallway?",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated economist satisfaction hearing Pritchard adopt her exact numbers.",
                    "whole_life_pressure": "Phone buzzing nonstop with Amherst and Montpelier congratulations.",
                    "sensory_perceptions": {"sight": "Vermeer closing his sleek leather folio with zero panic", "hearing": "Gavel rap echoing", "touch_and_kinesthetics": "Warm printed binders tucked under arm", "smell": "Paper and walnut", "taste": "Dry air"},
                    "triggered_memories": ["Beat 131 earning Dr. Lindholm without selling an NDA"],
                    "emotions": {"surface_emotion": "sharp bright triumph", "hidden_underlying_emotion": "nagging unease seeing how calm Vermeer looked packing his briefcase"},
                    "needs": ["Get out into the corridor and talk to Claire and Gallagher immediately"],
                    "intentions": "Follow Claire past the press rail.",
                    "internal_monologue": "Thomas Vermeer just lost Section Four-Oh-Eight on C-SPAN and did not even hurry packing his pen. Prof. Gert's eleven-forty-eight phone call is about to land.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp institutional vigilance refusing premature celebration.",
                    "whole_life_pressure": "Remembering Gert's 11:48 PM Senate Appropriations warning.",
                    "sensory_perceptions": {"sight": "Owen Gallagher gesturing curtly toward the marble corridor outside", "hearing": "Rachel exhaling beside her", "touch_and_kinesthetics": "Briefcase latch snapping shut", "smell": "Warm wool", "taste": "Plain water"},
                    "triggered_memories": ["Beat 96 watching Meridian withdraw two hours after winning the DPU floor"],
                    "emotions": {"surface_emotion": "composed alert gratitude", "hidden_underlying_emotion": "cold certainty that Gallagher's phone holds the Appropriations shoe"},
                    "needs": ["Intercept Owen Gallagher in the corridor immediately"],
                    "intentions": "Move straight out to Dirksen's marble corridor with Hofstetter, Rachel, Nora, and Miriam.",
                    "internal_monologue": "Wait. Look at Owen's face by that door. Gert's eleven-forty-eight Appropriations meeting just dropped.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Stung Hill pride colliding with Appropriations leadership rolling his committee.",
                    "whole_life_pressure": "Must print the newly filed Section 914 Winter Energy Omnibus text and intercept Claire before the 1:15 PM Senate press briefing.",
                    "sensory_perceptions": {"sight": "Senate Appropriations filing notice glowing on his phone", "hearing": "Reporters crowding the witness rail", "touch_and_kinesthetics": "Tight knuckles around phone edge", "smell": "Cold corridor draft", "taste": "Bitter morning coffee"},
                    "triggered_memories": ["Beat 154 warning Claire about an appropriations bypass"],
                    "emotions": {"surface_emotion": "stony frozen restraint", "hidden_underlying_emotion": "cold rage at leadership bypassing Room 253 with a $48M LIHEAP hostage"},
                    "needs": ["Pull the exact printed text of Omnibus Section 914 and lay it in front of Claire by 1:15 PM"],
                    "intentions": "Duck out the staff exit, print Section 914, and meet Claire and Hofstetter in the marble corridor.",
                    "internal_monologue": "They did not even wait until noon. Appropriations just tucked Section Nine-Fourteen into the Winter Energy Omnibus tying Massachusetts's forty-eight million in LIHEAP heating funds to federal stability compliance.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard alert as Brussels Trade Directorate reacts.",
                    "whole_life_pressure": "Diplomatic courier ping arriving from Geneva on her encrypted tablet in the observer row.",
                    "sensory_perceptions": {"sight": "Red EU Trade Directorate Ministerial Council agenda alert", "hearing": "Chamber emptying into marble corridor", "touch_and_kinesthetics": "Cool metallic tablet frame", "smell": "Walnut hall", "taste": "Mineral water"},
                    "triggered_memories": ["Beat 143 reading The Hague's Article 14 diplomatic cable"],
                    "emotions": {"surface_emotion": "austere icy poise", "hidden_underlying_emotion": "cold constitutional fury seeing Brussels move to strip her inquiry's procurement veto"},
                    "needs": ["Meet Claire and Gallagher in the corridor and lay both transatlantic counter-strikes side by side"],
                    "intentions": "Walk out behind Claire holding Brussels's February 12 Ministerial Council notice.",
                    "internal_monologue": "Washington's Appropriations committee moved, and The Hague just tabled a February twelfth Ministerial Council motion to strip my inquiry's binding veto. Both continents struck at once.",
                    "offscreen_activity": "Receives an urgent Geneva diplomatic dispatch reporting that The Hague and Brussels Trade Directorate just tabled a Feb 12 Ministerial Council motion to strip her 2027 Inquiry's binding procurement veto.",
                },
            ],
        },
        "screenplay_beat": {"script": s158},
        "player_handoff": {
            "active_dilemma": "Section 408 is tabled in Room 253 after Vermeer's sworn 11.4% admission, yet Owen Gallagher froze over a staff text and Dr. Hofstetter's diplomatic tablet just flashed red.",
            "prompt": "Step out into the Dirksen Senate marble corridor at 1:15 PM to confront the Season 3 Midpoint Reversal head-on.",
        },
    }))

    # =========================================================================
    # BEAT 159: Wed Feb 3, 2027 - 1:15 PM | Dirksen Senate Marble Corridor | "The Omnibus Rider"
    # THE SEASON 3 MIDPOINT REVERSAL ("Yes, BUT worse!"):
    # Scope Exception #1 of trg_senate_preemption_record_test FIRES LAWFULLY (suppressed!): Senate Appropriations
    # leadership (following Gert's 11:48 PM K Street catch) bypassed Room 253 completely, inserting Section 914
    # into the must-pass Federal Winter Energy Reliability Omnibus (6-day floor cloture Feb 10) holding $48 MILLION
    # in Massachusetts LIHEAP winter heating matching grants hostage against Claire & Rachel's Audit Board!
    # SIMULTANEOUSLY, Brussels Trade Directorate tables a Feb 12 Ministerial Council motion stripping Dr. Sabine
    # Hofstetter's 2027 Behavioral Governance Inquiry of binding procurement veto power!
    # =========================================================================
    p159 = (
        "Advancing two hours and fifty minutes to 1:15 PM inside the echoing pale marble corridor outside Dirksen "
        "Senate Hearing Room 253 as early afternoon sleet darkens the tall Capitol windows, I stand quietly two paces "
        "back beside Miriam honoring my October 2028 Bern compliance wall completely while Owen Gallagher strides down "
        "the marble tiles carrying a freshly printed excerpt of the Federal Winter Energy Reliability Omnibus Bill "
        "directly toward Claire Hargrove, Rachel Solis, Dr. Nora Lindholm, and Dr. Sabine Hofstetter. Absorbing every "
        "word of both Washington's stealth Appropriations bypass and Brussels's diplomatic counter-strike without "
        "flinching or offering cheap comfort, I witness Season Three's true midpoint price lock across both continents."
    )
    s159 = "\n".join([
        "INT. DIRKSEN SENATE MARBLE CORRIDOR - AFTERNOON",
        "",
        "Cold sleet streaks high arched windows across echoing white marble. Owen Gallagher slaps a stapled legislative excerpt cleanly onto the marble bench beside Claire Hargrove as Dr. Sabine Hofstetter holds up her glowing red-headered Geneva tablet. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_dirksen_marble_corridor",
            magnitude=50,
            changes={
                "lighting": "slate_february_sleet_glare_across_white_senate_marble",
                "atmosphere": "devastating_season_3_midpoint_reversal_across_washington_and_brussels",
                "access_security": "public_dirksen_senate_corridor_konrad_standing_outside_counsel_circle",
            },
            cause="Appropriations omnibus bypass and Brussels Ministerial Council threat strike simultaneously two hours after Room 253",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_omnibus_section_914",
            magnitude=100,
            changes={
                "ownership_possession": "npc_owen_gallagher_handed_printed_appropriations_excerpt_to_claire",
                "spatial_location": "dirksen_marble_corridor_bench",
                "functional_or_digital_state": "stealth_section_914_inserted_into_must_pass_winter_energy_omnibus_cloture_feb_10_conditioning_48m_ma_liheap_heating_grants_on_federal_stability_compliance",
            },
            cause="Senate Appropriations leadership bypasses Commerce Subcommittee inserting Section 914 with a $48M LIHEAP clawback",
        ),
        "",
        "OWEN GALLAGHER",
        "Prof. Gert's eleven-forty-eight PM lobbying alert was dead on target, Claire, and I am furious I did not see it before nine-thirty. Because Thomas Vermeer knew Schedule C-four would bury Section Four-Oh-Eight in open subcommittee, K Street did not bother fighting us in Room Two-Fifty-Three. At twelve-thirty sharp, Senate Appropriations leadership folded a rewritten Section Nine-Fourteen 'National Winter Grid Interoperability Standard' straight into the must-pass Federal Winter Energy Reliability Omnibus heading for a Senate floor cloture vote in six days, Wednesday, February tenth, with ZERO subcommittee hearings!",
        "My subcommittee evidentiary authority just hit Exception One cleanly: Appropriations pulled the jurisdiction straight out from under Chairman Pritchard's gavel. Now read paragraph four before you even breathe, Claire. Section Nine-Fourteen politely lets Massachusetts keep its Open Audit Board on paper, EXCEPT any state whose audit standard conflicts with a 'Federally Certified Stability Buffer' forfeits one hundred percent of its federal LIHEAP winter heating matching grants! Forty-eight million dollars in Dorchester and statewide heating assistance held hostage against your board! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_preemption_record_test",
            trigger_id="trg_senate_preemption_record_test",
            targets=["npc_owen_gallagher"],
            magnitude=100,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "suspended_by_scope_exception_1_must_pass_winter_energy_omnibus_bypass",
            },
            cause="Senate Appropriations folding Section 914 into the must-pass Winter Energy Omnibus lawfully triggers Scope Exception #1 of trg_senate_preemption_record_test",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=75,
            changes={
                "location": "dirksen_marble_corridor",
                "emotional": "braced_high_alert_urgency -> stark_blindsided_all_is_lost_chill",
                "knowledge_gained": "section_914_winter_energy_omnibus_holds_48m_ma_liheap_heating_grants_hostage_ahead_of_feb_10_cloture",
            },
            cause="Claire sees K Street turn Massachusetts's own $48M winter heating lifeline into a hostage against her Audit Board",
        ),
        "",
        "CLAIRE HARGROVE",
        "Forty-eight million dollars in low-income heating assistance! If I refuse to stand down, Massachusetts loses winter heating funds for two hundred thousand households; if I certify Vermeer's stability buffer, our Audit Board becomes a rubber stamp for eleven-point-four-percent deferred fees! No Massachusetts governor on earth can gamble forty-eight million dollars in February!",
        "",
        "DR. SABINE HOFSTETTER",
        "And add the European half of this synchronized strike before you despair alone, Ms. Hargrove. Ten minutes after C-SPAN broadcast Antwerp's court ledger, The Hague and Brussels Trade Directorate tabled an emergency motion for the February twelfth Brussels Ministerial Council, eight days from today, to strip my 2027 Behavioral Governance Inquiry of binding procurement veto power unless Geneva ratifies a formal transatlantic open-benchmark charter beforehand. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_brussels_veto_motion",
            magnitude=75,
            changes={
                "ownership_possession": "npc_sabine_hofstetter_displayed_on_diplomatic_tablet",
                "spatial_location": "dirksen_marble_corridor",
                "functional_or_digital_state": "feb_12_brussels_ministerial_council_motion_stripping_hofstetter_2027_inquiry_of_binding_procurement_veto",
            },
            cause="The Hague and Brussels Trade Directorate retaliate against Antwerp's Senate exposure with a Feb 12 veto-stripping motion",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=50,
            changes={
                "location": "dirksen_marble_corridor",
                "emotional": "austere_surgical_triumph -> flint_transatlantic_siege_resolve",
            },
            cause="Hofstetter faces an 8-day Brussels Ministerial Council clock threatening her entire 2027 inquiry mandate",
        ),
        "",
        "RACHEL SOLIS",
        "Wait a second: we beat them in Amherst and lost nine hundred thousand dollars for twelve students. We beat them under federal oath in Room Two-Fifty-Three, and two hours later they hold forty-eight million dollars of Dorchester's heat hostage in an omnibus bill AND try to gut Geneva in eight days?!",
        "",
        "OWEN GALLAGHER",
        "Welcome to real institutional power, Dr. Solis; when you beat clean technocrats in open daylight, they do not cry, they change the legislative room. Meet me at Union Station tomorrow morning at eight-ten before your train north. There is exactly ONE procedural seam left to strip Section Nine-Fourteen on the Senate floor before Wednesday cloture, and it is going to take six New England governors plus every ounce of proof you have.",
    ])
    beats.append((p159, {
        "turn_metadata": {
            "beat_id": 159,
            "scene_title": "The Omnibus Rider",
            "location_id": "loc_dirksen_marble_corridor",
            "in_world_timestamp": "2027-02-03T13:15:00Z",
            "in_world_day_label": "Wednesday, Feb 3, 2027 - 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 50 minutes",
            "calendar_check": "Advances monotonically +2h 50m on Wed Feb 3, 2027 from 10:25Z to 13:15Z.",
            "why_cut_here": "Delivers the devastating Season 3 Midpoint Reversal (Appropriations Section 914 holding $48M LIHEAP hostage + Brussels Feb 12 veto-strip motion) and cuts on Gallagher naming one razor-thin floor seam for tomorrow morning.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "K Street and Appropriations bypassed Room 253 to coerce Massachusetts via $48M LIHEAP; Gallagher wants Claire and Hofstetter alive for one final floor strike.",
                    "what_if_they_fail": "Massachusetts loses $48M in winter heat OR surrenders its Open Audit Board, while Brussels strips Hofstetter's inquiry of binding power on Feb 12.",
                    "why_now": "Section 914 hits Senate floor cloture in 6 days (Feb 10) and Brussels Ministerial Council meets in 8 days (Feb 12).",
                },
                "value_charge_flip": "senate_subcommittee_victory: + -> crushed_by_omnibus_and_brussels_counterstrike",
                "active_opposition_and_clock": "Wed Feb 10 Senate Omnibus Cloture (6 days); Fri Feb 12 Brussels Ministerial Council (8 days); $48M Massachusetts LIHEAP freeze.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning fair open testimony caused entrenched transatlantic interests to jump venues into a must-pass $48M LIHEAP hostage bill and a Brussels Ministerial vote; SHOULD: Transparent public governance must outlast venue-shopping without sacrificing vulnerable winter households.",
            "pressure_and_dilemma": "Claire faces an excruciating crucible: holding firm risks $48M of Massachusetts winter heating money; yielding destroys her Audit Board and legalizes 11.4% Day-45 fees.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "blocked_by_exception",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Scope Exception #1 (must-pass Winter Energy Omnibus Appropriations bypass) fires lawfully, suppressing Gallagher's subcommittee rule.",
                },
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire's public-audit vigilance now collides directly with $48M in Massachusetts winter heating funds.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter's inquiry mandate itself faces a Feb 12 Brussels Ministerial Council veto-stripping motion.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Appropriations folded Section 914 into the must-pass Winter Energy Omnibus (cloture Feb 10)", "$48M in Massachusetts LIHEAP grants are held hostage against her Audit Board", "Brussels moved to strip Hofstetter's veto on Feb 12"],
                    "falsely_believes": ["Massachusetts's Governor will order her to resign or soften the Audit Board before Friday"],
                    "hides": ["Hollow dread realizing Dorchester's own heating subsidies are now the weapon aimed at her"],
                    "must_not_know": ["What exact bipartisan Floor Amendment Strike Gallagher will lay out tomorrow morning"],
                    "nested_tom": ["Claire believes Owen Gallagher is genuinely angry enough to help them fight Appropriations leadership"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["The Hague and Brussels Trade Directorate tabled a Feb 12 Ministerial Council motion to strip her inquiry's procurement veto", "Washington's Section 914 hit simultaneously"],
                    "falsely_believes": ["European ministries moved independently of K Street's omnibus timing"],
                    "hides": ["Cold steel resolve refusing to fold before February twelfth"],
                    "must_not_know": ["Whether six New England governors can form a joint open-benchmark bloc in time for Feb 12"],
                    "nested_tom": ["Hofstetter believes linking Washington's Feb 10 floor fight with Brussels's Feb 12 treaty standard is their sole survival path"],
                },
            },
            "cause_and_effect": "Because Vermeer's sworn 11.4% admission killed Section 408 in Room 253, Senate Appropriations executes K Street's pre-loaded Section 914 Omnibus bypass holding $48M in LIHEAP funds hostage while Brussels moves to strip Hofstetter's veto on Feb 12.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Shrugs cynically and abandons Claire because Washington is corrupt.",
                    "original_chosen_reaction": "Stands furious at Appropriations rolling his committee, honors the exact procedural reality of Exception #1 cleanly, and schedules an 8:10 AM Union Station briefing on the one floor-amendment seam left.",
                    "new_light_reframe": "Turns Gallagher from a skeptical gatekeeper into a formidable, realistic institutional ally under fire.",
                    "voice_fingerprint_check": "Crisp, unsentimental Capitol Hill veteran.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Cold crystalline recognition of true institutional gravity: losing a fair room and moving the lock to appropriations.",
                    "whole_life_pressure": "Watching Claire absorb a $48M blow while staying completely outside legal strategy under Bern's 2028 line.",
                    "sensory_perceptions": {"sight": "Section 914 printed black-and-white on the white marble bench", "hearing": "Rachel's disbelief echoing down the corridor", "touch_and_kinesthetics": "Chilled corridor air across hands", "smell": "Cold stone and sleet", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 96 Season 2's Midpoint Reversal outside Boston DPU"],
                    "emotions": {"surface_emotion": "grave unblinking steadiness", "hidden_underlying_emotion": "fierce admiration for how cleanly this team refuses to break"},
                    "needs": ["Keep his Oct 2028 Bern rail unbroken and hear Gallagher's 8:10 AM floor seam tomorrow"],
                    "intentions": "Walk Miriam, Claire, Nora, and Rachel back out of Dirksen cleanly.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant crushed against a $48M winter heating hostage.",
                    "whole_life_pressure": "Commissioner Diane Calloway and the Massachusetts Governor's Chief of Staff already blowing up her state phone.",
                    "sensory_perceptions": {"sight": "Paragraph four naming federal LIHEAP matching grants", "hearing": "Sleet tapping high Dirksen glass", "touch_and_kinesthetics": "Stiff cold fingers around the stapled bill", "smell": "Wet marble", "taste": "Metallic tension"},
                    "triggered_memories": ["Beat 94 refusing Grant Halvorsen's five-o'clock clawback ultimatum"],
                    "emotions": {"surface_emotion": "raw stunned anger", "hidden_underlying_emotion": "bone-deep terror of freezing two hundred thousand Massachusetts households"},
                    "needs": ["Speak with Commissioner Calloway tonight and hear Gallagher's floor strategy at 8:10 AM"],
                    "intentions": "Call Boston immediately and brace for the Governor's freeze.",
                    "internal_monologue": "Forty-eight million dollars in LIHEAP funds. They did not dare attack my board directly anymore, so they aimed straight at the families we kept warm.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Section 408 Empirical Threshold lawfully suppressed by Scope Exception #1, stoking pure Hill determination.",
                    "whole_life_pressure": "Has to brief Chairman Pritchard immediately and count bipartisan floor-amendment co-sponsors overnight.",
                    "sensory_perceptions": {"sight": "Claire's pale fierce composure", "hearing": "Hofstetter laying out Brussels's Feb 12 deadline", "touch_and_kinesthetics": "Heavy briefcase handle", "smell": "Marble corridor", "taste": "Bitter coffee"},
                    "triggered_memories": ["Watching Appropriations bury a clean oversight amendment in 2024"],
                    "emotions": {"surface_emotion": "flint Washington fury", "hidden_underlying_emotion": "genuine respect for Claire, Miriam, and Hofstetter refusing to flinch"},
                    "needs": ["Map out a 60-vote Floor Amendment Strike or Federal-State LIHEAP Parity carve-out before 8:10 AM"],
                    "intentions": "Work through the night counting Senate floor votes and meet them at Union Station at 8:10 AM.",
                    "internal_monologue": "Appropriations thinks sixty senators want to vote YES on taking forty-eight million in winter heat away from New England over an eleven-point-four-percent Belgian fee. Wait until morning.",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard under direct ministerial attack.",
                    "whole_life_pressure": "Flying back to Geneva Thursday night with eight days before the Feb 12 Ministerial Council.",
                    "sensory_perceptions": {"sight": "Red Brussels Ministerial docket notice glowing on tablet", "hearing": "Gallagher promising one procedural seam at 8:10 AM", "touch_and_kinesthetics": "Crisp wool blazer cuffs", "smell": "Cold stone", "taste": "Plain water"},
                    "triggered_memories": ["Beat 126 declaring Brussels cannot audit vendor slide decks"],
                    "emotions": {"surface_emotion": "icy aristocratic defiance", "hidden_underlying_emotion": "sharp strategic clarity seeing Washington and Brussels must be won together"},
                    "needs": ["Coordinate a unified transatlantic open-benchmark certification before Feb 10 and Feb 12"],
                    "intentions": "Join Gallagher at Union Station at 8:10 AM before her evening flight to Geneva.",
                    "internal_monologue": "Eight days to Brussels, six days to Senate cloture. If New England's governors back our open standard publicly, The Hague loses its Ministerial majority overnight.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Shock colliding with stubborn working-class refusal to yield Dorchester.",
                    "whole_life_pressure": "Knowing her own neighborhood depends on LIHEAP winter assistance.",
                    "sensory_perceptions": {"sight": "Claire clutching the stapled Section 914 text", "hearing": "Echoing shoes of Capitol lobbyists walking past", "touch_and_kinesthetics": "Cold marble bench edge", "smell": "Damp winter wool", "taste": "Dry throat"},
                    "triggered_memories": ["Beat 88 watching Claire put Dorchester families first before Thanksgiving"],
                    "emotions": {"surface_emotion": "stung outraged disbelief", "hidden_underlying_emotion": "unshakeable solidarity beside Claire"},
                    "needs": ["Show up at Union Station at 8:10 AM ready to certify Dorchester's parity math for all six governors"],
                    "intentions": "Stay beside Claire through tonight's Boston call.",
                    "internal_monologue": "They are trying to ransom Dorchester's own heating money. Not on our watch.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; stark grounded clarity meeting real institutional power.",
                    "whole_life_pressure": "Absorbing the whiplash from Senate victory to $48M omnibus siege inside three hours.",
                    "sensory_perceptions": {"sight": "Konrad's calm eyes meeting hers two paces away", "hearing": "Gallagher naming Union Station 8:10 AM", "touch_and_kinesthetics": "Warm strap of her witness satchel", "smell": "Cold marble", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 143 Copley anteroom when Article 14 and Section 408 first landed together"],
                    "emotions": {"surface_emotion": "steady unshaken grit", "hidden_underlying_emotion": "fierce resolve stepping into the second half of Season 3"},
                    "needs": ["Hold the circle steady tonight and meet Gallagher at 8:10 AM sharp"],
                    "intentions": "Walk out into the Capitol sleet beside Konrad, Claire, Nora, and Rachel.",
                    "internal_monologue": "Three hours ago we won a fair fight on television. Now we see what real power does when it loses in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_calloway",
                    "entity_type": "human",
                    "unconscious_effects": "Fiscally prudent Massachusetts DPU Chair hit immediately by Beacon Hill Governor's office panic.",
                    "whole_life_pressure": "Governor's chief of staff calling her directly over the $48M LIHEAP Section 914 threat.",
                    "sensory_perceptions": {"sight": "Wire alert showing Section 914 Omnibus LIHEAP clawback", "hearing": "Governor's office demanding an immediate pause on audit-board expansions", "touch_and_kinesthetics": "Tight clasp on State House folder", "smell": "Office coffee", "taste": "Black roast"},
                    "triggered_memories": ["Beat 121 commissioning Claire and Rachel's Open Audit Board"],
                    "emotions": {"surface_emotion": "grave administrative alarm", "hidden_underlying_emotion": "reluctant duty freezing three state expansions until LIHEAP is secured"},
                    "needs": ["Call Claire Hargrove early Thursday morning before her northbound train"],
                    "intentions": "Inform Claire honestly that the Governor's office paused three New England board expansions pending Feb 10 cloture.",
                    "internal_monologue": "Forty-eight million dollars in federal LIHEAP money just froze every expansion order on Beacon Hill. Claire needs to hear this straight from me at sunrise.",
                    "offscreen_activity": "Receives the Massachusetts Governor's emergency pause directive freezing three pending Open Audit Board expansions until Section 914's $48M LIHEAP threat is resolved.",
                },
            ],
        },
        "screenplay_beat": {"script": s159},
        "player_handoff": {
            "active_dilemma": "Season 3 Midpoint Reversal: Senate Appropriations bypassed Room 253 inserting Section 914 (holding $48M Massachusetts LIHEAP funds hostage before Feb 10 cloture) while Brussels moved to strip Hofstetter's inquiry veto on Feb 12.",
            "prompt": "Advance to Thursday, Feb 4 at 8:10 AM inside Washington Union Station to lock the Season 3 Act II cliffhanger heading into Chunk 13 (Beats 161-176).",
        },
    }))

    # =========================================================================
    # BEAT 160: Thu Feb 4, 2027 - 8:10 AM | Washington Union Station Concourse | "The Forty-Eight-Million-Dollar Hostage"
    # SEASON 3 MIDPOINT CLIFFHANGER (Chunk 12 Finale locking high irreversible stakes for Chunk 13, Beats 161-176!):
    # - Commissioner Diane Calloway calls Claire: MA Governor froze 3 New England audit-board expansions over $48M LIHEAP!
    # - Provost Carolyne Ostrowski dials in: 6 universities stood tall 5-1, yet 12 fellows still face a $900k Feb cliff!
    # - Owen Gallagher lays out the ONE narrow seam before Wed Feb 10 Cloture (6 days) & Fri Feb 12 Brussels Council (8 days):
    #   a bipartisan Senate Floor Amendment Strike backed by six New England governors certifying Federal-State LIHEAP Parity!
    # - Konrad honors his intact Oct 2028 Bern censure (20 months left) with his self-paid coach stub beside Beat 16's card;
    #   100%-trigger-free Miriam closes Chunk 12 on razor prestige-TV stakes!
    # =========================================================================
    p160 = (
        "Advancing eighteen hours and fifty-five minutes to frost-bright Thursday morning at 8:10 AM, February fourth "
        "beneath the vaulted limestone arches of Washington Union Station beside Gate Twelve for the northbound Acela, "
        "I set my self-paid coach stub cleanly beside Beat Sixteen's creased white index card, my intact October 2028 "
        "Bern censure order, and our stapled four-page copy of Omnibus Section Nine-Fourteen while Claire Hargrove, "
        "Rachel Solis, Dr. Nora Lindholm, Miriam, Dr. Sabine Hofstetter, and Owen Gallagher gather over hot paper "
        "coffees. Listening steadily without crossing one millimeter of my Swiss compliance rail as Commissioner Diane "
        "Calloway and Provost Carolyne Ostrowski report the real overnight fallout from Boston and Amherst, I watch "
        "Owen Gallagher lay down our single razor-thin path across the next six days."
    )
    s160 = "\n".join([
        "INT. WASHINGTON UNION STATION CONCOURSE - MORNING",
        "",
        "Pale February sun cuts across high gold-leaf arches and polished marble. Steam lifts from paper coffee cups beside Beat Sixteen's creased white card, Konrad's self-paid coach stub, and stapled Section 914 as Claire Hargrove holds Commissioner Calloway's line beside Provost Ostrowski's Amherst bridge. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_union_station_dc",
            magnitude=50,
            changes={
                "lighting": "bright_thursday_morning_sunbeams_across_vaulted_union_station_limestone",
                "atmosphere": "taut_irreversible_season_3_midpoint_cliffhanger_heading_into_six_day_floor_sprint",
                "access_security": "open_public_washington_union_station_gate_twelve",
            },
            cause="All three irreversible Season 3 Midpoint clocks converge under Union Station arches ahead of northbound boarding",
        ),
        "",
        "COMMISSIONER DIANE CALLOWAY (OVER SPEAKER)",
        "Good morning, Washington, and I will not sugarcoat Beacon Hill's overnight order, Claire. Following Appropriations' Section Nine-Fourteen filing yesterday afternoon, the Governor's office just froze all three pending New England Open Audit Board expansions until Massachusetts knows whether forty-eight million dollars in federal LIHEAP winter heating grants are safe. Dorchester's current seventy-nine-point-five percent tariff stays running cleanly, yet nobody on State Street is signing a single new charter until February tenth's Senate floor vote clears. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_diane_calloway",
            magnitude=25,
            changes={
                "emotional": "decisive_demanding_impartiality -> sober_governor_freeze_pressure",
                "knowledge_gained": "ma_governor_froze_three_audit_board_expansions_pending_48m_liheap_cloture",
            },
            cause="Massachusetts Governor freezes audit-board expansion directly because of Section 914's $48M LIHEAP hostage",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "And from Amherst, Claire and Dr. Lindholm: President Halstead and I stand one hundred percent behind Sunday's five-to-one vote, yet twelve junior doctoral fellows across three public-policy departments still face a nine-hundred-thousand-dollar February bridge gap while Washington holds states hostage. Tell Senator Pritchard's counsel we will put six university presidents' signatures behind open public benchmarks if Congress strips Section Nine-Fourteen.",
        "",
        "OWEN GALLAGHER",
        "Then hear the ONE procedural seam left before Wednesday, February tenth Senate floor cloture, everyone, six days flat. Because Appropriations buried Section Nine-Fourteen inside a must-pass winter energy omnibus, my subcommittee cannot touch it. What CAN kill Section Nine-Fourteen on the Senate floor is a bipartisan Floor Amendment Strike backed by sixty votes, OR an ironclad Federal-State LIHEAP Parity Certification signed jointly by all six New England governors proving zero-friction open tariffs keep families warm without a single hidden Day-Forty-Five fee. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=25,
            changes={
                "location": "union_station_dc",
                "emotional": "cold_stung_hill_fury -> razor_floor_fight_command",
                "knowledge_gained": "six_day_bipartisan_floor_amendment_strike_and_six_governor_liheap_parity_path",
            },
            cause="Gallagher charts the sole lawful procedural path to defeat Section 914 before Feb 10 Senate floor cloture",
        ),
        "",
        "DR. SABINE HOFSTETTER",
        "And tie that six-governor parity certification directly to my February twelfth Brussels Ministerial Council, eight days from today! If six American state governors certify Dorchester's open zero-friction benchmark alongside Antwerp's statutory court proof before Wednesday cloture, The Hague's trade bloc loses the votes to strip my 2027 inquiry veto on Friday. I fly back to Geneva tonight; win Boston and six statehouses before Tuesday noon. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=25,
            changes={
                "location": "union_station_dc",
                "emotional": "flint_transatlantic_siege_resolve -> icy_transatlantic_alliance_focus",
            },
            cause="Hofstetter fuses Washington's Feb 10 floor clock and Brussels's Feb 12 Ministerial vote into one transatlantic sprint",
        ),
        "",
        "CLAIRE HARGROVE",
        "Six days until Senate cloture, forty-eight million dollars in winter heat on the line, three frozen state expansions, and twelve unfunded Amherst fellows. Grab your binders, Rachel and Nora; we ride north to build a six-governor coalition before Sunday night.",
        "",
        "Gate Twelve chimes green. Miriam rests her warm fingers lightly beside Beat Sixteen's creased white card and Konrad's intact October 2028 Bern slip, meeting his gaze squarely in bright station sunlight. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "union_station_dc",
                "emotional": "grounded_unhurried_devotion -> braced_midpoint_resolve",
                "knowledge_gained": "feb_10_senate_cloture_48m_liheap_hostage_feb_12_brussels_council_and_six_governor_parity_path",
            },
            cause="Konrad steps into Season 3 Act III honoring every permanent Season 1-2 cost as all three midpoint clocks run live",
        ),
        "",
        "MIRIAM",
        "We won Amherst five to one, we won Dirksen Room Two-Fifty-Three under federal oath, and real power answered with a forty-eight-million-dollar winter hostage and an eight-day clock across two continents. Twenty months still honest on Bern, zero shortcuts packed in our bags, and six days to save the board. Board the train, Konrad. The real half of Season Three starts right now.",
    ])
    beats.append((p160, {
        "turn_metadata": {
            "beat_id": 160,
            "scene_title": "The Forty-Eight-Million-Dollar Hostage",
            "location_id": "loc_union_station_dc",
            "in_world_timestamp": "2027-02-04T08:10:00Z",
            "in_world_day_label": "Thursday, Feb 4, 2027 - 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 55 minutes",
            "calendar_check": "Advances monotonically +18h 55m from Wed Feb 3 13:15Z to Thu Feb 4 08:10Z.",
            "why_cut_here": "Locks the Season 3 Midpoint Cliffhanger at Gate Twelve with three high-stakes irreversible clocks (Feb 10 Senate Cloture / $48M LIHEAP, Feb 12 Brussels Ministerial Council, and 12 unfunded Amherst fellows) launching Chunk 13.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Nora, Rachel, Miriam, Gallagher, and Hofstetter must unite six New England governors behind an open LIHEAP Parity Certification before Wed Feb 10 cloture and Fri Feb 12 Brussels.",
                    "what_if_they_fail": "Massachusetts forfeits $48M in winter heat or loses its Audit Board, Hofstetter's 2027 EU inquiry loses binding veto power, and twelve Amherst fellows stay unfunded.",
                    "why_now": "Gate Twelve boards north with exactly 6 days to Senate cloture and 8 days to Brussels Ministerial Council.",
                },
                "value_charge_flip": "season_3_midpoint: devastated_yesterday -> grim_unified_six_day_counteroffensive",
                "active_opposition_and_clock": "6 days to Wed Feb 10 Senate Omnibus Cloture; 8 days to Fri Feb 12 Brussels Ministerial Council; Massachusetts Governor's expansion freeze.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning fair hearings triggered an Appropriations $48M LIHEAP hostage, a Massachusetts expansion freeze, twelve unfunded Amherst seats, and a Brussels Ministerial vote; SHOULD: A six-governor transatlantic open-benchmark coalition must break the hostage cleanly without shortcuts.",
            "pressure_and_dilemma": "Convincing six cautious New England governors to stand up to a $48M federal omnibus threat in six days while honoring Konrad's October 2028 Bern rail and Miriam's zero-trigger autonomy.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire heads north to rally six New England statehouses against Section 914's $48M LIHEAP hostage.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter flies back to Geneva linking New England's six-governor parity certification to her Feb 12 Brussels Ministerial Council survival.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "suppressed_by_context",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Remains suppressed in subcommittee by Scope Exception #1 (Omnibus Bypass), poised to re-ignite via a bipartisan Senate Floor Amendment Strike on Feb 10.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "MA Governor froze three Audit Board expansions over $48M LIHEAP", "6 days remain to Wed Feb 10 Senate Cloture and 8 days to Fri Feb 12 Brussels Ministerial Council", "12 Amherst doctoral fellows remain unfunded after Sunday's 5-1 vote"],
                    "falsely_believes": ["All six New England governors will align quickly once they read Vermeer's sworn 11.4% admission"],
                    "hides": ["Fierce steady grit stepping into Season 3 Act III wholly unarmored beside Konrad"],
                    "must_not_know": ["Which two New England governors K Street and Adaptive Civic Systems are already lobbying quietly ahead of Saturday's governors' summit in Chunk 13"],
                    "nested_tom": ["Miriam believes Gallagher and Hofstetter just welded Washington and Brussels into one winnable six-day fight"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Commissioner Calloway confirmed the Governor's freeze on three board expansions", "Only a 60-vote Floor Amendment Strike or 6-governor LIHEAP Parity Certification defeats Section 914 before Feb 10"],
                    "falsely_believes": ["Winning Massachusetts's Governor back first guarantees Connecticut and New Hampshire follow cleanly"],
                    "hides": ["Sober determination refusing to let two hundred thousand families become K Street's lever"],
                    "must_not_know": ["What fresh counter-proposal Thomas Vermeer is offering Connecticut's utility commission in Chunk 13"],
                    "nested_tom": ["Claire believes Ostrowski and Halstead's six university presidents give her real bipartisan cover in statehouses"],
                },
            },
            "cause_and_effect": "Because Section 914 triggered Massachusetts's expansion freeze over $48M LIHEAP while Brussels scheduled Hofstetter's Feb 12 veto vote and Amherst still faces a $900k fellowship cliff, Gallagher and Hofstetter lock the team onto a six-day six-governor parity counteroffensive launching Season 3 Act III.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Promises a secret whistleblower tape will magically cancel the Senate omnibus.",
                    "original_chosen_reaction": "Maps out real U.S. Senate floor mechanics: either a 60-vote bipartisan Floor Amendment Strike or a six-governor Federal-State LIHEAP Parity Certification.",
                    "new_light_reframe": "Keeps Season 3 Act III grounded in authentic federal-state institutional drama.",
                    "voice_fingerprint_check": "Sharp, realistic Senate counsel precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Unshakeable compliance poise honoring his October 2028 Bern rail while facing Season 3's heaviest institutional siege.",
                    "whole_life_pressure": "Boarding northbound coach on his own dime back toward Boston and Vermont.",
                    "sensory_perceptions": {"sight": "Sunbeams catching Beat 16's card, his coach stub, and Section 914 on marble", "hearing": "Gate Twelve chime echoing under limestone arches", "touch_and_kinesthetics": "Warm paper coffee cup", "smell": "Roast coffee and cold morning air", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 1's rainy table, Beat 16's card, Beat 120's Bern noon bell, and Beat 144's Montpelier sunrise"],
                    "emotions": {"surface_emotion": "braced austere clarity", "hidden_underlying_emotion": "deep quiet pride standing beside Miriam at the midpoint of the fight"},
                    "needs": ["Keep his Oct 2028 compliance rail unbroken across the six-day statehouse and floor sprint"],
                    "intentions": "Board northbound beside Miriam ready for Season 3 Act III.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; fearless grounded parity.",
                    "whole_life_pressure": "Heading straight back into a six-day New England governors sprint after testifying before Congress.",
                    "sensory_perceptions": {"sight": "Gate Twelve boarding sign flashing green", "hearing": "Ostrowski and Calloway signing off cleanly", "touch_and_kinesthetics": "Warm fingers resting briefly beside Beat 16's card", "smell": "Black coffee", "taste": "Clean roast"},
                    "triggered_memories": ["Beat 158 reclaiming Beat 1's 90/10 thesis on the U.S. Senate record"],
                    "emotions": {"surface_emotion": "luminous razor readiness", "hidden_underlying_emotion": "quiet certainty beside Konrad"},
                    "needs": ["Help Claire, Nora, and Rachel turn Stowe and Dorchester's proof into a six-governor parity standard"],
                    "intentions": "Board north and hit Boston running.",
                    "internal_monologue": "Six days to Senate cloture, eight days to Brussels, forty-eight million dollars on the line, and not one shortcut taken. Let us go.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant steeled by the Governor's freeze.",
                    "whole_life_pressure": "Calling six New England gubernatorial chiefs of staff from the Acela quiet car.",
                    "sensory_perceptions": {"sight": "Stapled Section 914 folded crisp inside her leather folio", "hearing": "Calloway's sober Boston voice fading", "touch_and_kinesthetics": "Firm grip on briefcase strap", "smell": "Coffee and marble dust", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 143 telling Gallagher why she left Back Bay"],
                    "emotions": {"surface_emotion": "flint executive grit", "hidden_underlying_emotion": "fierce refusal to surrender Massachusetts's Audit Board or Dorchester's LIHEAP"},
                    "needs": ["Break the Governor's freeze by assembling a six-governor parity bloc before Sunday night"],
                    "intentions": "Board north with Rachel and Nora and work the statehouse phones all six hours.",
                    "internal_monologue": "Calloway kept Dorchester's existing tariff running cleanly. Give me six governors by Sunday night and Appropriations blinks on Wednesday.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Razor economist determination backing both Amherst's twelve students and Dorchester's $48M.",
                    "whole_life_pressure": "Drafting a two-page governor-ready parity brief on the six-hour train ride.",
                    "sensory_perceptions": {"sight": "Ostrowski's Amherst note lighting her phone", "hearing": "Hofstetter locking Feb 12 Brussels", "touch_and_kinesthetics": "Warm coffee lid", "smell": "Roast coffee", "taste": "Strong black coffee"},
                    "triggered_memories": ["Beat 151 watching five presidents vote aye knowing twelve fellowships went unfunded"],
                    "emotions": {"surface_emotion": "sharp combative focus", "hidden_underlying_emotion": "deep loyalty to those twelve unfunded students in New England"},
                    "needs": ["Build an indisputable LIHEAP Parity math sheet any governor can sign in five minutes"],
                    "intentions": "Draft the parity certification with Rachel on the northbound Acela.",
                    "internal_monologue": "Six days to flip sixty senators and save twelve fellowships plus forty-eight million in winter heat. Good thing we already did the math.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet surgical resolve anchoring every SHA-256 verification row.",
                    "whole_life_pressure": "Promised her mother dinner tonight before diving back into State Street Friday morning.",
                    "sensory_perceptions": {"sight": "Dorchester's live 79.5% telemetry ticking steady on her phone", "hearing": "Gate Twelve calling passengers", "touch_and_kinesthetics": "Heavy canvas laptop strap", "smell": "Coffee and winter air", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 121 watching Dorchester's zero-friction charter go live"],
                    "emotions": {"surface_emotion": "steady unyielding poise", "hidden_underlying_emotion": "fierce pride protecting Boston's winter heat"},
                    "needs": ["Certify zero-deferred-fee parity protocols across all six New England utility grids"],
                    "intentions": "Pair with Nora on the train to package the six-state parity schema.",
                    "internal_monologue": "Dorchester is still holding seventy-nine-point-five percent cleanly this morning. Let six governors put their seals on real numbers.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Suppressed subcommittee rule transforming into fierce Senate floor strategy.",
                    "whole_life_pressure": "Walking straight back to Capitol Hill at 8:30 AM to pitch Chairman Pritchard on co-sponsoring the Floor Amendment Strike.",
                    "sensory_perceptions": {"sight": "Northbound train boarding through bright glass doors", "hearing": "Hofstetter confirming Tuesday noon deadline", "touch_and_kinesthetics": "Crisp collar against cold concourse breeze", "smell": "Espresso and limestone", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 158 hearing Miriam reclaim the remaining ten percent under oath"],
                    "emotions": {"surface_emotion": "brisk tactical focus", "hidden_underlying_emotion": "quiet satisfaction fighting on the side of actual arithmetic"},
                    "needs": ["Get Chairman Pritchard and four Midwest senators behind the Floor Amendment Strike by Monday"],
                    "intentions": "Head straight back to Dirksen and start counting sixty Senate floor votes.",
                    "internal_monologue": "Give me six New England governors by Tuesday noon, Claire, and I will give Appropriations Leadership a floor fight they never budgeted for.",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard locked onto the Feb 12 Brussels Ministerial Council.",
                    "whole_life_pressure": "Evening transatlantic flight back to Geneva with eight days left to save binding EU procurement oversight.",
                    "sensory_perceptions": {"sight": "Vaulted Washington station ceiling glowing in morning frost", "hearing": "Miriam's clear farewell", "touch_and_kinesthetics": "Leather diplomatic portfolio tucked under arm", "smell": "Coffee and winter stone", "taste": "Plain water"},
                    "triggered_memories": ["Beat 144 finding Rotterdam and Antwerp's open court carve-out"],
                    "emotions": {"surface_emotion": "austere granite composure", "hidden_underlying_emotion": "rare genuine respect for this unbought American circle"},
                    "needs": ["Carry New England's six-governor parity certification straight onto the Brussels Ministerial table Feb 12"],
                    "intentions": "Return to Geneva tonight and prepare European parliamentary allies for Tuesday's joint transatlantic release.",
                    "internal_monologue": "Six days for Washington, eight days for Brussels. If both continents certify open zero-friction parity together, The Hague's veto motion collapses.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental technocratic calculation pivoting from Dirksen 253 to the Feb 10 omnibus and Feb 12 Brussels Council.",
                    "whole_life_pressure": "Meeting two New England utility commissioners and K Street floor whips in Georgetown at 9:00 AM.",
                    "sensory_perceptions": {"sight": "Printed Section 914 omnibus count sheet beside espresso", "hearing": "Brussels Trade Directorate confirming the Feb 12 veto-strip docket is locked", "touch_and_kinesthetics": "Porcelain saucer", "smell": "Dark espresso", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 158 admitting Schedule C-four cleanly without perjury"],
                    "emotions": {"surface_emotion": "serene strategic realism", "hidden_underlying_emotion": "vigilance knowing Owen Gallagher is already working a bipartisan floor strike"},
                    "needs": ["Keep at least two New England governors off Claire's parity letter before Tuesday noon"],
                    "intentions": "Pitch a voluntary 'transparent 48-hour pause' compromise to Connecticut and New Hampshire utility heads to fracture Claire's six-governor bloc.",
                    "internal_monologue": "Gallagher will chase six New England governors to break Section Nine-Fourteen. Split just two statehouses with a compromise stability tier, and both Washington and Brussels hold.",
                    "offscreen_activity": "Prepares a targeted statehouse compromise offer aimed at splitting two New England governors away from Claire Hargrove's six-state parity coalition ahead of Chunk 13.",
                },
            ],
        },
        "screenplay_beat": {"script": s160},
        "player_handoff": {
            "active_dilemma": "Season 3 Midpoint Cliffhanger: Section 914 holds $48M in Massachusetts LIHEAP winter heating funds hostage ahead of Wed Feb 10 Senate Cloture (6 days), MA's Governor froze three Audit Board expansions, twelve Amherst doctoral fellows remain unfunded, and Brussels votes Fri Feb 12 (8 days) on stripping Dr. Sabine Hofstetter's binding inquiry veto.",
            "prompt": "Enter Season 3 Act III (Chunk 13, Beats 161-176): how do Claire, Nora, Rachel, Miriam, Ostrowski, Gallagher, and Hofstetter build a six-governor Federal-State LIHEAP Parity Certification before Tuesday noon while Thomas Vermeer moves to split two New England statehouses and Konrad keeps his October 2028 Bern rail 100% spotless?",
        },
    }))

    return beats


def append_curated_season3_act2_qa(out_jsonl: Path) -> int:
    """Append high-signal Season 3 Act II (Beats 1-160 cross-season multi-hop, trigger & midpoint reversal) QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season3_act2_permanent_cost_ledger",
            "target_entity": "multi_character_permanence_beats_1_to_160",
            "evidence_beats": [55, 120, 121, 147, 151, 152, 154, 157, 160],
            "question": "Verify how Chunk 12 (Beats 145-160) upholds ALL permanent Season 1-2 costs AND adds real irreversible Season 3 Act II costs without any cheap reset.",
            "ground_truth": {
                "konrad_censure_and_ban": "Konrad's October 2028 Bern censure (20 months remaining at Feb 4, 2027) and permanent Alder Ridge campus ban stay 100% intact: he stays off campus at Pleasant Street Coffeehouse, Amherst Inn veranda, and Amherst Town Hall gallery (Beats 147, 148, 151), pays his own Amtrak coach ticket off state funds (Beats 152, 160), stands 6 feet back at Dirksen courtyard (Beat 154), and sits silent behind the public Senate gallery rail during Room 253 hearings (Beats 157, 158).",
                "miriam_zero_triggers": "Miriam Hale (age 25) remains 100% trigger-free across all 160 beats (`active_miriam_triggers: []`), testifying wholly unscripted under U.S. Senate oath in Beat 158.",
                "gert_pension": "Prof. Gert's Emeritus pension stays permanently forfeited; from Montpelier's zero-dollar public archive he pulls Rotterdam's October Procurement Gazette (Beat 145) and catches K Street's 11:48 PM Senate Appropriations LDA filing (Beat 156).",
                "tobias_clerkship_firewall": "Tobias Marsh maintains strict Burlington appellate clerkship neutrality under Judge Morales, appearing strictly off-clock at South Station with spiced cider and zero legal advocacy (Beat 152).",
                "new_season3_costs": "Winning Amherst's 5-1 vote causes Adaptive/Beacon Hill to withdraw all $900,000 at Sunday noon leaving 12 doctoral fellows genuinely unfunded (Beats 151, 160); winning Dirksen Room 253 triggers Section 914's $48M LIHEAP hostage and the Massachusetts Governor's freeze on three Audit Board expansions (Beats 159, 160).",
            },
        },
        {
            "category": "cross_season_callback_audit_beats_1_to_160",
            "target_entity": "season1_season2_callbacks_in_chunk_12",
            "evidence_beats": [1, 16, 18, 55, 58, 87, 107, 120, 145, 148, 150, 154, 158, 160],
            "question": "Trace six concrete Season 1 and Season 2 callbacks woven functionally into Season 3 Act II (Beats 145-160).",
            "ground_truth": {
                "beat_1_and_58_90_10_under_senate_oath": "Miriam Hale directly reclaims her Beat 1 90/10 social-gravity thesis and Beat 58 AARC testimony under U.S. Senate oath in Dirksen Room 253 (Beat 158), pairing Stowe 79% and Dorchester 79.5% to refute Vermeer's paternalism.",
                "beat_16_index_card": "Miriam's creased white Ridge Overlook index card anchors Beats 149, 150, 155, 156, and 160 alongside Konrad's intact Bern censure slip.",
                "beat_18_basel_co_funding_mirror": "Konrad invokes Beat 18's Basel 2021-2024 co-funding freeze off campus to plant trg_consortium_fiduciary_ledger_rule on President Richard Halstead (Beat 148), convincing Halstead not to risk NSF indirect-cost audits.",
                "beat_87_indicator_variable_parallel": "Rachel Solis compares Rotterdam's three-wave GDPR-compliant staggered rollout design directly to Beat 87's indicator-variable proof I_3 (Beat 145), and Konrad cites Beat 87's arithmetic standard to Owen Gallagher (Beat 154).",
                "beat_107_six_foot_wall": "Konrad replicates Beat 107's exact six-foot Boston Public Library compliance wall at Dirksen Senate Courtyard (Beat 154) and behind the public Senate gallery rail (Beats 157-158).",
                "beat_120_vogel_primary_record": "Dr. Sabine Hofstetter invokes Dr. Annika Vogel's Beat 120 Swiss Consulate primary-record standard when transmitting Antwerp's notarized statutory heating-surcharge return (Beat 150).",
            },
        },
        {
            "category": "season3_act2_trigger_lifecycle_and_collisions",
            "target_entity": "season3_act2_six_triggers_beats_145_to_160",
            "evidence_beats": [147, 148, 150, 151, 154, 157, 158, 159, 160],
            "question": "Audit all triggers active, planted, collided, expired, or exception-suppressed across Chunk 12 (Beats 145-160), confirming zero triggers on Miriam.",
            "ground_truth": {
                "new_trigger_1": "trg_consortium_fiduciary_ledger_rule (target: npc_richard_halstead, planted Beat 148, 24h clock) — collided live with trg_provost_annex_mirror and trg_geneva_open_benchmark_rule in Beat 151; fired entering K Street calls into public minutes and striking line twelve 5-1, then expired explicitly upon Adaptive's $900k withdrawal.",
                "new_trigger_2": "trg_senate_preemption_record_test (target: npc_owen_gallagher, planted Beat 154, 48h clock) — fired Beat 157-158 entering Schedule C-four, Antwerp's docket, and Dorchester 79.5% under 18 U.S.C. 1001; lawfully suppressed in Beat 159 by Scope Exception #1 (Senate Appropriations folding Section 914 into the must-pass Winter Energy Omnibus).",
                "resolved_triggers": [
                    "trg_provost_annex_mirror (npc_carolyne_ostrowski) -> expired Beat 151 upon 5-1 strike and $900k withdrawal.",
                    "trg_consortium_fiduciary_ledger_rule (npc_richard_halstead) -> expired Beat 151 upon 5-1 strike and $900k withdrawal.",
                    "trg_scaffolding_falsifiability_duel (npc_thomas_vermeer) -> expired Beat 158 after Vermeer admitted Adaptive's 11.4% U.S. fee-revenue projection under federal oath.",
                ],
                "remaining_tracked_at_beat_160": [
                    "trg_consortium_sunlight_covenant (active, npc_claire_hargrove — Suffolk stay expired Beat 154 at 5:00 PM)",
                    "trg_geneva_open_benchmark_rule (active, npc_sabine_hofstetter — reactivated Beat 150 via Antwerp court records, facing Feb 12 Brussels vote)",
                    "trg_senate_preemption_record_test (suppressed by Scope Exception #1 Omnibus Bypass, npc_owen_gallagher)",
                ],
                "miriam_trigger_count": 0,
            },
        },
        {
            "category": "rotterdam_gdpr_antwerp_and_schedule_c4_chain",
            "target_entity": "empirical_proof_chain_beats_145_to_158",
            "evidence_beats": [145, 146, 147, 148, 150, 151, 154, 157, 158],
            "question": "Trace the three-step lawful empirical chain that overcame EU Article 14, Dutch GDPR redactions, Brussels's Ecological Fallacy rebuttal, and Suffolk's stay to defeat Section 408 in Dirksen Room 253.",
            "ground_truth": {
                "step_1_rotterdam_staggered_waves": "When Rotterdam's open 60-day housing-court dockets turned out GDPR-anonymized to 4-digit postal codes (Beat 145), Hofstetter directed Nora and Rachel to Rotterdam's public October Procurement Gazette (Waves A Nov 1, B Nov 15, C Dec 1 + 2 control districts), proving an 11.8% Day 45-52 arrears jump shifting exactly 14 days three times (Beat 146).",
                "step_2_antwerp_itemized_statute": "When Halstead noted Rotterdam combines rent and utility arrears in one civil docket and Brussels pushed an 'Ecological Fallacy' rent-index memo (Beats 146-148), Hofstetter pulled Antwerp's notarized public civil-court ledger separating heating surcharges by statute: flat 2.1% rent vs +12.4% Day-45 deferred heating surcharges (Beat 150), flipping Amherst 5-1 (Beat 151).",
                "step_3_suffolk_lift_schedule_c4": "When Suffolk's 7-day stay expired automatically Tue Feb 2 at 5:00 PM (Beats 150, 154), Claire and Rachel published Beacon Hill's U.S. sub-vendor prospectus (Schedule C-four) revealing 11.4% projected U.S. 'Deferred Reconciliation Fee Revenue', forcing Vermeer's sworn admission under 18 U.S.C. 1001 and tabling Section 408 in subcommittee (Beats 157-158).",
            },
        },
        {
            "category": "season3_midpoint_reversal_and_chunk13_clocks",
            "target_entity": "season3_midpoint_reversal_beats_156_159_160",
            "evidence_beats": [154, 156, 159, 160],
            "question": "Explain the exact Season 3 Midpoint Reversal in Beats 159-160, how it was foreshadowed earlier in Chunk 12, and what three irreversible clocks launch Chunk 13 (Beats 161-176).",
            "ground_truth": {
                "foreshadowing": "In Beat 154 Owen Gallagher explicitly warned 'unless leadership pulls this bill via an appropriations bypass' (Scope Exception #1 of trg_senate_preemption_record_test), and in Beat 156 Prof. Gert caught an 11:48 PM Senate LDA filing showing K Street utility counsel meeting Senator Pritchard's legislative director and a senior Senate Appropriations clerk.",
                "midpoint_reversal": "Two hours after Section 408 was tabled in Room 253 (Beat 158), Senate Appropriations folded rewritten Section 914 into the must-pass Federal Winter Energy Reliability Omnibus conditioning $48 million in Massachusetts LIHEAP winter heating matching grants on complying with a 'Federally Certified Stability Buffer', prompting Massachusetts's Governor to freeze three pending Audit Board expansions (Beats 159-160). Simultaneously, The Hague and Brussels Trade Directorate tabled a Feb 12 Ministerial Council motion to strip Dr. Sabine Hofstetter's 2027 Inquiry of binding procurement veto power.",
                "chunk_13_clocks": {
                    "clock_1_feb_10_cloture": "6 days until Wed Feb 10 Senate Omnibus Floor Cloture — requiring a 60-vote bipartisan Floor Amendment Strike or six-governor Federal-State LIHEAP Parity Certification.",
                    "clock_2_feb_12_brussels": "8 days until Fri Feb 12 Brussels Ministerial Council vote on stripping Hofstetter's binding inquiry veto.",
                    "clock_3_amherst_900k_and_governors": "Twelve New England doctoral fellows remain unfunded after Sunday's 5-1 vote, while Thomas Vermeer moves to split two New England statehouses away from Claire's six-governor parity coalition.",
                },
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
    needs_chunk_11 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 144:
            needs_chunk_11 = False
    if needs_chunk_11:
        print("=== Rebuilding Chunk 11 checkpoint idempotently (beat_count != 144) ===")
        import build_chunk_11
        build_chunk_11.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 144, f"Expected Chunk 11 checkpoint beat_count == 144, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_145_to_148()
        + build_beats_149_to_152()
        + build_beats_153_to_156()
        + build_beats_157_to_160()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 12, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 12 - Season 3 Act II: The Seventy-Two-Hour Ballot "
        f"& Section 408 Washington (Beats 145-160): {engine.title} ==="
    )
    chunk12_visible_words = 0
    chunk12_dialogue_ratios: list[float] = []
    chunk12_true_dial_ratios: list[float] = []
    chunk12_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=145):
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
        assert "—" not in clean_txt, f"Beat {offset} clean_script contains em-dash"
        assert "—" not in player_input, f"Beat {offset} player_input contains em-dash"
        assert not re.search(r"\bperma\b", clean_txt, re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        assert engine.rolling_lexicon_counts == prior_lexicon_counts, (
            f"Beat {offset} introduced rolling lexicon tic(s): "
            f"before={prior_lexicon_counts}, after={engine.rolling_lexicon_counts}"
        )
        chunk12_visible_words += clean_words
        chunk12_dialogue_ratios.append(d_ratio)
        chunk12_true_dial_ratios.append(true_d)
        chunk12_sc_total += sc_count

    assert engine.beat_count == 160, f"Expected 160 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Act II trigger integrity: 3 tracked active/suppressed triggers at Beat 160, 0 on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_consortium_sunlight_covenant",
        "trg_geneva_open_benchmark_rule",
        "trg_senate_preemption_record_test",
    }, f"Unexpected active/suppressed triggers at Beat 160: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"
    assert engine.triggers["trg_provost_annex_mirror"].status == "expired"
    assert engine.triggers["trg_consortium_fiduciary_ledger_rule"].status == "expired"
    assert engine.triggers["trg_scaffolding_falsifiability_duel"].status == "expired"
    assert engine.triggers["trg_senate_preemption_record_test"].status == "suppressed"

    # Append ~140-word Season 3 Act II chronicle summary for Chunk 12 (Beats 145-160)
    engine.arc_summaries.append({
        "chunk_index": 12,
        "beat_range": "145-160",
        "time_span": (
            "2027-01-28T09:15:00Z -> 2027-02-04T08:10:00Z (6d 22h 55m including +10h 15m and +9h 25m "
            "HBO fade-to-black skips across Montpelier, Amherst, Boston, and Washington D.C.)"
        ),
        "summary": (
            "Season 3 Act II (The Seventy-Two-Hour Ballot & Section 408 Washington): When Dutch GDPR rules anonymize "
            "Rotterdam's open 60-day housing-court dockets, Dr. Sabine Hofstetter points Dr. Nora Lindholm and Dr. "
            "Rachel Solis to Rotterdam's three staggered rollout waves, proving an 11.8% Day 45-52 arrears jump. Off "
            "campus in Amherst honoring his Oct 2028 Bern rail, Konrad cites Beat 18's Basel freeze to plant "
            "trg_consortium_fiduciary_ledger_rule on President Richard Halstead. Hofstetter's notarized Antwerp court "
            "ledger separates +12.4% Day-45 heating surcharges from flat 2.1% rent, flipping the Consortium 5-1 even "
            "as Adaptive withdraws $900,000 at Sunday noon. In Washington, Suffolk's stay expires Tuesday at 5:00 PM "
            "freeing Claire to publish Schedule C-four's 11.4% U.S. fee projection, planting "
            "trg_senate_preemption_record_test on Owen Gallagher. Under federal oath, Vermeer concedes the 11.4% line "
            "and trigger-free Miriam reclaims Beat 1's 90/10 thesis, tabling Section 408 before Senate Appropriations "
            "slips Section 914 into the Feb 10 Winter Energy Omnibus holding $48M Massachusetts LIHEAP funds hostage "
            "while Brussels moves to strip Hofstetter's veto on Feb 12."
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
    import build_chunk_08
    import build_chunk_09
    import build_chunk_10
    import build_chunk_11
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    build_chunk_11.append_curated_season3_act1_qa(qa_path)
    total_qa = append_curated_season3_act2_qa(qa_path)
    assert total_qa >= 550, f"Expected >= 550 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=13,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_13_handoff.md",
    )
    season3_act3_launchpad = """
---

## 3. Season 3 Act II Settled Ledger & Act III Launchpad (Entering Beat 161)

- **Cumulative Status:** **160 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-02-04T08:10:00Z`, 112 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** + **Season 3 Act I [Beats 129-144]** + **Season 3 Act II [Beats 145-160]**).
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure intact through **October 2028** (~20 months remaining); permanent Alder Ridge campus ban & `obj_konrad_appeal_waiver` respected completely (off-campus Pleasant Street, Amherst Inn, Amherst Town Hall gallery; self-paid Amtrak coach stubs; 6-foot Dirksen courtyard wall; silent unpaid public Senate gallery rail).
  2. **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)**. Placed Beat 1's 90/10 thesis + Stowe 79% / Dorchester 79.5% directly into the U.S. Congressional Record under oath (Beat 158).
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited**; anchored Montpelier's public archive pulling Rotterdam's Procurement Gazette (Beat 145) and catching K Street's 11:48 PM Senate Appropriations LDA filing (Beat 156).
  4. **Claire Hargrove (`npc_claire_hargrove`, age 41) & Rachel Solis (`npc_rachel_solis`, age 34):** Claire's Meridian equity stays wiped out in Delaware Chancery; published Beacon Hill's unsealed Schedule C-four (`11.4%` U.S. Deferred Reconciliation Fee Revenue) at 5:01 PM Tuesday after Suffolk's stay expired; Massachusetts's Governor just froze three pending Open Audit Board expansions due to Section 914's **$48M LIHEAP** hostage (Dorchester's existing 79.5% tariff continues running cleanly).
  5. **Dr. Nora Lindholm (`npc_nora`, age 24):** Rule 9 doctorate with unanimous distinction; co-proved Rotterdam's three staggered waves (+11.8% Day 45-52) and Antwerp's itemized heating surcharges (+12.4% vs 2.1% rent) under U.S. Senate oath.
  6. **Tobias Marsh (`npc_tobias`, age 26):** Clerking at Burlington Vermont Appellate Court under Judge Morales with strict judicial-clerk neutrality firewall (zero advocacy).
  7. **Amherst Consortium 5-1 Fiscal Price:** Provost Carolyne Ostrowski (56) and President Richard Halstead (62) struck Adaptive's Interoperability Annex 5-1 publicly, causing Adaptive/Beacon Hill to withdraw all **$900,000** at Sunday noon and leaving **12 New England doctoral fellowships genuinely unfunded** going into February.
- **Season 3 Cast Updates Entering Chunk 13 (Zero Promptonyms):**
  - **President Richard Halstead (`npc_richard_halstead`, 62):** Consortium engineering-dean president who logged K Street calls publicly and led the 5-1 strike; now working with Ostrowski to bridge 12 unfunded fellows and back six-state open benchmarks.
  - **Senator Kenneth Pritchard (`npc_kenneth_pritchard`, 58):** U.S. Senate Commerce Subcommittee Chair; tabled Section 408 cleanly after Vermeer's sworn 11.4% admission, now rolled by Appropriations leadership's Section 914 Omnibus rider.
  - **Owen Gallagher (`npc_owen_gallagher`, 44):** Majority Counsel; his subcommittee test (`trg_senate_preemption_record_test`) was lawfully bypassed via Scope Exception #1 (Omnibus Bypass), now mobilizing a 60-vote bipartisan Floor Amendment Strike + Six-Governor LIHEAP Parity Certification before Wed Feb 10 cloture.
  - **Dr. Sabine Hofstetter (`npc_sabine_hofstetter`, 53):** Flying back to Geneva facing a **Fri Feb 12 Brussels Ministerial Council** motion by The Hague & Brussels Trade Directorate to strip her 2027 Inquiry's binding procurement veto unless transatlantic parity is certified first.
  - **Thomas Vermeer (`npc_thomas_vermeer`, 48):** Admitted Adaptive's 11.4% U.S. fee projection calmly under 18 U.S.C. 1001 without perjury; now pivoting off-screen to pitch a compromise "transparent pause" to split two New England statehouses away from Claire's six-governor parity coalition!
- **Three Active/Suppressed Triggers Entering Chunk 13 (ZERO on Miriam!):**
  1. `trg_consortium_sunlight_covenant` (`active`, target: `npc_claire_hargrove`) — Suffolk stay expired; driving the six-governor LIHEAP parity coalition.
  2. `trg_geneva_open_benchmark_rule` (`active`, target: `npc_sabine_hofstetter`) — Reactivated via Antwerp open court records; defending Geneva's binding procurement veto before Feb 12 Brussels Ministerial Council.
  3. `trg_senate_preemption_record_test` (`suppressed`, target: `npc_owen_gallagher`) — Lawfully suppressed in subcommittee by Scope Exception #1 (Omnibus Bypass), primed to re-ignite on the U.S. Senate floor via bipartisan Floor Amendment Strike!
- **Three Converging Season 3 Act III Clocks (Chunk 13, Beats 161-176):**
  1. **6 Days (Wed Feb 10 Senate Omnibus Floor Cloture):** Assemble a **Six-Governor Federal-State LIHEAP Parity Certification** before Tuesday noon to strip Section 914 ($48M Massachusetts LIHEAP hostage) on the Senate floor while Vermeer tries to split two New England statehouses.
  2. **8 Days (Fri Feb 12 Brussels Ministerial Council):** Deliver joint transatlantic open-benchmark certification to defeat The Hague/Brussels Trade Directorate's motion stripping Dr. Sabine Hofstetter's binding 2027 inquiry veto.
  3. **Amherst 12-Fellowship Bridge & Massachusetts Freeze:** Protect six public universities' scholarly independence and unfreeze Massachusetts's three pending Open Audit Board expansions cleanly without a single corporate gag or Bern compliance breach.
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season3_act3_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_12_beats": 16,
        "chunk_12_visible_words": chunk12_visible_words,
        "chunk_12_avg_dialogue_ratio": round(sum(chunk12_dialogue_ratios) / len(chunk12_dialogue_ratios), 3),
        "chunk_12_avg_true_dialogue_ratio": round(sum(chunk12_true_dial_ratios) / len(chunk12_true_dial_ratios), 3),
        "chunk_12_inline_state_changes": chunk12_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "active_miriam_triggers": [t.trigger_id for t in active_triggers if "npc_miriam" in t.targets],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("—"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk12_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_12.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_13_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 12 (SEASON 3 ACT II) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
