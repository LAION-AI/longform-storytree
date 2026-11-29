"""Build, validate, fold, and export Chunk 22 - GRAND SERIES FINALE (SEASON 5, ACT IV):
The Room We Chose (Beats 305-320) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Chronicle exporters)

Idempotently resumes from Chunk 21 checkpoint (beat_count == 304), rebuilding Chunk 21 first
if world_state.json is absent or not at beat 304.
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


def build_beats_305_to_308() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 305-308 (Fri Jun 11 -> Thu Jun 17 morning, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 305: Fri Jun 11, 2027 - 10:15 AM | Montpelier Reading Room | "The Five-State Margin"
    # =========================================================================
    p305 = (
        "Advancing two days, seventeen hours, and forty-five minutes into bright Friday morning light at "
        "10:15 AM, June eleventh inside Montpelier's sunlit municipal public reading room wholly off Alder Ridge "
        "campus grounds, six days ahead of NAIC's fifty-state Plenary and seven days before FINMA and German "
        "BaFin convene on Helvetia-Rhein, I set openly bought Briggs dark Sumatran coffee with the plain store "
        "receipt face-up beside NEUP's clothbound hardcover and my intact October 2028 Bern censure slip "
        "(sixteen and a half honest months still untouched, zero state insurance consulting or Swiss fee sought). "
        "Sitting silent two chairs back while Prof. Gert, wholly trigger-free Dr. Miriam Hale, and Dr. Nora "
        "Lindholm open dual speaker lines to Illinois Director Carla Mendez, Pennsylvania Commissioner Harold "
        "Bellamy, Claire Hargrove, Dr. Rachel Solis, and Geneva Rapporteur Dr. Sabine Hofstetter, I listen "
        "closely as the five undecided NAIC swing states begin splitting under real political friction."
    )
    s305 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "June sunlight crosses municipal oak. Konrad sits silent two chairs back beside his intact Bern slip and NEUP hardcover as Miriam, Nora, and Prof. Gert open dual speaker lines linking Carla Mendez, Harold Bellamy, Claire, Rachel, and Sabine Hofstetter. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_friday_june_11_sunlight_across_municipal_oak",
                "atmosphere": "taut_six_day_countdown_across_five_swing_states_and_geneva",
            },
            cause="Dual transatlantic bridges open six days before NAIC Plenary and seven days before FINMA/BaFin",
        ),
        "",
        "DIRECTOR CARLA MENDEZ (OVER SPEAKER)",
        "Good morning, Vermont, and skip polite applause because Columbus and Phoenix just proved Texas is NOT going away quietly! Michigan and Wisconsin are leaning squarely toward our Zero-PII Model Floor off Cook County's eighty-two-thousand-one-hundred-dollar open run. Ohio and Arizona, though? Commercial carriers spent forty-eight hours warning both governors about employer litigation, and both commissioners are tilting hard toward Meredith O'Sullivan's Texas Safe Harbor substitute!",
        "Which drops the entire national fifty-state gavel straight into Virginia Commissioner Robert Dalton's lap! And Claire, hear me sharp: stop offering to fly a Massachusetts analyst down to Richmond! Dalton snapped at me on the phone this morning saying coastal regulators hovering over a hospital server makes our MIT open-source pitch look like a Boston Trojan horse!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Fair hit, Carla, and point taken cleanly! Massachusetts keeps every single analyst behind State Street! Let Virginia Commissioner Robert Dalton pick his OWN independent rural-suburban hospital CFO to pull Dr. Solis's MIT-licensed open-denominator-audit version one-point-two straight off the public repository with ZERO Boston staff on the line!",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Already cleared by Richmond ten minutes ago, Carla! Virginia Commissioner Dalton named Marcus Boone, CFO of Shenandoah Valley Community Hospital, forty-eight hours cold-start! If Boone audits his own 2026 zero-PII ledger solo under eighty-five thousand dollars without one phone call to Massachusetts, Dalton brings Virginia onto the open floor Thursday! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "virginia_cold_start_solo_replication_test_ahead_of_june_17"},
            cause="Rachel stakes MIT-licensed open-denominator-audit v1.2 on Shenandoah Valley's zero-contact solo run for Virginia's deciding chair",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "And take Europe's Friday update straight beside Richmond, everyone, honoring Mr. Lindner's intact October 2028 wall completely! Seven days before June eighteenth's FINMA and BaFin enforcement hearing, Dieter Brandt recruited two German retail-banking trade directors to lobby Frankfurt arguing that individualized borrower restitution across Germany, Austria, and Switzerland will tie banks up in three-year administrative appeals! Brandt is pressing his twelve-million-franc fine-only exit harder than ever! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_st_gallen_finma_restitution_rule",
            trigger_id="trg_st_gallen_finma_restitution_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "brandt_german_banking_lobby_push_for_12m_fine_only_escape"},
            cause="Brandt recruits German banking lobby directors to argue restitution math will stall enforcement for three years",
        ),
        "",
        "NORA",
        "Three-year appeals? Brandt only says that because he assumes nobody can price Helvetia-Rhein's excess deferral fees cleanly off public BaFin and Swiss federal tables! Give Arthur and me seventy-two hours, Sabine: by Monday morning we hand Frankfurt and Bern the exact aggregate restitution curve down to the borrower cohort, zero private banking accounts touched!",
        "",
        "PROF. GERT",
        "Pension still proudly forfeited, Tobias starting his spotless First Circuit clerkship in Boston Monday morning, and seventy-two hours to price Brandt's bill while Virginia runs solo! Pour another cup of Briggs dark roast, Nora; weekend starts now.",
    ])
    beats.append((p305, {
        "turn_metadata": {
            "beat_id": 305,
            "scene_title": "The Five-State Margin",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-06-11T10:15:00Z",
            "in_world_day_label": "Friday, June 11, 2027 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 17 hours 45 minutes",
            "calendar_check": "Advances monotonically +2d 17h 45m from Beat 304 (Tue Jun 8 4:30 PM) to Fri Jun 11 10:15 AM EDT.",
            "why_cut_here": "Opens Chunk 22 Series Finale with real five-state NAIC fragmentation (OH/AZ tilting Texas, MI/WI leaning Daylight, VA demanding a zero-Boston cold start) paired with Brandt's German banking lobby counter-offensive.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Carla Mendez and Claire Hargrove want Virginia's deciding NAIC chair without coastal condescension while Sabine and Nora want hard borrower restitution math to kill Brandt's 12M CHF fine-only escape",
                    "what_if_they_fail": "Virginia swings to Texas Safe Harbor locking national trade secrecy, and FINMA/BaFin accepts Brandt's 12M fine letting Helvetia-Rhein keep dark portals",
                    "why_now": "Six days to June 17 NAIC Plenary and seven days to June 18 FINMA/BaFin enforcement hearing",
                },
                "value_charge_flip": "swing_state_margin: open_five_state_pool -> razor_single_state_virginia_cold_start_test",
                "active_opposition_and_clock": "O'Sullivan flipping OH and AZ toward Texas Safe Harbor + Virginia's 48h solo hospital audit + Brandt's German banking lobby push before June 18.",
                "someone_behaves_badly": "Director Carla Mendez snaps sharply at Claire Hargrove over Massachusetts trying to send an analyst into Richmond, forcing Boston to step cleanly out of Virginia's solo test.",
            },
            "core_problem": "Proving an open-source public audit toolkit works strictly solo outside coastal oversight while defeating a banking lobby's claim that consumer restitution is administratively impossible.",
            "pressure_and_dilemma": "Step back and trust an independent Virginia CFO with zero hand-holding while running a 72-hour European restitution calculation wholly outside Swiss banking secrecy.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "firing", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Mendez guards Midwest and Virginia regulatory independence against coastal interference ahead of June 17."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel stakes MIT-licensed v1.2 on Shenandoah Valley's zero-contact 48h solo test."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire pulls Boston staff back cleanly so Massachusetts supports without alienating Virginia."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "firing", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine counters Brandt's German banking lobby arguing restitution causes three-year appeals."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora launches a 72-hour public-table calculation of Helvetia-Rhein's excess deferral charges."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["OH and AZ tilt Texas Safe Harbor while MI and WI lean Daylight", "Virginia Commissioner Robert Dalton ordered a 48h solo test at Shenandoah Valley Hospital", "Brandt recruited German banking lobbyists pushing his 12M CHF fine-only escape"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What exact dollar total Marcus Boone will obtain in Virginia or whether Dalton will pledge before Thursday"],
                    "nested_tom": ["Konrad sees Carla Mendez realizes coastal help would poison Robert Dalton's independence"],
                },
                "npc_carla_mendez": {
                    "knows": ["OH and AZ are slipping to Texas Safe Harbor", "Robert Dalton resented Massachusetts offering a staff analyst"],
                    "falsely_believes": [],
                    "hides": ["Genuine worry that losing Virginia hands O'Sullivan the 50-state floor"],
                    "must_not_know": ["Shenandoah Valley's final cold-start cost before Boone runs it"],
                    "nested_tom": ["Carla believes Claire would unintentionally spook Richmond if Boston hovered"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["Brandt enlisted two German banking lobby directors before June 18", "All 18 Zurich PhD fellows are permanently bridged"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Exact excess-fee total Nora and Gert will calculate over the weekend"],
                    "nested_tom": ["Sabine knows BaFin will reject fine-only settlement only if borrower restitution math is clean and auditable"],
                },
            },
            "cause_and_effect": "Beat 304 locked NAIC at 23-22-5 and FINMA/BaFin for June 18 -> Because O'Sullivan pushed OH/AZ and Brandt mobilized German banking lobbyists, Beat 305 narrows both continents onto Virginia's solo hospital test and Nora's 72-hour restitution curve -> Irreversible zero-contact proof threshold set across both oceans.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carla_mendez",
                    "obvious_cliche_reaction": "Politely thank Massachusetts for offering free technical staff to Virginia",
                    "original_chosen_reaction": "Snap sharply at Claire to keep Massachusetts analysts on State Street so Virginia runs truly solo",
                    "new_light_reframe": "Echoes New Hampshire's Concord Clause lesson at national 50-state scale: open standards win only when states own the proof themselves",
                    "voice_fingerprint_check": "Blunt 19-year Illinois regulatory pragmatism zero patience for coastal optics.",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Denounce German banking lobbyists as corrupt on principle",
                    "original_chosen_reaction": "Pinpoint Brandt's actual weak flank: pricing aggregate borrower restitution cleanly off public BaFin tables in 72 hours",
                    "new_light_reframe": "Turns moral outrage into hard econometric liquidation math Frankfurt cannot ignore",
                    "voice_fingerprint_check": "Crisp open-econometrics precision aimed directly at the hidden denominator.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded, unhurried discipline honoring his intact October 2028 Bern censure rail with zero consulting.",
                    "whole_life_pressure": "Eleven weeks left before Miriam departs for Basel/Geneva; sixteen and a half honest months still left on Bern.",
                    "sensory_perceptions": {"sight": "June sun on oak, face-up Briggs receipt, NEUP hardcover, intact Bern slip", "hearing": "Carla Mendez's blunt Midwest cadence and Sabine's crisp Swiss-German", "touch_and_kinesthetics": "Warm ceramic cup held calmly two chairs back", "smell": "Fresh coarse-grind dark Sumatran and old library oak", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 168 Concord Clause proving proud state officials reject outside scripts"],
                    "emotions": {"surface_emotion": "steady attentive poise", "hidden_underlying_emotion": "quiet appreciation seeing Carla protect Virginia's autonomy cleanly"},
                    "needs": ["Keep his October 2028 boundary spotless while watching both Finale fronts sharpen"],
                    "intentions": "Listen without interfering as Nora and Gert plan the weekend European restitution math.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; calm, clear-eyed ethnographer watching federalism run on honest solo proof.",
                    "whole_life_pressure": "Sorting the fourth Basel shipping carton at home while preparing for Tobias's Monday Boston start.",
                    "sensory_perceptions": {"sight": "Nora's rapid pen strokes across legal pads", "hearing": "Rachel naming Shenandoah Valley's zero-contact test", "touch_and_kinesthetics": "Cool oak edge beneath her forearms", "smell": "Briggs coffee and open green window breeze", "taste": "Warm black roast"},
                    "triggered_memories": ["Beat 271 defending multi-comorbidity daylight on Alder Ridge"],
                    "emotions": {"surface_emotion": "sharp observant calm", "hidden_underlying_emotion": "quiet satisfaction watching open code stand on its own legs"},
                    "needs": ["Keep Nora rested enough over the weekend to get Frankfurt's math spotless"],
                    "intentions": "Support Nora and Gert cleanly while saving Monday morning coffee for Tobias's First Circuit send-off.",
                    "internal_monologue": "Sending a Boston analyst into Richmond would have killed Dalton's trust in five minutes. Letting a Virginia hospital run open code completely solo is the cleanest test we could ask for.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule firing tightly onto Brandt's fine-only banking lobby argument.",
                    "whole_life_pressure": "Three days to build an airtight German-Austrian-Swiss borrower restitution estimate off public regulatory tables.",
                    "sensory_perceptions": {"sight": "BaFin PDFs open across her laptop beside Gert's penciled notes", "hearing": "Sabine naming Brandt's three-year appeal bluff", "touch_and_kinesthetics": "Brisk tapping of her fountain pen against the pad margin", "smell": "Coffee and warm printer paper", "taste": "Bitter dark roast"},
                    "triggered_memories": ["Beat 262 discovering client #7 Helvetia-Rhein at k=0.138"],
                    "emotions": {"surface_emotion": "razor econometric focus", "hidden_underlying_emotion": "fierce satisfaction that Brandt's last excuse is just a missing numerator"},
                    "needs": ["Price Helvetia-Rhein's excess deferral charges cleanly by Monday morning"],
                    "intentions": "Pull BaFin regional installment volume tables with Prof. Gert straight through Sunday night.",
                    "internal_monologue": "Three-year appeals only scare regulators when nobody writes down the exact refund bill. By Monday morning Frankfurt sees every franc Brandt owes those borrowers.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet granite pride as an unsalaried Honorary Senior Fellow with zero pension regrets.",
                    "whole_life_pressure": "Helping Ruth finish baking biscuits for Tobias's Monday morning First Circuit departure.",
                    "sensory_perceptions": {"sight": "Konrad sitting cleanly two chairs back beside his intact Bern slip", "hearing": "Both continents clicking into alignment over one municipal speaker", "touch_and_kinesthetics": "Slight summer stiffness in his left knee eased by warm air", "smell": "Old bindings and fresh dark roast", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 55 forfeiting his Emeritus pension to open 2019 in daylight"],
                    "emotions": {"surface_emotion": "dry amused steadiness", "hidden_underlying_emotion": "deep fondness watching his former seminar change two continents cleanly"},
                    "needs": ["Help Nora verify every public Swiss and German footnote without a single error"],
                    "intentions": "Pull Austrian and German consumer-credit public tables beside Nora cleanly.",
                    "internal_monologue": "My pension stays gone, Tobias enters federal chambers spotless Monday, and two continents still hinge on plain arithmetic. Worth every gray hair.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard locked squarely on Shenandoah Valley's zero-contact run.",
                    "whole_life_pressure": "Resisting the urge to email Marcus Boone technical hints so Virginia's cold start stays 100% independent.",
                    "sensory_perceptions": {"sight": "GitHub download counter ticking cleanly from Richmond", "hearing": "Boston traffic below State Street glass", "touch_and_kinesthetics": "Hands tucked deliberately off her keyboard", "smell": "Office coffee", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 290 pushing open-denominator-audit v1.0 under MIT license"],
                    "emotions": {"surface_emotion": "disciplined quiet tension", "hidden_underlying_emotion": "intense craftsman's pride trusting her own documentation"},
                    "needs": ["See Shenandoah Valley finish clean under $85,000 completely solo"],
                    "intentions": "Keep hands completely off Richmond's run until Marcus Boone publishes his own SHA-256 receipt.",
                    "internal_monologue": "If my open-source docs need me on speakerphone to work in Virginia, then O'Sullivan was half right. Let Marcus Boone run it cold.",
                    "offscreen_activity": "Monitors public repository download verification logs at State Street without contacting Shenandoah Valley Hospital.",
                },
            ],
        },
        "screenplay_beat": {"script": s305},
        "player_handoff": {
            "active_dilemma": "Virginia's zero-contact hospital test runs over the weekend while Nora and Gert price Helvetia-Rhein's borrower restitution bill ahead of Tobias's Monday First Circuit start.",
            "prompt": "How do you greet Monday morning June 14 across from Briggs Coffee Roasters as both Virginia and European restitution returns arrive?",
        },
    }))

    # =========================================================================
    # BEAT 306: Mon Jun 14, 2027 - 11:20 AM | Montpelier Corner Cafe | "First Circuit Morning"
    # =========================================================================
    p306 = (
        "Advancing three days, one hour, and five minutes across the weekend to bright Monday morning at "
        "11:20 AM, June fourteenth inside the sunlit wooden back booth of Montpelier's corner cafe directly "
        "across from Briggs Coffee Roasters, I set two steaming mugs of openly bought dark Sumatran coffee "
        "with the plain paper store receipt face-up beside Beat Sixteen's creased white index card and my "
        "intact October 2028 Bern censure slip (sixteen and a half honest months still untouched). Sitting "
        "beside wholly trigger-free Dr. Miriam Hale, Dr. Nora Lindholm, and Prof. Gert, I welcome Tobias "
        "Marsh's brief, strictly off-case morning check-in right outside the Boston Federal Courthouse before "
        "his First Circuit clerkship orientation opens, then listen closely as Claire Hargrove, Dr. Rachel "
        "Solis, and Dr. Sabine Hofstetter report both Shenandoah Valley's solo Virginia verdict and Nora's "
        "weekend European borrower-restitution audit."
    )
    s306 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - LATE MORNING",
        "",
        "June sun glints across Briggs Coffee Roasters opposite tall glass. Two steaming dark Sumatran mugs sit beside the face-up receipt, Beat Sixteen's card, and Konrad's intact Bern slip as Tobias Marsh checks in crisp over speakerphone before Claire, Rachel, and Sabine join. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=25,
            changes={
                "lighting": "clear_monday_june_14_morning_sun_across_from_briggs",
                "atmosphere": "proud_first_circuit_milestone_meeting_knife_edge_naic_and_europe_tallies",
            },
            cause="Tobias begins his First Circuit federal clerkship cleanly while Virginia and European restitution numbers arrive",
        ),
        "",
        "TOBIAS (OVER SPEAKER)",
        "Ninety seconds flat from the Moakley harbor steps before I pass federal security for Judge Morales's First Circuit orientation, everyone! Zero legal shop talk, ethics firewall pure granite, and tell Ruth her maple biscuits survived the entire drive down Interstate Eighty-Nine intact! Good luck to every single one of you in Boston Thursday and Switzerland Friday; I am proud just to know this table. Signing off for chambers! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "boston_first_circuit_chambers",
                "social_relational": "commenced_first_circuit_federal_clerkship_under_judge_morales_spotless_firewall",
                "emotional": "warm_unhurried_homecoming_pride -> grounded_federal_clerkship_poise",
            },
            cause="Tobias Marsh begins his First Circuit federal clerkship June 14 with his ethics clearance spotless",
        ),
        "",
        "Line one clicks warm and quiet. Immediately Claire Hargrove and Rachel Solis patch in from Boston Public Library beside Shenandoah Valley's fresh verification receipt.",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Cheers to Tobias walking through federal doors clean, and now read Virginia's solo SHA-256 verification posted ten minutes ago with ZERO Boston analysts touching his keyboard! Shenandoah Valley Community Hospital CFO Marcus Boone ran MIT-licensed open-denominator-audit version one-point-two across his complete 2026 rural-suburban ledger in NINETEEN HOURS FLAT: total annualized zero-PII compliance overhead came in at SEVENTY-SIX THOUSAND EIGHT HUNDRED DOLLARS! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "knowledge_gained": "shenandoah_valley_virginia_cfo_marcus_boone_verified_76800_solo_zero_pii_run_in_19_hours",
                "emotional": "stung_bitter_legislative_shock -> fierce_vindicated_craft_pride",
            },
            cause="Marcus Boone independently verifies sub-$85k open replication solo in Virginia at $76,800",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Five states verified under eighty-five thousand, zero HIPAA exposure, and now take the real political cold shower right beside it! Twenty minutes ago Ohio and Arizona formally endorsed Meredith O'Sullivan's Texas Commercial Safe Harbor substitute, locking them at TWENTY-FOUR VOTES! Michigan and Wisconsin committed cleanly to Carla Mendez and Harold Bellamy, locking Daylight at TWENTY-FIVE VOTES! Virginia Commissioner Robert Dalton praised Marcus Boone's seventy-six-thousand-eight-hundred-dollar run AND STILL REFUSED TO PLEDGE BEFORE THURSDAY'S OPEN FLOOR! Twenty-five to twenty-four with Dalton holding the deciding gavel!",
        "",
        "NORA",
        "Twenty-five to twenty-four heading into Boston Wednesday afternoon, Claire, and now hand Sabine Hofstetter Europe's matching hammer straight off our weekend run! Using wholly public German BaFin, Austrian FMA, and Swiss consumer-installment volume tables, zero private accounts touched, Arthur and I priced Helvetia-Rhein's excess k-equals-zero-point-one-three-eight deferral charges across one hundred forty-two thousand working-adult borrowers from 2025 through May 2027: FORTY-ONE-POINT-SIX MILLION FRANCS AND EUROS COMBINED! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "knowledge_gained": "quantified_helvetia_rhein_excess_deferral_charges_at_41_6m_across_142000_borrowers_off_public_tables",
                "emotional": "stinging_impatient_consortium_frustration -> razor_cold_restitution_precision",
            },
            cause="Nora and Prof. Gert quantify Helvetia-Rhein's excess consumer fees at 41.6M CHF/EUR using purely public European tables",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Forty-one-point-six million harvested off one hundred forty-two thousand households, and Dieter Brandt walked into FINMA offering a twelve-million-franc fine-only receipt! That is twenty-nine cents on the dollar to keep dark friction running! Filing your public cohort-restitution methodology straight onto Frankfurt and Bern's joint Friday docket right now, Nora! Pack for Boston Wednesday morning, everyone; forty-eight hours settle both continents!",
        "",
        "MIRIAM",
        "Tobias spotless in First Circuit chambers, Shenandoah Valley solo at seventy-six thousand eight hundred, twenty-five to twenty-four waiting on Virginia Thursday, and forty-one-point-six million blowing Brandt's fine-only bluff wide open Friday! Finish your Briggs coffee warm, Konrad; Wednesday we ride south for the last two rooms.",
    ])
    beats.append((p306, {
        "turn_metadata": {
            "beat_id": 306,
            "scene_title": "First Circuit Morning",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-06-14T11:20:00Z",
            "in_world_day_label": "Monday, June 14, 2027 - 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "3 days 1 hour 5 minutes",
            "calendar_check": "Advances monotonically +3d 1h 5m from Beat 305 (Fri Jun 11 10:15 AM) to Mon Jun 14 11:20 AM EDT.",
            "why_cut_here": "Marks Tobias's spotless June 14 First Circuit start while delivering two huge empirical breakthroughs (Virginia $76,800 solo run; Europe 41.6M borrower harm curve) paired with a razor 25-24 NAIC deadlock.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition wants Virginia's Robert Dalton to lock vote #26 and FINMA/BaFin to reject Brandt's 12M fine-only escape",
                    "what_if_they_fail": "O'Sullivan flips one state or stalls Dalton on Thursday while Brandt settles cheap on Friday",
                    "why_now": "72 hours before NAIC June 17 Plenary and 96 hours before FINMA/BaFin June 18 hearing",
                },
                "value_charge_flip": "empirical_advantage: strong_proof -> razor_25_to_24_cliffhanger_requiring_floor_execution",
                "active_opposition_and_clock": "OH and AZ formally joining Texas Safe Harbor (24 votes) + Robert Dalton holding uncommitted until Thursday's open floor + Brandt's June 18 fine-only docket.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning every empirical test cleanly yet still confronting a 25-24 political knife edge where Virginia refuses to pre-commit.",
            "pressure_and_dilemma": "Hold 25 states steady against O'Sullivan's final 72-hour blitz without crossing Konrad's October 2028 boundary or Tobias's First Circuit firewall.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Fifth independent state hospital (Shenandoah Valley, VA) verifies MIT-licensed v1.2 solo at $76,800."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "firing", "targets": ["npc_carla_mendez"], "interaction_or_collision": "MI and WI lock Daylight (25 votes) against OH/AZ joining Texas Safe Harbor (24 votes)."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "active_latent", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire coordinates final open-daylight NAIC briefing without Massachusetts overreach."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora's weekend public-table calculation prices Helvetia-Rhein's excess k=0.138 charges at 41.6M across 142,000 borrowers."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "firing", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine enters Nora's 41.6M cohort-restitution methodology straight onto FINMA/BaFin's Friday docket."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Tobias started First Circuit orientation cleanly in Boston", "Shenandoah Valley verified $76,800 solo in 19 hours", "NAIC stands 25 Daylight vs 24 Texas Safe Harbor with Virginia undecided", "Nora and Gert priced Helvetia-Rhein's excess fees at 41.6M CHF/EUR"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["O'Sullivan's Wednesday floor-amendment tactic"],
                    "nested_tom": ["Konrad knows Robert Dalton is holding his vote until Thursday strictly to test both sides face-to-face on the floor"],
                },
                "npc_tobias": {
                    "knows": ["First Circuit orientation begins now under Judge Morales", "Strictly zero involvement in any active insurance or European case"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Any substantive NAIC or FINMA litigation strategy"],
                    "nested_tom": ["Tobias trusts the circle to keep his federal clerkship firewall untouched"],
                },
                "npc_nora": {
                    "knows": ["41.6M CHF/EUR excess deferral fees calculated strictly off public BaFin/FMA/Swiss tables", "NAIC sits 25-24"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What fallback offer Brandt will bring into Friday's hearing"],
                    "nested_tom": ["Nora expects Frankfurt and Bern to see 12M CHF as indefensible once 41.6M hits the docket"],
                },
            },
            "cause_and_effect": "Beat 305 launched Virginia's zero-contact test and Nora's 72h European calculation -> Because both returned indisputable public numbers ($76,800 solo; 41.6M across 142,000 borrowers) while OH/AZ locked Texas Safe Harbor, Beat 306 compresses the Series Finale onto a 25-24 NAIC knife edge and Friday's restitution reckoning -> Coalition mobilizes south to Boston Wednesday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Offer quiet backchannel federal legal advice to help his friends win Thursday",
                    "original_chosen_reaction": "Keep his call strictly ninety seconds of warm personal friendship and maple biscuits before stepping through Moakley security",
                    "new_light_reframe": "Honors his hard-won Season 4 federal clerkship ethics firewall with zero regression",
                    "voice_fingerprint_check": "Warm, crisp, self-disciplined Vermont loyalty paired with spotless judicial boundaries.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Declare victory over Virginia's $76,800 solo result",
                    "original_chosen_reaction": "Deliver the immediate cold shower: OH and AZ locked Texas at 24 and Dalton refuses to pre-commit before Thursday",
                    "new_light_reframe": "Preserves razor-sharp Season 5 realism with zero premature celebration",
                    "voice_fingerprint_check": "Unsentimental former-AG discipline weighing exact floor votes.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet anchored pride watching Tobias step through Moakley security cleanly while honoring his own Bern rail.",
                    "whole_life_pressure": "Packing light for Wednesday's final June trip south to Boston beside Miriam.",
                    "sensory_perceptions": {"sight": "Briggs Coffee Roasters sign bright across Montpelier glass", "hearing": "Tobias's cheerful voice over Boston harbor breeze", "touch_and_kinesthetics": "Warm stoneware mug beside Beat Sixteen's card", "smell": "Dark Sumatran roast and toasted bread", "taste": "Clean bitter coffee"},
                    "triggered_memories": ["Beat 63 sitting in this exact booth when Nora swore off NDA chairs"],
                    "emotions": {"surface_emotion": "composed warm steadiness", "hidden_underlying_emotion": "deep gratitude seeing every friend stand wholly on their own feet"},
                    "needs": ["Keep every compliance boundary spotless heading into Thursday and Friday"],
                    "intentions": "Ride south Wednesday beside Miriam strictly as an unpaid observer behind the rail.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; luminous focus bridging Vermont's quiet cafe to Boston's decisive 48 hours.",
                    "whole_life_pressure": "Ten and a half weeks left until September 1 Basel/Geneva departure.",
                    "sensory_perceptions": {"sight": "Face-up Briggs receipt beside Konrad's quiet hands", "hearing": "Rachel's proud voice naming $76,800 solo", "touch_and_kinesthetics": "Warm oak booth edge against her elbow", "smell": "Fresh roasted beans across the street", "taste": "Rich dark Sumatran"},
                    "triggered_memories": ["Beat 254 sitting in this exact booth when both Season 5 envelopes first opened"],
                    "emotions": {"surface_emotion": "bright clear-eyed poise", "hidden_underlying_emotion": "tender pride watching Tobias enter First Circuit chambers spotless"},
                    "needs": ["Stand beside Claire, Rachel, Nora, and Konrad across the final twin showdowns"],
                    "intentions": "Travel south Wednesday with zero armor and zero shortcuts.",
                    "internal_monologue": "Two months ago those two envelopes sat right on this pine table. Now Tobias is in federal chambers, Virginia ran solo at seventy-six thousand eight hundred, and two continents settle this week.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule firing cleanly with 41.6M public-table restitution proof.",
                    "whole_life_pressure": "Double-checking every Austrian FMA and German BaFin footnote ahead of Friday's 8:00 AM Consulate bridge.",
                    "sensory_perceptions": {"sight": "Her 41.6M summary table open beside coffee cups", "hearing": "Sabine naming twenty-nine cents on the dollar", "touch_and_kinesthetics": "Cool aluminum laptop palm rest", "smell": "Roasted coffee", "taste": "Sharp espresso"},
                    "triggered_memories": ["Beat 263 proving six scrubbed Zurich clients were clean while isolating Helvetia-Rhein"],
                    "emotions": {"surface_emotion": "crisp analytical triumph", "hidden_underlying_emotion": "deep affection hearing Tobias check in spotless"},
                    "needs": ["Put 41.6M cleanly onto FINMA and BaFin's Friday record"],
                    "intentions": "Review every borrower cohort formula with Prof. Gert before Wednesday's train.",
                    "internal_monologue": "Forty-one-point-six million off public tables alone. Let Dieter Brandt try selling twelve million francs as corporate goodwill on Friday.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry, unvarnished satisfaction seeing three seasons of open arithmetic converge.",
                    "whole_life_pressure": "Remaining in Montpelier to staff the public archive bridge Friday morning while Ruth watches his knee.",
                    "sensory_perceptions": {"sight": "Three former fellows grown into formidable independent professionals", "hearing": "Tobias praising Ruth's maple biscuits", "touch_and_kinesthetics": "Warm mug held easy in weathered palms", "smell": "Coffee and cinnamon", "taste": "Warm dark roast"},
                    "triggered_memories": ["Beat 128 dropping hot maple-rye bread on Route 12 steps"],
                    "emotions": {"surface_emotion": "dry gruff warmth", "hidden_underlying_emotion": "quiet awe at how clean their ledger stayed"},
                    "needs": ["Keep Montpelier's public archive line sharp for Friday morning's Swiss bridge"],
                    "intentions": "Verify Nora's final Austrian citations tonight and man Montpelier's line Thursday and Friday.",
                    "internal_monologue": "Tobias in First Circuit chambers, Miriam bound for Basel, Nora pricing a European banking syndicate to the franc. An old forfeited pension never bought finer company.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Spotless First Circuit judicial clerkship discipline.",
                    "whole_life_pressure": "First-day badge photo, judicial chambers orientation, and opening docket calendar under Judge Morales.",
                    "sensory_perceptions": {"sight": "Boston Harbor shining past Moakley security", "hearing": "Quiet murmur of federal clerks in the lobby", "touch_and_kinesthetics": "Warm canvas bag holding Ruth's biscuits", "smell": "Salt harbor air", "taste": "Plain train coffee"},
                    "triggered_memories": ["Beat 119 sprinting Kendall snow with Brunner's wax-sealed Basel pouch"],
                    "emotions": {"surface_emotion": "crisp grounded excitement", "hidden_underlying_emotion": "deep loyalty to the Vermont circle he kept cleanly outside chambers"},
                    "needs": ["Begin First Circuit service with zero ethical blemish"],
                    "intentions": "Step through Moakley security and focus 100% on Judge Morales's docket.",
                    "internal_monologue": "Ethics firewall pure granite, maple biscuits safe in my bag, and a federal clerkship earned without bending one line. Let them finish Thursday and Friday clean.",
                    "offscreen_activity": "Enters Moakley Federal Courthouse for Day One of his First Circuit clerkship orientation under Judge Morales.",
                },
            ],
        },
        "screenplay_beat": {"script": s306},
        "player_handoff": {
            "active_dilemma": "NAIC sits deadlocked 25 Daylight to 24 Texas Safe Harbor with Virginia Commissioner Robert Dalton holding the single deciding chair ahead of Wednesday's Copley briefing.",
            "prompt": "How do you step into Wednesday afternoon's eve-of-plenary briefing at Boston Public Library Civic Annex?",
        },
    }))

    # =========================================================================
    # BEAT 307: Wed Jun 16, 2027 - 4:30 PM | Boston Public Library Civic Annex | "Twenty-Five to Twenty-Four"
    # =========================================================================
    p307 = (
        "Advancing two days, five hours, and ten minutes south to warm Wednesday afternoon light at 4:30 PM, "
        "June sixteenth inside Boston Public Library's green-lamped Civic Annex eighteen hours before NAIC's "
        "fifty-state Plenary opens, I honor my intact October 2028 Bern censure strictly by taking my silent "
        "seat six full feet back along the stone windowsill beside my self-paid commuter stub, NEUP's "
        "clothbound hardcover, and my intact Bern slip (zero state insurance lobbying or consulting spoken). "
        "Watching Claire Hargrove, Illinois Director Carla Mendez, Pennsylvania Commissioner Harold Bellamy, "
        "Chief Examiner Martha Delgado, Dr. Rachel Solis, Dr. Miriam Hale, and Dr. Nora Lindholm finish "
        "aligning Virginia's seventy-six-thousand-eight-hundred-dollar solo receipt right as Meredith "
        "O'Sullivan enters unannounced carrying a last-minute floor amendment, I stay dead still when Julian "
        "Ferrara, FSA steps cleanly past the oak archway holding his own uncropped hardcover."
    )
    s307 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - LATE AFTERNOON",
        "",
        "Green lamps glow against tall sunny Copley arches. Konrad sits silent six full feet back on the stone sill beside his intact Bern slip as Meredith O'Sullivan drops a crisp two-page floor amendment onto oak before Carla Mendez, Harold Bellamy, Claire, Delgado, Rachel, Miriam, and Nora. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_copley_civic_annex",
            magnitude=25,
            changes={
                "lighting": "warm_wednesday_june_16_sun_through_copley_arches",
                "atmosphere": "eve_of_naic_plenary_collision_over_two_year_grace_freeze_amendment",
            },
            cause="Meredith O'Sullivan springs a two-year grace-freeze floor amendment eighteen hours before NAIC's roll call",
        ),
        "",
        "MEREDITH O'SULLIVAN",
        "Relax, Claire, I brought courtesy copies, not a subpoena! Look cleanly at our real fifty-state arithmetic before ten-thirty tomorrow morning: Texas enacted commercial safe harbor eighteen to thirteen, twenty-four states stand firmly behind our Texas Safe Harbor substitute, AND twenty-five states stand behind Director Mendez and Commissioner Bellamy! Even if Virginia hands you vote twenty-six tomorrow, twenty-three or twenty-four sovereign states still keep commercial statutory opt-outs!",
        "So here is the pragmatic compromise Commissioner Robert Dalton is reading in his hotel room right now: our floor amendment adopts your Zero-PII Model Floor ON PAPER while inserting a mandatory TWO-YEAR COMMERCIAL PREEMPTION GRACE FREEZE through 2029 so regional carriers avoid sudden compliance disruption! Take the two-year freeze cleanly, Harold, or watch Virginia flip tomorrow morning!",
        "",
        "DIRECTOR CARLA MENDEZ",
        "A two-year blackout freeze right after five separate safety-net hospitals across Massachusetts, Texas, Illinois, and Virginia proved MIT-licensed open auditing runs under eighty-five thousand dollars?! That is NOT a grace period, Meredith; that is two more winters of hidden sixty-five-dollar shift-worker copay traps while NHAA drafts another federal bill! Illinois does NOT sign a fake floor! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_bipartisan_floor_parity_lock",
            trigger_id="trg_naic_bipartisan_floor_parity_lock",
            targets=["npc_carla_mendez"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "rejecting_osullivan_two_year_grace_freeze_amendment"},
            cause="Carla Mendez refuses O'Sullivan's two-year grace-freeze trap ahead of Thursday's plenary",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "Careful, Carla! Robert Dalton spent twenty-two years guarding Virginia solvency pools; a 'two-year implementation runway' sounds remarkably reasonable to a cautious actuary if nobody proves why two years bleeds real emergency rooms!",
        "",
        "Quiet footsteps stop inside the oak archway. Julian Ferrara, FSA steps calmly into the green lamp light carrying his uncropped clothbound NEUP hardcover, offering zero warmth and pure actuarial clarity. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=50,
            changes={
                "location": "copley_civic_annex",
                "social_relational": "arrived_independently_as_fsa_to_answer_osullivan_two_year_freeze_in_daylight",
                "emotional": "cool_competitive_composure -> crisp_unsentimental_actuarial_candor",
            },
            cause="Julian Ferrara arrives independently ahead of NAIC Plenary carrying his uncropped NEUP page 261",
        ),
        "",
        "JULIAN FERRARA",
        "Evening, Meredith, Harold, Carla, Ms. Hargrove, and Mr. Lindner behind your rail. Do not mistake my presence for joining Boston's choir: Northstar still holds our lawful nine-million-dollar Commonwealth Metro contract, and next quarter our transparent voluntary multi-comorbidity program aims to beat Dr. Solis's baseline cleanly!",
        "Yet you just tried to pitch a two-year denominator blackout to an actuary I respect, Meredith! Shenandoah Valley ran free MIT code in nineteen hours for seventy-six thousand eight hundred dollars. Tomorrow at ten-forty I am taking the independent Society of Actuaries lectern right beside my uncropped page two-sixty-one, and I am going to tell Robert Dalton straight to his face: a two-year grace freeze does NOT protect carrier solvency; it subsidizes thirteen-point-eight-percent ER spikes for firms too lazy to compete in daylight!",
        "",
        "O'Sullivan's cool smile thins by a fraction of an inch as she folds her two-page amendment cleanly into her briefcase.",
        "",
        "MEREDITH O'SULLIVAN",
        "Always dramatic when an MIT actuary discovers religion after losing Moakley Courtroom Twelve, Julian. Ten-thirty AM sharp tomorrow in the Public Hearing Hall, everyone. Let fifty sovereign states decide whose balance sheet holds water. Good evening.",
    ])
    beats.append((p307, {
        "turn_metadata": {
            "beat_id": 307,
            "scene_title": "Twenty-Five to Twenty-Four",
            "location_id": "loc_copley_civic_annex",
            "in_world_timestamp": "2027-06-16T16:30:00Z",
            "in_world_day_label": "Wednesday, June 16, 2027 - 4:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 days 5 hours 10 minutes",
            "calendar_check": "Advances monotonically +2d 5h 10m from Beat 306 (Mon Jun 14 11:20 AM) to Wed Jun 16 4:30 PM EDT.",
            "why_cut_here": "Sets up Thursday's NAIC showdown with O'Sullivan's razor-clever two-year grace-freeze trap aimed straight at Virginia's cautious actuary commissioner, met head-on by Julian Ferrara's unsentimental technical honesty.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "O'Sullivan wants Virginia and Harold Bellamy to accept a two-year blackout freeze while Mendez, Claire, and independent FSA Ferrara want clean immediate zero-PII floor adoption",
                    "what_if_they_fail": "Virginia flips on the 'reasonable runway' pitch, gutting NAIC's Model Floor through 2029",
                    "why_now": "Eighteen hours before the 50-state NAIC Plenary convenes Thursday at 10:30 AM",
                },
                "value_charge_flip": "pre_plenary_leverage: cautious_freeze_bait -> unsentimental_actuarial_counterpunch",
                "active_opposition_and_clock": "O'Sullivan's two-year Commercial Preemption Grace Freeze amendment pitched directly to undecided Virginia Commissioner Robert Dalton ahead of Thu June 17 10:30 AM.",
                "someone_behaves_badly": "O'Sullivan needles Julian Ferrara publicly as an actuary who only discovered religion after losing Moakley Courtroom Twelve.",
            },
            "core_problem": "Defeating a polite 'two-year implementation runway' designed specifically to seduce cautious state commissioners without turning Julian Ferrara into a sentimental convert.",
            "pressure_and_dilemma": "Accept realistic federalism (23+ commercial states keep sovereign opt-outs either way) while refusing to let the national model standard itself be hollowed out by a two-year blackout.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "firing", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Mendez refuses O'Sullivan's two-year grace freeze outright on Illinois authority."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire holds the Massachusetts empirical baseline cleanly without overreaching Virginia."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "active_latent", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel's $76,800 Shenandoah Valley 19-hour run destroys the technical excuse for a two-year runway."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "active_latent", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine finalizes Geneva/Frankfurt dossiers for Friday June 18."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora's 41.6M European restitution ledger stands filed ahead of Friday."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["O'Sullivan pitched a two-year grace freeze directly to Robert Dalton", "Julian Ferrara will speak independently tomorrow against the freeze citing page 261 while staying a commercial rival"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["How Dalton or North Carolina will vote during Thursday's roll call"],
                    "nested_tom": ["Konrad sees Ferrara respects clean math enough to refuse letting trade lobbyists weaponize a fake runway"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Shenandoah Valley ran MIT open code solo in 19 hours for $76,800", "O'Sullivan is pitching a two-year freeze to Robert Dalton"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Exact final NAIC vote tally before Thursday's roll call"],
                    "nested_tom": ["Ferrara knows Robert Dalton listens more closely to a commercial FSA than to Boston regulators"],
                },
                "npc_meredith_osullivan": {
                    "knows": ["24 states stand locked on Texas Safe Harbor", "Ferrara plans to oppose her two-year freeze tomorrow"],
                    "falsely_believes": ["Robert Dalton's cautious actuarial temperament will still favor a two-year grace period"],
                    "hides": ["Concern that Ferrara's independent commercial testimony neutralizes her carrier panic line"],
                    "must_not_know": ["That North Carolina is quietly watching Virginia's hospital numbers"],
                    "nested_tom": ["O'Sullivan believes Bellamy fears losing Virginia enough to compromise"],
                },
            },
            "cause_and_effect": "Beat 306 locked NAIC at 25-24 with Virginia undecided -> Because O'Sullivan tried to peel Virginia with a polite two-year grace freeze, Beat 307 brings independent commercial actuary Julian Ferrara straight into the open fight -> Thursday's Plenary becomes an unvarnished clash between real math and trade-secret delay.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Deliver an emotional apology and declare himself a convert to Claire Hargrove's crusade",
                    "original_chosen_reaction": "Reiterate coldly that Northstar keeps its $9M commercial contract and plans to beat Rachel Solis next quarter, while opposing a two-year blackout strictly as bad actuarial math",
                    "new_light_reframe": "Makes his Thursday testimony ten times more persuasive to cautious swing commissioners because zero sentimentality taints it",
                    "voice_fingerprint_check": "Crisp, unsentimental MIT FSA voice prioritizing clean competitive math over tribal loyalty.",
                },
                {
                    "character_id": "npc_meredith_osullivan",
                    "obvious_cliche_reaction": "Storm out angrily after Ferrara undercuts her",
                    "original_chosen_reaction": "Deliver one icy, accurate dig about losing Moakley and calmly remind everyone 24 states still stand behind Texas",
                    "new_light_reframe": "Keeps opposition razor-credible right into Thursday's roll call",
                    "voice_fingerprint_check": "Polished Chicago litigator poise weaponizing realistic federalist counts.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Still, unhurried observer poise behind his intact October 2028 six-foot rail.",
                    "whole_life_pressure": "Watching both sides of his printed NEUP book live out in real institutional daylight.",
                    "sensory_perceptions": {"sight": "Ferrara's uncropped hardcover resting neatly under green library lamps", "hearing": "Sharp quiet crackle between O'Sullivan and Ferrara", "touch_and_kinesthetics": "Cool stone windowsill beneath his folded coat", "smell": "Old bindings and warm June stone", "taste": "Plain water"},
                    "triggered_memories": ["Beat 245 inviting Ferrara's signed dissent straight into print"],
                    "emotions": {"surface_emotion": "austere calm attentiveness", "hidden_underlying_emotion": "deep quiet pride that printing both sides of the page created a rival honest enough to defend daylight"},
                    "needs": ["Keep his compliance line spotless through tomorrow's floor roll call"],
                    "intentions": "Sit quietly in the rear public gallery tomorrow morning beside Miriam.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; crisp ethnographic appreciation watching unforced integrity outlast lobbying.",
                    "whole_life_pressure": "Checking her Thursday evening transit schedule ahead of Friday's 8:00 AM Swiss Consulate bridge.",
                    "sensory_perceptions": {"sight": "Julian Ferrara standing straight as a rival, not a convert", "hearing": "Carla Mendez cutting down the two-year blackout cleanly", "touch_and_kinesthetics": "Warm pen held steady over her notebook", "smell": "June breeze and oak polish", "taste": "Cool water"},
                    "triggered_memories": ["Beat 282 watching Ferrara bury NHAA's cropped citation in Rayburn"],
                    "emotions": {"surface_emotion": "lucid quiet amusement", "hidden_underlying_emotion": "fierce admiration for a room where honest rivals still share one factual floor"},
                    "needs": ["Keep everyone rested tonight before back-to-back Thursday and Friday finals"],
                    "intentions": "Walk out into Copley evening beside Konrad once the room clears.",
                    "internal_monologue": "Printing Julian Ferrara's dissent beside Chapter Four is still paying dividends in daylight. Not one string tied to him, and he still hates bad math more than he hates losing.",
                },
                {
                    "character_id": "npc_carla_mendez",
                    "entity_type": "human",
                    "unconscious_effects": "trg_naic_bipartisan_floor_parity_lock locked sharp onto tomorrow's 50-state roll call.",
                    "whole_life_pressure": "Holding Michigan, Wisconsin, and her 25-state coalition firm overnight against NHAA dinner calls.",
                    "sensory_perceptions": {"sight": "O'Sullivan's slick two-page freeze amendment", "hearing": "Ferrara backing immediate daylight strictly on math", "touch_and_kinesthetics": "Fingers pressed firmly flat against oak", "smell": "Library dust and warm cedar", "taste": "Cold black coffee"},
                    "triggered_memories": ["Beat 295 Illinois holding 64-51 off Chicago's $82,100 audit"],
                    "emotions": {"surface_emotion": "flinty Midwest resolve", "hidden_underlying_emotion": "quiet relief that a commercial FSA just answered Dalton's biggest worry"},
                    "needs": ["Keep every one of her 25 states intact overnight and win Virginia cleanly on the floor"],
                    "intentions": "Put Cook County's $82,100 audit beside Shenandoah Valley's $76,800 tomorrow at 10:30 AM.",
                    "internal_monologue": "Two-year grace freeze is dead the second Robert Dalton hears Julian Ferrara call it a subsidy for thirteen-point-eight-percent ER spikes.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental MIT actuarial pride refusing to let trade lobbyists bend math into a blackout.",
                    "whole_life_pressure": "Finalizing Commonwealth Metro's Q3 transparent voluntary multi-comorbidity launch schedule.",
                    "sensory_perceptions": {"sight": "O'Sullivan's tight composure and Konrad sitting silently six feet back", "hearing": "Bellamy noting Dalton's twenty-two-year actuarial rigor", "touch_and_kinesthetics": "Clothbound spine of NEUP's book firm beneath his thumb", "smell": "Crisp book cloth and June air", "taste": "Clean dark espresso"},
                    "triggered_memories": ["Beat 247 signing his clean dissent without theatrics"],
                    "emotions": {"surface_emotion": "cool professional poise", "hidden_underlying_emotion": "genuine irritation at lobbyists treating actuaries like hired shields"},
                    "needs": ["Put uncropped arithmetic onto NAIC's 50-state floor tomorrow morning"],
                    "intentions": "Deliver five plain minutes of actuarial math at 10:40 AM tomorrow, then go back to beating Boston commercially.",
                    "internal_monologue": "Nineteen hours on free MIT code for seventy-six thousand eight hundred dollars. Nobody needs a two-year blackout to run a clean denominator.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_st_gallen_finma_restitution_rule primed for Friday's joint FINMA/BaFin hearing.",
                    "whole_life_pressure": "Coordinating evening pre-hearing verification between FINMA Chair Dr. Thomas Gerber and BaFin Director Katrin Neumann.",
                    "sensory_perceptions": {"sight": "Late Geneva dusk over Lake Geneva", "hearing": "Quiet chime confirming BaFin accepted Nora's 41.6M public-table appendix", "touch_and_kinesthetics": "Crisp blue Ministerial docket folder beneath her fingertips", "smell": "Evening lake breeze", "taste": "Plain herbal tea"},
                    "triggered_memories": ["Beat 186 winning Europe's 2027 Open Interface Charter eight to seven"],
                    "emotions": {"surface_emotion": "austere Swiss readiness", "hidden_underlying_emotion": "quiet confidence that Brandt's fine-only escape has run out of room"},
                    "needs": ["Enter v2.4-HR-138 and 41.6M borrower harm cleanly at 14:00 CET Friday"],
                    "intentions": "Finalize Bern/Frankfurt enforcement sequence tonight and monitor NAIC's Thursday outcome.",
                    "internal_monologue": "BaFin logged all forty-one-point-six million into Friday's docket. Two days to close both continents cleanly.",
                    "offscreen_activity": "Confirms joint Friday 14:00 CET enforcement docket alignment with FINMA Chair Dr. Thomas Gerber and BaFin Director Katrin Neumann.",
                },
            ],
        },
        "screenplay_beat": {"script": s307},
        "player_handoff": {
            "active_dilemma": "Tomorrow at 10:30 AM fifty sovereign states convene NAIC's Plenary locked at 25-24 with Virginia Commissioner Robert Dalton weighing O'Sullivan's two-year grace freeze against Rachel's solo proof and Julian Ferrara's uncropped page 261.",
            "prompt": "How do you take your silent seat behind the public gallery rail when NAIC's fifty-state Plenary opens Thursday morning?",
        },
    }))

    # =========================================================================
    # BEAT 308: Thu Jun 17, 2027 - 10:40 AM | Boston Public Hearing Hall | "The Fifty-State Floor"
    # =========================================================================
    p308 = (
        "Advancing eighteen hours and ten minutes into bright Thursday morning light at 10:40 AM, June "
        "seventeenth inside the packed oak-paneled Boston Public Hearing Hall hosting all fifty state "
        "delegations of the National Association of Insurance Commissioners, I keep my light coat folded "
        "neatly across my knees behind the rear wooden public gallery rail beside wholly trigger-free Dr. "
        "Miriam Hale with my intact October 2028 Bern censure slip flat inside my breast pocket (zero lobbying "
        "or insurance consulting spoken). Watching Texas's delegation and Meredith O'Sullivan press their "
        "Texas Commercial Safe Harbor substitute and two-year grace freeze straight onto undecided Virginia "
        "Commissioner Robert Dalton, I sit dead still as Illinois Director Carla Mendez, Pennsylvania "
        "Commissioner Harold Bellamy, Dr. Rachel Solis, Claire Hargrove, and independent commercial actuary "
        "Julian Ferrara, FSA put uncropped five-state arithmetic squarely onto the fifty-state floor."
    )
    s308 = "\n".join([
        "INT. BOSTON PUBLIC HEARING HALL - MORNING",
        "",
        "Fifty state placards line packed oak tiers under bright June light. Behind the rear rail sit Konrad and Dr. Miriam Hale as Virginia Commissioner Robert Dalton, fifty-eight, listens opposite O'Sullivan, Carla Mendez, Harold Bellamy, Claire, Martha Delgado, Rachel Solis, and Julian Ferrara. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_public_hearing_hall",
            magnitude=50,
            changes={
                "lighting": "bright_thursday_june_17_sunlight_across_fifty_state_plenary",
                "atmosphere": "high_stakes_naic_national_floor_showdown_on_25_to_24_knife_edge",
            },
            cause="All fifty NAIC state delegations convene Thursday June 17 for final floor debate",
        ),
        "",
        "MEREDITH O'SULLIVAN",
        "Commissioners, respect real American federalism today! Texas enacted commercial trade-secret safe harbor eighteen to thirteen on May twenty-seventh, and twenty-four sovereign states refuse to hand national commercial actuarial scoring to coastal patchwork mandates! Adopt our Texas Commercial Safe Harbor substitute, OR at minimum adopt our two-year implementation grace freeze so regional insurers adjust without triggering carrier exits across rural counties!",
        "",
        "DIRECTOR CARLA MENDEZ",
        "Save the coastal-patchwork scarecrow for television, Meredith! Illinois defeated that exact preemption bill sixty-four to fifty-one right behind Texas, strictly off Cook County West Side Medical Center running free MIT code for EIGHTY-TWO THOUSAND ONE HUNDRED DOLLARS! Nobody here is stripping Texas's sovereign state statute! We are deciding whether NAIC's national Model Floor stands for open zero-PII arithmetic or signs off on a two-year blackout!",
        "",
        "RACHEL SOLIS",
        "Five independent safety-net hospitals across four regions, zero individual patient HIPAA identifiers touched anywhere on earth: Baystate eighty-one thousand, Merrimack seventy-eight thousand, Houston seventy-nine thousand four hundred, Chicago eighty-two thousand one hundred, AND Virginia's own Shenandoah Valley Community Hospital CFO Marcus Boone running MIT-licensed version one-point-two completely solo in nineteen hours for SEVENTY-SIX THOUSAND EIGHT HUNDRED DOLLARS! Nobody needs a two-year blackout to run a nineteen-hour script! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "flinty_unbroken_counterpunch_resolve -> clear_eyed_national_floor_command",
                "knowledge_gained": "five_state_zero_pii_sub_85k_evidence_entered_cleanly_on_naic_plenary_record",
            },
            cause="Rachel enters all five independent hospital replication receipts onto NAIC's 50-state floor",
        ),
        "",
        "CLAIRE HARGROVE",
        "Paired right beside Chief Examiner Martha Delgado's certified Massachusetts Health Connector ledger: three hundred eighty thousand consenting working adults running clean zero-surcharge rates since May first with ZERO nine-to-twelve-percent small-group shock! Open denominators stabilize pools; hidden sixty-five-dollar shift-worker traps flood emergency rooms!",
        "",
        "Virginia Commissioner Robert Dalton taps his brass floor mic cleanly, fixing Julian Ferrara directly across the center aisle.",
        "",
        "COMMISSIONER ROBERT DALTON",
        "Thank you, Ms. Hargrove and Dr. Solis; Marcus Boone verified every cent of seventy-six thousand eight hundred Monday. One plain question for a fellow actuary before roll call: Mr. Ferrara, you still run Northstar's nine-million-dollar commercial stop-loss contract at Commonwealth Metro under open reporting. Does dropping NHAA's two-year grace freeze break honest commercial competition, yes or no?",
        "",
        "Julian Ferrara steps cleanly to the independent actuarial lectern, lifting his uncropped NEUP hardcover flat beside his brass mic.",
        "",
        "JULIAN FERRARA",
        "No, Commissioner Dalton, zero hesitation! Northstar is competing cleanly on transparent voluntary multi-comorbidity outreach right now without hiding one aggregate row! Turn to my own signed page two-sixty-one: punitive hidden copay walls drove a THIRTEEN-POINT-EIGHT-PERCENT shift-worker ER surge! A two-year blackout freeze does NOT protect honest actuaries; it subsidizes opaque vendors while hospitals pay the trauma bill! Defeat the freeze and lock zero-PII aggregate daylight today! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=25,
            changes={
                "social_relational": "delivered_decisive_unsentimental_fsa_floor_testimony_opposing_two_year_freeze",
            },
            cause="Ferrara answers Robert Dalton's actuarial question with blunt commercial candor",
        ),
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "Debate closed cleanly on all fifty desks! Clerk, sound the bell: first we vote down the two-year grace freeze, then call the fifty-state roll on the NAIC Model Zero-PII Aggregate Transparency Floor!",
    ])
    beats.append((p308, {
        "turn_metadata": {
            "beat_id": 308,
            "scene_title": "The Fifty-State Floor",
            "location_id": "loc_boston_public_hearing_hall",
            "in_world_timestamp": "2027-06-17T10:40:00Z",
            "in_world_day_label": "Thursday, June 17, 2027 - 10:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 10 minutes",
            "calendar_check": "Advances monotonically +18h 10m from Beat 307 (Wed Jun 16 4:30 PM) to Thu Jun 17 10:40 AM EDT.",
            "why_cut_here": "Brings the entire American regulatory arc (Seasons 2-5) to its full 50-state floor climax, cutting right as the clerk sounds the roll-call bell after Robert Dalton's direct actuarial question to Julian Ferrara.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Mendez, Bellamy, Claire, Rachel, and Ferrara want Virginia and hesitant delegations to reject O'Sullivan's two-year freeze and pass the Zero-PII Model Floor",
                    "what_if_they_fail": "O'Sullivan's Texas Safe Harbor or two-year grace freeze locks trade secrecy onto national insurance templates through 2029",
                    "why_now": "Live NAIC 50-state Plenary roll-call bell on Thursday, June 17, 2027",
                },
                "value_charge_flip": "virginia_deciding_chair: cautious_undecided_skeptic -> directly_answered_by_fellow_commercial_fsa",
                "active_opposition_and_clock": "O'Sullivan and 24 Texas Safe Harbor delegations pressing the two-year freeze seconds before NAIC's binding 50-state roll call.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Answering a 22-year Virginia actuary commissioner's real commercial solvency question without coastal hubris or sentimental slogans.",
            "pressure_and_dilemma": "Win a real national model floor honestly while acknowledging that sovereign commercial states will still retain their own statutory choices.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "firing", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Mendez anchors Midwest credibility cleanly beside Harold Bellamy on the 50-state floor."},
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "firing", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Rachel places all five independent sub-$85k zero-PII runs ($76.8k-$82.1k) onto the national record."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "firing", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Claire pairs Massachusetts's 380,000-adult zero-shock May 1 rates with open denominators."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "active_latent", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine monitors from Geneva ahead of tomorrow's 8:00 AM Eastern FINMA/BaFin hearing."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora sits ready for tomorrow's European enforcement climax."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["All five sub-$85k zero-PII runs and Ferrara's uncropped page 261 are squarely on the 50-state floor", "Dalton asked Ferrara directly and received an unqualified No"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Exact final roll-call tally until the clerk calls all 50 states"],
                    "nested_tom": ["Konrad sees Robert Dalton's question was the exact pragmatic test of whether open rules survive real commercial competition"],
                },
                "npc_carla_mendez": {
                    "knows": ["25 Daylight states are holding firm", "Ferrara just answered Dalton's core solvency doubt"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Whether North Carolina will follow Virginia on the roll call"],
                    "nested_tom": ["Carla believes Virginia is now ready to reject the two-year freeze cleanly"],
                },
                "npc_julian_ferrara": {
                    "knows": ["He just answered Dalton cleanly without surrendering Northstar's commercial independence"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Exact final vote margin"],
                    "nested_tom": ["Ferrara knows Dalton respected that he did not pretend to join Massachusetts's choir"],
                },
            },
            "cause_and_effect": "Beat 307 set up O'Sullivan's two-year grace-freeze ambush -> Because five solo sub-$85k runs and Julian Ferrara's unsentimental commercial honesty directly answered Virginia Commissioner Robert Dalton's core question, Beat 308 brings all 50 states straight to the roll-call bell -> National vote now drops in Beat 309.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Make a sweeping speech about corporate greed and moral redemption",
                    "original_chosen_reaction": "Give a crisp commercial actuary's answer defending clean competition and opposing hidden 13.8% ER spikes as lazy math",
                    "new_light_reframe": "Proves Beat 245's decision to print both sides of the page directly shaped the national insurance floor",
                    "voice_fingerprint_check": "Terse, unsentimental MIT FSA precision zero rhetoric.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Attack Texas voters or Senator Dale Whitaker personally",
                    "original_chosen_reaction": "Recite all five hospital receipts ($81k, $78k, $79.4k, $82.1k, $76.8k) cold and kill the two-year runway with 'a nineteen-hour script'",
                    "new_light_reframe": "Elevates quiet public-service engineering into national policy authority",
                    "voice_fingerprint_check": "Clean, understated quantitative craft letting verified decimals do the killing.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete stillness behind the wooden public gallery rail honoring his intact October 2028 Bern censure.",
                    "whole_life_pressure": "Watching his published book's printed dissent carry the exact commercial authority that seals the national floor.",
                    "sensory_perceptions": {"sight": "Fifty state placards gleaming beneath oak lamps", "hearing": "Ferrara's crisp voice answering Robert Dalton across the aisle", "touch_and_kinesthetics": "Miriam's warm shoulder resting lightly beside his sleeve", "smell": "Polished oak and warm crowded air", "taste": "Dry plain coffee"},
                    "triggered_memories": ["Beat 220 offering to print Julian Ferrara's signed dissent beside Chapter Four"],
                    "emotions": {"surface_emotion": "grave silent poise", "hidden_underlying_emotion": "profound quiet marvel seeing unrigged truth work wholly without him touching the podium"},
                    "needs": ["Witness the 50-state roll call cleanly from behind the public rail"],
                    "intentions": "Remain silent beside Miriam as the clerk calls the 50 states.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, unhurried steadiness watching five seasons of open denominators culminate.",
                    "whole_life_pressure": "Tomorrow morning at 8:00 AM Kendall Square Consulate brings Europe's final gavel.",
                    "sensory_perceptions": {"sight": "Rachel Solis's composed posture beside Claire and Carla Mendez", "hearing": "The clerk's brass roll-call bell chiming across the hall", "touch_and_kinesthetics": "Warm fingertips resting lightly beside Konrad's coat cuff", "smell": "Warm oak and summer air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 158 reclaiming the remaining ten percent under Senate oath"],
                    "emotions": {"surface_emotion": "calm luminous focus", "hidden_underlying_emotion": "fierce pride seeing ordinary public craft outlast every lobbyist"},
                    "needs": ["Watch the roll call land cleanly without losing composure"],
                    "intentions": "Stay beside Konrad through the vote, then prep cleanly for tomorrow's Swiss Consulate bridge.",
                    "internal_monologue": "Nineteen hours on free MIT code, five safety-net hospitals, and an MIT actuary refusing to let bad math hide behind a grace freeze. Count the states.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard peaking at full open-craft clarity.",
                    "whole_life_pressure": "Remembering her Somerville mother's mortgage back in November when Meridian froze her badge.",
                    "sensory_perceptions": {"sight": "Robert Dalton nodding once over Marcus Boone's $76,800 sheet", "hearing": "Bellamy closing debate cleanly", "touch_and_kinesthetics": "Steady hands resting flat on her MIT verification binder", "smell": "Paper and polished wood", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 74 refusing to smooth a 14% cliff out of her Q3 residual table"],
                    "emotions": {"surface_emotion": "crisp empirical steel", "hidden_underlying_emotion": "deep quiet awe seeing a first-generation quant's code cross all fifty desks"},
                    "needs": ["Hear the final roll call lock open zero-PII denominators nationwide"],
                    "intentions": "Listen steadily as the clerk calls every state.",
                    "internal_monologue": "From one SHA-256 checksum in a Back Bay stairwell to fifty states voting on free MIT code. Whatever the margin is, nobody can erase that math.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact reaching its decisive floor moment.",
                    "whole_life_pressure": "Zero regret over six years of liquidated Meridian equity watching national rate daylight hold.",
                    "sensory_perceptions": {"sight": "Martha Delgado's calm nod beside Harold Bellamy", "hearing": "The clerk beginning the alphabetical roll", "touch_and_kinesthetics": "Pen capped neat atop Massachusetts's May 1 ledger", "smell": "Warm wood and sunlit glass", "taste": "Cool water"},
                    "triggered_memories": ["Beat 113 walking out of Suffolk Superior Court a free woman with $600 in checking"],
                    "emotions": {"surface_emotion": "steady litigator poise", "hidden_underlying_emotion": "deep fulfilled peace knowing the fight was worth every dollar she left behind"},
                    "needs": ["See the two-year freeze defeated and the Zero-PII Model Floor carried cleanly"],
                    "intentions": "Track all fifty delegations quietly alongside Carla Mendez.",
                    "internal_monologue": "Two years ago I was defending trade-secret firewalls in Back Bay. Today fifty states decide on zero-PII daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, watchful Vermont steadiness keeping Montpelier's public archive desk open.",
                    "whole_life_pressure": "Watching NAIC's public C-SPAN-style civic stream while double-checking Friday's Swiss BaFin citations.",
                    "sensory_perceptions": {"sight": "Live Boston Hearing Hall feed on Montpelier's library terminal", "hearing": "Quiet summer breeze outside open municipal windows", "touch_and_kinesthetics": "Warm tea mug held beside his worn fountain pen", "smell": "Old cedar shelves and ginger tea", "taste": "Hot ginger tea"},
                    "triggered_memories": ["Beat 271 watching Miriam earn her doctorate on Alder Ridge"],
                    "emotions": {"surface_emotion": "dry serene vigilance", "hidden_underlying_emotion": "deep paternal pride watching the entire circle stand tall"},
                    "needs": ["Hear the NAIC roll call close cleanly so full focus swings to Europe tomorrow"],
                    "intentions": "Log the final NAIC vote onto Montpelier's public open-methods archive immediately.",
                    "internal_monologue": "Ferrara just gave Virginia the cleanest five minutes of commercial candor I have heard in twenty years. Ring the bell.",
                    "offscreen_activity": "Follows NAIC's live public stream from Montpelier Public Reading Room while preparing tomorrow's FINMA/BaFin citations.",
                },
            ],
        },
        "screenplay_beat": {"script": s308},
        "player_handoff": {
            "active_dilemma": "The NAIC clerk calls all fifty states on both O'Sullivan's two-year grace freeze and the binding Model Zero-PII Aggregate Transparency Floor.",
            "prompt": "Hold your silent seat behind the public gallery rail as the fifty-state roll call reaches Virginia and closes.",
        },
    }))

    return beats


def build_beats_309_to_312() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 309-312 (Thu Jun 17 noon -> Fri Jun 18 morning, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 309: Thu Jun 17, 2027 - 12:15 PM | Boston Public Hearing Hall | "Twenty-Seven to Twenty-Three"
    # =========================================================================
    p309 = (
        "Holding completely motionless behind the wooden public gallery rail beside wholly trigger-free "
        "Dr. Miriam Hale through ninety-five taut minutes of roll-call tabulation to 12:15 PM Thursday, "
        "June seventeenth with my intact October 2028 Bern censure slip flat inside my breast pocket (zero "
        "lobbying or insurance consulting spoken), I watch the fifty-state clerk defeat O'Sullivan's two-year "
        "grace freeze cleanly and reach Virginia Commissioner Robert Dalton at twenty-five to twenty-four. "
        "Observing with quiet, unsentimental realism as Virginia and North Carolina carry the NAIC Model "
        "Zero-PII Aggregate Transparency Floor twenty-seven to twenty-three while Texas and twenty-two "
        "commercial-bloc states retain their sovereign state opt-outs, I witness all three American "
        "regulatory commitments close cleanly in daylight as our gaze turns toward Geneva and Bern tomorrow morning."
    )
    s309 = "\n".join([
        "INT. BOSTON PUBLIC HEARING HALL - AFTERNOON",
        "",
        "Complete hush holds fifty oak tiers at TWENTY-FIVE AYES, TWENTY-THREE NAYS after O'Sullivan's two-year freeze falls cleanly. Behind the public gallery rail, Konrad rests his coat steady beside Dr. Miriam Hale as Virginia Commissioner Robert Dalton rises calmly beside his microphone.",
        "",
        "NAIC ROLL-CALL CLERK",
        "Commonwealth of Virginia? State of North Carolina?",
        "",
        "COMMISSIONER ROBERT DALTON",
        "Nineteen hours on free MIT code, seventy-six thousand eight hundred dollars verified solo by Shenandoah Valley, and an honest commercial actuary confirming daylight beats a thirteen-point-eight-percent trauma spike. Virginia votes AYE on the Model Zero-PII Aggregate Transparency Floor! And North Carolina just signaled me they follow Shenandoah's math cleanly: North Carolina votes AYE!",
        "",
        "COMMISSIONER HAROLD BELLAMY",
        "On the final fifty-state roll call: TWENTY-SEVEN AYES, TWENTY-THREE NAYS! The Texas Commercial Safe Harbor substitute fails, and the National Association of Insurance Commissioners formally ADOPTS the binding Model Zero-PII Aggregate Transparency Floor backed by sub-eighty-five-thousand-dollar open-source denominator auditing! Let our record honor real American federalism too: Texas's enacted May twenty-seventh statute and twenty-two commercial-bloc states retain their full sovereign legislative opt-outs, while the national NAIC standard locks cleanly into daylight! Gavel down!",
        "",
        "The walnut gavel cracks once. Carla Mendez, Rachel Solis, and Claire Hargrove close their binders cleanly across oak. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_auditor_replication_standard",
            trigger_id="trg_open_auditor_replication_standard",
            targets=["npc_rachel_solis"],
            magnitude=100,
            changes={"activation_status": "active -> expired", "intensity_level": "settled_across_texas_illinois_and_naic_june_17_plenary"},
            cause="Rachel Solis's MIT-licensed <$85k zero-PII open replication toolkit resolved Texas, Illinois, and NAIC June 17 Plenary in full daylight",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_naic_bipartisan_floor_parity_lock",
            trigger_id="trg_naic_bipartisan_floor_parity_lock",
            targets=["npc_carla_mendez"],
            magnitude=100,
            changes={"activation_status": "active -> expired", "intensity_level": "naic_june_17_roll_call_adopted_27_to_23"},
            cause="Director Carla Mendez co-anchored NAIC's June 17 Plenary 27-23 adoption of the binding Zero-PII Model Transparency Floor",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_national_open_actuarial_compact",
            trigger_id="trg_national_open_actuarial_compact",
            targets=["npc_claire_hargrove"],
            magnitude=100,
            changes={"activation_status": "active -> expired", "intensity_level": "preemption_defeated_and_bound_to_naic_zero_pii_floor"},
            cause="Claire Hargrove anchored Massachusetts's zero-PII daylight benchmark from Suffolk through Congress and NAIC's 27-23 national model floor",
        ),
        "",
        "DIRECTOR CARLA MENDEZ",
        "Twenty-seven to twenty-three, zero HIPAA identifiers touched, and five safety-net hospitals running free code under eighty-five thousand! My Illinois parity pledge stands fulfilled and retired in full daylight, Harold and Claire! Now go crush Europe's fine-only stunt tomorrow morning!",
        "",
        "RACHEL SOLIS",
        "Open-denominator-audit version one-point-two just crossed twenty-seven states' model code, zero vendor lock-in, and zero Massachusetts consulting crossing Konrad's October 2028 rail! My open-auditor replication mandate closes out clean!",
        "",
        "Across the aisle, Meredith O'Sullivan snaps her leather portfolio shut with cool, unruffled Chicago poise beside Julian Ferrara.",
        "",
        "MEREDITH O'SULLIVAN",
        "Honest margin, Ms. Hargrove and Director Mendez: twenty-seven to twenty-three means twenty-three sovereign states still write their own commercial statutes next winter, starting with Texas! Well fought on open ground; see you in statehouses come January.",
        "",
        "JULIAN FERRARA",
        "Clean national floor, Dr. Solis. Next quarter Northstar puts transparent voluntary multi-comorbidity outreach head-to-head against Worcester in daylight, and I expect to win by two points! Good afternoon, everyone.",
        "",
        "CLAIRE HARGROVE",
        "Compete cleanly, Julian, and fair warning accepted, Meredith! Our national open-actuarial compact stands fulfilled and retired right here at twenty-seven to twenty-three! Take a quiet evening in Cambridge, Konrad, Miriam, and Nora: tomorrow at eight AM sharp, FINMA and German BaFin settle Europe's final ledger!",
    ])
    beats.append((p309, {
        "turn_metadata": {
            "beat_id": 309,
            "scene_title": "Twenty-Seven to Twenty-Three",
            "location_id": "loc_boston_public_hearing_hall",
            "in_world_timestamp": "2027-06-17T12:15:00Z",
            "in_world_day_label": "Thursday, June 17, 2027 - 12:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 308 (Thu Jun 17 10:40 AM) to Thu Jun 17 12:15 PM EDT.",
            "why_cut_here": "Delivers an earned, razor-realistic 27-23 NAIC victory preserving Texas's real May 27 statute and 22 commercial states' sovereign opt-outs, retiring all 3 American regulatory triggers cleanly on-screen before pivoting straight to Europe's June 18 climax.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Daylight coalition wants Virginia and a real national majority on NAIC's roll call without sacrificing federalist honesty",
                    "what_if_they_fail": "O'Sullivan captures NAIC's model standard with Texas Safe Harbor",
                    "why_now": "Final NAIC 50-state Plenary roll call at 12:15 PM Thursday, June 17, 2027",
                },
                "value_charge_flip": "national_insurance_standard: deadlocked_25_to_24 -> adopted_27_to_23_with_23_sovereign_opt_outs_honored",
                "active_opposition_and_clock": "O'Sullivan's 23-state commercial bloc preserving Texas's law for next winter + FINMA/BaFin's Friday 8:00 AM Eastern enforcement hearing twenty hours away.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning a real 27-23 national model floor cleanly while respecting that 23 sovereign states genuinely still hold opposing commercial laws.",
            "pressure_and_dilemma": "Close out three seasons of American regulatory battle cleanly without gloating, then pivot straight into Europe's binding FINMA/BaFin restitution showdown tomorrow morning.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_open_auditor_replication_standard", "status": "expired_explicitly", "targets": ["npc_rachel_solis"], "interaction_or_collision": "Cleanly retired after Texas, Illinois, and NAIC June 17 Plenary settled in full daylight off five sub-$85k zero-PII runs."},
                {"trigger_id": "trg_naic_bipartisan_floor_parity_lock", "status": "expired_explicitly", "targets": ["npc_carla_mendez"], "interaction_or_collision": "Cleanly retired upon NAIC June 17 Plenary casting its final 27-23 roll-call vote adopting the Zero-PII Model Floor."},
                {"trigger_id": "trg_national_open_actuarial_compact", "status": "expired_explicitly", "targets": ["npc_claire_hargrove"], "interaction_or_collision": "Cleanly retired as federal preemption was pulled and NAIC bound its national model standard to zero-PII aggregate daylight."},
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "active_latent", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Twenty hours remain until Friday 8:00 AM Eastern FINMA/BaFin binding enforcement hearing."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Nora prepares final Bern 2028 archive daylight closure alongside Sabine tomorrow morning."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["NAIC adopted the Zero-PII Model Floor 27-23 with Virginia and North Carolina voting Aye", "Texas and 22 states keep sovereign opt-outs", "Ferrara plans to compete openly next quarter"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What fallback concession Dieter Brandt will try tomorrow at FINMA/BaFin"],
                    "nested_tom": ["Konrad sees both O'Sullivan and Ferrara leave the hall as honest real-world opponents rather than defeated caricatures"],
                },
                "npc_claire_hargrove": {
                    "knows": ["All three American compact triggers are now cleanly fulfilled and retired", "23 states remain commercial opt-out terrain"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Tomorrow's exact FINMA/BaFin monetary restitution figure"],
                    "nested_tom": ["Claire respects O'Sullivan's realistic warning about next winter's statehouse fights"],
                },
                "npc_rachel_solis": {
                    "knows": ["MIT-licensed open-denominator-audit v1.2 is now national NAIC template across 27 states"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Northstar's exact Q3 voluntary multi-comorbidity margin"],
                    "nested_tom": ["Rachel welcomes honest open competition against Julian Ferrara next quarter"],
                },
            },
            "cause_and_effect": "Beat 308 put five sub-$85k runs and Ferrara's uncropped page 261 directly before Robert Dalton -> Because Virginia and North Carolina voted Aye, Beat 309 adopts NAIC's Model Zero-PII Floor 27-23 cleanly retiring all three American triggers -> Only Europe's June 18 FINMA/BaFin enforcement hearing remains.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_meredith_osullivan",
                    "obvious_cliche_reaction": "Curse Claire Hargrove and swear dramatic personal revenge",
                    "original_chosen_reaction": "Acknowledge the 27-23 margin coolly and note that 23 sovereign states still write their own commercial laws starting with Texas",
                    "new_light_reframe": "Locks in razor-realistic American federalism instead of a cartoonish 50-0 sweep",
                    "voice_fingerprint_check": "Unsentimental Chicago trade-counsel realism.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Join Claire's public audit board in a sentimental handshake",
                    "original_chosen_reaction": "Tell Rachel Solis cleanly that Northstar plans to beat Worcester by two points next quarter under open rules",
                    "new_light_reframe": "Proves open denominators enable real market competition rather than destroying it",
                    "voice_fingerprint_check": "Competitive, crisp MIT FSA voice with zero sentimentality.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded fullness behind the gallery rail watching three seasons of American work settle cleanly without a single shortcut.",
                    "whole_life_pressure": "One final European morning left at 8:00 AM tomorrow before summer returns to Vermont.",
                    "sensory_perceptions": {"sight": "Rachel and Claire closing their binders while Ferrara nods cleanly to O'Sullivan", "hearing": "Bellamy's gavel echoing across oak", "touch_and_kinesthetics": "Intact October 2028 Bern slip flat inside his breast pocket", "smell": "Warm oak and June air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 68 first drawing the fourteen-percent opt-out cliff in Montpelier"],
                    "emotions": {"surface_emotion": "austere quiet peace", "hidden_underlying_emotion": "deep gratitude that real daylight never required rigging a single human being"},
                    "needs": ["Walk back across the Charles beside Miriam and rest cleanly before Friday 8:00 AM"],
                    "intentions": "Step out into Boston sun with Miriam once the hall clears.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, quiet pride seeing five seasons of honest math hold across 27 states.",
                    "whole_life_pressure": "Ten weeks left until September 1 Basel/Geneva; tomorrow morning finishes Europe's half.",
                    "sensory_perceptions": {"sight": "Carla Mendez clasping Harold Bellamy's hand across oak", "hearing": "Ferrara promising to compete cleanly by two points next quarter", "touch_and_kinesthetics": "Warm light across her shoulders in the gallery", "smell": "Sun-warmed wood", "taste": "Clear water"},
                    "triggered_memories": ["Beat 192 telling Konrad ninety percent is gravity and good thing they proved where to put their feet"],
                    "emotions": {"surface_emotion": "warm luminous calm", "hidden_underlying_emotion": "fierce quiet joy watching honest rivals share one daylight standard"},
                    "needs": ["Share one unhurried quiet evening in Cambridge with Konrad before Friday morning"],
                    "intentions": "Take the Red Line back across the river with Konrad cleanly.",
                    "internal_monologue": "Twenty-seven to twenty-three, Texas keeping its own statute honestly, and Julian Ferrara planning to out-compete Boston in plain daylight. That is what a real world looks like.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_national_open_actuarial_compact cleanly retired into fulfilled peace.",
                    "whole_life_pressure": "Returning to State Street Monday to keep four Massachusetts utility cities and 380,000 health plans spotless.",
                    "sensory_perceptions": {"sight": "Rachel Solis's quiet smile beside Martha Delgado", "hearing": "O'Sullivan's realistic farewell about next winter's statehouses", "touch_and_kinesthetics": "Smooth leather binder clasp snapping shut", "smell": "Polished oak", "taste": "Clean coffee"},
                    "triggered_memories": ["Beat 94 walking away from two million in Meridian equity rather than hide voucher ZB-419"],
                    "emotions": {"surface_emotion": "composed fulfilled resolve", "hidden_underlying_emotion": "deep bone-level relief that every sacrifice in Season 2 through 5 paid off in daylight"},
                    "needs": ["Celebrate cleanly with Rachel and Martha tonight and cheer Europe tomorrow"],
                    "intentions": "Take Rachel, Martha, Carla, and Harold out for an honest Boston lunch.",
                    "internal_monologue": "Six years of Meridian equity gone, a smaller apartment, and twenty-seven states adopting zero-PII daylight. Best trade I ever made.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_auditor_replication_standard cleanly retired into quiet, unshakeable craftsman pride.",
                    "whole_life_pressure": "Calling her mother in Somerville tonight to tell her the code she refused to smooth is now national model law.",
                    "sensory_perceptions": {"sight": "Ferrara nodding straight at her across the aisle", "hearing": "Bellamy reading twenty-seven to twenty-three onto the national record", "touch_and_kinesthetics": "Steady relaxed fingers resting flat on oak", "smell": "June breeze through open hall vents", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 78 locking her first zero-PII SHA-256 checksum inside Sarah Alvarez's office"],
                    "emotions": {"surface_emotion": "quiet radiant poise", "hidden_underlying_emotion": "deep pride welcoming honest commercial competition next quarter"},
                    "needs": ["Call her mother tonight and celebrate cleanly with Claire and Martha"],
                    "intentions": "Tag v1.2 stable on the open repository tonight and celebrate with State Street.",
                    "internal_monologue": "Bring on next quarter, Julian. Every decimal in daylight, may the cleaner outreach win.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_st_gallen_finma_restitution_rule fully charged for tomorrow's 14:00 CET joint FINMA/BaFin hearing.",
                    "whole_life_pressure": "Final night review of build hash v2.4-HR-138 and Nora's 41.6M restitution methodology.",
                    "sensory_perceptions": {"sight": "News alert flashing NAIC 27-23 across her Geneva screen", "hearing": "Evening tram humming along Rue du Rhone", "touch_and_kinesthetics": "Crisp silver fountain pen tapping her enforcement brief", "smell": "Evening rain off the lake", "taste": "Crisp mineral water"},
                    "triggered_memories": ["Beat 300 vowing Brandt would not buy a fine-only receipt out of petty cash"],
                    "emotions": {"surface_emotion": "austere pleased focus", "hidden_underlying_emotion": "sharp anticipation for tomorrow's binding European hearing"},
                    "needs": ["Secure mandatory open-portal remediation and consumer restitution tomorrow at 14:00 CET"],
                    "intentions": "Enter tomorrow's FINMA/BaFin chamber carrying both St. Gallen's order and NAIC's 27-23 momentum.",
                    "internal_monologue": "America locked twenty-seven to twenty-three in daylight. Tomorrow at fourteen-hundred, Europe closes Helvetia-Rhein's last dark door.",
                    "offscreen_activity": "Logs NAIC's 27-23 vote as background comparative context and locks her final Friday enforcement brief for FINMA and BaFin.",
                },
            ],
        },
        "screenplay_beat": {"script": s309},
        "player_handoff": {
            "active_dilemma": "All three American triggers are cleanly retired after NAIC's 27-23 floor adoption, leaving one final night in Cambridge before tomorrow's 8:00 AM FINMA/BaFin European enforcement hearing.",
            "prompt": "How do you spend this quiet Thursday evening in Cambridge beside Miriam before Europe's final morning?",
        },
    }))

    # =========================================================================
    # BEAT 310: Thu Jun 17, 2027 - 9:40 PM | Cambridge Guesthouse Room | "One Ocean Left"
    # =========================================================================
    p310 = (
        "Advancing nine hours and twenty-five minutes across the Charles River into a warm, rain-washed "
        "Thursday night at 9:40 PM, June seventeenth inside our quiet top-floor Cambridge guesthouse room "
        "ten hours before FINMA and German BaFin open Europe's final enforcement session, I set the folded "
        "twenty-seven-to-twenty-three NAIC roll-call sheet beside NEUP's clothbound hardcover, Beat Sixteen's "
        "creased white index card, and my intact October 2028 Bern censure slip (sixteen and a half honest "
        "months still untouched, zero early commutation sought). Telling wholly trigger-free Dr. Miriam Hale "
        "softly that watching five seasons of American courtrooms close cleanly with Julian Ferrara competing "
        "in daylight left me quieter than I have felt in years, I click the reading desk dark and gather her "
        "unhurriedly into my arms under the amber lamp."
    )
    s310 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "June rain whispers softly across brick-framed dormer glass. Amber bedside light warms the folded 27-23 NAIC print beside NEUP's hardcover, Beat Sixteen's creased white card, and Konrad's intact Bern slip as Miriam sets her shoes neatly by the chair and steps smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "warm_thursday_june_17_amber_lamp_beside_rain_cooled_dormer",
                "atmosphere": "hushed_unarmored_intimacy_between_naic_victory_and_europes_final_morning",
            },
            cause="Konrad and Miriam share a quiet Cambridge night after NAIC 27-23 before Friday's FINMA/BaFin finale",
        ),
        "",
        "MIRIAM",
        "Twenty-seven to twenty-three, Texas keeping its own statute honestly, Rachel's free MIT code crossing half a country, and Julian Ferrara shaking her hand like a rival planning to beat her fair and square next quarter. And look right there on that cedar stand beside the roll-call sheet: your intact October 2028 Bern slip still sitting untouched without one favor asked or one corner cut.",
        "Ten hours from now Dr. Sabine Hofstetter and Nora walk into Kendall Square Consulate to close Europe's last door, and then we drive north to Vermont for our final ten summer weeks before salt water begins. Tonight, though, neither Boston nor Bern has a chair inside this room. Come close to me right here under the warm lamp, Konrad, and let me unfasten these light linen buttons myself.",
        "",
        "She slides warm palms inside his open collar, rising onto her toes to kiss his mouth slowly and deeply as his hands settle steadily along her waist. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "calm_luminous_focus -> deeply_present_unarmored_tenderness",
                "physiological": "warm_steady_pulse_and_soft_unhurried_breath_against_konrads_lips",
            },
            cause="Wholly trigger-free Miriam meets Konrad in deep unhurried adult closeness after NAIC 27-23",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your mouth linger warm across mine before you trace gently along the curve of my jaw and down the quiet hollow of my throat. Slide this soft shirt cleanly off your shoulders so my palms can rest flush against the warmth of your chest while summer rain cools Mass Ave outside.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Slip both warm hands smoothly beneath the soft cotton along my waist and ribs and draw me all the way against you.",
        "",
        "Folded linen rests across the painted chair as they sink together onto the heavy quilt in golden lamplight. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "austere_quiet_peace -> deeply_anchored_unarmored_warmth",
            },
            cause="Konrad meets Miriam completely free of distance or unfinished scores on the eve of Europe's final morning",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this June night. Eight full months from two secret coffees on a rainy ridge, and every single hour between us stays wholly free, wholly awake, and wholly unbought. Hold me close against you, kiss me slowly, and let morning find us ready for Bern.",
    ])
    beats.append((p310, {
        "turn_metadata": {
            "beat_id": 310,
            "scene_title": "One Ocean Left",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-06-17T21:40:00Z",
            "in_world_day_label": "Thursday, June 17, 2027 - 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 25 minutes",
            "calendar_check": "Advances monotonically +9h 25m from Beat 309 (Thu Jun 17 12:15 PM) to Thu Jun 17 9:40 PM EDT.",
            "why_cut_here": "Provides an earned HBO contrast breath of unarmored consensual adult intimacy between Thursday's NAIC 27-23 victory and Friday's 8:00 AM FINMA/BaFin European climax.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want complete, unhurried emotional and physical presence after closing the American arc before Europe's final morning",
                    "what_if_they_fail": "Letting transatlantic fatigue crowd out their last shared Cambridge evening",
                    "why_now": "Night between June 17 NAIC 27-23 and June 18 FINMA/BaFin enforcement hearing",
                },
                "value_charge_flip": "post_climax_tension: spent_hallway_adrenaline -> unarmored_present_warmth",
                "active_opposition_and_clock": "Ten hours until Friday 8:00 AM Eastern (14:00 CET) FINMA/BaFin binding enforcement hearing on Helvetia-Rhein.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding quiet, unhurried tenderness inside one night while Europe's final gavel waits ten hours away.",
            "pressure_and_dilemma": "Rest completely inside tonight without borrowing tomorrow's morning or shrinking September's approaching Atlantic countdown.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "active_latent", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Primed for Friday 8:00 AM Eastern / 14:00 CET joint FINMA/BaFin hearing."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "active_latent", "targets": ["npc_nora"], "interaction_or_collision": "Primed for Bern Docket 2028-09 final closure in full daylight tomorrow morning."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["NAIC passed 27-23 cleanly retiring all three American triggers", "FINMA/BaFin opens at 8:00 AM Eastern tomorrow"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Dieter Brandt's exact final fallback offer tomorrow"],
                    "nested_tom": ["Konrad knows Miriam is fully present with zero unspoken armor"],
                },
                "npc_miriam": {
                    "knows": ["Three American triggers closed cleanly today", "Ten weeks remain in Vermont after tomorrow's Swiss session"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["FINMA/BaFin's final restitution order figure"],
                    "nested_tom": ["Miriam knows Konrad honors October 2028 without a single silent grudge"],
                },
            },
            "cause_and_effect": "Beat 309 closed the American NAIC arc 27-23 -> Because both adults earned a real breath before Europe's morning gavel, Beat 310 grounds them completely in unarmored mutual presence -> Clean fade-to-black launches Friday 7:55 AM at Kendall Square Consulate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Spend the whole evening anxiously strategizing over Nora's 41.6M European tables",
                    "original_chosen_reaction": "Leave both Boston and Bern outside the door cleanly and claim the night in unhurried adult warmth",
                    "new_light_reframe": "Maintains 50/50 soft-erotic adult pacing paired cleanly with Beat 311's crisp morning fade-to-black",
                    "voice_fingerprint_check": "Warm, direct, wholly unconditioned adult voice echoing Beat 16's card.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deeply settled, unarmored physical presence completely free of old Zurich watchfulness.",
                    "whole_life_pressure": "Early 7:15 AM walk to Kendall Square Swiss Consulate tomorrow morning.",
                    "sensory_perceptions": {"sight": "Warm amber light over Miriam's face and the folded 27-23 print", "hearing": "Soft June rain tapping dormer glass", "touch_and_kinesthetics": "Warmth of her palms along his chest and lips warm on his", "smell": "Rain-cooled brick and warm linen", "taste": "Warm skin and clean tea"},
                    "triggered_memories": ["Beat 301 packing three cartons beside her finished Basel syllabus"],
                    "emotions": {"surface_emotion": "quiet unhurried tenderness", "hidden_underlying_emotion": "profound love wholly unentangled from control"},
                    "needs": ["Hold Miriam close through the night before Europe's final gavel"],
                    "intentions": "Be wholly present beside her until dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, unhurried physical closeness with zero hidden strings.",
                    "whole_life_pressure": "Ten summer weeks left in Vermont once tomorrow morning's Swiss session closes.",
                    "sensory_perceptions": {"sight": "Konrad's calm eyes completely stripped of armor in warm lamp glow", "hearing": "Rain murmuring past open dormer eaves", "touch_and_kinesthetics": "His steady warm hands curving firmly along her waist and spine", "smell": "Clean cotton and summer rain", "taste": "Warm lips"},
                    "triggered_memories": ["Beat 16 writing No parlor tricks, no scores kept, still choosing the room"],
                    "emotions": {"surface_emotion": "warm unhurried longing", "hidden_underlying_emotion": "deep certainty that thirteen months of ocean will never break what sits here"},
                    "needs": ["Hold Konrad completely present through tonight's quiet rain"],
                    "intentions": "Rest flush beside him until Friday morning.",
                    "internal_monologue": "Three American fights settled in daylight, one European room left at eight o'clock, and not one shadow between our hands tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule sharply focused on tomorrow's 8:00 AM Consulate bridge.",
                    "whole_life_pressure": "Final audit check on Austrian FMA and German BaFin cohort numbers before sleeping five hours.",
                    "sensory_perceptions": {"sight": "41.6M summary tables printed clean beside her Cambridge desk lamp", "hearing": "Quiet rain on Harvard Street", "touch_and_kinesthetics": "Cool aluminum trackpad beneath her fingers", "smell": "Cold espresso", "taste": "Plain mint tea"},
                    "triggered_memories": ["Beat 287 watching Baumann lay build hash v2.4-HR-138 onto Bern's screen"],
                    "emotions": {"surface_emotion": "crisp focused calm", "hidden_underlying_emotion": "quiet exhilaration at closing Europe's last dark ledger tomorrow"},
                    "needs": ["Sleep five clean hours and walk into Kendall Square sharp at 7:45 AM"],
                    "intentions": "Print three final clean copies of the 41.6M cohort tables and rest.",
                    "internal_monologue": "America closed twenty-seven to twenty-three today. Tomorrow morning Brandt meets forty-one-point-six million in daylight.",
                    "offscreen_activity": "Prints three final clean copies of her 41.6M German-Austrian-Swiss cohort restitution tables for Friday 8:00 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s310},
        "player_handoff": {
            "active_dilemma": "Friday morning June 18 arrives with FINMA and German BaFin convening the joint binding enforcement hearing on Helvetia-Rhein's 12M CHF fine-only settlement offer.",
            "prompt": "Fade cleanly through the night into 7:55 AM Friday inside the Kendall Square Swiss Consulate hearing room.",
        },
    }))

    # =========================================================================
    # BEAT 311: Fri Jun 18, 2027 - 7:55 AM | Swiss Consulate Cambridge | "Twelve Million in the Dark"
    # =========================================================================
    p311 = (
        "Cutting cleanly across a ten-hour-and-fifteen-minute overnight fade-to-black into crisp, rain-cleared "
        "Friday morning at 7:55 AM Eastern, June eighteenth (1:55 PM Bern and Frankfurt time) inside the stark "
        "pale-birch hearing room of the Swiss Consulate General in Kendall Square, I lay my intact October 2028 "
        "Bern censure slip (sixteen and a half honest months still untouched, zero early commutation or Swiss "
        "franc sought) squarely beside Dr. Annika Vogel's December fourth provenance ruling and take my silent "
        "unpaid observer chair next to wholly trigger-free Dr. Miriam Hale and Dr. Nora Lindholm while Prof. "
        "Gert connects on Montpelier's public archive line. Watching Swiss FINMA Enforcement Chair Dr. Thomas "
        "Gerber and German BaFin Consumer Protection Director Katrin Neumann open the binding joint hearing "
        "opposite Dieter Brandt, Dr. Sabine Hofstetter, Dr. Claudia Steiner, and Dr. Christoph Baumann, I sit "
        "motionless as Brandt pitches his twelve-million-franc fine-only consent decree and Sabine and Nora "
        "answer with St. Gallen's build hash and forty-one-point-six million in verified borrower charges."
    )
    s311 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "Sharp Friday sun crosses pale birch. On the crisp transatlantic screen sit FINMA Enforcement Chair Dr. Thomas Gerber, fifty-seven, BaFin Consumer Protection Director Katrin Neumann, fifty-three, Bern Chair Dr. Claudia Steiner, Geneva Rapporteur Dr. Sabine Hofstetter, Zurich Chair Dr. Christoph Baumann, and Helvetia-Rhein Director Dieter Brandt while Prof. Gert listens on Montpelier's public archive line and Konrad sits silent behind his rail beside Miriam and Nora. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_swiss_consulate_cambridge",
            magnitude=50,
            changes={
                "lighting": "bright_friday_june_18_sunlight_across_pale_swiss_birch",
                "atmosphere": "binding_joint_finma_bafin_enforcement_climax_over_helvetia_rhein",
            },
            cause="Joint FINMA/BaFin binding enforcement hearing opens Friday June 18 at 14:00 CET / 8:00 AM EDT",
        ),
        "",
        "DR. THOMAS GERBER (ON SCREEN)",
        "Fourteen-hundred Central European Time, Bern and Frankfurt Joint Enforcement Docket FH-2027-88. Three statutory boundaries stand locked before opening remarks: Zurich's six verified scrubbed 2024 commercial clients remain permanently sealed under Swiss Article Forty-Seven; Mr. Konrad Lindner sits strictly as silent unpaid observer honoring his intact October 2028 Bern censure with zero reduction; and Judge Ursula Weber's June third St. Gallen order transmits build hash v2.4-HR-one-three-eight into this chamber in full. Mr. Brandt, state Helvetia-Rhein's settlement motion cleanly.",
        "",
        "DIETER BRANDT (ON SCREEN)",
        "With respect to both regulators, Chair Gerber and Director Neumann: Helvetia-Rhein Consumer Credit does NOT contest St. Gallen's order! We propose an immediate, binding TWELVE-MILLION-FRANC statutory fine payable within ten business days, closing legacy 2024 software questions cleanly without dragging German, Austrian, and Swiss banking tribunals through three years of individualized borrower restitution appeals that tighten regional credit liquidity!",
        "",
        "DR. SABINE HOFSTETTER (ON SCREEN)",
        "Twelve million francs paid out of quarterly compliance reserves while leaving three-click opt-out friction alive and returning ZERO francs or euros to harmed borrowers is NOT enforcement, Chair Gerber; it is licensing a dark interface! Pursuant to Europe's ratified February 2027 Geneva-Brussels Open Interface Charter, I hereby enter Zurich's St. Gallen-authenticated build hash v2.4-HR-one-three-eight straight onto Europe's binding Ministerial Enforcement Docket demanding mandatory open one-click portal remediation AND full public borrower restitution! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_st_gallen_finma_restitution_rule",
            trigger_id="trg_st_gallen_finma_restitution_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "ministerial_enforcement_docket_blocking_brandt_12m_fine_only_escape"},
            cause="Sabine Hofstetter enters v2.4-HR-138 directly onto Europe's Ministerial Enforcement Docket to block Brandt's fine-only escape",
        ),
        "",
        "NORA",
        "And answer Mr. Brandt's 'three-year appeal' myth strictly with public arithmetic, Director Neumann! Zero private bank accounts touched: matching BaFin's public thirteen-point-eight-percent bulletin against Austrian FMA and Swiss consumer installment volumes proves Helvetia-Rhein harvested FORTY-ONE-POINT-SIX MILLION FRANCS AND EUROS in excess k-equals-zero-point-one-three-eight deferral charges across ONE HUNDRED FORTY-TWO THOUSAND working-adult borrowers! Twelve million francs is twenty-nine cents on the dollar to keep the remaining seventy-one percent!",
        "",
        "Katrin Neumann leans forward sharply on Frankfurt's frame, tapping Nora's printed cohort-restitution methodology beside St. Gallen's order.",
        "",
        "DIRECTOR KATRIN NEUMANN (ON SCREEN)",
        "Twenty-nine cents on the dollar while keeping thirty million in excess consumer fees, Mr. Brandt? German BaFin does NOT sell discounted amnesty receipts! Nor does cohort restitution require three years of appeals when your own automated billing server already tagged every step-three deferral surcharge by contract date! Chair Gerber and I recess forty-five minutes for joint enforcement deliberation. At fifteen-twenty-five CET, nine-twenty-five Eastern sharp, we enter our binding final order!",
    ])
    beats.append((p311, {
        "turn_metadata": {
            "beat_id": 311,
            "scene_title": "Twelve Million in the Dark",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2027-06-18T07:55:00Z",
            "in_world_day_label": "Friday, June 18, 2027 - 7:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 15 minutes",
            "calendar_check": "Advances monotonically +10h 15m from Beat 310 (Thu Jun 17 9:40 PM) to Fri Jun 18 7:55 AM EDT via crisp overnight FADE TO BLACK.",
            "why_cut_here": "Brings Europe's entire 5-season Zurich/Basel/Bern arc to its binding FINMA/BaFin climax, slicing Brandt's 12M CHF fine-only escape down to 29 cents on the dollar right as Gerber and Neumann recess for final ruling.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sabine Hofstetter and Nora Lindholm want FINMA and BaFin to reject Brandt's 12M fine-only offer and mandate open-portal remediation plus borrower restitution",
                    "what_if_they_fail": "Helvetia-Rhein pays 12M CHF out of petty cash and keeps 30M in excess consumer fees plus opaque credit portals",
                    "why_now": "Live Friday June 18 14:00 CET joint FINMA/BaFin binding enforcement hearing",
                },
                "value_charge_flip": "brandt_fine_only_shield: smooth_12m_compliance_offer -> exposed_as_29_cents_on_the_dollar_before_frankfurt_and_bern",
                "active_opposition_and_clock": "Dieter Brandt's 12M CHF fine-only consent decree + 45-minute FINMA/BaFin deliberation before 9:25 AM Eastern final ruling.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving consumer restitution across three European nations is fast and mechanically auditable so regulators refuse a quick fine-only payout.",
            "pressure_and_dilemma": "Secure binding borrower restitution and open-portal remediation without breaching Article 47 on Zurich's 6 clean clients or seeking one day off Konrad's October 2028 censure.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "firing", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Sabine enters v2.4-HR-138 directly onto Europe's Ministerial Enforcement Docket under the Feb 2027 Charter."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "firing", "targets": ["npc_nora"], "interaction_or_collision": "Nora lays her verified 41.6M cohort-restitution calculation across 142,000 borrowers directly before BaFin and FINMA."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["FINMA Chair Gerber and BaFin Director Neumann rejected the premise of 29-cents-on-the-dollar amnesty", "All 6 clean clients stay sealed under Article 47 and his Oct 2028 censure stays untouched"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Exact final restitution sum Gerber and Neumann will order in 45 minutes"],
                    "nested_tom": ["Konrad sees Brandt's server-tagging defense collapsed the second Katrin Neumann pointed to Helvetia-Rhein's own billing logs"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["Ministerial Enforcement Docket citation plus 41.6M cohort proof landed directly with BaFin Director Neumann"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Whether Brandt will try a last-second sweetened fine-only counter before 15:25 CET"],
                    "nested_tom": ["Sabine sees Neumann will insist on real borrower refunds rather than a symbolic fine"],
                },
                "npc_nora": {
                    "knows": ["BaFin Director Neumann adopted her 29-cents-on-the-dollar framing verbatim"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Exact final euro/franc restitution figure Gerber and Neumann will sign"],
                    "nested_tom": ["Nora knows Brandt cannot hide behind three-year appeals anymore"],
                },
            },
            "cause_and_effect": "Beat 300 and Beat 303 saw Brandt file a 12M CHF fine-only escape -> Because Sabine invoked Europe's Ministerial Enforcement Docket and Nora quantified 41.6M across 142,000 borrowers off public tables, Beat 311 shatters Brandt's three-year-appeal bluff before FINMA and BaFin -> Joint panel recesses 45 minutes for binding final order.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Deliver a fiery moral speech condemning Swiss banking secrecy",
                    "original_chosen_reaction": "Stay 100% inside public tables and reduce Brandt's 12M CHF offer to cold arithmetic: 29 cents on the dollar to keep 71%",
                    "new_light_reframe": "Gives German BaFin Director Katrin Neumann an ironclad enforcement rationale with zero political theater",
                    "voice_fingerprint_check": "Razor-crisp Six-University open-econometrics voice.",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "obvious_cliche_reaction": "Threaten Helvetia-Rhein with criminal prison sentences outside her jurisdiction",
                    "original_chosen_reaction": "Invoke Europe's ratified Feb 2027 Open Interface Charter precisely to place v2.4-HR-138 onto Europe's Ministerial Enforcement Docket",
                    "new_light_reframe": "Pays off Season 3's 8-to-7 Brussels triumph directly inside Season 5's European climax",
                    "voice_fingerprint_check": "Austere Swiss-EU constitutional precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Still, unblinking stillness behind his intact October 2028 Bern rail inside the exact birch room where Annika Vogel dismissed Article 12 six months ago.",
                    "whole_life_pressure": "Watching the final trace of Martin Lindqvist's 2024 export legacy close cleanly in daylight.",
                    "sensory_perceptions": {"sight": "Pale birch table beside Annika Vogel's December fourth ruling and his intact Bern slip", "hearing": "Katrin Neumann's crisp Frankfurt cadence rejecting discounted amnesty", "touch_and_kinesthetics": "Cool oak chair rail steady beneath folded hands", "smell": "Clean Swiss birch and rain-washed air", "taste": "Dark Sumatran coffee"},
                    "triggered_memories": ["Beat 120 Dr. Annika Vogel telling him Europe would still have room for honest work when October 2028 arrives"],
                    "emotions": {"surface_emotion": "grave silent poise", "hidden_underlying_emotion": "quiet awe watching Europe's February 2027 charter close the exact loop he helped spark in 2024"},
                    "needs": ["Witness the final FINMA/BaFin order cleanly without stepping an inch past his rail"],
                    "intentions": "Wait silently beside Miriam and Nora across the 45-minute recess.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; serene, clear-eyed presence witnessing the final European gavel.",
                    "whole_life_pressure": "Knowing she will be teaching in Basel and Geneva right alongside Zurich's bridged fellows in ten weeks.",
                    "sensory_perceptions": {"sight": "Nora's sharp calm smile beside her printed 41.6M tables", "hearing": "Sabine's crisp invocation of Europe's 2027 Charter", "touch_and_kinesthetics": "Warm pen held lightly beside Beat Sixteen's white card in her satchel", "smell": "Clean birch wood", "taste": "Warm coffee"},
                    "triggered_memories": ["Beat 117 testifying under hostile subpoena in this very birch room"],
                    "emotions": {"surface_emotion": "steady luminous calm", "hidden_underlying_emotion": "deep pride in Nora's growth from Beat 1's bitter wager to pricing a European banking syndicate cleanly"},
                    "needs": ["See both European triggers close cleanly in daylight"],
                    "intentions": "Stay beside Konrad and Nora through the 9:25 AM ruling.",
                    "internal_monologue": "Same birch room where Elliot Marcus tried to turn Beat Sixteen's card into a weapon. Today Europe's own Open Interface Charter closes the last dark export on earth.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule reaching final fulfillment across Bern, Zurich, and Frankfurt.",
                    "whole_life_pressure": "Forty-five minutes to learn whether Brandt tries one final desperate offer before the gavel.",
                    "sensory_perceptions": {"sight": "Brandt's tight stillness on Zurich's split frame", "hearing": "Director Neumann repeating twenty-nine cents on the dollar", "touch_and_kinesthetics": "Warm palms folded neat atop her printed cohort sheets", "smell": "Crisp printer ink and birch", "taste": "Black espresso"},
                    "triggered_memories": ["Beat 254 vowing across from Briggs that zero 2024 export rosters would close in the dark"],
                    "emotions": {"surface_emotion": "razor calm satisfaction", "hidden_underlying_emotion": "deep quiet pride honoring both Baumann's 18 students and 142,000 borrowers cleanly"},
                    "needs": ["Hear FINMA/BaFin's binding restitution order and Claudia Steiner's final Bern closure"],
                    "intentions": "Hold steady through the 45-minute deliberation.",
                    "internal_monologue": "Twenty-nine cents on the dollar killed his lobby before coffee cooled. Forty-five minutes left.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Granite quiet satisfaction monitoring from Montpelier's public reading room.",
                    "whole_life_pressure": "Confirming all 6 scrubbed 2024 Zurich clients remain untouched on the public archive line.",
                    "sensory_perceptions": {"sight": "Morning sun pouring over Montpelier oak", "hearing": "Katrin Neumann's voice crisp over the open municipal archive bridge", "touch_and_kinesthetics": "Worn fountain pen resting flat beside Ruth's thermos", "smell": "Warm ginger tea and library wood", "taste": "Spiced tea"},
                    "triggered_memories": ["Beat 15 chairing his first formal ethics record back in October"],
                    "emotions": {"surface_emotion": "dry serene pride", "hidden_underlying_emotion": "deep peace watching every last piece of Martin Lindqvist's 2024 legacy settled cleanly"},
                    "needs": ["Confirm Article 47 holds for Zurich's six clean clients when the final order lands"],
                    "intentions": "Remain live on Montpelier's public archive line through 9:25 AM.",
                    "internal_monologue": "Forty-five minutes until Bern and Frankfurt lock the last door cleanly. Ruth will want the full story before noon.",
                    "offscreen_activity": "Remains connected live on Montpelier's public archive line through the 45-minute FINMA/BaFin deliberation.",
                },
            ],
        },
        "screenplay_beat": {"script": s311},
        "player_handoff": {
            "active_dilemma": "FINMA Chair Dr. Thomas Gerber and BaFin Director Katrin Neumann return at 9:25 AM Eastern to deliver Europe's binding enforcement ruling and Bern Chair Dr. Claudia Steiner prepares Docket 2028-09's final archive closure.",
            "prompt": "Hold your silent chair behind the unpaid rail as FINMA, BaFin, and Bern return to enter Europe's final verdict.",
        },
    }))

    # =========================================================================
    # BEAT 312: Fri Jun 18, 2027 - 9:25 AM | Swiss Consulate Cambridge | "Daylight Restitution"
    # =========================================================================
    p312 = (
        "Holding completely motionless behind my unpaid censured-scholar rail through the forty-five-minute "
        "joint deliberation to 9:25 AM Eastern, Friday June eighteenth (3:25 PM Bern and Frankfurt time) inside "
        "Kendall Square Swiss Consulate beside wholly trigger-free Dr. Miriam Hale and Dr. Nora Lindholm with "
        "my intact October 2028 Bern censure slip resting flat before me, I watch Dieter Brandt attempt one "
        "final twenty-two-million-franc sweetened fine-only off-ramp before Dr. Christoph Baumann affirms "
        "Zurich's eighteen bridged fellows hold zero donor leash, FINMA Chair Dr. Thomas Gerber and BaFin "
        "Director Katrin Neumann enter Europe's binding restitution and open-portal decree, and Bern Chair "
        "Dr. Claudia Steiner formally closes Docket 2028-09 in full daylight without commuting a single day "
        "of October 2028 - cleanly retiring the last two active triggers in the world."
    )
    s312 = "\n".join([
        "INT. SWISS CONSULATE HEARING ROOM (CAMBRIDGE) - MORNING",
        "",
        "The Consulate clock clicks onto 9:25 AM. FINMA Chair Dr. Thomas Gerber and BaFin Director Katrin Neumann return to the screen opposite Dieter Brandt, Sabine Hofstetter, Christoph Baumann, Claudia Steiner, Nora, Miriam, silent Konrad behind his rail, and Prof. Gert on Montpelier's open line.",
        "",
        "DIETER BRANDT (ON SCREEN)",
        "Before the bench signs, Chair Gerber and Director Neumann: Helvetia-Rhein's board just authorized an immediate TWENTY-TWO-MILLION-FRANC enhanced statutory fine paired with a voluntary Q4 portal redesign, avoiding intrusive third-party refund audits!",
        "",
        "DR. CHRISTOPH BAUMANN (ON SCREEN)",
        "And note cleanly for the Swiss bench before anyone worries about university fallout, Chair Gerber: all EIGHTEEN of Zurich's innocent doctoral fellows stand permanently bridged through SNSF and public inter-university open-science consortia! Helvetia-Rhein holds ZERO funding leverage over Swiss science anymore! Rule cleanly on the law!",
        "",
        "DIRECTOR KATRIN NEUMANN (ON SCREEN)",
        "Enhanced fine-only settlement REJECTED, Mr. Brandt! Joint Binding Enforcement Order FH-2027-88 enters effective fifteen-twenty-seven CET! First: within SIXTY DAYS, Helvetia-Rhein Consumer Credit shall deploy mandatory zero-friction one-click opt-out portals across Germany, Austria, and Switzerland audited live under Europe's 2027 Geneva-Brussels Open Interface Charter! Second: Helvetia-Rhein shall fund a binding THIRTY-EIGHT-POINT-FOUR-MILLION-FRANC-AND-EURO PUBLIC BORROWER RESTITUTION POOL returning verified excess k-equals-zero-point-one-three-eight deferral charges straight to one hundred forty-two thousand affected households, PLUS an EIGHT-POINT-FIVE-MILLION-FRANC statutory penalty!",
        "",
        "DR. THOMAS GERBER (ON SCREEN)",
        "Third, per Swiss federal law: Zurich's SIX verified scrubbed 2024 commercial clients remain permanently sealed under Article Forty-Seven! Order signed and enforceable immediately across Bern, Frankfurt, and Vienna! Dr. Hofstetter, Europe's 2027 Open Interface Charter held its teeth in full daylight!",
        "",
        "Brandt lowers his pen with cold, spent banking discipline as Dr. Sabine Hofstetter closes her Ministerial docket cleanly. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_st_gallen_finma_restitution_rule",
            trigger_id="trg_st_gallen_finma_restitution_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=100,
            changes={"activation_status": "active -> expired", "intensity_level": "binding_38_4m_restitution_and_open_portal_order_entered"},
            cause="FINMA and BaFin finalized binding 38.4M borrower restitution and 60-day zero-friction portal remediation while keeping 6 clean clients sealed and Konrad's Oct 2028 censure 100% intact",
        ),
        "",
        "DR. SABINE HOFSTETTER (ON SCREEN)",
        "Thirty-eight-point-four million returning straight to working households, open one-click portals audited live within sixty days, six clean clients spared, and my St. Gallen restitution mandate stands fulfilled and retired permanently! Madam Chair Steiner, close Docket 2028-09 cleanly!",
        "",
        "DR. CLAUDIA STEINER (ON SCREEN)",
        "Bern 2028 Censure-Review Commission Docket 2028-09, FINAL CLOSURE ORDER! Helvetia-Rhein's 2024 export archive stands permanently open in European scholarly and regulatory daylight, Zurich's six scrubbed clients stay permanently protected under Article Forty-Seven, ZERO early commutation favors were traded, AND Mr. Konrad Lindner's original October twenty-first, 2028 two-year Swiss censure remains ONE HUNDRED PERCENT INTACT to its final lawful day! Docket closed permanently! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_zurich_2028_archive_daylight_rule",
            trigger_id="trg_zurich_2028_archive_daylight_rule",
            targets=["npc_nora"],
            magnitude=100,
            changes={"activation_status": "active -> expired", "intensity_level": "bern_2028_archive_closure_resolved_in_daylight_zero_commutation"},
            cause="Bern's 2028 Censure-Review Commission resolved Zurich's 2024 archive petition in full public daylight with zero commutation favors traded",
        ),
        "",
        "NORA",
        "Zero archives sealed in the dark, thirty-eight-point-four million going back to one hundred forty-two thousand borrowers, all eighteen Zurich fellows safe, and NOT ONE active rule left hanging anywhere on either ocean! My Six-University archive daylight standard closes out completely fulfilled!",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Montpelier public register stamped at nine-thirty-two Eastern, everyone! Pack your Cambridge bags and drive north to Vermont! Tomorrow at one-thirty we tally the last ledger of June on open municipal oak!",
    ])
    beats.append((p312, {
        "turn_metadata": {
            "beat_id": 312,
            "scene_title": "Daylight Restitution",
            "location_id": "loc_swiss_consulate_cambridge",
            "in_world_timestamp": "2027-06-18T09:25:00Z",
            "in_world_day_label": "Friday, June 18, 2027 - 9:25 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 30 minutes",
            "calendar_check": "Advances monotonically +1h 30m from Beat 311 (Fri Jun 18 7:55 AM) to Fri Jun 18 9:25 AM EDT.",
            "why_cut_here": "Delivers Europe's binding FINMA/BaFin restitution and open-portal decree plus Bern Docket 2028-09's final closure keeping Konrad's Oct 2028 censure 100% intact, retiring the final two active triggers cleanly to expired (ZERO active triggers remain anywhere in the world!).",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Sabine Hofstetter, Nora Lindholm, Christoph Baumann, and Claudia Steiner want binding borrower restitution and open portals rather than Brandt's 22M sweetened fine",
                    "what_if_they_fail": "Helvetia-Rhein buys off regulators without refunding 142,000 borrowers or opening its portals",
                    "why_now": "9:25 AM Eastern / 15:25 CET binding FINMA/BaFin final order and Bern Docket 2028-09 closure",
                },
                "value_charge_flip": "european_enforcement: fine_only_escape_attempt -> binding_38_4m_borrower_restitution_and_zero_active_triggers",
                "active_opposition_and_clock": "Dieter Brandt's 22M CHF sweetened fine-only last offer defeated cleanly; only honest personal passage to late August and October 2028 remains.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Refusing even a sweetened 22M CHF fine-only off-ramp so harmed citizens receive real restitution and open one-click portals without compromising Article 47 or October 2028.",
            "pressure_and_dilemma": "Close every last institutional ledger across two continents while honoring every permanent scar intact.",
            "active_triggers_and_rules_audit": [
                {"trigger_id": "trg_st_gallen_finma_restitution_rule", "status": "expired_explicitly", "targets": ["npc_sabine_hofstetter"], "interaction_or_collision": "Cleanly retired as FINMA and BaFin signed binding 38.4M borrower restitution + 60-day open-portal remediation + 8.5M penalty."},
                {"trigger_id": "trg_zurich_2028_archive_daylight_rule", "status": "expired_explicitly", "targets": ["npc_nora"], "interaction_or_collision": "Cleanly retired as Bern Chair Claudia Steiner closed Docket 2028-09 in full daylight with zero early commutation traded."},
            ],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["FINMA/BaFin ordered 38.4M borrower restitution, 8.5M penalty, and 60-day zero-friction portal remediation", "All 6 scrubbed 2024 clients remain permanently sealed under Article 47", "His October 21, 2028 Bern censure remains 100% intact to its final day", "Zero active triggers remain anywhere in the world"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What exact career offers Miriam will receive in October 2028 after her Basel/Geneva year"],
                    "nested_tom": ["Konrad sees Baumann's clean public science funding freed Zurich permanently from donor blackmail"],
                },
                "npc_nora": {
                    "knows": ["Her Six-University open-econometrics standard closed out cleanly with 38.4M returning to borrowers"],
                    "falsely_believes": [],
                    "hides": ["Unexpected quiet disorientation now that every single battle is finished"],
                    "must_not_know": ["How quiet next Tuesday will feel once she returns to ordinary academic life"],
                    "nested_tom": ["Nora feels profound gratitude toward Prof. Gert and Miriam for checking her impatience across all five seasons"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["Europe's 2027 Open Interface Charter proved binding enforcement teeth across Bern, Frankfurt, and Vienna"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Konrad's post-October-2028 publication plans"],
                    "nested_tom": ["Sabine respects Konrad for serving every last day of October 2028 without asking a favor"],
                },
            },
            "cause_and_effect": "Beat 311 exposed Brandt's 12M fine-only offer as 29 cents on the dollar -> Because Baumann confirmed zero donor leash over Zurich's 18 fellows and FINMA/BaFin rejected Brandt's sweetened 22M fine, Beat 312 mandates 38.4M borrower restitution + 60-day open portals + Bern Docket 2028-09 final closure -> ALL FIVE Season 5 triggers are now cleanly expired, launching the earned personal denouement and October 2028 Epilogue.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_dieter_brandt",
                    "obvious_cliche_reaction": "Explode in rage and swear to fight FINMA in court forever",
                    "original_chosen_reaction": "Try one crisp, rational sweetened 22M CHF fine off-ramp first, then lower his pen cleanly in spent corporate discipline when defeated",
                    "new_light_reframe": "Keeps European banking opposition grounded and unsentimental right to the final gavel",
                    "voice_fingerprint_check": "Polished Swiss commercial compliance realist.",
                },
                {
                    "character_id": "npc_christoph_baumann",
                    "obvious_cliche_reaction": "Stay silent in the background while regulators argue",
                    "original_chosen_reaction": "Step cleanly onto the tape to confirm all 18 Zurich fellows sit permanently safe on public funds so FINMA rules with zero hostage fear",
                    "new_light_reframe": "Pays off Chunk 21's entire 600,000 CHF public consortium arc inside the final European verdict",
                    "voice_fingerprint_check": "Steadfast restructured Zurich chair prioritizing science over donor money.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, lucid stillness as the very last institutional consequence of autumn 2024 settles cleanly into daylight with sixteen and a half honest months left to serve.",
                    "whole_life_pressure": "Driving north to Vermont with Miriam to enjoy ten clean summer weeks before September 1.",
                    "sensory_perceptions": {"sight": "Dr. Claudia Steiner signing Docket 2028-09 closed beside his intact October 2028 Bern slip", "hearing": "Prof. Gert's dry warm voice over Montpelier's line", "touch_and_kinesthetics": "Warm lightness across his shoulders as every siren goes silent", "smell": "Clean Swiss birch and bright June sun", "taste": "Warm dark roast"},
                    "triggered_memories": ["Beat 39 first receiving Bern's two-year censure in October 2026"],
                    "emotions": {"surface_emotion": "austere serene completeness", "hidden_underlying_emotion": "quiet unhurried readiness for an ordinary honest life"},
                    "needs": ["Return to Vermont beside Miriam with zero unfinished institutional business"],
                    "intentions": "Drive north with Miriam and Nora for Saturday's Montpelier ledger.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant quiet fullness watching every last active rule across two continents close cleanly.",
                    "whole_life_pressure": "Ten summer weeks left in Vermont before her September 1 Basel/Geneva chair.",
                    "sensory_perceptions": {"sight": "Nora blinking once in quiet astonishment as both European screens sign off", "hearing": "Gerber and Neumann entering 38.4M borrower restitution onto permanent record", "touch_and_kinesthetics": "Her warm hand resting lightly atop Konrad's wrist behind the rail", "smell": "Clean birch and June air", "taste": "Clear water"},
                    "triggered_memories": ["Beat 1 telling Konrad the remaining ten percent is noticing gravity and deciding where to put your feet"],
                    "emotions": {"surface_emotion": "luminous quiet joy", "hidden_underlying_emotion": "deep tender awareness that their ten final Vermont summer weeks begin right now"},
                    "needs": ["Bring everyone home to Montpelier tomorrow to honor both victories and real scars cleanly"],
                    "intentions": "Pack up Cambridge cleanly and head north up Interstate 89 beside Konrad.",
                    "internal_monologue": "Every single clock across both oceans just stopped ticking in broad daylight. Zero triggers left anywhere in the world, and ten honest summer weeks waiting up Route Twelve.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_zurich_2028_archive_daylight_rule cleanly expired; sudden unexpected quiet after eight months of relentless fights.",
                    "whole_life_pressure": "Realizing tomorrow afternoon she goes back to preparing regular autumn econometrics syllabi with no adversary left.",
                    "sensory_perceptions": {"sight": "Her 41.6M audit sheet resting quiet beside Steiner's closed docket", "hearing": "Sabine Hofstetter's warm formal sign-off from Geneva", "touch_and_kinesthetics": "Unusual stillness in her shoulders as she caps her pen", "smell": "Paper and summer air", "taste": "Cooling espresso"},
                    "triggered_memories": ["Beat 238 admitting to Konrad that the room no longer felt empty after the hand closed"],
                    "emotions": {"surface_emotion": "bright satisfied calm", "hidden_underlying_emotion": "slight wry bewilderment at what an ordinary quiet Tuesday looks like now"},
                    "needs": ["Drive north with Miriam and Konrad and face a quiet summer honestly"],
                    "intentions": "Meet everyone at Montpelier Reading Room at 1:30 PM tomorrow.",
                    "internal_monologue": "Thirty-eight-point-four million going back to real households, all eighteen Zurich students safe, and not one emergency docket left on my desk. What on earth do I do on a quiet Tuesday?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded peace running Massachusetts's four-city Open Utility Board cleanly.",
                    "whole_life_pressure": "Reviewing Worcester and Lowell summer telemetry while cheering Europe's 38.4M order.",
                    "sensory_perceptions": {"sight": "Wire alert flashing FINMA/BaFin 38.4M restitution across her State Street monitor", "hearing": "Rachel Solis laughing softly in the next cubicle", "touch_and_kinesthetics": "Warm mug held easy beside four green utility charts", "smell": "State Street office coffee", "taste": "Plain black coffee"},
                    "triggered_memories": ["Beat 121 downsizing out of Back Bay and saying she would sleep like stone"],
                    "emotions": {"surface_emotion": "warm fulfilled poise", "hidden_underlying_emotion": "quiet gratitude for an entire year of honest allies"},
                    "needs": ["Join Montpelier's Saturday afternoon speaker call cleanly"],
                    "intentions": "Close Friday's State Street docket cleanly and dial Montpelier tomorrow at 1:30 PM.",
                    "internal_monologue": "Twenty-seven to twenty-three yesterday, thirty-eight-point-four million in European borrower restitution today. Both oceans finally answered in daylight.",
                    "offscreen_activity": "Reads Europe's FINMA/BaFin enforcement wire alongside Rachel Solis on State Street and confirms Saturday's 1:30 PM Montpelier call.",
                },
            ],
        },
        "screenplay_beat": {"script": s312},
        "player_handoff": {
            "active_dilemma": "All five Season 5 triggers are cleanly expired across both continents (NAIC 27-23 and FINMA/BaFin 38.4M restitution + open portals), bringing the circle back to Montpelier Reading Room Saturday afternoon.",
            "prompt": "Drive north to Vermont and gather the whole circle at Montpelier's public reading room Saturday afternoon.",
        },
    }))

    return beats


def build_beats_313_to_316() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 313-316 (Sat Jun 19 -> Mon Aug 30, 2027)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 313: Sat Jun 19, 2027 - 1:30 PM | Montpelier Reading Room | "The Last Ledger of June"
    # =========================================================================
    p313 = (
        "Advancing twenty-eight hours and five minutes back north to bright Saturday afternoon sunlight at "
        "1:30 PM, June nineteenth inside Montpelier's sunlit municipal public reading room wholly off Alder "
        "Ridge campus grounds, I pour openly bought Briggs dark Sumatran coffee with the store receipt face-up "
        "beside NEUP's clothbound hardcover, Beat Sixteen's creased white index card, and my intact October "
        "2028 Bern censure slip (sixteen honest months still remaining, zero early commutation sought, one "
        "hundred percent pre-October-2028 press royalties escrowed). Sitting easily beside Prof. Gert, "
        "wholly trigger-free Dr. Miriam Hale, and Dr. Nora Lindholm as Tobias Marsh joins off-clock from his "
        "first spotless week at Boston's First Circuit and Claire Hargrove, Dr. Rachel Solis, and Dr. Sabine "
        "Hofstetter connect live over speakerphone, I listen with quiet warmth as the whole circle tallies "
        "both continents cleanly and Nora admits how strangely loud ordinary quiet feels."
    )
    s313 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON",
        "",
        "June sunlight pours across municipal oak. Steaming Briggs dark Sumatran mugs rest beside NEUP's hardcover, Beat Sixteen's card, and Konrad's intact Bern slip as Gert, Miriam, and Nora gather around speakerphones linking off-clock Tobias, Claire, Rachel, and Sabine Hofstetter. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_saturday_june_19_sun_across_quiet_municipal_oak",
                "atmosphere": "settled_unsentimental_twin_continent_reckoning_with_zero_active_clocks",
            },
            cause="Full circle tallies NAIC 27-23 and FINMA/BaFin 38.4M restitution with zero active triggers remaining",
        ),
        "",
        "PROF. GERT",
        "Before Ruth's strawberry galette disappears, let an unpaid senior fellow read June's honest ledger aloud with zero fairy tales! Permanent scars intact: my Emeritus pension stays gone, Konrad's October twenty-first, 2028 Bern censure stays untouched down to the final day, his Alder Ridge ban stays honored to the foot, Texas and twenty-two states lawfully keep commercial opt-outs, Commonwealth Metro lawfully keeps its nine-million-dollar Northstar contract, and Amherst's two deferred fellows still bridge cleanly to autumn!",
        "Right beside every honest scar: NAIC adopted our Zero-PII Model Floor twenty-seven to twenty-three off Rachel's free code, FINMA and German BaFin ordered thirty-eight-point-four million in real borrower restitution plus open portals while shielding Zurich's six clean clients, AND all eighteen innocent Zurich PhD fellows stand funded through public science!",
        "",
        "TOBIAS (OVER SPEAKER)",
        "Week One at Boston's First Circuit wrapped spotless under Judge Morales, everyone, zero legal advice here, strictly cheering my favorite Vermonters from a sunny Charles River bench! Congratulations to every single person in that room!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Our four Massachusetts Open Utility cities closed steady at seventy-nine-point-six percent, three hundred eighty thousand Health Connector adults run smooth on zero-surcharge rates, AND Julian Ferrara already emailed Rachel his open Q3 voluntary multi-comorbidity test protocol!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "And Europe's sixty-day Helvetia-Rhein portal audit clock starts cleanly Monday morning across Berlin, Vienna, and Bern! Enjoy your ten summer weeks in Vermont, Doctor Hale; Geneva and Zurich's bridged fellows will be waiting on September first! Farewell cleanly until October 2028, Mr. Lindner!",
        "",
        "The speakers click quiet. For three silent seconds Nora stares down at her closed red audit notebook, letting out a sharp, unexpectedly candid laugh.",
        "",
        "NORA",
        "Wait a minute. Stop smiling warmly at me for ten seconds, Miriam and Arthur, because I am genuinely unsettled right now! For eight straight months I woke up every morning chasing an eleven-minute clock drift, a Day-Forty-Five fee, a sixty-one-thousand-row deletion, or a Swiss bank syndicate! Now every single docket is closed, my Six-University archive sits at thirty-five thousand downloads, and I have NO IDEA what an ordinary Tuesday afternoon feels like without a villain to audit! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "emotional": "bright_satisfied_calm -> candid_restless_post_campaign_honesty",
            },
            cause="Nora candidly confronts the quiet vulnerability of ordinary scholarship after eight months of constant crisis",
        ),
        "",
        "PROF. GERT",
        "Welcome to actual scholarship, Doctor Lindholm! On an ordinary Tuesday you drink plain coffee, teach twenty-two-year-olds how to check a denominator before breakfast, and resist picking fights with department chairs solely to hear yourself think! Go enjoy the lake for two weeks!",
        "",
        "MIRIAM",
        "Arthur is right, Nora, and ten summer weeks down Route Twelve start right now! Pack up the reading table, Konrad; we have a quiet Vermont summer to live cleanly before August arrives.",
    ])
    beats.append((p313, {
        "turn_metadata": {
            "beat_id": 313,
            "scene_title": "The Last Ledger of June",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-06-19T13:30:00Z",
            "in_world_day_label": "Saturday, June 19, 2027 - 1:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 4 hours 5 minutes",
            "calendar_check": "Advances monotonically +1d 4h 5m from Beat 312 (Fri Jun 18 9:25 AM) to Sat Jun 19 1:30 PM EDT.",
            "why_cut_here": "Tallies the complete twin-continent Season 5 settlement with every permanent scar preserved honestly, while grounding the denouement with Nora's deeply human post-crisis restlessness.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "The circle wants to close the eight-month institutional campaign cleanly while Nora tests whether ordinary peace feels hollow without a battle",
                    "what_if_they_fail": "Chasing artificial conflict would repeat Beat 1's empty status-game loop",
                    "why_now": "Twenty-eight hours after the final FINMA/BaFin gavel, launching the quiet ten-week Vermont summer before Miriam departs for Basel/Geneva",
                },
                "value_charge_flip": "post_victory_mood: crisp_closure -> honest_human_adjustment_to_ordinary_daylight",
                "active_opposition_and_clock": "Zero institutional triggers remaining; only the honest ten-week summer clock counting down toward September 1 Basel/Geneva departure.",
                "someone_behaves_badly": "Nora snaps wryly at warm smiles around the table, honestly admitting she feels unsettled without an adversary to audit until Gert checks her cleanly.",
            },
            "core_problem": "Learning how to inhabit ordinary, unrigged peace once every external siren finally stops.",
            "pressure_and_dilemma": "Honor every permanent cost without inflating victory or chasing artificial drama to feel awake.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Every Season 5 trigger is cleanly retired", "Tobias completed Week One spotless at First Circuit", "Ten summer weeks remain before Miriam leaves for Basel/Geneva"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["How fast ten Vermont summer weeks will pass before August 28"],
                    "nested_tom": ["Konrad recognizes Nora's post-crisis restlessness from his own Beat 127 realization"],
                },
                "npc_nora": {
                    "knows": ["Every docket is closed and her archive stands at 35,000 downloads", "Ordinary Tuesday peace feels strangely unfamiliar"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["That she will become a beloved open-econometrics professor over the next sixteen months"],
                    "nested_tom": ["Nora appreciates Gert giving her dry wisdom instead of a soft pep talk"],
                },
            },
            "cause_and_effect": "Beat 312 closed FINMA/BaFin and retired the final two triggers -> Because every institutional battle across five seasons is now complete, Beat 313 tallies both victories and real scars honestly and shifts the narrative cleanly into Miriam's final Vermont summer -> Opens the passage to late August 2027.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Give a sentimental toast thanking Konrad for teaching her everything she knows",
                    "original_chosen_reaction": "Admit bluntly that after eight months of constant audits, an ordinary quiet Tuesday feels unsettling and strange",
                    "new_light_reframe": "Echoes Beat 1's theme of hollow adrenaline vs. real craft in a deeply grounded, character-true human moment",
                    "voice_fingerprint_check": "Self-aware, sharp-tongued young economist voice.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Offer a tearful retirement farewell",
                    "original_chosen_reaction": "Read every permanent scar aloud without sugarcoating, then dryly prescribe plain coffee and teaching twenty-two-year-olds how to check a denominator",
                    "new_light_reframe": "Anchors the entire five-season ethos in ordinary daily craft",
                    "voice_fingerprint_check": "Dry, granite Vermont ethics-chair cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet equilibrium honoring his remaining sixteen honest months on Bern while welcoming ten real Vermont weeks beside Miriam.",
                    "whole_life_pressure": "Starting notes for his second unaffiliated manuscript while cherishing every ordinary summer day down Route 12.",
                    "sensory_perceptions": {"sight": "June sun warming NEUP's hardcover and Ruth's galette on oak", "hearing": "Gert's dry laugh checking Nora's restlessness", "touch_and_kinesthetics": "Warm ceramic mug resting easy in his palm", "smell": "Briggs dark Sumatran and fresh strawberries", "taste": "Sweet tart galette and dark coffee"},
                    "triggered_memories": ["Beat 127 telling Miriam he finally felt wide awake without needing a battle tomorrow"],
                    "emotions": {"surface_emotion": "warm grounded stillness", "hidden_underlying_emotion": "deep quiet affection for every person around this municipal table"},
                    "needs": ["Savor ten wholly unhurried Vermont summer weeks with Miriam"],
                    "intentions": "Walk out into June sun beside Miriam with zero emergency clocks ticking.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, grounded presence entering her last ten Vermont weeks before Basel/Geneva.",
                    "whole_life_pressure": "Finishing summer reading for her twelve-week European syllabus while living every Vermont day fully.",
                    "sensory_perceptions": {"sight": "Nora blinking dryly at Gert's prescription for an ordinary Tuesday", "hearing": "Tobias's happy voice off-clock from Boston", "touch_and_kinesthetics": "Warm summer breeze drifting across her bare forearms", "smell": "Coffee and green June maple leaves", "taste": "Rich dark Sumatran"},
                    "triggered_memories": ["Beat 64 sitting with Gert on a frosty November porch after Season 1 closed"],
                    "emotions": {"surface_emotion": "warm amused peace", "hidden_underlying_emotion": "tender awareness of every quiet summer week ahead before September 1"},
                    "needs": ["Claim ten unhurried, ordinary Vermont weeks with Konrad"],
                    "intentions": "Head back down Route 12 with Konrad and enjoy summer cleanly.",
                    "internal_monologue": "Every institutional fire across five seasons just settled into real daylight. Now we get ten honest Vermont weeks before salt water begins.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; genuine human transition from wartime auditor to ordinary working professor.",
                    "whole_life_pressure": "Drafting autumn Six-University problem sets without a single corporate NDA anywhere near her office.",
                    "sensory_perceptions": {"sight": "Her closed red notebook looking oddly thin in bright sun", "hearing": "Gert telling her to go enjoy the lake", "touch_and_kinesthetics": "Cool wood table under her palms", "smell": "Strawberries and roasted beans", "taste": "Dark roast"},
                    "triggered_memories": ["Beat 2 bragging that she tested her hypotheses in the wild"],
                    "emotions": {"surface_emotion": "wry restless candor", "hidden_underlying_emotion": "quiet relief that Gert still knows how to bring her feet straight back to earth"},
                    "needs": ["Learn how to savor quiet craft without inventing a crisis"],
                    "intentions": "Take two real weeks by Lake Champlain before autumn classes start.",
                    "internal_monologue": "Arthur is right. Teaching twenty-two-year-olds how to check a denominator before breakfast is a much better life than chasing subpoenas.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Complete, serene satisfaction carrying every real scar with zero bitterness.",
                    "whole_life_pressure": "Walking home to Ruth with an empty pie dish and a full evening of quiet gardening.",
                    "sensory_perceptions": {"sight": "Three former fellows laughing across sun-drenched oak", "hearing": "Sabine's formal farewell from Geneva", "touch_and_kinesthetics": "Warm tea mug easing his joints", "smell": "Summer grass through open windows", "taste": "Warm strawberry galette"},
                    "triggered_memories": ["Beat 15 opening his brass stenographer's timer in October 2026"],
                    "emotions": {"surface_emotion": "dry affectionate pride", "hidden_underlying_emotion": "quiet deep gratitude for how honestly they all stood"},
                    "needs": ["Enjoy an unhurried summer beside Ruth while watching Miriam off cleanly in August"],
                    "intentions": "Finish his galette and walk home to Ruth.",
                    "internal_monologue": "Zero fairy tales, every permanent cost honored, and still the finest cohort that ridge ever produced.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s313},
        "player_handoff": {
            "active_dilemma": "Ten unhurried Vermont summer weeks pass cleanly before late August brings Miriam's packed shipping cartons and her departure for Basel and Geneva.",
            "prompt": "Advance across ten quiet Vermont summer weeks to late Saturday afternoon, August 28, 2027 on your Route 12 cabin porch.",
        },
    }))

    # =========================================================================
    # BEAT 314: Sat Aug 28, 2027 - 4:45 PM | Route 12 Cabin Porch | "Ten Weeks Later, Eight Cartons"
    # =========================================================================
    p314 = (
        "Advancing seventy days, three hours, and fifteen minutes across ten quiet, sun-drenched Vermont summer "
        "weeks into late-August golden light at 4:45 PM Saturday, August twenty-eighth, 2027 on my Route 12 "
        "cedar cabin porch wholly off Alder Ridge campus grounds, I set five steaming mugs of openly bought "
        "Briggs dark Sumatran coffee with the store receipt face-up beside eight neatly taped shipping cartons "
        "marked BASEL - SEPT 1, NEUP's clothbound hardcover, Beat Sixteen's creased white index card, and my "
        "intact October twenty-first, 2028 Bern censure slip (fourteen honest months still remaining, zero "
        "early favors sought). Welcoming Prof. Gert carrying Ruth's warm blackberry-maple loaf, Dr. Nora "
        "Lindholm fresh from preparing her autumn Six-University lectures, and lawfully cleared off-clock "
        "First Circuit clerk Tobias Marsh up the pine steps for wholly trigger-free Dr. Miriam Hale's "
        "late-August farewell before Monday's Boston Logan flight, I pour every mug cleanly and let real "
        "Vermont warmth fill the porch without a single grandiose speech."
    )
    s314 = "\n".join([
        "EXT. ROUTE 12 CEDAR CABIN PORCH - LATE AFTERNOON",
        "",
        "Late-August gold slants across Green Mountain pines and eight neatly taped BASEL - SEPT 1 shipping cartons stacked by the screen door. Five steaming Briggs dark Sumatran mugs sit beside Ruth's warm blackberry-maple loaf, Beat Sixteen's card, and Konrad's intact Bern slip as Prof. Gert, Tobias Marsh, Nora, and Dr. Miriam Hale gather along the cedar rail. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "late_august_golden_sun_over_eight_packed_basel_cartons",
                "atmosphere": "warm_unsentimental_vermont_farewell_forty_eight_hours_before_atlantic_departure",
            },
            cause="Ten quiet summer weeks close cleanly as friends gather for Miriam's pre-Basel farewell",
        ),
        "",
        "PROF. GERT",
        "Slice thick before the bees claim Ruth's blackberry loaf, everyone! Before anyone turns teary on this cedar rail, hear two bright late-August footnotes off Montpelier's register! First: Provost Carolyne Ostrowski emailed at noon confirming that BOTH of Amherst's honestly deferred doctoral fellows moved into full Autumn 2027 offices this week without one dirty bailout! Second: Helvetia-Rhein just passed Europe's sixty-day zero-friction portal audit cleanly across Germany, Austria, and Switzerland, and restitution checks are already landing in borrowers' mailboxes!",
        "",
        "NORA",
        "And yes, Arthur, I survived ten whole weeks of ordinary quiet Tuesdays without inventing a scandal! My autumn Six-University seminar opened with forty-two graduate students enrolled, forty-one thousand public audit downloads on the counter, AND two of Christoph Baumann's bridged Zurich fellows already emailed asking for Miriam's Week One Basel reading list! You are walking straight into a live room over there, Doctor Hale!",
        "",
        "TOBIAS",
        "Strictly off-clock First Circuit clerk checking in with zero case chatter and one very practical luggage offer: my wagon stays parked at Boston South Station Monday afternoon if your two suitcases refuse to fit inside Konrad's trunk! Also, Judge Morales asked how our Vermont anthropologist's summer went, and I told her plainly that Europe stole our sharpest observer for thirteen honest months! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "emotional": "grounded_federal_clerkship_poise -> warm_loyal_sendoff_affection",
            },
            cause="Tobias joins the Route 12 farewell porch wholly off-clock during his First Circuit year",
        ),
        "",
        "Miriam laughs softly, clinking her steaming Briggs mug against Tobias, Nora, and Gert before resting her warm palm lightly beside Beat Sixteen's white card on the cedar table.",
        "",
        "MIRIAM",
        "Eight taped cartons, twelve weeks of European civic-anthropology notes, and not one regret about the ten weeks we just spent hiking Stowe trails and drinking honest coffee on these steps! Thank you for Ruth's blackberry loaf, Arthur, thank you for keeping my Tuesday lectures honest, Nora, and Tobias, keep Judge Morales smiling until October 2028!",
        "Now finish your mugs cleanly and head up the lane before sunset, all three of you; Konrad and I still owe ourselves one quiet Sunday night in this cedar cabin before Boston Logan on Monday afternoon.",
        "",
        "PROF. GERT",
        "Fair notice taken! Fly safe across salt water, Doctor Miriam Hale, teach fifteen countries what the remaining ten percent looks like, and Konrad, Ruth expects you at our kitchen table for Sunday soup every single month until October twenty-first, 2028 arrives! Come along, Tobias and Nora; give them their evening.",
    ])
    beats.append((p314, {
        "turn_metadata": {
            "beat_id": 314,
            "scene_title": "Ten Weeks Later, Eight Cartons",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-08-28T16:45:00Z",
            "in_world_day_label": "Saturday, August 28, 2027 - 4:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "70 days 3 hours 15 minutes",
            "calendar_check": "Advances monotonically +70d 3h 15m across summer from Beat 313 (Sat Jun 19 1:30 PM) to Sat Aug 28 4:45 PM EDT.",
            "why_cut_here": "Bridges ten honest summer weeks straight to Miriam's late-August departure weekend, paying off Amherst's 2 deferred fellows entering Autumn 2027, Europe's 60-day portal audit completion, Nora's 42-student seminar, and Tobias's First Circuit year.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Vermont circle wants a warm, unsentimental send-off for Miriam before Monday's Basel flight while leaving Konrad and Miriam their final private Sunday night",
                    "what_if_they_fail": "Mawkish farewells would cheapen thirteen real months of ocean ahead",
                    "why_now": "Forty-eight hours before Miriam's Monday Aug 30 Swissair flight out of Logan",
                },
                "value_charge_flip": "vermont_summer: golden_unhurried_presence -> tangible_threshold_of_thirteen_month_atlantic_parting",
                "active_opposition_and_clock": "Monday August 30 Logan Terminal E departure clock (48 hours) and Konrad's 14 remaining honest months on October 21, 2028 Bern censure.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Saying goodbye cleanly to an extraordinary shared year without turning real parting into melodrama.",
            "pressure_and_dilemma": "Celebrate how every friend's life thrived cleanly while stepping squarely toward thirteen real months across the Atlantic.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Amherst's 2 deferred fellows entered full Autumn 2027 fellowships", "Helvetia-Rhein cleared Europe's 60-day portal audit and restitution checks are mailing out", "Miriam flies out of Logan Terminal E Monday evening"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What exact day in October 2028 Miriam will walk back through Montpelier's cafe door"],
                    "nested_tom": ["Konrad hears Gert's monthly Sunday soup invitation as genuine family care for the 13 months ahead"],
                },
                "npc_miriam": {
                    "knows": ["Eight cartons are taped and ready", "Zurich's bridged fellows are waiting for her Week One reading list in Basel", "Tomorrow night is their last night together before salt water"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Which independent chairs she will be offered after completing Basel/Geneva"],
                    "nested_tom": ["Miriam feels deeply grateful that Gert and Ruth will keep Konrad anchored over winter"],
                },
            },
            "cause_and_effect": "Beat 313 launched ten quiet Vermont summer weeks -> Because summer closed cleanly with Amherst's fellows seated, Europe's portals audited, and eight cartons taped, Beat 314 delivers the Vermont circle's warm send-off -> Leaves Konrad and Miriam wholly alone for their final Sunday night before Logan.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Deliver a weeping fatherly speech about how empty Vermont will be",
                    "original_chosen_reaction": "Report Amherst's two fellows and Europe's 60-day audit cleanly, then briskly book Konrad for Ruth's monthly Sunday soup across the next fourteen months",
                    "new_light_reframe": "Shows practical, unsentimental Vermont community love carrying Konrad across his final year of Bern censure",
                    "voice_fingerprint_check": "Gruff, warm, zero-melodrama Vermont mentor cadence.",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Promise tearfully to visit Basel every other weekend",
                    "original_chosen_reaction": "Tease Gert that she survived ten quiet Tuesdays without inventing a scandal while noting 42 grad students and Zurich's bridged fellows",
                    "new_light_reframe": "Pays off Beat 313's post-crisis honesty cleanly with real growth",
                    "voice_fingerprint_check": "Dry, self-aware young professor cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet, unarmored fullness accepting both the pride of Miriam's European chair and the real ache of fourteen months ahead.",
                    "whole_life_pressure": "Driving Miriam to Boston Logan Monday afternoon, then settling into his second unaffiliated manuscript through October 2028.",
                    "sensory_perceptions": {"sight": "Eight taped BASEL - SEPT 1 cartons gleaming in late-August pine light", "hearing": "Gert booking him for Ruth's monthly Sunday soup", "touch_and_kinesthetics": "Warm cedar rail under his forearm", "smell": "Blackberry-maple loaf, Briggs coffee, and warm pine needles", "taste": "Sweet blackberry bread and dark Sumatran"},
                    "triggered_memories": ["Beat 279 watching Miriam sign Basel-Geneva at noon in blinding May light"],
                    "emotions": {"surface_emotion": "warm grounded steadiness", "hidden_underlying_emotion": "sharp tender ache beneath fierce pride in her"},
                    "needs": ["Give Miriam a completely unarmored, unforgettable final Sunday night before Monday's flight"],
                    "intentions": "See their friends gently down the pine lane and spend Sunday wholly with Miriam.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; luminous, clear-eyed gratitude standing squarely at the threshold of thirteen honest months.",
                    "whole_life_pressure": "Checking her passport, syllabus USB, and Swissair Terminal E departure time for Monday evening.",
                    "sensory_perceptions": {"sight": "Tobias, Nora, and Gert smiling easily along the pine rail", "hearing": "Gert's practical promise to keep Konrad fed on Sunday soup", "touch_and_kinesthetics": "Warm late-August sun across her hands beside Beat Sixteen's card", "smell": "Blackberries, spruce resin, and dark roast", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 270 climbing Alder Ridge from this exact gravel turnoff"],
                    "emotions": {"surface_emotion": "bright unhurried warmth", "hidden_underlying_emotion": "real tug beneath her ribs knowing how much she will miss this porch"},
                    "needs": ["Hold one completely unhurried final night with Konrad tomorrow before salt water starts"],
                    "intentions": "Wave their friends down the lane and claim Sunday wholly for the two of them.",
                    "internal_monologue": "Eight cartons taped, Amherst's fellows seated, Europe's portals open, and Arthur making sure Konrad eats Ruth's soup all winter. Tomorrow night belongs purely to us.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Warm granite affection watching Miriam launch cleanly into Europe.",
                    "whole_life_pressure": "Getting home before dusk with Ruth's empty cake tin.",
                    "sensory_perceptions": {"sight": "Late summer light turning birch tips early gold", "hearing": "Nora laughing over forty-two students", "touch_and_kinesthetics": "Warm mug held easy in weathered palms", "smell": "Blackberry loaf and pines", "taste": "Warm pastry"},
                    "triggered_memories": ["Beat 60 bringing hot cider down Route 12 after Season 1"],
                    "emotions": {"surface_emotion": "dry gruff warmth", "hidden_underlying_emotion": "deep pride in how cleanly his whole circle grew up"},
                    "needs": ["Leave Konrad and Miriam their final Sunday undisturbed"],
                    "intentions": "Herd Tobias and Nora gently down the gravel lane before sunset.",
                    "internal_monologue": "Fourteen months will pass faster than Konrad thinks if Ruth keeps soup on the stove every Sunday.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, spotless loyalty wholly free of any legal conflict.",
                    "whole_life_pressure": "Driving back to Boston Sunday evening ahead of Judge Morales's Monday chambers week.",
                    "sensory_perceptions": {"sight": "Eight Basel cartons lined neat by the screen door", "hearing": "Miriam teasing him about Judge Morales", "touch_and_kinesthetics": "Cool mug handle", "smell": "Warm blackberry bread", "taste": "Dark Sumatran"},
                    "triggered_memories": ["Beat 3 bringing a Honeycrisp into the rainy seminar library"],
                    "emotions": {"surface_emotion": "easy loyal grin", "hidden_underlying_emotion": "real affection realizing how far they all walked from North Hall"},
                    "needs": ["Wish Miriam well cleanly and leave them space before Monday"],
                    "intentions": "Head down the lane beside Gert and Nora cleanly.",
                    "internal_monologue": "From a Honeycrisp in a rainy library to First Circuit chambers and a chair in Basel. Not a bad two years.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; settled, confident young professor humor.",
                    "whole_life_pressure": "Monday morning Six-University faculty orientation before her first fall lectures.",
                    "sensory_perceptions": {"sight": "Miriam's quiet steadiness beside Konrad", "hearing": "Crickets warming up down the pine hollow", "touch_and_kinesthetics": "Warm sun across her shoulder", "smell": "Briggs coffee and late-August grass", "taste": "Sweet blackberry loaf"},
                    "triggered_memories": ["Beat 291 Miriam pulling her reins gently across from Briggs"],
                    "emotions": {"surface_emotion": "bright dry warmth", "hidden_underlying_emotion": "genuine gratitude for Miriam's friendship"},
                    "needs": ["Hug Miriam cleanly on the steps and give them Sunday night"],
                    "intentions": "Drive back to Montpelier with Gert before dusk.",
                    "internal_monologue": "Ten quiet Tuesdays survived intact, forty-two grad students waiting Monday, and Zurich's bridged fellows heading straight into Miriam's seminar.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s314},
        "player_handoff": {
            "active_dilemma": "Sunday night arrives inside the quiet Route 12 cedar cabin - their final night together before thirteen honest months across the Atlantic.",
            "prompt": "Spend your final unarmored Sunday night beside Miriam inside the cedar cabin before Monday's drive to Boston Logan.",
        },
    }))

    # =========================================================================
    # BEAT 315: Sun Aug 29, 2027 - 9:30 PM | Route 12 Cabin | "The Night Before Salt Water"
    # =========================================================================
    p315 = (
        "Advancing twenty-eight hours and forty-five minutes into a clear, cricket-hushed Sunday night at "
        "9:30 PM, August twenty-ninth inside our Route 12 cedar cabin nineteen hours before Miriam's Swissair "
        "flight departs Boston Logan Terminal E, I set two packed travel bags neatly beside the eight taped "
        "shipping cartons and lay Beat Sixteen's creased white index card, the face-up Briggs Coffee Roasters "
        "receipt, NEUP's clothbound hardcover, and my intact October twenty-first, 2028 Bern censure slip "
        "(fourteen honest months still untouched) flat beneath the shaded amber bedside lamp. Refusing both "
        "stoic distance and hollow promises that thirteen months across salt water will feel light, I tell "
        "wholly trigger-free Dr. Miriam Hale softly that every honest mile of the Atlantic belongs to two "
        "free adults who chose each other cleanly - and gather her unhurriedly against my chest as she steps "
        "into the warm lamplight."
    )
    s315 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Late-August crickets sing past open pine casements. Warm amber lamp light glows across Miriam's Swissair boarding pass, Beat Sixteen's creased white card, NEUP's hardcover, and Konrad's intact Bern slip as she sets her leather satchel down and steps smoothly into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_sunday_aug_29_amber_lamp_beside_open_late_summer_casements",
                "atmosphere": "deep_unarmored_pre_departure_intimacy_before_thirteen_atlantic_months",
            },
            cause="Konrad and Miriam share their final unhurried night together in Vermont before Monday's Logan flight",
        ),
        "",
        "MIRIAM",
        "Look at those two packed suitcases beside eight taped boxes and your intact October 2028 Bern slip resting right beside Beat Sixteen's card. Neither of us tried to shrink tomorrow by one inch, Konrad, and neither of us pretended thirteen months across salt water will not ache on cold November nights.",
        "I am going to write you real ink letters on thin blue Swiss airmail paper, argue over your second manuscript chapters across six time zones, and keep my own two feet planted cleanly in fifteen European ministries while you serve out every honest day of October twenty-first, 2028 right here without one favor asked. And tonight, for every single quiet hour before sunrise, not one ocean or flight number gets a key to this cabin. Come close to me, Konrad, and let me undo these dark linen buttons myself.",
        "",
        "She slides warm palms smoothly inside his open collar, rising onto her toes to press her warm mouth slowly and deeply onto his as his hands settle firmly along her waist. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "bright_unhurried_warmth -> deeply_present_unarmored_departure_tenderness",
                "physiological": "warm_even_breath_and_soft_steady_pulse_under_konrads_mouth",
            },
            cause="Wholly trigger-free Miriam meets Konrad with complete unhurried adult tenderness on the night before Basel",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, letting your lips linger warm across mine before you trace gently along the line of my jaw and down the quiet hollow of my throat. Slide this light shirt cleanly off your shoulders so I can press my palms flush against the warmth of your chest and memorize how steady your pulse runs against my fingertips.",
        "Yes... right there along the warm curve below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Slip both warm hands smoothly beneath the soft cotton along my waist and ribs and draw me all the way against you.",
        "",
        "Folded linen rests across the cedar bench as they sink together onto the heavy quilt beneath late-August starlight. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "warm_grounded_steadiness -> deeply_anchored_unarmored_love_across_distance",
            },
            cause="Konrad drops every vestige of stoic armor to meet Miriam completely present on their last night before salt water",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this August night. Ten months from two secret coffees on a rainy ridge, and every single touch inside this cabin stays wholly free, wholly awake, and wholly ours. Hold me close against you, kiss me slowly, and let the Green Mountains keep watch until Monday.",
    ])
    beats.append((p315, {
        "turn_metadata": {
            "beat_id": 315,
            "scene_title": "The Night Before Salt Water",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-08-29T21:30:00Z",
            "in_world_day_label": "Sunday, August 29, 2027 - 9:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 day 4 hours 45 minutes",
            "calendar_check": "Advances monotonically +1d 4h 45m from Beat 314 (Sat Aug 28 4:45 PM) to Sun Aug 29 9:30 PM EDT.",
            "why_cut_here": "Delivers the earned, unarmored emotional and soft-erotic adult centerpiece of their late-August departure week right before Monday afternoon's Logan Terminal E farewell.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want complete, unhurried physical and emotional presence before thirteen real months across the Atlantic",
                    "what_if_they_fail": "Armoring up early to cushion parting would steal their last honest night together",
                    "why_now": "Night before Monday August 30 Swissair departure out of Boston Logan",
                },
                "value_charge_flip": "pre_departure_ache: looming_separation -> deeply_anchored_unarmored_belonging",
                "active_opposition_and_clock": "Nineteen hours until Monday August 30 Boston Logan Terminal E departure for Basel/Geneva; fourteen honest months until October 21, 2028.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Loving completely without armor on the exact night before thirteen honest months of physical distance begin.",
            "pressure_and_dilemma": "Stay completely open to the ache and warmth of tonight rather than pulling back into safe stoicism.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Miriam leaves tomorrow afternoon for Basel/Geneva", "She will write real airmail letters and argue his second manuscript chapters across six time zones", "Zero triggers or strings sit anywhere between them"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["How fast October 21, 2028 will arrive once the winter snows clear"],
                    "nested_tom": ["Konrad knows Miriam chose both Europe and this room with completely open eyes"],
                },
                "npc_miriam": {
                    "knows": ["Fourteen honest months remain on Konrad's intact Bern censure", "Neither of them shrank the other's life by an inch"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What exact autumn rain will fall when she returns in October 2028"],
                    "nested_tom": ["Miriam feels Konrad's unarmored warmth completely matching hers without a single protective wall"],
                },
            },
            "cause_and_effect": "Beat 314 closed the Vermont friends' farewell -> Because Monday brings Boston Logan Terminal E and thirteen real months of salt water, Beat 315 gives two wholly free adults an unforgettable, unarmored night together -> Crisp HBO fade-to-black cuts straight to Logan Terminal E curbside Monday afternoon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Waver at the last minute and offer to cancel Basel so they never have to separate",
                    "original_chosen_reaction": "Name the real ache openly, promise blue Swiss airmail letters and chapter arguments across six time zones, and meet him in unhurried adult warmth",
                    "new_light_reframe": "Proves their bond thrives specifically because neither shrinks the other's work",
                    "voice_fingerprint_check": "Grounded, sensual, fiercely autonomous Dr. Miriam Hale voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Completely unarmored physical and emotional tenderness free of every old Zurich habit.",
                    "whole_life_pressure": "Tomorrow afternoon's three-hour drive down Interstate 89 and 93 to Boston Logan Terminal E.",
                    "sensory_perceptions": {"sight": "Golden lamp light across Miriam's face and Beat Sixteen's card", "hearing": "Late-August crickets outside dark pines", "touch_and_kinesthetics": "Warmth of her hands along his chest and soft breath along his cheek", "smell": "Pine night air and warm clean cotton", "taste": "Warm skin and soft lips"},
                    "triggered_memories": ["Beat 21 when Miriam first asked whether he could stay in a room without holding the wheel"],
                    "emotions": {"surface_emotion": "deep quiet tenderness", "hidden_underlying_emotion": "fierce aching love wholly at peace with letting her fly free"},
                    "needs": ["Hold Miriam wholly present until Monday morning"],
                    "intentions": "Be completely hers through every quiet hour until dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, deeply present adult love free of every shadow.",
                    "whole_life_pressure": "Monday 4:40 PM Logan Terminal E Swissair check-in for her September 1 Basel/Geneva arrival.",
                    "sensory_perceptions": {"sight": "Konrad's unguarded eyes in warm bedside light", "hearing": "Pine wind brushing the cedar eaves", "touch_and_kinesthetics": "His steady warm palms resting along her waist and spine", "smell": "Cedar wood and late summer night air", "taste": "Warm lips"},
                    "triggered_memories": ["Beat 278 resting beside Beat Sixteen's card the night before signing Basel-Geneva"],
                    "emotions": {"surface_emotion": "deep unhurried warmth", "hidden_underlying_emotion": "certainty that thirteen months across the Atlantic will only deepen what stands unrigged here"},
                    "needs": ["Memorize every quiet second beside Konrad tonight before salt water begins"],
                    "intentions": "Hold Konrad close until morning.",
                    "internal_monologue": "Thin blue Swiss airmail paper, six time zones, thirteen honest months, and not one hidden string anywhere on earth. Still choosing this room.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s315},
        "player_handoff": {
            "active_dilemma": "Fade cleanly past Sunday night into late Monday afternoon at Boston Logan Airport Terminal E curbside as Miriam's Swissair departure arrives.",
            "prompt": "Cut cleanly across the night and drive south to Boston Logan Terminal E curbside for Miriam's departure.",
        },
    }))

    # =========================================================================
    # BEAT 316: Mon Aug 30, 2027 - 4:40 PM | Boston Logan Terminal E Curbside | "Thirteen Honest Months"
    # =========================================================================
    p316 = (
        "Cutting cleanly across a nineteen-hour-and-ten-minute fade-to-black past Sunday night and the sunny "
        "drive down Interstate Eighty-Nine to late Monday afternoon at 4:40 PM, August thirtieth on the breezy "
        "departures curb outside Boston Logan Airport Terminal E, I lift Dr. Miriam Hale's two checked bags "
        "cleanly onto the silver luggage cart beside her leather Stowe satchel while Claire Hargrove and Dr. "
        "Rachel Solis stop by the curb for two brief, laughing minutes on their walk back from State Street "
        "to hug her goodbye and step discreetly clear. Standing square beside wholly trigger-free Miriam in "
        "bright harbor wind with Beat Sixteen's creased white index card flat inside my shirt pocket and "
        "fourteen honest months left on Bern, I keep zero theatrics and zero heavy speeches as she smiles "
        "up cleanly, promises thin blue airmail letters from Basel, and walks freely through the sliding "
        "international glass doors."
    )
    s316 = "\n".join([
        "FADE TO BLACK.",
        "",
        "EXT. BOSTON LOGAN AIRPORT TERMINAL E CURBSIDE - LATE AFTERNOON",
        "",
        "Harbor wind brightens the glass departures canopy. Claire Hargrove and Rachel Solis step up briskly beside Konrad's parked trunk and Dr. Miriam Hale's silver luggage cart, wrapping Miriam in quick warm hugs before stepping discreetly back toward the crosswalk. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_logan_terminal_e",
            magnitude=50,
            changes={
                "lighting": "bright_late_august_harbor_sun_over_terminal_e_glass",
                "atmosphere": "crisp_unsentimental_atlantic_departure_launching_thirteen_honest_months",
            },
            cause="Miriam prepares to board Swissair at Logan Terminal E for her Sept 1 Basel/Geneva chair",
        ),
        "",
        "CLAIRE HARGROVE",
        "Two minutes flat so we do not steal your curb, Doctor Hale! First, our four Massachusetts utility cities just logged seventy-nine-point-seven percent summer retention; second, NAIC's twenty-seven-state model committee already scheduled October working sessions across Richmond, Chicago, and Harrisburg! Give fifteen European ministries hell, Miriam!",
        "",
        "RACHEL SOLIS",
        "And if Christoph Baumann's Zurich fellows break my MIT open-source repository while testing European consent portals, tell them to open a clean pull request instead of emailing me at three AM! Safe flight across salt water, Miriam; we are keeping our eye on Konrad down Route Twelve!",
        "",
        "Claire and Rachel wave once and vanish smoothly toward the silver-line walkway. Harbor breeze catches Miriam's dark linen blazer as she turns straight back to Konrad beside the sliding glass doors, dark eyes clear, dry-humored, and wholly unafraid. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "logan_terminal_e_departing_for_basel_geneva",
                "emotional": "deeply_present_unarmored_departure_tenderness -> radiant_clear_eyed_atlantic_launch",
                "social_relational": "departing_autonomously_for_13_month_basel_geneva_chair_choosing_konrad_freely",
            },
            cause="Wholly trigger-free Dr. Miriam Hale departs Boston Logan freely for her 13-month Basel/Geneva chair",
        ),
        "",
        "MIRIAM",
        "Look at you standing right on this windy airport curb without making one solemn European speech about fate! Thank you for last night, Konrad, and thank you for driving two hundred miles south with zero sad songs on the radio.",
        "Hear our clean agreement before I step past security: thin blue Swiss airmail letters every second Sunday, zero shrinking either of our work across six time zones, Ruth's soup every month in Montpelier, AND you serve every single remaining day until October twenty-first, 2028 without asking Bern for one unearned hour! Because when October 2028 clears cleanly, I am walking back into Briggs Coffee Roasters on my own two feet to see whether Vermont gravel still ruins my boots!",
        "",
        "She rises onto her toes once, kissing him warm and unhurried in the harbor breeze, her thumb brushing lightly over his breast pocket where Beat Sixteen's creased white index card sits flat.",
        "",
        "MIRIAM",
        "Fourteen honest months until Bern closes, thirteen honest months across salt water, and not one hidden string anywhere between Boston and Basel. Still choosing the room, Konrad. See you in October 2028.",
        "",
        "Miriam wheels her silver luggage cart smoothly through the sliding glass doors of Terminal E, glancing back once with a luminous, wholly free smile before disappearing into the bright international hall. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "logan_terminal_e_curbside",
                "emotional": "deeply_anchored_unarmored_love_across_distance -> austere_serene_thirteen_month_resolve",
            },
            cause="Konrad watches Miriam depart freely into Terminal E, beginning his honest final fourteen months through October 21, 2028",
        ),
    ])
    beats.append((p316, {
        "turn_metadata": {
            "beat_id": 316,
            "scene_title": "Thirteen Honest Months",
            "location_id": "loc_logan_terminal_e",
            "in_world_timestamp": "2027-08-30T16:40:00Z",
            "in_world_day_label": "Monday, August 30, 2027 - 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 10 minutes",
            "calendar_check": "Advances monotonically +19h 10m from Beat 315 (Sun Aug 29 9:30 PM) to Mon Aug 30 4:40 PM EDT via crisp FADE TO BLACK.",
            "why_cut_here": "Executes the earned, unsentimental Logan Terminal E departure, cleanly launching the Final Season Epilogue time-skip across her 13-month Basel/Geneva European year straight to October 2028!",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Miriam want to part cleanly in broad daylight without melodrama, honoring both her 13-month European chair and his intact October 21, 2028 Bern completion",
                    "what_if_they_fail": "Clinging or dramatizing the curb would betray ten months of unrigged adult equality",
                    "why_now": "Monday August 30 4:40 PM Swissair boarding window at Logan Terminal E ahead of Sept 1 Basel opening",
                },
                "value_charge_flip": "shared_vermont_year: physical_closeness -> honest_thirteen_month_atlantic_passage",
                "active_opposition_and_clock": "Thirteen honest months across the Atlantic and fourteen honest months until Saturday, October 21, 2028 Bern censure completion.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Watching the woman you love walk freely through international glass while honoring fourteen remaining months of lawful exile without asking one shortcut.",
            "pressure_and_dilemma": "Stand steady in Boston wind holding faith in real time and real distance until October 21, 2028 arrives honestly.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Miriam departed cleanly for Basel/Geneva", "Fourteen honest months remain until Saturday October 21, 2028", "Claire and Rachel keep Massachusetts's four cities thriving"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What exact second-year milestones every friend will achieve across the next fourteen months"],
                    "nested_tom": ["Konrad knows Miriam left wholly free and wholly committed to meeting him again on honest ground"],
                },
                "npc_miriam": {
                    "knows": ["She is stepping straight into 15 European ministries starting Sept 1", "She promised blue Swiss airmail letters every second Sunday and Briggs Coffee Roasters in October 2028"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["How her European work will reshape her offers by October 2028"],
                    "nested_tom": ["Miriam knows Konrad will serve every last day of October 2028 without a single shortcut"],
                },
            },
            "cause_and_effect": "Beat 315 gave them an unforgettable unarmored final night -> Because Monday afternoon brought Logan Terminal E cleanly, Beat 316 lets Miriam walk freely toward Basel and Geneva while Konrad stands steady on honest ground -> Clean Epilogue leap straight across 13 honest months to Friday, October 20, 2028!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Sob dramatically at the gate and drop her suitcase twice looking back",
                    "original_chosen_reaction": "Tease him about Vermont gravel ruining her boots, promise thin blue airmail letters every second Sunday, kiss him warm once, and walk cleanly through glass",
                    "new_light_reframe": "Elevates parting into mature HBO dignity where autonomy and deep love reinforce each other",
                    "voice_fingerprint_check": "Dry-humored, warm, razor-clear Dr. Miriam Hale voice.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Make a tearful speech praising Miriam as a hero",
                    "original_chosen_reaction": "Joke that Zurich's fellows better open a clean GitHub pull request instead of emailing her at 3 AM",
                    "new_light_reframe": "Keeps the airport curb grounded in real working friendship",
                    "voice_fingerprint_check": "Crisp, witty quantitative engineer voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Austere, grounded stillness holding both real ache and fierce pride as the sliding glass doors close behind Miriam.",
                    "whole_life_pressure": "Three-hour solitary drive back up Interstate 93 and 89 to his quiet cedar desk off Route 12.",
                    "sensory_perceptions": {"sight": "Miriam's luminous smile turning once past the sliding Terminal E glass", "hearing": "Jet turbines and Boston harbor breeze", "touch_and_kinesthetics": "Warmth of her brief thumb brush over Beat Sixteen's card at his breast pocket", "smell": "Salt harbor air and tarmac warmth", "taste": "Dry summer air"},
                    "triggered_memories": ["Beat 16 standing in cold October wind on Alder Ridge overlook"],
                    "emotions": {"surface_emotion": "composed serene resolve", "hidden_underlying_emotion": "quiet raw ache softened by absolute trust"},
                    "needs": ["Serve out the final fourteen honest months cleanly and finish his second unaffiliated manuscript"],
                    "intentions": "Drive back north to Vermont and keep every word unbroken until October 21, 2028.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, sovereign stride entering her European year wholly free.",
                    "whole_life_pressure": "Checking her two bags at Swissair counter before 5:15 PM boarding call.",
                    "sensory_perceptions": {"sight": "Konrad standing tall and calm beside the sunlit departure curb", "hearing": "Terminal boarding chimes echoing inside glass", "touch_and_kinesthetics": "Cool chrome luggage handle steady beneath her palm", "smell": "Airport coffee and harbor wind", "taste": "Warm trace of his kiss"},
                    "triggered_memories": ["Beat 279 signing Basel-Geneva at noon knowing salt water was real"],
                    "emotions": {"surface_emotion": "luminous clear-eyed courage", "hidden_underlying_emotion": "deep steady certainty that October 2028 will bring them right back to Briggs Coffee Roasters"},
                    "needs": ["Board cleanly for Basel and write her first blue airmail letter from Switzerland"],
                    "intentions": "Step through international security and begin fifteen countries' civic work cleanly.",
                    "internal_monologue": "Thirteen honest months across salt water, thin blue airmail letters, and two free adults still choosing the room. See you in October 2028, Konrad.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, unsentimental gratitude for two friends who changed Massachusetts permanently.",
                    "whole_life_pressure": "Heading back to State Street before heading home to her smaller, peaceful apartment.",
                    "sensory_perceptions": {"sight": "Konrad standing straight as Miriam walks into Terminal E", "hearing": "Harbor wind whipping past departures", "touch_and_kinesthetics": "Light cotton blazer snapping in the breeze", "smell": "Ocean breeze", "taste": "Clean air"},
                    "triggered_memories": ["Beat 114 sprinting Kendall snow alongside Tobias"],
                    "emotions": {"surface_emotion": "warm brisk poise", "hidden_underlying_emotion": "deep admiration watching two adults part without drama"},
                    "needs": ["Give Konrad space on the curb and keep Massachusetts thriving cleanly"],
                    "intentions": "Walk back toward the Silver Line beside Rachel.",
                    "internal_monologue": "Not a single shortcut from Montpelier to Logan. Thirteen months will fly by before they know it.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp, affectionate loyalty watching Miriam launch cleanly into Europe.",
                    "whole_life_pressure": "Reviewing Q3 transparent voluntary outreach curves against Julian Ferrara's first commercial open pilot.",
                    "sensory_perceptions": {"sight": "Miriam laughing once at her GitHub pull-request joke", "hearing": "Distant shuttle bus brakes", "touch_and_kinesthetics": "Warm late-August sun on her shoulders", "smell": "Harbor breeze", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 290 pushing open-denominator-audit v1.0 live"],
                    "emotions": {"surface_emotion": "bright wry warmth", "hidden_underlying_emotion": "quiet pride in the whole Vermont-Boston circle"},
                    "needs": ["Keep an honest eye on Konrad's Vermont winters alongside Gert and Claire"],
                    "intentions": "Head back to State Street beside Claire.",
                    "internal_monologue": "Safe flight, Doctor Hale. We will keep the open repository running spotless until October 2028.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s316},
        "player_handoff": {
            "active_dilemma": "Miriam walks freely through Boston Logan Terminal E into her thirteen-month Basel/Geneva European year while fourteen honest months remain on Konrad's intact Bern censure.",
            "prompt": "Execute the earned Final Season Epilogue time-skip across thirteen honest months straight to Friday, October 20, 2028 - the eve of Bern's lawful completion.",
        },
    }))

    return beats


def build_beats_317_to_320() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 317-320 (GRAND SERIES FINALE EPILOGUE: Fri Oct 20 -> Sun Oct 22, 2028)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 317: Fri Oct 20, 2028 - 3:30 PM | Montpelier Reading Room | "Thirteen Months Later"
    # =========================================================================
    p317 = (
        "Executing our earned Final Season Epilogue leap across four hundred sixteen days, twenty-two hours, "
        "and fifty minutes of thirteen honest months across the Atlantic straight to a blazing-gold Friday "
        "afternoon at 3:30 PM, October twentieth, 2028 inside Montpelier's sunlit municipal public reading room "
        "wholly off Alder Ridge campus grounds (my permanent campus ban still honored to the inch two full "
        "years later), I set a tied bundle of thin blue Swiss airmail letters from Basel and Geneva beside "
        "the second clothbound printing of On Social Gravity and Unrigged Choice (still printing Julian "
        "Ferrara's signed dissent beside Chapter Four, with every pre-October-twenty-first-2028 royalty dollar "
        "audited clean into public open-data library escrow), my completed second unaffiliated manuscript, and "
        "my worn October twenty-first, 2026 Bern censure slip on its very last afternoon. Sitting beside Prof. "
        "Gert, newly minted Burlington appellate litigator Tobias Marsh fresh off completing his spotless First "
        "Circuit federal clerkship, and tenure-track Six-University Assistant Professor Dr. Nora Lindholm as "
        "Boston, Geneva, Zurich, and Bern connect live on speaker, I receive the final formal transmission of "
        "my two-year Swiss federal sanction without a single day ever shaved off."
    )
    s317 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON",
        "",
        "Blazing October 2028 maples frame tall municipal windows. A tied bundle of thin blue Swiss airmail letters sits beside NEUP's second printing, Konrad's finished second manuscript, and his worn October 21, 2026 Bern slip as Prof. Gert, Tobias Marsh, and Dr. Nora Lindholm gather around speakerphones linking Claire, Rachel, Sabine Hofstetter, Christoph Baumann, and Bern Chair Dr. Claudia Steiner. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=50,
            changes={
                "lighting": "blazing_october_20_2028_autumn_gold_across_municipal_oak",
                "atmosphere": "solemn_joyful_eve_of_honest_two_year_censure_completion",
            },
            cause="Thirteen honest months pass across the Atlantic to Friday October 20, 2028 - the eve of Bern's lawful two-year completion",
        ),
        "",
        "PROF. GERT",
        "Twenty-four full months tomorrow morning, Konrad, not one day commuted, your Alder Ridge ban still spotless to the inch, my Emeritus pension still proudly forfeited, and Ruth still swears your appetite for winter split-pea soup improved my Sundays immeasurably! Now let Boston and Europe put October 2028 onto the public shelf!",
        "",
        "TOBIAS",
        "First Circuit federal clerkship under Judge Morales completed with zero marks on the record, Burlington public-interest appellate office opened cleanly last month, AND I can finally talk shop over Vermont coffee without checking a chambers wall! Proud to sit beside you today, Konrad! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "social_relational": "completed_first_circuit_clerkship_spotless_and_launched_burlington_appellate_practice",
                "emotional": "warm_loyal_sendoff_affection -> seasoned_unhurried_pride",
            },
            cause="Tobias Marsh finishes his First Circuit clerkship spotless and opens Burlington appellate practice",
        ),
        "",
        "NORA",
        "Tenure-track Assistant Professor of Open Econometrics across Six-University signed last spring, sixty-eight thousand downloads on the open audit ledger, AND Provost Carolyne Ostrowski sent warm regards confirming Amherst's two honestly deferred Autumn 2027 fellows are now thriving second-year doctoral scholars publishing open utility math! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "social_relational": "tenure_track_assistant_professor_six_university_open_econometrics_68000_downloads",
                "emotional": "candid_restless_post_campaign_honesty -> grounded_luminous_scholarly_command",
            },
            cause="Nora thrives in her NDA-free Six-University professorship with Amherst's two deferred fellows now thriving second-year scholars",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "From State Street, Konrad: Massachusetts's four Open Utility cities hold seventy-nine-point-eight percent, NAIC's twenty-seven-state Zero-PII Floor has now been adopted in practice across THIRTY-ONE states off Rachel's free MIT code while Texas lawfully holds its own commercial path, AND Rachel's mother sends her love from Somerville!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "And from Geneva and Zurich beside Dr. Christoph Baumann: Helvetia-Rhein's thirty-eight-point-four-million borrower restitution pool stands audited ninety-seven percent disbursed across Germany, Austria, and Switzerland, all six scrubbed 2024 clients remain permanently sealed under Article Forty-Seven, AND all EIGHTEEN bridged Zurich PhD fellows are graduating or thriving on pure public science! Now hear Bern Chair Dr. Claudia Steiner close the ledger cleanly!",
        "",
        "DR. CLAUDIA STEINER (OVER SPEAKER)",
        "Bern Federal Science Foundation Docket 2026-4418, FINAL COMPLETION CERTIFICATE transmitting onto Montpelier's public clerk printer right now! Effective zero-zero-zero-zero Central European Time tomorrow, Saturday, October twenty-first, 2028, Mr. Konrad Lindner's two-year Swiss research censure EXPIRES LAWFULLY IN FULL! Twenty-four exact months served, ZERO days commuted, ZERO violations, one hundred percent pre-October-2028 royalties audited clean into open library escrow! As Senior Deputy Prosecutor Annika Vogel promised you in December 2026: Europe still has room for honest work. Congratulations cleanly earned, Dr. Lindner! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=100,
            changes={
                "emotional": "austere_serene_thirteen_month_resolve -> profound_quiet_earned_exoneration",
                "knowledge_gained": "bern_two_year_censure_completion_certificate_issued_for_oct_21_2028_zero_days_commuted",
            },
            cause="Bern formally certifies Konrad's full 24-month censure completion effective Oct 21, 2028 with zero shortcuts",
        ),
    ])
    beats.append((p317, {
        "turn_metadata": {
            "beat_id": 317,
            "scene_title": "Thirteen Months Later",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2028-10-20T15:30:00Z",
            "in_world_day_label": "Friday, October 20, 2028 - 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "416 days 22 hours 50 minutes",
            "calendar_check": "Advances monotonically +416d 22h 50m across Miriam's 13-month Basel/Geneva year from Beat 316 (Mon Aug 30, 2027 4:40 PM) to Fri Oct 20, 2028 3:30 PM EDT (verified 2028 leap-year calendar: Oct 20, 2028 = Friday).",
            "why_cut_here": "Opens the October 2028 Epilogue by paying off every single five-season thread honestly - Amherst's 2 deferred fellows now thriving second-year scholars, Tobias finishing First Circuit spotless, Nora tenure-track with 68k downloads, NAIC adopted across 31 states while Texas holds its path, Helvetia-Rhein 97% disbursed, Zurich's 18 fellows thriving, 6 clean clients still sealed, Gert's pension still gone, Alder Ridge ban still honored - culminating in Bern's lawful Oct 21, 2028 completion certificate!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire transatlantic circle wants to witness Konrad lawfully close every single day of his 24-month Bern censure without a single unearned favor",
                    "what_if_they_fail": "Zero institutional threat left; the payoff is watching genuine time and discipline vindicate honest work",
                    "why_now": "Eve of Saturday, October 21, 2028 - exact two-year anniversary of Beat 39 (Wednesday, October 21, 2026)",
                },
                "value_charge_flip": "two_year_exile: active_swiss_censure -> lawfully_completed_with_zero_shortcuts",
                "active_opposition_and_clock": "Zero active institutional triggers; 8.5 hours until 00:00 CET Saturday, October 21, 2028 lawful censure expiration.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Receiving lawful completion after twenty-four exact months without diminishing a single permanent scar paid along the way.",
            "pressure_and_dilemma": "Stand wholly inside an earned new chapter while waiting for tomorrow morning across from Briggs Coffee Roasters.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Bern formally certified his 24-month censure expires cleanly at 00:00 CET Oct 21, 2028", "Every friend across Vermont, Boston, Geneva, and Zurich thrived cleanly", "All permanent scars remain honored honestly"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["That Miriam already landed and plans to walk into Montpelier's cafe tomorrow morning carrying fresh Briggs dark Sumatran beans"],
                    "nested_tom": ["Konrad remembers Miriam's Beat 316 Logan curb promise about Briggs Coffee Roasters in October 2028"],
                },
                "npc_prof_gert": {
                    "knows": ["Konrad served all 24 exact months cleanly", "Ruth's winter Sunday soups kept him anchored all year"],
                    "falsely_believes": [],
                    "hides": ["A quiet twinkle knowing Miriam texted Ruth her arrival flight"],
                    "must_not_know": ["Which exact post-Basel offer Miriam is bringing across the pine table tomorrow"],
                    "nested_tom": ["Gert lets Miriam deliver her own homecoming surprise cleanly tomorrow morning"],
                },
            },
            "cause_and_effect": "Beat 316 watched Miriam depart freely into Terminal E -> Because thirteen honest months of craft, blue airmail letters, and uncompromised compliance passed cleanly, Beat 317 delivers Bern's lawful Oct 21, 2028 Completion Certificate -> Sets up Saturday morning's exact two-year anniversary across from Briggs Coffee Roasters.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Announce dramatically that Alder Ridge decided to restore Konrad's badge and Gert's pension as a happy reward",
                    "original_chosen_reaction": "State proudly that his pension stays gone, Konrad's campus ban stays spotless to the inch, and Ruth's split-pea soup improved his Sundays immeasurably",
                    "new_light_reframe": "Locks the five-season HBO moral spine in stone: zero cheap resets of permanent costs",
                    "voice_fingerprint_check": "Dry, granite Vermont mentor warmth.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Claim all fifty states eventually surrendered to Massachusetts's model",
                    "original_chosen_reaction": "Report realistic adoption across 31 states in practice while noting Texas lawfully keeps its own commercial path",
                    "new_light_reframe": "Sustains razor-realistic institutional worldbuilding straight into the Epilogue",
                    "voice_fingerprint_check": "Unsentimental, exact Massachusetts public-audit voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, profound steadiness watching twenty-four exact months close cleanly on municipal oak with zero shortcuts anywhere behind him.",
                    "whole_life_pressure": "Waiting for tomorrow morning October 21, 2028 and wondering when Miriam's Basel flight lands.",
                    "sensory_perceptions": {"sight": "Blazing October maples and his tied ribbon bundle of blue Swiss airmail letters", "hearing": "Claudia Steiner echoing Annika Vogel's exact December 2026 promise", "touch_and_kinesthetics": "Warm crisp paper sliding off Montpelier's public clerk printer", "smell": "Autumn dry leaves and library oak", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 120 Dr. Annika Vogel telling him Europe would still have room for honest work when October 2028 arrives"],
                    "emotions": {"surface_emotion": "austere serene gratitude", "hidden_underlying_emotion": "quiet rising joy realizing tomorrow morning the two-year clock is finally paid in full"},
                    "needs": ["Walk into Saturday morning October 21 cleanly across from Briggs Coffee Roasters"],
                    "intentions": "Collect his stamped completion certificate cleanly and thank Gert, Tobias, and Nora.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, quiet fulfillment watching his former ethics adversary become one of the cleanest scholars he has ever known.",
                    "whole_life_pressure": "Keeping a straight face about Ruth's Sunday morning sourdough loaf for Beat 320.",
                    "sensory_perceptions": {"sight": "Konrad's calm fingers holding the fresh Bern certificate beside his worn 2026 slip", "hearing": "Sabine reporting 97% restitution disbursed across Europe", "touch_and_kinesthetics": "Steady warmth in his palms", "smell": "Autumn maple breeze", "taste": "Ginger tea"},
                    "triggered_memories": ["Beat 4 first testing Konrad outside his frosted office door two Octobers ago"],
                    "emotions": {"surface_emotion": "dry gruff pride", "hidden_underlying_emotion": "deep quiet joy watching the circle stand complete"},
                    "needs": ["Let tomorrow morning belong completely to Konrad and Miriam"],
                    "intentions": "Shake Konrad's hand cleanly and save Ruth's sourdough for Sunday porch steps.",
                    "internal_monologue": "Two Octobers ago I thought he was a clever European parlor trickster. Today Bern certifies twenty-four exact months paid in full without one cut corner.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded, seasoned attorney poise wholly at ease with his Vermont friends.",
                    "whole_life_pressure": "Preparing his first Burlington public-interest appellate brief for November.",
                    "sensory_perceptions": {"sight": "Konrad's completed second manuscript bound neatly beside blue Swiss envelopes", "hearing": "Nora's proud mention of Amherst's thriving second-year fellows", "touch_and_kinesthetics": "Relaxed posture leaning back in municipal oak", "smell": "Library shelves and crisp autumn air", "taste": "Plain coffee"},
                    "triggered_memories": ["Beat 9 demanding the exact same evidentiary standard on a rain-soaked balcony"],
                    "emotions": {"surface_emotion": "warm seasoned pride", "hidden_underlying_emotion": "deep gratitude that their friendship survived every bar wall spotless"},
                    "needs": ["Toast Konrad's lawful completion cleanly and drop by Route 12 Sunday morning"],
                    "intentions": "Walk out into October sun beside Nora and Gert.",
                    "internal_monologue": "First Circuit finished spotless, Burlington practice open, and Konrad served every single day without asking for mercy. Good to be home.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, self-assured professor poise wholly free of Beat 1's bitter scorekeeping.",
                    "whole_life_pressure": "Grading mid-semester open-econometrics replication papers for her Six-University seminar.",
                    "sensory_perceptions": {"sight": "Bern's completion certificate sliding fresh out of the clerk's tray", "hearing": "Sabine naming all 18 bridged Zurich fellows thriving cleanly", "touch_and_kinesthetics": "Calm fingers resting flat beside her notebook", "smell": "Crisp autumn oak", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 238 realizing the room did not feel empty anymore"],
                    "emotions": {"surface_emotion": "warm wry joy", "hidden_underlying_emotion": "genuine love for the whole Vermont table"},
                    "needs": ["Celebrate Konrad cleanly without spoiling Miriam's morning arrival"],
                    "intentions": "Confirm Sunday morning's porch stop with Gert and Tobias.",
                    "internal_monologue": "Sixty-eight thousand downloads, Amherst's two fellows thriving, and Bern closing Konrad's ledger clean. Worth every sleepless night.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; bright, independent calm returning home from thirteen honest months in Basel and Geneva as a full equal (now age 26).",
                    "whole_life_pressure": "Checking her Burlington Airport rental sedan trunk for her Swiss notebooks and heading straight toward Briggs Coffee Roasters tomorrow morning.",
                    "sensory_perceptions": {"sight": "Red and gold Vermont autumn maples sweeping past Interstate 89", "hearing": "Gravel crunching under tires toward Montpelier", "touch_and_kinesthetics": "Leather steering wheel familiar beneath her palms", "smell": "Crisp October mountain air", "taste": "Plain black coffee"},
                    "triggered_memories": ["Beat 316 promising Konrad on the Logan curb she would walk back into Briggs Coffee Roasters in October 2028"],
                    "emotions": {"surface_emotion": "luminous quiet anticipation", "hidden_underlying_emotion": "deep joyful certainty walking back into the cafe completely on her own two feet"},
                    "needs": ["Buy two fresh bags of dark Sumatran at Briggs tomorrow morning and walk straight through the cafe door"],
                    "intentions": "Sleep early in Montpelier tonight and surprise Konrad across from Briggs at 10:15 AM Saturday.",
                    "internal_monologue": "Thirteen honest months across salt water, fifteen European ministries written in plain language, and tomorrow morning at ten-fifteen I buy coarse-grind dark Sumatran across the street with both receipts face-up.",
                    "offscreen_activity": "Arrives quietly back in Vermont after completing her 13-month Basel/Geneva chair, planning to visit Briggs Coffee Roasters tomorrow morning.",
                },
            ],
        },
        "screenplay_beat": {"script": s317},
        "player_handoff": {
            "active_dilemma": "Saturday, October 21, 2028 dawns - the exact two-year completion day of Konrad's intact Bern censure - bringing him back to Montpelier's corner cafe across from Briggs Coffee Roasters.",
            "prompt": "Step into Saturday morning, October 21, 2028 across from Briggs Coffee Roasters with Bern's stamped Completion Certificate in your hand.",
        },
    }))

    # =========================================================================
    # BEAT 318: Sat Oct 21, 2028 - 10:15 AM | Montpelier Corner Cafe | "Twenty-Four Months Paid in Full"
    # =========================================================================
    p318 = (
        "Advancing eighteen hours and forty-five minutes to bright, crisp Saturday morning at 10:15 AM, "
        "October twenty-first, 2028 - two exact years to the day after Bern entered my Swiss censure - inside "
        "the sunlit wooden back booth of Montpelier's corner cafe directly across from Briggs Coffee Roasters, "
        "I set Bern's freshly stamped Completion Certificate squarely atop my worn October twenty-first, 2026 "
        "censure slip beside Beat Sixteen's creased white index card and NEUP's clothbound hardcover. Answering "
        "Dr. Evelyn Park's brief celebratory Cambridge call confirming my first lawful unencumbered "
        "post-October-2028 royalty ledger and European translation edition while reading a dry two-line public "
        "actuarial note from Julian Ferrara, FSA, I look up sharply the exact instant the storefront bell chimes "
        "and wholly trigger-free Dr. Miriam Hale walks straight across the sunlit pine floor carrying two "
        "freshly weighed bags from Briggs Coffee Roasters and two face-up paper receipts."
    )
    s318 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - MORNING",
        "",
        "Crisp October 21, 2028 sunlight pours across Briggs Coffee Roasters opposite the window. Bern's stamped Completion Certificate rests cleanly atop Konrad's worn 2026 censure slip beside Beat Sixteen's card as Dr. Evelyn Park wraps a bright Cambridge call on speakerphone.",
        "",
        "DR. EVELYN PARK (OVER SPEAKER)",
        "Happy October twenty-first, Dr. Lindner! Every single pre-October-2028 royalty dollar audited spotless into public open-data library escrow, our first unencumbered post-censure accounting period opens cleanly this morning, AND Basel and Frankfurt presses just cleared your German-French translation rights alongside Julian Ferrara's intact six-page dissent! Oh, and Mr. Ferrara sent one dry two-line public note for your desk: 'Congratulations on serving twenty-four exact months cleanly, Lindner. Northstar's open voluntary multi-comorbidity program just beat Worcester by one-point-four points in broad daylight. See you in print.' Good morning, Vermont!",
        "",
        "The speaker clicks quiet. Moments later the brass storefront bell chimes crisp. Wholly trigger-free Dr. Miriam Hale, now twenty-six, strides across the sunlit pine carrying two weighed paper bags of coarse-grind dark Sumatran beans from Briggs Coffee Roasters and lays both receipts face-up beside Bern's Completion Certificate. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=100,
            changes={
                "location": "montpelier_cafe",
                "age": 26,
                "emotional": "luminous_quiet_anticipation -> radiant_dry_humored_homecoming_parity",
                "social_relational": "returned_autonomously_from_completed_13_month_basel_geneva_chair_as_independent_equal",
            },
            cause="Wholly trigger-free Dr. Miriam Hale (age 26) returns independently from Basel/Geneva on the exact day Konrad's 24-month Bern censure lawfully completes",
        ),
        "",
        "MIRIAM",
        "Dark Sumatran from the roaster behind the Montpelier hardware store. Whole bean, coarse grind, zero milk, BOTH store receipts face-up on oak, and before you look noble across that table, thirteen months of Swiss Federal Railways have permanently ruined my tolerance for Vermont gravel potholes!",
        "Look at that certificate sitting square over your worn 2026 slip, Konrad: twenty-four exact months paid in full, zero early commutation favors, zero campus trespass, and Julian Ferrara still trying to beat Massachusetts fair and square in daylight. Tell me straight: how does it feel to hold a blank calendar with zero levers left anywhere on earth?",
        "",
        "She slides neatly onto the opposite wooden bench, resting two crisp cream envelopes cleanly beside the fresh Briggs bags with sparkling, unsentimental honesty.",
        "",
        "MIRIAM",
        "Before we drive down Route Twelve to unpack, put everything in plain daylight just like we always did. Thirteen months across fifteen ministries landed two wholly NDA-free chairs: an endowed comparative civic-ethnography professorship in Montreal, OR a joint visiting chair between Geneva and Boston. Zero strings, and zero decision owed until December!",
        "Here is the only real question nagging at me since Burlington last night, Konrad, so skip neat proverbs: we survived two years of courts, trustees, Senate floors, and thirteen real months of salt water without flinching. Do two stubborn adults who built all of that still remember how to share one ordinary Saturday afternoon without a crisis holding the ceiling up?",
        "",
        "She reaches across the sunlit pine, laying her warm open palm squarely over the back of his hand right beside Beat Sixteen's creased white index card, smiling bright and utterly unguarded. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "location": "montpelier_cafe",
                "emotional": "profound_quiet_earned_exoneration -> luminous_unarmored_reunion_joy",
            },
            cause="Konrad meets returned, wholly free Dr. Miriam Hale across from Briggs Coffee Roasters on the exact day Bern expires",
        ),
        "",
        "MIRIAM",
        "Pick up our two bags of dark Sumatran, Dr. Lindner, and let us drive down Route Twelve to find out.",
    ])
    beats.append((p318, {
        "turn_metadata": {
            "beat_id": 318,
            "scene_title": "Twenty-Four Months Paid in Full",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2028-10-21T10:15:00Z",
            "in_world_day_label": "Saturday, October 21, 2028 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "18 hours 45 minutes",
            "calendar_check": "Advances monotonically +18h 45m from Beat 317 (Fri Oct 20, 2028 3:30 PM) to Sat Oct 21, 2028 10:15 AM EDT (exact 24-month anniversary of Beat 39 Wed Oct 21, 2026!).",
            "why_cut_here": "Pays off Beat 1's exact opening coffee line, Julian Ferrara's honest open commercial competition, Evelyn Park's first lawful unencumbered royalty period, and Miriam's independent return from Basel/Geneva on the exact day Bern expires!",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want to meet again across from Briggs Coffee Roasters wholly as unencumbered equals testing ordinary unrigged life together",
                    "what_if_they_fail": "Treating reunion like a fairy-tale trophy instead of real daily partnership would ring false",
                    "why_now": "Saturday, October 21, 2028 - exact lawful completion of Konrad's 24-month Bern censure and Miriam's return from her 13-month Basel/Geneva chair",
                },
                "value_charge_flip": "thirteen_month_distance: transatlantic_letters -> face_to_face_unencumbered_parity",
                "active_opposition_and_clock": "Zero institutional clocks remaining; only two free adults choosing their next chapter cleanly before December.",
                "someone_behaves_badly": "Miriam cuts straight past romantic solemnity to tease him about Swiss trains ruining her tolerance for Vermont gravel and bluntly asks whether they remember how to share an ordinary Saturday without a crisis.",
            },
            "core_problem": "Stepping cleanly from two years of high-stakes defense and thirteen months of salt water into an ordinary, unrigged life as two free equals.",
            "pressure_and_dilemma": "Celebrate everything earned across five seasons without pretending ordinary love needs zero honest attention.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Bern's 24-month censure expired cleanly today", "First unencumbered NEUP royalty accounting opened today", "Julian Ferrara beat Worcester by 1.4 points openly in daylight", "Miriam returned wholly free with independent Montreal and Geneva-Boston offers"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Which independent offer Miriam will choose in December"],
                    "nested_tom": ["Konrad delights in Miriam echoing Beat 1's exact Montpelier roast line wholly reversed into daylight"],
                },
                "npc_miriam": {
                    "knows": ["Konrad served all 24 months cleanly without asking a single favor", "Her 13-month European chair succeeded completely", "Neither of them holds a single string over the other"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["What exact first unencumbered European invitations Konrad will accept next spring"],
                    "nested_tom": ["Miriam sees instantly that Konrad still prefers blunt honesty over smooth proverbs"],
                },
            },
            "cause_and_effect": "Beat 317 transmitted Bern's lawful Oct 21, 2028 Completion Certificate -> Because the exact 24-month anniversary arrived cleanly, Beat 318 reunites Konrad and returned Dr. Miriam Hale across from Briggs Coffee Roasters echoing Beat 1 wholly in daylight -> Drives them straight home down Route 12 for their reunion night.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Burst into melodramatic tears and announce she turned down every career offer just to stay in his cabin forever",
                    "original_chosen_reaction": "Echo Beat 1's exact Montpelier roast line with two face-up receipts, tease him about Swiss trains and Vermont gravel, lay two independent offers (Montreal / Geneva-Boston) openly on oak, and ask bluntly if they remember how to share an ordinary Saturday",
                    "new_light_reframe": "Turns their reunion into electric, sparkling HBO adult equality with zero dependency or cliché",
                    "voice_fingerprint_check": "Unmistakable, dry-humored, fearless Dr. Miriam Hale voice.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Send a gushing fan letter thanking Konrad for reforming him",
                    "original_chosen_reaction": "Send two crisp competitive lines congratulating him on 24 months while boasting Northstar just beat Worcester by 1.4 points in daylight",
                    "new_light_reframe": "Proves open denominators created healthy real-world market rivalry",
                    "voice_fingerprint_check": "Terse MIT FSA competitive precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete unarmored presence as twenty-four exact months of lawful penance close and Miriam's warm hand settles over his beside Beat 16's card.",
                    "whole_life_pressure": "Driving down Route 12 beside Miriam to unpack her European satchel and light the birch woodstove.",
                    "sensory_perceptions": {"sight": "Miriam's dark eyes bright in October sun across two fresh Briggs bags and face-up receipts", "hearing": "The brass cafe bell fading behind her crisp dry laugh", "touch_and_kinesthetics": "Warmth of her open palm resting squarely over his knuckles after thirteen months apart", "smell": "Freshly weighed coarse-grind dark Sumatran beans", "taste": "Clean autumn air and warm roast"},
                    "triggered_memories": ["Beat 1 Miriam naming dark Sumatran from behind the Montpelier hardware store"],
                    "emotions": {"surface_emotion": "radiant quiet amusement", "hidden_underlying_emotion": "overwhelming unarmored joy having her back in the exact same room wholly free"},
                    "needs": ["Bring Miriam home down Route 12 and share one completely unhurried October night"],
                    "intentions": "Pick up the two bags of dark Sumatran beans and walk out to the car beside her.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers across all 320 beats; bright, sparkling, deeply grounded joy returning wholly as Konrad's equal.",
                    "whole_life_pressure": "Deciding cleanly between Montreal and Geneva-Boston by December while settling back into Vermont autumn.",
                    "sensory_perceptions": {"sight": "Bern's stamped October 21, 2028 certificate resting squarely atop the worn 2026 slip", "hearing": "Ordinary Montpelier morning clatter across pine booths", "touch_and_kinesthetics": "Konrad's steady warm hand beneath her palm after thirteen honest months", "smell": "Briggs dark Sumatran and wool coat", "taste": "Crisp Vermont October air"},
                    "triggered_memories": ["Beat 316 promising at Logan Terminal E she would walk back into Briggs on her own two feet"],
                    "emotions": {"surface_emotion": "sparkling dry warmth", "hidden_underlying_emotion": "deep overflowing love seeing every single promise kept across salt water"},
                    "needs": ["Drive down Route 12 with Konrad, unpack her satchel, and hold him close tonight"],
                    "intentions": "Walk out into October sun beside Konrad with two honest bags of coffee.",
                    "internal_monologue": "Twenty-four exact months paid in full, two face-up receipts, and thirteen months of salt water finally behind us. Let us go home down Route Twelve.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s318},
        "player_handoff": {
            "active_dilemma": "Konrad and returned, wholly trigger-free Dr. Miriam Hale drive home down Route 12 into their quiet birch-warmed cedar cabin for their reunion night.",
            "prompt": "Light the birch woodstove inside the Route 12 cedar cabin as October rain settles outside after thirteen honest months apart.",
        },
    }))

    # =========================================================================
    # BEAT 319: Sat Oct 21, 2028 - 9:45 PM | Route 12 Cabin | "After the Ocean"
    # =========================================================================
    p319 = (
        "Advancing eleven hours and thirty minutes past an unhurried, laughing Vermont afternoon of unpacking "
        "European notebooks and cooking warm supper together into a rain-hushed Saturday night at 9:45 PM, "
        "October twenty-first, 2028 inside our Route 12 cedar cabin, I bank split birch cleanly in the iron "
        "woodstove as soft October rain taps against the dark pine glass just like Beat One two full years "
        "ago. Setting Bern's completed October twenty-first, 2028 discharge certificate cleanly atop the worn "
        "2026 censure slip beside Beat Sixteen's creased white index card, NEUP's clothbound hardcover, and "
        "our tied ribbon bundle of blue Swiss airmail letters, I click the reading desk dark so only warm "
        "hearth light crosses the pine planks and step unhurriedly to wholly trigger-free Dr. Miriam Hale "
        "beside the stove after thirteen honest months across the Atlantic."
    )
    s319 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "October rain whispers softly against dark pine casements just as it did two years ago. Orange birch firelight warms Bern's completed October 21, 2028 certificate resting atop the worn 2026 slip, NEUP's hardcover, the tied blue Swiss airmail letters, and Beat Sixteen's creased white card as Miriam steps out of her wool sweater and straight into Konrad's arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "warm_october_21_2028_birch_hearth_glow_against_rainy_pines",
                "atmosphere": "luminous_unhurried_reunion_intimacy_after_thirteen_honest_months",
            },
            cause="Konrad and Miriam reunite inside the birch-warmed Route 12 cabin on the night Bern's 24-month censure lawfully completes",
        ),
        "",
        "MIRIAM",
        "Look at that tied bundle of blue Swiss airmail letters resting right beside Bern's stamped October twenty-first certificate and Beat Sixteen's creased card, Konrad. Thirteen real months of salt water, fifteen European ministries, two full years served down to the exact calendar day without one shortcut or one unearned favor, and somehow an ordinary Saturday afternoon cooking soup beside you still felt like breathing mountain air.",
        "I missed the exact sound of this cedar floor under your boots, the warmth of this birch stove, and the way you look straight at me when there is zero distance left between our hands. Stop standing an inch back admiring the firelight, Dr. Lindner, and let me pull this dark cotton collar cleanly off your shoulders myself.",
        "",
        "She slides both warm palms inside his open shirt, rising smoothly onto her toes to press her warm lips slowly and deeply onto his as his hands gather the curve of her waist close against him. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "radiant_dry_humored_homecoming_parity -> deeply_present_unarmored_reunion_tenderness",
                "physiological": "warm_unhurried_breath_and_steady_pulse_flush_against_konrads_lips",
            },
            cause="Wholly trigger-free Dr. Miriam Hale meets Konrad in deep, unhurried adult reunion intimacy after thirteen months apart",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth stay warm across mine before you trace gently along the curve of my jaw and down the quiet hollow of my throat. Feel how steady and completely awake my pulse runs right beneath your lips after thirteen months of thin blue envelopes? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and pull me flush against your chest.",
        "Yes... right there along the warm line below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the soft linen cleanly off my shoulder and draw me down beside you onto the heavy wool quilt in front of the stove.",
        "",
        "Folded linen rests across the cedar bench as orange hearth light settles warmly over them beside the rain-washed glass. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "luminous_unarmored_reunion_joy -> deeply_anchored_fulfilled_belonging",
            },
            cause="Konrad holds Miriam wholly present and unarmored beside the birch stove after two full years of honest reckoning",
        ),
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and hip while your mouth returns soft and deep to mine without hurrying a single breath of this October night. Two full years from a rainy seminar library, zero strings, zero architecture left between us, and nothing in this cabin except two wholly free adults home at last. Hold me close against you, kiss me slowly, and let Sunday morning find us right here.",
    ])
    beats.append((p319, {
        "turn_metadata": {
            "beat_id": 319,
            "scene_title": "After the Ocean",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2028-10-21T21:45:00Z",
            "in_world_day_label": "Saturday, October 21, 2028 - 9:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 30 minutes",
            "calendar_check": "Advances monotonically +11h 30m from Beat 318 (Sat Oct 21, 2028 10:15 AM) to Sat Oct 21, 2028 9:45 PM EDT.",
            "why_cut_here": "Delivers the deeply earned, non-graphic soft-erotic adult reunion centerpiece after thirteen honest months apart, setting up a crisp HBO fade-to-black straight into Beat 320's frost-bright Sunday morning Grand Series Curtain!",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Miriam want complete, unhurried physical and emotional homecoming after thirteen months of salt water and twenty-four months of lawful Bern completion",
                    "what_if_they_fail": "Rushing past the homecoming would shortchange two full years of patient, unrigged devotion",
                    "why_now": "Night of Saturday, October 21, 2028 inside the birch-warmed Route 12 cabin",
                },
                "value_charge_flip": "reunion_homecoming: long_awaited_return -> deeply_anchored_complete_mutual_belonging",
                "active_opposition_and_clock": "Zero remaining institutional barriers or clocks anywhere in the world; only Sunday morning dawn ahead.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Inhabiting complete, unarmored physical joy after two years of vigilance and thirteen honest months apart.",
            "pressure_and_dilemma": "Set every old battle down permanently and belong wholly to the warmth of an earned home.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Every day of October 21, 2028 is paid in full", "Miriam is home wholly as a free equal", "Zero triggers or strings exist anywhere between them"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Ruth's exact autumn sourdough surprise Prof. Gert brings up the porch steps tomorrow morning"],
                    "nested_tom": ["Konrad knows Miriam chose this room completely free of any architecture or pressure"],
                },
                "npc_miriam": {
                    "knows": ["Ordinary Saturday soup beside Konrad felt completely natural and wide awake", "Thirteen months of ocean only deepened their mutual equality"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": ["Which European cities they will visit together next spring"],
                    "nested_tom": ["Miriam feels Konrad's unarmored stillness matching hers down to every quiet breath"],
                },
            },
            "cause_and_effect": "Beat 318 reunited Konrad and returned Dr. Miriam Hale across from Briggs Coffee Roasters on the exact day Bern completed -> Because they spent a laughing, ordinary afternoon unpacking home down Route 12, Beat 319 gives them their deeply earned unarmored reunion night -> Crisp HBO fade-to-black launches Beat 320's Grand Series Curtain!",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Deliver an overly grand fairytale speech forgetting the thirteen months of real work",
                    "original_chosen_reaction": "Anchor their intimacy straight inside concrete lived details - tied blue Swiss airmail letters, the sound of cedar floorboards, ordinary Saturday soup, and warm unhurried closeness",
                    "new_light_reframe": "Gives the final adult intimacy scene genuine HBO tactile intimacy earned across 319 beats",
                    "voice_fingerprint_check": "Warm, direct, tactile Dr. Miriam Hale voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete, settled, unarmored peace - the Beat 1 behavioral strategist wholly transformed into an honest scholar and wholly present partner.",
                    "whole_life_pressure": "None left pressing tonight; only morning coffee and Sunday frost ahead.",
                    "sensory_perceptions": {"sight": "Orange birch firelight across Miriam's face and the tied blue Swiss envelopes", "hearing": "Soft October rain brushing dark pines just like Beat 1", "touch_and_kinesthetics": "Her warm palms flush against his chest and lips warm along his", "smell": "Birch woodsmoke, clean linen, and autumn rain", "taste": "Warm skin and soft lips"},
                    "triggered_memories": ["Beat 1 rain ticking against leaded glass in the seminar library two years ago"],
                    "emotions": {"surface_emotion": "deep serene tenderness", "hidden_underlying_emotion": "profound quiet gratitude for an unrigged life"},
                    "needs": ["Hold Miriam close through the quiet October night until Sunday sun clears the pines"],
                    "intentions": "Be wholly present with her through every breath until dawn.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; radiant, deeply grounded physical and emotional belonging.",
                    "whole_life_pressure": "Looking forward to Ruth's sourdough and Briggs dark Sumatran in bright Sunday frost tomorrow.",
                    "sensory_perceptions": {"sight": "Konrad's calm unguarded eyes glowing in orange birch firelight", "hearing": "Soft steady rain on cedar eaves", "touch_and_kinesthetics": "His steady warm hands curving along her waist and spine", "smell": "Birch smoke and warm clean cotton", "taste": "Warm lips"},
                    "triggered_memories": ["Beat 11 stepping into her attic study without tactical cues two years ago"],
                    "emotions": {"surface_emotion": "deep unhurried warmth", "hidden_underlying_emotion": "complete joy knowing every single day across two years was wholly earned"},
                    "needs": ["Rest flush beside Konrad until frost-bright Sunday morning arrives"],
                    "intentions": "Hold him close until daylight.",
                    "internal_monologue": "Two full years from two secret coffees in a rainy library to warm birch light with zero strings anywhere between us. Home at last.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s319},
        "player_handoff": {
            "active_dilemma": "Fade cleanly past their warm reunion night into frost-bright October Sunday morning, October 22, 2028 - the Grand Series Finale Curtain of The Alder Ridge Seminar.",
            "prompt": "Fade cleanly into Sunday morning, October 22, 2028 for the final steaming cups of Briggs dark Sumatran coffee on Route 12.",
        },
    }))

    # =========================================================================
    # BEAT 320: Sun Oct 22, 2028 - 8:30 AM | Route 12 Cabin | "The Room We Chose" (GRAND SERIES CURTAIN)
    # =========================================================================
    p320 = (
        "Cutting cleanly across a ten-hour-and-forty-five-minute overnight fade-to-black into frost-bright "
        "October Sunday morning at 8:30 AM, October twenty-second, 2028 - two full years and one week after "
        "Beat One's rainy Thursday evening on Alder Ridge - inside our sunlit Route 12 cedar cabin, I brew "
        "two steaming stoneware mugs of coarse-grind dark Sumatran coffee from yesterday's openly bought "
        "Briggs Coffee Roasters bags and lay both plain paper store receipts squarely face-up in blinding "
        "autumn sunlight beside Beat Sixteen's creased white index card, Bern's completed October twenty-first, "
        "2028 discharge certificate resting atop the old 2026 censure slip, NEUP's clothbound hardcover "
        "printing both my errata and Julian Ferrara's dissent, and a crisp blank notebook page. Opening the "
        "frosted cedar porch door warmly for sixty crisp, laughing seconds as Prof. Gert, Tobias Marsh, and "
        "Dr. Nora Lindholm deliver Ruth's hot maple-sourdough loaf before crunching back down the maple-strewn "
        "pine lane, I latch the door softly, sit down across the sunlit pine planks from wholly trigger-free "
        "Dr. Miriam Hale, and lift my dark Sumatran mug quietly toward hers for the final curtain."
    )
    s320 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "October frost glints bright across red and gold Vermont pines. Prof. Gert, Tobias Marsh, and Dr. Nora Lindholm pause sixty crisp seconds on the sunlit cedar porch setting down Ruth's steaming maple-sourdough loaf. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=100,
            changes={
                "lighting": "blinding_october_22_2028_frost_sunlight_across_vermont_pines",
                "atmosphere": "luminous_full_circle_series_finale_curtain_two_years_after_beat_one",
            },
            cause="Two full years and one week after Beat 1, the series closes in bright October frost with every permanent scar honored and zero hidden strings",
        ),
        "",
        "PROF. GERT",
        "Sixty seconds flat on the steps before Ruth locks our cider jug! Hot autumn sourdough fresh from seven, my Emeritus pension still proudly gone, your Alder Ridge campus ban still honored to the inch, Bern's two-year bill paid down to the last honest day, and welcome home from Europe, Doctor Miriam Hale!",
        "",
        "TOBIAS",
        "First Circuit behind me spotless, Burlington appellate practice open, Amherst's two deferred fellows thriving in year two, and thirty-one states running free zero-PII math while Texas lawfully goes its own way! Not one shortcut across five whole seasons!",
        "",
        "NORA",
        "And sixty-eight thousand downloads without a single NDA! Remember two Octobers ago when I stole a bitter sip straight out of your dark Sumatran mug out of pure spite, Miriam? Keep your coffee warm, both of you; we will see you at Montpelier's reading room next week! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "deeply_present_unarmored_reunion_tenderness -> luminous_full_circle_series_finale_peace",
            },
            cause="Wholly trigger-free Dr. Miriam Hale celebrates two years of unrigged craft and mutual adult belonging",
        ),
        "",
        "Their boots crunch happily away down the maple-strewn pine lane. Inside, blazing October sun warms two steaming Briggs dark Sumatran mugs beside both face-up store receipts, warm sourdough, Beat Sixteen's creased white index card, Bern's completed October 21, 2028 discharge certificate, NEUP's clothbound hardcover, and a crisp blank notebook page.",
        "",
        "MIRIAM",
        "Look at every real thing sitting face-up on these pine planks in bright October frost, Konrad. Two bags of dark Sumatran bought in plain daylight with both store receipts turned up. Bern's stamped completion certificate paid cleanly to the exact day, zero early favors, Arthur's pension still honestly gone, your campus ban still respected, Commonwealth Metro's commercial contract lawful, Texas keeping its own statute, Europe's borrowers repaid in daylight, Zurich's eighteen fellows safe on public science, and both sides of the page printed honestly in clothbound ink.",
        "Two full years and one week ago across a rainy seminar table, you poured two black coffees behind my back wondering whether ninety percent of every room simply bends to social gravity before anyone notices. Across five seasons, two continents, and thirteen honest months of salt water, we proved what the remaining ten percent is for: not steering a room in the dark, not silencing a rival, not tying a single hidden string to anyone's wrist.",
        "",
        "She reaches across the sunlit pine, clinking her steaming stoneware mug gently against his right beside Beat Sixteen's creased white index card, her eyes dark, bright, and wholly free. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=100,
            changes={
                "emotional": "deeply_anchored_fulfilled_belonging -> serene_complete_unrigged_daylight",
            },
            cause="Konrad completes the five-season arc from covert social-gravity games to honest craft and two wholly free adults choosing each other cleanly",
        ),
        "",
        "MIRIAM",
        "Ninety percent will always be gravity, fatigue, and whoever spoke last in a warm room, Konrad. Good thing we finally learned where to put our feet. Hot sourdough, clear Vermont frost all the way over the ridge, a blank first page nobody rigged for you, and two wholly free adults sitting across two honest cups. Drink your coffee before it cools. Still choosing the room.",
        "",
        "FADE OUT.",
    ])
    beats.append((p320, {
        "turn_metadata": {
            "beat_id": 320,
            "scene_title": "The Room We Chose",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2028-10-22T08:30:00Z",
            "in_world_day_label": "Sunday, October 22, 2028 - 8:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 45 minutes",
            "calendar_check": "Advances monotonically +10h 45m from Beat 319 (Sat Oct 21, 2028 9:45 PM) to Sun Oct 22, 2028 8:30 AM EDT via crisp overnight FADE TO BLACK (verified 2028 leap-year calendar: Oct 22, 2028 = Sunday, two full years and one week after Beat 1 Thu Oct 15, 2026!).",
            "why_cut_here": "GRAND SERIES FINALE CURTAIN (BEAT 320 OF 320): Full-circle prestige-HBO ending echoing Beats 1, 64, 128, 192, and 256 - zero active triggers, zero manipulation, every permanent scar honored without retcon, real scientific craft across two continents, and two wholly free adults lifting honest black coffee in October sun.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and wholly trigger-free Dr. Miriam Hale want to step into their unencumbered future on completely honest, unrigged ground beside their Vermont friends",
                    "what_if_they_fail": "Series complete; every five-season dilemma resolved cleanly with permanent real-world weight intact",
                    "why_now": "Frost-bright Sunday morning, October 22, 2028 - the morning after Bern's two-year censure lawfully expired in full",
                },
                "value_charge_flip": "series_arc_beat_1_to_320: covert_social_gravity_parlor_test -> open_daylight_craft_and_wholly_free_mutual_belonging",
                "active_opposition_and_clock": "SERIES COMPLETE @ BEAT 320. Zero active triggers remaining anywhere in the world; active_miriam_triggers: [].",
                "someone_behaves_badly": None,
            },
            "core_problem": "Resolved completely: ninety percent of institutional life remains gravity, and the remaining ten percent lives in open daylight, honest craft, and unrigged human choice.",
            "pressure_and_dilemma": "None remaining; two wholly free adults choose each other and honest work with zero architecture between them.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "pc_konrad": {
                    "knows": ["Every single five-season thread is settled in daylight", "His 24-month Bern censure expired lawfully yesterday", "All permanent scars remain honored cleanly", "Miriam stands across two honest cups wholly free"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": [],
                    "nested_tom": ["Konrad and Miriam know with quiet certainty that neither holds a string over the other and both still freely choose the room"],
                },
                "npc_miriam": {
                    "knows": ["Two full years and one week after Beat 1, every parlor trick vanished and real mutual belonging endured across five seasons and an ocean"],
                    "falsely_believes": [],
                    "hides": [],
                    "must_not_know": [],
                    "nested_tom": ["Miriam knows Konrad is finally, permanently free of the old Zurich hunger for control"],
                },
            },
            "cause_and_effect": "Beat 1 poured two secret dark Sumatran coffees to test ninety-percent social gravity -> Across 319 beats of real institutional reckoning, honored scars, and two continents opened to daylight, Beat 320 sets two openly bought Briggs cups and two face-up receipts in October frost -> GRAND SERIES FINALE COMPLETE.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Pretend every cost disappeared in a neat fairytale victory lap",
                    "original_chosen_reaction": "Name every real permanent scar face-up beside every honest victory in bright October sun, clinking two plain Briggs mugs beside Beat 16's white card",
                    "new_light_reframe": "Completes the five-season HBO thematic architecture with unforgettable restraint and warmth",
                    "voice_fingerprint_check": "Unmistakable, luminous, razor-clear Dr. Miriam Hale voice echoing Beat 1, 64, 128, 192, and 256.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete, unhurried serenity - zero hunger for covert control, wholly awake inside unrigged craft and mutual adult belonging.",
                    "whole_life_pressure": "A blank notebook page waiting for honest work and a clear October Sunday stretching ahead.",
                    "sensory_perceptions": {"sight": "Blazing October frost over pines, two steaming dark Sumatran mugs, two face-up Briggs receipts, Beat Sixteen's card, Bern's completed certificate, and Miriam's bright eyes", "hearing": "Friends' boots crunching away down maple leaves and stoneware clinking gently", "touch_and_kinesthetics": "Warm ceramic mug steady in his hand in sunlit pine warmth", "smell": "Hot maple-sourdough bread and coarse-grind dark Sumatran coffee", "taste": "Rich, clean dark Sumatran"},
                    "triggered_memories": ["Beat 1 setting two unordered dark Sumatran cups beside Miriam's clasped leather journal"],
                    "emotions": {"surface_emotion": "serene quiet fullness", "hidden_underlying_emotion": "deep abiding peace choosing this room completely free"},
                    "needs": ["Drink his coffee warm beside Miriam as the curtain closes cleanly"],
                    "intentions": "Lift his stoneware mug to Miriam in bright October sun.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers across all 320 beats; complete, luminous, autonomous adult joy.",
                    "whole_life_pressure": "Choosing cleanly between Montreal and Geneva-Boston by December while savoring a frost-bright Vermont Sunday morning.",
                    "sensory_perceptions": {"sight": "Two face-up Briggs receipts beside Bern's stamped completion slip and Beat Sixteen's creased card", "hearing": "Nora laughing down the lane about stealing bitter coffee two Octobers ago", "touch_and_kinesthetics": "Warm mug rim against her fingers in blinding morning sun", "smell": "Warm sourdough, maple frost, and dark Sumatran", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 1 defining the remaining ten percent", "Beat 16 writing Still choosing the room on the white index card"],
                    "emotions": {"surface_emotion": "radiant calm joy", "hidden_underlying_emotion": "profound love for a wholly free equal across two honest cups"},
                    "needs": ["Share warm sourdough and dark Sumatran in bright October sunlight"],
                    "intentions": "Clink her mug gently against Konrad's and savor the clear morning.",
                    "internal_monologue": "Two full years and one week from a rainy seminar library to frost clear over the ridge. Ninety percent is still gravity. Still choosing the room.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Complete, granite peace walking down the maple lane back to Ruth.",
                    "whole_life_pressure": "Returning to Ruth's steaming cider kettle before nine.",
                    "sensory_perceptions": {"sight": "Red and gold maple leaves crusted with frost along Route 12", "hearing": "Tobias and Nora trading easy jokes beside him", "touch_and_kinesthetics": "Crisp mountain air invigorating his walk", "smell": "Woodsmoke and autumn frost", "taste": "Crisp morning air"},
                    "triggered_memories": ["Beat 64 delivering Ruth's first sourdough loaf to this exact porch"],
                    "emotions": {"surface_emotion": "dry gruff satisfaction", "hidden_underlying_emotion": "deep serene pride in all four of them"},
                    "needs": ["Leave Konrad and Miriam to their clear October Sunday"],
                    "intentions": "Walk back up the lane beside Tobias and Nora.",
                    "internal_monologue": "Not one pension begged back, not one corner cut, and every one of them grew taller than the hill.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Warm, seasoned equilibrium walking cleanly down the frosty pine lane.",
                    "whole_life_pressure": "Heading north to Burlington Monday for his new appellate docket.",
                    "sensory_perceptions": {"sight": "Clear sunlight blazing over Green Mountain ridge", "hearing": "Boots crunching dry frost", "touch_and_kinesthetics": "Hands tucked warm inside wool pockets", "smell": "Pine and autumn maple", "taste": "Clean crisp air"},
                    "triggered_memories": ["Beat 60 telling Konrad Montpelier's public archive sits open to any unaffiliated scholar"],
                    "emotions": {"surface_emotion": "easy warm grin", "hidden_underlying_emotion": "deep loyal gratitude for the entire circle"},
                    "needs": ["Enjoy a crisp Vermont Sunday before Monday's court calendar"],
                    "intentions": "Walk back to the car with Gert and Nora.",
                    "internal_monologue": "Five seasons cleanly closed, zero shortcuts, and a friendship built to last fifty years.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Zero active triggers; bright, grounded joy walking beside Gert and Tobias.",
                    "whole_life_pressure": "Monday afternoon Six-University seminar lecture with forty-eight new students.",
                    "sensory_perceptions": {"sight": "Golden frost melting off pine needles along Route 12", "hearing": "Gert chuckling dryly at her Beat 1 coffee joke", "touch_and_kinesthetics": "Brisk autumn chill along her wool sleeves", "smell": "Frost and woodsmoke", "taste": "Crisp mountain air"},
                    "triggered_memories": ["Beat 1 grabbing Miriam's dark Sumatran cup in the library"],
                    "emotions": {"surface_emotion": "bright wry warmth", "hidden_underlying_emotion": "profound gratitude for becoming an honest scholar without selling one denominator"},
                    "needs": ["Head back to Montpelier smiling"],
                    "intentions": "Walk down the lane with Gert and Tobias.",
                    "internal_monologue": "Who would have guessed two Octobers ago that stealing a bitter sip of coffee would lead to sixty-eight thousand open downloads and the finest friends on earth?",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s320},
        "player_handoff": {
            "active_dilemma": "GRAND SERIES FINALE COMPLETE AT BEAT 320 OF 320. Every active trigger across all five seasons is cleanly retired, every permanent cost is honored intact, and Konrad and Dr. Miriam Hale sit across two honest cups in October 2028 frost.",
            "prompt": "SERIES COMPLETE (THE ALDER RIDGE SEMINAR - BEATS 1-320).",
        },
    }))

    return beats


def append_curated_series_finale_qa(qa_path: Path) -> int:
    """Append 10 curated Grand Series Finale multi-hop QA items spanning Beats 1->320."""
    existing = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_idx = len(existing) + 1

    curated = [
        {
            "category": "series_finale_naic_plenary_27_23_federalism_realism",
            "target_entity": "trg_naic_bipartisan_floor_parity_lock",
            "evidence_beats": [264, 281, 282, 290, 292, 294, 295, 302, 305, 306, 307, 308, 309, 317],
            "question": "Trace how the 50-state NAIC June 17 Plenary resolved from its 23-22-5 deadlock to a 27-23 vote, naming the five independent hospital audit costs, why Virginia's Robert Dalton was decisive, Julian Ferrara's unsentimental commercial role, and why 23 states kept sovereign opt-outs.",
            "ground_truth": {
                "five_state_zero_pii_audit_proof": "Dr. Rachel Solis's MIT-licensed open-denominator-audit toolkit (zero HIPAA PII, zero Boston vendor lock-in) verified sub-$85,000 annualized hospital compliance overhead across five independent safety-net hospitals: Baystate ($81,000), Merrimack Valley ($78,000), Gulf Coast Houston ($79,400, CFO Luis Navarro), West Side Chicago ($82,100, CFO Derrick Lawson), and Shenandoah Valley Virginia ($76,800 solo cold-start in 19 hours with zero Boston staff, CFO Marcus Boone, Beat 306).",
                "swing_state_split_and_freeze_ambush": "OH and AZ formally joined Meredith O'Sullivan's Texas Commercial Safe Harbor substitute (24 votes), while MI and WI locked behind Carla Mendez and Harold Bellamy (25 votes). On Wed June 16 (Beat 307), O'Sullivan pitched a mandatory two-year commercial preemption grace freeze directly at undecided Virginia Commissioner Robert Dalton.",
                "ferrara_unsentimental_floor_testimony": "Appearing strictly as an independent commercial Fellow of the Society of Actuaries while keeping Northstar's lawful $9M Commonwealth Metro contract and planning to out-compete Boston next quarter, Julian Ferrara answered Robert Dalton on June 17 (Beat 308) citing his uncropped NEUP page 261 (13.8% shift-worker ER surge): a two-year blackout subsidizes bad math rather than protecting honest commercial competition.",
                "final_margin_and_realistic_federalism": "On Thu June 17 (Beat 309), Virginia and North Carolina broke cleanly for Daylight, defeating the two-year freeze and adopting the NAIC Model Zero-PII Aggregate Transparency Floor 27 Ayes to 23 Nays. Texas's May 27 18-13 statute and 22 commercial-bloc states genuinely retained sovereign opt-outs (by Oct 2028 Beat 317, 31 states adopted the floor in practice while Texas still lawfully held its own commercial path), cleanly retiring trg_open_auditor_replication_standard, trg_naic_bipartisan_floor_parity_lock, and trg_national_open_actuarial_compact.",
            },
        },
        {
            "category": "series_finale_finma_bafin_restitution_and_archive_closure",
            "target_entity": "trg_st_gallen_finma_restitution_rule",
            "evidence_beats": [38, 120, 186, 254, 262, 263, 287, 299, 300, 303, 306, 311, 312, 317],
            "question": "Trace how Dr. Sabine Hofstetter, Dr. Nora Lindholm, Dr. Christoph Baumann, Prof. Gert, and Bern Chair Dr. Claudia Steiner defeated Dieter Brandt's fine-only FINMA/BaFin escape on June 18, 2027 without breaching Article 47 or commuting Konrad's October 2028 censure.",
            "ground_truth": {
                "public_restitution_math_vs_fine_only_escape": "After St. Gallen Judge Ursula Weber denied Brandt's Clause 9 stay on June 3 (Beat 300), Brandt offered a 12M CHF fine-only consent decree (sweetened to 22M CHF at Beat 312) omitting consumer restitution. On June 14 (Beat 306), Nora and Prof. Gert used purely public German BaFin, Austrian FMA, and Swiss tables (zero private accounts touched) to quantify Helvetia-Rhein's excess k=0.138 deferral fees at 41.6M CHF/EUR across 142,000 borrowers - exposing 12M CHF as 29 cents on the dollar.",
                "zero_hostage_leverage_and_binding_june_18_order": "On Friday June 18 (Beats 311-312), Sabine Hofstetter entered St. Gallen-authenticated build hash v2.4-HR-138 onto Europe's Ministerial Enforcement Docket under the ratified Feb 2027 Open Interface Charter, and Dr. Christoph Baumann confirmed all 18 innocent Zurich PhD fellows stood permanently safe on public funds (1.8M SNSF + 600k public consortia). FINMA Chair Dr. Thomas Gerber and BaFin Director Katrin Neumann ordered: (1) mandatory 60-day zero-friction one-click portal remediation across Germany, Austria, and Switzerland; (2) a binding 38.4M CHF/EUR public borrower restitution pool (audited 97% disbursed by Oct 2028 Beat 317) plus an 8.5M CHF penalty; and (3) permanent Swiss Article 47 protection for all 6 verified scrubbed 2024 Zurich clients.",
                "bern_docket_2028_09_closure_and_trigger_retirement": "Bern Commission Chair Dr. Claudia Steiner formally closed Docket 2028-09 keeping Helvetia-Rhein's 2024 export archive open in daylight with ZERO early commutation favors traded and Konrad's October 21, 2028 censure 100% intact, cleanly retiring trg_st_gallen_finma_restitution_rule and trg_zurich_2028_archive_daylight_rule (leaving ZERO active triggers anywhere in the world).",
            },
        },
        {
            "category": "series_finale_zero_active_triggers_full_registry_audit",
            "target_entity": "world_triggers_beat_320",
            "evidence_beats": [254, 283, 295, 300, 303, 309, 312, 320],
            "question": "Audit the exact retirement beat, target, and resolution mechanism for all five Season 5 active triggers entering Chunk 22, confirming zero triggers remain active at Beat 320 and zero triggers ever bound Dr. Miriam Hale.",
            "ground_truth": {
                "retired_beat_309_american_trio": [
                    "trg_open_auditor_replication_standard (target: npc_rachel_solis) -> expired Beat 309 after five-state sub-$85k zero-PII verification and NAIC 27-23 adoption",
                    "trg_naic_bipartisan_floor_parity_lock (target: npc_carla_mendez) -> expired Beat 309 upon NAIC June 17 Plenary 27-23 roll-call vote",
                    "trg_national_open_actuarial_compact (target: npc_claire_hargrove) -> expired Beat 309 as federal preemption failed and NAIC bound its national model to zero-PII daylight"
                ],
                "retired_beat_312_european_pair": [
                    "trg_st_gallen_finma_restitution_rule (target: npc_sabine_hofstetter) -> expired Beat 312 upon FINMA/BaFin's binding 38.4M restitution + 60-day open-portal decree",
                    "trg_zurich_2028_archive_daylight_rule (target: npc_nora) -> expired Beat 312 upon Bern Docket 2028-09 final daylight closure with zero early commutation"
                ],
                "active_triggers_at_beat_320": [],
                "active_miriam_triggers_across_all_320_beats": [],
            },
        },
        {
            "category": "series_finale_konrad_24_month_bern_censure_intact_completion",
            "target_entity": "pc_konrad",
            "evidence_beats": [29, 39, 46, 56, 120, 222, 247, 254, 263, 312, 317, 318, 320],
            "question": "Trace Konrad Lindner's Swiss federal censure from entry on Wednesday October 21, 2026 through lawful completion on Saturday October 21, 2028, verifying zero early commutation, his campus ban, and his NEUP royalty escrow.",
            "ground_truth": {
                "entry_and_zero_commutation": "Entered on Wednesday, October 21, 2026 (Beat 39) by Bern Commissioner Dr. Lukas Meier over Konrad's admitted autumn 2024 Pages 1-6. Upheld intact by Dr. Annika Vogel when dismissing Article 12 (Beat 120), refused early commutation when Zurich offered a sealed-archive deal (Beat 254/263), affirmed unaltered by Dr. Claudia Steiner at Docket 2028-09 closure (Beat 312), and certified lawfully complete at 00:00 CET on Saturday, October 21, 2028 (Beats 317-318) after 24 exact months served with zero violations.",
                "permanent_campus_ban_and_royalty_escrow": "Konrad's signed irrevocable Alder Ridge waiver (Beat 51/56) remained honored to the inch across all 320 beats (watching Miriam's May 14, 2027 defense strictly via off-campus public webcast in Beat 271 and meeting friends solely at Montpelier Reading Room through Oct 2028). One hundred percent of pre-October-21-2028 NEUP royalties from On Social Gravity and Unrigged Choice were audited clean into public US open-data library escrow, with his first lawful unencumbered royalty accounting and European translation rights opening only on October 21, 2028 (Beat 318).",
            },
        },
        {
            "category": "series_finale_miriam_13_month_atlantic_arc_and_reunion",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 16, 61, 253, 258, 267, 271, 279, 314, 315, 316, 318, 319, 320],
            "question": "Trace Dr. Miriam Hale's completely trigger-free trajectory from Beat 1 through her May 2027 Stowe doctorate, late-August departure to Basel/Geneva, thirteen-month European year, and October 21, 2028 independent return.",
            "ground_truth": {
                "zero_trigger_sovereignty": "Miriam remained 100% trigger-free (active_miriam_triggers: []) across every single beat from Beat 16/61 through Beat 320.",
                "basel_geneva_year_and_return": "After earning Dr. Miriam Hale unanimously with highest distinction on May 14, 2027 (Beat 271) and autonomously choosing Basel/Geneva at noon May 18 (Beat 279), she shared an unarmored final night on Aug 29 (Beat 315) and departed Boston Logan Terminal E on Monday Aug 30, 2027 (Beat 316) for thirteen honest months across 15 European ministries, keeping contact via blue Swiss airmail letters. On Saturday October 21, 2028 (Beat 318, now age 26), she returned independently across from Briggs Coffee Roasters carrying two openly weighed bags of coarse-grind dark Sumatran beans and two face-up store receipts, holding two NDA-free offers (Montreal vs. joint Geneva-Boston) with zero strings between them.",
                "adult_intimacy_and_fade_to_black_pairs_chunk_22": [
                    "Beats 310 -> 311 (Thu Jun 17 9:40 PM Cambridge after NAIC 27-23 -> +10h 15m FADE TO BLACK to Fri Jun 18 7:55 AM FINMA/BaFin)",
                    "Beats 315 -> 316 (Sun Aug 29 9:30 PM Route 12 night before salt water -> +19h 10m FADE TO BLACK to Mon Aug 30 4:40 PM Logan Terminal E)",
                    "Beats 319 -> 320 (Sat Oct 21, 2028 9:45 PM Route 12 reunion night -> +10h 45m FADE TO BLACK to Sun Oct 22, 2028 8:30 AM Grand Series Curtain)"
                ],
            },
        },
        {
            "category": "series_finale_permanent_scars_audit_beat_1_to_320",
            "target_entity": "permanent_world_invariants_beat_320",
            "evidence_beats": [39, 55, 121, 180, 182, 248, 251, 294, 303, 309, 312, 317, 320],
            "question": "Verify every permanent irreversible cost and realistic boundary preserved without cheap retcon across the entire 320-beat five-season run.",
            "ground_truth": {
                "preserved_scars_and_real_world_boundaries": [
                    "Prof. Gert's Emeritus pension supplement stayed permanently forfeited from Beat 55 through Beat 320 (never quietly restored).",
                    "Konrad's Alder Ridge campus ban remained permanently honored to the inch through October 2028, and his 24-month Bern censure was served to the exact day (Oct 21, 2026 -> Oct 21, 2028) with 100% pre-Oct-2028 NEUP royalties permanently escrowed.",
                    "Claire Hargrove permanently lost her six years of liquidated Meridian Delaware equity, living smaller and leading Massachusetts's four-city Open Utility Board cleanly.",
                    "Senator Kenneth Pritchard genuinely paid for invoking Senate Rule 16 with his stalled rural broadband appropriation.",
                    "Amherst's two honestly deferred fellows served their spring deferral on bridge stipends without improper bailouts before entering full Autumn 2027 fellowships (thriving second-year scholars by Beat 317).",
                    "Commonwealth Metro Health lawfully retained its $9M Northstar commercial contract under open reporting, and Julian Ferrara kept competing commercially (beating Worcester by 1.4 points openly by Beat 318).",
                    "Texas genuinely enacted NHAA preemption 18-13 on May 27, 2027 and 23 states lawfully kept sovereign opt-outs after NAIC's 27-23 vote (31 states adopting in practice by Oct 2028 while Texas still held its commercial path).",
                    "Zurich permanently lost Helvetia-Rhein's 2.4M CHF donor grant, bridging all 18 innocent PhD fellows strictly through public science (1.8M SNSF + 300k ETH + 180k Basel/Geneva + 120k Six-University European exchange, zero Konrad money) while keeping all 6 scrubbed 2024 clients sealed under Article 47."
                ],
            },
        },
        {
            "category": "series_finale_tobias_and_nora_five_season_growth",
            "target_entity": "npc_tobias_and_npc_nora",
            "evidence_beats": [1, 2, 5, 15, 26, 45, 56, 109, 131, 188, 253, 291, 306, 313, 317, 320],
            "question": "Compare Tobias Marsh's and Dr. Nora Lindholm's complete five-season transformations from Beat 1-5 to the October 2028 Epilogue.",
            "ground_truth": {
                "tobias_marsh_arc": "From lending his archive keycard carelessly in Beat 5 and risking Vermont Bar disqualification under Walter Penn's retaliation in Beat 42, Tobias cleared his bar record cleanly (Beat 56), outran Boston snow with Brunner's Basel pouch (Beat 119), held a spotless Burlington appellate and absolute-zero-contact First Circuit ethics firewall under Judge Morales (Beats 188-253), began his First Circuit clerkship June 14, 2027 (Beat 306), and completed it spotless to open public-interest appellate practice in Burlington by October 2028 (Beats 317/320).",
                "nora_lindholm_arc": "From stealing a bitter sip of Miriam's Sumatran mug and chasing an 18-hour parlor status wager in Beats 1-5, Nora burned her Econometrica offer rather than sell her math (Beat 26), refused a $115k Belmont NDA chair (Beat 72), earned her Rule Nine doctorate off-campus (Beat 131), signed an NDA-free Six-University Lectureship (Beat 188), built the 41.6M public European borrower restitution curve (Beat 306), confronted post-crisis quiet honestly (Beat 313), and became tenure-track Assistant Professor of Open Econometrics across Six-University with 68,000 open audit downloads by October 2028 (Beats 317/320).",
            },
        },
        {
            "category": "series_finale_julian_ferrara_both_sides_of_the_page_payoff",
            "target_entity": "npc_julian_ferrara",
            "evidence_beats": [196, 203, 207, 223, 243, 245, 247, 250, 262, 282, 307, 308, 309, 318],
            "question": "Trace how Konrad's Beat 245 decision to print Julian Ferrara's signed mathematical dissent inside NEUP's hardcover directly shaped Season 5's Congress, NAIC, and October 2028 outcomes.",
            "ground_truth": {
                "open_review_foundation": "After MIT Verifier Prof. Samuel Osei falsified Ferrara's page 22 symmetry assumption (61,000 deleted shift workers, 13.8% ER surge) while confirming Ferrara's 74.6% multi-comorbidity clinical complexity finding, Konrad signed Section 4.4's qualification and invited Ferrara's signed six-page dissent into NEUP's print edition (Beat 245/247).",
                "season_5_cascading_payoff": "When Meredith O'Sullivan cropped page 264 out of NEUP's hardcover to push federal and four-state preemption (Beat 260), Ferrara filed a public Massachusetts DOI objection (Beat 262), testified under federal oath in Rayburn Room 2123 pointing Congress to page 261's 13.8% ER surge to pull federal preemption from markup (Beat 282), and answered Virginia Commissioner Robert Dalton directly on NAIC's June 17 floor to kill O'Sullivan's two-year grace freeze (Beats 307-309).",
                "october_2028_healthy_competition": "Never turning into a sentimental convert, Ferrara kept Northstar's lawful $9M Commonwealth Metro contract and by October 21, 2028 (Beat 318) sent Konrad a wry two-line note reporting Northstar's open voluntary multi-comorbidity outreach beat Worcester by 1.4 points in broad daylight.",
            },
        },
        {
            "category": "series_finale_calendar_and_spatial_monotonicity_320_beats",
            "target_entity": "calendar_invariants_beat_1_to_320",
            "evidence_beats": [1, 39, 64, 128, 192, 256, 271, 279, 304, 309, 312, 316, 317, 318, 320],
            "question": "Verify the exact chronological arc, verified leap-year 2028 calendar milestones, and monotonic spatial progression from Beat 1 to Beat 320.",
            "ground_truth": {
                "exact_two_year_span": "Beat 1 opens Thursday, October 15, 2026 (19:32 UTC) in the Alder Ridge Seminar Library; Beat 39 enters Bern's two-year censure Wednesday, October 21, 2026; Beat 309 settles NAIC 27-23 Thursday, June 17, 2027; Beat 312 settles FINMA/BaFin Friday, June 18, 2027; Beat 316 marks Miriam's Logan Terminal E departure Monday, August 30, 2027; Beat 317 leaps 13 honest months across 2028 (leap year) to Friday, October 20, 2028; Beat 318 completes Bern's exact 24-month censure Saturday, October 21, 2028; and Beat 320 closes the series Sunday, October 22, 2028 (two full years and one week after Beat 1).",
                "spatial_boundary_integrity": "Following his noon suspension on Beat 42 (Oct 21, 2026), Konrad never once set foot on Alder Ridge campus across all remaining 278 beats, meeting Vermont allies strictly off-campus at Route 12 cabin, Montpelier Public Reading Room, and Montpelier Corner Cafe.",
            },
        },
        {
            "category": "series_finale_thematic_full_circle_beat_1_to_320",
            "target_entity": "thematic_arc_ninety_ten_beat_320",
            "evidence_beats": [1, 16, 46, 64, 128, 158, 192, 256, 318, 320],
            "question": "Trace the thematic echo of Briggs Coffee Roasters' dark Sumatran roast, Beat 16's white index card, and Miriam's '90% gravity / 10% where you put your feet' thesis across Beats 1, 64, 128, 192, 256, and 320.",
            "ground_truth": {
                "motif_evolution": "In Beat 1, Konrad secretly bought Miriam's coarse-grind dark Sumatran from Briggs Coffee Roasters behind the Montpelier hardware store as a covert social-gravity parlor test, prompting Miriam's thesis that 90% of choice is social gravity while the remaining 10% is noticing gravity and deciding where to put your feet. In Beat 16, Miriam inscribed the creased white index card: 'No parlor tricks. No scores kept. Still choosing the room.' Every Season Finale curtain (Beats 64, 128, 192, 256) set openly bought Briggs coffee with the store receipt face-up beside Beat 16's card and honored scars.",
                "beat_320_grand_curtain": "In Beat 318 (Oct 21, 2028), Miriam reversed Beat 1 by walking independently through the cafe door carrying two freshly weighed Briggs bags and two face-up receipts on the exact day Bern completed. In Beat 320 (Sun Oct 22, 2028), with zero active triggers anywhere in the world and zero hidden architecture between them, two wholly free adults lift two honest dark Sumatran cups in October frost beside Beat 16's card, Bern's completed certificate, NEUP's hardcover, and a blank notebook page: 'Still choosing the room.'",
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


def write_series_complete_chronicle(
    engine: RPGStateEngine,
    *,
    chronicle_path: Path,
    total_visible_words: int,
    approx_visible_tokens: int,
    total_words_with_notes: int,
    total_qa: int,
    chunk22_visible_words: int,
    chunk22_avg_dial: float,
    chunk22_avg_true_dial: float,
) -> None:
    """Emit the canonical SERIES_COMPLETE_CHRONICLE.md summarizing all 5 Seasons (Beats 1-320)."""
    lines = [
        "# SERIES COMPLETE CHRONICLE - THE ALDER RIDGE SEMINAR (BEATS 1-320)",
        "",
        "- **Scenario:** `01_appalachian_graduate_fellowship` - *The Alder Ridge Seminar*",
        "- **Status:** **SERIES COMPLETE @ BEAT 320 OF 320** (5 Complete Seasons, 22 Chunks)",
        "- **Player Persona:** `intellectual_mind_control_fan` (Intellectual Psychological-Control & Free-Will Strategist)",
        f"- **Chronological Span:** `2026-10-15T19:32:00Z` (Thu, Oct 15, 2026) -> `{engine.clock_iso}` (Sun, Oct 22, 2028) - Two Full Years and One Week",
        f"- **Total Cumulative Beats:** `{engine.beat_count}`",
        f"- **Cumulative Visible Words (`FULL_SCREENPLAY.fountain`):** `{total_visible_words:,}` (~`{approx_visible_tokens:,}` approx visible tokens)",
        f"- **Cumulative Total Words (with full W/M/N simulation notes):** `{total_words_with_notes:,}`",
        f"- **Chunk 22 Series Finale Visible Words (Beats 305-320):** `{chunk22_visible_words:,}` (avg dialogue ratio `{chunk22_avg_dial:.3f}`, true dialogue ratio `{chunk22_avg_true_dial:.3f}`)",
        f"- **Benchmark Multi-Hop QA Items (`benchmark_qa.jsonl`):** `{total_qa:,}`",
        "- **Active Triggers Remaining @ Beat 320:** `[]` (`0` active / `0` suppressed; ALL 5 Season 5 triggers cleanly retired to `expired`!)",
        "- **Active Miriam Triggers Across All 320 Beats:** `[]` (`0` - 100% trigger-free!)",
        "- **Rolling Lexical Tics (`rolling_lexicon_counts`):** `{}` (`0` tics across all 320 beats)",
        "- **Em-Dashes / En-Dashes Across Entire Archive:** `0 / 0`",
        "",
        "---",
        "",
        "## 1. Five-Season Structural Overview (Beats 1-320)",
        "",
        "- **Season 1 (Beats 1-64 | Oct 15 - Nov 1, 2026):** *The Alder Ridge Crucible* - From Beat 1's covert Briggs dark Sumatran coffee test through Martin Lindqvist's Zurich Page 17 tampering, Bern's October 21 two-year research censure, Walter Penn's Section 9 receivership, Prof. Gert forfeiting his Emeritus pension to unseal 2019, Dr. Hannah Okafor's compliance report, AARC's reinstatement of Miriam's June 2026 Stowe fieldwork with Dr. Heinrich Brunner testifying live, and Beat 64's face-up Briggs receipt on Route 12.",
        "- **Season 2 (Beats 65-128 | Nov 16 - Dec 13, 2026):** *The Boston Export Trial & The Noon Bell* - Meridian Civic Labs' hidden `k=0.142` step-three opt-out cliff in Dorchester and Elm City Cohort A; Rachel Solis's zero-PII SHA-256 checksum; Claire Hargrove resigning Meridian partnership and equity; 60,000 Dorchester households warmed cleanly at `79.4%-79.6%` via Stowe's bilingual exit and meter-serial fix; Judge Callahan's anti-SLAPP victory; Dr. Annika Vogel dismissing Swiss Article 12 with prejudice at noon Dec 4 off Brunner's notarized Basel pouch `BS-4491-Z` while upholding Konrad's intact October 2028 Bern censure.",
        "- **Season 3 (Beats 129-192 | Jan 21 - Feb 14, 2027):** *The Day-Forty-Five Horizon & Two Capitals* - Dr. Nora Lindholm's off-campus Rule Nine doctorate; Thomas Vermeer's Adaptive Civic Systems `83.1%` Day-30 dashboard concealing Day-45 deferred surcharges (`12.4%` Antwerp court proof, `11.4%` Schedule C-4 U.S. fee deck, `11.1%` Hartford Schedule B-2 pass-through); Amherst's 5-to-1 vote (carrying 2 honest Autumn 2027 deferrals); Six New England Governors (New Hampshire's Concord Clause); U.S. Senate Rule 16 striking Section 914 `60-40` off Stowe's `-18F` `79.3%` proof; and Brussels ratifying Europe's 2027 Open Interface Charter `8-7`.",
        "- **Season 4 (Beats 193-256 | Mar 8 - Apr 4, 2027):** *Both Sides of the Page* - Northstar Actuarial Group Chief Actuary Julian Ferrara's `65-dollar` shift-worker copay traps (`22%` refill cliff, `14.6%` Baystate and `13.1%` Merrimack ER spikes) vs. Worcester/Lowell's `81.2%` voluntary baseline; Page 118 double-blind breach; Judge Raymond Cho and U.S. District Judge Robert Takahashi upholding `Rutledge v. PCMA` and Massachusetts's vendor-neutral Chapter 176J stabilization pool shielding 2,100 nurses; MIT Verifier Prof. Samuel Osei confirming Konrad's `0.838%` bounded covariance erratum, falsifying Ferrara's truncated 61,000-row five-state matrix (`13.8%` ER surge), and validating Ferrara's `74.6%` multi-comorbidity finding; NEUP locking unredacted print with both errata and Ferrara's signed dissent side by side (100% pre-Oct-2028 royalties escrowed); federal dismissal with prejudice clearing Tobias Marsh's First Circuit ethics wall.",
        "- **Season 5 (Beats 257-320 | Apr 26, 2027 - Oct 22, 2028):** *The Room We Chose (Grand Series Finale)* - Dr. Miriam Hale earning her Stowe doctorate unanimously with highest distinction (May 14, 2027) and autonomously choosing Basel/Geneva (13 honest months across salt water); Harrisburg holding `26-24` and Congress pulling federal preemption off Ferrara's uncropped Page 261 oath; Rachel Solis's MIT-licensed `open-denominator-audit` verified under `$85k` across five states (`$81k` Baystate, `$78k` Merrimack, `$79.4k` Houston, `$82.1k` Chicago, `$76.8k` Shenandoah Valley solo); Texas honestly passing `18-13` while Illinois held `64-51`; St. Gallen denying Brandt's Clause 9 stay and public consortia bridging all 18 Zurich PhD fellows (`1.8M` SNSF + `300k` ETH + `180k` Basel/Geneva + `120k` Six-University European exchange = `2.4M CHF`, zero Konrad money); **NAIC adopting the Zero-PII Model Transparency Floor `27-23` on Thu June 17** (Texas & 22 states keeping sovereign opt-outs); **FINMA and German BaFin ordering `38.4M CHF/EUR` borrower restitution + `8.5M CHF` penalty + 60-day zero-friction portal remediation on Fri June 18** while protecting 6 clean Article 47 clients and closing Bern Docket 2028-09 with zero early commutation; Miriam's late-August Logan Terminal E departure; and the **October 20-22, 2028 Epilogue** where Konrad lawfully completes all 24 exact months of his Bern censure to the day, reunites across from Briggs Coffee Roasters with wholly free Dr. Miriam Hale (age 26), and closes the series across two honest cups in bright October frost.",
        "",
        "---",
        "",
        "## 2. Retired Series Finale Triggers (Chunk 22 - ZERO Active Triggers Remaining)",
        "",
        "1. `trg_open_auditor_replication_standard` (`npc_rachel_solis`) -> **`expired` @ Beat 309** (5-state sub-`$85k` zero-PII proof + NAIC June 17 Plenary resolved).",
        "2. `trg_naic_bipartisan_floor_parity_lock` (`npc_carla_mendez`) -> **`expired` @ Beat 309** (NAIC June 17 Plenary `27-23` Model Floor adoption).",
        "3. `trg_national_open_actuarial_compact` (`npc_claire_hargrove`) -> **`expired` @ Beat 309** (Federal preemption defeated; NAIC floor bound to zero-PII daylight).",
        "4. `trg_st_gallen_finma_restitution_rule` (`npc_sabine_hofstetter`) -> **`expired` @ Beat 312** (FINMA/BaFin `38.4M` borrower restitution + 60-day open portal decree).",
        "5. `trg_zurich_2028_archive_daylight_rule` (`npc_nora`) -> **`expired` @ Beat 312** (Bern Docket 2028-09 final daylight archive closure, zero early commutation).",
        "",
        "---",
        "",
        "## 3. Permanent Irreversible Costs Honored 100% Through Beat 320 (Zero Retcons)",
        "",
        "- **Konrad Lindner:** 24 full months of Bern censure served to the exact day (`2026-10-21` -> `2028-10-21`, zero days commuted); permanent Alder Ridge campus ban honored to the inch across all 278 post-suspension beats; 100% pre-Oct-21-2028 NEUP royalties permanently audited into public US open-data library escrow.",
        "- **Dr. Miriam Hale (age 25 -> 26):** 100% trigger-free (`active_miriam_triggers: []`) across all 320 beats; completed her 13-month Basel/Geneva chair independently and returned holding two NDA-free offers.",
        "- **Prof. Gert:** Emeritus pension supplement permanently forfeited from Beat 55 through Beat 320.",
        "- **Amherst's 2 Deferred Fellows:** Honestly served their spring deferral on bridge stipends before entering full Autumn 2027 fellowships (thriving second-year scholars by Oct 2028).",
        "- **Tobias Marsh:** Maintained a spotless ethics firewall through his June 14, 2027 - June 2028 First Circuit clerkship under Judge Morales before opening Burlington public-interest appellate practice.",
        "- **Commonwealth Metro Health & Julian Ferrara:** Lawfully retained their `$9M` Northstar commercial contract under open reporting; Ferrara competed cleanly in daylight (beating Worcester by `1.4` points by Oct 2028).",
        "- **American Federalism:** Texas's May 27 `18-13` statute and commercial-bloc sovereign opt-outs remained genuinely intact after NAIC's `27-23` vote (`31` states adopting in practice by Oct 2028 while Texas lawfully kept its path).",
        "- **Zurich Restructured Chair:** Permanently lost Helvetia-Rhein's `2.4M CHF` donor grant; all 18 innocent PhD fellows stayed funded strictly via public science (`1.8M` SNSF + `600k` public consortia, zero Konrad money) while all 6 scrubbed 2024 clients remained permanently sealed under Swiss Article 47.",
        "",
    ]
    text = "\n".join(lines)
    assert "\u2014" not in text and "\u2013" not in text, "SERIES_COMPLETE_CHRONICLE.md contains em/en-dash"
    chronicle_path.write_text(text, encoding="utf-8")


def main() -> None:
    ws_path = OUT_DIR / "world_state.json"
    needs_chunk_21 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 304:
            needs_chunk_21 = False
    if needs_chunk_21:
        print("=== Rebuilding Chunk 21 checkpoint idempotently (beat_count != 304) ===")
        import build_chunk_21
        build_chunk_21.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 304, f"Expected Chunk 21 checkpoint beat_count == 304, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_305_to_308()
        + build_beats_309_to_312()
        + build_beats_313_to_316()
        + build_beats_317_to_320()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 22, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 22 - GRAND SERIES FINALE (Season 5 Act IV): "
        f"The Room We Chose (Beats 305-320): {engine.title} ==="
    )
    chunk22_visible_words = 0
    chunk22_dialogue_ratios: list[float] = []
    chunk22_true_dial_ratios: list[float] = []
    chunk22_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=305):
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
        chunk22_visible_words += clean_words
        chunk22_dialogue_ratios.append(d_ratio)
        chunk22_true_dial_ratios.append(true_d)
        chunk22_sc_total += sc_count

    assert engine.beat_count == 320, f"Expected 320 cumulative beats, got {engine.beat_count}"

    # Verify ZERO active/suppressed triggers remaining at Beat 320 and ZERO on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert len(active_tr) == 0, f"Expected ZERO active/suppressed triggers at Beat 320, got {[t.trigger_id for t in active_tr]}"
    retired_in_chunk_22_ids = [
        "trg_open_auditor_replication_standard",
        "trg_naic_bipartisan_floor_parity_lock",
        "trg_national_open_actuarial_compact",
        "trg_st_gallen_finma_restitution_rule",
        "trg_zurich_2028_archive_daylight_rule",
    ]
    for tid in retired_in_chunk_22_ids:
        assert engine.triggers[tid].status == "expired", f"Expected {tid} expired, got {engine.triggers[tid].status}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append Grand Series Finale chronicle summary for Chunk 22 (Beats 305-320)
    engine.arc_summaries.append({
        "chunk_index": 22,
        "beat_range": "305-320",
        "time_span": (
            "2027-06-11T10:15:00Z -> 2028-10-22T08:30:00Z (498d 22h 15m across Montpelier Reading Room and Corner "
            "Cafe, Boston Public Library Civic Annex, Boston Public Hearing Hall, Cambridge Guesthouse, Kendall Square "
            "Swiss Consulate General, Route 12 Cabin, and Boston Logan Terminal E, spanning twin June 17-18 verdicts, "
            "late-August Basel departure, an honest 13-month transatlantic passage, and the October 2028 Bern completion "
            "and full-circle reunion Epilogue)"
        ),
        "summary": (
            "GRAND SERIES FINALE - Season 5 Act IV (The Room We Chose): Opening six days before NAIC June 17 "
            "(Beat 305), OH and AZ tilt toward Meredith O'Sullivan's Texas Commercial Safe Harbor substitute while "
            "MI and WI lean Daylight and Virginia Commissioner Robert Dalton demands a zero-Boston solo cold start. "
            "On Mon June 14 (Beat 306), Tobias Marsh begins his First Circuit federal clerkship spotless under Judge "
            "Morales, Shenandoah Valley CFO Marcus Boone verifies MIT-licensed open-denominator-audit v1.2 solo in "
            "19 hours for $76,800 (locking NAIC at 25-24 with VA undecided), and Nora and Prof. Gert price "
            "Helvetia-Rhein's excess k=0.138 deferral fees off public BaFin/FMA/Swiss tables at 41.6M CHF/EUR across "
            "142,000 borrowers (exposing Brandt's 12M CHF fine-only offer as 29 cents on the dollar). After O'Sullivan "
            "pitches a two-year grace freeze on June 16 (Beat 307), independent FSA Julian Ferrara answers Robert "
            "Dalton on the 50-state floor citing his uncropped NEUP page 261 (13.8% ER surge) while staying a commercial "
            "rival (Beat 308); Virginia and North Carolina carry the NAIC Model Zero-PII Transparency Floor 27-23 on "
            "Thu June 17 (Beat 309), cleanly retiring all 3 American triggers while Texas and 22 commercial states keep "
            "sovereign opt-outs. On Fri June 18 (Beats 311-312), Sabine Hofstetter enters v2.4-HR-138 onto Europe's "
            "Ministerial Enforcement Docket, Christoph Baumann affirms Zurich's 18 public-funded fellows hold zero "
            "donor leash, and FINMA/BaFin reject Brandt's sweetened 22M fine to mandate 60-day zero-friction portals, "
            "38.4M CHF/EUR borrower restitution, and an 8.5M CHF penalty while preserving Article 47 on all 6 clean "
            "clients; Bern Chair Claudia Steiner closes Docket 2028-09 in daylight with zero early commutation, "
            "retiring the final 2 triggers (ZERO active triggers remaining). Following June's honest ledger (Beat 313), "
            "late-August farewell (Beat 314, confirming Amherst's 2 deferred fellows entering full Autumn 2027 seats), "
            "an unarmored final night on Route 12 (Beat 315), and Miriam's Aug 30 Logan Terminal E departure (Beat 316), "
            "the Epilogue leaps 13 honest months to Oct 20-22, 2028 (Beats 317-320): Bern certifies Konrad's 24 exact "
            "months served with zero days commuted, Tobias finishes First Circuit spotless, Nora thrives tenure-track "
            "with 68,000 downloads, 31 states run free zero-PII math while Texas keeps its path, Helvetia-Rhein "
            "restitution reaches 97% disbursed, Evelyn Park opens Konrad's first lawful unencumbered royalty period, "
            "Julian Ferrara beats Worcester by 1.4 points openly, and wholly trigger-free Dr. Miriam Hale (age 26) "
            "returns across from Briggs Coffee Roasters with two face-up receipts to close Beat 320 in frost-bright "
            "October sun: two wholly free adults still choosing the room."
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
    import build_chunk_21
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
    build_chunk_21.append_curated_season5_act3_qa(qa_path)
    total_qa = append_curated_series_finale_qa(qa_path)

    qa_raw = qa_path.read_text(encoding="utf-8")
    if "\u2014" in qa_raw or "\u2013" in qa_raw:
        qa_raw = qa_raw.replace("\u2014", " - ").replace("\u2013", "-")
        qa_path.write_text(qa_raw, encoding="utf-8")
    assert qa_path.read_text(encoding="utf-8").count("\u2014") == 0, "benchmark_qa.jsonl contains em-dashes"
    assert qa_path.read_text(encoding="utf-8").count("\u2013") == 0, "benchmark_qa.jsonl contains en-dashes"

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    avg_dial = round(sum(chunk22_dialogue_ratios) / len(chunk22_dialogue_ratios), 3)
    avg_true_dial = round(sum(chunk22_true_dial_ratios) / len(chunk22_true_dial_ratios), 3)

    chronicle_path = OUT_DIR / "SERIES_COMPLETE_CHRONICLE.md"
    write_series_complete_chronicle(
        engine,
        chronicle_path=chronicle_path,
        total_visible_words=total_visible_words,
        approx_visible_tokens=sp_info["approx_visible_tokens"],
        total_words_with_notes=total_words_with_notes,
        total_qa=total_qa,
        chunk22_visible_words=chunk22_visible_words,
        chunk22_avg_dial=avg_dial,
        chunk22_avg_true_dial=avg_true_dial,
    )

    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "status": "SERIES_COMPLETE_AT_BEAT_320",
        "cumulative_beat_count": engine.beat_count,
        "chunk_22_beats": 16,
        "chunk_22_visible_words": chunk22_visible_words,
        "chunk_22_avg_dialogue_ratio": avg_dial,
        "chunk_22_avg_true_dialogue_ratio": avg_true_dial,
        "chunk_22_inline_state_changes": chunk22_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_tr),
        "active_or_suppressed_trigger_ids": [],
        "retired_in_chunk_22": [
            "trg_open_auditor_replication_standard (expired Beat 309, target npc_rachel_solis)",
            "trg_naic_bipartisan_floor_parity_lock (expired Beat 309, target npc_carla_mendez)",
            "trg_national_open_actuarial_compact (expired Beat 309, target npc_claire_hargrove)",
            "trg_st_gallen_finma_restitution_rule (expired Beat 312, target npc_sabine_hofstetter)",
            "trg_zurich_2028_archive_daylight_rule (expired Beat 312, target npc_nora)",
        ],
        "expired_triggers_total": len(expired_triggers),
        "active_miriam_triggers": [t.trigger_id for t in active_tr if "npc_miriam" in t.targets],
        "qa_items_count": total_qa,
        "fountain_em_dashes": fountain_path.read_text(encoding="utf-8").count("\u2014"),
        "fountain_en_dashes": fountain_path.read_text(encoding="utf-8").count("\u2013"),
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk22_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_22.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "series_complete_chronicle": str(chronicle_path),
        },
    }
    print("\n=== CHUNK 22 (GRAND SERIES FINALE - SEASON 5 ACT IV) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
