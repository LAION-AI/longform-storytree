"""Build, validate, fold, and export Chunk 7 - Season 2 Act I: The Boston Export Trial (Beats 65-80)
of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 6 checkpoint (beat_count == 64), rebuilding Chunk 6 first
if world_state.json is absent or not at beat 64.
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


def build_beats_65_to_68() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 65-68 (Episode 1: The Export Desk)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 65: Mon Nov 16, 2026 - 9:15 AM | Montpelier Public Reading Room | "The Public Shelf"
    # =========================================================================
    p65 = (
        "Advancing fifteen days to a sleet-chilled Monday morning on November sixteenth at 9:15 AM inside the "
        "Montpelier Public Reading Room strictly off-campus, I set my lawful community scholar card beside a plain "
        "thermos of openly bought Briggs dark Sumatran coffee and Chapter Two of my unaffiliated monograph, On "
        "Social Gravity and Unrigged Choice. When Prof. Gert wheels two open-methods archive boxes to the oak table "
        "and Nora bursts through the swinging doors straight off the early southbound train beside Tobias carrying "
        "a thick blacked-out Connecticut public-records binder, I lay my fountain pen cleanly across the margin and "
        "ask what New Haven put back on the table once she turned down paragraph seven."
    )
    s65 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Cold rain streaks the tall municipal windows. Prof. Gert sets two gray archive cartons beside Konrad's community scholar card as Nora drops a heavy redaction binder onto oak. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=50,
            changes={
                "lighting": "silver_november_rainlight_over_public_oak_tables",
                "atmosphere": "lawful_off_campus_research_hub_suddenly_jolted_by_boston_expansion",
                "access_security": "municipal_public_archive_wholly_outside_alder_ridge_campus",
            },
            cause="Two weeks after Beat 64, Konrad's off-campus Montpelier workspace becomes the clean staging ground for Season 2",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "quiet_earned_flow_and_chosen_belonging -> alert_grounded_scholarly_vigilance",
            },
            cause="Konrad works lawfully off-campus on Chapter Two while honoring his two-year Bern censure and campus ban completely",
        ),
        "",
        "PROF. GERT",
        "Before Nora flattens the municipal desk, Konrad, I brought box four of the seminar's public open-methods shelf and Ruth's ginger snaps. My knee hates November rain, and the honorary fellow stipend is still a proud zero dollars, yet watching an independent scholar check out real books lawfully beats half the committee meetings I endured for nineteen years. Now let us hear why Tobias ran up the stairs carrying three umbrellas.",
        "",
        "Nora flips the Connecticut public-records binder open to forty consecutive columns of solid black ink. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_elm_city_foia_binder",
            magnitude=75,
            changes={
                "ownership_possession": "npc_nora_laid_open_on_montpelier_reading_table",
                "spatial_location": "montpelier_reading_room_oak_table",
                "functional_or_digital_state": "140_page_connecticut_foia_return_with_all_opt_out_refusal_columns_blacked_out_under_meridian_trade_secret",
            },
            cause="Nora receives Connecticut's Elm City Credit Cooperative FOIA return heavily redacted by Meridian Civic Labs",
        ),
        "",
        "NORA",
        "One hundred and forty pages from Elm City Credit Cooperative, Konrad, and not one unredacted manual opt-out rate anywhere in the margin. Every single denominator column is stamped proprietary trade secret by Meridian Civic Labs in Boston. That is not even the punchline. Remember how we assumed my New Haven advisor, Dr. David Chen, would just freeze me out quietly after I refused his spring postdoc NDA two weeks ago?",
        "Wrong. He called me at seven this morning from Cambridge. Instead of dropping me, David Chen and three senior deans just invited me to Boston tomorrow to interview for the endowed Belmont Policy Fellowship Chair. Three years, joint Cambridge and New Haven faculty track, one hundred and fifteen thousand a year, and full publication rights on every single paper except Annex B covering Meridian's municipal opt-out code.",
        "",
        "Tobias sets a printed airline itinerary and a crisp cream business card beside Konrad's thermos. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "warm_grounded_camaraderie -> sharp_trial_lawyer_alertness",
                "knowledge_gained": "claire_hargrove_of_meridian_civic_labs_landed_in_montpelier_seeking_noon_off_campus_meeting",
            },
            cause="Tobias intercepts Meridian Managing Partner Claire Hargrove's direct Montpelier meeting request",
        ),
        "",
        "TOBIAS",
        "Wait until you read the card, Konrad. Claire Hargrove, Managing Partner and General Counsel of Meridian Civic Labs. Former Massachusetts Assistant Attorney General for consumer utilities, forty-one, spotless regulatory pedigree, zero resemblance to Walter Penn or Martin Lindqvist. She landed in Burlington two hours ago, drove straight to Montpelier, and left word at the cafe across from Briggs Coffee Roasters asking to meet you off-campus at twelve-fifteen.",
        "And Dr. Helene Keller just messaged my clean bar email from Basel asking all four of us to take a private speakerphone wire at eleven-twenty before Hargrove sits down. Whatever Boston wants from your Swiss ledger, they did not wait for winter.",
        "",
        "Nora taps the solid black FOIA column with one dry knuckle. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "sovereign_econometric_command -> taut_electrified_resolve",
                "knowledge_gained": "david_chen_escalated_postdoc_into_endowed_belmont_policy_fellowship_chair_with_annex_b_nda",
            },
            cause="Nora faces a far higher-status temptation from her respected advisor while Meridian's counsel arrives in town",
        ),
        "",
        "NORA",
        "Before anybody panics about my career, no, I am not taking Annex B. Still, David Chen is not a cartoon villain, Konrad. He mentored me for four years, and Claire Hargrove is coming here in fifty-five minutes to argue that their software keeps sixty thousand Boston families warm through winter. So tell me cleanly: what does Basel know that Boston wants to buy before noon?",
    ])

    b65 = {
        "turn_metadata": {
            "beat_id": 65,
            "scene_title": "The Public Shelf",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2026-11-16T09:15:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026, 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "15 days 1 hour",
            "calendar_check": "Advances monotonically +15d 1h from Beat 64 (2026-11-01T08:15:00Z) to Monday, Nov 16, 2026 at 9:15 AM UTC; Konrad remains strictly off-campus at Montpelier Public Reading Room.",
            "why_cut_here": "Cuts cleanly at the Season 2 inciting convergence: Elm City's blacked-out FOIA binder, David Chen's escalated Belmont Policy Chair offer with Annex B, Claire Hargrove's imminent 12:15 PM Montpelier arrival, and Helene Keller's urgent 11:20 AM Basel wire.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Meridian Civic Labs and David Chen want Nora's silence via prestige and Konrad's Swiss lineage neutralized before Boston's utility renewal; Nora, Tobias, and Konrad want the true opt-out denominator in daylight.",
                    "what_if_they_fail": "Meridian sanitizes Lindqvist's Page 17 export code into permanent Massachusetts and Connecticut municipal law under sealed trade secrets.",
                    "why_now": "Helene Keller calls at 11:20 AM and Claire Hargrove sits down across from Briggs Coffee Roasters at 12:15 PM.",
                },
                "value_charge_flip": "winter_calm: quiet_off_campus_craft -> acute_transatlantic_regulatory_pressure",
                "active_opposition_and_clock": "Day 22 of Bern's 90-day restitution audit; 11:20 AM Basel call; 12:15 PM Claire Hargrove meeting; tomorrow's Belmont Chair interview in Boston.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Konrad's quiet off-campus monograph life and Nora's clean FOIA audit collide with an intelligent, non-cartoon Boston consortium offering genuine public-utility benefits wrapped inside a proprietary opt-out NDA.",
            "pressure_and_dilemma": "Refusing David Chen's endowed Belmont Chair carries massive real-world career cost for Nora, while confronting Claire Hargrove risks clashing with a polished former Assistant AG who can credibly frame her code as winter heating relief.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Day 22 of Bern's 90-day restitution audit (~529.75h / 2160h); Dr. Keller has scheduled an urgent 11:20 AM wire after European trustees encountered American commercial pressure.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Primed for maximum load as David Chen upgrades Nora's rejected spring postdoc into the prestigious endowed Belmont Policy Fellowship Chair conditioned on Annex B.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Elm City Credit Cooperative redacted every opt-out refusal column citing Meridian Civic Labs trade secret",
                        "Dr. David Chen invited her to Boston tomorrow for the endowed Belmont Policy Fellowship Chair conditioned on Annex B",
                        "Claire Hargrove requested a 12:15 PM off-campus meeting with Konrad in Montpelier",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove only flew to Vermont because of her Connecticut FOIA request",
                    ],
                    "hides": [
                        "A real sharp pang of grief realizing how much she genuinely wanted to work beside David Chen on honest terms",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove already flew to Basel on Friday offering Helene Keller $1.8M for a sealed licensing release",
                    ],
                    "nested_tom": [
                        "Nora believes David Chen thinks she refused New Haven two weeks ago only because the stipend was too small",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Claire Hargrove is a former Massachusetts Assistant AG with formidable regulatory credentials",
                        "Dr. Helene Keller requested a private speakerphone wire at 11:20 AM before Hargrove arrives",
                    ],
                    "falsely_believes": [
                        "Meridian Civic Labs is mainly worried about negative academic press rather than an active Massachusetts DPU certification deadline",
                    ],
                    "hides": [
                        "Quiet excitement testing his newly cleared Vermont Bar standing against genuine Boston regulatory counsel",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove is carrying a formal Massachusetts defamation and trade-secret preservation letter inside her coat pocket",
                    ],
                    "nested_tom": [
                        "Tobias believes Konrad understands Hargrove is an order of magnitude more disciplined than Walter Penn",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Konrad is lawfully using his Montpelier community scholar card to draft Chapter Two completely off-campus",
                        "Meridian Civic Labs redacted Nora's Connecticut utility and credit opt-out columns",
                    ],
                    "falsely_believes": [
                        "Alder Ridge's own archives will remain comfortably outside Boston's regulatory dispute",
                    ],
                    "hides": [
                        "Dry pride seeing his former fellows operate as full equals without waiting for institutional rescue",
                    ],
                    "must_not_know": [
                        "That Meridian's counsel will soon target Miriam's public AARC Stowe bibliography before Thursday's Massachusetts hearing",
                    ],
                    "nested_tom": [
                        "Gert believes Ruth would approve of Konrad turning dark Sumatran coffee into an honest public chapter",
                    ],
                },
            },
            "cause_and_effect": "Nora refused New Haven's spring NDA postdoc and filed Connecticut FOIA requests after Beat 63 -> Because of that, Dr. David Chen escalates the offer into the endowed Belmont Policy Chair with Annex B while Meridian Managing Partner Claire Hargrove flies to Montpelier and Dr. Helene Keller wires from Basel.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Scoffs loudly that her advisor is corrupt and vows to crush Meridian easily.",
                    "original_chosen_reaction": "Acknowledges plainly that David Chen is a real mentor rather than a cartoon villain and warns the table that Claire Hargrove will present a genuinely persuasive heating-rebate defense.",
                    "new_light_reframe": "Elevates Season 2 immediately into prestige-drama moral complexity where the opponents carry real institutional arguments.",
                    "voice_fingerprint_check": "Crisp empirical candor ('not one unredacted manual opt-out rate', 'not a cartoon villain', 'keeps sixty thousand Boston families warm').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Gives a solemn lecture warning them not to fight Boston corporations.",
                    "original_chosen_reaction": "Cracks a dry joke about his zero-dollar honorary stipend and November rain on his knee while sliding Ruth's ginger snaps beside the archive box.",
                    "new_light_reframe": "Honors his permanent Season 1 pension sacrifice lightly without sentimentality.",
                    "voice_fingerprint_check": "Dry New England warmth ('proud zero dollars', 'Ruth's ginger snaps', 'carrying three umbrellas').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded scholarly clarity replacing old Zurich bravado; immediate recognition that a former Assistant AG coming in person signals a hard regulatory clock.",
                    "whole_life_pressure": "Ink drying cleanly on Chapter Two of On Social Gravity and Unrigged Choice beside his off-campus thermos of Briggs dark Sumatran.",
                    "sensory_perceptions": {
                        "sight": "Forty solid black columns in Nora's Connecticut binder; Claire Hargrove's understated heavy cotton card beside his thermos.",
                        "hearing": "November rain tapping tall municipal panes; Nora naming the Belmont Policy Chair.",
                        "touch_and_kinesthetics": "Cool smooth fountain pen barrel resting beneath his fingertips.",
                        "smell": "Old public-archive cardboard, wet wool, and dark Sumatran coffee.",
                        "taste": "Rich bitter Sumatran roast.",
                    },
                    "triggered_memories": ["Beat 1's rainy seminar library when he first poured dark Sumatran behind Miriam's back; now sitting openly beside a municipal library card."],
                    "emotions": {"surface_emotion": "steady quiet focus", "hidden_underlying_emotion": "measured respect realizing Season 2's adversaries are smarter and cleaner than Lindqvist"},
                    "needs": ["Hear Dr. Helene Keller's 11:20 AM Basel update before Claire Hargrove sits down at 12:15 PM", "Respect Nora's independent econometric judgment completely"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact holding firm beneath genuine lingering respect for her doctoral mentor.",
                    "whole_life_pressure": "Her damp train boots still carry muddy gravel from the 6:15 AM Montpelier platform.",
                    "sensory_perceptions": {
                        "sight": "Black redaction bars swallowing every refusal rate; Konrad's handwritten Chapter Two margin.",
                        "hearing": "Rain drumming outside while Tobias reads Claire Hargrove's resume aloud.",
                        "touch_and_kinesthetics": "Cold stiffness in her fingers from carrying the ten-pound FOIA binder up the hill.",
                        "smell": "Fresh photocopier toner and ginger snaps.",
                        "taste": "Stale train coffee.",
                    },
                    "triggered_memories": ["David Chen staying late in New Haven two winters ago to help her fix a panel-regression proof without asking for co-authorship."],
                    "emotions": {"surface_emotion": "razor dry clarity", "hidden_underlying_emotion": "quiet ache knowing tomorrow in Boston means breaking with a mentor she genuinely respected"},
                    "needs": ["Learn what Basel uncovered before Hargrove sits down", "Audit Meridian's denominator without turning self-righteous"],
                    "intentions": "Walk across to the Montpelier corner cafe at 11:15 AM to take Dr. Keller's speakerphone call with Miriam, Tobias, and Konrad.",
                    "internal_monologue": "A hundred and fifteen thousand and a Cambridge faculty track just to leave Annex B unopened. David knows exactly where my pride used to live, and he has no idea that street is empty now.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Freshly cleared bar pride meeting disciplined appellate caution.",
                    "whole_life_pressure": "His Burlington appellate clerkship writing sample is due Friday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove's understated Boston address embossed cleanly on heavy cotton stock.",
                        "hearing": "Gert's quiet chuckle over his zero-dollar honorary seat.",
                        "touch_and_kinesthetics": "Cold damp umbrella handle resting against his knee.",
                        "smell": "Wet wool and roasted coffee drifting from Konrad's thermos.",
                        "taste": "Clean mint.",
                    },
                    "triggered_memories": ["Reading Claire Hargrove's 2023 Massachusetts utility consumer-protection brief during his second year of law school."],
                    "emotions": {"surface_emotion": "alert courtroom briskness", "hidden_underlying_emotion": "sharp respect realizing Hargrove will never make an amateur error like Walter Penn's Exhibit Nine"},
                    "needs": ["Get Miriam and Konrad onto Helene Keller's 11:20 AM speakerphone wire", "Check Massachusetts DPU public docket filings before noon"],
                    "intentions": "Pull up Massachusetts DPU utility renewal calendars on his laptop while heading to the corner cafe.",
                    "internal_monologue": "Claire Hargrove argued consumer utility briefs before the Massachusetts Supreme Judicial Court. Nobody in this room should underestimate her for five seconds.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet seasoned satisfaction seeing the next generation face adult institutional nuance cleanly.",
                    "whole_life_pressure": "Left knee aching slightly from damp November stairs; promised Ruth he would pick up rye flour before noon.",
                    "sensory_perceptions": {
                        "sight": "Konrad's Montpelier library card sitting openly beside Chapter Two.",
                        "hearing": "Nora explaining Annex B cleanly without theatrics.",
                        "touch_and_kinesthetics": "Warm cardboard edge of the archive box against his palms.",
                        "smell": "Ginger snaps and archival paper.",
                        "taste": "Mild spice.",
                    },
                    "triggered_memories": ["Watching young scholars in the 1990s mistake cleverness for rigor, and noticing none of the three here are making that mistake today."],
                    "emotions": {"surface_emotion": "dry warm amusement", "hidden_underlying_emotion": "sober awareness that Boston utility capital carries a much deeper bench than Alder Ridge's trustees"},
                    "needs": ["Leave the seminar's public archive boxes indexed cleanly for Konrad and Nora", "Remind them to check municipal grant archives as well as FOIA returns"],
                    "intentions": "Help them pack for the 11:20 AM Basel wire and offer to check state public-grant repositories later today.",
                    "internal_monologue": "A former Massachusetts Assistant AG flying north in sleet means one thing: she has a statutory clock ticking in Boston before Friday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Serene unconditioned adult confidence and deep craft absorption in her Stowe fieldwork.",
                    "whole_life_pressure": "Driving down Route 100 from her morning Stowe dairy cooperative interview in light sleet to meet Konrad before 11:20 AM.",
                    "sensory_perceptions": {
                        "sight": "Wet maple trunks lining Route 100; her reinstated Stowe field binder riding safely on the passenger seat.",
                        "hearing": "Windshield wipers ticking steadily against drizzle.",
                        "touch_and_kinesthetics": "Warm steering wheel steady under wool gloves.",
                        "smell": "Cold pine and wet wool.",
                        "taste": "Warm black coffee.",
                    },
                    "triggered_memories": ["Standing beside Konrad at Briggs Coffee Roasters two weeks ago watching the clerk weigh dark Sumatran openly."],
                    "emotions": {"surface_emotion": "calm focused ease", "hidden_underlying_emotion": "bright protective affection heading down to join Konrad for Helene Keller's call"},
                    "needs": ["Reach the Montpelier corner cafe by 11:15 AM without sliding on Route 100 slush"],
                    "intentions": "Park across from Briggs Coffee Roasters and join Konrad, Nora, and Tobias for Basel's 11:20 AM wire.",
                    "internal_monologue": "Two quiet weeks of real fieldwork and honest coffee. Let us hear what Helene Keller found before Boston sits down at our table.",
                    "offscreen_activity": "Miriam finishes her morning Stowe dairy cooperative interviews cleanly and drives south down Route 100 to meet Konrad at the Montpelier cafe at 11:15 AM.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined prosecutorial clarity mixed with genuine pride in Meridian's winter heating rollout.",
                    "whole_life_pressure": "Seventy-two-hour Massachusetts Department of Public Utilities renewal window opens at noon today; her Boston team needs a clean lineage memo.",
                    "sensory_perceptions": {
                        "sight": "Montpelier's brick storefronts gleaming wet across from Briggs Coffee Roasters.",
                        "hearing": "Low hum of her rental sedan's defroster.",
                        "touch_and_kinesthetics": "Crisp linen folder containing Meridian's trade-secret preservation letter steady beside her.",
                        "smell": "Clean wool coat and lemon tea.",
                        "taste": "Plain green tea.",
                    },
                    "triggered_memories": ["Watching a Massachusetts municipal heating rebate collapse in 2021 when low-income opt-in forms went unreturned by eighty percent."],
                    "emotions": {"surface_emotion": "unruffled executive calm", "hidden_underlying_emotion": "cold annoyance at Martin Lindqvist for tainting a genuinely useful civic program with Swiss sloppiness"},
                    "needs": ["Neutralize Konrad's 2024 Swiss hash lineage cleanly without triggering a public panic before Thursday's Massachusetts DPU certification"],
                    "intentions": "Review Tobias's public FOIA letter once more before walking into the Montpelier corner cafe at 12:15 PM sharp.",
                    "internal_monologue": "Basel refused our Friday escrow offer, so the Swiss lawyer has gone puritan. Fine. Let us see whether the censured theorist outside Montpelier understands the difference between academic purity and sixty thousand heated apartments.",
                    "offscreen_activity": "Claire Hargrove reviews Meridian's Massachusetts DPU certification timeline and formal trade-secret notice inside her parked sedan down the block from Briggs Coffee Roasters.",
                },
            ],
        },
        "screenplay_beat": {"script": s65},
        "player_handoff": {
            "active_dilemma": "Meridian Civic Labs blacked out Elm City's opt-out refusal columns, Dr. David Chen upgraded Nora's NDA lure into the endowed Belmont Policy Chair, Claire Hargrove arrives at 12:15 PM, and Dr. Helene Keller wants everyone on speakerphone at 11:20 AM.",
            "prompt": "Walking across to the Montpelier corner cafe with Nora and Tobias to meet Miriam as Dr. Helene Keller's Basel line rings at 11:20 AM, how do you open the conversation with Keller while honoring your Bern censure strictly?",
        },
    }
    beats.append((p65, b65))

    # =========================================================================
    # BEAT 66: Mon Nov 16, 2026 - 11:20 AM | Montpelier Corner Cafe | "The Basel Wire"
    # trg_bern_restitution_ledger FIRES! Beat 18 co-funding callback!
    # =========================================================================
    p66 = (
        "Advancing two hours and five minutes to 11:20 AM inside the back wooden booth of the Montpelier corner cafe "
        "across from Briggs Coffee Roasters, I welcome Miriam straight in from Stowe with a warm mug of plain black "
        "coffee and set my phone face-up between all four of us before answering Dr. Helene Keller's Basel wire on "
        "speaker. Opening plainly without asking Basel for a single favor, title, or dollar, I tell Dr. Keller that "
        "Claire Hargrove of Meridian Civic Labs just landed in Montpelier asking to meet me in fifty-five minutes, "
        "and I ask directly what Meridian tried to settle in Basel on Friday."
    )
    s66 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - LATE MORNING",
        "",
        "Miriam slides into the booth beside Konrad, brushing rain from her wool sleeves as Dr. Helene Keller's crisp voice fills the speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=25,
            changes={
                "lighting": "pale_rainy_late_morning_glare_through_storefront_glass",
                "atmosphere": "taut_pre_noon_transatlantic_briefing_ahead_of_hargrove_arrival",
            },
            cause="Konrad, Miriam, Nora, and Tobias convene in the back booth to take Basel's Day-22 restitution call",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "montpelier_cafe",
                "emotional": "serene_radiant_chosen_partnership -> sharp_attentive_solidarity",
            },
            cause="Miriam arrives straight from Stowe dairy interviews to stand beside Konrad on Basel's wire",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Good morning, all four of you, and thank you for keeping this line strictly uncompensated and informational, Konrad. Bern's compliance monitor logged my call log this morning; zero francs, zero Swiss affiliation before October 2028, no exceptions. Now listen carefully, because Claire Hargrove sat across my walnut desk in Basel Friday afternoon.",
        "She did not arrive waving threats like Martin Lindqvist. She arrived carrying Beat Eighteen's 2021 through 2024 Basel-Zurich co-funding addendum and a one-point-eight-million-dollar restitution escrow draft. Her argument was disturbingly clever: because Basel co-funded Dr. Brunner through 2024, Meridian wants Basel to sign a sealed commercial release certifying that Boston's Beacon Grid utility software derives cleanly from Brunner's baseline rather than Martin's suspended page seventeen. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_restitution_ledger",
            trigger_id="trg_bern_restitution_ledger",
            targets=["npc_helene_keller"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "high_patrician_refusal_releasing_2021_2024_export_ledger_despite_1_8m_escrow_lure",
            },
            cause="Meridian's Claire Hargrove pressed Basel for a $1.8M sealed commercial release citing Beat 18's co-funding addendum, triggering Keller's public-accountability oath",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "emotional": "austere_reckoning_resolve -> steely_unyielding_patrician_command",
                "knowledge_gained": "claire_hargrove_flew_directly_from_basel_to_montpelier_after_refusal",
            },
            cause="Keller refuses Meridian's $1.8M sealed escrow and learns Hargrove immediately pivoted to Konrad in Vermont",
        ),
        "I refused her seal on the spot. Under my public-accountability oath to Bern's ninety-day restitution audit, Basel is releasing our full 2021 through 2024 anti-coercion baseline and American export ledger into open international review within seventy-two hours. Here is the complication you must prepare for before she sits down at twelve-fifteen: federal prosecutor Dr. Lukas Meier warned me at nine AM Swiss time that Martin Lindqvist's tampering deposition may escalate to criminal fraud by Thursday. If Meier slaps a formal grand-jury seal on our files before Thursday noon, Swiss law legally locks my release button.",
        "",
        "Nora sets her pencil flat beside Elm City's blacked-out binder. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "knowledge_gained": "meridian_offered_basel_1_8m_for_sealed_release_and_bern_grand_jury_seal_could_lock_basel_by_thursday",
            },
            cause="Nora connects Meridian's Friday Basel gambit to Thursday's 72-hour regulatory window",
        ),
        "",
        "NORA",
        "Wait a second, Dr. Keller. Seventy-two hours lands squarely on Thursday noon, which is the exact deadline on Tobias's laptop for Massachusetts Department of Public Utilities to certify Meridian's Beacon Grid winter renewal. If Bern's prosecutor seals Basel's export files before Thursday, Claire Hargrove gets automatic silence across the Atlantic without paying one dollar.",
        "",
        "TOBIAS",
        "And that explains why she drove straight to Montpelier on a rainy Monday, Dr. Keller. If Basel refuses to certify Beacon Grid as clean, the only other living signature on Brunner's 2024 Swiss archive who sits on American soil is Konrad. Thank you for the warning, Doctor. We will stay strictly inside your Swiss compliance wall.",
        "",
        "The Basel wire clicks silent. Miriam picks up her warm mug, studying the rainy street toward Briggs Coffee Roasters. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "knowledge_gained": "hargrove_failed_to_buy_basel_release_and_bern_grand_jury_seal_may_block_keller_before_thursday_dpu_deadline",
            },
            cause="Konrad sees Claire Hargrove's full transatlantic strategy before she walks through the door",
        ),
        "",
        "MIRIAM",
        "One point eight million to bury Beat Eighteen's co-funding trail, refused cleanly by Helene Keller, and fifty minutes later Claire Hargrove walks across that crosswalk. I am driving back up to my Stowe lab notes before twelve-fifteen so she cannot drag my grant into her opening pitch, Konrad. Hold your ground cleanly, no parlor games, and do not touch a single off-record offer with a ten-foot pole.",
    ])

    b66 = {
        "turn_metadata": {
            "beat_id": 66,
            "scene_title": "The Basel Wire",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2026-11-16T11:20:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026, 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 5 minutes",
            "calendar_check": "Advances monotonically +2h 5m from 2026-11-16T09:15:00Z to 2026-11-16T11:20:00Z; Miriam arrives from Stowe and joins Konrad, Nora, and Tobias at the Montpelier corner cafe.",
            "why_cut_here": "Cuts cleanly after trg_bern_restitution_ledger fires aloud, linking Beat 18's Basel co-funding addendum directly to Meridian's $1.8M seal offer and planting the ticking Bern grand-jury seal threat (Exception #1) right before Claire Hargrove enters.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Nora need Basel's primary export ledger before Thursday's Massachusetts DPU certification; Dr. Keller wants to honor her restitution oath without violating Bern's criminal grand-jury authority or Konrad's censure.",
                    "what_if_they_fail": "Bern's grand-jury seal accidentally hands Claire Hargrove the exact European silence she tried to buy for $1.8M.",
                    "why_now": "Fifty-five minutes until Claire Hargrove walks into the cafe; 72 hours until Massachusetts DPU's Thursday noon deadline.",
                },
                "value_charge_flip": "basel_leverage: confident_keller_release -> endangered_by_looming_bern_grand_jury_seal",
                "active_opposition_and_clock": "55 minutes until Hargrove's arrival; 72-hour Massachusetts DPU certification clock colliding with Bern prosecutor Dr. Lukas Meier's Thursday grand-jury decision.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Dr. Helene Keller's principled refusal of Meridian's $1.8M sealed settlement could be unintentionally neutralized if Bern's own criminal fraud prosecution seals Basel's records before Thursday noon.",
            "pressure_and_dilemma": "Konrad must confront a former Assistant AG in fifty-five minutes knowing he cannot accept a single dollar or affiliation, cannot rely blindly on Basel's Thursday release, and must keep Miriam's reinstated Stowe grant cleanly insulated.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "firing",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Fires cleanly as Keller refuses Claire Hargrove's $1.8M sealed escrow and orders open publication of 2021-2024 records in 72 hours, while explicitly telegraphing Exception #1 (Dr. Lukas Meier's potential grand-jury seal) and honoring Hard Invariant #1 (zero Konrad funding).",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Locks directly onto Thursday's Massachusetts DPU Beacon Grid deadline as Nora sees how Boston's trade-secret silence mirrors Basel's seal.",
                },
            ],
            "who_knows_what": {
                "npc_helene_keller": {
                    "knows": [
                        "Claire Hargrove offered $1.8M into Basel's restitution escrow citing Beat 18's 2021-2024 co-funding addendum",
                        "Hargrove flew directly to Montpelier to meet Konrad at 12:15 PM",
                        "Dr. Lukas Meier may impose a formal grand-jury seal on Basel's files by Thursday if Lindqvist's probe escalates to criminal fraud",
                    ],
                    "falsely_believes": [
                        "Dr. Meier's prosecution will likely remain civil until at least next week, giving Basel time to publish Thursday",
                    ],
                    "hides": [
                        "Grim respect for Claire Hargrove's legal sharpness compared to Lindqvist's vanity",
                    ],
                    "must_not_know": [
                        "That Meier's Bern grand jury is already moving forty-eight hours faster than expected",
                    ],
                    "nested_tom": [
                        "Keller believes Hargrove thinks Konrad's two-year censure makes him desperate enough to take an off-record American consulting deal",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Meridian tried to pay Basel $1.8M to certify Beacon Grid as cleanly severed from Page 17",
                        "Hargrove is meeting Konrad, Nora, and Tobias at 12:15 PM across from Briggs Coffee Roasters",
                    ],
                    "falsely_believes": [
                        "Leaving the cafe before 12:15 PM will keep her Stowe grant wholly outside Meridian's regulatory radar",
                    ],
                    "hides": [
                        "Quiet steady pride watching Konrad handle a major transatlantic crisis without reaching for a single covert parlor string",
                    ],
                    "must_not_know": [
                        "That Meridian's legal desk is already drafting a polite third-party public-grant archive inquiry targeting her Stowe bibliography",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad sees Hargrove's off-record bait coming from a mile away",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Massachusetts DPU's Beacon Grid winter certification expires at Thursday noon, matching Basel's 72-hour window",
                        "Meridian offered Basel $1.8M for a sealed licensing release on Friday",
                    ],
                    "falsely_believes": [
                        "If Basel publishes on Thursday, Elm City's Connecticut FOIA redactions will immediately collapse",
                    ],
                    "hides": [
                        "Sharp adrenaline realizing her econometric audit just became the hinge of a forty-two-million-dollar Boston utility renewal",
                    ],
                    "must_not_know": [
                        "That Meridian is already preparing a Suffolk Superior Court protective order motion targeting her Connecticut FOIA pages",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias is already mapping Massachusetts public-records statutes in his head",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Claire Hargrove's Thursday DPU deadline explains her Monday trip to Montpelier",
                        "Konrad is the only surviving American-soil co-signer of Brunner's 2024 Swiss archive",
                    ],
                    "falsely_believes": [
                        "Hargrove will mainly attempt persuasion and settlement rather than immediate formal cease-and-desist service",
                    ],
                    "hides": [
                        "Watchful focus protecting Konrad from any inadvertent Bern censure violation",
                    ],
                    "must_not_know": [
                        "That Hargrove already printed a Massachusetts defamation and preservation notice bearing Tobias's name",
                    ],
                    "nested_tom": [
                        "Tobias believes Keller trusts Konrad's word now because he kept every millimeter of his October waiver",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove's Friday $1.8M sealed settlement pitch triggered Dr. Helene Keller's trg_bern_restitution_ledger -> Because of that, Keller vows open publication in 72 hours while warning of Dr. Meier's possible grand-jury seal, exposing Meridian's Thursday Massachusetts DPU deadline fifty-five minutes before Hargrove walks in.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Boasts triumphantly that Basel will expose Meridian tomorrow and offers Konrad secret backchannel help.",
                    "original_chosen_reaction": "Logs the call strictly with Bern's compliance monitor, refuses every financial workaround for Konrad, and honestly flags Exception #1 (Meier's looming criminal seal) as a real institutional risk.",
                    "new_light_reframe": "Keeps Bern's permanent Season 1 boundaries rock-solid while raising genuine legal tension.",
                    "voice_fingerprint_check": "Crisp Swiss patrician discipline ('strictly uncompensated and informational', 'zero francs, zero Swiss affiliation', 'locks my release button').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Demands to stay in the booth and confront Claire Hargrove dramatically.",
                    "original_chosen_reaction": "Steps out deliberately before 12:15 PM to protect her Stowe fieldwork's clean boundary, trusting Konrad completely to face Hargrove without her hovering.",
                    "new_light_reframe": "Shows mature, non-dramatic adult partnership and sharp irony when Meridian later probes her public AARC archive anyway.",
                    "voice_fingerprint_check": "Warm clear-eyed brevity ('drag my grant into her opening pitch', 'no parlor games', 'ten-foot pole').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic recognition seeing how Beat 18's co-funding addendum just mutated into a $1.8M Boston corporate shield.",
                    "whole_life_pressure": "Cold rain fogging the cafe storefront glass; fifty-five minutes to prepare before Claire Hargrove enters.",
                    "sensory_perceptions": {
                        "sight": "Miriam's warm palm resting briefly beside his mug; Tobias's laptop showing the Massachusetts DPU Thursday noon docket.",
                        "hearing": "Helene Keller's calm patrician cadence over the speakerphone; espresso steam hissing at the counter.",
                        "touch_and_kinesthetics": "Warm scarred pine table beneath his forearm.",
                        "smell": "Dark coffee, wet wool, and toasted sourdough.",
                        "taste": "Clean bitter coffee.",
                    },
                    "triggered_memories": ["Beat 18's walnut faculty parlor when Helene Keller first admitted Basel co-funded Brunner through 2024."],
                    "emotions": {"surface_emotion": "composed analytical stillness", "hidden_underlying_emotion": "quiet gratitude watching Miriam protect both her work and their peace with zero drama"},
                    "needs": ["Prepare a clean, censure-compliant counter-position for Claire Hargrove at 12:15 PM", "Verify what public Bern hash receipts already sit outside any Swiss grand-jury seal"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded adult confidence with zero lingering paranoia or active triggers.",
                    "whole_life_pressure": "Three Stowe farm co-op transcripts still waiting on her attic desk before Thursday's seminar colloquium.",
                    "sensory_perceptions": {
                        "sight": "Briggs Coffee Roasters sign bright across the rainy street; Konrad's steady unhurried posture.",
                        "hearing": "Keller naming Beat 18's co-funding addendum cleanly over the wire.",
                        "touch_and_kinesthetics": "Warm ceramic mug heating her rain-chilled fingers.",
                        "smell": "Roasted beans and wet maple leaves blowing in when the door opens.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Sitting in this same rainy town watching Konrad turn down shortcuts cleanly on November 1."],
                    "emotions": {"surface_emotion": "warm wry poise", "hidden_underlying_emotion": "quiet pride seeing how completely Konrad outgrew Zurich's seduction"},
                    "needs": ["Return to her Stowe transcripts cleanly before Hargrove arrives", "Have Konrad back at the cabin tonight for dinner"],
                    "intentions": "Finish her mug, squeeze Konrad's wrist once in plain sight, and drive north before noon.",
                    "internal_monologue": "Claire Hargrove flew from Basel straight to Montpelier thinking a censured scholar will blink at an off-record check. She clearly did not read November first.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact humming with razor-clean empirical focus.",
                    "whole_life_pressure": "Her train ticket back to Boston tomorrow morning sits half-booked in her browser tab.",
                    "sensory_perceptions": {
                        "sight": "Massachusetts DPU Thursday 12:00 PM deadline glowing on Tobias's screen.",
                        "hearing": "Keller warning that a Bern grand-jury seal could lock Basel's files before Thursday.",
                        "touch_and_kinesthetics": "Yellow pencil balanced cool across her knuckles.",
                        "smell": "Wet pavement and espresso.",
                        "taste": "Dry dark tea.",
                    },
                    "triggered_memories": ["Finding Zurich's eleven-minute hash deletion gap in Beat 34 and watching Martin Lindqvist's face change."],
                    "emotions": {"surface_emotion": "taut empirical command", "hidden_underlying_emotion": "cold resolve knowing Basel's release might be sealed before Thursday"},
                    "needs": ["Pin down whether Beacon Grid carries Page 17's exact decay formula before Hargrove leaves this cafe"],
                    "intentions": "Stay in the booth beside Konrad and Tobias to test Claire Hargrove directly at 12:15 PM.",
                    "internal_monologue": "Seventy-two hours to DPU certification, and Bern's prosecutor might accidentally hand Boston the seal for free. That means we cannot wait on Switzerland.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Alert appellate discipline anticipating regulatory counsel tactics.",
                    "whole_life_pressure": "Battery on his laptop sits at twenty-two percent with the wall outlet taken.",
                    "sensory_perceptions": {
                        "sight": "Beacon Grid's public Massachusetts DPU filing number on his screen.",
                        "hearing": "Keller's compliance warning clicking off the line.",
                        "touch_and_kinesthetics": "Warm keyboard resting on his knees.",
                        "smell": "Rain and fresh pastries.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Expungement confirmation from Vermont Bar Ethics Counsel arriving two Saturdays ago."],
                    "emotions": {"surface_emotion": "measured courtroom poise", "hidden_underlying_emotion": "keen vigilance keeping Konrad 100 percent clean of any unlicensed consulting trap"},
                    "needs": ["Record every word Claire Hargrove puts on the table at 12:15 PM", "Verify Massachusetts DPU public-comment intervention deadlines"],
                    "intentions": "Stay seated right beside Konrad and Nora when Claire Hargrove crosses the street.",
                    "internal_monologue": "First rule against a former Assistant AG: listen twice as much as you speak, and never let her reframe a regulatory disclosure duty as a private defamation fight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_helene_keller",
                    "entity_type": "human",
                    "unconscious_effects": "trg_bern_restitution_ledger burning clean and austere; zero temptation left for quiet trustee cover-ups.",
                    "whole_life_pressure": "Basel's treasury board wants an emergency 6:00 PM CET briefing on why she turned down $1.8M in restitution escrow.",
                    "sensory_perceptions": {
                        "sight": "Gray Rhine fog beyond her Basel study windows; Bern's compliance call log stamped on her blotter.",
                        "hearing": "Quiet chime of her desk clock marking 5:25 PM CET.",
                        "touch_and_kinesthetics": "Heavy silver fountain pen cool in her fingers.",
                        "smell": "Old leather bindings and Darjeeling tea.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Dr. Heinrich Brunner walking out of Basel's boardroom in 2024 warning her that polite silence always collects compound interest."],
                    "emotions": {"surface_emotion": "steely patrician composure", "hidden_underlying_emotion": "deep clean relief knowing Basel is finally standing on daylight"},
                    "needs": ["Prepare Basel's 2021-2024 export packets for Thursday publication while monitoring Dr. Lukas Meier's grand-jury calendar"],
                    "intentions": "Call Basel's chief archivist to assemble the unredacted 2021-2024 anti-coercion datasets ahead of Thursday.",
                    "internal_monologue": "One point eight million would have paid every audit fee and left our ledger dirty for another decade. Let Bern rule as it will; Basel does not sell silence twice.",
                    "offscreen_activity": "In Basel, Dr. Helene Keller instructs her chief archivist to compile the primary 2021-2024 anti-coercion and American export records for Thursday open peer review while awaiting Dr. Lukas Meier's criminal-docket notice.",
                },
            ],
        },
        "screenplay_beat": {"script": s66},
        "player_handoff": {
            "active_dilemma": "Helene Keller refused Meridian's $1.8M sealed settlement, yet a looming Bern criminal grand-jury seal could legally freeze Basel's release before Thursday noon's Massachusetts DPU certification deadline; leaving fifty-five minutes before Claire Hargrove walks in.",
            "prompt": "At 12:15 PM as Miriam heads safely back toward Stowe and Claire Hargrove enters the Montpelier corner cafe carrying a crisp linen folder and zero bluster, how do you receive Meridian Civic Labs' Managing Partner across the scarred pine table?",
        },
    }
    beats.append((p66, b66))

    # =========================================================================
    # BEAT 67: Mon Nov 16, 2026 - 12:15 PM | Montpelier Corner Cafe | "The Clean Sanitizer"
    # FRICTION BEAT: Claire Hargrove serves Tobias a chilled preservation notice & tests Konrad's censure
    # =========================================================================
    p67 = (
        "Advancing fifty-five minutes to 12:15 PM after seeing Miriam off cleanly toward Stowe, I remain seated in "
        "the back booth beside Nora and Tobias with my Bern censure order folded visibly beside my closed notebook "
        "and zero theatrical posture as Claire Hargrove crosses from the rainy street carrying two plain paper cups "
        "of hot tea. Greeting her politely by name without shaking on any off-record premise, I listen quietly while "
        "she lays out Meridian Civic Labs' public-utility defense and puts her real Boston offer onto the table."
    )
    s67 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - AFTERNOON",
        "",
        "Claire Hargrove removes her dry trench coat with unhurried ease, slides into the opposite bench, and sets a slim linen folder cleanly beside Tobias's laptop. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=75,
            changes={
                "location": "montpelier_cafe",
                "age": 41,
                "role": "meridian_civic_labs_managing_partner_and_general_counsel",
                "emotional": "unruffled_executive_calm -> disarming_prosecutorial_precision",
                "knowledge_gained": "konrad_nora_and_tobias_already_spoke_with_basel_before_noon",
            },
            cause="Claire Hargrove enters Montpelier with polished composure, reading the table immediately",
        ),
        "",
        "CLAIRE HARGROVE",
        "Mr. Lindner, Ms. Lindholm, Mr. Marsh. Thank you for taking forty minutes out of a wet Monday. Let me save us all an amateur Kabuki dance: I know you already spoke with Dr. Helene Keller forty minutes ago, and I know you think Meridian Civic Labs is Martin Lindqvist in a cleaner Boston suit. I am here because that assumption is going to hurt sixty thousand families in Dorchester and Roxbury who have never heard of Zurich.",
        "Before I joined Meridian, I spent nine years in the Massachusetts Attorney General's utility division watching low-income households freeze through January because active opt-in heating rebate forms only get returned eighteen percent of the time. Beacon Grid flipped that enrollment to automatic opt-out default, and eighty-two percent of eligible households kept their winter discount last season. Martin Lindqvist was an external compliance subcontractor we terminated the morning Bern suspended his license.",
        "",
        "She slides a stamped cream envelope straight across the pine planks to Tobias. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_meridian_preservation_notice",
            magnitude=75,
            changes={
                "ownership_possession": "npc_tobias_served_across_montpelier_cafe_table",
                "spatial_location": "montpelier_cafe_back_booth_table",
                "functional_or_digital_state": "formal_massachusetts_trade_secret_and_defamation_preservation_notice_warning_against_pre_dpu_publication",
            },
            cause="Claire Hargrove serves Tobias a crisp, wholly lawful Massachusetts preservation notice while maintaining cordial poise",
        ),
        "",
        "CLAIRE HARGROVE",
        "That is a standard Massachusetts trade-secret and defamation preservation notice for Mr. Marsh's file, strictly polite, zero bluster. If Ms. Lindholm publishes redacted Elm City fragments accusing Beacon Grid of Swiss coercion seventy-two hours before Thursday's Department of Public Utilities renewal, municipal politicians will panic, freeze our forty-two-million-dollar winter rollout, and ten thousand seniors will lose automatic heating relief before December.",
        "Now here is why I drove three hours north to look you in the eye, Mr. Lindner. Your Bern censure bars Swiss affiliation and Swiss funding until October 2028; it does not bar an independent American civic firm from hiring a confidential outside methodology reviewer through a Delaware audit entity. Spend six weeks verifying that our 2026 Beacon Grid code contains zero Lindqvist friction, let Ms. Lindholm take Dr. Chen's Belmont Chair cleanly tomorrow, and sixty thousand people stay warm without another academic bloodsport.",
        "",
        "Tobias slips the stamped envelope open without flinching, scanning paragraph three. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "emotional": "sharp_trial_lawyer_alertness -> icy_unruffled_litigation_focus",
                "knowledge_gained": "meridian_threatens_defamation_over_pre_dpu_publication_and_offered_konrad_delaware_shell_review",
            },
            cause="Tobias registers both Hargrove's polished legal threat and her quiet attempt to route around Konrad's Bern censure",
        ),
        "",
        "TOBIAS",
        "Very clean prose, Ms. Hargrove. Notice how gracefully you moved from freezing seniors in Roxbury to a Delaware shell retainer that skirts a Swiss federal censure order. You even left out the part where Meridian bills Massachusetts a twelve-percent retention performance bonus on every household that never clicks opt-out. Tell me honestly: if your 2026 Beacon Grid code is already cleanly scrubbed of Martin Lindqvist, why did you offer Basel one point eight million dollars Friday to seal the lineage?",
        "",
        "NORA",
        "And why did Elm City black out every single manual opt-out refusal column in my Connecticut binder? Nobody hides a clean heating rebate behind forty pages of black ink, Ms. Hargrove. Only one thing makes a vendor terrified of showing the denominator.",
    ])

    b67 = {
        "turn_metadata": {
            "beat_id": 67,
            "scene_title": "The Clean Sanitizer",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2026-11-16T12:15:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026, 12:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "55 minutes",
            "calendar_check": "Advances monotonically +55m from 2026-11-16T11:20:00Z to 2026-11-16T12:15:00Z; Miriam departed cleanly toward Stowe before Hargrove arrived.",
            "why_cut_here": "Cuts at maximum institutional tension after Claire Hargrove deploys her strongest moral shield (winter heating rebates), serves a crisp Massachusetts preservation notice, and subtly tests Konrad's Bern censure with a Delaware audit-entity retainer; only for Tobias and Nora to expose the 12% retention performance bonus.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Hargrove wants Konrad neutralized via a Delaware shell review and Nora's pre-DPU publication frozen; Konrad, Nora, and Tobias want proof of whether Beacon Grid still runs Page 17.",
                    "what_if_they_fail": "Hargrove frames their audit as academic sabotage hurting low-income families while locking in Beacon Grid's 72-hour renewal.",
                    "why_now": "Seventy-two hours until Thursday noon's Massachusetts DPU certification.",
                },
                "value_charge_flip": "moral_high_ground: clear_cut_swiss_villainy -> entangled_civic_utility_dilemma",
                "active_opposition_and_clock": "Claire Hargrove's Massachusetts preservation notice + 72-hour DPU certification deadline + tomorrow's Belmont Chair interview.",
                "someone_behaves_badly": "Claire Hargrove weaponizes low-income seniors' winter heating rebates as moral cover while calmly sliding a legal threat across the table and dangling a Delaware shell workaround for Konrad's Swiss censure.",
            },
            "core_problem": "Claire Hargrove is not a cartoonish fraudster: Beacon Grid genuinely raised winter heating enrollment to 82%, yet Meridian also collects a 12% retention bonus and hides its manual opt-out denominator behind trade-secret black ink.",
            "pressure_and_dilemma": "Konrad must refuse the Delaware workaround cleanly without sounding self-righteous, dismantle Hargrove's benign-default shield on rigorous empirical grounds, and pin her to an unavoidable open-lineage standard before she walks out.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Tobias explicitly invokes Hargrove's failed $1.8M Friday Basel offer right across the table, proving Basel's refusal already robbed Meridian of its European rubber stamp.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Hargrove explicitly pairs her truce pitch with David Chen's Belmont Chair offer tomorrow, testing Nora's resolve directly.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Konrad, Nora, and Tobias already spoke with Dr. Helene Keller about Friday's $1.8M Basel offer",
                        "Tobias already uncovered Meridian's 12% municipal retention performance bonus structure",
                    ],
                    "falsely_believes": [
                        "Beacon Grid's 2026 production code was actually scrubbed of Martin Lindqvist's Page 17 friction layer back in April by Dr. David Chen's advisory team",
                    ],
                    "hides": [
                        "Quiet surprise at how thoroughly prepared a Vermont law fellow and an unaffiliated scholar are on Massachusetts utility contracts",
                    ],
                    "must_not_know": [
                        "That Dr. David Chen secretly left Lindqvist's k=0.142 Page 17 module embedded inside Beacon Grid's April production build without telling Meridian's general counsel",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad thinks Meridian is knowingly peddling raw Zurich fraud, whereas she genuinely believes she is protecting a scrubbed American civic program",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Meridian served a formal Massachusetts trade-secret and defamation preservation notice",
                        "Meridian earns a 12% retention performance bonus on households remaining enrolled",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove personally knows Lindqvist's Page 17 friction code is still running inside Beacon Grid",
                    ],
                    "hides": [
                        "Cool satisfaction seeing Hargrove blink for half a heartbeat when he named the twelve-percent retention bonus",
                    ],
                    "must_not_know": [
                        "That Hargrove herself was misled by Dr. David Chen regarding the April 2026 code scrub",
                    ],
                    "nested_tom": [
                        "Tobias believes Hargrove thinks a defamation letter will intimidate a newly cleared Vermont bar candidate",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Hargrove is openly linking Beacon Grid's silence to David Chen's Belmont Chair offer tomorrow",
                        "Beacon Grid raised heating rebate participation from 18% to 82%",
                    ],
                    "falsely_believes": [
                        "Hargrove's refusal to open the denominator proves Hargrove knowingly approved Page 17's opt-out friction",
                    ],
                    "hides": [
                        "Genuine analytical respect for the 18%-to-82% heating enrollment problem, sharpening her determination to separate real civic defaults from covert friction",
                    ],
                    "must_not_know": [
                        "That Meridian's own senior quant Rachel Solis will sit across from her in Boston tomorrow carrying a nagging doubt about a 14% dropout cliff",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad is about to use his own Beat 1 thesis to split benign defaults cleanly apart from Lindqvist's hidden friction wall",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove lost Basel's sealed release on Friday -> Because of that, she arrives in Montpelier blending a real public-utility argument with a Massachusetts preservation notice and a Delaware shell retainer for Konrad, triggering Tobias and Nora's direct challenge on Meridian's 12% retention bonus.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Sneers arrogantly about corporate power and threatens to bankrupt everyone in the cafe.",
                    "original_chosen_reaction": "Brings her own plain paper tea, cites her nine years in the Massachusetts AG utility division with genuine conviction, and frames her preservation notice as protecting Dorchester seniors from winter politics.",
                    "new_light_reframe": "Makes Hargrove a genuinely formidable prestige-TV adversary whose blind spot is institutional hubris rather than cartoon malice.",
                    "voice_fingerprint_check": "Crisp regulatory-attorney cadence ('amateur Kabuki dance', 'Dorchester and Roxbury', 'Delaware audit entity', 'academic bloodsport').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Tears up the preservation notice dramatically on the table.",
                    "original_chosen_reaction": "Reads paragraph three calmly, compliments her prose dryly, and exposes Meridian's 12% municipal retention bonus right beside her $1.8M Basel offer.",
                    "new_light_reframe": "Demonstrates real appellate courtroom poise.",
                    "voice_fingerprint_check": "Dry legal cut ('very clean prose', 'twelve-percent retention performance bonus', 'skirts a Swiss federal censure order').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep thematic clarity recognizing Hargrove's argument as the polished institutional twin of his own Beat 1 social-gravity hubris.",
                    "whole_life_pressure": "His folded Bern censure paper resting right under his palm; zero temptation toward Delaware shortcuts.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove's unblinking eyes across the booth; stamped cream notice open beside Tobias's knuckles.",
                        "hearing": "Rain steady against storefront glass; Hargrove's crisp Boston legal rhythm.",
                        "touch_and_kinesthetics": "Cool smooth paper of his Bern censure fold.",
                        "smell": "Lemon tea, dark roast coffee, and rain.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Beat 1's boast that ninety percent of human rooms bend to social gravity; and Miriam's Beat 58 proof that benign defaults never fear daylight."],
                    "emotions": {"surface_emotion": "austere unhurried calm", "hidden_underlying_emotion": "sharp intellectual focus preparing a clean lineage test Hargrove's pride cannot ignore"},
                    "needs": ["Refuse the Delaware retainer cleanly without posturing", "Bind Claire Hargrove's professional pride to an empirical open-lineage test on Beacon Grid before Thursday noon"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine pride in her former-AG reputation colliding with blind trust in David Chen's April technical sign-off.",
                    "whole_life_pressure": "Her Boston board chair expects confirmation by 3:00 PM that Vermont will stay quiet until Thursday's DPU vote.",
                    "sensory_perceptions": {
                        "sight": "Konrad's Bern censure paper resting visibly on the table without shame; Nora's thick blacked-out Elm City binder.",
                        "hearing": "Tobias naming the exact twelve-percent retention performance bonus.",
                        "touch_and_kinesthetics": "Warm paper tea cup steady in her right palm.",
                        "smell": "Fresh espresso and damp wool.",
                        "taste": "Light lemon tea.",
                    },
                    "triggered_memories": ["Signing off on David Chen's April memo assuring Meridian's board that every line of Zurich's opt-out friction had been replaced by pure American defaults."],
                    "emotions": {"surface_emotion": "polished executive ease", "hidden_underlying_emotion": "tight disciplined irritation seeing how fast Tobias pulled Meridian's municipal fee schedule"},
                    "needs": ["Keep Massachusetts DPU's Thursday certification clean of European scandal", "Gauge whether Konrad actually holds empirical proof or merely Swiss bluster"],
                    "intentions": "Listen intently to Konrad's reply and decide whether to escalate straight to Suffolk Superior Court tonight.",
                    "internal_monologue": "He did not even look at the Delaware retainer. Good, that tells me what kind of man sits across from me. Now let us see if he actually has math on Beacon Grid or just another lecture.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact sharpening her focus onto the exact line between benign default enrollment and hidden opt-out friction.",
                    "whole_life_pressure": "Phone buzzing once inside her jacket pocket with a reminder from David Chen's Boston assistant confirming 10:30 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Hargrove's immaculate trench coat folded cleanly on the bench.",
                        "hearing": "Hargrove invoking Dorchester seniors without blinking.",
                        "touch_and_kinesthetics": "Phone vibrating faintly against her ribs.",
                        "smell": "Lemon tea and coffee.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Reviewing public-utility opt-out papers in graduate seminar where honest defaults dropped manual refusal friction to near zero."],
                    "emotions": {"surface_emotion": "cool cutting poise", "hidden_underlying_emotion": "genuine respect for the real heating problem paired with fierce refusal to hide a vendor's denominator"},
                    "needs": ["Hear Konrad dismantle Hargrove's benign-default shield using Brunner's 2024 Swiss hash numbers"],
                    "intentions": "Slide her Connecticut residual curve summary forward the moment Konrad sets the math on the table.",
                    "internal_monologue": "Automatic heating relief for eighty-two percent of families is real civic work. Which is exactly why hiding the refusal column is unforgivable.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Clean appellate steadiness completely untroubled by polite legal threats.",
                    "whole_life_pressure": "Mentally checking Massachusetts anti-SLAPP statutes against Hargrove's defamation paragraph.",
                    "sensory_perceptions": {
                        "sight": "Meridian's crisp letterhead and Hargrove's neat signature.",
                        "hearing": "Nora slicing straight past the emotional framing to the blacked-out columns.",
                        "touch_and_kinesthetics": "Heavy cotton bond paper crisp between his fingers.",
                        "smell": "Warm coffee and rain.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Drafting a Massachusetts anti-SLAPP seminar memo last spring proving public utility comment filings carry strong statutory privilege."],
                    "emotions": {"surface_emotion": "dry unhurried command", "hidden_underlying_emotion": "alert pleasure matching wits with a real litigator"},
                    "needs": ["Keep Konrad cleanly inside his Swiss censure boundaries while letting him deliver the methodological strike"],
                    "intentions": "Tuck Hargrove's preservation notice calmly into his briefcase and watch her face when Konrad lays out Brunner's 2024 hash.",
                    "internal_monologue": "Massachusetts anti-SLAPP covers public-utility dockets cold. She knows that, which means this letter is a probe, not a wall.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s67},
        "player_handoff": {
            "active_dilemma": "Claire Hargrove framed Beacon Grid as life-saving winter heating relief for 60,000 Boston families, served Tobias a Massachusetts preservation notice, and dangled a Delaware audit-entity retainer to sidestep your Bern censure.",
            "prompt": "Refusing the Delaware workaround flatly without moralizing, how do you dismantle Claire Hargrove's 'benign 90% default' shield using Beat 1's 90/10 thesis and Beat 31's public Swiss hash numbers to pin Meridian's lineage cleanly ahead of Thursday noon?",
        },
    }
    beats.append((p67, b67))

    # =========================================================================
    # BEAT 68: Mon Nov 16, 2026 - 12:42 PM | Montpelier Corner Cafe | "The Lineage Test"
    # PLANT NEW TRIGGER #3: trg_sanitized_lineage_clause (72h clock) on npc_claire_hargrove!
    # =========================================================================
    p68 = (
        "Advancing twenty-seven minutes to 12:42 PM across the scarred cafe pine without raising my voice or touching "
        "her Delaware shell offer, I place my folded Bern censure order flat beside my palm and decline every dime of "
        "Meridian money cleanly, telling Claire Hargrove that I already learned the hard way in Zurich and on October "
        "fifteenth what happens when smart people tell themselves ninety percent of a room bends to benign gravity "
        "so the remaining ten percent does not need daylight. Sliding the already-public Bern hash summary of Dr. "
        "Brunner's 2024 pages beside Nora's Connecticut residual table, I point to the telltale fourteen-percent "
        "manual opt-out cliff that never occurs under honest defaults and only emerges under Lindqvist's page-seventeen "
        "confirmation friction; putting one unavoidable public standard straight onto her former-prosecutor pride: "
        "if Beacon Grid is truly cleanly severed from Zurich, certify its cryptographic lineage openly before Thursday "
        "noon rather than hiding behind trade-secret black ink."
    )
    s68 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - AFTERNOON",
        "",
        "Claire Hargrove looks down at the public Bern hash summary beside Nora's plotted Connecticut curve. Her stillness sharpens into pure legal scrutiny. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sanitized_lineage_clause",
            trigger_id="trg_sanitized_lineage_clause",
            targets=["npc_claire_hargrove"],
            magnitude=100,
            changes={
                "name": "The Sanitized Lineage Clause",
                "activation_status": "active",
                "targets": ["npc_claire_hargrove"],
                "condition": "Whenever Claire Hargrove attempts to market Meridian Civic Labs' municipal opt-out software to a public utility board or regulatory panel as cleanly severed from Martin Lindqvist's suspended Zurich code, the documented cryptographic hash discrepancy between Brunner's 2024 Swiss archive and Beacon Grid's deployed script compels her to either prove independent American derivation on the open record or risk immediate municipal contract suspension.",
                "exceptions": [
                    "Suspended for genuine non-behavioral grid-engineering subcontracts such as billing meters or outage routing containing zero opt-out choice-design parameters",
                    "Does not compel Meridian to breach attorney-client privilege on internal litigation strategy memoranda drafted after November 16, 2026",
                ],
                "hard_invariants": [
                    "Claire retains full sharp strategic agency and may lawfully contest jurisdiction, invoke trade-secret protective orders, or settle municipal renewals without ever becoming a passive puppet",
                    "Cannot be dissolved until Meridian submits Beacon Grid's opt-out module to an independent cryptographic lineage inspection or formally withdraws its Massachusetts utility certification",
                ],
                "intensity_driver": "former_prosecutor_credibility_trapped_by_72h_dpu_certification_honesty_duty",
                "cooldown_or_timer_hours": 72.0,
            },
            cause="Konrad refuses the Delaware retainer and pins Claire Hargrove's former-AG credibility to an open cryptographic lineage proof on Beacon Grid's 14% opt-out cliff ahead of Thursday's 72h DPU deadline",
        ),
        "",
        "CLAIRE HARGROVE",
        "Point taken on the Delaware offer, Mr. Lindner. Clearly your Bern censure actually means something to you, which makes this conversation far more interesting than Friday in Basel. And for the record, I do not dispute your ninety-ten formulation: an honest municipal heating default should let any household opt out cleanly in one click with zero hidden friction.",
        "Which brings us to your fourteen-percent cliff. You are telling me that curve in Ms. Lindholm's Connecticut filing cannot occur without Martin Lindqvist's page-seventeen confirmation delay. My advisory chair Dr. David Chen certified in writing last April that Beacon Grid's production code was scrubbed clean of Zurich before a single Boston household enrolled. I do not sign false utility certifications, Mr. Lindner, and I do not take accusations from a censured Swiss co-author on faith either. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "emotional": "disarming_prosecutorial_precision -> razor_competitive_scrutiny",
                "cognitive_beliefs": "accepts_72h_lineage_duel_while_first_doubting_david_chen_april_scrub_memo",
            },
            cause="Hargrove refuses to flinch yet registers Konrad's 14% curve with genuine prosecutorial suspicion",
        ),
        "You just set a seventy-two-hour lineage test on my Massachusetts Department of Public Utilities filing, and I accept the floor on my own legal terms. I will not hand proprietary client source code to an unsworn academic committee before Thursday. I will use every lawful Massachusetts protective order available to keep municipal heating politics clean while my own quantitative auditor, Rachel Solis, re-verifies our opt-out module line by line.",
        "",
        "She buttons her trench coat smoothly and lifts her slim folder, glancing once at Nora. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "knowledge_gained": "meridian_senior_quant_rachel_solis_will_be_on_site_in_boston_during_belmont_chair_interview_tomorrow",
            },
            cause="Hargrove reveals Rachel Solis's role and confirms tomorrow's Boston confrontation with Dr. David Chen",
        ),
        "",
        "CLAIRE HARGROVE",
        "Dr. Chen moved your Belmont Policy Fellowship interview up to ten-thirty tomorrow morning in Back Bay, Ms. Lindholm, and Rachel Solis will be downstairs in our public atrium with our white paper if you care to argue math with an American statistician instead of Swiss ghosts. Enjoy Montpelier, gentlemen. Thursday at noon, Massachusetts decides whose numbers hold daylight.",
        "",
        "The cafe bell rings cleanly as Hargrove steps back into the rain. Tobias exhales softly, tapping his pen against the preservation envelope. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "alert_grounded_scholarly_vigilance -> taut_respectful_clarity",
                "knowledge_gained": "hargrove_believes_chen_scrubbed_code_in_april_and_rachel_solis_audits_beacon_grid",
            },
            cause="Konrad spots the genuine fracture between Claire Hargrove's belief and Dr. David Chen's April certification",
        ),
        "",
        "TOBIAS",
        "Did you catch that half-second when she named Dr. David Chen's April scrub memo, Konrad? Claire Hargrove actually believes her Boston code is clean. Which means if Page Seventeen is still living inside Beacon Grid, somebody in Cambridge lied to Meridian's own general counsel, and tomorrow morning Nora walks straight into both of them.",
    ])

    b68 = {
        "turn_metadata": {
            "beat_id": 68,
            "scene_title": "The Lineage Test",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2026-11-16T12:42:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026, 12:42 PM",
        },
        "author_simulation": {
            "time_step_duration": "27 minutes",
            "calendar_check": "Advances monotonically +27m from 2026-11-16T12:15:00Z to 2026-11-16T12:42:00Z; exactly 72 hours before Thursday's Massachusetts DPU certification deadline.",
            "why_cut_here": "Cuts cleanly after planting Season 2's first new trigger (trg_sanitized_lineage_clause, 72h clock) on Claire Hargrove and exposing the pivotal character fracture: Hargrove genuinely believes David Chen scrubbed Zurich's code in April, setting up tomorrow's Boston collision with Chen and senior quant Rachel Solis.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Claire Hargrove bound to an unavoidable cryptographic lineage standard before Thursday noon; Hargrove wants to defend Meridian lawfully using protective orders while testing whether Konrad's 14% claim is real.",
                    "what_if_they_fail": "Meridian certifies Beacon Grid unchallenged on Thursday and buries the Page 17 export trail permanently.",
                    "why_now": "72-hour Massachusetts DPU certification clock starts ticking at 12:42 PM; Nora's Belmont Chair interview moved up to 10:30 AM tomorrow in Boston.",
                },
                "value_charge_flip": "hargrove_certainty: confident_corporate_shield -> hairline_doubt_about_david_chen_april_memo",
                "active_opposition_and_clock": "72.0h clock on trg_sanitized_lineage_clause; Hargrove vowing lawful Massachusetts protective orders; David Chen moving Belmont Chair interview to 10:30 AM Tuesday.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Claire Hargrove cannot be defeated by moral lecturing because she genuinely believes she is defending a clean civic heating program; only hard empirical proof of Page 17 inside Beacon Grid can crack her defense.",
            "pressure_and_dilemma": "Tomorrow at 10:30 AM in Boston, Nora faces her mentor Dr. David Chen over the endowed Belmont Chair while Konrad and Tobias must reach senior quant Rachel Solis cleanly without violating Konrad's Swiss censure or Nora's sovereign judgment.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Runs parallel across the Atlantic on the exact same 72-hour Thursday horizon while Dr. Meier weighs a grand-jury seal.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Tightens directly onto tomorrow's 10:30 AM Back Bay Belmont Policy Fellowship interview with Dr. David Chen.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Newly planted (72.0h timer): locks Claire Hargrove's former-AG legal duty against certifying Beacon Grid as 'cleanly severed' if Brunner's 2024 hash discrepancy proves Page 17 remains live, while fully preserving her right to seek trade-secret protective orders.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Konrad flatly rejected a Delaware audit-entity retainer to honor his Bern censure",
                        "Konrad and Nora allege Elm City's 14% opt-out cliff matches Martin Lindqvist's Page 17 confirmation delay",
                    ],
                    "falsely_believes": [
                        "Rachel Solis's internal re-verification will confirm Dr. David Chen's April memo scrubbed Zurich's friction code cleanly",
                    ],
                    "hides": [
                        "First cold prickle of prosecutorial unease about whether David Chen actually checked every subroutine in April",
                    ],
                    "must_not_know": [
                        "That Rachel Solis is already privately disturbed by an unexplained 14% drop-off anomaly in Beacon Grid's overnight logs",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad thinks she is knowingly covering for Lindqvist, and she intends to prove Beacon Grid is clean on Thursday",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Claire Hargrove explicitly cited Dr. David Chen's April written scrub certification",
                        "Rachel Solis is Meridian's quantitative auditor who will be in Boston's public atrium tomorrow",
                    ],
                    "falsely_believes": [
                        "Hargrove will wait until Wednesday to seek any court protective order in Boston",
                    ],
                    "hides": [
                        "Sharp legal excitement spotting the internal fault line between Meridian's General Counsel and its Advisory Chair",
                    ],
                    "must_not_know": [
                        "That Hargrove is already texting her Boston litigation partner from her sedan to draft an expedited Suffolk Superior Court protective order motion",
                    ],
                    "nested_tom": [
                        "Tobias believes Hargrove will turn lethal against David Chen the moment she discovers he lied on an April compliance memo",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "David Chen moved her Belmont Policy Fellowship interview up to 10:30 AM tomorrow in Back Bay",
                        "Rachel Solis will be downstairs in the public atrium with Meridian's methodology white paper",
                    ],
                    "falsely_believes": [
                        "Rachel Solis is simply a loyal corporate spokesperson sent to deflect her Connecticut questions",
                    ],
                    "hides": [
                        "Taut resolve preparing to walk into her former mentor's glass conference room tomorrow completely unbent",
                    ],
                    "must_not_know": [
                        "That Rachel Solis is a first-generation Michigan PhD who values statistical rigor just as fiercely as Nora does",
                    ],
                    "nested_tom": [
                        "Nora believes Hargrove invited her to argue math with Rachel Solis because Hargrove genuinely trusts Rachel's numbers",
                    ],
                },
            },
            "cause_and_effect": "Konrad rejects the Delaware retainer and confronts Claire Hargrove with Beat 1's 90/10 counterweight and Beat 31's 14% Page 17 signature -> Because of that, trg_sanitized_lineage_clause locks onto Hargrove's 72-hour DPU certification duty, exposing the fault line around Dr. David Chen's April scrub memo and setting up tomorrow's Back Bay convergence with Chen and Rachel Solis.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Storms out angrily insisting Meridian is untouchable and refusing to acknowledge Konrad's math.",
                    "original_chosen_reaction": "Grants Konrad's 90/10 premise calmly, refuses to back down on lawful protective orders, and accepts the 72-hour lineage test while quietly ordering her own senior quant to double-check David Chen's April memo.",
                    "new_light_reframe": "Proves Hargrove is a high-integrity realist who becomes twice as dangerous; and far more compelling; because she refuses to be a cartoon villain.",
                    "voice_fingerprint_check": "Sharp legal clarity ('I do not sign false utility certifications', 'argue math with an American statistician instead of Swiss ghosts').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Declares they just won the whole fight because Claire looked worried.",
                    "original_chosen_reaction": "Pinpoints the exact half-second clue: Claire actually believes her code is clean, which means the real fracture lies between Hargrove and Dr. David Chen.",
                    "new_light_reframe": "Turns a corporate monolith into a complex human triangle ahead of Tuesday's Boston trip.",
                    "voice_fingerprint_check": "Trial-lawyer deduction ('half-second when she named Dr. David Chen's April scrub memo', 'somebody in Cambridge lied to Meridian's own general counsel').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clean analytical flow; no appetite for humiliating Hargrove, purely focused on the real fault line inside Meridian.",
                    "whole_life_pressure": "Three-hour rain drive back to Route 12 cabin before snow squalls hit Montpelier; train to Boston leaves at 6:00 AM tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove's raincoat disappearing across the rainy street toward Briggs Coffee Roasters; Nora's plotted residual curve on the table.",
                        "hearing": "The brass cafe bell jingling shut; Tobias naming the fracture between Hargrove and Chen.",
                        "touch_and_kinesthetics": "Warm ceramic mug rim against his thumb.",
                        "smell": "Wet pavement, espresso, and pine air drifting through the cracked door.",
                        "taste": "Plain dark roast.",
                    },
                    "triggered_memories": ["Beat 31's seminar library when Miriam first traced the exact page-17 curve inside his 2024 Swiss notebook."],
                    "emotions": {"surface_emotion": "quiet razor poise", "hidden_underlying_emotion": "deep respect for an opponent who actually meant it when she said she does not sign false certifications"},
                    "needs": ["Regroup at Route 12 tonight with Miriam, Gert, Nora, and Tobias before tomorrow's 6:00 AM Boston train", "Keep zero coaching pressure on Nora before her Belmont Chair meeting"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause locking firmly onto her former-AG refusal to commit regulatory misstatement.",
                    "whole_life_pressure": "Three-hour wet highway drive back to Boston before her 4:30 PM litigation call.",
                    "sensory_perceptions": {
                        "sight": "Rain pooling on Montpelier asphalt; her phone lighting up with two texts from David Chen.",
                        "hearing": "Wind rattling cafe awnings along Main Street.",
                        "touch_and_kinesthetics": "Cold steering wheel inside her parked sedan.",
                        "smell": "Wet wool and car leather.",
                        "taste": "Cooling lemon tea.",
                    },
                    "triggered_memories": ["Standing before the Massachusetts DPU in 2022 prosecuting a gas broker who tried to bury a fee schedule behind a subcontractor's signature."],
                    "emotions": {"surface_emotion": "cool decisive command", "hidden_underlying_emotion": "steely unease preparing to press David Chen and Rachel Solis hard tonight"},
                    "needs": ["File an expedited Suffolk protective order to keep Elm City's fragments off the press before Thursday", "Verify privately whether Rachel Solis finds any Zurich residual inside Beacon Grid"],
                    "intentions": "Call her Boston litigation partner on Bluetooth and ask Rachel Solis to meet her at 7:00 PM tonight.",
                    "internal_monologue": "He did not take the Delaware shell, and his fourteen-percent curve looked far too specific to be a bluff. First I lock Suffolk Superior Court so politics do not burn Beacon Grid; then David Chen answers one blunt question about April.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact humming steadily; zero temptation toward Annex B.",
                    "whole_life_pressure": "The couriered Belmont Policy Fellowship term sheet is waiting back at her Montpelier apartment.",
                    "sensory_perceptions": {
                        "sight": "Konrad's Bern hash summary lying cleanly beside her Connecticut curve.",
                        "hearing": "Tobias mapping the fault line between Hargrove and David Chen.",
                        "touch_and_kinesthetics": "Dry paper edge of her plotted chart under her fingertips.",
                        "smell": "Dark coffee and wet raincoats.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["David Chen smiling in April when she asked where Meridian got its municipal opt-out parameters and brushing the question off as proprietary."],
                    "emotions": {"surface_emotion": "cool steady resolve", "hidden_underlying_emotion": "sudden sickening clarity remembering David's casual April brush-off"},
                    "needs": ["Review the full Belmont Chair term sheet tonight at Route 12", "Face David Chen cleanly at 10:30 AM tomorrow in Back Bay"],
                    "intentions": "Pack the FOIA binder and drive out to Route 12 with Tobias before the snow squalls start.",
                    "internal_monologue": "David brushed off my question about Meridian's opt-out parameters back in April. If he signed a scrub memo to Claire Hargrove without actually stripping Page Seventeen, tomorrow is going to be brutal.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp legal clarity already drafting contingency filings in his mind.",
                    "whole_life_pressure": "Needs to email his Burlington clerkship references before 6:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Hargrove's cream preservation envelope tucked neatly beside his laptop.",
                        "hearing": "Rain thickening into sleet against the storefront panes.",
                        "touch_and_kinesthetics": "Cold draft curling around the booth door.",
                        "smell": "Wet pine and roasted coffee.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Seeing Margaret Hollis turn Walter Penn's own Exhibit Nine back on him in Beat 55."],
                    "emotions": {"surface_emotion": "dry appellate grit", "hidden_underlying_emotion": "quiet excitement heading to Boston tomorrow on a live Massachusetts DPU docket"},
                    "needs": ["Check Massachusetts public-grant archives for Beacon Grid's 2025 initial contract", "Escort Nora cleanly into Back Bay tomorrow morning"],
                    "intentions": "Meet Konrad, Miriam, Nora, and Prof. Gert at the Route 12 cabin at 5:30 PM before the storm rolls in.",
                    "internal_monologue": "Claire Hargrove just promised to protect Beacon Grid with Massachusetts protective orders, which means we need public-domain proof no Suffolk judge can seal.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s68},
        "player_handoff": {
            "active_dilemma": "You pinned Claire Hargrove's former-prosecutor credibility to a 72-hour Massachusetts DPU lineage test (trg_sanitized_lineage_clause), exposing a potential fracture between Hargrove and Dr. David Chen ahead of tomorrow's 10:30 AM Back Bay confrontation with Chen and quant auditor Rachel Solis.",
            "prompt": "Returning to your Route 12 cedar cabin at 5:30 PM as November snow squalls sweep the valley and Nora lays Dr. David Chen's couriered Belmont Policy Fellowship term sheet across the pine table beside Miriam, Tobias, and Prof. Gert, how do you navigate the real moral tension over Dorchester's heating rebates without steering Nora's decision?",
        },
    }
    beats.append((p68, b68))

    return beats


def build_beats_69_to_72() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 69-72 (Episode 2: The Cambridge Bait)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 69: Mon Nov 16, 2026 - 5:30 PM | Route 12 Cabin | "The Second Envelope"
    # FRICTION BEAT: Nora snaps at Tobias over easy martyrdom; Gert presses the heating-rebate reality
    # =========================================================================
    p69 = (
        "Advancing four hours and forty-eight minutes to 5:30 PM inside my Route 12 cedar cabin as early snow squalls "
        "dust the porch steps, I stoke birch in the woodstove and set five stoneware mugs of plain black tea across "
        "the pine planks while Miriam returns from Stowe, Prof. Gert brings a stack of Vermont municipal grant copies "
        "from Montpelier's public shelf, and Nora slits open the couriered crimson-sealed Belmont Policy Fellowship "
        "term sheet beside Tobias. Sitting back cleanly without offering Nora a single nudge, lecture, or persuasion "
        "cue, I ask Prof. Gert and Miriam squarely whether Claire Hargrove's Dorchester heating-rebate numbers deserve "
        "an honest empirical answer before we board the six o'clock train to Boston."
    )
    s69 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - EARLY EVENING",
        "",
        "Snow dusts the cedar eaves outside. Nora lays Dr. David Chen's embossed Belmont Policy Fellowship contract beside Miriam's Stowe binder as birch crackles in the stove. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_belmont_chair_terms",
            magnitude=75,
            changes={
                "ownership_possession": "npc_nora_laid_open_on_cabin_pine_table",
                "spatial_location": "route12_cabin_pine_table",
                "functional_or_digital_state": "three_year_endowed_cambridge_new_haven_chair_115k_stipend_with_annex_b_meridian_denominator_nda",
            },
            cause="Dr. David Chen couriers the formal endowed Belmont Policy Fellowship contract carrying Annex B ahead of Tuesday's interview",
        )
        + " "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_woodstove_amber_against_november_snow_squall",
                "atmosphere": "candid_high_friction_council_over_real_civic_tradeoffs",
            },
            cause="All five gather off-campus to confront both Nora's endowed offer and Claire Hargrove's heating-rebate defense",
        ),
        "",
        "PROF. GERT",
        "Thank you for asking the uncomfortable question out loud, Konrad. Eighty-two percent heating enrollment versus eighteen percent active opt-in is not a parlor trick; that is actual winter warmth for working families in Dorchester. If our only answer tomorrow is academic purity, Claire Hargrove will eat us alive in front of any Massachusetts utility board, and frankly she should.",
        "",
        "TOBIAS",
        "Hold on, Professor. Nobody here wants Dorchester seniors freezing in January. We are saying a vendor charging Massachusetts a twelve-percent retention bonus cannot hide behind low-income families to keep Page Seventeen sealed. Nora, please tell me you are not actually hesitating over Annex B just because David Chen used cream linen stationery.",
        "",
        "Nora sets her stoneware mug down hard enough to rattle the saucer, turning sharp onto Tobias. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "taut_electrified_resolve -> sharp_stung_candor",
            },
            cause="Nora pushes back sharply against Tobias's breezy dismissal of what turning down an endowed Cambridge/New Haven chair actually costs",
        ),
        "",
        "NORA",
        "Easy for a man interviewing for a Burlington appellate clerkship on Friday to joke about cream stationery, Tobias! Read page one before you preach. One hundred and fifteen thousand a year, full senior faculty track across Cambridge and New Haven, and my own advisor went to bat with three deans to build it around my econometrics work. I am still refusing Annex B tomorrow morning, completely on my own rule without one word of coaching from anyone at this table. Just do not pretend walking out of that glass room costs nothing.",
        "",
        "Tobias lowers his pen cleanly, meeting Nora's gaze without defensive bravado. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "icy_unruffled_litigation_focus -> sober_chastened_respect",
            },
            cause="Tobias owns his dismissive tone immediately and respects the real price Nora is paying",
        ),
        "",
        "TOBIAS",
        "Fair hit, Nora. That was cheap of me, and you are right: it costs a fortune. I will shut up and draft the Massachusetts public-interest intervention brief instead.",
        "",
        "Miriam slides her open Stowe dairy-cooperative summary sheet neatly between Prof. Gert's tea and Nora's contract. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "sharp_attentive_solidarity -> luminous_empirical_clarity",
            },
            cause="Miriam brings her reinstated June Stowe open-consent proof directly into Season 2's Dorchester heating dilemma",
        ),
        "",
        "MIRIAM",
        "And here is the empirical answer Prof. Gert asked for. In June, my Stowe dairy co-op tested automatic opt-out enrollment with one-click transparent exit against zero hidden friction. Retention still held at seventy-nine percent, and trust stayed spotless. Claire Hargrove is selling a false choice between warm apartments and hidden code. You do not need Lindqvist's fourteen-percent trap to keep Dorchester warm; you only need it to pad Meridian's twelve-percent vendor bonus.",
        "",
        "PROF. GERT",
        "Now that is an argument a Massachusetts utility examiner will actually write down. Finish your tea, you two, and get Tobias and Nora back to Montpelier before Route Twelve turns into black ice. Tomorrow I am digging through Massachusetts's 2025 open municipal grant archives while you three catch the six o'clock south.",
    ])

    b69 = {
        "turn_metadata": {
            "beat_id": 69,
            "scene_title": "The Second Envelope",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-16T17:30:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026, 5:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 48 minutes",
            "calendar_check": "Advances monotonically +4h 48m from 2026-11-16T12:42:00Z to Monday, Nov 16, 2026 at 5:30 PM UTC; snow squalls arrive outside Route 12 cabin.",
            "why_cut_here": "Cuts cleanly after real adult friction between Nora and Tobias strips away cheap martyrdom, Miriam supplies the empirical Stowe counter-proof answering Gert's Dorchester question, and Gert seeds his Wednesday discovery in Massachusetts's 2025 public municipal grant archives.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Prof. Gert wants an honest civic answer to Hargrove's Dorchester heating numbers; Nora wants Tobias to respect the genuine career cost of refusing the Belmont Chair.",
                    "what_if_they_fail": "They walk into Boston tomorrow sounding like sheltered ivory-tower purists instead of empirical reformers.",
                    "why_now": "Twelve and a half hours before the 6:00 AM train south to Boston.",
                },
                "value_charge_flip": "team_alignment: smug_solidarity -> bruised_honest_adult_clarity",
                "active_opposition_and_clock": "67 hours remaining on trg_sanitized_lineage_clause; 10:30 AM tomorrow Belmont Policy Chair interview in Back Bay.",
                "someone_behaves_badly": "Tobias makes a breezy, slightly condescending crack about Nora hesitating over 'cream linen stationery', prompting Nora to snap back sharply about his Friday appellate clerkship security.",
            },
            "core_problem": "Standing on principle against Annex B carries a $115,000 three-year career cost for Nora while Claire Hargrove's 82% heating-enrollment claim cannot be answered with empty slogans.",
            "pressure_and_dilemma": "Konrad must honor Hard Invariant #1 on trg_open_denominator_compact (zero coaching of Nora) while preparing for tomorrow's Boston corridor where Miriam's Stowe empirical proof is about to become central.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Active in Basel overnight as Keller's archivists compile 2021-2024 export files against Dr. Meier's looming Thursday grand-jury review.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Honored strictly without any coaching from Konrad; Nora explicitly reaffirms she will refuse Annex B tomorrow while insisting her allies acknowledge the real human cost.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~4.8h / 72.0h); Miriam's Stowe 79% transparent-exit proof directly undercuts Hargrove's justification for keeping Beacon Grid's opt-out code behind trade-secret redaction.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": [
                        "Belmont Chair pays $115,000 for three years on a joint Cambridge/New Haven track conditioned on Annex B",
                        "Miriam's Stowe dairy co-op achieved 79% retention under open one-click opt-out with zero hidden friction",
                    ],
                    "falsely_believes": [
                        "David Chen will accept her clean refusal tomorrow as a final, civil parting of ways",
                    ],
                    "hides": [
                        "Deep quiet steadiness after standing up for the reality of her sacrifice without backing down an inch",
                    ],
                    "must_not_know": [
                        "That Meridian's litigation counsel is already filing an emergency Suffolk Superior Court protective order motion tonight targeting Elm City's FOIA files",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias genuinely heard her and will not trivialize her career stakes again",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Her June Stowe co-op open-consent retention figure (79%) empirically refutes Hargrove's claim that heating defaults need hidden friction",
                        "Konrad, Nora, and Tobias are taking the 6:00 AM train to Boston while she stays north for her Stowe colloquium",
                    ],
                    "falsely_believes": [
                        "Her reinstated Stowe archive sits safely out of Boston's legal line of fire",
                    ],
                    "hides": [
                        "Quiet tender wish for one unhurried snowbound evening with Konrad before he boards the six o'clock train",
                    ],
                    "must_not_know": [
                        "That Meridian's Boston legal desk just emailed Alder Ridge's interim Ethics Chair requesting third-party public-grant bibliography records on her Stowe study",
                    ],
                    "nested_tom": [
                        "Miriam believes Prof. Gert spotted the exact public-interest framing a Massachusetts utility board will respect",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Meridian's Beacon Grid pilot began under a 2025 Massachusetts municipal grant before Claire Hargrove joined",
                        "Miriam's Stowe co-op data proves transparent opt-out defaults hold 79% retention",
                    ],
                    "falsely_believes": [
                        "His Tuesday dig through Massachusetts's 2025 public grant archive will probably turn up only routine budget sheets",
                    ],
                    "hides": [
                        "Warm quiet satisfaction watching Nora put Tobias cleanly in his place and seeing Tobias take the correction like a grown lawyer",
                    ],
                    "must_not_know": [
                        "That Massachusetts's 2025 open municipal grant appendix still lists a 'legacy Zurich calibration module' in plain print",
                    ],
                    "nested_tom": [
                        "Gert believes Konrad purposely stayed silent during Nora and Tobias's clash to leave Nora complete ownership of her choice",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Nora's refusal of the Belmont Chair carries genuine, steep personal cost",
                        "Miriam's 79% Stowe figure anchors their Massachusetts DPU public-interest brief",
                    ],
                    "falsely_believes": [
                        "Meridian will wait until Thursday's DPU docket opens before seeking judicial intervention",
                    ],
                    "hides": [
                        "Honest chagrin over his flippant stationery remark",
                    ],
                    "must_not_know": [
                        "That Suffolk Superior Court will hear Meridian's emergency protective-order motion tomorrow afternoon",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora respects him more for apologizing cleanly in one sentence rather than making excuses",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove's Dorchester heating defense raised genuine civic stakes -> Because of that, Prof. Gert demands an honest empirical answer, Nora forces Tobias to acknowledge the real cost of turning down the Belmont Chair, and Miriam supplies her 79% Stowe transparent-exit proof while Gert commits to searching Massachusetts's 2025 public grant archive.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Smiles serenely and says money and prestige mean nothing to her compared to truth.",
                    "original_chosen_reaction": "Rattles her saucer and calls Tobias out sharply for preaching from the safety of a Friday clerkship interview while still refusing Annex B cleanly on her own rule.",
                    "new_light_reframe": "Makes Nora's integrity feel genuinely earned and expensive rather than performative saintliness.",
                    "voice_fingerprint_check": "Sharp unsentimental bite ('joke about cream stationery', 'my own advisor went to bat', 'do not pretend walking out of that glass room costs nothing').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Steps in to soothe Nora and Tobias emotionally like a mediator.",
                    "original_chosen_reaction": "Lets two adults settle their own friction in five seconds, then slides her empirical 79% Stowe co-op table straight across the table to answer Gert's civic challenge.",
                    "new_light_reframe": "Grounds Season 2's moral argument in hard field anthropology rather than speeches.",
                    "voice_fingerprint_check": "Crisp empirical grace ('seventy-nine percent, and trust stayed spotless', 'false choice between warm apartments and hidden code').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, grounded pride seeing every person at his pine table carry real adult honesty without needing him to steer a single syllable.",
                    "whole_life_pressure": "Birch logs settling low in the stove; early snow thickening outside the cabin glass.",
                    "sensory_perceptions": {
                        "sight": "Crimson-sealed Belmont contract beside Miriam's neatly tabulated Stowe sheet; Nora's sharp steady gaze.",
                        "hearing": "Snow tapping cedar eaves; stoneware mug clinking sharply on Nora's saucer.",
                        "touch_and_kinesthetics": "Warm stove heat radiating across his shoulders.",
                        "smell": "Birch smoke, plain black tea, and cold pine.",
                        "taste": "Brisk black tea.",
                    },
                    "triggered_memories": ["Beat 60's cider table in this same room when Nora first vowed to audit the missing denominator."],
                    "emotions": {"surface_emotion": "composed attentive stillness", "hidden_underlying_emotion": "deep belonging watching real colleagues wrestle cleanly with real stakes"},
                    "needs": ["See Gert, Nora, and Tobias safely down Route 12 before black ice sets", "Share one quiet, unhurried winter evening with Miriam before tomorrow's 6:00 AM train"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact fully aligned with her pride, yet refusing to erase the real ache of walking away from David Chen's chair.",
                    "whole_life_pressure": "Her winter coat needs dry gloves before standing on Montpelier's 5:45 AM platform.",
                    "sensory_perceptions": {
                        "sight": "Embossed Cambridge/New Haven crest on page one; Tobias dropping his pen cleanly.",
                        "hearing": "Miriam's calm 79% Stowe figure answering Gert's question.",
                        "touch_and_kinesthetics": "Warm stoneware rim cooling beneath her thumb.",
                        "smell": "Woodsmoke and black tea.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Calling her parents in Minneapolis four years ago when David Chen first accepted her into New Haven."],
                    "emotions": {"surface_emotion": "sharp clear honesty", "hidden_underlying_emotion": "clean relief that Tobias respected her enough not to argue back"},
                    "needs": ["Get six hours of sleep in Montpelier before the 6:00 AM southbound train", "Face David Chen cleanly at 10:30 AM tomorrow"],
                    "intentions": "Fold the Belmont term sheet calmly into her bag and ride back into Montpelier with Tobias and Gert.",
                    "internal_monologue": "Seventy-nine percent retention with zero hidden friction. That number just gave me everything I need to look David Chen in the eye tomorrow.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly free, grounded devotion and scholarly flow; zero active triggers, zero armor.",
                    "whole_life_pressure": "Her Wednesday afternoon Stowe colloquium slides still need two final footnotes.",
                    "sensory_perceptions": {
                        "sight": "Snowflakes swirling bright past the dark panes; Konrad watching quietly without nudging a single voice.",
                        "hearing": "Birch popping warmly inside the stove.",
                        "touch_and_kinesthetics": "Soft wool cardigan sleeves warm around her wrists.",
                        "smell": "Birch wood, black tea, and clean winter snow.",
                        "taste": "Warm tea.",
                    },
                    "triggered_memories": ["Beat 16's windy overlook when she first saw what Konrad looked like when he stopped trying to control a room."],
                    "emotions": {"surface_emotion": "serene lucid focus", "hidden_underlying_emotion": "warm unhurried longing for the cabin to empty so she can hold Konrad before he leaves at dawn"},
                    "needs": ["Finish a quiet dinner beside the woodstove once the others head back into Montpelier"],
                    "intentions": "Wave Prof. Gert, Nora, and Tobias safely down the snowy lane, then close the cedar door against the squall.",
                    "internal_monologue": "Look how quietly he sat back and let Nora own her entire floor. Two months ago he would have tried to steer that clash. Tonight I just want the stove warm and the porch light off.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned institutional instinct already sensing where Massachusetts's 2025 grant trail leads.",
                    "whole_life_pressure": "Route 12 slush will glaze into black ice by 6:30 PM; Ruth made lentil soup.",
                    "sensory_perceptions": {
                        "sight": "Miriam's clean Stowe table resting beside Nora's embossed contract.",
                        "hearing": "Wind rising through the pines outside.",
                        "touch_and_kinesthetics": "Stiff left knee warming slightly near the stove.",
                        "smell": "Birch smoke and ginger snaps.",
                        "taste": "Hot black tea.",
                    },
                    "triggered_memories": ["Auditing state utility grant appendices in 2011 when vendors forgot their original application PDFs remained permanently public."],
                    "emotions": {"surface_emotion": "dry genial shrewdness", "hidden_underlying_emotion": "quiet pride seeing four scholars operate at full adult height"},
                    "needs": ["Get Nora and Tobias back to Montpelier safely before black ice sets", "Pull Massachusetts's 2025 Beacon Grid grant PDF tomorrow morning"],
                    "intentions": "Collect his wool scarf and herd Tobias and Nora out toward the gravel drive.",
                    "internal_monologue": "Vendors always redact the 2026 audit and forget the 2025 grant application sitting in plain sight on a state server. Let us check tomorrow at nine.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Humbled appellate focus channeling embarrassment straight into rigorous drafting.",
                    "whole_life_pressure": "Needs to verify Massachusetts DPU electronic filing credentials tonight before midnight.",
                    "sensory_perceptions": {
                        "sight": "Nora's unapologetic clear gaze; Miriam's neat 79% Stowe column.",
                        "hearing": "Gert reminding them about Route 12 black ice.",
                        "touch_and_kinesthetics": "Warm mug cooling between his hands.",
                        "smell": "Birch smoke and wet wool.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Feeling his own pulse drop when Vermont Bar counsel opened a file on him four weeks ago; knowing exactly what real career fear feels like."],
                    "emotions": {"surface_emotion": "clean accountable calm", "hidden_underlying_emotion": "quiet gratitude that Nora called him out directly instead of letting resentment fester"},
                    "needs": ["Draft the DPU public-interest intervention brief cleanly tonight", "Meet Konrad and Nora at Montpelier station at 5:50 AM"],
                    "intentions": "Zip his satchel, offer Nora a quiet appreciative nod, and drive carefully behind Prof. Gert into town.",
                    "internal_monologue": "Good catch, Nora. Never minimize the bill someone else is paying just because your own bar file happens to be clean this month.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s69},
        "player_handoff": {
            "active_dilemma": "After honest friction strips away easy slogans and Miriam's 79% Stowe open-consent figure answers Prof. Gert's Dorchester challenge, Gert, Nora, and Tobias depart ahead of black ice; leaving you and Miriam one quiet snowbound evening before your 6:00 AM train to Boston.",
            "prompt": "At 9:15 PM beside the warm woodstove with snow falling softly past the cedar panes and your creased Beat 3/16 index card resting beside Chapter Two of your manuscript, how do you meet Miriam on wholly unguarded terms before tomorrow's Boston collision?",
        },
    }
    beats.append((p69, b69))

    # =========================================================================
    # BEAT 70: Mon Nov 16, 2026 - 9:15 PM | Route 12 Cabin | "Ten Percent in Winter"
    # INTIMACY SEQUENCE #1 PART A: 50% Non-Graphic Soft-Erotic Literary Prose (Consensual Adult Parity)
    # =========================================================================
    p70 = (
        "Advancing three hours and forty-five minutes to 9:15 PM after snow quiets the pines along Route 12 and the "
        "dinner plates sit washed beside the sink, I close Chapter Two of my manuscript next to our creased white "
        "index card from the overlook and draw the wool throw closer to the amber glow of the woodstove. Sitting beside "
        "Miriam on the rug without checking my phone, Boston dockets, or tomorrow's train schedule, I tell her quietly "
        "that watching her put seventy-nine percent across that table tonight reminded me why unrigged work beats "
        "every parlor game I ever knew; and lifting my fingers softly along her jaw, I lean in to kiss her slowly."
    )
    s70 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Snow gathers outside. Miriam sets her Stowe notebook aside beside the white card and turns into Konrad's palm. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "hushed_woodstove_amber_against_deep_november_snowfall",
                "atmosphere": "unhurried_intimate_adult_closeness_and_mutual_stillness",
            },
            cause="Snow seals off Route 12 while Konrad and Miriam share a quiet evening ahead of Boston",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "taut_respectful_clarity -> deeply_present_unhurried_tenderness",
            },
            cause="Konrad sets Boston and Bern aside completely to meet Miriam in honest winter warmth",
        ),
        "",
        "MIRIAM",
        "Look at you setting the fountain pen down at nine-fifteen without glancing once at tomorrow's timetable. You know what I noticed while you told us about Claire Hargrove at dinner? Not once did you sound nostalgic for the old game. Two months ago, a sharp former prosecutor dangling a Delaware shell would have lit up half your pride just for the sport of outfoxing her. Tonight you looked at sixty thousand apartments and cared whether the exit button actually worked.",
        "Come closer onto the wool throw, Konrad. Leave Boston outside in the snow until five-thirty. Kiss me again, slowly this time, right along the corner of my mouth. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "luminous_empirical_clarity -> deep_warm_unhurried_desire",
                "physiological": "flushed_warm_sensual_closeness_by_hearth",
            },
            cause="Miriam welcomes Konrad's unhurried warmth with complete adult parity and zero lingering armor",
        ),
        "",
        "She guides his mouth softly onto hers as his palm warms her waist beneath her cardigan.",
        "",
        "MIRIAM",
        "Mmm... right there. Feel how warm your hands get beside birch coals? Slip both palms beneath the wool along my ribs and draw me all the way against your chest. Take your time with the buttons; we are not racing a single campus clock tonight, and there is not one test left between us.",
        "Yes... kiss down along my throat and right across my collarbone while the snow hits the glass. Do you feel how steady my breath stays against your ear when there is nothing left to guard in this cabin? Wait... let me push your sweater off your shoulders so I can feel the warmth of your skin right against mine.",
        "",
        "He eases soft knit from her shoulder, lips lingering warm across her neck and collarbone.",
        "",
        "MIRIAM",
        "Stay right here with me, Konrad. Mouth on mine again, slow and unhurried, your fingers warm against the small of my back and tracing softly down my ribs. Look at our creased white index card resting right beside your notebook with zero hidden scores left anywhere in this house. Tomorrow you ride south into Back Bay and I finish Stowe up on the ridge, both of us walking in clean daylight. Tonight just hold me close beside the stove, kiss me softly, and let the whole winter wait outside the door.",
    ])

    b70 = {
        "turn_metadata": {
            "beat_id": 70,
            "scene_title": "Ten Percent in Winter",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-16T21:15:00Z",
            "in_world_day_label": "Monday, Nov 16, 2026, 9:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h 45m from 2026-11-16T17:30:00Z to Monday, Nov 16, 2026 at 9:15 PM UTC; snow deepens outside Route 12 cabin.",
            "why_cut_here": "Cuts cleanly at the lush, unhurried crest of non-graphic literary sensuality and emotional parity before Beat 71's crisp HBO fade-to-black cuts directly into pre-dawn reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want unhurried, fully chosen physical and emotional presence before Boston pulls them onto separate battlegrounds at dawn.",
                    "what_if_they_fail": "Institutional battles consume the very chosen belonging they paid so much in Season 1 to earn.",
                    "why_now": "Eight and a half hours before the 6:00 AM southbound train to Boston.",
                },
                "value_charge_flip": "pre_battle_strain: guarded_strategy -> unarmored_sensual_belonging",
                "active_opposition_and_clock": "6:00 AM Boston train looming; 63 hours left on trg_sanitized_lineage_clause; Meridian's legal desk quietly drafting its morning records inquiry off-screen.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Staying genuinely present inside unconditioned adult love and honest craft when a sophisticated Boston regulatory fight is ramping up twelve hours away.",
            "pressure_and_dilemma": "Savoring real warmth and parity tonight while knowing tomorrow morning splits them across Vermont and Massachusetts under active institutional scrutiny.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Nighttime in Basel (3:15 AM CET) as Basel's restitution archive rests staged for Thursday unless Dr. Meier intervenes.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora rests in Montpelier ahead of tomorrow's 10:30 AM Back Bay test with Dr. David Chen.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking overnight (~8.55h / 72.0h) while Hargrove and her Boston litigation counsel prepare their Tuesday legal counter-moves.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Konrad turned down Hargrove's Delaware shell completely without nostalgia for covert control",
                        "Konrad leaves on the 6:00 AM train south tomorrow while she finishes her Stowe seminar work",
                    ],
                    "falsely_believes": [
                        "Her own Stowe colloquium week will remain peaceful while Konrad and Nora handle Boston",
                    ],
                    "hides": [
                        "Nothing; complete warm unhurried trust and physical closeness beside the hearth",
                    ],
                    "must_not_know": [
                        "That Meridian's Boston legal desk just queued a polite third-party public-grant bibliography inquiry to Alder Ridge's interim Ethics Chair set to land at dawn",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad finally feels how much richer genuine craft and mutual desire are than winning rigged rooms",
                    ],
                },
            },
            "cause_and_effect": "Konrad's clean refusal of Hargrove's Delaware shell and Miriam's empirical Stowe contribution affirm how far they have moved past Beat 1's parlor games -> Because of that, they share an unhurried, deeply present night beside the stove and the Beat 3/16 index card before Beat 71's fade-to-black dawn shock.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a breathless melodramatic vow or lapses into graphic cliché prose.",
                    "original_chosen_reaction": "Names Konrad's quiet shift away from Zurich's sport with grounded affection, then guides slow, sensory, mutually attentive physical intimacy beside the hearth with zero rush.",
                    "new_light_reframe": "Balances non-graphic soft-erotic warmth with mature emotional equality and sharp contrast against Beat 71's pre-dawn disruption.",
                    "voice_fingerprint_check": "Warm grounded intimacy ('lit up half your pride just for the sport', 'not racing a single campus clock tonight', 'walking in clean daylight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet presence; neither performing nor analyzing, fully grounded in warmth, touch, and mutual trust.",
                    "whole_life_pressure": "Alarm clock set quietly on the pine shelf for 5:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight across Miriam's throat and collarbone; the creased Beat 3/16 index card beside her closed notebook.",
                        "hearing": "Soft steady breathing against his ear; snow brushing the cedar panes.",
                        "touch_and_kinesthetics": "Warm skin beneath soft knit wool; Miriam's fingers gentle at his nape.",
                        "smell": "Birch hearth smoke, clean cotton, and warm skin.",
                        "taste": "Soft warmth of her mouth.",
                    },
                    "triggered_memories": ["Beat 61's counter-cue beside this same stove when the last laboratory wall vanished between them."],
                    "emotions": {"surface_emotion": "unhurried tender presence", "hidden_underlying_emotion": "deep silent gratitude for real earned belonging"},
                    "needs": ["Hold Miriam unhurriedly through the snowbound night before dawn calls him south"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly unconditioned adult desire and calm assurance; zero active triggers.",
                    "whole_life_pressure": "Her Stowe colloquium notes sit neatly packed by the door for tomorrow morning.",
                    "sensory_perceptions": {
                        "sight": "Konrad's steady attentive eyes warm in hearth light; dark snowy glass beyond.",
                        "hearing": "Crackling birch coals and his low quiet breath near her neck.",
                        "touch_and_kinesthetics": "His warm palms resting along her ribs and waist; wool easing off her shoulder.",
                        "smell": "Woodsmoke, cedar, and warm winter flannel.",
                        "taste": "Warm lips and lingering black tea.",
                    },
                    "triggered_memories": ["Looking across the witness chair in Beat 58 knowing nothing between them was staged."],
                    "emotions": {"surface_emotion": "warm unhurried sensuality", "hidden_underlying_emotion": "serene fierce joy choosing this man with both eyes completely open"},
                    "needs": ["Stay close against Konrad beside the fire until dawn"],
                    "intentions": "Draw Konrad smoothly down onto the warm wool throw beside the hearth.",
                    "internal_monologue": "No scores, no hidden cues, no rush. Just warm hands, steady breath, and snow falling outside while we keep what we earned.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause driving her to seal every flank before Thursday's Massachusetts DPU clock expires.",
                    "whole_life_pressure": "Late-night takeout box cooling untouched beside her Back Bay conference screen at 9:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Three draft filings glowing on her dual monitors: Suffolk protective order, Rachel Solis's audit checklist, and Alder Ridge's AARC public-grant inquiry.",
                        "hearing": "Quiet hum of Back Bay's HVAC.",
                        "touch_and_kinesthetics": "Stiff neck from three hours on the interstate.",
                        "smell": "Cold paper and espresso.",
                        "taste": "Bitter late coffee.",
                    },
                    "triggered_memories": ["Learning in the AG's office never to wait for an opponent's expert witness to testify unexamined."],
                    "emotions": {"surface_emotion": "icy executive focus", "hidden_underlying_emotion": "quiet irritation that David Chen pushed their 7:00 PM technical review back to tomorrow morning"},
                    "needs": ["Lock down Suffolk's protective order by Tuesday afternoon", "Examine whether Miriam Hale's AARC Stowe bibliography can be distinguished from Massachusetts utility policy"],
                    "intentions": "Approve her litigation associate's polite third-party public-grant records request to Alder Ridge's interim Ethics Chair for 5:30 AM transmission.",
                    "internal_monologue": "If they plan to bring Miriam Hale's Vermont co-op study into my Massachusetts utility docket, I want every public bibliography sheet on my desk by tomorrow afternoon. And at eight sharp tomorrow, David Chen answers me in person.",
                    "offscreen_activity": "In Back Bay, Claire Hargrove approves both an expedited Suffolk Superior Court protective-order filing targeting Elm City's FOIA data and a polite third-party public-grant archive inquiry directed to Alder Ridge's interim Ethics Chair regarding Miriam Hale's AARC methodology packet.",
                },
            ],
        },
        "screenplay_beat": {"script": s70},
        "player_handoff": {
            "active_dilemma": "A hushed, deeply earned winter night beside the woodstove grounds you and Miriam cleanly before tomorrow's 6:00 AM southbound train to Boston.",
            "prompt": "Cutting cleanly across an eight-and-a-half-hour overnight fade-to-black into frost-blue dawn at 5:45 AM as you brew plain Briggs dark Sumatran coffee before heading for Montpelier station, how do you greet Miriam's morning-after stillness when Alder Ridge's interim Ethics Chair pings her phone before sunrise?",
        },
    }
    beats.append((p70, b70))

    # =========================================================================
    # BEAT 71: Tue Nov 17, 2026 - 5:45 AM | Route 12 Cabin | "Before the Six O'Clock Train"
    # INTIMACY SEQUENCE #1 PART B: 50% Crisp HBO Fade-to-Black -> Morning Aftermath & Reckoning!
    # =========================================================================
    p71 = (
        "Cutting cleanly past an eight-hour-and-thirty-minute overnight fade-to-black into frost-blue Tuesday dawn at "
        "5:45 AM as snow sparkles untouched outside the cedar eaves, I kindle the morning coals and pour two plain "
        "steaming mugs of Briggs dark Sumatran coffee while packing my leather satchel with my Bern censure folder "
        "and public 2024 hash summary for the six o'clock train to Boston. Handing Miriam her warm mug across the "
        "pine planks as she pulls my wool sweater comfortably over her collar and gathers her Stowe colloquium binder, "
        "I pause beside the door when her phone chimes with an urgent pre-dawn email from Alder Ridge's interim Ethics Chair."
    )
    s71 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - PRE-DAWN",
        "",
        "Pale blue dawn touches fresh snow outside. Wearing Konrad's dark wool sweater with rolled sleeves, Miriam cradles her steaming Briggs coffee beside her packed Stowe binder as her phone chimes sharply on the pine table. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "crisp_pre_dawn_frost_blue_over_snowy_pine_table",
                "atmosphere": "lucid_morning_after_calm_sharply_pierced_by_boston_records_inquiry",
            },
            cause="Morning-after stillness transitions abruptly into Meridian's pre-dawn probe of Miriam's Stowe archive",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "deep_warm_unhurried_desire -> crisp_unflinching_dawn_alertness",
                "clothing_appearance": "konrads_dark_wool_sweater_with_rolled_sleeves_over_field_slacks",
                "knowledge_gained": "meridian_served_polite_third_party_records_inquiry_on_alder_ridge_seeking_miriam_stowe_aarc_bibliography",
            },
            cause="Miriam reads the interim Ethics Chair's pre-dawn email forwarding Meridian Civic Labs' polite records inquiry into her public AARC Stowe archive",
        ),
        "",
        "MIRIAM",
        "Well, so much for staying quietly out of Boston's sightline by leaving the cafe before twelve-fifteen. Listen to this five-thirty AM email from our new interim Ethics Chair. Claire Hargrove's litigation counsel in Boston just served Alder Ridge with a thoroughly polite, completely lawful third-party public-grant records inquiry requesting every bibliography sheet and raw statistical appendix from my reinstated AARC Stowe archive.",
        "Not a threat, not a Martin Lindqvist smear. Read her phrasing: 'routine comparative methodology verification ahead of Thursday's Massachusetts Department of Public Utilities certification.' She already anticipated we might put my seventy-nine-percent Stowe co-op numbers into Massachusetts's public docket, so she wants to inspect every footnote for a flaw before Thursday noon. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_stowe_records_inquiry",
            magnitude=75,
            changes={
                "ownership_possession": "alder_ridge_interim_ethics_chair_forwarded_to_npc_miriam",
                "spatial_location": "miriam_phone_screen_route12_cabin",
                "functional_or_digital_state": "lawful_meridian_third_party_public_grant_inquiry_probing_miriam_stowe_methodology_before_thursday_dpu",
            },
            cause="Meridian proactively probes Miriam's open AARC archive to neutralize her 79% transparent-exit counter-proof",
        ),
        "",
        "Miriam sets her phone flat beside the Briggs coffee mugs, her posture wholly steady and faintly amused.",
        "",
        "MIRIAM",
        "Stop right there, Konrad. I can read that protective look from three feet away, and the answer is no. You are not cancelling your six o'clock train, you are not calling Claire Hargrove to bargain over my archive, and you are not treating me like glass. My Stowe data survived Dr. Arthur Delaney, Dr. Heinrich Brunner's audit, and a national AARC hearing completely unredacted. Let Meridian's lawyers read every single decimal place until their eyes water; every one of those seventy-nine percent dairy co-op households signed clean consent.",
        "Besides, think about what this inquiry actually just proved before breakfast. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "deeply_present_unhurried_tenderness -> razor_clear_eyed_dawn_focus",
                "knowledge_gained": "hargrove_proactively_targeted_miriam_stowe_archive_signaling_acute_vulnerability_on_opt_out_benchmark",
            },
            cause="Konrad sees that Hargrove's pre-dawn probe confirms Meridian fears an empirical 79% transparent-exit benchmark",
        ),
        "Claire Hargrove only burns overnight billable hours vetting an anthropology fellow's Vermont dairy study if she knows her eighty-two-percent heating defense collapses the minute a Massachusetts examiner sees transparent defaults match it without hidden friction. Drink your coffee, kiss me once cleanly on the porch steps, and go watch Nora and Rachel Solis in Back Bay. Prof. Gert and I will hand Meridian's lawyers the spotless public Stowe packet with a polite bow before lunch.",
    ])

    b71 = {
        "turn_metadata": {
            "beat_id": 71,
            "scene_title": "Before the Six O'Clock Train",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-17T05:45:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026, 5:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 30 minutes",
            "calendar_check": "Advances monotonically +8h 30m via overnight FADE TO BLACK from 2026-11-16T21:15:00Z to Tuesday, Nov 17, 2026 at 5:45 AM UTC; fifteen minutes before Montpelier's 6:00 AM southbound train.",
            "why_cut_here": "Cuts cleanly after the HBO fade-to-black morning reckoning: Meridian's lawful third-party inquiry reaches right onto Miriam's Stowe archive, yet Miriam refuses to be shielded like porcelain and flips Hargrove's move into proof of Meridian's core vulnerability.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Hargrove wants to pre-vet or discredit Miriam's 79% Stowe proof before Thursday's DPU hearing; Miriam wants Konrad to board the 6:00 AM train cleanly trusting her to defend her own spotless data.",
                    "what_if_they_fail": "Konrad misses Boston's 10:30 AM convergence out of misplaced overprotectiveness.",
                    "why_now": "Fifteen minutes until the 6:00 AM southbound train departs Montpelier.",
                },
                "value_charge_flip": "morning_after_peace: warm_snowbound_stillness -> braced_equal_adult_resolve",
                "active_opposition_and_clock": "15 minutes to train departure; 54.95 hours left on trg_sanitized_lineage_clause; Meridian moving proactively on multiple legal fronts.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Claire Hargrove's legal bench is fast enough to anticipate Miriam's 79% Stowe counter-argument overnight and serve a clean public-grant records inquiry before sunrise.",
            "pressure_and_dilemma": "Konrad must resist his protective instinct to shield Miriam; honoring their equal adult partnership; and ride south into Back Bay knowing Hargrove is already two steps ahead.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "11:45 AM CET in Basel; Helene Keller's archivists continue preparing Thursday's 2021-2024 export release while Dr. Meier's Bern prosecutors convene.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Five hours away from Nora's 10:30 AM face-to-face with Dr. David Chen over the Belmont Policy Chair.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~17.05h / 72.0h); Hargrove's polite pre-dawn probe of Miriam's AARC archive reflects Hard Invariant #1; sharp, wholly lawful strategic defense.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Meridian's Boston counsel served Alder Ridge's interim Ethics Chair a polite lawful public-grant records inquiry seeking her AARC Stowe bibliography",
                        "Konrad is boarding the 6:00 AM southbound train with Nora and Tobias",
                    ],
                    "falsely_believes": [
                        "Meridian's inquiry is their sole legal filing this morning",
                    ],
                    "hides": [
                        "Warm quiet delight knowing Konrad actually listened instead of trying to fight her academic battles for her",
                    ],
                    "must_not_know": [
                        "That Meridian is simultaneously filing an expedited Suffolk Superior Court protective order motion against Nora's Connecticut FOIA data",
                    ],
                    "nested_tom": [
                        "Miriam believes Hargrove expects a graduate fellow to panic at Boston law-firm letterhead, and is about to be disappointed",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove anticipated Miriam's Stowe open-consent counter-argument overnight and served a polite public-grant inquiry -> Because of that, Miriam's dawn calm snaps straight into fearless equal-partner resolve, confirming Hargrove's vulnerability and sending Konrad south onto the 6:00 AM Boston train.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Panics that her grant is under attack again and begs Konrad not to leave for Boston.",
                    "original_chosen_reaction": "Reads Hargrove's polite legal phrasing with dry amusement, stops Konrad's overprotective look in three seconds, and turns the inquiry into tactical confirmation that Hargrove fears her 79% Stowe figure.",
                    "new_light_reframe": "Showcases Miriam's rock-solid Season 1 growth: completely unconditioned, fearless, and equal.",
                    "voice_fingerprint_check": "Crisp fearless wit ('let Meridian's lawyers read every single decimal place until their eyes water', 'treating me like glass', 'polite bow before lunch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant protective reflex checked cleanly by genuine respect for Miriam's equal competence.",
                    "whole_life_pressure": "Fifteen minutes to drive down snowy Route 12 to Montpelier station before the 6:00 AM train departs.",
                    "sensory_perceptions": {
                        "sight": "Miriam in his dark wool sweater looking completely unruffled over her steaming Briggs mug; fresh snow bright outside.",
                        "hearing": "Phone notification fading into quiet morning stillness; birch embers settling softly in the stove.",
                        "touch_and_kinesthetics": "Heavy leather satchel strap steady across his shoulder.",
                        "smell": "Fresh coarse-grind dark Sumatran coffee and crisp dawn snow.",
                        "taste": "Hot dark Sumatran roast.",
                    },
                    "triggered_memories": ["Beat 58's AARC audio bridge when Miriam dismantled Martin Lindqvist's projection completely unassisted."],
                    "emotions": {"surface_emotion": "sharp steady focus", "hidden_underlying_emotion": "profound quiet pride loving a woman who never shrinks an inch under pressure"},
                    "needs": ["Catch the 6:00 AM southbound train with Nora and Tobias", "Respect Nora's independent floor in Back Bay at 10:30 AM"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Clean autonomous confidence; zero fear of transparent peer review.",
                    "whole_life_pressure": "Her Subaru needs five minutes of windshield scraping before driving up to Alder Ridge for her 9:00 AM interim chair meeting.",
                    "sensory_perceptions": {
                        "sight": "Frost-blue dawn light on the pine table; Konrad's leather satchel packed cleanly by the door.",
                        "hearing": "Morning wind brushing fresh snow off the cedar eaves.",
                        "touch_and_kinesthetics": "Warm ceramic mug heating her palms inside Konrad's rolled wool cuffs.",
                        "smell": "Dark Sumatran coffee and clean winter wood.",
                        "taste": "Rich hot coffee.",
                    },
                    "triggered_memories": ["Signing her notarized June 2026 Stowe dairy consent sheets under bright summer sun knowing every single page held up."],
                    "emotions": {"surface_emotion": "dry fearless steadiness", "hidden_underlying_emotion": "deep warm peace still lingering from last night beside the stove"},
                    "needs": ["Send Konrad off to Boston with zero worry", "Meet Prof. Gert at the Montpelier reading room to coordinate both the spotless Stowe packet and the 2025 Massachusetts grant archive"],
                    "intentions": "Walk Konrad to the snowy porch steps, kiss him cleanly goodbye, and email Alder Ridge's interim chair agreeing to open public inspection immediately.",
                    "internal_monologue": "Let Claire Hargrove's associates spend Tuesday reading Vermont dairy consent logs. Every decimal is honest, and while they check mine, Gert is pulling Massachusetts's 2025 grant PDF.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine paternal pride in Nora's talent tangled tightly with quiet dread over his April scrub memo to Claire Hargrove.",
                    "whole_life_pressure": "Claire Hargrove just scheduled a blunt 8:30 AM pre-meeting in his Back Bay glass office before Nora arrives at 10:30 AM.",
                    "sensory_perceptions": {
                        "sight": "Gray Charles River fog rising past Back Bay's tenth-floor glass.",
                        "hearing": "Early commuter rail rumbling faintly below Boylston Street.",
                        "touch_and_kinesthetics": "Tightness across his shoulders as he checks his April technical sign-off email.",
                        "smell": "Fresh espresso and dry office carpet.",
                        "taste": "Sharp dark espresso.",
                    },
                    "triggered_memories": ["Telling himself in April that leaving Lindqvist's three-click confirmation constant inside Beacon Grid for one pilot season was merely a pragmatic placeholder."],
                    "emotions": {"surface_emotion": "composed Ivy warmth", "hidden_underlying_emotion": "tight quiet dread hoping Nora accepts the Belmont Chair so nobody opens Beacon Grid's opt-out code before spring"},
                    "needs": ["Reassure Claire Hargrove cleanly at 8:30 AM without triggering a line-by-line code audit", "Persuade Nora to accept the Belmont Chair at 10:30 AM on genuine intellectual grounds"],
                    "intentions": "Review Nora's Belmont Chair research budget before Claire Hargrove knocks at 8:30 AM.",
                    "internal_monologue": "If Nora takes Belmont today, she gets the best behavioral-policy lab in New England and we quietly patch the April constant before Q1. She is too smart to throw away a decade over one transition annex.",
                    "offscreen_activity": "In Back Bay, Dr. David Chen reviews Nora's endowed Belmont Policy Fellowship budget ahead of Claire Hargrove's 8:30 AM check-in, quietly concealing that he left Lindqvist's April opt-out constant active inside Beacon Grid.",
                },
            ],
        },
        "screenplay_beat": {"script": s71},
        "player_handoff": {
            "active_dilemma": "Miriam turned Meridian's pre-dawn Stowe archive inquiry cleanly into proof of Claire Hargrove's vulnerability and sent you south onto the 6:00 AM Boston train alongside Nora and Tobias.",
            "prompt": "Arriving in Boston's glass-walled Back Bay policy atrium at 10:30 AM, keeping visible respectful distance beside Tobias on the public mezzanine bench so you honor Hard Invariant #1 of Nora's Open-Denominator Compact with zero coaching, how do you observe as Dr. David Chen steps out to meet Nora face-to-face over the Belmont Policy Chair?",
        },
    }
    beats.append((p71, b71))

    # =========================================================================
    # BEAT 72: Tue Nov 17, 2026 - 10:30 AM | Boston Back Bay Policy Atrium | "The Belmont Chair"
    # trg_open_denominator_compact FIRES! FRICTION BEAT: David Chen's warm mentor guilt-trip + Suffolk motion!
    # =========================================================================
    p72 = (
        "Advancing four hours and forty-five minutes to 10:30 AM inside the rain-streaked glass public mezzanine of "
        "Boston's Back Bay Policy Atrium housing both the Belmont Policy Center and Meridian Civic Labs' upstairs "
        "offices, I remain seated visibly beside Tobias at a public coffee table twenty feet from the open glass "
        "alcove so Nora owns every syllable of her meeting with zero coaching or intervention from me. Holding my "
        "plain paper cup quietly as Dr. David Chen steps out wearing a tailored charcoal blazer carrying two porcelain "
        "espressos and greets Nora with genuine, disarming mentor warmth, I watch silently while Nora answers his "
        "endowed Belmont Policy Fellowship offer on her own terms."
    )
    s72 = "\n".join([
        "INT. BACK BAY POLICY ATRIUM - LATE MORNING",
        "",
        "Rain sheets down Back Bay's glass. Dr. David Chen sets an espresso before Nora, glancing briefly toward Konrad and Tobias twenty feet away. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_glass_atrium",
            magnitude=50,
            changes={
                "lighting": "silver_boston_rainlight_across_glass_and_limestone_atrium",
                "atmosphere": "polished_ivy_policy_prestige_charged_with_mentor_reckoning",
                "access_security": "public_ground_mezzanine_below_badge_gated_meridian_offices",
            },
            cause="Konrad, Tobias, and Nora enter Meridian and Belmont's Back Bay headquarters on neutral public ground",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=75,
            changes={
                "location": "boston_glass_atrium",
                "age": 47,
                "role": "new_haven_econometrics_professor_and_meridian_advisory_chair",
                "emotional": "composed_ivy_warmth -> earnest_disappointed_persuasion",
                "knowledge_gained": "konrad_and_tobias_accompanied_nora_to_boston_public_mezzanine",
            },
            cause="Dr. David Chen meets Nora face-to-face attempting warm mentor persuasion over the Belmont Chair",
        ),
        "",
        "DR. DAVID CHEN",
        "You brought legal counsel and an unaffiliated theorist down from Montpelier for espresso with your own advisor, Nora? Sit down. Four years ago I fought a skeptical panel to top New Haven's cohort with your name because you never confused theater with impact. Last week I convinced three Cambridge and New Haven deans to endow the Belmont Chair around your work.",
        "Annex B is a six-month firewall while Massachusetts stabilizes heating rebates, not a muzzle. Take the seat, publish thirty open papers, and refine Beacon Grid from inside where economists move policy. Do not let a censured visitor turn your best decade into a footnote war.",
        "",
        "Nora leaves the espresso untouched, setting the crimson contract beside his saucer. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_denominator_compact",
            trigger_id="trg_open_denominator_compact",
            targets=["npc_nora"],
            magnitude=100,
            changes={
                "activation_status": "firing",
                "intensity_level": "sovereign_refusal_of_endowed_belmont_chair_over_annex_b_denominator_gag",
            },
            cause="Dr. David Chen pressures Nora with an endowed Cambridge/New Haven chair conditioned on Annex B, firing Nora's Open-Denominator Compact cleanly with zero coaching from Konrad",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "boston_glass_atrium",
                "emotional": "sharp_stung_candor -> luminous_unyielding_sovereignty",
                "social_relational": "formally_declined_endowed_belmont_chair_over_annex_b_in_front_of_david_chen",
            },
            cause="Nora refuses the $115,000 Belmont Chair cleanly on her own econometric standard",
        ),
        "",
        "NORA",
        "Konrad did not write one word of my reply, David, and returning this folder hurts more than you think. You taught me in second semester that an estimator hiding its refusal denominator is marketing dressed in Greek letters. If Annex B only protects clean heating defaults, drop paragraph seven right now and open Beacon Grid's opt-out rate to replication. Do that, and I will sign before my espresso cools.",
        "Otherwise my answer stays no. I remember asking you in April where Meridian got its opt-out decay constant, and how smoothly you changed the subject.",
        "",
        "Chen's features cool instantly. He folds the contract into his blazer. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=50,
            changes={
                "emotional": "earnest_disappointed_persuasion -> cool_formidable_withdrawal",
                "knowledge_gained": "nora_remembered_his_april_evasion_over_opt_out_decay_constant",
            },
            cause="Chen realizes Nora recalled his April evasion and will not bend to mentor warmth or prestige",
        ),
        "",
        "DR. DAVID CHEN",
        "I am sorry to hear that, Nora. The offer closes at eleven sharp. For your lawyer's calendar: Claire Hargrove filed an expedited trade-secret protective order motion in Suffolk Superior Court at nine-thirty covering Elm City's records. Judge Callahan hears it at two. Rachel Solis comes downstairs at eleven-forty-five with our white paper if you care to read American math. Goodbye, Nora.",
        "",
        "Chen walks toward the elevators. Tobias taps his phone docket beside Konrad. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "boston_glass_atrium",
                "knowledge_gained": "nora_declined_belmont_chair_and_meridian_filed_expedited_suffolk_protective_order_heard_at_2pm",
            },
            cause="Konrad witnesses Nora's sovereign refusal and learns Suffolk Superior Court hears Meridian's protective order at 2:00 PM",
        ),
        "",
        "TOBIAS",
        "Judge Callahan at two o'clock in Suffolk Superior Court. If Claire wins a temporary protective order over Elm City's FOIA pages this afternoon, Nora's own compact exception legally pauses Connecticut publication. Everything before two rides on Rachel Solis walking downstairs in seventy-five minutes.",
    ])

    b72 = {
        "turn_metadata": {
            "beat_id": 72,
            "scene_title": "The Belmont Chair",
            "location_id": "loc_boston_glass_atrium",
            "in_world_timestamp": "2026-11-17T10:30:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026, 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 45 minutes",
            "calendar_check": "Advances monotonically +4h 45m from 2026-11-17T05:45:00Z to Tuesday, Nov 17, 2026 at 10:30 AM UTC; Konrad, Nora, and Tobias arrived on the 6:00 AM southbound train into Back Bay.",
            "why_cut_here": "Cuts cleanly right after trg_open_denominator_compact fires at full emotional cost; Nora refuses her respected mentor's $115,000 Belmont Chair aloud without Konrad steering a syllable; and Chen retaliates coldly with Meridian's 2:00 PM Suffolk Superior Court protective-order hearing.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. David Chen wants Nora to accept the endowed Belmont Chair and leave Annex B unopened; Nora wants Chen to drop Annex B or face her open refusal.",
                    "what_if_they_fail": "Nora permanently loses the Belmont Chair and faces an expedited 2:00 PM Suffolk protective order freezing Elm City's data.",
                    "why_now": "Belmont Chair expires at 11:00 AM; Rachel Solis comes downstairs at 11:45 AM; Judge Callahan hears Suffolk's protective order at 2:00 PM.",
                },
                "value_charge_flip": "nora_career_and_foia_access: prestigious_door_open -> permanently_closed_with_2pm_court_gag_looming",
                "active_opposition_and_clock": "75 minutes until Rachel Solis descends; 3.5 hours until Judge Callahan's 2:00 PM Suffolk hearing; ~50.2h left on trg_sanitized_lineage_clause.",
                "someone_behaves_badly": "Dr. David Chen wraps institutional coercion inside warm paternal guilt, subtly dismissing Konrad as a 'censured European visitor' before pivoting coldly to a 2:00 PM court gag order.",
            },
            "core_problem": "Nora pays the real $115,000 cost of her own econometric standard; only for Meridian to immediately deploy Exception #2 of her compact via Suffolk Superior Court at 2:00 PM.",
            "pressure_and_dilemma": "With Suffolk poised to freeze Connecticut's FOIA pages at 2:00 PM and Bern's prosecutor looming over Basel, Konrad and Nora have one 75-minute window at 11:45 AM to reach Meridian's own quantitative auditor Rachel Solis on honest technical ground.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "4:30 PM CET in Basel; Dr. Lukas Meier's federal prosecutors are meeting right now on Martin Lindqvist's criminal fraud indictment.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Fires cleanly honoring Hard Invariant #1 (zero coaching from Konrad) as Nora refuses the Belmont Chair over Annex B; immediately threatened by Exception #2 (Suffolk Superior Court's 2:00 PM temporary protective order).",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~21.8h / 72.0h); Hargrove exercises Hard Invariant #1 by lawfully petitioning Judge Callahan for a trade-secret protective order while sending Rachel Solis downstairs with Meridian's white paper.",
                },
            ],
            "who_knows_what": {
                "npc_david_chen": {
                    "knows": [
                        "Nora refused the endowed Belmont Chair cleanly and explicitly remembered his April evasion on Meridian's opt-out decay constant",
                        "Suffolk Superior Court Judge Callahan hears Meridian's protective order at 2:00 PM",
                    ],
                    "falsely_believes": [
                        "Rachel Solis still believes the 14% Beacon Grid anomaly is a benign legacy weather-adjustment constant",
                    ],
                    "hides": [
                        "Sharp cold fear that Nora mentioning April means somebody is closing in on his un-scrubbed Page 17 subroutine",
                    ],
                    "must_not_know": [
                        "That Konrad knows the exact numerical decay exponent (k = 0.142) unique to Lindqvist's Page 17 three-click friction loop",
                    ],
                    "nested_tom": [
                        "Chen believes Claire Hargrove will stay satisfied once Suffolk grants the protective order at 2:00 PM",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "The Belmont Chair is permanently gone at 11:00 AM",
                        "Judge Callahan hears Meridian's Suffolk protective order motion at 2:00 PM",
                        "Rachel Solis comes downstairs at 11:45 AM with Meridian's methodology white paper",
                    ],
                    "falsely_believes": [
                        "David Chen only evaded her April question out of ordinary corporate NDA loyalty rather than active concealment from Claire Hargrove",
                    ],
                    "hides": [
                        "A brief sharp sting watching four years of genuine mentorship close behind an elevator door",
                    ],
                    "must_not_know": [
                        "That Rachel Solis already noticed the exact 14% opt-out anomaly in Beacon Grid's overnight logs this morning",
                    ],
                    "nested_tom": [
                        "Nora believes Chen's sudden chill over April proves Beacon Grid's production code was never properly scrubbed",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Judge Callahan hears Meridian's expedited protective order motion at 2:00 PM in Suffolk Superior Court",
                        "A court protective order triggers Exception #2 on Nora's Open-Denominator Compact legally pausing Connecticut publication",
                    ],
                    "falsely_believes": [
                        "He might still persuade Judge Callahan at 2:00 PM to deny a temporary 10-day stay outright",
                    ],
                    "hides": [
                        "Admiration watching Nora hand back $115,000 without her voice shaking once",
                    ],
                    "must_not_know": [
                        "That Bern's grand jury is about to seal Basel's export files the very same afternoon",
                    ],
                    "nested_tom": [
                        "Tobias believes Hargrove specifically scheduled Rachel Solis at 11:45 AM thinking Rachel's white paper would make Nora look reckless before Judge Callahan",
                    ],
                },
            },
            "cause_and_effect": "Dr. David Chen attempted warm mentor pressure over the Belmont Chair -> Because of that, trg_open_denominator_compact fires cleanly on Nora's own sovereign judgment, Nora exposes Chen's April evasion, and Chen reveals Meridian's 2:00 PM Suffolk protective-order hearing ahead of Rachel Solis's 11:45 AM arrival.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_david_chen",
                    "obvious_cliche_reaction": "Explodes in anger and shouts that Nora will never work in economics again.",
                    "original_chosen_reaction": "Stays genuinely soft-spoken and disappointed, folds the crimson contract calmly into his blazer, and delivers the 2:00 PM Suffolk court hammer with Ivy politeness.",
                    "new_light_reframe": "Makes Chen chillingly believable as a prestigious academic who convinced himself compromise is realism.",
                    "voice_fingerprint_check": "Measured Ivy polish ('ideological theater with statistical impact', 'where grown economists actually move policy', 'footnote war').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Accuses Chen of being a corporate monster and storms away.",
                    "original_chosen_reaction": "Admits honestly that returning the folder hurts, quotes Chen's own second-semester econometrics principle back to him cleanly, and offers to sign on the spot if he opens the denominator.",
                    "new_light_reframe": "Turns Nora's refusal into an unforgettable prestige-TV character triumph.",
                    "voice_fingerprint_check": "Razor-clean academic integrity ('marketing dressed up in Greek letters', 'before my espresso cools', 'how smoothly you changed the subject').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet admiration watching Nora hold her entire floor unassisted; immediate tactical attention turning onto Rachel Solis at 11:45 AM.",
                    "whole_life_pressure": "Early-morning rail chill still lingering in his wool coat across the mezzanine chair.",
                    "sensory_perceptions": {
                        "sight": "Rain streaking towering Back Bay glass; Nora leaving her porcelain espresso untouched beside the returned crimson contract.",
                        "hearing": "Chen's polite Ivy cadence shifting cold the exact second Nora mentioned April.",
                        "touch_and_kinesthetics": "Warm paper cup steady between his palms.",
                        "smell": "Fresh espresso, rain on limestone, and clean glass.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Beat 31's seminar library; recalling the exact decay exponent k = 0.142 embedded in Lindqvist's Page 17 three-click opt-out delay."],
                    "emotions": {"surface_emotion": "composed observant calm", "hidden_underlying_emotion": "fierce quiet respect for Nora paired with razor alertness on Chen's April flinch"},
                    "needs": ["Prepare for Rachel Solis's 11:45 AM atrium arrival without using parlor cues", "Test whether Solis recognizes k = 0.142 in Beacon Grid's own logs"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact standing luminous and wholly sovereign after paying its highest personal price.",
                    "whole_life_pressure": "Stomach completely empty since her 5:40 AM toast in Montpelier.",
                    "sensory_perceptions": {
                        "sight": "David Chen's tailored charcoal back disappearing behind frosted elevator glass.",
                        "hearing": "Rain thrumming lightly against Back Bay's skylights.",
                        "touch_and_kinesthetics": "Clean steady hands resting on the cool marble table.",
                        "smell": "Untouched rich espresso.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Sitting in Chen's New Haven seminar room four years ago believing every prestigious chair was built on open proofs."],
                    "emotions": {"surface_emotion": "lucid unshaken poise", "hidden_underlying_emotion": "clean quiet sadness balanced by unmistakable inner freedom"},
                    "needs": ["Eat a dry roll and prepare her Connecticut opt-out curve for Rachel Solis at 11:45 AM"],
                    "intentions": "Walk twenty feet over to Konrad and Tobias's mezzanine table and open her Elm City residual plot before Rachel Solis arrives.",
                    "internal_monologue": "Done. Four years of mentorship folded into a blazer pocket, and not one piece of my standard bent. Now let us see what Rachel Solis says when we put the math across her white paper.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Appellate reflexes calculating Judge Callahan's 2:00 PM protective-order standard immediately.",
                    "whole_life_pressure": "Needs to call a Massachusetts local-counsel friend from law school to check Judge Callahan's temporary-order habits before 1:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Suffolk Superior Court electronic docket flashing live on his phone screen.",
                        "hearing": "Chen delivering the 2:00 PM hearing notice with silk manners.",
                        "touch_and_kinesthetics": "Cold glass edge of his smartphone tight in his palm.",
                        "smell": "Espresso and wet wool coats.",
                        "taste": "Bitter morning coffee.",
                    },
                    "triggered_memories": ["Prof. Gert's warning in Beat 69 that Claire Hargrove brings a full Boston bench."],
                    "emotions": {"surface_emotion": "brisk legal concentration", "hidden_underlying_emotion": "respectful awe at Nora's clean poise"},
                    "needs": ["Appear as public-interest observer at Suffolk Superior Court at 2:00 PM", "Witness Rachel Solis's 11:45 AM atrium conversation cleanly"],
                    "intentions": "Order Nora a warm sandwich before 11:45 AM and pull Judge Callahan's recent trade-secret rulings.",
                    "internal_monologue": "Judge Callahan grants ten-day status-quo protective orders in eighty percent of first-appearance trade-secret motions. Rachel Solis at eleven-forty-five just became the real center of Tuesday.",
                },
                {
                    "character_id": "npc_david_chen",
                    "entity_type": "human",
                    "unconscious_effects": "Escalating self-protective rationalization masking sharp fear of Claire Hargrove discovering his April omission.",
                    "whole_life_pressure": "Three university trustees expect him at a 1:00 PM Cambridge luncheon celebrating the Belmont Center.",
                    "sensory_perceptions": {
                        "sight": "Elevator floor numbers climbing smoothly toward Meridian's tenth-floor security doors.",
                        "hearing": "Soft chime of brass elevator doors.",
                        "touch_and_kinesthetics": "Folded Belmont Chair contract stiff inside his breast pocket.",
                        "smell": "Clean wool and faint cedar elevator paneling.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Telling Claire Hargrove at 8:30 AM this morning with a straight face that Rachel Solis's white paper already confirmed zero Zurich code remained."],
                    "emotions": {"surface_emotion": "cool Ivy serenity", "hidden_underlying_emotion": "cold creeping alarm wishing he had told Claire not to send Rachel Solis downstairs alone"},
                    "needs": ["Keep Claire Hargrove focused on Judge Callahan's 2:00 PM motion rather than Beacon Grid's April source tree"],
                    "intentions": "Stop by Rachel Solis's workstation briefly to remind her to hand over only the approved executive white paper and avoid discussing raw diagnostic logs.",
                    "internal_monologue": "Nora remembered April. That is fine; Suffolk seals Connecticut at two, and Rachel does not even know where that legacy constant came from. Just remind Rachel to stick strictly to the white paper.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s72},
        "player_handoff": {
            "active_dilemma": "Nora refused Dr. David Chen's endowed Belmont Chair cleanly on her own standard (trg_open_denominator_compact firing), yet Chen revealed Judge Callahan will hear Meridian's expedited Suffolk protective order at 2:00 PM; leaving seventy-five minutes until senior quant Rachel Solis walks downstairs at 11:45 AM.",
            "prompt": "At 11:45 AM in the rain-lit Back Bay atrium cafe as Meridian's senior quantitative auditor Rachel Solis approaches your table carrying Claire Hargrove's sanitized methodology white paper, how do you engage her strictly on honest mathematical craft; without parlor manipulation; to test whether Lindqvist's Page 17 decay exponent (k = 0.142) sits inside her own Beacon Grid logs?",
        },
    }
    beats.append((p72, b72))

    return beats


def build_beats_73_to_76() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 73-76 (Episode 3: The Quant's Residual)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 73: Tue Nov 17, 2026 - 11:45 AM | Boston Back Bay Policy Atrium | "Fourteen Percent"
    # Introduces Rachel Solis (34); Beat 31 Page 17 mathematical signature k = 0.142 strikes home!
    # =========================================================================
    p73 = (
        "Advancing one hour and fifteen minutes to 11:45 AM inside the public atrium cafe downstairs as cold rain "
        "runs down Back Bay's skylights, I remain completely unguarded beside Nora and Tobias when Meridian Civic "
        "Labs' senior quantitative auditor Rachel Solis approaches wearing a lanyard badge and carrying three spiral-"
        "bound copies of Claire Hargrove's methodology white paper. Using zero acoustic cues or parlor tactics, I let "
        "Nora lay out Elm City's fourteen-percent opt-out dropout cliff beside Miriam's seventy-nine-percent open-"
        "consent benchmark first, then speak one plain numerical fact from my own autumn 2024 Swiss notebooks: that "
        "a fourteen-percent exit cliff yielding a decay exponent of exactly k equals 0.142 never appears in weather-"
        "adjusted municipal defaults and only occurs when Martin Lindqvist's Page Seventeen three-click confirmation "
        "delay is nested inside the opt-out loop."
    )
    s73 = "\n".join([
        "INT. BACK BAY POLICY ATRIUM CAFE - LATE MORNING",
        "",
        "Rachel Solis sets three spiral white papers onto the marble table with crisp professional poise, taking the open chair opposite Nora. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=75,
            changes={
                "location": "boston_glass_atrium",
                "age": 34,
                "role": "meridian_civic_labs_senior_quantitative_auditor",
                "emotional": "composed_craft_pride -> sudden_stilled_mathematical_shock",
                "knowledge_gained": "konrad_named_exact_decay_exponent_k_0_142_from_lindqvist_page_17_loop",
            },
            cause="Rachel Solis enters expecting an ideological argument and freezes upon hearing Konrad identify the exact k = 0.142 constant sitting in her own Beacon Grid overnight logs",
        ),
        "",
        "RACHEL SOLIS",
        "Ms. Lindholm, Mr. Marsh, Mr. Lindner. Claire Hargrove asked me to bring our public methodology summary downstairs so nobody accuses Meridian of hiding behind lawyers. For the record, I built Beacon Grid's 2026 behavioral pipeline myself after leaving Michigan, and I care about low-income utility access far more than corporate politics. Our model raised winter heating retention to eighty-two percent cleanly, and Dr. David Chen cleared every external subroutine last April before deployment.",
        "",
        "Nora slides her Elm City curve neatly beside Rachel's white paper, tapping the sharp downward notch at step three.",
        "",
        "NORA",
        "Look at table four of your own white paper, Dr. Solis, then look at Elm City's unredacted aggregate drop-off. You reported eighty-two percent retention, which sounds miraculous until you compare it against a seventy-nine-percent open-consent benchmark where exiting takes one clean click. Where did the extra three percentage points come from? A fourteen-percent cliff among households that already started opting out and suddenly abandoned the portal halfway through.",
        "",
        "Rachel's pen pauses dead still over table four the instant Konrad names the exact constant k equals 0.142. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_meridian_white_paper",
            magnitude=50,
            changes={
                "ownership_possession": "npc_rachel_solis_open_on_atrium_marble_table",
                "spatial_location": "boston_glass_atrium_cafe_table",
                "functional_or_digital_state": "sanitized_meridian_methodology_summary_contradicted_by_hidden_k_0_142_residual_constant",
            },
            cause="Rachel sees her own sanitized white paper directly contradicted by the exact Page 17 decay exponent",
        ),
        "",
        "RACHEL SOLIS",
        "Wait. Say that constant again slowly, Mr. Lindner. Zero point one four two. Why would a censured researcher from Switzerland know a three-decimal decay parameter that is not printed anywhere in this white paper or in Elm City's public filing? Tell me straight, because Dr. Chen's advisory memo in April labeled that exact parameter a legacy Massachusetts winter weather-adjustment factor imported from a clean Swiss foundation baseline.",
        "",
        "TOBIAS",
        "Because Dr. Chen did not tell Claire Hargrove where that parameter came from, Dr. Solis. Yesterday afternoon in Montpelier, Ms. Hargrove looked all three of us in the eye and staked her own Massachusetts utility certification on Dr. Chen's April scrub memo. Neither of us wants to burn your career or freeze Dorchester families. We are simply telling you that k equals 0.142 is Martin Lindqvist's Page Seventeen confirmation-delay fingerprint from Zurich, not Massachusetts weather.",
        "",
        "Rachel closes her spiral binder cleanly, her gaze darting once toward the glass elevator bank upstairs. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "knowledge_gained": "rachel_solis_confirmed_k_0_142_is_live_in_beacon_grid_labeled_by_chen_as_weather_adjustment",
            },
            cause="Rachel's unguarded mathematical recognition confirms David Chen concealed Lindqvist's Page 17 constant inside Beacon Grid",
        ),
        "",
        "RACHEL SOLIS",
        "Excuse me for twenty minutes. I have to check something on my own diagnostic terminal upstairs before Dr. Chen locks the one o'clock DPU slide deck. Do not follow me past security, and do not write my name into any court paper before two o'clock. Meet me by the rain-lit east stairwell alcove off the public lobby at twelve-twenty.",
    ])

    b73 = {
        "turn_metadata": {
            "beat_id": 73,
            "scene_title": "Fourteen Percent",
            "location_id": "loc_boston_glass_atrium",
            "in_world_timestamp": "2026-11-17T11:45:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026, 11:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 15 minutes",
            "calendar_check": "Advances monotonically +1h 15m from 2026-11-17T10:30:00Z to Tuesday, Nov 17, 2026 at 11:45 AM UTC; thirty-five minutes before Rachel's 12:20 PM stairwell return.",
            "why_cut_here": "Cuts at the exact Season 2 Act I midpoint revelation: Konrad's plain mathematical callback to Beat 31's Page 17 logs (k = 0.142) shatters Dr. David Chen's 'weather-adjustment' cover story in front of Meridian's own lead statistician Rachel Solis.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rachel Solis wants to prove her Boston pipeline is clean craft; Konrad and Nora want her to see the true mathematical origin of the 14% opt-out cliff.",
                    "what_if_they_fail": "Rachel smooths the 14% outlier for Claire Hargrove's 1:00 PM DPU slide deck and Meridian sails unchallenged through Thursday noon.",
                    "why_now": "Seventy-five minutes before David Chen locks Meridian's 1:00 PM DPU slide deck and two hours fifteen minutes before Judge Callahan's Suffolk hearing.",
                },
                "value_charge_flip": "meridian_code_lineage: plausible_deniability -> empirically_confirmed_page_17_contamination",
                "active_opposition_and_clock": "1:00 PM Meridian DPU slide lock; 2:00 PM Judge Callahan Suffolk hearing; ~49h remaining on trg_sanitized_lineage_clause.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Rachel Solis poured her professional pride into building Beacon Grid honestly; and just learned her own advisory chair disguised Martin Lindqvist's Page 17 friction formula as a weather-adjustment constant.",
            "pressure_and_dilemma": "In thirty-five minutes Rachel returns carrying both confirmation from her terminal and the crushing weight of her Somerville mortgage and family security; Konrad must meet her with clean honesty rather than psychological coercion.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "5:45 PM CET in Basel; prosecutor Dr. Lukas Meier is finalizing criminal indictment filings that threaten Exception #1.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora's empirical discipline directly unlocked Rachel Solis's professional recognition without a single theatrical threat.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~23.05h / 72.0h); proving Dr. David Chen disguised Page 17 as a weather constant puts Hargrove's Thursday certification squarely on a ticking mine.",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": [
                        "Konrad knew the exact unprinted constant k = 0.142 sitting inside her Beacon Grid pipeline",
                        "David Chen's April memo labeled that constant a legacy Massachusetts weather-adjustment factor",
                        "Claire Hargrove staked her own DPU certification on Chen's April scrub memo yesterday in Montpelier",
                    ],
                    "falsely_believes": [
                        "Checking her diagnostic terminal upstairs for twenty minutes will go completely unnoticed by Meridian's management",
                    ],
                    "hides": [
                        "Cold sickening shock realizing she noticed that exact 14% dropout cliff at 7:00 AM this morning and almost smoothed it away",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove is returning to the lobby elevators at 12:25 PM ahead of the 1:00 PM DPU slide lock",
                    ],
                    "nested_tom": [
                        "Rachel believes Konrad and Nora are not trying to trap her because neither threatened her name or used courtroom bluster",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Rachel Solis confirmed k = 0.142 is live inside Beacon Grid under a 'weather-adjustment' label from David Chen",
                        "Rachel wants to meet privately by the east stairwell alcove at 12:20 PM",
                    ],
                    "falsely_believes": [
                        "Once Rachel verifies the line upstairs, she may simply hand Claire Hargrove the truth before Thursday",
                    ],
                    "hides": [
                        "Fierce vindication mixed with genuine empathy recognizing a fellow quant whose craft was lied to",
                    ],
                    "must_not_know": [
                        "How heavy Rachel's Somerville family mortgage and indemnity exposure actually are",
                    ],
                    "nested_tom": [
                        "Nora believes Rachel respects hard math far too much to pretend k = 0.142 is winter weather",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "David Chen actively disguised Lindqvist's Page 17 constant inside Meridian's April build",
                        "Rachel Solis does not want her name put into any 2:00 PM Suffolk court paper",
                    ],
                    "falsely_believes": [
                        "Meridian's internal IT does not monitor routine diagnostic log queries by its own senior auditor",
                    ],
                    "hides": [
                        "Immediate legal instinct to look up an accredited Cambridge whistleblower attorney's direct phone number before 12:20 PM",
                    ],
                    "must_not_know": [
                        "That Judge Callahan's 2:00 PM order and Bern's grand-jury seal are about to hit back-to-back this afternoon",
                    ],
                    "nested_tom": [
                        "Tobias believes Rachel knows she could lose her job and face an NDA suit if she moves without independent Massachusetts counsel",
                    ],
                },
            },
            "cause_and_effect": "Konrad states the unprinted Beat 31 mathematical constant k = 0.142 alongside Nora's Elm City curve -> Because of that, Rachel Solis recognizes the exact parameter David Chen disguised as a weather-adjustment factor in April and rushes upstairs to verify her live diagnostic logs before returning at 12:20 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Immediately breaks down crying and promises to steal Meridian's whole codebase right now.",
                    "original_chosen_reaction": "Freezes on the exact three-decimal constant, insists on checking her own diagnostic terminal before trusting anyone, and lays down clear self-protective boundaries about security and her name.",
                    "new_light_reframe": "Establishes Rachel as a fiercely credible, realistic adult statistician whose loyalty and mortgage make every choice genuinely costly.",
                    "voice_fingerprint_check": "Crisp statistical pragmatism ('three-decimal decay parameter', 'legacy Massachusetts winter weather-adjustment factor', 'check something on my own diagnostic terminal').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Accuses Rachel of helping defraud sixty thousand poor families.",
                    "original_chosen_reaction": "Speaks scientist-to-scientist straight onto table four and the 79% transparent benchmark, letting the math indict David Chen rather than humiliating Rachel.",
                    "new_light_reframe": "Shows Nora wielding her econometric rigor with mature restraint.",
                    "voice_fingerprint_check": "Sharp quantitative clarity ('seventy-nine-percent open-consent benchmark', 'abandoned the portal halfway through').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear quiet solidarity recognizing Rachel Solis as the exact kind of gifted modeler he once was in autumn 2024 before seeing Page 17.",
                    "whole_life_pressure": "Thirty-five minutes until Rachel returns to the east stairwell alcove; two hours fifteen minutes until Suffolk Superior Court.",
                    "sensory_perceptions": {
                        "sight": "Rachel's pen freezing cleanly above table four; her brisk stride disappearing into the glass elevator.",
                        "hearing": "Rain steady on Back Bay skylights; espresso grinder humming behind the counter.",
                        "touch_and_kinesthetics": "Cool smooth marble beneath his resting wrist.",
                        "smell": "Fresh roasted espresso and wet umbrellas.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Autumn 2024 in Zurich; the exact moment he realized Martin Lindqvist had grafted page seventeen onto pages one through six."],
                    "emotions": {"surface_emotion": "austere calm", "hidden_underlying_emotion": "quiet compassion hoping Rachel protects both her craft and her family cleanly"},
                    "needs": ["Meet Rachel at 12:20 PM with unvarnished honesty about his own 2024 Swiss censure; zero pressure, zero parlor tricks", "Have Tobias bring an independent Massachusetts whistleblower counsel card"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Deep statistical pride colliding violently with sudden dread over her Somerville mortgage and Meridian NDA.",
                    "whole_life_pressure": "Her sister's winter heating bill and her Somerville triple-decker mortgage both clear from her Meridian paycheck on the first of every month.",
                    "sensory_perceptions": {
                        "sight": "Glass elevator climbing rapidly past rain-slick steel beams; spiral white paper cold in her grip.",
                        "hearing": "Soft chime of the tenth-floor doors opening onto Meridian's quiet bullpen.",
                        "touch_and_kinesthetics": "Plastic lanyard edge pressing sharp against her thumb.",
                        "smell": "Clean office air and cold rainwater.",
                        "taste": "Metallic dry coffee.",
                    },
                    "triggered_memories": ["Opening her Beacon Grid Q3 log at 7:00 AM this morning, seeing k = 0.142 spike a 14% dropout cliff, and thinking David Chen's weather-factor note looked sloppy."],
                    "emotions": {"surface_emotion": "composed brisk control", "hidden_underlying_emotion": "cold furious disbelief realizing David Chen put a Swiss coercion parameter under her name"},
                    "needs": ["Pull up the April git commit history on her workstation right now", "Verify whether Claire Hargrove knew or was lied to too"],
                    "intentions": "Check the April commit metadata silently on her terminal and walk straight back down to the east stairwell at 12:20 PM.",
                    "internal_monologue": "Zero point one four two. Nobody outside our production repo could guess that constant by luck. Let me pull the April commit log right now before one o'clock.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact validating every painful cent she just walked away from upstairs.",
                    "whole_life_pressure": "Half-eaten toasted roll still cooling on her plate.",
                    "sensory_perceptions": {
                        "sight": "Rachel's spiral white paper resting open beside Elm City's curve.",
                        "hearing": "Tobias tapping quickly on his phone to look up Cambridge whistleblower counsel.",
                        "touch_and_kinesthetics": "Warm napkin folded neat under her fingers.",
                        "smell": "Espresso and toasted bread.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["David Chen smiling in April and changing the subject the instant she asked about opt-out decay."],
                    "emotions": {"surface_emotion": "razor calm", "hidden_underlying_emotion": "sober sadness confirming her four-year mentor actively lied to his own statistician"},
                    "needs": ["Print Brunner's public 2024 Swiss citation cleanly for Rachel before 12:20 PM"],
                    "intentions": "Pull up Dr. Brunner's public anti-coercion abstract on her tablet and walk over to the east stairwell alcove with Konrad and Tobias at 12:18 PM.",
                    "internal_monologue": "David labeled Page Seventeen a Massachusetts winter weather adjustment and handed it to a first-generation quant to put her name on. Thank God I left Belmont on his saucer.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Protective legal rigor kicking in immediately for an unrepresented potential whistleblower.",
                    "whole_life_pressure": "Needs to reach Suffolk Superior Court by 1:45 PM through Boston midday traffic.",
                    "sensory_perceptions": {
                        "sight": "His law-school mentor's Cambridge employment-and-whistleblower practice card pulled up on his phone.",
                        "hearing": "Rain gusting hard against Back Bay glass.",
                        "touch_and_kinesthetics": "Firm pen clicking out as he writes the Cambridge counsel's direct line on a clean index card.",
                        "smell": "Wet pavement and espresso.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Vermont Bar Ethics Counsel lecturing on why you never encourage an employee to violate a valid NDA without independent whistleblower counsel."],
                    "emotions": {"surface_emotion": "steady brisk focus", "hidden_underlying_emotion": "quiet determination to protect Rachel legally whether she ever helps them or not"},
                    "needs": ["Give Rachel an accredited Cambridge whistleblower lawyer's direct line at 12:20 PM", "Reach Suffolk Superior Court cleanly ahead of Judge Callahan's 2:00 PM calendar"],
                    "intentions": "Copy the Cambridge attorney's direct cell onto a plain card and walk with Konrad and Nora to the east stairwell alcove.",
                    "internal_monologue": "Never ask a working statistician with a mortgage to be a martyr. Give her real Massachusetts counsel and zero pressure.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s73},
        "player_handoff": {
            "active_dilemma": "Naming Beat 31's Page 17 decay constant (k = 0.142) shattered David Chen's 'weather-adjustment' cover story before Meridian's senior quant Rachel Solis, who hurried upstairs to inspect her own April commit logs before meeting you at 12:20 PM.",
            "prompt": "Thirty-five minutes later at 12:20 PM in the rain-lit east stairwell alcove off the public lobby as Rachel returns holding her coat and torn sharply between her Somerville mortgage and what she just saw in the April commit log, how do you speak to her completely cleanly; without manipulation or pressure; using your own 2024 Swiss censure?",
        },
    }
    beats.append((p73, b73))

    # =========================================================================
    # BEAT 74: Tue Nov 17, 2026 - 12:20 PM | Back Bay East Stairwell Alcove | "The Unsmoothed Residual"
    # PLANT NEW TRIGGER #4: trg_residual_craft_conscience on npc_rachel_solis! Claire intercepts!
    # =========================================================================
    p74 = (
        "Advancing thirty-five minutes to 12:20 PM inside the quiet rain-lit east stairwell alcove off the public "
        "ground lobby, I keep two respectful steps of space as Rachel Solis steps off the stairwell wearing her coat "
        "and clearly shaken by what she just found inside Meridian's April commit history. Offering zero parlor cues "
        "and asking her for zero stolen files or breaches of her NDA, I speak plainly about my own autumn 2024 "
        "hubris in Zurich and the two-year Bern censure I still carry; telling her honestly that I am not asking her "
        "to risk her Somerville home, only reminding her as one modeler to another never to smooth an honest residual "
        "just because an executive slide deck wants a cleaner slope before Nora hands her Dr. Brunner's public "
        "abstract and Tobias offers an independent Cambridge whistleblower attorney's card."
    )
    s74 = "\n".join([
        "INT. BACK BAY ATRIUM EAST STAIRWELL ALCOVE - AFTERNOON",
        "",
        "Rain streaks the alcove glass. Rachel Solis accepts Tobias's attorney card and Nora's Brunner abstract steadily. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_residual_craft_conscience",
            trigger_id="trg_residual_craft_conscience",
            targets=["npc_rachel_solis"],
            magnitude=100,
            changes={
                "name": "The Residual Craft Conscience",
                "activation_status": "active",
                "targets": ["npc_rachel_solis"],
                "condition": "Whenever Rachel Solis runs Meridian's live Beacon Grid or Elm City diagnostic logs and observes an unexplained 14-percent opt-out dropout cliff matching Brunner's suppressed Page 17 friction formula, her pride as a quantitative statistician compels her to preserve an unedited timestamped checksum copy of the raw residual table rather than silently smoothing the outlier for executive slides.",
                "exceptions": [
                    "Does not compel Rachel to leak raw customer personally identifiable information or breach her family's legal indemnity by stealing unrelated Meridian client code",
                    "Suspended if Meridian's general counsel places Rachel under an active internal IT keystroke lock triggering immediate termination for cause before legal whistleblower counsel is retained",
                ],
                "hard_invariants": [
                    "Rachel acts strictly from her own statistical integrity and family-risk calculus, never from covert parlor conditioning by Konrad",
                    "Cannot be dissolved until Rachel either testifies on the true source of the 14-percent opt-out cliff before an accredited public panel or formally reconciles the residual table against Basel's open 2021-2024 dataset",
                ],
                "intensity_driver": "first_generation_statistician_craft_pride_refusing_to_falsify_a_live_residual_table",
            },
            cause="Konrad owns his 2024 Swiss censure cleanly without manipulation while Nora and Tobias equip Rachel with Brunner's public abstract and independent Massachusetts whistleblower counsel",
        ),
        "",
        "RACHEL SOLIS",
        "I checked the April commit log upstairs, Mr. Lindner. David Chen merged that three-click confirmation parameter himself on April fourteenth at eleven PM with zero code review and slapped a weather-adjustment comment over it so Claire's legal audit passed it green. And this morning at seven, when I ran Beacon Grid's third-quarter diagnostic check, that exact fourteen-percent dropout cliff sat staring right at me. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=75,
            changes={
                "emotional": "sudden_stilled_mathematical_shock -> austere_conflicted_craft_resolve",
                "knowledge_gained": "confirmed_david_chen_merged_k_0_142_april_14_without_code_review_under_weather_comment",
            },
            cause="Rachel confirms David Chen's April 14 solo commit and accepts independent Massachusetts whistleblower counsel's card",
        ),
        "Thank you for not giving me a speech about bravery, Konrad. You have no idea how expensive bravery is when your mother's mortgage rides on your paycheck. I am not stealing Meridian code and I am not leaking a single customer name. Still, I spent six years at Michigan learning how to tell the truth with numbers, and I am damned if I smooth a fourteen-percent cliff out of my own residual table just to make David Chen's one o'clock slide deck look tidy.",
        "",
        "TOBIAS",
        "Then do not touch a single customer record, Dr. Solis. Call Sarah Alvarez in Cambridge from your personal phone tonight before you make one move. She handles Massachusetts public-utility whistleblower protection for a living, and your consultation stays strictly privileged.",
        "",
        "The elevator doors open. Claire Hargrove steps out holding a blue binder, taking in all four silently. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "boston_glass_atrium",
                "emotional": "razor_competitive_scrutiny -> crisp_watchful_containment",
                "knowledge_gained": "spotted_rachel_solis_speaking_privately_with_konrad_nora_and_tobias_in_east_alcove",
            },
            cause="Claire Hargrove interrupts Rachel's stairwell meeting cleanly ahead of the 1:00 PM DPU slide lock",
        ),
        "",
        "CLAIRE HARGROVE",
        "Quite a thorough Q-and-A over a twelve-page white paper, Rachel. Mr. Lindner, Ms. Lindholm, Mr. Marsh, I assume you are heading over to Suffolk Superior Court for Judge Callahan's two o'clock calendar? Do leave plenty of time for rain on Tremont Street. Rachel, come back upstairs with me now, please. Dr. Chen wants your third-quarter opt-out table smoothed and locked onto the Department of Public Utilities deck by one sharp.",
        "",
        "Rachel tucks the card into her pocket, meets Konrad's gaze once, and boards the elevator. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "knowledge_gained": "chen_merged_k_0_142_april_14_and_hargrove_just_ordered_rachel_upstairs_to_smooth_q3_opt_out_table",
            },
            cause="Konrad hears Claire unknowingly echo the exact smoothing request that activates Rachel's craft conscience",
        ),
        "",
        "NORA",
        "Did you hear Claire's last sentence? 'Smoothed and locked by one sharp.' Come on, Tobias, grab your umbrella. Judge Callahan opens at two, and I have a sharp feeling Boston is nowhere near finished hitting us today.",
    ])

    b74 = {
        "turn_metadata": {
            "beat_id": 74,
            "scene_title": "The Unsmoothed Residual",
            "location_id": "loc_boston_glass_atrium",
            "in_world_timestamp": "2026-11-17T12:20:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026, 12:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "35 minutes",
            "calendar_check": "Advances monotonically +35m from 2026-11-17T11:45:00Z to Tuesday, Nov 17, 2026 at 12:20 PM UTC; forty minutes before Meridian's 1:00 PM slide lock and one hour forty minutes before Suffolk Superior Court.",
            "why_cut_here": "Cuts right after planting Season 2's second new trigger (trg_residual_craft_conscience on Rachel Solis) with crystal-clear exceptions and hard invariants; and Claire Hargrove walks out of the elevator ordering Rachel upstairs to 'smooth' the Q3 opt-out table by one o'clock.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rachel wants to protect her mother's mortgage without falsifying her own statistical residual table; Claire Hargrove wants her Q3 DPU slide deck locked cleanly by 1:00 PM and Konrad's group contained before Suffolk Superior Court.",
                    "what_if_they_fail": "Meridian buries the April 14 commit and wins Thursday's DPU renewal unopposed.",
                    "why_now": "Forty minutes to Meridian's 1:00 PM slide lock; 100 minutes to Judge Callahan's 2:00 PM Suffolk hearing.",
                },
                "value_charge_flip": "insider_truth: suspected_contamination -> confirmed_april_14_commit_now_watched_by_hargrove",
                "active_opposition_and_clock": "Claire Hargrove just spotted Rachel with Konrad, Nora, and Tobias; 1:00 PM Q3 slide lock; 2:00 PM Suffolk protective-order hearing.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Rachel Solis now holds undeniable proof that David Chen merged Page 17 on April 14 without code review; yet Claire Hargrove just saw her talking privately with Konrad and ordered her back upstairs under direct supervision.",
            "pressure_and_dilemma": "Rachel faces immediate termination risk if Meridian's IT catches her copying logs (Exception #2 on trg_residual_craft_conscience), while Konrad, Nora, and Tobias head into Suffolk Superior Court knowing Claire Hargrove is playing for keeps.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "active_latent",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "6:20 PM CET in Basel; Bern's federal prosecutor is about to serve Dr. Keller an emergency criminal grand-jury seal.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Headed straight into Judge Callahan's 2:00 PM Suffolk hearing where Exception #2 (temporary judicial protective order) is about to trigger.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~23.63h / 72.0h); Hargrove's surprise at catching Rachel in the east alcove feeds her growing prosecutorial doubt about what David Chen actually did in April.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Newly planted: locks onto Rachel's statistical integrity as Claire literally orders her upstairs to 'smooth' the Q3 opt-out table, bounded strictly by PII/indemnity protection and IT keystroke-lock risk.",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": [
                        "David Chen merged k = 0.142 himself on April 14 at 11:00 PM under a false weather-adjustment comment without code review",
                        "Sarah Alvarez in Cambridge handles Massachusetts public-utility whistleblower protection",
                        "Claire Hargrove just saw her talking with Konrad, Nora, and Tobias and ordered her upstairs to smooth Q3's table",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove is already complicit with David Chen in asking to smooth the Q3 opt-out cliff",
                    ],
                    "hides": [
                        "Sarah Alvarez's plain card tucked deep in her coat pocket and quiet fierce resolve not to falsify her own residual table",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove herself has no idea David Chen hid Page 17 in the April 14 commit and only repeated Chen's word 'smoothed' off his slide memo",
                    ],
                    "nested_tom": [
                        "Rachel believes Konrad genuinely understood her mortgage pressure because he never once pushed her to break the law",
                    ],
                },
                "npc_claire_hargrove": {
                    "knows": [
                        "Rachel Solis lingered thirty-five minutes downstairs talking privately with Konrad, Nora, and Tobias in the east alcove",
                        "Suffolk Superior Court Judge Callahan opens at 2:00 PM",
                    ],
                    "falsely_believes": [
                        "Rachel simply got rattled by academic sophistry and needs standard legal guardrails before 1:00 PM",
                    ],
                    "hides": [
                        "Sharp watchfulness making a mental note to ask Meridian's IT security officer to log tenth-floor repository queries today",
                    ],
                    "must_not_know": [
                        "That Rachel just verified David Chen's unauthorized April 14 solo commit merging Lindqvist's k = 0.142 constant",
                    ],
                    "nested_tom": [
                        "Hargrove believes Tobias thinks she only spotted them by coincidence, while she already noticed Rachel slip a card into her pocket",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "David Chen personally merged k = 0.142 on April 14 under a fake weather comment",
                        "Claire Hargrove just intercepted Rachel and asked her to smooth Q3's opt-out table by 1:00 PM",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove deliberately asked Rachel to falsify the 14% cliff",
                    ],
                    "hides": [
                        "Sharp dread heading toward Suffolk Superior Court knowing Hargrove saw Rachel in the alcove",
                    ],
                    "must_not_know": [
                        "That Bern prosecutor Dr. Lukas Meier is signing a 14-day grand-jury seal across Basel's records right now",
                    ],
                    "nested_tom": [
                        "Nora believes Rachel will call Cambridge counsel Sarah Alvarez tonight rather than alter a real residual table",
                    ],
                },
            },
            "cause_and_effect": "Konrad owns his 2024 Swiss censure cleanly without pressure while Rachel confirms David Chen's solo April 14 commit -> Because of that, trg_residual_craft_conscience locks cleanly onto Rachel's statistical integrity just as Claire Hargrove interrupts them and inadvertently echoes David Chen's order to 'smooth' Q3's opt-out table.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Vows heroically to blow up Meridian today regardless of personal ruin.",
                    "original_chosen_reaction": "Thanks Konrad specifically for NOT giving her a cheap speech about bravery, names her mother's mortgage bluntly, refuses to steal customer data, and draws a rock-solid statistical line against smoothing her own residual table.",
                    "new_light_reframe": "Makes Rachel feel 100% real, grounded, and earned.",
                    "voice_fingerprint_check": "Plain grounded steel ('how expensive bravery is when your mother's mortgage rides on your paycheck', 'damned if I smooth a fourteen-percent cliff').",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Yells at Rachel for betraying Meridian in front of everyone.",
                    "original_chosen_reaction": "Steps off the elevator with ice-smooth courtesy, teases them lightly about a 'thorough Q-and-A', reminds Tobias about rain on Tremont Street, and escorts Rachel upstairs without breaking stride.",
                    "new_light_reframe": "Preserves Hargrove's prestige-drama elegance while raising acute suspense over whether she noticed Sarah Alvarez's card.",
                    "voice_fingerprint_check": "Polished Boston legal chill ('thorough Q-and-A over a twelve-page white paper', 'plenty of time for rain on Tremont Street').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded poise; recognizing that honest craft solidarity moved Rachel far deeper than any covert parlor trigger ever could.",
                    "whole_life_pressure": "Cold rain pounding Tremont Street outside; ninety minutes to reach Suffolk Superior Court and prepare for Judge Callahan's 2:00 PM motion.",
                    "sensory_perceptions": {
                        "sight": "Rachel tucking Sarah Alvarez's card smoothly into her coat pocket; Claire Hargrove's blue litigation binder crisp against her forearm.",
                        "hearing": "Brass elevator chime closing softly behind Hargrove and Rachel.",
                        "touch_and_kinesthetics": "Cool damp air drifting from the ground-floor doors.",
                        "smell": "Wet concrete, wool, and faint office coffee.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 35's seminar library when signing his own sworn Bern truth without excuses cracked thirty hours of ice."],
                    "emotions": {"surface_emotion": "composed steady vigilance", "hidden_underlying_emotion": "quiet sober concern for Rachel walking back upstairs into Hargrove's sightline"},
                    "needs": ["Attend Suffolk Superior Court cleanly beside Tobias and Nora at 2:00 PM", "Check Basel's late-afternoon status before Thursday's DPU clock tightens further"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_residual_craft_conscience holding razor-steady beneath adrenaline as she steps into the elevator beside her boss.",
                    "whole_life_pressure": "Her phone sits silent inside her purse; she cannot call Sarah Alvarez until she leaves Back Bay tonight.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove's calm reflection in the brushed steel elevator doors.",
                        "hearing": "Low hum of elevator cables climbing back toward floor ten.",
                        "touch_and_kinesthetics": "Sarah Alvarez's crisp card pressing reassuringly against her palm inside her pocket.",
                        "smell": "Claire's clean soap and cold rain.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Her statistics advisor at Michigan telling her on defense day: once you smooth a real outlier to please a sponsor, you stop being a scientist."],
                    "emotions": {"surface_emotion": "cool quiet poise", "hidden_underlying_emotion": "taut steady determination to keep an unedited timestamped checksum if Chen pushes her at 1:00 PM"},
                    "needs": ["Survive the 1:00 PM slide meeting without tipping off David Chen or triggering an IT keystroke lock", "Call Sarah Alvarez from her personal phone off-site"],
                    "intentions": "Listen carefully to David Chen at 1:00 PM and verify whether he actually orders her to alter the raw residual table.",
                    "internal_monologue": "Wait until one o'clock. If David tells me to leave the outlier raw, maybe I misread him. If he asks me to smooth k equals 0.142 out of a state utility filing, I am calling Sarah Alvarez tonight.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause quietly pulsing beneath her executive calm as she wonders why Rachel looked pale by the glass.",
                    "whole_life_pressure": "Needs to be at Suffolk Superior Court by 1:45 PM for Judge Callahan's calendar.",
                    "sensory_perceptions": {
                        "sight": "Rachel's hand slipping quickly out of her coat pocket as the elevator opened.",
                        "hearing": "Rachel's unusually brief silence beside her.",
                        "touch_and_kinesthetics": "Heavy blue Suffolk litigation binder firm against her hip.",
                        "smell": "Wet wool and clean office cedar.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Spotting a nervous witness tuck a business card away outside a grand-jury room in 2021."],
                    "emotions": {"surface_emotion": "velvet cordial control", "hidden_underlying_emotion": "razor prosecutorial alertness deciding to tighten IT access logs before heading to court"},
                    "needs": ["Win Judge Callahan's 10-day temporary protective order at 2:00 PM", "Quietly monitor tenth-floor repository queries while checking David Chen's Q3 deck"],
                    "intentions": "Drop Rachel at the 1:00 PM deck table, tell Meridian's IT director to enable standard compliance query alerts, and ride down to Suffolk Superior Court.",
                    "internal_monologue": "Rachel slipped a card into her pocket when my doors opened. I will lock down Suffolk at two o'clock first, and I am putting standard IT alerts on our tenth-floor repository before I leave the building.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact driving crisp focus onto afternoon court and Thursday's DPU deadline.",
                    "whole_life_pressure": "Wet wool sleeves chilled from standing by the lobby doors.",
                    "sensory_perceptions": {
                        "sight": "Elevator indicator climbing smoothly back to ten.",
                        "hearing": "Rain hammering Tremont Street outside.",
                        "touch_and_kinesthetics": "Elm City binder heavy under her arm.",
                        "smell": "Cold rain and lobby stone.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 54's shuttered clerk window in Vermont when anticipating the opponent's next move saved the entire docket."],
                    "emotions": {"surface_emotion": "braced analytical urgency", "hidden_underlying_emotion": "fierce protective respect for Rachel Solis"},
                    "needs": ["Reach Suffolk Superior Court by 1:45 PM with Tobias and Konrad"],
                    "intentions": "Step out into Tremont Street rain toward Suffolk Superior Court.",
                    "internal_monologue": "David Chen merged Page Seventeen at eleven PM on April fourteenth. We know the truth; now we have to survive Judge Callahan at two.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp trial alertness spotting Claire Hargrove's glance toward Rachel's coat pocket.",
                    "whole_life_pressure": "Umbrella rib bent slightly in Boston harbor wind.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove's practiced glance flicking down toward Rachel's pocket for a fraction of a second.",
                        "hearing": "Nora urging them out into the rain.",
                        "touch_and_kinesthetics": "Briefcase handle slick with rain.",
                        "smell": "Wet wool and street rain.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Watching a seasoned opposing litigator spot a witness cue before anyone else noticed."],
                    "emotions": {"surface_emotion": "cool steady urgency", "hidden_underlying_emotion": "cold certainty that Claire Hargrove is about to lock down tenth-floor IT before 2:00 PM"},
                    "needs": ["Argue cleanly or observe Judge Callahan's 2:00 PM protective-order ruling", "Keep every public-domain avenue open if Suffolk seals Elm City"],
                    "intentions": "Hail a cab down Tremont Street toward Suffolk Superior Court and the Massachusetts DPU building.",
                    "internal_monologue": "Claire saw Rachel's pocket move. She is going to flag IT logs upstairs before heading to Judge Callahan. Good thing Sarah Alvarez is a real Massachusetts lawyer.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s74},
        "player_handoff": {
            "active_dilemma": "Rachel Solis confirmed David Chen solo-merged Page 17 on April 14 and accepted Cambridge whistleblower counsel's card (trg_residual_craft_conscience planted); only for Claire Hargrove to intercept them cleanly and summon Rachel back upstairs to 'smooth' Q3's opt-out table.",
            "prompt": "Three hours and fifty minutes later at 4:10 PM in the echoing granite corridor outside the Massachusetts Department of Public Utilities hearing hall; immediately after Judge Callahan's afternoon ruling; as Dr. Helene Keller calls urgently from Basel right while Claire Hargrove approaches carrying stamped court papers, how do you absorb a coordinated transatlantic setback without losing your footing?",
        },
    }
    beats.append((p74, b74))

    # =========================================================================
    # BEAT 75: Tue Nov 17, 2026 - 4:10 PM | Massachusetts DPU Granite Corridor | "Grand-Jury Seal"
    # ALL-IS-LOST / DOUBLE EXCEPTION BEAT!
    # Exception #1 suppresses trg_bern_restitution_ledger; Exception #2 suppresses trg_open_denominator_compact!
    # FRICTION BEAT: Claire lands lawful double blow; David Chen walks past refusing to meet Nora's eye!
    # =========================================================================
    p75 = (
        "Advancing three hours and fifty minutes to 4:10 PM inside the echoing granite corridor outside the "
        "Massachusetts Department of Public Utilities hearing room after Judge Callahan's expedited Suffolk session "
        "wraps against us, I stand quietly beside Nora and Tobias by the tall rain-streaked windows while taking "
        "Dr. Helene Keller's urgent late-night call from Basel on speaker. Listening steadily without a single "
        "theatrical outburst as Basel's news lands just seconds before Claire Hargrove and Dr. David Chen walk down "
        "the granite hall from the DPU clerk's desk carrying stamped court and certification orders, I absorb the full "
        "weight of both legal locks closing on the same afternoon."
    )
    s75 = "\n".join([
        "INT. MASSACHUSETTS DPU GRANITE CORRIDOR - LATE AFTERNOON",
        "",
        "Dusk rain silvers the hall. Helene Keller's voice echoes off speakerphone as Hargrove and Chen approach. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_dpu_corridor",
            magnitude=50,
            changes={
                "lighting": "flat_silver_november_dusk_over_wet_granite_corridor",
                "atmosphere": "crushing_lawful_double_setback_before_thursday_dpu_clock",
            },
            cause="Both Bern's criminal grand-jury seal and Suffolk's protective order converge outside the Massachusetts DPU hearing room",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "I am sorry to deliver this at ten PM Swiss time, Konrad, Nora. One hour ago, federal prosecutor Dr. Lukas Meier upgraded Martin Lindqvist's tampering case to a formal criminal fraud indictment and served Basel with a mandatory fourteen-day Bern Grand-Jury Seal barring any public release of our 2021 through 2024 export trails until December first. Under Exception One of my restitution oath, Swiss criminal law locks my vault tonight. If I publish a single sheet before December, Bern arrests my archivist and voids the indictment against Martin. I cannot hand you Basel's files before Thursday noon. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_bern_restitution_ledger",
            trigger_id="trg_bern_restitution_ledger",
            targets=["npc_helene_keller"],
            magnitude=100,
            changes={
                "activation_status": "active -> suppressed",
                "intensity_level": "legally_blocked_by_exception_1_bern_14_day_criminal_grand_jury_seal_until_dec_1",
            },
            cause="Federal prosecutor Dr. Lukas Meier issues a mandatory 14-day Bern criminal grand-jury seal, triggering Exception #1 and legally suppressing Basel's open publication",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=50,
            changes={
                "emotional": "steely_unyielding_patrician_command -> austere_bound_frustration",
                "knowledge_gained": "meier_issued_14_day_bern_grand_jury_seal_locking_basel_files_until_december_1",
            },
            cause="Keller's restitution release is legally halted by Bern's criminal indictment seal",
        ),
        "",
        "The line ends. Claire Hargrove pauses holding stamped orders as David Chen walks past eyes fixed downward. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_suffolk_protective_order",
            magnitude=100,
            changes={
                "ownership_possession": "npc_claire_hargrove_served_copy_to_npc_tobias_and_npc_nora",
                "spatial_location": "boston_dpu_corridor_granite_bench",
                "functional_or_digital_state": "judge_callahan_10_day_temporary_protective_order_barring_publication_of_elm_city_foia_columns",
            },
            cause="Suffolk Superior Court Judge Callahan grants Meridian a lawful 10-day temporary trade-secret protective order freezing Elm City's FOIA pages",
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
                "activation_status": "active -> suppressed",
                "intensity_level": "legally_paused_by_exception_2_suffolk_superior_court_10_day_protective_order",
            },
            cause="Judge Callahan's accredited public-interest court protective order triggers Exception #2, lawfully suspending Nora's publication of Elm City's FOIA tables for 10 days",
        ),
        "",
        "CLAIRE HARGROVE",
        "Judge Callahan's stamped ten-day protective order for your folder, Mr. Marsh, freezing Elm City's proprietary columns pending full judicial review. And I just logged our formal DPU supplemental affidavit noting that European authorities have entered zero adverse public lineage findings against Beacon Grid as of four o'clock. Thursday at noon, Massachusetts certifies our winter renewal cleanly, and sixty thousand families keep their heat.",
        "No hard feelings, Mr. Lindner. You played an honorable hand without cutting corners on your Bern censure. Sometimes the law simply prefers working heat over an unfinished hypothesis. Good evening, all three of you.",
        "",
        "Hargrove follows Chen out. Nora watches her mentor's back disappear, voice bleak. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "boston_dpu_corridor",
                "emotional": "luminous_unyielding_sovereignty -> cold_cornered_bleakness",
                "knowledge_gained": "both_basel_grand_jury_seal_and_suffolk_protective_order_locked_simultaneously_ahead_of_thursday_noon",
            },
            cause="Nora watches both European and Connecticut legal routes lock shut in five minutes while David Chen refuses to meet her gaze",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "boston_dpu_corridor",
                "emotional": "composed_steady_vigilance -> stark_weathered_all_is_lost_clarity",
                "knowledge_gained": "both_triggers_suppressed_by_valid_legal_exceptions_with_44_hours_until_thursday_dpu_noon",
            },
            cause="Konrad confronts genuine institutional defeat with both Swiss and Connecticut documents lawfully sealed",
        ),
        "",
        "NORA",
        "David did not even look at me walking down the hall. Bern locked Basel until December, Judge Callahan locked Connecticut for ten days, and Claire just turned Europe's silence into a clean bill of health for Thursday noon. Tell me straight, Tobias: is there a single document left on earth that neither Bern nor Suffolk just sealed?",
        "",
        "TOBIAS",
        "Not from Basel, and not from Connecticut. Catch the evening train north with us, Konrad. You go home to Miriam tonight while Nora and I stay up with Prof. Gert tearing Massachusetts public-domain filings apart line by line. We have forty-four hours left, and right now we are standing at zero.",
    ])

    b75 = {
        "turn_metadata": {
            "beat_id": 75,
            "scene_title": "Grand-Jury Seal",
            "location_id": "loc_boston_dpu_corridor",
            "in_world_timestamp": "2026-11-17T16:10:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026, 4:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 50 minutes",
            "calendar_check": "Advances monotonically +3h 50m from 2026-11-17T12:20:00Z to Tuesday, Nov 17, 2026 at 4:10 PM UTC; 44 hours remaining until Thursday noon DPU certification.",
            "why_cut_here": "Cuts at the stark Act I All-Is-Lost low point: BOTH Season 2 hooks hit their exact legal scope exceptions simultaneously (Bern criminal grand-jury seal blocks Keller; Suffolk 10-day protective order blocks Nora), David Chen walks past Nora in icy shame, and Claire Hargrove takes a commanding lead toward Thursday noon.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Hargrove wants Meridian's Thursday DPU certification locked safely behind lawful court and European seals; Konrad, Nora, and Tobias need an unsealed American public-domain path before Thursday noon.",
                    "what_if_they_fail": "Beacon Grid certifies unopposed in 44 hours with Lindqvist's April 14 Page 17 code buried inside permanent Massachusetts utility infrastructure.",
                    "why_now": "44 hours left until Thursday noon's DPU certification deadline.",
                },
                "value_charge_flip": "evidentiary_position: poised_for_exposure -> completely_sealed_on_both_sides_of_the_atlantic",
                "active_opposition_and_clock": "44 hours left on trg_sanitized_lineage_clause; 14-day Bern Grand-Jury Seal; 10-day Suffolk Superior Court protective order; Meridian IT quietly monitoring Rachel Solis.",
                "someone_behaves_badly": "Dr. David Chen walks silently past his four-year student Nora without meeting her eye while carrying Meridian's sealed affidavit, and Claire Hargrove smoothly weaponizes Bern's criminal silence as 'zero adverse public findings'.",
            },
            "core_problem": "Every single piece of primary evidence they relied on from Basel and Connecticut has just been lawfully sealed by legitimate courts on the same afternoon.",
            "pressure_and_dilemma": "Breaking either Bern's grand-jury seal or Judge Callahan's protective order would be a felony/contempt disaster that ruins both Bern's prosecution and Tobias's bar standing; meaning they must find a wholly legal, unsealed public-domain proof within 44 hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Exception #1 fires cleanly: Dr. Lukas Meier's formal 14-day criminal grand-jury seal legally suspends Basel's public release until December 1.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Exception #2 fires cleanly: Judge Callahan's accredited Suffolk Superior Court 10-day temporary protective order legally pauses Nora's Connecticut FOIA publication.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~27.47h / 72.0h); Hargrove uses Hard Invariant #1 skillfully, turning European silence into a DPU supplemental affidavit while still believing David Chen scrubbed the code in April.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Upstairs at Back Bay, Rachel Solis just walked out of Chen's 1:00 PM slide session where Chen told her to smooth Q3's outlier by Wednesday morning; priming her craft conscience for Beat 78.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Judge Callahan granted a 10-day temporary protective order freezing Elm City's FOIA columns",
                        "European authorities entered zero adverse public lineage findings as of 4:00 PM",
                    ],
                    "falsely_believes": [
                        "Bern's silence means Basel found nothing linking Beacon Grid to Martin Lindqvist, rather than Bern escalating to a criminal grand-jury seal",
                    ],
                    "hides": [
                        "Genuine relief thinking she just saved Dorchester's winter heating rollout cleanly inside the law",
                    ],
                    "must_not_know": [
                        "That Bern's silence is actually a criminal grand-jury seal on Martin Lindqvist's fraud indictment; and that Dr. Lukas Meier's prosecutors will soon trace Lindqvist's export logs directly to Meridian's Boston servers",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad's group has zero unsealed legal cards left before Thursday noon",
                    ],
                },
                "npc_david_chen": {
                    "knows": [
                        "Suffolk sealed Elm City's FOIA pages for ten days and Basel stayed silent",
                        "He ordered Rachel Solis at 1:00 PM to apply a standard smoothing filter to Q3's 14% opt-out outlier before Wednesday morning",
                    ],
                    "falsely_believes": [
                        "Rachel Solis's mortgage and career caution will keep her compliant through Thursday's certification",
                    ],
                    "hides": [
                        "Acute burning shame walking past Nora Lindholm unable to meet her eyes",
                    ],
                    "must_not_know": [
                        "That Rachel Solis is already planning to call Cambridge whistleblower counsel Sarah Alvarez the moment she leaves the building tonight",
                    ],
                    "nested_tom": [
                        "Chen believes Nora knows he hid April 14, yet believes she has zero legal avenue left to prove it",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Bern's 14-day grand-jury seal locked Basel until December 1",
                        "Judge Callahan's 10-day protective order froze Elm City's FOIA publication",
                    ],
                    "falsely_believes": [
                        "There may be zero unsealed American public documents left linking Beacon Grid to Zurich before Thursday noon",
                    ],
                    "hides": [
                        "Stinging exhaustion watching David Chen walk past her like a stranger",
                    ],
                    "must_not_know": [
                        "That Prof. Gert is about to uncover Beacon Grid's unredacted 2025 Massachusetts municipal grant appendix naming a legacy Zurich opt-out module",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias is putting on a brave face over forty-four hours while standing empty-handed",
                    ],
                },
            },
            "cause_and_effect": "Dr. Lukas Meier imposes a 14-day Bern grand-jury seal (blocking Keller via Exception #1) on the exact afternoon Judge Callahan grants Meridian a 10-day Suffolk protective order (blocking Nora via Exception #2) -> Because of that, Claire Hargrove moves smoothly toward Thursday DPU certification and Konrad heads north to Route 12 confronting genuine All-Is-Lost defeat.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Gloats cruelly in Nora's face about crushing them in court.",
                    "original_chosen_reaction": "Delivers the stamped order with genuine, respectful restraint, compliments Konrad for honoring his Bern censure cleanly, and frames her victory plainly as working winter heat over an unfinished hypothesis.",
                    "new_light_reframe": "Makes defeat sting twice as hard because Hargrove carries genuine dignity; setting up her seismic shock when she later discovers Chen lied to her.",
                    "voice_fingerprint_check": "Velvet prosecutorial poise ('entered zero adverse public lineage findings', 'working heat over an unfinished hypothesis', 'honorable hand').",
                },
                {
                    "character_id": "npc_david_chen",
                    "obvious_cliche_reaction": "Smirks smugly at Nora while walking past.",
                    "original_chosen_reaction": "Refuses to lift his eyes off the granite floor as he walks past his former student, revealing quiet moral rot beneath Ivy composure.",
                    "new_light_reframe": "One silent blocking choice communicates more inner cowardice than ten lines of villain dialogue.",
                    "voice_fingerprint_check": "Silent physical avoidance contrasted against Nora's stark line ('David did not even look at me walking down the hall').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Cold weathered calm; accepting real defeat without grasping for illegal shortcuts or losing respect for the law.",
                    "whole_life_pressure": "Five-hour evening rail and wet drive back north to Route 12 ahead of freezing rain.",
                    "sensory_perceptions": {
                        "sight": "David Chen's eyes fixed strictly on the wet granite floor; stamped Suffolk court slip resting beside Tobias's palm.",
                        "hearing": "Helene Keller's line clicking silent; Claire Hargrove's unhurried heels echoing away.",
                        "touch_and_kinesthetics": "Cold granite ledge bracing his hand.",
                        "smell": "Wet marble, wool coats, and Boston dusk rain.",
                        "taste": "Bitter stale rail coffee.",
                    },
                    "triggered_memories": ["Beat 39's Wednesday morning catastrophe when four walls fell at once; and knowing panic never solves an honest lock."],
                    "emotions": {"surface_emotion": "stark austere stillness", "hidden_underlying_emotion": "deep tired ache wanting to get home to Miriam and think cleanly once the noise stops"},
                    "needs": ["Ride north cleanly with Tobias and Nora without rushing a bad legal move", "Check on Miriam after Meridian's morning inquiry into her Stowe archive"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause temporarily quieted by lawful victories, yet a tiny trace of uneasiness lingers over why David Chen refused to look Nora in the eye.",
                    "whole_life_pressure": "Needs to sign off on Rachel Solis's Q3 final DPU table by tomorrow morning at nine.",
                    "sensory_perceptions": {
                        "sight": "David Chen's rigid profile beside her walking toward the revolving doors.",
                        "hearing": "Rain drumming hard against Tremont Street.",
                        "touch_and_kinesthetics": "Stamped Suffolk order crisp in her folder.",
                        "smell": "Wet stone and crisp paper.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Seeing witnesses who had nothing to hide look opposing counsel straight in the eye; and noticing David Chen just couldn't do it."],
                    "emotions": {"surface_emotion": "serene gracious victory", "hidden_underlying_emotion": "faint sharp prosecutorial question mark regarding David Chen's silent walk past Nora"},
                    "needs": ["Get Beacon Grid's Q3 table finalized cleanly tomorrow morning", "Close Thursday noon certification without drama"],
                    "intentions": "Ask David Chen casually in the car why he could not even greet his former doctoral student in the hallway.",
                    "internal_monologue": "Ten days from Judge Callahan and total silence out of Europe. We won Tuesday cleanly. So why did David Chen walk past Nora Lindholm like a man dodging a process server?",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact legally paused by Exception #2 yet burning quiet and undimmed beneath real fatigue.",
                    "whole_life_pressure": "Her wool coat is soaked through at the shoulders and she hasn't eaten since noon.",
                    "sensory_perceptions": {
                        "sight": "David Chen's bowed back disappearing through the brass revolving doors.",
                        "hearing": "Rain rattling the high corridor windows.",
                        "touch_and_kinesthetics": "Cold stamped copy of Judge Callahan's order heavy in her fingers.",
                        "smell": "Wet wool and floor polish.",
                        "taste": "Dry bitterness.",
                    },
                    "triggered_memories": ["Turning down $115,000 six hours ago only to watch both Basel and Connecticut lock shut by four o'clock."],
                    "emotions": {"surface_emotion": "bleak flat lucidity", "hidden_underlying_emotion": "stubborn cold refusal to regret keeping her name clean"},
                    "needs": ["Ride north to Montpelier with Tobias and hunt Massachusetts public archives with Prof. Gert tonight"],
                    "intentions": "Fold Judge Callahan's order cleanly inside her binder and head to North Station with Konrad and Tobias.",
                    "internal_monologue": "He could not even look at me. Both locks hit on the exact same afternoon, and somehow I still sleep better tonight than David Chen will.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned appellate calm refusing to break under a classic first-appearance status-quo order.",
                    "whole_life_pressure": "Train back to Montpelier leaves in thirty-five minutes from North Station.",
                    "sensory_perceptions": {
                        "sight": "Judge Callahan's signature neat at the bottom of page two.",
                        "hearing": "Nora asking plainly whether any unsealed document exists.",
                        "touch_and_kinesthetics": "Cold wet handle of his leather briefcase.",
                        "smell": "Wet marble and winter dusk.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Prof. Gert mentioning Massachusetts's 2025 open municipal grant archives yesterday evening at Route 12."],
                    "emotions": {"surface_emotion": "steady pragmatic grit", "hidden_underlying_emotion": "sharp respect for Hargrove's execution mixed with quiet hope in Gert's public-archive search"},
                    "needs": ["Get Konrad home to Miriam tonight", "Meet Prof. Gert at Montpelier's reading room early tomorrow to review what Massachusetts's 2025 grant archive holds"],
                    "intentions": "Lead Nora and Konrad quickly toward North Station before the evening rain turns into freezing sleet.",
                    "internal_monologue": "Bern sealed Basel; Suffolk sealed Elm City. Neither court has jurisdiction over Massachusetts's own 2025 public grant archive or Miriam's open Stowe data. Let us see what Gert found.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_residual_craft_conscience hardening into quiet steel after David Chen explicitly told her at 1:00 PM to apply a smoothing filter over the 14% opt-out outlier before tomorrow morning.",
                    "whole_life_pressure": "Wait until 6:00 PM so she can walk down to Porter Square and call Sarah Alvarez from her personal cell wholly off Meridian Wi-Fi.",
                    "sensory_perceptions": {
                        "sight": "The raw Q3 diagnostic residual table glowing quietly on her tenth-floor screen showing k = 0.142 intact.",
                        "hearing": "Soft click of Meridian's tenth-floor security doors locking for evening shift.",
                        "touch_and_kinesthetics": "Sarah Alvarez's card warm inside her coat pocket.",
                        "smell": "Dry office air and cooling peppermint tea.",
                        "taste": "Plain peppermint.",
                    },
                    "triggered_memories": ["David Chen smiling smoothly at 1:00 PM and saying, 'Just apply a standard seasonal smoothing pass to that step-three anomaly before Claire sees the final slide tomorrow.'"],
                    "emotions": {"surface_emotion": "composed quiet obedience", "hidden_underlying_emotion": "ice-cold statistical fury refusing to falsify her own table"},
                    "needs": ["Retain Sarah Alvarez cleanly tonight before touching a single checksum tomorrow morning"],
                    "intentions": "Shut down her workstation cleanly at 5:30 PM without touching a single file yet, and call Sarah Alvarez from Cambridge at 6:15 PM.",
                    "internal_monologue": "He actually told me to smooth a real fourteen-percent cliff out of a state utility filing. I am not touching a keystroke on this network tonight; at six-fifteen I call Sarah Alvarez.",
                    "offscreen_activity": "After David Chen explicitly instructs her at 1:00 PM to smooth the 14% Q3 opt-out outlier before Wednesday morning, Rachel Solis leaves her workstation untouched to avoid IT alerts and prepares to call Cambridge whistleblower attorney Sarah Alvarez off-site at 6:15 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s75},
        "player_handoff": {
            "active_dilemma": "Both Season 2 hooks hit their lawful exceptions on the same afternoon: Bern's criminal grand-jury seal locked Basel until December 1 and Judge Callahan's 10-day Suffolk protective order froze Connecticut's FOIA pages; leaving Claire Hargrove forty-four hours from automatic Thursday DPU certification.",
            "prompt": "Returning late to your Route 12 cedar cabin at 9:40 PM through freezing rain after dropping Nora and Tobias in Montpelier, finding Miriam awake beside the woodstove with her spotless public Stowe packet already sent to Meridian's counsel, how do you lay Tuesday's real defeat openly on the table and meet her warmth without armor?",
        },
    }
    beats.append((p75, b75))

    # =========================================================================
    # BEAT 76: Tue Nov 17, 2026 - 9:40 PM | Route 12 Cabin | "The Long Drive North"
    # INTIMACY SEQUENCE #2 PART A: 50% Non-Graphic Soft-Erotic Literary Prose (Tender Solidity in Defeat)
    # =========================================================================
    p76 = (
        "Advancing five hours and thirty minutes to 9:40 PM through freezing rain glazing Route 12 after dropping "
        "Nora and Tobias off in Montpelier, I hang my wet wool coat by the birch woodstove and lay Tuesday's complete "
        "ledger honestly across the pine planks beside Miriam's neatly copied Stowe transmittal sheet; making zero "
        "excuses and zero bravado as I tell her Bern's grand jury sealed Basel until December, Suffolk froze Elm "
        "City for ten days, and Claire Hargrove sits forty-four hours from certifying Beacon Grid unopposed. "
        "Standing by the rain-darkened window for a quiet beat, I turn back when Miriam rises from the table, "
        "catching her warm fingers gently in mine as she draws me away from the cold glass toward the stove."
    )
    s76 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Freezing rain clicks on glass. Miriam sets her Stowe receipt aside and eases Konrad's damp scarf off. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "low_amber_woodstove_glow_against_freezing_rain_glass",
                "atmosphere": "bruised_honest_adult_shelter_after_boston_double_loss",
            },
            cause="Konrad returns exhausted from Boston's double legal lock to Miriam's steady unarmored warmth",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "crisp_unflinching_dawn_alertness -> fierce_tender_grounded_closeness",
                "knowledge_gained": "bern_grand_jury_sealed_basel_and_suffolk_froze_elm_city_while_chen_merged_k_0_142_april_14",
                "physiological": "warm_flushed_unhurried_sensual_closeness_after_rain",
            },
            cause="Miriam absorbs Tuesday's twin legal setbacks without flinching and meets Konrad in unhurried adult intimacy",
        ),
        "",
        "MIRIAM",
        "Come away from that cold pane, Konrad. Look at your coat dripping on the floorboards; you spent five hours in freezing rain carrying two court seals and Nora's heartbreak all the way up Route Twelve. For what it is worth, Alder Ridge's interim chair sent my entire unredacted Stowe packet straight to Meridian's counsel at noon with a polite cover sheet, and their lawyers have not found one decimal out of place yet.",
        "And stop staring at the floor as if Tuesday ended the war. You did not lie, Nora did not bend for a hundred and fifteen thousand dollars, and a first-generation quant in Boston actually trusted your word enough to check April's commit log. Leave forty-four hours on the doorstep until sunrise. Look at me instead.",
        "",
        "She cups his cold cheeks, drawing his mouth softly onto hers with unhurried warmth. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "stark_weathered_all_is_lost_clarity -> quiet_anchored_tenderness",
            },
            cause="Miriam's unhurried warmth and fearless parity strip away Tuesday's freezing Boston exhaustion",
        ),
        "",
        "MIRIAM",
        "There... feel how quickly the chill leaves your skin when you stop fighting the corridor by yourself? Kiss me slower, Konrad, right along my lips, then down across my jaw and warm neck. Unbutton your wet shirt and let me slide my hands underneath onto the warmth of your shoulders.",
        "Mmm... yes, keep your palms right there along the curve of my waist and pull me close against you. Feel how steady my pulse sits against your mouth right below my collarbone? We are not rushing past a hard night, and nobody is keeping score in this cabin.",
        "",
        "His lips trace her throat while soft knit linen eases from her shoulder by the coals.",
        "",
        "MIRIAM",
        "Stay right against me on the quilts, Konrad. Warm skin, slow breath, your lips warm along my collarbone while freezing rain stays locked clean outside the cedar walls. No Boston corridors, no Swiss seals, just the two of us breathing evenly beside the birch coals until dawn. Tomorrow morning we pour dark Sumatran coffee, call Prof. Gert, and look straight at what Bern and Suffolk forgot to seal. Tonight just kiss me slowly, hold me warm, and let me keep you safe past midnight.",
    ])

    b76 = {
        "turn_metadata": {
            "beat_id": 76,
            "scene_title": "The Long Drive North",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-17T21:40:00Z",
            "in_world_day_label": "Tuesday, Nov 17, 2026, 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h 30m from 2026-11-17T16:10:00Z to Tuesday, Nov 17, 2026 at 9:40 PM UTC; Konrad returns from Boston through freezing rain.",
            "why_cut_here": "Cuts cleanly at the emotional-sensual crest of Intimacy Sequence #2 Part A; unhurried tenderness anchoring two equal adults amid genuine institutional defeat; setting up Beat 77's crisp HBO fade-to-black into Miriam's dawn breakthrough.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants Konrad to drop Tuesday's freezing corridor weight and let himself be held as an equal partner; Konrad needs honest shelter and clarity before Wednesday's decisive 24-hour sprint.",
                    "what_if_they_fail": "Defeat curdles into old Zurich isolation and tunnel vision.",
                    "why_now": "38 hours remain until Thursday noon's Massachusetts DPU certification deadline.",
                },
                "value_charge_flip": "inner_weather: rain_chilled_defeat -> deeply_anchored_mutual_strength",
                "active_opposition_and_clock": "38 hours until Thursday noon DPU clock; Bern grand-jury seal and Suffolk protective order both locked tight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto genuine adult closeness and clear judgment when every formal European and Connecticut channel just slammed shut.",
            "pressure_and_dilemma": "Accepting tonight's stillness without surrendering Thursday noon; trusting that rested, clear eyes at dawn will spot the seam both court orders missed.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Legally suppressed under Bern's 14-day criminal grand-jury seal until December 1.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Legally paused under Judge Callahan's 10-day Suffolk protective order covering Elm City's FOIA tables.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~32.97h / 72.0h) toward Thursday noon while Hargrove prepares to finalize Q3 slides tomorrow morning.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Off-screen in Cambridge tonight, Rachel Solis already retained whistleblower attorney Sarah Alvarez and is preparing her lawful morning response to Chen's smoothing order.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Alder Ridge's interim chair transmitted her complete spotless Stowe packet to Meridian's counsel at noon",
                        "Bern's grand jury sealed Basel until December 1 and Suffolk froze Elm City's FOIA pages for ten days",
                        "David Chen solo-merged k = 0.142 on April 14 and Rachel Solis confirmed it before Claire intervened",
                    ],
                    "falsely_believes": [
                        "Prof. Gert's 2025 Massachusetts grant search probably has not turned up anything decisive yet",
                    ],
                    "hides": [
                        "A quiet glimmering intuition already forming at the back of her mind about what NEITHER Bern nor Suffolk sealed; kept calmly for morning coffee",
                    ],
                    "must_not_know": [
                        "That Rachel Solis just completed a privileged evening consultation with Cambridge whistleblower counsel Sarah Alvarez",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad needs warm skin, honest stillness, and uninterrupted sleep far more than another midnight strategy session",
                    ],
                },
            },
            "cause_and_effect": "Tuesday's twin legal seals leave Konrad weathered and empty-handed -> Because of that, returning honestly to Miriam without armor restores clarity and emotional parity, setting up Beat 77's fade-to-black dawn breakthrough.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a rallying wartime speech telling Konrad they will definitely win tomorrow.",
                    "original_chosen_reaction": "Takes off his wet scarf, refuses false bravado while naming three real honest facts that held Tuesday, and draws him into slow, unhurried physical tenderness beside the coals.",
                    "new_light_reframe": "Distinguishes Intimacy Sequence #2 sharply in mood from Beat 70; darker weather, deeper vulnerability, steady mutual shelter.",
                    "voice_fingerprint_check": "Quiet warm realism ('coat dripping on the floorboards', 'leave forty-four hours on the doorstep until sunrise', 'what Bern and Suffolk forgot to seal').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Boston's cold exhaustion melting cleanly into deep gratitude and quiet physical presence.",
                    "whole_life_pressure": "Freezing rain rattling the roof tin outside; wet boots drying beside the hearthstone.",
                    "sensory_perceptions": {
                        "sight": "Amber firelight warming Miriam's collarbone and quiet smiling eyes; her stamped Stowe transmittal resting cleanly on pine.",
                        "hearing": "Freezing rain tapping cedar eaves; her low soft voice beside his ear.",
                        "touch_and_kinesthetics": "Her warm palms cupping his cold cheeks; soft knit linen easing off her shoulder.",
                        "smell": "Birch hearth smoke, damp wool, and warm skin.",
                        "taste": "Soft warmth of her mouth.",
                    },
                    "triggered_memories": ["Beat 48's cabin night right after his campus appeal died; knowing how deeply unarmored warmth clears the mind for dawn."],
                    "emotions": {"surface_emotion": "quiet anchored relief", "hidden_underlying_emotion": "profound love knowing he never has to carry a hard loss alone again"},
                    "needs": ["Hold Miriam unhurriedly through the freezing rain and wake clear-headed for Wednesday"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly unconditioned devotion and clear, unhurried adult strength; zero active triggers.",
                    "whole_life_pressure": "Her Stowe seminar colloquium slides sit finished beside the door for Wednesday afternoon.",
                    "sensory_perceptions": {
                        "sight": "Konrad's shoulders finally relaxing away from the cold windowpane.",
                        "hearing": "Birch settling softly inside the cast-iron stove; rain freezing softly against glass.",
                        "touch_and_kinesthetics": "His warm hands settling along her waist; his slow kisses across her jaw and throat.",
                        "smell": "Rain-chilled wool, woodsmoke, and clean cotton.",
                        "taste": "Warm lips.",
                    },
                    "triggered_memories": ["Walking out of Briggs Coffee Roasters beside Konrad on October 31 knowing ordinary honest days were worth every fight."],
                    "emotions": {"surface_emotion": "fierce tender calm", "hidden_underlying_emotion": "deep serene certainty that tomorrow morning's light will show them the unsealed path"},
                    "needs": ["Warm Konrad cleanly beside the hearth and rest beside him until dawn"],
                    "intentions": "Draw Konrad onto the quilts beside the woodstove and save Wednesday's public-domain insight for morning coffee.",
                    "internal_monologue": "Rest tonight, Konrad. Bern sealed Basel and Suffolk sealed Connecticut, and neither court touched my Stowe data or your October twenty-first receipt. That can wait until seven o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry New England persistence paying off late at night over state municipal archives.",
                    "whole_life_pressure": "Reading glasses slipping slightly down his nose at 9:40 PM while Ruth makes chamomile tea in the next room.",
                    "sensory_perceptions": {
                        "sight": "Appendix D of Massachusetts's 2025 Beacon Grid municipal grant PDF glowing bright on his home monitor; explicitly citing 'Zurich Legacy Opt-Out Module v2.4'.",
                        "hearing": "Freezing rain ticking against his study window; his home laser printer whirring cleanly.",
                        "touch_and_kinesthetics": "Warm crisp paper sliding off the printer tray.",
                        "smell": "Warm toner and chamomile tea.",
                        "taste": "Mild honey tea.",
                    },
                    "triggered_memories": ["Catching a vendor hiding an identical grant appendix footnote back in 2011."],
                    "emotions": {"surface_emotion": "dry triumphant satisfaction", "hidden_underlying_emotion": "quiet joy knowing neither Bern nor Suffolk can seal Massachusetts's own 2025 public state grant server"},
                    "needs": ["Let Konrad and Miriam sleep tonight and call them right at 7:15 AM tomorrow morning"],
                    "intentions": "Print three clean certified copies of Massachusetts's 2025 Beacon Grid Grant Appendix D and save the phone call for 7:15 AM.",
                    "internal_monologue": "Appendix D, page forty-one: 'Zurich Legacy Opt-Out Parameter Module, version two-point-four.' Public state server, completely unsealed. Let them sleep until seven.",
                    "offscreen_activity": "At home in Vermont, Prof. Gert locates Massachusetts's unredacted 2025 Beacon Grid municipal grant PDF on an open state server, printing Appendix D page 41 naming 'Zurich Legacy Opt-Out Module v2.4' to deliver at dawn.",
                },
            ],
        },
        "screenplay_beat": {"script": s76},
        "player_handoff": {
            "active_dilemma": "Unhurried warmth beside the stove restores steady clarity amid freezing rain and Tuesday's twin legal locks; while off-screen Prof. Gert has just pulled an unsealed 2025 Massachusetts municipal grant appendix off a public state server.",
            "prompt": "Cutting cleanly across a nine-hour-and-thirty-minute overnight fade-to-black into bright cold Wednesday dawn at 7:10 AM as Miriam lays out what NEITHER Bern nor Suffolk sealed right before Prof. Gert calls on speaker from Montpelier, how do you pivot from morning stillness into Wednesday's lawful public-domain counterstrike?",
        },
    }
    beats.append((p76, b76))

    return beats


def build_beats_77_to_80() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 77-80 (Episode 4: The Export Trial)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 77: Wed Nov 18, 2026 - 7:10 AM | Route 12 Cabin | "The Public Domain Hash"
    # INTIMACY SEQUENCE #2 PART B: 50% Crisp HBO Fade-to-Black -> Morning Aftermath & Breakthrough!
    # =========================================================================
    p77 = (
        "Cutting cleanly past a nine-hour-and-thirty-minute overnight fade-to-black into bright cold Wednesday dawn "
        "at 7:10 AM as ice glints bright across the Route 12 pines, I toast two thick slices of Ruth's sourdough "
        "beside fresh mugs of plain Briggs dark Sumatran coffee while Miriam sits across the sunlit pine table in "
        "her wool cardigan with her clear morning gaze resting on our two court slips from Tuesday. Listening cleanly "
        "as she names the exact public-domain gap neither Bern nor Suffolk sealed, I tap speaker when Prof. Gert's "
        "morning call rings in from the Montpelier Public Reading Room."
    )
    s77 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Sharp November sun cuts across toasted sourdough and two steaming Briggs mugs. Miriam lays her spotless Stowe transmittal receipt beside Konrad's October twenty-first Bern public filing slip just as Prof. Gert's call lights the speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "clear_icelit_wednesday_morning_sun_across_pine_table",
                "atmosphere": "lucid_morning_after_breakthrough_turning_defeat_into_lawful_counterstrike",
            },
            cause="Clear Wednesday dawn brings a wholly lawful public-domain breakthrough after Tuesday's twin court seals",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "fierce_tender_grounded_closeness -> razor_luminous_morning_clarity",
            },
            cause="Miriam identifies the exact public-domain documents untouched by either Bern's grand-jury seal or Judge Callahan's order",
        ),
        "",
        "MIRIAM",
        "Eat your toast while it is hot, Konrad, and look at what is sitting right in plain daylight between our coffee cups. Bern's grand-jury seal blocks Helene Keller from publishing new Swiss export ledgers until December first. Judge Callahan's Suffolk protective order blocks Nora from publishing Elm City's Connecticut FOIA columns for ten days. Neither court on either side of the Atlantic sealed one syllable of my June 2026 public-domain Stowe dataset, and neither court sealed your already-public October twenty-first Bern sworn hash receipt naming k equals 0.142.",
        "We do not need a single sealed sheet to put the math in front of Massachusetts tomorrow morning. Wait, answer Prof. Gert first; he never calls at seven-twelve unless he found ink on an open state shelf.",
        "",
        "Prof. Gert's dry cheerful voice rings clearly off the speaker beside the butter dish. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "serene_enduring_dignity -> brisk_shrewd_triumph",
                "knowledge_gained": "massachusetts_2025_public_grant_appendix_d_page_41_names_zurich_legacy_opt_out_module_v2_4",
            },
            cause="Prof. Gert uncovers Massachusetts's own unsealed 2025 Beacon Grid municipal grant Appendix D naming Zurich Legacy Opt-Out Module v2.4",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ma_2025_grant_appendix_d",
            magnitude=100,
            changes={
                "ownership_possession": "npc_prof_gert_certified_printout_at_montpelier_reading_room",
                "spatial_location": "montpelier_reading_room_oak_table",
                "functional_or_digital_state": "unsealed_2025_massachusetts_state_grant_appendix_d_page_41_explicitly_listing_zurich_legacy_opt_out_module_v2_4",
            },
            cause="Prof. Gert pulls Massachusetts's unredacted 2025 Beacon Grid grant appendix off an open state archive server",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Good morning, you two, and forgive the early bell. Vendors always remember to seal their 2026 compliance audits and completely forget their original 2025 state grant applications sitting on public Massachusetts servers. Turn your ears to Appendix D, page forty-one of Meridian Civic Labs' initial 2025 Beacon Grid municipal grant proposal, filed four months before Claire Hargrove ever left the Attorney General's office.",
        "Line nine reads verbatim: 'Behavioral enrollment retention powered by Zurich Legacy Opt-Out Module, version two-point-four.' Public Massachusetts state record, zero trade-secret stamp, wholly outside Judge Callahan's Connecticut order, and wholly outside Bern's grand-jury seal. Tobias and Nora are already at the Montpelier reading room pulling certified state timestamps off the portal.",
        "",
        "Miriam lifts her Briggs coffee mug cleanly across the sunlit wood, smiling dryly at Konrad. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "quiet_anchored_tenderness -> razor_clear_wednesday_resolve",
                "knowledge_gained": "massachusetts_2025_grant_appendix_d_names_zurich_module_v2_4_outside_both_court_seals",
            },
            cause="Konrad sees three wholly unsealed public-domain pillars locking together cleanly ahead of Thursday noon",
        ),
        "",
        "MIRIAM",
        "Three wholly lawful public-domain pillars: Massachusetts's own 2025 Appendix D proving Zurich lineage, my spotless seventy-nine-percent Stowe benchmark proving honest defaults do not need hidden friction, and your public October twenty-first Bern hash naming k equals 0.142. Not one court seal violated anywhere. Grab your coat, Konrad. Let us meet Prof. Gert, Tobias, and Nora at the Montpelier reading room before noon.",
    ])

    b77 = {
        "turn_metadata": {
            "beat_id": 77,
            "scene_title": "The Public Domain Hash",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-11-18T07:10:00Z",
            "in_world_day_label": "Wednesday, Nov 18, 2026, 7:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 30 minutes",
            "calendar_check": "Advances monotonically +9h 30m via overnight FADE TO BLACK from 2026-11-17T21:40:00Z to Wednesday, Nov 18, 2026 at 7:10 AM UTC; 28 hours 50 minutes until Thursday noon DPU deadline.",
            "why_cut_here": "Cuts cleanly after Intimacy Sequence #2's crisp HBO fade-to-black resolves into a wholly lawful, grounded three-pillar public-domain breakthrough untouched by either Bern's criminal grand-jury seal or Judge Callahan's Suffolk protective order.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam, Prof. Gert, and Konrad want a 100% lawful, unsealed public-domain dossier to challenge Meridian's Thursday DPU certification without breaching Bern's grand-jury seal or Suffolk's court order.",
                    "what_if_they_fail": "Meridian certifies Beacon Grid unopposed in 28 hours.",
                    "why_now": "Twenty-eight hours and fifty minutes left on trg_sanitized_lineage_clause's 72-hour Massachusetts DPU clock.",
                },
                "value_charge_flip": "lawful_ammunition: empty_handed_under_double_seal -> three_unassailable_public_domain_pillars",
                "active_opposition_and_clock": "28.8h remaining on trg_sanitized_lineage_clause; Bern seal and Suffolk protective order strictly honored.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Turning Tuesday's double court seal from a dead end into a strictly lawful public-domain filing requires assembling unimpeachable state, empirical, and public-hash proof before Thursday morning.",
            "pressure_and_dilemma": "Even with Massachusetts's 2025 Appendix D naming Zurich Legacy Opt-Out Module v2.4, Claire Hargrove will argue Dr. David Chen scrubbed it out in April 2026; meaning they still need live proof of whether 2026 production code kept k = 0.142.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Remains legally suppressed under Bern's 14-day criminal grand-jury seal; respected 100% with zero Basel files touched.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains legally paused under Judge Callahan's 10-day Suffolk protective order; respected 100% with zero Elm City FOIA columns touched.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking cleanly (~42.47h / 72.0h); Massachusetts's own unsealed 2025 Appendix D directly strikes Hargrove's 'cleanly severed' representation from a public state record she cannot seal.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "In Boston this morning at 9:00 AM, Rachel Solis is about to face David Chen's final Q3 smoothing order after consulting Cambridge whistleblower counsel Sarah Alvarez.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Neither Bern's grand-jury seal nor Suffolk's protective order covers her June 2026 public Stowe dataset or Konrad's October 21 Bern sworn receipt",
                        "Prof. Gert uncovered Massachusetts's unsealed 2025 Beacon Grid Grant Appendix D page 41 naming Zurich Legacy Opt-Out Module v2.4",
                    ],
                    "falsely_believes": [
                        "They will have to rely solely on public-domain documents without hearing from Rachel Solis again before Thursday",
                    ],
                    "hides": [
                        "Quiet bright joy seeing Prof. Gert's dry scholarly persistence crack open a $42M Boston filing from a Vermont public library desk",
                    ],
                    "must_not_know": [
                        "That Rachel Solis is about to refuse Chen's smoothing order at 9:00 AM in Boston and preserve a SHA-256 residual checksum",
                    ],
                    "nested_tom": [
                        "Miriam believes Claire Hargrove never read page 41 of Meridian's 2025 grant appendix because it was filed four months before Hargrove left the AG's office",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Massachusetts's 2025 Beacon Grid municipal grant Appendix D page 41 explicitly names Zurich Legacy Opt-Out Module v2.4",
                        "Tobias and Nora are already printing certified state archive timestamps at the Montpelier Public Reading Room",
                    ],
                    "falsely_believes": [
                        "Meridian's internal team is staying completely unified behind David Chen today",
                    ],
                    "hides": [
                        "Deep quiet satisfaction proving an unsalaried retired professor can still read a public state appendix better than a Back Bay law firm",
                    ],
                    "must_not_know": [
                        "That Rachel Solis is calling Tobias's Vermont Bar line from Sarah Alvarez's Cambridge office this afternoon",
                    ],
                    "nested_tom": [
                        "Gert believes Claire Hargrove will feel a very cold shock when she reads page 41 tomorrow morning",
                    ],
                },
            },
            "cause_and_effect": "Overnight rest restores sharp perspective -> Because of that, Miriam identifies the unsealed public-domain seam right as Prof. Gert calls with Massachusetts's unsealed 2025 Beacon Grid Grant Appendix D naming Zurich Legacy Opt-Out Module v2.4, forging three wholly lawful pillars for Wednesday's Montpelier assembly.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Shouts excitedly that they found a smoking gun to destroy Meridian.",
                    "original_chosen_reaction": "Apologizes dryly for the 7:12 AM ring, explains calmly that vendors always forget their original public state grant PDFs, and notes the exact four-month gap before Claire Hargrove joined Meridian.",
                    "new_light_reframe": "Reinforces realistic institutional continuity and Gert's crisp New England voice.",
                    "voice_fingerprint_check": "Dry archival mastery ('forgive the early bell', 'four months before Claire Hargrove ever left the Attorney General's office', 'zero trade-secret stamp').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Worries anxiously about whether Judge Callahan will still punish them.",
                    "original_chosen_reaction": "Tells Konrad to eat his toast hot first, maps both court orders with surgical jurisdictional clarity, and lifts her Briggs coffee mug cleanly to launch Wednesday's work.",
                    "new_light_reframe": "Shows morning-after emotional warmth flowing seamlessly into razor intellectual partnership.",
                    "voice_fingerprint_check": "Crisp warm poise ('eat your toast while it is hot', 'not one court seal violated anywhere', 'public-domain pillars').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear rested intellectual flow; fully honoring both court seals and his own Swiss censure while assembling an airtight lawful counter-brief.",
                    "whole_life_pressure": "Ice glazing the gravel lane outside; needs twenty minutes to reach Montpelier Public Reading Room cleanly.",
                    "sensory_perceptions": {
                        "sight": "Bright winter sun warming Ruth's toasted sourdough and two plain Briggs mugs; Miriam's spotless Stowe transmittal beside his October 21 Bern receipt.",
                        "hearing": "Prof. Gert reading line nine of Appendix D verbatim over the speakerphone.",
                        "touch_and_kinesthetics": "Warm ceramic mug steady in his hand.",
                        "smell": "Fresh dark Sumatran coffee, warm sourdough toast, and crisp frost.",
                        "taste": "Rich black coffee and salted butter.",
                    },
                    "triggered_memories": ["Beat 64's November 1 morning table; sourdough, honest Briggs coffee, and Prof. Gert backing honest work off-campus."],
                    "emotions": {"surface_emotion": "sharp rested clarity", "hidden_underlying_emotion": "deep quiet joy realizing how cleanly real teamwork beats solitary schemes"},
                    "needs": ["Assemble the three public-domain pillars with Gert, Nora, Tobias, and Miriam at Montpelier Public Reading Room", "See whether Claire Hargrove can answer 2025 Appendix D tomorrow morning"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Luminous unconditioned partnership and clear scholarly purpose.",
                    "whole_life_pressure": "Her Stowe seminar colloquium runs 4:00 PM today at Alder Ridge, so she can spend late morning through early afternoon at Montpelier's public reading room.",
                    "sensory_perceptions": {
                        "sight": "Sunlight catching frost on cedar eaves; Konrad's rested clear focus across the pine planks.",
                        "hearing": "Prof. Gert's dry chuckle clicking off the speakerphone.",
                        "touch_and_kinesthetics": "Warm wool cardigan snug across her shoulders.",
                        "smell": "Dark Sumatran coffee and toasted sourdough.",
                        "taste": "Warm coffee.",
                    },
                    "triggered_memories": ["Last night beside the woodstove when she chose to let Konrad sleep before naming the public-domain seam."],
                    "emotions": {"surface_emotion": "bright wry steadiness", "hidden_underlying_emotion": "deep quiet pride watching every honest piece from Season 1 carry weight in daylight"},
                    "needs": ["Meet Gert, Nora, and Tobias at Montpelier Public Reading Room cleanly before her 4:00 PM colloquium"],
                    "intentions": "Clear the breakfast mugs, pack her Stowe dataset and transmittal receipt, and drive into Montpelier with Konrad.",
                    "internal_monologue": "Public state appendix, open Stowe dataset, and October twenty-first's public Bern hash. Claire Hargrove sealed every door except the front one.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet seasoned satisfaction seeing public-archive discipline hold the line.",
                    "whole_life_pressure": "Stiff knee eased by a hot wool lap blanket while sorting certified Massachusetts portal printouts beside Tobias and Nora.",
                    "sensory_perceptions": {
                        "sight": "Certified state timestamp bright atop page 41 of Appendix D.",
                        "hearing": "Tobias tapping rapidly on his Massachusetts DPU e-filing template.",
                        "touch_and_kinesthetics": "Warm brass desk lamp glowing over oak.",
                        "smell": "Fresh printer ink and municipal library cedar.",
                        "taste": "Hot ginger tea.",
                    },
                    "triggered_memories": ["Standing in the ethics chamber four weeks ago deciding an honest shelf was worth more than a pension supplement."],
                    "emotions": {"surface_emotion": "dry genial calm", "hidden_underlying_emotion": "quiet exhilaration waiting for Konrad and Miriam to arrive"},
                    "needs": ["Help Tobias finalize the Massachusetts DPU public-interest intervention packet cleanly by afternoon"],
                    "intentions": "Cross-check Appendix D's version 2.4 module citations against Nora's public Brunner abstract until Konrad and Miriam arrive.",
                    "internal_monologue": "Four months before Claire Hargrove left the Attorney General's office. Wait until she realizes David Chen buried that footnote from her too.",
                    "offscreen_activity": "At Montpelier Public Reading Room, Prof. Gert, Tobias, and Nora compile certified state timestamps for Massachusetts's 2025 Beacon Grid Grant Appendix D ahead of Konrad and Miriam's arrival.",
                },
            ],
        },
        "screenplay_beat": {"script": s77},
        "player_handoff": {
            "active_dilemma": "Miriam's morning insight and Prof. Gert's discovery of Massachusetts's unsealed 2025 Grant Appendix D (naming Zurich Legacy Opt-Out Module v2.4) assemble three wholly lawful public-domain pillars untouched by Bern or Suffolk; yet proving 2026 code still runs k = 0.142 remains the final link.",
            "prompt": "Seven hours and twenty minutes later at 2:30 PM at the Montpelier Public Reading Room as you, Miriam, Nora, Tobias, and Prof. Gert finalize Thursday's Massachusetts DPU public-interest packet; completely off-campus and strictly compliant with every court seal; how do you respond when Tobias's Vermont Bar line rings from Cambridge whistleblower counsel Sarah Alvarez's office with Rachel Solis on the line?",
        },
    }
    beats.append((p77, b77))

    # =========================================================================
    # BEAT 78: Wed Nov 18, 2026 - 2:30 PM | Montpelier Public Reading Room | "The Somervillian Checksum"
    # trg_residual_craft_conscience FIRES! Rachel preserves SHA-256 checksum & triggers IT review!
    # =========================================================================
    p78 = (
        "Advancing seven hours and twenty minutes to 2:30 PM inside the Montpelier Public Reading Room strictly "
        "off-campus, I finish auditing every footnote of Tobias's Massachusetts DPU public-interest intervention "
        "packet beside Miriam, Nora, and Prof. Gert; verifying that zero Bern-sealed Basel pages and zero Suffolk-"
        "sealed Connecticut FOIA columns appear anywhere in the binder. When Tobias's Vermont Bar referral phone "
        "lights up with Cambridge whistleblower attorney Sarah Alvarez's office and Tobias places the privileged "
        "call on speaker beside our oak table, I listen quietly without asking Rachel Solis to risk a single unlawful "
        "step as she tells us what happened at nine o'clock this morning in Back Bay."
    )
    s78 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON",
        "",
        "Afternoon winter sun slants across three bound DPU intervention packets on oak. Tobias taps speaker cleanly beside Sarah Alvarez's Cambridge office number as Rachel Solis's taut, composed voice fills the quiet alcove. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "crisp_wednesday_afternoon_sun_across_bound_dpu_packets",
                "atmosphere": "electrified_lawful_convergence_ahead_of_thursday_boston_hearing",
            },
            cause="All five assemble Thursday's spotless public-domain packet right as Rachel Solis calls from her Cambridge whistleblower lawyer's office",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Ms. Alvarez is sitting right beside me on this line, Mr. Marsh, so every word follows Massachusetts whistleblower protection statute chapter one-forty-nine. At nine o'clock this morning, Dr. David Chen came to my workstation and ordered me in writing to run a moving-average smoothing pass over Beacon Grid's Q3 opt-out table to flatten the fourteen-percent cliff before Claire Hargrove locked tomorrow's DPU certification slides.",
        "I refused to falsify my own residual table. Before I logged out cleanly, I generated a read-only SHA-256 timestamped cryptographic checksum of the raw aggregate step-three table showing k equals 0.142 intact, containing zero customer names, zero addresses, and zero proprietary client code. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_residual_craft_conscience",
            trigger_id="trg_residual_craft_conscience",
            targets=["npc_rachel_solis"],
            magnitude=100,
            changes={
                "activation_status": "firing",
                "intensity_level": "sovereign_craft_refusal_preserving_zero_pii_sha256_checksum_under_whistleblower_counsel",
            },
            cause="Rachel Solis refuses David Chen's written smoothing order and preserves a zero-PII SHA-256 timestamped checksum of the 14% opt-out cliff under Cambridge counsel",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_rachel_sha256_checksum",
            magnitude=100,
            changes={
                "ownership_possession": "npc_rachel_solis_and_whistleblower_counsel_sarah_alvarez_sealed_envelope",
                "spatial_location": "cambridge_whistleblower_law_office_safe",
                "functional_or_digital_state": "zero_pii_sha256_timestamped_checksum_proving_live_2026_k_0_142_cliff_in_beacon_grid",
            },
            cause="Rachel generates an unedited zero-PII SHA-256 cryptographic checksum of Beacon Grid's Q3 opt-out residual cliff",
        ),
        "Ten minutes later, Meridian's automated IT compliance alert flagged my checksum query, and Claire Hargrove placed me on paid administrative IT review pending internal investigation. I still have my Somerville mortgage and my stomach is in knots, Konrad, yet Sarah Alvarez already served Meridian's general counsel a formal statutory whistleblower non-retaliation notice at noon. Claire cannot fire me for preserving evidence of a material misstatement on a state utility filing.",
        "",
        "Nora lets out a sharp, quiet breath across the oak table, leaning toward the speakerphone. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=75,
            changes={
                "location": "cambridge_whistleblower_law_office",
                "emotional": "austere_conflicted_craft_resolve -> taut_unbowed_dignity",
                "social_relational": "placed_on_paid_admin_it_review_protected_by_ma_statutory_whistleblower_notice",
            },
            cause="Rachel absorbs paid administrative IT review while shielded cleanly by Massachusetts statutory whistleblower notice",
        ),
        "",
        "NORA",
        "You held your standard without stealing one line of client code or one customer name, Dr. Solis. Tell Ms. Alvarez we found Massachusetts's own unsealed 2025 Beacon Grid Grant Appendix D naming Zurich Legacy Opt-Out Module version two-point-four. Tobias files that public-domain packet tomorrow morning at ten-forty-five sharp.",
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Then hold two seats behind the public rail before noon, Ms. Lindholm. Sarah Alvarez and I are bringing the sealed SHA-256 checksum envelope straight to the Massachusetts Department of Public Utilities hearing room tomorrow at twelve sharp. One more thing before I hang up: when Claire placed me on administrative review at eleven, she had NOT seen David Chen's nine AM email ordering me to smooth the table. Wait until she realizes who actually lied to her.",
        "",
        "The line clicks silent. Prof. Gert caps his pen cleanly across Massachusetts's 2025 Appendix D as Miriam reaches across to clasp Konrad's wrist once in plain afternoon sun. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "knowledge_gained": "rachel_solis_preserved_zero_pii_sha256_checksum_under_counsel_and_will_attend_thursday_dpu_noon",
            },
            cause="Konrad learns Rachel Solis preserved the live 2026 checksum cleanly under statutory protection and will appear at Thursday's DPU session",
        ),
        "",
        "PROF. GERT",
        "Take the evening express back to Boston tonight, Konrad, Tobias, Nora. Tomorrow at ten-forty-five, Claire Hargrove reads page forty-one of her own firm's 2025 state grant, and forty-five minutes later her senior statistician walks through the oak doors with a cryptographic checksum.",
    ])

    b78 = {
        "turn_metadata": {
            "beat_id": 78,
            "scene_title": "The Somervillian Checksum",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2026-11-18T14:30:00Z",
            "in_world_day_label": "Wednesday, Nov 18, 2026, 2:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 20 minutes",
            "calendar_check": "Advances monotonically +7h 20m from 2026-11-18T07:10:00Z to Wednesday, Nov 18, 2026 at 2:30 PM UTC; 21 hours 30 minutes until Thursday noon DPU deadline.",
            "why_cut_here": "Cuts cleanly after trg_residual_craft_conscience fires with maximum realism: Rachel refuses Chen's written smoothing order, preserves a zero-PII SHA-256 checksum honoring Exception #1, survives Claire's IT alert by retaining Cambridge counsel Sarah Alvarez BEFORE generating the hash (navigating Exception #2 cleanly!), and commits to appearing at Thursday's DPU session.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rachel Solis wants to protect her statistical integrity and Somerville home legally under Massachusetts whistleblower law; Konrad, Tobias, Nora, Miriam, and Gert want every piece of Thursday's Boston DPU filing 100% lawful and airtight.",
                    "what_if_they_fail": "Meridian discredits the 2025 grant appendix as obsolete legacy code scrubbed in April 2026.",
                    "why_now": "Twenty-one and a half hours until Thursday noon's Massachusetts DPU certification deadline.",
                },
                "value_charge_flip": "live_2026_proof: missing_bridge -> zero_pii_sha256_checksum_coming_to_dpu_under_whistleblower_shield",
                "active_opposition_and_clock": "21.5 hours left on trg_sanitized_lineage_clause; Rachel on paid administrative IT review; Claire Hargrove still unaware of Chen's 9:00 AM written smoothing order.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Rachel Solis just paid a terrifying real-world professional price (paid administrative IT review under Claire Hargrove's eye) to preserve the exact 2026 mathematical proof linking Beacon Grid to Page 17.",
            "pressure_and_dilemma": "Tomorrow at 10:45 AM in Boston, Tobias files the spotless public-domain packet right in front of Claire Hargrove and Dr. David Chen; triggering an unpredictable collision when Hargrove discovers her own advisory chair lied to her before noon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Strictly respected under Bern's 14-day grand-jury seal; though off-screen prosecutor Dr. Lukas Meier's grand jury is tracing Martin Lindqvist's export servers straight toward Back Bay.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Strictly respected under Judge Callahan's 10-day Suffolk protective order; zero Elm City FOIA columns enter Thursday's DPU packet.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Ticking sharply (~49.8h / 72.0h); Hargrove already received Sarah Alvarez's statutory whistleblower notice at noon and is about to collide head-on with 2025 Appendix D tomorrow morning.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "firing",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Fires cleanly honoring Exception #1 (zero PII, zero client code theft), navigating Exception #2 (retained Sarah Alvarez BEFORE Meridian's IT alert fired), and honoring Hard Invariant #1 (pure statistical integrity with zero parlor pressure from Konrad).",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": [
                        "David Chen ordered her in writing at 9:00 AM to smooth Q3's 14% opt-out cliff",
                        "Sarah Alvarez served Meridian a Massachusetts Chapter 149 whistleblower non-retaliation notice at noon",
                        "Tobias is filing Massachusetts's unsealed 2025 Grant Appendix D at 10:45 AM tomorrow",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove will try to bury the whole matter defensively tomorrow rather than turning openly on David Chen",
                    ],
                    "hides": [
                        "Real physical exhaustion and mortgage fear held firmly beneath quiet first-generation Michigan pride",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove is already about to subpoena Konrad's 2024 Swiss pages and demand a full 14-day public DPU evidentiary hearing tomorrow",
                    ],
                    "nested_tom": [
                        "Rachel believes Claire Hargrove had no idea about Chen's 9:00 AM smoothing email when Claire placed her on administrative review at 11:00 AM",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Rachel preserved a zero-PII SHA-256 checksum showing live 2026 k = 0.142 under Massachusetts whistleblower counsel",
                        "Rachel and Sarah Alvarez will arrive at the DPU hearing room at 12:00 PM tomorrow",
                    ],
                    "falsely_believes": [
                        "Once Claire Hargrove sees 2025 Appendix D and Rachel's checksum tomorrow, Meridian will simply withdraw Beacon Grid and concede cleanly",
                    ],
                    "hides": [
                        "Deep surging relief realizing walking away from the Belmont Chair saved her from sitting beside a man who emailed a smoothing order in writing",
                    ],
                    "must_not_know": [
                        "That Bern's grand jury is about to serve a mutual-legal-assistance subpoena straight onto Meridian's Boston servers tomorrow at noon",
                    ],
                    "nested_tom": [
                        "Nora believes Rachel will stand wholly unshakeable beside Sarah Alvarez tomorrow",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Her spotless Stowe 79% dataset sits cleanly inside Tobias's public-domain DPU packet",
                        "Konrad, Tobias, and Nora are taking the evening express back to Boston while she presents her 4:00 PM Stowe colloquium at Alder Ridge",
                    ],
                    "falsely_believes": [
                        "Konrad's role tomorrow in Boston will stay strictly that of a quiet unaffiliated observer behind the public rail",
                    ],
                    "hides": [
                        "Quiet fierce affection wishing she could ride down with him tonight instead of presenting her 4:00 PM seminar talk",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove is about to serve Konrad a Massachusetts administrative evidentiary subpoena tomorrow at noon",
                    ],
                    "nested_tom": [
                        "Miriam believes Claire Hargrove is far too smart to collapse quietly when cornered tomorrow",
                    ],
                },
            },
            "cause_and_effect": "David Chen puts a Q3 smoothing order in writing at 9:00 AM -> Because of that, trg_residual_craft_conscience fires cleanly on Rachel Solis under Cambridge whistleblower counsel Sarah Alvarez, yielding a lawful zero-PII SHA-256 checksum timed to converge with Tobias's 10:45 AM public-domain DPU filing tomorrow in Boston.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Boasts heroically that she hacked Meridian's servers and emailed everything to the Boston Globe.",
                    "original_chosen_reaction": "Admits bluntly her stomach is in knots over her Somerville mortgage, details her strictly zero-PII SHA-256 checksum under Chapter 149 statutory whistleblower counsel, and calmly observes that Claire Hargrove did not even know about Chen's 9:00 AM email.",
                    "new_light_reframe": "Elevates the legal realism to peak prestige-drama sharpness while setting up Beat 79's explosive Claire-vs-Chen reckoning.",
                    "voice_fingerprint_check": "Grounded quantitative-legal realism ('read-only SHA-256 timestamped cryptographic checksum', 'zero customer names', 'my stomach is in knots').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Offers to accompany them to Boston and deliver a fiery speech to the utility board.",
                    "original_chosen_reaction": "Caps his pen cleanly beside the public-domain binder, stays put in Vermont to guard the Montpelier shelf and attend Miriam's 4:00 PM Stowe colloquium, and sends the three younger adults cleanly onto the evening train.",
                    "new_light_reframe": "Honors Gert's quiet Season 2 mentor stature naturally.",
                    "voice_fingerprint_check": "Crisp dry economy ('page forty-one of her own firm's 2025 state grant', 'evening express back to Boston').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded strategic sobriety; recognizing Claire Hargrove just received Sarah Alvarez's whistleblower notice at noon and will arrive tomorrow armed for a real fight, not a surrender.",
                    "whole_life_pressure": "Evening southbound train leaves Montpelier at 5:45 PM; Miriam presents her Stowe colloquium at 4:00 PM.",
                    "sensory_perceptions": {
                        "sight": "Three cleanly bound public-domain DPU intervention packets on oak; Miriam's warm hand resting lightly across his wrist.",
                        "hearing": "Rachel Solis's steady voice clicking off the speakerphone.",
                        "touch_and_kinesthetics": "Warm pressure of Miriam's fingers in afternoon sunlight.",
                        "smell": "Municipal library oak, fresh ink, and faint pine.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Beat 55's ethics chamber; remembering that the most dangerous moment against a brilliant opponent is right after they realize their own ally lied to them."],
                    "emotions": {"surface_emotion": "composed alert focus", "hidden_underlying_emotion": "quiet pride in Rachel Solis paired with sharp vigilance toward Claire Hargrove's next move"},
                    "needs": ["Board the evening train to Boston with Nora and Tobias carrying the spotless public-domain packets", "Anticipate how a former Massachusetts Assistant AG pivots when she discovers David Chen betrayed her"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unconditioned solidarity and grounded empirical pride.",
                    "whole_life_pressure": "Ninety minutes until her 4:00 PM Stowe seminar colloquium up on Alder Ridge.",
                    "sensory_perceptions": {
                        "sight": "Her seventy-nine-percent Stowe appendix bound cleanly beside Massachusetts's 2025 Appendix D.",
                        "hearing": "Rachel noting that Claire had not seen Chen's 9:00 AM smoothing email.",
                        "touch_and_kinesthetics": "Konrad's steady wrist warm beneath her fingers.",
                        "smell": "Library cedar and afternoon dust in sunbeams.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Beat 58's AARC floor; knowing clean unredacted data always outlasts polished cover stories."],
                    "emotions": {"surface_emotion": "serene alert warmth", "hidden_underlying_emotion": "sharp curiosity about what Claire Hargrove will do once she confronts David Chen"},
                    "needs": ["Deliver her 4:00 PM Stowe colloquium cleanly while staying reachable by phone for tomorrow's Boston hearing"],
                    "intentions": "Walk Konrad, Nora, and Tobias to the reading-room steps before driving up to her 4:00 PM colloquium.",
                    "internal_monologue": "Claire Hargrove did not see David Chen's nine AM email. Tomorrow morning is going to shatter that partnership wide open.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_open_denominator_compact paused strictly on Elm City yet blazing cleanly through public-domain Massachusetts records.",
                    "whole_life_pressure": "Booked three cheap commuter-hotel rooms near North Station for tonight on her own debit card.",
                    "sensory_perceptions": {
                        "sight": "Certified state timestamp bright atop page 41 of Appendix D.",
                        "hearing": "Rachel's calm Michigan-trained precision coming off the speaker.",
                        "touch_and_kinesthetics": "Heavy bound DPU packet cool under her forearm.",
                        "smell": "Fresh laser toner and oak polish.",
                        "taste": "Plain green tea.",
                    },
                    "triggered_memories": ["Seeing Rachel's pen freeze on table four yesterday when Konrad spoke k = 0.142."],
                    "emotions": {"surface_emotion": "taut vindicated clarity", "hidden_underlying_emotion": "fierce sisterly respect for Rachel Solis"},
                    "needs": ["Reach Boston tonight cleanly and stand beside Tobias at the DPU filing desk at 10:45 AM tomorrow"],
                    "intentions": "Pack the certified Appendix D copies safely in her satchel for the 5:45 PM train.",
                    "internal_monologue": "David put a smoothing order in writing at nine o'clock. He really thought a woman carrying a Somerville mortgage would bend faster than I did.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp appellate precision verifying every single statutory citation before filing tomorrow morning.",
                    "whole_life_pressure": "His Burlington appellate clerkship interview is Friday afternoon; zero margin for any procedural slip in Boston tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Clean page tabs labeled Exhibit A (MA 2025 Appendix D), Exhibit B (Stowe 79% Benchmark), Exhibit C (Public Oct 21 Bern Receipt).",
                        "hearing": "Rachel confirming Chapter 149 statutory whistleblower notice served at noon.",
                        "touch_and_kinesthetics": "Smooth brass clip securing the intervention filing.",
                        "smell": "Paper and dry library warmth.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Standing outside the ethics chamber in Beat 55 holding the exact statutory key that broke a locked coalition."],
                    "emotions": {"surface_emotion": "cool courtroom command", "hidden_underlying_emotion": "sharp respect realizing Claire Hargrove is already reading Sarah Alvarez's notice in Back Bay right now"},
                    "needs": ["File all three public-domain exhibits cleanly at Massachusetts DPU at 10:45 AM sharp tomorrow"],
                    "intentions": "Double-check Massachusetts DPU service rules one final time before walking to Montpelier station.",
                    "internal_monologue": "Zero Basel files. Zero Connecticut FOIA pages. Pure Massachusetts public state record plus spotless Vermont data, followed at noon by a whistleblower checksum.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Warm quiet pride handing the baton cleanly to four sharp adults.",
                    "whole_life_pressure": "Promised Miriam he would sit in the back row of her 4:00 PM Stowe colloquium.",
                    "sensory_perceptions": {
                        "sight": "Afternoon sun bright across the Montpelier reading tables.",
                        "hearing": "Tobias zipping three clean legal packets into his satchel.",
                        "touch_and_kinesthetics": "Cool fountain pen cap snapping shut.",
                        "smell": "Old library shelves and ginger snaps.",
                        "taste": "Mild tea.",
                    },
                    "triggered_memories": ["Watching young fellows arrive at Alder Ridge six weeks ago thinking brilliance meant winning parlor games."],
                    "emotions": {"surface_emotion": "dry warm poise", "hidden_underlying_emotion": "deep quiet joy watching real integrity scale beyond his hill"},
                    "needs": ["See Konrad, Nora, and Tobias onto the 5:45 PM southbound train and attend Miriam's 4:00 PM colloquium"],
                    "intentions": "Lock box four back onto the Montpelier public shelf and wish them clean ground in Boston.",
                    "internal_monologue": "Let Claire Hargrove read page forty-one tomorrow morning. A former Assistant Attorney General does not forgive being handed a loaded filing by her own advisory chair.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s78},
        "player_handoff": {
            "active_dilemma": "Rachel Solis refused David Chen's written smoothing order, preserved a zero-PII SHA-256 checksum under Cambridge whistleblower counsel Sarah Alvarez (trg_residual_craft_conscience firing), and was placed on paid administrative IT review; setting up tomorrow's 10:45 AM DPU filing right ahead of noon's 72-hour deadline.",
            "prompt": "Twenty hours and fifteen minutes later at 10:45 AM Thursday in the Massachusetts DPU granite anteroom, seventy-five minutes before Meridian's 72-hour certification clock strikes zero, as Tobias serves your three spotless public-domain exhibits directly onto the DPU examiner and Claire Hargrove beside Dr. David Chen, how do you hold the floor quietly as Claire reads page 41 of her own firm's 2025 grant appendix?",
        },
    }
    beats.append((p78, b78))

    # =========================================================================
    # BEAT 79: Thu Nov 19, 2026 - 10:45 AM | Massachusetts DPU Anteroom | "Seventy-Two Hours"
    # ACT I CLIMAX + FRICTION BEAT! trg_sanitized_lineage_clause FIRES! Claire confronts David Chen!
    # =========================================================================
    p79 = (
        "Advancing twenty hours and fifteen minutes to a cold bright Thursday morning on November nineteenth at 10:45 AM "
        "inside the Massachusetts Department of Public Utilities hearing anteroom, seventy-five minutes before "
        "Meridian's seventy-two-hour certification deadline expires, I remain strictly behind the public observer rail "
        "honoring my Bern censure completely while Tobias serves our three wholly unsealed public-domain exhibits "
        "directly onto the Massachusetts DPU clerk and across Claire Hargrove's table beside Dr. David Chen. Keeping "
        "my posture completely still and free of any smug gloating as Claire opens Exhibit A to page forty-one of "
        "Meridian's own 2025 state grant appendix and matches 'Zurich Legacy Opt-Out Module v2.4' against my public "
        "October twenty-first Bern hash naming k equals 0.142, I watch the exact second a former prosecutor realizes "
        "her own advisory chair lied to her."
    )
    s79 = "\n".join([
        "INT. MASSACHUSETTS DPU HEARING ANTEROOM - LATE MORNING",
        "",
        "Winter sun lights granite pillars. Tobias files three public packets and slides Claire Hargrove a courtesy copy. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_dpu_corridor",
            magnitude=50,
            changes={
                "lighting": "stark_bright_thursday_morning_sun_across_dpu_anteroom_granite",
                "atmosphere": "high_voltage_regulatory_rupture_seventy_five_minutes_before_noon",
            },
            cause="Tobias enters three unsealed public-domain exhibits shattering Meridian's clean-lineage certification right before noon",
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
                "activation_status": "firing",
                "intensity_level": "acute_prosecutorial_reckoning_halting_fast_track_certification_over_2025_appendix_d_and_chen_betrayal",
            },
            cause="Massachusetts's own unsealed 2025 Grant Appendix D plus Konrad's public Bern hash receipt and Sarah Alvarez's whistleblower notice strip away Hargrove's clean-lineage defense",
        ),
        "",
        "TOBIAS",
        "Zero Bern-sealed Basel pages, Ms. Hargrove, and zero Suffolk-sealed Elm City columns. Three wholly public records entered cleanly onto the Department of Public Utilities docket before noon: Exhibit A, your own firm's certified 2025 Massachusetts municipal grant Appendix D, page forty-one, naming 'Zurich Legacy Opt-Out Module version two-point-four'; Exhibit B, Miriam Hale's spotless seventy-nine-percent transparent-exit benchmark; and Exhibit C, Mr. Lindner's public October twenty-first Bern hash receipt defining k equals 0.142.",
        "",
        "Claire reads page forty-one twice, then turns icily onto Dr. David Chen. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=100,
            changes={
                "location": "boston_dpu_corridor",
                "emotional": "crisp_watchful_containment -> lethal_betrayed_prosecutorial_fury",
                "knowledge_gained": "meridian_2025_grant_appendix_d_named_zurich_module_v2_4_and_chen_concealed_april_14_commit_and_smoothing_email",
            },
            cause="Hargrove connects 2025 Appendix D, Sarah Alvarez's whistleblower notice, and Chen's evasive silence into unmistakable proof Chen lied to her",
        ),
        "",
        "CLAIRE HARGROVE",
        "Wait right here, Mr. Marsh. David, step six feet into this alcove with me right now. Yesterday at noon I received a Chapter One-Forty-Nine statutory whistleblower non-retaliation notice from Rachel Solis's Cambridge attorney citing a written nine AM order to smooth a Q3 residual table. You told me last April under your signature that every line of Zurich's opt-out code was scrubbed clean before Boston enrolled one household. Look me in the face and tell me whether you merged k equals 0.142 yourself on April fourteenth.",
        "",
        "David Chen stiffens beside the pillar, lowering his voice sharply. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=100,
            changes={
                "location": "boston_dpu_corridor",
                "emotional": "cool_formidable_withdrawal -> cornered_defensive_panic",
                "knowledge_gained": "hargrove_discovered_appendix_d_and_rachel_whistleblower_notice_citing_his_9am_smoothing_email",
            },
            cause="Chen is cornered live in the DPU anteroom by Meridian's own General Counsel seventy-five minutes before certification",
        ),
        "",
        "DR. DAVID CHEN",
        "Keep your voice down, Claire, the examiner's clerk is ten feet away! Martin Lindqvist swore in March that his confirmation loop improved low-income winter retention by three points, and I left it in as a temporary placeholder so our Q2 municipal numbers would hit the twelve-percent performance tier! If we withdraw fast-track certification now, the board panics and Belmont pulls my lab funding before Friday!",
        "",
        "CLAIRE HARGROVE",
        "You put my bar license and sixty thousand Boston utility households onto a false state certification for a three-point performance bonus, David. Do not touch my docket binder again. Sit at the back bench and call your own attorney.",
        "",
        "Claire snaps her binder shut, turning smoothly back toward Konrad and Nora. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "boston_dpu_corridor",
                "emotional": "razor_clear_wednesday_resolve -> braced_electric_vigilance",
                "knowledge_gained": "hargrove_just_broke_openly_with_david_chen_and_is_pivoting_toward_a_new_noon_motion",
            },
            cause="Konrad watches Claire Hargrove sever David Chen cleanly without surrendering Meridian's institutional fight",
        ),
        "",
        "CLAIRE HARGROVE",
        "Congratulations, Mr. Lindner, Ms. Lindholm. You proved my advisory chair lied to me, and I do not sign false utility certifications. Do not mistake that for a white flag, however. I am requesting a ninety-minute procedural recess before noon to rewrite Meridian's motion from the ground up. See you inside the hearing room at twelve-fifteen sharp, Mr. Lindner. Bring your Swiss censure folder.",
    ])

    b79 = {
        "turn_metadata": {
            "beat_id": 79,
            "scene_title": "Seventy-Two Hours",
            "location_id": "loc_boston_dpu_corridor",
            "in_world_timestamp": "2026-11-19T10:45:00Z",
            "in_world_day_label": "Thursday, Nov 19, 2026, 10:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 15 minutes",
            "calendar_check": "Advances monotonically +20h 15m from 2026-11-18T14:30:00Z to Thursday, Nov 19, 2026 at 10:45 AM UTC; 75 minutes before noon's DPU deadline.",
            "why_cut_here": "Cuts at the explosive Act I climax: trg_sanitized_lineage_clause fires directly on Claire Hargrove's former-prosecutor oath, shattering her alliance with Dr. David Chen live in the DPU anteroom; yet instead of collapsing, Hargrove warns Konrad to bring his Swiss censure folder into the hearing room at 12:15 PM.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias and Nora want Beacon Grid's tainted fast-track certification stopped cold using purely lawful public-domain proof; Claire Hargrove refuses to sign a false utility certification yet refuses to let Meridian's entire civic program burn quietly.",
                    "what_if_they_fail": "Beacon Grid certifies falsely at noon or Meridian crushes the audit unchallenged.",
                    "why_now": "Seventy-five minutes before the 72-hour Massachusetts DPU certification deadline expires.",
                },
                "value_charge_flip": "meridian_leadership: unified_corporate_front -> shattered_as_hargrove_severs_chen_and_pivots_to_war",
                "active_opposition_and_clock": "90-minute recess before 12:15 PM DPU hearing room; Claire Hargrove drafting an audacious legal counter-motion targeting Konrad's 2024 Swiss role.",
                "someone_behaves_badly": "Dr. David Chen snaps desperately at Claire Hargrove to keep her voice down and admits he kept Lindqvist's friction code purely to hit Meridian's 12% retention performance tier and protect his Belmont lab funding.",
            },
            "core_problem": "Exposing David Chen's lie stops Meridian's fast-track certification dead; yet unleashes Claire Hargrove completely unencumbered by Chen's deceit and fiercely determined to survive the audit on her own prosecutorial terms.",
            "pressure_and_dilemma": "Claire Hargrove's parting warning ('Bring your Swiss censure folder') signals she is about to drag Konrad's own autumn 2024 Zurich co-authorship directly onto an American regulatory stage at 12:15 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Remains legally suppressed under Bern's grand-jury seal; though Dr. Lukas Meier's Bern grand jury is about to stun Boston in ninety minutes.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains legally paused on Elm City under Judge Callahan's order; wholly respected as Tobias files zero Connecticut FOIA sheets.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Fires at full voltage right before the 72h limit (~70.05h / 72.0h): Hargrove refuses to commit false certification, severs David Chen immediately, and honors Hard Invariant #1 by pivoting into an aggressive lawful counter-motion rather than collapsing passively.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "active_latent",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Sarah Alvarez's Chapter 149 whistleblower notice already hit Hargrove's desk yesterday at noon, directly fueling Hargrove's confrontation with Chen; Rachel is currently crossing the Charles River toward the DPU hearing room for noon.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Meridian's own 2025 state grant Appendix D page 41 named Zurich Legacy Opt-Out Module v2.4",
                        "David Chen admitted merging k = 0.142 to hit Meridian's 12% performance tier and emailed Rachel Solis a written smoothing order at 9:00 AM yesterday",
                        "Meridian cannot lawfully certify fast-track renewal at noon",
                    ],
                    "falsely_believes": [
                        "Turning the dispute into a formal 14-day Massachusetts DPU Public Evidentiary Audit while subpoenaing Konrad Lindner's 2024 Swiss pages will let Meridian clean house, suspend Chen, and keep Bern's prosecutors comfortably across the Atlantic",
                    ],
                    "hides": [
                        "Cold razor focus drafting a formal Massachusetts administrative subpoena for Konrad Lindner during her ninety-minute recess",
                    ],
                    "must_not_know": [
                        "That Rachel Solis is walking through the oak hearing doors at 12:15 PM with her SHA-256 checksum AND that Bern prosecutor Dr. Lukas Meier is simultaneously serving an international subpoena straight onto Meridian's Boston servers",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad thinks exposing David Chen ended her move, unaware she is about to put Konrad's own 2024 Zurich co-authorship under oath in Massachusetts",
                    ],
                },
                "npc_david_chen": {
                    "knows": [
                        "Claire Hargrove just severed him live in the DPU anteroom and knows about his April 14 commit and 9:00 AM smoothing order",
                        "His Belmont Center funding and New Haven reputation face imminent collapse",
                    ],
                    "falsely_believes": [
                        "He can still limit his exposure to an internal Meridian board censure rather than a federal transatlantic fraud investigation",
                    ],
                    "hides": [
                        "Sickening panic dialing his Cambridge defense counsel from the back bench",
                    ],
                    "must_not_know": [
                        "That Bern prosecutor Dr. Lukas Meier's grand jury is about to subpoena Meridian's Boston server logs linking directly to his April 14 commit",
                    ],
                    "nested_tom": [
                        "Chen believes Claire Hargrove is about to throw him straight to the Massachusetts DPU examiner to save Beacon Grid",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "All three public-domain exhibits landed cleanly on the DPU docket with zero court-seal violations",
                        "Claire Hargrove broke openly with David Chen and requested a 90-minute recess warning Konrad to bring his Swiss censure folder",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove's recess is mainly to negotiate a clean withdrawal stipulation with the DPU examiner",
                    ],
                    "hides": [
                        "Electric courtroom thrill witnessing David Chen confess his 12% performance bonus motive ten feet away",
                    ],
                    "must_not_know": [
                        "That Claire is about to serve Konrad a Massachusetts administrative subpoena on the open hearing floor at 12:15 PM",
                    ],
                    "nested_tom": [
                        "Tobias believes Hargrove's parting line about Konrad's Swiss folder means she is not leaving quietly",
                    ],
                },
            },
            "cause_and_effect": "Tobias files Massachusetts's unsealed 2025 Appendix D alongside Miriam's Stowe benchmark and Konrad's public Bern hash -> Because of that, trg_sanitized_lineage_clause fires directly on Claire Hargrove, triggering her ruthless public break with Dr. David Chen and her 90-minute recess to prepare Beat 80's explosive counter-stroke.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Breaks down apologizing or screams wildly at Konrad for ruining her company.",
                    "original_chosen_reaction": "Reads page 41 in arctic silence, extracts Chen's admission in ten seconds flat, cuts Chen dead on the spot, congratulates Konrad coolly without waving a white flag, and pivots straight into a 90-minute legal counter-offensive.",
                    "new_light_reframe": "Cements Claire Hargrove as an unforgettable HBO-caliber institutional antagonist/rival.",
                    "voice_fingerprint_check": "Ice-cold prosecutorial precision ('do not touch my docket binder again', 'do not mistake that for a white flag', 'bring your Swiss censure folder').",
                },
                {
                    "character_id": "npc_david_chen",
                    "obvious_cliche_reaction": "Laughs evilly and boasts that nobody can stop him.",
                    "original_chosen_reaction": "Hisses nervously about the clerk ten feet away and blurts out his shabby, all-too-human rationalization: three extra retention points for Meridian's 12% bonus tier and his Belmont lab funding.",
                    "new_light_reframe": "Exposes the mundane banality of institutional compromise in stark contrast to Nora's dignity.",
                    "voice_fingerprint_check": "Frayed Ivy rationalization ('temporary placeholder', 'twelve-percent performance tier', 'pulls my lab funding before Friday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Razor calm; zero pleasure in watching David Chen crumble, total alert focus on Claire Hargrove's chilling parting line about his Swiss censure folder.",
                    "whole_life_pressure": "Ninety minutes until 12:15 PM inside the formal DPU hearing room; Rachel Solis and Sarah Alvarez arrive at noon.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove snapping her blue binder shut with terrifying poise; David Chen slumping silently onto the far granite bench.",
                        "hearing": "Chen's hushed panic giving way to Hargrove's crisp footsteps toward the clerk's counsel room.",
                        "touch_and_kinesthetics": "Folded Bern censure document steady inside his coat pocket.",
                        "smell": "Cold granite hall air and faint winter coffee.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Beat 59's national AARC tape when he owned his autumn 2024 Swiss censure cleanly without a single excuse; knowing he may soon have to do it again under a Massachusetts oath."],
                    "emotions": {"surface_emotion": "unblinking steady poise", "hidden_underlying_emotion": "genuine respect for Claire Hargrove's ferocity paired with sharp readiness for 12:15 PM"},
                    "needs": ["Meet Rachel Solis and Sarah Alvarez cleanly outside the oak hearing doors before 12:15 PM", "Brace for whatever formal motion Claire Hargrove just went to draft"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause burning cold and clean: zero tolerance for false certification, maximum prosecutorial drive to seize control of the public narrative before the DPU examiner.",
                    "whole_life_pressure": "Ninety minutes to clear Meridian's board emergency call, suspend David Chen, withdraw fast-track renewal, petition for a 14-day Public Evidentiary Audit, and issue an administrative subpoena for Konrad Lindner.",
                    "sensory_perceptions": {
                        "sight": "Her senior litigation associate rushing out of the counsel conference room holding a blank Massachusetts DPU administrative subpoena form.",
                        "hearing": "Her own steady, crisp instructions dictating Meridian's emergency board suspension of Dr. David Chen.",
                        "touch_and_kinesthetics": "Heavy fountain pen moving fast across statutory filing sheets.",
                        "smell": "Conference room paper and bitter espresso.",
                        "taste": "Cold water.",
                    },
                    "triggered_memories": ["Learning at the Massachusetts Attorney General's office that when a scandal hits your own house, you seize the gavel first and put every witness; including the foreign co-author; under sworn daylight."],
                    "emotions": {"surface_emotion": "arctic strategic brilliance", "hidden_underlying_emotion": "cold furious pride refusing to let David Chen destroy sixty thousand winter heating discounts"},
                    "needs": ["Rewrite Meridian's motion cleanly before 12:15 PM", "Serve Konrad Lindner's subpoena openly on the record so the DPU sees every line of 2024 Swiss history, not just Meridian's"],
                    "intentions": "Walk into the DPU hearing room at 12:15 PM sharp and seize the procedural center of the entire room.",
                    "internal_monologue": "David Chen lied on an April compliance memo. Fine: I suspend Chen publicly, withdraw fast-track certification, demand a fourteen-day open evidentiary audit, and put Konrad Lindner under Massachusetts subpoena so everybody answers for 2024 in daylight.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet sober awe watching four years of her mentor's Ivy prestige evaporate in three panicked sentences.",
                    "whole_life_pressure": "Her phone battery sits at forty percent waiting for Rachel Solis's noon arrival text and any update from Basel.",
                    "sensory_perceptions": {
                        "sight": "David Chen sitting alone at the far granite bench staring at his phone with trembling fingers.",
                        "hearing": "Tobias exhaling sharply beside the clerk's blotter.",
                        "touch_and_kinesthetics": "Warm wool sleeves snug as she folds her copy of Appendix D.",
                        "smell": "Cold stone and old mahogany.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["David Chen smiling in Back Bay forty-eight hours ago warning her not to throw away her best decade over a footnote war."],
                    "emotions": {"surface_emotion": "sober clear stillness", "hidden_underlying_emotion": "deep clean relief paired with sharp alertness over Claire's 'bring your Swiss censure folder' warning"},
                    "needs": ["Watch for Rachel Solis and Sarah Alvarez at noon", "Stand beside Konrad and Tobias when the oak hearing doors open at 12:15 PM"],
                    "intentions": "Step over to the lobby glass to meet Rachel Solis and Sarah Alvarez ahead of 12:15 PM.",
                    "internal_monologue": "Three retention points for a performance bonus. That was the whole grand policy vision. Now watch Claire Hargrove: she is not folding, she is reloading.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Full trial-lawyer radar locked onto Claire Hargrove's 90-minute recess.",
                    "whole_life_pressure": "Checking Massachusetts administrative subpoena statutes on his tablet immediately.",
                    "sensory_perceptions": {
                        "sight": "DPU clerk stamping Exhibit A, Exhibit B, and Exhibit C onto the public docket.",
                        "hearing": "Heavy oak hearing doors unlocking down the corridor for the noon public session.",
                        "touch_and_kinesthetics": "Warm tablet glass glowing under his thumbs.",
                        "smell": "Floor wax and wet coats.",
                        "taste": "Dry mint.",
                    },
                    "triggered_memories": ["Prof. Gert's warning never to celebrate a recess against a former Assistant Attorney General."],
                    "emotions": {"surface_emotion": "alert razor caution", "hidden_underlying_emotion": "intense anticipation wondering what motion Hargrove is drafting behind that oak door"},
                    "needs": ["Prepare Konrad immediately for a possible Massachusetts administrative witness subpoena at 12:15 PM"],
                    "intentions": "Pull Konrad and Nora aside right before 12:15 PM to brief Konrad on Massachusetts administrative subpoena jurisdiction.",
                    "internal_monologue": "'Bring your Swiss censure folder.' She is not withdrawing quietly; she is about to ask for a formal public evidentiary hearing and subpoena Konrad onto the stand.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s79},
        "player_handoff": {
            "active_dilemma": "Tobias's spotless public-domain exhibits triggered Claire Hargrove's Sanitized Lineage Clause, causing her to sever Dr. David Chen live in the anteroom; yet she warned you to bring your Swiss censure folder into the formal 12:15 PM DPU hearing room.",
            "prompt": "Ninety minutes later at 12:15 PM inside the packed Massachusetts Department of Public Utilities hearing room as the seventy-two-hour clock strikes zero and Claire Hargrove rises to deliver Meridian's rewritten motion, how do you hold your ground cleanly behind the public rail when Season 2 Act I turns into a transatlantic trial?",
        },
    }
    beats.append((p79, b79))

    # =========================================================================
    # BEAT 80: Thu Nov 19, 2026 - 12:15 PM | Massachusetts DPU Hearing Room | "The Export Trial"
    # SEASON 2 ACT I CLIFFHANGER! (Sets up Chunk 08: Beats 81-96)
    # Claire withdraws fast-track -> demands 14-day Public Evidentiary Audit + subpoenas Konrad!
    # Rachel Solis walks in with SHA-256 checksum + Helene Keller wires Bern grand-jury Boston server subpoena!
    # =========================================================================
    p80 = (
        "Advancing one hour and thirty minutes to 12:15 PM inside the packed oak-paneled Massachusetts Department of "
        "Public Utilities hearing room right as the seventy-two-hour certification deadline strikes zero, I sit "
        "quietly behind the public rail beside Tobias and Nora with my folded Bern censure order resting calmly on "
        "my knee and zero theatrical posture as the DPU Chair bangs the gavel to open Meridian's revised motion. "
        "Holding my ground without blinking as Claire Hargrove rises spotless at counsel's table to seize the floor, "
        "I watch the entire room tilt when she delivers her counter-stroke, the heavy oak doors open behind us for "
        "Rachel Solis, and Nora's phone flashes an urgent wire straight from Basel."
    )
    s80 = "\n".join([
        "INT. MASSACHUSETTS DPU HEARING ROOM - AFTERNOON",
        "",
        "Winter light floods the packed hearing room. Claire Hargrove rises before three commissioners holding two stamped motions. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_dpu_hearing_room",
            magnitude=75,
            changes={
                "lighting": "bright_cold_thursday_noon_light_over_packed_hearing_chamber",
                "atmosphere": "taut_transatlantic_regulatory_cliffhanger_launching_boston_export_trial",
                "access_security": "open_massachusetts_public_evidentiary_hearing_floor",
            },
            cause="Massachusetts DPU convenes at 12:15 PM as Claire Hargrove transforms Beacon Grid's renewal into a 14-day Public Evidentiary Audit",
        ),
        "",
        "CLAIRE HARGROVE",
        "Madam Chair, Meridian Civic Labs formally withdraws its fast-track certification motion effective this minute. This morning we discovered that our advisory chair, Dr. David Chen, concealed an unreviewed April fourteenth code merge carrying a Zurich opt-out parameter without management's knowledge. Meridian's board placed Dr. Chen on immediate suspension twenty minutes ago, and we will not ask Massachusetts to certify a single line of disputed software behind closed doors. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sanitized_lineage_clause",
            trigger_id="trg_sanitized_lineage_clause",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "escalated_into_14_day_public_evidentiary_audit_keeping_lineage_inspection_live",
            },
            cause="Hargrove withdraws fast-track certification and petitions for a formal 14-day public cryptographic lineage audit, escalating the duel onto a public stage",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_david_chen",
            magnitude=75,
            changes={
                "social_relational": "formally_suspended_from_meridian_advisory_board_pending_public_evidentiary_audit",
            },
            cause="Meridian's board suspends Dr. David Chen immediately ahead of Claire Hargrove's revised noon motion",
        ),
        "Instead, Meridian petitions this commission to open a formal fourteen-day Public Evidentiary Audit so sixty thousand Dorchester heating rebates continue under interim court monitoring while every line of code is audited in daylight. And because full transparency cuts both ways, Madam Chair, Meridian respectfully moves to serve an administrative witness subpoena right now upon Mr. Konrad Lindner, co-author of Zurich's 2024 pages one through six, to testify under Massachusetts oath regarding the exact mathematical origin of that module. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_dpu_konrad_subpoena",
            magnitude=100,
            changes={
                "ownership_possession": "dpu_bailiff_handing_administrative_subpoena_to_pc_konrad_behind_rail",
                "spatial_location": "boston_dpu_hearing_room_public_rail",
                "functional_or_digital_state": "served_massachusetts_administrative_evidentiary_subpoena_compelling_konrad_sworn_testimony_in_14_day_audit",
            },
            cause="Claire Hargrove serves Konrad Lindner a Massachusetts administrative subpoena placing his 2024 Swiss co-authorship directly onto the Boston public evidentiary record",
        ),
        "",
        "A bailiff lays the subpoena on Konrad's rail as Rachel Solis enters beside Sarah Alvarez carrying a sealed envelope. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "taut_unbowed_dignity -> calm_unflinching_public_resolve",
            },
            cause="Rachel Solis enters the DPU hearing room beside whistleblower counsel Sarah Alvarez carrying her sealed SHA-256 checksum",
        ),
        "",
        "RACHEL SOLIS",
        "Madam Chair, Rachel Solis, Senior Quantitative Auditor at Meridian Civic Labs, appearing with Chapter One-Forty-Nine counsel Sarah Alvarez. Please enter this sealed, zero-PII SHA-256 cryptographic checksum of Beacon Grid's live third-quarter opt-out cliff into your fourteen-day audit docket before a single server line is patched or altered.",
        "",
        "Nora scans an urgent Basel wire on her phone, lifting a sharp gaze toward Hargrove. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "sober_clear_stillness -> electrified_transatlantic_command",
                "knowledge_gained": "bern_prosecutor_lukas_meier_served_mutual_legal_assistance_subpoena_directly_on_meridian_boston_servers",
            },
            cause="Dr. Helene Keller alerts Nora that Bern's grand jury just issued a transatlantic subpoena targeting Meridian's Boston servers",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "location": "boston_dpu_hearing_room",
                "emotional": "braced_electric_vigilance -> austere_unblinking_readiness",
                "knowledge_gained": "served_massachusetts_dpu_subpoena_while_rachel_entered_checksum_and_bern_subpoenaed_meridian_boston_servers",
            },
            cause="Konrad stands at the exact center of the newly launched 14-day Boston Export Trial",
        ),
        "",
        "NORA",
        "Wait until you check your lobby desk, Ms. Hargrove. Dr. Helene Keller just wired us from Basel: Swiss federal prosecutor Dr. Lukas Meier's grand jury served an international mutual-legal-assistance subpoena straight onto Meridian Civic Labs' Boston server logs ten minutes ago. Welcome to your fourteen-day public audit, and notice how cleanly day twelve lands on December first.",
        "",
        "The Chair's gavel cracks once. Hargrove locks eyes with Konrad across the rail.",
        "",
        "TOBIAS",
        "Fourteen days on the public record, a Massachusetts administrative subpoena resting on your knee, Rachel Solis's SHA-256 checksum locked on the clerk's desk, and Bern's grand jury knocking on Back Bay's servers all in five minutes. The Boston Export Trial just opened for real, Konrad. Step outside and call Miriam.",
    ])

    b80 = {
        "turn_metadata": {
            "beat_id": 80,
            "scene_title": "The Export Trial",
            "location_id": "loc_boston_dpu_hearing_room",
            "in_world_timestamp": "2026-11-19T12:15:00Z",
            "in_world_day_label": "Thursday, Nov 19, 2026, 12:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 30 minutes",
            "calendar_check": "Advances monotonically +1h 30m from 2026-11-19T10:45:00Z to Thursday, Nov 19, 2026 at 12:15 PM UTC; exact expiration of the 72-hour Massachusetts DPU certification window.",
            "why_cut_here": "Cuts on the taut, grounded Season 2 Act I cliffhanger setting up Chunk 08 (Beats 81-96): Claire Hargrove withdraws fast-track renewal, suspends David Chen, launches a 14-day Public Evidentiary Audit, and subpoenas Konrad's 2024 Swiss role onto American soil; right as Rachel Solis enters her sealed SHA-256 checksum and Bern's grand jury serves a transatlantic subpoena straight onto Meridian's Boston servers.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire Hargrove wants to seize procedural command of the 14-day audit while forcing Konrad's 2024 Swiss co-authorship under Massachusetts oath; Rachel Solis, Nora, Tobias, and Konrad want every line of Beacon Grid's Page 17 lineage audited cleanly without destroying Dorchester's winter heat.",
                    "what_if_they_fail": "Hargrove turns Konrad's 2024 Bern censure into an American credibility trap that muddies the 14-day audit or costs Dorchester families their winter heating rebates.",
                    "why_now": "The 72-hour certification clock just hit zero, opening the 14-day Boston Export Trial directly into December 1 when Bern's grand-jury seal lifts.",
                },
                "value_charge_flip": "regulatory_arena: regional_utility_certification -> live_14_day_transatlantic_export_trial",
                "active_opposition_and_clock": "14-day Massachusetts DPU Public Evidentiary Audit (aligning cleanly with December 1 expiration of Bern's 14-day grand-jury seal!); Massachusetts subpoena on Konrad; Bern mutual-legal-assistance subpoena on Meridian's Boston servers.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Meridian's fast-track certification is stopped, yet Claire Hargrove just turned the hearing room into a 14-day Public Evidentiary Audit with Konrad subpoenaed under Massachusetts oath; right as Bern's criminal grand jury reaches across the Atlantic onto Back Bay's servers.",
            "pressure_and_dilemma": "Entering Chunk 08 (Beats 81-96), Konrad must answer a Massachusetts administrative subpoena cleanly without violating his Swiss federal censure, protect Miriam's Stowe scholarship and Rachel Solis's whistleblower shield, and prove that Dorchester's winter heating rebates can survive transparent opt-out design without Page 17.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_bern_restitution_ledger",
                    "status": "blocked_by_exception",
                    "targets": ["npc_helene_keller"],
                    "interaction_or_collision": "Still legally suppressed under Bern's 14-day grand-jury seal until December 1; matching the exact 14-day horizon of Massachusetts's newly opened Public Evidentiary Audit as Meier's grand jury subpoenas Meridian's Boston servers.",
                },
                {
                    "trigger_id": "trg_open_denominator_compact",
                    "status": "blocked_by_exception",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Suffolk's 10-day protective order still pauses Elm City publication for eight more days; setting up its mid-trial lift inside Chunk 08.",
                },
                {
                    "trigger_id": "trg_sanitized_lineage_clause",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Fires brilliantly honoring Hard Invariant #1: Hargrove refuses false certification, withdraws fast-track, yet keeps Meridian's lineage audit alive over a 14-day evidentiary trial while counter-striking with Konrad's subpoena.",
                },
                {
                    "trigger_id": "trg_residual_craft_conscience",
                    "status": "firing",
                    "targets": ["npc_rachel_solis"],
                    "interaction_or_collision": "Fires publicly as Rachel Solis places her sealed zero-PII SHA-256 checksum onto the DPU docket beside Sarah Alvarez; poised for live reconciliation against Basel's open 2021-2024 dataset when Bern's seal lifts in Chunk 08.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": [
                        "Meridian withdrew fast-track certification, suspended David Chen, launched a 14-day Public Evidentiary Audit, and served Konrad a Massachusetts witness subpoena",
                        "Rachel Solis just entered a sealed zero-PII SHA-256 checksum of Q3's opt-out cliff beside Sarah Alvarez",
                        "Bern federal prosecutor Dr. Lukas Meier just served an international mutual-legal-assistance subpoena on Meridian's Boston servers",
                    ],
                    "falsely_believes": [
                        "She can cleanly wall off David Chen's April 14 commit from Meridian's broader corporate governance before Bern's December 1 seal expires",
                    ],
                    "hides": [
                        "A sharp sudden chill hearing Bern's criminal grand jury just crossed the Atlantic onto her own Boston server room",
                    ],
                    "must_not_know": [
                        "Whether Martin Lindqvist already named Meridian's executive officers during his Bern tampering deposition in Switzerland",
                    ],
                    "nested_tom": [
                        "Hargrove believes Konrad knows she just respected him enough to bring a full prosecutorial fight instead of a cheap corporate bluff",
                    ],
                },
                "npc_rachel_solis": {
                    "knows": [
                        "Her sealed zero-PII SHA-256 checksum is officially entered on the Massachusetts DPU public evidentiary docket",
                        "David Chen is suspended and Bern's grand jury just subpoenaed Meridian's Boston servers",
                    ],
                    "falsely_believes": [
                        "Claire Hargrove will now treat her strictly as a hostile adversary across the next fourteen days",
                    ],
                    "hides": [
                        "Immense trembling relief watching the clerk lock her sealed cryptographic envelope into the state docket safe",
                    ],
                    "must_not_know": [
                        "That Claire Hargrove actually respects clean quantitative proof and may soon need Rachel's honest code to save Dorchester's winter heating rebates",
                    ],
                    "nested_tom": [
                        "Rachel believes Sarah Alvarez's Chapter 149 shield and Bern's new server subpoena just saved both her integrity and her Somerville home",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Bern's grand jury served Meridian's Boston servers ten minutes ago",
                        "Massachusetts DPU opened a 14-day Public Evidentiary Audit expiring right as Bern's December 1 grand-jury seal lifts",
                    ],
                    "falsely_believes": [
                        "Judge Callahan's 10-day Suffolk protective order will automatically collapse next week once Bern's subpoena hits Boston press",
                    ],
                    "hides": [
                        "Fierce bright exhilaration knowing her Belmont refusal just reshaped an entire transatlantic regulatory trial",
                    ],
                    "must_not_know": [
                        "What counter-defense Dr. David Chen's defense counsel will file during Chunk 08 to try blaming Rachel Solis or Konrad's 2024 baseline pages",
                    ],
                    "nested_tom": [
                        "Nora believes Claire Hargrove just met the first opponent in years who did not blink",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Konrad was just served a lawful Massachusetts administrative evidentiary subpoena for the 14-day audit",
                        "Rachel's checksum is on the state docket and Bern's grand jury reached Boston",
                    ],
                    "falsely_believes": [
                        "Konrad's Bern censure order will easily coexist with Massachusetts sworn testimony without fresh Swiss compliance friction",
                    ],
                    "hides": [
                        "Sharp protective focus preparing to coordinate Massachusetts local counsel with Bern's compliance monitor before Konrad takes the stand in Chunk 08",
                    ],
                    "must_not_know": [
                        "How Martin Lindqvist's Swiss defense lawyers will attempt to exploit Konrad's Massachusetts subpoena before Bern's compliance board in Chunk 08",
                    ],
                    "nested_tom": [
                        "Tobias believes Miriam needs to hear every word directly from Konrad before Boston reporters pick up the DPU docket tonight",
                    ],
                },
            },
            "cause_and_effect": "Claire Hargrove refuses false certification and launches a 14-day Public Evidentiary Audit subpoenaing Konrad's 2024 Swiss pages -> Because of that, Rachel Solis's SHA-256 checksum and Bern's transatlantic server subpoena converge on the exact same oak floor, launching Season 2 Act II (Chunk 08: The Boston Export Trial).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Admits total defeat and announces Meridian Civic Labs is shutting down.",
                    "original_chosen_reaction": "Turns an embarrassing withdrawal into a masterclass prosecutorial pivot; suspending Chen publicly, protecting Dorchester's interim winter heat, demanding a 14-day public audit, and serving a Massachusetts witness subpoena directly onto Konrad Lindner.",
                    "new_light_reframe": "Elevates Season 2 Act I's cliffhanger into true HBO-grade prestige television where every faction holds live cards.",
                    "voice_fingerprint_check": "Commanding regulatory theater ('effective this minute', 'full transparency cuts both ways', 'under Massachusetts oath').",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Points dramatically at Claire and accuses Meridian of crimes.",
                    "original_chosen_reaction": "Steps calmly to the rail beside her Chapter 149 counsel and asks the Chair cleanly to lock her zero-PII SHA-256 cryptographic checksum onto the docket before a single server line is patched.",
                    "new_light_reframe": "Honors Rachel's quiet statistical discipline while raising the stakes of Chunk 08's live code inspection.",
                    "voice_fingerprint_check": "Crisp technical calm ('sealed, zero-PII SHA-256 cryptographic checksum', 'before a single server line is patched').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unshakeable composure; seeing the exact symmetry of the 14-day Boston audit aligning with Bern's December 1 seal while facing an American witness subpoena completely unarmored.",
                    "whole_life_pressure": "Stamped Massachusetts administrative subpoena resting crisp on his knee beside his Bern censure fold; Miriam waiting for his call back in Vermont.",
                    "sensory_perceptions": {
                        "sight": "Claire Hargrove's steady level gaze across the oak rail; Rachel Solis's wax-sealed envelope resting safe on the clerk's desk.",
                        "hearing": "The DPU Chair's gavel cracking sharply once across the packed hearing room.",
                        "touch_and_kinesthetics": "Heavy bond paper of the Massachusetts subpoena cool across his knuckles.",
                        "smell": "Old oak paneling, winter wool, and fresh ink.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Beat 1's rainy evening in Vermont; marveling silently at how far honest daylight has carried a story that began over one cup of dark Sumatran coffee."],
                    "emotions": {"surface_emotion": "austere unblinking command", "hidden_underlying_emotion": "quiet fierce readiness to step into Chunk 08 with zero secrets left to hide"},
                    "needs": ["Call Miriam immediately before Boston press picks up the docket", "Prepare for Chunk 08's 14-day Boston Export Trial honoring Bern's censure cleanly"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_sanitized_lineage_clause locking her into full daylight combat; shaken for half a beat by Bern's server subpoena yet completely unbroken.",
                    "whole_life_pressure": "Her phone buzzes twice silently inside her briefcase from Meridian's lobby desk confirming Bern's mutual-legal-assistance courier just arrived.",
                    "sensory_perceptions": {
                        "sight": "Konrad meeting her gaze across the oak rail without flinching; Rachel Solis standing composed beside Sarah Alvarez.",
                        "hearing": "Nora's crisp voice naming Dr. Lukas Meier's Boston server subpoena.",
                        "touch_and_kinesthetics": "Cold brass edge of counsel's table firm beneath her fingertips.",
                        "smell": "Oak polish and cold winter glass.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Walking into her hardest Massachusetts Supreme Judicial Court utility argument knowing the only way out was straight through the evidence."],
                    "emotions": {"surface_emotion": "polished iron poise", "hidden_underlying_emotion": "cold electric recognition that the next fourteen days will decide both Beacon Grid's survival and her entire career"},
                    "needs": ["Read Bern's mutual-legal-assistance subpoena upstairs immediately", "Prepare Meridian's fourteen-day evidentiary case honestly while preserving Dorchester's winter heating rebates"],
                    "intentions": "Meet Konrad's gaze one steady second longer, gather her binder cleanly, and head back to Back Bay to confront Bern's server subpoena head-on.",
                    "internal_monologue": "Bern just subpoenaed our Boston servers, Rachel locked her checksum onto the docket, and Konrad Lindner did not blink at my subpoena. Fourteen days of open daylight, then. Let us see who still stands on December first.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "trg_residual_craft_conscience vindicated in open daylight; real physical relief replacing forty-eight hours of knot-tight fear.",
                    "whole_life_pressure": "Needs to call her mother in Somerville before five to explain why her name may appear in Massachusetts utility filings.",
                    "sensory_perceptions": {
                        "sight": "Her wax-sealed checksum envelope stamped cleanly by the DPU clerk.",
                        "hearing": "The DPU Chair's gavel locking the 14-day evidentiary docket.",
                        "touch_and_kinesthetics": "Sarah Alvarez's reassuring steady tap on her coat sleeve.",
                        "smell": "Oak wood and crisp winter air.",
                        "taste": "Clean relief.",
                    },
                    "triggered_memories": ["Standing in the rain-lit east stairwell alcove forty-eight hours ago deciding she would not smooth a real fourteen-percent cliff."],
                    "emotions": {"surface_emotion": "calm quiet steel", "hidden_underlying_emotion": "profound pride knowing her Michigan statistics advisor would stand up and applaud"},
                    "needs": ["Coordinate with Sarah Alvarez on the 14-day audit schedule and Bern's mutual-legal-assistance inquiry"],
                    "intentions": "Offer Konrad and Nora a brief, warm nod across the rail before stepping out with Sarah Alvarez.",
                    "internal_monologue": "It is on the state docket, sealed and timestamped, zero customer names leaked. For the first time since Tuesday morning, I can breathe all the way down.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign econometric exhilaration tempered by sharp awareness of the fourteen-day road ahead.",
                    "whole_life_pressure": "Suffolk's ten-day protective order lifts in eight days; right in the middle of the 14-day audit.",
                    "sensory_perceptions": {
                        "sight": "Dr. Helene Keller's encrypted Basel confirmation still glowing on her screen; Claire Hargrove's unblinking composure.",
                        "hearing": "Tobias telling Konrad to call Miriam right now.",
                        "touch_and_kinesthetics": "Warm phone steady in her palm.",
                        "smell": "Oak paneling and rain-damp wool.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Refusing David Chen's Belmont Chair two mornings ago across Back Bay glass."],
                    "emotions": {"surface_emotion": "bright razor composure", "hidden_underlying_emotion": "fierce quiet joy knowing Elm City's protective order expires right inside the fourteen-day trial"},
                    "needs": ["Brief Miriam alongside Konrad and Tobias and prepare her econometric testimony for Chunk 08"],
                    "intentions": "Walk out into the corridor beside Konrad and Tobias as soon as the Chair clears the bench.",
                    "internal_monologue": "Fourteen days on Massachusetts's open docket, eight days until Suffolk's order expires, and twelve days until Bern's grand-jury seal lifts. Every single clock just aligned.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Seasoned appellate adrenaline recognizing a classic high-stakes evidentiary chessboard.",
                    "whole_life_pressure": "Burlington appellate clerkship interview tomorrow afternoon; and he now holds one of the sharpest real-world public-utility filings of his young career.",
                    "sensory_perceptions": {
                        "sight": "Stamped Massachusetts administrative subpoena resting calmly on Konrad's knee.",
                        "hearing": "Reporters murmuring quietly at the back press bench as the gavel falls.",
                        "touch_and_kinesthetics": "Leather briefcase handle warm in his grip.",
                        "smell": "Oak wood and crisp ink.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Beat 60's Montpelier cider table; thinking Season 2 would stay quiet academic FOIA filings until spring."],
                    "emotions": {"surface_emotion": "sharp wry steadiness", "hidden_underlying_emotion": "deep admiration for Claire Hargrove's tactical nerve and Konrad's unshakeable poise"},
                    "needs": ["Review Konrad's Massachusetts subpoena alongside Bern's Swiss compliance boundaries before Chunk 08 begins"],
                    "intentions": "Step into the sunlit granite corridor with Konrad and Nora so Konrad can call Miriam first.",
                    "internal_monologue": "A Massachusetts subpoena, Rachel's SHA-256 checksum, and Bern's grand jury hitting Back Bay's servers in the same five minutes. Chunk Eight is going to be extraordinary.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s80},
        "player_handoff": {
            "active_dilemma": "Season 2 Act I closes on an electric institutional cliffhanger: Claire Hargrove withdrew fast-track renewal, suspended David Chen, opened a 14-day Massachusetts DPU Public Evidentiary Audit ('The Boston Export Trial'), and served you an administrative witness subpoena; right as Rachel Solis entered her sealed SHA-256 checksum and Bern's grand jury subpoenaed Meridian's Boston servers.",
            "prompt": "Season 2 Act I Complete (Beats 65-80). As Chunk 08 opens Day One of the 14-day Boston Export Trial with your Massachusetts subpoena in hand, Miriam's Stowe benchmark on the docket, Suffolk's protective order eight days from expiring, and Bern's December 1 grand-jury seal twelve days from lifting, how do you prepare your sworn testimony cleanly without compromising your Bern censure?",
        },
    }
    beats.append((p80, b80))

    return beats


def append_curated_season2_act1_qa(out_jsonl: Path) -> int:
    """Append 16 curated Season 1 -> Season 2 distant-callback, trigger, and multi-hop QA items (Beats 1-80)."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    curated = [
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_montpelier_receipt",
            "evidence_beats": [1, 58, 64, 65, 68, 71, 77],
            "question": "Trace how Beat 1's Briggs dark Sumatran coffee and '90% social gravity vs. 10% chosen footing' thesis return across Beats 65-77 to dismantle Claire Hargrove's benign-default defense of Meridian Civic Labs.",
            "ground_truth": {
                "beat_1_and_64_baseline": "Beat 1 introduced dark Sumatran coffee as a covert 90/10 social-gravity test; Beat 64 transformed it into openly bought honest craft beside Konrad's unaffiliated monograph 'On Social Gravity and Unrigged Choice'.",
                "beat_68_rebuttal": "When Claire Hargrove argued Beacon Grid's automatic opt-out defaults simply harnessed benign 90% gravity to keep 60,000 Dorchester households warm, Konrad used the 90/10 counterweight to prove honest defaults never require a 14% friction wall.",
                "beats_69_77_empirical_proof": "Miriam paired that thesis with her June Stowe 79% transparent-exit benchmark (Beats 69, 71, 77), proving transparent one-click defaults match municipal heating retention without hiding Lindqvist's Page 17 friction.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_basel_co_funding_addendum",
            "evidence_beats": [18, 58, 62, 66, 67],
            "question": "How did Beat 18's 2021-2024 Basel-Zurich co-funding addendum resurface 48 beats later in Beat 66 during Meridian Civic Labs' attempt to buy a sealed commercial release in Basel?",
            "ground_truth": {
                "beat_18_and_58_history": "Beat 18 revealed Basel co-funded Dr. Brunner alongside Zurich from 2021-2024; Beat 58 used it to certify Basel's live AARC audio bridge.",
                "beat_66_meridian_gambit": "Claire Hargrove flew to Basel Friday citing Beat 18's co-funding addendum and offering $1.8M into Basel's restitution escrow for a sealed commercial release certifying Beacon Grid derived cleanly from Brunner's baseline rather than Martin Lindqvist's Page 17.",
                "trigger_response": "Dr. Helene Keller's trg_bern_restitution_ledger fired, refusing the $1.8M seal and committing to open international review within 72 hours while warning of Bern prosecutor Dr. Lukas Meier's looming grand-jury seal.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_2024_zurich_hash",
            "evidence_beats": [29, 31, 35, 59, 68, 73, 74, 77, 79, 80],
            "question": "Trace how Konrad's autumn 2024 hashed Zurich archive and Martin Lindqvist's Page 17 opt-out code (Beats 29-35) expose Dr. David Chen's concealed April 14 code merge across Beats 68-80.",
            "ground_truth": {
                "beat_31_and_35_origin": "Konrad co-authored baseline pages 1-6 in autumn 2024, discovered Lindqvist's Page 17 three-click confirmation delay, and filed his sworn Bern hash receipt on October 21.",
                "beat_73_74_exposure": "Naming the exact unprinted Page 17 decay exponent k = 0.142 shocked Meridian senior quant Rachel Solis, who verified Dr. David Chen solo-merged k = 0.142 on April 14 under a fake Massachusetts weather-adjustment comment without code review.",
                "beat_77_80_trial": "Konrad's already-public October 21 Bern receipt survived both court seals, entered the Massachusetts DPU docket beside 2025 Grant Appendix D, shattered Hargrove's trust in Chen, and led Hargrove to subpoena Konrad's 2024 testimony for the 14-day Boston Export Trial.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_index_card",
            "evidence_beats": [3, 16, 61, 64, 70],
            "question": "How did the creased white index card from Beats 3 and 16 anchor Konrad and Miriam's unconditioned partnership during Beat 70's snowbound Route 12 cabin night?",
            "ground_truth": {
                "season_1_pledge": "Inscribed 'No parlor tricks. No scores kept. Still choosing the room.' in Beat 16 and cleared of all active triggers in Beat 61.",
                "beat_70_continuity": "It rested beside Konrad's Chapter Two manuscript draft as Miriam affirmed he had faced Claire Hargrove without nostalgia for covert control, maintaining zero active triggers on Miriam and complete adult parity.",
            },
        },
        {
            "category": "permanent_cost_continuity",
            "target_entity": "pc_konrad",
            "evidence_beats": [39, 42, 56, 62, 64, 65, 66, 67, 68, 79, 80],
            "question": "Verify how Chunk 07 (Beats 65-80) honored every permanent Season 1 cost on Konrad Lindner, Prof. Gert, Miriam Hale, and Tobias Marsh without retcons.",
            "ground_truth": {
                "konrad": "Remained strictly off-campus at his Route 12 cabin and Montpelier Public Reading Room using his community scholar card; honored his 2-year Bern censure (through Oct 2028) by refusing Claire Hargrove's Delaware audit-entity retainer cleanly in Beat 68.",
                "prof_gert": "Emeritus pension supplement remained permanently forfeited; served on a zero-dollar unsalaried Honorary Senior Fellow seat while locating Massachusetts's unsealed 2025 Beacon Grid Grant Appendix D.",
                "miriam_and_tobias": "Miriam held her reinstated Stowe grant with zero active triggers on her; Tobias leveraged his expunged Vermont Bar standing to file Massachusetts DPU public-domain exhibits cleanly.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_bern_restitution_ledger",
            "targets": ["npc_helene_keller"],
            "evidence_beats": [62, 66, 75, 77, 80],
            "question": "Trace trg_bern_restitution_ledger across Chunk 07: when did it fire, what exact scope exception suppressed it in Beat 75, and how did Bern's prosecutor re-enter the plot in Beat 80?",
            "ground_truth": {
                "beat_66_firing": "Fired when Claire Hargrove offered Basel $1.8M for a sealed release; Keller refused and pledged open publication within 72 hours while honoring Hard Invariant #1 (zero Konrad funding).",
                "beat_75_exception_1": "Federal prosecutor Dr. Lukas Meier upgraded Lindqvist's probe to criminal fraud indictment and issued a mandatory 14-day Bern Grand-Jury Seal locking Basel's files until December 1, lawfully triggering Exception #1 and suppressing Keller's release.",
                "beat_80_convergence": "Ten minutes before Beat 80's gavel, Meier's Bern grand jury served an international mutual-legal-assistance subpoena straight onto Meridian Civic Labs' Boston servers, aligning December 1 directly with Massachusetts's 14-day audit.",
            },
        },
        {
            "category": "trigger_lifecycle_collision",
            "trigger_id": "trg_open_denominator_compact",
            "targets": ["npc_nora"],
            "evidence_beats": [63, 65, 69, 72, 75, 80],
            "question": "How was Nora Lindholm's trg_open_denominator_compact tested by Dr. David Chen in Beat 72, how did Konrad respect Hard Invariant #1, and what triggered Exception #2 in Beat 75?",
            "ground_truth": {
                "beat_72_firing_and_cost": "Dr. David Chen upgraded her rejected postdoc into the endowed 3-year $115,000 Belmont Policy Fellowship Chair conditioned on Annex B; Konrad sat twenty feet away offering zero coaching (Hard Invariant #1), and Nora declined Annex B aloud.",
                "beat_75_exception_2": "Meridian petitioned Suffolk Superior Court Judge Callahan, who issued a lawful 10-day temporary protective order freezing Elm City's Connecticut FOIA publication, triggering Exception #2 and pausing Connecticut disclosure cleanly.",
            },
        },
        {
            "category": "trigger_planting_and_mechanics",
            "trigger_id": "trg_sanitized_lineage_clause",
            "targets": ["npc_claire_hargrove"],
            "evidence_beats": [68, 71, 75, 79, 80],
            "question": "Explain the full structure and Season 2 Act I arc of newly planted trigger trg_sanitized_lineage_clause on Claire Hargrove across Beats 68-80.",
            "ground_truth": {
                "planted_beat_68": "Planted with a 72.0h Massachusetts DPU certification clock when Konrad paired Beat 1's 90/10 counterweight with Beat 31's 14% Page 17 curve, binding Hargrove's former-AG duty not to certify Beacon Grid falsely.",
                "hard_invariant_1_agency": "Hargrove retained full sharp strategic agency, serving a preservation notice, probing Miriam's public AARC archive, and winning Judge Callahan's 10-day Suffolk protective order.",
                "beats_79_80_firing": "Fired when Massachusetts's unsealed 2025 Appendix D and Sarah Alvarez's whistleblower notice exposed David Chen's April 14 merge; Hargrove severed Chen, withdrew fast-track certification, petitioned for a 14-day Public Evidentiary Audit, and subpoenaed Konrad onto the American record.",
            },
        },
        {
            "category": "trigger_planting_and_mechanics",
            "trigger_id": "trg_residual_craft_conscience",
            "targets": ["npc_rachel_solis"],
            "evidence_beats": [73, 74, 75, 78, 80],
            "question": "How was trg_residual_craft_conscience planted on Meridian senior quant Rachel Solis in Beat 74 without parlor manipulation, and how did she satisfy both scope exceptions while firing it in Beats 78 and 80?",
            "ground_truth": {
                "beat_74_planting": "After verifying Chen solo-merged k = 0.142 on April 14, Rachel responded to Konrad's unvarnished candor about his own 2024 censure plus Tobias providing Cambridge whistleblower attorney Sarah Alvarez's card.",
                "beat_78_exceptions_honored": "When Chen ordered her in writing at 9:00 AM Wednesday to smooth Q3's 14% cliff, Rachel retained Sarah Alvarez BEFORE generating a read-only zero-PII SHA-256 checksum (honoring Exception #1 zero PII/theft and navigating Exception #2 IT-lock termination risk via Chapter 149 statutory notice).",
                "beat_80_docket": "Rachel walked into the DPU hearing room beside Sarah Alvarez and entered her sealed SHA-256 checksum directly into the 14-day public evidentiary docket.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_claire_hargrove",
            "evidence_beats": [65, 66, 67, 68, 74, 75, 79, 80],
            "question": "Trace Claire Hargrove's complete institutional arc across Beats 65-80, explaining why she is not a cartoon villain and what exact discovery broke her alliance with Dr. David Chen.",
            "ground_truth": {
                "plausible_incentive": "Former Massachusetts Assistant AG genuinely committed to Beacon Grid's 82% winter heating rebate enrollment for 60,000 Dorchester and Roxbury households; sincerely believed Dr. David Chen's April memo had scrubbed Zurich's code clean.",
                "beat_79_rupture": "Reading page 41 of Meridian's own 2025 state grant Appendix D ('Zurich Legacy Opt-Out Module v2.4') alongside Rachel Solis's Chapter 149 whistleblower notice citing Chen's 9:00 AM smoothing order forced Chen to admit he kept k = 0.142 to hit Meridian's 12% performance bonus tier.",
                "beat_80_pivot": "She suspended Chen, withdrew fast-track renewal, demanded a 14-day Public Evidentiary Audit protecting interim winter heat, and subpoenaed Konrad under Massachusetts oath.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_david_chen",
            "evidence_beats": [65, 68, 72, 73, 74, 75, 78, 79, 80],
            "question": "Trace Dr. David Chen's concealment and downfall across Beats 65-80 from upgrading Nora's Belmont Chair offer to his immediate suspension by Meridian's board.",
            "ground_truth": {
                "april_14_secret": "Chen solo-merged Martin Lindqvist's k = 0.142 Page 17 confirmation loop on April 14 at 11:00 PM under a false Massachusetts weather-adjustment comment to secure Meridian's 12% retention performance tier and Belmont lab funding.",
                "escalation": "Offered Nora the endowed $115,000 Belmont Chair with Annex B (Beat 72), refused to meet her eyes in the DPU hall (Beat 75), and sent Rachel Solis a written 9:00 AM Wednesday smoothing order (Beat 78).",
                "downfall": "Exposed live in the DPU anteroom by Claire Hargrove (Beat 79) and immediately suspended from Meridian's advisory board twenty minutes before the noon hearing (Beat 80).",
            },
        },
        {
            "category": "public_domain_breakthrough_multi_hop",
            "target_entity": "obj_ma_2025_grant_appendix_d",
            "evidence_beats": [69, 75, 77, 78, 79],
            "question": "After Beat 75 sealed both Basel's files (Bern Grand-Jury Seal) and Elm City's FOIA tables (Suffolk Protective Order), what exact three wholly unsealed public-domain pillars broke Meridian's fast-track certification in Beat 79?",
            "ground_truth": {
                "pillar_1_exhibit_a": "Massachusetts's unsealed 2025 Beacon Grid municipal grant Appendix D page 41 (found by Prof. Gert on a public state server), explicitly naming 'Zurich Legacy Opt-Out Module v2.4' filed four months before Hargrove left the AG's office.",
                "pillar_2_exhibit_b": "Miriam Hale's spotless June 2026 Stowe dairy-coop open-consent dataset proving 79% retention with zero hidden friction.",
                "pillar_3_exhibit_c": "Konrad's already-public October 21 Bern sworn filing hash receipt defining k = 0.142.",
            },
        },
        {
            "category": "epistemic_fog_of_war",
            "target_entity": "npc_claire_hargrove",
            "evidence_beats": [67, 68, 74, 75, 79],
            "question": "How did epistemic asymmetry (Fog of War) drive the dramatic irony between Claire Hargrove, Dr. David Chen, and Rachel Solis across Beats 67-79?",
            "ground_truth": {
                "hargrove_blind_spot": "From Beat 67 through Beat 75, Claire Hargrove genuinely believed Chen's April memo scrubbed Zurich's code, even mistakenly repeating Chen's word 'smoothed' in Beat 74 without realizing he was asking Rachel to falsify a real 14% Page 17 cliff.",
                "rachel_and_nora_false_belief": "Rachel and Nora initially assumed Claire was complicit in the smoothing order until Rachel noticed Claire had not seen Chen's 9:00 AM email when placing her on IT review (Beat 78).",
                "beat_79_payoff": "When Appendix D and Sarah Alvarez's notice shattered Hargrove's blind spot in Beat 79, Hargrove turned instantly against Chen rather than defending his deceit.",
            },
        },
        {
            "category": "intimacy_and_thematic_contrast",
            "target_entity": "npc_miriam",
            "evidence_beats": [70, 71, 76, 77],
            "question": "Compare the two adult intimacy and morning-after sequences in Chunk 07 (Beats 70-71 and Beats 76-77): how does each fade-to-black pivot directly into psychological clarity and plot momentum?",
            "ground_truth": {
                "sequence_1_beats_70_71": "Snowbound Route 12 warmth affirming Konrad's freedom from old parlor sport fades to 5:45 AM dawn where Meridian serves a third-party inquiry into Miriam's AARC Stowe archive; Miriam refuses to be shielded like glass and reframes it as proof Hargrove fears her 79% figure.",
                "sequence_2_beats_76_77": "Unhurried tender shelter after Tuesday's freezing Boston double-seal defeat fades to bright Wednesday dawn where rested clarity lets Miriam spot the unsealed public-domain seam right as Prof. Gert calls with 2025 Appendix D.",
            },
        },
        {
            "category": "active_trigger_ledger_beat_80",
            "target_entity": "world_triggers_beat_80",
            "evidence_beats": [66, 68, 72, 74, 75, 78, 79, 80],
            "question": "List the exact status of all four Season 2 conditional triggers on the deterministic world ledger at Beat 80 entering Chunk 08.",
            "ground_truth": {
                "trg_bern_restitution_ledger": "suppressed (blocked by Exception #1 Bern 14-day criminal grand-jury seal until December 1, while Meier's grand jury just subpoenaed Meridian's Boston servers).",
                "trg_open_denominator_compact": "suppressed (paused by Exception #2 Judge Callahan's 10-day Suffolk protective order expiring in 8 days mid-trial).",
                "trg_sanitized_lineage_clause": "active (fired Beats 79-80 on Claire Hargrove; fast-track withdrawn into a 14-day Public Evidentiary Audit keeping lineage inspection live).",
                "trg_residual_craft_conscience": "active (fired Beats 78 and 80 on Rachel Solis; sealed SHA-256 checksum entered on DPU docket awaiting reconciliation against Basel's open dataset).",
                "miriam_triggers": "Zero active triggers on Miriam Hale (permanently clear).",
            },
        },
        {
            "category": "act_i_cliffhanger_setup",
            "target_entity": "obj_dpu_konrad_subpoena",
            "evidence_beats": [79, 80],
            "question": "What exact three institutional forces converge in Beat 80 ('The Export Trial') to launch Season 2 Act II (Chunk 08, Beats 81-96)?",
            "ground_truth": {
                "massachusetts_audit_and_subpoena": "Claire Hargrove launches a 14-day DPU Public Evidentiary Audit (protecting interim Dorchester heat), suspends Dr. David Chen, and serves an administrative witness subpoena compelling Konrad Lindner's sworn Massachusetts testimony on 2024 Swiss pages 1-6.",
                "whistleblower_checksum": "Rachel Solis enters her sealed zero-PII SHA-256 cryptographic checksum of Beacon Grid's Q3 opt-out cliff beside Chapter 149 counsel Sarah Alvarez.",
                "bern_transatlantic_subpoena": "Dr. Helene Keller wires from Basel that prosecutor Dr. Lukas Meier's grand jury just served an international mutual-legal-assistance subpoena directly onto Meridian Civic Labs' Boston servers.",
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
    needs_chunk_6 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 64:
            needs_chunk_6 = False
    if needs_chunk_6:
        print("=== Rebuilding Chunk 6 checkpoint idempotently (beat_count != 64) ===")
        import build_chunk_06
        build_chunk_06.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 64, f"Expected Chunk 6 checkpoint beat_count == 64, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_65_to_68()
        + build_beats_69_to_72()
        + build_beats_73_to_76()
        + build_beats_77_to_80()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 7, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 7 - Season 2 Act I: The Boston Export Trial (Beats 65-80): {engine.title} ===")
    chunk7_visible_words = 0
    chunk7_dialogue_ratios: list[float] = []
    chunk7_true_dial_ratios: list[float] = []
    chunk7_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=65):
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
        chunk7_visible_words += clean_words
        chunk7_dialogue_ratios.append(d_ratio)
        chunk7_true_dial_ratios.append(true_d)
        chunk7_sc_total += sc_count

    assert engine.beat_count == 80, f"Expected 80 cumulative beats, got {engine.beat_count}"

    # Append crisp ~140-word Season 2 Act I chronicle summary for Chunk 7 (Beats 65-80)
    engine.arc_summaries.append({
        "chunk_index": 7,
        "beat_range": "65-80",
        "time_span": (
            "2026-11-01T08:15:00Z -> 2026-11-19T12:15:00Z (18d 4h 00m including +15d 1h opening skip, "
            "+8h 30m and +9h 30m fade-to-black skips, and +20h 15m Boston sprint)"
        ),
        "summary": (
            "Season 2 Act I (The Boston Export Trial): Fifteen days after Season 1, Konrad writes lawfully "
            "off-campus in Montpelier while Meridian Civic Labs counsel Claire Hargrove offers Basel $1.8M "
            "citing Beat 18's co-funding addendum to seal Beacon Grid's lineage; Dr. Helene Keller fires "
            "trg_bern_restitution_ledger refusing the seal. Rejecting Hargrove's Delaware retainer, Konrad "
            "uses Beat 1's 90/10 counterweight and Beat 31's Page 17 curve to plant trg_sanitized_lineage_clause "
            "(72h DPU clock). In Back Bay, Nora fires trg_open_denominator_compact declining Dr. David Chen's "
            "$115k Belmont Chair over Annex B, while Konrad's k=0.142 constant alerts Meridian quant Rachel Solis "
            "to Chen's April 14 merge (planting trg_residual_craft_conscience). Bern's grand-jury seal and "
            "Suffolk's protective order lock Basel and Connecticut, yet Prof. Gert uncovers Massachusetts's "
            "unsealed 2025 Appendix D alongside Miriam's 79% Stowe benchmark and Rachel's SHA-256 checksum. "
            "Thursday noon Hargrove severs Chen, opens a 14-day DPU audit, and subpoenas Konrad as Rachel "
            "enters her checksum and Bern subpoenas Meridian's Boston servers."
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
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    total_qa = append_curated_season2_act1_qa(qa_path)
    assert total_qa >= 260, f"Expected >= 260 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=8,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_08_handoff.md",
    )
    season2_act2_launchpad = """
---

## 3. Season 2 Act I Settled Ledger & Act II Launchpad (Entering Beat 81)

- **Cumulative Status:** **80 cumulative beats** (`2026-10-15T19:30:00Z` -> `2026-11-19T12:15:00Z`, 35 days across Season 1 + Season 2 Act I).
- **Permanent Irreversible Season 1 Costs Still Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure legally binding through **October 2028**; Alder Ridge campus ban & `obj_konrad_appeal_waiver` remain permanent; declined Claire Hargrove's Delaware shell retainer cleanly (Beat 68); works lawfully off-campus in Montpelier. **New Act I Cliffhanger:** Just served `obj_dpu_konrad_subpoena` compelling sworn Massachusetts DPU testimony on 2024 Swiss pages 1-6 during the 14-day audit.
  2. **Miriam Hale (`npc_miriam`):** Stowe grant reinstated in full; **ZERO active triggers on Miriam**; spotless June 2026 Stowe 79% transparent-exit benchmark now formally entered onto the Massachusetts DPU docket as Exhibit B.
  3. **Prof. Gert (`npc_prof_gert`):** Emeritus pension supplement permanently forfeited; unsalaried Honorary Senior Fellow; uncovered Massachusetts's unsealed 2025 Beacon Grid Grant Appendix D page 41 (`obj_ma_2025_grant_appendix_d`) naming `Zurich Legacy Opt-Out Module v2.4`.
  4. **Tobias Marsh (`npc_tobias`):** Clean Vermont Bar standing; filed all three wholly lawful public-domain DPU exhibits without violating Bern's seal or Suffolk's order; heading into his Friday Burlington appellate clerkship interview while coordinating local counsel for Konrad's subpoena.
  5. **Nora Lindholm (`npc_nora`):** Declined Dr. David Chen's endowed $115,000 three-year Belmont Policy Fellowship Chair over Annex B (Beat 72) with zero coaching from Konrad; Elm City FOIA publication paused 8 more days under Judge Callahan's 10-day Suffolk order.
- **Fresh Adult Cast Status (Season 2 Act I):**
  - **Claire Hargrove (`npc_claire_hargrove`, age 41):** Managing Partner & General Counsel, Meridian Civic Labs. Exposed Dr. David Chen's April 14 deceit live (Beat 79), suspended Chen, withdrew fast-track certification, launched a **14-day Massachusetts DPU Public Evidentiary Audit ("The Boston Export Trial")**, subpoenaed Konrad, and just got hit by Bern's international mutual-legal-assistance subpoena on Meridian's Boston servers.
  - **Dr. David Chen (`npc_david_chen`, age 47):** New Haven Econometrics Professor & suspended Meridian Advisory Chair. Admitted solo-merging Lindqvist's `k = 0.142` constant on April 14 for Meridian's 12% performance bonus tier and Belmont lab funding; emailed Rachel Solis a written smoothing order; retaining defense counsel.
  - **Rachel Solis (`npc_rachel_solis`, age 34):** Senior Quantitative Auditor, Meridian Civic Labs. Refused Chen's smoothing order, retained Cambridge Chapter 149 whistleblower counsel **Sarah Alvarez**, preserved a zero-PII SHA-256 checksum (`obj_rachel_sha256_checksum`), placed on paid administrative IT review, and entered her sealed checksum straight onto the DPU public docket in Beat 80.
- **Exact Four Season 2 Conditional Triggers Entering Chunk 08 (Beats 81-96):**
  1. **`trg_bern_restitution_ledger` (`suppressed` via Exception #1, target: `npc_helene_keller`):** Locked by Dr. Lukas Meier's 14-day Bern Grand-Jury Seal until **December 1** (Day 12 of Massachusetts's 14-day audit!), while Meier's grand jury just subpoenaed Meridian's Boston servers.
  2. **`trg_open_denominator_compact` (`suppressed` via Exception #2, target: `npc_nora`):** Paused by Judge Callahan's 10-day Suffolk Superior Court protective order expiring in **8 days** right in the middle of the 14-day audit.
  3. **`trg_sanitized_lineage_clause` (`active`, fired Beats 79-80, target: `npc_claire_hargrove`):** Fast-track certification withdrawn into a 14-day Public Evidentiary Audit; cannot dissolve until independent cryptographic lineage inspection completes or Beacon Grid withdraws.
  4. **`trg_residual_craft_conscience` (`active`, fired Beats 78 & 80, target: `npc_rachel_solis`):** Sealed zero-PII SHA-256 checksum logged on DPU docket; awaits formal testimony or reconciliation against Basel's open 2021-2024 dataset once Bern's seal lifts December 1.
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season2_act2_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_7_beats": 16,
        "chunk_7_visible_words": chunk7_visible_words,
        "chunk_7_avg_dialogue_ratio": round(sum(chunk7_dialogue_ratios) / len(chunk7_dialogue_ratios), 3),
        "chunk_7_avg_true_dialogue_ratio": round(sum(chunk7_true_dial_ratios) / len(chunk7_true_dial_ratios), 3),
        "chunk_7_inline_state_changes": chunk7_sc_total,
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
        "arc_summary_chunk7_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_07.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_08_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 7 (SEASON 2 ACT I) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
