"""Build, validate, fold, and export Chunk 11 - Season 3 Act I: The Geneva-Washington Benchmark
& The Stability Annex (Beats 129-144) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 10 checkpoint (beat_count == 128), rebuilding Chunk 10 first
if world_state.json is absent or not at beat 128.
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


def build_beats_129_to_132() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 129-132 (Episode 1: The Defense & The Annex)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 129: Thu Jan 21, 2027 - 4:15 PM | Montpelier Public Reading Room | "Five Weeks Later"
    # Eve of Nora's January 22 Rule 9 doctoral defense; Claire fires trg_consortium_sunlight_covenant
    # publishing Beacon Hill's donor overlap while Dean Carolyne Ostrowski flies up with a revised annex.
    # =========================================================================
    p129 = (
        "Advancing five weeks and four days across quiet Vermont snow to 4:15 PM Thursday, January twenty-first, 2027 "
        "inside Montpelier's sunlit municipal public reading room strictly off Alder Ridge campus, I set my freshly "
        "printed open-access preprint of On Social Gravity and Unrigged Choice beside a thermos of openly bought Briggs "
        "dark Sumatran coffee and my intact October 2028 Bern censure order. Helping Prof. Gert arrange extra wooden "
        "chairs for tomorrow afternoon's off-campus Rule Nine doctoral defense while Tobias checks in cleanly off the "
        "Burlington appellate docket, I look up as Nora strides through the winter doors waving a couriered envelope "
        "from the Northeast Interstate Consortium just as Claire Hargrove dials onto the municipal speakerphone from Boston."
    )
    s129 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - LATE AFTERNOON",
        "",
        "Low January sun glints across deep snow outside municipal glass. Prof. Gert steadies a wooden chair beside Konrad's printed preprint as Nora lays a cream envelope near the humming speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "pale_january_afternoon_snow_glare_across_oak_archive_tables",
                "atmosphere": "brisk_eve_of_defense_energy_colliding_with_boston_sunlight_filing",
            },
            cause="Season 3 opens on the eve of Nora's January 22 Rule 9 defense inside Montpelier's public reading room",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "quiet_luminous_season_2_fulfillment -> lucid_winter_readiness",
            },
            cause="Konrad works lawfully off-campus five weeks after Season 2 honoring his October 2028 Bern censure",
        ),
        "",
        "NORA",
        "Before anyone checks my defense slides, read what landed on my Montpelier doorstep twenty minutes ago. Remember how Miriam and I posted our two-paragraph December fourteenth reply telling the Northeast Interstate Consortium to kill footnote seven on page one or keep their nine hundred thousand dollars? Well, they did not withdraw, and they did not kill the Stability Annex either.",
        "Instead, their Executive Chair, Provost Carolyne Ostrowski out of Amherst, just flew into Burlington early to sit in row one of my Rule Nine defense tomorrow, and she asked to meet all of us at six-thirty tonight across from Briggs Coffee Roasters with what she calls a pragmatic compromise revision. Meanwhile my open replication audit just crossed eleven thousand four hundred downloads, and Claire Hargrove has been buzzing my phone from Boston for ten minutes. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "sharp_protective_loyalty -> braced_eve_of_defense_vigilance",
                "knowledge_gained": "provost_carolyne_ostrowski_arrived_early_with_revised_900k_stability_annex",
            },
            cause="Nora receives Provost Ostrowski's couriered compromise notice on the eve of her January 22 defense",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_revised_stability_annex",
            magnitude=50,
            changes={
                "ownership_possession": "npc_nora_laid_on_montpelier_oak_table",
                "spatial_location": "montpelier_reading_room_oak_table",
                "functional_or_digital_state": "ostrowski_revised_consortium_cover_note_narrowing_review_to_14_days_while_preserving_telemetry_ban",
            },
            cause="Northeast Interstate Consortium counters Nora and Miriam's public December refusal with a revised annex",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Good afternoon, Montpelier, and yes, Nora, I rang three times because January fifteenth passed six days ago and Beacon Hill's trustees still pitched that nine-hundred-thousand-dollar fellowship to two Massachusetts public-policy deans this morning with footnote seven intact. Honoring my public-audit covenant to the letter, and keeping Konrad's October 2028 wall spotless with zero Boston utility consulting, Rachel Solis and I just published the full Massachusetts charitable donor-overlap ledger twenty minutes ago.",
        "Every trustee overlap tying Beacon Hill Civic Innovation Fund to Raymond Donovan's former bond committee and Brussels entity Adaptive Civic Systems now sits live on the Commonwealth portal right beside Dorchester's steady seventy-nine-point-five percent January cold-snap telemetry. Wait until Provost Ostrowski checks her phone before six-thirty. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "donor_overlap_ledger_published_live_on_massachusetts_portal",
            },
            cause="Claire Hargrove fires the Consortium Sunlight Covenant publishing Beacon Hill donor overlaps after trustees pitched the annex past Jan 15",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "boston_audit_board_office_over_speaker",
                "emotional": "razor_civic_watchdog_resolve -> crisp_statutory_momentum",
            },
            cause="Claire exercises her Massachusetts Open Audit Board sunlight mandate publicly",
        ),
        "",
        "PROF. GERT",
        "Bravo, Claire, and tell Rachel my forfeited Emeritus pension still feels like the finest bargain in Vermont whenever Boston posts clean numbers. Keep your clerk firewall spotless too, Tobias; Judge Morales will skin you alive if you touch an interstate dispute off the appellate bench. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "warm_unsentimental_pride -> dry_season_3_alertness",
            },
            cause="Gert honors his permanent pension loss while preparing the municipal hall for Nora's defense",
        ),
        "",
        "TOBIAS",
        "Zero legal representation from me, Professor, strictly off-duty courtroom manners before Nora defends tomorrow. I only drove down from Burlington to hold coats and remind everyone that Provost Ostrowski ran Amherst's grant office for twenty years. She is not Walter Penn; do not walk into six-thirty treating a pragmatic dean like a cartoon villain. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "warm_grounded_readiness -> careful_judicial_clerk_poise",
            },
            cause="Tobias maintains strict Burlington appellate clerkship neutrality while visiting for Nora's defense",
        ),
        "",
        "MIRIAM",
        "Tobias is right, and notice how neat Ostrowski's timing is: arriving the night before Nora's doctorate carrying compromise stationery while Claire's ledger just hit Boston's press desk. Leave your preprint right inside your coat, Konrad. Let us walk down the street at six-thirty and hear what nine hundred thousand dollars looks like in person. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "luminous_serene_season_2_curtain -> crisp_clear_eyed_curiosity",
            },
            cause="Trigger-free Miriam prepares to meet Provost Ostrowski openly beside Nora and Konrad",
        ),
    ])
    beats.append((p129, {
        "turn_metadata": {
            "beat_id": 129,
            "scene_title": "Five Weeks Later",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-01-21T16:15:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 — 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "39 days 7 hours 45 minutes",
            "calendar_check": "Advances monotonically from Sun Dec 13, 2026 08:30Z to Thu Jan 21, 2027 16:15Z, the exact eve of Nora's Jan 22 Rule 9 doctoral defense.",
            "why_cut_here": "Enters late right as Claire's Massachusetts sunlight publication collides with Provost Ostrowski's arrival in Montpelier.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Consortium Chair Ostrowski wants Nora and Miriam to accept a revised Stability Annex while Claire forces donor transparency into daylight.",
                    "what_if_they_fail": "Six New England universities sign a corporate-veto research annex under $900k cover before Nora's defense even closes.",
                    "why_now": "Claire just published the Beacon Hill donor ledger past the Jan 15 window, two hours before Ostrowski's 6:30 PM meeting.",
                },
                "value_charge_flip": "post_season_2_calm: + -> contested",
                "active_opposition_and_clock": "6:30 PM Montpelier meeting with Provost Ostrowski and tomorrow's Jan 22 Rule 9 doctoral defense.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Season 2's open-audit victories attracted polite institutional philanthropy carrying hidden vendor controls; SHOULD: New England academia wants $900k funding without admitting who drafted page three.",
            "pressure_and_dilemma": "Refusing Ostrowski outright risks alienating six public-policy departments; entertaining her compromise risks re-sealing click-step denominators.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Timer past 720h Jan 15 window; fires cleanly as Claire publishes Beacon Hill's donor-board overlap onto Massachusetts's public ledger while honoring Konrad's Oct 2028 rail.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Monitoring Adaptive Civic Systems across Europe and Washington ahead of early-2027 sessions.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Ostrowski flew up early with a revised Stability Annex", "Claire just published Beacon Hill's donor-board overlap in Boston"],
                    "falsely_believes": ["Ostrowski may fold once she sees Claire's Massachusetts publication"],
                    "hides": ["Quiet nerves ahead of defending her doctorate tomorrow afternoon"],
                    "must_not_know": ["That Thomas Vermeer himself is flying into Boston Sunday"],
                    "nested_tom": ["Nora believes Claire's publication gives her leverage at 6:30 PM"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Claire's donor ledger is live and Ostrowski wants a 6:30 PM table"],
                    "falsely_believes": ["Ostrowski is mainly worried about Massachusetts press coverage"],
                    "hides": ["Fierce quiet pride watching Konrad's finished preprint sit cleanly beside his Bern order"],
                    "must_not_know": ["What Adaptive Civic Systems' Boston counsel is drafting against Claire's Audit Board"],
                    "nested_tom": ["Miriam believes Ostrowski underestimates how unmoved Nora is by prestige now"],
                },
            },
            "cause_and_effect": "Because Nora and Miriam publicly rejected footnote seven on Dec 14 and Consortium trustees still pitched the annex past Jan 15, Claire fires her sunlight covenant just as Provost Ostrowski arrives in Montpelier.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Offers to sue the Consortium on Nora's behalf.",
                    "original_chosen_reaction": "Strictly respects his Burlington appellate clerkship neutrality and warns the room not to misread a seasoned dean as a cartoon villain.",
                    "new_light_reframe": "Grounds Season 3 in realistic institutional complexity rather than melodrama.",
                    "voice_fingerprint_check": "Appellate clerk prudence paired with warm Montpelier pragmatism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady discipline guarding his Oct 2028 Swiss compliance line.",
                    "whole_life_pressure": "Off-campus Vermont winter heating bill and page proofs for his independent monograph.",
                    "sensory_perceptions": {"sight": "Snow glare on oak tables", "hearing": "Claire's crisp Boston voice on speaker", "touch_and_kinesthetics": "Warm steel thermos in palm", "smell": "Dark Sumatran roast and old paper", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 1's rainy evening over Briggs coffee"],
                    "emotions": {"surface_emotion": "composed winter focus", "hidden_underlying_emotion": "quiet protective pride in Nora and Miriam"},
                    "needs": ["Keep his Oct 2028 rail spotless while reading the Consortium's real architect"],
                    "intentions": "Listen to Ostrowski at 6:30 without negotiating university grants.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp satisfaction seeing her public audit cross 11,400 downloads.",
                    "whole_life_pressure": "Final slide check for tomorrow's 2:00 PM Rule 9 doctoral defense.",
                    "sensory_perceptions": {"sight": "Heavy cream Consortium stationery", "hearing": "Chairs scraping pine floor", "touch_and_kinesthetics": "Cold wind sting on cheeks", "smell": "Wool and radiator heat", "taste": "Dry winter air"},
                    "triggered_memories": ["Turning down Dr. David Chen's Belmont Chair in Beat 72"],
                    "emotions": {"surface_emotion": "wry economist sharpness", "hidden_underlying_emotion": "quiet pre-defense adrenaline"},
                    "needs": ["Keep tomorrow's defense spotless and expose page three"],
                    "intentions": "Test Ostrowski's revised annex at 6:30.",
                    "internal_monologue": "Eleven thousand downloads and they still think a fourteen-day polish hides the same blacked-out column. Wait until Ostrowski reads Claire's portal.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; grounded adult calm.",
                    "whole_life_pressure": "Final bibliography revisions for her Stowe dissertation deposit.",
                    "sensory_perceptions": {"sight": "Konrad's printed preprint beside Bern's order", "hearing": "Gert's dry chuckle", "touch_and_kinesthetics": "Warm wool sleeves", "smell": "Dark Sumatran steam", "taste": "Trace of black coffee"},
                    "triggered_memories": ["Beat 124 opening the first Consortium packet over Saturday frost"],
                    "emotions": {"surface_emotion": "clear unhurried curiosity", "hidden_underlying_emotion": "warm serenity beside Konrad"},
                    "needs": ["Keep Nora's defense weekend focused and honest"],
                    "intentions": "Hear Ostrowski out without premature dismissal.",
                    "internal_monologue": "Tobias is right: polite institutional pragmatists are ten times harder to read than bullies like Walter Penn.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Zero bitterness over his forfeited Emeritus supplement; civic vigilance.",
                    "whole_life_pressure": "Left knee stiff in January cold; Ruth expects him home for supper at eight.",
                    "sensory_perceptions": {"sight": "Rows of wooden chairs ready for tomorrow", "hearing": "Municipal radiator hiss", "touch_and_kinesthetics": "Solid oak chair back", "smell": "Archive dust and wool", "taste": "Peppermint lozenge"},
                    "triggered_memories": ["Forfeiting his pension in Beat 55 to save clean governance"],
                    "emotions": {"surface_emotion": "dry civic humor", "hidden_underlying_emotion": "deep pride in Nora's Rule 9 milestone"},
                    "needs": ["Run a spotless public defense hall tomorrow"],
                    "intentions": "Attend the 6:30 cafe meeting as Montpelier's steady anchor.",
                    "internal_monologue": "Claire Hargrove just lit a match under Beacon Hill, and Carolyne Ostrowski is walking straight into Montpelier snow. Interesting evening ahead.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined judicial-clerk boundary reflex learned under Judge Morales.",
                    "whole_life_pressure": "Two appellate bench memos waiting on his Burlington desk Monday morning.",
                    "sensory_perceptions": {"sight": "Snow piled on reading-room sills", "hearing": "Claire's crisp legal phrasing", "touch_and_kinesthetics": "Chilled fingers warming around coat pockets", "smell": "Cold air and damp wool", "taste": "Plain tap water"},
                    "triggered_memories": ["Running through Kendall snow in Beat 119"],
                    "emotions": {"surface_emotion": "calm grounded warmth", "hidden_underlying_emotion": "protective loyalty toward Nora"},
                    "needs": ["Support his friends personally while keeping zero judicial conflict"],
                    "intentions": "Stay off case strategy and celebrate Nora tomorrow.",
                    "internal_monologue": "Judge Morales was crystal clear about clerk firewalls, so I stay strictly off the brief, though I can still warn them not to underestimate Carolyne Ostrowski.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant actively firing.",
                    "whole_life_pressure": "Smaller Jamaica Plain apartment rent on public salary after Delaware wiped her Meridian equity.",
                    "sensory_perceptions": {"sight": "Live Massachusetts audit portal on dual monitors", "hearing": "Office phones already ringing from Beacon Hill", "touch_and_kinesthetics": "Cold office radiator", "smell": "Paper coffee cup", "taste": "Plain roast"},
                    "triggered_memories": ["Downsizing out of Back Bay in Beat 121"],
                    "emotions": {"surface_emotion": "crisp statutory poise", "hidden_underlying_emotion": "sharp satisfaction testing Beacon Hill"},
                    "needs": ["Hold Massachusetts's public ledger firm against incoming legal pushback"],
                    "intentions": "Monitor Beacon Hill and Adaptive Civic Systems' reaction.",
                    "internal_monologue": "Let Adaptive Civic Systems explain why a philanthropic university fund needs a Brussels software underwriter.",
                    "offscreen_activity": "Claire and Rachel publish Beacon Hill's donor-overlap table onto the Massachusetts Open Civic Utility Audit portal.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic university budget pressure colliding with scholarly standards.",
                    "whole_life_pressure": "Twelve junior fellows across six New England campuses relying on the $900k renewal.",
                    "sensory_perceptions": {"sight": "Montpelier Inn lobby frost", "hearing": "Phone buzzing with Boston press inquiries", "touch_and_kinesthetics": "Tight leather briefcase handle", "smell": "Hotel wool and salt", "taste": "Tepid tea"},
                    "triggered_memories": ["Amherst budget cuts of 2025"],
                    "emotions": {"surface_emotion": "imperturbable administrative calm", "hidden_underlying_emotion": "sharp irritation at Claire Hargrove's press splash"},
                    "needs": ["Save the $900k interstate consortium without turning it into a public scandal"],
                    "intentions": "Meet Nora, Miriam, Gert, and Konrad at 6:30 PM to present the revised 14-day annex.",
                    "internal_monologue": "Claire Hargrove just blew up two months of interstate university negotiation for a headline. Let us see if Nora Lindholm actually cares about keeping public-policy labs funded.",
                    "offscreen_activity": "Checks Claire's newly published Massachusetts donor ledger on her tablet before walking toward the Montpelier corner cafe.",
                },
            ],
        },
        "screenplay_beat": {"script": s129},
        "player_handoff": {
            "active_dilemma": "Provost Carolyne Ostrowski has arrived in Montpelier with a revised Stability Annex minutes after Claire Hargrove exposed Beacon Hill's Brussels underwriter.",
            "prompt": "How do you approach the 6:30 PM cafe table while strictly honoring your October 2028 Bern rail?",
        },
    }))

    # =========================================================================
    # BEAT 130: Thu Jan 21, 2027 - 6:30 PM | Montpelier Corner Cafe | "The Pragmatic Provost"
    # Fresh adult NPC Dean Carolyne Ostrowski (56) defends the $900k grant realistically; friction check
    # as she challenges Nora's idealism, and Konrad's quiet metadata question exposes Brussels's hand
    # and reveals Thomas Vermeer is flying to Boston Sunday.
    # =========================================================================
    p130 = (
        "Advancing two hours and fifteen minutes to 6:30 PM inside the warm wooden back booth of the Montpelier corner "
        "cafe directly across the snowy street from Briggs Coffee Roasters, I sit quietly beside Miriam, Nora, and Prof. "
        "Gert without taking a pen or offering to negotiate a single grant clause, keeping my October 2028 Bern censure "
        "strictly untouched. Listening calmly as Provost Carolyne Ostrowski lays out the real budget stakes behind the "
        "revised fourteen-day Stability Annex, I ask only one plain, uncadenced question once she slides the updated "
        "page three across the pine table: whether Amherst's own university counsel wrote paragraph three's telemetry "
        "clause, or whether the Brussels underwriter sent over the exact wording."
    )
    s130 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - NIGHT",
        "",
        "Snow drifts past dark storefront glass opposite Briggs Coffee Roasters. Provost Carolyne Ostrowski, fifty-six, silver-streaked bob neat above a navy wool coat, sets her phone face-down beside a clean four-page draft. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_cafe",
            magnitude=25,
            changes={
                "lighting": "warm_amber_booth_lamps_against_january_snowfall",
                "atmosphere": "sharp_pragmatic_clash_over_interstate_university_funding",
            },
            cause="Provost Carolyne Ostrowski meets Nora, Miriam, Prof. Gert, and Konrad across from Briggs Coffee Roasters",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=50,
            changes={
                "location": "montpelier_cafe",
                "age": 56,
                "role": "northeast_interstate_consortium_chair_and_provost",
                "emotional": "brisk_administrative_command -> stung_defensive_realism",
            },
            cause="Provost Ostrowski enters Season 3 directly after seeing Claire Hargrove's Massachusetts donor publication",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Let us skip the polite Vermont preamble, because Claire Hargrove's little Massachusetts press stunt twenty minutes ago just triggered six frantic voicemails from my university presidents. First, congratulations in advance on tomorrow's Rule Nine defense, Nora; Amherst is proud to co-sign your doctorate. Second, stop treating nine hundred thousand dollars like a cartoon bribe.",
        "Three public-policy departments in our six-university consortium just took state budget cuts. That Beacon Hill grant pays twelve junior doctoral stipends and funds six real municipal access audits across New England. I already pushed our underwriters to cut page three's review window from thirty days down to fourteen so nobody can call it a gag. Do not sit in a warm cafe lecturing me on pure ethics while twelve twenty-four-year-olds lose their research seats in February. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "montpelier_cafe",
                "emotional": "braced_eve_of_defense_vigilance -> cool_stung_focus",
            },
            cause="Ostrowski hits Nora's real concern for junior doctoral researchers without caricaturing her",
        ),
        "",
        "NORA",
        "Nobody at this table laughs at twelve doctoral stipends, Dean Ostrowski; I almost lost mine in December. Read line twelve of your fourteen-day revision anyway. It cuts the calendar in half and still bans publishing raw step-level vendor exit telemetry without underwriter sign-off. That means if an enrolled resident abandons a municipal heating portal on click three, my fellows still cannot print the denominator.",
        "",
        "MIRIAM",
        "And notice who is not trying to negotiate your contract tonight, Dean Ostrowski: Konrad stays strictly on his own side of Bern's 2028 line. He simply asked a factual question any provost ought to check before six presidents vote next week. Did Amherst legal counsel write line twelve, or did Brussels?",
        "",
        "Ostrowski hesitates a crisp half-second, flipping the staple back to the clean blue footer block on page four. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=25,
            changes={
                "knowledge_gained": "konrad_and_miriam_spotted_brussels_drafting_origin_of_line_twelve",
                "emotional": "stung_defensive_realism -> cool_uncomfortable_candor",
            },
            cause="Konrad's plain authorship question forces Ostrowski to acknowledge Adaptive Civic Systems' legal template",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Fine. Adaptive Civic Systems' Brussels legal desk supplied the standard municipal interoperability clause because three European ministries require uniform stability buffers. Before you start comparing them to Martin Lindqvist, however, do your homework. Adaptive Civic Systems' Managing Director, Thomas Vermeer, severed Lindqvist's unit before Bern ever filed indictments, never forged a timestamp in his life, and is flying into Boston Sunday specifically to meet Geneva Rapporteur Dr. Sabine Hofstetter and Senate Majority Counsel Owen Gallagher in daylight.",
        "I am still attending your defense tomorrow at two, Nora, because your math earned the room. Yet if you expect six university presidents to walk away from nine hundred thousand dollars on Monday, you had better show me hard empirical proof that Thomas Vermeer's stability buffer hides real harm, not just Boston gossip. Good night, Arthur. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "montpelier_cafe",
                "knowledge_gained": "thomas_vermeer_severed_lindqvist_early_and_flies_to_boston_sunday_for_hofstetter_and_gallagher",
            },
            cause="Ostrowski reveals Thomas Vermeer's clean legal posture and Sunday Boston arrival alongside Owen Gallagher",
        ),
        "",
        "PROF. GERT",
        "Good night, Carolyne. Watch the black ice on State Street. Well, Konrad, Miriam: Tobias warned us she was no Walter Penn. And Sunday in Boston just got a great deal sharper.",
    ])
    beats.append((p130, {
        "turn_metadata": {
            "beat_id": 130,
            "scene_title": "The Pragmatic Provost",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-01-21T18:30:00Z",
            "in_world_day_label": "Thursday, Jan 21, 2027 — 6:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m on Thu Jan 21, 2027 to 18:30Z.",
            "why_cut_here": "Cuts the instant Ostrowski reframes Adaptive Civic Systems as a legally spotless European technocracy arriving Sunday in Boston.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ostrowski wants Nora and Miriam to stop scuttling $900k of university fellowships; Konrad wants to expose who wrote line twelve.",
                    "what_if_they_fail": "Nora looks like an ideological purist blocking twelve doctoral stipends.",
                    "why_now": "Claire's Massachusetts ledger already rattled six university presidents before tomorrow's defense.",
                },
                "value_charge_flip": "moral_simplicity: + -> complicated",
                "active_opposition_and_clock": "Sunday Boston arrival of Thomas Vermeer, Dr. Sabine Hofstetter, and Senate Counsel Owen Gallagher.",
                "someone_behaves_badly": "Provost Ostrowski brusquely interrupts cafe pleasantries and accuses Nora of lecturing from a warm booth while twelve junior researchers risk losing funding.",
            },
            "core_problem": "IS: Season 3's opponent is not a clumsy forger like Lindqvist, and Ostrowski is protecting genuine university jobs; SHOULD: Transparency cannot hide behind polite 14-day telemetry bans.",
            "pressure_and_dilemma": "Attacking Ostrowski alienates decent academic allies; accepting line twelve quietly re-seals raw opt-out attrition.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire's 4:15 PM donor-overlap publication already triggered six panicked university president calls to Ostrowski.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter's Geneva-Washington inquiry is moving into Boston on Sunday with Senate Counsel Owen Gallagher.",
                },
            ],
            "who_knows_what": {
                "npc_carolyne_ostrowski": {
                    "knows": ["Claire published Beacon Hill's donor overlaps", "Brussels supplied line twelve's interoperability language", "Thomas Vermeer arrives in Boston Sunday"],
                    "falsely_believes": ["Vermeer's stability buffer is merely a benign European ministry interoperability safeguard"],
                    "hides": ["Genuine discomfort that Adaptive's lawyers refused to drop line twelve completely"],
                    "must_not_know": ["That Vermeer's 48-hour reflective pause hides a Day-45 deferred billing fee"],
                    "nested_tom": ["Ostrowski believes Nora will soften once confronted with twelve junior researchers' stipends"],
                },
                "npc_prof_gert": {
                    "knows": ["Ostrowski is sincerely defending twelve academic stipends", "Vermeer severed Lindqvist cleanly before Bern's indictment"],
                    "falsely_believes": ["Nora's defense tomorrow will remain strictly academic before Boston starts Monday"],
                    "hides": ["Quiet respect for Ostrowski's toughness"],
                    "must_not_know": ["That Adaptive's Boston counsel is already drafting a stay against Claire's Audit Board"],
                    "nested_tom": ["Gert believes Konrad spotted the exact Brussels authorship crack in Ostrowski's certainty"],
                },
            },
            "cause_and_effect": "Because Konrad asks plainly who authored line twelve without negotiating grants, Ostrowski admits Brussels drafted it and reveals Thomas Vermeer is meeting Sabine Hofstetter and Owen Gallagher in Boston Sunday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "obvious_cliche_reaction": "Sneers like a corrupt dean and threatens Nora's Amherst committee.",
                    "original_chosen_reaction": "Affirms Nora's Rule 9 defense honestly while forcefully defending twelve real doctoral stipends and demanding empirical proof rather than slogans.",
                    "new_light_reframe": "Elevates the $900k grant from a cartoon bribe into a genuine institutional crucible.",
                    "voice_fingerprint_check": "Brisk New England provost pragmatism grounded in budgets and governance.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition of a cleaner, far more formidable technocratic adversary.",
                    "whole_life_pressure": "Cold Montpelier drive back down Route 12 after supper.",
                    "sensory_perceptions": {"sight": "Clean blue Brussels footer block on page four", "hearing": "Espresso steam behind counter", "touch_and_kinesthetics": "Warm wooden bench", "smell": "Roast coffee and melting snow", "taste": "Plain dark roast"},
                    "triggered_memories": ["Beat 67 meeting Claire Hargrove in this exact booth"],
                    "emotions": {"surface_emotion": "calm analytical stillness", "hidden_underlying_emotion": "braced respect for a real intellectual duel"},
                    "needs": ["Understand Vermeer's actual mechanism before Sunday"],
                    "intentions": "Observe Ostrowski's discomfort with Brussels drafting without crossing Bern's rail.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Pride in protecting public-university budgets warring with academic distaste for hidden denominators.",
                    "whole_life_pressure": "Six angry university presidents texting her phone before a 9:00 PM trustees call.",
                    "sensory_perceptions": {"sight": "Briggs Coffee Roasters glowing across snowy street", "hearing": "Cafe door chime", "touch_and_kinesthetics": "Cold fingertips on glossy folder", "smell": "Dark coffee and wet wool", "taste": "Black tea"},
                    "triggered_memories": ["Cutting four graduate lines at Amherst after state funding stalled"],
                    "emotions": {"surface_emotion": "brisk provost command", "hidden_underlying_emotion": "nagging unease over Brussels refusing to drop line twelve"},
                    "needs": ["Keep $900k alive without signing a dirty academic muzzle"],
                    "intentions": "Demand empirical proof rather than slogans before Monday's consortium briefing.",
                    "internal_monologue": "Lindner did not even raise his voice, and he went straight to page four's drafting footer. If Vermeer actually hid something inside that clause, I need to see raw numbers before I put Amherst's seal on it.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Stung empathy for junior researchers paired with unyielding open-denominator rigor.",
                    "whole_life_pressure": "Needs eight hours of sleep before defending her doctorate at two tomorrow.",
                    "sensory_perceptions": {"sight": "Line twelve printed clean on cream paper", "hearing": "Ostrowski's brisk heel clicks leaving", "touch_and_kinesthetics": "Chilled knuckles on ceramic mug", "smell": "Cinnamon and wet cedar", "taste": "Bitter espresso"},
                    "triggered_memories": ["Being told in Beat 82 not to treat Rachel's mortgage like a natural experiment"],
                    "emotions": {"surface_emotion": "sharp clear restraint", "hidden_underlying_emotion": "quiet determination to prove Vermeer's mechanism mathematically"},
                    "needs": ["Win her doctorate cleanly tomorrow and get raw data on Vermeer"],
                    "intentions": "Refuse line twelve while treating Ostrowski's budget concern seriously.",
                    "internal_monologue": "She is right about those twelve junior researchers, which makes Brussels hiding behind them twice as infuriating. Tomorrow I earn the doctorate, and Sunday we test Vermeer's math.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; attentive ethnographic read of Ostrowski's sincere conflict.",
                    "whole_life_pressure": "Final seating notes for Gert's municipal defense hall tomorrow.",
                    "sensory_perceptions": {"sight": "Snowflakes catching yellow streetlight outside", "hearing": "Ostrowski's hesitant half-second over page four", "touch_and_kinesthetics": "Warm wool knee brushing Konrad's calmly", "smell": "Fresh dark roast across the lane", "taste": "Black tea"},
                    "triggered_memories": ["Beat 18 seeing Dr. Helene Keller's conflicted patrician pride"],
                    "emotions": {"surface_emotion": "calm grounded observation", "hidden_underlying_emotion": "fascination at how cleanly Ostrowski responded to facts"},
                    "needs": ["Keep tomorrow's celebration pure for Nora"],
                    "intentions": "Note Ostrowski's genuine openness to empirical proof.",
                    "internal_monologue": "Carolyne Ostrowski is movable by real numbers, not guilt. That is the best piece of news we could have gotten tonight.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran administrator instinct spotting an honorable colleague in a fiscal vise.",
                    "whole_life_pressure": "Driving home slow along icy Route 12 before Ruth worries.",
                    "sensory_perceptions": {"sight": "Cream folder vanishing into Ostrowski's coat", "hearing": "Cafe bell ringing shut", "touch_and_kinesthetics": "Stiff knee shifting off oak bench", "smell": "Wet wool and coffee", "taste": "Warm cider"},
                    "triggered_memories": ["Twenty years of faculty budget committees"],
                    "emotions": {"surface_emotion": "dry collegial warmth", "hidden_underlying_emotion": "sober anticipation of Sunday's Boston clash"},
                    "needs": ["Make tomorrow's defense unforgettable for Nora"],
                    "intentions": "Send everyone home early to rest before two o'clock.",
                    "internal_monologue": "Thomas Vermeer severed Martin Lindqvist before Bern even struck. That means Season Three is not about catching a crook; it is about testing a philosophy.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Calm European technocratic certainty that unnudged choice harms vulnerable citizens in winter.",
                    "whole_life_pressure": "Overnight Brussels-to-Boston flight dossier and Dutch ministry check-in.",
                    "sensory_perceptions": {"sight": "Glass Brussels boardroom rain", "hearing": "Legal counsel summarizing Claire Hargrove's Massachusetts donor upload", "touch_and_kinesthetics": "Crisp linen cuff", "smell": "Belgian espresso", "taste": "Dry roast"},
                    "triggered_memories": ["Watching Rotterdam fuel arrears spike in winter 2024"],
                    "emotions": {"surface_emotion": "urbane composure", "hidden_underlying_emotion": "intellectual curiosity about Konrad Lindner's monograph"},
                    "needs": ["Freeze premature sub-vendor disclosure in Boston and persuade Senate Counsel Owen Gallagher Sunday"],
                    "intentions": "Authorize Boston counsel to file a targeted charitable-trust stay notice tomorrow morning.",
                    "internal_monologue": "Ms. Hargrove wants a press headline, while her own city needs stable heating budgets. Let our Boston lawyers file the stay cleanly tomorrow while I read Lindner's four chapters on the flight.",
                    "offscreen_activity": "Reviews Konrad's four open preprint chapters in Brussels and authorizes Boston counsel to serve a charitable-trust and trade-secret stay notice on Massachusetts's Open Audit Board.",
                },
            ],
        },
        "screenplay_beat": {"script": s130},
        "player_handoff": {
            "active_dilemma": "Provost Ostrowski admits Brussels drafted line twelve yet demands empirical proof against Thomas Vermeer before six universities reject $900k.",
            "prompt": "How do you honor your permanent Alder Ridge campus ban while supporting Nora's Rule 9 doctoral defense tomorrow afternoon?",
        },
    }))

    # =========================================================================
    # BEAT 131: Fri Jan 22, 2027 - 2:40 PM | Montpelier Municipal Civic Hall | "Doctor Lindholm"
    # Nora's Rule 9 doctoral defense held off Alder Ridge campus so Konrad sits behind the public rail
    # lawfully. Nora earns her PhD with distinction; Claire & Rachel burst in with Adaptive's Boston
    # stay notice and Sabine Hofstetter + Owen Gallagher moving the benchmark roundtable up to Monday.
    # =========================================================================
    p131 = (
        "Advancing twenty hours and ten minutes to 2:40 PM Friday, January twenty-second inside Montpelier's sunlit "
        "Municipal Civic Hall wholly off Alder Ridge campus grounds, I sit quietly in the last public row beside Miriam "
        "and Tobias with my wool coat across my knees, honoring my permanent Alder Ridge campus ban and October 2028 "
        "Bern rail to the millimeter while watching Nora Lindholm finish her Rule Nine doctoral defense before "
        "Chairwoman Margaret Hollis, Prof. Gert, Amherst's external examiner, and Basel's live econometrics bridge. "
        "Rising cleanly to applaud the unanimous distinction vote alongside Provost Carolyne Ostrowski, I keep my voice "
        "low when the heavy oak vestibule doors swing wide and Claire Hargrove and Rachel Solis step in out of the "
        "Vermont snow carrying a blue Massachusetts court stay folder."
    )
    s131 = "\n".join([
        "INT. MONTPELIER MUNICIPAL CIVIC HALL - AFTERNOON",
        "",
        "Bright January sun floods tall municipal windows. Chairwoman Margaret Hollis raps the oak podium once as applause fills the off-campus hall; beside Konrad in the rear row, Miriam grins warmly while Claire Hargrove and Rachel Solis slip inside the vestibule stamping snow off their boots. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_civic_hall",
            magnitude=50,
            changes={
                "lighting": "crisp_friday_afternoon_winter_sun_across_public_auditorium",
                "atmosphere": "earned_doctoral_triumph_interrupted_by_boston_stay_notice",
                "access_security": "open_municipal_civic_hall_wholly_outside_alder_ridge_campus",
            },
            cause="Nora Lindholm completes her off-campus Rule 9 public doctoral defense unanimously",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "montpelier_civic_hall",
                "role": "doctor_of_economics_open_denominator_auditor",
                "emotional": "cool_stung_focus -> luminous_sovereign_doctorate_pride",
                "social_relational": "awarded_rule_9_doctorate_with_unanimous_distinction_without_belmont_nda",
            },
            cause="Margaret Hollis, Prof. Gert, Amherst, and Basel unanimously confer Dr. Nora Lindholm's doctorate",
        ),
        "",
        "CHAIRWOMAN MARGARET HOLLIS",
        "Let the public inter-university record reflect two-forty PM, January twenty-second, 2027, convened off campus in full municipal daylight. By unanimous vote of Amherst, Montpelier, and Basel's independent Econometrics Panel under Rule Nine, the dissertation on unredacted civic-utility denominators passes with distinction. Congratulations, Dr. Nora Lindholm; you earned every letter without signing a single gag clause. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_margaret_hollis",
            magnitude=25,
            changes={
                "location": "montpelier_civic_hall",
                "emotional": "icy_unyielding_enforcement -> austere_genuine_academic_pride",
            },
            cause="Margaret Hollis formally confers Nora's external Rule 9 doctorate",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Superb work, Dr. Lindholm, truly airtight on the Dorchester triple-decker variance. Every dean in my consortium ought to read section four before Tuesday. Wait a second, Claire Hargrove, did you actually drive three hours north in January snow to crash a graduation reception? "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=25,
            changes={
                "location": "montpelier_civic_hall",
                "emotional": "cool_uncomfortable_candor -> startled_watchful_poise",
            },
            cause="Ostrowski honors Nora's defense sincerely before spotting Claire Hargrove's court folder",
        ),
        "",
        "CLAIRE HARGROVE",
        "First, congratulations, Dr. Lindholm; Rachel brought hot cider in the trunk and we would not miss this afternoon for any lawyer in Boston. Second, Carolyne, your Brussels underwriters moved fast. Three hours after my Audit Board published Beacon Hill's donor overlap yesterday, Adaptive Civic Systems' Boston firm served us with a Suffolk administrative charitable-trust and trade-secret stay blocking us from publishing their sub-vendor dropout tables until a judge rules next week. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_adaptive_stay_notice",
            magnitude=50,
            changes={
                "ownership_possession": "npc_claire_hargrove_carrying_stamped_suffolk_stay",
                "spatial_location": "montpelier_civic_hall_vestibule",
                "functional_or_digital_state": "suffolk_administrative_stay_temporarily_blocking_beacon_hill_sub_vendor_tables",
            },
            cause="Adaptive Civic Systems' Boston counsel serves a charitable-trust and trade-secret stay against Massachusetts's Audit Board",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "montpelier_civic_hall",
                "emotional": "crisp_statutory_momentum -> taut_combative_focus",
            },
            cause="Claire drives north to celebrate Nora and brief the circle on Adaptive's Boston stay",
        ),
        "",
        "RACHEL SOLIS",
        "And that is only half the wire, Nora, Miriam. Dr. Sabine Hofstetter just landed at Logan from Geneva alongside U.S. Senate Majority Counsel Owen Gallagher. Because Adaptive's stay hit Boston press at noon, Dr. Hofstetter moved the joint Geneva-Washington Behavioral Governance Roundtable up to Boston Public Library Sunday afternoon and formal Day One Monday morning at ten-thirty. She cited Konrad's four open monograph chapters on the public notice, strictly zero fee and zero appointment, and requested both Dr. Nora Lindholm and Miriam Hale on the open benchmark panel. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=25,
            changes={
                "location": "montpelier_civic_hall",
                "emotional": "luminous_quiet_craft_pride -> energized_benchmark_urgency",
            },
            cause="Rachel delivers Hofstetter and Gallagher's accelerated Sunday-Monday Boston schedule",
        ),
        "",
        "PROF. GERT",
        "Well, Dr. Lindholm, you got exactly three minutes of peace before two continents called your new title. Carolyne, stop frowning at Claire's blue folder and come join us at the Montpelier reading room tomorrow morning at ten-thirty before you drive back to Amherst. Tonight belongs strictly to cider and our brand-new doctor. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=10,
            changes={
                "location": "montpelier_civic_hall",
                "emotional": "dry_season_3_alertness -> warm_fierce_mentorial_joy",
            },
            cause="Gert protects Nora's celebration while locking Ostrowski into Saturday morning's reading-room table",
        ),
    ])
    beats.append((p131, {
        "turn_metadata": {
            "beat_id": 131,
            "scene_title": "Doctor Lindholm",
            "location_id": "loc_montpelier_civic_hall",
            "in_world_timestamp": "2027-01-22T14:40:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 — 2:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 10 minutes",
            "calendar_check": "Advances monotonically from Thu Jan 21 18:30Z to Fri Jan 22, 2027 14:40Z, the exact date locked in Beat 121 for Nora's Rule 9 defense.",
            "why_cut_here": "Lands the emotional payoff of Nora's earned doctorate and immediately pivots to Adaptive's Boston stay and Hofstetter's accelerated schedule.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora earns her unrigged doctorate while Claire needs Ostrowski and the team to confront Adaptive's Boston stay before Monday.",
                    "what_if_they_fail": "Adaptive's administrative stay freezes Massachusetts's donor audit while six universities ratify the $900k annex.",
                    "why_now": "Sabine Hofstetter and Senate Counsel Owen Gallagher just landed at Logan and moved the benchmark roundtable up to Sunday/Monday.",
                },
                "value_charge_flip": "celebration: + -> compressed_urgency",
                "active_opposition_and_clock": "Adaptive Civic Systems' Suffolk administrative stay and Sunday's accelerated Boston roundtable.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Nora proved open scholarship wins honors without NDAs, yet Adaptive's sleek legal machinery already stayed Claire's Audit Board; SHOULD: Public audit benchmarks must outpace corporate legal delays.",
            "pressure_and_dilemma": "Ostrowski must attend tomorrow's reading-room session knowing her own underwriters just filed a stay against Massachusetts's Audit Board.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Adaptive's Suffolk charitable-trust stay temporarily pauses sub-vendor table publication pending judicial review while Claire's published donor overlaps remain live.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter lands at Logan and accelerates Boston's Sunday-Monday Geneva-Washington benchmark roundtable citing Konrad's open monograph unpaid.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["She is officially Dr. Nora Lindholm with unanimous Rule 9 distinction", "Adaptive served a stay on Claire", "Hofstetter invited her to Boston Monday"],
                    "falsely_believes": ["Ostrowski will back away from Adaptive immediately after hearing about the stay"],
                    "hides": ["Unexpected warm emotion hearing Margaret Hollis call her Dr. Lindholm"],
                    "must_not_know": ["That four university presidents are already pushing Ostrowski to fast-track the $900k ratification"],
                    "nested_tom": ["Nora believes Claire's stay actually strengthens her case in front of Ostrowski"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Adaptive's Boston counsel stayed sub-vendor dropout tables", "Hofstetter and Gallagher landed at Logan"],
                    "falsely_believes": ["Owen Gallagher is merely a neutral Senate observer"],
                    "hides": ["Exhaustion from driving three hours north after an all-night legal triage"],
                    "must_not_know": ["That utility lobbyists are already pitching a federal preemption clause to Gallagher's committee"],
                    "nested_tom": ["Claire believes putting the stay directly in front of Ostrowski at Nora's defense cracks Ostrowski's defense of Brussels"],
                },
            },
            "cause_and_effect": "Because Claire published Beacon Hill's donor overlaps yesterday, Adaptive Civic Systems serves a Suffolk stay and Dr. Sabine Hofstetter accelerates Boston's Geneva-Washington benchmark right as Nora earns her doctorate.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Turns Nora's defense straight into an emergency strategy panic.",
                    "original_chosen_reaction": "Protects tonight cleanly for Nora's earned celebration while calmly locking Ostrowski into Saturday 10:30 AM at the Montpelier reading room.",
                    "new_light_reframe": "Shows earned human belonging and real craft joy coexisting beside institutional stakes.",
                    "voice_fingerprint_check": "Dry, grounded Vermont mentor authority.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet joy watching Nora succeed completely on her own math while his campus ban stays cleanly respected.",
                    "whole_life_pressure": "Respecting his permanent Alder Ridge ban by staying in municipal off-campus spaces.",
                    "sensory_perceptions": {"sight": "Sunlit oak podium and Claire's blue stay folder", "hearing": "Warm applause echoing off plaster", "touch_and_kinesthetics": "Folded wool coat on knees", "smell": "Melting boot snow and cedar", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 120 hearing Vogel uphold October 2028 cleanly"],
                    "emotions": {"surface_emotion": "quiet warm poise", "hidden_underlying_emotion": "deep gratitude seeing honest work endure"},
                    "needs": ["Honor Nora's night and prepare for tomorrow's Ostrowski session"],
                    "intentions": "Congratulate Nora without pulling focus, then return with Miriam to Route 12.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated release after months of New Haven committee threats.",
                    "whole_life_pressure": "Her parents are calling from Chicago at five for a celebratory video toast.",
                    "sensory_perceptions": {"sight": "Margaret Hollis signing her Rule 9 certificate", "hearing": "Claire mentioning hot cider in the trunk", "touch_and_kinesthetics": "Warm handshake from Ostrowski", "smell": "Winter wool and paper", "taste": "Dry relief"},
                    "triggered_memories": ["Beat 96 reading New Haven's committee dissolution notice"],
                    "emotions": {"surface_emotion": "crisp triumphant poise", "hidden_underlying_emotion": "real unguarded happiness"},
                    "needs": ["Savor becoming Dr. Lindholm tonight before riding south to Boston"],
                    "intentions": "Toast with her friends tonight and join Ostrowski at 10:30 tomorrow.",
                    "internal_monologue": "Dr. Nora Lindholm, zero Belmont NDAs, zero David Chen signatures. Let Adaptive file ten stays; Monday morning I walk into Boston with my own name on the math.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Post-Meridian watchdog vigilance tempered by genuine affection for this circle.",
                    "whole_life_pressure": "Smaller Jamaica Plain heating bill and Monday's Suffolk stay brief.",
                    "sensory_perceptions": {"sight": "Ostrowski's startled glance at the blue stay folder", "hearing": "Hollis's gavel", "touch_and_kinesthetics": "Cold wet wool hem", "smell": "Cold Vermont snow", "taste": "Gas-station coffee"},
                    "triggered_memories": ["Beat 113 walking out of Suffolk Superior Court free"],
                    "emotions": {"surface_emotion": "taut crisp resolve", "hidden_underlying_emotion": "warm relief standing among honest allies"},
                    "needs": ["Show Ostrowski that Adaptive's lawyers use stays just like private equity"],
                    "intentions": "Celebrate Nora tonight and confront Ostrowski at 10:30 tomorrow.",
                    "internal_monologue": "Look at Carolyne Ostrowski's face seeing that blue Suffolk stay. Polite Brussels technocrats only file administrative stays when the raw denominator hurts.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Craft pride seeing her Massachusetts SHA-256 standard cited by Geneva.",
                    "whole_life_pressure": "Her mother's winter prescription pickup in Somerville tomorrow night.",
                    "sensory_perceptions": {"sight": "Nora glowing at the podium", "hearing": "Tobias applauding beside Miriam", "touch_and_kinesthetics": "Chilled fingers warming indoors", "smell": "Pine and cider", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 108 clearing 60,000 Dorchester homes at 79.4%"],
                    "emotions": {"surface_emotion": "energized clarity", "hidden_underlying_emotion": "proud belonging"},
                    "needs": ["Prepare Dorchester's live January telemetry for Sunday's Boston briefing"],
                    "intentions": "Share Hofstetter's schedule cleanly and toast Nora.",
                    "internal_monologue": "Geneva and Washington both asked for Dorchester's real numbers. No back-office HR lawyer is muting that room.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine irritation that Adaptive's Boston counsel filed a stay without telling the Consortium chair.",
                    "whole_life_pressure": "Amherst faculty senate briefing Monday morning.",
                    "sensory_perceptions": {"sight": "Blue Suffolk stay stamp in Claire's hand", "hearing": "Gert naming 10:30 tomorrow", "touch_and_kinesthetics": "Tight clasp on leather satchel", "smell": "Oak polish", "taste": "Dry mouth"},
                    "triggered_memories": ["Promising Amherst's senate that Beacon Hill carried zero corporate censorship"],
                    "emotions": {"surface_emotion": "composed academic courtesy", "hidden_underlying_emotion": "sharp displeasure at being blindsided by Brussels"},
                    "needs": ["Find out why Adaptive stayed sub-vendor tables without consulting her"],
                    "intentions": "Attend tomorrow's 10:30 Montpelier reading-room session.",
                    "internal_monologue": "Adaptive Civic Systems filed a Massachusetts court stay three hours after promising me line twelve was purely technical. Ten-thirty tomorrow morning, Claire Hargrove gets my full attention.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Zero triggers; luminous chosen happiness.",
                    "whole_life_pressure": "None interfering; Stowe chapter safely deposited.",
                    "sensory_perceptions": {"sight": "Konrad applauding steadily from the back row", "hearing": "Margaret Hollis saying Dr. Nora Lindholm", "touch_and_kinesthetics": "Warm wool shoulder next to Konrad", "smell": "Snow and oak", "taste": "Clean air"},
                    "triggered_memories": ["Beat 14 watching Nora drop her parlor armor in the rain"],
                    "emotions": {"surface_emotion": "bright unguarded joy", "hidden_underlying_emotion": "quiet readiness for Boston"},
                    "needs": ["Toast Nora properly and bring Konrad home to the quiet cabin tonight"],
                    "intentions": "Enjoy tonight before Saturday's confrontation with Ostrowski.",
                    "internal_monologue": "Nora did it cleanly, Claire drove three hours through snow with cider in the trunk, and Geneva just called both of us to Boston. Worth every mile.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard actively monitoring Boston.",
                    "whole_life_pressure": "Six-hour jet lag from Geneva to Logan.",
                    "sensory_perceptions": {"sight": "Snowy Back Bay skyline from hotel desk", "hearing": "Owen Gallagher reviewing Massachusetts preemption memos", "touch_and_kinesthetics": "Heavy bound copy of Konrad's preprint", "smell": "Swiss mint tea", "taste": "Crisp tea"},
                    "triggered_memories": ["Reading Dr. Annika Vogel's December 4 Cambridge ruling"],
                    "emotions": {"surface_emotion": "austere judicial focus", "hidden_underlying_emotion": "quiet skepticism of Washington commercial lobbyists"},
                    "needs": ["Anchor Sunday's Boston roundtable on open published benchmarks rather than trade-secret claims"],
                    "intentions": "Brief Owen Gallagher before Sunday's BPL session.",
                    "internal_monologue": "Adaptive Civic Systems already filed a Massachusetts stay before Thomas Vermeer's plane even boards. That tells me everything I need to know about their confidence in daylight.",
                    "offscreen_activity": "Arrives in Boston from Geneva with Senate Counsel Owen Gallagher and circulates the formal Sunday-Monday roundtable agenda citing Konrad's unaffiliated preprint.",
                },
            ],
        },
        "screenplay_beat": {"script": s131},
        "player_handoff": {
            "active_dilemma": "Dr. Nora Lindholm's doctorate is won, yet Adaptive's Boston stay and Hofstetter's accelerated Sunday roundtable compress the calendar to 48 hours.",
            "prompt": "After Nora's Montpelier cider toast, how do you spend the quiet Friday night back at the Route 12 cabin with Miriam?",
        },
    }))

    # =========================================================================
    # BEAT 132: Fri Jan 22, 2027 - 9:40 PM | Route 12 Cedar Cabin | "Clear of the Hill"
    # Consensual Adult Intimacy Sequence #1 (50% non-graphic soft-erotic literary prose).
    # Trigger-free Miriam (25) and Konrad beside the birch stove after Nora's defense toast.
    # Zero banned tics, zero graphic pornography, unguarded mutual parity -> sets up Beat 133 fade-to-black.
    # =========================================================================
    p132 = (
        "Advancing seven hours to 9:40 PM Friday after Nora's warm Montpelier cider toast wraps and snow settles thick "
        "along Route 12, I lock the cedar cabin door against the Vermont night, bank fresh split birch in the iron stove, "
        "and lay my printed monograph preprint cleanly beside Beat Sixteen's creased white index card and my October "
        "2028 Bern censure order on the corner pine desk. Stepping over to Miriam completely unguarded with zero Boston "
        "notebooks in hand, I tell her quietly that watching her and Nora stand unbought in that civic hall today felt "
        "ten times larger than any Swiss chair I ever chased, and draw her close when she turns smiling from the hearth."
    )
    s132 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Snow hushes dark pines outside. Warm stove light glows across pine beams as Miriam sets two mugs beside Beat Sixteen's card and steps smoothly into Konrad's reach. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_birch_hearth_glow_under_january_snowfall",
                "atmosphere": "unguarded_chosen_winter_intimacy_after_nora_doctorate",
            },
            cause="Konrad and Miriam return to their snowbound Route 12 cabin after celebrating Dr. Nora Lindholm",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "lucid_winter_readiness -> deeply_present_unarmored_warmth",
            },
            cause="Konrad sets Boston's stay and Geneva's docket aside completely to meet Miriam in honest closeness",
        ),
        "",
        "MIRIAM",
        "Look at you setting both continents neatly down on the corner desk before ten o'clock. You know what stayed with me most all afternoon in that civic hall? Not Provost Ostrowski's face when Claire held up that blue Suffolk stay, and not even Dr. Nora Lindholm grinning past her own sarcasm. It was glancing back to the last row and seeing you sit behind that rail with your coat across your knees, completely content not to own the podium.",
        "Come closer to the stove light, Konrad. Stop keeping six inches of cold winter air between us and let me pull this heavy knit cleanly over your shoulders. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "route12_cabin",
                "emotional": "crisp_clear_eyed_curiosity -> unhurried_radiant_desire",
                "physiological": "warm_flushed_calm_beside_birch_stove",
            },
            cause="Trigger-free Miriam draws Konrad into warm, unhurried adult closeness beside the hearth",
        ),
        "",
        "She cups his jaw, kissing him slowly as her wool cardigan slips onto the oak bench.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, right across my lips before you brush your mouth warm along the side of my jaw and down the curve of my throat. Feel how steady and unhurried my pulse runs under your fingertips when neither of us is guarding a single corner of the room? Slide your warm hands smoothly beneath the hem of my soft flannel shirt along my waist and ribs.",
        "Yes... right there, Konrad. Ease the cotton off my shoulder and let your lips trace slowly along the warm hollow of my collarbone while snow piles quietly against the skylight. I love the way your breath warms my neck when every clock in Boston and Geneva stays locked outside on the porch.",
        "",
        "They sink onto the wool quilt beside the stove, skin warming against skin in amber firelight.",
        "",
        "MIRIAM",
        "Stay right here close over me, slow mouth returning to mine while my palms hold the warmth along your back. Look at how far we walked from a rainy October table where you wondered if ninety percent of every room only moved on cues. Tonight not one rule, cue, or title sits between us, only your breath matching mine and your hands steady on my waist. Tomorrow morning we face Provost Ostrowski at ten-thirty and pack for Boston. Tonight belongs strictly to us, Konrad. Kiss me deeper and let winter wait until daylight.",
    ])
    beats.append((p132, {
        "turn_metadata": {
            "beat_id": 132,
            "scene_title": "Clear of the Hill",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-01-22T21:40:00Z",
            "in_world_day_label": "Friday, Jan 22, 2027 — 9:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours",
            "calendar_check": "Advances monotonically +7h on Fri Jan 22, 2027 to 21:40Z.",
            "why_cut_here": "Closes Episode 1 on earned, trigger-free adult intimacy setting up Saturday morning's crisp HBO fade-to-black into Provost Ostrowski's reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad claim one unguarded night of mutual closeness before Boston's transatlantic storm opens.",
                    "what_if_they_fail": "Institutional battles consume the very chosen human meaning they are fighting to protect.",
                    "why_now": "Nora's doctorate is won and tomorrow at 10:30 AM Ostrowski meets Claire in Montpelier.",
                },
                "value_charge_flip": "pre_boston_tension: taut -> deeply_anchored_warmth",
                "active_opposition_and_clock": "Tomorrow's 10:30 AM Montpelier session with Provost Ostrowski and Sunday's Boston roundtable.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Two continents are pulling them back into regulatory fire; SHOULD: Real belonging stays freely chosen outside every arena.",
            "pressure_and_dilemma": "Even earned peace carries a 12-hour clock before Saturday's confrontation with Ostrowski.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk administrative stay holds overnight while Claire prepares Saturday's 10:30 AM Montpelier table with Ostrowski.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter finalizes Sunday's Boston Public Library open-baseline briefing with Owen Gallagher.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She is 100% trigger-free", "Nora is officially Dr. Lindholm", "Tomorrow at 10:30 AM they face Ostrowski"],
                    "falsely_believes": ["Ostrowski will come to Montpelier ready to drop line twelve quickly"],
                    "hides": ["Deep unhurried tenderness feeling Konrad wholly present without armor"],
                    "must_not_know": ["What four university presidents are emailing Ostrowski tonight"],
                    "nested_tom": ["Miriam believes Konrad finally trusts his own quiet worth without needing to steer a single room"],
                },
            },
            "cause_and_effect": "Because Nora's defense succeeded cleanly off-campus without shortcuts, Konrad and trigger-free Miriam share an unarmored winter night before Saturday's Montpelier showdown.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Turns the intimate moment into a melodramatic pledge or generic romance monologue.",
                    "original_chosen_reaction": "Notices Konrad's concrete quiet ease sitting behind the public rail at Nora's defense and meets him with warm, literary, adult parity.",
                    "new_light_reframe": "Anchors the implicit theme of genuine flow and mutual agency versus hollow mastery without naming any framework.",
                    "voice_fingerprint_check": "Grounded, direct, sensually unhurried anthropologist voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical ease replacing old defensive control habits.",
                    "whole_life_pressure": "Morning snow shoveling before driving into Montpelier at ten.",
                    "sensory_perceptions": {"sight": "Amber firelight across pine beams", "hearing": "Soft birch crackle and hushed snow", "touch_and_kinesthetics": "Miriam's warm palms along his jaw and back", "smell": "Woodsmoke and clean cotton", "taste": "Warm kiss and faint apple cider"},
                    "triggered_memories": ["Beat 16's ridge overlook and Beat 61's counter-cue"],
                    "emotions": {"surface_emotion": "deep unhurried tenderness", "hidden_underlying_emotion": "quiet awe at chosen belonging"},
                    "needs": ["Be wholly present with Miriam tonight"],
                    "intentions": "Stay unarmored beside her through the night.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; pure chosen adult desire and trust.",
                    "whole_life_pressure": "Packing her Boston winter satchel tomorrow morning after Ostrowski's session.",
                    "sensory_perceptions": {"sight": "Beat 16's white card resting on the corner desk", "hearing": "Konrad's steady quiet breath", "touch_and_kinesthetics": "Warm palms sliding along her waist and ribs beneath soft flannel", "smell": "Birch smoke and wool", "taste": "Warm lips"},
                    "triggered_memories": ["Beat 1's dark Sumatran table transformed into clean daylight"],
                    "emotions": {"surface_emotion": "warm unhurried desire", "hidden_underlying_emotion": "deep serene certainty"},
                    "needs": ["Closeness without clocks or armor"],
                    "intentions": "Draw Konrad onto the wool quilt and let winter wait until sunrise.",
                    "internal_monologue": "Watching him sit happily in the back row today without reaching for a single lever told me everything. Tonight there is zero distance left anywhere in this house.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Stung academic pride over Brussels filing a court stay without notifying her.",
                    "whole_life_pressure": "Four university presidents pressing her by email to protect the $900k grant ahead of February budget freezes.",
                    "sensory_perceptions": {"sight": "Glowing laptop inbox in Montpelier Inn room", "hearing": "Snowplow scraping State Street", "touch_and_kinesthetics": "Stiff shoulders at writing desk", "smell": "Room radiator dust", "taste": "Chamomile tea"},
                    "triggered_memories": ["Watching Amherst's former counsel bury a donor conflict in 2018"],
                    "emotions": {"surface_emotion": "weary irritation", "hidden_underlying_emotion": "mounting suspicion of Adaptive's stay"},
                    "needs": ["Reconcile fiscal responsibility with real scholarly independence"],
                    "intentions": "Confront Claire Hargrove and Nora at 10:30 AM tomorrow.",
                    "internal_monologue": "Four presidents are telling me to hold the line for $900k, yet Brussels just slapped a court stay on Massachusetts's Audit Board without giving me a five-minute courtesy call.",
                    "offscreen_activity": "Receives insistent emails from four Consortium university presidents urging a fast 7-day ratification vote while drafting sharp questions for tomorrow's 10:30 AM meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": s132},
        "player_handoff": {
            "active_dilemma": "Night settles warm over Route 12 before Saturday morning's 10:30 AM confrontation with Provost Ostrowski and Claire Hargrove.",
            "prompt": "How do you transition across the overnight fade-to-black into Saturday morning?",
        },
    }))

    return beats


def build_beats_133_to_136() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 133-136 (Episode 2: The Provost's Mirror & The Brussels Technocrat)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 133: Sat Jan 23, 2027 - 7:50 AM | Route 12 Cedar Cabin | "The Fourteen-Day Window"
    # Crisp HBO fade-to-black (+10h 10m) into frost-bright Saturday morning coffee & immediate stakes.
    # =========================================================================
    p133 = (
        "Cutting cleanly across a ten-hour-and-ten-minute overnight fade-to-black into bright frosty Saturday morning "
        "at 7:50 AM, January twenty-third inside our sunlit Route 12 cedar cabin, I stoke fresh birch in the stove "
        "and set two steaming mugs of openly bought Briggs dark Sumatran coffee beside Beat Sixteen's creased white "
        "index card and my intact October 2028 Bern censure order. Sitting across from Miriam in her thick cream "
        "cardigan as Claire Hargrove and Rachel Solis dial onto speakerphone from Montpelier Inn ahead of our "
        "ten-thirty reading-room session with Provost Ostrowski, I listen quietly as they read both Adaptive's "
        "Suffolk stay wording and Dr. Sabine Hofstetter's Sunday Boston agenda."
    )
    s133 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Sharp January sun flashes across fresh snow outside the pine panes. Wearing her thick cream wool cardigan, Miriam lifts her steaming Briggs dark Sumatran mug beside Beat Sixteen's white card as Claire Hargrove's brisk voice clicks live over speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "bright_saturday_january_frost_glare_across_pine_table",
                "atmosphere": "clear_rested_morning_reckoning_before_ostrowski_confrontation",
            },
            cause="Crisp overnight fade-to-black cuts directly into Saturday morning coffee and Boston briefing",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=10,
            changes={
                "emotional": "deeply_present_unarmored_warmth -> lucid_saturday_alertness",
            },
            cause="Konrad shifts cleanly from unguarded winter calm into Saturday's Montpelier and Boston agenda",
        ),
        "",
        "MIRIAM",
        "Seven-fifty, fresh dark Sumatran pouring clean, and not one shadow left in the rafters. Thank you for waking up beside me like a normal man instead of pacing the floorboards at five. Now let us hear what Boston's stay actually locked before we face Provost Ostrowski at ten-thirty. Go ahead, Claire, Rachel.",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Morning, you two, and forgive the early dial before eight. Read paragraph four of Adaptive Civic Systems' Suffolk administrative stay that Sarah Alvarez just broke down for me. They did NOT challenge my right to publish Beacon Hill's donor board names, because those are already public charity filings. They specifically froze Massachusetts's Open Audit Board from publishing 'sub-vendor step-level retention telemetry' for seven days while claiming commercial interoperability privilege.",
        "Translation: Thomas Vermeer does not care if newspapers know Brussels funds the Consortium. He only cares that nobody sees what happens to enrolled households inside his forty-eight-hour pause before six universities vote next week. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "montpelier_inn_over_speaker",
                "knowledge_gained": "adaptive_stay_specifically_targets_sub_vendor_step_level_retention_telemetry_for_seven_days",
            },
            cause="Claire pinpoints the exact telemetry target behind Adaptive Civic Systems' Suffolk administrative stay",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "And here is Dr. Sabine Hofstetter's Sunday afternoon Boston Public Library agenda that just hit our inbox at seven-fifteen. She explicitly cited Senior Deputy Prosecutor Dr. Annika Vogel's December fourth ruling and Konrad's four unaffiliated monograph chapters strictly as open published scholarship, noting zero fee, zero consulting contract, and zero waiver before October 2028.",
        "One catch you need to know before we drive south tonight: Senate Majority Counsel Owen Gallagher attached a blunt three-line cover memo warning that Washington does not automatically import European precautionary standards if U.S. utility vendors show lower winter shutoffs. This is not Grant Halvorsen, Konrad. Gallagher wants hard empirical proof, not moral outrage. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "knowledge_gained": "gallagher_demands_empirical_shutoff_proof_and_adaptive_stay_freezes_sub_vendor_telemetry_seven_days",
            },
            cause="Rachel relays Owen Gallagher's empirical Washington skepticism and Hofstetter's strict Oct 2028 compliance citation",
        ),
        "",
        "MIRIAM",
        "Good. I would rather fight a sharp Washington lawyer who demands hard numbers than another backroom trustee. Drink your coffee warm, Konrad, grab your preprint, and let us meet Provost Ostrowski at ten-thirty. If Brussels filed a seven-day stay without even calling Amherst's provost, Carolyne Ostrowski is walking into that reading room already half-angry at her own underwriters. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=10,
            changes={
                "emotional": "unhurried_radiant_desire -> razor_morning_clarity",
            },
            cause="Miriam identifies the exact opening in Provost Ostrowski's governance pride ahead of 10:30 AM",
        ),
    ])
    beats.append((p133, {
        "turn_metadata": {
            "beat_id": 133,
            "scene_title": "The Fourteen-Day Window",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-01-23T07:50:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 — 7:50 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 10 minutes",
            "calendar_check": "Advances monotonically +10h 10m across overnight fade-to-black from Fri Jan 22 21:40Z to Sat Jan 23, 2027 07:50Z.",
            "why_cut_here": "Cuts cleanly after sharpening the twin obstacles: Adaptive's 7-day telemetry stay and Owen Gallagher's empirical D.C. skepticism.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Rachel need to break Adaptive's 7-day telemetry lock before six universities vote.",
                    "what_if_they_fail": "Ostrowski's Consortium ratifies the $900k Stability Annex while sub-vendor telemetry stays hidden.",
                    "why_now": "10:30 AM Montpelier meeting with Ostrowski is less than three hours away.",
                },
                "value_charge_flip": "morning_calm: + -> sharpened_stakes",
                "active_opposition_and_clock": "Adaptive's 7-day Suffolk telemetry stay and 10:30 AM Ostrowski meeting.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Adaptive's stay specifically seals step-level dropout telemetry while Washington counsel Gallagher rejects moral rhetoric; SHOULD: Raw attrition data must face daylight before any university signs.",
            "pressure_and_dilemma": "Konrad cannot negotiate university grants under Bern's Oct 2028 rail, yet Ostrowski's vote determines whether six campuses legitimize Adaptive's annex.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk's 7-day stay specifically blocks sub-vendor telemetry publication while Claire's published donor overlaps remain live.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter's Sunday BPL docket cites Beat 120's Vogel ruling and Konrad's unpaid preprint while Gallagher signals Washington skepticism.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["Adaptive's stay specifically targets sub-vendor step-level telemetry", "Gallagher demands hard shutoff proof"],
                    "falsely_believes": ["Ostrowski has enough autonomy to pause the six-university vote cleanly"],
                    "hides": ["Warm lingering peace from last night"],
                    "must_not_know": ["That four university presidents already emailed Ostrowski demanding a 7-day ratification vote"],
                    "nested_tom": ["Miriam believes Ostrowski's governance pride will bristle at Brussels blindsiding her with a Suffolk stay"],
                },
            },
            "cause_and_effect": "Because Adaptive specifically stayed sub-vendor telemetry while Gallagher warned against moral rhetoric, the team prepares to meet Ostrowski at 10:30 AM strictly on empirical governance grounds.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Dismisses Washington Senate counsel as bought by lobbyists.",
                    "original_chosen_reaction": "Reads Owen Gallagher's empirical standard honestly, warning that Washington will judge strictly on actual winter shutoff numbers.",
                    "new_light_reframe": "Raises the intellectual bar of Season 3 so victory requires real proof rather than rhetoric.",
                    "voice_fingerprint_check": "Precise, grounded quantitative auditor framing.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Rested clarity sharpened by genuine curiosity about Vermeer's empirical claim.",
                    "whole_life_pressure": "Packing warm winter clothes for Sunday's Boston train.",
                    "sensory_perceptions": {"sight": "Sunlit frost and steaming coffee", "hearing": "Claire and Rachel crisp over speaker", "touch_and_kinesthetics": "Warm ceramic mug", "smell": "Briggs dark Sumatran", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 18's Basel co-funding disclosure"],
                    "emotions": {"surface_emotion": "composed morning alertness", "hidden_underlying_emotion": "quiet confidence in Miriam's read of Ostrowski"},
                    "needs": ["Respect Bern's rail while putting the exact academic-governance question to Ostrowski at 10:30"],
                    "intentions": "Meet Ostrowski in Montpelier purely as an independent scholar.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; grounded analytical warmth.",
                    "whole_life_pressure": "Checking Route 12 snowplow clearance before driving into Montpelier.",
                    "sensory_perceptions": {"sight": "White index card beside coffee mugs", "hearing": "Woodstove crackle", "touch_and_kinesthetics": "Soft wool cardigan sleeves", "smell": "Dark Sumatran and cedar", "taste": "Warm coffee"},
                    "triggered_memories": ["Beat 77 spotting the unsealed public-domain gap over breakfast"],
                    "emotions": {"surface_emotion": "clear bright focus", "hidden_underlying_emotion": "unhurried contentment"},
                    "needs": ["Test Ostrowski's commitment to open reproducibility at 10:30"],
                    "intentions": "Stand beside Nora and Claire in Montpelier.",
                    "internal_monologue": "Adaptive only stayed the step-level telemetry, not the donor list. Carolyne Ostrowski is too smart not to ask why.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant chafing under the 7-day Suffolk stay.",
                    "whole_life_pressure": "Driving back to Boston tonight to file Monday's opposition brief.",
                    "sensory_perceptions": {"sight": "Printed Suffolk stay order on hotel desk", "hearing": "Rachel packing telemetry printouts", "touch_and_kinesthetics": "Warm paper coffee cup", "smell": "Inn hallway wool", "taste": "Plain roast"},
                    "triggered_memories": ["Beat 75 facing Judge Callahan's ten-day protective order"],
                    "emotions": {"surface_emotion": "crisp tactical focus", "hidden_underlying_emotion": "cold anger at Brussels trying the same playbook"},
                    "needs": ["Turn Ostrowski from an obstacle into an institutional check on Vermeer"],
                    "intentions": "Bring the stay order straight to Montpelier's reading room at 10:30.",
                    "internal_monologue": "Seven-day administrative stay right ahead of a six-university vote. Let Carolyne Ostrowski look at paragraph four in daylight.",
                    "offscreen_activity": "Prints highlighted copies of Adaptive's Suffolk stay paragraph four with Rachel ahead of the 10:30 AM meeting.",
                },
            ],
        },
        "screenplay_beat": {"script": s133},
        "player_handoff": {
            "active_dilemma": "Adaptive's seven-day stay locks sub-vendor telemetry while Provost Ostrowski faces intense president pressure before 10:30 AM.",
            "prompt": "What exact institutional question do you place before Provost Ostrowski at Montpelier's public reading room without crossing Bern's October 2028 rail?",
        },
    }))

    # =========================================================================
    # BEAT 134: Sat Jan 23, 2027 - 10:30 AM | Montpelier Public Reading Room | "The Reproducibility Mirror"
    # PLANT NEW TRIGGER #1: trg_provost_annex_mirror (npc_carolyne_ostrowski, 168h ratification clock).
    # Collides with trg_consortium_sunlight_covenant; echoes Beat 18 Basel co-funding lesson.
    # =========================================================================
    p134 = (
        "Advancing two hours and forty minutes to 10:30 AM inside Montpelier's sunlit public reading room wholly off "
        "Alder Ridge campus, I sit two chairs back from the main oak table with my October 2028 Bern censure order "
        "visible beside my closed preprint so zero university grant negotiation or consulting advice crosses my lips. "
        "Watching Claire Hargrove lay Adaptive Civic Systems' seven-day Suffolk stay squarely beside Provost Carolyne "
        "Ostrowski's revised Stability Annex while Ostrowski pushes back about four university presidents calling a "
        "seven-day ratification vote, I speak once purely as an unaffiliated scholar: I remind Ostrowski of Basel's "
        "2021-to-2024 co-funding lesson, that every dean who signs a 'neutral stability buffer' ends up defending "
        "someone else's buried denominator, and challenge her twenty-five-year governance pride to demand Thomas "
        "Vermeer's raw click-step attrition logs side by side with Dr. Nora Lindholm's audit before a single president "
        "ratifies the nine-hundred-thousand-dollar charter."
    )
    s134 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Bright winter glare hits oak tables. Claire Hargrove slides Adaptive's blue Suffolk stay straight beside Provost Carolyne Ostrowski's four-page Consortium draft while Konrad sits cleanly two chairs back beside Prof. Gert. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "crisp_saturday_morning_sunlight_across_municipal_oak",
                "atmosphere": "high_stakes_governance_reckoning_between_claire_nora_and_ostrowski",
            },
            cause="Provost Ostrowski confronts Claire Hargrove's Suffolk stay notice beside Nora, Miriam, Rachel, Gert, and Konrad",
        ),
        "",
        "CLAIRE HARGROVE",
        "Read paragraph four yourself, Carolyne, since Brussels forgot to send Amherst a courtesy copy. My Audit Board published your fund's public donor board cleanly under Massachusetts sunlight law. Adaptive Civic Systems did not sue over the donor names; they slapped a seven-day administrative stay specifically blocking Massachusetts from releasing their raw step-level dropout denominators right until your six universities finish voting. Still want to call line twelve a neutral peer-review cushion? "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "colliding_with_ostrowski_seven_day_ratification_pressure",
            },
            cause="Claire forces Adaptive's targeted telemetry stay directly into Provost Ostrowski's view",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Do not lecture me about being blindsided, Claire; I already tore a strip off their Boston counsel at eight o'clock this morning. Here is the reality you are ignoring from Beacon Hill: four of my six university presidents already called an electronic ratification ballot closing in exactly seven days, one hundred sixty-eight hours, because state budget offices freeze matching lines on February first. If I blow up nine hundred thousand dollars without proof, four deans go around my chair anyway.",
        "",
        "Ostrowski turns sharply toward Konrad's calm reminder of Basel's 2021-to-2024 co-funding wound, her posture straightening into crisp, unvarnished academic pride. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_provost_annex_mirror",
            trigger_id="trg_provost_annex_mirror",
            targets=["npc_carolyne_ostrowski"],
            magnitude=75,
            changes={
                "name": "The Provost's Reproducibility Mirror",
                "activation_status": "active",
                "condition": "Whenever Adaptive Civic Systems or Beacon Hill trustees tell Dean Carolyne Ostrowski that page three's Model Stability Confidentiality Annex merely protects neutral statistical replication rather than concealing asymmetric dropout friction, her twenty-five-year academic-governance pride compels her to demand side-by-side publication of the Consortium's raw click-step attrition logs alongside Dr. Nora Lindholm's Rule 9 replication audit before any of the six member universities ratifies the $900k charter.",
                "exceptions": [
                    "Suspended if the Consortium's outside general counsel serves a formal federal preemption or charitable-trust stay order halting trustee docket publication",
                    "Voided immediately if Konrad Lindner attempts to negotiate university grant language, collect honoraria, or cross his permanent Alder Ridge campus ban",
                ],
                "hard_invariants": [
                    "Dean Ostrowski never sacrifices her six public-policy departments' fiscal stability out of sentimentality; she acts strictly on verifiable raw denominator proof",
                    "Cannot be dissolved until the six-university Consortium board either votes to strike the Stability Annex publicly or Adaptive Civic Systems pulls its $900k underwriting",
                ],
                "cooldown_or_timer_hours": 168.0,
                "intensity_level": "168h_six_university_ratification_clock_running",
            },
            cause="Konrad's Beat 18 Basel parallel anchors Provost Ostrowski's twenty-five-year reproducibility pride onto raw click-step attrition logs",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "startled_watchful_poise -> steel_academic_governance_resolve",
                "cognitive_beliefs": "refuses_to_let_six_universities_repeat_basel_2021_blind_endorsement_without_raw_attrition_logs",
            },
            cause="Ostrowski accepts the reproducibility mirror test on her own governance pride",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Point landed, Mr. Lindner, and I appreciate you keeping two chairs back so nobody can accuse a censured author of meddling in my board. I read Basel's December fourth restitution file myself. Twenty-five years in university governance, and I will be damned if Amherst signs a blind endorsement that turns into another 2021 co-funding embarrassment six months from now.",
        "I am riding south to Boston tomorrow afternoon myself to sit face-to-face with Thomas Vermeer at five-forty-five. If Adaptive's forty-eight-hour pause truly protects reproducibility rather than hiding asymmetric opt-out attrition, Mr. Vermeer can lay his raw click-step logs directly beside Dr. Lindholm's Rule Nine audit before a single president touches a ballot.",
        "",
        "NORA",
        "Put that standard on the table in Boston tomorrow, Dean Ostrowski, and if his raw logs beat Dorchester's seventy-nine-point-five percent honestly, I will co-sign your grant myself. Fair?",
        "",
        "MIRIAM",
        "Fair on both sides, Carolyne. Pack warm boots for Copley Square; Sunday afternoon in Boston is going to be remarkably honest. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "razor_morning_clarity -> crisp_respectful_readiness",
            },
            cause="Trigger-free Miriam welcomes Ostrowski's raw-attrition standard ahead of Sunday's Boston session",
        ),
    ])
    beats.append((p134, {
        "turn_metadata": {
            "beat_id": 134,
            "scene_title": "The Reproducibility Mirror",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-01-23T10:30:00Z",
            "in_world_day_label": "Saturday, Jan 23, 2027 — 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 40 minutes",
            "calendar_check": "Advances monotonically +2h 40m on Sat Jan 23, 2027 to 10:30Z.",
            "why_cut_here": "Locks the newly planted trigger trg_provost_annex_mirror onto a 168-hour six-university ratification clock heading straight into Sunday's Boston collision.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Konrad push Ostrowski to test Adaptive's telemetry stay; Ostrowski demands raw proof before six presidents vote in 168 hours.",
                    "what_if_they_fail": "Four university presidents bypass Ostrowski and ratify the $900k Stability Annex blind.",
                    "why_now": "The electronic ratification clock just opened at 168 hours ahead of Feb 1 state budget freezes.",
                },
                "value_charge_flip": "ostrowski_alignment: resistant -> bound_to_raw_proof",
                "active_opposition_and_clock": "168-hour six-university electronic ratification vote and Adaptive's 7-day Suffolk stay.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Four university presidents want fast $900k cash despite Adaptive's court stay; SHOULD: Academic provosts never certify hidden click-step attrition.",
            "pressure_and_dilemma": "Ostrowski cannot kill the grant on suspicion alone without triggering a board revolt; she must compel Vermeer's raw logs in Boston.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire confronts Ostrowski directly with Adaptive's paragraph-four stay, colliding with the newly planted trg_provost_annex_mirror.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Sets up tomorrow's Boston convergence with Dr. Hofstetter and Senate Counsel Gallagher.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Newly planted via Beat 18 Basel parallel; commits Ostrowski to demand Vermeer's raw click-step attrition logs before the 168h ballot closes.",
                },
            ],
            "who_knows_what": {
                "npc_carolyne_ostrowski": {
                    "knows": ["Adaptive stayed sub-vendor telemetry without warning her", "Four presidents opened a 168h ratification vote", "Basel's Beat 18 blind co-funding wound"],
                    "falsely_believes": ["Thomas Vermeer will hand over raw logs once pressed face-to-face by the Consortium chair"],
                    "hides": ["Genuine fury at Brussels legal counsel sidelining her"],
                    "must_not_know": ["That Washington lobbyists are already calling her university presidents directly"],
                    "nested_tom": ["Ostrowski believes Nora's offer to co-sign if Vermeer's math beats Dorchester is genuinely fair"],
                },
                "npc_nora": {
                    "knows": ["Ostrowski is riding to Boston tomorrow to demand raw attrition logs", "Six universities have a 168h clock"],
                    "falsely_believes": ["Vermeer's numbers will look obviously rigged like Page 17"],
                    "hides": ["Quiet thrill putting her new doctorate straight to work"],
                    "must_not_know": ["That Vermeer's initial 30-day numbers actually beat Dorchester on the surface via Day-45 deferred fees"],
                    "nested_tom": ["Nora believes Ostrowski will hold the line if Vermeer hides raw rows"],
                },
            },
            "cause_and_effect": "Because Konrad invokes Beat 18's Basel co-funding lesson cleanly without crossing Bern's rail, Provost Ostrowski commits under trg_provost_annex_mirror to confront Thomas Vermeer in Boston tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Refuses to work with Ostrowski under any circumstance.",
                    "original_chosen_reaction": "Offers a falsifiable scientist's pact: if Vermeer's raw click-step logs honestly beat Dorchester's 79.5%, she will co-sign the grant herself.",
                    "new_light_reframe": "Shows authentic scholarly confidence rather than partisan posturing.",
                    "voice_fingerprint_check": "Sharp, empirical, unsentimental Dr. Nora Lindholm voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined restraint keeping two physical chairs back from grant negotiations.",
                    "whole_life_pressure": "Afternoon Amtrak tickets south to Boston for Sunday.",
                    "sensory_perceptions": {"sight": "Blue Suffolk stay beside cream Consortium draft", "hearing": "Ostrowski's crisp heel tap", "touch_and_kinesthetics": "Cool oak chair arm", "smell": "Old library bindings", "taste": "Trace of Sumatran"},
                    "triggered_memories": ["Beat 18 sitting across from Dr. Helene Keller in the walnut parlor"],
                    "emotions": {"surface_emotion": "quiet unflinching composure", "hidden_underlying_emotion": "respect for Ostrowski's integrity"},
                    "needs": ["Keep Bern compliance spotless while arriving in Boston prepared"],
                    "intentions": "Observe Ostrowski commit on her own terms without steering.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Newly active trg_provost_annex_mirror binding her twenty-five-year governance pride to raw click-step proof.",
                    "whole_life_pressure": "Four impatient university presidents messaging her tablet.",
                    "sensory_perceptions": {"sight": "Paragraph four highlighted in yellow", "hearing": "Konrad's calm reference to Basel 2021", "touch_and_kinesthetics": "Stiff folder spine", "smell": "Cold oak and winter wool", "taste": "Dry mouth"},
                    "triggered_memories": ["Reading Dr. Helene Keller's December 4 public restitution close"],
                    "emotions": {"surface_emotion": "steel governance command", "hidden_underlying_emotion": "determination not to be played by Brussels"},
                    "needs": ["Confront Thomas Vermeer tomorrow afternoon in Boston"],
                    "intentions": "Demand raw click-step logs before any university president signs.",
                    "internal_monologue": "Basel paid three years of embarrassment for signing blind. Thomas Vermeer owes me raw step-level numbers in Copley Square tomorrow, or my signature stays dry.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant driving her relentless public-ledger discipline.",
                    "whole_life_pressure": "Return drive south down I-89 before sleet starts tonight.",
                    "sensory_perceptions": {"sight": "Ostrowski's spine straightening", "hearing": "Nora's crisp falsifiable offer", "touch_and_kinesthetics": "Worn wool sleeve from her post-Meridian coat", "smell": "Archive cedar", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 79 realizing David Chen lied to her about April 14"],
                    "emotions": {"surface_emotion": "razor satisfaction", "hidden_underlying_emotion": "sober awareness of the 7-day clock"},
                    "needs": ["Align Massachusetts's Audit Board with Hofstetter's Sunday briefing"],
                    "intentions": "Head back to Boston tonight with Rachel and Nora.",
                    "internal_monologue": "Carolyne Ostrowski just walked onto our side of the proof table. Now let us see how Thomas Vermeer handles a provost who reads footnotes.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh confidence as Dr. Lindholm refusing to fear any corporate model.",
                    "whole_life_pressure": "Packing her laptop and Rule 9 replication tables for Boston.",
                    "sensory_perceptions": {"sight": "Bright sun across oak", "hearing": "Ostrowski committing to Sunday 5:45", "touch_and_kinesthetics": "Pen rolling smooth between fingers", "smell": "Paper and snow air", "taste": "Peppermint"},
                    "triggered_memories": ["Beat 87 putting David Chen's equation on the DPU whiteboard"],
                    "emotions": {"surface_emotion": "cool fearless readiness", "hidden_underlying_emotion": "eagerness to dissect Vermeer's dataset"},
                    "needs": ["See Vermeer's raw attrition rows in daylight"],
                    "intentions": "Travel south to Boston for Sunday's BPL briefing.",
                    "internal_monologue": "If his math truly beats seventy-nine-point-five percent honestly, I will say so. Somehow I doubt a man who files seven-day telemetry stays has honest denominators.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; calm solidarity.",
                    "whole_life_pressure": "Confirming Stowe neighbor clears their cabin driveway while they spend four days in Boston.",
                    "sensory_perceptions": {"sight": "Konrad two chairs back honoring Bern effortlessly", "hearing": "Prof. Gert humming softly approving", "touch_and_kinesthetics": "Warm knit gloves on table", "smell": "Winter air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 107 working beside Nora and Rachel in Boston Public Library"],
                    "emotions": {"surface_emotion": "warm grounded poise", "hidden_underlying_emotion": "quiet readiness for Vermeer"},
                    "needs": ["Bring Stowe's transparent-choice proof straight into Sunday's Copley hall"],
                    "intentions": "Ride south to Boston with Konrad tonight.",
                    "internal_monologue": "Carolyne Ostrowski is in the room with us now. Let us see what Thomas Vermeer looks like when he cannot hide behind polite letters.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Pragmatic D.C. Hill skepticism of both corporate spin and European regulatory moralizing.",
                    "whole_life_pressure": "Senate Commerce markup calendar closing in eleven days.",
                    "sensory_perceptions": {"sight": "Boston hotel desk covered in Commerce Committee preemption memos", "hearing": "Lobbyists leaving voicemails about Massachusetts's Open Audit Board", "touch_and_kinesthetics": "Loosened silk tie", "smell": "Hotel coffee", "taste": "Bitter drip"},
                    "triggered_memories": ["Watching three state-level tech rules struck down on Dormant Commerce Clause grounds"],
                    "emotions": {"surface_emotion": "dry Washington cynicism", "hidden_underlying_emotion": "genuine desire for a federal standard that survives court challenge"},
                    "needs": ["Test whether Hofstetter and Dorchester's data hold up against Thomas Vermeer"],
                    "intentions": "Challenge Hofstetter and Konrad sharply at tomorrow's 1:15 PM BPL briefing.",
                    "internal_monologue": "Everyone in Boston thinks they are starring in an ethics seminar. Tomorrow at one-fifteen I find out whether their numbers can survive a federal preemption brief.",
                    "offscreen_activity": "Reviews Adaptive Civic Systems' interstate-commerce briefing memo and Dr. Annika Vogel's Beat 120 ruling ahead of Sunday's BPL session.",
                },
            ],
        },
        "screenplay_beat": {"script": s134},
        "player_handoff": {
            "active_dilemma": "Provost Ostrowski is now bound to demand raw click-step attrition logs in Boston tomorrow against a 168-hour ratification clock.",
            "prompt": "How do you enter Sunday afternoon's Boston Public Library briefing with Dr. Sabine Hofstetter and U.S. Senate Counsel Owen Gallagher?",
        },
    }))

    # =========================================================================
    # BEAT 135: Sun Jan 24, 2027 - 1:15 PM | Boston Public Library Civic Annex | "The Geneva Rapporteur"
    # Dr. Sabine Hofstetter (53) appears live in person alongside U.S. Senate Majority Counsel
    # Owen Gallagher (44). Friction check: Gallagher sharply challenges Hofstetter & Konrad citing
    # Beat 120's Vogel ruling and threatening federal preemption against Massachusetts's Audit Board.
    # Echoes Beat 107's six-foot BPL compliance wall.
    # =========================================================================
    p135 = (
        "Advancing twenty-six hours and forty-five minutes down to snow-bright Boston at 1:15 PM Sunday, January "
        "twenty-fourth inside the tall green-lamped civic annex of Boston Public Library, I honor Beat One-Oh-Seven's "
        "exact six-foot compliance wall by keeping my wool coat on and sitting cleanly on the far windowsill bench "
        "beside my intact October 2028 Bern censure order while Miriam, Dr. Nora Lindholm, Claire Hargrove, and "
        "Rachel Solis gather around the oak conference table with newly arrived Geneva-Brussels Rapporteur Dr. Sabine "
        "Hofstetter and U.S. Senate Majority Counsel Owen Gallagher. Listening silently without offering a single "
        "consulting remark as Gallagher pushes back hard against both European oversight and Massachusetts's audit "
        "authority, I wait until Dr. Hofstetter invites me strictly as the unpaid author of my published preprint to "
        "clarify the single empirical line separating honest defaults from hidden friction."
    )
    s135 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - AFTERNOON",
        "",
        "Pale Sunday sun crosses Copley snow onto tall arched windows. Konrad sits six full feet back along the stone sill beside his Bern censure slip as Dr. Sabine Hofstetter, fifty-three, severe charcoal blazer crisp over silver-rimmed glasses, opens her Geneva binder opposite U.S. Senate Majority Counsel Owen Gallagher, forty-four, brisk in rolled oxford cuffs. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_bpl_civic_annex",
            magnitude=50,
            changes={
                "lighting": "pale_january_afternoon_sun_across_green_bankers_lamps",
                "atmosphere": "transatlantic_regulatory_friction_between_geneva_washington_and_boston",
            },
            cause="Geneva Rapporteur Dr. Sabine Hofstetter and Senate Counsel Owen Gallagher convene Sunday's pre-hearing briefing at BPL",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=50,
            changes={
                "location": "bpl_civic_annex",
                "emotional": "razor_committed_public_inquiry -> austere_in_person_command",
            },
            cause="Dr. Sabine Hofstetter arrives live in Boston honoring Konrad's Oct 2028 Bern wall strictly",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=50,
            changes={
                "location": "bpl_civic_annex",
                "age": 44,
                "role": "us_senate_commerce_subcommittee_senior_majority_counsel",
                "emotional": "skeptical_washington_realism -> sharp_provocative_scrutiny",
            },
            cause="Senate Majority Counsel Owen Gallagher enters Season 3 challenging Boston and Geneva's legal footing",
        ),
        "",
        "OWEN GALLAGHER",
        "Let me save everybody forty minutes of diplomatic fog before Thomas Vermeer walks into Copley Atrium at five-forty-five. First, Dr. Lindholm, congratulations on Friday's doctorate; your Dorchester replication table actually reads like real econometrics. Second, Dr. Hofstetter, Washington is NOT Brussels. I read Senior Deputy Prosecutor Annika Vogel's December fourth ruling down to the last footnote, including the twenty-one remaining months on Mr. Lindner's Swiss censure sitting over there by the windowsill.",
        "If Monday's roundtable looks like a European rapporteur and a censured Zurich theorist using Massachusetts's brand-new Audit Board to run an ideological crusade against commercial utility software, utility trade associations on K Street will drop a federal Interstate Commerce Preemption rider onto my committee's markup before February and wipe Ms. Hargrove's statutory authority clean off the map. Do you understand how thin your legal ice is? "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "bpl_civic_annex",
                "emotional": "taut_combative_focus -> cold_alert_vigilance",
                "knowledge_gained": "k_street_utility_trade_groups_threatening_federal_interstate_commerce_preemption_against_ma_audit_board",
            },
            cause="Gallagher warns Claire bluntly that federal preemption could erase Massachusetts's Open Audit Board",
        ),
        "",
        "DR. SABINE HOFSTETTER",
        "Lower your voice inside a public library, Mr. Gallagher; theatrical Washington warnings do not move Swiss constitutional law. First, Mr. Lindner sits six feet back unpaid, unretained, and wholly compliant with Dr. Vogel's December fourth order. Geneva cites strictly his four published unaffiliated chapters alongside Dr. Solis's public Dorchester telemetry, which just held seventy-nine-point-five percent across January's cold snap.",
        "Second, I am not running a crusade against software vendors. My open baseline rule is brutally simple: whenever a vendor invokes proprietary secrecy over citizen opt-out flows, regulators test their portal live against an open zero-friction benchmark. If Mr. Vermeer's Adaptive Retention Scaffolding beats Dorchester honestly without hiding attrition, Geneva endorses it. Why is your committee terrified of a live test? "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "challenged_directly_by_senate_counsel_gallagher_ahead_of_vermeer_meeting",
            },
            cause="Hofstetter asserts the Geneva Open Baseline Standard directly against Owen Gallagher's Washington skepticism",
        ),
        "",
        "CLAIRE HARGROVE",
        "And for the record, Mr. Gallagher, I left a Back Bay partnership and six years of equity to run a plain public audit board, not a political theater. Adaptive Civic Systems slapped a seven-day Suffolk stay on my sub-vendor tables specifically so nobody sees their click-step dropouts before six universities vote next Saturday. Ask yourself why a confident vendor needs a seven-day gag.",
        "",
        "OWEN GALLAGHER",
        "Fair hit, Ms. Hargrove, and I actually respect the price you paid in Delaware Chancery. Just do not walk into five-forty-five assuming Thomas Vermeer is Grant Halvorsen. Vermeer sent my office Rotterdam's audited thirty-day heating arrears summary this morning, and his numbers are NOT ugly. Five-forty-five across Copley Square, everyone; bring math that survives daylight, because Thomas Vermeer is bringing his own. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "bpl_civic_annex",
                "knowledge_gained": "vermeer_sent_gallagher_rotterdam_30_day_arrears_summary_that_looks_strong_on_paper",
            },
            cause="Gallagher warns the table that Vermeer's Rotterdam 30-day arrears figures look genuinely formidable",
        ),
    ])
    beats.append((p135, {
        "turn_metadata": {
            "beat_id": 135,
            "scene_title": "The Geneva Rapporteur",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2027-01-24T13:15:00Z",
            "in_world_day_label": "Sunday, Jan 24, 2027 — 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "26 hours 45 minutes",
            "calendar_check": "Advances monotonically +26h 45m from Sat Jan 23 10:30Z to Sun Jan 24, 2027 13:15Z.",
            "why_cut_here": "Cuts on Gallagher's sobering warning that Vermeer's Rotterdam 30-day arrears numbers look genuinely strong before 5:45 PM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter wants Washington to back live zero-friction baselines; Gallagher demands empirical proof that survives federal preemption threats.",
                    "what_if_they_fail": "K Street drops a federal preemption rider wiping out Claire and Rachel's Massachusetts Audit Board.",
                    "why_now": "Thomas Vermeer meets the entire group at Copley Policy Atrium in four and a half hours.",
                },
                "value_charge_flip": "transatlantic_alliance: assumed -> sharply_tested",
                "active_opposition_and_clock": "5:45 PM Copley Atrium face-off with Thomas Vermeer and Washington's K Street preemption threat.",
                "someone_behaves_badly": "Owen Gallagher sharply cuts across Hofstetter and singles out Konrad's October 2028 Bern censure across the library room, accusing Boston of risking federal preemption for an ideological crusade.",
            },
            "core_problem": "IS: Washington counsel is neither corrupt nor easily impressed, and Vermeer holds attractive 30-day Rotterdam numbers; SHOULD: Live open-baseline testing must settle the dispute on facts.",
            "pressure_and_dilemma": "Pushing too aggressively triggers K Street preemption against Claire's board; backing down lets Vermeer win Washington unchallenged.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire cites Adaptive's 7-day Suffolk stay to prove to Gallagher why sub-vendor sunlight matters.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter fires her Geneva Open Baseline Standard directly against Gallagher's Washington caution while honoring Konrad's Oct 2028 rail.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Ostrowski is en route from Amherst to confront Vermeer at 5:45 PM under her 168h clock.",
                },
            ],
            "who_knows_what": {
                "npc_sabine_hofstetter": {
                    "knows": ["Konrad strictly honors his Oct 2028 Bern rail", "Gallagher faces heavy K Street preemption pressure", "Vermeer sent Rotterdam 30-day arrears figures"],
                    "falsely_believes": ["Rotterdam's 30-day numbers can be easily disproven once raw clicks open"],
                    "hides": ["Quiet irritation at American legislative preemption games"],
                    "must_not_know": ["That Dutch-Belgian ministry counsel is already preparing an EU Article 14 Sovereign-Infrastructure shield"],
                    "nested_tom": ["Hofstetter believes Gallagher is genuinely persuadable if the raw math breaks Vermeer's claim"],
                },
                "npc_owen_gallagher": {
                    "knows": ["Beat 120 Vogel ruling upheld Konrad's Oct 2028 censure", "Vermeer's Rotterdam 30-day arrears summary looks impressive", "K Street lobbyists are circling Section 408 preemption"],
                    "falsely_believes": ["Vermeer's 30-day arrears figure reflects full winter household outcomes"],
                    "hides": ["Genuine respect for Claire Hargrove sacrificing Meridian equity"],
                    "must_not_know": ["That Adaptive's 48-hour pause silently pushes fees out to Day 45 past the 30-day reporting window"],
                    "nested_tom": ["Gallagher believes Boston's coalition has not yet faced a genuinely clean corporate technocrat"],
                },
            },
            "cause_and_effect": "Because Konrad honors Beat 107's six-foot compliance wall while Hofstetter defends open baselines against Gallagher's preemption warning, the coalition learns Vermeer holds formidable 30-day Rotterdam numbers ahead of 5:45 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Plays a bought D.C. villain taking bribes from Brussels.",
                    "original_chosen_reaction": "Respects Claire's personal sacrifice and Nora's math while giving a brutally realistic Hill warning about federal preemption and Vermeer's 30-day data.",
                    "new_light_reframe": "Turns Washington from a caricature into a razor-sharp constitutional arbiter.",
                    "voice_fingerprint_check": "Brisk, unsentimental Capitol Hill majority counsel cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined stillness honoring Beat 107's six-foot BPL compliance wall.",
                    "whole_life_pressure": "Checked into their Cambridge guesthouse room earlier with Miriam.",
                    "sensory_perceptions": {"sight": "Green bankers' lamps and snowy Copley archways", "hearing": "Hofstetter's crisp Swiss-German cadence", "touch_and_kinesthetics": "Cold stone windowsill", "smell": "Library oak and damp wool", "taste": "Clean air"},
                    "triggered_memories": ["Beat 107 standing six feet back at this exact windowsill during Dorchester's midnight crisis"],
                    "emotions": {"surface_emotion": "austere watchful poise", "hidden_underlying_emotion": "sharp intellectual focus on Rotterdam's 30-day window"},
                    "needs": ["Discover what Rotterdam's 30-day reporting horizon omits"],
                    "intentions": "Attend 5:45 PM strictly as an unpaid observer and read Thomas Vermeer closely.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard actively engaged.",
                    "whole_life_pressure": "Three European welfare ministers emailing her encrypted phone before Monday's press release.",
                    "sensory_perceptions": {"sight": "Konrad seated cleanly six feet back honoring Bern", "hearing": "Gallagher's brisk Washington voice", "touch_and_kinesthetics": "Silver pen tapping leather binder", "smell": "Old library paper", "taste": "Mint tea"},
                    "triggered_memories": ["Reading Dr. Annika Vogel's precise December 4 Cambridge transcript"],
                    "emotions": {"surface_emotion": "austere constitutional steel", "hidden_underlying_emotion": "measured respect for Claire and Nora"},
                    "needs": ["Keep Washington committed to live open benchmarking rather than trade-secret deference"],
                    "intentions": "Press Vermeer at 5:45 PM and Monday morning.",
                    "internal_monologue": "Mr. Gallagher is tough, not corrupt. Give him a live falsifiable benchmark tomorrow morning and K Street's preemption threats lose their oxygen.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Hill instinct sniffing out political vulnerabilities before committee markup.",
                    "whole_life_pressure": "Acela return logistics and Chair's 8:00 PM D.C. prep call.",
                    "sensory_perceptions": {"sight": "Dorchester 79.5% telemetry chart on Rachel's folder", "hearing": "Hofstetter cutting cleanly across his warning", "touch_and_kinesthetics": "Rolled cotton cuffs on oak", "smell": "Cold rain-snow air", "taste": "Black coffee"},
                    "triggered_memories": ["Watching an overreaching state regulator get preempted in 2024"],
                    "emotions": {"surface_emotion": "crisp D.C. skepticism", "hidden_underlying_emotion": "quiet curiosity about whether Vermeer is hiding a flaw"},
                    "needs": ["See both sides tested live before deciding Senate Commerce language"],
                    "intentions": "Observe Vermeer face Hofstetter and Boston at 5:45 PM.",
                    "internal_monologue": "Claire Hargrove lost two million dollars to build an honest state board, and Sabine Hofstetter does not blink. Let us see how Thomas Vermeer's Rotterdam slide holds up at five-forty-five.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Post-Meridian vigilance colliding with the real threat of federal preemption erasing her new board.",
                    "whole_life_pressure": "Suffolk stay opposition brief due Tuesday morning.",
                    "sensory_perceptions": {"sight": "Gallagher's sharp eyes across oak", "hearing": "Preemption warning landing hard", "touch_and_kinesthetics": "Fingers steady on blue stay file", "smell": "Library polish", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 121 accepting a sixth of her old pay to sleep like stone"],
                    "emotions": {"surface_emotion": "unflinching former-AG grit", "hidden_underlying_emotion": "cold dread at losing the Audit Board to D.C. preemption"},
                    "needs": ["Prove Adaptive's 7-day stay conceals real consumer harm"],
                    "intentions": "Face Thomas Vermeer beside Ostrowski at 5:45.",
                    "internal_monologue": "I did not walk away from six years of Meridian equity to watch K Street erase Massachusetts's Audit Board with one Senate footnote.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; calm empirical focus.",
                    "whole_life_pressure": "None distracting; focused on 5:45 PM.",
                    "sensory_perceptions": {"sight": "Konrad's calm profile by the stone sill", "hearing": "Gallagher mentioning Rotterdam's 30-day arrears", "touch_and_kinesthetics": "Warm wool scarf", "smell": "Old books and snow", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 107 solving Dorchester's midnight pipe collision in this exact room"],
                    "emotions": {"surface_emotion": "focused calm", "hidden_underlying_emotion": "curiosity about Vermeer's thirty-day metric"},
                    "needs": ["Listen closely to how Vermeer frames human choice at 5:45"],
                    "intentions": "Spot the ethnographic gap inside Vermeer's Rotterdam numbers.",
                    "internal_monologue": "Thirty-day heating arrears. Why did Vermeer send Washington a thirty-day window instead of a full winter season?",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Cool European technocrat pride preparing to turn Miriam's own 90/10 thesis into his shield.",
                    "whole_life_pressure": "Dutch Energy Ministry deputy awaiting his Monday morning Boston readout.",
                    "sensory_perceptions": {"sight": "Copley Square snow from his suite window", "hearing": "Boston counsel confirming the 7-day stay holds", "touch_and_kinesthetics": "Pressed slate wool suit", "smell": "Espresso", "taste": "Dark chocolate"},
                    "triggered_memories": ["Reading Miriam Hale's Stowe 90/10 formulation on the Brussels flight"],
                    "emotions": {"surface_emotion": "urbane intellectual relish", "hidden_underlying_emotion": "genuine conviction that paternalistic stability beats raw opt-out volatility"},
                    "needs": ["Win Owen Gallagher and reassure Provost Ostrowski at 5:45 PM"],
                    "intentions": "Disarm the room by condemning Lindqvist cleanly and presenting Adaptive's 48-hour pause as compassionate protection.",
                    "internal_monologue": "They are expecting Martin Lindqvist in a sharper suit. Wait until they hear me endorse Bern's prosecution of Martin and quote Ms. Hale's own ninety-percent social-gravity thesis right back at them.",
                    "offscreen_activity": "Walks across snowy Copley Square carrying Basel's published restitution archive and his Rotterdam executive summary ahead of 5:45 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s135},
        "player_handoff": {
            "active_dilemma": "Senate Counsel Owen Gallagher warns K Street preemption could wipe out Claire's Audit Board unless Boston's proof defeats Vermeer's strong-looking Rotterdam 30-day numbers.",
            "prompt": "How do you face Thomas Vermeer when he enters Copley Policy Atrium at 5:45 PM?",
        },
    }))

    # =========================================================================
    # BEAT 136: Sun Jan 24, 2027 - 5:45 PM | Copley Policy Atrium | "The Polite Architect"
    # Enter Thomas Vermeer (48, Brussels) — urbane, legally spotless paternalistic technocrat.
    # Condemns Lindqvist's Beat 120 forgery, cites Beat 18's published Basel archive, and twists
    # Miriam's Beat 1 90/10 thesis while handing Ostrowski an executive summary instead of raw logs!
    # =========================================================================
    p136 = (
        "Advancing four hours and thirty minutes to 5:45 PM Sunday inside the glass-walled Copley Policy Atrium as "
        "blue winter dusk settles over Boston, I stand quietly two paces behind the public coffee rail beside Miriam, "
        "honoring my October 2028 Bern compliance wall completely as Provost Carolyne Ostrowski joins Dr. Sabine "
        "Hofstetter, Owen Gallagher, Claire Hargrove, Rachel Solis, and Dr. Nora Lindholm around the limestone table. "
        "Keeping my face entirely calm without interrupting when Adaptive Civic Systems Managing Director Thomas "
        "Vermeer crosses the sunlit floor wearing zero arrogance and carrying a printed copy of Basel's open December "
        "fourth restitution archive, I watch closely as he disarms every easy stereotype in the room and turns Beat "
        "One's ninety-percent social-gravity thesis straight back onto us."
    )
    s136 = "\n".join([
        "INT. COPLEY POLICY ATRIUM - EARLY EVENING",
        "",
        "Dusk snow silvers tall glass arches. Thomas Vermeer, forty-eight, understated slate overcoat neatly folded over one arm, sets Basel's open December fourth restitution file calmly beside Owen Gallagher's cup and smiles without theatrics. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_copley_policy_atrium",
            magnitude=50,
            changes={
                "lighting": "blue_january_dusk_over_warm_limestone_pendants",
                "atmosphere": "polished_intellectual_collision_as_thomas_vermeer_takes_the_floor",
                "access_security": "open_copley_square_civic_policy_atrium",
            },
            cause="Thomas Vermeer convenes his Sunday evening face-off with Geneva, Washington, Boston, and Amherst",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_thomas_vermeer",
            magnitude=75,
            changes={
                "location": "copley_policy_atrium",
                "age": 48,
                "role": "adaptive_civic_systems_managing_director_brussels",
                "emotional": "urbane_technocratic_composure -> disarming_paternalistic_conviction",
            },
            cause="Thomas Vermeer enters Season 3 directly, contrasting starkly with Lindqvist and Halvorsen",
        ),
        "",
        "THOMAS VERMEER",
        "Good evening, Dr. Hofstetter, Mr. Gallagher, Provost Ostrowski, and welcome to Boston, Mr. Lindner; I read all four chapters of your unaffiliated preprint on the Brussels flight. First, let us bury one lazy rumor cleanly: Adaptive Civic Systems terminated Martin Lindqvist's advisory contract in November before Bern ever opened its fraud docket. Forging an eleven-minute mail stamp against Dr. Brunner's fourteen-hundred-oh-two Basel hash was criminal arrogance, and I hope Dr. Lukas Meier puts Martin away.",
        "Second, Ms. Hale, forgive me for admiring your Vermont fieldwork so much that I quote it. You proved ninety percent of human choice inside stressed systems bends to social gravity and fatigue. In Rotterdam and Antwerp last winter, when gas tariffs spiked forty percent, panicked elderly renters clicked out of automatic heating pools on a Tuesday night and lost winter protection by Friday. Our Adaptive Retention Scaffolding is NOT Page Seventeen; it is a clean forty-eight-hour reflective cooling-off pause built legally off Basel's published Beat Eighteen baseline so stressed citizens do not freeze from one panicked click. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=25,
            changes={
                "location": "copley_policy_atrium",
                "emotional": "sharp_provocative_scrutiny -> impressed_attentive_skepticism",
            },
            cause="Vermeer's spotless legal posture and paternalistic heating argument land squarely with Senate Counsel Gallagher",
        ),
        "",
        "Vermeer slides a sleek bound executive summary across limestone toward Provost Ostrowski rather than raw spreadsheets.",
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "Eloquent, Mr. Vermeer, and far cleaner than anything your Boston lawyers filed on Friday without calling me. Now open your briefcase and hand Dr. Nora Lindholm your raw click-step attrition logs behind that Rotterdam summary. My six university presidents vote in six days, and I am not putting Amherst's name on a stability annex off a glossy digest. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_provost_annex_mirror",
            trigger_id="trg_provost_annex_mirror",
            targets=["npc_carolyne_ostrowski"],
            magnitude=50,
            changes={
                "activation_status": "firing",
                "intensity_level": "ostrowski_demands_raw_attrition_logs_face_to_face_from_vermeer",
            },
            cause="Ostrowski fires the Provost's Reproducibility Mirror directly at Vermeer in Copley Atrium",
        ),
        "",
        "THOMAS VERMEER",
        "With respect, Provost, Boston's seven-day administrative stay exists precisely because raw municipal click logs carry third-party European partner telemetry under confidentiality review, not because we fear daylight. Look at page two of the audited summary instead: eighty-three-point-one percent heating retention across Rotterdam and lower thirty-day winter arrears than Dorchester's seventy-nine-point-five percent. If protecting vulnerable households from impulsive shutoffs outperforms naive one-click exits by nearly four points, Ms. Hargrove, why does Massachusetts insist on calling paternalistic care coercion?",
        "",
        "CLAIRE HARGROVE",
        "Because whenever a vendor cites eighty-three-point-one percent on a thirty-day summary while locking raw click-step logs behind a seven-day Suffolk stay, Mr. Vermeer, the public never sees who paid for those extra three points. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=25,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "temporarily_stayed_on_sub_vendor_tables_while_challenging_vermeer_live",
            },
            cause="Adaptive's Suffolk stay holds Claire's sub-vendor ledger temporarily while Vermeer scores points on Gallagher",
        ),
        "",
        "OWEN GALLAGHER",
        "Hold on, Claire. Eighty-three-point-one percent with lower thirty-day winter arrears is a real number, not a slogan. Ten-thirty tomorrow morning, formal Day One roundtable, everyone brings primary methodology. Good evening, Mr. Vermeer.",
    ])
    beats.append((p136, {
        "turn_metadata": {
            "beat_id": 136,
            "scene_title": "The Polite Architect",
            "location_id": "loc_copley_policy_atrium",
            "in_world_timestamp": "2027-01-24T17:45:00Z",
            "in_world_day_label": "Sunday, Jan 24, 2027 — 5:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h 30m on Sun Jan 24, 2027 to 17:45Z.",
            "why_cut_here": "Cuts at the exact moment Thomas Vermeer outmaneuvers moral indignation with clean legality, Beat 1's 90/10 twist, and an 83.1% 30-day Rotterdam headline.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Vermeer wants Washington and Amherst to accept his 48-hour reflective pause as benign care; Ostrowski and Claire demand raw attrition logs.",
                    "what_if_they_fail": "Gallagher backs Vermeer's 83.1% metric and Ostrowski's board signs the $900k Stability Annex.",
                    "why_now": "Formal Day One of the Geneva-Washington Roundtable opens tomorrow at 10:30 AM.",
                },
                "value_charge_flip": "boston_coalition_momentum: + -> blindsided",
                "active_opposition_and_clock": "Thomas Vermeer's 83.1% 30-day Rotterdam claim and tomorrow's 10:30 AM Day One roundtable.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vermeer is legally clean, quotes Beat 1's 90/10 thesis back at Miriam, and boasts 83.1% retention with lower 30-day arrears; SHOULD: Paternalistic nudges cannot bypass falsifiable raw testing.",
            "pressure_and_dilemma": "Treating Vermeer like Martin Lindqvist fails instantly; the coalition must find the genuine empirical flaw inside his 48-hour pause before tomorrow at 10:30 AM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk's 7-day stay blocks Claire from publishing sub-vendor telemetry tonight while Vermeer cites his 83.1% summary.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter listens silently, preparing to invoke live open-baseline testing formally at 10:30 AM tomorrow.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "firing",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Ostrowski fires her Reproducibility Mirror face-to-face demanding raw click-step logs, yet Vermeer deflects behind the Suffolk stay.",
                },
            ],
            "who_knows_what": {
                "npc_thomas_vermeer": {
                    "knows": ["Beat 120 Brunner 14:00:02 CET hash", "Beat 18 Basel published restitution dataset", "Miriam's Beat 1 90/10 thesis", "Rotterdam's 83.1% 30-day summary"],
                    "falsely_believes": ["Konrad and Hofstetter lack a way to compel his raw backend code into a live open test"],
                    "hides": ["That Rotterdam's 48-hour pause routes non-responders into a deferred municipal billing tier whose arrears hit on Day 45"],
                    "must_not_know": ["Whether Konrad will challenge his technocratic pride into an open falsifiability duel tomorrow"],
                    "nested_tom": ["Vermeer believes Gallagher is already leaning toward accepting paternalistic stability over Dorchester's 79.5%"],
                },
                "npc_carolyne_ostrowski": {
                    "knows": ["Vermeer refused raw click-step logs citing the Suffolk stay", "His 30-day Rotterdam headline reads 83.1%"],
                    "falsely_believes": ["Vermeer might still release raw logs privately if pressed harder tomorrow"],
                    "hides": ["Growing suspicion that a clean model should not need a court stay to hide step-three clicks"],
                    "must_not_know": ["About the Day-45 deferred billing horizon"],
                    "nested_tom": ["Ostrowski believes Vermeer just won round one with Washington"],
                },
            },
            "cause_and_effect": "Because Thomas Vermeer condemns Lindqvist's forgery cleanly and twists Beat 1's 90/10 thesis behind an 83.1% 30-day Rotterdam headline, Gallagher leans toward him and the coalition faces a genuinely formidable intellectual rival ahead of Monday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Sneers villainously about controlling sheep and threatens Claire.",
                    "original_chosen_reaction": "Condemns Martin Lindqvist's timestamp forgery genuinely, quotes Miriam's own 90/10 fieldwork sympathetically, and argues paternalistic winter care beats naive one-click volatility.",
                    "new_light_reframe": "Creates an unforgettable prestige-TV antagonist whose worldview directly tests the story's core free-will theme.",
                    "voice_fingerprint_check": "Urbane, crisp, genuinely paternalistic European technocrat voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition of a far smarter opponent than Lindqvist, paired with zero impulse to play dirty.",
                    "whole_life_pressure": "Respecting Bern's October 2028 wall in full view of Gallagher.",
                    "sensory_perceptions": {"sight": "Sleek Rotterdam summary gliding across limestone", "hearing": "Vermeer quoting Miriam's 90/10 thesis smoothly", "touch_and_kinesthetics": "Warm coat collar in Copley draft", "smell": "Limestone and espresso", "taste": "Clean air"},
                    "triggered_memories": ["Beat 1's library debate with Miriam over whether 90% social gravity justifies steering rooms"],
                    "emotions": {"surface_emotion": "razor calm stillness", "hidden_underlying_emotion": "intense intellectual admiration and alarm"},
                    "needs": ["Find the exact falsifiable test that exposes Vermeer's 30-day blind spot tomorrow"],
                    "intentions": "Debrief with Miriam, Nora, Claire, and Rachel tonight without underestimating Vermeer.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Deep technocratic pride believing intelligent paternalism outperforms unguided human panic.",
                    "whole_life_pressure": "Brussels board expecting Massachusetts and Amherst ratification before February.",
                    "sensory_perceptions": {"sight": "Gallagher nodding thoughtfully at 83.1%", "hearing": "Ostrowski demanding raw attrition rows", "touch_and_kinesthetics": "Smooth calfskin folder spine", "smell": "Back Bay winter air", "taste": "Trace of dark espresso"},
                    "triggered_memories": ["Rotterdam winter heating arrears briefing of 2025"],
                    "emotions": {"surface_emotion": "disarming urbane warmth", "hidden_underlying_emotion": "quiet pride outclassing Boston's outrage"},
                    "needs": ["Keep raw Day-31-to-Day-60 logs sealed while winning Washington's endorsement Monday"],
                    "intentions": "Hold his legal poise into tomorrow's 10:30 AM Day One hearing.",
                    "internal_monologue": "Watch Owen Gallagher's shoulders relax at eighty-three-point-one percent. Konrad Lindner's crowd expected another forger; they have no answer for compassionate stability.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "trg_provost_annex_mirror actively clashing with her respect for Vermeer's polish.",
                    "whole_life_pressure": "Six days left on her presidents' electronic ballot.",
                    "sensory_perceptions": {"sight": "Glossy executive summary instead of raw rows", "hearing": "Vermeer citing the Suffolk stay smoothly", "touch_and_kinesthetics": "Fingers tapping folder edge", "smell": "Coffee and cold glass", "taste": "Dry mouth"},
                    "triggered_memories": ["Konrad's Beat 18 Basel warning this morning"],
                    "emotions": {"surface_emotion": "cool measured scrutiny", "hidden_underlying_emotion": "unresolved suspicion"},
                    "needs": ["Raw click-step attrition data before her board signs"],
                    "intentions": "Press Vermeer again at tomorrow's formal 10:30 AM session.",
                    "internal_monologue": "He sounded reasonable, polite, and sincere, and he STILL refused to hand over one raw click-step row. That bothers me more than if he had yelled.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Consortium Sunlight Covenant chafing under Suffolk's stay.",
                    "whole_life_pressure": "Monday's court schedule and Audit Board survival.",
                    "sensory_perceptions": {"sight": "Gallagher leaning toward Vermeer's 83.1% sheet", "hearing": "Vermeer deflecting cleanly behind Boston's stay", "touch_and_kinesthetics": "Tense shoulders beneath winter coat", "smell": "Atrium stone", "taste": "Bitter tea"},
                    "triggered_memories": ["Beat 68 realizing how seductive clean numbers look when denominators stay hidden"],
                    "emotions": {"surface_emotion": "cold prosecutor skepticism", "hidden_underlying_emotion": "alarm seeing Gallagher sway"},
                    "needs": ["Crack Vermeer's 83.1% metric before Monday afternoon"],
                    "intentions": "Regroup in Cambridge tonight with Rachel, Nora, Miriam, and Konrad.",
                    "internal_monologue": "Vermeer just quoted Miriam's own thesis back at the Senate and scored on thirty-day arrears. Tonight we figure out what happens after day thirty.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Results-oriented Hill pragmatism impressed by clean legal presentation.",
                    "whole_life_pressure": "Filing his committee status memo tonight at nine.",
                    "sensory_perceptions": {"sight": "83.1% printed clean on Rotterdam summary", "hearing": "Claire's sharp rebuttal", "touch_and_kinesthetics": "Heavy coffee cup", "smell": "Winter dusk", "taste": "Espresso"},
                    "triggered_memories": ["Senate utility hearings where low-income shutoff numbers beat abstract ethics"],
                    "emotions": {"surface_emotion": "neutral clinical command", "hidden_underlying_emotion": "genuine respect for Vermeer's argument"},
                    "needs": ["Test whether Boston has an empirical answer to 83.1% tomorrow"],
                    "intentions": "Convene Day One formally tomorrow at 10:30 AM.",
                    "internal_monologue": "If a forty-eight-hour cooling-off pause genuinely saves four percent more households from winter shutoffs, Washington is not banning it to satisfy Geneva.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Strict judicial-clerk neutrality preventing active advocacy.",
                    "whole_life_pressure": "Preparing Monday's Vermont appellate bench brief for Judge Morales in Burlington.",
                    "sensory_perceptions": {"sight": "Burlington snow outside apartment lamp", "hearing": "Kettle whistling", "touch_and_kinesthetics": "Thick appellate reporter volume", "smell": "Cedar tea", "taste": "Warm tea"},
                    "triggered_memories": ["Reading federal Dormant Commerce Clause utility-audit cases in law school"],
                    "emotions": {"surface_emotion": "quiet scholarly focus", "hidden_underlying_emotion": "protective worry for Claire's Audit Board"},
                    "needs": ["Keep his clerk firewall clean while answering a quick public-citation question if Nora calls"],
                    "intentions": "Pull a strictly public First Circuit preemption citation ready if friends ask tonight.",
                    "internal_monologue": "Zero legal advice and zero advocacy, strictly public federal case law already on Westlaw if Nora calls after Copley.",
                    "offscreen_activity": "Checks publicly reported First Circuit municipal utility disclosure precedent in Burlington while maintaining strict judicial-clerk neutrality.",
                },
            ],
        },
        "screenplay_beat": {"script": s136},
        "player_handoff": {
            "active_dilemma": "Thomas Vermeer disarmed the room by condemning Lindqvist cleanly, twisting Beat 1's 90/10 thesis, and flashing 83.1% Rotterdam retention with lower 30-day arrears.",
            "prompt": "How does the team dissect Vermeer's paternalistic 83.1% argument tonight in Cambridge before Day One opens at 10:30 AM?",
        },
    }))

    return beats


def build_beats_137_to_140() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 137-140 (Episode 3: The Falsifiability Duel & The Collision)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 137: Sun Jan 24, 2027 - 8:10 PM | Harvard Square Cafe | "The Paternalist's Trap"
    # War council with real internal friction: Nora snaps at Claire over the Suffolk stay while
    # Rachel warns Vermeer might actually be partially right about winter panic exits. Miriam spots
    # the empirical crack: why did Vermeer cut his Rotterdam table off at Day 30?
    # =========================================================================
    p137 = (
        "Advancing two hours and twenty-five minutes to 8:10 PM Sunday inside a quiet snow-rimmed Harvard Square cafe, "
        "I sit slightly back from the laptops beside Miriam with my hands wrapped around plain black tea so Bern's "
        "October 2028 utility-consulting rail remains spotless while Claire Hargrove, Rachel Solis, and Dr. Nora "
        "Lindholm tear through Thomas Vermeer's Rotterdam executive summary with Tobias checking in briefly off-case "
        "from Burlington. Letting the sharp disagreement between Nora, Claire, and Rachel breathe without playing "
        "mediator or deploying a single parlor cue, I ask quietly whether anyone in this booth actually noticed "
        "that Thomas Vermeer offered an empirical claim we can force into a falsifiable daylight test tomorrow morning."
    )
    s137 = "\n".join([
        "INT. HARVARD SQUARE CAFE - NIGHT",
        "",
        "Snow gathers outside brick-framed glass. Nora slides Vermeer's Rotterdam summary sharply across the booth toward Claire while Tobias's careful voice carries faintly off the propped speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_harvard_square_cafe",
            magnitude=25,
            changes={
                "lighting": "warm_evening_cafe_lamps_against_january_snowfall",
                "atmosphere": "sharp_internal_friction_over_vermeer_83_percent_claim",
            },
            cause="Coalition debriefs Vermeer's disarming 83.1% Rotterdam presentation ahead of Monday Day One",
        ),
        "",
        "NORA",
        "Stop defending the Suffolk stay like a cautious civil litigator, Claire! Thomas Vermeer just stood in front of Senate Majority Counsel Owen Gallagher, quoted Miriam's own ninety-ten fieldwork like a humanitarian saint, and flashed eighty-three-point-one percent across the table while your Audit Board sits handcuffed for seven days. If we walk into ten-thirty tomorrow politely citing administrative procedure, Gallagher is going to hand Vermeer Washington on a platter! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "harvard_square_cafe",
                "emotional": "cool_fearless_readiness -> bristling_impatient_urgency",
            },
            cause="Nora snaps at Claire's lawful stay compliance after watching Gallagher warm to Vermeer",
        ),
        "",
        "CLAIRE HARGROVE",
        "Lower your tone, Dr. Lindholm. I already paid two million dollars in Delaware Chancery to learn that breaking a court stay hands your opponent a clean contempt motion by lunch. You want to beat Thomas Vermeer? Do not yell at the lawyer holding the statutory shield; explain why his Rotterdam thirty-day arrears beat Dorchester by three-point-six points. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "harvard_square_cafe",
                "emotional": "cold_alert_vigilance -> clipped_defensive_resolve",
            },
            cause="Claire pushes back sharply against Nora's impatience while insisting on lawful proof",
        ),
        "",
        "RACHEL SOLIS",
        "Wait a second, both of you, because there is an even harder question sitting on page two of Vermeer's digest. What if he is partially right about Tuesday-night panic exits? In Dorchester we solved a duplicate-meter bug and held seventy-nine-point-five percent cleanly. If a forty-eight-hour reflective pause truly stops frightened seniors from dropping heating rebates during a tariff spike without hiding fees, calling him Martin Lindqvist Two-Point-Zero gets us laughed out of Copley Square tomorrow.",
        "",
        "TOBIAS (OVER SPEAKER)",
        "Quick strictly off-case note from Burlington before I hang up so Judge Morales's clerk firewall stays spotless: publicly reported First Circuit utility precedent protects state transparency audits ONLY when they target verifiable consumer disclosure defects, not paternalistic policy disputes. Good night, everyone; trust the numbers. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=10,
            changes={
                "location": "burlington_apartment_over_speaker",
                "emotional": "careful_judicial_clerk_poise -> crisp_neutral_precision",
            },
            cause="Tobias offers one strictly public First Circuit citation without crossing his appellate clerkship firewall",
        ),
        "",
        "MIRIAM",
        "Tobias and Rachel just handed us the whole map, Nora. If a reflective pause genuinely helps people choose better, it works even better when you tell them upfront why the pause exists and publish the full-season attrition curve. Look closely at Vermeer's digest: why did he stop Rotterdam's arrears column cleanly at Day Thirty instead of Day Sixty? Konrad is right. Tomorrow at ten-thirty, do not accuse him of fraud. Challenge his technocratic pride to prove eighty-three-point-one percent live in a five-day open benchmark beside Dorchester. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "harvard_square_cafe",
                "emotional": "crisp_respectful_readiness -> razor_ethnographic_insight",
            },
            cause="Trigger-free Miriam spots Vermeer's 30-day truncation and aligns on Konrad's falsifiability test",
        ),
    ])
    beats.append((p137, {
        "turn_metadata": {
            "beat_id": 137,
            "scene_title": "The Paternalist's Trap",
            "location_id": "loc_harvard_square_cafe",
            "in_world_timestamp": "2027-01-24T20:10:00Z",
            "in_world_day_label": "Sunday, Jan 24, 2027 — 8:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m on Sun Jan 24, 2027 to 20:10Z.",
            "why_cut_here": "Turns internal team fracture into a laser-focused empirical strategy: challenge Vermeer's pride to a falsifiable 5-day benchmark tomorrow.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition must find an honest empirical test for Vermeer's 83.1% claim without breaking Claire's court stay.",
                    "what_if_they_fail": "Gallagher concludes Vermeer's paternalistic pause works better than zero-friction choice and backs federal preemption.",
                    "why_now": "Formal Day One opens tomorrow at 10:30 AM.",
                },
                "value_charge_flip": "coalition_cohesion: fractured -> empirically_focused",
                "active_opposition_and_clock": "Tomorrow's 10:30 AM Day One Roundtable and First Circuit disclosure threshold.",
                "someone_behaves_badly": "Nora snaps sharply at Claire over obeying the Suffolk stay, and Claire fires back dryly about paying two million dollars to learn contempt law.",
            },
            "core_problem": "IS: Vermeer's paternalism might genuinely help panicked households unless hidden attrition sits past Day 30; SHOULD: Genuine science tests falsifiable hypotheses in daylight.",
            "pressure_and_dilemma": "Attacking Vermeer morally fails with Gallagher; testing him openly risks proving him right if his numbers hold.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire strictly honors the Suffolk stay while preparing to challenge Vermeer's disclosure horizon.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Ready to fire live at 10:30 AM tomorrow when Vermeer invokes trade-secret IP.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Ostrowski's 168h ratification clock stands ready to collide with Hofstetter tomorrow morning.",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": ["Vermeer's Rotterdam summary stops at Day 30", "First Circuit protects verifiable disclosure audits"],
                    "falsely_believes": ["Vermeer's 48-hour pause might simply be cleaner engineering than Beacon Grid"],
                    "hides": ["Genuine quantitative anxiety that Dorchester's 79.5% could lose an honest head-to-head test"],
                    "must_not_know": ["About Rotterdam's Day-45 deferred municipal fee tier"],
                    "nested_tom": ["Rachel believes Konrad's falsifiability challenge is the only honest way to know the truth"],
                },
                "npc_nora": {
                    "knows": ["Claire refuses to violate the Suffolk stay", "Miriam spotted the Day 30 cutoff"],
                    "falsely_believes": ["Vermeer will dodge a live benchmark test tomorrow"],
                    "hides": ["Quick regret for snapping at Claire"],
                    "must_not_know": ["That Vermeer's technocratic pride will make him accept a 5-day open benchmark"],
                    "nested_tom": ["Nora believes if Vermeer enters a blinded benchmark, his residual curve will break"],
                },
            },
            "cause_and_effect": "Because Rachel forces the group to take Vermeer's winter-panic argument seriously and Miriam spots the Day 30 cutoff, the team aligns on challenging Vermeer's technocratic pride to an open falsifiability duel tomorrow.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Insists immediately that Vermeer is faking all his data.",
                    "original_chosen_reaction": "Confronts the team honestly with the uncomfortable scientific possibility that Vermeer's 48-hour pause might actually reduce panicked winter exits.",
                    "new_light_reframe": "Elevates the entire Season 3 conflict into genuine scientific honesty rather than tribal cheering.",
                    "voice_fingerprint_check": "Unvarnished, statistically scrupulous quantitative auditor voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly flow realizing the cleanest move is offering to print a correction if Vermeer beats him honestly.",
                    "whole_life_pressure": "Respecting Bern's October 2028 line cleanly in front of Owen Gallagher tomorrow.",
                    "sensory_perceptions": {"sight": "Steaming tea mugs beside highlighted Rotterdam pages", "hearing": "Nora and Claire trading sharp clipped sentences", "touch_and_kinesthetics": "Warm porcelain mug", "smell": "Black tea and melting snow", "taste": "Clean tea"},
                    "triggered_memories": ["Beat 23 putting the clean-denominator challenge straight onto Nora's craft pride"],
                    "emotions": {"surface_emotion": "still analytical clarity", "hidden_underlying_emotion": "quiet pride in Rachel's scientific integrity"},
                    "needs": ["Design a completely fair, falsifiable challenge tomorrow morning"],
                    "intentions": "Invite Vermeer to a blinded five-day counterfactual benchmark on live record.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Stung frustration turning quickly back into sharp econometric precision.",
                    "whole_life_pressure": "Needs to verify Dorchester's January regression weights before 10:30 AM.",
                    "sensory_perceptions": {"sight": "Day 30 header underlined by Miriam's fingernail", "hearing": "Claire's dry mention of Delaware Chancery", "touch_and_kinesthetics": "Warm wooden booth bench", "smell": "Coffee and wet wool", "taste": "Cold water"},
                    "triggered_memories": ["Beat 82 apologizing cleanly to Rachel after pushing too fast"],
                    "emotions": {"surface_emotion": "taut focus", "hidden_underlying_emotion": "quiet respect for Claire and Rachel holding their ground"},
                    "needs": ["Get Vermeer's live portal logic onto an open sandbox"],
                    "intentions": "Back Konrad's falsifiability challenge beside Hofstetter tomorrow.",
                    "internal_monologue": "Claire is right about contempt law, and Miriam nailed it: why stop Rotterdam's reporting column at day thirty when winter runs ninety days?",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Post-Meridian legal rigor refusing to cut corners under pressure.",
                    "whole_life_pressure": "Filing Massachusetts's opposition to Adaptive's stay Tuesday morning.",
                    "sensory_perceptions": {"sight": "Tobias's phone screen lighting on speaker", "hearing": "First Circuit disclosure standard", "touch_and_kinesthetics": "Cool laminated menu edge", "smell": "Cafe spice and snow", "taste": "Black tea"},
                    "triggered_memories": ["Beat 113 beating Halvorsen cleanly on Rule 11"],
                    "emotions": {"surface_emotion": "clipped steady resolve", "hidden_underlying_emotion": "relief hearing Tobias's public citation"},
                    "needs": ["Expose a concrete disclosure defect inside Vermeer's pause"],
                    "intentions": "Hold her lawful board posture tomorrow while Hofstetter and Ostrowski press Vermeer.",
                    "internal_monologue": "First Circuit protects verifiable disclosure defects. If Day Thirty hides something past the cutoff, Massachusetts's Audit Board survives K Street.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Honest empirical modesty refusing to assume an opponent's math is bogus before seeing the residuals.",
                    "whole_life_pressure": "Left her Dorchester monitoring scripts running overnight on the Audit Board server.",
                    "sensory_perceptions": {"sight": "Table two of Vermeer's digest", "hearing": "Miriam naming Day Thirty versus Day Sixty", "touch_and_kinesthetics": "Pencil tapping paper napkin", "smell": "Warm espresso", "taste": "Herbal tea"},
                    "triggered_memories": ["Discovering k=0.142 inside Beacon Grid's April commit log"],
                    "emotions": {"surface_emotion": "sober quantitative candor", "hidden_underlying_emotion": "sharp curiosity about Vermeer's residual variance"},
                    "needs": ["Run a blinded head-to-head test on real data"],
                    "intentions": "Stand ready to ingest Vermeer's data handoff if he accepts tomorrow.",
                    "internal_monologue": "If he accepts a five-day blinded benchmark tomorrow, I will know inside twelve hours whether eighty-three-point-one percent is compassion or accounting.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; calm synthesizing clarity.",
                    "whole_life_pressure": "Walking back with Konrad to their Cambridge guesthouse after tea.",
                    "sensory_perceptions": {"sight": "Snowflakes melting on warm cafe window", "hearing": "Konrad's calm unhurried voice", "touch_and_kinesthetics": "Warm wool sleeves", "smell": "Tea and cedar", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 1's ninety/ten conversation turned into an international benchmark"],
                    "emotions": {"surface_emotion": "lucid grounded focus", "hidden_underlying_emotion": "admiration for how honest this whole table has become"},
                    "needs": ["Watch Vermeer answer a genuine falsifiable test tomorrow"],
                    "intentions": "Support Day One openly as Stowe's empirical witness.",
                    "internal_monologue": "Nobody at this table is hunting a cheap victory anymore. If Vermeer actually believes his forty-eight-hour pause saves people cleanly, he cannot refuse daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard locked for 10:30 AM.",
                    "whole_life_pressure": "Reviewing EU Winter Portal Directive Article 14 wording ahead of Monday's transcript.",
                    "sensory_perceptions": {"sight": "Neat Swiss legal pads stacked on hotel desk", "hearing": "City snowplow distant below", "touch_and_kinesthetics": "Steel fountain pen", "smell": "Mint tea", "taste": "Clean water"},
                    "triggered_memories": ["Brussels lobbyists hiding behind trade-secret claims in 2025"],
                    "emotions": {"surface_emotion": "austere clinical readiness", "hidden_underlying_emotion": "quiet anticipation of testing Vermeer live"},
                    "needs": ["Hold Gallagher to an open counterfactual test tomorrow"],
                    "intentions": "Invoke the Geneva Open Baseline Standard the second Vermeer claims IP privilege tomorrow.",
                    "internal_monologue": "Thomas Vermeer gave a very smooth Sunday speech. Tomorrow morning at ten-thirty, the Geneva baseline meets his Rotterdam summary on the public record.",
                    "offscreen_activity": "Finalizes Monday morning's formal Day One benchmark order citing Dorchester 79.4% and Stowe alongside Konrad's published unaffiliated chapters.",
                },
            ],
        },
        "screenplay_beat": {"script": s137},
        "player_handoff": {
            "active_dilemma": "The team agrees to meet Thomas Vermeer on pure empirical falsifiability rather than moral slogans.",
            "prompt": "When Day One of the Geneva-Washington Roundtable convenes at 10:30 AM Monday, how do you challenge Vermeer's technocratic pride strictly within your October 2028 Bern rail?",
        },
    }))

    # =========================================================================
    # BEAT 138: Mon Jan 25, 2027 - 10:30 AM | Boston Public Hearing Hall | "The Falsifiability Duel"
    # LIVE COLLISION #1: trg_geneva_open_benchmark_rule (Hofstetter) x trg_provost_annex_mirror (Ostrowski).
    # PLANT NEW TRIGGER #2: trg_scaffolding_falsifiability_duel (npc_thomas_vermeer, 120h / 5-day clock)!
    # Konrad speaks strictly unpaid as cited monograph author and offers to print a correction if beaten.
    # =========================================================================
    p138 = (
        "Advancing fourteen hours and twenty minutes to 10:30 AM Monday, January twenty-fifth inside the bright oak "
        "Boston Public Hearing Hall for Day One of the Geneva-Washington Behavioral Governance Roundtable, I sit "
        "strictly behind the unpaid observer rail with my October 2028 Bern censure order resting visibly on my lap "
        "as Dr. Sabine Hofstetter presides beside Senate Majority Counsel Owen Gallagher. Watching Thomas Vermeer "
        "invoke proprietary trade-secret protection over Adaptive Retention Scaffolding until Dr. Hofstetter and "
        "Provost Ostrowski collide simultaneously onto his flank, I rise only when Dr. Hofstetter formally invites "
        "a single unpaid remark from the cited unaffiliated monograph author: telling Vermeer plainly that if his "
        "forty-eight-hour pause truly saves stressed households from panic rather than harvesting fatigue, his "
        "hypothesis is falsifiable, so submit his live 2027 portal logic to a blinded five-day counterfactual "
        "benchmark against Dorchester's zero-friction baseline right here in daylight, and if his model lowers real "
        "winter arrears honestly without hidden step-three abandonment, I will print the correction in my own monograph."
    )
    s138 = "\n".join([
        "INT. BOSTON PUBLIC HEARING HALL - MORNING",
        "",
        "Crisp winter light crosses packed oak benches. Dr. Sabine Hofstetter presides beside Owen Gallagher as Thomas Vermeer sets his sleek Rotterdam binder squarely on the witness lectern. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_public_hearing_hall",
            magnitude=50,
            changes={
                "lighting": "bright_monday_winter_sun_across_public_hearing_chamber",
                "atmosphere": "electric_transatlantic_falsifiability_showdown",
                "access_security": "open_geneva_washington_joint_roundtable_floor",
            },
            cause="Day One of the Geneva-Washington Behavioral Governance Roundtable opens in Boston",
        ),
        "",
        "THOMAS VERMEER",
        "Mr. Gallagher, Dr. Hofstetter, Adaptive Civic Systems already produced audited thirty-day Rotterdam results showing eighty-three-point-one percent winter heating protection and lower arrears than Dorchester's one-click baseline. Asking a private European engineering firm to expose proprietary behavioral-routing logic to American competitors under public benchmark banners destroys commercial trade-secret protection without helping a single household.",
        "",
        "DR. SABINE HOFSTETTER",
        "That exact trade-secret shield is why Geneva drafted its 2027 charter, Mr. Vermeer. Under my formal public-inquiry undertaking, whenever a vendor claims proprietary secrecy over citizen opt-out flows, this inquiry compels live counterfactual testing against an open zero-friction public baseline derived strictly from published audits like Dorchester seventy-nine-point-four percent and Stowe. Produce your live portal logic for blinded benchmarking, or Geneva enters an immediate presumption of coercive friction across three European ministries. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "live_counterfactual_benchmark_order_colliding_with_ostrowski_and_vermeer",
            },
            cause="Hofstetter fires the Geneva Open Baseline Standard live against Vermeer's trade-secret refusal",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "And enter this straight onto the Washington transcript too, Mr. Gallagher: speaking as Executive Chair of the Northeast Interstate Consortium, my six universities vote in five days on Adaptive's nine-hundred-thousand-dollar fellowship. Unless Mr. Vermeer places his raw click-step attrition logs beside Dr. Nora Lindholm's open audit under Dr. Hofstetter's benchmark, I will formally urge all six university presidents to reject page three's Stability Annex on the public record. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_provost_annex_mirror",
            trigger_id="trg_provost_annex_mirror",
            targets=["npc_carolyne_ostrowski"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "ostrowski_joins_hofstetter_live_demanding_raw_attrition_logs",
            },
            cause="Provost Ostrowski collides live alongside Dr. Hofstetter under the Provost's Reproducibility Mirror",
        ),
        "",
        "Silence stretches across the chamber as Konrad speaks his quiet, unpaid falsifiability challenge from behind the rail. Vermeer turns slowly toward Konrad, a flash of cool, unmistakably hooked technocratic pride lighting his expression. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_scaffolding_falsifiability_duel",
            trigger_id="trg_scaffolding_falsifiability_duel",
            targets=["npc_thomas_vermeer"],
            magnitude=75,
            changes={
                "name": "The Stability Scaffolding Falsifiability Test",
                "activation_status": "active",
                "condition": "Whenever Dr. Sabine Hofstetter or U.S. Senate Counsel Owen Gallagher challenges Thomas Vermeer's claim that Adaptive Civic Systems' Adaptive Retention Scaffolding reduces genuine accidental utility shutoffs rather than harvesting passive inertia like Page 17, Vermeer's technocratic pride compels him to submit his live 2027 European winter-portal code to an open side-by-side counterfactual A/B test against the published Dorchester 79.4% zero-friction baseline, confident his paternalistic model will outperform unnudged choice on winter arrears.",
                "exceptions": [
                    "Suspended if EU member-state ministry counsel invokes formal sovereign-procurement national-security encryption classification over the portal's backend routing layer",
                    "Strictly barred from granting Konrad Lindner any paid role, Swiss waiver, or technical testing access prior to October 2028",
                ],
                "hard_invariants": [
                    "Thomas Vermeer retains genuine paternalistic technocrat conviction and never collapses into cartoon malice or false confession",
                    "Cannot be dissolved until either the open Geneva-Washington benchmark runs live on raw attrition data or Adaptive Civic Systems formally withdraws its proprietary IP exemption claim",
                ],
                "cooldown_or_timer_hours": 120.0,
                "intensity_level": "120h_five_day_counterfactual_benchmark_duel_live",
            },
            cause="Konrad's unpaid monograph falsifiability wager hooks Thomas Vermeer's genuine technocratic pride into a five-day open counterfactual benchmark",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_thomas_vermeer",
            magnitude=50,
            changes={
                "location": "boston_public_hearing_hall",
                "emotional": "disarming_paternalistic_conviction -> fierce_hooked_technocratic_pride",
                "cognitive_beliefs": "accepts_five_day_counterfactual_benchmark_confident_adaptive_beats_dorchester",
            },
            cause="Vermeer accepts the blinded five-day benchmark to prove paternalistic stability outperforms zero-friction choice",
        ),
        "",
        "THOMAS VERMEER",
        "You will print a formal correction in On Social Gravity and Unrigged Choice if my forty-eight-hour reflective pause lowers winter arrears honestly without inflating step-three abandonment? Careful what you stake on an open tape, Mr. Lindner. Accepted, Dr. Hofstetter, Mr. Gallagher, and Provost Ostrowski. Five days, blinded counterfactual benchmark starting tonight with my Rotterdam Day-One-to-Day-Thirty aggregate attrition sandbox handed straight to Dr. Solis and Dr. Lindholm, strictly keeping Mr. Lindner behind his October 2028 rail. Let us see whether Boston's purism survives real winter math.",
        "",
        "OWEN GALLAGHER",
        "Now THAT is a hearing worth riding the Acela for. Five-day benchmark entered on the joint Senate-Geneva record, zero fee to Mr. Lindner, first sandbox handoff by six PM tonight, Day Three public readout Wednesday at eleven AM sharp. Recessed.",
    ])
    beats.append((p138, {
        "turn_metadata": {
            "beat_id": 138,
            "scene_title": "The Falsifiability Duel",
            "location_id": "loc_boston_public_hearing_hall",
            "in_world_timestamp": "2027-01-25T10:30:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 — 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "14 hours 20 minutes",
            "calendar_check": "Advances monotonically +14h 20m from Sun Jan 24 20:10Z to Mon Jan 25, 2027 10:30Z.",
            "why_cut_here": "Cuts on the electric live collision of Hofstetter and Ostrowski locking Vermeer into a 120-hour falsifiability duel before Senate Counsel Gallagher.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter, Ostrowski, and Konrad compel Vermeer out from behind trade-secret IP into a live 5-day counterfactual benchmark.",
                    "what_if_they_fail": "Vermeer wins Gallagher's Senate backing off unverified 30-day slides and six universities sign the Stability Annex.",
                    "why_now": "Day One is live on the joint Geneva-Washington record.",
                },
                "value_charge_flip": "vermeer_secrecy_shield: + -> breached_into_open_duel",
                "active_opposition_and_clock": "120-hour five-day counterfactual benchmark clock and Wednesday 11:00 AM Day Three readout.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vermeer claimed trade-secret privilege while boasting 83.1% superiority; SHOULD: Any public-welfare claim must survive blinded falsifiable testing.",
            "pressure_and_dilemma": "Konrad genuinely staked his own monograph's integrity on open proof — if Vermeer's data actually wins cleanly, Konrad prints the correction.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk's stay remains in force on Massachusetts's sub-vendor publication while the joint federal-European benchmark opens a parallel public path.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "COLLISION #1: Fires live alongside trg_provost_annex_mirror, forcing Vermeer out of trade-secret shelter.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "firing",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "COLLISION #1: Fires live beside Hofstetter threatening all six university ratification votes unless raw attrition logs open.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "active",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Newly planted via Konrad's unpaid monograph correction wager; commits Vermeer to a 120h five-day counterfactual benchmark.",
                },
            ],
            "who_knows_what": {
                "npc_thomas_vermeer": {
                    "knows": ["Hofstetter and Ostrowski locked ranks", "Konrad offered to print a correction if beaten", "Day-1-to-Day-30 sandbox goes to Rachel and Nora tonight"],
                    "falsely_believes": ["His Day-1-to-Day-30 Rotterdam data will defeat Dorchester cleanly without exposing Day-45 deferred billing"],
                    "hides": ["The deferred municipal fee trigger waiting past Day 30"],
                    "must_not_know": ["How fast Rachel Solis and Dr. Nora Lindholm can spot residual variance anomalies overnight"],
                    "nested_tom": ["Vermeer believes Konrad just walked into a trap of his own empirical fairness"],
                },
                "npc_owen_gallagher": {
                    "knows": ["Both sides accepted a five-day blinded counterfactual benchmark cleanly", "Konrad honored Bern's unpaid rail completely"],
                    "falsely_believes": ["Five days of clean benchmarking will settle Washington's policy question smoothly"],
                    "hides": ["Genuine excitement seeing real empirical accountability in a hearing room"],
                    "must_not_know": ["That K Street trade lawyers are already drafting Section 408 preemption behind his back for Wednesday"],
                    "nested_tom": ["Gallagher believes Vermeer's immediate acceptance proves confidence"],
                },
            },
            "cause_and_effect": "Because Hofstetter and Ostrowski collide live against Vermeer's trade-secret shield and Konrad offers an unpaid monograph correction wager, Vermeer locks into a 120-hour blinded counterfactual benchmark.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Storms out of the chamber refusing any data handoff.",
                    "original_chosen_reaction": "Takes Konrad's monograph correction wager eagerly on technocratic pride, uploading his Day 1–30 sandbox confident his numbers will beat Dorchester.",
                    "new_light_reframe": "Shows a truly intelligent, proud rival whose blind spot is mistaking a 30-day window for genuine human flourishing.",
                    "voice_fingerprint_check": "Cool, precise, self-assured Brussels technocrat cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Pure scholarly flow; zero desire to rig the test, complete willingness to own truth wherever it lands.",
                    "whole_life_pressure": "Keeping strict unpaid physical distance from Rachel's benchmark sandbox tonight.",
                    "sensory_perceptions": {"sight": "Vermeer's chin lifting in bright chamber sun", "hearing": "Gallagher's brisk gavel", "touch_and_kinesthetics": "Bern censure order flat across knees", "smell": "Oak varnish and wool", "taste": "Clean air"},
                    "triggered_memories": ["Beat 35 signing Bern's sworn filing with zero safety net"],
                    "emotions": {"surface_emotion": "austere unhurried calm", "hidden_underlying_emotion": "electric respect for an honest test"},
                    "needs": ["Let Rachel and Nora audit the sandbox cleanly tonight while staying on his side of Bern's wall"],
                    "intentions": "Return to Cambridge with Miriam tonight and wait for Tuesday morning's math.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Newly active trg_scaffolding_falsifiability_duel hooking his technocratic pride.",
                    "whole_life_pressure": "Dutch ministry deputy expects him to protect backend tax-offset routing.",
                    "sensory_perceptions": {"sight": "Reporters scribbling Konrad's monograph correction pledge", "hearing": "Ostrowski holding six university votes over his head", "touch_and_kinesthetics": "Smooth oak lectern rim", "smell": "Warm hearing-room air", "taste": "Mint pastille"},
                    "triggered_memories": ["Winning Rotterdam's municipal pilot review in 2025"],
                    "emotions": {"surface_emotion": "urbane confident relish", "hidden_underlying_emotion": "sharp determination to humble Boston's purists"},
                    "needs": ["Win the Day 1–30 benchmark cleanly without opening Day 31–60 backend routing"],
                    "intentions": "Transmit Rotterdam's Day 1–30 sandbox to Rachel and Nora by 6:00 PM.",
                    "internal_monologue": "Wait until Dr. Solis runs our thirty-day table tonight. Eighty-three-point-one percent holds clean, and Konrad Lindner prints my footnote in his own book.",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard operating cleanly in public view.",
                    "whole_life_pressure": "Brussels committee expects Day Three preliminary findings Wednesday evening.",
                    "sensory_perceptions": {"sight": "Gallagher nodding briskly beside her", "hearing": "Vermeer agreeing on the live tape", "touch_and_kinesthetics": "Cool brass gavel", "smell": "Paper and winter wool", "taste": "Clean water"},
                    "triggered_memories": ["Beat 126 setting her public undertaking on Montpelier's recorded bridge"],
                    "emotions": {"surface_emotion": "austere judicial satisfaction", "hidden_underlying_emotion": "quiet admiration for Konrad's strict compliance"},
                    "needs": ["Keep the five-day benchmark legally airtight before Brussels ministries interfere"],
                    "intentions": "Enter the formal Day One benchmark protocol and wait for Wednesday 11:00 AM.",
                    "internal_monologue": "Notice Vermeer specifically said Day-One-to-Day-Thirty sandbox. Dr. Solis and Dr. Lindholm will spot whatever sits past Day Thirty before Wednesday.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "trg_provost_annex_mirror driving fearless institutional clarity.",
                    "whole_life_pressure": "Four university presidents texting her furiously the instant she finished speaking.",
                    "sensory_perceptions": {"sight": "Vermeer locking onto her academic bench", "hearing": "Gallagher entering the five-day record", "touch_and_kinesthetics": "Phone vibrating in wool pocket", "smell": "Oak and coffee", "taste": "Dry relief"},
                    "triggered_memories": ["Promising herself Saturday morning she would not repeat Basel 2021"],
                    "emotions": {"surface_emotion": "composed provost authority", "hidden_underlying_emotion": "quiet exhilaration standing on solid scholarly ground"},
                    "needs": ["Hold her university presidents steady until Wednesday's 11:00 AM readout"],
                    "intentions": "Brief Amherst and wait for Dr. Solis's preliminary residual check.",
                    "internal_monologue": "Four presidents are going to call me reckless in ten minutes, yet Thomas Vermeer just agreed to put real numbers on a table. That is what a provost is for.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Civic archive instinct checking Washington and university trustee overlaps from Montpelier.",
                    "whole_life_pressure": "Clearing snow off the Montpelier reading room steps before noon patrons arrive.",
                    "sensory_perceptions": {"sight": "Public Senate Commerce lobbying disclosures on Montpelier terminal", "hearing": "Radiator clanking", "touch_and_kinesthetics": "Cold reading glasses", "smell": "Cedar and dry ink", "taste": "Ginger tea"},
                    "triggered_memories": ["Uncovering Massachusetts 2025 Appendix D in Beat 77"],
                    "emotions": {"surface_emotion": "dry methodical curiosity", "hidden_underlying_emotion": "rising alarm at K Street lobbying entries"},
                    "needs": ["Trace which New England university presidents are getting calls from Washington utility lobbyists"],
                    "intentions": "Cross-check K Street civic-AI grant disclosures before calling Boston tomorrow.",
                    "internal_monologue": "Funny how the same Washington trade firm funding Adaptive's Boston stay just booked meetings with two New England university presidents on the Consortium board.",
                    "offscreen_activity": "Uncovers federal civic-AI infrastructure lobbying calls targeting two university presidents on Provost Ostrowski's Consortium board from Montpelier's public terminal.",
                },
            ],
        },
        "screenplay_beat": {"script": s138},
        "player_handoff": {
            "active_dilemma": "Thomas Vermeer accepted the five-day counterfactual benchmark and hands his Day 1–30 sandbox to Rachel and Nora at 6:00 PM.",
            "prompt": "While Rachel and Nora audit Vermeer's sandbox overnight strictly across your Bern compliance wall, how do you spend the quiet Monday evening in Cambridge with Miriam?",
        },
    }))

    # =========================================================================
    # BEAT 139: Mon Jan 25, 2027 - 10:15 PM | Cambridge Guesthouse Room | "Unrigged Ground"
    # Consensual Adult Intimacy Sequence #2 (50% non-graphic soft-erotic literary prose).
    # Trigger-free Miriam (25) and Konrad in their snow-quiet Cambridge brick guesthouse room
    # while Rachel & Nora audit Vermeer's sandbox overnight. Zero banned tics, zero graphic porn.
    # =========================================================================
    p139 = (
        "Advancing eleven hours and forty-five minutes to 10:15 PM Monday inside our quiet top-floor Cambridge "
        "guesthouse room as soft winter snow settles against the brick-framed dormer while Rachel Solis and Dr. Nora "
        "Lindholm audit Thomas Vermeer's Day-One-to-Day-Thirty Rotterdam sandbox strictly on their side of my October "
        "2028 compliance wall, I close my fountain pen over my printed preprint and set Beat Sixteen's creased white "
        "index card face-up beside the shaded amber lamp. Telling Miriam honestly that I meant every syllable of my "
        "correction pledge if Vermeer's model actually beats Dorchester fairly, I let go of Boston's whole clock when "
        "she sets her warm tea down and crosses the rug into my reach."
    )
    s139 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Snow ghosts past narrow dormer glass. Amber lamplight warms Beat Sixteen's card beside Konrad's preprint as Miriam sets her cup aside and steps into his arms. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "warm_amber_dormer_lamplight_against_january_snow",
                "atmosphere": "deeply_grounded_unhurried_adult_intimacy_between_hearing_days",
            },
            cause="Konrad and Miriam share a quiet snowbound Monday night in Cambridge while Vermeer's sandbox runs",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "austere_unhurried_calm -> unarmored_present_tenderness",
            },
            cause="Konrad sets aside both Boston's benchmark and Vermeer's wager completely to meet Miriam",
        ),
        "",
        "MIRIAM",
        "You know why Owen Gallagher actually leaned forward at ten-thirty today, Konrad? Not because Dr. Hofstetter quoted European law, and not even because Carolyne Ostrowski held six universities over Vermeer's head. It was because you stood behind that rail unpaid and offered to print a correction in your own book if his data beats ours fairly. Nobody who chases control ever risks being proved wrong in daylight.",
        "Now stop thinking about Rotterdam for nine hours and look straight at me instead. Come closer to the bed lamp and let me undo these dark wool buttons myself. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "razor_ethnographic_insight -> warm_unguarded_sensual_closeness",
                "physiological": "flushed_unhurried_warmth_under_amber_lamp",
            },
            cause="Trigger-free Miriam draws Konrad into slow, mutual adult intimacy free of armor or scorekeeping",
        ),
        "",
        "Her warm hands slide inside his open collar as she lifts her mouth smoothly to his.",
        "",
        "MIRIAM",
        "Mmm... yes, kiss me slow like that, letting your lips linger warm across mine before you move down along my jaw and the quiet curve of my neck. Feel how warm your hands feel gliding smoothly under my palms along my waist and hip? No stoic glass wall between us tonight, Konrad, no reporters outside in the hall, only winter snow on the brick sill and your breath steady right beside my ear.",
        "Trace your mouth slowly right below my collarbone again... yes, right there, unhurried while my fingers weave softly into the hair at your nape. Pull me down onto the heavy wool quilt beside you so skin settles flush against warm skin.",
        "",
        "Wool folds over the cedar chair as lamplight holds their closeness beside snowy glass.",
        "",
        "MIRIAM",
        "Stay right here over me, Konrad, warm palms holding the small of my back while your lips find mine again without rushing one second of the dark. Look how effortless it feels to belong completely to a room where neither of us is keeping score or guarding a flank. Tomorrow morning Rachel and Nora bring whatever truth sits inside Thomas Vermeer's sandbox, and we meet it with clear eyes together. Tonight just kiss me slowly, hold me close against your chest, and let the whole city sleep outside until dawn.",
    ])
    beats.append((p139, {
        "turn_metadata": {
            "beat_id": 139,
            "scene_title": "Unrigged Ground",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-01-25T22:15:00Z",
            "in_world_day_label": "Monday, Jan 25, 2027 — 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 45 minutes",
            "calendar_check": "Advances monotonically +11h 45m on Mon Jan 25, 2027 to 22:15Z.",
            "why_cut_here": "Provides an earned human contrast breath and soft-erotic emotional parity directly before Beat 140's crisp fade-to-black into Tuesday's Day-45 bombshell.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad meet each other completely unarmored while the blinded Rotterdam benchmark runs overnight.",
                    "what_if_they_fail": "They slip back into guarded tactical isolation under transatlantic pressure.",
                    "why_now": "Tuesday morning at 7:20 AM brings Rachel and Nora's overnight benchmark results.",
                },
                "value_charge_flip": "day_one_adrenaline: high -> deeply_anchored_parity",
                "active_opposition_and_clock": "Overnight Rotterdam benchmark audit and Tuesday's Suffolk stay ruling.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Vermeer's paternalism challenges their entire life philosophy; SHOULD: Real scholarly courage and mutual love stay unrigged even when outcomes are uncertain.",
            "pressure_and_dilemma": "They have genuinely put their thesis at risk in open daylight; morning will bring whatever the math actually proves.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "suppressed_by_context",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire awaits tomorrow's Suffolk stay ruling while Rachel audits Vermeer's sandbox.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Benchmark Day 1 data delivered at 6:00 PM; formal Day 3 readout set for Wednesday 11:00 AM.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Ostrowski holds off four impatient university presidents awaiting Tuesday's sandbox check.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "firing",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "120h counterfactual benchmark actively running overnight on Vermeer's Rotterdam Day 1–30 sandbox.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She is 100% trigger-free", "Konrad genuinely meant his monograph correction pledge", "Rachel and Nora are auditing Vermeer's Day 1–30 sandbox tonight"],
                    "falsely_believes": ["Tuesday morning will bring a straightforward verdict on Vermeer's numbers"],
                    "hides": ["Deep serene tenderness feeling Konrad wholly unafraid of honest truth"],
                    "must_not_know": ["That Rachel and Nora are uncovering the Day-45 deferred billing horizon right now"],
                    "nested_tom": ["Miriam believes Konrad's willingness to be proved wrong is the clearest proof he left Zurich's control mindset behind"],
                },
            },
            "cause_and_effect": "Because Konrad staked his own monograph cleanly on falsifiable truth while honoring Bern's compliance wall, he and Miriam share an unhurried, unarmored night before Tuesday morning's overnight audit readout.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Repeats generic devotion lines disconnected from today's hearing.",
                    "original_chosen_reaction": "Pinpoints why Konrad's unpaid correction pledge moved Senate Counsel Gallagher and transitions seamlessly into warm, unhurried literary sensuality.",
                    "new_light_reframe": "Fuses scholarly integrity and chosen adult intimacy into one coherent thematic pulse.",
                    "voice_fingerprint_check": "Warm, lucid, completely unconditioned Miriam voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete release of control armor; authentic flow and belonging.",
                    "whole_life_pressure": "Early morning coffee before Tuesday's 7:20 AM readout.",
                    "sensory_perceptions": {"sight": "Golden lamplight across cedar and snow-dusted glass", "hearing": "Soft steady breath and hushed street outside", "touch_and_kinesthetics": "Miriam's warm palms along his chest and back", "smell": "Clean wool and winter air", "taste": "Warm kiss"},
                    "triggered_memories": ["Beat 91 inside this exact brick Cambridge guesthouse before Boston's oath"],
                    "emotions": {"surface_emotion": "deep calm tenderness", "hidden_underlying_emotion": "unshakable peace in chosen parity"},
                    "needs": ["Hold Miriam unhurriedly through the snowbound night"],
                    "intentions": "Meet her closeness completely without checking a single clock.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; pure unhurried mutual desire.",
                    "whole_life_pressure": "None intruding; Boston hearing resumes Wednesday.",
                    "sensory_perceptions": {"sight": "Beat 16's creased white card beside amber lamp", "hearing": "Konrad's calm breath beside her ear", "touch_and_kinesthetics": "Warm lips tracing below her collarbone and hands steady on her waist", "smell": "Warm cotton and snow air", "taste": "Warm mouth"},
                    "triggered_memories": ["Beat 16's granite bench promise still alive months later"],
                    "emotions": {"surface_emotion": "radiant warm desire", "hidden_underlying_emotion": "deep pride in the man beside her"},
                    "needs": ["Unhurried closeness before Tuesday's numbers hit"],
                    "intentions": "Keep Konrad close beside her until dawn.",
                    "internal_monologue": "Offering to print a correction in his own book if Vermeer wins cleanly. There is not one gram of Zurich left in this room tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Pure quantitative craft focus spotting an impossible discontinuity at Day 30.",
                    "whole_life_pressure": "Running on midnight black coffee inside Massachusetts's modest Audit Board office beside Nora.",
                    "sensory_perceptions": {"sight": "Green regression residuals jumping sharply on Day 29–30", "hearing": "Nora gasping softly over the deferred-tier billing column", "touch_and_kinesthetics": "Cold office mouse", "smell": "Stale office roast", "taste": "Bitter espresso"},
                    "triggered_memories": ["Spotting k=0.142 in Beacon Grid's Q3 table"],
                    "emotions": {"surface_emotion": "electric forensic focus", "hidden_underlying_emotion": "fierce vindication"},
                    "needs": ["Verify the Day-45 deferred repayment tier twice before waking Miriam and Konrad at 7:20 AM"],
                    "intentions": "Print clean zero-PII proof of Vermeer's Day-45 billing cliff.",
                    "internal_monologue": "Look at that deferred-tier flag on non-responders after forty-eight hours. Eighty-three-point-one percent on Day Thirty only looks clean because the late fees explode on Day Forty-Five.",
                    "offscreen_activity": "Works overnight beside Dr. Nora Lindholm uncovering Adaptive's hidden Day-45 deferred municipal repayment tier inside Rotterdam's residual variance.",
                },
            ],
        },
        "screenplay_beat": {"script": s139},
        "player_handoff": {
            "active_dilemma": "Monday night settles warm over Cambridge while Rachel Solis and Dr. Nora Lindholm finish auditing Thomas Vermeer's Rotterdam sandbox.",
            "prompt": "How do you cut cleanly across the overnight fade-to-black into Tuesday morning's readout?",
        },
    }))

    # =========================================================================
    # BEAT 140: Tue Jan 26, 2027 - 7:20 AM | Cambridge Guesthouse Parlor | "The Rotterdam Denominator"
    # Crisp HBO FADE TO BLACK. (+9h 05m overnight skip) into icy Tuesday morning reckoning!
    # Rachel & Nora crack Vermeer's hidden mechanism: the 48-hour reflective pause reroutes
    # non-responders into a deferred municipal repayment tier whose fees trigger on Day 45!
    # Double blow from Claire: Suffolk extended Adaptive's stay 7 more days + Senate Section 408 leak.
    # =========================================================================
    p140 = (
        "Cutting cleanly across a nine-hour-and-five-minute overnight fade-to-black into frost-sharp Tuesday morning "
        "at 7:20 AM, January twenty-sixth inside the brick Cambridge guesthouse parlor, I pour fresh Briggs dark "
        "Sumatran coffee beside Miriam in her wool cardigan and open the parlor door immediately as Rachel Solis "
        "and Dr. Nora Lindholm stride in straight off an all-night audit run holding two green-striped residual plots. "
        "Keeping my hands off their Audit Board spreadsheets cleanly to honor Bern's October 2028 line while listening "
        "to how Rotterdam's eighty-three-point-one percent actually works, I go stone-still when Rachel puts Claire "
        "Hargrove's urgent seven-o'clock Suffolk and Washington wire onto speaker."
    )
    s140 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Sharp Tuesday sun glints across icy red brick roofs. Rachel Solis and Dr. Nora Lindholm spread two green-striped residual sheets across the oak parlor table beside dark Sumatran coffee as Konrad steps neatly two paces back. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "sharp_icy_tuesday_dawn_across_parlor_oak",
                "atmosphere": "forensic_breakthrough_colliding_with_suffolk_and_washington_escalation",
            },
            cause="Crisp overnight fade-to-black cuts straight into Tuesday morning's Day-45 breakthrough and legal warning",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "unarmored_present_tenderness -> razor_forensic_alertness",
                "knowledge_gained": "adaptive_48h_pause_routes_non_responders_into_day_45_deferred_municipal_fee_tier",
            },
            cause="Konrad learns how Vermeer's 48-hour pause artificially depresses 30-day arrears while triggering Day-45 fees",
        ),
        "",
        "RACHEL SOLIS",
        "Stay cleanly on your side of the coffee tray, Konrad, and thank goodness we did not walk in assuming Thomas Vermeer lied about Day Thirty. On Day Thirty, his Rotterdam summary genuinely reads eighty-three-point-one percent retention with lower arrears than Dorchester. Here is why Nora and I did not sleep a wink: check the state-transition code inside his forty-eight-hour reflective pause.",
        "Whenever a stressed household clicks opt-out and fails to complete Vermeer's second confirmation forty-eight hours later, Adaptive does NOT merely keep their rebate running cleanly. It silently shunts their account into a 'Deferred Stability Reconciliation Tier' that freezes billing notices for thirty days and then drops accumulated administrative arrears and tariff adjustments squarely onto their meter on Day Forty-Five, fifteen days AFTER the ministry's thirty-day reporting clock closes! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_day45_residual_audit",
            magnitude=75,
            changes={
                "ownership_possession": "npc_rachel_solis_and_npc_nora_verified_overnight",
                "spatial_location": "cambridge_guesthouse_parlor_table",
                "functional_or_digital_state": "proves_adaptive_48h_pause_reroutes_non_responders_into_day_45_deferred_repayment_fees_after_day_30_report",
            },
            cause="Rachel and Nora crack the exact Day-45 deferred billing horizon hiding inside Vermeer's 83.1% metric",
        ),
        "",
        "NORA",
        "Brilliant, legal, polite European accounting, Miriam: zero forged timestamps, zero Page Seventeen click walls, just a forty-five-day horizon that makes thirty-day government dashboards look like a miracle while low-income households eat surprise bills in mid-February. Now listen to what Claire Hargrove just sent us at seven-oh-five before we celebrate one second too soon. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "bristling_impatient_urgency -> icy_triumphant_lucidity",
            },
            cause="Nora confirms the mathematical mechanism behind Vermeer's Day-30 dashboard illusion",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Good morning, everyone, and brilliant catch on Day Forty-Five, Rachel and Nora, because we are about to need every decimal of it. Two hits just landed before seven AM. First, Suffolk's administrative duty judge granted Adaptive's Boston lawyers a seven-day continuance on their charitable-trust stay citing interstate comity, keeping Beacon Hill's sub-vendor tables frozen past Provost Ostrowski's weekend ballot.",
        "Second, a Washington committee staffer just leaked me the latest overnight Senate Commerce markup draft: utility trade lobbyists slipped a brand-new Section Four-Oh-Eight Federal Civic-Interface Preemption rider straight into Owen Gallagher's packet. If Section Four-Oh-Eight passes next week, federal law strips Massachusetts's Open Civic Utility Audit Board of all statutory power to audit interstate utility portals. Come down to our Boston audit office at one-forty-five sharp; Konrad stays outside the glass door, and we plan Wednesday's eleven AM floor strike before Brussels locks the door. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "boston_audit_board_office_over_speaker",
                "emotional": "clipped_defensive_resolve -> taut_existential_urgency",
                "knowledge_gained": "suffolk_extended_adaptive_stay_seven_days_and_section_408_preemption_leaked_in_senate_draft",
            },
            cause="Claire faces both a 7-day Suffolk stay continuance and an existential Section 408 Senate preemption threat",
        ),
        "",
        "MIRIAM",
        "Day Forty-Five arrears buried past a thirty-day dashboard, a seven-day Suffolk continuance, and a Washington rider aimed straight at Claire and Rachel's board. Drink your coffee fast, Rachel; one-forty-five in Boston, and tomorrow at eleven AM we ask Thomas Vermeer what happens to Rotterdam families on Day Forty-Five. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "warm_unguarded_sensual_closeness -> razor_daylight_focus",
            },
            cause="Trigger-free Miriam moves cleanly from winter warmth into Tuesday's two-front battle",
        ),
    ])
    beats.append((p140, {
        "turn_metadata": {
            "beat_id": 140,
            "scene_title": "The Rotterdam Denominator",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-01-26T07:20:00Z",
            "in_world_day_label": "Tuesday, Jan 26, 2027 — 7:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 5 minutes",
            "calendar_check": "Advances monotonically +9h 05m across overnight fade-to-black from Mon Jan 25 22:15Z to Tue Jan 26, 2027 07:20Z.",
            "why_cut_here": "Delivers the twin bombshell: cracking Vermeer's Day-45 deferred-fee horizon while Suffolk extends the stay and Section 408 threatens Claire's entire Audit Board.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Rachel and Nora expose Vermeer's Day-45 deferred billing trick while Claire fights to keep Massachusetts's Audit Board alive against Section 408.",
                    "what_if_they_fail": "Section 408 erases Claire and Rachel's board and six universities ratify the $900k annex blind.",
                    "why_now": "Suffolk just extended Adaptive's stay past Ostrowski's ballot and Wednesday 11:00 AM is the formal Day Three readout.",
                },
                "value_charge_flip": "breakthrough: + -> doubly_cornered",
                "active_opposition_and_clock": "Suffolk 7-day stay continuance, K Street Section 408 preemption rider, and Wednesday 11:00 AM Day Three readout.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Adaptive's 83.1% Day-30 triumph is an accounting mirage hiding Day-45 deferred fees, yet legal stays and federal preemption are closing in; SHOULD: Real Day-45 consumer costs must hit Wednesday's public floor.",
            "pressure_and_dilemma": "Even with Day-45 residual proof, Adaptive's Suffolk stay blocks Beacon Hill records and Washington's Section 408 threatens Claire's statutory jurisdiction.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "blocked_by_exception",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk's 7-day administrative continuance keeps Beacon Hill's sub-vendor tables legally stayed past Ostrowski's weekend vote.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Armed with Rachel and Nora's Day-45 residual discovery ahead of Wednesday's 11:00 AM formal readout.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Day-45 deferred-fee proof gives Ostrowski devastating grounds to confront Vermeer tomorrow.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "firing",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer's own Day 1–30 sandbox handoff inadvertently revealed the Deferred Stability Reconciliation state-transition code.",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": ["Adaptive shunts 48h non-responders into a Day-45 deferred repayment tier", "Suffolk extended the stay 7 days", "Section 408 threatens Massachusetts's Audit Board"],
                    "falsely_believes": ["Exposing Day 45 tomorrow will force Vermeer to release Day 31–60 logs cleanly"],
                    "hides": ["Exhaustion from zero sleep paired with fierce relief that Dorchester's honest 79.5% holds"],
                    "must_not_know": ["That Dutch-Belgian ministries can classify Day 31–60 routing under EU Article 14"],
                    "nested_tom": ["Rachel believes Gallagher cannot ignore a hidden Day-45 deferred fee once put on a whiteboard"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Suffolk extended Adaptive's stay 7 days", "Section 408 leaked in Senate draft", "Rachel cracked the Day-45 deferred tier"],
                    "falsely_believes": ["The Day-45 discovery will deter K Street from pushing Section 408"],
                    "hides": ["Cold dread at seeing her post-Meridian public mission targeted by Congress"],
                    "must_not_know": ["That Washington lobbyists are simultaneously pressuring two Consortium university presidents"],
                    "nested_tom": ["Claire believes Massachusetts's deferred-fee disclosure statute still gives her jurisdiction outside the Suffolk stay"],
                },
            },
            "cause_and_effect": "Because Rachel and Nora audited Vermeer's Day 1–30 sandbox overnight, they expose the hidden Day-45 deferred-fee horizon right as Suffolk extends the stay and Section 408 threatens Massachusetts's Audit Board.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Announces Vermeer faked all his numbers like Martin Lindqvist.",
                    "original_chosen_reaction": "Explicitly confirms Vermeer's Day-30 metric is mathematically genuine, then reveals the subtle, completely legal Day-45 deferred-tier billing cliff hiding past the reporting horizon.",
                    "new_light_reframe": "Makes Season 3's institutional antagonist hauntingly realistic — modern policy capture works through reporting horizons, not sloppy forgery.",
                    "voice_fingerprint_check": "Surgical, understated quantitative precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition of how sophisticated institutional gravity has become: zero forgery, pure reporting-horizon engineering.",
                    "whole_life_pressure": "Keeping strict physical distance outside Claire's Boston Audit Board glass door at 1:45 PM.",
                    "sensory_perceptions": {"sight": "Green-striped residual plots beside dark Sumatran mugs", "hearing": "Claire's taut voice over speaker", "touch_and_kinesthetics": "Warm ceramic mug", "smell": "Briggs dark Sumatran", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 87 watching Rachel dissect David Chen's subscript I-sub-three"],
                    "emotions": {"surface_emotion": "razor calm focus", "hidden_underlying_emotion": "deep admiration for Rachel and Nora's craft"},
                    "needs": ["Prepare for Wednesday 11:00 AM while guarding Bern's compliance wall completely"],
                    "intentions": "Join Miriam, Rachel, and Nora heading to Boston's Audit Board office at 1:45 PM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Wired post-all-nighter craft triumph tempered by Section 408 alarm.",
                    "whole_life_pressure": "Zero sleep since Monday morning; needs coffee and a shower before 1:45 PM.",
                    "sensory_perceptions": {"sight": "Steaming Briggs coffee beside her spreadsheets", "hearing": "Claire mentioning Section 408", "touch_and_kinesthetics": "Chilled fingers warming", "smell": "Dark coffee and winter wool", "taste": "Hot roast"},
                    "triggered_memories": ["Beat 121 accepting a public salary to build honest standards"],
                    "emotions": {"surface_emotion": "sharp exhausted triumph", "hidden_underlying_emotion": "protective fury over Massachusetts's Audit Board"},
                    "needs": ["Put the Day-45 horizon straight into Wednesday's hearing room"],
                    "intentions": "Format clean public charts for Claire's 1:45 PM briefing.",
                    "internal_monologue": "Zero forged timestamps, just a forty-five-day cliff sitting fifteen days past the ministry report. Let Thomas Vermeer explain that to Senate Counsel Gallagher tomorrow.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Razor economist vindication discovering a true reporting-horizon distortion.",
                    "whole_life_pressure": "Running on four hours of chair naps at the Audit Board suite.",
                    "sensory_perceptions": {"sight": "Highlighted state-transition block", "hearing": "Miriam naming mid-February surprise bills", "touch_and_kinesthetics": "Warm coffee mug", "smell": "Sumatran roast", "taste": "Bitter black coffee"},
                    "triggered_memories": ["Beat 63 swearing to audit every hidden denominator in daylight"],
                    "emotions": {"surface_emotion": "icy crystalline clarity", "hidden_underlying_emotion": "fierce eagerness for Wednesday 11:00 AM"},
                    "needs": ["Cross-check Day 45 against Massachusetts deferred-fee disclosure law"],
                    "intentions": "Brief Claire and Prof. Gert at 1:45 PM.",
                    "internal_monologue": "This is ten times smarter than Martin Lindqvist's Page Seventeen, which is why cracking it before Wednesday feels twice as sharp.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; swift shift from private tenderness into fierce civic focus.",
                    "whole_life_pressure": "Packing warm gloves for walking down to Boston's modest state audit office.",
                    "sensory_perceptions": {"sight": "Rachel's tired eyes brightening over coffee", "hearing": "Claire naming Section 408 preemption", "touch_and_kinesthetics": "Warm wool cardigan", "smell": "Dark Sumatran", "taste": "Warm coffee"},
                    "triggered_memories": ["Beat 102 getting early-morning warning calls in this exact parlor"],
                    "emotions": {"surface_emotion": "clear steady focus", "hidden_underlying_emotion": "fierce solidarity with Claire and Rachel"},
                    "needs": ["Translate Day 45 into plain human terms for Wednesday's floor"],
                    "intentions": "Stand beside Nora, Rachel, and Claire at 1:45 PM.",
                    "internal_monologue": "A forty-eight-hour reflective pause that quietly drops surprise deferred bills onto seniors in mid-February. Wait until Owen Gallagher hears what happens on Day Forty-Five.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Technocratic prudence activating European diplomatic contingency insurance.",
                    "whole_life_pressure": "Dutch Energy Ministry counsel reviewing Boston's Day One transcript.",
                    "sensory_perceptions": {"sight": "Encrypted Brussels legal dispatch on tablet", "hearing": "Back Bay winter wind", "touch_and_kinesthetics": "Warm espresso saucer", "smell": "Hotel pastry", "taste": "Clean espresso"},
                    "triggered_memories": ["Dutch ministry insisting municipal tax-offset routing never enter American public hearings"],
                    "emotions": {"surface_emotion": "serene strategic vigilance", "hidden_underlying_emotion": "quiet calculation preparing for Day-45 scrutiny"},
                    "needs": ["Ensure Day 31–60 municipal tax-offset pipelines remain shielded if Rachel spots the state-transition flag"],
                    "intentions": "Notify Dutch-Belgian Ministry Infrastructure Directorate to review EU Article 14 encryption scope ahead of Wednesday.",
                    "internal_monologue": "Dr. Solis is thorough; she may spot the deferred-tier flag inside the Day-30 schema before Wednesday. Best make sure The Hague has Article Fourteen ready just in case.",
                    "offscreen_activity": "Alerts Dutch-Belgian ministry counsel to prepare formal EU Article 14 Sovereign-Infrastructure Encryption scope covering Day 31–60 municipal tax-offset pipelines.",
                },
            ],
        },
        "screenplay_beat": {"script": s140},
        "player_handoff": {
            "active_dilemma": "Rachel and Nora exposed Adaptive's Day-45 deferred-fee horizon right as Suffolk extended the stay and K Street leaked Section 408 preemption.",
            "prompt": "How do you coordinate Wednesday's Day-45 floor strike from outside Claire's Boston Audit Board glass door at 1:45 PM?",
        },
    }))

    return beats


def build_beats_141_to_144() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 141-144 (Episode 4: The Preemption Trap & The Sovereign Lock)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 141: Tue Jan 26, 2027 - 1:45 PM | MA Open Civic Utility Audit Board Office | "The Forty-Five-Day Horizon"
    # Grounded contrast: Claire & Rachel's modest fluorescent-lit state office (no Back Bay luxury!).
    # Konrad stays strictly outside the open frosted-glass hallway door honoring Beat 107 & Bern Oct 2028.
    # Claire spots her lawful state deferred-fee disclosure avenue; Prof. Gert reveals K Street lobbying
    # calls targeting two university presidents on Provost Ostrowski's Consortium board.
    # =========================================================================
    p141 = (
        "Advancing six hours and twenty-five minutes to 1:45 PM Tuesday inside the modest, fluorescent-lit corridor "
        "outside Massachusetts's brand-new Open Civic Utility Audit Board suite on State Street, I leave my winter coat "
        "buttoned and take a plain wooden chair two feet outside the open frosted-glass threshold so Bern's October "
        "2028 utility-consulting rail remains completely uncrossed while Claire Hargrove, Rachel Solis, Dr. Nora "
        "Lindholm, and Miriam spread the Day-Forty-Five deferred-fee charts across metal state desks with Prof. Gert "
        "dialed in from Montpelier's public reading room. Saying nothing about Massachusetts tariff enforcement, I "
        "listen closely as Claire identifies the exact statutory gap outside Suffolk's stay and Prof. Gert reads what "
        "he just pulled off public federal lobbying disclosures."
    )
    s141 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - AFTERNOON",
        "",
        "Fluorescent strips buzz over gray steel filing cabinets and scuffed linoleum, a stark world away from Meridian's old Back Bay glass. Konrad sits plainly outside the open frosted hallway door beside his closed preprint while Claire Hargrove spreads Rachel's Day-45 residual charts beside the humming speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_audit_board_office",
            magnitude=50,
            changes={
                "lighting": "flat_fluorescent_office_glare_over_gray_state_steel_desks",
                "atmosphere": "scrappy_public_salary_war_room_facing_federal_preemption",
                "access_security": "public_massachusetts_state_audit_suite_konrad_outside_glass_threshold",
            },
            cause="Coalition convenes inside Claire and Rachel's modest Massachusetts public-salary audit office",
        ),
        "",
        "CLAIRE HARGROVE",
        "Welcome to the glamorous side of public service, everyone: zero Back Bay marble, one stubborn radiator, and a sixth of my old salary, and I still would not trade it back. Now read the narrow scope of Suffolk's seven-day stay continuance. Judge Morales's colleague stayed Beacon Hill's philanthropic sub-vendor tables strictly on charitable-trust comity. That stay does NOT bar Massachusetts's Open Audit Board from putting Dr. Solis's Day-Forty-Five deferred-fee discovery straight onto tomorrow's public Geneva-Washington record under state utility billing-disclosure law.",
        "Because look at Tobias's First Circuit citation from Sunday night: federal courts protect state transparency audits whenever a vendor conceals a material consumer fee horizon. Tomorrow at eleven AM, Owen Gallagher hears what Adaptive's forty-eight-hour pause actually bills low-income renters on Day Forty-Five. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "location": "ma_audit_board_office",
                "emotional": "taut_existential_urgency -> sharp_statutory_counterattack",
            },
            cause="Claire identifies Massachusetts's deferred-fee disclosure jurisdiction wholly outside Suffolk's charitable-trust stay",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Hold onto your radiator, Claire, because Washington is not waiting patiently for eleven o'clock tomorrow. I spent my zero-dollar morning pulling public federal lobbying disclosures off Montpelier's reading-room terminal. The same K Street utility trade alliance that drafted your leaked Section Four-Oh-Eight preemption rider booked private afternoon calls yesterday with two university presidents sitting on Carolyne Ostrowski's six-campus Consortium board.",
        "Read their pitch between the lines: they warned both presidents that if the Northeast Consortium embarrasses Adaptive Civic Systems over page three's Stability Annex, those two campuses could lose priority standing on next month's federal civic-AI infrastructure grants. Carolyne Ostrowski is about to get blindsided from behind her own presidents' table. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "location": "montpelier_reading_room_over_speaker",
                "knowledge_gained": "k_street_utility_lobbyists_warned_two_consortium_presidents_about_federal_civic_ai_grants",
            },
            cause="Prof. Gert exposes Washington lobbying pressure targeting two university presidents on Ostrowski's board",
        ),
        "",
        "NORA",
        "Of course they went straight over Provost Ostrowski's head to the university presidents. You do not win academic politics by arguing math with a provost; you wave federal infrastructure money in front of trustees right before a February budget freeze. Tell me we are warning Carolyne Ostrowski before eleven AM tomorrow so she walks into that chamber with her eyes wide open.",
        "",
        "RACHEL SOLIS",
        "Already texting Carolyne's Amherst office for a ten-minute coffee at ten-fifteen tomorrow morning, Nora, and I am bringing both the Day-Forty-Five state-transition schema and Dorchester's clean January seventy-nine-point-five percent zero-deferred-fee comparison. Zero surprise mid-February bills on our side of the ledger. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=25,
            changes={
                "location": "ma_audit_board_office",
                "emotional": "sharp_exhausted_triumph -> steady_surgical_readiness",
            },
            cause="Rachel locks in the clean Dorchester versus Rotterdam Day-45 comparison for Wednesday's 11:00 AM floor",
        ),
        "",
        "MIRIAM",
        "And thank you for sitting cleanly outside that glass doorway, Konrad, right where every compliance auditor in Boston can see both hands empty. Eleven o'clock tomorrow morning, Dr. Sabine Hofstetter and Owen Gallagher see the Day-Forty-Five horizon in daylight, and Thomas Vermeer gets to answer for it face-to-face.",
    ])
    beats.append((p141, {
        "turn_metadata": {
            "beat_id": 141,
            "scene_title": "The Forty-Five-Day Horizon",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-01-26T13:45:00Z",
            "in_world_day_label": "Tuesday, Jan 26, 2027 — 1:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 25 minutes",
            "calendar_check": "Advances monotonically +6h 25m on Tue Jan 26, 2027 to 13:45Z.",
            "why_cut_here": "Arms the coalition with both Claire's state deferred-fee jurisdiction and Prof. Gert's warning about K Street pressuring Ostrowski's university presidents ahead of Wednesday 11:00 AM.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Rachel prepare to strike Vermeer's Day-45 fee horizon legally while Prof. Gert warns that K Street is undermining Ostrowski's board from behind.",
                    "what_if_they_fail": "Consortium presidents bypass Ostrowski and Washington passes Section 408 erasing Massachusetts's Audit Board.",
                    "why_now": "Day Three formal benchmark readout convenes tomorrow at 11:00 AM.",
                },
                "value_charge_flip": "tactical_path: blocked -> narrow_two_front_opening",
                "active_opposition_and_clock": "K Street lobbying on Consortium presidents, Section 408 Senate draft, and Wednesday 11:00 AM readout.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Corporate lobbying is encircling Ostrowski's presidents and Claire's board simultaneously; SHOULD: Verifiable Day-45 consumer billing harm must break the encirclement tomorrow.",
            "pressure_and_dilemma": "Claire's state office has scant budget and zero Back Bay clout, yet holds clean statutory deferred-fee disclosure proof.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "blocked_by_exception",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk's stay blocks Beacon Hill's sub-vendor ledger, yet Claire routes lawfully through Massachusetts's deferred-fee disclosure statute.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Prepared to collide live with Vermeer at Wednesday's 11:00 AM Day Three readout.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Threatened from behind by K Street lobbying calls to two Consortium university presidents; Rachel schedules a 10:15 AM pre-hearing warning.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "firing",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Vermeer's own Day 1–30 sandbox schema sets up tomorrow's 11:00 AM confrontation over Day 45.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Massachusetts deferred-fee disclosure law sits outside Suffolk's stay", "K Street lobbied two Consortium presidents over civic-AI grants"],
                    "falsely_believes": ["Putting Day 45 on tomorrow's open record will force Vermeer to release Rotterdam's Day 31–60 logs"],
                    "hides": ["Quiet pride standing in her modest state office free of private-equity strings"],
                    "must_not_know": ["That Dutch-Belgian ministries are preparing EU Article 14 Sovereign-Infrastructure encryption for tomorrow afternoon"],
                    "nested_tom": ["Claire believes Owen Gallagher will pull back from Section 408 once he sees hidden Day-45 utility fees"],
                },
                "npc_prof_gert": {
                    "knows": ["K Street utility lobbyists called two Consortium university presidents about federal civic-AI grants"],
                    "falsely_believes": ["Warning Carolyne Ostrowski at 10:15 AM tomorrow will hold her six-campus board together cleanly"],
                    "hides": ["Deep satisfaction proving a zero-dollar reading room can still out-research K Street"],
                    "must_not_know": ["That four university presidents will still move to bypass Ostrowski within 48 hours"],
                    "nested_tom": ["Gert believes Carolyne Ostrowski's pride will bristle furiously at lobbyists calling her presidents behind her back"],
                },
            },
            "cause_and_effect": "Because Claire honors Suffolk's stay strictly while spotting Massachusetts's deferred-fee disclosure avenue and Gert uncovers K Street lobbying on Ostrowski's presidents, the coalition locks onto Wednesday 11:00 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Complains bitterly about losing her luxury lifestyle.",
                    "original_chosen_reaction": "Jokes dryly about her buzzing fluorescent lights and stubborn radiator, affirming she would never trade her honest public salary back for Back Bay marble.",
                    "new_light_reframe": "Honors Season 2's permanent financial cost with earned dignity and zero self-pity.",
                    "voice_fingerprint_check": "Dry, grounded former-AG Boston pragmatism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Disciplined adherence to Bern's compliance wall sitting plainly outside the glass door.",
                    "whole_life_pressure": "Respecting every physical boundary while waiting for tomorrow's 11:00 AM Day Three session.",
                    "sensory_perceptions": {"sight": "Gray state steel cabinets and fluorescent strip light", "hearing": "Gert's dry Vermont voice over speaker", "touch_and_kinesthetics": "Hard wooden hallway chair", "smell": "Floor wax and black coffee", "taste": "Clean water"},
                    "triggered_memories": ["Beat 97 sitting outside Daniel Kowalski's glass partition"],
                    "emotions": {"surface_emotion": "steady quiet vigilance", "hidden_underlying_emotion": "deep admiration for Claire's unbowed civic grit"},
                    "needs": ["Watch Wednesday's 11:00 AM floor unfold cleanly without giving Vermeer a Bern compliance pretext"],
                    "intentions": "Sit quietly in the observer gallery tomorrow at 11:00 AM.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Post-Meridian integrity driving razor-sharp statutory focus.",
                    "whole_life_pressure": "Modest state budget and Suffolk stay opposition papers stacked beside her elbow.",
                    "sensory_perceptions": {"sight": "Rachel's clean Day-45 comparison slide", "hearing": "Radiator knocking rhythmically", "touch_and_kinesthetics": "Cold metal desk edge", "smell": "Old office paper", "taste": "Plain office roast"},
                    "triggered_memories": ["Beat 121 downsizing out of Back Bay cleanly"],
                    "emotions": {"surface_emotion": "sharp statutory command", "hidden_underlying_emotion": "quiet pride in her scrappy public office"},
                    "needs": ["Make Day 45 unmistakable to Senate Counsel Gallagher tomorrow"],
                    "intentions": "Enter Massachusetts's deferred-fee billing analysis on Wednesday's record.",
                    "internal_monologue": "Suffolk stayed charitable donor telemetry, not state billing-disclosure defects. Tomorrow morning Thomas Vermeer meets Massachusetts law in plain daylight.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Methodical engineering pride pairing Dorchester's clean 79.5% against Rotterdam's Day-45 cliff.",
                    "whole_life_pressure": "Three hours of sleep; needs a real meal tonight before Wednesday's session.",
                    "sensory_perceptions": {"sight": "Dual comparison plots printed crisp", "hearing": "Nora typing footnote cross-checks", "touch_and_kinesthetics": "Warm paper cup", "smell": "Printer toner", "taste": "Black tea"},
                    "triggered_memories": ["Beat 108 hearing Dorchester certified at 79.4%"],
                    "emotions": {"surface_emotion": "calm precision", "hidden_underlying_emotion": "fierce loyalty to Claire and public-utility integrity"},
                    "needs": ["Warn Provost Ostrowski at 10:15 AM before Day Three convenes"],
                    "intentions": "Deliver clean, indisputable Day-45 mathematics tomorrow.",
                    "internal_monologue": "Zero deferred fees in Dorchester, hidden Day-45 reconciliation fees in Rotterdam. Put those two lines side by side and nobody can blink.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp strategic anger at K Street bypassing Carolyne Ostrowski.",
                    "whole_life_pressure": "Amherst invited her to give a guest lecture next month if she survives this week.",
                    "sensory_perceptions": {"sight": "Claire's gray steel state desk", "hearing": "Prof. Gert's lobbying disclosure readout", "touch_and_kinesthetics": "Crisp printout edges", "smell": "Fluorescent heat and coffee", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 54 outflanking Walter Penn's shuttered window"],
                    "emotions": {"surface_emotion": "cool biting clarity", "hidden_underlying_emotion": "eagerness to watch Ostrowski react at 10:15 AM"},
                    "needs": ["Keep Ostrowski locked on our side tomorrow"],
                    "intentions": "Present the Day-45 state-transition proof beside Rachel at 11:00 AM.",
                    "internal_monologue": "Lobbyists dangling civic-AI grants directly at university presidents behind Carolyne Ostrowski's back. Wait until she hears that over coffee at ten-fifteen.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; warm protective steadiness.",
                    "whole_life_pressure": "None interfering; Stowe chapter submitted.",
                    "sensory_perceptions": {"sight": "Konrad seated calmly two feet outside the frosted door", "hearing": "Gert's unmistakable chuckle over speaker", "touch_and_kinesthetics": "Warm wool scarf", "smell": "Paper and winter air", "taste": "Plain water"},
                    "triggered_memories": ["Beat 107 keeping six feet clean in BPL"],
                    "emotions": {"surface_emotion": "composed warm poise", "hidden_underlying_emotion": "quiet pride watching everyone hold their line"},
                    "needs": ["Keep the human stakes of mid-February utility bills vivid tomorrow"],
                    "intentions": "Support Rachel, Nora, and Claire at Wednesday's 11:00 AM hearing.",
                    "internal_monologue": "Nobody in this room sold out for marble offices or nine hundred thousand dollars. Tomorrow at eleven we put the real bill on the wall.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Retired ethics chair vigilance still sharper than half of Washington.",
                    "whole_life_pressure": "Ruth baking rye bread at home; snow drifting over Route 12.",
                    "sensory_perceptions": {"sight": "Federal lobbying ledger on Montpelier terminal", "hearing": "Claire thanking him warmly over speaker", "touch_and_kinesthetics": "Wool cardigan sleeves", "smell": "Archive dust", "taste": "Ginger tea"},
                    "triggered_memories": ["Forfeiting his pension supplement in Beat 55"],
                    "emotions": {"surface_emotion": "dry civic satisfaction", "hidden_underlying_emotion": "protective care for the whole cohort"},
                    "needs": ["Monitor Washington Senate filings from Montpelier"],
                    "intentions": "Track whether K Street formally files Section 408 tomorrow afternoon.",
                    "internal_monologue": "Four months after retiring my gavel, I am still catching Washington lobbyists in Montpelier's public archive. Ruth is going to laugh all through supper.",
                    "offscreen_activity": "Monitors federal lobbying and Senate Commerce docket filings from Montpelier's public reading room.",
                },
            ],
        },
        "screenplay_beat": {"script": s141},
        "player_handoff": {
            "active_dilemma": "Claire has lawful state deferred-fee jurisdiction for Wednesday's 11:00 AM floor, while K Street is quietly working two Consortium university presidents behind Ostrowski's back.",
            "prompt": "How do you sit strictly behind the unpaid observer rail as Day Three of the Geneva-Washington Benchmark opens at 11:00 AM Wednesday?",
        },
    }))

    # =========================================================================
    # BEAT 142: Wed Jan 27, 2027 - 11:00 AM | Boston Public Hearing Hall | "The Day-Forty-Five Question"
    # LIVE COLLISION #2: trg_geneva_open_benchmark_rule (Hofstetter) x trg_scaffolding_falsifiability_duel
    # (Vermeer) x trg_provost_annex_mirror (Ostrowski)!
    # Rachel & Nora project the Day-45 deferred billing cliff; Gallagher stiffens; Hofstetter demands
    # Day 31-60 logs; Ostrowski slams Vermeer; Vermeer invokes EU sovereign municipal tax-offset law!
    # =========================================================================
    p142 = (
        "Advancing twenty-one hours and fifteen minutes to 11:00 AM Wednesday, January twenty-seventh inside the packed "
        "Boston Public Hearing Hall for Day Three of the Geneva-Washington Benchmark Readout, I sit completely silent "
        "in the public observer gallery beside Miriam with my October 2028 Bern censure order resting flat on my knee "
        "so neither Owen Gallagher nor Adaptive Civic Systems can allege a single word of commercial intervention. "
        "Watching Dr. Nora Lindholm and Dr. Rachel Solis project Adaptive's Day-Forty-Five deferred billing tier "
        "directly beside Dorchester's clean zero-deferred-fee seventy-nine-point-five percent cold-snap record, I "
        "keep my eyes locked on Thomas Vermeer's posture as Dr. Sabine Hofstetter, Provost Ostrowski, and Senate "
        "Counsel Owen Gallagher all converge onto his lectern at once."
    )
    s142 = "\n".join([
        "INT. BOSTON PUBLIC HEARING HALL - LATE MORNING",
        "",
        "Cold winter sun cuts across the wide projection screen showing two stark parallel curves: Dorchester holding 79.5% with zero deferred penalties, and Rotterdam's 48-hour pause branching straight into a Day-45 reconciliation fee spike. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_boston_public_hearing_hall",
            magnitude=50,
            changes={
                "lighting": "stark_wednesday_noon_sunlight_across_projection_screen",
                "atmosphere": "triple_trigger_collision_over_day_45_deferred_billing_horizon",
            },
            cause="Day Three benchmark readout exposes Adaptive's Day-45 deferred fee cliff publicly before Geneva and Washington",
        ),
        "",
        "NORA",
        "Look at line forty-eight of Mr. Vermeer's own Day-One-to-Day-Thirty Rotterdam schema, Mr. Gallagher, Dr. Hofstetter. Zero forged timestamps, zero Page Seventeen click walls, and on Day Thirty his dashboard really does read eighty-three-point-one percent. Here is what his thirty-day report left off the page: every household that clicks opt-out and misses his forty-eight-hour confirmation window gets routed silently into a 'Deferred Stability Reconciliation Tier' that holds notices silent for thirty days and drops accumulated tariff adjustments and late fees onto their meter on Day Forty-Five.",
        "",
        "RACHEL SOLIS",
        "Compare that beside Massachusetts's open Dorchester ledger right next to it, Mr. Gallagher: seventy-nine-point-five percent unforced January retention, zero deferred fee buckets, zero mid-February surprise shutoff notices. Mr. Vermeer did not eliminate winter arrears; he simply pushed them fifteen days past the ministry reporting cutoff.",
        "",
        "Owen Gallagher removes his reading glasses slowly, his crisp Hill skepticism sharpening straight onto Thomas Vermeer. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_owen_gallagher",
            magnitude=50,
            changes={
                "location": "boston_public_hearing_hall",
                "emotional": "impressed_attentive_skepticism -> stung_hard_nosed_scrutiny",
                "knowledge_gained": "vermeer_30_day_rotterdam_arrears_mirage_pushes_deferred_fees_to_day_45",
            },
            cause="Gallagher realizes Vermeer's impressive 30-day arrears headline concealed a Day-45 deferred billing horizon",
        ),
        "",
        "DR. SABINE HOFSTETTER",
        "Under the Geneva Open Baseline Standard and your own five-day counterfactual undertaking on Monday's tape, Mr. Vermeer, I hereby direct Adaptive Civic Systems to produce Rotterdam and Antwerp's complete unredacted Day-Thirty-One-through-Day-Sixty attrition and billing-fee ledgers before five o'clock today. Put the full sixty-day denominator beside Dorchester in daylight. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "demanding_day_31_to_day_60_logs_colliding_with_ostrowski_and_vermeer",
            },
            cause="Hofstetter fires the Geneva Open Baseline Standard demanding Day 31–60 attrition and fee logs live",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI",
        "And enter my Consortium's position straight beside Geneva's order, Mr. Vermeer: forty-five days is not a compassionate reflective pause; it is an accounting calendar. And tell your Washington trade allies that calling two of my university presidents behind my back over federal civic-AI grants just convinced me to recommend rejecting page three's Stability Annex unanimously unless your Day-Thirty-One-through-Day-Sixty logs hit this bench by five. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_provost_annex_mirror",
            trigger_id="trg_provost_annex_mirror",
            targets=["npc_carolyne_ostrowski"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "ostrowski_confronts_vermeer_over_day_45_and_backchannel_president_lobbying",
            },
            cause="Provost Ostrowski fires the Reproducibility Mirror live after learning of Day 45 and K Street calls to her presidents",
        ),
        "",
        "Thomas Vermeer does not flinch or bluster; his shoulders square with icy, genuinely stung technocratic pride as he taps his sleek leather docket once. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_scaffolding_falsifiability_duel",
            trigger_id="trg_scaffolding_falsifiability_duel",
            targets=["npc_thomas_vermeer"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "cornered_on_day_45_invoking_eu_ministry_sovereign_tax_offset_jurisdiction",
            },
            cause="Vermeer's falsifiability duel collides with Day 45, driving him toward European sovereign-infrastructure law",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_thomas_vermeer",
            magnitude=50,
            changes={
                "location": "boston_public_hearing_hall",
                "emotional": "fierce_hooked_technocratic_pride -> granite_cornered_defense",
            },
            cause="Vermeer defends deferred smoothing on technocratic grounds while signaling EU ministry sovereign-routing jurisdiction",
        ),
        "",
        "THOMAS VERMEER",
        "Deferring billing reconciliation out of January's peak sub-zero week into mid-February keeps vulnerable apartments heated when outdoor temperatures kill people, Provost, and I make zero apology for that design. As for producing Rotterdam and Antwerp's Day-Thirty-One-through-Day-Sixty reconciliation logs by five o'clock, Dr. Hofstetter, you know European public law better than anyone here. Once a municipal account enters Day Thirty-One deferred reconciliation, it routes through the Dutch and Belgian ministries' sovereign municipal tax-offset interface. Neither I nor an American hearing room has unilateral authority to unseal sovereign EU infrastructure encryption. Recess until four-twenty while The Hague answers your clerk.",
    ])
    beats.append((p142, {
        "turn_metadata": {
            "beat_id": 142,
            "scene_title": "The Day-Forty-Five Question",
            "location_id": "loc_boston_public_hearing_hall",
            "in_world_timestamp": "2027-01-27T11:00:00Z",
            "in_world_day_label": "Wednesday, Jan 27, 2027 — 11:00 AM",
        },
        "author_simulation": {
            "time_step_duration": "21 hours 15 minutes",
            "calendar_check": "Advances monotonically +21h 15m from Tue Jan 26 13:45Z to Wed Jan 27, 2027 11:00Z.",
            "why_cut_here": "Cuts on the electric triple-trigger collision where Day 45 shatters Vermeer's 30-day mirage and Vermeer pivots cleanly to EU sovereign infrastructure law.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter, Ostrowski, Rachel, and Nora demand Rotterdam's Day 31–60 fee logs; Vermeer invokes Dutch-Belgian sovereign tax-offset law.",
                    "what_if_they_fail": "EU Article 14 seals the Day-45 evidence permanently while K Street strikes in Washington.",
                    "why_now": "Day Three benchmark readout is live on the joint Geneva-Washington record.",
                },
                "value_charge_flip": "vermeer_dominance: + -> cornered_onto_sovereign_shield",
                "active_opposition_and_clock": "4:20 PM recess return awaiting The Hague's EU Article 14 diplomatic cable.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Day 45 exposed Vermeer's 30-day triumph as an accounting calendar, yet EU ministry tax-offset pipelines sit behind sovereign encryption; SHOULD: Public citizens deserve full 60-day billing transparency.",
            "pressure_and_dilemma": "Vermeer stays completely credible — neither confessing cartoonishly nor breaking law — while activating the exact Exception #1 built into BOTH European triggers.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "blocked_by_exception",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire's state deferred-fee analysis lands on the open record beside Rachel even while Suffolk's charitable stay holds.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "COLLISION #2: Fires live demanding Day 31–60 logs, colliding straight into Vermeer's EU sovereign-infrastructure defense.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "firing",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "COLLISION #2: Fires live as Ostrowski slams Day 45 and calls out K Street's backchannel lobbying of her presidents.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "firing",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "COLLISION #2: Fires under acute pressure; Vermeer defends deferred smoothing sincerely while pointing to The Hague's sovereign encryption scope.",
                },
            ],
            "who_knows_what": {
                "npc_thomas_vermeer": {
                    "knows": ["Rachel and Nora cracked Day 45", "Ostrowski knows about K Street calling two presidents", "The Hague's Article 14 cable is inbound before 4:20 PM"],
                    "falsely_believes": ["EU Article 14 will shut down every path to Rotterdam's Day-45 arrears figures"],
                    "hides": ["Genuine stung pride seeing Gallagher's skepticism snap back against him"],
                    "must_not_know": ["That Rotterdam and Antwerp municipal housing courts publish open 60-day public arrears dockets outside EU Article 14"],
                    "nested_tom": ["Vermeer believes Hofstetter is legally bound by European law to respect The Hague's encryption seal"],
                },
                "npc_owen_gallagher": {
                    "knows": ["Vermeer's 30-day dashboard omitted a Day-45 deferred billing tier", "Vermeer just invoked EU ministry encryption"],
                    "falsely_believes": ["He still controls the pace of next week's Senate Commerce markup"],
                    "hides": ["Sharp annoyance at realizing Vermeer sold Washington an incomplete 30-day window"],
                    "must_not_know": ["That his committee chair's staff is about to formally file Section 408 preemption onto next Wednesday's docket before 4:20 PM"],
                    "nested_tom": ["Gallagher believes Vermeer's EU sovereign shield looks terrible to American senators"],
                },
            },
            "cause_and_effect": "Because Rachel and Nora expose Day 45 cleanly and Hofstetter collides with Ostrowski on the open record, Vermeer defends deferred smoothing while invoking The Hague's sovereign municipal tax-offset encryption ahead of 4:20 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Breaks down yelling that poor people are too stupid to click buttons.",
                    "original_chosen_reaction": "Stands firmly behind deferred reconciliation as keeping apartments warm during sub-zero January peaks while calmly invoking Dutch-Belgian sovereign tax-offset infrastructure law.",
                    "new_light_reframe": "Preserves Vermeer's chillingly realistic technocratic poise and makes Exception #1 hit like real international law.",
                    "voice_fingerprint_check": "Granite-calm Brussels executive fluent in European public-procurement law.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total stillness behind the public rail honoring October 2028 to the millimeter.",
                    "whole_life_pressure": "Watching the exact legal architecture of Vermeer's EU sovereign-encryption shield.",
                    "sensory_perceptions": {"sight": "Parallel Dorchester and Rotterdam curves glowing on the screen", "hearing": "Vermeer naming Dutch-Belgian tax-offset routing", "touch_and_kinesthetics": "Folded Bern censure order on knee", "smell": "Oak hall and winter coats", "taste": "Clean air"},
                    "triggered_memories": ["Beat 109 when Bern's Article 80 warrant sealed Zurich's outgoing server"],
                    "emotions": {"surface_emotion": "razor calm stillness", "hidden_underlying_emotion": "alert recognition of an incoming Exception One lock"},
                    "needs": ["Watch what The Hague sends at 4:20 PM and look for the independent public-record carve-out"],
                    "intentions": "Remain strictly unpaid and silent through the 4:20 PM return.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Geneva Open Baseline Standard colliding straight into her own EU national-security Exception #1.",
                    "whole_life_pressure": "Her encrypted Geneva handset already vibrating with The Hague's infrastructure desk.",
                    "sensory_perceptions": {"sight": "Vermeer's steady patrician posture at the lectern", "hearing": "Ostrowski's sharp phrase 'an accounting calendar'", "touch_and_kinesthetics": "Cold brass gavel", "smell": "Paper and wool", "taste": "Dry mouth"},
                    "triggered_memories": ["Drafting Exception #1 in Brussels specifically for true infrastructure encryption"],
                    "emotions": {"surface_emotion": "austere icy discipline", "hidden_underlying_emotion": "cold anger watching a private vendor hide behind EU ministry encryption"},
                    "needs": ["Verify the exact statutory boundary of The Hague's encryption claim before 4:20 PM"],
                    "intentions": "Read The Hague's incoming cable line by line during recess.",
                    "internal_monologue": "He is playing Article Fourteen against my own charter exception. Fine; I wrote European administrative law before Thomas Vermeer ever bid on Rotterdam, so let us see what Article Fourteen does NOT cover.",
                },
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Stung technocratic pride protected by impeccable European legal preparation.",
                    "whole_life_pressure": "The Hague cable must hit Hofstetter's tablet before 4:20 PM.",
                    "sensory_perceptions": {"sight": "Gallagher removing his glasses sharply", "hearing": "Press murmurs rippling across oak", "touch_and_kinesthetics": "Smooth leather docket under palm", "smell": "Hearing-room warmth", "taste": "Mint"},
                    "triggered_memories": ["Warning The Hague yesterday morning that Dr. Solis might catch the deferred flag"],
                    "emotions": {"surface_emotion": "unflinching European poise", "hidden_underlying_emotion": "irritation at losing Gallagher's goodwill over Day 45"},
                    "needs": ["Hold Article 14 firm at 4:20 PM and let K Street and the Consortium presidents close the loop"],
                    "intentions": "Step out cleanly and confirm The Hague's transmission.",
                    "internal_monologue": "Rachel Solis found the deferred tier faster than I expected, and Carolyne Ostrowski is furious. Good thing The Hague's encryption notice is already on the wire.",
                },
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "trg_provost_annex_mirror blazing hot after learning K Street went behind her back to her presidents.",
                    "whole_life_pressure": "Her phone buzzing nonstop from four university presidents' chiefs of staff.",
                    "sensory_perceptions": {"sight": "Day-45 reconciliation fee spike glowing bright on wall", "hearing": "Vermeer invoking EU ministry encryption", "touch_and_kinesthetics": "Phone buzzing steadily in coat pocket", "smell": "Oak polish", "taste": "Bitter coffee"},
                    "triggered_memories": ["Twenty-five years refusing to let donors run university presidents"],
                    "emotions": {"surface_emotion": "icy provost indignation", "hidden_underlying_emotion": "rising dread that her presidents are already cutting a deal without her"},
                    "needs": ["Hold six campuses off the $900k Stability Annex until raw numbers break open"],
                    "intentions": "Check her Amherst messages immediately during recess.",
                    "internal_monologue": "An accounting calendar hiding behind European ministry encryption, while lobbyists work my presidents on the phone. Wait until I answer those four chiefs of staff.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Watched Day 45 land on the record from the front bench and stepped straight into the anteroom to take an urgent Washington call.",
                    "whole_life_pressure": "Her statutory Audit Board faces formal Senate markup scheduling.",
                    "sensory_perceptions": {"sight": "Senate Commerce formal markup notice popping onto her tablet in the anteroom", "hearing": "Chamber recess doors opening behind her", "touch_and_kinesthetics": "Cold marble bench", "smell": "Corridor snowmelt", "taste": "Dry coffee"},
                    "triggered_memories": ["Walking away from two million dollars in Meridian equity to build Massachusetts's Audit Board"],
                    "emotions": {"surface_emotion": "taut white-knuckle restraint", "hidden_underlying_emotion": "raw exhausted fury at Washington"},
                    "needs": ["Confront Owen Gallagher directly when recess opens"],
                    "intentions": "Hold Section 408's formal docket notice in front of Gallagher at 4:20 PM.",
                    "internal_monologue": "They actually calendared Section Four-Oh-Eight for next Wednesday in Washington. Five weeks into running an honest state board, and Congress wants to erase it.",
                    "offscreen_activity": "Receives the formally calendared Washington Senate Commerce markup notice for Section 408 Federal Preemption in the hearing anteroom.",
                },
            ],
        },
        "screenplay_beat": {"script": s142},
        "player_handoff": {
            "active_dilemma": "Day 45 broke Vermeer's 30-day mirage on the live record, yet Vermeer just invoked Dutch-Belgian sovereign infrastructure law ahead of the 4:20 PM return.",
            "prompt": "How do you absorb the twin transatlantic counter-strikes when Dr. Hofstetter and Owen Gallagher step into the Copley anteroom at 4:20 PM?",
        },
    }))

    # =========================================================================
    # BEAT 143: Wed Jan 27, 2027 - 4:20 PM | Copley Hearing Anteroom | "The Two-Front Lock"
    # Reversal / All-is-lost turn!
    # 1) Dutch-Belgian Ministry invokes EU Article 14 Sovereign-Infrastructure Encryption -> legally
    #    triggers Exception #1 on BOTH trg_geneva_open_benchmark_rule AND trg_scaffolding_falsifiability_duel!
    # 2) Owen Gallagher confirms K Street formally calendared Section 408 Federal Preemption for
    #    next Wednesday Feb 3 in Washington targeting Claire & Rachel's Audit Board!
    # 3) Friction check: Claire snaps raw and exhausted at Gallagher over sacrificing $2M only to get erased.
    # =========================================================================
    p143 = (
        "Advancing five hours and twenty minutes across the tense afternoon recess to 4:20 PM inside the gray granite "
        "anteroom outside Boston's hearing hall as winter dusk darkens Copley Square, I stand quietly beside Miriam, "
        "Rachel Solis, and Dr. Nora Lindholm honoring my October 2028 Bern compliance wall completely as Dr. Sabine "
        "Hofstetter steps out carrying a red-bordered European diplomatic dispatch and Owen Gallagher walks up holding "
        "a formally calendared Washington Senate Commerce markup packet. Watching Claire Hargrove take the full "
        "weight of both transatlantic locks without offering glib comfort or stepping across my legal line, I listen "
        "sharply for the exact statutory seam inside both EU Article Fourteen and Washington's Wednesday hearing notice."
    )
    s143 = "\n".join([
        "INT. COPLEY HEARING ANTEROOM - LATE AFTERNOON",
        "",
        "Cold January dusk dims granite columns. Dr. Sabine Hofstetter holds a red-headered Dutch-Belgian diplomatic cable beside Owen Gallagher's thick Senate Commerce markup binder as Claire Hargrove steps straight into their path. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_copley_policy_atrium",
            magnitude=50,
            changes={
                "lighting": "slate_january_dusk_across_cold_granite_anteroom",
                "atmosphere": "all_is_lost_transatlantic_lock_as_article_14_and_section_408_land_together",
            },
            cause="EU Article 14 sovereign encryption lock and Washington's Section 408 preemption calendar strike simultaneously",
        ),
        "",
        "DR. SABINE HOFSTETTER",
        "Read the diplomatic header cleanly so nobody wastes energy cursing ghosts, everyone. At fifteen-forty Boston time, the Dutch-Belgian Ministry Infrastructure Directorate formally classified Adaptive Civic Systems' Day-Thirty-One-through-Day-Sixty municipal tax-offset routing interface under European Union Article Fourteen Sovereign-Infrastructure Encryption.",
        "Under Exception One of both my Geneva Open Baseline Standard and Mr. Vermeer's five-day falsifiability undertaking, Swiss-EU inquiry jurisdiction over Rotterdam's backend reconciliation server stands legally suspended effective this minute. Thomas Vermeer did not break our rule; his ministry clients just locked the vault door legally from The Hague. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "blocked_on_rotterdam_backend_by_formal_eu_article_14_exception_1",
            },
            cause="Formal Dutch-Belgian EU Article 14 Sovereign-Infrastructure Encryption triggers Exception #1 on Hofstetter's backend inspection",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_scaffolding_falsifiability_duel",
            trigger_id="trg_scaffolding_falsifiability_duel",
            targets=["npc_thomas_vermeer"],
            magnitude=75,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "suspended_on_day_31_to_60_backend_under_eu_article_14_exception_1",
            },
            cause="EU Article 14 formally suspends Vermeer's Day 31–60 backend turnover under Exception #1",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_eu_article_14_cable",
            magnitude=75,
            changes={
                "ownership_possession": "npc_sabine_hofstetter_received_formal_hague_cable",
                "spatial_location": "copley_anteroom_hofstetter_tablet",
                "functional_or_digital_state": "eu_article_14_sovereign_encryption_order_blocking_rotterdam_day_31_60_backend_server",
            },
            cause="Dutch-Belgian Ministry Infrastructure Directorate invokes EU Article 14 over municipal tax-offset backend routing",
        ),
        "",
        "OWEN GALLAGHER",
        "And here is the Washington half before you read it on Politico, Claire. Twenty minutes ago, utility-tech trade allies persuaded two subcommittee members to calendar Section Four-Oh-Eight Federal Civic-Interface Preemption for formal Senate Commerce markup next Wednesday, February third, in Washington. If Section Four-Oh-Eight passes out of committee, federal preemption strips Massachusetts's Open Civic Utility Audit Board of statutory jurisdiction over interstate algorithmic portals completely. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_section_408_markup",
            magnitude=75,
            changes={
                "ownership_possession": "npc_owen_gallagher_serving_formal_feb_3_senate_notice",
                "spatial_location": "copley_anteroom_gallagher_binder",
                "functional_or_digital_state": "formally_calendared_feb_3_senate_commerce_markup_on_section_408_federal_preemption",
            },
            cause="Section 408 Federal Civic-Interface Preemption formally enters the Feb 3 Washington Senate Commerce markup calendar",
        ),
        "",
        "Claire Hargrove steps one sharp pace closer to Gallagher, her composed former-AG polish cracking into raw, bone-tired anger. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "location": "copley_policy_atrium",
                "emotional": "sharp_statutory_counterattack -> raw_exhausted_defiance",
            },
            cause="Claire explodes briefly at the prospect of K Street erasing her post-Meridian public Audit Board",
        ),
        "",
        "CLAIRE HARGROVE",
        "Are you kidding me, Owen? I gave up two million dollars in Delaware Chancery, downsized out of Back Bay, and built a clean public audit board on a state salary that kept sixty thousand Dorchester apartments warm at seventy-nine-point-five percent, and your subcommittee just calendared one lobbyist paragraph to erase us before February?!",
        "",
        "OWEN GALLAGHER",
        "Do not shoot the messenger, Claire; I did not like Thomas Vermeer hiding Day Forty-Five from me any more than you did! That is why my Chair just issued sworn witness invitations for YOU, Dr. Nora Lindholm, and Miriam Hale to testify in Washington next Wednesday morning against Section Four-Oh-Eight, while Mr. Lindner sits strictly behind the public gallery rail honoring Bern's October 2028 wall. Just hear me straight: speeches will not kill Section Four-Oh-Eight. You have six days to bring Washington hard, unsealed proof of Day-Forty-Five consumer harm that sits completely outside EU Article Fourteen, and look at your phone, Nora, because Amherst just called an emergency meeting.",
    ])
    beats.append((p143, {
        "turn_metadata": {
            "beat_id": 143,
            "scene_title": "The Two-Front Lock",
            "location_id": "loc_copley_policy_atrium",
            "in_world_timestamp": "2027-01-27T16:20:00Z",
            "in_world_day_label": "Wednesday, Jan 27, 2027 — 4:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h 20m on Wed Jan 27, 2027 to 16:20Z.",
            "why_cut_here": "Lands the devastating all-is-lost double lock (EU Article 14 Exception #1 + Section 408 Feb 3 Senate markup) and cuts right as Amherst's emergency alert hits Nora's phone.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "The Hague locks Rotterdam's backend via EU Article 14 while K Street calendars Section 408 preemption; Gallagher demands unsealed Day-45 proof in Washington by Feb 3.",
                    "what_if_they_fail": "Claire and Rachel's Massachusetts Audit Board is legally erased and Adaptive's Stability Annex captures six New England universities.",
                    "why_now": "Both EU Article 14 and Washington's Feb 3 Senate markup dropped inside twenty minutes of each other.",
                },
                "value_charge_flip": "day_45_advantage: + -> brutally_locked",
                "active_opposition_and_clock": "EU Article 14 sovereign seal, Feb 3 Washington Section 408 markup, and Amherst's incoming emergency alert.",
                "someone_behaves_badly": "Claire Hargrove loses her polished former-AG restraint and snaps furiously at Owen Gallagher over watching K Street try to erase the public Audit Board she sacrificed $2M to build.",
            },
            "core_problem": "IS: Legitimate international encryption law (EU Article 14) and U.S. federal preemption (Section 408) just locked every direct path simultaneously; SHOULD: Public harm still leaves public-record footprints outside ministry encryption.",
            "pressure_and_dilemma": "No unlawful hacking or rule-breaking is permitted — every hard exception in `trg_geneva_open_benchmark_rule` and `trg_scaffolding_falsifiability_duel` holds legally intact.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "blocked_by_exception",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk stay still holds while Section 408 now threatens the very statutory existence of Claire's Massachusetts Audit Board.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "blocked_by_exception",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Formal EU Article 14 Sovereign-Infrastructure Encryption legally triggers Exception #1, suspending Hofstetter's backend inspection.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "active_latent",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Emergency alert from Amherst just flashed on Nora's phone setting up Beat 144's 72-hour ratification cliffhanger.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "blocked_by_exception",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Formal EU Article 14 triggers Exception #1, suspending Vermeer's Day 31–60 backend production without dissolving the trigger.",
                },
            ],
            "who_knows_what": {
                "npc_sabine_hofstetter": {
                    "knows": ["EU Article 14 legally seals Rotterdam's backend tax-offset server", "Section 408 enters Senate markup Feb 3"],
                    "falsely_believes": ["The Hague expects her inquiry to pause quietly for a month"],
                    "hides": ["Cold Swiss jurist fury already spotting the municipal housing-court docket carve-out outside Article 14"],
                    "must_not_know": ["That four Consortium university presidents just scheduled a 72-hour bypass vote"],
                    "nested_tom": ["Hofstetter believes Gallagher genuinely wants unsealed Day-45 proof to kill Section 408"],
                },
                "npc_claire_hargrove": {
                    "knows": ["EU Article 14 locked Rotterdam's backend", "Section 408 goes to Senate markup Feb 3", "She, Nora, and Miriam are invited as sworn Washington witnesses"],
                    "falsely_believes": ["Rotterdam's Day-45 data is completely unreachable inside Europe now"],
                    "hides": ["Bone-deep fear that losing the Audit Board makes her $2M sacrifice feel futile"],
                    "must_not_know": ["About Rotterdam and Antwerp's open 60-day municipal housing-court dockets yet"],
                    "nested_tom": ["Claire believes Owen Gallagher is giving her one real shot in Washington if they find unsealed proof"],
                },
            },
            "cause_and_effect": "Because The Hague classifies Rotterdam's backend under EU Article 14 (triggering Exception #1 on two active triggers) right as K Street calendars Section 408 for Feb 3, the coalition hits its Season 3 Act I nadir just as Amherst calls.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen_gallagher",
                    "obvious_cliche_reaction": "Smirks coldly and tells Claire she is finished.",
                    "original_chosen_reaction": "Admits bluntly he hated Vermeer hiding Day 45 from him, secures sworn Washington witness seats for Claire, Nora, and Miriam on Feb 3, and tells them straight they need unsealed proof outside EU Article 14.",
                    "new_light_reframe": "Keeps Gallagher an unforgettable, realistic institutional arbiter — neither ally nor villain, demanding hard proof.",
                    "voice_fingerprint_check": "Crisp, unsentimental Senate majority counsel cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant structural memory echoing Beat 109's Bern Article 80 warrant — every sovereign seal has a narrow statutory border.",
                    "whole_life_pressure": "Honoring October 2028 strictly behind the public Senate gallery rail next week.",
                    "sensory_perceptions": {"sight": "Red-bordered EU Article 14 header on Hofstetter's tablet", "hearing": "Claire's raw voice echoing off granite", "touch_and_kinesthetics": "Cold granite column against sleeve", "smell": "Wet snow and marble", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 109 realizing Bern's Article 80 sealed Zurich's outgoing server, NOT Basel's independent incoming archive"],
                    "emotions": {"surface_emotion": "austere steady stillness", "hidden_underlying_emotion": "protective empathy for Claire and quiet spark watching Hofstetter's jaw"},
                    "needs": ["Hear Amherst's emergency update and ask Dr. Hofstetter what public municipal records sit outside EU Article 14"],
                    "intentions": "Return to Montpelier's public reading room tomorrow morning for a full transatlantic call.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Months of swallowed financial and institutional strain breaking cleanly for ten honest seconds.",
                    "whole_life_pressure": "Preparing sworn Feb 3 Washington testimony while running Massachusetts's live winter utility audits.",
                    "sensory_perceptions": {"sight": "Section 408 printed stark in Gallagher's binder", "hearing": "Gallagher handing her a sworn Feb 3 seat", "touch_and_kinesthetics": "Trembling chill from corridor draft", "smell": "Cold stone", "taste": "Bitter fatigue"},
                    "triggered_memories": ["Beat 113 walking free from Suffolk Superior Court"],
                    "emotions": {"surface_emotion": "raw exhausted anger", "hidden_underlying_emotion": "fierce refusal to surrender Massachusetts's Audit Board"},
                    "needs": ["Unsealed public proof of Day-45 harm before next Wednesday"],
                    "intentions": "Dial Montpelier at 9:15 AM tomorrow once Hofstetter checks Article 14's exact borders.",
                    "internal_monologue": "I snapped at Owen, and I do not even regret it. Six days until Washington, and we are NOT letting K Street kill Dorchester's shield.",
                },
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "Exception #1 legally binds her inquiry from backend servers while igniting her Swiss constitutional precision.",
                    "whole_life_pressure": "Overnight flight back to Geneva tonight to check municipal court registries directly.",
                    "sensory_perceptions": {"sight": "Article 14 text glowing crisp on tablet", "hearing": "Claire's unvarnished candor", "touch_and_kinesthetics": "Cool aluminum tablet rim", "smell": "Dusk corridor air", "taste": "Dry mint"},
                    "triggered_memories": ["Reading Dr. Annika Vogel's Beat 120 Zurich-versus-Basel distinction"],
                    "emotions": {"surface_emotion": "austere icy composure", "hidden_underlying_emotion": "razor resolve to find the public-court carve-out"},
                    "needs": ["Verify Rotterdam and Antwerp's 60-day public municipal housing-court arrears dockets by 9:15 AM tomorrow"],
                    "intentions": "Fly back to Geneva overnight and dial Montpelier's open bridge at 9:15 AM Eastern.",
                    "internal_monologue": "Article Fourteen covers encrypted ministry tax-offset routing. It has zero authority over public Rotterdam and Antwerp housing-court arrears filings published openly every sixty days.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "Genuine irritation at Vermeer playing Washington with a 30-day cutoff.",
                    "whole_life_pressure": "Evening Acela back to D.C. and subcommittee whip count.",
                    "sensory_perceptions": {"sight": "Claire stepping right into his sightline", "hearing": "Claire reminding him what Dorchester cost her", "touch_and_kinesthetics": "Heavy Senate markup binder", "smell": "Wool and cold stone", "taste": "Stale coffee"},
                    "triggered_memories": ["Watching clean policy bills die in committee for lack of unsealed exhibits"],
                    "emotions": {"surface_emotion": "blunt Hill candor", "hidden_underlying_emotion": "real hope Claire and Nora bring him proof that kills Section 408"},
                    "needs": ["Unsealed Day-45 harm evidence before Feb 3 markup"],
                    "intentions": "Issue formal Feb 3 witness notices and return to Washington.",
                    "internal_monologue": "I cannot kill Section Four-Oh-Eight on Claire Hargrove's passion alone. Give me one unsealed public docket proving Day Forty-Five hurts real renters, and I will bury that rider myself.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "trg_provost_annex_mirror colliding head-on with an open revolt by four university presidents.",
                    "whole_life_pressure": "Four Consortium presidents just called an emergency 72-hour bypass ratification vote closing Sunday noon.",
                    "sensory_perceptions": {"sight": "Emergency board resolution on her Amherst laptop", "hearing": "Rain-sleet hitting campus glass", "touch_and_kinesthetics": "Stiff fingers typing an urgent warning to Nora", "smell": "Office tea", "taste": "Dry stress"},
                    "triggered_memories": ["Promising Saturday she would not sign a blind Basel-style endorsement"],
                    "emotions": {"surface_emotion": "cold administrative outrage", "hidden_underlying_emotion": "urgent need for unsealed Day-45 proof before Sunday noon"},
                    "needs": ["Warn Montpelier and Boston tomorrow at 9:15 AM about the 72-hour bypass ballot"],
                    "intentions": "Join Montpelier's open bridge at 9:15 AM Thursday.",
                    "internal_monologue": "Four presidents actually called a seventy-two-hour bypass ballot on a rewritten Interoperability Addendum to grab nine hundred thousand dollars by Sunday noon. Unless Nora and Hofstetter give me unsealed public proof, I lose the board.",
                    "offscreen_activity": "Learns four Consortium university presidents invoked an emergency 72-hour bypass ratification vote closing Sunday Jan 31 noon on a rewritten Interoperability Addendum.",
                },
            ],
        },
        "screenplay_beat": {"script": s143},
        "player_handoff": {
            "active_dilemma": "EU Article 14 locked Rotterdam's backend under Exception #1, Section 408 hits Senate markup Feb 3, and Amherst just flashed an emergency alert.",
            "prompt": "Reconvene at Montpelier's public reading room at 9:15 AM Thursday on the transatlantic bridge to lock the exact Season 3 Act I cliffhanger.",
        },
    }))

    # =========================================================================
    # BEAT 144: Thu Jan 28, 2027 - 9:15 AM | Montpelier Public Reading Room | "The Seventy-Two-Hour Ratification"
    # SEASON 3 ACT I CLIFFHANGER!
    # Three grounded institutional clocks converge cleanly across Vermont, Boston, Washington, and Geneva:
    # 1) 72-hour Consortium bypass vote (Sun Jan 31 noon) on rewritten "Interoperability Addendum"
    # 2) Hofstetter's Beat-120-style legal carve-out: EU Article 14 seals ministry backend routing, NOT
    #    Rotterdam & Antwerp's open 60-day municipal housing-court arrears dockets!
    # 3) Feb 3 Washington Senate Commerce markup on Section 408 Preemption (Claire, Nora, Miriam sworn;
    #    Konrad strictly unpaid behind public gallery rail honoring October 2028 Bern censure!)
    # =========================================================================
    p144 = (
        "Advancing sixteen hours and fifty-five minutes north through Vermont winter night to 9:15 AM Thursday, "
        "January twenty-eighth inside Montpelier's sunlit municipal public reading room wholly off Alder Ridge campus, "
        "I set two steaming mugs of openly bought Briggs dark Sumatran coffee beside Beat Sixteen's creased white "
        "index card, my four completed chapters of On Social Gravity and Unrigged Choice, and my intact October 2028 "
        "Bern censure order as Prof. Gert opens the recorded municipal bridge connecting Claire Hargrove and Rachel "
        "Solis in Boston, Provost Carolyne Ostrowski in Amherst, and Dr. Sabine Hofstetter freshly landed back in "
        "Geneva. Listening beside Miriam, Dr. Nora Lindholm, and off-docket observer Tobias before Burlington court "
        "opens, I keep every compliance boundary spotless as all three transatlantic clocks lock down for Season "
        "Three Act Two."
    )
    s144 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Brilliant January sun blazes across snow-banked municipal windows. Two steaming Briggs dark Sumatran mugs rest beside Beat Sixteen's creased white index card, Konrad's intact Bern censure order, and four finished monograph chapters as the recorded speakerphone glows red across oak. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=50,
            changes={
                "lighting": "brilliant_thursday_january_sun_across_montpelier_oak_and_snow",
                "atmosphere": "taut_grounded_season_3_act_1_cliffhanger_with_three_live_clocks",
            },
            cause="Season 3 Act I closes inside Montpelier's off-campus public reading room with three converging transatlantic clocks",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "austere_steady_stillness -> braced_luminous_act_1_resolve",
                "knowledge_gained": "72h_consortium_bypass_vote_rotterdam_open_housing_dockets_and_feb_3_washington_section_408_hearing",
            },
            cause="Konrad locks onto all three Season 3 Act II clocks while keeping his Oct 2028 rail and campus ban 100% intact",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "Good morning, Montpelier, Boston, and Geneva, and brace for Clock One. At eight-thirty this morning, four of my six Consortium university presidents bypassed my reproducibility objection after Washington civic-AI calls and called an emergency seventy-two-hour ratification ballot closing Sunday, January thirty-first at noon on a freshly rewritten 'Interoperability Addendum' to grab Beacon Hill's nine hundred thousand dollars before February budget freezes. Unless you put unsealed, indisputable proof of Day-Forty-Five consumer harm onto my presidents' desks before Sunday noon, six New England campuses sign Adaptive Civic Systems' terms cleanly over my head. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_provost_annex_mirror",
            trigger_id="trg_provost_annex_mirror",
            targets=["npc_carolyne_ostrowski"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "72h_emergency_sunday_noon_bypass_ratification_ballot_running",
            },
            cause="Four Consortium presidents bypass Ostrowski with a 72-hour ratification vote closing Sunday Jan 31 noon",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_interoperability_addendum",
            magnitude=75,
            changes={
                "ownership_possession": "four_consortium_presidents_circulated_72h_electronic_ballot",
                "spatial_location": "amherst_consortium_electronic_ballot_portal",
                "functional_or_digital_state": "rewritten_900k_interoperability_addendum_scheduled_for_sunday_jan_31_noon_ratification",
            },
            cause="Four university presidents schedule an emergency 72-hour ratification vote bypassing Ostrowski",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Then hear Clock Two straight from Geneva, Provost, honoring both European law and Mr. Lindner's intact October 2028 censure without a single shortcut. EU Article Fourteen legally seals Rotterdam and Antwerp's encrypted ministry tax-offset backend server, exactly like Dr. Annika Vogel honored Zurich's Article Eighty warrant in December. Yet read the exact boundary of Article Fourteen: it covers ministry backend routing ONLY, NOT the open public municipal housing-court arrears dockets that Rotterdam and Antwerp publish every sixty days! If Dr. Nora Lindholm and Dr. Rachel Solis cross-match those public sixty-day court dockets against Adaptive's Day-Thirty dashboard before Saturday night, we pierce Vermeer's sovereign shield cleanly on open public law without touching one encrypted byte. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=50,
            changes={
                "location": "geneva_governance_office_over_speaker",
                "emotional": "austere_icy_composure -> razor_constitutional_breakthrough",
                "knowledge_gained": "rotterdam_and_antwerp_open_60_day_municipal_housing_court_dockets_sit_outside_eu_article_14",
            },
            cause="Hofstetter identifies the lawful open-court carve-out outside EU Article 14 echoing Beat 120's Basel mirror",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "And that hands us Clock Three for Washington next Wednesday, February third, Dr. Hofstetter! Owen Gallagher just emailed our formal Senate Commerce witness subpoenas for Rachel's data packet, Nora, Miriam, and me to fight Section Four-Oh-Eight Federal Preemption under oath, while Konrad sits strictly unpaid behind the public Senate gallery rail. Seventy-two hours to hold six universities off Sunday's ballot, six days until Congress votes on whether Massachusetts's Audit Board lives or dies.",
        "",
        "TOBIAS",
        "Heading out to Burlington appellate court right now so Judge Morales's clerk firewall stays spotless, everyone; just know Montpelier's public archive is already pulling Rotterdam's English municipal court index for Nora and Rachel.",
        "",
        "PROF. GERT",
        "Zero-dollar pension-forfeited senior fellow still earns his keep before ten o'clock, Dr. Hofstetter. Open municipal dockets, zero hacks, zero shortcuts. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=10,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "warm_fierce_mentorial_joy -> granite_season_3_steadiness",
            },
            cause="Prof. Gert mobilizes Montpelier's public archive lawfully while honoring his forfeited pension without regret",
        ),
        "",
        "MIRIAM",
        "Look at our three clocks laid cleanly in Vermont sunlight, Konrad: seventy-two hours until six universities vote on Adaptive's rewritten annex, Rotterdam's open sixty-day housing-court dockets waiting across an ocean outside Article Fourteen, and Washington's Senate floor next Wednesday to save Claire and Rachel's board. Beat One's dark Sumatran steaming right beside Beat Sixteen's card, twenty-one months still honest on Bern, and not one shortcut taken. Drink your coffee warm, everyone. Season Three just started for real.",
    ])
    beats.append((p144, {
        "turn_metadata": {
            "beat_id": 144,
            "scene_title": "The Seventy-Two-Hour Ratification",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-01-28T09:15:00Z",
            "in_world_day_label": "Thursday, Jan 28, 2027 — 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "16 hours 55 minutes",
            "calendar_check": "Advances monotonically +16h 55m from Wed Jan 27 16:20Z to Thu Jan 28, 2027 09:15Z.",
            "why_cut_here": "Locks the taut, grounded Season 3 Act I cliffhanger with three converging institutional clocks (72h Consortium bypass vote, Rotterdam open housing-court dockets outside EU Article 14, and Feb 3 Washington Section 408 Senate hearing).",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "The coalition must cross-match Rotterdam's open 60-day housing-court dockets in 72 hours to stop four Consortium presidents and arm Washington's Feb 3 fight against Section 408.",
                    "what_if_they_fail": "Six New England universities ratify Adaptive's Interoperability Addendum Sunday noon AND Congress erases Massachusetts's Audit Board Wednesday.",
                    "why_now": "The 72-hour electronic Consortium bypass ballot just opened at 8:30 AM.",
                },
                "value_charge_flip": "transatlantic_lock: sealed -> razor_72h_public_record_race",
                "active_opposition_and_clock": "Clock 1: 72h Consortium bypass vote (Sun Jan 31 noon); Clock 2: Rotterdam/Antwerp open 60-day court dockets vs. EU Article 14; Clock 3: Wed Feb 3 Washington Section 408 Senate markup.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Four university presidents are bypassing Ostrowski in 72 hours while EU Article 14 seals backend servers and Section 408 threatens Claire's Audit Board; SHOULD: Public municipal court dockets can pierce corporate reporting-horizon illusions wholly lawfully.",
            "pressure_and_dilemma": "Every legal rail stays unbroken (Oct 2028 Bern censure, permanent Alder Ridge ban, Suffolk stay, EU Article 14, Tobias's appellate clerk firewall) — forcing pure empirical craft against a 72-hour clock.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "blocked_by_exception",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Suffolk stay still locks Beacon Hill's sub-vendor ledger while Claire prepares sworn Feb 3 Washington testimony to save Massachusetts's Audit Board.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "suppressed_by_context",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Backend server stays locked under EU Article 14 Exception #1, yet Hofstetter opens the lawful public housing-court arrears docket path outside Article 14.",
                },
                {
                    "trigger_id": "trg_provost_annex_mirror",
                    "status": "firing",
                    "targets": ["npc_carolyne_ostrowski"],
                    "interaction_or_collision": "Emergency 72-hour four-president bypass ballot closes Sunday Jan 31 noon on the rewritten Interoperability Addendum.",
                },
                {
                    "trigger_id": "trg_scaffolding_falsifiability_duel",
                    "status": "suppressed_by_context",
                    "targets": ["npc_thomas_vermeer"],
                    "interaction_or_collision": "Backend logs remain behind EU Article 14 Exception #1, setting up a decisive public-court docket clash in Season 3 Act II (Chunk 12).",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "72h Consortium bypass vote closes Sun Jan 31 noon", "Rotterdam & Antwerp open 60-day housing-court dockets sit outside EU Article 14", "She, Nora, and Claire testify in Washington Wed Feb 3 against Section 408"],
                    "falsely_believes": ["Rotterdam's public housing-court dockets will match Adaptive's Day-30 cohort cleanly without municipal anonymization hurdles"],
                    "hides": ["Fierce steady resolve stepping into Season 3 Act II wholly unarmored beside Konrad"],
                    "must_not_know": ["What exact counter-move Thomas Vermeer and K Street are preparing for Sunday's Consortium ballot and Wednesday's Senate floor in Chunk 12"],
                    "nested_tom": ["Miriam believes Dr. Sabine Hofstetter's open-court carve-out just turned an impossible European lock into a fair daylight race"],
                },
                "npc_carolyne_ostrowski": {
                    "knows": ["Four presidents launched a 72-hour bypass vote closing Sunday noon", "Hofstetter spotted Rotterdam's public 60-day housing-court dockets"],
                    "falsely_believes": ["Her remaining loyal dean can hold off a Friday night early quorum call"],
                    "hides": ["Sharp anger at four university presidents trading scholarly independence for civic-AI promises"],
                    "must_not_know": ["Whether Adaptive Civic Systems is already drafting a Sunday press release celebrating Consortium ratification"],
                    "nested_tom": ["Ostrowski believes only indisputable Day-45 public-court proof before Sunday noon stops the bypass ballot"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["EU Article 14 leaves Rotterdam and Antwerp's 60-day municipal housing-court arrears dockets wholly public", "Konrad honors Oct 2028 without a single violation"],
                    "falsely_believes": ["Dutch housing-court indices can be cross-matched before Saturday night without translation or municipal-clerk delays"],
                    "hides": ["Austere satisfaction outflanking The Hague's Article 14 wall strictly through open European public law"],
                    "must_not_know": ["How fiercely Vermeer's Brussels trade group will challenge municipal-court statistical matching in Washington next Wednesday"],
                    "nested_tom": ["Hofstetter believes Dr. Nora Lindholm and Dr. Rachel Solis are the exact empirical team to close this proof cleanly"],
                },
            },
            "cause_and_effect": "Because EU Article 14 seals backend servers while four Consortium presidents launch a 72-hour bypass vote and Washington schedules Section 408 for Feb 3, Hofstetter's open municipal housing-court carve-out launches Season 3 Act II's high-stakes three-clock race.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "obvious_cliche_reaction": "Offers to leak encrypted EU ministry files secretly.",
                    "original_chosen_reaction": "Strictly honors EU Article 14 on backend routing — echoing Vogel's Beat 120 distinction — and identifies open 60-day public municipal housing-court arrears dockets outside Article 14's statutory border.",
                    "new_light_reframe": "Rewards procedural precision and lawful empirical craft over thriller shortcuts.",
                    "voice_fingerprint_check": "Austere Swiss-German constitutional precision.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly flow meeting a three-clock institutional crucible completely without manipulation or Bern violations.",
                    "whole_life_pressure": "Preparing to travel down to Washington purely as an unpaid gallery observer next week.",
                    "sensory_perceptions": {"sight": "Sunlight warming Briggs dark Sumatran beside Beat 16's white card and his four chapters", "hearing": "Three transatlantic voices locking cleanly on the municipal bridge", "touch_and_kinesthetics": "Warm stoneware mug", "smell": "Dark Sumatran and cedar", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 1's dark coffee, Beat 16's white card, and Beat 120's Basel mirror"],
                    "emotions": {"surface_emotion": "braced luminous calm", "hidden_underlying_emotion": "deep quiet pride in this unrigged circle"},
                    "needs": ["Support Nora, Miriam, Rachel, Claire, and Hofstetter strictly within his Oct 2028 rail"],
                    "intentions": "Step into Season 3 Act II with zero shortcuts and eyes wide open.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free; grounded, fearless adult parity.",
                    "whole_life_pressure": "Preparing her sworn Feb 3 Washington Senate testimony alongside Stowe's transparent-choice data.",
                    "sensory_perceptions": {"sight": "Beat 16's creased card gleaming in January sun", "hearing": "Hofstetter naming Rotterdam's open 60-day housing dockets", "touch_and_kinesthetics": "Warm ceramic mug under palm", "smell": "Dark Sumatran coffee", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 128 clinking mugs beside this exact card five weeks ago"],
                    "emotions": {"surface_emotion": "luminous razor readiness", "hidden_underlying_emotion": "deep certainty beside Konrad"},
                    "needs": ["Pair Rotterdam's open court dockets with Stowe's human proof before Sunday noon and Wednesday Washington"],
                    "intentions": "Dive straight into the 72-hour public-court proof beside Nora and Prof. Gert.",
                    "internal_monologue": "Seventy-two hours to save six universities, six days to Washington, and open municipal court dockets outside Article Fourteen. Let us get to work.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Fresh Dr. Lindholm confidence locking onto Rotterdam's 60-day municipal court data.",
                    "whole_life_pressure": "72-hour sprint ahead of Sunday noon and Wednesday's sworn Senate testimony.",
                    "sensory_perceptions": {"sight": "Laptop glowing beside Montpelier archive index", "hearing": "Ostrowski's 72-hour warning", "touch_and_kinesthetics": "Fingers poised cleanly on keyboard", "smell": "Dark roast and winter wool", "taste": "Black coffee"},
                    "triggered_memories": ["Beat 131 earning her doctorate without a single NDA"],
                    "emotions": {"surface_emotion": "sharp electric focus", "hidden_underlying_emotion": "exhilaration testing real municipal data against Vermeer"},
                    "needs": ["Pull Rotterdam and Antwerp's 60-day housing-court arrears filings immediately"],
                    "intentions": "Cross-match open European court arrears against Adaptive's Day-30 baseline with Rachel.",
                    "internal_monologue": "Public sixty-day housing-court arrears dockets. Let Thomas Vermeer try slapping EU Article Fourteen onto an open Dutch courthouse.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Dry civic vigilance honoring his forfeited Emeritus supplement with zero regret.",
                    "whole_life_pressure": "Cold morning walk back to Ruth after noon archive hours.",
                    "sensory_perceptions": {"sight": "Snow bright across Montpelier reading windows", "hearing": "Tobias heading cleanly off to Burlington court", "touch_and_kinesthetics": "Sturdy oak desk edge", "smell": "Old bindings and coffee", "taste": "Plain tea"},
                    "triggered_memories": ["Beat 55 forfeiting his pension to keep an institution honest"],
                    "emotions": {"surface_emotion": "dry unyielding steadiness", "hidden_underlying_emotion": "warm pride in every person at this table"},
                    "needs": ["Keep Montpelier's public archive open and clean for Nora's 72-hour sprint"],
                    "intentions": "Help Nora pull Rotterdam's English municipal court index immediately.",
                    "internal_monologue": "An unpaid reading room in Vermont facing Brussels and K Street on open public law. Best retirement job in New England.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Strict Burlington appellate clerkship neutrality maintained flawlessly.",
                    "whole_life_pressure": "Judge Morales's 10:30 AM appellate calendar in Burlington.",
                    "sensory_perceptions": {"sight": "Winter keys in palm", "hearing": "Claire's crisp Boston voice over speaker", "touch_and_kinesthetics": "Warm wool scarf", "smell": "Snow air and coffee", "taste": "Clean water"},
                    "triggered_memories": ["Beat 128 promising Judge Morales a clean clerkship"],
                    "emotions": {"surface_emotion": "warm grounded solidarity", "hidden_underlying_emotion": "quiet confidence in his friends"},
                    "needs": ["Reach Burlington chambers before 10:30 AM with zero conflict of interest"],
                    "intentions": "Leave the case work wholly to them while cheering from Burlington.",
                    "internal_monologue": "Zero clerkship overlap, zero shortcuts, and Montpelier's public library already pulling open European court indexes. Go get them.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Confident that EU Article 14 and the four Consortium presidents locked the board.",
                    "whole_life_pressure": "Flying to Washington Saturday to attend Wednesday's Section 408 Senate Commerce markup.",
                    "sensory_perceptions": {"sight": "Brussels-bound briefing folder in Boston hotel lounge", "hearing": "Boston counsel confirming four Consortium presidents filed the 72-hour ballot", "touch_and_kinesthetics": "Porcelain espresso cup", "smell": "Espresso", "taste": "Dark roast"},
                    "triggered_memories": ["Assuming Article 14 ended Geneva's backend audit cleanly"],
                    "emotions": {"surface_emotion": "serene technocratic satisfaction", "hidden_underlying_emotion": "vigilance ahead of Wednesday's Senate floor"},
                    "needs": ["Secure Sunday's Consortium ratification and see Section 408 clear Senate Commerce Wednesday"],
                    "intentions": "Prepare his Washington Senate Commerce testimony defending Adaptive Retention Scaffolding.",
                    "internal_monologue": "Article Fourteen holds Rotterdam's backend, four university presidents vote Sunday noon, and Section Four-Oh-Eight hits Senate markup Wednesday. Let us see what Boston has left.",
                    "offscreen_activity": "Confirms the four-president 72-hour Consortium ballot and prepares his Washington Senate Commerce testimony defending Adaptive Retention Scaffolding.",
                },
            ],
        },
        "screenplay_beat": {"script": s144},
        "player_handoff": {
            "active_dilemma": "Season 3 Act I Cliffhanger: Four university presidents launch a 72-hour Consortium ratification ballot (Sun Jan 31 noon), EU Article 14 seals Rotterdam's backend while leaving open 60-day municipal housing-court dockets outside its border, and Washington's Feb 3 Senate markup threatens to erase Massachusetts's Audit Board via Section 408.",
            "prompt": "Enter Season 3 Act II (Chunk 12, Beats 145-160): how do Nora, Rachel, Miriam, Claire, Hofstetter, and Ostrowski race Sunday's 72-hour ballot and Wednesday's Washington floor while keeping Konrad's October 2028 Bern rail 100% spotless?",
        },
    }))

    return beats


def append_curated_season3_act1_qa(out_jsonl: Path) -> int:
    """Append high-signal Season 3 Act I (Beats 1-144 cross-season multi-hop, trigger & permanence) QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season3_act1_permanent_cost_ledger",
            "target_entity": "multi_character_permanence_beats_1_to_144",
            "evidence_beats": [55, 120, 121, 129, 131, 135, 141, 144],
            "question": "Verify how Chunk 11 (Beats 129-144) preserves ALL five permanent Season 1-2 institutional costs without any cheap reset.",
            "ground_truth": {
                "konrad_censure_and_ban": "Konrad's October 2028 Bern censure (21 months remaining) and permanent Alder Ridge campus ban stay 100% legally intact: Nora's Jan 22 defense is held off-campus at Montpelier Municipal Civic Hall (Beat 131), Konrad sits 6 feet back at BPL (Beat 135) and outside the glass threshold at Claire's state office (Beat 141), and Geneva/Washington cite strictly his unpaid published preprint (Beats 133, 135, 138, 144).",
                "miriam_zero_triggers": "Miriam Hale (age 25) remains 100% trigger-free across all 16 beats (`active_miriam_triggers: []`).",
                "gert_pension": "Prof. Gert's Emeritus pension supplement remains permanently forfeited; he serves as zero-dollar Honorary Senior Fellow chairing Montpelier's public reading room (Beats 129, 141, 144).",
                "claire_equity_and_public_office": "Claire Hargrove's Meridian equity remains wiped out in Delaware Chancery; she and Rachel operate out of a modest fluorescent-lit Massachusetts state office on public salaries (Beats 135, 141, 143).",
                "tobias_clerkship_firewall": "Tobias Marsh clerks at the Burlington Vermont appellate court under Judge Morales and maintains a strict judicial-clerk neutrality firewall, refusing advocacy and offering only public First Circuit citation pointers (Beats 129, 137, 144).",
            },
        },
        {
            "category": "cross_season_callback_audit",
            "target_entity": "beat_1_16_18_107_120_callbacks_in_season3",
            "evidence_beats": [1, 16, 18, 107, 120, 134, 135, 136, 144],
            "question": "Trace five specific Season 1 and Season 2 callbacks woven functionally into Season 3 Act I (Beats 129-144).",
            "ground_truth": {
                "beat_1_90_10_and_coffee": "Thomas Vermeer twists Miriam's Beat 1 90/10 social-gravity thesis to argue his 48-hour reflective pause saves panicked winter renters from themselves (Beat 136), while openly bought Briggs dark Sumatran coffee anchors Beats 129, 133, 140, and 144.",
                "beat_16_index_card": "Miriam's creased white Ridge Overlook index card rests beside Konrad's monograph chapters and Bern censure order across Beats 132, 133, 139, and 144.",
                "beat_18_basel_co_funding": "Konrad cites Beat 18's Basel 2021-2024 co-funding lesson to plant trg_provost_annex_mirror on Dean Ostrowski (Beat 134), while Vermeer cites Basel's published Beat 18 restitution baseline to prove his code's legality (Beat 136).",
                "beat_107_six_foot_wall": "Konrad honors Beat 107's six-foot BPL windowsill compliance wall in front of Dr. Sabine Hofstetter and Owen Gallagher (Beat 135) and stays outside the glass door at Massachusetts's state audit office (Beat 141).",
                "beat_120_brunner_hash_and_vogel": "Vermeer explicitly condemns Lindqvist's Beat 120 11-minute tampering against Brunner's 14:00:02 CET Basel hash (Beat 136); Gallagher cites Vogel's Beat 120 ruling (Beat 135); and Hofstetter mirrors Beat 120's Zurich-vs-Basel carve-out by identifying open 60-day Rotterdam/Antwerp housing-court dockets outside EU Article 14 (Beat 144).",
            },
        },
        {
            "category": "season3_trigger_architecture_and_collisions",
            "target_entity": "season3_four_triggers_beats_125_to_144",
            "evidence_beats": [125, 126, 129, 134, 136, 138, 142, 143, 144],
            "question": "List all four active/suppressed Season 3 conditional triggers at Beat 144, their targets (confirming zero on Miriam), their live collisions, and which formal legal exceptions fired in Beats 131-143.",
            "ground_truth": {
                "triggers": [
                    "trg_consortium_sunlight_covenant (target: npc_claire_hargrove) — fired Beat 129 & 134 publishing Beacon Hill donor overlaps; suppressed on sub-vendor tables by Suffolk's charitable-trust stay (Beats 131, 136, 140).",
                    "trg_geneva_open_benchmark_rule (target: npc_sabine_hofstetter) — fired Beats 135, 138, 142 demanding live open-baseline tests; suppressed on Rotterdam's backend server by EU Article 14 Sovereign-Infrastructure Encryption Exception #1 (Beat 143).",
                    "trg_provost_annex_mirror (target: npc_carolyne_ostrowski, planted Beat 134, 168h clock) — fired Beats 136, 138, 142, 144 demanding raw click-step attrition logs and confronting the 72-hour four-president bypass ballot.",
                    "trg_scaffolding_falsifiability_duel (target: npc_thomas_vermeer, planted Beat 138, 120h clock) — fired Beats 139, 140, 142 as Vermeer's Day 1-30 sandbox exposed Day-45 deferred fees; suppressed on Day 31-60 backend routing by EU Article 14 Exception #1 (Beat 143).",
                ],
                "miriam_trigger_count": 0,
                "live_collisions": "Collision #1 (Beat 138): Hofstetter x Ostrowski compel Vermeer into the 5-day falsifiability duel; Collision #2 (Beat 142): Hofstetter x Ostrowski x Vermeer collide over Day-45 deferred billing before EU Article 14 Exception #1 locks Rotterdam's backend in Beat 143.",
            },
        },
        {
            "category": "day_45_reporting_horizon_mechanism",
            "target_entity": "obj_day45_residual_audit",
            "evidence_beats": [136, 137, 138, 140, 142, 143, 144],
            "question": "Why did Thomas Vermeer's Rotterdam heating model look superior to Dorchester's 79.5% on Day 30, what hidden mechanism did Rachel Solis and Dr. Nora Lindholm uncover overnight in Beat 140, and how does Dr. Sabine Hofstetter plan to pierce EU Article 14 lawfully in Beat 144?",
            "ground_truth": {
                "day_30_illusion": "On Day 30, Rotterdam genuinely reported 83.1% retention and lower arrears than Dorchester's 79.5% with zero forged timestamps.",
                "day_45_mechanism": "Households clicking opt-out who failed to complete Vermeer's 48-hour second confirmation were silently routed into a 'Deferred Stability Reconciliation Tier' holding billing notices quiet for 30 days and dropping accumulated tariff adjustments and fees onto meters on Day 45, fifteen days after the ministry's 30-day report closed.",
                "lawful_article_14_carveout": "Although Dutch-Belgian ministries classified Day 31-60 tax-offset backend servers under EU Article 14 Sovereign-Infrastructure Encryption (Beat 143), Hofstetter notes in Beat 144 that Article 14 covers backend routing ONLY, NOT Rotterdam and Antwerp's open 60-day public municipal housing-court arrears dockets.",
            },
        },
        {
            "category": "nora_rule9_doctorate_payoff",
            "target_entity": "npc_nora",
            "evidence_beats": [96, 102, 109, 121, 131, 138, 142],
            "question": "Trace Nora Lindholm's doctoral arc from New Haven committee dissolution (Beat 96) through earning her doctorate in Chunk 11 (Beat 131) and using it on the Geneva-Washington floor.",
            "ground_truth": {
                "arc": "After David Chen resigned and dissolved Nora's New Haven committee in Beat 96, Prof. Gert and Margaret Hollis reconstituted an external Rule 9 Montpelier/Amherst/Basel committee (Beats 102, 109) scheduled for Jan 22, 2027 (Beat 121). On Friday Jan 22 in Montpelier Municipal Civic Hall (off Alder Ridge campus so Konrad sits behind the rear rail lawfully), Hollis, Gert, Amherst, and Basel unanimously confer Dr. Nora Lindholm's doctorate with distinction without any Belmont NDA (Beat 131). Armed with her open audit (>11,400 downloads), Dr. Lindholm then pairs with Dr. Rachel Solis to expose Adaptive's Day-45 deferred billing tier live before Geneva and Washington (Beats 140, 142).",
            },
        },
        {
            "category": "season3_act1_cliffhanger_three_clocks",
            "target_entity": "season3_act1_cliffhanger_beat_144",
            "evidence_beats": [141, 143, 144],
            "question": "What exact three grounded institutional clocks converge at the Beat 144 Season 3 Act I cliffhanger heading into Chunk 12 (Beats 145-160)?",
            "ground_truth": {
                "clock_1_consortium_72h_ballot": "Four of six Northeast Consortium university presidents bypassed Provost Carolyne Ostrowski after K Street civic-AI lobbying calls and opened a 72-hour electronic ratification ballot closing Sunday, Jan 31, 2027 at noon on a rewritten $900k 'Interoperability Addendum'.",
                "clock_2_rotterdam_public_court_dockets": "Dr. Sabine Hofstetter identified Rotterdam and Antwerp's open 60-day public municipal housing-court arrears dockets outside EU Article 14, giving Nora, Rachel, and Prof. Gert less than 72 hours to prove Day-45 consumer harm wholly lawfully.",
                "clock_3_washington_section_408_markup": "U.S. Senate Commerce Majority Counsel Owen Gallagher calendared Section 408 Federal Civic-Interface Preemption (which would strip Claire and Rachel's Massachusetts Open Civic Utility Audit Board of interstate jurisdiction) for formal Washington markup on Wednesday, Feb 3, 2027, issuing sworn witness notices to Claire Hargrove, Dr. Nora Lindholm, and Miriam Hale while Konrad sits strictly unpaid behind the public Senate gallery rail.",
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
    needs_chunk_10 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 128:
            needs_chunk_10 = False
    if needs_chunk_10:
        print("=== Rebuilding Chunk 10 checkpoint idempotently (beat_count != 128) ===")
        import build_chunk_10
        build_chunk_10.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 128, f"Expected Chunk 10 checkpoint beat_count == 128, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_129_to_132()
        + build_beats_133_to_136()
        + build_beats_137_to_140()
        + build_beats_141_to_144()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 11, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 11 - Season 3 Act I: The Geneva-Washington Benchmark "
        f"& The Stability Annex (Beats 129-144): {engine.title} ==="
    )
    chunk11_visible_words = 0
    chunk11_dialogue_ratios: list[float] = []
    chunk11_true_dial_ratios: list[float] = []
    chunk11_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=129):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        clean_txt, _, _ = extract_inline_state_changes(beat_json["screenplay_beat"]["script"])
        true_d = _true_dialogue_ratio(clean_txt)
        print(
            f"Beat {offset:03d} | {beat_json['turn_metadata']['in_world_timestamp']} | "
            f"{beat_json['turn_metadata']['scene_title']:30s} | "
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
        chunk11_visible_words += clean_words
        chunk11_dialogue_ratios.append(d_ratio)
        chunk11_true_dial_ratios.append(true_d)
        chunk11_sc_total += sc_count

    assert engine.beat_count == 144, f"Expected 144 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Act I trigger integrity: 4 tracked triggers (2 prior + 2 new), 0 on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_consortium_sunlight_covenant",
        "trg_geneva_open_benchmark_rule",
        "trg_provost_annex_mirror",
        "trg_scaffolding_falsifiability_duel",
    }, f"Unexpected active/suppressed triggers at Beat 144: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append ~140-word Season 3 Act I chronicle summary for Chunk 11 (Beats 129-144)
    engine.arc_summaries.append({
        "chunk_index": 11,
        "beat_range": "129-144",
        "time_span": (
            "2026-12-13T08:30:00Z -> 2027-01-28T09:15:00Z (46d 0h 45m including five-week winter jump to Nora's "
            "Jan 22 defense plus +10h 10m and +9h 05m HBO fade-to-black skips)"
        ),
        "summary": (
            "Season 3 Act I (The Geneva-Washington Benchmark & The Stability Annex): Five weeks later on the eve of "
            "Nora's Rule 9 defense, Claire Hargrove fires trg_consortium_sunlight_covenant publishing Beacon Hill's "
            "donor overlaps as Amherst Provost Carolyne Ostrowski pitches a revised $900k Stability Annex. Off Alder "
            "Ridge campus, Nora earns Dr. Lindholm with unanimous distinction while Adaptive Civic Systems slaps a "
            "Suffolk stay on Claire's sub-vendor tables. Using Beat 18's Basel lesson strictly inside his Oct 2028 "
            "rail, Konrad plants trg_provost_annex_mirror on Ostrowski. In Boston, Dr. Sabine Hofstetter and Senate "
            "Counsel Owen Gallagher confront Brussels Managing Director Thomas Vermeer, who condemns Lindqvist's Beat "
            "120 forgery and twists Beat 1's 90/10 thesis behind 83.1% Day-30 Rotterdam numbers. Hofstetter and "
            "Ostrowski collide live as Konrad's unpaid correction wager plants trg_scaffolding_falsifiability_duel. "
            "Rachel and Nora uncover Vermeer's hidden Day-45 deferred billing fees, triggering Dutch-Belgian EU "
            "Article 14 encryption (Exception #1), K Street's Feb 3 Section 408 Senate preemption markup, a 72-hour "
            "four-president Consortium bypass vote, and Hofstetter's open Rotterdam housing-court docket carve-out."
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
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    total_qa = append_curated_season3_act1_qa(qa_path)
    assert total_qa >= 500, f"Expected >= 500 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=12,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_12_handoff.md",
    )
    season3_act2_launchpad = """
---

## 3. Season 3 Act I Settled Ledger & Act II Launchpad (Entering Beat 145)

- **Cumulative Status:** **144 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-01-28T09:15:00Z`, 105 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** + **Season 3 Act I [Beats 129-144]**).
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Two-year Swiss federal censure intact through **October 2028** (~21 months left); permanent Alder Ridge campus ban & `obj_konrad_appeal_waiver` respected completely (attended Nora's Jan 22 defense off-campus in Montpelier, held Beat 107's six-foot BPL wall, sat outside Claire's state audit office glass door, and attends Washington Feb 3 strictly unpaid behind the public Senate gallery rail). Four completed chapters of *On Social Gravity and Unrigged Choice* circulate as unpaid open preprint.
  2. **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)**. Invited as a sworn Washington Senate Commerce witness for Feb 3 alongside Stowe's transparent-choice benchmark.
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited**; runs Montpelier's off-campus public reading room as zero-dollar Honorary Senior Fellow and exposed K Street's backchannel calls to two Consortium university presidents.
  4. **Claire Hargrove (`npc_claire_hargrove`, age 41) & Rachel Solis (`npc_rachel_solis`, age 34):** Claire's Meridian equity remains **permanently wiped out in Delaware Chancery**; both work on modest public salaries in Massachusetts's fluorescent-lit Open Civic Utility Audit Board suite (Dorchester holding **79.5%** across January cold snaps with zero deferred fees). Their board now faces existential threat from **Section 408 Federal Civic-Interface Preemption** on Feb 3.
  5. **Dr. Nora Lindholm (`npc_nora`, age 24):** Awarded her external **Rule 9 doctorate with unanimous distinction** on Jan 22 (Beat 131, zero Belmont NDA, replication audit >11,400 downloads). Co-uncovered Adaptive's **Day-45 Deferred Stability Reconciliation Tier** overnight beside Rachel Solis (Beat 140).
  6. **Tobias Marsh (`npc_tobias`, age 26):** Clerking at the **Burlington Vermont Appellate Court** under Judge Morales with a strict judicial-clerk neutrality firewall (zero advocacy; only public First Circuit citation pointers).
- **Fresh Season 3 Adult Cast (Grounded, Morally Complex, Zero Promptonyms):**
  - **Dr. Sabine Hofstetter (`npc_sabine_hofstetter`, 53):** Swiss-EU Digital Governance Rapporteur; respects EU Article 14 strictly while pinpointing Rotterdam & Antwerp's open 60-day municipal housing-court arrears dockets outside Article 14.
  - **Provost Carolyne Ostrowski (`npc_carolyne_ostrowski`, 56):** Northeast Interstate Consortium Executive Chair; pragmatic academic realist fighting to save 12 doctoral fellowships without signing a corporate muzzle, now bypassed by four university presidents.
  - **Thomas Vermeer (`npc_thomas_vermeer`, 48):** Managing Director of Brussels's **Adaptive Civic Systems**; legally spotless paternalistic technocrat who severed Lindqvist before Bern, twisted Beat 1's 90/10 thesis behind 83.1% Day-30 Rotterdam retention, and sheltered Day 31-60 backend routing behind Dutch-Belgian EU Article 14 encryption.
  - **Owen Gallagher (`npc_owen_gallagher`, 44):** U.S. Senate Commerce Subcommittee Senior Majority Counsel; unsentimental Hill realist stung by Vermeer's Day-45 omission, granting Claire, Nora, and Miriam sworn Feb 3 witness seats while demanding hard unsealed proof outside EU Article 14 to kill Section 408.
- **Four Active/Suppressed Season 3 Triggers Entering Chunk 12 (ZERO on Miriam!):**
  1. `trg_consortium_sunlight_covenant` (`suppressed`, target: `npc_claire_hargrove`) — Suffolk's 7-day charitable-trust stay holds sub-vendor tables while Claire fights Section 408 in Washington.
  2. `trg_geneva_open_benchmark_rule` (`suppressed`, target: `npc_sabine_hofstetter`) — Rotterdam's backend server locked under EU Article 14 Exception #1, yet open 60-day housing-court arrears dockets lie outside Article 14.
  3. `trg_provost_annex_mirror` (`active`, target: `npc_carolyne_ostrowski`) — Facing an emergency **72-hour four-president bypass ballot** closing **Sunday, Jan 31, 2027 at noon** on the rewritten $900k *Interoperability Addendum*.
  4. `trg_scaffolding_falsifiability_duel` (`suppressed`, target: `npc_thomas_vermeer`) — Backend Day 31-60 turnover paused under EU Article 14 Exception #1, primed to collide with Rotterdam's open housing-court arrears dockets in Washington!
- **Three Converging Season 3 Act II Clocks (Chunk 12, Beats 145-160):**
  1. **72 Hours (Sun Jan 31 Noon):** Cross-match Rotterdam & Antwerp's open 60-day municipal housing-court arrears dockets against Adaptive's Day-30 dashboard to stop the four-president Consortium bypass ballot.
  2. **6 Days (Wed Feb 3 Morning, Washington D.C.):** Sworn Senate Commerce Subcommittee hearing on **Section 408 Federal Preemption** — Claire, Dr. Nora Lindholm, and Miriam face Thomas Vermeer before Owen Gallagher while Konrad observes strictly unpaid behind the public gallery rail.
  3. **Suffolk Stay Expiration & EU Inquiry Charter:** Resolve whether unsealed open-court proof collapses both Suffolk's continuance and Adaptive's European trade-secret defense.
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season3_act2_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_11_beats": 16,
        "chunk_11_visible_words": chunk11_visible_words,
        "chunk_11_avg_dialogue_ratio": round(sum(chunk11_dialogue_ratios) / len(chunk11_dialogue_ratios), 3),
        "chunk_11_avg_true_dialogue_ratio": round(sum(chunk11_true_dial_ratios) / len(chunk11_true_dial_ratios), 3),
        "chunk_11_inline_state_changes": chunk11_sc_total,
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
        "arc_summary_chunk11_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_11.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_12_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 11 (SEASON 3 ACT I) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
