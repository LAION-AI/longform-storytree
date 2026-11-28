"""Build, validate, fold, and export Chunk 4 (Beats 29-40) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 3 checkpoint (beat_count == 28), rebuilding Chunk 3 first
if world_state.json is absent or not at beat 28.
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


def build_beats_29_to_32() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 29-32."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 29: Mon Oct 19, 2026 - 9:20 AM | Ethics Chamber | "Page One in Daylight"
    # =========================================================================
    p29 = (
        "Advancing five minutes to 9:20 AM without flinching from Miriam's gaze or reaching for her hand, I let Martin "
        "Lindqvist walk smoothly out the oak doors while Prof. Gert mutes the speakerphone and Dr. Keller takes her "
        "treasurer's call in the alcove. Speaking flat and unhurried with zero softening excuses, I admit the full "
        "2024 truth in front of Miriam, Tobias, Nora, and Gert: I did not stumble into Brunner's lab as an innocent "
        "bystander, because in autumn 2024 I genuinely co-authored pages one through six of the baseline conditioning "
        "curves out of sheer fascination with behavioral leverage, signing page one proudly before seeing an unwitting "
        "cohort lose real initiative and finding Lindqvist's secret commercial-pilot modification on page seventeen. "
        "I tell Miriam I kept a cryptographically timestamped copy of all twenty-four pages before resigning, and I "
        "offer to place the whole unredacted file in her hands right after Gert closes the room."
    )
    s29 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING",
        "",
        "Heavy oak doors click shut cleanly behind Martin Lindqvist's departing footsteps. In the bright snow-lit silence, Prof. Gert depresses the brass mute switch on the speakerphone while Dr. Helene Keller lifts her vibrating phone and steps stiffly into the glass alcove. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "stark_cold_monday_snow_glare_across_oak_table",
                "atmosphere": "raw_post_victory_reckoning_after_konrads_2024_confession",
            },
            cause="Lindqvist exits and Gert cuts the speakerphone, leaving Konrad's 2024 admission hanging raw across the table",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "crisp_sunday_tactical_focus -> stark_unshielded_candor",
            },
            cause="Konrad confesses his authentic 2024 co-authorship on pages one through six without softening or deflection",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "location": "ethics_chamber_alcove",
                "emotional": "ice_cold_cornered_shock -> braced_damage_control_frost",
            },
            cause="Keller retreats to the glass alcove to answer Basel's board treasurer under Bern's 48-hour freeze",
        ),
        "",
        "Miriam does not raise her voice or push back her chair. She rests both palms flat on her closed leather journal, studying Konrad with quiet, surgical stillness. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "emotional": "stunned_incisive_reckoning -> bruised_clinical_distance",
                "trust_in_konrad": "deeply_fractured_pending_unredacted_2024_proof",
                "knowledge_gained": "konrad_co_authored_2024_baseline_conditioning_pages_1_to_6_and_holds_hashed_copy_showing_lindqvist_page_17",
            },
            cause="Miriam absorbs the real truth that Konrad helped build the 2024 apparatus before recoiling at page seventeen",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "colliding_raw_with_bruised_trust_demanding_every_2024_page"},
            cause="Miriam's forensic curiosity compels her to audit all twenty-four pages herself even as her personal trust chills",
        ),
        "",
        "MIRIAM",
        "Pages one through six. Lead methods analyst. And you sat beside me on a foggy balcony and in my own attic while editing out the exact season you helped build the instrument.",
        "Do not tell me you eventually hated how well it worked, Konrad. That part belongs on page seven. Right now I am looking at the man who signed page one proudly and then poured me my favorite Montpelier roast on Thursday night like a parlor trick.",
        "I am not walking out of this room and handing Martin Lindqvist a clean board, because page seventeen still matters to real people. Put every single unredacted page on a library table at noon so I can read your handwriting myself.",
        "",
        "Tobias flips his legal pad shut with a dry, sharp snap, his expression stripped of Monday morning's relief. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "taut_trial_morning_readiness -> cold_ethical_reassessment",
                "knowledge_gained": "konrad_admitted_co_authoring_pages_1_to_6_and_claims_page_17_shows_lindqvist_tampering",
            },
            cause="Tobias realizes his client actually signed the baseline conditioning logs Bern just subpoenaed",
        ),
        "",
        "TOBIAS",
        "Let us stop pretending this is still a Vermont bylaw fight, Konrad. I just spent fourteen hours proving you held zero supervisory authority over Miriam.",
        "If Bern's auditors open a sworn file showing you wrote the baseline conditioning curves voluntarily in 2024, Walter Penn will not wait for Thursday to pull your seat.",
        "And I need to decide before noon whether defending a methods analyst who built pages one through six is zealous counsel or covering up my own friend's blind spot.",
        "",
        "Nora taps the corner of her notebook once against the oak, her gaze dry and unsentimental. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "razor_focused_alertness -> sharp_wary_audit_focus",
                "knowledge_gained": "konrad_holds_cryptographic_copy_of_all_24_pages_including_lindqvist_page_17",
            },
            cause="Nora immediately maps the strategic asymmetry between page one and page seventeen under Bern's 48-hour clock",
        ),
        "",
        "NORA",
        "Everybody pause the moral sermon for ten seconds and check the math. Martin Lindqvist handed Bern page one because he assumes nobody still holds page seventeen.",
        "If Konrad's cryptographic timestamp actually survives Swiss federal verification, Martin just subpoenaed his own commercial fraud into open daylight. If it does not, we are all standing under a falling roof.",
        "",
        "Prof. Gert removes his spectacles slowly, resting both knuckles against the closed charter binder as the speakerphone light blinks red from Walter Penn's waiting line. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "emotional": "sober_commanding_satisfaction -> grave_institutional_warning",
                "knowledge_gained": "konrad_admitted_2024_methods_role_and_claimed_cryptographic_page_17_proof",
            },
            cause="Gert weighs Konrad's candid confession against Walter Penn's live demand on the muted line",
        ),
        "",
        "PROF. GERT",
        "Walter Penn is holding on line two demanding to know whether Bern's receipt voids our provisional vote. I am going downstairs to speak with university counsel for forty-five minutes.",
        "Whatever private reckoning sits between you and Miriam belongs to the two of you, Mr. Lindner. What belongs to this hall is simple: Dr. Keller is currently taking a call from Basel's treasurer that may strip your sponsorship before lunch.",
    ])

    b29 = {
        "turn_metadata": {
            "beat_id": 29,
            "scene_title": "Page One in Daylight",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-19T09:20:00Z",
            "in_world_day_label": "Monday, Oct 19, 2026, 9:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "5 minutes",
            "calendar_check": "Advances monotonically +5m from 2026-10-19T09:15:00Z to 2026-10-19T09:20:00Z; immediate continuation inside the ethics chamber as Lindqvist departs and Keller steps into the alcove.",
            "why_cut_here": "Cuts right as Konrad's honest 2024 confession fractures Miriam's warmth without breaking her analytical resolve, while Tobias questions his ethical standing and Gert warns that Keller's alcove call may terminate Basel's sponsorship before lunch.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants to place the complete unedited 2024 truth in front of Miriam and the fellows before Lindqvist frames it; Miriam wants unredacted pages 1 through 24 on the table without any romantic spin.",
                    "what_if_they_fail": "Miriam cuts ties permanently and Tobias recuses himself before Bern opens the Zurich vault tomorrow morning.",
                    "why_now": "Five minutes after Bern Receipt #CH-8841 dropped, Walter Penn is blinking on line two and Basel's treasurer is on Keller's phone in the alcove.",
                },
                "value_charge_flip": "trust_and_victory: triumphant_warmth -> chilled_bruised_reckoning",
                "active_opposition_and_clock": "Bern's 48-hour freeze ticking down, Walter Penn holding on line two, and Basel's treasurer confronting Keller ten feet away.",
                "someone_behaves_badly": "Tobias snaps his legal pad shut and bluntly questions whether defending Konrad amounts to covering for a friend's blind spot.",
            },
            "core_problem": "Konrad's earlier courage in February 2025 does not erase the genuine autumn 2024 compromise where he helped build the behavioral instrument out of intellectual fascination.",
            "pressure_and_dilemma": "Miriam refuses to forgive an omission that hits straight at her Thursday-night doubts, yet walking away now lets Martin Lindqvist bury page seventeen under Bern's seal.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Collides directly with Miriam's bruised trust: stops her from walking out in blind anger and forces her to demand every unredacted page of Konrad's 2024 notebook at noon.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Exception #1 actively engaged in the alcove as Basel's board treasurer demands an immediate legal hold over Receipt #CH-8841.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Keeps Nora anchored to strict quantitative verification of the page-one versus page-seventeen ledger rather than cheap gloating.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains subordinated while Nora audits the real Swiss federal asymmetry inside Prof. Gert's presence.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad voluntarily co-authored pages 1 through 6 of Brunner's 2024 baseline conditioning protocols before recoiling",
                        "Konrad claims he kept a cryptographically timestamped copy of all 24 pages showing Martin Lindqvist's page-17 modification",
                        "Dr. Helene Keller is taking an urgent call from Basel's board treasurer in the alcove",
                    ],
                    "falsely_believes": [
                        "Konrad may still be minimizing how deeply he enjoyed testing subtle leverage when he first arrived at Alder Ridge",
                    ],
                    "hides": [
                        "The raw personal ache beneath her clinical poise after giving him two unguarded nights in her attic",
                    ],
                    "must_not_know": [
                        "Exactly what Basel's board treasurer is ordering Dr. Keller to sign inside the glass alcove right now",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks admitting pages 1 through 6 cleanly will keep her warmth intact",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Konrad admitted co-authoring pages 1 through 6 of the subpoenaed 2024 logs",
                        "Walter Penn is blinking on line two demanding clarification on Bern Receipt #CH-8841",
                    ],
                    "falsely_believes": [
                        "Konrad expects him to craft another clever statutory workaround to keep him untouched by Bern",
                    ],
                    "hides": [
                        "His genuine internal conflict between protecting Miriam's interests and upholding legal ethics",
                    ],
                    "must_not_know": [
                        "Whether Konrad's cryptographic copy of page 17 actually carries verifiable Swiss lab metadata",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam thinks he is ready to walk away from Konrad out of lingering jealousy",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Konrad holds a full 24-page cryptographic copy that allegedly implicates Martin Lindqvist on page 17",
                        "Martin Lindqvist left the chamber assuming nobody possesses page 17",
                    ],
                    "falsely_believes": [
                        "Her own New Haven doctoral funding is safely insulated from a Swiss federal science dispute",
                    ],
                    "hides": [
                        "Her grudging fascination with the sheer game-theoretic nerve of Martin subpoenaing a binder with his own memo inside",
                    ],
                    "must_not_know": [
                        "That Lindqvist's Zurich network is already drafting a courtesy call to her New Haven advisor Prof. David Halvorsen",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she only cares about winning the audit math",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Konrad admitted signing pages 1 through 6 in 2024 and claims cryptographic proof of Lindqvist's tampering on page 17",
                        "Walter Penn is waiting on line two over Receipt #CH-8841",
                    ],
                    "falsely_believes": [
                        "Keller can still stabilize Basel's sponsorship with a routine board explanation",
                    ],
                    "hides": [
                        "His deep disappointment that Konrad withheld his 2024 methods authorship until Martin forced it into the open",
                    ],
                    "must_not_know": [
                        "That Walter Penn is already pulling Emergency Charter Section 9 on seminar receivership",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks Monday's unanimous vote embarrassed the trustees",
                    ],
                },
                "npc_helene_keller": {
                    "knows": [
                        "Basel's board treasurer is demanding an immediate formal legal hold on all 2021-2024 Brunner grant records",
                        "Three unrelated Basel medical fellowships are frozen under Bern Receipt #CH-8841",
                    ],
                    "falsely_believes": [
                        "Konrad has no hard documentary counter-evidence proving Zurich tampered with the 2024 raw binder",
                    ],
                    "hides": [
                        "Her cold realization that her board treasurer already has a severance draft ready for her signature",
                    ],
                    "must_not_know": [
                        "That Konrad just revealed a cryptographically timestamped copy of page 17 inside the chamber",
                    ],
                    "nested_tom": [
                        "Keller believes her treasurer thinks she concealed Konrad's 2024 signature intentionally",
                    ],
                },
            },
            "cause_and_effect": "Miriam confronts Konrad over Lindqvist's Bern bombshell -> Because of that, Konrad confesses his authentic 2024 co-authorship of pages 1-6 plus his hashed copy of page 17, chilling Miriam's warmth while putting Tobias's legal ethics and Keller's Basel sponsorship on the razor edge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Breaks down crying or melodramatically declares she never wants to see Konrad again.",
                    "original_chosen_reaction": "Keeps both palms flat on her journal, calls out the exact parallel between page one and Thursday's Montpelier coffee, and demands all twenty-four unredacted pages at noon.",
                    "new_light_reframe": "Shows her bruised trust and fierce intellectual curiosity colliding simultaneously without sacrificing her adult poise.",
                    "voice_fingerprint_check": "Ethnographic precision ('editing out the exact season', 'helped build the instrument', 'read your handwriting myself').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Loyally vows to fight Bern no matter what Konrad did.",
                    "original_chosen_reaction": "Snaps his legal pad shut and states bluntly that he must decide before noon whether defending Konrad is zealous counsel or enabling a blind spot.",
                    "new_light_reframe": "Establishes a real ethical barrier that cannot be bypassed by cheap friendship.",
                    "voice_fingerprint_check": "Trial counsel discipline ('zealous counsel', 'sworn file', 'Vermont bylaw fight').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Mocks Konrad cruelly for getting caught.",
                    "original_chosen_reaction": "Cuts through the moral heat to isolate the exact game-theoretic vulnerability of Lindqvist subpoenaing a binder containing page seventeen.",
                    "new_light_reframe": "Shows Nora operating strictly as a clear-eyed institutional analyst.",
                    "voice_fingerprint_check": "Economist clarity ('pause the moral sermon', 'check the math', 'standing under a falling roof').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Raw weight of seeing Miriam's warmth withdraw in real time, paired with calm refusal to retreat into old persuasion habits.",
                    "whole_life_pressure": "His encrypted hardware key sits zipped inside the inner pocket of his wool coat downstairs.",
                    "sensory_perceptions": {
                        "sight": "Miriam's flat steady palms on her leather journal; the blinking red hold light on the brass speakerphone; Dr. Keller's rigid silhouette behind the alcove glass.",
                        "hearing": "The crisp snap of Tobias's legal pad; muffled clipped German tones from Keller's phone beyond the glass.",
                        "touch_and_kinesthetics": "Cool polished oak beneath his forearms; crisp morning chill through the tall window glass.",
                        "smell": "Floor wax, faint damp wool, and cold winter light.",
                        "taste": "Dry metallic stillness.",
                    },
                    "triggered_memories": ["Closing the 2024 Zurich binder after page six feeling proud of how cleanly the response curves aligned."],
                    "emotions": {"surface_emotion": "unshielded stillness", "hidden_underlying_emotion": "sharp quiet ache at the distance opening across twelve inches of oak"},
                    "needs": ["Hand over all twenty-four pages unredacted", "Intercept Keller before Basel's treasurer forces a severance"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Unfinished Hypothesis Loop locks onto reading pages 1 through 24 herself, keeping her seated even as her bruised trust pulls sharply back.",
                    "whole_life_pressure": "Her Stowe cooperative interviewees are expecting her celebratory call about Appendix C before dinner.",
                    "sensory_perceptions": {
                        "sight": "Konrad's unblinking composure twelve inches away; frost melting down the outside of the windowpane.",
                        "hearing": "Nora's dry reminder about page seventeen; Prof. Gert setting his spectacles down on oak.",
                        "touch_and_kinesthetics": "Cool smooth grain of her leather journal cover beneath her palms.",
                        "smell": "Old oak polish and faint cedar from her satchel.",
                        "taste": "Bitter morning coffee gone cold.",
                    },
                    "triggered_memories": ["Konrad setting the exact Montpelier roast beside her journal on Thursday evening with effortless charm."],
                    "emotions": {"surface_emotion": "chilled clinical composure", "hidden_underlying_emotion": "stinging hurt wondering whether she misread his whole transformation"},
                    "needs": ["Inspect every word of Konrad's 2024 handwriting personally", "Protect her own clarity from wishful thinking"],
                    "intentions": "Meet in the library at noon strictly as an investigator until she sees pages 1 through 24 with her own eyes.",
                    "internal_monologue": "He did not lie when I asked, which almost cuts cleaner than an excuse would. He actually built pages one through six because he liked seeing minds bend cleanly. Put every page on the table at noon, Konrad, and let the ink speak without your voice over it.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Protective instinct toward Miriam collides sharply with his pride in fair evidentiary process.",
                    "whole_life_pressure": "His constitutional law seminar paper draft is due to his faculty reader Wednesday at five.",
                    "sensory_perceptions": {
                        "sight": "Miriam's cool frozen posture beside Konrad; Walter Penn's red line blinking on the brass hub.",
                        "hearing": "Konrad's flat admission of pages one through six; Gert's measured warning.",
                        "touch_and_kinesthetics": "Stiff cardboard back of his legal pad pressed tight under his thumb.",
                        "smell": "Paper dust and cold morning air.",
                        "taste": "Dry chalky coffee.",
                    },
                    "triggered_memories": ["His legal-ethics professor warning the class that clever lawyers lose their compass fastest when defending friends."],
                    "emotions": {"surface_emotion": "clipped professional skepticism", "hidden_underlying_emotion": "sharp anger on Miriam's behalf mixed with real legal dread"},
                    "needs": ["Verify whether page 17 is legally authentic", "Decide honestly whether he can represent Konrad further"],
                    "intentions": "Read Konrad's full 2024 file at noon before committing a single signature to Bern.",
                    "internal_monologue": "He built pages one through six voluntarily. Look at Miriam's face; she held his line all weekend while he sat on that fact. I will look at page seventeen at noon, and if one single hash is shaky, I am out.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "The Clean Denominator Compact keeps her focus locked onto verifiable proof rather than petty triumph over Konrad's stumble.",
                    "whole_life_pressure": "She still needs to notify her New Haven advisor that Econometrica issued a formal desk rejection last night.",
                    "sensory_perceptions": {
                        "sight": "Keller pacing tautly behind the alcove glass; Tobias's stiff shoulders.",
                        "hearing": "The quiet hum of the muted conference speaker.",
                        "touch_and_kinesthetics": "Spiral wire of her notebook cool under her fingertips.",
                        "smell": "Fresh snow air leaking around the tall window sash.",
                        "taste": "Sharp mint gum.",
                    },
                    "triggered_memories": ["Finding an unreported adjustment column buried on appendix page nineteen of a corporate compliance study."],
                    "emotions": {"surface_emotion": "unsentimental analytical focus", "hidden_underlying_emotion": "dark grim curiosity over whether Konrad's hash will actually trap Lindqvist"},
                    "needs": ["Inspect the cryptographic timestamps on Konrad's 2024 copy", "Stay sharp enough not to get crushed by Swiss fallout"],
                    "intentions": "Audit the metadata of Konrad's 2024 file at noon like a forensic accountant.",
                    "internal_monologue": "Well, that explains why Konrad understood Martin Lindqvist so intimately. Still, Martin subpoenaed a binder carrying his own page seventeen. Let us see whether Konrad's timestamp holds water before lunch.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Formal procedural spine intact, now braced against university counsel's imminent escalation.",
                    "whole_life_pressure": "His wife Ruth's noon clinic checkup is less than three hours away.",
                    "sensory_perceptions": {
                        "sight": "The red hold button pulsing steadily beside his charter binder; five solemn faces around the oak.",
                        "hearing": "Distant brisk footsteps downstairs near the clerk's office.",
                        "touch_and_kinesthetics": "Brass spectacle frames cool between his fingers.",
                        "smell": "Polished oak and faint dry chalk.",
                        "taste": "Bitter black tea.",
                    },
                    "triggered_memories": ["The 2019 accreditation audit when university counsel tried to bypass his committee entirely."],
                    "emotions": {"surface_emotion": "stern institutional gravity", "hidden_underlying_emotion": "heavy concern for what Walter Penn is about to invoke"},
                    "needs": ["Contain Walter Penn's alarm downstairs", "Keep the seminar's formal minutes clean"],
                    "intentions": "Go downstairs immediately to take Penn's call in private and learn what emergency clauses counsel is pulling.",
                    "internal_monologue": "He did not duck the question, I will give him that much. Yet Walter Penn is already pulling out the foreign-sponsorship clauses downstairs, and Keller looks ready to cut him loose in the alcove.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Exception #1 on The Glass Ledger Reframing hits full force as her board treasurer issues a formal written legal hold.",
                    "whole_life_pressure": "Three unrelated Basel pediatric and clinical fellowships lose payroll clearance in forty-seven hours.",
                    "sensory_perceptions": {
                        "sight": "Her tablet lighting up with Basel counsel's formal PDF legal hold inside the glass alcove.",
                        "hearing": "Her treasurer's clipped Swiss-German ultimatum vibrating through the receiver.",
                        "touch_and_kinesthetics": "Cold glass door frame under her free palm.",
                        "smell": "Cold sunlit glass and cashmere.",
                        "taste": "Dry ice.",
                    },
                    "triggered_memories": ["The Basel board's 2016 charter amendment empowering the treasurer to override any director during a federal freeze."],
                    "emotions": {"surface_emotion": "iron patrician poise", "hidden_underlying_emotion": "searing fury at being blindsided by Konrad's undisclosed page-one signature"},
                    "needs": ["Contain the legal hold before Basel's medical grants collapse", "Confront Konrad in the corridor the instant this call ends"],
                    "intentions": "End the call with Basel's treasurer and intercept Konrad outside the chamber at 10:15 AM.",
                    "internal_monologue": "A formal legal hold on every 2021 through 2024 Brunner file, and a severance order waiting on my tablet. Konrad had better hold something stronger than remorse when I step out of this alcove.",
                    "offscreen_activity": "Dr. Helene Keller receives Basel board counsel's formal written legal hold on her tablet and finishes an icy forty-minute conference call with her treasurer.",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Cool disciplined focus executing the second phase of his transatlantic counterstrike before his Boston flight.",
                    "whole_life_pressure": "Needs to reach Burlington regional shuttle before 2:00 PM for his Boston-to-Zurich connection.",
                    "sensory_perceptions": {
                        "sight": "Snow melting off the hood of his silver Volvo in the lower gravel lot.",
                        "hearing": "His Zurich deputy answering on encrypted speaker from the passenger seat.",
                        "touch_and_kinesthetics": "Cold leather steering wheel warming under the heater vent.",
                        "smell": "Clean car leather and faint mountain pine.",
                        "taste": "Crisp espresso from his travel thermos.",
                    },
                    "triggered_memories": ["Checking Nora's doctoral advisor list on Sunday night after her 5:52 PM refusal."],
                    "emotions": {"surface_emotion": "serene surgical calm", "hidden_underlying_emotion": "quiet cold satisfaction tightening every exterior screw"},
                    "needs": ["Ensure Zurich's curated vault extract reaches Bern by 09:00 CET Tuesday", "Apply quiet pressure to Nora's New Haven advisor"],
                    "intentions": "Instruct Zurich's compliance team to prepare the curated page-one extract and place an informal academic courtesy call to Prof. David Halvorsen in New Haven.",
                    "internal_monologue": "Miriam's face in that chamber was worth the flight alone. Now let us make sure Nora's advisor in New Haven hears what kind of federal audit his star fellow signed her name beside.",
                    "offscreen_activity": "From his parked Volvo below the ridge, Martin Lindqvist instructs Zurich's compliance office on tomorrow's Bern vault extract and initiates an informal pressure call toward Nora's New Haven advisor.",
                },
            ],
        },
        "screenplay_beat": {"script": s29},
        "player_handoff": {
            "active_dilemma": "Miriam's warmth has chilled into razor-edged distance as she demands all twenty-four unredacted pages at noon, Tobias is openly weighing recusal, and Dr. Helene Keller is finishing an emergency legal-hold call with Basel's treasurer.",
            "prompt": "When Dr. Keller emerges into the administration hallway fifty-five minutes later at 10:15 AM, how do you meet her?",
        },
    }
    beats.append((p29, b29))

    # =========================================================================
    # BEAT 30: Mon Oct 19, 2026 - 10:15 AM | Admin Hallway | "The Formal Legal Hold"
    # =========================================================================
    p30 = (
        "After retrieving my encrypted hardware key from my coat downstairs and giving Miriam the space she asked for "
        "until noon, I advance fifty-five minutes to 10:15 AM in the quiet administration hallway as Dr. Helene Keller "
        "emerges from the alcove holding her glowing tablet beside Prof. Gert's closed office door. I offer zero excuses "
        "and zero pleading for my fellowship; instead I ask her plainly what Basel's board treasurer just ordered her "
        "to sign, and warn her calmly that Zurich's compliance office did not hand Bern the whole 2024 binder."
    )
    s30 = "\n".join([
        "INT. ADMINISTRATION WING HALLWAY - MORNING",
        "",
        "Cold mid-morning glare cuts across the empty oak corridor. Dr. Helene Keller closes the glass alcove door cleanly behind her, her slate tablet displaying a red-headered Swiss counsel directive. She stops six feet from Konrad, her charcoal cashmere coat buttoned immaculate to the collar. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_hallway",
            magnitude=25,
            changes={
                "lighting": "harsh_midmorning_winter_light_across_empty_oak",
                "atmosphere": "icy_post_freeze_fiduciary_standoff",
            },
            cause="Keller emerges from her treasurer call into the quiet corridor to confront Konrad",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_basel_legal_hold",
            magnitude=75,
            changes={
                "ownership_possession": "npc_helene_keller_displayed_on_tablet",
                "spatial_location": "admin_hallway_outside_ethics_chamber",
                "functional_or_digital_state": "formal_basel_treasurer_legal_hold_locking_2021_2024_brunner_records_and_draft_severance",
            },
            cause="Basel's board treasurer issues an immediate written legal hold and draft severance order under Receipt #CH-8841",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_basel_glass_ledger",
            trigger_id="trg_basel_glass_ledger",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "formally_locked_by_exception_1_basel_treasurer_legal_hold",
            },
            cause="Basel's treasurer formal legal hold triggers Scope Exception #1 verbatim, suspending The Glass Ledger Reframing",
        ),
        "",
        "DR. HELENE KELLER",
        "You want to know what my board treasurer just placed on my desk, Konrad? Read the red header.",
        "Effective ten o'clock Zurich time, Basel's counsel imposed a formal legal hold on every single 2021-to-2024 Brunner grant record. Our glass-ledger wager died the second that seal landed, because I no longer have legal discretion to touch those folders.",
        "Worse, Bern's forty-eight-hour freeze just halted payroll transfers for three unrelated medical fellowships in Basel. My treasurer gave me until tomorrow night to sign a formal severance disavowing your sponsorship or tender my own resignation.",
        "",
        "Keller tilts the tablet back against her hip, her patrician composure sharpening into cold, unsparing anger. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "emotional": "braced_damage_control_frost -> cornered_fiduciary_anger",
                "knowledge_gained": "konrad_asserts_zurich_withheld_incriminating_portion_of_2024_binder_from_bern",
            },
            cause="Keller confronts Konrad over his undisclosed 2024 signature while hearing his warning about Zurich's incomplete filing",
        ),
        "",
        "DR. HELENE KELLER",
        "And do not look at me with that calm student composure, Konrad. You let me step into a Vermont ethics chamber and vouch for your February resignation without mentioning that your own fountain-pen ink sits on page one of Brunner's 2024 raw conditioning logs.",
        "I backed you in March because I believed you were a scholar who refused commercial coercion. Now Bern thinks Basel financed an unconsented behavioral trial and hid its lead methods analyst in Vermont.",
        "You just told me Zurich did not hand Bern the whole binder. Speak plainly in thirty seconds: what exactly is missing from Martin's filing, and do you hold verifiable proof that can survive a Swiss federal audit?",
        "",
        "Heavy steps climb the oak stairwell behind them. Prof. Gert reaches the landing with a folded sheet of university counsel letterhead in his palm, his expression grim as he slows beside Keller. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "emotional": "grave_institutional_warning -> clipped_alarmed_formality",
                "knowledge_gained": "walter_penn_reviewing_foreign_sponsorship_suspension_clause_and_seminar_audit",
            },
            cause="Gert returns from his forty-five-minute call with university counsel carrying Penn's formal warning",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "admin_hallway",
                "knowledge_gained": "basel_treasurer_imposed_formal_legal_hold_and_penn_scheduled_afternoon_parlor_review",
            },
            cause="Konrad learns both Basel's severance ultimatum and Walter Penn's afternoon charter notice",
        ),
        "",
        "PROF. GERT",
        "Dr. Keller, Mr. Lindner. Walter Penn just put me on written notice. If Bern opens a formal misconduct file naming your 2024 signature, university counsel intends to invoke our foreign-sponsorship clause and review the entire seminar's charter.",
        "Dr. Keller, Penn asked whether Basel intends to stand behind Mr. Lindner's credentials by Wednesday morning. I told him you would give your answer in the parlor at one forty-five, after Mr. Lindner shows his fellow scholars whatever cryptographic file he claims to hold at noon.",
    ])

    b30 = {
        "turn_metadata": {
            "beat_id": 30,
            "scene_title": "The Formal Legal Hold",
            "location_id": "loc_admin_hallway",
            "in_world_timestamp": "2026-10-19T10:15:00Z",
            "in_world_day_label": "Monday, Oct 19, 2026, 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from 2026-10-19T09:20:00Z to 2026-10-19T10:15:00Z; Keller exits the alcove into the administration hallway just as Gert climbs back from speaking with Walter Penn.",
            "why_cut_here": "Cuts right as Basel's formal legal hold locks Exception #1 on trg_basel_glass_ledger and Prof. Gert delivers Walter Penn's double threat against both Konrad's seat and the seminar's charter ahead of the 12:00 PM library audit and 1:45 PM parlor deadline.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Keller demands hard, audit-grade proof from Konrad before her treasurer forces her to sign severance; Gert demands clarity before Walter Penn invokes foreign-sponsorship clauses.",
                    "what_if_they_fail": "Three Basel medical fellowships lose payroll, Keller signs severance Tuesday night, and Walter Penn strips Konrad's seat plus puts Alder Ridge's seminar under review.",
                    "why_now": "Basel's formal legal hold landed at 10:00 AM Zurich time and Penn set a 1:45 PM parlor checkpoint.",
                },
                "value_charge_flip": "basel_backing: strained_ally -> legally_frozen_on_severance_clock",
                "active_opposition_and_clock": "Basel's formal legal hold, Tuesday night severance deadline, and Walter Penn's charter review clock.",
                "someone_behaves_badly": "Keller drops aristocratic warmth entirely and lays the frozen medical fellowships squarely at Konrad's feet for omitting page one.",
            },
            "core_problem": "Konrad's earlier psychological leverage over Keller (trg_basel_glass_ledger) has been cleanly neutralized by institutional reality: a formal legal hold overrides personal pride.",
            "pressure_and_dilemma": "Keller cannot rescue Konrad with private patronage anymore—even if she wanted to, her treasurer will remove her unless verifiable forensic proof exposes Zurich's own fraud inside Bern's 48-hour window.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "FORMALLY SUSPENDED BY EXCEPTION #1: Basel's board treasurer issued a formal written legal hold on 2021-2024 Brunner grant records, stripping Keller's discretionary authority cleanly.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Offscreen in North Hall, Miriam prepares her forensic checklist for the noon inspection of Konrad's 2024 notebook.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora stays focused on pulling Swiss federal science audit procedures downstairs in the library before noon.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed while Nora gathers Bern's audit statutes in the library.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Basel's board treasurer formally imposed a legal hold on all 2021-2024 Brunner grant records",
                        "Three unrelated Basel medical fellowships are frozen and she must sign severance or resign by Tuesday night",
                        "Walter Penn scheduled a 1:45 PM parlor checkpoint on Basel's continuing sponsorship",
                    ],
                    "falsely_believes": [
                        "Konrad's claim about Zurich withholding part of the 2024 binder might just be desperate bargaining",
                    ],
                    "hides": [
                        "Her genuine dread that signing severance tomorrow night hands Martin Lindqvist total control over Basel's reputation",
                    ],
                    "must_not_know": [
                        "The exact wording of Martin Lindqvist's page-17 commercial-pilot modification memo yet",
                    ],
                    "nested_tom": [
                        "Keller believes Prof. Gert thinks Basel is preparing to abandon Alder Ridge quietly",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Walter Penn intends to invoke the foreign-sponsorship clause and review the seminar's charter if Bern opens a formal misconduct file on Konrad",
                        "Basel's treasurer imposed a legal hold freezing three medical fellowships",
                    ],
                    "falsely_believes": [
                        "If Konrad's noon proof clears him, Walter Penn will drop the seminar-charter threat cleanly",
                    ],
                    "hides": [
                        "His quiet alarm at realizing Penn's warning now puts his own ethics chair on the line",
                    ],
                    "must_not_know": [
                        "That Konrad's own signed pages 1 through 6 carry enough compliance exposure to trigger a Bern censure even if page 17 implicates Lindqvist",
                    ],
                    "nested_tom": [
                        "Gert believes Keller thinks Alder Ridge will shield Konrad without Basel's signature",
                    ],
                },
            },
            "cause_and_effect": "Basel's treasurer enforces Exception #1 with a formal written legal hold -> Because of that, trg_basel_glass_ledger is locked out and Konrad faces both Keller's Tuesday severance ultimatum and Walter Penn's 1:45 PM seminar-charter checkpoint.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Secretly promises to defy her board treasurer out of loyalty to Konrad.",
                    "original_chosen_reaction": "Displays the red-headered legal hold outright, names the three frozen medical fellowships, and demands audit-grade proof in thirty seconds flat.",
                    "new_light_reframe": "Respects institutional reality and proves Exception #1 has real teeth.",
                    "voice_fingerprint_check": "Swiss institutional authority ('red header', 'payroll transfers', 'tender my own resignation', 'survive a Swiss federal audit').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Reassures Konrad that Monday's vote protects him no matter what Bern does.",
                    "original_chosen_reaction": "Delivers Walter Penn's written charter threat with clipped candor and locks a 1:45 PM parlor deadline directly onto both Keller and Konrad.",
                    "new_light_reframe": "Raises the stakes from one fellow's seat to the autonomy of the entire seminar.",
                    "voice_fingerprint_check": "Administrative precision ('written notice', 'foreign-sponsorship clause', 'seminar's charter').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed recognition that every easy institutional shield just dropped away—only verifiable truth on page 17 can move Basel now.",
                    "whole_life_pressure": "Encrypted steel USB key cold against his palm inside his coat pocket.",
                    "sensory_perceptions": {
                        "sight": "Red-headered Swiss PDF glowing on Keller's slate tablet; Walter Penn's folded letterhead in Prof. Gert's grip.",
                        "hearing": "Keller's crisp unvarnished ultimatum echoing faintly down the empty oak hall.",
                        "touch_and_kinesthetics": "Cool plaster wall behind his shoulder; chilled stairwell draft.",
                        "smell": "Polished oak and faint winter rain starting on the glass.",
                        "taste": "Clean cold water.",
                    },
                    "triggered_memories": ["Watching Basel's medical-grant fellows present pediatric work during his brief visit to Keller's institute in March."],
                    "emotions": {"surface_emotion": "steady unhurried gravity", "hidden_underlying_emotion": "fierce determination not to let innocent Basel fellows pay for Zurich's game"},
                    "needs": ["Put all twenty-four unredacted pages before Miriam, Tobias, and Nora at noon", "Bring verified page-17 proof to Keller at 1:45 PM"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Exception #1 completely suppresses her earlier open-merits pride wager; fiduciary survival now governs every calculation.",
                    "whole_life_pressure": "Three innocent clinical researchers in Basel have rent and lab staff riding on Wednesday's payroll unlock.",
                    "sensory_perceptions": {
                        "sight": "Konrad standing completely still without offering a single flattering excuse; Gert arriving with Penn's notice.",
                        "hearing": "Gert naming 1:45 PM in the parlor.",
                        "touch_and_kinesthetics": "Cold aluminum rim of her tablet braced against her cashmere hip.",
                        "smell": "Oak polish and faint dry wool.",
                        "taste": "Sharp metallic fatigue.",
                    },
                    "triggered_memories": ["Her board treasurer's voice saying coldly that sentimentality has no seat on a foundation charter."],
                    "emotions": {"surface_emotion": "icy fiduciary severity", "hidden_underlying_emotion": "sharp reluctant curiosity about what Martin actually left out of Bern's packet"},
                    "needs": ["Protect Basel's three frozen medical fellowships", "See whether Konrad's noon file carries real cryptographic ammunition against Zurich"],
                    "intentions": "Wait for the 1:45 PM parlor meeting with her severance draft ready unless Konrad proves Zurich tampered with the binder.",
                    "internal_monologue": "Three medical fellowships frozen because I trusted Konrad's tidy February story. Still, Martin never triggers Bern lightly unless he believes a document is buried. Show me verifiable proof at one forty-five, Konrad, or I sign the severance.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Acute awareness that Walter Penn views Monday's vote as institutional recklessness and is looking for grounds to take the seminar under trustee oversight.",
                    "whole_life_pressure": "Missed two voicemails from his department secretary about winter term course caps.",
                    "sensory_perceptions": {
                        "sight": "Keller's pale severe posture; the red Swiss header still visible on her dark glass.",
                        "hearing": "Rain beginning to tap lightly against the tall corridor casement.",
                        "touch_and_kinesthetics": "Sharp folded crease of Penn's memo between his thumb and index finger.",
                        "smell": "Cold wet slate from the open stair landing.",
                        "taste": "Dry bitter coffee.",
                    },
                    "triggered_memories": ["Standing firm in 2019 to keep the graduate seminar independent from trustee micro-management."],
                    "emotions": {"surface_emotion": "clipped formal gravity", "hidden_underlying_emotion": "deep defensive resolve to protect his seminar's independence"},
                    "needs": ["Keep Walter Penn from seizing the seminar charter", "See hard facts before 1:45 PM"],
                    "intentions": "Wait downstairs until the fellows finish reviewing Konrad's 2024 file at noon, then chair the 1:45 PM parlor review.",
                    "internal_monologue": "Penn already had the foreign-sponsorship clause tabbed when I picked up the phone. If Keller pulls Basel's endorsement at one forty-five, Penn moves on the whole seminar by Wednesday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Bruised trust holds her warmth locked away while The Unfinished Hypothesis Loop drives her to assemble a strict line-by-line audit rubric.",
                    "whole_life_pressure": "Left her Stowe dairy-cooperative contact a brief voicemail promising full news once the week settles.",
                    "sensory_perceptions": {
                        "sight": "Blank lined ledger sheet spread beside her laptop in the seminar library.",
                        "hearing": "Tobias and Nora murmuring quietly over Swiss federal compliance statutes across the table.",
                        "touch_and_kinesthetics": "Smooth fountain pen steady between her fingers.",
                        "smell": "Old bindings and cold rain against the arched library windows.",
                        "taste": "Plain hot water.",
                    },
                    "triggered_memories": ["Learning in fieldwork methods class never to let affection blind an investigator to primary source dates."],
                    "emotions": {"surface_emotion": "cool disciplined focus", "hidden_underlying_emotion": "quiet sorrow over the crack between Friday night and Monday morning"},
                    "needs": ["Read Konrad's 2024 pages without bias", "Keep her work and judgment sovereign"],
                    "intentions": "Wait in the library for noon and examine Konrad's raw 2024 file from page one to twenty-four.",
                    "internal_monologue": "No softening, no rushing to condemn either. At noon we read every page he signed and see what he actually built.",
                    "offscreen_activity": "Miriam sets up an offline air-gapped reader station in the seminar library alongside Tobias and Nora ahead of the noon disclosure.",
                },
            ],
        },
        "screenplay_beat": {"script": s30},
        "player_handoff": {
            "active_dilemma": "Basel's treasurer has formally locked Exception #1 with a written legal hold, giving Keller until Tuesday night to sign severance, while Walter Penn threatens both your seat and the entire seminar's charter at 1:45 PM.",
            "prompt": "At 12:10 PM in the seminar library, how do you lay all twenty-four unredacted pages before Miriam, Tobias, and Nora—and how do you meet Tobias's legal-ethics crisis?",
        },
    }
    beats.append((p30, b30))

    # =========================================================================
    # BEAT 31: Mon Oct 19, 2026 - 12:10 PM | Seminar Library | "The Tainted Instrument"
    # =========================================================================
    p31 = (
        "Advancing one hour and fifty-five minutes to 12:10 PM in the rain-gray seminar library, I set my encrypted "
        "steel USB key beside Miriam's offline reader and type the full passphrase openly so Miriam, Tobias, and Nora "
        "can inspect every unredacted line of Dr. Brunner's twenty-four-page 2024 raw binder—both my own autumn "
        "calibration curves on pages one through six and Martin Lindqvist's secret commercial-pilot opt-out "
        "modification on page seventeen. When Tobias confronts me coldly over my 2024 authorship and prepares to recuse "
        "himself, I use zero acoustic tricks and ask for zero personal mercy; instead I plant a sharp constitutional "
        "standard straight into his trial-lawyer conscience: distinguish an admitted past compromise from an active "
        "ongoing fraud, audit every page of Zurich's tampering before passing judgment over the next seventy-two hours, "
        "and let me eat whatever formal penalty pages one through six genuinely earned—unless I hide a single comma "
        "from you or Miriam, or Vermont Bar ethics counsel formally bars your participation."
    )
    s31 = "\n".join([
        "INT. ALDER RIDGE SEMINAR LIBRARY - DAY",
        "",
        "Cold October rain streaks the arched leaded glass. Beneath a green banker's lamp, Miriam scrolls steadily through scanned cream lab pages on her offline laptop while Nora leans over the SHA-256 verification column beside Tobias's open yellow pad. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_seminar_library",
            magnitude=25,
            changes={
                "lighting": "muted_rain_gray_noon_under_green_bankers_lamp",
                "atmosphere": "clinical_forensic_audit_of_konrads_2024_past",
            },
            cause="All twenty-four unredacted pages of Brunner's 2024 Zurich raw logs open in daylight on Miriam's offline screen",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_2024_zurich_hash",
            magnitude=75,
            changes={
                "ownership_possession": "pc_konrad_unlocked_openly_for_miriam_tobias_and_nora",
                "spatial_location": "seminar_library_central_table",
                "functional_or_digital_state": "cryptographically_timestamped_24_page_2024_brunner_binder_showing_konrad_pages_1_to_6_and_lindqvist_page_17",
            },
            cause="Konrad unlocks his complete unredacted 2024 Zurich binder hash with zero redactions",
        ),
        "",
        "Tobias reads aloud from page four in a flat, cold courtroom cadence, tapping the glass bezel once above Konrad's neat fountain-pen margin note. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=75,
            changes={
                "location": "seminar_library",
                "emotional": "cold_ethical_reassessment -> razor_conflicted_trial_rigor",
                "knowledge_gained": "verified_both_konrad_2024_calibration_curves_on_pages_1_to_6_and_lindqvist_commercial_opt_out_tampering_on_page_17",
            },
            cause="Tobias reads Konrad's actual 2024 handwriting alongside Lindqvist's page-seventeen commercial override",
        ),
        "",
        "TOBIAS",
        "Line fourteen, page four, in your own hand: subject retention rises twenty-two percent when verbal cues precede choice framing by three seconds. No duress, no threats, just pure clean precision.",
        "I had my recusal email half-typed downstairs, Konrad, because seeing your actual ink on page four turns my stomach. You were not coerced into writing that sentence.",
        "Then you drop that exact constitutional distinction across the table instead of begging me to look past it. Fine. That actually lands where I live.",
        "In evidentiary law, you do not throw out proof of an active ongoing fraud just because the witness carries dirt on his own sleeves from last autumn. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_tainted_instrument_rule",
            trigger_id="trg_tainted_instrument_rule",
            targets=["npc_tobias"],
            magnitude=75,
            changes={
                "name": "The Tainted-Instrument Standard",
                "activation_status": "active",
                "condition": "Whenever Tobias considers abandoning Konrad's defense or recusing himself over Konrad's authentic 2024 co-authorship of Brunner's early conditioning logs within seventy-two hours, his constitutional trial-lawyer conviction compels him to distinguish an admitted past compromise from an active ongoing fraud, testing every page of Zurich's subpoenaed file for concealed tampering before issuing judgment while refusing to shield Konrad from any honest consequence Konrad actually earned.",
                "exceptions": [
                    "Suspended immediately if Konrad conceals or alters a single page of his 2024 Zurich records from Tobias or Miriam",
                    "Overridden if Vermont Bar ethics counsel issues a formal conflict advisory barring student representation in foreign federal inquiries",
                ],
                "hard_invariants": [
                    "Tobias retains 100 percent of his sharp legal skepticism, independence, and willingness to let Konrad absorb real institutional penalties",
                    "Cannot be dissolved without Tobias declaring the evidentiary record complete aloud",
                ],
                "intensity_driver": "constitutional_evidence_rigor_outweighing_personal_disgust_without_absolving_konrad",
                "cooldown_or_timer_hours": 72.0,
            },
            cause="Konrad anchors Tobias's trial-lawyer ethics to separating an admitted 2024 compromise from Lindqvist's active page-17 fraud without asking for personal immunity",
        ),
        "I stay on the file for seventy-two hours strictly to audit Zurich's page-seventeen tampering. Hear me clearly, though: if Bern censures you personally for pages one through six, I am not filing a single bogus motion to spare you the penalty you earned. Hide one comma from Miriam or me, and I walk.",
        "",
        "Miriam scrolls quietly down to page seventeen, where a typed commercial addendum bears Martin Lindqvist's crisp blue initials beside a crossed-out participant opt-out line. Her face stays pale and wholly unyielding. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "seminar_library",
                "emotional": "bruised_clinical_distance -> stark_lucid_grief_and_resolve",
                "knowledge_gained": "confirmed_konrad_built_early_2024_curves_then_built_kill_switch_after_finding_lindqvist_page_17_opt_out_suppression",
            },
            cause="Miriam verifies both Konrad's genuine autumn 2024 hubris and his subsequent discovery of Lindqvist's page-17 commercial override",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "locked_onto_the_exact_boundary_between_page_4_and_page_17"},
            cause="Seeing both Konrad's page-4 craftsmanship and page-17 recoil intensifies Miriam's forensic examination of who he truly is",
        ),
        "",
        "MIRIAM",
        "Look at page seventeen, Tobias. Martin stripped the subject opt-out disclosure three weeks after Basel's audit closed, and Konrad's timestamped SHA-256 receipt locked six hours before he resigned in February.",
        "That gives Dr. Keller real steel for one forty-five. It does not erase page four, Konrad. Watching how effortlessly you phrased twenty-two percent retention makes Thursday night feel like a cold draft.",
        "",
        "Nora zooms sharply in on the footer hash of page seventeen, tapping her pen briskly beside the printed Swiss registry date. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "seminar_library",
                "emotional": "sharp_wary_audit_focus -> clipped_forensic_precision",
                "knowledge_gained": "verified_sha256_hash_chain_links_page_17_directly_to_zurich_server_log",
            },
            cause="Nora confirms the cryptographic chain on page seventeen carries verifiable Zurich server metadata",
        ),
        "",
        "NORA",
        "The Zurich lab server key signed that hash on February eleventh, 2025. Martin cannot call it a forgery without accusing his own university IT cluster of tampering.",
        "Print three clean copies of page seventeen and the hash certificate right now. You have ninety minutes before Helene Keller decides whether to feed you to Basel's treasurer.",
    ])

    b31 = {
        "turn_metadata": {
            "beat_id": 31,
            "scene_title": "The Tainted Instrument",
            "location_id": "loc_seminar_library",
            "in_world_timestamp": "2026-10-19T12:10:00Z",
            "in_world_day_label": "Monday, Oct 19, 2026, 12:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h 55m from 2026-10-19T10:15:00Z to 2026-10-19T12:10:00Z; all four fellows convene inside the rain-streaked seminar library to inspect Konrad's unlocked 24-page 2024 Zurich binder.",
            "why_cut_here": "Cuts right after trg_tainted_instrument_rule binds Tobias's legal ethics on stark unsparing terms, Miriam refuses to gloss over page four despite verifying page seventeen, and Nora confirms the February 2025 Zurich server signature gives them ninety minutes to move Keller.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Tobias, Miriam, and Nora to see all 24 unredacted pages and audit Lindqvist's page-17 fraud cleanly; Tobias wants an honest ethical basis to remain on the case without betraying his principles.",
                    "what_if_they_fail": "Tobias recuses himself, leaving Konrad without legal framing before Keller's 1:45 PM parlor ultimatum.",
                    "why_now": "Keller's 1:45 PM parlor deadline is ninety-five minutes away and Bern opens the Zurich vault tomorrow morning.",
                },
                "value_charge_flip": "legal_alliance: on_brink_of_recusal -> stern_conditional_audit_pact",
                "active_opposition_and_clock": "95 minutes until Keller's 1:45 PM parlor deadline; Tobias's own legal conscience refusing to whitewash pages 1-6.",
                "someone_behaves_badly": "Tobias reads Konrad's exact 2024 retention curve aloud in front of Miriam and warns coldly that he will let Bern punish Konrad for pages 1-6 without lifting a finger.",
            },
            "core_problem": "Konrad's 2024 proof simultaneously destroys Martin Lindqvist's clean hands AND documents Konrad's genuine earlier complicity in crafting behavioral leverage.",
            "pressure_and_dilemma": "Using the 24-page hash to stop Lindqvist's ongoing commercial fraud exposes Konrad's own signed pages 1-6 directly to Bern's federal censure and deepens Miriam's chill over how smoothly he operated on Thursday night.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam verifies both page 4 and page 17 with total forensic honesty—unable to dismiss Konrad's recoil yet unwilling to absolve his earlier delight in control.",
                },
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Remains locked out by Exception #1 while Keller waits downstairs with her treasurer's severance draft.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Keeps Nora's forensic attention locked strictly onto verifiable Zurich IT hash signatures rather than gossip.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Suppressed beneath Nora's crisp cryptographic verification work.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "NEWLY PLANTED (72h): Anchors Tobias's constitutional trial ethics to auditing Lindqvist's active page-17 fraud while leaving Konrad fully exposed to honest penalties for pages 1-6.",
                },
            ],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": [
                        "Page 4 carries Konrad's voluntary autumn 2024 retention-curve notes in his own handwriting",
                        "Page 17 carries Martin Lindqvist's blue initials stripping participant opt-out disclosures after Basel's audit closed",
                        "The SHA-256 hash was signed by Zurich's lab server on February 11, 2025",
                    ],
                    "falsely_believes": [
                        "If Basel joins them on page 17, Walter Penn will pause any campus-wide seminar receivership",
                    ],
                    "hides": [
                        "His sharp relief that Konrad did not try to spin page four into fake innocence",
                    ],
                    "must_not_know": [
                        "That Walter Penn already drafted Emergency Charter Section 9 receivership paperwork",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam thinks he stayed on the file solely to protect her fieldwork",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Konrad's handwriting on page 4 proves he genuinely designed subtle three-second cue framing in 2024",
                        "Konrad timestamped page 17 showing Lindqvist's opt-out suppression six hours before resigning in February 2025",
                    ],
                    "falsely_believes": [
                        "Putting physical distance between herself and Konrad will keep her analytical judgment completely clean",
                    ],
                    "hides": [
                        "How sharply reading the three-second cue phrasing on page 4 revived her memory of Thursday evening",
                    ],
                    "must_not_know": [
                        "That Lindqvist's compliance office is already preparing to tie Konrad's Bern file to her Stowe grant header",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks proving page 17 will repair the fracture between them by tonight",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Zurich's university IT server cryptographically signed Konrad's full 24-page hash on February 11, 2025",
                        "Martin Lindqvist cannot challenge the hash without indicting Zurich's own IT cluster",
                    ],
                    "falsely_believes": [
                        "Her own New Haven advisor knows nothing about Alder Ridge's Swiss dispute",
                    ],
                    "hides": [
                        "Her quiet professional respect for how cleanly Konrad built an unforgeable cryptographic exit receipt",
                    ],
                    "must_not_know": [
                        "That Prof. David Halvorsen in New Haven is receiving an informal warning call from Zurich's network this afternoon",
                    ],
                    "nested_tom": [
                        "Nora believes Keller thinks Konrad came into this afternoon empty-handed",
                    ],
                },
            },
            "cause_and_effect": "Konrad unlocks all twenty-four unredacted pages of his 2024 binder -> Because of that, Tobias commits strictly under trg_tainted_instrument_rule without absolving pages 1-6, Miriam's chill deepens over page 4's three-second cue phrasing, and Nora verifies the Zurich IT hash in time for Keller's 1:45 PM parlor deadline.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Forgives Konrad warmly and claps him on the shoulder.",
                    "original_chosen_reaction": "Reads Konrad's incriminating page-4 sentence aloud in courtroom frost and commits strictly to auditing page 17 while refusing to shield Konrad from any honest Bern penalty.",
                    "new_light_reframe": "Turns trg_tainted_instrument_rule into a genuinely demanding, sovereign legal pact rather than blind loyalty.",
                    "voice_fingerprint_check": "Evidentiary law syntax ('evidentiary law', 'dirt on his own sleeves', 'bogus motion', 'hide one comma').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Realizes Konrad is a hero because of page 17 and softens immediately.",
                    "original_chosen_reaction": "Validates page 17's strategic weight while naming directly how page four's three-second phrasing turns Thursday night cold.",
                    "new_light_reframe": "Protects emotional realism—real betrayal of candor cannot be erased by a clever counter-document.",
                    "voice_fingerprint_check": "Observant emotional clarity ('gives Dr. Keller real steel', 'feels like a cold draft').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sober clarity hearing his own 2024 phrasing read aloud in a room with Miriam—recognizing firsthand how hollow that old precision sounds beside real human trust.",
                    "whole_life_pressure": "Ninety-five minutes left before Keller meets Prof. Gert in the faculty parlor.",
                    "sensory_perceptions": {
                        "sight": "Scanned cream page four glowing under green lamp light; Miriam's quiet pale profile; Nora pointing at the February 11 server hash.",
                        "hearing": "Rain drumming steady against leaded panes; Tobias's crisp unsparing baritone.",
                        "touch_and_kinesthetics": "Warm steel edge of the USB drive resting beside the keyboard.",
                        "smell": "Old leather bindings, damp wool, and warm printer toner starting up across the room.",
                        "taste": "Sharp dry stillness.",
                    },
                    "triggered_memories": ["Typing the SHA-256 export command at 2:00 AM in Zurich after reading Martin's blue initials on page seventeen."],
                    "emotions": {"surface_emotion": "steady unblinking accountability", "hidden_underlying_emotion": "quiet sharp grief hearing Miriam compare page four to Thursday night"},
                    "needs": ["Bring printed page-17 hash proof to Keller at 1:45 PM", "Respect Miriam's space without retreating into manipulation"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "The newly bound Tainted-Instrument Standard locks his legal integrity onto separating admitted past guilt from Lindqvist's active fraud.",
                    "whole_life_pressure": "His constitutional law professor emailed asking for his outline confirmation by midnight.",
                    "sensory_perceptions": {
                        "sight": "Konrad's neat dark ink on page four; Martin's crisp blue initials on page seventeen.",
                        "hearing": "Laser printer cycling steadily at the far desk.",
                        "touch_and_kinesthetics": "Smooth yellow legal pad edge under his forearm.",
                        "smell": "Warm ozone from the library printer and wet October rain.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Cross-examining a mock-trial witness whose admitted mistake made his testimony on a larger conspiracy more credible, not less."],
                    "emotions": {"surface_emotion": "austere courtroom discipline", "hidden_underlying_emotion": "begrudging respect that Konrad accepted penalty exposure without flinching"},
                    "needs": ["Prepare an airtight page-17 verification packet for Keller", "Keep his own legal ethics spotless"],
                    "intentions": "Collect the printed hash certificates and draft a two-page counter-audit brief for Bern.",
                    "internal_monologue": "He did not ask me to whitewash page four. Fine. We nail Martin Lindqvist on page seventeen, and whatever Bern charges Konrad for autumn 2024 lands squarely on Konrad's own shoulders.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop keeps her riveted to the exact psychological pivot between Konrad's page-4 delight and his page-17 resignation.",
                    "whole_life_pressure": "Her hands are chilled from sitting beside the rain-swept glass without her cardigan.",
                    "sensory_perceptions": {
                        "sight": "Konrad's familiar fountain-pen slant on page four; Lindqvist's crossed-out consent clause on page seventeen.",
                        "hearing": "Steady rain on leaded glass; Nora's brisk pen tap.",
                        "touch_and_kinesthetics": "Cool smooth trackpad beneath her index finger.",
                        "smell": "Dusty library oak and damp wool.",
                        "taste": "Cold plain tea.",
                    },
                    "triggered_memories": ["Konrad tapping twice on a saucer on Thursday night while watching Nora take the bait."],
                    "emotions": {"surface_emotion": "cool pale lucidity", "hidden_underlying_emotion": "deep conflict between admiring his February break and fearing his 2024 appetite"},
                    "needs": ["Keep reading pages 1 through 6 carefully after the parlor meeting", "Protect her own judgment until she knows the whole truth"],
                    "intentions": "Keep her copy of pages 1 through 6 open to study alone once Konrad goes upstairs to meet Dr. Keller.",
                    "internal_monologue": "Three-second cue framing. He actually knew how to tune it to the second, and he never told me until Martin threw Receipt CH-8841 across the table. Page seventeen proves he walked away, yes, yet walking away is not the same thing as telling the woman in your bed who you used to be.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Clean Denominator Compact holds her focus cleanly on the mathematical integrity of the February 11 Zurich server hash.",
                    "whole_life_pressure": "Has not answered two texts from her classmate in New Haven asking how Vermont is going.",
                    "sensory_perceptions": {
                        "sight": "Crisp 64-character hex string matching Zurich's institutional key certificate.",
                        "hearing": "Printer trays feeding warm sheets cleanly across the room.",
                        "touch_and_kinesthetics": "Plastic barrel of her gel pen brisk against her palm.",
                        "smell": "Fresh toner and wet stone outside.",
                        "taste": "Sharp spearmint.",
                    },
                    "triggered_memories": ["Checking hash validation scripts during her undergraduate data-integrity assistantship."],
                    "emotions": {"surface_emotion": "crisp forensic alertness", "hidden_underlying_emotion": "quiet thrill seeing an airtight technical counter-trap take shape"},
                    "needs": ["Verify Bern's electronic submission port before Tuesday", "Watch for Zurich's counter-move"],
                    "intentions": "Pull Swiss Federal Science Foundation hash-filing guidelines while Konrad takes page seventeen to Keller.",
                    "internal_monologue": "February eleventh, 2025, signed by Zurich's own IT cluster. Martin Lindqvist is going to choke on that timestamp if Helene Keller has the nerve to put it before Bern.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Fiduciary dread pressing hard against her patrician hatred of being outmaneuvered by Martin Lindqvist.",
                    "whole_life_pressure": "Basel's treasurer sent a follow-up ping requesting signed severance confirmation before 18:00 CET Tuesday.",
                    "sensory_perceptions": {
                        "sight": "Printed severance document resting beside an uncapped silver fountain pen on the faculty parlor table.",
                        "hearing": "Rain tapping steadily on the mullioned panes.",
                        "touch_and_kinesthetics": "Cold ivory paper edge under her manicured thumb.",
                        "smell": "Unpoured Earl Grey and polished walnut.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Founding Basel's independent clinical ethics fellowships twelve years ago to escape corporate strings."],
                    "emotions": {"surface_emotion": "icy patrician stillness", "hidden_underlying_emotion": "bleak fury at the prospect of signing away her own autonomy to settle Bern's freeze"},
                    "needs": ["Hear whether Konrad actually brings hard cryptographic proof at 1:45 PM", "Save Basel's medical grants without bowing to Martin"],
                    "intentions": "Wait inside the faculty parlor with Prof. Gert for Konrad's 1:45 PM arrival.",
                    "internal_monologue": "Ninety minutes until one forty-five. If Konrad walks in with apologies instead of proof, I sign this page and fly back to Basel tonight.",
                    "offscreen_activity": "Dr. Helene Keller prints her board treasurer's severance draft at the administration desk and takes her seat inside the faculty parlor ahead of 1:45 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s31},
        "player_handoff": {
            "active_dilemma": "Tobias has locked onto The Tainted-Instrument Standard strictly to audit page seventeen without shielding you from pages 1-6, while Miriam stays chilled over page four's three-second framing.",
            "prompt": "At 1:45 PM inside the faculty parlor, with Dr. Helene Keller sitting beside her treasurer's severance draft and Prof. Gert watching for Walter Penn, how do you lay the page-seventeen hash certificate onto the walnut table?",
        },
    }
    beats.append((p31, b31))

    # =========================================================================
    # BEAT 32: Mon Oct 19, 2026 - 1:45 PM | Faculty Parlor | "The Counter-Audit Threshold"
    # =========================================================================
    p32 = (
        "Advancing one hour and thirty-five minutes to 1:45 PM, I enter the quiet faculty parlor alone with three "
        "printed copies of page seventeen and its February 2025 Zurich IT hash certificate, leaving Miriam and Tobias "
        "to continue auditing pages one through six downstairs. Seeing Basel's printed severance order resting beside "
        "Keller's silver pen while Prof. Gert stands gravely by the tall sash, I tell Keller plainly that our old "
        "glass-ledger wager is dead under her treasurer's legal hold, and I do not ask her to protect my fellowship "
        "from Bern's judgment on pages one through six. Instead I lay page seventeen directly over the severance "
        "signature line and plant a stark fiduciary test: if she signs away Konrad tonight without demanding "
        "side-by-side Bern inspection of Martin Lindqvist's unconsented opt-out override, Basel settles forever as a "
        "guilty co-conspirator to Zurich's fraud, whereas demanding a live forty-eight-hour counter-audit separates "
        "Basel's charter from Lindqvist's tampering—unless Bern criminally indicts Basel's medical fellowships or I "
        "ever resort to covert cues or press threats instead of verifiable cryptographic proof."
    )
    s32 = "\n".join([
        "INT. FACULTY PARLOR - DAY",
        "",
        "Afternoon rain dims the tall walnut shelves. Dr. Helene Keller sits straight-backed beside her open leather valise, her treasurer's two-page severance order laid flat beneath an uncapped silver fountain pen. Prof. Gert stands motionless beside the rain-streaked mullioned sash. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_faculty_parlor",
            magnitude=25,
            changes={
                "lighting": "dim_rainy_monday_afternoon_over_walnut_table",
                "atmosphere": "high_stakes_fiduciary_counter_audit_reckoning",
            },
            cause="Konrad places the printed page-seventeen hash certificate directly atop Keller's unsigned severance draft",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_basel_severance_draft",
            magnitude=50,
            changes={
                "ownership_possession": "npc_helene_keller_halted_unsigned_under_page_17_sheet",
                "spatial_location": "faculty_parlor_walnut_table",
                "functional_or_digital_state": "unsigned_treasurer_severance_suspended_pending_bern_page_17_counter_audit",
            },
            cause="Konrad lays Lindqvist's page-seventeen commercial override directly over the severance signature block",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_basel_glass_ledger",
            trigger_id="trg_basel_glass_ledger",
            targets=["npc_helene_keller"],
            magnitude=50,
            changes={"activation_status": "expired", "intensity_level": "retired_cleanly_after_exception_1_legal_hold"},
            cause="Konrad explicitly acknowledges the Monday glass-ledger wager died under Basel's formal legal hold",
        ),
        "",
        "Keller lifts the printed page-seventeen sheet by both crisp edges. Her eyes track Martin Lindqvist's blue initials across the crossed-out participant opt-out clause, then drop cleanly to the February 11, 2025 Zurich IT cluster hash beneath. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=75,
            changes={
                "location": "faculty_parlor",
                "emotional": "cornered_fiduciary_anger -> razor_sovereign_command",
                "knowledge_gained": "lindqvist_secretly_stripped_opt_out_clause_on_page_17_after_basels_2024_audit_closed",
            },
            cause="Keller sees verifiable cryptographic proof that Martin Lindqvist altered Brunner's raw file behind Basel's back",
        ),
        "",
        "DR. HELENE KELLER",
        "Three weeks after my board closed Basel's January 2024 exit audit, Martin took a blue pen to Dr. Brunner's opt-out disclosure and left our joint crest sitting on page one as cover.",
        "And my treasurer wanted me to sign a quiet severance tonight, bow my head to Bern, and let Basel carry the stain of Zurich's commercial tampering for the next twenty years.",
        "",
        "Keller screws the silver cap back onto her fountain pen with one crisp, deliberate twist, sliding the unsigned severance order cleanly aside. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_treasurer_audit_mirror",
            trigger_id="trg_treasurer_audit_mirror",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={
                "name": "The Counter-Audit Threshold",
                "activation_status": "active",
                "condition": "Whenever Dr. Helene Keller considers signing her Basel treasurer's severance demand to disavow Konrad and settle quietly with Bern within forty-eight hours, her fierce institutional pride in Basel's scientific independence compels her to demand side-by-side inspection of Zurich's page-seventeen modification memo before yielding a single franc of Basel's charter autonomy, testing whether Martin Lindqvist poisoned the exact raw file Bern is auditing.",
                "exceptions": [
                    "Suspended immediately if Bern formally indicts Basel's medical fellowships for criminal non-compliance",
                    "Nullified if Konrad attempts to pressure Keller through covert acoustic cues or press threats rather than verifiable cryptographic hashes",
                ],
                "hard_invariants": [
                    "Keller retains 100 percent of her ruthless fiduciary realism and will sacrifice Konrad's fellowship without hesitation if page seventeen fails independent forensic verification or if Bern censures pages 1-6",
                    "Cannot be dissolved before Wednesday's Bern hearing closes",
                ],
                "intensity_driver": "aristocratic_sovereignty_refusing_to_settle_as_zurichs_scapegoat",
                "cooldown_or_timer_hours": 48.0,
            },
            cause="Konrad binds Keller's institutional pride to demanding side-by-side Bern verification of page seventeen rather than signing quiet severance",
        ),
        "",
        "DR. HELENE KELLER",
        "You did not beg for your seat, Konrad, which is the only reason I am not throwing you out of this parlor right now. Hear my exact terms without illusions.",
        "I am cabling Basel's counsel in ten minutes to demand a formal Wednesday morning counter-audit slot before Bern commissioner Dr. Lukas Meier, comparing Zurich's vaulted binder against your February hash line by line.",
        "If page seventeen holds under Bern's verification, our medical fellowships unlock and Martin Lindqvist bleeds in daylight. Yet if Dr. Meier still censures you personally for signing pages one through six, Basel's charter forbids me from saving your seat here. Do not expect sentiment.",
        "",
        "Prof. Gert steps forward from the window, studying the February 2025 hash certificate with sober, unvarnished respect before addressing Konrad directly. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "faculty_parlor",
                "emotional": "clipped_alarmed_formality -> braced_stern_resolve",
                "knowledge_gained": "keller_demanding_wednesday_morning_bern_counter_audit_on_page_17_before_dr_lukas_meier",
            },
            cause="Gert sees Keller commit Basel's standing to a live Bern counter-audit while warning Konrad plainly about Penn",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "faculty_parlor"},
            cause="Konrad secures Basel's formal counter-audit demand at real personal exposure",
        ),
        "",
        "PROF. GERT",
        "I will inform Walter Penn that Basel's sponsorship remains provisionally active until Dr. Lukas Meier rules Wednesday morning.",
        "Make no mistake, Mr. Lindner: Penn is already checking every campus statute in case Bern enters a personal finding against your 2024 signature. You have forty-three hours until Bern closes that docket, and you had better spend the next ten minutes downstairs facing Miriam before she locks her door for the night.",
    ])

    b32 = {
        "turn_metadata": {
            "beat_id": 32,
            "scene_title": "The Counter-Audit Threshold",
            "location_id": "loc_faculty_parlor",
            "in_world_timestamp": "2026-10-19T13:45:00Z",
            "in_world_day_label": "Monday, Oct 19, 2026, 1:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from 2026-10-19T12:10:00Z to 2026-10-19T13:45:00Z; Konrad meets Keller and Prof. Gert inside the faculty parlor with printed page-17 hash proof.",
            "why_cut_here": "Cuts right as Keller caps her pen over the unsigned severance draft, commits Basel to a live Wednesday morning counter-audit before Bern commissioner Dr. Lukas Meier (planting trg_treasurer_audit_mirror), and Gert warns Konrad to face Miriam before she closes her door.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Dr. Keller to demand a live Bern side-by-side counter-audit on page 17 instead of signing severance; Keller wants ironclad proof that Basel was framed rather than complicit.",
                    "what_if_they_fail": "Keller signs severance tonight, Basel folds, and Penn terminates Konrad's seat before Tuesday morning.",
                    "why_now": "Keller's silver pen is uncapped over the treasurer's severance draft and Penn awaits Gert's 2:00 PM report.",
                },
                "value_charge_flip": "basel_stance: poised_to_sever -> demanding_live_bern_counter_audit",
                "active_opposition_and_clock": "43 hours until Bern's Wednesday morning cutoff before Dr. Lukas Meier; Walter Penn studying campus emergency clauses.",
                "someone_behaves_badly": "Keller states flatly without warmth that if Bern censures Konrad for pages 1-6, Basel's charter bars her from saving him and he should expect zero sentiment.",
            },
            "core_problem": "Retiring the neutralized Glass Ledger requires replacing personal patronage with a harder institutional trigger grounded in Basel's sovereign refusal to be Lindqvist's scapegoat.",
            "pressure_and_dilemma": "Keller's counter-audit buys forty-three hours and threatens Lindqvist directly, yet puts Konrad's own signed pages 1-6 straight in front of Bern commissioner Dr. Lukas Meier with zero immunity.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_basel_glass_ledger",
                    "status": "expired_explicitly",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Explicitly retired now that Basel's formal legal hold permanently closed the Monday discretionary window.",
                },
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "NEWLY PLANTED (48h): Replaces the retired Glass Ledger; binds Keller's institutional sovereignty to demanding live Bern inspection of page 17 rather than signing quiet severance.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias remains downstairs drafting the legal chain-of-custody exhibit for Bern's verification port.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam finishes reading pages 1 through 6 downstairs, preparing to confront Konrad outside on what his 2024 ink means for them.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora tracks Bern's electronic vault protocols downstairs while unaware of Zurich's move toward her New Haven advisor.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed during Nora's compliance research.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Martin Lindqvist secretly struck the participant opt-out clause on page 17 three weeks after Basel's January 2024 exit audit closed",
                        "Zurich's own IT cluster cryptographically signed Konrad's 24-page copy on February 11, 2025",
                        "She is cabling Basel's counsel to demand a Wednesday morning Bern counter-audit slot before Dr. Lukas Meier",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist will fold quietly once Basel notifies Bern of page seventeen",
                    ],
                    "hides": [
                        "Her sharp patrician exhilaration at turning her treasurer's panic into an offensive counter-audit",
                    ],
                    "must_not_know": [
                        "That Zurich plans to upload a curated extract tomorrow morning with an eleven-minute hash discrepancy",
                    ],
                    "nested_tom": [
                        "Keller believes her treasurer thinks she is gambling her directorship recklessly",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Basel's sponsorship remains provisionally active until Dr. Lukas Meier rules Wednesday morning",
                        "Walter Penn is already reviewing emergency campus charter clauses in case Bern censures Konrad",
                    ],
                    "falsely_believes": [
                        "Penn will wait patiently until Wednesday afternoon before taking administrative action",
                    ],
                    "hides": [
                        "His quiet concern watching Miriam's strained silence all morning",
                    ],
                    "must_not_know": [
                        "That Penn has already alerted two off-site trustees about a possible 72-hour seminar receivership",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad thinks winning Keller's counter-audit solves his problem with Miriam",
                    ],
                },
            },
            "cause_and_effect": "Konrad lays page seventeen's Zurich IT hash over Keller's unsigned severance line without asking for personal mercy -> Because of that, trg_basel_glass_ledger retires cleanly, trg_treasurer_audit_mirror binds Keller to demand a live Wednesday counter-audit before Dr. Lukas Meier, and Gert buys forty-three hours from Penn while warning Konrad to face Miriam outside.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Vows to defend Konrad personally before Bern out of newfound warmth.",
                    "original_chosen_reaction": "Caps her pen cleanly to fight Martin for Basel's own sovereign honor, while warning Konrad bluntly she will let his fellowship burn without sentiment if Bern censures pages 1-6.",
                    "new_light_reframe": "Preserves her razor fiduciary realism while launching the Wednesday Bern showdown.",
                    "voice_fingerprint_check": "Aristocratic precision ('joint crest sitting on page one as cover', 'bow my head to Bern', 'do not expect sentiment').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Congratulates Konrad warmly on saving the day.",
                    "original_chosen_reaction": "Notes Penn's looming statutes soberly and tells Konrad plainly to spend the next ten minutes facing Miriam before she shuts her door.",
                    "new_light_reframe": "Keeps emotional cost front and center alongside institutional danger.",
                    "voice_fingerprint_check": "Grounded veteran realism ('provisionally active', 'checking every campus statute', 'before she locks her door').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-headed acceptance that he just traded his own personal safety for a clean Bern counter-audit—and now has to face Miriam's verdict on pages 1-6.",
                    "whole_life_pressure": "Cold rain soaking the granite steps outside where Miriam just stepped out for air.",
                    "sensory_perceptions": {
                        "sight": "Silver pen capping cleanly beside the pushed-aside severance draft; Gert's steady grave gaze by the rain-streaked glass.",
                        "hearing": "Twist of silver threads locking shut; rain pattering hard against the parlor mullions.",
                        "touch_and_kinesthetics": "Dry paper edge of his remaining hash copy tucked back inside his coat.",
                        "smell": "Polished walnut and damp autumn chill.",
                        "taste": "Dry neutral focus.",
                    },
                    "triggered_memories": ["Standing in Zurich realizing that cutting loose a rigged system meant burning his own career ladder first."],
                    "emotions": {"surface_emotion": "composed quiet resolve", "hidden_underlying_emotion": "braced tenderness and dread walking downstairs to meet Miriam"},
                    "needs": ["Hear Miriam's unvarnished verdict outside without defending himself", "Prepare for Tuesday's vault opening"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "The newly bound Counter-Audit Threshold aligns her fierce Basel pride completely against settling as Martin's scapegoat.",
                    "whole_life_pressure": "Needs to call Basel's senior legal partner before Zurich's offices close at 19:00 CET.",
                    "sensory_perceptions": {
                        "sight": "Martin's crisp blue initials across the crossed-out consent clause; the February 11 IT cluster signature.",
                        "hearing": "Prof. Gert promising to notify Walter Penn.",
                        "touch_and_kinesthetics": "Cool silver fountain-pen cap clicking home between her fingers.",
                        "smell": "Cold rain air and cedar shelving.",
                        "taste": "Sharp focused clarity.",
                    },
                    "triggered_memories": ["Standing before the Swiss Parliament's science subcommittee in 2018 defending Basel's independent charter."],
                    "emotions": {"surface_emotion": "iron patrician command", "hidden_underlying_emotion": "fierce cold pleasure preparing to corner Martin before Dr. Lukas Meier"},
                    "needs": ["Cable Basel counsel immediately", "Secure Wednesday's Bern side-by-side verification docket"],
                    "intentions": "Step to her secure line and instruct Basel's counsel to file a formal counter-audit notice with Dr. Lukas Meier before close of Swiss business.",
                    "internal_monologue": "He used Basel's crest to cover a commercial override written three weeks after we left the lab. My treasurer can wait until Wednesday morning. Let Dr. Lukas Meier put Martin's vaulted copy beside this hash in open daylight.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast commitment to fair process paired with genuine concern for Miriam's emotional clarity.",
                    "whole_life_pressure": "Needs to pick up his wife Ruth's prescription in Montpelier before five.",
                    "sensory_perceptions": {
                        "sight": "Keller sliding the severance order neatly into her valise; Konrad's quiet braced posture.",
                        "hearing": "Rain rushing steadily down the copper gutter outside.",
                        "touch_and_kinesthetics": "Cool brass latch of his folder resting under his palm.",
                        "smell": "Walnut polish and cold rain.",
                        "taste": "Dry plain tea.",
                    },
                    "triggered_memories": ["Watching his own young colleague pay a fair penalty in 2019 without trying to hide behind a patron."],
                    "emotions": {"surface_emotion": "sober measured gravity", "hidden_underlying_emotion": "grudging respect for Konrad stepping into Bern's crosshairs openly"},
                    "needs": ["Relay Basel's status to Walter Penn cleanly", "Monitor campus calm until Wednesday"],
                    "intentions": "Call Walter Penn from his study while Konrad walks downstairs to meet Miriam.",
                    "internal_monologue": "He just put his own signed pages straight onto Dr. Meier's desk to stop Lindqvist. Penn will still come with knives on Wednesday if Bern censures him, yet at least the man finally stopped hiding his past.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop has finished mapping every line of pages 1 through 6—leaving pure bruised clarity standing out on the sheltered portico.",
                    "whole_life_pressure": "Her damp wool coat collar clings cold against her neck in the October wind.",
                    "sensory_perceptions": {
                        "sight": "Gray rain sweeping across the yellow birch slope below the administration portico.",
                        "hearing": "Heavy raindrops hammering the slate roof overhang.",
                        "touch_and_kinesthetics": "Folded printout of page four crisp inside her coat pocket.",
                        "smell": "Wet granite, cold pine, and autumn leaf mold.",
                        "taste": "Cool rain mist on her lips.",
                    },
                    "triggered_memories": ["Sitting under her attic lamp Saturday night believing every mask between them was already on the floor."],
                    "emotions": {"surface_emotion": "quiet raw steadiness", "hidden_underlying_emotion": "deep protective grief setting an honest boundary until she can trust her own eyes again"},
                    "needs": ["Tell Konrad cleanly where they stand before Tuesday's vault opens", "Keep her mind and room completely her own tonight"],
                    "intentions": "Wait under the dry granite portico overhang to speak with Konrad once he leaves the parlor.",
                    "internal_monologue": "I read every single margin note on pages one through six. I do not hate him, which somehow makes this harder. Tonight I need my own room, my own quiet, and zero blur between what he built and what we chose.",
                    "offscreen_activity": "Miriam finishes reading pages 1 through 6, folds a printed copy of page four into her pocket, and steps out onto the covered administration portico to wait for Konrad.",
                },
            ],
        },
        "screenplay_beat": {"script": s32},
        "player_handoff": {
            "active_dilemma": "Dr. Helene Keller has committed Basel to a live Wednesday morning Bern counter-audit on page seventeen while warning she cannot shield you from pages 1-6, and Miriam is waiting outside on the rain-swept portico after finishing your 2024 handwriting.",
            "prompt": "Walking out under the granite portico thirty-five minutes later at 2:20 PM, how do you meet Miriam without trying to steer her verdict?",
        },
    }
    beats.append((p32, b32))

    return beats


def build_beats_33_to_36() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 33-36."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 33: Mon Oct 19, 2026 - 2:20 PM | Admin Portico | "Cold Daylight Between Us"
    # =========================================================================
    p33 = (
        "Walking downstairs thirty-five minutes later at 2:20 PM into the chilly rain-swept portico overhang where "
        "Miriam stands watching the gray birch valley, I stop two full paces short of her without stepping into her "
        "reach or trying to soften her mood with a warm tone. I tell her plainly that Dr. Keller just cabled Basel "
        "counsel to demand a Wednesday morning counter-audit on page seventeen, and that Keller warned me flatly "
        "Basel cannot shield my fellowship if Bern censures me for pages one through six; then I tell Miriam I am "
        "not going to argue against anything she read in my 2024 handwriting, and ask her straight how she wants to "
        "work across the next forty hours."
    )
    s33 = "\n".join([
        "EXT. ADMINISTRATION WING PORTICO - DAY",
        "",
        "Cold October rain sheets down off the slate eaves beyond the granite columns. Miriam stands dry near the stone balustrade with both hands buried deep inside her wool coat pockets, the corner of a folded printout sticking slightly past her cuff. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_portico",
            magnitude=25,
            changes={
                "lighting": "slate_gray_october_rain_under_granite_overhang",
                "atmosphere": "honest_chilled_distance_between_konrad_and_miriam",
            },
            cause="Konrad meets Miriam outside in raw October rain after Keller commits to Wednesday's counter-audit",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={"location": "admin_portico"},
            cause="Konrad keeps two full paces of respectful distance without attempting to steer Miriam's verdict",
        ),
        "",
        "Miriam turns her head slowly toward Konrad. She does not flinch or soften; her voice stays low, clear, and entirely stripped of theatrical anger. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "admin_portico",
                "emotional": "stark_lucid_grief_and_resolve -> quiet_unyielding_boundary",
                "trust_in_konrad": "suspended_until_actions_outweigh_2024_omission",
            },
            cause="Miriam sets a clean, unsparing personal boundary after finishing Konrad's autumn 2024 handwriting",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "refusing_to_blur_affection_with_unfinished_empirical_audit"},
            cause="Miriam refuses both blind forgiveness and blind flight, insisting on clear daylight observation through Wednesday",
        ),
        "",
        "MIRIAM",
        "Thank you for stopping two paces back instead of trying to close the gap with a quiet voice. I mean that.",
        "I read all six pages of your autumn 2024 notes three times while you were upstairs with Dr. Keller. Do you know what actually stung the worst? Not the signature on page one.",
        "It was the rhythm of your margin notes on page four. You were not bored, Konrad, and you were not reluctantly following Dr. Brunner's syllabus. You genuinely loved watching human attention tilt two degrees on your cue.",
        "And when I put that handwriting next to Thursday night's Montpelier roast and the way you timed every pause across my desk, I suddenly cannot tell which parts of the last four days were genuine and which parts were old muscle memory.",
        "",
        "Miriam pulls the folded printout of page four cleanly from her pocket, creases it once with steady fingers, and slips it flat inside her leather satchel. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=25,
            changes={
                "spatial_location": "miriam_leather_satchel_beside_page_four_printout",
                "physical_condition": "clasped_shut_alongside_2024_audit_sheet",
            },
            cause="Miriam files page four beside her clasped field journal as primary evidence",
        ),
        "",
        "MIRIAM",
        "Here is how we work for the next forty hours. We stay allies against Martin Lindqvist because page seventeen threatens real communities and Basel's innocent fellows.",
        "When Bern opens the Zurich vault at nine o'clock Swiss time tomorrow morning, I will sit across the library table beside Tobias and Nora and cross-check every single datum without holding back.",
        "Tonight and tomorrow night, though, I am locking my own attic door and working alone. Do not knock on my landing hoping a warm lamp will smooth over six months you chose not to tell me about.",
        "If Dr. Keller actually puts page seventeen on Bern's desk Wednesday morning and you stand in front of Dr. Lukas Meier without trying to wriggle out of pages one through six, then maybe we talk again after the smoke clears. Until then, keep your hands to your own binder, Konrad.",
    ])

    b33 = {
        "turn_metadata": {
            "beat_id": 33,
            "scene_title": "Cold Daylight Between Us",
            "location_id": "loc_admin_portico",
            "in_world_timestamp": "2026-10-19T14:20:00Z",
            "in_world_day_label": "Monday, Oct 19, 2026, 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from 2026-10-19T13:45:00Z to 2026-10-19T14:20:00Z; Konrad descends from the parlor to meet Miriam under the rain-swept administration portico.",
            "why_cut_here": "Cuts on Miriam's devastatingly clear boundary—closing her attic door for the next forty hours while staying strictly as an empirical ally until Wednesday's Bern reckoning—setting up our first major strategic time-skip across Monday night and Tuesday.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants clean emotional distance to separate Konrad's real transformation from his 2024 pleasure in control; Konrad wants her honest terms without steering her.",
                    "what_if_they_fail": "Any attempt by Konrad to charm or pressure her confirms her worst fear that Thursday through Sunday was just polished Zurich craft.",
                    "why_now": "She just finished reading pages 1 through 6 and Bern opens Zurich's vault tomorrow morning.",
                },
                "value_charge_flip": "romantic_partnership: chosen_closeness -> suspended_behind_locked_door",
                "active_opposition_and_clock": "Bern vault opening tomorrow morning at 09:00 CET; forty hours left until Wednesday's cutoff.",
                "someone_behaves_badly": "Miriam withholds every trace of softness and tells Konrad bluntly to keep his hands to his own binder until the smoke clears.",
            },
            "core_problem": "Genuine human connection cannot survive side by side with an unexamined appetite for control—and Miriam refuses to pretend a brilliant February resignation erases the pleasure visible in Konrad's autumn 2024 margins.",
            "pressure_and_dilemma": "Konrad must accept cold solitude across the hardest thirty hours of the audit without once reaching for his old persuasive toolkit.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Keeps Miriam locked onto empirical observation of Konrad's behavior under pressure rather than fleeing or rationalizing away the paradox.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias works downstairs preparing Bern evidentiary chain-of-custody packets.",
                },
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller is upstairs cabling Basel's counsel to lodge the formal Wednesday counter-audit demand with Dr. Lukas Meier.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora stays focused on Bern's electronic vault metadata protocols inside the library.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed while Nora prepares for Tuesday's vault filing.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Dr. Keller cabled Basel counsel to demand a Wednesday morning Bern counter-audit on page 17",
                        "Basel cannot shield Konrad if Bern censures him for pages 1 through 6",
                        "Konrad's margin notes on page 4 show genuine intellectual enjoyment of bending human attention in autumn 2024",
                    ],
                    "falsely_believes": [
                        "Keeping her door locked for forty hours will insulate her heart from whatever Bern does to Konrad Wednesday morning",
                    ],
                    "hides": [
                        "How fiercely she still hopes Konrad proves page four belongs strictly to the past",
                    ],
                    "must_not_know": [
                        "That Zurich is preparing a curated Tuesday vault submission with an altered eleven-minute timestamp",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she is punishing him rather than protecting her own sanity",
                    ],
                },
            },
            "cause_and_effect": "Konrad accepts Keller's unshielded counter-audit terms and meets Miriam honestly without deflection -> Because of that, Miriam sets a clean, costly personal boundary locking her attic door through Tuesday while staying committed strictly as an empirical ally.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Weeps dramatically and accuses Konrad of never loving her.",
                    "original_chosen_reaction": "Thanks him genuinely for stopping two paces back, identifies the exact pleasure in his page-4 margin notes as the true wound, and sets a crisp forty-hour working boundary.",
                    "new_light_reframe": "Makes the emotional cost deeply adult, intellectually razor-sharp, and completely earned.",
                    "voice_fingerprint_check": "Ethnographer candor ('tilt two degrees on your cue', 'old muscle memory', 'keep your hands to your own binder').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Acute recognition that Miriam just named the exact split inside him—the hollow rush of tilting someone's attention versus the weight of honest chosen partnership.",
                    "whole_life_pressure": "Cold rain mist blowing sideways across his wool coat cuffs.",
                    "sensory_perceptions": {
                        "sight": "Miriam sliding the creased page-four sheet neatly beside her leather journal; gray rain veiling the yellow birches.",
                        "hearing": "Rain drumming steady on slate eaves; the crisp click of Miriam's satchel brass clasp.",
                        "touch_and_kinesthetics": "Cold granite underfoot; hands still at his sides.",
                        "smell": "Wet stone, pine needles, and damp wool.",
                        "taste": "Cold clean October rain.",
                    },
                    "triggered_memories": ["Standing on the foggy slate balcony Friday night when Miriam first asked him to drop every cue."],
                    "emotions": {"surface_emotion": "quiet steady acceptance", "hidden_underlying_emotion": "deep sober ache honoring her boundary completely"},
                    "needs": ["Respect her locked door through Tuesday without flinching", "Prepare for Tuesday morning's Bern vault release"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop refuses to let nostalgia erase page four's data while keeping her alert to how Konrad handles real personal cost.",
                    "whole_life_pressure": "Her damp leather boots are letting cold water seep near the heel.",
                    "sensory_perceptions": {
                        "sight": "Konrad holding his ground two full paces back without reaching for her arm; rain streaks shining on granite.",
                        "hearing": "Steady pour down the downspout; distant car passing down on Route 100.",
                        "touch_and_kinesthetics": "Crisp fold of page four vanishing into her leather satchel; cold air biting her cheekbones.",
                        "smell": "Wet maple leaves and clean slate.",
                        "taste": "Sharp cool rain air.",
                    },
                    "triggered_memories": ["Konrad's warm palm resting calmly against her waist Sunday night while snow brushed the attic skylight."],
                    "emotions": {"surface_emotion": "cool steady sovereignty", "hidden_underlying_emotion": "stinging sorrow at locking out the only person who ever truly matched her mind"},
                    "needs": ["Quiet solitude tonight to think cleanly", "Audit Bern's Tuesday vault filing with zero illusions"],
                    "intentions": "Walk straight back to North Hall, work through Tuesday's vault release strictly on evidence, and watch whether Konrad stands straight when the penalty lands.",
                    "internal_monologue": "He did not step closer, did not try to soften my tone, did not argue with page four. That matters more than he knows—and it still is not enough to open my door tonight. Show me who you are when Bern opens that vault tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Focused cleanly on Swiss federal filing protocols, entirely blindsided by what Martin Lindqvist's network is preparing in New Haven.",
                    "whole_life_pressure": "Needs to call her mother back about Thanksgiving train tickets.",
                    "sensory_perceptions": {
                        "sight": "Swiss Federal Science Foundation XML verification docs on her bright screen in the library.",
                        "hearing": "Tobias tapping steadily on his laptop across the oak table.",
                        "touch_and_kinesthetics": "Warm wool sweater sleeves pushed to her forearms.",
                        "smell": "Old library paper and faint rain through the transom.",
                        "taste": "Cooling black coffee.",
                    },
                    "triggered_memories": ["Her New Haven advisor Prof. David Halvorsen praising her discipline when awarding her spring stipend."],
                    "emotions": {"surface_emotion": "crisp analytical efficiency", "hidden_underlying_emotion": "quiet relief that she still has her New Haven doctoral funding intact despite losing Econometrica"},
                    "needs": ["Download Bern's public vault docket manifest once Zurich uploads tomorrow morning", "Keep her own career standing upright"],
                    "intentions": "Monitor Bern's Tuesday 09:00 CET docket release closely for any metadata discrepancies.",
                    "internal_monologue": "Econometrica is gone, fine, yet my New Haven stipend is clean and tomorrow morning Bern opens Zurich's vault. Let us see what Martin actually uploads.",
                    "offscreen_activity": "Nora sets up an automated monitor on Bern's public docket portal ahead of Tuesday morning's 09:00 CET Zurich vault release.",
                },
            ],
        },
        "screenplay_beat": {"script": s33},
        "player_handoff": {
            "active_dilemma": "Miriam has locked her attic door and set a stark forty-hour working boundary until Bern's Wednesday morning verdict—right as Monday night and Tuesday's Zurich vault release loom ahead.",
            "prompt": "Do you advance twenty-nine hours and ten minutes across Monday night and Tuesday into Tuesday evening (Oct 20, 7:30 PM) after Bern opens Zurich's curated vault extract, checking in on Nora in the graduate lounge?",
        },
    }
    beats.append((p33, b33))

    # =========================================================================
    # BEAT 34: Tue Oct 20, 2026 - 7:30 PM | Grad Lounge | "The Denominator Under Fire"
    # STRATEGIC TIME-SKIP #1: +29h 10m (Mon Oct 19 2:20 PM -> Tue Oct 20 7:30 PM)
    # =========================================================================
    p34 = (
        "Honoring Miriam's locked door completely without knocking once across Monday night, I advance twenty-nine hours "
        "and ten minutes into rainy Tuesday evening at 7:30 PM after Bern opened Zurich's vault at 09:00 CET—where "
        "Zurich uploaded a curated twenty-three-page extract omitting page seventeen while highlighting my signature "
        "on page one, Walter Penn placed Prof. Gert on formal notice for tomorrow morning, and Miriam worked in taut "
        "clinical distance across separate library tables all day. Finding Nora alone in the dim graduate lounge staring "
        "at an urgent email on her laptop, I sit down with zero parlor cues and flat uncadenced honesty: if Martin "
        "Lindqvist just reached past Vermont into her New Haven department, I will strip her name from tomorrow's "
        "Bern brief myself tonight so she does not burn her doctoral stipend for my 2024 signature."
    )
    s34 = "\n".join([
        "INT. GRADUATE FELLOWS LOUNGE - NIGHT",
        "",
        "Cold Tuesday evening sleet ticks steadily against the dark mullioned windows. Only one low brass reading lamp burns beside the empty fireplace. Nora sits hunched stiffly over her glowing laptop screen, an open email from Yale Economics Chair Prof. David Halvorsen reflecting stark white across her spectacles. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_grad_lounge",
            magnitude=50,
            changes={
                "lighting": "dim_single_brass_lamp_against_sleeting_tuesday_night",
                "atmosphere": "brutal_advisor_ultimatum_and_trigger_collision_over_noras_career",
            },
            cause="Twenty-nine hours later on Tuesday night, Nora faces her New Haven advisor's formal funding threat alone in the lounge",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "grad_lounge",
                "emotional": "quiet_steady_acceptance -> taut_weathered_tuesday_vigilance",
                "knowledge_gained": "zurich_uploaded_curated_23_page_extract_omitting_page_17_to_bern_at_0900_cet",
            },
            cause="After twenty-nine hours of strained silence and Zurich's curated Tuesday upload, Konrad finds Nora confronting fallout from New Haven",
        ),
        "",
        "Nora spins the laptop sharply halfway around the coffee table without standing up. Her voice cuts raw, barbed, and entirely stripped of calm politeness. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "grad_lounge",
                "emotional": "clipped_forensic_precision -> raw_furious_cornered_pride",
                "knowledge_gained": "prof_david_halvorsen_formally_threatened_to_revoke_her_spring_doctoral_stipend_over_bern_audit_ties",
            },
            cause="Nora's New Haven advisor threatens formal revocation of her doctoral funding after a courtesy call from Zurich's network",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_clean_denominator_oath",
            trigger_id="trg_clean_denominator_oath",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "overridden_by_exception_2_advisor_doctoral_funding_revocation_threat",
            },
            cause="Prof. David Halvorsen's formal threat to revoke Nora's doctoral stipend triggers Scope Exception #2 on The Clean Denominator Compact",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=50,
            changes={
                "activation_status": "active",
                "intensity_level": "flaring_raw_in_vacuum_after_clean_denominator_exception_2_fires",
            },
            cause="With her compact overridden by Exception #2, Nora's stung rival pride surges sharply back against Konrad and Miriam",
        ),
        "",
        "NORA",
        "Read paragraph two from Prof. David Halvorsen in New Haven before you offer me noble rescue speeches, Konrad.",
        "Somebody on Martin Lindqvist's Zurich compliance board placed a polite afternoon call to my department chair warning that my name sits on Sunday exhibits beside a methods analyst facing Swiss federal censure. Halvorsen just gave me until nine tomorrow morning to disassociate formally or lose my spring doctoral stipend.",
        "Do you have any idea how infuriating it is sitting in this cold room? First Econometrica burns, now my rent and tuition are on the block, and half of this wreckage exists because you liked watching lab subjects tilt on a three-second cue in 2024 while Miriam still gets to keep her clean dairy co-op halo.",
        "",
        "Nora shoves back from the oak coffee table, pacing two sharp steps to the dark fireplace mantel before turning back with stinging, clear-eyed restraint. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "emotional": "raw_furious_cornered_pride -> cold_sovereign_econometric_spite",
                "social_relational": "refuses_konrads_offer_to_remove_her_name_and_hands_over_11_minute_zurich_hash_gap",
            },
            cause="Hearing Konrad offer flatly to remove her name without guilt or cadence snaps Nora's sovereign econometric defiance into focus",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_zurich_hash_discrepancy",
            magnitude=75,
            changes={
                "ownership_possession": "npc_nora_handed_printed_audit_log_to_konrad",
                "spatial_location": "grad_lounge_coffee_table",
                "functional_or_digital_state": "proves_zurich_altered_bern_vault_manifest_timestamp_by_11_minutes_while_dropping_page_17",
            },
            cause="Nora uncovers an eleven-minute server timestamp gap proving Zurich manually stripped page seventeen before Bern's 09:00 CET upload",
        ),
        "",
        "NORA",
        "Wait. You actually meant that, did you not? No saucer tap, no velvet guilt trip, just take my name off the brief tonight so I keep New Haven.",
        "Keep your charity, Konrad. Halvorsen's threat just broke every neat compact we made on Sunday, which means whatever I do tonight belongs strictly to my own ledger, not yours.",
        "Look at the second tab on my screen. When Zurich uploaded that tidy twenty-three-page extract to Bern at nine o'clock Swiss time this morning, their archive server logged an eleven-minute gap between the file-bundle creation and the signature stamp. They manually stripped page seventeen out of the PDF right before transmitting.",
        "I am not letting Martin Lindqvist buy my department chair with a dirty denominator. Take this printout downstairs to Tobias, Keller, and Miriam right now, and do not mistake this for forgiveness, Konrad, because tomorrow morning I am auditing your ink just as ruthlessly as his.",
    ])

    b34 = {
        "turn_metadata": {
            "beat_id": 34,
            "scene_title": "The Denominator Under Fire",
            "location_id": "loc_grad_lounge",
            "in_world_timestamp": "2026-10-20T19:30:00Z",
            "in_world_day_label": "Tuesday, Oct 20, 2026, 7:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "29 hours 10 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP #1: Advances monotonically +29h 10m from Monday 2026-10-19T14:20:00Z to Tuesday 2026-10-20T19:30:00Z; Bern opened Zurich's curated 23-page extract at 09:00 CET Tuesday while Miriam worked across separate tables.",
            "why_cut_here": "Cuts right after Prof. David Halvorsen's doctoral-funding threat fires Exception #2 on trg_clean_denominator_oath, colliding directly with a resurgent trg_nora_proxy_pride—and Nora chooses sovereign econometric defiance anyway, revealing Zurich's eleven-minute vault timestamp gap.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants to spare Nora from burning her New Haven doctoral funding over his 2024 past; Nora wants her own unmanipulated sovereignty back after Zurich weaponized her department chair.",
                    "what_if_they_fail": "Nora yields to Halvorsen and buries the eleven-minute Zurich timestamp gap, leaving Basel and Konrad unable to prove Zurich tampered with Tuesday's upload.",
                    "why_now": "Halvorsen's 9:00 AM Wednesday withdrawal ultimatum just landed and Bern's cutoff is less than fourteen hours away.",
                },
                "value_charge_flip": "nora_leverage_and_proof: advisor_cornered_resentment -> sovereign_smoking_gun_discovery",
                "active_opposition_and_clock": "13.5 hours until Wednesday morning's Bern cutoff; Prof. David Halvorsen's 9:00 AM Wednesday stipend ultimatum.",
                "someone_behaves_badly": "Nora lashes out bitterly at Konrad's 2024 hubris and jabs sharply at Miriam's 'clean dairy co-op halo' while her pride flares.",
            },
            "core_problem": "Lindqvist's offscreen strike on New Haven hits the exact legal override clause of Nora's Clean Denominator Compact, testing whether her craft integrity survives once every external psychological scaffolding drops away.",
            "pressure_and_dilemma": "Nora risks losing her doctoral tuition and rent on top of Econometrica if she stays on the record—yet backing down lets Martin Lindqvist get away with stripping page 17 in an eleven-minute window.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "SCOPE EXCEPTION #2 TRIGGERED: New Haven advisor Prof. David Halvorsen formally threatened revocation of Nora's doctoral funding, overriding the compact cleanly (also past its 24h window).",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "COLLISION ON npc_nora: Surges back sharply the instant trg_clean_denominator_oath is overridden—flaring with bitter envy of Miriam's 'clean halo' before Nora channels that fierce pride into exposing Zurich's 11-minute timestamp gap on her own terms.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam has spent twenty-nine hours maintaining strict distance downstairs while auditing Zurich's curated 23-page upload line by line.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias waits downstairs in the seminar library drafting Wednesday's sworn counter-audit motion for Dr. Lukas Meier.",
                },
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller secured Basel's Wednesday 8:15 AM Bern hearing slot and is downstairs reviewing Zurich's curated upload.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Prof. David Halvorsen formally threatened to revoke her spring New Haven doctoral stipend unless she withdraws by 9:00 AM Wednesday",
                        "Zurich uploaded a curated 23-page extract omitting page 17 at 09:00 CET Tuesday",
                        "Zurich's archive server logged an eleven-minute gap between bundle creation and signature stamp proving manual deletion of page 17",
                    ],
                    "falsely_believes": [
                        "Exposing Zurich's eleven-minute tampering gap will immediately clear her standing with Prof. Halvorsen in New Haven",
                    ],
                    "hides": [
                        "Her quiet terror about actually losing her spring rent and tuition if Bern still drags out its investigation",
                    ],
                    "must_not_know": [
                        "That Bern's censure of Konrad tomorrow morning will trigger campus-wide seminar receivership",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks she is only handing over the timestamp log out of personal spite toward Martin",
                    ],
                },
            },
            "cause_and_effect": "Lindqvist's network pressures Prof. David Halvorsen in New Haven -> Because of that, Halvorsen threatens Nora's doctoral stipend, triggering Exception #2 on trg_clean_denominator_oath and re-igniting trg_nora_proxy_pride—yet Konrad's flat offer to cut her free without manipulation lets Nora claim sovereign defiance and reveal Zurich's eleven-minute hash gap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Breaks into tears over her stipend or serenely declares friendship matters more than money.",
                    "original_chosen_reaction": "Snaps viciously about Konrad's 2024 three-second cues and Miriam's 'clean halo', rejects his charitable offer to pull her name, and drops the eleven-minute Zurich timestamp gap strictly on her own econometric spite.",
                    "new_light_reframe": "Pays off the multi-rule collision on Nora with maximum voice authenticity and zero sentimental shortcuts.",
                    "voice_fingerprint_check": "Prickly economist voice ('rent and tuition are on the block', 'clean dairy co-op halo', 'dirty denominator', 'eleven-minute gap').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp sober weight realizing his 2024 compromise just reached all the way to Nora's tuition—paired with quiet respect watching her reject both Zurich's threat and his pity.",
                    "whole_life_pressure": "Less than thirteen hours until Bern's Wednesday morning cutoff after sleeping barely four hours Monday night.",
                    "sensory_perceptions": {
                        "sight": "Stark white email from Prof. Halvorsen glowing on Nora's screen; the crisp XML timestamp table in tab two.",
                        "hearing": "Sleet tapping hard against dark lounge glass; Nora's brisk heels against oak floorboards.",
                        "touch_and_kinesthetics": "Warm laser-printed audit log handed briskly into his grip.",
                        "smell": "Cold fireplace ash, damp wool, and faint brass lamp heat.",
                        "taste": "Bitter late-afternoon dining coffee.",
                    },
                    "triggered_memories": ["Seeing a junior analyst in Zurich silently fold when threatened with losing his visa sponsorship."],
                    "emotions": {"surface_emotion": "grave unhurried respect", "hidden_underlying_emotion": "fierce gratitude and sharp guilt over what Nora is risking"},
                    "needs": ["Get Nora's eleven-minute discrepancy straight to Tobias, Keller, and Miriam in the library", "Protect Nora from unnecessary exposure tomorrow"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Exception #2 snaps The Clean Denominator Compact open while Rival Prestige Escalator flares sharply—forcing Nora to forge an authentic, bitter, unconditioned decision strictly from her own spine.",
                    "whole_life_pressure": "Her New Haven studio lease renewal requires proof of spring stipend by November 1.",
                    "sensory_perceptions": {
                        "sight": "Konrad's flat, tired, entirely unmanipulative face beneath the brass lamp; Halvorsen's email glowing behind tab two.",
                        "hearing": "Sleet hissing softly against cold glass.",
                        "touch_and_kinesthetics": "Chilled oak mantel edge under her fingers; heat rising sharply across her cheekbones.",
                        "smell": "Old wool cushions and cold soot from the dead grate.",
                        "taste": "Sharp dry adrenaline.",
                    },
                    "triggered_memories": ["Swearing during her first year of grad school never to let a senior male chair intimidate her into faking a footnote."],
                    "emotions": {"surface_emotion": "barbed sovereign defiance", "hidden_underlying_emotion": "genuine fear about losing New Haven paired with fierce pride in catching Zurich's eleven-minute deletion"},
                    "needs": ["Watch Zurich's tampering get nailed before Dr. Lukas Meier tomorrow", "Keep full ownership of her own choices"],
                    "intentions": "Follow Konrad downstairs to the library in two minutes once she forwards a calm factual preservation note to Halvorsen.",
                    "internal_monologue": "He actually offered to take my name off without pulling a single velvet string. Dammit, I almost preferred it when he was an arrogant parlor trick. Fine. Halvorsen can wait until nine tomorrow morning—first we nail Martin Lindqvist's eleven-minute deletion in Bern.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "The Tainted-Instrument Standard drives him to build an unassailable evidentiary record while preparing to confront Konrad with the true personal cost of filing his hash.",
                    "whole_life_pressure": "Skimmed his Wednesday constitutional seminar paper only halfway before shelving it for Bern.",
                    "sensory_perceptions": {
                        "sight": "Two competing PDFs open side by side under amber library lamps—Zurich's 23-page upload and Konrad's 24-page copy.",
                        "hearing": "Dr. Keller speaking quietly by phone to Basel's Swiss counsel in the corner stack.",
                        "touch_and_kinesthetics": "Stiff legal brief cover resting warm beneath his elbow.",
                        "smell": "Warm coffee and dusty leather bindings.",
                        "taste": "Flat cold espresso.",
                    },
                    "triggered_memories": ["His legal-ethics professor reminding him that sworn exhibits cut both ways in federal jurisdiction."],
                    "emotions": {"surface_emotion": "austere clinical readiness", "hidden_underlying_emotion": "heavy gravity knowing tomorrow's filing will likely cost Konrad his fellowship"},
                    "needs": ["Prove Zurich manually stripped page 17", "Make Konrad confirm his sworn signature with eyes wide open"],
                    "intentions": "Wait in the library for Konrad and Nora so they can finalize the 10:00 PM electronic filing before Bern's cutoff.",
                    "internal_monologue": "Zurich dropped page seventeen clean out of the manifest. Without proof of manual alteration, Martin will claim clerical error. And if we file Konrad's full hash to beat him, Konrad walks straight into Dr. Meier's censure.",
                    "offscreen_activity": "In the seminar library, Tobias aligns Zurich's 23-page Tuesday upload beside Konrad's unredacted copy while Miriam and Dr. Keller verify Bern's morning hearing schedule.",
                },
            ],
        },
        "screenplay_beat": {"script": s34},
        "player_handoff": {
            "active_dilemma": "Nora's advisor threat triggered Exception #2 on her compact and reignited her stung pride—yet she chose sovereign defiance and handed you smoking-gun proof of Zurich's eleven-minute manual deletion of page seventeen.",
            "prompt": "Walking down to the seminar library at 9:15 PM with Nora's timestamp audit to meet Tobias, Dr. Keller, and Miriam before the electronic Bern filing locks, how do you face Tobias's warning that signing the sworn hash will almost certainly trigger a personal Swiss censure against you tomorrow?",
        },
    }
    beats.append((p34, b34))

    # =========================================================================
    # BEAT 35: Tue Oct 20, 2026 - 9:15 PM | Seminar Library | "Two Ledgers, One Night Left"
    # =========================================================================
    p35 = (
        "Advancing one hour and forty-five minutes to 9:15 PM in the lamp-lit seminar library, I lay Nora's printed "
        "eleven-minute Zurich archive discrepancy cleanly beside Tobias's draft Bern counter-audit submission and Dr. "
        "Helene Keller's Basel counsel docket, keeping my eyes steady as Miriam sits silently across the oak table "
        "verifying every timestamp. When Tobias lays out the unvarnished legal price—that submitting my full "
        "cryptographically signed 2024 binder nails Lindqvist's tampering AND places my own signed pages one through "
        "six directly into Dr. Lukas Meier's sworn censure jurisdiction with zero immunity—I pick up the fountain pen "
        "without bargaining, sign the sworn electronic attestation openly in front of all four of them, and tell them "
        "plainly that Basel's medical fellowships and honest work on this ridge matter more than protecting my title."
    )
    s35 = "\n".join([
        "INT. ALDER RIDGE SEMINAR LIBRARY - NIGHT",
        "",
        "Amber banker's lamps pool bright across the long oak table while freezing sleet clicks softly against dark arched glass. Tobias slides the freshly signed sworn attestation form smoothly beside his laptop, staring straight across at Konrad with austere, unvarnished gravity. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_seminar_library",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bankers_lamps_against_sleeting_night",
                "atmosphere": "solemn_eve_of_tribunal_reckoning",
            },
            cause="All five principals assemble around the library table eleven hours before Wednesday's Bern hearing",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bern_sworn_filing",
            magnitude=75,
            changes={
                "ownership_possession": "pc_konrad_signed_sworn_submission_transmitted_to_bern",
                "spatial_location": "seminar_library_central_table",
                "functional_or_digital_state": "sworn_hash_and_11_minute_discrepancy_logged_for_dr_lukas_meier_exposing_both_page_17_and_pages_1_to_6",
            },
            cause="Konrad signs the sworn Bern electronic attestation openly with full knowledge of personal censure risk",
        ),
        "",
        "TOBIAS",
        "Let the room hear the exact cost before I hit transmit to Bern's docket, Konrad. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_tainted_instrument_rule",
            trigger_id="trg_tainted_instrument_rule",
            targets=["npc_tobias"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "confirming_zero_immunity_for_pages_1_to_6_while_locking_page_17_fraud"},
            cause="Tobias upholds The Tainted-Instrument Standard to the letter, refusing to conceal Konrad's personal exposure",
        ),
        "Nora's eleven-minute server gap destroys Martin's clerical-error defense completely. Yet once your sworn signature hits Dr. Lukas Meier's terminal tonight, pages one through six enter federal jurisdiction authenticated by your own hand.",
        "I am transmitting it now because you signed it with your eyes open. Just understand that by noon tomorrow, Walter Penn is going to use whatever Dr. Meier rules to strip your seat on this hill.",
        "",
        "Dr. Helene Keller sets her silver reading glasses cleanly beside Nora's printout, her gaze resting on Konrad with stark, unexpected gravity. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "location": "seminar_library",
                "emotional": "razor_sovereign_command -> austere_unspoken_respect",
                "knowledge_gained": "nora_proved_zurich_manually_stripped_page_17_during_an_11_minute_gap_and_konrad_signed_sworn_filing_knowing_censure_risk",
            },
            cause="Keller witnesses Konrad sign away his own institutional shelter to give Basel ironclad counter-audit proof",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_treasurer_audit_mirror",
            trigger_id="trg_treasurer_audit_mirror",
            targets=["npc_helene_keller"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "locked_for_815_am_live_bern_counter_audit_verification"},
            cause="Nora's eleven-minute gap arms Keller's Counter-Audit Threshold with unanswerable proof for tomorrow's 8:15 AM session",
        ),
        "",
        "DR. HELENE KELLER",
        "My board treasurer gave me until eight-thirty tomorrow morning before filing severance. With Nora's eleven-minute server log beside your hash, Basel's counsel now holds standing to demand live verification at eight-fifteen sharp.",
        "Still, hear me one last time, Konrad: if Dr. Meier enters a formal censure on pages one through six, Basel's bylaws legally forbid me from renewing your stipend. You just traded your own shelter to keep three medical labs and Martin's fraud in daylight. Good night, everyone.",
        "",
        "Keller gathers her leather valise and steps cleanly out into the quiet corridor. Beside Tobias, Nora clicks her laptop lid halfway down, her voice dry and entirely self-possessed. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_clean_denominator_oath",
            trigger_id="trg_clean_denominator_oath",
            targets=["npc_nora"],
            magnitude=50,
            changes={"activation_status": "expired", "intensity_level": "retired_cleanly_past_24h_into_free_craft_solidarity"},
            cause="Nora's 24h Clean Denominator Compact expires cleanly after Exception #2, leaving her wholly autonomous",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=25,
            changes={"activation_status": "suppressed", "intensity_level": "checked_by_noras_own_unsentimental_craft_discipline"},
            cause="Nora voluntarily checks her resurgent pride once her own audit work takes center stage",
        ),
        "",
        "NORA",
        "Bern's electronic receipt just cleared. Come on, Tobias, let us walk Dr. Keller to the portico before the sleet freezes. Eight-fifteen sharp tomorrow, Konrad. Try to get four hours of sleep before Walter Penn arrives with his charter book.",
        "",
        "The tall oak doors swing softly shut behind Tobias and Nora. Across the amber-lit table, Miriam has not moved an inch since Konrad's pen left the paper. For the first time in thirty-one hours, the sharp frost in her posture gives way to quiet, raw lucidity as she picks up her leather journal and speaks low. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "seminar_library",
                "emotional": "quiet_unyielding_boundary -> raw_unthawing_lucidity",
                "trust_in_konrad": "deeply_moved_by_unbargained_personal_sacrifice",
            },
            cause="Watching Konrad sign a sworn Bern submission knowing it will likely destroy his own fellowship cracks thirty-one hours of protective ice",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "resolving_paradox_between_2024_hubris_and_present_costed_truth"},
            cause="Miriam witnesses unmanipulated empirical proof that Konrad chose real craft over self-preserving leverage",
        ),
        "",
        "MIRIAM",
        "You did not hedge one line of that affidavit, and you did not look across this table once to check whether I was watching you sign it.",
        "My door upstairs is unlocked tonight at ten forty-five, Konrad. Do not bring a briefcase, and do not bring an apology speech. Just come upstairs when the hall goes quiet.",
    ])

    b35 = {
        "turn_metadata": {
            "beat_id": 35,
            "scene_title": "Two Ledgers, One Night Left",
            "location_id": "loc_seminar_library",
            "in_world_timestamp": "2026-10-20T21:15:00Z",
            "in_world_day_label": "Tuesday, Oct 20, 2026, 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 45 minutes",
            "calendar_check": "Advances monotonically +1h 45m from 2026-10-20T19:30:00Z to 2026-10-20T21:15:00Z; all five assemble inside the seminar library to transmit the sworn Bern counter-audit filing eleven hours before cutoff.",
            "why_cut_here": "Cuts right after Konrad signs away his own immunity onto Bern's sworn electronic docket, Keller locks Basel's 8:15 AM live verification slot, and Miriam—moved strictly by unbargained action—tells Konrad her attic door is unlocked at 10:45 PM.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias and Keller demand Konrad confront the exact personal cost of signing the sworn Bern hash; Miriam watches without interference to see whether Konrad bargains for his own seat.",
                    "what_if_they_fail": "If Konrad balks or redacts pages 1-6, Tobias's Exception #1 fires immediately and Keller signs Basel's severance tomorrow morning.",
                    "why_now": "Bern's pre-hearing electronic submission closes tonight ahead of tomorrow's 8:15 AM cutoff.",
                },
                "value_charge_flip": "miriam_wall_and_konrad_cost: frozen_distance -> costly_earned_opening",
                "active_opposition_and_clock": "11 hours until Dr. Lukas Meier opens Wednesday's 8:15 AM Bern hearing; Walter Penn arriving early with Alder Ridge's charter binder.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Proving Martin Lindqvist's fraud requires Konrad to lay his own authentic 2024 compromise naked before Swiss federal jurisdiction with zero safety net.",
            "pressure_and_dilemma": "Konrad accepts probable ruin of his fellowship voluntarily, proving through action rather than persuasion that craft and honesty outweigh control.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias honors the exact evidentiary compact: transmits the sworn page-17 proof while warning Konrad starkly that pages 1-6 carry zero immunity.",
                },
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Armed with Nora's 11-minute gap, Keller commits Basel's standing to tomorrow's 8:15 AM live verification while warning bluntly Basel's bylaws will bar renewing Konrad if Bern censures him.",
                },
                {
                    "trigger_id": "trg_clean_denominator_oath",
                    "status": "expired_explicitly",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Explicitly retired past its 24h window and Exception #2 override; Nora now acts purely on unconditioned personal grit.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Voluntarily re-suppressed as Nora's own forensic discovery drives Bern's docket cleanly.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Witnessing Konrad sign away his own institutional shelter without glancing once for credit supplies the hard empirical proof Miriam's mind needed.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad signed the unredacted Bern sworn attestation knowing it will likely trigger a personal Swiss censure and cost him his fellowship",
                        "Nora uncovered an eleven-minute manual deletion gap in Zurich's Tuesday upload",
                        "Wednesday's Bern live hearing begins at 8:15 AM sharp",
                    ],
                    "falsely_believes": [
                        "Her own Stowe rural-reciprocity grant is completely safe from whatever Bern decides about Konrad tomorrow",
                    ],
                    "hides": [
                        "How fiercely she wants to hold him before tomorrow morning strips away every institutional title between them",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist is preparing a scorched-earth retaliation linking Konrad's censure to her Stowe grant header",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she is only opening her door out of sympathy for tomorrow's hearing",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Bern's electronic receipt confirmed Konrad's sworn hash and Nora's 11-minute discrepancy log",
                        "Walter Penn will likely invoke foreign-sponsorship suspension clauses if Dr. Meier censures Konrad",
                    ],
                    "falsely_believes": [
                        "The fallout tomorrow will stay strictly confined to Konrad's individual visiting fellowship",
                    ],
                    "hides": [
                        "His genuine admiration for Konrad signing an unhedged affidavit under full fire",
                    ],
                    "must_not_know": [
                        "That Walter Penn already drafted Emergency Charter Section 9 to place the entire seminar under 72-hour receivership",
                    ],
                    "nested_tom": [
                        "Tobias believes Keller thinks Basel's medical grants are now completely safe",
                    ],
                },
                "npc_helene_keller": {
                    "knows": [
                        "Bern accepted the sworn counter-audit packet ahead of tomorrow's 8:15 AM session",
                        "Nora's eleven-minute server log gives Basel counsel decisive leverage against Zurich",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist will accept defeat quietly once Dr. Lukas Meier verifies page seventeen",
                    ],
                    "hides": [
                        "Her genuine regret that Basel's charter will force her to cut Konrad loose if Bern censures pages 1-6",
                    ],
                    "must_not_know": [
                        "That Lindqvist plans to strike Miriam's American anthropological review committee the moment Bern rules",
                    ],
                    "nested_tom": [
                        "Keller believes Miriam thinks Basel is using Konrad as a disposable shield",
                    ],
                },
            },
            "cause_and_effect": "Konrad lays Nora's 11-minute audit log beside Tobias's draft and signs the sworn Bern hash without bargaining for personal immunity -> Because of that, Bern logs the counter-audit for 8:15 AM, Keller locks Basel's stand, and Miriam unlocks her attic door for 10:45 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Throws her arms around Konrad in the library the moment he signs.",
                    "original_chosen_reaction": "Waits until Tobias and Nora leave, notes specifically that Konrad never looked across the table to check if she was watching, and calmly states her attic door is unlocked at 10:45 PM with no briefcase and no apology speech.",
                    "new_light_reframe": "Earns the upcoming intimate reckoning strictly through unsentimental observation of character under cost.",
                    "voice_fingerprint_check": "Quiet analytical directness ('did not hedge one line', 'check whether I was watching', 'no apology speech').",
                },
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Promises to break Basel's bylaws to keep Konrad funded.",
                    "original_chosen_reaction": "Acknowledges his sacrifice with stark aristocratic gravity while repeating honestly that Basel's bylaws will still bar renewing his stipend if Bern censures pages 1-6.",
                    "new_light_reframe": "Maintains institutional realism right up to Wednesday's cliff.",
                    "voice_fingerprint_check": "Patrician candor ('legally forbid me', 'traded your own shelter', 'three medical labs').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Strange, grounded peace after putting his own career on the line without a single trick—hearing Miriam's quiet invitation land cleanly with zero leverage left.",
                    "whole_life_pressure": "Ten hours and forty-five minutes until Dr. Lukas Meier opens Wednesday's Bern call.",
                    "sensory_perceptions": {
                        "sight": "Dark ink drying on his sworn signature; Miriam lifting her leather journal across the amber glow.",
                        "hearing": "Soft latch of the oak library doors; sleet brushing steadily across arched glass.",
                        "touch_and_kinesthetics": "Warm barrel of the fountain pen laid flat on oak.",
                        "smell": "Warm brass lamp dust, leather bindings, and rain air.",
                        "taste": "Clean steady stillness.",
                    },
                    "triggered_memories": ["Standing on the birch overlook Saturday morning when Miriam retired their old compact in bright sunlight."],
                    "emotions": {"surface_emotion": "quiet unarmored steadiness", "hidden_underlying_emotion": "deep sober gratitude hearing her unlock her door freely"},
                    "needs": ["Walk upstairs to Miriam at 10:45 PM completely unarmed", "Face Wednesday morning's verdict straight"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop finally reconciles page four with who Konrad is tonight—not spotless, yet unmistakably real.",
                    "whole_life_pressure": "She barely ate lunch while auditing Zurich's 23-page extract all afternoon.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm, unseeking eyes across the warm banker's lamp; the empty oak chairs around them.",
                        "hearing": "Receding footsteps of Tobias and Nora along the corridor; sleet whispering on the high windows.",
                        "touch_and_kinesthetics": "Warm leather grain of her journal pressed lightly against her ribs.",
                        "smell": "Old bindings, rain chill, and warm cedar.",
                        "taste": "Clean warm clarity.",
                    },
                    "triggered_memories": ["Konrad stopping two full paces back in the Monday rain without trying to charm past her boundary."],
                    "emotions": {"surface_emotion": "quiet clear-eyed composure", "hidden_underlying_emotion": "fierce aching tenderness choosing him honestly before tomorrow hits"},
                    "needs": ["Speak with him unarmed upstairs", "Hold on to what is genuinely real before tomorrow morning"],
                    "intentions": "Return to her attic study, turn down the bright desk lamp, and leave the latch unlocked for 10:45 PM.",
                    "internal_monologue": "He signed away his own fellowship without glancing once to see if it impressed me. That is the difference between a parlor trick and a man choosing what actually matters. Ten forty-five, no speeches.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Tainted-Instrument Standard satisfied cleanly on the electronic filing—now shadowed by genuine concern for tomorrow's verdict.",
                    "whole_life_pressure": "Still has two hours of footnotes left on his own Wednesday seminar paper.",
                    "sensory_perceptions": {
                        "sight": "Bern's green electronic timestamp confirmation glowing on his laptop screen.",
                        "hearing": "Nora snapping her laptop halfway shut beside him.",
                        "touch_and_kinesthetics": "Heavy briefcase handle lifting clean off the oak floorboards.",
                        "smell": "Cool corridor air rushing in as the doors open.",
                        "taste": "Bitter third-cup coffee.",
                    },
                    "triggered_memories": ["Seeing a senior defense attorney tell a client honestly before sentencing that courage shows up after the mistake, not before."],
                    "emotions": {"surface_emotion": "dry legal steadiness", "hidden_underlying_emotion": "deep quiet respect walking out beside Nora"},
                    "needs": ["Escort Keller safely across the slick stones", "Get sharp rest before 8:15 AM"],
                    "intentions": "Walk Keller to the portico with Nora and review Penn's charter bylaws one last time before bed.",
                    "internal_monologue": "He signed it clean without begging for an out. Whatever Penn tries tomorrow morning, Konrad met my standard line for line.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Clean Denominator Compact formally retired—pure autonomous econometric grit carries her forward.",
                    "whole_life_pressure": "Halvorsen's 9:00 AM New Haven clock is still ticking inside her inbox.",
                    "sensory_perceptions": {
                        "sight": "Confirmation code from Bern's federal portal; Miriam staying silently seated at the table.",
                        "hearing": "Sleet tapping hard on the outer porch glass.",
                        "touch_and_kinesthetics": "Cool wool scarf wrapped briskly around her throat.",
                        "smell": "Cold wet night air near the stairwell.",
                        "taste": "Sharp mint.",
                    },
                    "triggered_memories": ["Watching her own regression finally hold clean under a hostile seminar cross-examination."],
                    "emotions": {"surface_emotion": "crisp unsentimental poise", "hidden_underlying_emotion": "wired quiet readiness for tomorrow's 8:15 AM showdown"},
                    "needs": ["Watch Bern nail Martin Lindqvist tomorrow morning", "Send Halvorsen the federal docket receipt right after"],
                    "intentions": "Walk Keller out with Tobias and prep her morning audit notes.",
                    "internal_monologue": "Bern logged the eleven-minute gap. Tomorrow at eight-fifteen Martin Lindqvist answers for stripping page seventeen, and at nine I forward the federal transcript straight to Prof. Halvorsen.",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Counter-Audit Threshold locks squarely onto tomorrow's 8:15 AM Bern showdown with Dr. Lukas Meier.",
                    "whole_life_pressure": "Her Basel board treasurer will be live on the Zurich-Bern audio line tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Konrad's steady signature on the sworn attestation; slick wet flagstones gleaming outside the library glass.",
                        "hearing": "Tobias confirming Bern's electronic receipt cleared.",
                        "touch_and_kinesthetics": "Heavy calfskin valise strap balanced smoothly on her forearm.",
                        "smell": "Cold sleet air and dry library wood.",
                        "taste": "Crisp mineral stillness.",
                    },
                    "triggered_memories": ["Dr. Brunner telling her once that real integrity only shows up when the bill comes due."],
                    "emotions": {"surface_emotion": "aristocratic iron composure", "hidden_underlying_emotion": "sober genuine admiration tempered by strict fiduciary realism"},
                    "needs": ["Brief Basel's senior counsel tonight", "Enter tomorrow's 8:15 AM hearing ready to dismantle Zurich's extract"],
                    "intentions": "Return to her Montpelier suite for a 10:30 PM prep call with Basel counsel ahead of 8:15 AM.",
                    "internal_monologue": "He paid the full price upfront to save three medical fellowships that do not even carry his name. Tomorrow morning I tear Martin's extract apart in Bern—and if Dr. Meier still censures Konrad, I will owe him more than Basel's bylaws allow me to say.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s35},
        "player_handoff": {
            "active_dilemma": "Your sworn unredacted hash is now locked on Bern's docket for 8:15 AM tomorrow, exposing you directly to personal Swiss censure—and Miriam has left her attic door unlocked for 10:45 PM with no briefcase and no speeches.",
            "prompt": "Climbing the quiet North Hall stairs at 10:45 PM empty-handed, how do you step into Miriam's lamp-lit attic study?",
        },
    }
    beats.append((p35, b35))

    # =========================================================================
    # BEAT 36: Tue Oct 20, 2026 - 10:45 PM | Miriam's Attic Study | "Unarmed Before the Cutoff"
    # ADULT CONSENTING INTIMACY: 50% NON-GRAPHIC SOFT-EROTIC SENSUAL PROSE
    # =========================================================================
    p36 = (
        "Advancing one hour and thirty minutes to 10:45 PM as North Hall settles into sleet-wrapped silence, I climb "
        "the narrow attic stairs empty-handed with no briefcase, no defense speech, and zero rehearsed cadence. "
        "Knocking softly once before easing open the unlocked oak door into the low amber lamp light, I meet Miriam "
        "beside her open field journal with complete honesty: I tell her plainly that her verdict on page four was "
        "right, that hollow mastery never once felt like what sits quietly in this room, and that whatever Bern takes "
        "from me tomorrow morning, I want to be completely honest and unguarded with her tonight."
    )
    s36 = "\n".join([
        "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - NIGHT",
        "",
        "Fine sleet whispers softly over the dark pitched skylight. One shaded amber lamp warms the narrow attic room, casting soft gold across Miriam's open field journal where two parallel ink columns sit dated tonight. Miriam stands beside the edge of the iron bed in a soft charcoal knit sweater, waiting quietly as Konrad steps inside and eases the oak door shut. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_miriam_study",
            magnitude=50,
            changes={
                "lighting": "low_warm_amber_lamp_under_sleet_dusted_skylight",
                "atmosphere": "bruised_unarmed_adult_sensual_reconciliation_before_bern",
            },
            cause="Konrad enters Miriam's unlocked attic study empty-handed on the eve of the 8:15 AM Bern hearing",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "miriam_attic_study",
                "emotional": "quiet_unarmored_steadiness -> deeply_present_unshielded_closeness",
            },
            cause="Konrad arrives without defense speeches or leverage, acknowledging Miriam's truth about page four cleanly",
        ),
        "",
        "MIRIAM",
        "Come here, Konrad. No, stay right at the edge of the lamp first so I can actually see your face.",
        "My trust is still bruised, and I am not going to lie to either of us and pretend Monday morning evaporated. Reading your margin notes on page four scared me, because I recognized how sharp and seductive control can feel when you are clever enough to pull it off.",
        "Yet for thirty-one hours you never knocked on this door, never tested a clever angle on me, and tonight you signed away your own shelter in front of four witnesses without checking once whether it won you points.",
        "That is the whole line between hollow cleverness and something real enough to cost you everything. Stop standing by the doorframe like a stranger.",
        "",
        "Miriam closes the last step herself, lifting both warm palms to flatten gently against Konrad's chest over the open collar of his dark flannel shirt. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "miriam_attic_study",
                "emotional": "raw_unthawing_lucidity -> deep_bruised_chosen_desire",
                "trust_in_konrad": "rebuilt_on_unmasked_flawed_adult_honesty",
                "physiological": "warm_flushed_unhurried_sensual_closeness",
            },
            cause="Miriam bridges the remaining distance voluntarily, choosing flawed real intimacy on the eve of tomorrow's storm",
        ),
        "",
        "MIRIAM",
        "Tomorrow at eight-fifteen Bern opens its ledger, Walter Penn walks in with his charter, and whatever title brought you up this mountain may be gone by noon.",
        "Tonight nobody owns this room except the two of us. Kiss me slowly, Konrad, the way you do when you are not thinking two moves ahead.",
        "",
        "She rises gently onto her toes to meet his mouth, lips warm, unhurried, and deeply certain against his. Her fingers slide smoothly inside the open front of his flannel shirt, palms resting warm against the steady beat along his ribs as his hands gather the soft curve of her waist and back close against him. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=25,
            changes={
                "spatial_location": "miriam_attic_desk_open_to_parallel_honesty_columns",
                "entries_count": 20,
                "physical_condition": "unclasped_warm_amber_light_across_wet_ink",
            },
            cause="Miriam's twentieth journal entry lies open beside the lamp recording both Konrad's past flaw and tonight's unbargained truth",
        ),
        "",
        "MIRIAM",
        "Mmm... stay right there. Let me breathe you in for a second.",
        "Your hands are still cold from the stairs, and I do not care. Slide them under my sweater, right against my waist. Yes... right there.",
        "",
        "Warm breath brushes softly along her throat as his lips leave her mouth to trace slow, lingering kisses down the line of her jaw and across the warm hollow above her collarbone. Miriam tips her head back gently against his shoulder, her fingers lacing securely through the hair at the nape of his neck as the soft knit of her sweater shifts warm beneath his palms.",
        "",
        "MIRIAM",
        "Right below my collarbone again, slower. Look at me, Konrad.",
        "Whatever Dr. Lukas Meier takes away tomorrow morning, he does not get a single minute of tonight. Stay close beside me until daylight, and do not let go.",
    ])

    b36 = {
        "turn_metadata": {
            "beat_id": 36,
            "scene_title": "Unarmed Before the Cutoff",
            "location_id": "loc_miriam_study",
            "in_world_timestamp": "2026-10-20T22:45:00Z",
            "in_world_day_label": "Tuesday, Oct 20, 2026, 10:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 30 minutes",
            "calendar_check": "Advances monotonically +1h 30m from 2026-10-20T21:15:00Z to 2026-10-20T22:45:00Z; Konrad enters Miriam's unlocked attic study late Tuesday night under freezing sleet.",
            "why_cut_here": "Cuts right on the intimate, emotionally unguarded sensual threshold—delivering the 50% non-graphic soft-erotic sensual prose half before Beat 37's crisp HBO fade-to-black cuts directly to Wednesday morning's psychological aftermath.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants completely unguarded, unhurried physical and emotional truth before tomorrow's hearing strips away every title; Konrad wants to meet her openly with zero lingering games.",
                    "what_if_they_fail": "They walk into Wednesday's tribunal estranged and braced instead of anchored in chosen meaning.",
                    "why_now": "Nine and a half hours remain before Bern opens its 8:15 AM final hearing.",
                },
                "value_charge_flip": "intimacy_and_trust: bruised_estrangement -> flawed_unarmed_chosen_devotion",
                "active_opposition_and_clock": "9 hours 30 minutes until Wednesday's 8:15 AM Bern hearing and Walter Penn's noon charter hammer.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Real human connection cannot be engineered with three-second cues—it can only be chosen freely after both people have looked straight at the ugly parts without flinching.",
            "pressure_and_dilemma": "Miriam acknowledges her trust is still bruised rather than magically erased, choosing closeness with eyes wide open right before Wednesday's devastating institutional cost arrives.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Quiets cleanly into unarmored presence beside her twentieth journal entry; her full critical intellect remains completely intact.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias reviews Alder Ridge's emergency charter clauses in his dorm room ahead of 8:15 AM.",
                },
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller finishes her late-night call with Basel's senior counsel in Montpelier confirming live hash verification with Bern.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains checked while Nora prepares her 8:15 AM server-log exhibits and Halvorsen response.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad honored her locked door for thirty-one hours and signed the sworn Bern affidavit at real personal cost",
                        "Whatever Bern rules at 8:15 AM tomorrow will likely strip Konrad's visiting title",
                    ],
                    "falsely_believes": [
                        "Tomorrow's worst blow will fall strictly on Konrad's visiting seat while her Stowe fieldwork remains untouchable",
                    ],
                    "hides": [
                        "Her quiet determination not to let fear of tomorrow's fallout dictate who she chooses tonight",
                    ],
                    "must_not_know": [
                        "That Walter Penn is packing Emergency Charter Section 9 receivership orders for 6:45 AM arrival, or that Lindqvist is preparing an American Anthropological Review Committee retaliation",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she is still holding back half her heart",
                    ],
                },
            },
            "cause_and_effect": "Konrad proves through unbargained sacrifice that honest craft outweighs self-preserving control -> Because of that, Miriam welcomes him into her attic with bruised, clear-eyed honesty and unhurried physical closeness on the eve of Wednesday's Bern hearing.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Declares all past doubts forgiven and forgotten in sweeping melodrama.",
                    "original_chosen_reaction": "Names explicitly that her trust is still bruised and page four genuinely scared her, yet chooses slow, deeply grounded adult intimacy strictly because his actions proved the difference between hollow control and real costed meaning.",
                    "new_light_reframe": "Delivers rich, tender, non-graphic sensual warmth anchored in earned psychological truth.",
                    "voice_fingerprint_check": "Intimate yet fiercely lucid ('trust is still bruised', 'not thinking two moves ahead', 'he does not get a single minute of tonight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet stillness replacing every old analytical reflex—pure chosen presence knowing tomorrow's cost is already paid.",
                    "whole_life_pressure": "Cold sleet outside signaling icy morning roads up Route 100 before 8:15 AM.",
                    "sensory_perceptions": {
                        "sight": "Warm amber lamplight over Miriam's flushed cheek, dark sweater knit, and the open ink columns on her desk.",
                        "hearing": "Soft sleet whispering across pitched glass; Miriam's warm quiet breath beside his ear.",
                        "touch_and_kinesthetics": "Warmth of her palms resting against his ribs beneath open flannel; soft curve of her waist warm under his hands.",
                        "smell": "Warm wool, cedarwood, and faint rain chill fading from his sleeves.",
                        "taste": "Warm lingering closeness of her lips.",
                    },
                    "triggered_memories": ["Realizing for the first time since Zurich that nothing engineered ever came close to being freely chosen after the worst truth is already on the table."],
                    "emotions": {"surface_emotion": "unhurried tender presence", "hidden_underlying_emotion": "deep fierce devotion braced for whatever Bern takes away at sunrise"},
                    "needs": ["Hold onto this honest night completely", "Walk into 8:15 AM beside her with clean hands"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Full critical mind completely intact while her body and heart choose unguarded warmth without a single defensive shield left.",
                    "whole_life_pressure": "Her alarm is set for 6:45 AM so she has time to brew fresh coffee before walking to the administration wing.",
                    "sensory_perceptions": {
                        "sight": "Konrad's unguarded dark eyes catching the low amber shade; frost feathering the edge of the skylight.",
                        "hearing": "Steady slow breath beside her collarbone; faint hiss of sleet on glass.",
                        "touch_and_kinesthetics": "Warmth spreading cleanly where his lips linger along her throat and collarbone; his hands steady and warm against her waist beneath her soft sweater.",
                        "smell": "Clean cedar, wool flannel, and crisp autumn night air.",
                        "taste": "Warm unhurried intimacy.",
                    },
                    "triggered_memories": ["Writing her two parallel ink columns an hour ago and realizing real meaning never asks for perfection, only truth."],
                    "emotions": {"surface_emotion": "deep tender desire", "hidden_underlying_emotion": "fierce quiet courage choosing him with eyes wide open before tomorrow breaks"},
                    "needs": ["Feel completely close and unhurried tonight", "Face Wednesday morning grounded beside him"],
                    "intentions": "Stay wrapped close beside Konrad beneath the amber light until daylight arrives.",
                    "internal_monologue": "No parlor cadence, no hiding page four, no pretending tomorrow is not going to hurt. Just warm hands and honest breath in a room nobody else owns. Let Bern bring whatever it wants at eight-fifteen.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic alarm reading Bern's automated midnight alert showing Basel and Konrad just filed an unredacted cryptographic hash plus an 11-minute timestamp challenge.",
                    "whole_life_pressure": "It is 04:45 AM Wednesday in Zurich; he has not slept since landing from Boston.",
                    "sensory_perceptions": {
                        "sight": "Bern's federal docket alert glowing ice-blue across his dark Zurich office monitor.",
                        "hearing": "Quiet hum of his server cabinet overlooking Lake Zurich.",
                        "touch_and_kinesthetics": "Cold porcelain espresso cup tight between his fingers.",
                        "smell": "Dark burnt coffee and clean glass office air.",
                        "taste": "Sharp bitter espresso.",
                    },
                    "triggered_memories": ["Konrad telling him in February that he would never keep quiet if commercial clients altered consent lines."],
                    "emotions": {"surface_emotion": "glacial calculating stillness", "hidden_underlying_emotion": "cold lethal fury preparing a scorched-earth counter-blow aimed at Miriam's Stowe grant"},
                    "needs": ["Contain the page-17 federal inquiry in Bern", "Ensure Konrad and Miriam pay an unforgettable price if Zurich bleeds"],
                    "intentions": "Draft a pre-staged formal contamination referral linking Konrad's imminent Bern censure directly to Miriam's American Anthropological Review Committee file.",
                    "internal_monologue": "An eleven-minute server log and a February IT cluster hash. Clever bastard—he really burned his own shield just to drag page seventeen into Bern. Very well. If Dr. Meier censures his signature at eight-fifteen Vermont time, Miriam's Stowe grant goes down in the exact same fire.",
                    "offscreen_activity": "At 04:45 AM CET in Zurich, Martin Lindqvist receives Bern's electronic counter-audit notification and pre-stages a formal contamination referral to the American Anthropological Review Committee targeting Miriam's Stowe fieldwork.",
                },
            ],
        },
        "screenplay_beat": {"script": s36},
        "player_handoff": {
            "active_dilemma": "You and Miriam have found fierce, flawed, unmasked closeness on the sleet-lit eve of Bern's 48-hour cutoff—while across the Atlantic in Zurich, Martin Lindqvist has just seen your sworn filing hit Dr. Lukas Meier's docket.",
            "prompt": "Do you stay close with Miriam through the night, executing a crisp HBO fade-to-black skipping eight hours and thirty minutes into frost-bright Wednesday morning at 7:15 AM—sixty minutes before Bern opens its cutoff tribunal?",
        },
    }
    beats.append((p36, b36))

    return beats


def build_beats_37_to_40() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 37-40."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 37: Wed Oct 21, 2026 - 7:15 AM | Miriam's Attic Study | "Sixty Minutes to Bern"
    # STRATEGIC TIME-SKIP #2 (+8h 30m) + 50% CRISP HBO FADE-TO-BLACK
    # =========================================================================
    p37 = (
        "Staying close beside Miriam through the quiet sleet-wrapped night without checking a single clock, I execute "
        "a crisp fade-to-black skipping eight hours and thirty minutes into frost-bright Wednesday morning at 7:15 AM, "
        "sixty minutes before Bern's 48-hour cutoff tribunal opens. Pouring two hot mugs of plain coffee beside "
        "Miriam's closed field journal as pale morning sun clears the icy skylight, I check in quietly with her on "
        "how steady she feels walking into Walter Penn's room beside me—just as hurried footsteps climb the North "
        "Hall stairs toward her landing."
    )
    s37 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. MIRIAM'S ATTIC STUDY, NORTH HALL - MORNING",
        "",
        "Crisp silver frost coats the outer edge of the pitched skylight under a sharp pale-blue Wednesday sky. Steam rises cleanly from two stoneware mugs beside Miriam's clasped leather journal. Miriam buttons her dark wool cardigan slowly at the desk edge, her hair pinned neat and her expression quiet, grounded, and entirely unafraid. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_miriam_study",
            magnitude=50,
            changes={
                "lighting": "crisp_frost_bright_wednesday_dawn_through_skylight",
                "atmosphere": "lucid_unhurried_morning_after_calm_before_bern_cutoff",
            },
            cause="Eight and a half hours pass cleanly into Wednesday morning one hour before Bern's 8:15 AM tribunal",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "deep_bruised_chosen_desire -> luminous_clear_eyed_steadiness",
                "clothing_appearance": "buttoned_dark_wool_cardigan_over_cream_blouse",
            },
            cause="Morning-after stillness settles into clear, grounded adult solidarity ahead of Bern's 8:15 AM ruling",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "deeply_present_unshielded_closeness -> braced_clear_wednesday_focus",
            },
            cause="Konrad prepares cleanly for Bern's 8:15 AM verification hearing with zero remaining illusions",
        ),
        "",
        "MIRIAM",
        "Seven-fifteen, sixty minutes to Bern, and no sleet left on the glass. You actually slept four straight hours without staring at the rafters once.",
        "You asked how steady I feel walking into that chamber beside you? Completely steady, Konrad. Last night did not rewrite page four, and I would not want it to. I finally know the whole man sitting across from my coffee mug, flaws and all.",
        "If Dr. Lukas Meier takes away your visiting title by noon, we pack your books out of the guest cottage together and figure out the next step in daylight. Neither Martin Lindqvist nor Walter Penn owns what sits in this room.",
        "",
        "Three brisk knuckles rap on the attic oak door. Miriam sets her mug down and opens the latch cleanly to reveal Tobias on the narrow landing, coat collar turned up and frost still clinging to his shoulders, gripping a folded yellow briefing sheet. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "miriam_attic_landing",
                "emotional": "dry_legal_steadiness -> taut_dawn_crisis_urgency",
                "knowledge_gained": "walter_penn_arrived_at_645_am_with_emergency_charter_section_9_binder_and_meier_locked_815_am_cutoff",
            },
            cause="Tobias climbs to the attic with urgent dawn intelligence about Walter Penn's early arrival",
        ),
        "",
        "TOBIAS",
        "Sorry to cut your morning short, both of you, yet you need this forty-five minutes before we walk downstairs.",
        "University counsel Walter Penn drove onto campus at six forty-five in person. Prof. Gert just texted me from the clerk's hallway: Penn brought a red-tabbed Emergency Charter Section Nine binder tucked under his arm, and he already has two off-site trustees sitting on standby.",
        "Even tighter, Dr. Helene Keller just confirmed her Basel board treasurer is patching directly onto the Bern audio bridge alongside Dr. Lukas Meier and Martin Lindqvist at eight-fifteen sharp. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "knowledge_gained": "walter_penn_on_campus_with_emergency_charter_section_9_and_bern_hearing_locked_for_815_am",
            },
            cause="Konrad learns Walter Penn is physically on campus carrying Emergency Charter Section 9 ahead of the 8:15 AM Bern call",
        ),
        "Nora is already downstairs setting up our hash-verification terminal beside Gert's speakerphone, and she has Prof. Halvorsen's nine o'clock New Haven ultimatum ticking right over her shoulder.",
        "",
        "Miriam reaches smoothly for her leather satchel beside the desk lamp, sliding her clasped journal inside without a single hurried motion. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "luminous_clear_eyed_steadiness -> razor_braced_solidarity",
                "knowledge_gained": "walter_penn_arrived_with_emergency_charter_section_9_binder",
            },
            cause="Miriam registers that Penn's early arrival threatens far more than Konrad's individual seat",
        ),
        "",
        "MIRIAM",
        "Emergency Charter Section Nine means Walter Penn is not just coming for Konrad's fellowship, Tobias. That is the trustee receivership clause for an entire academic seminar.",
        "Good. Let him sit across that oak table while Bern verifies Martin Lindqvist's eleven-minute deletion live. Grab your coat, Konrad. We have fifty minutes to get downstairs and hold the line.",
    ])

    b37 = {
        "turn_metadata": {
            "beat_id": 37,
            "scene_title": "Sixty Minutes to Bern",
            "location_id": "loc_miriam_study",
            "in_world_timestamp": "2026-10-21T07:15:00Z",
            "in_world_day_label": "Wednesday, Oct 21, 2026, 7:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 30 minutes",
            "calendar_check": "STRATEGIC TIME-SKIP #2 (+8h 30m) WITH HBO FADE-TO-BLACK: Advances monotonically from Tuesday 2026-10-20T22:45:00Z to Wednesday 2026-10-21T07:15:00Z, sixty minutes before Bern's 48-hour cutoff tribunal.",
            "why_cut_here": "Cuts right after crisp HBO fade-to-black morning clarity gives way to Tobias's dawn warning that Walter Penn arrived physically on campus carrying Emergency Charter Section 9—widening the stakes from Konrad's seat to the entire seminar's autonomy.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias wants Konrad and Miriam downstairs immediately armed against Walter Penn's early charter offensive; Miriam wants to walk into 8:15 AM clear-eyed and unshaken.",
                    "what_if_they_fail": "Walter Penn seizes control of the seminar under Emergency Charter Section 9 while Bern censures Konrad.",
                    "why_now": "Sixty minutes remain before Dr. Lukas Meier opens Bern's 8:15 AM final verification hearing.",
                },
                "value_charge_flip": "morning_calm: grounded_respite -> campus_wide_charter_threat",
                "active_opposition_and_clock": "60 minutes until 8:15 AM Bern cutoff; Walter Penn on campus with Emergency Charter Section 9; Nora's 9:00 AM New Haven stipend clock.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Konrad and Miriam found honest emotional grounding overnight, only to discover Walter Penn is moving to place the entire seminar under trustee receivership.",
            "pressure_and_dilemma": "Even if Konrad and Keller nail Lindqvist on page seventeen at 8:15 AM, Walter Penn is sitting physically in the room waiting to turn any Swiss personal censure into campus-wide receivership.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Locks cleanly onto the institutional mechanics of Penn's Emergency Charter Section 9 without undermining her emotional solidarity.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias delivers complete early intelligence without glossing over the stakes, keeping both page-17 proof and campus bylaws sharply in focus.",
                },
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Keller is downstairs coordinating with Basel's board treasurer ahead of the 8:15 AM live Bern call.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed while Nora configures the hash-verification terminal downstairs ahead of Halvorsen's 9:00 AM deadline.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Walter Penn drove onto campus at 6:45 AM carrying an Emergency Charter Section 9 binder targeting seminar receivership",
                        "Basel's board treasurer is patching live onto the 8:15 AM Bern call alongside Dr. Lukas Meier and Martin Lindqvist",
                        "Nora's New Haven advisor ultimatum hits at 9:00 AM",
                    ],
                    "falsely_believes": [
                        "Her Stowe rural-reciprocity grant remains legally insulated by Monday's unanimous Appendix C vote",
                    ],
                    "hides": [
                        "Her fierce quiet gratitude for having one completely unmasked night before walking into this fire",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist pre-staged an American Anthropological Review Committee contamination referral targeting her Stowe fieldwork",
                    ],
                    "nested_tom": [
                        "Miriam believes Walter Penn thinks Monday's fellows will crack once he brings receivership statutes into the chamber",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Walter Penn arrived at 6:45 AM with Emergency Charter Section 9 and two standby off-site trustees",
                        "Nora is calibrating the verification terminal beside Prof. Gert's speakerphone",
                    ],
                    "falsely_believes": [
                        "Proving Lindqvist's page-17 fraud will deter Walter Penn from invoking Section 9 receivership",
                    ],
                    "hides": [
                        "His genuine respect seeing Konrad and Miriam completely calm and united on the morning of the hearing",
                    ],
                    "must_not_know": [
                        "That Penn intends to invoke Section 9 regardless of page 17 the instant Dr. Meier censures Konrad for pages 1-6",
                    ],
                    "nested_tom": [
                        "Tobias believes Prof. Gert thinks Penn can still be reasoned down before eight-fifteen",
                    ],
                },
            },
            "cause_and_effect": "Crisp overnight fade-to-black settles Konrad and Miriam into unvarnished morning solidarity -> Because of that, Tobias's dawn alert about Walter Penn arriving with Emergency Charter Section 9 rallies them cleanly to descend into the 8:15 AM Bern cutoff tribunal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Panics at Penn's arrival or acts coy after spending the night together.",
                    "original_chosen_reaction": "States cleanly that last night did not rewrite page four and she prefers knowing the whole flawed man, then instantly decodes Emergency Charter Section 9 as a seminar receivership play.",
                    "new_light_reframe": "Balances intimate HBO morning aftermath with razor institutional acumen.",
                    "voice_fingerprint_check": "Grounded anthropologist clarity ('did not rewrite page four', 'pack your books out of the guest cottage', 'trustee receivership clause').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Makes an awkward jealous comment about finding Konrad in Miriam's room.",
                    "original_chosen_reaction": "Skips personal drama entirely and delivers crisp, actionable 6:45 AM intelligence about Penn's red-tabbed Section 9 binder and Keller's treasurer.",
                    "new_light_reframe": "Shows Tobias fully matured past Friday's personal sting into a true trial-ready colleague.",
                    "voice_fingerprint_check": "Briefing crispness ('red-tabbed Emergency Charter Section Nine binder', 'two off-site trustees sitting on standby').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded stillness from an unarmored night turning instantly into crisp protective vigilance at the phrase 'Emergency Charter Section Nine'.",
                    "whole_life_pressure": "Fifty minutes until Bern's live audio bridge opens.",
                    "sensory_perceptions": {
                        "sight": "Silver frost framing pale blue dawn above the skylight; Miriam buttoning her dark wool cardigan; frost dusting Tobias's coat collar.",
                        "hearing": "Three brisk knuckles on the oak door; Tobias's urgent concise briefing.",
                        "touch_and_kinesthetics": "Warm stoneware mug in his palm; cool stairwell draft rushing across the threshold.",
                        "smell": "Fresh black coffee, cedar, and crisp freezing October air.",
                        "taste": "Hot dark coffee.",
                    },
                    "triggered_memories": ["Prof. Gert defending his seminar's independence from trustee interference back in 2019."],
                    "emotions": {"surface_emotion": "composed alert focus", "hidden_underlying_emotion": "fierce protective resolve for Miriam, Gert's seminar, and Nora"},
                    "needs": ["Execute the live page-17 hash verification cleanly at 8:15 AM", "Contain Penn's Section 9 move if possible"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unmasked warmth coexisting cleanly with fierce protective instinct over Alder Ridge's seminar autonomy.",
                    "whole_life_pressure": "Needs to reach the administration wing before frost melts into slick mud along the flagstone path.",
                    "sensory_perceptions": {
                        "sight": "Konrad completely calm beside her desk; Tobias's yellow briefing sheet in the doorway.",
                        "hearing": "Tobias naming Walter Penn and Emergency Charter Section Nine.",
                        "touch_and_kinesthetics": "Warm knit buttons fastening cleanly under her fingers; cool leather satchel strap lifting smoothly.",
                        "smell": "Fresh roasted coffee and cold morning frost.",
                        "taste": "Clean warm coffee.",
                    },
                    "triggered_memories": ["Standing on this hilltop her first week thinking Alder Ridge was the one place scholars answered only to evidence."],
                    "emotions": {"surface_emotion": "luminous braced calm", "hidden_underlying_emotion": "fierce refusal to let Penn intimidate anyone in that chamber"},
                    "needs": ["Stand beside Konrad and Nora at 8:15 AM", "Protect Prof. Gert's seminar from trustee receivership"],
                    "intentions": "Walk straight down to the ethics chamber with Konrad and Tobias.",
                    "internal_monologue": "Walter Penn came at six forty-five with Section Nine under his arm. Fine. Let him watch Bern verify Martin Lindqvist's eleven-minute deletion right in front of his red tabs.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Tainted-Instrument Standard operating cleanly—zero personal jealousy, pure trial-counsel urgency.",
                    "whole_life_pressure": "Left his constitutional law paper half-printed in his dorm room.",
                    "sensory_perceptions": {
                        "sight": "Two steaming coffee mugs beside Miriam's closed journal; Miriam's calm composed expression.",
                        "hearing": "Miriam's immediate sharp read on Section Nine.",
                        "touch_and_kinesthetics": "Cold frost melting off his coat lapels onto the warm landing floorboards.",
                        "smell": "Fresh coffee and cold pine air from outside.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Reading Alder Ridge's Emergency Charter Section Nine during his first month on fellowship and thinking it was dead archival ink."],
                    "emotions": {"surface_emotion": "crisp trial readiness", "hidden_underlying_emotion": "sharp alarm at seeing Penn move aggressively before Bern even speaks"},
                    "needs": ["Get Konrad and Miriam downstairs before 8:05 AM", "Coordinate Nora's server printout with Keller's opening statement"],
                    "intentions": "Lead them straight down to the second-floor ethics chamber.",
                    "internal_monologue": "At least those two are solid again; we are going to need every ounce of nerve in that room. Walter Penn did not drive up Route 100 before sunrise just to watch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional risk-aversion overriding academic idealism—determined to ring-fence Alder Ridge from Swiss federal liability.",
                    "whole_life_pressure": "The university's accreditation insurers demanded a written risk memo before Wednesday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Red-tabbed Emergency Charter Section 9 binder resting straight beside Prof. Gert's oak chair.",
                        "hearing": "Nora testing the brass conference bridge tone across the table.",
                        "touch_and_kinesthetics": "Crisp tailored wool cuff resting dry over his gold watch.",
                        "smell": "Old oak and faint lemon polish.",
                        "taste": "Sharp black coffee from his travel tumbler.",
                    },
                    "triggered_memories": ["Watching a peer New England college lose two endowment donors in 2022 over an uncontained European research misconduct scandal."],
                    "emotions": {"surface_emotion": "polished corporate courtesy", "hidden_underlying_emotion": "cold bureaucratic resolve to suspend Konrad and lock down the seminar the instant Bern censures pages 1-6"},
                    "needs": ["Protect Alder Ridge's accreditation shield", "Execute suspension and Section 9 receivership cleanly the second Bern speaks"],
                    "intentions": "Wait calmly inside the ethics chamber for 8:15 AM with signed draft orders inside his leather folio.",
                    "internal_monologue": "Let Basel and Zurich fight over page seventeen all morning. The second Bern's commissioner confirms Konrad Lindner's signature on pages one through six, I suspend his fellowship and place this seminar under seventy-two-hour trustee review.",
                    "offscreen_activity": "University counsel Walter Penn takes his seat inside the ethics chamber beside Prof. Gert with signed draft suspension and Section 9 receivership orders tucked inside his folio.",
                },
            ],
        },
        "screenplay_beat": {"script": s37},
        "player_handoff": {
            "active_dilemma": "Walter Penn is already seated in the ethics chamber carrying Emergency Charter Section 9, Basel's treasurer is patching onto Bern's line, and Dr. Lukas Meier opens the 48-hour cutoff tribunal at 8:15 AM sharp.",
            "prompt": "Walking into the bright snow-lit ethics chamber at 8:15 AM as Dr. Lukas Meier opens Bern's live tribunal and Martin Lindqvist cites your page-one signature from Zurich, how do you execute the coordinated page-seventeen strike?",
        },
    }
    beats.append((p37, b37))

    # =========================================================================
    # BEAT 38: Wed Oct 21, 2026 - 8:15 AM | Ethics Chamber | "The Page Seventeen Reckoning"
    # =========================================================================
    p38 = (
        "Advancing one hour to 8:15 AM inside the frost-bright ethics chamber where university counsel Walter Penn "
        "sits immaculate beside Prof. Gert with his red-tabbed charter binder, I take my seat squarely beside Miriam, "
        "Tobias, Nora, and Dr. Helene Keller as the brass speakerphone connects live to Bern Federal Science "
        "Foundation commissioner Dr. Lukas Meier and Martin Lindqvist in Zurich. Letting Lindqvist finish his sleek "
        "opening demand to convert Basel's 48-hour freeze into a ninety-day compliance suspension over my page-one "
        "signature, I invoke zero parlor tricks and zero excuses: I confirm my ink on pages one through six openly "
        "on Bern's live record, then invite Nora to read Zurich's eleven-minute Tuesday deletion gap into evidence, "
        "Tobias to lodge the chain-of-custody proof, and Dr. Helene Keller to demand live cryptographic verification "
        "of my February 11 Zurich IT hash—forcing Dr. Lukas Meier to pull page seventeen straight onto Bern's screen."
    )
    s38 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING",
        "",
        "Razor-clear Wednesday sun pours across the long oak table. University counsel Walter Penn, fifty-seven, tailored charcoal suit crisp beside his red-tabbed Section 9 binder, sits watchful next to Prof. Gert. The brass speakerphone hums bright at the center as Dr. Martin Lindqvist's smooth Zurich voice finishes across the Atlantic. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "razor_bright_wednesday_morning_sun_across_oak_conference_table",
                "atmosphere": "live_transatlantic_bern_federal_tribunal_showdown",
            },
            cause="The 48-hour Bern Federal Science Foundation cutoff tribunal convenes live across Vermont, Basel, Zurich, and Bern",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "age": 57,
                "role": "university_legal_counsel",
                "emotional": "polished_corporate_courtesy -> sharp_vigilant_assessment",
            },
            cause="Walter Penn sits directly inside the chamber monitoring Bern's ruling with Section 9 orders ready",
        ),
        "",
        "DR. MARTIN LINDQVIST (OVER SPEAKER)",
        "Thank you for confirming your page-one ink so candidly, Konrad. Commissioner Meier, Zurich submits that twenty-three authenticated pages leave zero ambiguity: Basel financed unconsented behavioral conditioning, and a ninety-day compliance freeze is strictly necessary.",
        "",
        "Nora leans smoothly toward the brass microphone, tapping her printed XML server log flat beside her laptop. Her voice cuts clean, rapid, and deadly precise. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "crisp_unsentimental_poise -> razor_triumphant_forensic_precision",
            },
            cause="Nora enters Zurich's eleven-minute manual deletion timestamp directly into Bern's sworn federal record",
        ),
        "",
        "NORA",
        "Commissioner Meier, check the XML creation header on Zurich's Tuesday nine o'clock upload. Your archive shows an eleven-minute gap between bundle assembly and digital signing because someone manually deleted page seventeen before transmitting.",
        "",
        "Tobias slides his crisp chain-of-custody packet beside the speakerphone while Dr. Helene Keller lifts her silver pen with unmistakable patrician steel. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_tainted_instrument_rule",
            trigger_id="trg_tainted_instrument_rule",
            targets=["npc_tobias"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "executing_clean_chain_of_custody_exposure_of_page_17_tampering"},
            cause="Tobias enters the authenticated February 11 chain-of-custody brief directly into Dr. Meier's verification docket",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_treasurer_audit_mirror",
            trigger_id="trg_treasurer_audit_mirror",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "demanding_live_sha256_verification_of_page_17_before_bern"},
            cause="Keller invokes Basel's formal counter-audit standing to compel live side-by-side verification of page seventeen",
        ),
        "",
        "TOBIAS",
        "Chain-of-custody Exhibit Four, logged last night under sworn attestation. Run the SHA-256 hash against Zurich's own February eleventh, 2025 IT cluster public key, Commissioner.",
        "",
        "DR. HELENE KELLER",
        "My board treasurer is listening live from Basel, Dr. Meier. Under Swiss Federal Science Foundation statute, Basel demands live verification of page seventeen right now, showing Dr. Martin Lindqvist's own blue initials striking participant opt-out disclosures three weeks after Basel exited the grant.",
        "",
        "Ten stark seconds of rapid keyboard clicks crackle over the brass speaker from Bern. On the Zurich line, Martin Lindqvist says nothing at all. Then Commissioner Dr. Lukas Meier's clipped, austere Swiss-German baritone slices clean through the chamber. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=75,
            changes={
                "emotional": "glacial_calculating_stillness -> cornered_lethal_ice",
                "knowledge_gained": "bern_verified_page_17_sha256_hash_and_opened_formal_tampering_inquiry_into_zurich",
            },
            cause="Dr. Lukas Meier verifies Konrad's February 11 Zurich IT cluster hash live, shattering Lindqvist's immunity",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=75,
            changes={
                "emotional": "austere_unspoken_respect -> vindicated_patrician_relief",
                "knowledge_gained": "bern_lifted_48_hour_freeze_on_basels_medical_fellowships",
            },
            cause="Bern lifts the 48-hour endowment freeze on Basel's three innocent medical fellowships",
        ),
        "",
        "DR. LUKAS MEIER (OVER SPEAKER)",
        "Hash verification confirms an exact cryptographic match to Zurich University's February eleventh, 2025 server key. Page seventeen is authentic, and Zurich's Tuesday transmission omitted it manually.",
        "Effective immediately, Bern lifts the forty-eight-hour disbursement freeze on Basel's medical fellowships and opens a formal Swiss federal tampering investigation into Dr. Martin Lindqvist and Zurich Behavioral Advisory.",
        "Do not close your folders yet, however, Vermont. That exact verified binder also places Mr. Konrad Lindner's admitted pages one through six squarely under my statutory authority, and I am entering Bern's second ruling right now.",
    ])

    b38 = {
        "turn_metadata": {
            "beat_id": 38,
            "scene_title": "The Page Seventeen Reckoning",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-21T08:15:00Z",
            "in_world_day_label": "Wednesday, Oct 21, 2026, 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour",
            "calendar_check": "Advances monotonically +1h 00m from 2026-10-21T07:15:00Z to 2026-10-21T08:15:00Z; the live 48-hour Bern cutoff tribunal convenes inside the ethics chamber with Walter Penn present.",
            "why_cut_here": "Cuts at the exact breathless pivot between victory and reversal: Bern verifies page seventeen live, unfreezes Basel's medical fellowships, and indicts Zurich for tampering—right as Dr. Lukas Meier announces he is entering Bern's second ruling on Konrad's admitted pages 1-6.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad, Nora, Tobias, and Keller want Dr. Lukas Meier to verify page seventeen live and clear Basel's innocent medical fellowships; Lindqvist wants Basel frozen for ninety days.",
                    "what_if_they_fail": "Basel collapses into severance, Lindqvist walks untouched, and Nora loses New Haven by nine o'clock.",
                    "why_now": "8:15 AM sharp is the 48-hour Bern Federal Science Foundation cutoff.",
                },
                "value_charge_flip": "zurich_and_basel: basel_frozen_zurich_dominant -> basel_freed_zurich_indicted_konrad_exposed",
                "active_opposition_and_clock": "Dr. Lukas Meier turning straight onto Konrad's pages 1-6; Walter Penn sitting silently beside his red-tabbed Section 9 binder.",
                "someone_behaves_badly": "Martin Lindqvist attempts to use Konrad's candid confirmation of page one to push a ninety-day compliance freeze on Basel right before his own deletion gets caught.",
            },
            "core_problem": "Exposing Lindqvist's page-17 tampering succeeds completely—precisely because the full 24-page hash is authentic, which simultaneously authenticates Konrad's own 2024 compromise.",
            "pressure_and_dilemma": "The exact proof that saves Basel's medical fellowships and bleeds Zurich hands Bern commissioner Dr. Lukas Meier undeniable grounds to rule on Konrad personally.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias delivers Exhibit Four cleanly, achieving full exposure of Lindqvist's active fraud while standing braced for Bern's ruling on pages 1-6.",
                },
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "PEAK EXECUTION: Keller's demand for live SHA-256 verification defeats Martin Lindqvist on page seventeen and immediately unfreezes Basel's three medical fellowships.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam tracks every word of Dr. Meier's verification while watching Walter Penn's hand move subtly toward his red-tabbed folio.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Suppressed cleanly beneath Nora's razor forensic triumph entering the eleven-minute deletion log into Swiss federal minutes.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Bern verified page seventeen live via Zurich's own February 11 IT key",
                        "Basel's 48-hour endowment freeze is lifted immediately and Zurich Behavioral Advisory faces a formal Swiss federal tampering probe",
                        "Dr. Lukas Meier is about to rule on Konrad's admitted pages 1 through 6",
                    ],
                    "falsely_believes": [
                        "Dr. Meier may issue only a mild advisory warning to Konrad given his whistleblowing",
                    ],
                    "hides": [
                        "Her sharp patrician relief hearing her treasurer exhale audibly on the Basel line",
                    ],
                    "must_not_know": [
                        "That Dr. Meier is about to enter a binding two-year Swiss research censure barring Basel from funding Konrad",
                    ],
                    "nested_tom": [
                        "Keller believes Martin Lindqvist thinks his Zurich career just cracked in half",
                    ],
                },
                "npc_martin_lindqvist": {
                    "knows": [
                        "Bern just proved Zurich manually deleted page seventeen in an eleven-minute gap and opened a formal federal tampering investigation",
                        "Dr. Lukas Meier is about to enter a formal ruling on Konrad's admitted pages 1 through 6",
                    ],
                    "falsely_believes": [
                        "Destroying Miriam's Stowe grant via the American Anthropological Review Committee will force Konrad and Miriam into total retreat",
                    ],
                    "hides": [
                        "His hand poised directly over the transmit key for his pre-staged American Anthropological Review Committee contamination referral",
                    ],
                    "must_not_know": [
                        "That Helene Keller will pledge sworn Basel board testimony on Miriam's behalf before leaving Vermont",
                    ],
                    "nested_tom": [
                        "Lindqvist believes Miriam thinks Monday's Appendix C vote keeps her Stowe fieldwork untouchable",
                    ],
                },
                "npc_walter_penn": {
                    "knows": [
                        "Bern authenticated Konrad's own signature on pages 1 through 6 of unconsented baseline conditioning logs",
                        "Dr. Lukas Meier is entering a binding federal ruling on Konrad right now",
                    ],
                    "falsely_believes": [
                        "Placing Alder Ridge's seminar under 72-hour trustee receivership will cleanly contain university liability before Saturday",
                    ],
                    "hides": [
                        "The pre-printed noon fellowship suspension order and Emergency Charter Section 9 receivership notice resting inside his red-tabbed folio",
                    ],
                    "must_not_know": [
                        "That Prof. Gert and the four fellows will refuse to fold quietly under receivership",
                    ],
                    "nested_tom": [
                        "Penn believes Prof. Gert thinks winning page seventeen will make university counsel pack up his binder",
                    ],
                },
            },
            "cause_and_effect": "Konrad admits pages 1-6 openly while Nora, Tobias, and Keller trigger live Bern verification of page seventeen -> Because of that, Dr. Lukas Meier lifts Basel's freeze and opens a federal tampering investigation into Zurich, yet immediately pivots to enter Bern's statutory ruling on Konrad's authenticated pages 1-6.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Taunts Martin Lindqvist emotionally over the speakerphone.",
                    "original_chosen_reaction": "Invokes Swiss Federal Science Foundation statute crisply with her treasurer listening live, letting the verified blue initials on page seventeen destroy Lindqvist cleanly.",
                    "new_light_reframe": "Elevates the tribunal into razor-authentic European institutional drama.",
                    "voice_fingerprint_check": "Statutory patrician command ('listening live from Basel', 'demands live verification', 'three weeks after Basel exited').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Brags about catching Zurich while lecturing Martin.",
                    "original_chosen_reaction": "Delivers two surgical technical sentences pointing Dr. Meier straight at the eleven-minute XML creation header.",
                    "new_light_reframe": "Makes Nora's craft moment devastating precisely because it is stripped of ego.",
                    "voice_fingerprint_check": "Forensic quantitative precision ('XML creation header', 'bundle assembly and digital signing').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet sober clarity watching Basel's medical fellowships come free and Zurich crack—while bracing straight into Dr. Meier's second ruling without looking away.",
                    "whole_life_pressure": "Walter Penn's manicured fingers resting calmly atop his red-tabbed charter binder across the oak.",
                    "sensory_perceptions": {
                        "sight": "Bright frost-glare off the brass speakerphone; Helene Keller's straight relieved shoulders; Walter Penn's watchful gaze shifting directly onto Konrad.",
                        "hearing": "Dr. Lukas Meier's crisp Swiss-German baritone announcing the second ruling.",
                        "touch_and_kinesthetics": "Miriam's forearm steady half an inch from his sleeve beside the oak edge.",
                        "smell": "Polished oak and cold bright morning air.",
                        "taste": "Dry alert stillness.",
                    },
                    "triggered_memories": ["Standing over page one in Zurich knowing someday that ink would demand its exact bill."],
                    "emotions": {"surface_emotion": "unblinking steady poise", "hidden_underlying_emotion": "braced acceptance of whatever Dr. Meier enters next"},
                    "needs": ["Absorb Bern's second ruling cleanly", "Protect Miriam and the seminar from whatever Walter Penn unleashes"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "The Counter-Audit Threshold reaches peak vindication—Basel's medical fellowships are free, yet her fiduciary radar spikes sharply at Dr. Meier's final sentence.",
                    "whole_life_pressure": "Her Basel treasurer is still live on the auxiliary line awaiting the final minute.",
                    "sensory_perceptions": {
                        "sight": "Walter Penn unfastening the brass clip of his red-tabbed folio across the table.",
                        "hearing": "Dr. Meier announcing Basel's freeze is lifted—then pivoting squarely onto Konrad.",
                        "touch_and_kinesthetics": "Cool silver pen steady between her thumb and forefinger.",
                        "smell": "Dry cedar and crisp morning sun.",
                        "taste": "Sharp bittersweet clarity.",
                    },
                    "triggered_memories": ["Signing Konrad's March override thinking she could keep him out of Zurich's reach."],
                    "emotions": {"surface_emotion": "patrician composure", "hidden_underlying_emotion": "cold dread realizing Dr. Meier is about to tie Basel's hands legally"},
                    "needs": ["Hear Bern's exact statutory finding on Konrad", "Protect Basel's charter while honoring what Konrad just gave them"],
                    "intentions": "Listen in dead silence as Dr. Meier delivers ruling two.",
                    "internal_monologue": "Basel is free and Martin is bleeding under federal inquiry. Yet listen to Dr. Meier's tone—he is not letting pages one through six pass with a warning.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Pure earned craft pride seeing her eleven-minute catch blow Martin's defense wide open in Bern.",
                    "whole_life_pressure": "Forty-five minutes left before Prof. Halvorsen's 9:00 AM New Haven clock expires—and she now holds a federal tampering docket number to send him.",
                    "sensory_perceptions": {
                        "sight": "Her printed XML log flat beside the brass speaker; Walter Penn's hand sliding into his red-tabbed binder.",
                        "hearing": "Dr. Meier's clipped announcement indicting Zurich Behavioral Advisory.",
                        "touch_and_kinesthetics": "Warm laptop palmrest humming beneath her wrist.",
                        "smell": "Polished oak and faint dry toner.",
                        "taste": "Crisp electric satisfaction turning suddenly taut.",
                    },
                    "triggered_memories": ["Prof. Halvorsen saying once that clean timestamps outlast every reputation in the room."],
                    "emotions": {"surface_emotion": "razor analytical poise", "hidden_underlying_emotion": "fierce vindication abruptly shadowed by Dr. Meier's second ruling"},
                    "needs": ["Log Bern's tampering docket number for New Haven", "Watch what Penn pulls from that red folio"],
                    "intentions": "Keep her eyes locked on Walter Penn's hands as Dr. Meier speaks.",
                    "internal_monologue": "Got him. Martin's eleven-minute deletion is on Swiss federal record—Halvorsen cannot touch my stipend now. Wait... look at Walter Penn opening that red binder.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "The Tainted-Instrument Standard braced him for this exact second—yet seeing Walter Penn unclip his folio tightens every instinct.",
                    "whole_life_pressure": "His yellow legal pad is already half-filled with Section 9 statutory counter-citations.",
                    "sensory_perceptions": {
                        "sight": "Walter Penn laying two pre-typed sheets face-down beside Prof. Gert's blotter.",
                        "hearing": "Dead silence from Zurich on the audio bridge; Dr. Meier drawing breath in Bern.",
                        "touch_and_kinesthetics": "Pen barrel cold and firm between his knuckles.",
                        "smell": "Old oak and bright frost glare.",
                        "taste": "Dry courtroom adrenaline.",
                    },
                    "triggered_memories": ["Seeing a federal judge split a verdict straight down the middle, punishing both the witness and the defendant."],
                    "emotions": {"surface_emotion": "austere watchful stillness", "hidden_underlying_emotion": "sharp protective dread as Penn prepares to strike"},
                    "needs": ["Record Dr. Meier's exact statutory language verbatim", "Challenge Penn's scope if he overreaches on Section 9"],
                    "intentions": "Take verbatim shorthand notes of Bern's second ruling and Penn's exact charter citations.",
                    "internal_monologue": "Here comes the bill on pages one through six, and Walter Penn already has pre-typed orders sitting face-down on the oak.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce unblinking focus staying inches from Konrad's elbow while tracking Penn's folio.",
                    "whole_life_pressure": "Her phone sits silent face-down beside her clasped leather journal.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm profile beside her; Prof. Gert's gray face darkening as Walter Penn touches his red tabs.",
                        "hearing": "Dr. Meier's uncompromising Swiss cadence.",
                        "touch_and_kinesthetics": "Warm wool of her cardigan steady against her arms.",
                        "smell": "Polished oak and clear winter air.",
                        "taste": "Sharp braced stillness.",
                    },
                    "triggered_memories": ["Konrad telling her last night that whatever title brought him up this mountain might be gone by noon."],
                    "emotions": {"surface_emotion": "steady unblinking solidarity", "hidden_underlying_emotion": "fierce protective anger watching Penn circle the table"},
                    "needs": ["Hold Konrad's line without flinching", "Hear Dr. Meier's exact ruling"],
                    "intentions": "Keep her gaze steady on the brass speaker and Walter Penn.",
                    "internal_monologue": "Basel is free and Martin is under federal inquiry. Now Dr. Meier comes for pages one through six—and Walter Penn is smiling like a man who already drafted the execution.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep veteran alarm realizing Walter Penn intends to turn Bern's ruling against the entire seminar.",
                    "whole_life_pressure": "His knuckles ache softly from the cold October morning.",
                    "sensory_perceptions": {
                        "sight": "Walter Penn's crisp red-tabbed Emergency Charter Section 9 folder resting inches from his own charter binder.",
                        "hearing": "Dr. Meier opening Bern's second ruling.",
                        "touch_and_kinesthetics": "Cool oak armrest beneath his palms.",
                        "smell": "Old bindings and winter glare.",
                        "taste": "Bitter dry resignation turning to steel.",
                    },
                    "triggered_memories": ["Watching trustees in 2019 try to place an independent faculty committee under administrative guardianship."],
                    "emotions": {"surface_emotion": "granite institutional stillness", "hidden_underlying_emotion": "cold fury at Walter Penn using Bern to reach for his seminar"},
                    "needs": ["Keep formal minutes airtight", "Protect his fellows from administrative overreach"],
                    "intentions": "Record every word of Dr. Meier's ruling and brace for Walter Penn's move.",
                    "internal_monologue": "Martin Lindqvist is finished in Bern, yet Walter Penn did not bring that red binder for Martin. Here it comes.",
                },
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Cold institutional risk management—completely indifferent to personal heroism once Swiss federal censure creates legal exposure.",
                    "whole_life_pressure": "University board chair expects his noon status cable before lunchtime.",
                    "sensory_perceptions": {
                        "sight": "Pre-signed suspension and Section 9 receivership drafts resting neatly inside his red-tabbed folio.",
                        "hearing": "Dr. Meier announcing his statutory ruling on Konrad Lindner.",
                        "touch_and_kinesthetics": "Smooth brass folio clasp clicking open beneath his thumb.",
                        "smell": "Polished oak and crisp cologne.",
                        "taste": "Neutral professional calm.",
                    },
                    "triggered_memories": ["Drafting Emergency Charter Section 9's trustee-receivership wording with outside accreditation counsel three years ago."],
                    "emotions": {"surface_emotion": "suave legal detachment", "hidden_underlying_emotion": "cool bureaucratic satisfaction seeing clean statutory grounds arrive"},
                    "needs": ["Execute immediate noon suspension on Konrad", "Lock the seminar under 72-hour trustee receivership cleanly"],
                    "intentions": "Deliver both written orders the instant Dr. Meier pronounces Bern's censure.",
                    "internal_monologue": "Two-year federal censure coming in ten seconds. That triggers Foreign-Sponsorship Article Seven and Emergency Charter Section Nine automatically—no committee vote required.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s38},
        "player_handoff": {
            "active_dilemma": "You just proved page seventeen live—lifting Basel's freeze and triggering a Swiss federal tampering inquiry into Martin Lindqvist—yet Dr. Lukas Meier is now entering Bern's statutory ruling on your admitted pages 1-6 while Walter Penn unclips his red-tabbed Section 9 folio.",
            "prompt": "Holding steady in your chair as Dr. Lukas Meier delivers Bern's verdict on your 2024 signature and Walter Penn slides his orders across the oak, how do you meet the Act II reversal head-on?",
        },
    }
    beats.append((p38, b38))

    # =========================================================================
    # BEAT 39: Wed Oct 21, 2026 - 8:42 AM | Ethics Chamber | "The Price of Ink"
    # THE GENUINELY COSTLY ACT II MAJOR REVERSAL!
    # =========================================================================
    p39 = (
        "Advancing twenty-seven tense minutes through Bern's statutory findings to 8:42 AM without interrupting Dr. "
        "Lukas Meier or pleading for leniency on pages one through six, I sit straight-backed beside Miriam and accept "
        "my own 2024 ink openly on the federal record—watching Dr. Helene Keller's face, Walter Penn's open red-tabbed "
        "folio, and the silent Zurich line as Bern enters its final ruling and the real cost drops across the table."
    )
    s39 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING",
        "",
        "Dead stillness fills the sun-drenched chamber. Dr. Lukas Meier's dry, impartial Swiss-German voice carries across the brass speakerphone with the finality of a closing vault door. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=75,
            changes={
                "atmosphere": "devastating_act_two_reversal_stripping_fellowship_and_seminar_autonomy",
            },
            cause="Bern censures Konrad personally, Penn imposes noon suspension plus 72-hour seminar receivership, and Lindqvist strikes Miriam's Stowe grant",
        ),
        "",
        "DR. LUKAS MEIER (OVER SPEAKER)",
        "Because Mr. Konrad Lindner's authenticated signature sits voluntarily on pages one through six of unconsented baseline conditioning trials, the Swiss Federal Science Foundation hereby enters a formal two-year research censure against Mr. Lindner personally.",
        "Effective immediately, no Swiss-funded institution, including the Basel Foundation, may legally sponsor or disburse fellowship funds on his behalf for twenty-four months. Bern's forty-eight-hour hearing is closed.",
        "",
        "Dr. Helene Keller goes stone-still beside her valise, her hand lowering slowly off her silver pen as Basel's legal constraint snaps shut. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_treasurer_audit_mirror",
            trigger_id="trg_treasurer_audit_mirror",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={
                "activation_status": "expired",
                "intensity_level": "fulfilled_and_retired_at_bern_hearing_close_with_basel_legally_barred_from_funding_konrad",
            },
            cause="Wednesday's Bern hearing closes cleanly, retiring The Counter-Audit Threshold while Basel's charter legally severs Konrad's stipend",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "emotional": "vindicated_patrician_relief -> stark_bound_admiration",
                "social_relational": "legally_barred_from_sponsoring_konrad_for_two_years_despite_basels_survival",
            },
            cause="Bern's two-year censure saves Basel's medical grants while legally tying Keller's hands regarding Konrad",
        ),
        "",
        "Before the Bern bridge even clicks dead, university counsel Walter Penn slides two crisp red-stamped orders flat across the polished oak: one straight toward Konrad, the second square onto Prof. Gert's blotter. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_suspension_order",
            magnitude=100,
            changes={
                "ownership_possession": "npc_walter_penn_served_to_pc_konrad",
                "spatial_location": "ethics_chamber_oak_table",
                "functional_or_digital_state": "formal_suspension_of_konrad_visiting_fellowship_effective_1200_noon_wednesday",
            },
            cause="Walter Penn invokes Foreign-Sponsorship Article 7 upon Bern's censure to suspend Konrad's fellowship at noon",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_receivership_notice",
            magnitude=100,
            changes={
                "ownership_possession": "npc_walter_penn_served_to_npc_prof_gert",
                "spatial_location": "ethics_chamber_prof_gert_blotter",
                "functional_or_digital_state": "emergency_charter_section_9_placing_entire_alder_ridge_seminar_under_72h_trustee_receivership_until_saturday_noon",
            },
            cause="Walter Penn invokes Emergency Charter Section 9 placing the entire Alder Ridge seminar under 72-hour trustee receivership",
        ),
        "",
        "WALTER PENN",
        "Under Foreign-Sponsorship Article Seven, Mr. Lindner, your visiting fellowship at Alder Ridge is formally suspended effective twelve noon today. Turn in your campus keycard at the clerk's desk before lunch.",
        "Second, Professor Gert, because a federally censured behavioral methods analyst conducted informal demonstrations inside your graduate cohort, I am invoking Emergency Charter Section Nine. Effective immediately, the entire Alder Ridge Seminar stands under seventy-two-hour trustee receivership until Saturday noon pending a full campus compliance audit.",
        "",
        "Prof. Gert stands sharply behind his chair, bracing both palms hard against his blotter while Tobias grabs his charter binder. Then, before the Zurich channel finishes disconnecting, Martin Lindqvist's cold, wounded voice cuts razor-clean through the brass speaker one final time. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=75,
            changes={
                "emotional": "granite_institutional_stillness -> cold_defiant_fury",
                "knowledge_gained": "seminar_placed_under_72_hour_trustee_receivership_until_saturday_noon",
            },
            cause="Walter Penn strips Gert's seminar of immediate autonomy under Emergency Charter Section 9",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=100,
            changes={
                "emotional": "steady_unblinking_solidarity -> stunned_electric_outrage",
                "knowledge_gained": "lindqvist_referred_konrads_bern_censure_and_miriam_stowe_grant_to_american_anthropological_review_committee",
            },
            cause="Martin Lindqvist executes a scorched-earth retaliation framing Miriam's Stowe fieldwork as contaminated by Konrad's 2024 trials",
        ),
        "",
        "DR. MARTIN LINDQVIST (OVER SPEAKER)",
        "Wait one moment before you hang up, Vermont. You made Zurich bleed in Bern, Konrad, so let us keep our ledger strictly symmetrical.",
        "Ten minutes ago, Zurich's legal desk formally transmitted your newly entered Swiss federal censure paired with Miriam's Stowe rural-reciprocity grant header to the American Anthropological Review Committee.",
        "They just opened a seventy-two-hour ethics contamination inquiry into whether Miriam's celebrated Vermont fieldwork is an undisclosed derivative of your 2024 conditioning protocols. Enjoy your open daylight, both of you.",
        "",
        "The transatlantic line clicks dead. Across the oak table, Miriam's face goes stark pale as her phone chimes once on the wood, bearing the crisp official crest of the American Anthropological Review Committee. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=100,
            changes={
                "emotional": "unblinking_steady_poise -> stark_devastated_clarity",
                "knowledge_gained": "formally_censured_2_years_suspended_at_noon_seminar_in_72h_receivership_and_miriam_stowe_grant_under_aarc_inquiry",
            },
            cause="Konrad's 2024 compromise triggers a fourfold catastrophe hitting himself, Basel's sponsorship, Gert's seminar, and Miriam's fieldwork",
        ),
    ])

    b39 = {
        "turn_metadata": {
            "beat_id": 39,
            "scene_title": "The Price of Ink",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-21T08:42:00Z",
            "in_world_day_label": "Wednesday, Oct 21, 2026, 8:42 AM",
        },
        "author_simulation": {
            "time_step_duration": "27 minutes",
            "calendar_check": "Advances monotonically +27m from 2026-10-21T08:15:00Z to 2026-10-21T08:42:00Z; immediate devastating climax of Wednesday's Bern tribunal inside the ethics chamber.",
            "why_cut_here": "Cuts on the dead speakerphone click and Miriam's phone chiming with the American Anthropological Review Committee's 72-hour contamination notice—completing a genuinely brutal, four-layered Act II Major Reversal.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Walter Penn wants to sever Konrad and lock down seminar liability immediately; Lindqvist wants Miriam's fieldwork dragged into Konrad's 2024 fallout as scorched-earth retaliation.",
                    "what_if_they_fail": "If the fellows cannot answer both Penn's 72-hour receivership audit and the AARC contamination inquiry by Saturday noon, the seminar loses autonomy and Miriam's doctorate is ruined.",
                    "why_now": "Dr. Lukas Meier just closed Bern's 48-hour tribunal by censuring Konrad personally for pages 1-6.",
                },
                "value_charge_flip": "campaign_standing: partial_triumph -> fourfold_institutional_ruin",
                "active_opposition_and_clock": "Konrad's noon suspension (3h 18m), 72-hour trustee receivership on Alder Ridge Seminar (Saturday noon), and 72-hour AARC ethics contamination inquiry on Miriam's Stowe grant.",
                "someone_behaves_badly": "Martin Lindqvist executes a spiteful scorched-earth retaliation aiming Konrad's fresh Bern censure straight at Miriam's innocent rural fieldwork right before cutting the line.",
            },
            "core_problem": "Winning on page seventeen did not buy Konrad immunity—his authentic 2024 compromise just cost him his fellowship, legally bound Basel's hands, put the entire seminar under trustee receivership, and splashed directly onto Miriam's Stowe thesis.",
            "pressure_and_dilemma": "Konrad's past hubris has now injured the exact person and institution he tried to protect; with zero Swiss patronage and three hours until his keycard is revoked, every relationship and alliance enters its ultimate test.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_treasurer_audit_mirror",
                    "status": "expired_explicitly",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "FULFILLED AND EXPIRED: Wednesday's Bern hearing closed with Basel's medical grants freed and Zurich under federal probe, while Bern's two-year censure legally bars Basel from funding Konrad.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Tobias watches Penn serve both orders without attempting to whitewash Konrad's censure, yet immediately grabs his charter binder to fight Penn's overbroad Section 9 receivership and Lindqvist's AARC smear.",
                },
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam absorbs the shock of her own Stowe fieldwork coming under AARC fire because of Konrad's 2024 ink—her fierce forensic mind instantly locking onto proving her rural data refutes Zurich.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Completely subordinated beneath shock and sharp analytical anger watching Penn seize the seminar and Lindqvist attack Miriam's thesis.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Bern issued a formal two-year research censure against Konrad personally, barring Basel from sponsoring him",
                        "Walter Penn suspended Konrad's fellowship effective noon today and placed the entire Alder Ridge seminar under 72-hour trustee receivership",
                        "Martin Lindqvist transmitted Konrad's Bern censure paired with her Stowe grant header to the American Anthropological Review Committee, opening a 72-hour contamination inquiry",
                    ],
                    "falsely_believes": [
                        "Dr. Helene Keller will leave Vermont without offering any external backing for her AARC defense",
                    ],
                    "hides": [
                        "The cold visceral jolt of realizing her five-year doctorate is now directly on the firing line",
                    ],
                    "must_not_know": [
                        "That Dr. Helene Keller is already preparing a signed Basel board attestation pledging sworn AARC testimony on her behalf",
                    ],
                    "nested_tom": [
                        "Miriam believes Lindqvist thinks attacking her Stowe grant will make her abandon Konrad before noon",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Walter Penn placed the Alder Ridge Seminar under 72-hour Emergency Charter Section 9 trustee receivership until Saturday noon",
                        "Konrad's visiting fellowship ends at noon today",
                        "Miriam's Stowe grant just drew an AARC contamination inquiry triggered by Lindqvist",
                    ],
                    "falsely_believes": [
                        "Walter Penn holds unchallenged trustee backing to keep receivership permanent after Saturday",
                    ],
                    "hides": [
                        "His grim quiet decision to put his own nineteen-year faculty chair on the line beside his fellows before Saturday noon",
                    ],
                    "must_not_know": [
                        "What exact sealed Basel board attestation Helene Keller is about to hand him on the portico",
                    ],
                    "nested_tom": [
                        "Gert believes Penn thinks a 54-year-old ethics chair will surrender his seminar to avoid trustee friction",
                    ],
                },
                "npc_helene_keller": {
                    "knows": [
                        "Basel's three medical fellowships are free and her directorship survived",
                        "Bern's two-year censure legally forbids Basel from sponsoring Konrad",
                        "Lindqvist just aimed a scorched-earth AARC contamination inquiry straight at Miriam's Stowe grant",
                    ],
                    "falsely_believes": [
                        "Konrad will have to leave Vermont entirely once his keycard is turned in at noon",
                    ],
                    "hides": [
                        "Her crisp intention to sign a sworn Basel board attestation clearing Miriam's Stowe data before stepping into her Burlington sedan",
                    ],
                    "must_not_know": [
                        "How Konrad and the fellows plan to defeat Walter Penn's 72-hour campus audit",
                    ],
                    "nested_tom": [
                        "Keller believes Miriam thinks European patrons always vanish the second their own ledger clears",
                    ],
                },
            },
            "cause_and_effect": "Dr. Lukas Meier enters a formal two-year Swiss research censure on Konrad's admitted pages 1-6 -> Because of that, Basel's hands are legally bound, Walter Penn suspends Konrad at noon and imposes 72-hour Section 9 trustee receivership on the entire seminar, and a wounded Martin Lindqvist fires an AARC contamination inquiry straight into Miriam's Stowe fieldwork.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_walter_penn",
                    "obvious_cliche_reaction": "Shouts angrily at Konrad for bringing scandal onto campus.",
                    "original_chosen_reaction": "Slides two crisp pre-stamped red orders across oak in calm corporate precision, invoking Foreign-Sponsorship Article 7 and Emergency Charter Section 9 without raising his voice an octave.",
                    "new_light_reframe": "Makes institutional power feel chillingly real and impervious to rhetoric.",
                    "voice_fingerprint_check": "Corporate-counsel frost ('Foreign-Sponsorship Article Seven', 'turn in your campus keycard', 'seventy-two-hour trustee receivership').",
                },
                {
                    "character_id": "npc_martin_lindqvist",
                    "obvious_cliche_reaction": "Curses furiously at Konrad over the speakerphone after getting caught.",
                    "original_chosen_reaction": "Speaks in icy symmetrical precision, announcing he already linked Konrad's fresh Bern censure to Miriam's Stowe grant before the AARC—turning Konrad's own open daylight into a weapon against the woman beside him.",
                    "new_light_reframe": "Delivers a genuinely heartbreaking, high-intelligence villain counter-stroke worthy of a major Act II reversal.",
                    "voice_fingerprint_check": "Surgical European menace ('strictly symmetrical', 'undisclosed derivative', 'enjoy your open daylight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Brutal clarity absorbing the full human weight of his 2024 compromise: losing his own seat was priced in, watching his ink splash onto Miriam's Stowe fieldwork and Gert's seminar hits to the bone.",
                    "whole_life_pressure": "Three hours and eighteen minutes before noon keycard surrender; seventy-two hours until Saturday receivership and AARC cutoffs.",
                    "sensory_perceptions": {
                        "sight": "Red-stamped noon suspension order square in front of his hands; Miriam's pale face above her chiming phone screen.",
                        "hearing": "The dry click of the dead transatlantic bridge; the single sharp ping of Miriam's AARC email.",
                        "touch_and_kinesthetics": "Cold stiff paper edge of Penn's suspension order under his wrist.",
                        "smell": "Polished oak and cold morning sun.",
                        "taste": "Sharp metallic shock.",
                    },
                    "triggered_memories": ["Miriam saying Saturday morning that her Stowe dairy interviews were the one piece of honest work nobody owned."],
                    "emotions": {"surface_emotion": "stark unmoving gravity", "hidden_underlying_emotion": "searing guilt and fierce protective resolve refusing to let Miriam pay for his 2024 ink"},
                    "needs": ["Step outside with the group before Penn's clerk posts the board notice", "See where Miriam, Gert, Tobias, and Nora stand in the wreckage"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop fuses with fierce protective pride—refusing instantly to let Martin Lindqvist's smear define her work or break her spine.",
                    "whole_life_pressure": "The official AARC email demands an initial institutional response within seventy-two hours.",
                    "sensory_perceptions": {
                        "sight": "Official AARC crest glowing on her phone screen beside Konrad's red-stamped suspension order.",
                        "hearing": "Martin's final smooth phrase fading into silence; Prof. Gert's chair scraping back sharply.",
                        "touch_and_kinesthetics": "Cold glass of her phone steady under her fingertips.",
                        "smell": "Old oak and crisp winter air.",
                        "taste": "Sharp bitter fury.",
                    },
                    "triggered_memories": ["Sitting at a Stowe farmhouse table promising local families their honest words would never be twisted by corporate sponsors."],
                    "emotions": {"surface_emotion": "pale electric stillness", "hidden_underlying_emotion": "fierce unbreakable fury aimed squarely at Martin Lindqvist and Walter Penn"},
                    "needs": ["Read the exact AARC inquiry header outside", "Decide how to fight back with zero institutional armor left"],
                    "intentions": "Step out to the portico with Konrad, Gert, Tobias, and Nora the instant Penn closes his folio.",
                    "internal_monologue": "He actually dragged my Stowe interviews into Konrad's Bern censure just to watch me drop Konrad's hand before noon. Not a chance in hell, Martin.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Nineteen years of fierce academic stewardship colliding head-on with Walter Penn's bureaucratic ambush.",
                    "whole_life_pressure": "Penn's clerk is already waiting outside the oak doors with brass tacks and a bulletin notice.",
                    "sensory_perceptions": {
                        "sight": "Red-stamped Section 9 receivership order square across his blotter; Miriam's pale unblinking face.",
                        "hearing": "Walter Penn snapping his leather folio shut cleanly.",
                        "touch_and_kinesthetics": "Knuckles pressing firm against old oak wood.",
                        "smell": "Dry paper and sharp morning glare.",
                        "taste": "Bitter iron resolve.",
                    },
                    "triggered_memories": ["Standing alone before the 2019 trustees defending a seminar that answered only to evidence."],
                    "emotions": {"surface_emotion": "cold controlled fury", "hidden_underlying_emotion": "fierce protective solidarity with his fellows"},
                    "needs": ["Escort his fellows out to the portico with dignity", "Prepare a counter-audit showing Alder Ridge operated strictly on daylight methods"],
                    "intentions": "Adjourn the chamber cleanly and join the fellows and Keller outside on the granite portico.",
                    "internal_monologue": "Seventy-two hours of trustee receivership, and Lindqvist smears Miriam's fieldwork on his way out the door. Walter Penn is about to learn how stubborn a fifty-four-year-old chair can get.",
                },
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "Counter-Audit Threshold fulfilled cleanly and retired—leaving genuine, unconditioned aristocratic respect for Konrad and fierce disgust at Martin's parting shot against Miriam.",
                    "whole_life_pressure": "Her Burlington livery sedan is idling downstairs for her noon flight back to Zurich.",
                    "sensory_perceptions": {
                        "sight": "Konrad absorbing two-year censure without flinching; Miriam's phone lighting with the AARC seal.",
                        "hearing": "Walter Penn's sleek dismissal of Konrad's noon keycard.",
                        "touch_and_kinesthetics": "Warm ivory stationery waiting inside her calfskin valise.",
                        "smell": "Polished oak and faint cashmere warmth.",
                        "taste": "Sharp cold resolve.",
                    },
                    "triggered_memories": ["Konrad laying page seventeen over her severance draft Monday afternoon without begging for his own seat."],
                    "emotions": {"surface_emotion": "austere controlled gravity", "hidden_underlying_emotion": "cold disgust at Martin's cheap shot against Miriam's fieldwork"},
                    "needs": ["Write and sign a sworn Basel board attestation clearing Miriam's Stowe data before boarding her sedan", "Say farewell to Konrad with honest respect"],
                    "intentions": "Draft a brief signed Basel board attestation in the corridor and deliver it to Prof. Gert and Miriam on the portico before departing.",
                    "internal_monologue": "Bern tied my checkbook for twenty-four months, fine. Bern did not tie my pen regarding Miriam's Stowe fieldwork—and Martin just crossed a line I intend to answer under oath.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Tainted-Instrument Standard locks firmly onto defending the seminar and Miriam against Penn's overreach and Lindqvist's smear.",
                    "whole_life_pressure": "Seventy-two hours until Saturday noon means zero sleep through the end of the week.",
                    "sensory_perceptions": {
                        "sight": "Two red-stamped orders gleaming on the oak; Miriam staring straight down at her AARC notice.",
                        "hearing": "Dead silence across the brass speakerphone.",
                        "touch_and_kinesthetics": "Heavy charter binder gripped solid in his left hand.",
                        "smell": "Old oak and bright frost air.",
                        "taste": "Sharp dry focus.",
                    },
                    "triggered_memories": ["Reading Section 9's narrow evidentiary exception permitting faculty and fellows to compel an open peer audit within seventy-two hours."],
                    "emotions": {"surface_emotion": "hard trial-ready anger", "hidden_underlying_emotion": "fierce refusal to let Walter Penn swallow the seminar or Lindqvist touch Miriam"},
                    "needs": ["Read Penn's exact Section 9 citation", "Coordinate with Nora and Gert outside immediately"],
                    "intentions": "Step outside to the portico beside Gert, Nora, Miriam, and Konrad.",
                    "internal_monologue": "Konrad paid his exact bill for pages one through six. Trying to swallow the whole seminar and smear Miriam's Stowe grant on top of it? Now Walter Penn and Martin Lindqvist have a real fight.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Complete autonomous solidarity—her New Haven stipend is newly shielded by Bern's tampering docket, yet watching Lindqvist hit Miriam's thesis turns her ice-cold.",
                    "whole_life_pressure": "Needs to forward Bern's official Zurich tampering docket number to Prof. Halvorsen within eighteen minutes before nine o'clock.",
                    "sensory_perceptions": {
                        "sight": "Bern's federal tampering docket number shining on her laptop beside Miriam's pale face.",
                        "hearing": "Martin's departing voice cutting dead.",
                        "touch_and_kinesthetics": "Warm aluminum laptop edge tucked briskly under her arm.",
                        "smell": "Dry oak and cold bright morning air.",
                        "taste": "Sharp unsentimental fury.",
                    },
                    "triggered_memories": ["Watching Miriam treat her travel-math warning like gold back on Saturday afternoon."],
                    "emotions": {"surface_emotion": "cold razor focus", "hidden_underlying_emotion": "fierce unexpected loyalty refusing to leave Miriam or Konrad standing alone"},
                    "needs": ["Email Bern's tampering docket straight to Halvorsen in ten seconds", "Join the others outside to plan the 72-hour counter-offensive"],
                    "intentions": "Fire off her federal docket email to New Haven and walk straight onto the portico.",
                    "internal_monologue": "Bern's federal tampering number kills Halvorsen's threat in one email. And Martin actually thought hitting Miriam's Stowe grant would scatter us? He has no idea how angry four cornered scholars can get.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s39},
        "player_handoff": {
            "active_dilemma": "Bern censured you personally for two years (binding Basel's hands), Walter Penn suspended your fellowship at noon and placed the entire Alder Ridge seminar under 72-hour trustee receivership, and Martin Lindqvist triggered an AARC contamination inquiry into Miriam's Stowe fieldwork.",
            "prompt": "Walking out onto the sun-bright granite portico thirty-three minutes later at 9:15 AM—exact forty-eight hours after Monday's bombshell—holding your noon suspension order while Penn's clerk posts the receivership notice behind the glass, how do you face Dr. Keller's departure and Miriam's unblinking gaze?",
        },
    }
    beats.append((p39, b39))

    # =========================================================================
    # BEAT 40: Wed Oct 21, 2026 - 9:15 AM | Admin Portico | "Zero Shield, Open Ground"
    # EXACT 48-HOUR MARK FROM BEAT 28 | ACT II REVERSAL CLIFFHANGER
    # =========================================================================
    p40 = (
        "Walking slowly downstairs thirty-three minutes later at 9:15 AM—exactly forty-eight hours after Martin "
        "Lindqvist dropped Bern Receipt #CH-8841 onto Monday's oak table—I step out onto the crisp frost-lit granite "
        "portico holding Walter Penn's red-stamped noon suspension order while Penn's clerk pins the seventy-two-hour "
        "trustee receivership notice onto the foyer board behind the glass. With zero Swiss patrons left to shield me "
        "and zero clever tricks left in my pocket, I pause beside Prof. Gert, Tobias, Nora, and Miriam as Dr. Helene "
        "Keller stops at the top granite step beside her idling Burlington sedan—and I tell Miriam straight that I "
        "will not ask her to carry the blast radius of my 2024 ink if stepping back from me today is the fastest way "
        "to protect her Stowe fieldwork."
    )
    s40 = "\n".join([
        "EXT. ADMINISTRATION WING PORTICO - MORNING",
        "",
        "Bright cold Wednesday sun melts clear droplets off the granite balustrade above the birch valley. Behind the tall foyer glass, Walter Penn's clerk pins a heavy red-bordered seventy-two-hour trustee receivership notice onto the brass seminar board. Beside her idling black sedan at the foot of the steps, Dr. Helene Keller pauses on the top stone landing and places a crisp, wax-stamped cream envelope squarely into Prof. Gert's palm. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_portico",
            magnitude=50,
            changes={
                "lighting": "bright_cold_wednesday_sun_over_melting_granite_frost",
                "atmosphere": "stripped_open_ground_reckoning_at_exact_48_hour_cutoff",
            },
            cause="Exact forty-eight hours after Beat 28, all principals stand outside in raw morning light facing the Act II wreckage",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_basel_aarc_attestation",
            magnitude=75,
            changes={
                "ownership_possession": "npc_helene_keller_handed_to_npc_prof_gert_and_npc_miriam",
                "spatial_location": "admin_portico_top_granite_step",
                "functional_or_digital_state": "signed_basel_board_attestation_pledging_sworn_aarc_testimony_clearing_miriam_stowe_data",
            },
            cause="Dr. Helene Keller delivers a sworn Basel board attestation clearing Miriam's Stowe fieldwork before departing for Zurich",
        ),
        "",
        "DR. HELENE KELLER",
        "Bern legally tied Basel's checkbook regarding you for twenty-four months, Konrad, and I do not break Swiss federal orders. Yet Bern did not tie my pen regarding Martin's cheap smear.",
        "Inside that envelope is Basel's formal board attestation pledging sworn testimony before the American Anthropological Review Committee proving Miriam's Stowe dataset predates and empirically refutes Zurich's 2024 trials.",
        "Three innocent medical labs in Basel stay open this morning because you paid the honest bill for your own past without flinching. Use those seventy-two hours well, all of you.",
        "",
        "Keller offers Konrad one rare, unhurried incline of her silver head, then descends the granite steps and slips smoothly into the dark sedan as gravel crunches away down the drive. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "location": "departing_burlington_sedan_en_route_zurich",
                "emotional": "stark_bound_admiration -> austere_sovereign_farewell",
            },
            cause="Keller departs Vermont having freed Basel's medical grants and armed Miriam with sworn AARC testimony",
        ),
        "",
        "Nora slips her phone crisp into her wool coat pocket, her expression razor-sharp and entirely stripped of Tuesday's dread. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "admin_portico",
                "emotional": "cold_razor_focus -> hardened_autonomous_solidarity",
                "knowledge_gained": "prof_david_halvorsen_withdrew_stipend_threat_after_receiving_berns_federal_tampering_docket",
            },
            cause="Sending Bern's official Zurich tampering docket forces Prof. Halvorsen in New Haven to back down immediately",
        ),
        "",
        "NORA",
        "Prof. Halvorsen replied in four minutes flat after I forwarded Bern's Zurich tampering docket number. My New Haven stipend is untouched, and I owe nobody on this ridge a favor anymore, which means I am staying through Saturday strictly because Martin Lindqvist tried to rig our denominator twice.",
        "",
        "Prof. Gert tucks Keller's wax-stamped envelope safely inside his tweed coat beside Tobias's charter binder, meeting Konrad's gaze with granite steadiness. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "admin_portico",
                "emotional": "cold_defiant_fury -> resolute_open_ground_stewardship",
            },
            cause="Gert commits his seminar minutes and nineteen-year standing to defeating Section 9 receivership before Saturday noon",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "admin_portico",
                "emotional": "hard_trial_ready_anger -> resolute_constitutional_grit",
            },
            cause="Tobias locks onto Section 9's open-peer-audit provision under The Tainted-Instrument Standard",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_tainted_instrument_rule",
            trigger_id="trg_tainted_instrument_rule",
            targets=["npc_tobias"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "carrying_evidentiary_rigor_into_72_hour_receivership_and_aarc_audit"},
            cause="Tobias carries The Tainted-Instrument Standard cleanly forward into the 72-hour Section 9 and AARC defense",
        ),
        "",
        "PROF. GERT",
        "Tobias just showed me Section Nine's narrow counter-clause: if our fellows open every seminar minute to an independent campus audit before Saturday noon, Walter Penn cannot hold receivership past the weekend.",
        "",
        "Miriam steps one clean pace closer to Konrad on the sunlit granite, refusing to look away from the red-stamped noon suspension order in his hand. Her voice cuts clear, fierce, and wholly sovereign through the cold mountain air. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "admin_portico",
                "emotional": "stunned_electric_outrage -> fierce_unyielding_partnership",
                "trust_in_konrad": "forged_in_open_fire_with_zero_institutional_shield",
            },
            cause="Miriam rejects Konrad's offer to step back from her to spare her Stowe grant, standing beside him openly",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "locked_onto_proving_stowe_reciprocity_defeats_zurich_in_open_daylight"},
            cause="Miriam turns the AARC contamination inquiry into the ultimate public test of honest craft over covert control",
        ),
        "",
        "MIRIAM",
        "Stop offering to walk away to protect me, Konrad. Martin Lindqvist bet everything on the exact idea that watching your 2024 ink splash onto my Stowe thesis would make me drop your hand before noon.",
        "He still thinks fear is the cleanest lever in any room. You have two hours and forty-five minutes before Walter Penn takes your campus keycard, and we have seventy-two hours before receivership swallows this seminar and my fieldwork. No Swiss patrons, no parlor tricks, no armor left: how do we fight from open ground?",
    ])

    b40 = {
        "turn_metadata": {
            "beat_id": 40,
            "scene_title": "Zero Shield, Open Ground",
            "location_id": "loc_admin_portico",
            "in_world_timestamp": "2026-10-21T09:15:00Z",
            "in_world_day_label": "Wednesday, Oct 21, 2026, 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "33 minutes",
            "calendar_check": "Advances monotonically +33m from 2026-10-21T08:42:00Z to 2026-10-21T09:15:00Z—landing cleanly at the exact 48-hour mark from Beat 28 (2026-10-19T09:15:00Z).",
            "why_cut_here": "Cuts on the defining Act II cliffhanger: Keller departs leaving sworn AARC testimony, Nora's New Haven funding clears cleanly, Penn's clerk pins the 72-hour receivership notice behind glass, and Miriam refuses to drop Konrad's hand—challenging him to lead a seventy-two-hour fight from completely open ground.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam, Gert, Tobias, and Nora want an unmasked, armorless strategy from Konrad before his noon keycard surrender to defeat both 72-hour trustee receivership and the AARC contamination inquiry.",
                    "what_if_they_fail": "Walter Penn locks Alder Ridge's seminar permanently under trustee receivership Saturday noon and Lindqvist's AARC inquiry ruins Miriam's Stowe doctorate.",
                    "why_now": "Konrad loses campus access in 2 hours and 45 minutes (noon today) and both 72-hour clocks expire Saturday noon.",
                },
                "value_charge_flip": "fellowship_and_bond: shattered_institutional_armor -> fierce_unconditioned_open_ground_alliance",
                "active_opposition_and_clock": "2h 45m until Konrad's noon keycard revocation; 72 hours until Saturday noon trustee receivership and AARC contamination response cutoffs.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Konrad has lost every Swiss credential, patron, and institutional shield—yet for the first time in the campaign, every person standing beside him on the portico chose to be there with zero tricks, zero leverage, and full knowledge of his worst flaw.",
            "pressure_and_dilemma": "Konrad must figure out how an expelled, federally censured outsider without campus access can help Miriam, Gert, Tobias, and Nora defeat both Walter Penn's receivership audit and Martin Lindqvist's AARC smear in seventy-two hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Locks Miriam's sharp empirical passion onto turning the AARC inquiry into decisive public proof that voluntary rural reciprocity refutes Zurich's covert conditioning.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Carries Tobias's constitutional evidentiary rigor directly into invoking Section 9's open-peer-audit counter-clause ahead of Saturday noon.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains checked as Nora's New Haven stipend clears via Bern's federal docket and she stays through Saturday on sheer autonomous grit.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Dr. Helene Keller delivered a wax-stamped Basel board attestation pledging sworn AARC testimony clearing Miriam's Stowe dataset",
                        "Prof. Halvorsen withdrew his threat to Nora's New Haven stipend upon receiving Bern's Zurich tampering docket",
                        "Konrad's campus keycard expires at noon and both receivership and AARC clocks end Saturday noon",
                    ],
                    "falsely_believes": [
                        "Walter Penn will remain confined to reviewing only campus seminar minutes rather than interrogating off-campus Montpelier witnesses",
                    ],
                    "hides": [
                        "Her quiet fierce joy realizing every person left standing on this granite step chose the room completely free",
                    ],
                    "must_not_know": [
                        "What secondary surprise witness Walter Penn and Martin Lindqvist's American counsel plan to call during Thursday's receivership audit",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks he has become a liability she would be safer without",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Prof. David Halvorsen withdrew his funding threat four minutes after seeing Bern's Zurich tampering docket",
                        "Alder Ridge faces a 72-hour Section 9 receivership audit and Miriam faces an AARC inquiry",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist's American counsel has already fired its last shot with the AARC referral",
                    ],
                    "hides": [
                        "Her genuine fierce satisfaction at choosing to stay through Saturday without owing Konrad a single cent or compact",
                    ],
                    "must_not_know": [
                        "That Walter Penn's receivership auditor plans to scrutinize Friday's archive keycard probation file again",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she might catch the noon train back to New Haven now that her stipend is safe",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Section 9 contains a narrow counter-clause allowing an independent open peer audit before Saturday noon",
                        "Keller delivered Basel's sworn AARC attestation before departing",
                        "Konrad loses campus access at noon today",
                    ],
                    "falsely_believes": [
                        "Opening every seminar minute to an independent audit will proceed cleanly without dredging up Thursday evening's parlor wagers",
                    ],
                    "hides": [
                        "His deep pride in standing beside Prof. Gert, Nora, Miriam, and Konrad on open ground",
                    ],
                    "must_not_know": [
                        "That Walter Penn already requested Thursday's Montpelier coffee and lounge witnesses for the Section 9 inquiry",
                    ],
                    "nested_tom": [
                        "Tobias believes Prof. Gert thinks seventy-two hours is barely enough time to mount an independent campus audit",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Keller handed over Basel's signed AARC board attestation clearing Miriam's Stowe data",
                        "Tobias identified Section 9's open-peer-audit counter-clause",
                        "Konrad's campus keycard must be surrendered at noon",
                    ],
                    "falsely_believes": [
                        "Konrad's departure from campus housing at noon ends Penn's ability to claim Konrad influences the audit",
                    ],
                    "hides": [
                        "His quiet sober pride seeing four brilliant fellows refuse to scatter under trustee receivership",
                    ],
                    "must_not_know": [
                        "That Walter Penn already scheduled an emergency trustee hearing with an outside compliance examiner arriving Thursday morning",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks the seminar faculty will stay silent to protect their winter budgets",
                    ],
                },
            },
            "cause_and_effect": "Keller departs leaving sworn Basel AARC testimony, Nora's New Haven stipend clears cleanly via Bern's tampering docket, and Penn's clerk posts the 72-hour receivership notice -> Because of that, Miriam refuses Konrad's offer to step away from her and challenges him to lead their 72-hour fight from completely open ground before noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Gives a tearful farewell hugging Konrad and Miriam.",
                    "original_chosen_reaction": "Hands Gert a wax-stamped Basel board attestation strictly out of aristocratic honor and disgust at Martin's cheap smear, gives Konrad one crisp incline of her silver head, and leaves in her sedan.",
                    "new_light_reframe": "Gives Keller an unforgettable, sovereign Act II exit worthy of a prestige European patron.",
                    "voice_fingerprint_check": "Crisp patrician restraint ('legally tied Basel's checkbook', 'paid the honest bill', 'use those seventy-two hours well').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Promises dramatically that love conquers all.",
                    "original_chosen_reaction": "Cuts off Konrad's self-sacrificing offer instantly, names Martin's exact psychological bet about fear as a lever, and puts the exact 2h45m and 72h clocks squarely onto open ground.",
                    "new_light_reframe": "Launches Act III / Chunk 5 with electric momentum and zero sentimentality.",
                    "voice_fingerprint_check": "Sharp clear-eyed partnership ('cleanest lever in any room', 'no Swiss patrons, no parlor tricks, no armor left', 'fight from open ground').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Every last trace of Zurich's hollow armor gone—standing in bright cold air realizing authentic chosen solidarity is stronger than any cue he ever designed.",
                    "whole_life_pressure": "Two hours and forty-five minutes left to pack his cottage books and surrender his campus keycard at noon.",
                    "sensory_perceptions": {
                        "sight": "Red-bordered receivership notice gleaming behind the foyer glass; Keller's black sedan curving down the gravel; Miriam's bright steady gaze one step away.",
                        "hearing": "Melting frost dripping softly off granite; gravel fading down the birch slope; Miriam's clear steady voice.",
                        "touch_and_kinesthetics": "Red-stamped noon suspension order crisp in his fingers; crisp winter sunlight warm across his shoulder.",
                        "smell": "Cold wet granite, birch bark, and sharp clean mountain air.",
                        "taste": "Clean cold morning air.",
                    },
                    "triggered_memories": ["Walking into the seminar library six days ago carrying two cups of bespoke coffee thinking subtle control was the sharpest game on earth."],
                    "emotions": {"surface_emotion": "quiet unarmored steel", "hidden_underlying_emotion": "fierce clear gratitude seeing all four of them hold the line freely"},
                    "needs": ["Plan the 72-hour counter-audit and AARC defense before noon", "Decide where to base himself off-campus once Penn takes his keycard"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop aligned cleanly with sovereign courage—turning Lindqvist's AARC attack into the decisive empirical proof of her career.",
                    "whole_life_pressure": "Needs to notify her Stowe dairy-cooperative partners honestly before any AARC clerk contacts them cold.",
                    "sensory_perceptions": {
                        "sight": "Konrad holding Penn's red-stamped noon order without shrinking an inch; bright frost glinting off yellow birches.",
                        "hearing": "Nora's crisp news from New Haven; Gert's low steady voice naming Section Nine's counter-clause.",
                        "touch_and_kinesthetics": "Warm knit sleeves steady over her forearms; solid cold granite under her boots.",
                        "smell": "Crisp melting snow and pine.",
                        "taste": "Clear sharp morning air.",
                    },
                    "triggered_memories": ["Konrad telling her in the attic last night that nobody owns what sits in an honest room."],
                    "emotions": {"surface_emotion": "fierce steady clarity", "hidden_underlying_emotion": "deep unshakeable conviction that they can win on open ground"},
                    "needs": ["Hear Konrad's raw strategic instinct for the next 72 hours", "Coordinate with Gert, Tobias, and Nora before noon"],
                    "intentions": "Wait for Konrad's first open-ground move right here on the sunlit portico.",
                    "internal_monologue": "No Swiss chairs, no hidden levers, no polite shields left. Just five clear minds and seventy-two hours before Saturday noon. Let us show Martin Lindqvist and Walter Penn what open ground looks like.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Completely free of both her old compact and rival envy—operating purely on sharp autonomous pride and craft integrity.",
                    "whole_life_pressure": "Already drafting a clean note to her New Haven landlord confirming her spring stipend is intact.",
                    "sensory_perceptions": {
                        "sight": "Red receivership notice behind the glass doors; Keller's sedan disappearing through yellow birches.",
                        "hearing": "Miriam cutting straight through Konrad's offer to step back.",
                        "touch_and_kinesthetics": "Phone resting warm inside her wool coat pocket.",
                        "smell": "Cold autumn mist rising off damp gravel.",
                        "taste": "Crisp clean air.",
                    },
                    "triggered_memories": ["Sunday night deleting Econometrica's lure and realizing her own work belonged only to her."],
                    "emotions": {"surface_emotion": "dry barbed grit", "hidden_underlying_emotion": "fierce quiet pride standing shoulder to shoulder with Miriam and Tobias"},
                    "needs": ["Help audit the seminar's records cleanly before Saturday", "Watch Martin's AARC smear collapse"],
                    "intentions": "Stay on the portico to lock down their pre-noon tactical plan.",
                    "internal_monologue": "Halvorsen backed down in four minutes flat. My stipend is clean, my slate is mine, and Martin Lindqvist just made the mistake of hitting Miriam's fieldwork while I still have seventy-two hours left on this hill.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Tainted-Instrument Standard locks smoothly onto executing Section 9's open-peer-audit counter-clause without a single procedural shortcut.",
                    "whole_life_pressure": "His constitutional seminar paper deadline is at 5:00 PM today; he will finish it at midnight if needed.",
                    "sensory_perceptions": {
                        "sight": "Penn's clerk pinning the red notice behind the glass; Keller's cream envelope safe inside Gert's coat.",
                        "hearing": "Gert citing Section Nine's open-audit counter-clause.",
                        "touch_and_kinesthetics": "Heavy charter binder warm under his palm.",
                        "smell": "Cold wet stone and dry oak leaves.",
                        "taste": "Sharp focused stillness.",
                    },
                    "triggered_memories": ["Arguing his first moot-court appeal when everyone assumed the lower ruling had closed the door."],
                    "emotions": {"surface_emotion": "resolute legal calm", "hidden_underlying_emotion": "fierce quiet determination to beat Penn on his own charter text"},
                    "needs": ["Draft the formal Section 9 open-audit petition before noon", "Establish a lawful off-campus workroom once Konrad turns in his keycard"],
                    "intentions": "Wait for Konrad's plan and draft the Section 9 notice immediately.",
                    "internal_monologue": "Two hours and forty-five minutes before Konrad hands back his badge, and seventy-two hours to break Penn's receivership cleanly under Section Nine's own text. Let us get to work.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Steadfast institutional honor fully awakened—ready to risk his own chair to keep Alder Ridge governed by open inquiry rather than trustee fear.",
                    "whole_life_pressure": "Needs to call his wife Ruth at ten to warn her he will be working late through Saturday.",
                    "sensory_perceptions": {
                        "sight": "Four steady young faces standing cleanly together in the bright cold sun.",
                        "hearing": "Miriam's quiet challenge hanging crisp over the granite steps.",
                        "touch_and_kinesthetics": "Heavy wax-stamped Basel envelope resting snug against his ribs inside his tweed coat.",
                        "smell": "Melting frost and crisp Vermont pine.",
                        "taste": "Clean brisk air.",
                    },
                    "triggered_memories": ["Taking his chair oath nineteen years ago promising never to trade scholarly independence for donor comfort."],
                    "emotions": {"surface_emotion": "granite quiet resolve", "hidden_underlying_emotion": "deep sober pride in this cohort"},
                    "needs": ["File the formal open-audit request with the faculty senate before noon", "Protect Miriam's AARC response with Basel's sealed attestation"],
                    "intentions": "Back the fellows' 72-hour open-ground plan with his full office until Saturday noon.",
                    "internal_monologue": "Walter Penn put my seminar under receivership expecting everyone to fold by lunch. Look at the four of them standing in this frost—we are not folding a single inch.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s40},
        "player_handoff": {
            "active_dilemma": "At the exact 48-hour cutoff, Basel's medical fellowships are saved and Nora's New Haven funding is secure—yet Bern censured you for two years, Walter Penn revokes your campus keycard at noon and locked the entire seminar under 72-hour trustee receivership, and Lindqvist triggered a 72-hour AARC contamination inquiry into Miriam's Stowe fieldwork.",
            "prompt": "With two hours and forty-five minutes until noon keycard surrender and Miriam refusing to step back from your side, what is your opening move from completely open ground?",
        },
    }
    beats.append((p40, b40))

    return beats


def main() -> None:
    ws_path = OUT_DIR / "world_state.json"
    needs_chunk_3 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 28:
            needs_chunk_3 = False
    if needs_chunk_3:
        print("=== Rebuilding Chunk 3 checkpoint idempotently (beat_count != 28) ===")
        import build_chunk_03
        build_chunk_03.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 28, f"Expected Chunk 3 checkpoint beat_count == 28, got {engine.beat_count}"

    beats = build_beats_29_to_32() + build_beats_33_to_36() + build_beats_37_to_40()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 4, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 4 (Beats 29-40): {engine.title} ===")
    chunk4_visible_words = 0
    chunk4_dialogue_ratios: list[float] = []
    chunk4_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=29):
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
        chunk4_visible_words += clean_words
        chunk4_dialogue_ratios.append(d_ratio)
        chunk4_sc_total += sc_count

    assert engine.beat_count == 40, f"Expected 40 cumulative beats, got {engine.beat_count}"

    # Append crisp ~120-word factual chronicle entry for Chunk 4 (Beats 29-40)
    engine.arc_summaries.append({
        "chunk_index": 4,
        "beat_range": "29-40",
        "time_span": (
            "2026-10-19T09:15:00Z -> 2026-10-21T09:15:00Z (48h 00m exact Bern countdown, including "
            "+29h 10m Mon-Tue and +8h 30m Tue-Wed strategic skips)"
        ),
        "summary": (
            "Under Bern's 48-hour freeze, Konrad confesses co-authoring pages 1-6 of Brunner's 2024 conditioning "
            "logs and holding a hashed 24-page copy showing Martin Lindqvist's page-17 opt-out tampering. Basel's "
            "treasurer locks Exception #1 on trg_basel_glass_ledger; Konrad unlocks all 24 pages, binding Tobias "
            "(trg_tainted_instrument_rule) and Helene Keller (trg_treasurer_audit_mirror) to a live Bern counter-audit "
            "while Miriam locks her door over page 4. After a 29-hour skip, Nora's advisor triggers Exception #2 on "
            "trg_clean_denominator_oath, yet Nora exposes Zurich's 11-minute deletion gap. Konrad signs sworn Bern "
            "filing risking censure, earning an unmasked Tuesday night before an 8.5-hour fade-to-black. Wednesday's "
            "tribunal unfreezes Basel and indicts Zurich, yet censures Konrad two years; Penn suspends him at noon, "
            "places the seminar under 72-hour receivership, and Lindqvist triggers an AARC inquiry into Miriam's grant."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=5,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_05_handoff.md",
    )

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_4_beats": 12,
        "chunk_4_visible_words": chunk4_visible_words,
        "chunk_4_avg_dialogue_ratio": round(sum(chunk4_dialogue_ratios) / len(chunk4_dialogue_ratios), 3),
        "chunk_4_inline_state_changes": chunk4_sc_total,
        "cumulative_visible_words": total_visible_words,
        "cumulative_approx_visible_tokens": sp_info["approx_visible_tokens"],
        "cumulative_words_with_notes": total_words_with_notes,
        "active_or_suppressed_triggers_count": len(active_triggers),
        "active_or_suppressed_trigger_ids": [f"{t.trigger_id} ({t.status})" for t in active_triggers],
        "expired_trigger_ids": [t.trigger_id for t in expired_triggers],
        "qa_items_count": qa_info["total_qa_items"],
        "world_clock_end": engine.clock_iso,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "arc_summary_chunk4_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_04.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(OUT_DIR / "FULL_SCREENPLAY.fountain"),
            "benchmark_qa": str(OUT_DIR / "benchmark_qa.jsonl"),
            "chunk_05_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 4 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
