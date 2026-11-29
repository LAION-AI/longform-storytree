"""Build, validate, fold, and export Chunk 15 - Season 4 Act I: Referee B
& Northstar Actuarial (Beats 193-208) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 14 checkpoint (beat_count == 192), rebuilding Chunk 14 first
if world_state.json is absent or not at beat 192.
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


def build_beats_193_to_196() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 193-196 (Episode 15: The Blind Referee & The Copay Cliff)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 193: Mon Mar 8, 2027 - 9:15 AM | Montpelier Public Reading Room | "Three Weeks of Quiet Mail"
    # =========================================================================
    p193 = (
        "Advancing twenty-two days past Valentine's Sunday across three quiet late-winter weeks of open monograph "
        "proofs and honest silence to 9:15 AM Monday, March eighth inside Montpelier's sunlit municipal public reading "
        "room wholly off Alder Ridge campus grounds, I lay two steaming mugs of openly bought Briggs dark Sumatran "
        "coffee beside the paper store receipt, Beat Sixteen's creased white index card, and my intact October 2028 "
        "Bern censure order with nineteen honest months still remaining. Setting the freshly stamped Cambridge return "
        "envelope from New England University Press squarely face-up between Prof. Gert, wholly trigger-free Miriam, "
        "and Dr. Nora Lindholm as Claire Hargrove and Dr. Rachel Solis connect live from Massachusetts's expanded "
        "four-city Open Audit Board, I stay completely inside my unpaid author rail and listen as both three-week "
        "Season Four clocks answer at once."
    )
    s193 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - MORNING",
        "",
        "Bright March sunlight slants over melting snow onto oak reading tables. Steam rises from Briggs dark Sumatran coffee beside Konrad's intact Bern censure order and a Cambridge university-press envelope as Prof. Gert, Miriam, and Nora gather around Claire Hargrove and Rachel Solis on speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "crisp_early_march_sunlight_across_municipal_oak",
                "atmosphere": "twin_season_4_responses_landing_three_weeks_after_brussels",
            },
            cause="Season 4 Act I opens three weeks after Beat 192 with simultaneous Cambridge press and Boston health-plan clashes",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_press_excision_ultimatum",
            magnitude=50,
            changes={
                "ownership_possession": "new_england_university_press_editor_evelyn_park_sent_to_pc_konrad",
                "spatial_location": "montpelier_reading_room_oak_table",
                "functional_or_digital_state": "fourteen_day_editorial_ultimatum_requiring_deletion_of_chapters_3_and_4_citing_oct_2028_bern_censure_or_manuscript_withdrawal",
            },
            cause="New England University Press refuses to overrule anonymous Referee B and issues a 14-day excision ultimatum",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_monograph_open_referee_clause",
            trigger_id="trg_monograph_open_referee_clause",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Press excision ultimatum fires Dr. Nora Lindholm's Open Referee Replication Rule",
        ),
        "",
        "NORA",
        "Three quiet weeks of teaching my NDA-free Six-University econometrics seminar, twenty-one thousand audit downloads, and THIS is what New England University Press mailed back from Cambridge? Read Senior Acquisitions Editor Dr. Evelyn Park's second paragraph aloud, Arthur: 'Following internal review of Referee B's ethics objection citing the author's active October 2028 Swiss federal censure, the Press grants fourteen days either to excise Chapters Three and Four from On Social Gravity and Unrigged Choice or withdraw the manuscript.'",
        "Notice she STILL did not identify one mathematical error across eighty pages of empirical derivations! Under my open-referee rule, I am taking my blind methodological variance check and our full Six-University replication appendix straight down to Cambridge tomorrow morning at ten-thirty. Zero consulting fees for Konrad, strictly open academic math!",
        "",
        "PROF. GERT",
        "Careful with Evelyn Park before you charge through Cambridge swinging charts, Nora. I served on two textbook committees with Evelyn; she is fifty-two, sharp as cold iron, and fiercely protective of double-blind peer review. You will NOT bluff her with indignation. Claire, how did State Street fare with Northstar Actuarial Group?",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Morning, Montpelier, and keep your coffee hot because our expanded four-city utility board is humming at seventy-nine-point-four percent across Worcester, Springfield, and Lowell while Northstar Actuarial Group just slammed a brick wall straight in our face! Ten minutes ago Northstar's outside counsel rejected our sunlight inquiry outright, citing Massachusetts General Laws Chapter One-Seventy-Six-J. Their exact sentence: Massachusetts's Open Civic Utility Audit Board has ZERO statutory jurisdiction over state-subsidized health plans! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_health_tier_sunlight_rule",
            trigger_id="trg_health_tier_sunlight_rule",
            magnitude=50,
            changes={"activation_status": "active -> firing"},
            cause="Northstar Actuarial Group invokes Chapter 176J jurisdictional wall and clinical secrecy, firing Claire's Patient Tier Sunlight Rule",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Worse still, Martha Delgado, Chief Rate Examiner at the Massachusetts Division of Insurance, just summoned Claire to a blunt two-fifteen PM jurisdictional conference in Boston tomorrow alongside Northstar's Chief Actuary, Julian Ferrara! And read what Ferrara filed on the public docket: he claims Northstar's Clinical Adherence Nudges for consenting working adults aged twenty-five to sixty-four save Massachusetts Health Connector sixty-two million dollars a year in avoided emergency visits!",
        "",
        "MIRIAM",
        "Two razor-sharp rooms waiting in Boston and Cambridge tomorrow, both hiding behind real law instead of cheap fraud: Dr. Evelyn Park defending double-blind editorial bylaws at ten-thirty, and Martha Delgado guarding insurance jurisdiction beside Julian Ferrara's sixty-two-million-dollar claim at two-fifteen. Nineteen honest months still untouched on Bern, Arthur's pension still gone, two Amherst fellows still deferred until autumn, and Tobias stops by across from Briggs at two-twenty strictly off-clock. Let us compare both binders before we drive south tonight.",
    ])
    beats.append((p193, {
        "turn_metadata": {
            "beat_id": 193,
            "scene_title": "Three Weeks of Quiet Mail",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-03-08T09:15:00Z",
            "in_world_day_label": "Monday, Mar 8, 2027 - 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "22 days 33 minutes",
            "calendar_check": "Advances monotonically +22d 33m from 2027-02-14T08:42:00Z (Sun Feb 14) to 2027-03-08T09:15:00Z (Mon Mar 8, 2027); 19 months remaining on Konrad's Oct 2028 Bern censure.",
            "why_cut_here": "Opens Season 4 Act I three weeks post-Brussels with both grounded fronts firing simultaneously: Dr. Evelyn Park's 14-day press excision ultimatum on Chapters 3-4 and Northstar Actuarial Group's Chapter 176J jurisdictional wall + $62M health-pool savings claim.",
            "dramaturgy_pulse": {
                "beat_function": "inciting_incident",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants New England University Press to audit Chapters 3-4 mathematically instead of bowing to Referee B; Claire wants state-subsidized Massachusetts health plans to disclose aggregate tier-dropout denominators despite lacking utility-statute standing.",
                    "what_if_they_fail": "Chapters 3-4 of Konrad's monograph get excised under his Bern censure in 14 days, and Northstar keeps shifting adult chronic-care enrollees into higher copays behind clinical secrecy.",
                    "why_now": "Both formal institutional rejections just landed Monday morning ahead of Tuesday's back-to-back 10:30 AM Cambridge and 2:15 PM Boston DOI sessions.",
                },
                "value_charge_flip": "season_4_opening_momentum: calm_post_brussels_truce -> twin_statutory_and_editorial_walls",
                "active_opposition_and_clock": "14-day New England University Press excision ultimatum + Tuesday 10:30 AM Cambridge / 2:15 PM Boston DOI hearings.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Unlike Martin Lindqvist's fraud or Vermeer's heating tariffs, both new adversaries hide behind genuine institutional protections: double-blind university-press peer review and Chapter 176J health-insurance statutory boundaries.",
            "pressure_and_dilemma": "Pushing aggressively risks making Dr. Evelyn Park reject the monograph on editorial principle and making DOI Chief Examiner Martha Delgado throw Claire Hargrove's Utility Board out of insurance jurisdiction.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Press's 14-day excision ultimatum citing Konrad's intact Oct 2028 censure fires Nora's Open Referee Replication Rule.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Northstar's Chapter 176J jurisdictional refusal and clinical secrecy claim fires Claire's Patient Tier Sunlight Rule.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Dr. Evelyn Park gave Konrad 14 days to cut Chapters 3-4 or withdraw", "Referee B cited Konrad's Oct 2028 censure without naming a mathematical flaw", "Northstar Actuarial Group invoked Chapter 176J against Claire"],
                    "falsely_believes": ["Showing Dr. Evelyn Park an airtight replication appendix will make the Press immediately override Referee B"],
                    "hides": ["Sharp impatience ready to turn her new Six-University title into immediate leverage"],
                    "must_not_know": ["That Julian Ferrara's own actuarial macro notation matches Referee B's critique until Beat 194"],
                    "nested_tom": ["Nora believes Prof. Gert is underestimating how angry academic economists will be if a press censors valid math"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Worcester, Springfield, and Lowell utility boards are running at 79.4%", "Northstar invoked Chapter 176J against her Utility Board", "DOI Chief Examiner Martha Delgado summoned her and Julian Ferrara for Tuesday 2:15 PM"],
                    "falsely_believes": ["Her Six-State utility reputation will persuade Martha Delgado to grant joint audit standing easily"],
                    "hides": ["Quiet unease seeing Ferrara's $62M public ER-savings forecast on the docket"],
                    "must_not_know": ["How fiercely territorial Martha Delgado is about Chapter 176J insurance jurisdiction"],
                    "nested_tom": ["Claire believes Rachel's zero-PII protocol gives her clean footing inside Boston's DOI"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Konrad has 19 honest months left on Bern and permanent Alder Ridge ban intact", "Tuesday brings two separate institutional walls in Cambridge and Boston"],
                    "falsely_believes": ["Tuesday's meetings will remain exploratory rather than immediately hostile"],
                    "hides": ["Calm deep steadiness seeing Konrad completely unruffled by another press ultimatum"],
                    "must_not_know": ["Who specifically sits behind Referee B's commercial actuarial formatting"],
                    "nested_tom": ["Miriam believes Prof. Gert's warning about Dr. Evelyn Park is worth ten times Nora's speed"],
                },
            },
            "cause_and_effect": "Beat 192 Sunday morning Season 3 curtain -> Because three weeks of formal filings drew both New England University Press's 14-day excision ultimatum and Northstar Actuarial Group's Chapter 176J jurisdictional refusal -> Both Season 4 triggers fire simultaneously, pulling the circle toward Tuesday's dual Cambridge and Boston showdowns.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Dismisses the Cambridge press editor as a corporate sellout immediately.",
                    "original_chosen_reaction": "Warns Nora sharply that Dr. Evelyn Park is genuinely principled about double-blind peer review and cannot be browbeaten.",
                    "new_light_reframe": "Signals immediately that Season 4's new cast consists of formidable, morally grounded institutional professionals rather than cartoons.",
                    "voice_fingerprint_check": "Dry veteran academic respect ('sharp as cold iron', 'you will not bluff her with indignation').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded equilibrium honoring nineteen remaining months on Bern's October 2028 rail with zero bitterness over the press ultimatum.",
                    "whole_life_pressure": "Packing clean proofs and self-paid travel receipts for tonight's drive down Interstate 89 to Cambridge.",
                    "sensory_perceptions": {"sight": "Fresh Cambridge postmark beside Beat 16's creased card and Briggs coffee receipt", "hearing": "Claire and Rachel's sharp Boston voices over municipal speakerphone", "touch_and_kinesthetics": "Warm stoneware mug steady against his palm", "smell": "Coarse-grind dark Sumatran coffee and dry library oak", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 14 seeing Nora strip PDF metadata off Martin Lindqvist's Econometrica referee report five months ago"],
                    "emotions": {"surface_emotion": "composed observant calm", "hidden_underlying_emotion": "sharp intellectual curiosity over how two seemingly separate Boston institutions just moved on the same morning"},
                    "needs": ["Compare Nora's variance sheet with Northstar's public Health Connector filings before leaving Vermont"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause firing briskly alongside pride in her newly won Six-University Lectureship.",
                    "whole_life_pressure": "Rescheduling Wednesday's sophomore econometrics office hours at Amherst via email before driving south.",
                    "sensory_perceptions": {"sight": "Dr. Evelyn Park's crisp embossed Cambridge letterhead on oak", "hearing": "Prof. Gert cautioning her not to treat Evelyn Park like Walter Penn", "touch_and_kinesthetics": "Binder tabs crisp beneath her thumb", "smell": "Fresh toner and Briggs coffee", "taste": "Sharp black espresso"},
                    "triggered_memories": ["Beat 14 when an anonymous referee used institutional leverage to bury her own incentive-distortion paper"],
                    "emotions": {"surface_emotion": "clipped indignant focus", "hidden_underlying_emotion": "guarded respect for Prof. Gert's warning about Evelyn Park"},
                    "needs": ["Audit Northstar's public rate filings beside Referee B's LaTeX critique before Tuesday 10:30 AM"],
                    "intentions": "Meet Tobias off-clock across from Briggs at 2:20 PM, then cross-check Referee B's mathematical notation against Rachel's Boston files.",
                    "internal_monologue": "Fourteen days to gut Chapters Three and Four without citing a single broken equation. Fine, Arthur, I will keep my temper in Cambridge, yet Evelyn Park is still going to read our replication proof.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran archival instincts humming calmly while carrying his permanently forfeited Emeritus pension without regret.",
                    "whole_life_pressure": "Ruth's March town-meeting committee draft sitting on his kitchen counter back home.",
                    "sensory_perceptions": {"sight": "March meltwater glistening down tall municipal glass", "hearing": "Rachel naming Chief Examiner Martha Delgado and Julian Ferrara", "touch_and_kinesthetics": "Steel-rimmed spectacles resting firm across his nose", "smell": "Old bindings and dark coffee", "taste": "Warm Sumatran"},
                    "triggered_memories": ["Serving alongside Dr. Evelyn Park on a university-press ethics panel six years ago"],
                    "emotions": {"surface_emotion": "dry weathered steadiness", "hidden_underlying_emotion": "keen relish watching a brand-new Massachusetts statutory puzzle take shape"},
                    "needs": ["Pull Massachusetts Chapter 176J rate-filing statutes on the public terminal while the group drives south"],
                    "intentions": "Warn Nora straight about Evelyn Park and start mining Chapter 176J public insurance archives for Claire.",
                    "internal_monologue": "Utility boards do not march into the Division of Insurance without statutory teeth. Let me read Chapter One-Seventy-Six-J tonight before Martha Delgado eats Claire alive.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; zero anxiety facing two fresh, genuinely complex institutional adversaries.",
                    "whole_life_pressure": "Sending final copyedits on Chapter Five of her Vermont dissertation before leaving for Cambridge tonight.",
                    "sensory_perceptions": {"sight": "Konrad's calm hands resting beside his intact Bern slip and Beat 16's card", "hearing": "Ferrara's $62M avoided-ER figure sounding starkly plausible over speakerphone", "touch_and_kinesthetics": "Warm wool cuff soft against her wrist", "smell": "Briggs Sumatran and cedar", "taste": "Clean dark coffee"},
                    "triggered_memories": ["Beat 136 hearing Thomas Vermeer first quote 83.1% Rotterdam heating numbers in Copley Atrium"],
                    "emotions": {"surface_emotion": "clear-eyed grounded poise", "hidden_underlying_emotion": "quiet determination to test Ferrara's $62M claim honestly rather than reflexively dismissing it"},
                    "needs": ["Keep everyone's eyes on hard empirical denominators rather than personal grievance"],
                    "intentions": "Walk across to the corner cafe at 2:20 PM for Tobias's off-clock drop-off and dissect Ferrara's public filing with Nora.",
                    "internal_monologue": "Sixty-two million dollars in avoided emergency visits is not a cheap cartoon slogan. Good. Let us see what happens inside that denominator when real working adults miss screen three.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule firing briskly inside her State Street audit office.",
                    "whole_life_pressure": "Onboarding two newly hired civil-service analysts in Worcester and Lowell before leaving for tomorrow's DOI conference.",
                    "sensory_perceptions": {"sight": "Northstar's crisp Chapter 176J rejection letter beside four thriving city utility ledgers", "hearing": "Rachel's keyboard clacking across Massachusetts Health Connector PDFs", "touch_and_kinesthetics": "Cold coffee mug beside a stack of statutory binders", "smell": "Office toner and winter radiator dust", "taste": "Plain water"},
                    "triggered_memories": ["Beat 168 learning not to bluff a territorial state official"],
                    "emotions": {"surface_emotion": "steely regulatory drive", "hidden_underlying_emotion": "sharp frustration hitting a real statutory border between utilities and insurance"},
                    "needs": ["Find clean public-interest standing before facing Martha Delgado at 2:15 PM tomorrow"],
                    "intentions": "Transmit Northstar's public Massachusetts Health Connector filings to Nora and prepare with Rachel for Martha Delgado.",
                    "internal_monologue": "Northstar is right about one ugly thing: my charter says civic utilities, not health plans. Martha Delgado is going to slice us to ribbons unless we bring real Chapter One-Seventy-Six-J math.",
                    "offscreen_activity": "Uploads Northstar Actuarial Group's public Massachusetts Health Connector rate summaries to Montpelier's shared public link and reviews DOI hearing rules with Rachel Solis.",
                },
            ],
        },
        "screenplay_beat": {"script": s193},
        "player_handoff": {
            "active_dilemma": "Three weeks after Brussels, New England University Press just issued a 14-day ultimatum to cut Chapters 3-4 of your monograph citing Bern's intact censure, while Northstar Actuarial Group invoked Chapter 176J jurisdiction and a $62M ER-savings claim ahead of Tuesday's Boston DOI session.",
            "prompt": "Walk across to the Montpelier corner cafe opposite Briggs at 2:20 PM for Tobias's off-clock statutory drop-off and inspect Rachel's Northstar filings beside Referee B's critique with Nora and Miriam.",
        },
    }))

    # =========================================================================
    # BEAT 194: Mon Mar 8, 2027 - 2:20 PM | Montpelier Corner Cafe | "The Actuarial Fingerprint"
    # =========================================================================
    p194 = (
        "Advancing five hours and five minutes into bright afternoon snowmelt at 2:20 PM inside the warm wooden back "
        "booth of Montpelier's corner cafe directly across from Briggs Coffee Roasters, I keep my hands folded beside "
        "my closed preprint and intact October 2028 Bern censure slip as Tobias Marsh stops by for ninety seconds "
        "strictly off-clock en route from Burlington appellate chambers to drop off a public printed copy of "
        "Massachusetts Chapter One-Seventy-Six-J without offering one word of legal advice. Once Tobias steps back "
        "into the March sun, I watch Dr. Nora Lindholm spread Rachel Solis's downloaded Northstar public actuarial "
        "white paper directly beside Referee B's anonymous critique of my unpublished Chapter Four page one-eighteen."
    )
    s194 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - AFTERNOON",
        "",
        "Melting icicles flash across Briggs Coffee Roasters opposite the window. Tobias sets a bound public statute book gently beside Miriam's cup, keeping his overcoat buttoned while Konrad rests both palms flat beside his intact Bern slip. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=25,
            changes={
                "location": "montpelier_corner_cafe",
                "social_relational": "honoring_first_circuit_clerkship_firewall_strictly_delivering_public_statute_print",
            },
            cause="Tobias drops off public Massachusetts Chapter 176J statute text off-clock without giving legal advice",
        ),
        "",
        "TOBIAS",
        "Ninety seconds flat on my way back to Burlington, everyone, and zero legal opinions from an incoming First Circuit clerk! Judge Morales signed my federal background packet this morning, so my firewall stays granite. That green volume is strictly the public Massachusetts General Laws Chapter One-Seventy-Six-J print straight off the state library shelf; hand it to Claire tomorrow before she walks into Martha Delgado's room. Good luck in Cambridge, Nora, Miriam, Konrad. Buy Ruth a maple pastry on your way out!",
        "",
        "Tobias waves once and vanishes into crisp March glare. Nora immediately flips Referee B's report straight beside Julian Ferrara's downloaded 2025 Northstar white paper, freezing over a single Greek subscript. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_alpha_m_notation_match",
            magnitude=75,
            changes={
                "ownership_possession": "npc_nora_matched_side_by_side_on_montpelier_cafe_table",
                "spatial_location": "montpelier_cafe_back_booth_table",
                "functional_or_digital_state": "referee_b_critique_of_unpublished_chapter_4_page_118_uses_nonstandard_symbol_alpha_m_matching_julian_ferrara_2025_northstar_actuarial_paper",
            },
            cause="Nora discovers non-standard actuarial migration symbol alpha_m linking Referee B's critique to Northstar Chief Actuary Julian Ferrara's methodology",
        ),
        "",
        "NORA",
        "Hold everything, Miriam and Konrad! Stop reading the prose of Referee B's attack on Chapter Four, page one-eighteen, and stare at the mathematical notation on line nine! Standard behavioral economists write opt-out elasticity with lowercase eta or lambda. Referee B wrote 'alpha subscript m' for 'adherence migration elasticity'!",
        "Now look three inches to your right at the 2025 Society of Actuaries working paper Rachel just downloaded off Massachusetts Health Connector's public docket! Author: Julian Ferrara, Fellow of the Society of Actuaries, Chief Actuary of Northstar Actuarial Group! Page fourteen defines his proprietary behavioral copay-tier parameter using the EXACT non-standard macro 'alpha subscript m'!",
        "",
        "MIRIAM",
        "Slow down two heartbeats, Nora, before you turn a notation match into a courtroom accusation. Look closely at what Northstar's public Health Connector sheet actually describes: consenting working adults aged twenty-five to sixty-four managing routine hypertension or adult-onset diabetes. If an enrolled adult misses a three-screen quarterly 'Clinical Adherence Check-In,' Northstar automatically shifts their monthly prescription copay from fifteen dollars up to sixty-five dollars! ",
        "Wait: we do NOT have proof yet that Julian Ferrara personally sat as Referee B. He could have co-authored with a university actuary, or one of his consulting fellows could be on Dr. Evelyn Park's press list. Walk into Cambridge tomorrow shouting Julian Ferrara's name without hard conflict proof, and Evelyn Park shuts her door permanently under double-blind confidentiality.",
        "",
        "NORA",
        "Fair check, Miriam, and thank you for pulling my reins before Route Eighty-Nine. I will NOT name Julian Ferrara inside Evelyn Park's conference room tomorrow. Instead, I lay my blind methodological variance check and our Six-University replication appendix straight across her mahogany table proving Chapters Three and Four hold clean to four decimals, and I note strictly in open academic prose that Referee B's 'alpha subscript m' macro comes out of commercial health-actuarial pricing literature rather than comparative psychology! Let Dr. Evelyn Park ask her own referee who pays their retainer!",
    ])
    beats.append((p194, {
        "turn_metadata": {
            "beat_id": 194,
            "scene_title": "The Actuarial Fingerprint",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-03-08T14:20:00Z",
            "in_world_day_label": "Monday, Mar 8, 2027 - 2:20 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 5 minutes",
            "calendar_check": "Advances monotonically +5h 5m from 2027-03-08T09:15:00Z to 2027-03-08T14:20:00Z (Mon Mar 8 afternoon).",
            "why_cut_here": "Delivers Tobias's spotless First Circuit clerkship cameo and Nora's forensic discovery of the non-standard alpha_m actuarial notation linking Referee B's Chapter 4 critique to Julian Ferrara's commercial health-pricing literature, while Miriam enforces strict epistemic discipline against over-claiming.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora wants to connect Referee B directly to Northstar Actuarial Group; Miriam wants Nora to stick strictly to verifiable mathematical provenance so Dr. Evelyn Park does not slam double-blind bylaws shut.",
                    "what_if_they_fail": "Accusing Ferrara prematurely violates double-blind norms and hands Evelyn Park an excuse to reject Konrad's book outright.",
                    "why_now": "Twenty hours before Tuesday's 10:30 AM Cambridge editorial meeting.",
                },
                "value_charge_flip": "epistemic_leverage: blind_anonymous_block -> forensic_actuarial_signature_spotted",
                "active_opposition_and_clock": "14-day Cambridge press excision clock + Tuesday 10:30 AM editorial review with Dr. Evelyn Park.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Referee B's `alpha_m` notation strongly links the anonymous monograph suppression to Northstar Actuarial Group's copay-tier pricing model, yet circumstantial notation alone cannot compel a principled university-press editor to breach double-blind peer review.",
            "pressure_and_dilemma": "Expose too much speculation and alienate Dr. Evelyn Park; stay too passive and lose Chapters 3-4 to an undisclosed commercial conflict.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora locks the exact alpha_m methodological variance comparison into her Six-University replication appendix without naming Ferrara prematurely.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Tobias's public Chapter 176J statute book heads south to Boston for Claire ahead of Tuesday's 2:15 PM DOI session.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Referee B's critique of unpublished Chapter 4 page 118 uses non-standard symbol alpha_m", "Julian Ferrara's 2025 Northstar paper defines adherence migration elasticity as alpha_m", "Northstar bumps consenting working adults aged 25-64 from $15 to $65 copays after missed three-screen check-ins"],
                    "falsely_believes": ["Showing Park the commercial actuarial notation match will immediately trigger a press conflict audit"],
                    "hides": ["Electric intellectual thrill realizing both Season 4 fronts share the same hidden equation"],
                    "must_not_know": ["Whether Julian Ferrara personally wrote Referee B's report or collaborated with a paid advisory board editor"],
                    "nested_tom": ["Nora believes Miriam saved her from blowing up tomorrow's Cambridge meeting by keeping Ferrara's name off the table"],
                },
                "npc_tobias": {
                    "knows": ["Judge Morales signed his First Circuit federal background packet this morning", "He gave zero legal opinions and stayed strictly within off-clock statute delivery"],
                    "falsely_believes": ["Chapter 176J will keep him wholly out of Boston's spring docket"],
                    "hides": ["Warm quiet pride keeping his clerkship firewall spotless while still helping old friends read public law"],
                    "must_not_know": ["That Nora just matched Referee B's alpha_m macro to Julian Ferrara"],
                    "nested_tom": ["Tobias believes Claire will read Chapter 176J cover to cover before facing Martha Delgado"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "alpha_m links Referee B's critique to commercial health-actuarial pricing literature", "Northstar targets adult 25-64 hypertension and diabetes copay tiers ($15 -> $65)"],
                    "falsely_believes": ["Dr. Evelyn Park will treat Nora's methodological variance check calmly without hostility"],
                    "hides": ["Quiet protective focus ensuring Konrad's clean manuscript is never tarnished by sloppy tactics"],
                    "must_not_know": ["That two of Dr. Evelyn Park's medical-policy advisory board editors sit on Northstar's paid council"],
                    "nested_tom": ["Miriam believes Konrad already saw the Beat 14 Econometrica parallel the instant Nora pointed at alpha_m"],
                },
            },
            "cause_and_effect": "Beat 193 twin Monday rejections -> Because Nora cross-checked Referee B's Chapter 4 page 118 critique against Rachel's downloaded Northstar filing -> The shared non-standard alpha_m actuarial notation exposes a hidden commercial nexus between both Season 4 fronts, shaping Nora's restrained Cambridge strategy.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Celebrates immediately that they caught the villain red-handed and urges Nora to leak Ferrara's name.",
                    "original_chosen_reaction": "Enforces rigorous empirical restraint, distinguishing a notation match from proof of identity so Dr. Evelyn Park cannot dismiss them as reckless.",
                    "new_light_reframe": "Elevates the peer-review mystery into authentic academic forensics rather than melodrama.",
                    "voice_fingerprint_check": "Measured empirical ethnographer discipline ('Slow down two heartbeats', 'without hard conflict proof').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-sharp recall of Beat 14's Econometrica metadata parallel tempered by Season 3's disciplined preference for open proof over backroom gambits.",
                    "whole_life_pressure": "Three-hour late-afternoon drive south down Interstate 89 to Cambridge ahead of rush hour.",
                    "sensory_perceptions": {"sight": "The matching Greek symbol alpha_m sitting side by side across two crisp printed sheets", "hearing": "Tobias's brisk departing boots and Nora's crisp mathematical cadence", "touch_and_kinesthetics": "Green Chapter 176J volume cool beneath his elbow", "smell": "Roasting beans drifting across State Street from Briggs", "taste": "Dark Sumatran finish"},
                    "triggered_memories": ["Beat 14 standing under wet Alder Ridge portico mist when Nora uncovered Martin Lindqvist's Econometrica metadata"],
                    "emotions": {"surface_emotion": "cool analytical stillness", "hidden_underlying_emotion": "deep quiet satisfaction watching Nora and Miriam operate as formidable self-policing scholars"},
                    "needs": ["Prepare for Dr. Evelyn Park's 10:30 AM editorial review strictly inside Bern's unpaid-author rail"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause driving sharp econometric detective rigor.",
                    "whole_life_pressure": "Uploading her blind methodological variance preprint draft onto her laptop before driving south.",
                    "sensory_perceptions": {"sight": "Identical alpha_m notation staring back off page 118 and page 14", "hearing": "Miriam's calm voice grounding her before she overreaches", "touch_and_kinesthetics": "Fountain pen clicking briskly against her yellow legal pad", "smell": "Warm coffee and damp March wool", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 14 discovering M. Lindqvist's tag inside her own rejected referee PDF"],
                    "emotions": {"surface_emotion": "electric disciplined precision", "hidden_underlying_emotion": "genuine gratitude that Miriam kept her from naming Ferrara early"},
                    "needs": ["Present an unassailable blind mathematical replication packet to Dr. Evelyn Park tomorrow at 10:30 AM"],
                    "intentions": "Pack the replication appendix, Chapter 176J statute book, and head south to Cambridge tonight.",
                    "internal_monologue": "Alpha subscript m on page one-eighteen of Konrad's unpublished Chapter Four and page fourteen of Julian Ferrara's white paper. Fine, Miriam, no names tomorrow. Let the notation burn through Evelyn Park's polite armor all by itself.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp ethnographic respect for evidentiary limits.",
                    "whole_life_pressure": "Checking Route 89 road conditions on her phone before packing two overnight bags.",
                    "sensory_perceptions": {"sight": "Afternoon sun gleaming across Briggs's green awning opposite the cafe", "hearing": "Nora's tone dropping cleanly from triumph into surgical precision", "touch_and_kinesthetics": "Warm porcelain rim against her fingertips", "smell": "Espresso steam and maple crust", "taste": "Clean dark coffee"},
                    "triggered_memories": ["Beat 189 laying Monday's twin envelopes onto the corner shelf three weeks ago"],
                    "emotions": {"surface_emotion": "calm lucid focus", "hidden_underlying_emotion": "quiet pride seeing how completely Nora has matured since October"},
                    "needs": ["Get south to Cambridge tonight and deliver Tobias's Chapter 176J book to Claire before tomorrow afternoon"],
                    "intentions": "Finish coffee cleanly, pay the booth check openly, and drive south with Konrad and Nora.",
                    "internal_monologue": "Fifty dollars a month jumped onto a working adult's chronic-care copay for missing screen three, and the exact same equation shows up trying to redact Konrad's book. Tomorrow in Cambridge and Boston we test both doors in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "Deep twenty-year pride in New England University Press's double-blind standard colliding with unease over two medical-policy advisory editors' sharp warning emails.",
                    "whole_life_pressure": "Spring catalog print deadline closing in ten days while university press legal counsel reviews Konrad's Bern censure file.",
                    "sensory_perceptions": {"sight": "Konrad's thick bound manuscript stack resting beside Referee B's terse redaction memo", "hearing": "Cambridge rain ticking against narrow Harvard Square casements", "touch_and_kinesthetics": "Reading glasses folded crisp atop her mahogany desk", "smell": "Fresh galley ink and black tea", "taste": "Dry Earl Grey"},
                    "triggered_memories": ["A 2021 press defamation scare over an unvetted pharmaceutical economics chapter that cost her department $140,000 in legal fees"],
                    "emotions": {"surface_emotion": "austere editorial caution", "hidden_underlying_emotion": "nagging irritation that Referee B refused to engage Chapters 3-4's actual mathematics"},
                    "needs": ["Keep tomorrow's 10:30 AM meeting strictly procedural and protect the press's double-blind credibility"],
                    "intentions": "Hold firm on the 14-day excision choice tomorrow unless Konrad or Dr. Lindholm raises a formal bylaw-level procedural defect.",
                    "internal_monologue": "Arthur Gert sent a polite note vouching for Konrad's math, yet two senior medical-policy editors warned me Bern's censure makes Chapters Three and Four uninsurable. Tomorrow at ten-thirty I keep this strictly inside Press bylaws.",
                    "offscreen_activity": "Reviews Press Bylaw 7 double-blind guidelines and confirms tomorrow's 10:30 AM Cambridge conference room schedule for Konrad Lindner and Dr. Nora Lindholm.",
                },
            ],
        },
        "screenplay_beat": {"script": s194},
        "player_handoff": {
            "active_dilemma": "Nora just matched Referee B's non-standard `alpha_m` notation on unpublished Chapter 4 page 118 directly to Northstar Chief Actuary Julian Ferrara's 2025 white paper, while Miriam warns against naming Ferrara without proof before facing principled editor Dr. Evelyn Park.",
            "prompt": "Drive south to Cambridge on your self-paid rail and enter New England University Press's conference room at 10:30 AM Tuesday alongside Dr. Nora Lindholm and Miriam to face Dr. Evelyn Park.",
        },
    }))

    # =========================================================================
    # BEAT 195: Tue Mar 9, 2027 - 10:30 AM | New England University Press, Cambridge | "Double-Blind Armor"
    # =========================================================================
    p195 = (
        "Advancing twenty hours and ten minutes south to snowy Cambridge at 10:30 AM Tuesday, March ninth inside New "
        "England University Press's mahogany editorial conference room, I place my bound manuscript proofs of On Social "
        "Gravity and Unrigged Choice beside my intact October 2028 Bern censure order (nineteen honest months still "
        "remaining, zero university consulting or fee) and sit quietly beside Miriam and Dr. Nora Lindholm across from "
        "Senior Acquisitions Editor Dr. Evelyn Park. Saying nothing while Nora slides her Six-University blind "
        "replication appendix onto mahogany and points out Referee B's commercial health-actuarial notation without "
        "naming any individual, I watch Park's principled double-blind armor clash sharply against Nora's impatience."
    )
    s195 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS CONFERENCE ROOM - MORNING",
        "",
        "Pale March light crosses brick eaves onto dark mahogany. Dr. Evelyn Park, fifty-two, crisp charcoal blazer above horn-rimmed spectacles, slides Nora's replication appendix two inches back without smiling while Konrad sits quiet beside his intact Bern order. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_neup_cambridge",
            magnitude=25,
            changes={
                "lighting": "cool_march_morning_light_over_cambridge_brick_and_mahogany",
                "atmosphere": "taut_editorial_clash_over_double_blind_peer_review_and_bern_censure",
                "access_security": "private_university_press_editorial_suite",
            },
            cause="Konrad, Miriam, and Nora confront Senior Acquisitions Editor Dr. Evelyn Park over Referee B's excision ultimatum",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=50,
            changes={
                "location": "neup_cambridge",
                "age": 52,
                "role": "senior_acquisitions_editor_new_england_university_press",
                "emotional": "austere_editorial_caution -> icy_defensive_rebuke",
                "knowledge_gained": "nora_lindholm_proved_chapters_3_and_4_error_free_and_flagged_commercial_actuarial_alpha_m_notation_in_referee_b_report",
            },
            cause="Dr. Evelyn Park clashes sharply with Nora over double-blind peer review confidentiality",
        ),
        "",
        "DR. EVELYN PARK",
        "Stop right there, Dr. Lindholm, before you turn my conference table into a social-media courtroom! Congratulations on your Six-University Lectureship and your nineteen thousand utility downloads; I respect good econometrics. That does NOT give an outside lecturer license to march into Cambridge trying to reverse-engineer the identity of an anonymous peer reviewer off LaTeX subscripts!",
        "Look honestly at the fiduciary reality sitting right beside Mr. Lindner's manuscript: he carries an active Swiss federal disciplinary censure running through October 2028. Two senior editors on my medical-policy advisory board warned Press counsel that printing Chapters Three and Four over Referee B's formal ethics objection exposes this press to commercial defamation litigation we cannot insure. Pull those two chapters cleanly, publish Chapters One and Two intact this autumn, OR withdraw the book. My fourteen-day clock stands.",
        "",
        "NORA",
        "Hold on, Dr. Park! Did you even open tab two of my Six-University replication appendix before threatening withdrawal?! Zero mathematical flaws across eighty pages, verified independently across Dorchester, Stowe, and Rotterdam! Referee B did NOT refute one line of utility or healthcare math; they used a commercial health-actuarial pricing macro, alpha subscript m, to demand deletion of the exact derivation that blows apart hidden copay-tier migration!",
        "Under my open-econometrics standard, if your press excises verified empirical derivations citing a 2024 Swiss administrative order that Senior Deputy Prosecutor Annika Vogel explicitly restricted to Pages One through Six on December fourth, I publish my blind methodological variance check publicly on the Six-University ledger without naming one person in this building!",
        "",
        "DR. EVELYN PARK",
        "Publish confidential university-press peer-review correspondence without board authorization, Dr. Lindholm, and I reject this manuscript at five o'clock today! Do NOT lecture a fifty-two-year-old editor about academic courage while threatening to burn down double-blind peer review!",
        "",
        "MIRIAM",
        "Nobody in this room wants to burn down double-blind peer review, Dr. Park, and Nora did not bring a single confidential quote to post online. She brought an open mathematical variance check on published utility models. Ask yourself one quiet question after we walk out for our two-fifteen Boston hearing: why did your two medical-policy advisory editors care so urgently about Chapters Three and Four when Konrad's book is not even in your medical series? Five-ten PM at the Harvard Square bookshop cafe if you want twenty calm minutes without binders.",
        "",
        "Park pauses a clipped half-second at Miriam's final question, folding her horn-rimmed spectacles slowly onto the blotter.",
        "",
        "DR. EVELYN PARK",
        "Five-ten PM, Harvard Square, strictly off-record and twenty minutes flat, Mr. Lindner and Ms. Hale. Leave the press releases outside. Good morning.",
    ])
    beats.append((p195, {
        "turn_metadata": {
            "beat_id": 195,
            "scene_title": "Double-Blind Armor",
            "location_id": "loc_neup_cambridge",
            "in_world_timestamp": "2027-03-09T10:30:00Z",
            "in_world_day_label": "Tuesday, Mar 9, 2027 - 10:30 AM",
        },
        "author_simulation": {
            "time_step_duration": "20 hours 10 minutes",
            "calendar_check": "Advances monotonically +20h 10m from 2027-03-08T14:20:00Z to 2027-03-09T10:30:00Z (Tue Mar 9 morning in Cambridge).",
            "why_cut_here": "Delivers genuine institutional friction as principled editor Dr. Evelyn Park pushes back furiously against Nora's threatened variance publication, while Miriam spots Park's unwitting slip about 'medical-policy advisory board editors' and opens a narrow 5:10 PM off-record window.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Nora and Konrad want Park to audit Chapters 3-4 on mathematical merits; Park wants to protect double-blind peer review and shield her press from uninsurable defamation suits.",
                    "what_if_they_fail": "Park rejects On Social Gravity and Unrigged Choice outright at 5:00 PM if Nora breaches press confidentiality.",
                    "why_now": "Day 2 of Park's 14-day excision clock, four hours before Boston's 2:15 PM Division of Insurance hearing.",
                },
                "value_charge_flip": "cambridge_editorial_leverage: hopeful_open_math_pitch -> sharp_hostile_impasse_with_narrow_crack",
                "active_opposition_and_clock": "Dr. Evelyn Park's 14-day excision clock + threat of 5:00 PM immediate rejection if confidential review leaks.",
                "someone_behaves_badly": "Dr. Evelyn Park brusquely slides Nora's replication binder back across mahogany and threatens to reject the entire monograph at 5:00 PM if Nora treats double-blind review like a social-media trial.",
            },
            "core_problem": "Dr. Evelyn Park genuinely defends double-blind scholarly norms, yet she just accidentally revealed that two *medical-policy* advisory editors intervened against a behavioral-economics book.",
            "pressure_and_dilemma": "Nora's trigger compels open methodological sunlight, yet publishing confidential press review quotes destroys Konrad's manuscript immediately.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora invokes her Open Referee Replication Rule cleanly without naming Ferrara, colliding hard with Park's double-blind editorial shield.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire prepares to enter Martha Delgado's 2:15 PM Division of Insurance conference room across the river in Boston.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["Nora verified Chapters 3-4 error-free and flagged commercial health-actuarial notation alpha_m", "Two medical-policy advisory board editors urged excision citing Konrad's Bern censure"],
                    "falsely_believes": ["Her two medical-policy advisory editors warned her purely out of routine institutional defamation caution"],
                    "hides": ["Sudden sharp prickle of curiosity hearing Miriam ask why medical-policy editors jumped into a non-medical book"],
                    "must_not_know": ["That Julian Ferrara's Northstar Actuarial Group pays those exact advisory board editors"],
                    "nested_tom": ["Park believes Konrad deliberately let Nora push hard while keeping his own hands spotless inside Bern's rail"],
                },
                "npc_nora": {
                    "knows": ["Park threatened 5:00 PM rejection if confidential review text is published", "Two medical-policy advisory editors pressured Park's counsel against Chapters 3-4"],
                    "falsely_believes": ["Park is mostly cowed by university lawyers rather than genuinely defending double-blind ethics"],
                    "hides": ["Stung pride after being snapped at by a senior press editor"],
                    "must_not_know": ["Which two medical-policy board members spoke to Park"],
                    "nested_tom": ["Nora believes Miriam's question about the medical-policy board just cracked Park's certainty wide open"],
                },
            },
            "cause_and_effect": "Beat 194 alpha_m discovery -> Because Nora confronted Dr. Evelyn Park with her replication proof and Park snapped back citing 'two medical-policy advisory board editors' -> Miriam spots the medical-policy anomaly and secures a narrow 5:10 PM off-record Harvard Square tea with Park.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_park",
                    "obvious_cliche_reaction": "Admits guilt immediately or turns out to be secretly taking bribes from Northstar.",
                    "original_chosen_reaction": "Fiercely defends legitimate double-blind scholarly norms and threatens to reject the book if Nora leaks review text, yet stops cold when Miriam points out an authentic internal contradiction in her own editorial board.",
                    "new_light_reframe": "Makes Evelyn Park a formidable, honorable institutional counterweight whose own craft pride becomes the hinge.",
                    "voice_fingerprint_check": "Incisive Cambridge acquisitions-editor authority ('fiduciary reality', 'social-media courtroom').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition of the exact structural fracture inside Evelyn Park's proud institutional defense: medical-policy editors policing a non-medical economics book.",
                    "whole_life_pressure": "Three hours and forty-five minutes to cross the Charles River, hand Claire Tobias's Chapter 176J book, and take a silent public seat at the DOI.",
                    "sensory_perceptions": {"sight": "Park's horn-rimmed glasses clicking lightly onto mahogany at Miriam's final sentence", "hearing": "The sharp echo of 'two senior editors on my medical-policy advisory board'", "touch_and_kinesthetics": "Intact Bern slip resting crisp beside his closed manuscript", "smell": "Polished wood and Cambridge rain", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 120 hearing Dr. Annika Vogel confirm his censure binds 2024 Pages 1-6 exclusively, never honest scholarship"],
                    "emotions": {"surface_emotion": "grave attentive stillness", "hidden_underlying_emotion": "genuine respect for Evelyn Park's stubborn academic spine"},
                    "needs": ["Watch Boston's 2:15 PM DOI session first, then put a clean Bylaw 7 conflict test to Park at 5:10 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce defense of double-blind peer review colliding with a quiet, unshakeable editor's instinct that something about those medical-policy emails smelled off.",
                    "whole_life_pressure": "Press counsel waiting for her afternoon catalog sign-off before 6:00 PM.",
                    "sensory_perceptions": {"sight": "Konrad's calm, wholly unaggressive posture opposite Nora's rigid shoulders", "hearing": "Miriam's quiet question about why medical-policy editors read a utility-choice book", "touch_and_kinesthetics": "Horn-rimmed bridge cool between thumb and forefinger", "smell": "Old mahogany and paper proofs", "taste": "Dry tea"},
                    "triggered_memories": ["Being overruled by a timid board chair in 2018 over a clean labor-economics book that later won two prizes"],
                    "emotions": {"surface_emotion": "clipped frosty command", "hidden_underlying_emotion": "sharp intellectual discomfort realizing she never checked why medical-policy board members intervened"},
                    "needs": ["Check Press Bylaw 7 conflict-attestation rules quietly before meeting Konrad and Miriam at 5:10 PM"],
                    "intentions": "Dismiss them briskly, pull the medical-policy advisory emails from her inbox, and hear Konrad out strictly off-record at 5:10.",
                    "internal_monologue": "Wait a second. Ms. Hale is dead right: Konrad Lindner's book sits in our economics-and-society series, not healthcare policy. Why did two medical-policy advisory editors email Press counsel on the exact same Tuesday morning?",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause running hot against Park's double-blind boundary.",
                    "whole_life_pressure": "Red Line train across the Charles to meet Claire and Rachel ahead of 2:15 PM.",
                    "sensory_perceptions": {"sight": "Her replication binder sitting pushed two inches back across mahogany", "hearing": "Park threatening 5:00 PM rejection", "touch_and_kinesthetics": "Leather satchel strap biting tight across her shoulder", "smell": "Polished wood", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 168 Claire snapping at her in State Street when she wanted to leak New Hampshire's note"],
                    "emotions": {"surface_emotion": "bristling restrained frustration", "hidden_underlying_emotion": "grudging recognition that Miriam's softer question just opened a door her blunt threat almost slammed"},
                    "needs": ["Keep her variance preprint strictly mathematical without quoting confidential review lines"],
                    "intentions": "Collect her binder cleanly, ride across to Boston for 2:15 PM, and verify every public Health Connector parameter.",
                    "internal_monologue": "Medical-policy advisory editors jumping onto a behavioral-economics book. Miriam caught that in three seconds flat. Fine, I keep my preprint strictly mathematical while Boston exposes who sits behind alpha_m.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp unhurried reading of room subtext.",
                    "whole_life_pressure": "Delivering Tobias's green Chapter 176J volume to Claire before Martha Delgado's 2:15 PM bell.",
                    "sensory_perceptions": {"sight": "Park's fractional pause before agreeing to 5:10 PM in Harvard Square", "hearing": "Rain tapping briskly on Harvard Square glass", "touch_and_kinesthetics": "Green statute book steady inside her canvas tote", "smell": "Wool coats and wet brick", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 177 reading Senator Paula Sorenson's genuine craft pride beneath harsh bluntness"],
                    "emotions": {"surface_emotion": "steady warm poise", "hidden_underlying_emotion": "quiet respect for Evelyn Park's refusal to be pushed around"},
                    "needs": ["Cross to Boston cleanly for 2:15 PM and watch Martha Delgado and Julian Ferrara in person"],
                    "intentions": "Walk out cleanly with Konrad and Nora without lingering, letting Park stew on that medical-policy question until 5:10.",
                    "internal_monologue": "Evelyn Park is not corrupt; she hates being manipulated by either side. Give her six hours to look at those medical-policy emails herself.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Twenty-four years of Massachusetts Division of Insurance statutory territorialism bristling at Claire Hargrove's Utility Board notice.",
                    "whole_life_pressure": "May 1 Health Connector statutory rate-certification calendar sitting seven weeks away with three major insurers warning of double-digit premium hikes.",
                    "sensory_perceptions": {"sight": "Julian Ferrara's $62M solvency forecast stacked neatly beside Claire Hargrove's utility-board inquiry", "hearing": "Boston traffic humming twelve floors below Causeway Street", "touch_and_kinesthetics": "Red statutory marking pen tapping crisp on Chapter 176J", "smell": "Institutional floor wax and burnt breakroom coffee", "taste": "Strong black coffee"},
                    "triggered_memories": ["A 2023 Medicaid-rate dispute where outside municipal officials nearly blew up a HIPAA audit"],
                    "emotions": {"surface_emotion": "gruff bureaucratic irritation", "hidden_underlying_emotion": "quiet skepticism toward both Beacon Hill's utility crusaders AND Northstar's proprietary clinical-secrecy shield"},
                    "needs": ["Put Claire Hargrove firmly in her statutory lane at 2:15 PM while listening closely to Ferrara's numbers"],
                    "intentions": "Open the 2:15 PM conference cleanly by stripping away Utility Board overreach before asking hard actuarial questions.",
                    "internal_monologue": "Claire Hargrove did fine work on winter gas bills. That does not make her an insurance examiner under Chapter One-Seventy-Six-J, and nobody walks into my conference room waving utility statutes at Massachusetts health plans.",
                    "offscreen_activity": "Prepares her 2:15 PM Causeway Street conference table with Chapter 176J statutory citations and Northstar Actuarial Group's 2027 Health Connector solvency packet.",
                },
            ],
        },
        "screenplay_beat": {"script": s195},
        "player_handoff": {
            "active_dilemma": "Dr. Evelyn Park brusquely defended double-blind peer review and threatened 5:00 PM rejection if Nora leaks confidential review lines, yet inadvertently slipped that two medical-policy advisory editors pressured Press counsel — giving you a 5:10 PM off-record Harvard Square window after Boston's 2:15 PM DOI session.",
            "prompt": "Cross the river to Boston's Division of Insurance conference room at 2:15 PM, deliver Tobias's Chapter 176J book to Claire beforehand, and sit silently behind the public observer bench honoring October 2028 as Martha Delgado and Julian Ferrara confront Claire and Rachel.",
        },
    }))

    # =========================================================================
    # BEAT 196: Tue Mar 9, 2027 - 2:15 PM | Massachusetts Division of Insurance, Boston | "Wrong Statute, Ms. Hargrove"
    # =========================================================================
    p196 = (
        "Advancing three hours and forty-five minutes across the Charles River into gray Boston drizzle to 2:15 PM "
        "inside the Massachusetts Division of Insurance conference suite on Causeway Street after handing Claire "
        "Hargrove Tobias's public Chapter One-Seventy-Six-J book in the elevator lobby, I keep my winter coat on and "
        "take a silent chair six full feet back behind the public observer bench beside my self-paid T receipt and "
        "intact October 2028 Bern censure slip so not one syllable of insurance consulting crosses my threshold. "
        "Watching Chief Rate Examiner Martha Delgado cut straight through Claire's utility-board standing as Northstar "
        "Chief Actuary Julian Ferrara lays a sixty-two-million-dollar Health Connector solvency forecast cleanly onto "
        "the table, I study the exact equation Ferrara refuses to put into daylight."
    )
    s196 = "\n".join([
        "INT. MASSACHUSETTS DIVISION OF INSURANCE CONFERENCE ROOM - AFTERNOON",
        "",
        "Gray Boston rain blurs harbor cranes twelve floors down. Chief Examiner Martha Delgado, fifty-six, brisk in a tweed jacket and reading glasses on a black cord, snaps Claire Hargrove's utility-board binder shut opposite Julian Ferrara, forty-six, lean and calm in a charcoal suit, while Konrad sits silent six feet back behind the public bench. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_doi_conference",
            magnitude=25,
            changes={
                "lighting": "flat_overcast_boston_rainlight_over_state_laminate_tables",
                "atmosphere": "blunt_statutory_smackdown_and_actuarial_solvency_clash",
                "access_security": "open_regulatory_conference_konrad_strictly_behind_public_observer_bench",
            },
            cause="Massachusetts Division of Insurance convenes jurisdictional conference over Northstar Actuarial Group",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martha_delgado",
            magnitude=50,
            changes={
                "location": "ma_doi_conference",
                "age": 56,
                "role": "chief_rate_and_market_conduct_examiner_ma_division_of_insurance",
                "emotional": "gruff_bureaucratic_irritation -> blunt_statutory_command",
                "knowledge_gained": "claire_hargrove_utility_board_lacks_chapter_176j_standing_while_ferrara_projects_62m_er_savings",
            },
            cause="Martha Delgado rejects Utility Board jurisdiction over Massachusetts health plans",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=50,
            changes={
                "location": "ma_doi_conference",
                "age": 46,
                "role": "chief_actuary_and_cofounder_northstar_actuarial_group_fsa",
                "emotional": "cool_actuarial_assurance -> incisive_utilitarian_command",
                "knowledge_gained": "konrad_lindner_is_seated_silently_behind_the_public_observer_rail",
            },
            cause="Julian Ferrara defends Clinical Adherence Nudges citing a $62M public ER-savings forecast and 14% premium-hike risk",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_solvency_forecast",
            magnitude=50,
            changes={
                "ownership_possession": "npc_julian_ferrara_placed_on_doi_conference_table",
                "spatial_location": "ma_doi_conference_table",
                "functional_or_digital_state": "certified_northstar_actuarial_memo_projecting_62m_annual_health_connector_er_savings_and_warning_of_14_percent_premium_hike_if_adherence_tiers_are_blocked",
            },
            cause="Julian Ferrara enters Northstar's $62M solvency forecast into the DOI conference",
        ),
        "",
        "MARTHA DELGADO",
        "Save the Beacon Hill speech, Ms. Hargrove, and close your utility binder! I cheered from my desk last month when your board unfroze Worcester, Springfield, and Lowell gas bills and beat Washington sixty to forty. That does NOT hand Massachusetts's Open Civic Utility Audit Board one square inch of statutory authority inside the Division of Insurance! Under Chapter One-Seventy-Six-J, MY examiners certify state-subsidized health rates, and HIPAA bars outside boards from fishing inside clinical adherence files. Wrong statute, wrong agency!",
        "",
        "CLAIRE HARGROVE",
        "Understood cleanly on jurisdiction, Ms. Delgado, and I am NOT requesting one line of individual HIPAA patient records! Under my public-audit undertaking, I am placing a zero-PII aggregate complaint on your desk: when consenting working adults aged twenty-five to sixty-four managing routine hypertension or diabetes miss Northstar's three-screen quarterly portal check-in, their monthly copay jumps silently from fifteen dollars to sixty-five dollars behind 'clinical-algorithm trade secrecy'!",
        "",
        "JULIAN FERRARA",
        "Let us keep this grounded in real actuarial math instead of Boston utility headlines, Ms. Hargrove, Dr. Solis, and Mr. Lindner sitting cleanly behind your Swiss rail. I am NOT Thomas Vermeer collecting hidden gas fees in Rotterdam. Look at tab one of my certified Health Connector forecast, Ms. Delgado: unmonitored chronic hypertension and adult-onset diabetes cost Massachusetts's subsidized pool two hundred forty million dollars a year in preventable emergency admissions!",
        "Northstar's Clinical Adherence Nudges keep three hundred twenty thousand consenting working adults refilling routine prescriptions on time, saving Massachusetts SIXTY-TWO MILLION DOLLARS annually! Strip our adherence copay tier before May first rate certification, Ms. Delgado, and Massachusetts Health Connector premiums jump FOURTEEN PERCENT across the board next January for every working family in the Commonwealth! Yes, our scoring algorithm is proprietary trade secret under Chapter One-Seventy-Six-J, because competing insurers would cherry-pick our risk pool overnight!",
        "",
        "RACHEL SOLIS",
        "Nobody asked for your source code, Mr. Ferrara! Publish ONE aggregate zero-PII number: how many working adults aged twenty-five to sixty-four dropped into sixty-five-dollar copays solely because they missed screen three on your portal?",
        "",
        "MARTHA DELGADO",
        "Enough cross-examination, Dr. Solis; this is MY docket, not State Street! Ms. Hargrove, your utility board has ZERO subpoena power here. Unless someone puts an actual Chapter One-Seventy-Six-J statutory defect onto my desk by Thursday morning, Northstar's May first rate filing proceeds under standard trade-secret review. Conference adjourned!",
    ])
    beats.append((p196, {
        "turn_metadata": {
            "beat_id": 196,
            "scene_title": "Wrong Statute, Ms. Hargrove",
            "location_id": "loc_ma_doi_conference",
            "in_world_timestamp": "2027-03-09T14:15:00Z",
            "in_world_day_label": "Tuesday, Mar 9, 2027 - 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 45 minutes",
            "calendar_check": "Advances monotonically +3h 45m from 2027-03-09T10:30:00Z to 2027-03-09T14:15:00Z (Tue Mar 9 afternoon at Boston DOI).",
            "why_cut_here": "Delivers a brutal, grounded regulatory setback: Chief Examiner Martha Delgado slams the jurisdictional door on Claire's Utility Board while Northstar Chief Actuary Julian Ferrara unveils a genuinely compelling $62M ER-savings / 14% premium-hike solvency defense.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Rachel want aggregate zero-PII tier-dropout counts from Northstar; Delgado wants outside utility crusaders off her Chapter 176J turf; Ferrara wants May 1 rate certification without disclosing his non-response tier revenue.",
                    "what_if_they_fail": "Delgado certifies Northstar's May 1 rates under standard trade-secret deference, locking higher copays across Massachusetts's subsidized adult health plans.",
                    "why_now": "Delgado just set a Thursday morning cutoff for any valid Chapter 176J statutory defect.",
                },
                "value_charge_flip": "boston_regulatory_standing: expanding_four_city_prestige -> brusquely_ejected_from_insurance_turf",
                "active_opposition_and_clock": "Martha Delgado's Thursday morning Chapter 176J defect cutoff + Julian Ferrara's $62M / 14% public premium threat.",
                "someone_behaves_badly": "Martha Delgado brusquely snaps Claire Hargrove's utility binder shut in front of Ferrara and Rachel, declaring 'Wrong statute, wrong agency!'",
            },
            "core_problem": "Claire's Massachusetts Utility Audit Board genuinely lacks statutory subpoena power inside the Division of Insurance, AND Julian Ferrara's $62M ER-savings / 14% premium-hike threat presents a serious utilitarian dilemma.",
            "pressure_and_dilemma": "Fighting Martha Delgado over turf guarantees defeat; Claire must either find an authentic Chapter 176J statutory defect belonging to Delgado's own office by Thursday morning or lose Massachusetts's health-plan fight outright.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora sits in the back row watching Julian Ferrara in person for the first time, connecting his poised utilitarian voice directly to the alpha_m notation.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "blocked_by_exception",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Blocked sharply by Claire's statutory jurisdiction boundary under Chapter 176J and HIPAA warning, forcing Claire to pivot from utility authority to DOI statutory law.",
                },
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Claire Hargrove's Utility Board has zero Chapter 176J subpoena authority", "Ferrara projects $62M in avoided ER costs and warns of a 14% premium jump", "Rachel Solis specifically asked for aggregate zero-PII non-response tier counts, not source code"],
                    "falsely_believes": ["Claire Hargrove will try to run a Beacon Hill media campaign against DOI instead of bringing real Chapter 176J statutory math"],
                    "hides": ["Quiet professional curiosity noticing how cleanly Ferrara dodged Rachel Solis's aggregate count question"],
                    "must_not_know": ["That Julian Ferrara's alpha_m notation just appeared inside an anonymous university-press attempt to redact Konrad Lindner's monograph"],
                    "nested_tom": ["Delgado believes Ferrara is an extraordinarily smooth actuary who expects trade-secret boilerplate to shield him automatically"],
                },
                "npc_julian_ferrara": {
                    "knows": ["Delgado just ejected Claire's Utility Board off Chapter 176J turf", "Konrad Lindner sat silently six feet behind the public observer bench", "Rachel Solis zeroed straight in on his screen-three non-response tier count"],
                    "falsely_believes": ["His $62M ER-savings headline and Delgado's territorialism will carry him cleanly past May 1 certification"],
                    "hides": ["Sharp vigilance noticing Konrad Lindner and Dr. Nora Lindholm both present in Boston"],
                    "must_not_know": ["That Nora already matched his alpha_m macro to Referee B's critique of unpublished Chapter 4 page 118"],
                    "nested_tom": ["Ferrara believes Claire Hargrove underestimated how differently insurance solvency law operates from municipal gas utilities"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Delgado shut her Utility Board down cleanly under Chapter 176J", "She has until Thursday morning to find an authentic Chapter 176J statutory defect", "She has Tobias's green Chapter 176J statute book inside her briefcase"],
                    "falsely_believes": ["Delgado is wholly aligned with Northstar's trade-secret defense"],
                    "hides": ["Stung pride after getting dressed down in front of Rachel and Ferrara"],
                    "must_not_know": ["That Martha Delgado quietly noted Ferrara's refusal to answer Rachel's aggregate count question"],
                    "nested_tom": ["Claire believes Ferrara genuinely convinced himself that taxing missed screen-three clicks is necessary public solvency math"],
                },
            },
            "cause_and_effect": "Beat 195 Cambridge editorial impasse -> Because Martha Delgado ejected Claire's Utility Board off Chapter 176J turf while Julian Ferrara framed adherence tiering as a $62M / 14% public premium defense -> Both Season 4 fronts stand sharply cornered ahead of Konrad's 5:10 PM Harvard Square tea with Dr. Evelyn Park.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Smirks smugly like a greedy pharmaceutical villain gloating over sick patients.",
                    "original_chosen_reaction": "Explicitly contrasts himself with Thomas Vermeer and presents an articulate, genuinely plausible $62M public ER-savings and 14% premium-hike solvency defense for adult chronic-care pools.",
                    "new_light_reframe": "Makes Season 4's core clash an intellectually razor-sharp battle between utilitarian actuarial paternalism and transparent democratic pricing.",
                    "voice_fingerprint_check": "Crisp MIT-trained actuary elegance ('preventable emergency admissions', 'cherry-pick our risk pool overnight').",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "obvious_cliche_reaction": "Is secretly corrupt or instantly hands Claire subpoena authority after one speech.",
                    "original_chosen_reaction": "Fiercely defends Chapter 176J statutory boundaries and HIPAA discipline, slamming Claire's utility binder shut while leaving a narrow, strictly statutory Thursday morning doorway.",
                    "new_light_reframe": "Honors real administrative law rather than magic protagonist authority.",
                    "voice_fingerprint_check": "Blunt 24-year Massachusetts regulator snap ('Wrong statute, wrong agency!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition that Julian Ferrara is a far subtler utilitarian adversary than Martin Lindqvist, and that Martha Delgado only closed utility turf, not Chapter 176J rate accuracy.",
                    "whole_life_pressure": "Three hours until 5:10 PM Harvard Square tea with Dr. Evelyn Park.",
                    "sensory_perceptions": {"sight": "Delgado snapping Claire's binder shut and Ferrara's unruffled hands resting atop his $62M forecast", "hearing": "Ferrara naming Thomas Vermeer smoothly while dodging Rachel's single aggregate question", "touch_and_kinesthetics": "Self-paid T stub and intact Bern slip flat inside his wool pocket", "smell": "State laminate, raincoats, and institutional coffee", "taste": "Clean water"},
                    "triggered_memories": ["Beat 169 watching Claire win New Hampshire by surrendering Massachusetts's own bureaucratic turf to Gordon Bates"],
                    "emotions": {"surface_emotion": "cool observant stillness", "hidden_underlying_emotion": "sharp respect realizing both Delgado and Park are principled guardians who can only be moved on their own institutional rules"},
                    "needs": ["Leave Claire, Rachel, and Prof. Gert digging into Chapter 176J while meeting Dr. Evelyn Park cleanly at 5:10 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "Territorial statutory pride satisfied by putting Claire in her lane, yet a seasoned examiner's quiet radar pinging over Ferrara's dodge.",
                    "whole_life_pressure": "Three other commercial carrier rate filings waiting on her 4:00 PM desk.",
                    "sensory_perceptions": {"sight": "Claire absorbing the rebuke without whining and Rachel locking onto one single aggregate column", "hearing": "Ferrara smoothly pivoting from screen-three dropouts back to source-code trade secrets", "touch_and_kinesthetics": "Heavy red pen resting beside Chapter 176J", "smell": "Wet wool and paper folders", "taste": "Bitter black coffee"},
                    "triggered_memories": ["Catching a dental-plan actuary hiding 9% administrative slippage inside a 'clinical wellness credit' in 2016"],
                    "emotions": {"surface_emotion": "gruff authoritative finality", "hidden_underlying_emotion": "watchful skepticism wondering if Claire Hargrove actually reads Chapter 176J before Thursday"},
                    "needs": ["Keep her docket strictly statutory and HIPAA-clean ahead of May 1"],
                    "intentions": "Clear the conference room and pull Northstar's prior 2025 rate-filing exhibits quietly for her own files.",
                    "internal_monologue": "Hargrove did not whine when I shut her binder, and her quant asked the one right question: aggregate tier dropouts, zero PII, zero source code. Let us see if Beacon Hill reads Chapter One-Seventy-Six-J before Thursday.",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Cool professional pride defending a genuine utilitarian conviction that imperfect adherence nudges beat a 14% public premium shock.",
                    "whole_life_pressure": "Evening partner call with Northstar's three Massachusetts hospital-network clients.",
                    "sensory_perceptions": {"sight": "Konrad Lindner's calm unreadable posture six feet behind the rail beside Dr. Nora Lindholm", "hearing": "Delgado dismissing Claire's utility subpoena power cleanly", "touch_and_kinesthetics": "Leather portfolio snapping tight beneath his fingers", "smell": "Cold rain on Causeway Street", "taste": "Crisp mint"},
                    "triggered_memories": ["Watching two Massachusetts community clinics close in 2022 after an unhedged premium spike drove healthy working adults out of the risk pool"],
                    "emotions": {"surface_emotion": "suave unruffled assurance", "hidden_underlying_emotion": "tight alert calculation noting Rachel Solis and Nora Lindholm sitting side by side"},
                    "needs": ["Keep May 1 certification strictly inside standard trade-secret review and monitor what Boston's audit crew digs up before Thursday"],
                    "intentions": "Exit cleanly past Claire without gloating and alert Northstar's outside counsel to track any public preprints out of Cambridge.",
                    "internal_monologue": "Delgado held the statutory line clean, yet Rachel Solis went straight for screen-three migration counts in thirty seconds. And Konrad Lindner is sitting right behind her rail. Time to keep a very close watch on Cambridge.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule colliding hard against real statutory limits.",
                    "whole_life_pressure": "Thirty-six hours before Delgado's Thursday morning cutoff.",
                    "sensory_perceptions": {"sight": "Her shut utility binder gleaming under fluorescent strips", "hearing": "Delgado's sharp 'Wrong statute, wrong agency!' ringing across the laminate", "touch_and_kinesthetics": "Tobias's green Chapter 176J book heavy inside her briefcase", "smell": "Floor wax and wet coats", "taste": "Dry water"},
                    "triggered_memories": ["Beat 168-169 realizing New Hampshire only moved once Massachusetts surrendered turf"],
                    "emotions": {"surface_emotion": "clipped controlled poise", "hidden_underlying_emotion": "burning determination to beat Ferrara strictly on Delgado's own statute"},
                    "needs": ["Hand Chapter 176J straight to Rachel and Prof. Gert tonight and find the exact statutory defect before Thursday"],
                    "intentions": "Walk back to State Street with Rachel and Nora to tear through Chapter 176J and Northstar's public Health Connector rate filings.",
                    "internal_monologue": "Ouch. Well deserved, Claire; never walk into another regulator's building waving your own badge. Good thing Tobias handed us Chapter One-Seventy-Six-J before lunch.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran archival tenacity digging cleanly through Massachusetts statutory code in Montpelier.",
                    "whole_life_pressure": "Steeping late-afternoon oolong tea before his eyes blur on eight-point Massachusetts statutory footnotes.",
                    "sensory_perceptions": {"sight": "Chapter 176J Section 6(b) actuarial variance-disclosure clauses glowing on Montpelier's public library terminal", "hearing": "Quiet turning of library pages around him", "touch_and_kinesthetics": "Pencil tapping briskly against a legal pad", "smell": "Old bindings and cedar", "taste": "Warm oolong"},
                    "triggered_memories": ["Beat 165 pulling Section 914 Paragraph 6(c) off Congress's public database in Concord"],
                    "emotions": {"surface_emotion": "focused dry amusement", "hidden_underlying_emotion": "deep quiet joy realizing he just spotted a statutory jewel inside Section 6(b)"},
                    "needs": ["Verify Section 6(b)'s exact 2.5% aggregate out-of-pocket variance threshold before calling Claire tomorrow"],
                    "intentions": "Print the full annotated text of Chapter 176J Section 6(b) and cross-check 2024 Massachusetts DOI advisory bulletins.",
                    "internal_monologue": "Look right here under Section Six-B: trade-secret protection covers proprietary source code, NEVER aggregate copay-tier variance crossing two-point-five percent. Wait until Martha Delgado reads her own statute.",
                    "offscreen_activity": "Discovers Massachusetts General Laws Chapter 176J Section 6(b)'s mandatory aggregate tier-variance disclosure threshold on Montpelier's public legal archive.",
                },
            ],
        },
        "screenplay_beat": {"script": s196},
        "player_handoff": {
            "active_dilemma": "Martha Delgado brusquely shut down Claire's Utility Board under Chapter 176J while Julian Ferrara defended Northstar's adherence tiers behind a compelling $62M ER-savings and 14% public premium-hike forecast, leaving Claire until Thursday morning to find an authentic insurance-statute defect.",
            "prompt": "Leave Claire and Rachel combing Chapter 176J on State Street and cross back to the Harvard Square bookstore cafe at 5:10 PM with Miriam and Nora for your twenty-minute off-record tea with Dr. Evelyn Park.",
        },
    }))

    return beats


def build_beats_197_to_200() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 197-200 (Episode 16: The Conflict Attestation & The Solvency Wall)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 197: Tue Mar 9, 2027 - 5:10 PM | Harvard Square Bookstore Cafe, Cambridge | "The Conflict Mirror"
    # PLANTS NEW TRIGGER #1: trg_blind_referee_conflict_mirror (target: npc_evelyn_park, ZERO on Miriam!)
    # =========================================================================
    p197 = (
        "Advancing two hours and fifty-five minutes back across the Charles River into gray Harvard Square dusk at "
        "5:10 PM Tuesday inside the quiet wood-paneled cafe behind the campus bookshop, I place my intact October 2028 "
        "Bern censure order beside two plain cups of black tea without sliding a single binder across the oak table "
        "while Miriam and Dr. Evelyn Park sit opposite me. Speaking strictly as an unpaid, unaffiliated manuscript "
        "author honoring every day of Dr. Annika Vogel's December fourth ruling, I ask neither for Referee B's name "
        "nor for any shortcut around double-blind review; instead, I recall how Martin Lindqvist once hid commercial "
        "advisory stakes behind an anonymous Econometrica report in October and put one plain bylaw question straight "
        "onto Dr. Park's twenty-year editorial pride: whether New England University Press Bylaw Seven requires a "
        "signed Commercial Conflict-of-Interest Attestation from any anonymous referee demanding redaction of "
        "mathematically verified chapters on non-mathematical ethics grounds."
    )
    s197 = "\n".join([
        "INT. HARVARD SQUARE BOOKSTORE CAFE - EARLY EVENING",
        "",
        "Rain beads along tall bookshop glass above warm cedar shelves. Dr. Evelyn Park sets her black umbrella neatly by her chair opposite Konrad and Miriam, eyeing his face-up Bern slip with sharp, unsentimental focus. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_harvard_bookshop_cafe",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bookshop_lamps_against_march_rain",
                "atmosphere": "hushed_high_stakes_editorial_reckoning_over_bylaw_seven",
                "access_security": "public_cambridge_bookshop_cafe_strictly_off_record",
            },
            cause="Dr. Evelyn Park meets Konrad and Miriam off-record for twenty minutes in Harvard Square",
        ),
        "",
        "DR. EVELYN PARK",
        "Nineteen minutes left, Mr. Lindner and Ms. Hale, and thank you for leaving Dr. Lindholm on the Boston side of the bridge so we can actually hear each other think. First, you earned one honest admission this afternoon: after you left my office, I pulled the two medical-policy advisory board emails sent to Press counsel last Tuesday. Neither editor sits on my economics acquisitions committee, yet both emails landed ninety minutes apart using the exact same phrasing about 'uninsurable Swiss reputational exposure.'",
        "Second, I verified Dr. Lindholm's replication tables independently with a retired MIT econometrician over lunch. Your empirical equations across Chapters Three and Four hold cleanly to four decimals.",
        "",
        "MIRIAM",
        "Notice what Konrad did NOT ask you to do just now, Dr. Park. He is not asking you to break double-blind anonymity, shorten one day of October 2028, or publish a manuscript without rigorous review. He only reminded you of Press Bylaw Seven: double-blind anonymity exists to protect fearless mathematical critique, NOT to shield an undisclosed commercial vendor whose pricing equations Chapters Three and Four just disproved.",
        "",
        "Park stares quietly into her cooling Earl Grey for two steady seconds, her twenty-year editorial pride locking cleanly into place. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=50,
            changes={
                "location": "harvard_bookshop_cafe",
                "emotional": "icy_defensive_rebuke -> austere_principled_vigilance",
                "cognitive_beliefs": "suspects_undisclosed_commercial_coordination_behind_referee_b_and_medical_policy_board_emails",
                "knowledge_gained": "independent_mit_check_verified_chapters_3_and_4_mathematically_clean_while_medical_policy_emails_matched_phrasing",
            },
            cause="Konrad's Bylaw 7 conflict-attestation question and her own email check pierce Park's double-blind shield cleanly",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            targets=["npc_evelyn_park"],
            magnitude=75,
            changes={
                "name": "The Double-Blind Conflict Disclosure Rule",
                "activation_status": "active",
                "condition": "Whenever an anonymous university-press referee cites a non-mathematical external disciplinary sanction such as Konrad Lindner's intact October 2028 Bern censure to suppress reproducible empirical chapters while holding an undisclosed financial or consulting tie to a commercial actuarial vendor whose pricing equations those chapters refute, Dr. Evelyn Park's twenty-year academic-publishing integrity compels her to compel a formal Bylaw 7 Commercial Conflict-of-Interest Attestation from Referee B or publish an open named peer-review forum pairing both derivations side by side.",
                "exceptions": [
                    "Suspended if Referee B submits a clean, signed zero-commercial-interest attestation and identifies a reproducible mathematical flaw inside Chapters 3-4",
                    "Strictly barred from waiving double-blind anonymity without documented material commercial conflict or paying or retaining Konrad Lindner prior to October 2028",
                ],
                "hard_invariants": [
                    "Dr. Evelyn Park acts strictly under university-press editorial bylaws and academic publishing ethics, never as Konrad's advocate",
                    "Cannot be dissolved until Chapters 3-4 of On Social Gravity and Unrigged Choice receive either an unconflicted mathematical peer review or an open-forum publication decision",
                ],
                "intensity_driver": "coordinated_medical_policy_board_pressure_and_referee_b_bylaw_7_check",
                "cooldown_or_timer_hours": 168.0,
            },
            cause="Konrad's unpaid Bylaw 7 question anchors Dr. Evelyn Park's editorial integrity to a mandatory Commercial Conflict-of-Interest Attestation",
        ),
        "",
        "DR. EVELYN PARK",
        "Fair hit, Mr. Lindner. Twenty years at New England University Press, and I have NEVER let a commercial client hide behind double-blind peer review to edit a scholar's verified math. Hear my formal bylaw undertaking strictly inside my own office, zero favors granted to you and zero days off Bern: tonight at six o'clock I issue a mandatory seventy-two-hour Bylaw Seven Commercial Conflict-of-Interest Attestation directly to Referee B!",
        "If Referee B signs cleanly certifying zero commercial actuarial ties AND produces ONE reproducible mathematical flaw inside Chapters Three or Four, my excision clock stands. If Referee B refuses to attest or turns out to hold an undisclosed commercial tie to any vendor refuted in those chapters, I take On Social Gravity and Unrigged Choice straight to an open named peer-review forum before our full editorial board!",
        "One strict warning before I walk into the rain, though: keep Dr. Nora Lindholm from publishing confidential press quotes on the internet while my Bylaw Seven clock runs! If she breaks double-blind protocol tonight, my General Counsel shuts this whole file down by noon tomorrow. Good evening, both of you.",
    ])
    beats.append((p197, {
        "turn_metadata": {
            "beat_id": 197,
            "scene_title": "The Conflict Mirror",
            "location_id": "loc_harvard_bookshop_cafe",
            "in_world_timestamp": "2027-03-09T17:10:00Z",
            "in_world_day_label": "Tuesday, Mar 9, 2027 - 5:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from 2027-03-09T14:15:00Z to 2027-03-09T17:10:00Z (Tue Mar 9 early evening in Harvard Square).",
            "why_cut_here": "Plants Season 4's first new intricate conditional trigger (trg_blind_referee_conflict_mirror on Dr. Evelyn Park) purely through principled academic craft and Bylaw 7 while explicitly setting up tomorrow morning's collision with Nora's independent Six-University variance trigger.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and Miriam want Dr. Evelyn Park to enforce her own Bylaw 7 conflict check on Referee B; Park wants proof that neither commercial actors nor Nora's public campaigning hijack her press's double-blind integrity.",
                    "what_if_they_fail": "If Nora posts premature claims tonight, Press Counsel kills the book by noon tomorrow regardless of Bylaw 7.",
                    "why_now": "Park is issuing the mandatory 72-hour Bylaw 7 attestation at 6:00 PM tonight.",
                },
                "value_charge_flip": "cambridge_press_standing: defensive_hostility -> bylaw_7_conflict_trigger_armed_with_nora_collision_fuse",
                "active_opposition_and_clock": "72-hour Bylaw 7 attestation clock + 168-hour Editorial Board clock + warning against Nora breaking press confidentiality.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Dr. Evelyn Park's integrity just turned her into a genuine bylaw enforcer, yet her strict confidentiality rail sits on a direct collision course with Nora's sovereign Six-University variance trigger (`trg_monograph_open_referee_clause`).",
            "pressure_and_dilemma": "Even with Bylaw 7 armed, Konrad cannot control Nora's independent Six-University publication schedule without crossing his own non-manipulation ethics.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Primed to collide directly tomorrow morning with Park's newly planted Bylaw 7 confidentiality condition.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire and Rachel are combing Tobias's green Chapter 176J book across the river in Boston.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Newly planted onto Dr. Evelyn Park's twenty-year editorial pride; compels a 72-hour Bylaw 7 Commercial Conflict Attestation from Referee B.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["Two medical-policy advisory board editors emailed Press counsel 90 minutes apart using identical phrasing", "An independent MIT econometrician confirmed Chapters 3-4 error-free", "She is issuing a mandatory 72-hour Bylaw 7 Conflict Attestation to Referee B at 6:00 PM"],
                    "falsely_believes": ["Konrad can simply instruct Dr. Nora Lindholm to hold her Six-University variance preprint quietly while Bylaw 7 runs"],
                    "hides": ["Quiet anger realizing someone on her own advisory board may have tried to weaponize Bern's censure behind her back"],
                    "must_not_know": ["That Nora is already formatting her open methodological variance preprint for tomorrow morning's Six-University upload"],
                    "nested_tom": ["Park believes Konrad Lindner is far more scrupulous about academic boundaries than the medical-policy editors who warned against him"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Park independently verified Chapters 3-4 clean and is issuing a Bylaw 7 Conflict Attestation at 6:00 PM", "Park's General Counsel will kill the book if Nora breaches confidential peer-review lines"],
                    "falsely_believes": ["Nora will wait calmly until Bylaw 7 finishes before uploading her Six-University preprint"],
                    "hides": ["Quiet awe at watching Konrad turn a hostile press ultimatum around purely by respecting an editor's real standards"],
                    "must_not_know": ["That Referee B is about to refuse Bylaw 7 outright overnight and mobilize medical-policy resignations"],
                    "nested_tom": ["Miriam believes Dr. Evelyn Park just became an authentic ally of open mathematics, not of Konrad personally"],
                },
            },
            "cause_and_effect": "Beat 195-196 twin setbacks -> Because Konrad respected Evelyn Park's double-blind integrity and asked strictly whether Press Bylaw 7 requires a Commercial Conflict Attestation -> Park independently verifies Chapters 3-4 clean, spots the identical medical-policy emails, and locks trg_blind_referee_conflict_mirror at 6:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_park",
                    "obvious_cliche_reaction": "Quietly slides Konrad a sticky note revealing Referee B's secret name.",
                    "original_chosen_reaction": "Upholds double-blind confidentiality strictly while activating her own formal Bylaw 7 Conflict-of-Interest Attestation after verifying Konrad's math independently with a retired MIT econometrician.",
                    "new_light_reframe": "Preserves 100% institutional realism and sets up an organic, high-stakes collision with Nora's independent trigger.",
                    "voice_fingerprint_check": "Razor-crisp Cambridge editorial precision ('uninsurable Swiss reputational exposure', 'mandatory seventy-two-hour Bylaw Seven').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly steadiness watching real institutional standards work without a single covert trick.",
                    "whole_life_pressure": "Cold March rain soaking the brick walk back to the Cambridge guesthouse; one full evening left to catch breath with Miriam before Wednesday's twin storms.",
                    "sensory_perceptions": {"sight": "Park's steady hand lifting her black umbrella beside his intact Bern slip", "hearing": "Rain hushed against Harvard Square bookshop glass", "touch_and_kinesthetics": "Warm ceramic mug resting beside his coat sleeve", "smell": "Old bindings, wet wool, and black tea", "taste": "Clean Earl Grey"},
                    "triggered_memories": ["Beat 14-15 contrasting Lindqvist's Econometrica ambush with today's clean Bylaw 7 daylight"],
                    "emotions": {"surface_emotion": "austere quiet poise", "hidden_underlying_emotion": "sharp foreboding wondering how fast Nora is already moving on her Six-University upload"},
                    "needs": ["Walk back to the guesthouse with Miriam and leave Boston's clocks outside the bedroom door tonight"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror active and taut inside her twenty-year editorial conscience.",
                    "whole_life_pressure": "Typing the formal Bylaw 7 Conflict-of-Interest Attestation notice before 6:00 PM so it hits Referee B's encrypted portal tonight.",
                    "sensory_perceptions": {"sight": "Konrad's calm, wholly ungrasping posture opposite Miriam's clear gaze", "hearing": "Bookshop espresso steamer hissing softly across the room", "touch_and_kinesthetics": "Cold umbrella handle firm in her palm", "smell": "Paperback glue and damp brick", "taste": "Dry tea"},
                    "triggered_memories": ["Two senior medical-policy editors using the exact phrase 'uninsurable Swiss reputational exposure' ninety minutes apart"],
                    "emotions": {"surface_emotion": "crisp controlled resolve", "hidden_underlying_emotion": "cold professional indignation at suspecting her own board members tried to play her"},
                    "needs": ["Serve Referee B with the mandatory 72-hour Bylaw 7 Attestation cleanly at 6:00 PM"],
                    "intentions": "Walk straight back to her office, dispatch Bylaw 7 to Referee B, and audit her medical-policy board's disclosure sheets quietly.",
                    "internal_monologue": "Two editors emailing ninety minutes apart with identical phrasing about a book outside their series, while an MIT econometrician clears eighty pages to four decimals. Let us see how fast Referee B signs Bylaw Seven.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; warm unguarded pride walking out into the rain beside Konrad.",
                    "whole_life_pressure": "Picking up a fresh pound of dark Sumatran beans and warm rye bread on Mass Ave before heading up to their guesthouse room.",
                    "sensory_perceptions": {"sight": "Amber bookshop lamps reflecting off wet red brick outside", "hearing": "Park's decisive departing cadence", "touch_and_kinesthetics": "Warm shoulder brushing Konrad's wool coat as they stand", "smell": "Rain, paper, and steep tea", "taste": "Clean bergamot finish"},
                    "triggered_memories": ["Beat 139 spending a snow-hushed night at the Cambridge guesthouse right before Rachel broke Rotterdam's Day-45 horizon"],
                    "emotions": {"surface_emotion": "warm grounded brightness", "hidden_underlying_emotion": "quiet longing for nine unhurried hours alone with Konrad away from actuaries and bylaws"},
                    "needs": ["Take Konrad back to the guesthouse and close the door on Boston until dawn"],
                    "intentions": "Stop for hot supper and dark coffee beans, then shut off both phones for the night.",
                    "internal_monologue": "Evelyn Park verified the math herself and triggered Bylaw Seven on her own spine. And tomorrow Claire and Rachel hunt Chapter One-Seventy-Six-J. Tonight belongs strictly to us.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause driving rapid, wholly independent open-data publication from her Cambridge hotel desk.",
                    "whole_life_pressure": "Finishing her strictly mathematical blind variance appendix (zero confidential press quotes, strictly naming the public alpha_m notation overlap) for 6:00 AM upload onto the Six-University Open Ledger.",
                    "sensory_perceptions": {"sight": "Clean LaTeX equations glowing crisp across her laptop screen", "hearing": "Cambridge rain tapping dark window glass", "touch_and_kinesthetics": "Warm mug beside her keyboard", "smell": "Strong coffee", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 108 publishing her unredacted Dorchester audit onto open servers when institutions tried to stall"],
                    "emotions": {"surface_emotion": "fierce sovereign focus", "hidden_underlying_emotion": "stubborn determination never to let an anonymous commercial macro silence verified math"},
                    "needs": ["Publish strictly verifiable mathematical variance on the Six-University ledger by 6:00 AM Wednesday"],
                    "intentions": "Finalize her zero-confidential-quote replication appendix and schedule it live for sunrise before bringing printed copies to Konrad and Claire.",
                    "internal_monologue": "Zero confidential press lines quoted, strictly open mathematical variance noting that alpha subscript m originates in commercial health-actuarial pricing literature. Nobody owns an equation in daylight.",
                    "offscreen_activity": "Prepares and schedules her strictly mathematical Six-University blind variance appendix noting the alpha_m commercial actuarial notation for 6:00 AM Wednesday release.",
                },
            ],
        },
        "screenplay_beat": {"script": s197},
        "player_handoff": {
            "active_dilemma": "Dr. Evelyn Park just armed Press Bylaw 7 (`trg_blind_referee_conflict_mirror`) requiring a 72-hour Commercial Conflict Attestation from Referee B by 6:00 PM, warning that any leak from Nora will make Press Counsel kill the book — while across town Claire and Rachel comb Chapter 176J.",
            "prompt": "Return with Miriam to your quiet Cambridge guesthouse room at 10:15 PM Tuesday night, lay Beat 16's creased white index card beside your intact Bern slip, and shut Boston outside the door until morning.",
        },
    }))

    # =========================================================================
    # BEAT 198: Tue Mar 9, 2027 - 10:15 PM | Cambridge Guesthouse Room | "Sixty-Two Million in the Dark"
    # CONSENSUAL ADULT INTIMACY SEQUENCE #1 (50% non-graphic soft-erotic literary prose -> Beat 199 FADE TO BLACK)
    # =========================================================================
    p198 = (
        "Advancing five hours and five minutes into quiet, rain-hushed Tuesday night at 10:15 PM inside our top-floor "
        "Cambridge guesthouse room after picking up dark Sumatran beans and warm bread along Mass Ave, I latch the "
        "painted oak door against the March drizzle and set Beat Sixteen's creased white index card squarely beside "
        "my intact October 2028 Bern censure slip and bound Chapters Three and Four proofs under the warm bedside lamp. "
        "Telling wholly trigger-free Miriam quietly that Julian Ferrara's sixty-two-million-dollar health-pool defense "
        "is the hardest utilitarian question we have faced since Alder Ridge because a man can genuinely believe he is "
        "saving premiums while quietly charging shift workers for missing screen three, I click my desk notebook shut "
        "and draw her unhurriedly into my arms when she crosses the braided rug into the amber light."
    )
    s198 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "March rain brushes narrow brick dormer glass. Warm amber lamplight glows over Beat Sixteen's creased white card, Konrad's intact Bern slip, and bound manuscript proofs as Miriam steps smoothly into his reach, unfastening the dark wool buttons at his collar. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_cambridge_guesthouse",
            magnitude=25,
            changes={
                "lighting": "warm_amber_bedside_lamp_against_rain_streaked_cambridge_dormer",
                "atmosphere": "unguarded_consensual_adult_warmth_and_shared_clarity",
            },
            cause="Konrad and trigger-free Miriam step away from Boston's actuarial and press storms into quiet Tuesday night sanctuary",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "austere_quiet_poise -> deeply_present_unarmored_warmth",
            },
            cause="Konrad sets Boston's clocks aside completely beside wholly equal Miriam",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "warm_grounded_brightness -> unguarded_tender_closeness",
                "physiological": "warm_unhurried_breath_and_soft_pulse_against_konrad_in_lamplight",
            },
            cause="Trigger-free Miriam meets Konrad in complete emotional parity and sensual warmth",
        ),
        "",
        "MIRIAM",
        "Look at you naming the hardest part out loud before midnight instead of pretending Julian Ferrara is a cheap villain, Konrad. That is why Beat One's ninety-ten question still matters five months later: ninety percent of any room bends to fatigue and polite paternalism when a brilliant actuary waves sixty-two million dollars in the dark. Tomorrow Claire, Rachel, and Arthur hunt the real denominator under Chapter One-Seventy-Six-J, and Dr. Evelyn Park waits on Bylaw Seven.",
        "Right now, though, not one actuary, press lawyer, or Boston rainstorm gets a chair inside this room. Let me slide this heavy wool cleanly off your shoulders and pull you close under the amber lamp.",
        "",
        "She lifts onto her toes, kissing him slow and deep as his warm palms settle steadily along her waist.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth linger warm over mine before you brush gently along the line of my jaw and down the quiet curve of my throat. Feel how effortless my breath turns under your fingertips when neither of us is guarding an angle or keeping score? Slide both warm hands smoothly beneath the soft cotton along my waist and ribs and hold me flush against your chest.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the soft knit cleanly off my shoulder and draw me down beside you onto the heavy quilt.",
        "",
        "Folded wool rests across the painted chair as warm lamplight settles softly over skin and rain-streaked glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your lips return soft and deep to mine without hurrying a single breath of the night. Five months from a rainy library table where you brought two secret coffees, and tonight every single hour we choose this room stays completely clean, wide awake, and unbought. Tomorrow morning we brew fresh dark Sumatran and meet whatever lands from Cambridge and State Street together. Tonight hold me close against you, kiss me slowly, and let the rain seal Mass Ave until daylight.",
    ])
    beats.append((p198, {
        "turn_metadata": {
            "beat_id": 198,
            "scene_title": "Sixty-Two Million in the Dark",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-09T22:15:00Z",
            "in_world_day_label": "Tuesday, Mar 9, 2027 - 10:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 5 minutes",
            "calendar_check": "Advances monotonically +5h 5m from 2027-03-09T17:10:00Z to 2027-03-09T22:15:00Z (Tue Mar 9 night in Cambridge).",
            "why_cut_here": "Delivers Season 4 Act I's first earned consensual adult sensual sequence (50% non-graphic soft-erotic literary prose with wholly trigger-free Miriam, age 25) paired directly with Beat 199's crisp HBO fade-to-black morning reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and wholly trigger-free Miriam want to claim nine honest, unarmored hours of mutual warmth and chosen belonging after Tuesday's bruising Cambridge and Boston clashes.",
                    "what_if_they_fail": "Letting actuarial warfare swallow every quiet hour erodes the exact lived human meaning they are fighting to protect.",
                    "why_now": "10:15 PM Tuesday night before Wednesday morning's inevitable trigger collision.",
                },
                "value_charge_flip": "relational_sanctuary: bruised_tuesday_fatigue -> unguarded_chosen_parity",
                "active_opposition_and_clock": "72h Bylaw 7 clock + Nora's 6:00 AM Six-University preprint upload + Thursday morning DOI Chapter 176J cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Holding onto authentic belonging, craft joy, and unhurried adult intimacy while confronting smart institutional paternalists who hide real costs behind benign headlines.",
            "pressure_and_dilemma": "Claim complete unarmored presence tonight knowing Wednesday dawn brings simultaneous collisions across Cambridge and State Street.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora's 6:00 AM Six-University upload approaches silently off-screen while Konrad and Miriam sleep.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire and Rachel work late on State Street comparing Northstar's public Health Connector filings against Chapter 176J.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park's 6:00 PM Bylaw 7 Commercial Conflict Attestation just landed inside Referee B's encrypted portal.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Park issued a 72-hour Bylaw 7 check at 6:00 PM", "Ferrara's $62M public ER-savings claim requires real Chapter 176J verification rather than rhetoric"],
                    "falsely_believes": ["Tomorrow morning starts with quiet coffee before State Street calls"],
                    "hides": ["Deep unshakeable peace knowing nothing artificial stands between her and Konrad"],
                    "must_not_know": ["That Referee B is already refusing Park's Bylaw 7 Attestation overnight while Nora uploads her Six-University variance check at 6:00 AM"],
                    "nested_tom": ["Miriam believes Konrad's refusal to demonize Julian Ferrara is the exact intellectual honesty that keeps their own ground uncorrupted"],
                },
            },
            "cause_and_effect": "Beat 197 Harvard Square Bylaw 7 breakthrough -> Because Konrad and Miriam deliberately seal Boston's storms outside their Cambridge guesthouse door -> Complete unarmored adult closeness restores their equilibrium right before Beat 199's crisp fade-to-black collision at dawn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Uses purple-prose romance clichés or frets anxiously about whether Konrad will win.",
                    "original_chosen_reaction": "Names the Beat 1 utilitarian tension cleanly without melodrama, then claims unhurried, non-graphic sensual parity completely on her own adult terms.",
                    "new_light_reframe": "Anchors Season 4's emotional core in mutual freedom and authentic belonging rather than tactical tension.",
                    "voice_fingerprint_check": "Warm, clear-eyed Miriam Hale intimacy cadence grounded in specific sensory truth with zero banned tics.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total release of European stoic armor beside a wholly free adult partner.",
                    "whole_life_pressure": "March rain tapping softly against Cambridge brick; nine hours before Wednesday morning breaks.",
                    "sensory_perceptions": {"sight": "Warm amber lamp glow across Miriam's unguarded smile and Beat 16's white card", "hearing": "Steady rain on eaves and soft unhurried breathing", "touch_and_kinesthetics": "Warmth of Miriam's waist, lips, and hands beneath his palms", "smell": "Rain-damp wool, warm skin, and cedar room air", "taste": "Warm kiss"},
                    "triggered_memories": ["Beat 16 writing 'No parlor tricks. No scores kept. Still choosing the room.' on the sunlit ridge overlook"],
                    "emotions": {"surface_emotion": "deep present tenderness", "hidden_underlying_emotion": "quiet lasting gratitude for chosen belonging without strings"},
                    "needs": ["Hold Miriam unhurriedly through the rain-hushed night"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; complete sensual ease and emotional parity.",
                    "whole_life_pressure": "Setting Boston and Cambridge cleanly outside the door until morning Briggs coffee.",
                    "sensory_perceptions": {"sight": "Amber bedside glow warming Konrad's unguarded eyes", "hearing": "Soft rain sealing Mass Ave outside the dormer", "touch_and_kinesthetics": "Konrad's warm palms along her waist, spine, and collarbone", "smell": "Clean wool, rain, and warm skin", "taste": "Slow warm kiss"},
                    "triggered_memories": ["Beat 183 holding Konrad quietly in Capitol Hill snow after 60-40"],
                    "emotions": {"surface_emotion": "radiant unhurried warmth", "hidden_underlying_emotion": "deep steady joy knowing every choice between them is wholly free"},
                    "needs": ["Stay completely present in Konrad's arms until morning light"],
                    "intentions": "Claim the night cleanly together and wake rested for Wednesday.",
                    "internal_monologue": "No parlor tricks, no scores kept, still choosing the room. Let Boston rain all night outside the glass.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror sharpening sharply as Referee B's terse midnight reply hits her press inbox.",
                    "whole_life_pressure": "Reading an unsigned midnight refusal from Referee B threatening three medical-policy advisory resignations if Bylaw 7 is enforced.",
                    "sensory_perceptions": {"sight": "Referee B's terse unsigned refusal glowing cold on her Cambridge home study laptop", "hearing": "Rain drumming hard on her study window", "touch_and_kinesthetics": "Cold porcelain tea mug untouched beside her wrist", "smell": "Old books and late-night tea", "taste": "Cold bergamot"},
                    "triggered_memories": ["Swearing twenty years ago never to let outside donors dictate university-press peer review"],
                    "emotions": {"surface_emotion": "icy startled focus", "hidden_underlying_emotion": "cold furious vindication realizing Konrad and Miriam were right"},
                    "needs": ["Confront Press Counsel and call Konrad first thing Wednesday morning"],
                    "intentions": "Verify Referee B's refusal against the medical-policy advisory roster at dawn.",
                    "internal_monologue": "Referee B just refused to sign a routine Bylaw Seven zero-commercial-interest attestation and threatened three medical-policy advisory resignations by Friday. Somebody on my board is hiding a retainer.",
                    "offscreen_activity": "Receives Referee B's defiant unsigned refusal to sign the Bylaw 7 Commercial Conflict Attestation, coupled with an explicit threat of three medical-policy advisory board resignations.",
                },
            ],
        },
        "screenplay_beat": {"script": s198},
        "player_handoff": {
            "active_dilemma": "While you and Miriam claim nine unguarded hours of warmth in Cambridge, Referee B silently refuses Dr. Evelyn Park's Bylaw 7 Conflict Attestation overnight and Nora's strictly mathematical Six-University variance appendix goes live at 6:00 AM.",
            "prompt": "Cut cleanly across a nine-hour-and-twenty-minute overnight fade-to-black into Wednesday morning at 7:35 AM over fresh dark Sumatran coffee as Nora arrives with her uploaded preprint and Dr. Evelyn Park rings furious on speakerphone.",
        },
    }))

    # =========================================================================
    # BEAT 199: Wed Mar 10, 2027 - 7:35 AM | Cambridge Guesthouse Parlor | "The Preprint Collision"
    # CRISP HBO FADE TO BLACK + LIVE TRIGGER COLLISION #1 (trg_monograph_open_referee_clause x trg_blind_referee_conflict_mirror)
    # =========================================================================
    p199 = (
        "Cutting cleanly across a nine-hour-and-twenty-minute overnight fade-to-black into crisp, rain-washed "
        "Wednesday morning at 7:35 AM, March tenth inside our sunlit Cambridge guesthouse parlor, I pour fresh dark "
        "Sumatran coffee beside Beat Sixteen's creased white index card, the face-up store receipt, and my intact "
        "October 2028 Bern censure order as Miriam joins me in her warm cream cardigan. Opening the parlor door as "
        "Dr. Nora Lindholm steps in carrying printed copies of her freshly uploaded 6:00 AM Six-University blind "
        "methodological variance appendix just as Dr. Evelyn Park dials onto my phone furious from New England "
        "University Press, I put Park straight onto speaker without hiding a single word and watch two proud "
        "scholarly triggers collide live across the oak table."
    )
    s199 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Bright Wednesday sun flashes across wet Cambridge brick. Wearing her cream wool cardigan, Miriam sets steaming dark Sumatran mugs beside Beat Sixteen's card as Nora drops fresh Six-University variance sheets onto oak and Dr. Evelyn Park's sharp voice breaks live over speakerphone. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_monograph_open_referee_clause",
            trigger_id="trg_monograph_open_referee_clause",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Nora uploaded her strictly mathematical Six-University blind variance appendix noting alpha_m at 6:00 AM",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Dr. Evelyn Park's Bylaw 7 trigger collides live with Nora's preprint and Referee B's defiant unsigned refusal",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_six_univ_variance_preprint",
            magnitude=50,
            changes={
                "ownership_possession": "npc_nora_published_onto_six_university_open_ledger",
                "spatial_location": "cambridge_guesthouse_parlor_table_and_public_ledger",
                "functional_or_digital_state": "published_6am_zero_confidential_quote_replication_appendix_flagging_alpha_m_commercial_health_actuarial_macro",
            },
            cause="Dr. Nora Lindholm publishes her open-data variance appendix onto the Six-University ledger",
        ),
        "",
        "DR. EVELYN PARK (OVER SPEAKER)",
        "Good morning, Mr. Lindner, and put Dr. Nora Lindholm on speaker right this second if she is standing in your parlor! Press counsel just woke me at seven-fifteen waving a brand-new Six-University Open Ledger preprint uploaded at six AM flagging commercial actuarial alpha subscript m notation! I gave you ONE strict condition in Harvard Square last night while Bylaw Seven ran!",
        "",
        "NORA",
        "Right here on speaker, Dr. Park, and read my uploaded appendix before your Press counsel faints! ZERO confidential peer-review lines quoted, ZERO university press named, ZERO anonymous referee identified! Every single equation on my Six-University ledger is strictly public open-econometrics verification of Dorchester, Stowe, Rotterdam, and published 2025 commercial actuarial white papers!",
        "My sovereign Six-University lectureship exists so verified math cannot be smothered in the dark while commercial consultants hide behind an author's intact Swiss censure. Now answer ONE honest question across the wire, Dr. Park: did Referee B sign your Bylaw Seven zero-commercial-interest attestation last night, or did they balk?!",
        "",
        "Dead quiet holds the Cambridge phone line for two taut seconds before Evelyn Park exhales crisp and cold. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=50,
            changes={
                "emotional": "austere_principled_vigilance -> cornered_cold_fury",
                "knowledge_gained": "nora_preprint_quoted_zero_confidential_press_lines_while_referee_b_refused_bylaw_7_attestation_and_threatened_three_board_resignations",
            },
            cause="Park confronts simultaneous pressure from Nora's clean preprint and Referee B's unsigned refusal",
        ),
        "",
        "DR. EVELYN PARK (OVER SPEAKER)",
        "Fine, Dr. Lindholm, since you kept confidential press quotes cleanly off your preprint, my General Counsel cannot kill the file for breach today. Now hear the ugly half that hit my inbox at midnight: Referee B sent back an UNSIGNED REFUSAL to sign Bylaw Seven! Worse, Referee B's note warned that enforcing commercial-conflict attestations over Chapters Three and Four will trigger the immediate resignation of THREE senior editors on our medical-policy advisory board!",
        "I am pulling our Press accounting and advisory-board disclosure records myself this morning under Bylaw Seven. Stay clear of my building until I verify who pays those three editors, because if Press counsel smells one speck of commercial coordination, my whole spring catalog explodes! Goodbye!",
        "",
        "The line clicks dead. Miriam glances smoothly from the quiet speakerphone to Nora's crisp variance pages, lifting her steaming dark Sumatran cup.",
        "",
        "MIRIAM",
        "Referee B refused to sign a basic zero-commercial-interest attestation and threatened THREE medical-policy advisory board resignations by midnight. Congratulations, Nora, you kept every press quote cleanly out of your upload AND forced Evelyn Park straight into her own accounting ledgers! Now check your buzzing phone, because Claire Hargrove just sent three urgent lines from State Street demanding we get downtown by eleven-forty sharp.",
    ])
    beats.append((p199, {
        "turn_metadata": {
            "beat_id": 199,
            "scene_title": "The Preprint Collision",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-10T07:35:00Z",
            "in_world_day_label": "Wednesday, Mar 10, 2027 - 7:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 20 minutes",
            "calendar_check": "Advances monotonically +9h 20m overnight fade-to-black from 2027-03-09T22:15:00Z to 2027-03-10T07:35:00Z (Wed Mar 10 morning).",
            "why_cut_here": "Delivers the crisp HBO fade-to-black aftermath directly into Live Trigger Collision #1 (`trg_monograph_open_referee_clause` on Nora x `trg_blind_referee_conflict_mirror` on Park), revealing Referee B's defiant unsigned refusal and threatened triple board resignation while hooking State Street's 11:40 AM crisis.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Park wants to keep Press counsel from killing the manuscript while checking Bylaw 7; Nora insists on open mathematical transparency without leaking press quotes; Referee B wants to intimidate Park with three board resignations.",
                    "what_if_they_fail": "Three medical-policy board resignations could force Press leadership to override Park and dump Konrad's monograph anyway.",
                    "why_now": "7:35 AM Wednesday right after Nora's 6:00 AM upload and Referee B's midnight unsigned refusal.",
                },
                "value_charge_flip": "cambridge_conflict_audit: suspected_anomaly -> confirmed_bylaw_7_refusal_and_board_revolt_threat",
                "active_opposition_and_clock": "Three medical-policy board resignation threats + Press accounting audit + State Street 11:40 AM call.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Referee B's refusal to sign Bylaw 7 virtually confirms an undisclosed commercial tie, yet threatening three senior advisory-board resignations turns an academic peer-review dispute into an institutional civil war inside New England University Press.",
            "pressure_and_dilemma": "Park must audit her own advisory board's funding ties under Bylaw 7 while Claire's urgent State Street text signals Northstar already spotted Nora's 6:00 AM preprint.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Fires cleanly at 6:00 AM with zero confidential press quotes, colliding directly with Park's Bylaw 7 clock without breaching confidentiality.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Referee B's midnight unsigned refusal triggers Park to audit Press advisory-board disclosure records under Bylaw 7.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire urgently summons everyone to State Street for 11:40 AM after Northstar's outside attorneys react to Nora's 6:00 AM preprint.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["Nora published strictly mathematical open variance with zero confidential press lines", "Referee B refused unsigned to sign Bylaw 7 and threatened three medical-policy board resignations"],
                    "falsely_believes": ["Her internal Press accounting check will stay quietly inside Cambridge before Northstar's attorneys notice"],
                    "hides": ["Fierce quiet resolve refusing to let advisory board politics bully her acquisitions chair"],
                    "must_not_know": ["That Northstar's outside attorneys are already drafting a legal threat letter to Press General Counsel"],
                    "nested_tom": ["Park believes Nora Lindholm is maddeningly blunt yet scrupulously careful about statutory lines"],
                },
                "npc_nora": {
                    "knows": ["Referee B refused Bylaw 7 unsigned and threatened three medical-policy board resignations", "Park is auditing her own press advisory board records today"],
                    "falsely_believes": ["Her 6:00 AM upload landed cleanly with zero blowback across the Charles River in Boston"],
                    "hides": ["Fierce vindication hearing Referee B balk at a plain zero-conflict signature"],
                    "must_not_know": ["That Northstar's attorneys already cited her 6:00 AM preprint in a harassment letter to Martha Delgado (revealed Beat 200)"],
                    "nested_tom": ["Nora believes Evelyn Park's own editorial spine just locked onto the exact same trail they are hunting"],
                },
            },
            "cause_and_effect": "Beat 198 unarmored Cambridge night -> Because Nora's 6:00 AM Six-University upload collided live with Referee B's midnight Bylaw 7 refusal -> Park commits to auditing her press advisory board while Claire's urgent State Street message pulls them downtown for 11:40 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_park",
                    "obvious_cliche_reaction": "Breaks down apologizing to Nora and instantly accepts Konrad's manuscript.",
                    "original_chosen_reaction": "Starts furious over Press counsel's wake-up call, acknowledges grudgingly that Nora kept confidential lines out, and bluntly discloses the genuine three-editor resignation threat bearing down on her spring catalog.",
                    "new_light_reframe": "Keeps Park razor-sharp and autonomous rather than subservient.",
                    "voice_fingerprint_check": "Crisp high-pressure executive editor cadence ('if Press counsel smells one speck of commercial coordination').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear-eyed morning equilibrium watching two independent institutional actors—Nora and Evelyn Park—test each other on clean rules without a single manipulative push.",
                    "whole_life_pressure": "Four hours before Claire's 11:40 AM State Street session; keeping self-paid travel receipts tidy.",
                    "sensory_perceptions": {"sight": "Morning sun gleaming across Beat 16's white card, the Briggs receipt, and Nora's fresh equations", "hearing": "Park's clipped fury turning into cold determination over speakerphone", "touch_and_kinesthetics": "Hot dark Sumatran mug warm against his fingers", "smell": "Coarse-ground Sumatran coffee and toasted rye", "taste": "Rich dark roast"},
                    "triggered_memories": ["Beat 140 waking cleanly beside Miriam to discover Rotterdam's Day-45 horizon"],
                    "emotions": {"surface_emotion": "lucid unhurried alertness", "hidden_underlying_emotion": "sharp anticipation realizing Referee B's refusal just tied Cambridge directly to Boston's health docket"},
                    "needs": ["Get downtown to State Street's hallway chair by 11:40 AM honoring October 2028"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause humming cleanly after surviving Park's legal scrutiny.",
                    "whole_life_pressure": "Answering two graduate students' regression emails on the Red Line ride downtown.",
                    "sensory_perceptions": {"sight": "Miriam's quiet smile over dark Sumatran steam", "hearing": "Park admitting Referee B sent an unsigned refusal", "touch_and_kinesthetics": "Warm coffee mug steady in her hands", "smell": "Fresh dark roast and rain-washed air", "taste": "Clean black coffee"},
                    "triggered_memories": ["Beat 108 refusing to fold under David Chen's threats"],
                    "emotions": {"surface_emotion": "crisp dry triumph", "hidden_underlying_emotion": "mild unease wondering why Claire's State Street text looks so terse"},
                    "needs": ["Ride downtown to State Street and see what Rachel pulled off Northstar's public filings"],
                    "intentions": "Finish coffee quickly and head to State Street for 11:40 AM.",
                    "internal_monologue": "Unsigned refusal plus three medical-policy board resignations. Whoever sits behind Referee B is terrified of putting their name next to alpha subscript m. Now what set Claire off on State Street?",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; grounded morning warmth pivoting smoothly into daylight focus.",
                    "whole_life_pressure": "Checking her phone for Claire's terse State Street text while packing notebooks.",
                    "sensory_perceptions": {"sight": "Sunlight catching steam rising between their two mugs and Beat 16's card", "hearing": "The clean click of Park ending the call", "touch_and_kinesthetics": "Warm cream cardigan sleeves folded softly at her wrists", "smell": "Dark Sumatran beans and warm bread", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 184 morning Sumatran in Capitol Hill before riding north"],
                    "emotions": {"surface_emotion": "bright composed steadiness", "hidden_underlying_emotion": "warm lingering glow from last night sharpening into clear curiosity over Claire's message"},
                    "needs": ["Bring Konrad and Nora cleanly to State Street before 11:40 AM"],
                    "intentions": "Rinse the mugs cleanly, grab coats, and meet Claire and Rachel downtown.",
                    "internal_monologue": "Three medical-policy editors threatening to quit over two economics chapters. Evelyn Park is not letting that go. Let us see what Claire and Rachel just uncovered on State Street.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-sharp quantitative craft pride burning bright after an all-night run through public Massachusetts Health Connector statutory tables.",
                    "whole_life_pressure": "Holding Claire back from exploding before Nora walks into State Street at 11:40 AM.",
                    "sensory_perceptions": {"sight": "Two printed zero-PII aggregate tables proving Northstar's $62M baseline came from salaried 2024 tech/finance staff while subsidized copays jumped $29.4M", "hearing": "Claire pacing past the frosted glass reading Northstar's new harassment letter to Martha Delgado", "touch_and_kinesthetics": "Highlighter capped crisp beside her keyboard", "smell": "Burnt State Street drip coffee and paper toner", "taste": "Dry espresso"},
                    "triggered_memories": ["Beat 140 cracking Rotterdam's 45-day horizon overnight alongside Nora"],
                    "emotions": {"surface_emotion": "calm dry focus", "hidden_underlying_emotion": "fierce satisfaction holding $29.4M of wholly public aggregate proof"},
                    "needs": ["Keep Claire and Nora from tearing each other's heads off at 11:40 AM so both see the $29.4M gap"],
                    "intentions": "Lay the public 2026 aggregate copay-collection table squarely between Claire and Nora the instant they clash.",
                    "internal_monologue": "Northstar's lawyers tried to rattle Martha Delgado over Nora's six AM preprint, and Claire is furious. Wait until both of them read line twelve: twenty-nine-point-four million dollars in higher public copay collections in six months.",
                    "offscreen_activity": "Completes her zero-PII aggregate audit of Massachusetts Health Connector's 2026 public statutory filings showing a $29.4M six-month copay jump alongside Northstar's salaried-cohort $62M baseline.",
                },
            ],
        },
        "screenplay_beat": {"script": s199},
        "player_handoff": {
            "active_dilemma": "Nora's 6:00 AM Six-University preprint survived Press counsel while exposing Referee B's unsigned Bylaw 7 refusal and a triple medical-policy board resignation threat, and Claire Hargrove just sent an urgent summons to State Street for 11:40 AM.",
            "prompt": "Cross the river to Massachusetts's Open Audit Board hallway on State Street at 11:40 AM, take your plain wooden chair cleanly outside the frosted doorway honoring October 2028, and listen as Claire confronts Nora and Rachel reveals Northstar's aggregate public numbers.",
        },
    }))

    # =========================================================================
    # BEAT 200: Wed Mar 10, 2027 - 11:40 AM | Massachusetts Open Audit Board Office, State Street | "Jurisdiction and Precision"
    # FRICTION BEAT ("someone behaves badly") + $29.4M Aggregate Copay Discovery
    # =========================================================================
    p200 = (
        "Advancing four hours and five minutes across Boston to 11:40 AM Wednesday inside the fluorescent-lit State "
        "Street corridor outside Massachusetts's Open Civic Utility Audit Board suite, I keep my winter coat buttoned "
        "and take my familiar plain wooden chair two feet outside the open frosted-glass doorway beside my intact "
        "October 2028 Bern censure slip so not one word of state insurance or utility consulting leaves my lips. "
        "Watching Claire Hargrove slap Northstar's fresh legal letter straight onto the steel desk and snap fiercely "
        "at Dr. Nora Lindholm over the six AM preprint while Dr. Rachel Solis waits for one clean breath to lay "
        "Massachusetts Health Connector's public twenty-nine-point-four-million-dollar aggregate copay jump directly "
        "between them, I stay silent behind the glass line and watch genuine craft cut straight through friction."
    )
    s200 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - LATE MORNING",
        "",
        "Fluorescent strips buzz over gray steel cabinets and four thriving city utility charts. Konrad sits outside the open frosted doorway beside his intact Bern slip as Claire Hargrove drops a crisp legal letter onto metal opposite Nora and Miriam while Rachel Solis holds two green-striped aggregate sheets. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_doi_harassment_letter",
            magnitude=50,
            changes={
                "ownership_possession": "northstar_outside_counsel_copied_to_martha_delgado_and_claire_hargrove",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "formal_letter_to_doi_accusing_claire_audit_board_and_nora_preprint_of_coordinated_harassment_with_censured_author",
            },
            cause="Northstar's outside attorneys weaponize Nora's 6:00 AM preprint in a letter to DOI Chief Examiner Martha Delgado",
        ),
        "",
        "CLAIRE HARGROVE",
        "Next time you decide to drop a six AM preprint onto Six-University servers referencing commercial health-actuarial notation, Dr. Lindholm, pick up a telephone before you hand Northstar's outside lawyers ammunition! Read paragraph two of the letter Northstar just copied straight onto Chief Examiner Martha Delgado's desk twenty minutes ago: they accuse MY public audit board of coordinating with an outside lecturer and a Swiss-censured theorist to harass a licensed state health vendor!",
        "Delgado already threw my utility binder out of her conference room yesterday afternoon! You nearly handed Julian Ferrara the exact excuse he wanted to get Thursday morning's Chapter One-Seventy-Six-J window slammed shut permanently!",
        "",
        "NORA",
        "Oh, spare me the cautious Boston litigator lecture, Claire! I quoted ZERO confidential press lines, I never typed Massachusetts Audit Board anywhere on my preprint, and while you were worrying about hurting Martha Delgado's feelings, my upload just forced Dr. Evelyn Park to catch Referee B refusing a zero-conflict signature! Forty-two thousand consenting working adults are getting bumped from fifteen-dollar to sixty-five-dollar copays every quarter because nobody dared touch the equation!",
        "",
        "Rachel Solis slaps two crisp, wholly public Massachusetts Health Connector statistical tables squarely over Northstar's legal letter, cutting both voices off flat. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_health_connector_29m_table",
            magnitude=75,
            changes={
                "ownership_possession": "npc_rachel_solis_compiled_from_public_ma_health_connector_filings",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "zero_pii_public_aggregate_audit_proving_ferrara_62m_claim_uses_2024_salaried_employer_cohort_while_subsidized_copay_collections_jumped_29_4m_in_six_months",
            },
            cause="Rachel Solis cracks Northstar's $62M ER-savings headline using strictly public aggregate Health Connector rate tables",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=50,
            changes={
                "emotional": "stung_controlled_poise -> razor_statutory_clarity",
                "knowledge_gained": "ferrara_62m_baseline_uses_salaried_2024_office_workers_while_subsidized_copays_spiked_29_4m_in_six_months",
            },
            cause="Rachel's wholly public zero-PII $29.4M table gives Claire an authentic Chapter 176J statutory spear",
        ),
        "",
        "RACHEL SOLIS",
        "Both of you quit swinging at each other for thirty seconds and read TWO completely public, zero-PII columns I pulled overnight off Massachusetts Health Connector's 2026 statutory rate archive! Column one: Julian Ferrara's famous sixty-two-million-dollar avoided-ER forecast was NOT modeled on subsidized Massachusetts shift workers! Read footnote eleven: Northstar imported its baseline off a 2024 commercial employer cohort of salaried tech and finance staff who get paid daytime clinic leave!",
        "Now read column two right beside it: across Massachusetts's subsidized Health Connector plans running Northstar's Clinical Adherence Nudges over the past six months, aggregate adult out-of-pocket copay collections spiked TWENTY-NINE-POINT-FOUR MILLION DOLLARS! Nearly HALF of Ferrara's claimed public pool savings is silent copay-tier migration off missed three-screen attestations!",
        "",
        "Claire exhales slowly, her sharp anger vanishing instantly into cold, surgical litigator focus as she looks straight at Nora and then past the open glass toward Miriam.",
        "",
        "CLAIRE HARGROVE",
        "I owe you half an apology, Nora, and you owe me a phone call next time before six AM. Rachel, you just solved Martha Delgado completely! Delgado does NOT care about my Utility Audit Board's turf; she cares about Massachusetts statutory rate accuracy! Prof. Gert just texted from Montpelier's public archive saying he found an exact statutory lever inside Tobias's Chapter One-Seventy-Six-J book. Boston Public Library Civic Annex at four-fifteen sharp, public room so Konrad stays spotless on Bern; let us put Arthur on speaker and build Martha Delgado's Thursday docket!",
    ])
    beats.append((p200, {
        "turn_metadata": {
            "beat_id": 200,
            "scene_title": "Jurisdiction and Precision",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-03-10T11:40:00Z",
            "in_world_day_label": "Wednesday, Mar 10, 2027 - 11:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 5 minutes",
            "calendar_check": "Advances monotonically +4h 5m from 2027-03-10T07:35:00Z to 2027-03-10T11:40:00Z (Wed Mar 10 late morning on State Street).",
            "why_cut_here": "Delivers raw, character-grounded friction between Claire and Nora over Northstar's harassment letter to Martha Delgado, then snaps straight into Rachel Solis's game-changing zero-PII public aggregate discovery ($62M salaried-cohort mismatch + $29.4M six-month copay jump).",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire wants tactical discipline so Delgado doesn't close Thursday's door; Nora insists on sovereign scholarly speed; Rachel wants both to lock onto the $29.4M public aggregate proof.",
                    "what_if_they_fail": "Internal division plus Northstar's harassment letter convinces Martha Delgado to ignore them on Thursday morning.",
                    "why_now": "Twenty-two hours until Martha Delgado's Thursday morning Chapter 176J cutoff.",
                },
                "value_charge_flip": "audit_evidence: blind_suspicion_vs_62m_headline -> verified_29_4m_public_copay_spike_and_salaried_cohort_flaw",
                "active_opposition_and_clock": "Northstar's harassment letter to DOI + Martha Delgado's Thursday morning Chapter 176J cutoff.",
                "someone_behaves_badly": "Claire Hargrove snaps harshly at Nora over the 6:00 AM preprint, and Nora fires back mocking Claire's 'cautious Boston litigator lecture' before Rachel shuts both down with hard math.",
            },
            "core_problem": "Nora's independent speed gave Northstar's lawyers a real pretext to paint Massachusetts's Audit Board as biased in front of Martha Delgado, requiring purely objective, zero-PII Chapter 176J statutory proof.",
            "pressure_and_dilemma": "Claire cannot walk back into DOI claiming utility authority; she must hand Martha Delgado undeniable Massachusetts rate-accuracy proof belonging strictly to Delgado's own statute.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora's 6:00 AM preprint just drew direct counterfire from Northstar's outside attorneys onto Martha Delgado's desk.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Rachel's wholly public zero-PII $29.4M aggregate copay table gives Claire's Patient Tier Sunlight Rule concrete empirical teeth without touching HIPAA PII.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park is quietly auditing New England University Press's advisory board accounting records in Cambridge.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Northstar's attorneys copied Martha Delgado accusing Claire and Nora of coordinated harassment", "Ferrara's $62M baseline came from a 2024 salaried tech/finance cohort", "Subsidized Health Connector copay collections jumped $29.4M in six months", "Prof. Gert found a direct statutory lever in Chapter 176J"],
                    "falsely_believes": ["Northstar will stop at sending a warning letter to DOI rather than threatening New England University Press directly"],
                    "hides": ["Genuine relief that Rachel's zero-PII public numbers just rescued their Thursday morning standing"],
                    "must_not_know": ["That Northstar's outside counsel is also preparing a pre-litigation defamation letter against Evelyn Park's press"],
                    "nested_tom": ["Claire believes Nora respects hard numbers enough to coordinate timing before Thursday morning"],
                },
                "npc_rachel_solis": {
                    "knows": ["Footnote 11 of Northstar's filing admits the $62M baseline comes from a salaried commercial cohort", "Subsidized copay collections jumped $29.4M in six months on wholly public zero-PII tables"],
                    "falsely_believes": ["Exposing the salaried-cohort mismatch alone will make Julian Ferrara retreat on Thursday"],
                    "hides": ["Quiet pride stepping in cleanly as the room's cool-headed quantitative anchor"],
                    "must_not_know": ["That Ferrara actually believes taxing missed check-ins to cross-subsidize base premiums is defensible utilitarian triage"],
                    "nested_tom": ["Rachel believes Martha Delgado will read a $29.4M public rate variance in five seconds flat"],
                },
            },
            "cause_and_effect": "Beat 199 Nora's 6:00 AM upload -> Because Northstar's lawyers tried to use Nora's preprint to poison Martha Delgado, sparking a sharp Claire-vs-Nora clash -> Rachel Solis cuts cleanly through with the wholly public $29.4M copay jump and salaried-cohort flaw, setting up Prof. Gert's 4:15 PM Chapter 176J reveal.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Smiles serenely and congratulates Nora on every unilateral move.",
                    "original_chosen_reaction": "Calls Nora out bluntly for handing Northstar's lawyers a coordination pretext right before Delgado's deadline, then offers only a crisp, unsentimental 'half an apology' once Rachel's math opens the true statutory path.",
                    "new_light_reframe": "Preserves real adult friction and earned mutual respect among formidable women.",
                    "voice_fingerprint_check": "Sharp Boston ex-partner litigator precision ('I owe you half an apology, Nora, and you owe me a phone call next time').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Silent disciplined compliance outside the frosted doorway watching how genuinely sharp allies self-correct without needing a puppeteer.",
                    "whole_life_pressure": "Four and a half hours until 4:15 PM at Boston Public Library Civic Annex.",
                    "sensory_perceptions": {"sight": "Rachel's green-striped public tables covering Northstar's glossy legal letterhead", "hearing": "Claire and Nora snapping briskly before dropping straight into hard numbers", "touch_and_kinesthetics": "Plain wooden hallway chair firm beneath him beside his intact Bern slip", "smell": "State Street office toner and damp wool", "taste": "Clean coffee finish"},
                    "triggered_memories": ["Beat 168 watching Claire and Nora clash over New Hampshire right before Miriam saw the Concord Clause"],
                    "emotions": {"surface_emotion": "composed attentive calm", "hidden_underlying_emotion": "quiet amusement watching Rachel command a room she once feared whispering in"},
                    "needs": ["Walk over to Copley Square by 4:15 PM and hear Prof. Gert's Chapter 176J statutory catch"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule locking sharply onto Rachel's $29.4M zero-PII proof.",
                    "whole_life_pressure": "Drafting a formal public-interest Chapter 176J petition tonight while relinquishing Utility Board turf cleanly.",
                    "sensory_perceptions": {"sight": "Twenty-nine-point-four million highlighted clean in green ink", "hearing": "Rachel explaining footnote eleven's salaried tech/finance cohort", "touch_and_kinesthetics": "Northstar's legal letter shoved neatly aside beneath Rachel's table", "smell": "Old office paper and rain", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 169 winning Gordon Bates by handing him the pen on New Hampshire's federalism clause"],
                    "emotions": {"surface_emotion": "clipped recovered command", "hidden_underlying_emotion": "fierce excitement realizing she can surrender turf to Martha Delgado just like she did to Concord"},
                    "needs": ["Hear Prof. Gert's exact Chapter 176J statutory section at 4:15 PM"],
                    "intentions": "Meet everyone at BPL Civic Annex at 4:15 PM and draft an airtight zero-turf statutory filing for Martha Delgado.",
                    "internal_monologue": "Salaried tech workers with paid daytime leave used to model subsidized shift workers, while copays jumped twenty-nine-point-four million in six months. Martha Delgado is going to eat that footnote alive.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Calm technical mastery knowing zero-PII public tables are wholly immune to HIPAA or trade-secret objections.",
                    "whole_life_pressure": "Grabbing real lunch after twelve straight hours staring at Health Connector CSV tables.",
                    "sensory_perceptions": {"sight": "Claire and Nora both leaning cleanly over column two", "hearing": "The office radiator clanking steadily beneath the window", "touch_and_kinesthetics": "Printed aggregate sheets warm from the State Street printer", "smell": "Fresh toner and dark roast", "taste": "Cold espresso"},
                    "triggered_memories": ["Beat 185 solving Antwerp's 87% postal re-identification on an Amtrak tray table"],
                    "emotions": {"surface_emotion": "dry grounded command", "hidden_underlying_emotion": "quiet pride realizing Massachusetts's public-data templates are unstoppable when nobody cheats on PII"},
                    "needs": ["Pair her $29.4M table with Prof. Gert's Chapter 176J section at 4:15 PM"],
                    "intentions": "Pack clean copies for Copley Square and keep everyone strictly HIPAA-clean.",
                    "internal_monologue": "Twenty-nine-point-four million in public aggregate copay jumps, zero patient names touched, straight off Health Connector's own files. Now let us hear what Arthur Gert found in Chapter One-Seventy-Six-J.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause tempered slightly by seeing how fast Northstar's counsel tried to weaponize her upload.",
                    "whole_life_pressure": "Emailing Amherst's department chair a brief note confirming her Friday seminar runs as scheduled.",
                    "sensory_perceptions": {"sight": "Northstar's glossy law-firm letterhead calling her a coordinated harasser", "hearing": "Claire giving her half an apology and demanding a heads-up next time", "touch_and_kinesthetics": "Pen rolling briskly between her fingers", "smell": "State Street office air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 182 apologizing to Claire after pushing for a quiet Amherst trustee bailout"],
                    "emotions": {"surface_emotion": "cool prickly candor", "hidden_underlying_emotion": "genuine respect for Rachel's footnote-eleven catch"},
                    "needs": ["See how Northstar's $29.4M copay jump maps onto alpha_m at 4:15 PM"],
                    "intentions": "Head to Boston Public Library Civic Annex at 4:15 PM and coordinate cleanly with Claire before Thursday's DOI hearing.",
                    "internal_monologue": "Fine, I will text Claire before my next six AM upload. And footnote eleven using salaried daytime office staff to model shift-working chronic-care adults? That is textbook omitted-variable distortion.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp archival focus preparing his 4:15 PM Montpelier speakerphone briefing.",
                    "whole_life_pressure": "Ruth reminding him to eat lunch before spending another afternoon on Massachusetts statutory annotations.",
                    "sensory_perceptions": {"sight": "Massachusetts General Laws Chapter 176J Section 6(b) tabbed cleanly in red", "hearing": "Snow dripping steadily off Montpelier library eaves", "touch_and_kinesthetics": "Warm soup mug beside his legal pad", "smell": "Maple wood and hot broth", "taste": "Savory vegetable soup"},
                    "triggered_memories": ["Beat 165 watching Gordon Bates freeze when he read Section 914 Paragraph 6(c) verbatim over speakerphone"],
                    "emotions": {"surface_emotion": "dry satisfied calm", "hidden_underlying_emotion": "warm affection knowing his unpaid Montpelier desk still breaks Boston deadlocks cleanly"},
                    "needs": ["Read Chapter 176J Section 6(b) verbatim onto Claire's notepad at 4:15 PM"],
                    "intentions": "Double-check the exact 2.5% aggregate out-of-pocket tier-variance threshold before dialing Copley Square.",
                    "internal_monologue": "Two-point-five percent aggregate out-of-pocket tier variance triggers mandatory zero-PII denominator filing under Section Six-B, and Rachel just found twenty-nine-point-four million dollars. Martha Delgado cannot ignore her own statute.",
                    "offscreen_activity": "Verifies 2024 Massachusetts Division of Insurance advisory bulletins confirming Chapter 176J Section 6(b)'s mandatory aggregate tier-variance filing rule ahead of the 4:15 PM call.",
                },
            ],
        },
        "screenplay_beat": {"script": s200},
        "player_handoff": {
            "active_dilemma": "Northstar's outside attorneys just tried to poison Martha Delgado over Nora's 6:00 AM preprint, yet Rachel Solis cracked Northstar's $62M ER-savings headline using strictly public aggregate tables showing a salaried 2024 cohort mismatch and a $29.4M six-month subsidized copay jump.",
            "prompt": "Meet Claire, Rachel, Nora, and Miriam at Boston Public Library's Civic Annex at 4:15 PM (sitting six feet back by the stone sill honoring October 2028) as Prof. Gert dials live from Montpelier with Chapter 176J Section 6(b).",
        },
    }))

    return beats


def build_beats_201_to_204() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 201-204 (Episode 17: Chapter 176J & The Aggregate Denominator)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 201: Wed Mar 10, 2027 - 4:15 PM | Boston Public Library Civic Annex | "The Unaffiliated Baseline"
    # =========================================================================
    p201 = (
        "Advancing four hours and thirty-five minutes across rain-slick Copley Square to 4:15 PM Wednesday inside "
        "Boston Public Library's green-lamped Civic Annex where Brussels broke eight to seven three weeks ago, I "
        "honor my intact October 2028 Bern censure strictly by sitting six full feet back along the cold stone "
        "windowsill beside my printed monograph preprint and self-paid T receipt while Claire Hargrove, Dr. Rachel "
        "Solis, Dr. Nora Lindholm, and Miriam spread Tobias's green Chapter One-Seventy-Six-J volume beside Rachel's "
        "twenty-nine-point-four-million-dollar aggregate table. Keeping silent behind my rail as Prof. Gert connects "
        "live from Montpelier's public archive with Section Six-B, I listen closely as Claire prepares to surrender "
        "her own Utility Board's jurisdiction cleanly onto Martha Delgado's desk tomorrow morning."
    )
    s201 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - LATE AFTERNOON",
        "",
        "Green banker's lamps glow against rainy Copley arches. Konrad sits six full feet back on the stone sill beside his intact Bern slip as Claire Hargrove, Rachel Solis, Nora, and Miriam lean toward the speakerphone linking Prof. Gert in Montpelier. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_ch176j_section_6b_citation",
            magnitude=75,
            changes={
                "ownership_possession": "npc_prof_gert_transmitted_verbatim_from_montpelier_public_archive",
                "spatial_location": "bpl_civic_annex_oak_table",
                "functional_or_digital_state": "ma_general_laws_ch_176j_section_6b_mandating_aggregate_zero_pii_tier_migration_denominator_filing_whenever_out_of_pocket_variance_exceeds_2_5_percent",
            },
            cause="Prof. Gert uncovers Chapter 176J Section 6(b) requiring mandatory zero-PII aggregate tier-migration filings",
        ),
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Good afternoon, Copley Square; zero-dollar Emeritus scholar speaking strictly off Montpelier's public terminal, pension still permanently gone and worth every penny today! Turn to page forty-eight of Tobias's green statute book, Claire: Massachusetts General Laws Chapter One-Seventy-Six-J, Section Six-B, 'Aggregate Out-of-Pocket Tier Variance Disclosure.'",
        "Read the two golden lines straight onto Martha Delgado's morning docket: trade-secret protection under Massachusetts insurance law shields proprietary actuarial source code, NEVER aggregate copay-tier migration counts! Whenever any risk-scoring or clinical-adherence rider drives MORE than two-point-five percent of aggregate subsidized plan out-of-pocket tier variance, the carrier MUST file unredacted zero-PII aggregate migration denominators with the Division of Insurance before May first rate certification!",
        "",
        "RACHEL SOLIS",
        "Wait a second, Arthur! Twenty-nine-point-four million dollars across Massachusetts's subsidized chronic-care copay pool is SIX-POINT-EIGHT PERCENT aggregate out-of-pocket tier variance, nearly TRIPLE Section Six-B's two-point-five percent statutory trigger! And zero individual patient HIPAA records touched anywhere in the calculation!",
        "",
        "CLAIRE HARGROVE",
        "Bless Tobias Marsh for dropping a green statute book off-clock and bless you, Arthur! Now listen to how we walk into Causeway Street at nine-forty-five tomorrow morning without making Martha Delgado's hackles rise one millimeter: I am NOT marching in waving Massachusetts's Open Civic Utility Audit Board! Remember New Hampshire's Concord Clause last month? I surrender utility-board jurisdiction on health plans formally on Martha Delgado's own record, hand her Section Six-B alongside Rachel's six-point-eight percent variance table, and ask strictly as a Massachusetts public-interest petitioner whether the Division of Insurance is going to certify May first rates blind!",
        "",
        "MIRIAM",
        "Pair one empirical anchor straight beside Section Six-B, Claire, so Julian Ferrara cannot scare Martha Delgado into believing open portals wreck medication refills! Worcester and Lowell municipal employee benefit pools already enroll consenting working adults aged twenty-five to sixty-four on plain single-page voluntary refill reminders with ZERO punitive sixty-five-dollar copay traps! Give us forty-eight hours to pull their strictly aggregate, zero-PII adult refill baseline beside Stowe and Dorchester, and Delgado gets a real Massachusetts control group!",
        "",
        "NORA",
        "And notice what stays cleanly outside Northstar's harassment complaint tomorrow: I stay strictly on published public equations while you hand Martha Delgado pure Massachusetts Chapter One-Seventy-Six-J math. Nine-forty-five AM sharp at Causeway Street tomorrow, everyone; let us watch Julian Ferrara argue with Section Six-B!",
    ])
    beats.append((p201, {
        "turn_metadata": {
            "beat_id": 201,
            "scene_title": "The Unaffiliated Baseline",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2027-03-10T16:15:00Z",
            "in_world_day_label": "Wednesday, Mar 10, 2027 - 4:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 35 minutes",
            "calendar_check": "Advances monotonically +4h 35m from 2027-03-10T11:40:00Z to 2027-03-10T16:15:00Z (Wed Mar 10 late afternoon at BPL).",
            "why_cut_here": "Arms tomorrow's DOI showdown with Prof. Gert's exact Chapter 176J Section 6(b) statutory trigger (6.8% variance vs 2.5% legal threshold), Claire's deliberate turf surrender echoing Beat 169's Concord Clause, and Miriam's consenting-adult 25-64 municipal refill baseline.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, Miriam, and Gert want to put an undeniable Chapter 176J Section 6(b) defect directly into Martha Delgado's hands without triggering Delgado's jurisdictional defenses.",
                    "what_if_they_fail": "If Delgado sees any utility-board grandstanding or HIPAA breach, she rejects the filing Thursday at 9:45 AM and May 1 rates certify blind.",
                    "why_now": "Seventeen and a half hours until Thursday 9:45 AM at Boston's Division of Insurance.",
                },
                "value_charge_flip": "statutory_leverage: ejected_off_doi_turf -> armed_with_section_6b_and_clean_turf_surrender",
                "active_opposition_and_clock": "Thursday 9:45 AM DOI statutory cutoff + Julian Ferrara's $62M solvency shield + Cambridge Press Bylaw 7 clock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Martha Delgado's genuine statutory authority under Chapter 176J is the ONLY lawful key that can compel Northstar's aggregate zero-PII denominators without violating HIPAA or insurance jurisdiction.",
            "pressure_and_dilemma": "Claire must visibly surrender her own board's public claim over health plans on the record so Delgado owns Section 6(b) 100% on her own statutory pride.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora aligns her open-data math strictly behind Claire's Chapter 176J petition so Northstar cannot cry harassment.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire adapts her Patient Tier Sunlight Rule cleanly to Chapter 176J Section 6(b), preparing to yield exclusive lead authority to Martha Delgado.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park continues auditing New England University Press's medical-policy board disclosures off-screen in Cambridge.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": ["Chapter 176J Section 6(b) requires aggregate zero-PII tier-migration filings whenever variance exceeds 2.5%", "Rachel's $29.4M jump equals 6.8% variance", "His Emeritus pension stays permanently forfeited"],
                    "falsely_believes": ["Section 6(b) alone will settle Boston's jurisdictional fight cleanly under state law"],
                    "hides": ["Quiet deep joy proving an unpaid Montpelier desk still matters in Boston"],
                    "must_not_know": ["That Northstar will invoke federal ERISA preemption against Martha Delgado at the end of Act I"],
                    "nested_tom": ["Gert believes Claire learned the exact lesson from Gordon Bates about letting sovereign officials hold the pen"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Worcester and Lowell municipal benefit pools give a clean consenting-adult 25-64 zero-PII refill control group", "Claire will formally surrender Utility Board turf to Delgado at 9:45 AM"],
                    "falsely_believes": ["Julian Ferrara will stay strictly defensive behind his lawyers tomorrow"],
                    "hides": ["Steady quiet pride seeing how cleanly Stowe's voluntary-reciprocity logic extends to adult healthcare refills without coercion"],
                    "must_not_know": ["That Julian Ferrara will ask to meet them face-to-face over black coffee tomorrow afternoon"],
                    "nested_tom": ["Miriam believes Martha Delgado will respect Claire ten times more the instant Claire concedes jurisdiction on the record"],
                },
            },
            "cause_and_effect": "Beat 200 Rachel's $29.4M discovery -> Because Prof. Gert pairs that 6.8% variance directly with Chapter 176J Section 6(b)'s 2.5% statutory mandate and Claire chooses to surrender Utility Board turf cleanly -> They walk into Thursday 9:45 AM armed with Martha Delgado's own statutory law.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Insists on co-chairing the DOI hearing to protect her own board's public spotlight.",
                    "original_chosen_reaction": "Explicitly remembers Beat 169's Concord Clause lesson and commits to formally withdrawing her Utility Board's jurisdiction on the record so Martha Delgado holds exclusive statutory lead.",
                    "new_light_reframe": "Shows authentic multi-season character growth from Beat 67's Back Bay general counsel to a genuinely self-effacing civic strategist.",
                    "voice_fingerprint_check": "Crisp Beacon Hill veteran pragmatism ('Remember New Hampshire's Concord Clause last month?').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet recognition of Beat 169's symmetry: surrendering territorial ego is what unlocks real institutional courage.",
                    "whole_life_pressure": "Cold Copley rain outside; seventeen hours before Thursday's 9:45 AM Causeway Street docket.",
                    "sensory_perceptions": {"sight": "Green lamps illuminating Tobias's open Chapter 176J volume beside Rachel's 6.8% variance table", "hearing": "Prof. Gert's crisp dry chuckle over speakerphone", "touch_and_kinesthetics": "Intact Bern slip resting flat in his coat pocket six feet from the table", "smell": "Old library plaster, rain, and oak", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 186 sitting on this exact Copley windowsill watching Brussels break 8-7"],
                    "emotions": {"surface_emotion": "austere watchful stillness", "hidden_underlying_emotion": "deep quiet admiration watching his whole circle synthesize law, math, and restraint without needing his hand on the wheel"},
                    "needs": ["Attend Thursday's 9:45 AM DOI session silently behind the public gallery rail"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule humming cleanly inside statutory discipline.",
                    "whole_life_pressure": "Formatting a razor-clean two-page Chapter 176J Section 6(b) public-interest petition tonight before 9:45 AM.",
                    "sensory_perceptions": {"sight": "Page 48 of Tobias's green statute book open under green lamplight", "hearing": "Rachel calculating 6.8% aggregate tier variance aloud", "touch_and_kinesthetics": "Pen flying neatly across her yellow legal pad", "smell": "Library oak and damp wool", "taste": "Plain water"},
                    "triggered_memories": ["Beat 169 watching Gordon Bates pick up his pen the second Massachusetts stepped back"],
                    "emotions": {"surface_emotion": "surgical calm readiness", "hidden_underlying_emotion": "fierce quiet enjoyment anticipating Martha Delgado's face at 9:45 AM"},
                    "needs": ["Serve the clean Section 6(b) petition first thing Thursday morning"],
                    "intentions": "Draft the two-page turf-surrender and Section 6(b) petition with Rachel tonight.",
                    "internal_monologue": "Six-point-eight percent aggregate tier variance against a two-point-five percent statutory mandate, zero HIPAA PII, zero utility-board turf grab. Let Martha Delgado own her own statute tomorrow.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp scholarly excitement designing a clean consenting-adult municipal control group.",
                    "whole_life_pressure": "Calling Worcester and Lowell municipal benefits directors early Thursday morning for public aggregate refill rates.",
                    "sensory_perceptions": {"sight": "Konrad's calm silhouette framed against the rainy Copley arched window", "hearing": "Gert's warm gruff voice tying Vermont straight into Boston", "touch_and_kinesthetics": "Warm fountain pen resting clean in her fingers", "smell": "Paper and damp stone", "taste": "Clean air"},
                    "triggered_memories": ["Beat 178 answering Senator Sorenson with verified rural Stowe municipal math"],
                    "emotions": {"surface_emotion": "bright clear focus", "hidden_underlying_emotion": "deep satisfaction seeing honest empirical baselines travel from dairy co-ops to working adults' medicine"},
                    "needs": ["Contact Worcester and Lowell benefit offices right after tomorrow's 9:45 AM DOI session"],
                    "intentions": "Sketch her zero-PII adult 25-64 voluntary refill protocol tonight so Claire can mention it cleanly on Thursday's record.",
                    "internal_monologue": "If single-page voluntary refill reminders in Worcester and Lowell keep consenting working adults refilling prescriptions without sixty-five-dollar traps, Julian Ferrara loses his last excuse.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror burning quiet and furious inside New England University Press's accounting archive.",
                    "whole_life_pressure": "Comparing annual outside-income disclosures for her three medical-policy advisory editors against Northstar Actuarial Group's public corporate registry.",
                    "sensory_perceptions": {"sight": "Two medical-policy advisory editors' names sitting straight on Northstar Actuarial Group's Clinical Behavioral Advisory Council roster", "hearing": "Quiet dusk traffic on Cambridge Street", "touch_and_kinesthetics": "Printed corporate PDF trembling slightly between her stiff fingertips", "smell": "Press accounting folders and cold tea", "taste": "Dry Earl Grey"},
                    "triggered_memories": ["Both editors emailing Press counsel ninety minutes apart using identical wording"],
                    "emotions": {"surface_emotion": "ice-cold stunned clarity", "hidden_underlying_emotion": "blistering editorial rage realizing Julian Ferrara chairs the council paying her own advisory editors"},
                    "needs": ["Verify every line with Press Counsel before confronting the board tomorrow evening"],
                    "intentions": "Copy Northstar's public advisory council PDF into her Bylaw 7 file and summon Konrad, Miriam, and Nora after hours Thursday evening.",
                    "internal_monologue": "Two of my three medical-policy advisory editors sit on Northstar Actuarial Group's paid Clinical Behavioral Advisory Council, chaired by Julian Ferrara! They tried to use my own press to bury Konrad Lindner's Chapter Four!",
                    "offscreen_activity": "Uncovers public filings proving two of New England University Press's three medical-policy advisory editors sit on Northstar Actuarial Group's paid Clinical Behavioral Advisory Council chaired by Julian Ferrara.",
                },
            ],
        },
        "screenplay_beat": {"script": s201},
        "player_handoff": {
            "active_dilemma": "Prof. Gert just armed Claire with Massachusetts Chapter 176J Section 6(b) (6.8% aggregate copay-tier variance vs. the 2.5% mandatory filing trigger) while Claire prepares to formally yield jurisdiction to Martha Delgado at 9:45 AM Thursday.",
            "prompt": "Return to the Massachusetts Division of Insurance hearing room at 9:45 AM Thursday, sit silently behind the public gallery rail honoring October 2028, and speak strictly as an unpaid published author ONLY if Martha Delgado addresses your cited open-monograph equation directly.",
        },
    }))

    # =========================================================================
    # BEAT 202: Thu Mar 11, 2027 - 9:45 AM | Massachusetts Division of Insurance Hearing Room, Boston | "Section Six-B"
    # PLANTS NEW TRIGGER #2: trg_actuarial_solvency_denominator_oath (target: npc_martha_delgado, ZERO on Miriam!)
    # =========================================================================
    p202 = (
        "Advancing seventeen hours and thirty minutes to bright, windy Thursday morning at 9:45 AM, March eleventh "
        "inside the Massachusetts Division of Insurance hearing room on Causeway Street, I take a silent bench behind "
        "the public observer rail beside my self-paid T receipt and intact October 2028 Bern censure slip while "
        "Claire Hargrove formally withdraws her Utility Audit Board's jurisdictional claim on the open record and "
        "lays Chapter One-Seventy-Six-J Section Six-B beside Rachel Solis's six-point-eight percent aggregate copay "
        "variance table directly in front of Chief Examiner Martha Delgado and Julian Ferrara's regulatory counsel. "
        "Saying nothing until Delgado looks squarely past the attorneys directly at me behind the rail and asks what "
        "my cited published open-monograph equation actually tests, I answer in two strictly unpaid scholarly sentences: "
        "that an actuarial model crediting itself for sixty-two million dollars in avoided emergency claims while "
        "folding twenty-nine-point-four million dollars in non-response copay jumps inside the same blind denominator "
        "is not clinical adherence, it is unpriced risk transfer disguised as medicine."
    )
    s202 = "\n".join([
        "INT. MASSACHUSETTS DIVISION OF INSURANCE HEARING ROOM - MORNING",
        "",
        "Sharp March glare slants across oak benches. Konrad sits silent behind the public rail beside his intact Bern slip as Claire Hargrove slides a two-page petition and Rachel's green table squarely onto Chief Examiner Martha Delgado's blotter opposite Northstar's counsel. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ma_doi_hearing_room",
            magnitude=25,
            changes={
                "lighting": "bright_thursday_march_glare_across_doi_oak_bench",
                "atmosphere": "crisp_statutory_pivot_activating_chapter_176j_section_6b",
                "access_security": "open_division_of_insurance_hearing_konrad_strictly_behind_public_rail",
            },
            cause="Claire Hargrove files formal Chapter 176J Section 6(b) petition yielding exclusive lead authority to Martha Delgado",
        ),
        "",
        "CLAIRE HARGROVE",
        "Good morning, Chief Examiner Delgado, and let me open with the exact three words you earned Tuesday afternoon: wrong agency, yours! Massachusetts's Open Civic Utility Audit Board hereby withdraws ANY claim of utility-board jurisdiction over Massachusetts health plans on your permanent docket. Every ounce of statutory lead authority belongs exclusively to the Division of Insurance.",
        "Strictly as a Massachusetts public-interest petitioner honoring HIPAA zero-PII privacy law, I enter Chapter One-Seventy-Six-J, Section Six-B right beside Dr. Rachel Solis's wholly public 2026 Health Connector aggregate variance table! Northstar's adherence copay shifts drove TWENTY-NINE-POINT-FOUR MILLION DOLLARS in six-month out-of-pocket tier jumps, SIX-POINT-EIGHT PERCENT aggregate variance, nearly triple Section Six-B's mandatory two-point-five percent denominator-disclosure trigger!",
        "",
        "RACHEL SOLIS",
        "And read footnote eleven of Northstar's own public filing, Ms. Delgado: their famous sixty-two-million-dollar ER-savings forecast imported a 2024 salaried tech and finance cohort with paid clinic leave, NOT Massachusetts's subsidized working-adult risk pool! Zero source code requested, zero patient names touched: strictly aggregate tier-migration denominators under Section Six-B!",
        "",
        "Delgado flips straight to footnote eleven, then looks six feet back across the room to Konrad's quiet unpaid scholarly sentence behind the rail. Her spectacles snap sharply down onto Chapter 176J. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martha_delgado",
            magnitude=75,
            changes={
                "location": "ma_doi_hearing_room",
                "emotional": "blunt_statutory_command -> flinty_unsparing_regulatory_resolve",
                "cognitive_beliefs": "confirms_northstar_6_8_percent_tier_variance_exceeds_section_6b_threshold_and_requires_aggregate_migration_audit",
                "knowledge_gained": "claire_surrendered_utility_turf_cleanly_while_section_6b_mandates_aggregate_zero_pii_migration_denominators",
            },
            cause="Claire's clean turf surrender, Rachel's 6.8% Section 6(b) proof, and Konrad's unpaid published-equation distinction anchor Martha Delgado's 24-year statutory pride",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            targets=["npc_martha_delgado"],
            magnitude=75,
            changes={
                "name": "The Chapter 176J Aggregate Denominator Rule",
                "activation_status": "active",
                "condition": "Whenever a state-subsidized Massachusetts health-plan vendor such as Northstar Actuarial Group claims a clinical-adherence copay tiering model saves $62M in public premiums while refusing to file aggregate zero-PII tier-migration denominators under Chapter 176J Section 6(b) actuarial rate review, Chief Examiner Martha Delgado's twenty-four-year statutory solvency pride compels her to suspend routine trade-secret deference and order a binding aggregate zero-PII Migration-vs-Savings Actuarial Verification before May 1 rate certification.",
                "exceptions": [
                    "Strictly suspended if any party attempts to inspect individual patient HIPAA medical records or if Massachusetts's Utility Audit Board oversteps Chapter 176J statutory boundaries without DOI lead authority",
                    "Strictly barred from soliciting or paying consulting fees to Konrad Lindner prior to October 2028",
                ],
                "hard_invariants": [
                    "Martha Delgado exercises exclusive Massachusetts Division of Insurance statutory authority under strict HIPAA zero-PII law",
                    "Cannot be dissolved until Northstar Actuarial Group either reconciles its aggregate non-response copay-tier revenue against actual clinical ER savings on the open DOI record or withdraws its adherence-tier surcharge rider",
                ],
                "intensity_driver": "section_6b_6_8_percent_variance_and_salaried_cohort_mismatch",
                "cooldown_or_timer_hours": 120.0,
            },
            cause="Section 6(b)'s 2.5% statutory trigger and Konrad's unpaid unpriced-risk-transfer framing lock Martha Delgado into ordering a formal 120-hour aggregate DOI verification",
        ),
        "",
        "MARTHA DELGADO",
        "Now THAT is how you bring an insurance filing into my building, Ms. Hargrove! Utility turf cleanly off my table, zero HIPAA names touched, and a six-point-eight percent aggregate tier variance staring straight out of Section Six-B! And Mr. Lindner, thank you for staying cleanly behind that rail without collecting one cent across October 2028; 'unpriced risk transfer disguised as medicine' is the exact sentence twenty-four years on this bench taught me to hunt for!",
        "Tell Mr. Julian Ferrara his trade-secret boilerplate just ran out of ink! Pursuant to Chapter One-Seventy-Six-J, Section Six-B, I hereby suspend routine rate deference and order a binding five-day Aggregate Migration-versus-Savings Verification! Mr. Ferrara appears personally in this room tomorrow morning at ten-fifteen sharp with unredacted, zero-PII aggregate tier-migration denominators separating non-response copay revenue from actual Massachusetts ER savings! Hearing recessed until Friday ten-fifteen!",
    ])
    beats.append((p202, {
        "turn_metadata": {
            "beat_id": 202,
            "scene_title": "Section Six-B",
            "location_id": "loc_ma_doi_hearing_room",
            "in_world_timestamp": "2027-03-11T09:45:00Z",
            "in_world_day_label": "Thursday, Mar 11, 2027 - 9:45 AM",
        },
        "author_simulation": {
            "time_step_duration": "17 hours 30 minutes",
            "calendar_check": "Advances monotonically +17h 30m from 2027-03-10T16:15:00Z to 2027-03-11T09:45:00Z (Thu Mar 11 morning at Boston DOI).",
            "why_cut_here": "Plants Season 4's second new intricate conditional trigger (`trg_actuarial_solvency_denominator_oath` on Martha Delgado, 120h DOI verification clock) purely through statutory precision and Claire's clean turf surrender, summoning Julian Ferrara in person for Friday 10:15 AM.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire and Rachel want Martha Delgado to invoke Chapter 176J Section 6(b) on her own authority; Delgado wants verifiable rate accuracy without utility-board encroachment or HIPAA breaches.",
                    "what_if_they_fail": "May 1 Health Connector rates certify without exposing Northstar's $29.4M non-response copay transfers.",
                    "why_now": "Delgado's Thursday morning Chapter 176J statutory cutoff.",
                },
                "value_charge_flip": "doi_regulatory_posture: hostile_turf_dismissal -> binding_section_6b_aggregate_verification_ordered",
                "active_opposition_and_clock": "120-hour DOI Verification Clock + Friday 10:15 AM personal appearance order on Julian Ferrara + Cambridge Bylaw 7 clock.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Delgado's Section 6(b) order strips away Northstar's routine trade-secret shield, forcing Julian Ferrara out of boilerplate defense and straight into an ideological and legal counter-attack.",
            "pressure_and_dilemma": "Delgado now owns the statutory hammer cleanly, yet Ferrara still holds the genuine $62M / 14% public premium threat AND his hidden Cambridge press leverage.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora sits cleanly behind Claire's Section 6(b) filing as Northstar's harassment letter fails to derail Delgado.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire surrenders Utility Board jurisdiction cleanly, unlocking DOI statutory review without touching HIPAA PII.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park prepares to summon Konrad, Miriam, and Nora after hours in Cambridge tonight with her advisory-board accounting proof.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Newly planted onto Chief Examiner Martha Delgado's 24-year statutory pride; orders Julian Ferrara to appear Friday 10:15 AM with zero-PII aggregate migration denominators.",
                },
            ],
            "who_knows_what": {
                "npc_martha_delgado": {
                    "knows": ["Claire surrendered Utility Board jurisdiction completely on the record", "Northstar's 6.8% copay variance nearly triples Section 6(b)'s 2.5% threshold", "Northstar's $62M baseline came from a salaried 2024 commercial cohort", "Julian Ferrara is ordered to appear Friday at 10:15 AM"],
                    "falsely_believes": ["Northstar must comply strictly within Massachusetts Chapter 176J administrative process"],
                    "hides": ["Fierce quiet respect for Claire Hargrove eating Tuesday's dressing-down and coming back with pure Massachusetts law"],
                    "must_not_know": ["That Northstar is already preparing an emergency federal ERISA preemption injunction if Friday goes badly"],
                    "nested_tom": ["Delgado believes Julian Ferrara assumed nobody at DOI would read Footnote Eleven past page thirty"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Delgado just suspended trade-secret deference and ordered a 5-day Section 6(b) verification starting Friday 10:15 AM", "Zero utility-board overreach or HIPAA violations touched the record"],
                    "falsely_believes": ["Julian Ferrara will wait until Friday 10:15 AM to respond inside the hearing room"],
                    "hides": ["Crisp quiet satisfaction proving Beat 169's turf-surrender discipline works in Boston too"],
                    "must_not_know": ["That Julian Ferrara is about to request a direct face-to-face coffee meeting in Back Bay at 3:30 PM today"],
                    "nested_tom": ["Claire believes Martha Delgado will now guard Section 6(b) like a bulldog"],
                },
            },
            "cause_and_effect": "Beat 201 Section 6(b) preparation -> Because Claire formally surrendered Utility Board jurisdiction while handing Delgado 6.8% public tier variance and Konrad named unpriced risk transfer without crossing Bern -> Martha Delgado locks trg_actuarial_solvency_denominator_oath and orders Julian Ferrara personally before the bench Friday 10:15 AM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha_delgado",
                    "obvious_cliche_reaction": "Still stubbornly ignores Section 6(b) or suddenly becomes Claire's warm best friend.",
                    "original_chosen_reaction": "Appreciates Claire's blunt 'wrong agency, yours!' with gruff professional respect, keeps strict HIPAA and October 2028 rails explicit, and seizes exclusive statutory command of Section 6(b) herself.",
                    "new_light_reframe": "Makes Delgado's trigger organically rooted in her own fierce statutory autonomy.",
                    "voice_fingerprint_check": "Gruff 24-year Massachusetts DOI bench voice ('his trade-secret boilerplate just ran out of ink!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet analytical equilibrium watching two wholly distinct institutional guardians—Evelyn Park and Martha Delgado—lock onto daylight rules solely through their own charters.",
                    "whole_life_pressure": "Five and a half hours before an unexpected 3:30 PM Back Bay invitation lands on Claire's phone.",
                    "sensory_perceptions": {"sight": "Delgado's statutory stamp striking hard onto Chapter 176J beside Claire's composed nod", "hearing": "Northstar's counsel snapping his briefcase shut in hurried silence", "touch_and_kinesthetics": "Intact Bern slip resting warm in his wool coat pocket behind the rail", "smell": "Polished oak and damp March coats", "taste": "Clean water"},
                    "triggered_memories": ["Beat 169 watching New Hampshire's Gordon Bates sign the Concord Clause once Massachusetts yielded turf"],
                    "emotions": {"surface_emotion": "grave attentive stillness", "hidden_underlying_emotion": "sharp vigilance knowing Julian Ferrara is far too smart to sit quietly until Friday morning"},
                    "needs": ["Keep his October 2028 wall spotless while seeing how Ferrara answers Section 6(b)"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath firing cleanly on twenty-four years of statutory rate-examiner pride.",
                    "whole_life_pressure": "Reviewing Northstar's prior 2025 filings before tomorrow's 10:15 AM session while fielding calls from the Insurance Commissioner's office.",
                    "sensory_perceptions": {"sight": "Footnote eleven's salaried commercial cohort staring cleanly up from Rachel's green table", "hearing": "Konrad's calm, unpaid two-sentence definition of unpriced risk transfer", "touch_and_kinesthetics": "Heavy wooden stamp firm in her palm", "smell": "Institutional oak and bitter coffee", "taste": "Dry espresso"},
                    "triggered_memories": ["Swearing on her first day at DOI never to rubber-stamp a carrier rate hike off an unchecked footnote"],
                    "emotions": {"surface_emotion": "gruff incisive command", "hidden_underlying_emotion": "quiet sharp satisfaction catching an elite MIT actuary on a basic cohort swap"},
                    "needs": ["Get Northstar's unredacted aggregate zero-PII tier-migration denominators onto her bench Friday at 10:15 AM"],
                    "intentions": "Serve the formal Section 6(b) Verification Order directly onto Julian Ferrara's office within the hour.",
                    "internal_monologue": "Salaried tech workers used to price shift-working chronic-care copays, and six-point-eight percent aggregate tier variance hidden behind trade-secret boilerplate. Mr. Ferrara owes my bench an honest denominator tomorrow at ten-fifteen.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule running crisp and lawful inside Martha Delgado's lead authority.",
                    "whole_life_pressure": "Checking Worcester and Lowell's municipal employee benefit aggregate refill data with Miriam and Rachel tonight.",
                    "sensory_perceptions": {"sight": "Northstar's counsel hurrying straight to the hallway phone to call Julian Ferrara", "hearing": "Delgado snapping 'his trade-secret boilerplate just ran out of ink!'", "touch_and_kinesthetics": "Tobias's green statute book tucked warm under her elbow", "smell": "March rain blowing through the lobby doors downstairs", "taste": "Clean air"},
                    "triggered_memories": ["Beat 80 watching DPU launch the 14-day Boston Export Trial last autumn"],
                    "emotions": {"surface_emotion": "cool victorious focus", "hidden_underlying_emotion": "wary alertness noticing how fast Northstar's counsel bolted for the corridor"},
                    "needs": ["Prepare Rachel's Friday morning shift-work cross-check before Julian Ferrara hits back"],
                    "intentions": "Walk back to State Street with Rachel, Miriam, and Nora, and brace for Ferrara's counter-move before Friday.",
                    "internal_monologue": "Delgado bit straight down on Section Six-B and thanked me for backing off utility turf. Now watch Julian Ferrara: a man this sharp is NOT sitting quietly in his office waiting for ten-fifteen tomorrow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Brilliant utilitarian actuary pride colliding with cold shock that someone actually caught Footnote Eleven and invoked Section 6(b).",
                    "whole_life_pressure": "Just got off the phone with his Causeway Street attorney while Northstar's outside defamation counsel drafts a Monday 5:00 PM ultimatum to New England University Press.",
                    "sensory_perceptions": {"sight": "Boston Harbor mist rolling past his 34th-floor Back Bay actuarial suite", "hearing": "His attorney repeating Konrad Lindner's exact phrase 'unpriced risk transfer disguised as medicine'", "touch_and_kinesthetics": "Fountain pen clicking sharp against his glass desk", "smell": "Fresh espresso and high-rise glass cleaner", "taste": "Dark roast"},
                    "triggered_memories": ["Reading Konrad Lindner's unpublished Chapter Four manuscript page 118 and recognizing the single biggest threat to Northstar's shared-savings business model"],
                    "emotions": {"surface_emotion": "glacial disciplined composure", "hidden_underlying_emotion": "fierce intellectual irritation wanting to confront Claire Hargrove, Miriam, and Konrad face-to-face without lawyers"},
                    "needs": ["Confront Claire and Konrad directly at 3:30 PM to make them face the real 14% premium-hike cost of breaking his risk pool"],
                    "intentions": "Text Claire Hargrove requesting a 3:30 PM lawyer-free Back Bay coffee while quietly authorizing his outside counsel's pre-litigation letter to Cambridge.",
                    "internal_monologue": "Unpriced risk transfer disguised as medicine. Fine, Mr. Lindner. Before tomorrow's hearing, let us sit across a coffee table and see how brave your pure denominators look next to a fourteen-percent premium hike on three hundred twenty thousand working families.",
                    "offscreen_activity": "Requests a 3:30 PM lawyer-free Back Bay coffee with Claire, Rachel, Miriam, and Konrad while Northstar's outside attorneys prepare a formal pre-litigation letter to New England University Press.",
                },
            ],
        },
        "screenplay_beat": {"script": s202},
        "player_handoff": {
            "active_dilemma": "Martha Delgado just locked Chapter 176J Section 6(b) (`trg_actuarial_solvency_denominator_oath`) ordering Julian Ferrara to appear Friday 10:15 AM with aggregate zero-PII tier-migration denominators — and within two hours Ferrara himself texts Claire asking for a lawyer-free Back Bay coffee at 3:30 PM.",
            "prompt": "Meet Julian Ferrara at the Back Bay coffeehouse near Copley at 3:30 PM alongside Claire, Rachel, and Miriam, sitting cleanly two chairs back behind your unpaid author rail as Ferrara lays his unvarnished utilitarian defense straight across the table.",
        },
    }))

    # =========================================================================
    # BEAT 203: Thu Mar 11, 2027 - 3:30 PM | Back Bay Coffeehouse near Copley | "The Actuary's Defense"
    # FRICTION BEAT ("someone behaves badly") + Beat 1 & Beat 187 Callbacks + Moral Dilemma Crucible
    # =========================================================================
    p203 = (
        "Advancing five hours and forty-five minutes into wind-whipped Thursday afternoon at 3:30 PM inside a quiet "
        "stone-walled Back Bay coffeehouse two blocks off Copley Square, I pull a wooden chair cleanly two paces back "
        "beside my self-paid coffee receipt and intact October 2028 Bern censure slip so zero insurance consulting "
        "touches my name while Claire Hargrove, Dr. Rachel Solis, and Miriam sit squarely across from Northstar Chief "
        "Actuary Julian Ferrara without a single lawyer in the room. Listening completely unmoved as Ferrara drops "
        "corporate polish, contrasts himself sharply against Thomas Vermeer's Brussels retreat, and turns both Beat "
        "One's ninety-ten thesis and my intact Swiss censure straight back against our table, I measure every word "
        "he reveals under pressure."
    )
    s203 = "\n".join([
        "INT. BACK BAY COFFEEHOUSE - AFTERNOON",
        "",
        "Cold March wind rattles tall leaded windows. Julian Ferrara sets two black espressos down without his lawyers, leaning across dark walnut toward Claire Hargrove, Rachel Solis, and Miriam while Konrad sits cleanly two chairs back beside his Bern slip. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_back_bay_coffeehouse",
            magnitude=25,
            changes={
                "lighting": "flat_late_afternoon_back_bay_light_over_walnut_booths",
                "atmosphere": "brutally_honest_utilitarian_clash_over_health_pool_cross_subsidies",
                "access_security": "public_coffeehouse_konrad_two_chairs_back_honoring_oct_2028",
            },
            cause="Julian Ferrara requests a lawyer-free face-to-face confrontation before Friday's DOI verification",
        ),
        "",
        "JULIAN FERRARA",
        "No attorneys, no press stenographers, and zero fairy tales, Ms. Hargrove. You and Dr. Solis made a crisp statutory play on Section Six-B this morning, so let me pay you the respect of telling you the unvarnished actuarial truth before ten-fifteen tomorrow! First, stop comparing me to Thomas Vermeer settling gas meters in Brussels last month. Municipal heating does NOT face eight-percent annual hospital-cost inflation!",
        "Yes, sixteen-point-eight percent of consenting working adults aged twenty-five to sixty-four miss our three-screen quarterly adherence check-in and step from fifteen-dollar up to sixty-five-dollar copays! Yes, that generates twenty-nine-point-four million dollars in tier-migration collections! Do you know what that twenty-nine-point-four million actually funds, Ms. Hargrove?! It is the EXACT cross-subsidy holding base Health Connector premiums flat for three hundred twenty thousand working families who DO click through!",
        "",
        "Ferrara angles his gaze cleanly past Claire straight onto Konrad behind the two-chair rail, his smooth voice turning razor-edged and pointed. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=50,
            changes={
                "location": "back_bay_coffeehouse",
                "emotional": "incisive_utilitarian_command -> abrasive_defensive_scorn",
                "cognitive_beliefs": "genuinely_believes_non_response_tier_cross_subsidies_prevent_a_14_percent_public_premium_collapse",
            },
            cause="Ferrara defends copay-tier migration openly as utilitarian triage while weaponizing Konrad's Bern censure",
        ),
        "",
        "JULIAN FERRARA",
        "Let us be honest about who really runs this little crusade from two chairs back, shall we? Your own empirical monograph argues ninety percent of stressed adults bend to social gravity and fatigue, Mr. Lindner, and Bern STILL keeps your name under federal censure until October 2028 for a reason! You sit cleanly behind your wooden rail preaching pure unrigged denominators while never once signing a state solvency sheet!",
        "Tear down Northstar's adherence tier in front of Martha Delgado tomorrow, Claire, and watch three hospital-network carriers file an immediate double-digit premium spike before May first! Then drive out to Worcester and explain to a forty-year-old warehouse mechanic paying ninety extra dollars every single month how proud he should feel about your clean denominators!",
        "",
        "MIRIAM",
        "Hold right there, Mr. Ferrara, because you just gave away the whole philosophical lie in one breath! If Massachusetts needs twenty-nine-point-four million dollars to keep base premiums stable, an honest democracy votes a transparent premium rate in daylight so every working adult knows what they pay! You did NOT run a transparent pool: you quietly taxed shift workers who cannot answer daytime screens and called the surcharge 'clinical adherence'!",
        "",
        "RACHEL SOLIS",
        "AND one tiny question you forgot to mention while preaching public solvency, Mr. Ferrara: how much of that twenty-nine-point-four-million-dollar non-response copay jump flows straight into Northstar Actuarial Group's eighteen-percent 'shared-savings' commercial vendor bonus?!",
        "",
        "Ferrara's espresso cup halts half an inch above its saucer for one crisp beat before he rises smoothly, buttoning his charcoal coat. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=25,
            changes={
                "knowledge_gained": "rachel_solis_found_northstar_18_percent_shared_savings_vendor_bonus_clause",
            },
            cause="Rachel exposes Northstar's 18% shared-savings commercial fee inside Ferrara's utilitarian sermon",
        ),
        "",
        "JULIAN FERRARA",
        "Ten-fifteen sharp tomorrow morning, Ms. Hargrove and Dr. Solis. Bring your pure math, and check your Cambridge voicemail before dinner, Mr. Lindner; publishing houses hate defamation risk almost as much as insurers hate unhedged pools. Good afternoon.",
    ])
    beats.append((p203, {
        "turn_metadata": {
            "beat_id": 203,
            "scene_title": "The Actuary's Defense",
            "location_id": "loc_back_bay_coffeehouse",
            "in_world_timestamp": "2027-03-11T15:30:00Z",
            "in_world_day_label": "Thursday, Mar 11, 2027 - 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h 45m from 2027-03-11T09:45:00Z to 2027-03-11T15:30:00Z (Thu Mar 11 afternoon in Back Bay).",
            "why_cut_here": "Delivers Season 4 Act I's intellectual centerpiece: Julian Ferrara strips away corporate PR to deliver a ferocious, genuinely compelling utilitarian cross-subsidy defense, weaponizes Beat 1's 90/10 thesis and Konrad's intact Bern censure, gets stung by Rachel naming Northstar's 18% shared-savings bonus, and drops a chilling farewell hint about Cambridge's voicemail.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Ferrara wants Claire and Konrad to back off tomorrow's DOI session by confronting them with a real 14% base-premium risk for working families; Miriam and Rachel want to strip away his utilitarian mask and expose Northstar's 18% commercial cut.",
                    "what_if_they_fail": "Hospital-network carriers truly threaten a double-digit premium spike, while Northstar's attorneys simultaneously move to kill Konrad's monograph in Cambridge.",
                    "why_now": "Nineteen hours before Friday 10:15 AM at DOI, minutes before Evelyn Park's emergency Cambridge call.",
                },
                "value_charge_flip": "moral_certainty: simple_hidden_fee_exposure -> brutal_utilitarian_premium_dilemma_plus_cambridge_strike",
                "active_opposition_and_clock": "Friday 10:15 AM DOI verification + Hospital-network 14% premium threat + Cambridge Press legal ambush.",
                "someone_behaves_badly": "Julian Ferrara mocks Konrad's intact October 2028 Bern censure across the coffeehouse, accuses him of running a crusade behind a wooden rail without signing a solvency sheet, and needles him about Cambridge defamation risk on his way out.",
            },
            "core_problem": "Julian Ferrara is genuinely dangerous because his utilitarian cross-subsidy logic is half-true AND profitably entangled with Northstar's 18% commercial shared-savings fee—and his parting remark practically confirms Northstar just struck at New England University Press.",
            "pressure_and_dilemma": "Exposing Northstar's $29.4M silent tax truly risks hospital-network carriers retaliating with rate-hike threats, while backing off lets commercial actuaries tax shift workers in the dark AND censor empirical scholarship.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Ferrara's parting jab about 'Cambridge voicemail' and defamation risk signals a direct counter-strike against Nora's preprint and Konrad's book.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire absorbs Ferrara's utilitarian threat without blinking, locking straight onto Northstar's 18% shared-savings cut for Friday morning.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Dr. Evelyn Park is about to summon Konrad, Miriam, and Nora after hours at 7:45 PM with her Press accounting discovery and Northstar's fax.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's Friday 10:15 AM verification order forced Ferrara out of his 34th-floor suite into this raw Back Bay confrontation.",
                },
            ],
            "who_knows_what": {
                "npc_julian_ferrara": {
                    "knows": ["Rachel Solis knows about Northstar's 18% shared-savings commercial fee", "Northstar's outside attorneys just faxed New England University Press a Monday 5:00 PM pre-litigation demand", "16.8% non-response tier migration generates $29.4M"],
                    "falsely_believes": ["He did not reveal his own direct tie to Cambridge Press by making a general defamation remark"],
                    "hides": ["Genuine sharp alarm realizing Rachel Solis found the 18% shared-savings vendor fee clause before Friday"],
                    "must_not_know": ["That Dr. Evelyn Park already matched two of her medical-policy advisory editors to Northstar's Clinical Behavioral Advisory Council"],
                    "nested_tom": ["Ferrara believes New England University Press's General Counsel will kill Konrad's manuscript Monday out of pure litigation fear"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Ferrara explicitly admitted 16.8% of working adults miss screen three and fund $29.4M in tier migration", "Ferrara just dropped a blatant threat about 'Cambridge voicemail' and press defamation risk"],
                    "falsely_believes": ["Ferrara merely heard gossip about Cambridge rather than actively coordinating legal pressure on Evelyn Park"],
                    "hides": ["Fierce bright clarity realizing Ferrara just proved Beat 1's remaining 10% is about democratic truth versus paternalist coercion"],
                    "must_not_know": ["The exact contents of Evelyn Park's Bylaw 7 accounting audit until 7:45 PM tonight"],
                    "nested_tom": ["Miriam believes Ferrara flinched by half a second the exact moment Rachel named Northstar's 18% shared-savings bonus"],
                },
            },
            "cause_and_effect": "Beat 202 Delgado's Section 6(b) order -> Because Ferrara confronts Claire, Rachel, Miriam, and Konrad face-to-face to defend hidden cross-subsidies, gets hit with Northstar's 18% shared-savings fee, and slips a threat about Cambridge defamation risk -> Konrad checks his voicemail to find Dr. Evelyn Park's urgent 7:45 PM summons to Cambridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Confesses greedily that he only cares about stock options.",
                    "original_chosen_reaction": "Delivers a genuinely formidable utilitarian solvency argument contrasting himself with Thomas Vermeer and daring Claire to explain a $90/month premium hike to a Worcester mechanic—until Rachel's 18% shared-savings cut exposes the self-serving profit hidden inside his paternalism.",
                    "new_light_reframe": "Elevates Season 4 into prestige HBO political economy where both sides carry real human stakes.",
                    "voice_fingerprint_check": "Sharp, unsentimental actuarial force ('eight-percent annual hospital-cost inflation', 'never once signing a state solvency sheet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total calm absorbing Ferrara's jab at his October 2028 Bern censure—knowing a man who cites Cambridge defamation risk unprompted just confirmed his own exposure.",
                    "whole_life_pressure": "Phone vibrating silently inside his coat pocket with an urgent Cambridge 617 area-code voicemail from Dr. Evelyn Park.",
                    "sensory_perceptions": {"sight": "Ferrara's espresso cup pausing half an inch above its saucer at Rachel's 'eighteen-percent' figure", "hearing": "Ferrara's crisp parting shot about Cambridge voicemail and publishing houses", "touch_and_kinesthetics": "Phone buzzing once against his wool pocket beside his Bern slip", "smell": "Dark Back Bay espresso and cold wind off the door", "taste": "Bitter roast"},
                    "triggered_memories": ["Beat 136 Thomas Vermeer twisting Beat 1's 90/10 thesis in Copley Atrium five weeks ago"],
                    "emotions": {"surface_emotion": "imperturbable stillness", "hidden_underlying_emotion": "sharp realization that Ferrara just tied Boston and Cambridge together with his own tongue"},
                    "needs": ["Check Dr. Evelyn Park's voicemail immediately and meet her in Cambridge at 7:45 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Brilliant pride stung sharply by Rachel Solis piercing straight to Northstar's 18% shared-savings performance fee.",
                    "whole_life_pressure": "Prepping tomorrow's 10:15 AM DOI aggregate tables with his attorneys and hospital-network executives.",
                    "sensory_perceptions": {"sight": "Miriam's fearless unblinking eyes calling his adherence tier a hidden shift-worker tax", "hearing": "Rachel's flat voice naming eighteen percent shared savings", "touch_and_kinesthetics": "Cold brass coffeehouse door handle snapping shut behind him", "smell": "Crisp March dusk air on Boylston Street", "taste": "Sharp espresso"},
                    "triggered_memories": ["Signing Northstar's 18% shared-savings performance addendum two years ago telling himself it merely aligned incentives"],
                    "emotions": {"surface_emotion": "cool aristocratic exit", "hidden_underlying_emotion": "tight simmering irritation realizing Rachel Solis and Nora Lindholm are auditing his exact revenue mechanics tonight"},
                    "needs": ["Keep Friday's DOI table strictly on aggregate totals while his hospital-network partners prepare their rate-hike warning"],
                    "intentions": "Walk straight back to his Back Bay tower and make sure Northstar's litigation counsel keeps ERISA preemption ready if Martha Delgado pushes past noon tomorrow.",
                    "internal_monologue": "Eighteen percent shared savings. Solis did not just read footnote eleven; she read our vendor compensation schedule. Fine. If Delgado tries to freeze us tomorrow, our three hospital-network partners and federal ERISA counsel answer by lunch.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp moral precision dismantling utilitarian paternalism without raising her voice.",
                    "whole_life_pressure": "Watching Konrad pull out his buzzing phone showing a missed call from Dr. Evelyn Park.",
                    "sensory_perceptions": {"sight": "Ferrara striding briskly past leaded glass into Back Bay wind", "hearing": "His parting barb about publishing houses hating defamation risk", "touch_and_kinesthetics": "Warm ceramic mug resting steady between her palms", "smell": "Coffee and rain-damp brick", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 1 telling Konrad the remaining ten percent is noticing gravity and deciding where to put your feet"],
                    "emotions": {"surface_emotion": "lucid fearless composure", "hidden_underlying_emotion": "cold alert focus realizing Ferrara practically admitted he knows about Evelyn Park's press"},
                    "needs": ["Listen to Evelyn Park's Cambridge voicemail and head across the river for 7:45 PM"],
                    "intentions": "Let Claire and Rachel dive into the overnight shift-work schedule analysis while accompanying Konrad and Nora to Cambridge at 7:45 PM.",
                    "internal_monologue": "'Check your Cambridge voicemail before dinner.' Julian Ferrara just practically signed his own name onto Referee B's envelope.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Pure quantitative laser focus after watching Ferrara flinch at 18% shared savings.",
                    "whole_life_pressure": "Running an overnight Massachusetts labor-shift ZIP cross-tab with Nora to separate daytime office staff from evening shift workers before Friday 10:15 AM.",
                    "sensory_perceptions": {"sight": "Ferrara's espresso cup freezing in midair for half a second", "hearing": "Claire exhaling softly beside her", "touch_and_kinesthetics": "Pen already scribbling ZIP-code shift-work equations on a napkin", "smell": "Espresso steam", "taste": "Sharp black coffee"},
                    "triggered_memories": ["Beat 73 seeing k=0.142 click into place in Back Bay's glass atrium"],
                    "emotions": {"surface_emotion": "crisp dry amusement", "hidden_underlying_emotion": "fierce intellectual thrill knowing she just found Ferrara's hidden profit engine"},
                    "needs": ["Cross-tab Health Connector aggregate Q4 ER claims against evening shift-work ZIP densities tonight"],
                    "intentions": "Head straight back to State Street with Claire to test whether bumping shift workers to $65 copays actually *increased* Q4 ER visits.",
                    "internal_monologue": "He flinched at eighteen percent shared savings. Wait until Claire and I run evening shift-worker ZIP buckets against Q4 prescription refill drops tonight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause running sharp as she answers Dr. Evelyn Park's parallel Cambridge email.",
                    "whole_life_pressure": "Packing clean printouts of her 6:00 AM Six-University preprint for Park's emergency 7:45 PM editorial suite meeting.",
                    "sensory_perceptions": {"sight": "Evelyn Park's urgent '7:45 PM sharp, bring Mr. Lindner and Ms. Hale' subject line glowing on her laptop", "hearing": "Cambridge evening traffic below her hotel window", "touch_and_kinesthetics": "Folder sliding briskly into her leather satchel", "smell": "Cold March rain", "taste": "Dry tea"},
                    "triggered_memories": ["Beat 195 Park snapping that Press Counsel would kill the book at five o'clock"],
                    "emotions": {"surface_emotion": "brisk braced vigilance", "hidden_underlying_emotion": "sharp foreboding wondering what landed on Park's fax machine"},
                    "needs": ["Meet Konrad and Miriam outside New England University Press by 7:40 PM"],
                    "intentions": "Walk straight to Cambridge's editorial suite and hear what Park uncovered in Press accounting.",
                    "internal_monologue": "An after-hours summons at seven-forty-five sharp from Evelyn Park. Either she caught Referee B red-handed in her accounting files, or Northstar's lawyers just hit Cambridge. Probably both.",
                    "offscreen_activity": "Confirms Dr. Evelyn Park's 7:45 PM after-hours Cambridge summons and walks over to New England University Press to meet Konrad and Miriam.",
                },
            ],
        },
        "screenplay_beat": {"script": s203},
        "player_handoff": {
            "active_dilemma": "Julian Ferrara openly admitted 16.8% tier migration funds $29.4M in cross-subsidies, threatened a 14% public premium spike, flinched when Rachel exposed Northstar's 18% shared-savings fee, and dropped a chilling jab about your Cambridge voicemail — which holds an urgent 7:45 PM summons from Dr. Evelyn Park.",
            "prompt": "Cross back to Cambridge at 7:45 PM Thursday with Miriam and Nora to meet Dr. Evelyn Park after hours inside New England University Press's quiet editorial suite.",
        },
    }))

    # =========================================================================
    # BEAT 204: Thu Mar 11, 2027 - 7:45 PM | New England University Press Editorial Suite, Cambridge | "The Unsigned Attestation"
    # TRIGGER COLLISION #1 ESCALATES (trg_blind_referee_conflict_mirror x trg_monograph_open_referee_clause)
    # =========================================================================
    p204 = (
        "Advancing four hours and fifteen minutes across the dark Charles River into cold Thursday night at 7:45 PM "
        "inside New England University Press's quiet after-hours editorial suite in Cambridge, I set my intact October "
        "2028 Bern censure order beside my closed manuscript proofs without asking Dr. Evelyn Park to reveal a single "
        "confidential referee name while Miriam and Dr. Nora Lindholm sit opposite her under a single brass desk "
        "lamp. Listening completely still as Park slides two stark printed sheets across mahogany, her Press "
        "accounting match tying two medical-policy advisory board editors directly to Northstar Actuarial Group's "
        "paid council AND a fresh pre-litigation defamation threat faxed to Press General Counsel demanding permanent "
        "rejection of my book by Monday at 5:00 PM, I watch Park wrestle openly with the exact price of her own "
        "Bylaw Seven pride."
    )
    s204 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS EDITORIAL SUITE - NIGHT",
        "",
        "One brass desk lamp pools amber over mahogany against black Cambridge glass. Dr. Evelyn Park drops two crisp printed sheets between Konrad, Miriam, and Nora, her twenty-year composure pulled razor-tight. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_board_conflict_and_threat",
            magnitude=75,
            changes={
                "ownership_possession": "npc_evelyn_park_assembled_under_bylaw_7_and_served_by_northstar_counsel",
                "spatial_location": "neup_cambridge_editorial_desk",
                "functional_or_digital_state": "proves_two_medical_policy_editors_sit_on_northstar_paid_advisory_council_chaired_by_ferrara_plus_northstar_prelitigation_demand_for_monday_5pm_manuscript_rejection",
            },
            cause="Park uncovers paid Northstar council ties on her own advisory board right as Northstar's outside attorneys threaten Press General Counsel",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Undisclosed Northstar council ties and Monday 5:00 PM pre-litigation threat push Park's Bylaw 7 trigger into acute institutional crisis",
        ),
        "",
        "DR. EVELYN PARK",
        "Close the hallway door, Ms. Hale, because our building security locks at eight and Press General Counsel just left my desk looking ten years older! Look at sheet one first, strictly public corporate records I pulled under Bylaw Seven without breaking blind anonymity: TWO of the three medical-policy advisory editors threatening to resign over Chapters Three and Four sit on Northstar Actuarial Group's paid 'Clinical Behavioral Advisory Council'! And look who chairs that paid council on line three: Julian Ferrara, Fellow of the Society of Actuaries!",
        "Referee B STILL refused to sign Bylaw Seven's zero-commercial-interest attestation at five o'clock today! That tells me everything an editor of twenty years needs to know about why someone tried to hide behind Mr. Lindner's intact October 2028 Swiss order instead of auditing eighty pages of math!",
        "",
        "NORA",
        "Then Bylaw Seven is wide open, Dr. Park! Strike Referee B's compromised ethics objection tonight and move Chapters Three and Four straight to open named peer review before anyone else touches your catalog!",
        "",
        "Park taps sheet two sharply with her steel pen, her dry laugh carrying zero warmth. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_evelyn_park",
            magnitude=50,
            changes={
                "emotional": "cornered_cold_fury -> stark_tested_editorial_crucible",
                "knowledge_gained": "northstar_outside_counsel_threatened_press_general_counsel_with_tortious_interference_lawsuit_demanding_rejection_by_monday_5pm",
            },
            cause="Northstar's outside counsel weaponizes Nora's 6:00 AM preprint to demand Press General Counsel kill Konrad's book by Monday 5:00 PM",
        ),
        "",
        "DR. EVELYN PARK",
        "Read sheet two before you pop champagne, Dr. Lindholm! At four-thirty this afternoon, Northstar Actuarial Group's outside litigation firm faxed a four-page pre-litigation preservation notice straight to New England University Press's General Counsel! They cite YOUR six AM Six-University variance preprint, accuse our press of facilitating unlawful de-anonymization and commercial tortious interference alongside a Swiss-censured author, and demand our editorial board permanently REJECT On Social Gravity and Unrigged Choice by Monday at five PM or face Suffolk Superior Court litigation!",
        "Press Counsel just recommended dumping the manuscript tomorrow morning to save two hundred thousand dollars in defense fees! Under Bylaw Seven, I will NOT sign a coward's rejection when two paid Northstar advisors tried to hijack my peer-review process! Yet unless I walk into tomorrow afternoon's editorial counsel review with hard public proof that Northstar's own officer broke double-blind confidentiality FIRST, Press Counsel overrides my chair by Monday at five!",
        "",
        "MIRIAM",
        "Wait a second, Dr. Park: listen to what you just said! If Northstar's own officer broke double-blind confidentiality FIRST, Press Counsel's defamation shield flips completely onto YOUR side under Massachusetts anti-SLAPP law! Tomorrow morning at ten-fifteen, Julian Ferrara walks under public record into Chief Examiner Martha Delgado's Division of Insurance room opposite Claire Hargrove and Rachel Solis. Hold your ground until noon tomorrow, Dr. Park; a man who gets cornered on eighteen-percent shared-savings fees rarely watches every page number he quotes.",
    ])
    beats.append((p204, {
        "turn_metadata": {
            "beat_id": 204,
            "scene_title": "The Unsigned Attestation",
            "location_id": "loc_neup_cambridge",
            "in_world_timestamp": "2027-03-11T19:45:00Z",
            "in_world_day_label": "Thursday, Mar 11, 2027 - 7:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from 2027-03-11T15:30:00Z to 2027-03-11T19:45:00Z (Thu Mar 11 night in Cambridge).",
            "why_cut_here": "Collides Park's Bylaw 7 discovery (two paid Northstar advisory council editors on her own press board!) directly with Northstar's brutal Monday 5:00 PM pre-litigation defamation threat against Press General Counsel—putting Evelyn Park's career and Konrad's book squarely on the razor edge of tomorrow morning's 10:15 AM DOI showdown.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Park wants hard proof that Northstar breached double-blind confidentiality first so she can defeat Press General Counsel's Monday 5:00 PM rejection recommendation; Northstar wants litigation fear to bury Chapters 3-4 before DOI certifies rates.",
                    "what_if_they_fail": "Press General Counsel overrides Park and permanently rejects On Social Gravity and Unrigged Choice by Monday 5:00 PM.",
                    "why_now": "Press Counsel reviews the file Friday afternoon ahead of Northstar's Monday 5:00 PM ultimatum; Ferrara faces Martha Delgado at 10:15 AM tomorrow.",
                },
                "value_charge_flip": "cambridge_monograph_fate: bylaw_7_vindication -> press_counsel_threatening_immediate_litigation_dump",
                "active_opposition_and_clock": "Northstar's Monday 5:00 PM pre-litigation rejection ultimatum + Friday afternoon Press Counsel override + Friday 10:15 AM DOI session.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Proving two advisory editors sit on Julian Ferrara's paid council convinces Evelyn Park morally, yet Press General Counsel still fears a $200,000 tortious-interference lawsuit unless Park gets hard public evidence that Northstar breached confidentiality first.",
            "pressure_and_dilemma": "Park refuses to sign a coward's rejection under Bylaw 7, yet risks getting formally overruled by Press General Counsel within twenty-four hours.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Northstar's attorneys explicitly targeted Nora's 6:00 AM Six-University preprint inside their Monday 5:00 PM legal threat to Press Counsel.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire and Rachel are running an all-night shift-work ZIP audit on State Street ahead of Friday 10:15 AM.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Firing at maximum heat: Park uncovers two paid Northstar council editors and refuses to sign a coward's rejection despite Press Counsel's override warning.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's Friday 10:15 AM DOI session now holds the single live room where Julian Ferrara must answer under public record.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["Two of her three medical-policy advisory editors sit on Northstar's paid Clinical Behavioral Advisory Council chaired by Julian Ferrara", "Referee B refused Bylaw 7 again at 5:00 PM", "Northstar's outside attorneys threatened Press General Counsel with a Suffolk suit unless the book is rejected by Monday 5:00 PM"],
                    "falsely_believes": ["Julian Ferrara is far too disciplined to ever expose confidential manuscript knowledge in public"],
                    "hides": ["Fierce quiet dread that standing up to Press Counsel tomorrow afternoon could cost her twenty-year acquisitions chair"],
                    "must_not_know": ["That Ferrara is about to inadvertently cite unpublished Chapter 4 page 118 on Martha Delgado's public DOI transcript tomorrow at 10:15 AM"],
                    "nested_tom": ["Park believes Miriam Hale has an uncanny instinct for how proud men crack under public arithmetic"],
                },
                "npc_nora": {
                    "knows": ["Two press medical-policy editors take money from Julian Ferrara's Northstar council", "Northstar's attorneys named her 6:00 AM preprint in a threat to Press Counsel"],
                    "falsely_believes": ["Her own 6:00 AM preprint may have accidentally handed Northstar the exact club to kill Konrad's book"],
                    "hides": ["Sharp rare stab of guilt seeing Evelyn Park face a $200k litigation threat triggered partly by her 6:00 AM upload"],
                    "must_not_know": ["That Prof. Gert and off-clock Tobias already spotted an earlier anti-SLAPP defeat for Northstar's exact outside law firm"],
                    "nested_tom": ["Nora believes she owes Rachel and Claire an airtight shift-work proof overnight so Ferrara cracks at 10:15 AM"],
                },
            },
            "cause_and_effect": "Beat 203 Ferrara's Back Bay threat -> Because Dr. Evelyn Park uncovered paid Northstar ties on her own advisory board right as Northstar's attorneys faxed a Monday 5:00 PM rejection ultimatum to Press Counsel -> Both Cambridge and Boston now converge directly onto Friday 10:15 AM at the Division of Insurance.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_park",
                    "obvious_cliche_reaction": "Caves instantly to Press General Counsel or heroically defies lawyers with zero legal realism.",
                    "original_chosen_reaction": "Refuses to sign a coward's rejection under Bylaw 7 while candidly admitting Press General Counsel can legally override her by Monday 5:00 PM unless hard public evidence shows Northstar broke blind confidentiality first.",
                    "new_light_reframe": "Turns Friday 10:15 AM's DOI hearing into a double-barreled crucible deciding both Massachusetts health plans and Konrad's book.",
                    "voice_fingerprint_check": "Crisp, unsentimental Cambridge senior-editor steel ('I will not sign a coward's rejection', 'two hundred thousand dollars in defense fees').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet admiration for Evelyn Park's courage under real $200k legal pressure, coupled with razor-sharp focus honoring his unpaid Bern rail completely.",
                    "whole_life_pressure": "Cold dark walk back to the Cambridge guesthouse; fourteen hours until Friday's 10:15 AM DOI collision.",
                    "sensory_perceptions": {"sight": "Two Northstar advisory names gleaming under the brass lamp beside the four-page litigation fax", "hearing": "Park's dry, steely cadence refusing to sign a coward's rejection", "touch_and_kinesthetics": "Closed manuscript proofs resting heavy under his fingertips beside his Bern slip", "smell": "Old mahogany, fax toner, and rain", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 46-55 watching Prof. Gert risk his Emeritus pension rather than sign a rigged board dismissal"],
                    "emotions": {"surface_emotion": "grave respectful stillness", "hidden_underlying_emotion": "fierce protective resolve not to let Evelyn Park's integrity get crushed by a commercial fax"},
                    "needs": ["Let Nora join Rachel and Claire overnight on State Street while taking Miriam back to the guesthouse for one clean breath before Friday"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror holding granite-hard despite genuine fear of a Press Counsel override.",
                    "whole_life_pressure": "Press General Counsel scheduled her 1:00 PM Friday conference to review the rejection notice.",
                    "sensory_perceptions": {"sight": "Konrad's calm, wholly unpanicked eyes beside Miriam's quiet confidence", "hearing": "Building security rattling the outer brass corridor lock at 7:55 PM", "touch_and_kinesthetics": "Steel fountain pen cold between her fingers", "smell": "Paper and damp wool", "taste": "Dry tea"},
                    "triggered_memories": ["Twenty years of editorial decisions built on trusting verified scholarship over nervous attorneys"],
                    "emotions": {"surface_emotion": "austere tested steadiness", "hidden_underlying_emotion": "thin fierce hope that Miriam is right about tomorrow morning's 10:15 AM hearing"},
                    "needs": ["Hold off Press General Counsel until 1:00 PM Friday and see what lands on Martha Delgado's open DOI transcript"],
                    "intentions": "Escort them out before the 8:00 PM security lock and keep her phone live tomorrow morning at 10:15 AM.",
                    "internal_monologue": "If Press Counsel forces a Monday rejection, two paid Northstar advisors win. Hold the door open until one o'clock tomorrow, Evelyn, and watch Causeway Street.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause burning clean with sudden fierce solidarity for Evelyn Park.",
                    "whole_life_pressure": "Catching the 8:10 PM Red Line straight back to State Street to help Rachel crack the shift-work ZIP refill regression overnight.",
                    "sensory_perceptions": {"sight": "Her own name printed inside Northstar's four-page legal threat to Cambridge", "hearing": "Park refusing to blame her or sign a coward's rejection", "touch_and_kinesthetics": "Satchel strap gripping tight across her coat", "smell": "Fax paper and oak", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 195 snapping at Park thirty-three hours ago thinking Park was just another timid bureaucrat"],
                    "emotions": {"surface_emotion": "clipped humbled steel", "hidden_underlying_emotion": "deep admiration for Evelyn Park and burning drive to tear Ferrara's $62M model apart overnight"},
                    "needs": ["Get straight to State Street and help Rachel build an undeniable shift-work refill proof by 8:00 AM"],
                    "intentions": "Head immediately to Claire and Rachel's State Street office for an all-night regression run.",
                    "internal_monologue": "I judged Evelyn Park wrong on Tuesday. She is staring down two hundred thousand dollars in litigation risk to defend clean math. Time to finish Rachel's shift-work regression before sunrise.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; sharp psychological reading of Julian Ferrara's pride.",
                    "whole_life_pressure": "Walking Konrad back to their warm guesthouse room while Nora rides downtown to State Street.",
                    "sensory_perceptions": {"sight": "Park's straight shoulders holding firm beside the brass lamp", "hearing": "Cambridge church bells striking eight outside", "touch_and_kinesthetics": "Konrad's arm solid beside hers as they rise", "smell": "Old books and wet brick", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 117 watching Elliot Marcus overplay his hand on Beat 16's card under Dr. Annika Vogel's watch"],
                    "emotions": {"surface_emotion": "quiet unshakeable certainty", "hidden_underlying_emotion": "deep respect for Evelyn Park standing upright beside the brass lamp"},
                    "needs": ["Give Evelyn Park clear room until Friday noon and claim one quiet night with Konrad before Act I's storm breaks"],
                    "intentions": "See Nora cleanly onto the Red Line and walk back to the guesthouse with Konrad.",
                    "internal_monologue": "Ferrara hates being proved sloppy even more than he hates losing money. When Rachel lays evening shift-worker refill drops on Martha Delgado's table tomorrow, watch how fast his poise cracks.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Total flow state running Massachusetts Health Connector ZIP-code shift-schedule regressions on State Street.",
                    "whole_life_pressure": "Two empty espresso cups beside her terminal; Nora arriving in twenty minutes to cross-verify Q4 medication refill drops.",
                    "sensory_perceptions": {"sight": "A stark -22% Q4 medication refill cliff among evening/overnight shift-working adults jumping out of her screen", "hearing": "Claire pacing quietly on the phone with Prof. Gert in Montpelier", "touch_and_kinesthetics": "Warm keyboard keys humming beneath her fingertips", "smell": "Strong coffee and dusty State Street radiators", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 106 solving Dorchester's triple-decker bug at midnight"],
                    "emotions": {"surface_emotion": "rapt stunned focus", "hidden_underlying_emotion": "electric shock realizing Northstar's $62M ER-savings claim isn't even true—it actually raised Q4 ER visits among shift workers"},
                    "needs": ["Triple-check the -22% Q4 refill drop with Nora before 8:00 AM Friday"],
                    "intentions": "Lock down the zero-PII shift-work split table and bring printed copies to the Cambridge guesthouse at 8:15 AM before DOI opens.",
                    "internal_monologue": "Wait a second... shift-working adults aged twenty-five to sixty-four who got bumped to sixty-five-dollar copays dropped routine medication refills by TWENTY-TWO PERCENT and drove HIGHER Q4 ER admissions! Ferrara's sixty-two-million-dollar claim is backward!",
                    "offscreen_activity": "Discovers that evening/overnight shift-working adults shifted into $65 copays suffered a 22% drop in routine medication refills and higher Q4 ER admissions, demolishing Ferrara's $62M ER-savings claim.",
                },
            ],
        },
        "screenplay_beat": {"script": s204},
        "player_handoff": {
            "active_dilemma": "Dr. Evelyn Park just proved two of her medical-policy advisory editors sit on Julian Ferrara's paid Northstar council, yet Northstar's outside attorneys hit Press General Counsel with a Monday 5:00 PM litigation threat — leaving both Cambridge and Boston riding on tomorrow morning's 10:15 AM DOI verification.",
            "prompt": "Send Nora straight to State Street to complete the overnight shift-work audit with Rachel and Claire, and return with wholly trigger-free Miriam to your quiet Cambridge guesthouse room at 10:30 PM Thursday night.",
        },
    }))

    return beats


def build_beats_205_to_208() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 205-208 (Episode 18: The Aggregate Table & The Act I Cliffhanger)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 205: Thu Mar 11, 2027 - 10:30 PM | Cambridge Guesthouse Room | "Unbought Breath"
    # CONSENSUAL ADULT INTIMACY SEQUENCE #2 (50% non-graphic soft-erotic literary prose -> Beat 206 FADE TO BLACK)
    # =========================================================================
    p205 = (
        "Advancing two hours and forty-five minutes from Cambridge's dark brick street back upstairs into our quiet "
        "guesthouse room at 10:30 PM Thursday night while Nora, Rachel, and Claire run overnight shift-work tables "
        "across the river strictly on their own side of my October 2028 Bern rail, I latch the painted oak door "
        "against March wind and set Beat Sixteen's creased white index card beside my intact Bern censure slip and "
        "closed Chapters Three and Four proofs under the shaded amber lamp. Telling wholly trigger-free Miriam "
        "quietly that watching Dr. Evelyn Park refuse to sign a coward's rejection under a two-hundred-thousand-dollar "
        "threat reminded me why real craft outlasts intimidation, I click the reading desk dark and pull her warmly "
        "into my reach when she steps out of her wool coat beside the hearth."
    )
    s205 = "\n".join([
        "INT. CAMBRIDGE GUESTHOUSE ROOM - NIGHT",
        "",
        "Cold March wind brushes dormer glass. Warm amber lamplight glows over Beat Sixteen's creased white card, Konrad's intact Bern slip, and bound manuscript proofs as Miriam slips her coat onto the chair and steps smoothly into his arms. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "grave_respectful_stillness -> deeply_present_unarmored_warmth",
            },
            cause="Konrad sets aside both Boston's DOI clash and Cambridge's litigation threat beside wholly free Miriam",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "cambridge_guesthouse",
                "emotional": "quiet_unshakeable_certainty -> radiant_unhurried_tenderness",
                "physiological": "warm_even_breath_and_soft_pulse_against_konrad_in_amber_light",
            },
            cause="Trigger-free Miriam meets Konrad in complete unguarded adult parity on the eve of Friday's DOI hearing",
        ),
        "",
        "MIRIAM",
        "Look at how differently this week feels from October, Konrad. Tonight Evelyn Park refused to sign a coward's rejection over two hundred thousand dollars in litigation pressure, Martha Delgado took command of her own insurance statute without anyone pulling a string, and Nora caught a late train downtown to double-check Rachel's numbers without boasting once. Julian Ferrara thinks threatening fourteen-percent premiums and Cambridge lawsuits will make everyone flinch in the dark.",
        "Not tonight, though. Not one fax, actuary, or hearing clock crosses this threshold for nine full hours. Come right here under the warm lamp and let me unfasten this dark collar myself.",
        "",
        "Her warm fingertips slide inside his shirt collar as she lifts her lips slowly and deeply to his.",
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth linger warm over mine before you trace smoothly across the line of my jaw and down the quiet curve of my neck. Feel how clean and alive my breath turns beneath your fingertips when every argument in Boston stays locked outside in the March wind? Slide both warm palms smoothly beneath soft cotton along my waist and ribs and draw me flush against your chest.",
        "Yes... right there along the warm hollow below my collarbone, unhurried while my fingers weave gently into the hair at your nape. Ease the soft knit cleanly off my shoulder and pull me down beside you onto the heavy wool quilt.",
        "",
        "Folded wool rests over the painted chair as warm amber lamplight holds their closeness beside dark glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady down my spine and hip while your mouth returns soft and deep to mine without rushing one second of the night. Feel how effortless it is to belong wholly to a room where neither of us keeps a score or guards an exit? Tomorrow morning at eight-fifteen Claire, Rachel, and Nora bring whatever truth sits inside Massachusetts's shift-work tables, and at ten-fifteen Julian Ferrara steps into daylight. Tonight belongs completely to the warmth between us, Konrad. Hold me close, kiss me slowly, and let Cambridge sleep until dawn.",
    ])
    beats.append((p205, {
        "turn_metadata": {
            "beat_id": 205,
            "scene_title": "Unbought Breath",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-11T22:30:00Z",
            "in_world_day_label": "Thursday, Mar 11, 2027 - 10:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 45 minutes",
            "calendar_check": "Advances monotonically +2h 45m from 2027-03-11T19:45:00Z to 2027-03-11T22:30:00Z (Thu Mar 11 night in Cambridge).",
            "why_cut_here": "Delivers Season 4 Act I's second earned consensual adult sensual sequence (50% non-graphic soft-erotic literary prose with wholly trigger-free Miriam, age 25) paired directly with Beat 206's crisp HBO fade-to-black into Friday's decisive Act I climax.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and wholly trigger-free Miriam want to claim nine quiet, wholly unarmored hours together ahead of Friday's high-stakes DOI and Press collision.",
                    "what_if_they_fail": "Running ragged on litigation adrenaline strips away the quiet human steadiness that separates authentic craft from obsession.",
                    "why_now": "10:30 PM Thursday night—less than twelve hours before Julian Ferrara appears before Martha Delgado at 10:15 AM.",
                },
                "value_charge_flip": "eve_of_climax_state: litigation_pressure_and_fatigue -> grounded_unarmored_adult_parity",
                "active_opposition_and_clock": "Friday 10:15 AM DOI Section 6(b) hearing + Friday 1:00 PM Cambridge Press Counsel review + Monday 5:00 PM Northstar ultimatum.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Preserving genuine unhurried belonging, mutual agency, and emotional stillness right on the eve of a double institutional collision.",
            "pressure_and_dilemma": "Close the door cleanly on Boston and Cambridge for nine hours trusting Rachel, Nora, and Claire to run their own overnight math completely outside Konrad's October 2028 wall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora works overnight beside Rachel on State Street verifying the shift-work refill drop ahead of Friday 10:15 AM.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire formats Rachel's shift-work zero-PII exhibits and Miriam's Worcester/Lowell baseline for Friday's DOI bench.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park waits through a taut Cambridge night ahead of her 1:00 PM Friday Press Counsel meeting.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's 10:15 AM Friday Section 6(b) verification opens in less than twelve hours.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Evelyn Park uncovered two Northstar-paid advisory editors and refused to sign a coward's rejection", "Rachel, Nora, and Claire are finishing the shift-work audit tonight for 8:15 AM breakfast"],
                    "falsely_believes": ["Exposing Northstar's shift-work numbers cleanly at 10:15 AM will settle both Boston and Cambridge cleanly by afternoon"],
                    "hides": ["Deep serene certainty in choosing Konrad completely without scores or fear"],
                    "must_not_know": ["That Northstar has an emergency federal ERISA preemption injunction and a 3-hospital 11.8% rate-hike warning ready for Friday afternoon"],
                    "nested_tom": ["Miriam believes Konrad's calm willingness to let his friends own the overnight math without hovering proves how completely he outgrew Season 1's control impulse"],
                },
            },
            "cause_and_effect": "Beat 204 Evelyn Park's Bylaw 7 discovery and Northstar's fax -> Because Konrad and Miriam deliberately seal Boston's clocks out for nine unguarded hours while Rachel and Nora crack the shift-work regression independently -> Both wake completely clear-eyed for Beat 206's crisp fade-to-black breakthrough.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Spends the night worrying over whether Konrad's book will survive or slips into melodramatic clichés.",
                    "original_chosen_reaction": "Notes calmly how every ally is standing upright on their own terms without a single string pulled, then claims unhurried, non-graphic sensual closeness completely grounded in mutual parity.",
                    "new_light_reframe": "Contrasts authentic human belonging starkly against Julian Ferrara's paternalistic behavioral nudges.",
                    "voice_fingerprint_check": "Grounded, radiant Miriam Hale cadence wholly free of banned tics or clichés.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Unarmored calm resting beside a wholly equal partner while honoring nineteen remaining months on Bern cleanly.",
                    "whole_life_pressure": "Nine hours until Claire, Rachel, and Nora arrive at 8:15 AM with fresh shift-work tables.",
                    "sensory_perceptions": {"sight": "Warm amber light softening across Beat 16's card and Miriam's unguarded eyes", "hearing": "March wind brushing Cambridge brick and quiet matched breathing", "touch_and_kinesthetics": "Warmth of Miriam's lips, waist, and palms against his chest", "smell": "Clean wool, rain-washed wood, and warm skin", "taste": "Slow warm kiss"},
                    "triggered_memories": ["Beat 190 holding Miriam beside the Vermont birch stove before Season 4 began"],
                    "emotions": {"surface_emotion": "deep present tenderness", "hidden_underlying_emotion": "quiet enduring gratitude for an unbought life built in daylight"},
                    "needs": ["Hold Miriam close through the night and wake sharp for 8:15 AM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; complete relational peace and sensual ease.",
                    "whole_life_pressure": "Two big rooms waiting tomorrow at 10:15 AM in Boston and 1:00 PM in Cambridge.",
                    "sensory_perceptions": {"sight": "Soft lamp glow warming Konrad's unguarded face", "hearing": "Quiet night wind along Mass Ave outside", "touch_and_kinesthetics": "Konrad's steady warm hands along her waist, spine, and collarbone", "smell": "Warm knit wool and clean skin", "taste": "Warm kiss"},
                    "triggered_memories": ["Beat 16 writing 'Still choosing the room' on the birch overlook"],
                    "emotions": {"surface_emotion": "luminous unhurried warmth", "hidden_underlying_emotion": "deep quiet strength knowing tomorrow's fight stands on solid ground"},
                    "needs": ["Savor nine quiet hours with Konrad before sunrise"],
                    "intentions": "Rest deeply beside Konrad and wake clear for 8:15 AM Sumatran coffee.",
                    "internal_monologue": "Nine quiet hours, zero scores kept, and tomorrow we put real shift-worker denominators into plain daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule running at peak midnight clarity across State Street steel desks.",
                    "whole_life_pressure": "Assembling Rachel and Nora's shift-work -22% Q4 refill-drop regression alongside Worcester and Lowell's 81.2% voluntary adult baseline for 8:15 AM.",
                    "sensory_perceptions": {"sight": "Three crisp zero-PII tables stacked neatly beside Prof. Gert's anti-SLAPP docket note", "hearing": "Rachel and Nora double-checking standard errors to four decimals", "touch_and_kinesthetics": "Cold coffee mug resting beside her red litigation binder", "smell": "Fresh toner and dark coffee", "taste": "Sharp black roast"},
                    "triggered_memories": ["Beat 106 watching Rachel and Miriam fix Dorchester's triple-decker pipe before dawn"],
                    "emotions": {"surface_emotion": "electrified calm command", "hidden_underlying_emotion": "fierce vindication realizing Ferrara's $62M claim just collapsed mathematically"},
                    "needs": ["Grab four hours of sleep and bring printed packets to the Cambridge guesthouse at 8:15 AM"],
                    "intentions": "Bind Martha Delgado's Friday morning Section 6(b) exhibits cleanly before sunrise.",
                    "internal_monologue": "Twenty-two percent fewer refills and HIGHER Q4 ER admissions among shift workers bumped to sixty-five-dollar copays, while Worcester and Lowell hold eighty-one-point-two percent voluntarily. Julian Ferrara is walking into a buzzsaw at ten-fifteen.",
                    "offscreen_activity": "Finalizes Rachel Solis and Nora Lindholm's zero-PII shift-work Q4 refill-drop tables alongside Miriam's Worcester/Lowell 81.2% voluntary baseline and Prof. Gert's anti-SLAPP docket search.",
                },
            ],
        },
        "screenplay_beat": {"script": s205},
        "player_handoff": {
            "active_dilemma": "Across the river on State Street, Rachel, Nora, and Claire just finished an overnight zero-PII audit proving Northstar's copay shifts actually *drove up* Q4 emergency visits among evening shift-working adults while funding Northstar's 18% fee.",
            "prompt": "Cut cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into bright Friday morning at 8:15 AM over fresh Briggs dark Sumatran coffee as Claire, Rachel, and Nora arrive with the shift-work proof and Prof. Gert dials in from Montpelier.",
        },
    }))

    # =========================================================================
    # BEAT 206: Fri Mar 12, 2027 - 8:15 AM | Cambridge Guesthouse Parlor | "The Shift-Work Split"
    # CRISP HBO FADE TO BLACK + -22% Shift-Worker Refill Cliff + Worcester/Lowell 81.2% Voluntary Baseline
    # =========================================================================
    p206 = (
        "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into frost-bright Friday "
        "morning at 8:15 AM, March twelfth inside our sunlit Cambridge guesthouse parlor, I pour fresh Briggs dark "
        "Sumatran coffee beside the face-up paper receipt, Beat Sixteen's creased white index card, and my intact "
        "October 2028 Bern censure order as Miriam joins me in her thick cream cardigan. Stepping two paces back "
        "from the oak table cleanly to honor Bern's unpaid rail the instant Claire Hargrove, Dr. Rachel Solis, and "
        "Dr. Nora Lindholm walk in off an all-night State Street run carrying two green-striped shift-work tables "
        "while Prof. Gert rings live from Montpelier's archive, I listen closely as Julian Ferrara's sixty-two-million-"
        "dollar public defense comes completely apart on zero-PII public arithmetic."
    )
    s206 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAMBRIDGE GUESTHOUSE PARLOR - MORNING",
        "",
        "Bright Friday sun flashes across red brick roofs. Steaming Briggs dark Sumatran mugs sit beside Beat Sixteen's card and Konrad's Bern slip as Rachel Solis and Nora spread two crisp zero-PII tables before Claire and Miriam while Konrad steps two paces back and Prof. Gert rings on speaker. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_shift_work_refill_audit",
            magnitude=75,
            changes={
                "ownership_possession": "npc_rachel_solis_and_npc_nora_compiled_from_public_ma_labor_and_health_connector_tables",
                "spatial_location": "cambridge_guesthouse_parlor_oak_table",
                "functional_or_digital_state": "zero_pii_public_proof_that_evening_shift_adults_25_to_64_bumped_to_65_copays_dropped_refills_22_percent_raising_q4_er_visits_while_worcester_lowell_voluntary_reminders_held_81_2_percent",
            },
            cause="Rachel and Nora prove Northstar's copay tier jumps actually increased Q4 ER admissions among shift-working adults while Worcester/Lowell voluntary reminders achieved 81.2% refill completion",
        ),
        "",
        "RACHEL SOLIS",
        "Stay cleanly on your side of the coffee tray, Konrad, and pour Nora a double cup because we did not blink until six AM! Read what happens when you split Massachusetts's wholly public, zero-PII Health Connector aggregate ZIP tables cleanly by daytime office schedules versus evening and overnight shift work, hospital aides, transit drivers, and warehouse staff aged twenty-five to sixty-four!",
        "Before Northstar deployed its three-screen daytime adherence check-in, evening shift workers had ZERO higher emergency-room usage than office workers! Once Northstar bumped non-responding shift workers from fifteen-dollar to sixty-five-dollar copays, their routine hypertension and diabetes medication refills DROPPED TWENTY-TWO PERCENT, driving HIGHER fourth-quarter ER admissions! Ferrara did NOT save Massachusetts sixty-two million dollars; he taxed night-shift workers twenty-nine-point-four million in silent copays to pay Northstar an eighteen-percent commercial performance fee!",
        "",
        "NORA",
        "AND pair Miriam's clean Massachusetts control group straight beside our shift-work regression, Claire: Worcester and Lowell municipal adult benefit pools just certified their strictly zero-PII public aggregate baseline at six-forty this morning! Single-page voluntary refill reminders with ZERO sixty-five-dollar copay penalties held EIGHTY-ONE-POINT-TWO PERCENT adult prescription refill completion across shift workers, beating Northstar cleanly without charging one working adult a hidden dollar!",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Morning, Cambridge, and add one crisp Montpelier archival jewel for Dr. Evelyn Park's Press Counsel before one o'clock today! Strictly off-case while drinking his morning tea in Burlington, Tobias confirmed an already-published Suffolk Superior Court Rule Eleven public docket: Northstar's EXACT outside defamation firm lost a Massachusetts anti-SLAPP fee-shifting motion two years ago trying to bully an academic medical journal! Send that public docket citation straight to Evelyn Park's desk, Claire; it puts real steel inside Press Counsel's spine!",
        "",
        "CLAIRE HARGROVE",
        "Twenty-two percent refill drops among shift workers, higher Q4 ER admissions, eighty-one-point-two percent clean voluntary compliance in Worcester and Lowell, AND an anti-SLAPP public docket for Cambridge! Keep your coat dry and stay cleanly behind the public gallery rail at Causeway Street, Konrad. Ten-fifteen sharp in Chief Examiner Martha Delgado's room, let us watch Julian Ferrara explain a backward denominator on public record!",
    ])
    beats.append((p206, {
        "turn_metadata": {
            "beat_id": 206,
            "scene_title": "The Shift-Work Split",
            "location_id": "loc_cambridge_guesthouse",
            "in_world_timestamp": "2027-03-12T08:15:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m overnight fade-to-black from 2027-03-11T22:30:00Z to 2027-03-12T08:15:00Z (Fri Mar 12 morning).",
            "why_cut_here": "Delivers the crisp HBO fade-to-black aftermath directly into the empirical breakthrough demolishing Julian Ferrara's utilitarian $62M ER-savings defense (-22% shift-worker refills + higher Q4 ER visits vs Worcester/Lowell's 81.2% voluntary baseline) plus an anti-SLAPP public docket for Evelyn Park's press.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, Nora, and Miriam want to walk into Martha Delgado's 10:15 AM hearing with airtight zero-PII proof dismantling both Northstar's $62M claim and its Cambridge intimidation threat.",
                    "what_if_they_fail": "If Ferrara keeps control of the 10:15 AM DOI narrative, May 1 rates certify and Press General Counsel kills Konrad's book by 1:00 PM.",
                    "why_now": "Two hours until Chief Examiner Martha Delgado bangs her 10:15 AM Friday Section 6(b) gavel.",
                },
                "value_charge_flip": "empirical_balance: intimidating_62m_utilitarian_defense -> proven_backward_shift_worker_harm_plus_81_2_percent_open_baseline",
                "active_opposition_and_clock": "Friday 10:15 AM DOI Section 6(b) verification (2h) + Friday 1:00 PM Cambridge Press Counsel override (4h 45m).",
                "someone_behaves_badly": None,
            },
            "core_problem": "The empirical case against Northstar's adherence tiering is now mathematically airtight on wholly public zero-PII data, yet Julian Ferrara is an elite actuary backed by three hospital networks and federal ERISA lawyers.",
            "pressure_and_dilemma": "Deliver the -22% shift-work drop cleanly onto Martha Delgado's public record at 10:15 AM without crossing Konrad's October 2028 rail or violating HIPAA.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora pairs her overnight regression directly with Worcester and Lowell's 81.2% voluntary adult baseline for Friday's public record.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire carries the wholly public zero-PII -22% shift-work drop and 18% shared-savings fee directly into Martha Delgado's 10:15 AM hearing.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Claire forwards Prof. Gert's public anti-SLAPP docket citation straight to Evelyn Park ahead of her 1:00 PM Press Counsel meeting.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "active_latent",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's 10:15 AM Section 6(b) verification opens in two hours.",
                },
            ],
            "who_knows_what": {
                "npc_rachel_solis": {
                    "knows": ["Evening/overnight shift-working adults bumped to $65 copays dropped refills 22% and raised Q4 ER admissions", "Worcester and Lowell voluntary reminders achieved 81.2% adult refill completion", "Zero HIPAA PII was accessed"],
                    "falsely_believes": ["Proving Ferrara's $62M model actually increased Q4 ER visits will force Northstar to settle cleanly with Martha Delgado"],
                    "hides": ["Exhausted, razor-bright pride after an all-night regression run beside Nora"],
                    "must_not_know": ["That Ferrara has federal ERISA preemption and a 3-hospital 11.8% rate-hike warning waiting in reserve"],
                    "nested_tom": ["Rachel believes Julian Ferrara's own actuarial ego will snap the second he sees his $62M model proved backward on public record"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Shift-work -22% refill cliff + 81.2% Worcester/Lowell baseline + Northstar's 18% fee + anti-SLAPP public docket for Evelyn Park"],
                    "falsely_believes": ["Delgado's Section 6(b) statutory order gives Massachusetts complete regulatory finality"],
                    "hides": ["Fierce courtroom poise stepping cleanly into Causeway Street"],
                    "must_not_know": ["That Northstar's counsel is standing by at Suffolk Business Litigation Session to invoke federal ERISA preemption"],
                    "nested_tom": ["Claire believes Martha Delgado is going to shred Ferrara's $62M solvency headline in ten minutes flat"],
                },
            },
            "cause_and_effect": "Beat 205 unarmored Cambridge night -> Because Rachel, Nora, and Miriam's overnight zero-PII audit proves Northstar's copay shifts cut shift-worker refills 22% and raised Q4 ER visits while Worcester/Lowell voluntary reminders hit 81.2% -> Claire walks into Martha Delgado's 10:15 AM hearing armed to shatter Ferrara's poise live on the record.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_rachel_solis",
                    "obvious_cliche_reaction": "Hands over hacked secret corporate spreadsheets illegally leaked by an insider.",
                    "original_chosen_reaction": "Combines strictly public Massachusetts Health Connector aggregate ZIP tables with labor shift-schedule data (zero HIPAA PII, zero illegal leaks) to disprove Ferrara's $62M ER-savings model mathematically.",
                    "new_light_reframe": "Honors real quantitative epidemiology and zero-PII public-audit discipline established across Seasons 2 and 3.",
                    "voice_fingerprint_check": "Crisp, caffeinated data-auditor clarity ('zero higher emergency-room usage', 'taxed night-shift workers').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet luminous steadiness watching Rachel, Nora, Miriam, and Claire demolish a $62M utilitarian myth using strictly open public denominators while he keeps two paces back on his October 2028 rail.",
                    "whole_life_pressure": "Two hours to cross to Causeway Street and take his silent public gallery bench behind the rail.",
                    "sensory_perceptions": {"sight": "Green-striped shift-work regressions gleaming in morning sun beside Beat 16's card and the face-up Briggs receipt", "hearing": "Rachel's crisp exhaustion breaking into clear mathematical precision", "touch_and_kinesthetics": "Warm dark Sumatran mug steady against his palm", "smell": "Fresh coarse-ground dark Sumatran coffee and crisp March air", "taste": "Rich dark roast"},
                    "triggered_memories": ["Beat 178 hearing Miriam prove Stowe's rural arrears dropped four points because plain paper keeps doors open"],
                    "emotions": {"surface_emotion": "composed quiet clarity", "hidden_underlying_emotion": "deep silent joy knowing Beat 1's unrigged-choice thesis holds even inside clinical healthcare pools"},
                    "needs": ["Take a silent public gallery seat at Martha Delgado's 10:15 AM DOI verification hearing"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Exhausted elation seeing six straight hours of public-data checking pay off cleanly.",
                    "whole_life_pressure": "Keeping her eyes open through 10:15 AM on double dark Sumatran coffee.",
                    "sensory_perceptions": {"sight": "Claire tucking the crisp shift-work tables into her red DOI binder", "hearing": "Prof. Gert's dry chuckle over speakerphone", "touch_and_kinesthetics": "Hot dark Sumatran warming her chilled hands", "smell": "Briggs Sumatran beans", "taste": "Strong dark coffee"},
                    "triggered_memories": ["Beat 186 presenting Antwerp's 87% credit-risk proof live to Brussels"],
                    "emotions": {"surface_emotion": "tired crisp sharpness", "hidden_underlying_emotion": "profound pride protecting shift-working Massachusetts adults with clean zero-PII math"},
                    "needs": ["Deliver the -22% shift-work proof clearly on Martha Delgado's 10:15 AM docket"],
                    "intentions": "Ride across to Causeway Street with Claire, Nora, Miriam, and Konrad.",
                    "internal_monologue": "Higher Q4 ER admissions among shift workers bumped to sixty-five dollars, and eighty-one-point-two percent clean refills in Worcester and Lowell. Let us hear Julian Ferrara defend his math at ten-fifteen.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; bright satisfaction seeing Worcester and Lowell's consenting-adult baseline land cleanly.",
                    "whole_life_pressure": "Forwarding the Worcester and Lowell aggregate municipal certification PDF to Claire's tablet before boarding the T.",
                    "sensory_perceptions": {"sight": "81.2% gleaming clean beside Beat 16's creased white index card", "hearing": "Gert citing Tobias's strictly off-case published anti-SLAPP docket note", "touch_and_kinesthetics": "Warm cream cardigan cuffs soft at her wrists", "smell": "Dark Sumatran steam and crisp March air", "taste": "Clean coffee"},
                    "triggered_memories": ["Beat 164 bringing Stowe's honest baseline into Hartford's cold library"],
                    "emotions": {"surface_emotion": "clear radiant poise", "hidden_underlying_emotion": "sharp anticipation wondering how Julian Ferrara reacts when his utilitarian armor collapses in public"},
                    "needs": ["Sit cleanly beside Konrad behind Delgado's public rail at 10:15 AM and watch every word on the record"],
                    "intentions": "Pack notebooks, grab coats, and cross to Boston DOI.",
                    "internal_monologue": "Eighty-one-point-two percent voluntary refill completion across Worcester and Lowell shift workers with zero sixty-five-dollar penalty. Julian Ferrara's utilitarian shield just vanished.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath sharpening into razor focus ahead of 10:15 AM.",
                    "whole_life_pressure": "Three hospital-network plan presidents calling the Insurance Commissioner's office since 7:30 AM asking whether Delgado intends to delay May 1 rate certification.",
                    "sensory_perceptions": {"sight": "Court stenographer testing the digital verbatim microphone on her Causeway Street bench", "hearing": "Julian Ferrara and his two senior attorneys checking in briskly outside the oak double doors", "touch_and_kinesthetics": "Chapter 176J open flat to Section 6(b) beneath her palm", "smell": "Institutional oak and strong black coffee", "taste": "Bitter roast"},
                    "triggered_memories": ["Twenty-four years refusing to let hospital lobbyists rush an unverified rate sheet past her pen"],
                    "emotions": {"surface_emotion": "imperturbable iron steadiness", "hidden_underlying_emotion": "grim readiness sensing Northstar brought heavy litigation counsel into her hearing room"},
                    "needs": ["Keep a crystal-clear verbatim stenographic record of every aggregate figure Ferrara puts on her bench at 10:15 AM"],
                    "intentions": "Open the 10:15 AM Section 6(b) hearing cleanly and compel direct answers on migration revenue versus real ER savings.",
                    "internal_monologue": "Three hospital presidents calling upstairs before eight in the morning, and Ferrara brought two litigation partners to an actuarial verification. Make sure the stenographer gets every single syllable.",
                    "offscreen_activity": "Seats a certified verbatim court stenographer at her Causeway Street bench ahead of the 10:15 AM Section 6(b) verification hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s206},
        "player_handoff": {
            "active_dilemma": "Rachel, Nora, and Miriam just demolished Julian Ferrara's $62M ER-savings defense with zero-PII public data (-22% shift-worker refills, higher Q4 ER visits, 81.2% Worcester/Lowell voluntary compliance, and Northstar's 18% fee) two hours before Martha Delgado's 10:15 AM hearing.",
            "prompt": "Take your silent bench behind the public gallery rail at Massachusetts's Division of Insurance hearing room at 10:15 AM Friday honoring October 2028 as Claire, Rachel, and Nora collide live with Martha Delgado's Section 6(b) bench and Julian Ferrara's pride.",
        },
    }))

    # =========================================================================
    # BEAT 207: Fri Mar 12, 2027 - 10:15 AM | Massachusetts Division of Insurance Hearing Room, Boston | "The Shared-Savings Denominator"
    # LIVE MULTI-TRIGGER COLLISION #2 + FRICTION BEAT ("someone behaves badly") + FERRARA SLIPS "PAGE 118"!
    # =========================================================================
    p207 = (
        "Advancing two hours back across the Charles River into brisk Friday morning light at 10:15 AM inside the "
        "packed Massachusetts Division of Insurance hearing room on Causeway Street, I keep my wool coat folded across "
        "my knees and sit wholly silent behind the wooden public rail beside Miriam and my intact October 2028 Bern "
        "censure slip while Chief Examiner Martha Delgado opens her formal Chapter One-Seventy-Six-J Section Six-B "
        "verification on a certified verbatim stenographic record. Watching Julian Ferrara submit his aggregate "
        "zero-PII table with smooth MIT poise until Claire Hargrove, Dr. Rachel Solis, and Dr. Nora Lindholm lay "
        "the twenty-two-percent evening shift-worker refill cliff, Worcester and Lowell's eighty-one-point-two-percent "
        "voluntary baseline, and Northstar's eighteen-percent shared-savings bonus squarely onto Delgado's bench, I "
        "freeze dead-still the exact instant Ferrara's temper snaps and an unpublished Cambridge page number slips "
        "straight off his tongue onto the certified state tape."
    )
    s207 = "\n".join([
        "INT. MASSACHUSETTS DIVISION OF INSURANCE HEARING ROOM - MORNING",
        "",
        "Bright glare hits oak and the stenographer's desk. Konrad and Miriam sit behind the rail as Martha Delgado presides opposite Ferrara, Claire, Rachel, and Nora. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Martha Delgado enforces Chapter 176J Section 6(b) live on certified verbatim record",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_health_tier_sunlight_rule",
            trigger_id="trg_health_tier_sunlight_rule",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Claire Hargrove enters the zero-PII shift-work -22% refill cliff and 81.2% Worcester/Lowell baseline onto Delgado's DOI docket",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_monograph_open_referee_clause",
            trigger_id="trg_monograph_open_referee_clause",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Nora's open replication math collides directly with Ferrara's pride live on the DOI stenographic record",
        ),
        "",
        "JULIAN FERRARA",
        "Entered cleanly under Section Six-B with zero patient PII, Chief Examiner Delgado: sixteen-point-eight percent of enrolled adults aged twenty-five to sixty-four stepped from Tier One to Tier Three after missed adherence attestations, generating twenty-nine-point-four million dollars in stabilization offsets that held base Health Connector premiums flat!",
        "",
        "CLAIRE HARGROVE",
        "Strictly under your exclusive Chapter One-Seventy-Six-J authority, Chief Examiner Delgado, compare Mr. Ferrara's stabilization claim against Dr. Rachel Solis's wholly public zero-PII shift-work regression! Evening and overnight shift-working adults bumped from fifteen to sixty-five dollars dropped routine hypertension and diabetes refills TWENTY-TWO PERCENT, driving HIGHER fourth-quarter emergency admissions while paying Northstar Actuarial Group an EIGHTEEN-PERCENT commercial shared-savings bonus!",
        "",
        "RACHEL SOLIS",
        "AND read tab two right beside it, Ms. Delgado: Worcester and Lowell's zero-PII public municipal benefit pools achieved EIGHTY-ONE-POINT-TWO PERCENT adult refill completion across shift workers using plain single-page voluntary reminders with ZERO sixty-five-dollar copay penalties! Northstar's sixty-two-million-dollar ER-savings claim is mathematically backward!",
        "",
        "Ferrara pushes back sharply, snapping straight at Nora. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_julian_ferrara",
            magnitude=75,
            changes={
                "location": "ma_doi_hearing_room",
                "emotional": "abrasive_defensive_scorn -> stung_unguarded_blunder",
                "knowledge_gained": "inadvertently_cited_unpublished_manuscript_page_118_on_certified_doi_stenographic_record",
            },
            cause="Stung by the -22% shift-work drop and 18% fee proof, Ferrara loses composure and inadvertently cites unpublished Chapter 4 Page 118 on the certified state transcript",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_doi_page_118_transcript",
            magnitude=100,
            changes={
                "ownership_possession": "ma_doi_certified_stenographer_and_npc_claire_hargrove",
                "spatial_location": "ma_doi_hearing_room_verbatim_record",
                "functional_or_digital_state": "certified_state_transcript_recording_ferrara_citing_unpublished_chapter_4_page_118_proving_double_blind_confidentiality_breach",
            },
            cause="Certified DOI stenographic transcript permanently captures Ferrara citing unpublished manuscript Page 118",
        ),
        "",
        "JULIAN FERRARA",
        "This is a rigged academic smear orchestrated by Dr. Nora Lindholm to rescue her Swiss-censured colleague's rejected manuscript! Every word of that shift-work regression lifts the exact flawed elasticity formula straight off page ONE-HUNDRED-EIGHTEEN of Mr. Lindner's Chapter Four, and your own preprint never even fixed the seasonal variance term!",
        "",
        "Dead silence drops. Ferrara's attorney grabs his sleeve too late as Nora lifts her preprint toward Delgado.",
        "",
        "NORA",
        "Freeze the stenographer's tape right there, Chief Examiner Delgado! My public Six-University preprint never printed ONE manuscript page number! 'Page one-hundred-eighteen' of Chapters Three and Four exists EXCLUSIVELY inside New England University Press's confidential double-blind manuscript packet sent solely to anonymous Referee B! Thank you for putting Northstar's breach of double-blind confidentiality straight onto certified Massachusetts state record, Mr. Ferrara!",
        "",
        "MARTHA DELGADO",
        "Stenographer, certify that exact verbatim transcript within forty-five minutes! Mr. Ferrara, your eighteen-percent vendor fee sits straight on top of a twenty-two-percent shift-worker refill cliff! Pursuant to Chapter One-Seventy-Six-J Section Six-B, I hereby FREEZE May first rate certification for every Northstar-scored Health Connector plan pending full five-day aggregate verification! Hearing adjourned!",
    ])
    beats.append((p207, {
        "turn_metadata": {
            "beat_id": 207,
            "scene_title": "The Shared-Savings Denominator",
            "location_id": "loc_ma_doi_hearing_room",
            "in_world_timestamp": "2027-03-12T10:15:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 10:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours",
            "calendar_check": "Advances monotonically +2h from 2027-03-12T08:15:00Z to 2027-03-12T10:15:00Z (Fri Mar 12 morning at Boston DOI).",
            "why_cut_here": "Delivers Live Multi-Trigger Collision #2 (`trg_actuarial_solvency_denominator_oath` x `trg_health_tier_sunlight_rule` x `trg_monograph_open_referee_clause`) where Rachel and Claire's -22% shift-work drop + 81.2% Worcester/Lowell proof cracks Julian Ferrara's elite composure, causing him to inadvertently cite unpublished manuscript Page 118 on certified state record while Delgado freezes May 1 rate certification.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, and Nora want Delgado to see Northstar's -22% shift-worker harm and 18% fee; Ferrara wants to discredit their regression on actuarial pride; Delgado wants honest Section 6(b) rate accuracy.",
                    "what_if_they_fail": "May 1 rates certify blind and Evelyn Park loses her 1:00 PM Press Counsel review in Cambridge.",
                    "why_now": "10:15 AM Friday Section 6(b) hearing, 2 hours and 45 minutes before Evelyn Park's 1:00 PM Cambridge deadline.",
                },
                "value_charge_flip": "dual_front_proof: circumstantial_notation_match -> certified_state_record_page_118_confession_and_rate_freeze",
                "active_opposition_and_clock": "45-minute transcript certification + 1:00 PM Cambridge Press Counsel showdown + Ferrara's furious legal counsel bolting for Suffolk Business Litigation Session.",
                "someone_behaves_badly": "Julian Ferrara snaps furiously across the DOI hearing room accusing Nora of running a 'rigged academic smear' for a Swiss-censured colleague, inadvertently exposing confidential double-blind manuscript Page 118 on certified state tape.",
            },
            "core_problem": "Ferrara's Page 118 slip hands Dr. Evelyn Park indisputable public proof that Northstar breached double-blind confidentiality first—yet Martha Delgado's immediate May 1 rate freeze is about to trigger Northstar's nuclear federal ERISA and hospital-network counter-strike!",
            "pressure_and_dilemma": "Race the certified verbatim DOI transcript straight across the Charles River to Evelyn Park by 1:00 PM while Northstar's attorneys sprint to federal-state court.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora's open-data variance check catches Ferrara's Page 118 slip instantaneously on the certified state transcript.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire enters the zero-PII -22% shift-work drop, 18% vendor bonus, and 81.2% Worcester/Lowell baseline strictly under Delgado's DOI lead.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "active_latent",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "The certified Page 118 state transcript is about to hand Evelyn Park the exact Bylaw 7 smoking gun she needed for 1:00 PM.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado fires her Chapter 176J Aggregate Denominator Rule decisively, freezing May 1 certification for every Northstar-scored Health Connector plan.",
                },
            ],
            "who_knows_what": {
                "npc_julian_ferrara": {
                    "knows": ["He just cited unpublished Chapter 4 Page 118 verbatim on a certified Massachusetts DOI transcript", "Martha Delgado froze May 1 certification for Northstar-scored plans", "Rachel's shift-work -22% drop and Worcester/Lowell 81.2% baseline gutted his $62M ER headline"],
                    "falsely_believes": ["His emergency ERISA injunction and 11.8% hospital-network rate-hike warning will force Beacon Hill to overrule Martha Delgado by Tuesday"],
                    "hides": ["White-hot professional humiliation realizing his own wounded actuarial ego just blew up Cambridge's double-blind wall"],
                    "must_not_know": ["How fast Dr. Evelyn Park is about to trigger a March 19 full editorial board open-review vote"],
                    "nested_tom": ["Ferrara believes his two Northstar-linked advisory editors will resign from New England University Press before Evelyn Park finishes her afternoon call"],
                },
                "npc_martha_delgado": {
                    "knows": ["Shift-worker refills dropped 22% with higher Q4 ER admissions under $65 copays while Northstar took 18% shared savings", "Worcester/Lowell voluntary reminders hit 81.2%", "Ferrara inadvertently cited confidential unpublished manuscript Page 118 on her certified tape", "She froze May 1 rate certification"],
                    "falsely_believes": ["Northstar must now answer strictly within her five-day Chapter 176J state administrative docket"],
                    "hides": ["Fierce unsentimental satisfaction nailing a backward denominator on certified state record"],
                    "must_not_know": ["That Northstar's outside attorneys are already filing an emergency Suffolk BLS ERISA preemption injunction and triggering a 3-hospital 11.8% rate-hike warning within two hours"],
                    "nested_tom": ["Delgado believes Claire Hargrove just proved how deadly Massachusetts transparency is when everyone stays inside their proper statutory lane"],
                },
            },
            "cause_and_effect": "Beat 206 overnight shift-work proof -> Because Claire, Rachel, and Nora shattered Ferrara's $62M claim with -22% shift-worker refill drops and 81.2% Worcester/Lowell voluntary baselines -> Ferrara loses his cool and cites unpublished manuscript Page 118 on certified state tape while Delgado freezes May 1 certification, launching both Cambridge's 1:10 PM showdown and Northstar's ERISA counter-strike.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_julian_ferrara",
                    "obvious_cliche_reaction": "Confesses loudly 'Yes, I was Referee B all along!' in a cartoon monologue.",
                    "original_chosen_reaction": "Furious over an insult to his actuarial math, snaps a razor-sharp technical counter-attack citing 'page one-hundred-eighteen' purely out of stung MIT intellectual pride—exposing the double-blind breach organically without melodrama.",
                    "new_light_reframe": "Makes the Page 118 reveal feel devastatingly earned and wholly true to a proud elite actuary.",
                    "voice_fingerprint_check": "Sharp technical indignation ('flawed elasticity formula straight off page one-hundred-eighteen', 'never even fixed the seasonal variance term').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Absolute stone stillness behind the wooden rail watching Miriam's exact Thursday night prediction come true to the syllable.",
                    "whole_life_pressure": "Two hours and fifty-five minutes to carry the certified verbatim Page 118 transcript straight across the Charles River to Evelyn Park's 1:00 PM Cambridge meeting.",
                    "sensory_perceptions": {"sight": "Ferrara's lead attorney grabbing his sleeve half a second too late as dead quiet grips the chamber", "hearing": "'Page one-hundred-eighteen' echoing clean across oak benches", "touch_and_kinesthetics": "Intact Bern slip resting flat in his wool coat beside his silent hands", "smell": "Polished oak and fresh court paper", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 204 Miriam telling Evelyn Park that a proud man cornered on 18% fees rarely watches every page number he quotes"],
                    "emotions": {"surface_emotion": "austere watchful stillness", "hidden_underlying_emotion": "sharp foreboding noticing Ferrara's litigation partners already sprinting for the elevators instead of arguing"},
                    "needs": ["Get Claire's certified verbatim transcript across to New England University Press by 1:10 PM"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_julian_ferrara",
                    "entity_type": "human",
                    "unconscious_effects": "Stung pride instantly hardening into icy strategic ruthlessness as his attorneys pull him into the hallway.",
                    "whole_life_pressure": "Authorizing Northstar's federal ERISA preemption motion and calling three Massachusetts hospital-network CEOs before 12:30 PM.",
                    "sensory_perceptions": {"sight": "Nora holding up her public preprint smiling coldly beside Delgado's stenographer", "hearing": "Delgado ordering a freeze on May 1 Health Connector certification", "touch_and_kinesthetics": "Attorney's grip sharp on his wool forearm", "smell": "Cold hallway terrazzo outside Causeway Street", "taste": "Dry bitter mouth"},
                    "triggered_memories": ["Swearing he would never let a regulatory hearing rattle him like an amateur"],
                    "emotions": {"surface_emotion": "icy controlled withdrawal", "hidden_underlying_emotion": "ferocious determination to blow up Delgado's state freeze under federal ERISA law before afternoon ends"},
                    "needs": ["File the emergency Suffolk BLS ERISA preemption injunction and release the three-hospital 11.8% rate-hike warning before 1:00 PM"],
                    "intentions": "Walk straight out to his counsel's waiting town car and trigger both federal preemption and hospital-network rate pressure immediately.",
                    "internal_monologue": "Sloppy, Julian, unforgivable slip on page one-eighteen. Fine, Cambridge Press can play whatever games it wants. File the ERISA preemption motion at Suffolk BLS right now and call all three hospital-network presidents.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause surging in pure sovereign triumph.",
                    "whole_life_pressure": "Waiting forty-five minutes by the stenographer's desk to grab the certified transcript and sprint to Cambridge.",
                    "sensory_perceptions": {"sight": "Ferrara's face turning pale stone the instant she lifted her page-number-free preprint", "hearing": "Delgado ordering the verbatim transcript certified within forty-five minutes", "touch_and_kinesthetics": "Preprint crisp in her lifted hand", "smell": "Oak benches and dry heat", "taste": "Clean air"},
                    "triggered_memories": ["Beat 14 stripping Lindqvist's metadata and Beat 118 watching Chen retract under Vogel"],
                    "emotions": {"surface_emotion": "razor victorious calm", "hidden_underlying_emotion": "fierce joy knowing Evelyn Park now has bulletproof proof for 1:00 PM"},
                    "needs": ["Deliver the certified Page 118 transcript straight onto Evelyn Park's mahogany desk by 1:10 PM"],
                    "intentions": "Collect the certified transcript with Claire and race straight across the Charles River to Cambridge.",
                    "internal_monologue": "Page one-hundred-eighteen on a certified Massachusetts state transcript. Wait until Press General Counsel reads that line at one o'clock.",
                },
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath blazing steady across her statutory bench.",
                    "whole_life_pressure": "Bracing for Beacon Hill and Insurance Commissioner blowback the minute Northstar's freeze hits the noon wire.",
                    "sensory_perceptions": {"sight": "Northstar's two litigation partners sprinting past the oak doors with open phones", "hearing": "The clean click of her gavel freezing May 1 certification", "touch_and_kinesthetics": "Section 6(b) warm beneath her resting hand", "smell": "Old wood and bitter coffee", "taste": "Dry espresso"},
                    "triggered_memories": ["Every carrier threat she outlasted over twenty-four years at Causeway Street"],
                    "emotions": {"surface_emotion": "granite bench authority", "hidden_underlying_emotion": "sharp veteran instinct knowing Northstar's sprinting lawyers mean an afternoon court ambush"},
                    "needs": ["Certify the verbatim transcript in 45 minutes and stand ready at her desk for Northstar's legal counter-strike"],
                    "intentions": "Sign the May 1 certification freeze immediately and keep Claire Hargrove on speed-dial if Suffolk BLS pings her docket.",
                    "internal_monologue": "Twenty-two percent refill drops, higher Q4 ER claims, an eighteen-percent vendor cut, AND a confidential book page slipped onto my tape. Still, look how fast his lawyers ran for the elevator. They are filing something ugly before two o'clock.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror braced hard inside her Cambridge conference room ten minutes ahead of Press General Counsel.",
                    "whole_life_pressure": "Press General Counsel already printed the rejection letter awaiting her 1:00 PM signature, while Claire's anti-SLAPP docket email just flashed onto her screen.",
                    "sensory_perceptions": {"sight": "Prof. Gert's Massachusetts anti-SLAPP public docket citation glowing beside Northstar's Monday 5:00 PM fax", "hearing": "Her phone buzzing with Claire Hargrove's two-word text: 'PAGE 118 CERTIFIED. COMING NOW.'", "touch_and_kinesthetics": "Horn-rimmed spectacles gripped tight in her hand", "smell": "Mahogany and cold March rain", "taste": "Dry tea"},
                    "triggered_memories": ["Miriam Hale telling her last night to hold the door open until noon today"],
                    "emotions": {"surface_emotion": "taut breathless alertness", "hidden_underlying_emotion": "fierce rare triumph realizing she is not signing Press Counsel's rejection letter today"},
                    "needs": ["Hold Press General Counsel in her conference room until Claire, Nora, Miriam, and Konrad walk through the door at 1:10 PM"],
                    "intentions": "Delay Press Counsel ten minutes and convene the full emergency editorial review the instant the certified Page 118 transcript lands on mahogany.",
                    "internal_monologue": "'Page 118 certified. Coming now.' Julian Ferrara actually cited unpublished page one-eighteen on a state hearing transcript. Press Counsel is tearing up that rejection letter right in front of me.",
                    "offscreen_activity": "Receives Claire Hargrove's alert and anti-SLAPP docket citation, holding Press General Counsel in her Cambridge conference room for 1:10 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s207},
        "player_handoff": {
            "active_dilemma": "Julian Ferrara's pride cracked under Rachel's -22% shift-worker refill cliff and Worcester/Lowell's 81.2% voluntary baseline, inadvertently citing unpublished Chapter 4 Page 118 on Martha Delgado's certified state transcript as Delgado froze May 1 certification — and Ferrara's attorneys sprinted straight for the elevators.",
            "prompt": "Carry the certified verbatim Page 118 state transcript across the Charles River to New England University Press's Cambridge conference room at 1:10 PM with Claire, Miriam, and Nora for Season 4 Act I's decisive cliffhanger.",
        },
    }))

    # =========================================================================
    # BEAT 208: Fri Mar 12, 2027 - 1:10 PM | New England University Press, Cambridge | "Page One-Eighteen"
    # SEASON 4 ACT I CLIFFHANGER (ALL 4 ACTIVE TRIGGERS CONVERGE + MARCH 16 ERISA/11.8% RATE CLIFF + MARCH 19 PRESS VOTE!)
    # =========================================================================
    p208 = (
        "Advancing two hours and fifty-five minutes straight from Causeway Street across the sunlit Charles River to "
        "1:10 PM Friday, March twelfth inside New England University Press's mahogany conference room in Cambridge, I "
        "lay my bound manuscript proofs cleanly beside my intact October 2028 Bern censure order (nineteen honest "
        "months still untouched, zero fee or consulting waiver sought) while Claire Hargrove places Chief Examiner "
        "Martha Delgado's freshly ribbon-certified verbatim Page One-Eighteen transcript and Prof. Gert's Suffolk "
        "anti-SLAPP docket straight in front of Dr. Evelyn Park as Miriam and Dr. Nora Lindholm look on. Watching "
        "Park fire Bylaw Seven decisively to reject Northstar's Monday ultimatum and call an emergency full editorial "
        "board open-review vote for next Friday, March nineteenth even as two Northstar-linked advisory editors resign "
        "on the wire, I go stone-still the exact instant Martha Delgado's urgent voice breaks live over Claire's phone "
        "from Boston with Northstar's federal ERISA preemption strike and a three-hospital eleven-point-eight-percent "
        "rate-hike standoff."
    )
    s208 = "\n".join([
        "INT. NEW ENGLAND UNIVERSITY PRESS CONFERENCE ROOM - AFTERNOON",
        "",
        "Sharp Friday sun hits Cambridge brick and dark mahogany. Dr. Evelyn Park holds Martha Delgado's ribbon-certified Page 118 transcript beside Prof. Gert's anti-SLAPP docket opposite Konrad, Miriam, Nora, and Claire as Claire's phone suddenly rings live from Causeway Street. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_blind_referee_conflict_mirror",
            trigger_id="trg_blind_referee_conflict_mirror",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Certified Page 118 state transcript proves Northstar breached double-blind confidentiality, driving Park to call a full March 19 Editorial Board Open-Review Vote",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_march_19_board_vote_notice",
            magnitude=75,
            changes={
                "ownership_possession": "npc_evelyn_park_entered_into_neup_board_docket",
                "spatial_location": "neup_cambridge_mahogany_table",
                "functional_or_digital_state": "northstar_monday_5pm_ultimatum_rejected_two_northstar_editors_resigned_full_editorial_board_open_review_vote_locked_for_friday_march_19",
            },
            cause="Dr. Evelyn Park rejects Northstar's Monday ultimatum and sets a binding March 19 full Editorial Board open-review vote",
        ),
        "",
        "DR. EVELYN PARK",
        "Read those nine certified words aloud once more, Mr. Lindner, because Press General Counsel just tore Northstar's Monday rejection notice cleanly in half! 'The exact flawed elasticity formula straight off page one-hundred-eighteen of Mr. Lindner's Chapter Four!' Coupled with Prof. Gert's Suffolk anti-SLAPP docket showing Northstar's own defamation firm lost fee-shifting sanctions two years ago, their litigation bluff just collapsed!",
        "Under Bylaw Seven, I formally REJECT Northstar's Monday five PM demand and strike Referee B's compromised ethics objection! Two of our Northstar-linked medical-policy advisory editors just resigned by email ten minutes ago calling this reckless, so hear the real price: I do NOT hold unilateral authority to print Chapters Three and Four alone anymore. I just convened an emergency full University Press Editorial Board Open-Review Vote in seven days, FRIDAY, MARCH NINETEENTH! You win that board cleanly in daylight, and On Social Gravity and Unrigged Choice publishes unredacted!",
        "",
        "Claire's phone flashes urgent red on the mahogany table. She taps speaker immediately; Chief Examiner Martha Delgado's voice cuts hard and urgent out of Boston. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_erisa_injunction_and_rate_warning",
            magnitude=100,
            changes={
                "ownership_possession": "northstar_actuarial_group_and_three_ma_hospital_networks_filed_suffolk_bls",
                "spatial_location": "suffolk_business_litigation_session_and_beacon_hill_wire",
                "functional_or_digital_state": "emergency_federal_erisa_preemption_injunction_freezing_delgado_section_6b_audit_until_tuesday_march_16_plus_joint_3_hospital_11_8_percent_midyear_rate_hike_warning",
            },
            cause="Northstar counters Delgado's May 1 freeze with an emergency Federal ERISA Preemption injunction and a 3-hospital 11.8% mid-year Health Connector rate-hike warning",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_actuarial_solvency_denominator_oath",
            trigger_id="trg_actuarial_solvency_denominator_oath",
            magnitude=75,
            changes={"activation_status": "active -> firing"},
            cause="Northstar's ERISA injunction and 11.8% hospital rate warning lock Delgado's Chapter 176J rule onto Tuesday March 16's emergency court clash",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "neup_cambridge",
                "emotional": "austere_watchful_stillness -> braced_electric_act_one_vigilance",
                "knowledge_gained": "two_season_4_act_ii_clocks_locked_tuesday_march_16_erisa_and_11_8_percent_rate_standoff_plus_friday_march_19_editorial_board_open_review_vote",
            },
            cause="Season 4 Act I closes on twin taut academic and federal-state regulatory clocks",
        ),
        "",
        "MARTHA DELGADO (OVER SPEAKER)",
        "Drop the Cambridge celebration right now, Claire! Julian Ferrara did NOT go home licking his wounds! Twenty minutes ago Northstar Actuarial Group filed an emergency Suffolk Business Litigation Session injunction invoking FEDERAL ERISA PREEMPTION! They claim half of Massachusetts's subsidized employer-bridge health plans sit under federal self-insured health statute OUTSIDE my state Chapter One-Seventy-Six-J authority, freezing my verification order until an emergency federal-state jurisdictional hearing TUESDAY, MARCH SIXTEENTH at nine-thirty AM!",
        "Worse still, read the Beacon Hill wire hitting the Governor's desk right this minute: Northstar's THREE LARGEST HOSPITAL-NETWORK PLAN PARTNERS just issued a joint public notice warning that if my May first freeze holds Tuesday, they file immediate ELEVEN-POINT-EIGHT-PERCENT mid-year Massachusetts Health Connector rate-increase amendments hitting three hundred eighty thousand working adults by June! Get back to State Street with Dr. Solis right now, Claire!",
        "",
        "MIRIAM",
        "Tuesday morning, March sixteenth in federal-state court against ERISA preemption and an eleven-point-eight-percent hospital rate-hike threat, AND Friday afternoon, March nineteenth before New England University Press's full editorial board for Chapters Three and Four! Nineteen months still intact on Bern, zero strings on anyone at this table, and both doors standing wide open in March daylight. Grab our coats, Konrad; Act Two starts right now.",
    ])
    beats.append((p208, {
        "turn_metadata": {
            "beat_id": 208,
            "scene_title": "Page One-Eighteen",
            "location_id": "loc_neup_cambridge",
            "in_world_timestamp": "2027-03-12T13:10:00Z",
            "in_world_day_label": "Friday, Mar 12, 2027 - 1:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from 2027-03-12T10:15:00Z to 2027-03-12T13:10:00Z (Fri Mar 12 early afternoon in Cambridge), closing Season 4 Act I (Chunk 15, Beat 208).",
            "why_cut_here": "Delivers Season 4 Act I's taut, grounded academic and regulatory cliffhanger: Evelyn Park uses the certified Page 118 state transcript and anti-SLAPP docket to defeat Northstar's Monday ultimatum and lock a March 19 full Editorial Board Open-Review Vote (at the real cost of two board resignations), immediately collided with Martha Delgado's urgent Boston wire reporting Northstar's Federal ERISA Preemption injunction (Tuesday March 16) and a three-hospital 11.8% Health Connector rate-hike threat!",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Evelyn Park needs an unassailable open-review case before her divided full Editorial Board on March 19; Martha Delgado and Claire need to defeat Federal ERISA Preemption and three hospital networks' 11.8% mid-year rate-hike threat on Tuesday March 16.",
                    "what_if_they_fail": "Federal ERISA Preemption strips Massachusetts's Chapter 176J audit authority, working adults face either hidden $65 copay traps or an 11.8% premium shock, and New England University Press votes down Chapters 3-4 on March 19.",
                    "why_now": "Twin hard deadlines locked live in Cambridge and Boston: Tuesday, March 16 (9:30 AM ERISA Hearing) and Friday, March 19 (Full Editorial Board Open-Review Vote).",
                },
                "value_charge_flip": "season4_act1_climax: certified_page_118_breakthrough -> twin_erisa_rate_hike_and_editorial_board_cliffhanger",
                "active_opposition_and_clock": "Tuesday, March 16 9:30 AM Suffolk BLS Federal ERISA Preemption Hearing + 3-Hospital 11.8% Rate-Hike Threat + Friday, March 19 Full NEUP Editorial Board Vote.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning the empirical and Bylaw 7 round only escalated both adversaries onto their true structural terrain: federal ERISA preemption coupled with real hospital-network rate-hike power in Boston, and a fractured full university-press board vote in Cambridge.",
            "pressure_and_dilemma": "All four active Season 4 triggers now lock simultaneously onto Chunk 16's twin seven-day clocks without one cheap shortcut or magical bailout.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora's open replication proof now heads straight into NEUP's March 19 full Editorial Board Open-Review Vote alongside Evelyn Park.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire heads straight back to State Street to back Martha Delgado against Northstar's Tuesday March 16 Federal ERISA Preemption injunction.",
                },
                {
                    "trigger_id": "trg_blind_referee_conflict_mirror",
                    "status": "firing",
                    "targets": ["npc_evelyn_park"],
                    "interaction_or_collision": "Park fires Bylaw 7 cleanly, rejecting Northstar's Monday ultimatum and locking Friday March 19's full Editorial Board vote after two Northstar-linked editors resign.",
                },
                {
                    "trigger_id": "trg_actuarial_solvency_denominator_oath",
                    "status": "firing",
                    "targets": ["npc_martha_delgado"],
                    "interaction_or_collision": "Delgado's Section 6(b) freeze collides straight into Northstar's Tuesday March 16 Federal ERISA Preemption motion and three hospital networks' 11.8% rate-hike warning.",
                },
            ],
            "who_knows_what": {
                "npc_evelyn_park": {
                    "knows": ["Julian Ferrara cited unpublished Chapter 4 Page 118 verbatim on a certified state transcript", "Northstar's defamation firm previously lost an anti-SLAPP fee motion", "Two Northstar-linked advisory editors just resigned", "Full Editorial Board Open-Review Vote is locked for Friday, March 19"],
                    "falsely_believes": ["Her March 19 editorial board vote is now insulated from Boston's health-insurance court clash"],
                    "hides": ["Fierce quiet pride realizing her twenty-year editorial spine held under fire"],
                    "must_not_know": ["How aggressively Northstar's hospital-network trustees sit on overlapping New England university boards ahead of March 19"],
                    "nested_tom": ["Park believes Konrad Lindner earned a fair open board vote without asking for a single favor across October 2028"],
                },
                "npc_martha_delgado": {
                    "knows": ["Northstar filed an emergency Suffolk BLS injunction invoking Federal ERISA Preemption freezing her Section 6(b) verification until Tuesday, March 16 at 9:30 AM", "Three major hospital networks threatened an 11.8% mid-year Health Connector rate hike"],
                    "falsely_believes": ["She must fight Federal ERISA Preemption solely with state DOI briefs before Tuesday"],
                    "hides": ["Grim battle-tested resolve refusing to cave to hospital-network rate-hike extortion"],
                    "must_not_know": ["Which exact statutory bridge separates state-subsidized Massachusetts Health Connector plans from self-insured federal ERISA plans"],
                    "nested_tom": ["Delgado believes Claire Hargrove and Rachel Solis are the exact sharp minds she wants backing her public-interest docket before Tuesday 9:30 AM"],
                },
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free across all 208 beats", "March 16 brings the Federal ERISA Preemption and 11.8% hospital rate-hike hearing in Boston", "March 19 brings the full NEUP Editorial Board Open-Review Vote in Cambridge", "Konrad's 19 remaining Bern months and all Season 1-3 scars stand cleanly intact"],
                    "falsely_believes": ["The two clocks run in clean sequence: Tuesday in Boston, then Friday in Cambridge"],
                    "hides": ["Clear, unshakeable adult resolve ready for Season 4 Act II beside Konrad"],
                    "must_not_know": ["What fresh counter-move Julian Ferrara and Beacon Hill hospital trustees will launch over the weekend"],
                    "nested_tom": ["Miriam believes Evelyn Park and Martha Delgado just became two of the strongest unbought allies this circle has ever faced"],
                },
            },
            "cause_and_effect": "Beat 207 Ferrara's Page 118 slip and Delgado's May 1 freeze -> Because Evelyn Park uses the certified transcript to defeat Northstar's Monday ultimatum and call a March 19 full Editorial Board vote right as Northstar counters Delgado with a Tuesday March 16 Federal ERISA Preemption injunction and a 3-hospital 11.8% rate-hike warning -> Season 4 Act I closes on twin taut institutional clocks priming Chunk 16.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_evelyn_park",
                    "obvious_cliche_reaction": "Declares Konrad's book instantly published on the spot with zero institutional fallout.",
                    "original_chosen_reaction": "Defeats Northstar's intimidation fax cleanly using the certified Page 118 transcript and anti-SLAPP docket, yet honestly confronts the real cost of two advisory-board resignations by taking Chapters 3-4 to a contested full Editorial Board Open-Review Vote on March 19.",
                    "new_light_reframe": "Keeps university-press governance 100% realistic while raising the stakes cleanly for Act II.",
                    "voice_fingerprint_check": "Crisp Cambridge acquisitions authority ('Press General Counsel just tore Northstar's Monday rejection notice cleanly in half!').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Razor-clear equilibrium standing at Beat 208 with every Season 1-3 scar honored, Miriam wholly trigger-free, and four active Season 4 institutional triggers aligned onto twin March clocks.",
                    "whole_life_pressure": "Packing clean notes to ride back across the Charles River with Miriam, Claire, and Nora as four intense days open toward Tuesday March 16.",
                    "sensory_perceptions": {"sight": "Ribbon-certified Page 118 transcript gleaming beside his intact Bern slip and closed Chapters 3-4 proofs", "hearing": "Martha Delgado's urgent voice snapping 'FEDERAL ERISA PREEMPTION' and 'ELEVEN-POINT-EIGHT PERCENT' across mahogany", "touch_and_kinesthetics": "Warm wool coat sleeve brushing Miriam's hand beside his", "smell": "Polished mahogany and crisp March air", "taste": "Clean afternoon air"},
                    "triggered_memories": ["Beat 160 Washington's Section 914 cliffhanger and Beat 144 Rotterdam's Article 14 encryption cliffhanger"],
                    "emotions": {"surface_emotion": "braced austere vigilance", "hidden_underlying_emotion": "deep quiet pride watching both Evelyn Park and Martha Delgado hold their institutional ground without a single rigged string"},
                    "needs": ["Step cleanly into Season 4 Act II honoring October 2028 to the millimeter"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_evelyn_park",
                    "entity_type": "human",
                    "unconscious_effects": "trg_blind_referee_conflict_mirror humming steady and unafraid ahead of Friday, March 19.",
                    "whole_life_pressure": "Drafting the formal full-board open-review packet over the weekend while two vacant medical-policy seats stir gossip across Cambridge.",
                    "sensory_perceptions": {"sight": "Claire's phone flashing bright red across mahogany as Boston's ERISA strike lands", "hearing": "Delgado warning of an 11.8% hospital-network rate-hike standoff", "touch_and_kinesthetics": "Certified Page 118 transcript firm under her palm", "smell": "Mahogany, paper, and faint tea", "taste": "Clean water"},
                    "triggered_memories": ["Standing firm in her first acquisitions battle twenty years ago"],
                    "emotions": {"surface_emotion": "steely unshaken resolve", "hidden_underlying_emotion": "sharp respect realizing how high the stakes in Boston truly run"},
                    "needs": ["Assemble an airtight full Editorial Board open-review docket for Friday, March 19"],
                    "intentions": "Send Konrad and Nora the exact formal open-review submission guidelines for March 19 before closing her suite.",
                    "internal_monologue": "Two advisory editors resigned, Northstar just hit Martha Delgado with federal ERISA preemption, and my full editorial board votes next Friday. Good thing we actually verified every decimal of Chapters Three and Four first.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule locking straight onto Tuesday, March 16's Suffolk BLS ERISA showdown.",
                    "whole_life_pressure": "Calling Sarah Alvarez and Daniel Kowalski on the ride back to State Street to audit ERISA's exact state-subsidized plan carve-out before Tuesday 9:30 AM.",
                    "sensory_perceptions": {"sight": "Rachel already texting State Street analysts off her phone screen", "hearing": "Delgado's gruff urgent demand to get back to State Street right now", "touch_and_kinesthetics": "Warm leather briefcase snapping shut cleanly", "smell": "March air blowing down the Cambridge stairwell", "taste": "Crisp espresso finish"},
                    "triggered_memories": ["Beat 140 fighting Adaptive's Suffolk stay and Washington preemption on the same morning"],
                    "emotions": {"surface_emotion": "razor courtroom combat readiness", "hidden_underlying_emotion": "fierce quiet glee realizing Julian Ferrara just had to pull his last federal shield out of the drawer"},
                    "needs": ["Reach State Street immediately and map the statutory wall between federal self-insured ERISA plans and state-subsidized Massachusetts Health Connector pools"],
                    "intentions": "Sprint back across the Charles River to back Martha Delgado ahead of Tuesday 9:30 AM.",
                    "internal_monologue": "Federal ERISA preemption AND an eleven-point-eight-percent hospital-network rate-hike threat by June. Julian Ferrara just showed his full hand. Let us see whether Massachusetts subsidized Connector pools actually sit under ERISA at all.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; luminous grounded steadiness stepping straight into Act II.",
                    "whole_life_pressure": "Expanding Worcester and Lowell's 81.2% consenting-adult voluntary refill benchmark to answer the three hospital networks' 11.8% rate-hike scare before Tuesday.",
                    "sensory_perceptions": {"sight": "Konrad's calm unruffled profile beside Evelyn Park's proud straight shoulders", "hearing": "Boston's two giant March deadlines locking cleanly into place", "touch_and_kinesthetics": "Wool coat warming smoothly around her shoulders", "smell": "Old Cambridge books and bright winter wind", "taste": "Clean air"},
                    "triggered_memories": ["Beat 192 lifting her dark Sumatran mug in sunlit Vermont snow saying 'Still choosing the room'"],
                    "emotions": {"surface_emotion": "bright unshakeable steadiness", "hidden_underlying_emotion": "deep quiet pride at how uncorrupted and fierce this circle remains"},
                    "needs": ["Cross back to Boston beside Konrad, Claire, and Nora and build Act II's Tuesday ERISA and Friday Board playbook"],
                    "intentions": "Step out into bright March wind together and open Season 4 Act II cleanly.",
                    "internal_monologue": "Tuesday March sixteenth against ERISA preemption and eleven-point-eight-percent hospital threats; Friday March nineteenth before New England University Press's full board. Both doors open in daylight. Let us go.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha_delgado",
                    "entity_type": "human",
                    "unconscious_effects": "trg_actuarial_solvency_denominator_oath blazing steady across her Causeway Street desk.",
                    "whole_life_pressure": "Governor's healthcare deputy calling every ten minutes over the three hospital networks' 11.8% mid-year rate-hike warning.",
                    "sensory_perceptions": {"sight": "Northstar's Suffolk BLS ERISA injunction notice resting beside the three-hospital press statement", "hearing": "Phones ringing non-stop down Causeway Street's twelfth-floor hall", "touch_and_kinesthetics": "Red pen underlined sharp beneath 'employer-bridge subsidized plans'", "smell": "Institutional paper and strong black coffee", "taste": "Bitter roast"},
                    "triggered_memories": ["Twenty-four years watching hospital lobbies test whether a new examiner blinks first"],
                    "emotions": {"surface_emotion": "flinty veteran calm", "hidden_underlying_emotion": "cold stubborn anger at hospital networks threatening working families with 11.8% hikes to protect an actuary's 18% fee"},
                    "needs": ["Prepare Massachusetts's opposition brief with DOI counsel and Claire's public-interest exhibits before Tuesday 9:30 AM"],
                    "intentions": "Hold her Causeway Street desk against Beacon Hill panic and wait for Claire Hargrove and Rachel Solis at 2:00 PM.",
                    "internal_monologue": "Three hospital networks threatening working families with eleven-point-eight-percent June hikes to save Julian Ferrara's eighteen-percent bonus. Tuesday morning at nine-thirty we see if ERISA actually swallows Massachusetts's own subsidized Connector pool.",
                    "offscreen_activity": "Coordinates Massachusetts DOI litigation counsel against Northstar's Suffolk BLS ERISA injunction and awaits Claire Hargrove and Rachel Solis at Causeway Street.",
                },
            ],
        },
        "screenplay_beat": {"script": s208},
        "player_handoff": {
            "active_dilemma": "Season 4 Act I Cliffhanger (Beat 208): Dr. Evelyn Park used Julian Ferrara's certified Page 118 DOI slip and Prof. Gert's anti-SLAPP docket to defeat Northstar's Monday ultimatum and lock an emergency full NEUP Editorial Board Open-Review Vote for Friday, March 19 (after 2 Northstar-linked editors resigned) — right as Northstar countered Martha Delgado's May 1 freeze with a Federal ERISA Preemption injunction (heard Tuesday, March 16 at 9:30 AM) and a joint 3-hospital 11.8% mid-year Massachusetts Health Connector rate-hike warning!",
            "prompt": "Enter Season 4 Act II (Chunk 16, Beat 209) racing twin clocks — Tuesday, March 16 (Federal ERISA Preemption & the 11.8% Hospital Rate-Hike Standoff) and Friday, March 19 (New England University Press Full Board Open-Review Vote on Chapters 3-4) — while strictly honoring your intact October 2028 Bern rail and keeping Miriam 100% trigger-free.",
        },
    }))

    return beats


def append_curated_season4_act1_qa(out_jsonl: Path) -> int:
    """Append high-signal Season 4 Act I (Beats 1-208 cross-season multi-hop & trigger-collision) QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season4_act1_referee_b_and_page_118_proof",
            "target_entity": "referee_b_alpha_m_to_page_118_beats_189_to_208",
            "evidence_beats": [14, 120, 189, 193, 194, 195, 197, 199, 204, 207, 208],
            "question": "Trace the complete multi-hop forensic chain linking anonymous Referee B's attempt to excise Chapters 3-4 of Konrad's monograph directly to Northstar Actuarial Group Chief Actuary Julian Ferrara across Beats 189-208.",
            "ground_truth": {
                "initial_ultimatum_and_alpha_m": "Following Beat 189's commercial-actuarial LaTeX macro clue, New England University Press Senior Acquisitions Editor Dr. Evelyn Park issued a 14-day ultimatum (Beat 193) to cut Chapters 3-4 citing Konrad's intact Oct 2028 Bern censure. At Beat 194, Dr. Nora Lindholm matched Referee B's non-standard symbol `alpha_m` ('adherence migration elasticity') on unpublished Chapter 4 page 118 to Julian Ferrara's 2025 Society of Actuaries working paper, while Miriam enforced epistemic restraint against naming Ferrara prematurely.",
                "bylaw_7_and_paid_board_conflict": "After Park slipped that two medical-policy advisory editors pressured Press Counsel (Beat 195), Konrad invoked Beat 14's Econometrica lesson and Beat 120's Bern scope strictly as an unpaid author (Beat 197), planting `trg_blind_referee_conflict_mirror` so Park independently verified Chapters 3-4 error-free via a retired MIT econometrician and issued a 72h Bylaw 7 Commercial Conflict Attestation. Referee B sent an unsigned refusal threatening three board resignations (Beat 199), and Park's accounting audit proved two of those medical-policy editors sit on Northstar's paid Clinical Behavioral Advisory Council chaired by Ferrara (Beat 204) even as Northstar's attorneys faxed Press Counsel a Monday 5:00 PM pre-litigation rejection demand.",
                "page_118_smoking_gun": "At Friday's 10:15 AM DOI Section 6(b) hearing (Beat 207), stung by Rachel Solis and Claire Hargrove's -22% shift-worker refill-drop proof, Ferrara snapped accusing Nora of lifting the elasticity formula off 'page one-hundred-eighteen of Mr. Lindner's Chapter Four' — a page number absent from Nora's public preprint and present exclusively in NEUP's confidential double-blind packet sent to Referee B. Paired with Prof. Gert's Suffolk anti-SLAPP docket showing Northstar's defamation firm previously lost fee sanctions (Beat 206), Park defeated the Monday ultimatum and convened a full NEUP Editorial Board Open-Review Vote for Friday, March 19 (Beat 208).",
            },
        },
        {
            "category": "season4_act1_northstar_ch176j_and_erisa_cliffhanger",
            "target_entity": "northstar_actuarial_ch176j_section_6b_beats_193_to_208",
            "evidence_beats": [169, 180, 187, 193, 196, 200, 201, 202, 203, 206, 207, 208],
            "question": "Explain how Claire Hargrove overcame her Chapter 176J jurisdictional ejection by DOI Chief Examiner Martha Delgado, how Rachel Solis and Miriam disproved Julian Ferrara's $62M ER-savings defense, and what twin Act I cliffhanger Northstar triggered at Beat 208.",
            "ground_truth": {
                "jurisdictional_pivot_and_section_6b": "At Beat 196, DOI Chief Examiner Martha Delgado brusquely ejected Claire's Utility Audit Board ('Wrong statute, wrong agency!') under Massachusetts General Laws Chapter 176J and HIPAA while Julian Ferrara claimed his Clinical Adherence Nudges for consenting working adults aged 25-64 saved $62M in avoided ER costs and prevented a 14% public premium hike. Using Tobias's strictly off-clock public Chapter 176J statute print (Beat 194), Rachel Solis uncovered from zero-PII public Health Connector filings that Ferrara's $62M baseline imported a 2024 salaried tech/finance cohort while subsidized copay collections spiked $29.4M in six months (6.8% aggregate variance, Beat 200). Prof. Gert pinpointed Chapter 176J Section 6(b) mandating aggregate zero-PII migration disclosure above 2.5% variance (Beat 201). Echoing Beat 169's Concord Clause, Claire formally surrendered Utility Board jurisdiction on the record (Beat 202), planting `trg_actuarial_solvency_denominator_oath` as Delgado ordered Ferrara to appear Friday.",
                "utilitarian_clash_and_shift_work_proof": "Contrasting himself against Beat 187's Thomas Vermeer, Ferrara openly defended the 16.8% non-response copay jump ($15 -> $65) as a $29.4M cross-subsidy keeping base premiums flat (Beat 203) until Rachel exposed Northstar's 18% shared-savings commercial bonus. Overnight (Beat 206), Rachel and Nora proved on wholly public zero-PII ZIP-and-shift tables that evening/overnight shift-working adults bumped to $65 copays dropped routine refills 22% and drove HIGHER Q4 ER admissions, while Miriam's Worcester/Lowell consenting-adult voluntary refill baseline achieved 81.2% completion with zero $65 penalty.",
                "act_one_cliffhanger": "After Delgado froze May 1 certification on certified record (Beat 207), Northstar filed an emergency Suffolk Business Litigation Session injunction invoking Federal ERISA Preemption over employer-bridge plans (hearing Tuesday, March 16 at 9:30 AM) while Northstar's three largest hospital-network partners warned Beacon Hill of immediate 11.8% mid-year Health Connector rate-hike amendments (Beat 208).",
            },
        },
        {
            "category": "season4_act1_trigger_registry_and_permanent_costs_beats_1_to_208",
            "target_entity": "four_active_triggers_and_zero_cheap_resets_beat_208",
            "evidence_beats": [1, 16, 55, 120, 180, 188, 193, 197, 199, 202, 207, 208],
            "question": "Verify all four active Season 4 conditional triggers at Beat 208, confirm Miriam Hale's trigger-free invariant, and audit every permanent Season 1-3 cost preserved intact across 208 beats.",
            "ground_truth": {
                "active_season4_triggers_at_beat_208": [
                    "trg_monograph_open_referee_clause (active, target: npc_nora, planted Beat 189) -> fired Beats 193, 194, 195, 199, 204, 206, 207, 208.",
                    "trg_health_tier_sunlight_rule (active, target: npc_claire_hargrove, planted Beat 189) -> fired Beats 193, 200, 201, 202, 203, 206, 207, 208 (blocked by Chapter 176J exception in Beat 196 until turf surrender in Beat 202).",
                    "trg_blind_referee_conflict_mirror (active, target: npc_evelyn_park, planted Beat 197, 168h timer) -> collided live with trg_monograph_open_referee_clause in Beats 199, 204, and 208.",
                    "trg_actuarial_solvency_denominator_oath (active, target: npc_martha_delgado, planted Beat 202, 120h timer) -> collided live with trg_health_tier_sunlight_rule and trg_monograph_open_referee_clause in Beats 207 and 208.",
                ],
                "active_miriam_triggers": [],
                "permanent_costs_preserved": "Konrad's Oct 2028 Bern censure (~19 months remaining as of March 2027) and permanent Alder Ridge campus ban remain 100% intact (strictly unpaid/unaffiliated author rail behind public benches and frosted glass); Miriam Hale (age 25) remains 100% trigger-free; Prof. Gert's Emeritus pension supplement remains permanently forfeited; Amherst's 2 deferred fellows remain deferred to Autumn 2027; Dr. Nora Lindholm teaches on her NDA-free Six-University Lectureship; Tobias Marsh honors Judge Morales's spotless First Circuit clerkship firewall; Claire & Rachel operate Massachusetts's expanded four-city Open Audit Board (Dorchester, Worcester, Springfield, Lowell) strictly outside minors and disabled populations.",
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
    needs_chunk_14 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 192:
            needs_chunk_14 = False
    if needs_chunk_14:
        print("=== Rebuilding Chunk 14 checkpoint idempotently (beat_count != 192) ===")
        import build_chunk_14
        build_chunk_14.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 192, f"Expected Chunk 14 checkpoint beat_count == 192, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_193_to_196()
        + build_beats_197_to_200()
        + build_beats_201_to_204()
        + build_beats_205_to_208()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 15, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 15 - Season 4 Act I: Referee B "
        f"& Northstar Actuarial (Beats 193-208): {engine.title} ==="
    )
    chunk15_visible_words = 0
    chunk15_dialogue_ratios: list[float] = []
    chunk15_true_dial_ratios: list[float] = []
    chunk15_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=193):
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
        chunk15_visible_words += clean_words
        chunk15_dialogue_ratios.append(d_ratio)
        chunk15_true_dial_ratios.append(true_d)
        chunk15_sc_total += sc_count

    assert engine.beat_count == 208, f"Expected 208 cumulative beats, got {engine.beat_count}"

    # Verify all 4 Season 4 triggers active and ZERO triggers on Miriam!
    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_monograph_open_referee_clause",
        "trg_health_tier_sunlight_rule",
        "trg_blind_referee_conflict_mirror",
        "trg_actuarial_solvency_denominator_oath",
    }, f"Unexpected active/suppressed triggers at Beat 208: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append ~140-word Season 4 Act I chronicle summary for Chunk 15 (Beats 193-208)
    engine.arc_summaries.append({
        "chunk_index": 15,
        "beat_range": "193-208",
        "time_span": (
            "2027-02-14T08:42:00Z -> 2027-03-12T13:10:00Z (26d 4h 28m including +22d 33m three-week jump to March 8 "
            "and +9h 20m / +9h 45m HBO fade-to-black skips across Montpelier, Cambridge, and Boston)"
        ),
        "summary": (
            "Season 4 Act I (Referee B & Northstar Actuarial): Three weeks post-Brussels honoring Konrad's intact "
            "Oct 2028 Bern censure (19 months left), campus ban, Gert's forfeited pension, Amherst's 2 deferred "
            "fellows, and trigger-free Miriam, Cambridge press editor Dr. Evelyn Park issues a 14-day ultimatum "
            "to cut Chapters 3-4 as Nora matches Referee B's alpha_m macro to Northstar Chief Actuary Julian "
            "Ferrara. At Boston DOI, Chief Examiner Martha Delgado ejects Claire's Utility Board under Chapter "
            "176J while Ferrara cites $62M ER savings and 14% premium hikes. Konrad's unpaid Bylaw 7 question "
            "plants trg_blind_referee_conflict_mirror on Park, colliding with Nora's preprint as Park uncovers "
            "two Northstar-paid editors amid a lawsuit threat. Surrendering utility turf via Gert's Section 6(b) "
            "and Rachel's $29.4M copay jump plants trg_actuarial_solvency_denominator_oath on Delgado. Overnight "
            "zero-PII tables prove -22% shift-worker refills vs. Worcester/Lowell's 81.2% baseline; Ferrara slips "
            "unpublished Page 118 on certified tape, locking Park's March 19 board vote as Northstar hits Delgado "
            "with a March 16 Federal ERISA injunction and 11.8% hospital rate-hike threat."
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
    import build_chunk_12
    import build_chunk_13
    import build_chunk_14
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    build_chunk_11.append_curated_season3_act1_qa(qa_path)
    build_chunk_12.append_curated_season3_act2_qa(qa_path)
    build_chunk_13.append_curated_season3_act3_qa(qa_path)
    build_chunk_14.append_curated_season3_finale_qa(qa_path)
    total_qa = append_curated_season4_act1_qa(qa_path)
    assert total_qa >= 640, f"Expected >= 640 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=16,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_16_handoff.md",
    )
    season4_act2_launchpad = """
---

## 3. Season 4 Act I Complete Ledger & Act II Launchpad (Entering Beat 209)

- **Cumulative Status:** **208 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-03-12T13:10:00Z`, 148 days across Seasons 1-3 + Season 4 Act I).
- **Season 4 Act I Breakthroughs & Act II Twin Cliffhanger Clocks:**
  1. **Cambridge Peer-Review Front (`Friday, March 19` Full NEUP Editorial Board Open-Review Vote):** After Dr. Nora Lindholm matched Referee B's `alpha_m` notation to Julian Ferrara's 2025 white paper and Dr. Evelyn Park uncovered two medical-policy advisory editors sitting on Northstar's paid Clinical Behavioral Advisory Council, Julian Ferrara lost composure at Friday's DOI hearing (Beat 207) and inadvertently cited unpublished manuscript **Page 118** on Massachusetts's certified verbatim transcript. Armed with that certified Page 118 transcript and Prof. Gert's Suffolk anti-SLAPP docket citation, Dr. Evelyn Park rejected Northstar's Monday 5:00 PM litigation ultimatum and locked a contested full University Press Editorial Board Open-Review Vote for **Friday, March 19** (after the two Northstar-linked advisory editors resigned on the spot).
  2. **Boston Actuarial / ERISA Front (`Tuesday, March 16, 9:30 AM` Suffolk BLS Emergency Hearing & 11.8% Rate-Hike Standoff):** Claire Hargrove formally surrendered Utility Board jurisdiction onto DOI Chief Examiner Martha Delgado's record using Prof. Gert's Chapter 176J Section 6(b) citation (6.8% aggregate variance vs. 2.5% statutory trigger) and Rachel Solis & Nora's wholly public zero-PII shift-work proof (-22% evening shift-worker refills driving HIGHER Q4 ER admissions vs. Worcester/Lowell's 81.2% consenting-adult voluntary baseline, plus Northstar's 18% commercial shared-savings fee). When Delgado froze May 1 Health Connector certification, Northstar countered immediately with an emergency **Suffolk Business Litigation Session Federal ERISA Preemption injunction** (heard **Tuesday, March 16 at 9:30 AM**) AND its three largest hospital-network plan partners threatened **immediate 11.8% mid-year Massachusetts Health Connector rate-increase amendments** hitting 380,000 working adults by June.
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  - **Konrad Lindner (`pc_konrad`):** October 2028 Swiss censure intact (**~19 months remaining**); permanent Alder Ridge campus ban honored; strictly unpaid/unaffiliated author rail across every room.
  - **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 208 beats.
  - **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement remains permanently forfeited.
  - **Amherst 2 Deferred Fellows:** Remain honestly deferred to Autumn 2027 on bridge stipends.
  - **Dr. Nora Lindholm (`npc_nora`, age 24):** Sovereign NDA-free Six-University Visiting Open-Econometrics Lecturer (>21,000 downloads).
  - **Tobias Marsh (`npc_tobias`, age 26):** Spotless First Circuit appellate clerkship firewall under Judge Morales (strictly off-clock public statute/docket only).
  - **Consenting Adults Only:** Zero minors, zero disabled characters anywhere in Season 4 (health-plan cohorts strictly consenting working adults aged 25-64).
- **4 Active Season 4 Conditional Triggers (ZERO on Miriam!):**
  - `trg_monograph_open_referee_clause` (`active`, target: `npc_nora`)
  - `trg_health_tier_sunlight_rule` (`active`, target: `npc_claire_hargrove`)
  - `trg_blind_referee_conflict_mirror` (`active`, target: `npc_evelyn_park`, 168h clock -> March 19 Board Vote)
  - `trg_actuarial_solvency_denominator_oath` (`active`, target: `npc_martha_delgado`, 120h clock -> March 16 ERISA Clash)
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season4_act2_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_15_beats": 16,
        "chunk_15_visible_words": chunk15_visible_words,
        "chunk_15_avg_dialogue_ratio": round(sum(chunk15_dialogue_ratios) / len(chunk15_dialogue_ratios), 3),
        "chunk_15_avg_true_dialogue_ratio": round(sum(chunk15_true_dial_ratios) / len(chunk15_true_dial_ratios), 3),
        "chunk_15_inline_state_changes": chunk15_sc_total,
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
        "arc_summary_chunk15_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_15.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_16_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 15 (SEASON 4 ACT I) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
