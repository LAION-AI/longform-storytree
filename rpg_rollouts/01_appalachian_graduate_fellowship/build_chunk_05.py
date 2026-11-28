"""Build, validate, fold, and export Chunk 5 (Beats 41-52) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 4 checkpoint (beat_count == 40), rebuilding Chunk 4 first
if world_state.json is absent or not at beat 40.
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


def build_beats_41_to_44() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 41-44."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 41: Wed Oct 21, 2026 - 9:40 AM | Seminar Library | "Two Hours to Noon"
    # =========================================================================
    p41 = (
        "Advancing twenty-five minutes to 9:40 AM inside the seminar library with two hours and twenty minutes left "
        "before Walter Penn revokes my campus keycard, I drop every trace of Zurich choreography and lay out an "
        "open-ground division of labor across the oak table: Prof. Gert and Tobias immediately file Emergency Charter "
        "Section Nine's independent peer-audit petition before lunch, Miriam and Nora pair Dr. Helene Keller's sealed "
        "Basel attestation with Miriam's Stowe cooperative consent timestamps for the American Anthropological Review "
        "Committee, and I surrender my badge cleanly at noon and rent an off-campus cedar cabin down Route 12 so Penn "
        "cannot accuse me of tampering with campus deliberations. Before we lock the schedule, I ask Nora to check "
        "whether Walter Penn's clerk already slipped any surprise trustee filings onto the faculty docket."
    )
    s41 = "\n".join([
        "INT. ALDER RIDGE SEMINAR LIBRARY - MORNING",
        "",
        "Pale Wednesday sunlight slants across the long oak table where Dr. Helene Keller's wax-stamped Basel envelope rests beside Tobias's open charter binder. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_seminar_library",
            magnitude=25,
            changes={
                "lighting": "pale_wednesday_morning_sun_across_oak_table",
                "atmosphere": "urgent_pre_noon_open_ground_war_council",
            },
            cause="All five convene in the seminar library with two hours and twenty minutes until Konrad's noon suspension",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "seminar_library",
                "emotional": "stark_devastated_clarity -> lucid_unshielded_resolve",
            },
            cause="Konrad commits to surrendering his badge cleanly and relocating off-campus to protect the seminar's audit standing",
        ),
        "",
        "TOBIAS",
        "Your off-campus move is the smartest concession on this table, Konrad. If you stay inside campus housing one minute past noon, Walter Penn turns a compliance audit into a trespass spectacle.",
        "I have the Section Nine open-peer-audit petition formatted right here under Subsection Four. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_section_9_petition",
            magnitude=50,
            changes={
                "ownership_possession": "npc_tobias_drafting_for_prof_gert_signature",
                "spatial_location": "seminar_library_central_table",
                "functional_or_digital_state": "formatted_section_9_subsection_4_open_peer_audit_petition",
            },
            cause="Tobias drafts the formal Section 9 Subsection 4 counter-petition before noon",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_tainted_instrument_rule",
            trigger_id="trg_tainted_instrument_rule",
            targets=["npc_tobias"],
            magnitude=25,
            changes={"activation_status": "firing", "intensity_level": "anchoring_section_9_petition_strictly_to_verifiable_minutes"},
            cause="Tobias applies The Tainted-Instrument Standard to keep the seminar audit petition strictly procedural",
        ),
        "Notice I am not asking the trustees to restore your visiting seat. Bern's censure is real, your noon suspension stands, and keeping the seminar independent means refusing to blur those two files.",
        "",
        "PROF. GERT",
        "Tobias is right, and I am signing Subsection Four before eleven. Twenty years of seminar minutes sit clean in my cabinet, and I will hand every ledger to an independent faculty reviewer myself.",
        "Miriam, take Basel's sealed attestation upstairs and cross-index every Stowe cooperative consent date before the noon post. Show the review committee that your first thirty interviews closed four months before Konrad ever crossed the Atlantic. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=25,
            changes={
                "location": "seminar_library",
                "emotional": "resolute_open_ground_stewardship -> focused_institutional_command",
            },
            cause="Prof. Gert commits to signing the Section 9 open-peer-audit petition before eleven",
        ),
        "",
        "MIRIAM",
        "Already mapped, Professor. My Stowe dairy cooperative signed open-ledger consent sheets in June, and every farmer on that list remembers I never hid a single research question.",
        "If Martin Lindqvist wants to compare voluntary rural reciprocity against Zurich's covert conditioning curves, let him sit across from my primary dates in full daylight. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "location": "seminar_library",
                "emotional": "fierce_unyielding_partnership -> sharp_methodological_command",
            },
            cause="Miriam prepares her June Stowe consent chronology alongside Keller's Basel attestation",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=25,
            changes={"activation_status": "firing", "intensity_level": "sharpened_on_contrasting_june_stowe_reciprocity_against_zurich"},
            cause="Miriam's empirical curiosity focuses cleanly on defeating Zurich's contamination claim with primary June dates",
        ),
        "",
        "Across the table, Nora taps her laptop trackpad once and angles the glowing faculty portal screen cleanly toward Prof. Gert. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "seminar_library",
                "emotional": "hardened_autonomous_solidarity -> sharp_stung_alarm",
                "knowledge_gained": "walter_penn_summoned_outside_compliance_examiner_dr_hannah_okafor_and_requested_friday_archive_probation_file",
            },
            cause="Nora discovers Penn's 9:28 AM trustee docket entry summoning Dr. Hannah Okafor and pulling Friday's archive probation record",
        ),
        "",
        "NORA",
        "Stop packing your triumphant little schedule and read the nine twenty-eight trustee docket update. Walter Penn did not wait for noon.",
        "He already retained an outside compliance examiner out of Boston, Dr. Hannah Okafor, landing tomorrow morning at nine sharp to chair the Section Nine receivership audit in person.",
        "Worse, look at Exhibit Request B at the bottom of Penn's memo: he pulled Friday's archive-clearance probation file on Tobias and me, and he requested every off-campus witness receipt touching Konrad's first forty-eight hours in Vermont. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "seminar_library",
                "emotional": "resolute_constitutional_grit -> sharp_guarded_vigilance",
                "knowledge_gained": "dr_hannah_okafor_arriving_thursday_9am_and_penn_pulled_archive_probation_file",
            },
            cause="Tobias realizes Penn is reopening Friday's archive probation record before an outside examiner",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "knowledge_gained": "dr_hannah_okafor_arriving_thursday_9am_and_penn_seeking_first_48_hour_witnesses",
            },
            cause="Konrad learns Penn hired Dr. Hannah Okafor and is excavating his first forty-eight hours on the hill",
        ),
        "",
        "MIRIAM",
        "First forty-eight hours? That means Thursday night in this room, the Montpelier coffee, and Friday's lounge wager. You have two hours until noon, Konrad, and Walter Penn is not auditing seminar budgets. He is coming after every word we spoke last week.",
    ])

    b41 = {
        "turn_metadata": {
            "beat_id": 41,
            "scene_title": "Two Hours to Noon",
            "location_id": "loc_seminar_library",
            "in_world_timestamp": "2026-10-21T09:40:00Z",
            "in_world_day_label": "Wednesday, Oct 21, 2026, 9:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "25 minutes",
            "calendar_check": "Advances monotonically +25m from 2026-10-21T09:15:00Z to 2026-10-21T09:40:00Z; all five gather inside the seminar library two hours and twenty minutes prior to Konrad's noon suspension.",
            "why_cut_here": "Cuts at the exact moment Nora uncovers Walter Penn's 9:28 AM trustee docket retaining outside compliance examiner Dr. Hannah Okafor and pulling both Friday's archive probation file and Konrad's first forty-eight hours in Vermont.",
            "dramaturgy_pulse": {
                "beat_function": "opening_situation",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and the fellows want a clean procedural defense locked before noon; Walter Penn wants outside examiner Dr. Hannah Okafor to convert Thursday's campus tricks into permanent receivership.",
                    "what_if_they_fail": "Penn reframes the entire cohort as compromised subjects, strips the seminar's charter, and taints Miriam's Stowe defense.",
                    "why_now": "Konrad's badge expires in 2h 20m and Dr. Hannah Okafor lands from Boston in less than 24 hours.",
                },
                "value_charge_flip": "tactical_readiness: organized_open_ground -> blindsided_by_outside_examiner_scope",
                "active_opposition_and_clock": "2h 20m to Konrad's noon keycard surrender; 23h 20m until Dr. Hannah Okafor convenes Thursday's 9:00 AM receivership inquiry.",
                "someone_behaves_badly": "Nora slices through the group's hopeful schedule with biting irritation the second she sees her own archive probation file listed under Exhibit Request B.",
            },
            "core_problem": "The fellows assumed Section 9 would stay a narrow audit of Prof. Gert's seminar minutes, whereas Penn already expanded the inquiry to an outside examiner dredging up Beats 1 through 8.",
            "pressure_and_dilemma": "Opening every seminar record cleanly under Subsection 4 risks exposing Thursday and Friday's informal conditioning wagers right beside Konrad's Bern censure.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Drives Miriam to line up her June Stowe consent dates directly against Zurich's timeline while registering the danger to her own Thursday journal notes.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "firing",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Keeps Tobias firmly separating Konrad's earned noon suspension from the seminar's independent Section 9 petition even as his own probation file reappears on Penn's docket.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed in front of Prof. Gert, though seeing her archive probation file listed under Exhibit Request B puts sharp pressure on her old defensive pride.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Walter Penn retained outside compliance examiner Dr. Hannah Okafor from Boston for Thursday 9:00 AM",
                        "Penn requested Friday's archive probation file and off-campus receipts from Konrad's first forty-eight hours",
                        "Her June Stowe dairy cooperative consent dates predate Konrad's arrival by four months",
                    ],
                    "falsely_believes": [
                        "Her private leather field journal remains safely outside trustee document authority",
                    ],
                    "hides": [
                        "Her sudden cold worry about what October fifteenth's three suspect pages would look like in an adversarial examiner's hands",
                    ],
                    "must_not_know": [
                        "That Walter Penn already obtained the October 15 sales receipt from Briggs Coffee Roasters behind the Montpelier hardware store",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she will hide her early October journal notes to protect him",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Dr. Hannah Okafor is arriving Thursday at 9:00 AM from Boston",
                        "Exhibit Request B pulls her and Tobias's Friday archive-clearance probation file",
                    ],
                    "falsely_believes": [
                        "Penn is targeting the archive probation file solely to embarrass Prof. Gert rather than to paint Nora as Konrad's manipulated pawn",
                    ],
                    "hides": [
                        "Her stinging dread that her Friday double-tap wager in the lounge is about to become a public compliance exhibit",
                    ],
                    "must_not_know": [
                        "That Penn also obtained a corridor witness statement about the cork coaster and saucer tap",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she regrets signing onto Monday's hearing record",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Section 9 Subsection 4 permits an independent open peer audit before Saturday noon",
                        "Dr. Hannah Okafor arrives Thursday at 9:00 AM and Exhibit Request B names Friday's probation file",
                    ],
                    "falsely_believes": [
                        "Friday's campus archive probation remains strictly an internal college matter invisible to the Vermont Bar",
                    ],
                    "hides": [
                        "His sharp concern that dredging up his lent keycard could jeopardize his spring bar character clearance",
                    ],
                    "must_not_know": [
                        "That Walter Penn is preparing an ethics inquiry notice to Vermont Bar Character Counsel this very morning",
                    ],
                    "nested_tom": [
                        "Tobias believes Prof. Gert thinks Subsection Four alone stops Penn from digging into personal student files",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Walter Penn retained Dr. Hannah Okafor out of Boston for Thursday 9:00 AM",
                        "Exhibit Request B targets Friday's probation file and Konrad's first forty-eight hours",
                    ],
                    "falsely_believes": [
                        "His sealed 2019 ethics-board reprimand remains locked outside a Section 9 receivership audit",
                    ],
                    "hides": [
                        "His quiet fury that Penn bypassed the faculty senate to retain an outside compliance examiner overnight",
                    ],
                    "must_not_know": [
                        "That Penn intends to use the 2019 reprimand to suspend Gert as chair before Saturday",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks an outside Boston examiner will intimidate rural faculty into silence",
                    ],
                },
            },
            "cause_and_effect": "Konrad lays out an open-ground pre-noon strategy and asks Nora to audit the clerk's docket -> Because of that, Nora exposes Penn's 9:28 AM filing summoning Boston examiner Dr. Hannah Okafor and reopening both Friday's probation file and Konrad's first forty-eight hours in Vermont.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Promises dramatically to fight Konrad's suspension alongside the seminar audit.",
                    "original_chosen_reaction": "Draws a clean legal firewall leaving Konrad's noon suspension untouched so the seminar petition stays procedurally unassailable.",
                    "new_light_reframe": "Shows genuine legal maturity and honors The Tainted-Instrument Standard without fake heroics.",
                    "voice_fingerprint_check": "Procedural law-fellow precision ('Subsection Four', 'trespass spectacle', 'blur those two files').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Panics and threatens to quit the defense now that her probation file is pulled.",
                    "original_chosen_reaction": "Cuts off their neat timeline with dry barbed realism and reads Exhibit Request B aloud straight off the portal screen.",
                    "new_light_reframe": "Turns Nora into the room's unsentimental early-warning radar while seeding her pride pressure.",
                    "voice_fingerprint_check": "Acidic econometric briskness ('triumphant little schedule', 'Exhibit Request B').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear unsentimental acceptance of his noon exile colliding with sudden alert focus on Penn excavating Beat 1's Montpelier coffee and Beat 2's parlor wager.",
                    "whole_life_pressure": "Must clear two crates of books out of the guest cottage and confirm the Route 12 cabin key before noon.",
                    "sensory_perceptions": {
                        "sight": "Wax-stamped Basel cream envelope beside Tobias's tabbed charter binder; harsh white portal text glowing on Nora's angled laptop.",
                        "hearing": "Nora's clipped voice naming Dr. Hannah Okafor; Miriam's crisp quiet warning about last Thursday.",
                        "touch_and_kinesthetics": "Cool oak table rim under his palms; steady cold weight of the campus keycard still in his pocket.",
                        "smell": "Old cloth bindings, cool October dust, and faint ink.",
                        "taste": "Dry morning coffee.",
                    },
                    "triggered_memories": ["Standing behind the Montpelier hardware store on Thursday afternoon buying dark Sumatran whole bean because cleverness felt effortless."],
                    "emotions": {"surface_emotion": "composed open-ground focus", "hidden_underlying_emotion": "sharp sober reckoning that his earliest Beat 1 parlor tricks are coming home to collect"},
                    "needs": ["Surrender his keycard cleanly at noon without giving Penn a pretext", "Prepare for Dr. Hannah Okafor's Thursday morning scope"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "The Tainted-Instrument Standard locks his attention onto strict procedural discipline while suppressing panic over his own probation record.",
                    "whole_life_pressure": "His Vermont Bar character application packet is due to the registrar's certification desk next Friday.",
                    "sensory_perceptions": {
                        "sight": "Exhibit Request B highlighted in blue on Nora's laptop screen.",
                        "hearing": "Prof. Gert's dry resolve promising to sign Subsection Four before eleven.",
                        "touch_and_kinesthetics": "Stiff legal-pad corner digging lightly into his left forearm.",
                        "smell": "Fresh laser toner and warm dust from the library radiator.",
                        "taste": "Flat stale thermos coffee.",
                    },
                    "triggered_memories": ["Signing the archive return logbook late on Saturday morning under Prof. Gert's quiet gaze."],
                    "emotions": {"surface_emotion": "disciplined trial focus", "hidden_underlying_emotion": "tight guarded concern over how far Penn will stretch Friday's keycard file"},
                    "needs": ["Get Gert's signature on Subsection Four before eleven", "Verify what authority an outside examiner actually holds under Section 9"],
                    "intentions": "Print the final Subsection Four petition and review the charter rules governing outside examiners.",
                    "internal_monologue": "Penn did not hire an outside Boston compliance examiner just to read seminar attendance sheets. If he drags Friday's archive swipe back onto the table tomorrow, I need every charter limit memorized by tonight.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Unfinished Hypothesis Loop keeps her analytical clarity razor-bright even as she registers that her own October 15 journal notes sit squarely in Penn's crosshairs.",
                    "whole_life_pressure": "Needs to drive up to Stowe this afternoon to collect signed witness letters from two dairy-cooperative stewards.",
                    "sensory_perceptions": {
                        "sight": "Konrad's calm unblinking posture across the oak table; her leather satchel resting against her boot.",
                        "hearing": "Nora reading 'first forty-eight hours in Vermont' aloud.",
                        "touch_and_kinesthetics": "Warm brass clasp of her field journal pressed inside her satchel beside her ankle.",
                        "smell": "Old cedar bookshelves and cold autumn sunlight on glass.",
                        "taste": "Clean cold water.",
                    },
                    "triggered_memories": ["Snapping her brass journal clasp shut in this exact library six evenings ago when Konrad set two dark Sumatran coffees beside her wrist."],
                    "emotions": {"surface_emotion": "fierce clear alertness", "hidden_underlying_emotion": "uneasy recognition that Thursday night's playful duel just became institutional ammunition"},
                    "needs": ["Protect her Stowe fieldwork dates", "Decide how to handle her early October journal notes before Dr. Okafor asks"],
                    "intentions": "Walk downstairs with Konrad for his noon badge surrender before driving up to Stowe for cooperative affidavits.",
                    "internal_monologue": "Thursday night feels like a different lifetime, yet the ink is still sitting right inside my leather notebook. If Walter Penn drags that roast into a compliance hearing, we meet it with open dates, not panic.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator stays suppressed in Prof. Gert's presence, yet seeing her probation file singled out sparks sharp territorial bristle.",
                    "whole_life_pressure": "Needs to send revised appendices to a secondary economics journal by Friday after Econometrica's desk rejection.",
                    "sensory_perceptions": {
                        "sight": "Her own name referenced implicitly under Friday's archive-clearance probation docket.",
                        "hearing": "Miriam calmly laying out her June Stowe dates backed by Basel's wax seal.",
                        "touch_and_kinesthetics": "Cold aluminum edge of her laptop resting against her wrists.",
                        "smell": "Paper, wool, and faint cold draft from the hall.",
                        "taste": "Sharp black tea.",
                    },
                    "triggered_memories": ["Sliding Tobias's plastic archive card beneath a damp cork coaster right as Prof. Gert walked into the lounge."],
                    "emotions": {"surface_emotion": "barbed unsentimental realism", "hidden_underlying_emotion": "stinging humiliation at the prospect of an outside auditor reading her Friday blunder aloud"},
                    "needs": ["Find out who tipped Penn off about the first forty-eight hours", "Keep her econometric credibility unstained"],
                    "intentions": "Audit the faculty portal metadata to see when Penn drafted Exhibit Request B.",
                    "internal_monologue": "Miriam gets a wax-stamped Basel attestation and I get Exhibit Request B dredging up a cork coaster in the graduate lounge. Fine. Let us see who actually fed Walter Penn that timeline.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep scholarly pride colliding with sudden awareness that Penn is playing for permanent trustee control over the seminar.",
                    "whole_life_pressure": "Promised his wife Ruth he would pick up her prescription in Montpelier by five.",
                    "sensory_perceptions": {
                        "sight": "The heavy red wax seal of Basel sitting beside his old black fountain pen.",
                        "hearing": "Dr. Hannah Okafor's name landing hard across the quiet library.",
                        "touch_and_kinesthetics": "Rough tweed sleeve resting on smooth oak.",
                        "smell": "Dry parchment and faint peppermint.",
                        "taste": "Mild dry tea.",
                    },
                    "triggered_memories": ["Hearing Hannah Okafor deliver a famously ruthless accreditation keynote in Boston four years ago."],
                    "emotions": {"surface_emotion": "steady patrician resolve", "hidden_underlying_emotion": "grave respect for how formidable an examiner Dr. Okafor actually is"},
                    "needs": ["Sign Subsection Four before eleven", "Prepare every seminar minute for genuine outside scrutiny"],
                    "intentions": "Sign Tobias's petition immediately and escort Konrad calmly to the clerk's desk before noon.",
                    "internal_monologue": "Hannah Okafor is no corporate yes-woman, which cuts both ways. If Penn gave her real smoke from last Thursday, she will not blink before tearing up my seminar charter.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Institutional risk-aversion sharpening into decisive preemptive offense before faculty sentiment can solidify.",
                    "whole_life_pressure": "Three university trustees have already texted twice this morning asking whether the Swiss story reached the regional press.",
                    "sensory_perceptions": {
                        "sight": "Scanned Montpelier coffee receipt and clerk statement drying neatly beside his red-tabbed Section 9 folio.",
                        "hearing": "Clerk's printer humming softly outside the administration office.",
                        "touch_and_kinesthetics": "Crisp stiff cotton letterhead between his fingers.",
                        "smell": "Fresh toner and cold espresso.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Closing a messy faculty-oversight dispute in 2021 by moving faster than the faculty senate could convene."],
                    "emotions": {"surface_emotion": "polished executive poise", "hidden_underlying_emotion": "quiet cold determination to end Konrad's influence by noon sharp"},
                    "needs": ["Collect Konrad's badge at noon", "Serve Miriam's journal demand and transmit Tobias's bar advisory request simultaneously"],
                    "intentions": "Wait outside the clerk's window at 11:55 AM with two fresh compliance demands ready.",
                    "internal_monologue": "Gert thinks Subsection Four buys him time. Wait until noon when they see the Montpelier receipt and the bar inquiry letter.",
                    "offscreen_activity": "Walter Penn finalizes the Section 9 document demand for Miriam's field journal using an October 15 Montpelier coffee roaster receipt and transmits Tobias's archive-probation notice to Vermont Bar Ethics Counsel.",
                },
            ],
        },
        "screenplay_beat": {"script": s41},
        "player_handoff": {
            "active_dilemma": "Walter Penn has already retained formidable Boston compliance examiner Dr. Hannah Okafor for Thursday 9:00 AM and pulled both Friday's archive probation file and witnesses from your first forty-eight hours in Vermont.",
            "prompt": "Two hours and fifteen minutes later at 11:55 AM, when you walk down to the administration clerk's window to surrender your campus keycard beside Prof. Gert and Miriam, how do you face Walter Penn?",
        },
    }
    beats.append((p41, b41))

    # =========================================================================
    # BEAT 42: Wed Oct 21, 2026 - 11:55 AM | Admin Hallway | "The Noon Surrender"
    # =========================================================================
    p42 = (
        "After packing my guest-cottage books into my borrowed trunk and advancing two hours and fifteen minutes to "
        "11:55 AM in the administration hallway beside Prof. Gert and Miriam, I step calmly to the oak clerk's window "
        "where Walter Penn waits immaculate with his leather folio. Without protest, theatrical speeches, or a single "
        "cadence trick, I set my plastic campus keycard and brass cottage key squarely onto the return tray, keeping "
        "only the creased white index card Miriam inscribed on Saturday overlook tucked safely inside my wool coat "
        "pocket. I tell Penn plainly that my compliance with his noon order is complete and ask whether he has any "
        "lawful campus business left before I clear the ridge road."
    )
    s42 = "\n".join([
        "INT. ADMINISTRATION WING HALLWAY - DAY",
        "",
        "Five minutes to noon. Konrad sets his campus badge and cottage key into the oak clerk's tray, keeping the creased white index card flat inside his coat pocket. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_hallway",
            magnitude=25,
            changes={
                "lighting": "bright_cold_noon_sun_across_oak_clerks_counter",
                "atmosphere": "crisp_humiliating_suspension_handover_turned_ambush",
            },
            cause="Konrad surrenders his campus access five minutes ahead of Penn's noon deadline",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_suspension_order",
            magnitude=75,
            changes={
                "ownership_possession": "npc_walter_penn_logged_badge_and_key_surrendered",
                "spatial_location": "admin_hallway_clerks_return_tray",
                "functional_or_digital_state": "executed_at_1155_konrad_campus_access_and_cottage_residency_revoked",
            },
            cause="Konrad formally surrenders his campus keycard and cottage key at 11:55 AM",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_index_card",
            magnitude=25,
            changes={
                "spatial_location": "konrad_wool_coat_pocket_admin_hallway",
                "physical_condition": "creased_white_card_bearing_miriam_beat_16_inscription",
            },
            cause="Konrad keeps Miriam's Beat 3/16 inscribed index card in his coat pocket as he surrenders his badge",
        ),
        "",
        "Walter Penn signs the return slip and slides two blue compliance envelopes from his folio. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "emotional": "sharp_vigilant_assessment -> cool_surgical_escalation",
                "knowledge_gained": "konrad_surrendered_badge_without_incident_at_1155",
            },
            cause="Penn completes Konrad's suspension cleanly and immediately serves two fresh compliance demands",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_montpelier_receipt",
            magnitude=75,
            changes={
                "ownership_possession": "npc_walter_penn_displayed_inside_compliance_envelope",
                "spatial_location": "admin_hallway_oak_counter",
                "functional_or_digital_state": "october_15_briggs_coffee_roasters_receipt_and_clerk_statement_for_dark_sumatran_coarse_grind",
            },
            cause="Penn enters a Beat 1 Montpelier coffee receipt and clerk statement proving Konrad bought Miriam's undisclosed roast on October 15",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_journal_demand",
            magnitude=75,
            changes={
                "ownership_possession": "npc_walter_penn_served_to_npc_miriam_and_npc_prof_gert",
                "spatial_location": "admin_hallway_oak_counter",
                "functional_or_digital_state": "section_9_production_demand_for_miriam_october_15_to_20_field_journal_pages",
            },
            cause="Penn serves a formal Section 9 production notice demanding Miriam's field journal ahead of Dr. Okafor's arrival",
        ),
        "",
        "WALTER PENN",
        "Prompt, polite, and entirely clean, Mr. Lindner. Your visitor notice for tomorrow morning's nine o'clock compliance hearing is clipped to your yellow copy; beyond that hearing room, campus security treats your presence on the hill as trespass.",
        "Since Professor Gert and Ms. Hale are standing right beside you, I will save my clerk a walk. First, Ms. Hale: a formal Section Nine production demand for your leather field journal, covering October fifteenth through yesterday.",
        "Attached on page two is a dated sales receipt and clerk statement from Briggs Coffee Roasters behind the Montpelier hardware store, timestamped four-ten Thursday afternoon: whole-bean dark Sumatran, coarse grind, purchased by Mr. Lindner three hours before he approached your library table.",
        "",
        "Miriam lifts the blue envelope steadily and scans the Montpelier store header. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "admin_hallway",
                "emotional": "sharp_methodological_command -> cold_electrified_clarity",
                "knowledge_gained": "penn_obtained_october_15_briggs_coffee_roasters_receipt_and_demanded_her_field_journal",
            },
            cause="Miriam sees Penn weaponize Beat 1's Montpelier roast to subpoena her private field journal",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "spiked_by_how_penn_located_a_small_montpelier_roaster_receipt_so_fast"},
            cause="Miriam's sharp analytical drive immediately locks onto who could possibly have known about Briggs Coffee Roasters",
        ),
        "",
        "MIRIAM",
        "Briggs Coffee Roasters behind the hardware store? There are four hundred people in Montpelier, Mr. Penn, and I never even wrote the roaster's street name into a single campus email.",
        "Tell me honestly before I read page three: did university counsel comb Montpelier credit-card terminals since nine o'clock this morning, or did somebody hand you that receipt already highlighted?",
        "",
        "PROF. GERT",
        "Hold on, Walter. Ms. Hale's field journal is private doctoral work, not a university administrative ledger. Section Nine covers seminar minutes, not a graduate fellow's personal notebooks, and you know perfectly well a trustee counsel cannot confiscate dissertation notes in a hallway.",
        "",
        "Penn sets the second blue envelope smoothly onto Prof. Gert's sleeve. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "emotional": "focused_institutional_command -> stark_cold_fury",
                "knowledge_gained": "penn_referred_tobias_archive_probation_file_to_vermont_bar_ethics_counsel",
            },
            cause="Gert receives notice that Penn sent Tobias's Friday archive probation file to Vermont Bar Ethics Counsel",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "admin_hallway",
                "knowledge_gained": "penn_holds_oct_15_montpelier_coffee_receipt_demanded_miriam_journal_and_referred_tobias_to_vermont_bar",
            },
            cause="Konrad sees Penn strike simultaneously at Miriam's journal and Tobias's Vermont Bar clearance at noon",
        ),
        "",
        "WALTER PENN",
        "Dr. Hannah Okafor will rule on scope tomorrow at nine, Professor. And since your law fellow Mr. Marsh intends to represent a federally censured visiting scholar while sitting under written archive-clearance probation, I transmitted his Friday probation file to Vermont Bar Ethics Counsel at ten-thirty for a conflict advisory.",
        "Have a quiet drive down Route Twelve, Mr. Lindner. Twelve o'clock sharp.",
        "",
        "MIRIAM",
        "You went after Tobias's law license over a returned keycard? Keep smiling, Mr. Penn. We will see how clean that Montpelier receipt looks tomorrow at nine.",
    ])

    b42 = {
        "turn_metadata": {
            "beat_id": 42,
            "scene_title": "The Noon Surrender",
            "location_id": "loc_admin_hallway",
            "in_world_timestamp": "2026-10-21T11:55:00Z",
            "in_world_day_label": "Wednesday, Oct 21, 2026, 11:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 15 minutes",
            "calendar_check": "Advances monotonically +2h 15m from 2026-10-21T09:40:00Z to 2026-10-21T11:55:00Z; Konrad completes his noon suspension handover at the administration clerk's counter.",
            "why_cut_here": "Cuts on the exact stroke of noon after Konrad surrenders his campus badge and Penn strikes back with two lethal blows: Beat 1's Montpelier coffee receipt demanding Miriam's field journal, and a Vermont Bar Ethics referral targeting Tobias's representation.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants a clean, dignified noon exit that protects the seminar; Walter Penn wants to sever Tobias's legal shield and pry open Miriam's private field journal before Dr. Okafor lands.",
                    "what_if_they_fail": "Tobias gets barred from defending Konrad, and Miriam's Beat 1-2 journal anomalies land on Dr. Okafor's desk tomorrow.",
                    "why_now": "Konrad's suspension takes effect at 12:00 PM sharp and Penn timed both filings for the exact handover.",
                },
                "value_charge_flip": "dignified_concession: clean_exit -> two_front_ambush_on_miriam_and_tobias",
                "active_opposition_and_clock": "Konrad barred from campus past 12:00 PM; Vermont Bar advisory imminent; Dr. Okafor's hearing in 21 hours.",
                "someone_behaves_badly": "Walter Penn weaponizes a student's internal archive probation letter straight into a Vermont Bar Character & Ethics referral with a cool bureaucratic smile.",
            },
            "core_problem": "Konrad's Beat 1 parlor stunt (buying Miriam's private dark Sumatran roast behind the Montpelier hardware store) has resurfaced forty-one beats later as hard documentary evidence in Penn's hands.",
            "pressure_and_dilemma": "Konrad must leave campus in five minutes without violating trespass rules, while Miriam catches the suspicious impossibility of Penn finding Briggs Coffee Roasters in two hours flat.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam's analytical rigor immediately catches the anomaly: Penn could not have located Briggs Coffee Roasters in two hours unless an external source handed it to him.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "active_latent",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Offscreen in the library, Tobias does not yet know Penn just triggered the exact Vermont Bar conflict-advisory pathway named in Exception #2.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Remains suppressed offscreen while Nora checks portal logs.",
                },
            ],
            "who_knows_what": {
                "npc_walter_penn": {
                    "knows": [
                        "Konrad surrendered his campus keycard and cottage key cleanly at 11:55 AM",
                        "He served the Section 9 demand for Miriam's journal backed by the Oct 15 Briggs Coffee Roasters receipt",
                        "He sent Tobias's Friday archive probation file to Vermont Bar Ethics Counsel at 10:30 AM",
                    ],
                    "falsely_believes": [
                        "Miriam and Nora have no technical way to trace how the Montpelier receipt reached his desk so quickly",
                    ],
                    "hides": [
                        "That Martin Lindqvist's American compliance counsel emailed him the Montpelier receipt and lounge lead before Bern's morning hearing even ended",
                    ],
                    "must_not_know": [
                        "That Konrad still carries Miriam's Beat 3/16 inscribed index card or how Nora tracks XML/email timestamps",
                    ],
                    "nested_tom": [
                        "Penn believes Miriam thinks university counsel simply hired a fast local investigator in Montpelier",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Penn possesses an October 15 sales receipt and clerk statement from Briggs Coffee Roasters behind the Montpelier hardware store",
                        "Penn served a Section 9 demand for her field journal (Oct 15 to Oct 20) and referred Tobias to Vermont Bar Ethics Counsel",
                    ],
                    "falsely_believes": [
                        "Maybe a fellow student gossiped about the coffee roast to Penn's clerk",
                    ],
                    "hides": [
                        "Her intense conviction that someone outside Alder Ridge fed Penn that Montpelier lead",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist's American counsel already transmitted the receipt to Penn six hours before Bern ruled",
                    ],
                    "nested_tom": [
                        "Miriam believes Walter Penn thinks she will panic and redact October fifteenth's pages overnight",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Konrad surrendered his badge cleanly at 11:55 AM",
                        "Penn demanded Miriam's journal and sent Tobias's probation file to Vermont Bar Ethics Counsel",
                    ],
                    "falsely_believes": [
                        "Dr. Okafor will automatically reject Penn's overreach into private student field notes",
                    ],
                    "hides": [
                        "His burning outrage at Penn targeting Tobias's future law license to win a campus receivership fight",
                    ],
                    "must_not_know": [
                        "That Penn also pulled Gert's sealed 2019 ethics-board reprimand into a separate trustee folder",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks Tobias will fold before dinner",
                    ],
                },
            },
            "cause_and_effect": "Konrad surrenders his campus badge and cottage key at 11:55 AM -> Because of that, Konrad is now legally barred from campus outside tomorrow's hearing, while Penn uses the handover to weaponize Beat 1's Montpelier coffee receipt against Miriam's journal and launch a Vermont Bar ethics advisory directly at Exception #2 of Tobias's bind.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_walter_penn",
                    "obvious_cliche_reaction": "Gloats villainously while security guards escort Konrad off campus.",
                    "original_chosen_reaction": "Signs the return receipt with smooth corporate courtesy and delivers two devastating, procedurally surgical filings before noon strikes.",
                    "new_light_reframe": "Makes Penn chillingly credible as a veteran university general counsel.",
                    "voice_fingerprint_check": "Dry corporate-counsel cadence ('save my clerk a walk', 'rule on scope tomorrow', 'twelve o'clock sharp').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Cries out that her diary is private and tries to shield Konrad angrily.",
                    "original_chosen_reaction": "Ignores the threat to her privacy for two seconds and goes straight for the forensic impossibility of Penn locating Briggs Coffee Roasters in two hours.",
                    "new_light_reframe": "Proves Miriam's ethnographic instincts stay lethal under pressure.",
                    "voice_fingerprint_check": "Sharp empirical skepticism ('four hundred people in Montpelier', 'already highlighted').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Cold, lucid recognition that the exact parlor move he opened Beat 1 with just became Penn's prime exhibit—and that Penn is now striking Miriam and Tobias because Konrad's own shield is already gone.",
                    "whole_life_pressure": "Borrowed station wagon waiting at the bottom of the drive with two crates of books and a 1:00 PM Route 12 cabin key pickup.",
                    "sensory_perceptions": {
                        "sight": "Blue compliance envelopes gleaming on waxed oak; his surrendered plastic badge sitting beside Penn's gold pen.",
                        "hearing": "Penn reading 'whole-bean dark Sumatran, coarse grind' flatly down the quiet corridor.",
                        "touch_and_kinesthetics": "Creased white index card resting flat against his ribs inside his coat pocket.",
                        "smell": "Floor wax, crisp paper, and cold draft from the portico doors.",
                        "taste": "Dry metallic stillness.",
                    },
                    "triggered_memories": ["Miriam snapping her brass journal clasp shut in Beat 1 and asking which insult to her privacy he was calling hospitality."],
                    "emotions": {"surface_emotion": "unblinking steady restraint", "hidden_underlying_emotion": "fierce protective anger seeing Penn aim straight at Tobias's bar license and Miriam's notebook"},
                    "needs": ["Clear campus cleanly before noon without giving Penn trespass grounds", "Meet Tobias and Nora off-campus tonight to counter the bar advisory and receipt trail"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp satisfaction watching a slick European scholar lose campus standing without raising his voice once.",
                    "whole_life_pressure": "Must brief the board chair by 1:00 PM on Dr. Okafor's hotel transfer from Burlington.",
                    "sensory_perceptions": {
                        "sight": "Miriam lifting the blue envelope cleanly without blinking; Gert's color rising slightly above his tweed collar.",
                        "hearing": "Miriam's sharp question about how he found Briggs Coffee Roasters so fast.",
                        "touch_and_kinesthetics": "Cool gold barrel of his fountain pen clipped cleanly to his breast pocket.",
                        "smell": "Cold oak polish and crisp linen paper.",
                        "taste": "Clean winter mint.",
                    },
                    "triggered_memories": ["A 2018 federal compliance audit where a single off-campus receipt unraveled a faculty chair's entire defense."],
                    "emotions": {"surface_emotion": "urbane administrative calm", "hidden_underlying_emotion": "brief sharp prick of caution noticing how quickly Miriam spotted the timing gap"},
                    "needs": ["Keep his external source completely off the hallway record", "Ensure Konrad exits campus grounds cleanly by 12:00 PM"],
                    "intentions": "Step back into his office once Konrad crosses the portico doors and await Vermont Bar Counsel's faxed advisory.",
                    "internal_monologue": "Miriam Hale is sharper than Lindqvist warned me. Good thing Okafor lands tomorrow morning before anybody on this hill finishes connecting the courier timestamps.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop fuses with sharp protective poise, locking directly onto the forensic trail behind the Montpelier receipt.",
                    "whole_life_pressure": "Her Subaru's check-engine light flickered on Monday and she still has a ninety-minute round trip to Stowe this afternoon.",
                    "sensory_perceptions": {
                        "sight": "Printed receipt copy bearing 'Briggs Coffee Roasters' and '4:10 PM Oct 15' beneath Penn's blue cover sheet.",
                        "hearing": "Penn smoothly announcing Tobias's Vermont Bar referral.",
                        "touch_and_kinesthetics": "Stiff paper corner sharp between her thumb and forefinger.",
                        "smell": "Cold hall varnish and Konrad's wool coat beside her.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Looking up at Konrad across two dark Sumatran cups six nights ago and wondering how he knew her roaster."],
                    "emotions": {"surface_emotion": "cold poised defiance", "hidden_underlying_emotion": "fierce determination not to let Penn scare her into sanitizing a single page of her own journal"},
                    "needs": ["Warn Tobias immediately about the Vermont Bar referral", "Drive to Stowe for her cooperative affidavits before dark"],
                    "intentions": "Walk Konrad to his car past the gate, then head straight back to warn Tobias before leaving for Stowe.",
                    "internal_monologue": "Briggs Coffee Roasters does not even have an online storefront. Somebody spent money and time tracking that roast down before Bern even finished speaking.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Old 2019 institutional scars flaring beneath his outward dignity as Penn goes after a graduate fellow's bar clearance.",
                    "whole_life_pressure": "Still has not called his wife Ruth about staying late through Saturday.",
                    "sensory_perceptions": {
                        "sight": "Konrad's surrendered plastic badge lying flat in the wooden tray.",
                        "hearing": "Penn naming Vermont Bar Ethics Counsel in the open hallway.",
                        "touch_and_kinesthetics": "Blue compliance paper slick against his tweed forearm.",
                        "smell": "Dry radiator heat and wool.",
                        "taste": "Bitter dry throat.",
                    },
                    "triggered_memories": ["Watching a university counsel intimidate a junior committee member in 2019 until Gert stepped in and took the reprimand himself."],
                    "emotions": {"surface_emotion": "clipped formal frost", "hidden_underlying_emotion": "cold mounting resolve to fight Penn without blinking"},
                    "needs": ["Get Tobias's Subsection Four petition stamped immediately", "Support Tobias against Penn's bar intimidation"],
                    "intentions": "Deliver the signed Subsection Four petition to the faculty senate clerk before 12:30 PM.",
                    "internal_monologue": "Going after a law fellow's bar certification over a returned keycard is gutter work, Walter. You just guaranteed I am not settling a single clause before Saturday.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "The Tainted-Instrument Standard driving methodical preparation of Subsection Four exhibits unaware of the bar referral flying toward him.",
                    "whole_life_pressure": "Skipping lunch to finish indexing the 2024-2026 seminar minutes.",
                    "sensory_perceptions": {
                        "sight": "Stacks of blue-bound seminar minutes spread across the library oak.",
                        "hearing": "Nora's rapid keystrokes across the table.",
                        "touch_and_kinesthetics": "Paper clips cold between his fingers.",
                        "smell": "Old photocopy paper.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Swearing his moot-court ethics pledge two semesters ago."],
                    "emotions": {"surface_emotion": "steady concentration", "hidden_underlying_emotion": "quiet pride in keeping the seminar record spotless"},
                    "needs": ["Finish indexing seminar minutes before Miriam leaves for Stowe"],
                    "intentions": "Wait for Prof. Gert and Miriam to return from the noon handover.",
                    "internal_monologue": "Two hours and we will have every seminar minute cross-tabbed for Okafor. Penn cannot touch a clean procedural ledger.",
                    "offscreen_activity": "Tobias indexes three years of Alder Ridge seminar minutes in the library alongside Nora while unaware that Penn's 10:30 AM referral just hit Vermont Bar Ethics Counsel.",
                },
            ],
        },
        "screenplay_beat": {"script": s42},
        "player_handoff": {
            "active_dilemma": "At 11:55 AM you surrendered your badge and cottage key cleanly, yet Walter Penn ambushed the handover with Beat 1's Montpelier coffee receipt demanding Miriam's field journal and a Vermont Bar Ethics referral aimed straight at Exception #2 of Tobias's bind.",
            "prompt": "Seven and a half hours later at 7:30 PM, settled off-campus inside your rented Route 12 cedar cabin in the autumn rain, how do you receive Tobias and Nora when they drive down from the ridge carrying Vermont Bar Counsel's reply?",
        },
    }
    beats.append((p42, b42))

    # =========================================================================
    # BEAT 43: Wed Oct 21, 2026 - 7:30 PM | Route 12 Cabin | "Off-Campus Ground"
    # =========================================================================
    p43 = (
        "Skipping ahead seven hours and thirty-five minutes to 7:30 PM as steady October rain drums on the roof of my "
        "rented cedar cabin off Route 12 near Montpelier, I unpack my last box of monographs beside a low hearth fire "
        "while Miriam finishes collecting cooperative affidavits up in Stowe. When Tobias and Nora step in out of the "
        "wet pines looking strained and sharp-edged, I pour three mugs of plain black tea without a single theatrical "
        "flourish or cue, invite Tobias to lay whatever Vermont Bar Ethics Counsel faxed him squarely onto the pine "
        "table, and tell Nora straight that I want her unvarnished read on how Penn pulled that Montpelier receipt "
        "before tomorrow's nine o'clock hearing."
    )
    s43 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Heavy rain needles dark pine boughs outside the narrow glass. A low woodstove throws steady amber over Konrad's unpacked book crates and three stoneware mugs on a scarred pine table. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "low_woodstove_amber_against_rainy_october_dark",
                "atmosphere": "cramped_off_campus_exile_facing_dual_trigger_collision",
                "access_security": "private_off_campus_rental_outside_university_jurisdiction",
            },
            cause="Konrad establishes his lawful off-campus base on Route 12 after surrendering campus housing at noon",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "route12_cabin",
            },
            cause="Konrad welcomes Tobias and Nora off-campus while Miriam collects Stowe affidavits",
        ),
        "",
        "Tobias shakes rainwater off his wool coat and drops a crisp faxed letterhead squarely beside Konrad's teacup. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_vermont_bar_advisory",
            magnitude=75,
            changes={
                "ownership_possession": "npc_tobias_placed_on_cabin_pine_table",
                "spatial_location": "route12_cabin_pine_table",
                "functional_or_digital_state": "vermont_bar_ethics_counsel_preliminary_conflict_advisory_barring_student_representation_of_censured_foreign_fellow",
            },
            cause="Vermont Bar Ethics Counsel faxes a preliminary conflict advisory in response to Walter Penn's 10:30 AM referral",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_tainted_instrument_rule",
            trigger_id="trg_tainted_instrument_rule",
            targets=["npc_tobias"],
            magnitude=75,
            changes={
                "activation_status": "suppressed",
                "intensity_level": "overridden_by_exception_2_vermont_bar_conflict_advisory",
            },
            cause="Vermont Bar Ethics Counsel's formal conflict advisory triggers Scope Exception #2 verbatim, overriding The Tainted-Instrument Standard",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=75,
            changes={
                "location": "route12_cabin",
                "emotional": "sharp_guarded_vigilance -> stark_bound_frustration",
                "knowledge_gained": "vermont_bar_issued_preliminary_conflict_advisory_against_representing_konrad_personally",
            },
            cause="Tobias receives Vermont Bar Counsel's formal conflict advisory threatening his bar character clearance",
        ),
        "",
        "TOBIAS",
        "Read paragraph two, Konrad. Vermont Bar Ethics Counsel did not even take four hours to answer Walter Penn.",
        "Because I am sitting under written campus archive probation and your file carries an active Swiss federal censure, bar counsel issued a formal conflict advisory warning me off representing you personally in any foreign-linked compliance matter.",
        "I told you Monday in the library where my line stood, and Walter Penn just landed a sledgehammer dead on it. Tomorrow at nine I can still argue Section Nine for Professor Gert's seminar, yet I cannot legally sit at your elbow as your counsel without risking my bar admission.",
        "",
        "Beside the woodstove, Nora does not sit down. She drops a printed clerk-portal digest onto the table next to Tobias's fax, her posture taut and bitingly sharp. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "route12_cabin",
                "emotional": "sharp_stung_alarm -> cold_stung_combative_pride",
                "knowledge_gained": "penn_brief_paints_nora_as_gullible_junior_fellow_steered_by_konrads_double_tap_wager_while_miriam_has_basel_backing",
            },
            cause="Seeing Penn's preliminary hearing memo frame her Beat 5-6 saucer wager as gullible susceptibility while Miriam holds Basel's seal re-ignites Nora's rival pride",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "activation_status": "suppressed -> active",
                "intensity_level": "reignited_by_penn_contrasting_miriam_basel_shield_with_noras_cork_coaster_probation",
            },
            cause="Penn's hearing brief elevating Miriam's Basel backing while painting Nora as a gullible subject re-activates Rival Prestige Escalator",
        ),
        "",
        "NORA",
        "Oh, do not feel special, Tobias. Read the clerk's witness abstract Penn uploaded for Dr. Okafor at five o'clock.",
        "Miriam gets three paragraphs about her distinguished Stowe fieldwork and Basel's wax-stamped foundation backing. Meanwhile Penn's summary calls me an impressionable junior economist steered into stealing a faculty keycard by Konrad's teacup double-tap, citing an unnamed lounge witness who watched me hide Tobias's badge under a cork coaster.",
        "An impressionable junior economist! Half that faculty could not pass my robustness proofs if you spotted them three months, and now Walter Penn wants to put me in front of a Boston compliance auditor like a hypnotized sophomore.",
        "",
        "TOBIAS",
        "Nora, slow down. Penn wrote that abstract specifically to bait you into losing your cool tomorrow morning. Did you find who fed him the Montpelier receipt or not?",
        "",
        "NORA",
        "Yes, I found a twelve-kilobyte PDF upload logged onto Penn's external counsel portal at two-forty this morning, six hours before Bern even finished ruling. The sender domain is stripped, yet the file creation header uses European ISO formatting.",
        "And do not tell me to slow down, Tobias. You are stepping off Konrad's defense to save your bar card, Miriam is up in Stowe polishing her noble rural reciprocity story, and somebody in this room still has to make Walter Penn bleed on the witness floor before Okafor signs his receivership order. Leave the lounge witness to me tomorrow morning.",
    ])

    b43 = {
        "turn_metadata": {
            "beat_id": 43,
            "scene_title": "Off-Campus Ground",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-21T19:30:00Z",
            "in_world_day_label": "Wednesday, Oct 21, 2026, 7:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 35 minutes",
            "calendar_check": "Advances monotonically +7h 35m from 2026-10-21T11:55:00Z to 2026-10-21T19:30:00Z; Konrad has relocated to his rented Route 12 cabin off-campus while Miriam works in Stowe and Tobias and Nora drive down through evening rain.",
            "why_cut_here": "Cuts on a brutal live dual-trigger collision: Vermont Bar Ethics Counsel's advisory overrides Exception #2 on Tobias's trg_tainted_instrument_rule, while Penn's condescending witness summary contrasting Miriam's Basel shield against Nora's cork-coaster wager re-activates Nora's suppressed trg_nora_proxy_pride right before tomorrow's 9:00 AM hearing.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants his remaining allies unified and disciplined before Dr. Okafor lands; Tobias wants to protect his bar admission while keeping the seminar alive; Nora wants to humiliate Penn's witness to erase being called 'impressionable'.",
                    "what_if_they_fail": "Konrad walks into Dr. Okafor's chamber unrepresented while Nora's re-ignited pride hands Walter Penn a live witness-tampering violation.",
                    "why_now": "Dr. Okafor convenes in less than fourteen hours and the Vermont Bar fax just landed.",
                },
                "value_charge_flip": "coalition_cohesion: united_open_ground -> fractured_by_bar_advisory_and_stung_pride",
                "active_opposition_and_clock": "13h 45m until Thursday's 9:15 AM compliance session; Vermont Bar conflict advisory active; Nora's pride newly re-ignited.",
                "someone_behaves_badly": "Nora lashes out bitterly at both Tobias's bar caution and Miriam's Stowe prestige, insisting she will handle Penn's lounge witness herself.",
            },
            "core_problem": "Penn's asymmetric framing cleanly breaks apart the fellows' united front: formal bar rules neutralize Tobias's bind on Konrad, while status humiliation re-ignites Nora's Beat 1–2 rival pride.",
            "pressure_and_dilemma": "Konrad cannot manipulate Nora's pride back into submission without betraying his open-ground vow, nor can he ask Tobias to risk his law career over Exception #2.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Offscreen in Stowe, Miriam collects dated cooperative witness letters while testing how an external actor could have found Briggs Coffee Roasters.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "blocked_by_exception",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "OVERRIDDEN BY EXCEPTION #2: Vermont Bar Ethics Counsel's formal conflict advisory directly blocks Tobias from representing Konrad personally, forcing Tobias to split his seminar role from Konrad's personal defense.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "RE-ACTIVATED (suppressed -> active): Seeing Penn elevate Miriam's Basel shield while dismissing Nora as a gullible sophomore lured by a cork-coaster trick reignites Rival Prestige Escalator and drives Nora toward an impulsive solo persuasion clash with Penn's witness.",
                },
            ],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": [
                        "Vermont Bar Ethics Counsel issued a formal conflict advisory warning him off representing Konrad personally",
                        "Nora traced a 2:40 AM European-formatted PDF upload onto Penn's external counsel portal six hours before Bern ruled",
                        "Penn's hearing abstract cites an unnamed lounge witness describing the saucer double-tap and cork coaster",
                    ],
                    "falsely_believes": [
                        "Nora is merely venting frustration and will stay safely inside formal hearing procedure tomorrow",
                    ],
                    "hides": [
                        "His genuine guilt at stepping off Konrad's elbow right before Dr. Okafor takes the chair",
                    ],
                    "must_not_know": [
                        "That Nora already plans to corner Penn's lounge witness informally during tomorrow's recess",
                    ],
                    "nested_tom": [
                        "Tobias believes Konrad thinks the bar advisory was an excuse to bail out",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Penn uploaded a witness abstract painting her as an impressionable junior fellow manipulated by Konrad's double-tap wager",
                        "An external European-formatted 12KB PDF landed on Penn's counsel portal at 2:40 AM Wednesday, six hours before Bern ruled",
                        "Vermont Bar Counsel warned Tobias off representing Konrad personally",
                    ],
                    "falsely_believes": [
                        "Her urge to outmaneuver Penn's lounge witness informally tomorrow is purely cool tactical initiative rather than stung pride",
                    ],
                    "hides": [
                        "How raw it feels seeing Miriam lauded with Basel's wax seal while her own name gets tied to a parlor trick",
                    ],
                    "must_not_know": [
                        "That corridor security cameras cover the administration stairwell outside the ethics chamber",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she cannot hold her own without Miriam or Konrad shielding her",
                    ],
                },
            },
            "cause_and_effect": "Walter Penn transmits Tobias's probation file to Vermont Bar Counsel and uploads a witness abstract framing Nora's Beat 5-6 cork-coaster wager as gullible compliance -> Because of that, Exception #2 overrides Tobias's bind while Nora's suppressed Rival Prestige Escalator reignites live, even as Nora uncovers Penn's 2:40 AM European PDF upload.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Tears up the Vermont Bar fax dramatically and swears loyalty forever.",
                    "original_chosen_reaction": "Lays the fax flat on the pine table, honors Exception #2 honestly to protect his bar admission, and holds strictly to defending Gert's seminar charter.",
                    "new_light_reframe": "Proves Exception #2 has real institutional teeth and keeps Tobias believable as an adult law fellow.",
                    "voice_fingerprint_check": "Direct courtroom candor ('landed a sledgehammer dead on it', 'sit at your elbow', 'risking my bar admission').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Calmly accepts Penn's insult and hands over her portal log like a dutiful sidekick.",
                    "original_chosen_reaction": "Delivers the brilliant 2:40 AM European PDF discovery AND simultaneously lets her re-ignited pride flash ugly against Tobias and Miriam alike.",
                    "new_light_reframe": "Turns Nora's re-activated trigger into genuine Act III friction rather than melodrama.",
                    "voice_fingerprint_check": "Razor-sharp quantitative pride ('robustness proofs', 'hypnotized sophomore', 'European ISO formatting').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant recognition of both live collisions: Tobias bound cleanly by Exception #2, and Nora's old rival pride flaring right back to life under Penn's insult.",
                    "whole_life_pressure": "Woodstove flue pulls damp smoke whenever the wind shifts off Route 12.",
                    "sensory_perceptions": {
                        "sight": "Vermont Bar crest at the top of Tobias's fax; Nora standing rigid beside the glowing woodstove door.",
                        "hearing": "Rain drumming steady on cedar shakes; Nora's sharp bitter crack about Miriam's noble story.",
                        "touch_and_kinesthetics": "Warm ceramic mug between his palms; faint damp chill near the cabin floor.",
                        "smell": "Woodsmoke, wet wool, and steep black tea.",
                        "taste": "Plain strong tea.",
                    },
                    "triggered_memories": ["Listening to Nora boast in the seminar library six nights ago that she never needed sentimental stories to win a room."],
                    "emotions": {"surface_emotion": "quiet steady realism", "hidden_underlying_emotion": "keen tactical focus on Nora's 2:40 AM European PDF lead paired with real worry over her flaring pride"},
                    "needs": ["Prepare to represent himself before Dr. Hannah Okafor tomorrow at nine", "Use Nora's 2:40 AM PDF timestamp to pivot Okafor's own auditing instincts onto Penn"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Exception #2 cleanly suppresses The Tainted-Instrument Standard on Konrad's personal file, leaving Tobias wrestling with genuine unconditioned loyalty vs. career survival.",
                    "whole_life_pressure": "His car wiper blade split halfway down the ridge road in the dark rain.",
                    "sensory_perceptions": {
                        "sight": "The crisp black bar-counsel seal resting beside Konrad's teacup.",
                        "hearing": "Nora snapping 'do not tell me to slow down' over the crackle of birch logs.",
                        "touch_and_kinesthetics": "Cold wet coat cuff heavy against his wrist.",
                        "smell": "Wet pine, stove ash, and warm tea.",
                        "taste": "Bitter fatigue.",
                    },
                    "triggered_memories": ["His father asking him last summer never to throw away three years of law school on someone else's reckless stunt."],
                    "emotions": {"surface_emotion": "stark formal candor", "hidden_underlying_emotion": "heavy reluctant disappointment at having to step back from Konrad's elbow"},
                    "needs": ["Keep his bar admission intact", "Make sure Nora does not blow up tomorrow's hearing"],
                    "intentions": "Finalize his Section 9 seminar brief tonight and formally close his personal Bern file with Konrad before the 72-hour mark.",
                    "internal_monologue": "Walter Penn knew the exact clause in Vermont's student-practice rules. I cannot throw my bar license onto a fire, yet leaving Konrad alone across from Hannah Okafor tomorrow feels rotten.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator fires sharply after days of suppression, disguising stung humiliation beneath cool strategic bravado.",
                    "whole_life_pressure": "Skipped dinner to scrape Penn's external portal timestamps before driving down Route 12.",
                    "sensory_perceptions": {
                        "sight": "Printed witness abstract naming 'cork coaster' and 'impressionable junior economist' on the pine table.",
                        "hearing": "Rain pounding the roof; Tobias telling her to slow down.",
                        "touch_and_kinesthetics": "Heat radiating off the cast-iron stove against her cold wool skirt.",
                        "smell": "Dry birch smoke and damp paper.",
                        "taste": "Sharp hunger and stale tea.",
                    },
                    "triggered_memories": ["Standing in the graduate lounge Friday night watching Prof. Gert eye Tobias's plastic card beneath her coaster."],
                    "emotions": {"surface_emotion": "barbed combative swagger", "hidden_underlying_emotion": "raw burning determination never to be written down as someone else's fooled student"},
                    "needs": ["Prove her superiority over Walter Penn's witness", "Trace the 2:40 AM European PDF sender cleanly"],
                    "intentions": "Identify Penn's unnamed lounge witness first thing Thursday morning and break their story before Okafor accepts it.",
                    "internal_monologue": "Impressionable junior economist. Miriam gets Basel's gold seal and Tobias gets to protect his bar card, while Penn hangs the cork coaster around my neck. Nobody writes me off as a gullible sophomore.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop keeps her sharp and methodical through her late evening drive back from Stowe.",
                    "whole_life_pressure": "Wipers scraping hard against wet October leaves along Route 100 in the dark.",
                    "sensory_perceptions": {
                        "sight": "Six signed dairy-cooperative consent affidavits strapped dry inside her passenger-seat satchel.",
                        "hearing": "Steady rain over the Subaru roof and low tire hum on blacktop.",
                        "touch_and_kinesthetics": "Cold leather steering wheel steady under both palms.",
                        "smell": "Wet wool, pine air, and damp cardboard.",
                        "taste": "Cold peppermint.",
                    },
                    "triggered_memories": ["Sitting in the Stowe creamery kitchen in June listening to farmers explain why they trusted plain language over surveys."],
                    "emotions": {"surface_emotion": "grounded fatigue", "hidden_underlying_emotion": "quiet fierce longing to see Konrad off-campus once the affidavits are locked in Gert's safe"},
                    "needs": ["Deliver the signed June affidavits to Prof. Gert tonight", "Prepare for Dr. Okafor's nine o'clock session"],
                    "intentions": "Drop the sealed Stowe affidavits with Prof. Gert and review her October 15 journal pages cleanly before morning.",
                    "internal_monologue": "Six signed affidavits confirming June dates, zero mention of Zurich. Tomorrow morning we see whether Hannah Okafor actually reads primary evidence.",
                    "offscreen_activity": "Miriam drives back from Stowe through the night rain carrying six freshly notarized cooperative affidavits confirming her June fieldwork dates.",
                },
            ],
        },
        "screenplay_beat": {"script": s43},
        "player_handoff": {
            "active_dilemma": "Vermont Bar Ethics Counsel just triggered Exception #2 overriding Tobias's personal defense bind, while Walter Penn's condescending witness summary re-activated Nora's rival pride right beside her discovery of Penn's 2:40 AM European PDF upload.",
            "prompt": "Fourteen hours later at 9:15 AM Thursday inside the ethics chamber, attending strictly on a visitor pass as outside compliance examiner Dr. Hannah Okafor opens the Section 9 receivership inquiry alongside Walter Penn, how do you meet Penn's Montpelier coffee and cork-coaster ambush?",
        },
    }
    beats.append((p43, b43))

    # =========================================================================
    # BEAT 44: Thu Oct 22, 2026 - 9:15 AM | Ethics Chamber | "The Examiner's Ledger"
    # =========================================================================
    p44 = (
        "Skipping ahead thirteen hours and forty-five minutes to Thursday morning at 9:15 AM inside the frost-bright "
        "ethics chamber, I take the single visitor chair set apart from the seminar table without legal counsel beside "
        "me as Boston compliance examiner Dr. Hannah Okafor convenes the Section Nine receivership inquiry across from "
        "Walter Penn, Prof. Gert, Miriam, Tobias, and Nora. After Penn enters the October fifteenth Montpelier coffee "
        "receipt and the lounge witness statement describing Nora's double-tap saucer and cork coaster to demand Miriam's "
        "field journal and a full-year receivership, I do not deny a single syllable of my own Beat One hubris or reach "
        "for any parlor cadence. Instead I appeal directly to Dr. Okafor's twenty-year accreditation standard: if an "
        "independent examiner accepts curated excerpts without auditing how university counsel obtained an off-campus "
        "Montpelier receipt via a two-forty AM European-formatted upload six hours before Bern even ruled, she is not "
        "running an inquiry, she is rubber-stamping Zurich's retaliation, and I challenge her to test every claim against "
        "primary unedited timestamps on both sides for the next forty-eight hours."
    )
    s44 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - MORNING",
        "",
        "Sharp Thursday sunlight cuts across the oak table. At its head sits Dr. Hannah Okafor, fifty-two, dark navy blazer crisp above two thick accreditation ledgers as Walter Penn shuts his red-tabbed binder. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "razor_bright_thursday_morning_sun_across_oak_table",
                "atmosphere": "high_stakes_section_9_compliance_inquiry_under_outside_examiner",
            },
            cause="Dr. Hannah Okafor convenes the formal Section 9 compliance inquiry with Konrad seated on a visitor pass",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "ethics_chamber_visitor_chair",
                "emotional": "quiet_steady_realism -> razor_unmasked_composure",
            },
            cause="Konrad owns his October 15 Montpelier roast openly without excuses and puts the 2:40 AM European upload directly to Dr. Okafor",
        ),
        "",
        "WALTER PENN",
        "You heard Mr. Lindner admit it on the record himself, Dr. Okafor. He bought Ms. Hale's undisclosed dark Sumatran roast behind the Montpelier hardware store on October fifteenth without her knowledge, and our lounge witness confirms Ms. Lindholm tapped her saucer twice before slipping Mr. Marsh's restricted archive card under a cork coaster twenty-five hours later.",
        "That is a textbook pattern of covert campus conditioning inside an unsupervised graduate seminar. University counsel asks you to compel Ms. Hale's complete October field journal today and recommend extending Section Nine receivership through spring.",
        "",
        "Dr. Hannah Okafor removes her glasses cleanly, sets them squarely atop Penn's Montpelier receipt copy, and fixes Penn with an unhurried, deeply unimpressed stare. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_hannah_okafor",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "age": 52,
                "role": "outside_compliance_examiner",
                "emotional": "cool_impartial_skepticism -> razor_triggered_auditor_scrutiny",
                "knowledge_gained": "konrad_admitted_oct_15_roast_and_alleged_240am_european_pdf_upload_reached_penn_before_bern_ruled",
            },
            cause="Konrad's plain admission paired with the 2:40 AM European upload timestamp activates Dr. Okafor's twenty-year accreditation rigor",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_charter_mirror",
            trigger_id="trg_open_charter_mirror",
            targets=["npc_hannah_okafor"],
            magnitude=75,
            changes={
                "name": "The Unredacted Methodology Rule",
                "activation_status": "active",
                "condition": "Whenever Dr. Hannah Okafor prepares to treat Walter Penn's receivership narrative as settled institutional fact within forty-eight hours, her twenty-year accreditation-auditor rigor compels her to test every witness claim against primary unedited timestamps, demanding equal scrutiny of university counsel's external witness solicitation and Zurich's AARC referral before signing any Section 9 receivership extension.",
                "exceptions": [
                    "Suspended immediately if Prof. Gert or any Alder Ridge fellow withholds, alters, or interferes with a witness or seminar minute during the audit",
                    "Overridden if the Board of Trustees votes by two-thirds majority to revoke her independent examiner mandate prior to Saturday noon",
                ],
                "hard_invariants": [
                    "Dr. Okafor remains 100 percent impartial, unsentimental, and fully willing to penalize Konrad or Alder Ridge for any genuine documented violation",
                    "Cannot be dissolved without Dr. Okafor signing her final compliance report aloud on the record",
                ],
                "intensity_driver": "fierce_accreditation_pride_refusing_to_rubber_stamp_curated_counsel_exhibits",
                "cooldown_or_timer_hours": 48.0,
            },
            cause="Konrad anchors Dr. Okafor's accreditation integrity directly onto auditing primary timestamps on both sides of the table without asking for leniency",
        ),
        "",
        "DR. HANNAH OKAFOR",
        "Sit back down, Walter. In twenty years of higher-education accreditation audits, I have never once signed a receivership extension off a curated clip packet, and I am not starting in Vermont.",
        "Mr. Lindner did not insult my intelligence by pretending he bought dark Sumatran coffee by accident. He also just put a concrete technical question on my ledger: did a European-formatted PDF containing that Montpelier receipt land on university counsel's portal at two-forty Wednesday morning, six hours before Bern entered its ruling?",
        "Because if Zurich's federally investigated office is ghostwriting your Section Nine witness binder, Walter, my report is going to look very different from the one your trustees ordered. Produce your complete portal receipt headers by tomorrow at one o'clock sharp.",
        "",
        "Penn stays immaculate, though two crisp vertical lines appear between his brows as he closes his fountain pen. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "cool_surgical_escalation -> cold_cornered_calculation",
            },
            cause="Dr. Okafor orders Penn to disclose his external portal headers by Friday 1:00 PM",
        ),
        "",
        "DR. HANNAH OKAFOR",
        "Do not exhale yet, however, seminar table. Equal scrutiny cuts both ways, and I do not hand out free passes to charming scholars either.",
        "Ms. Hale, your June Stowe cooperative affidavits look clean so far, yet your field journal contains contemporaneous October fifteenth and sixteenth notes directly addressing Mr. Lindner's campus behavior. Produce those exact methodological pages unredacted by four o'clock this afternoon, or I enter formal non-cooperation onto my report. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "cold_electrified_clarity -> taut_unblinking_reckoning",
                "knowledge_gained": "dr_okafor_ordered_unredacted_october_15_16_journal_pages_by_4pm_today",
            },
            cause="Dr. Okafor enforces impartial scrutiny by ordering Miriam to produce her unredacted October 15-16 journal pages by 4:00 PM",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "confronting_4pm_unredacted_october_15_16_journal_deadline"},
            cause="Okafor's 4:00 PM deadline forces Miriam to confront placing her earliest unvarnished anomaly notes directly into public evidence",
        ),
        "",
        "PROF. GERT",
        "Four o'clock is fair, Dr. Okafor, provided personal pages outside October fifteenth and sixteenth stay sealed. And thank you for holding university counsel to the same clock.",
        "",
        "NORA",
        "We have thirty minutes until morning interviews resume. If nobody minds, I am stepping into the hall for air before Mr. Penn's anonymous lounge witness forgets what color my saucer was.",
    ])

    b44 = {
        "turn_metadata": {
            "beat_id": 44,
            "scene_title": "The Examiner's Ledger",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-22T09:15:00Z",
            "in_world_day_label": "Thursday, Oct 22, 2026, 9:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "13 hours 45 minutes",
            "calendar_check": "Advances monotonically +13h 45m from 2026-10-21T19:30:00Z to 2026-10-22T09:15:00Z; Thursday morning compliance session convenes under Dr. Hannah Okafor.",
            "why_cut_here": "Cuts right after Konrad plants trg_open_charter_mirror on Dr. Hannah Okafor—forcing Penn to surrender his external portal headers by Friday 1:00 PM—yet Okafor's strict impartiality simultaneously hits Miriam with a 4:00 PM unredacted journal deadline while Nora slips into the hall hunting Penn's lounge witness.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Dr. Okafor to audit Penn's Zurich conduit equally; Penn wants Okafor to lock in spring receivership and seize Miriam's journal; Okafor wants unredacted primary truth from both sides.",
                    "what_if_they_fail": "Penn buries the 2:40 AM European conduit and seals the seminar's charter; if Miriam withholds her October 15-16 pages, Okafor logs non-cooperation.",
                    "why_now": "Opening session of the 72-hour receivership inquiry with only 50 hours left before Saturday noon.",
                },
                "value_charge_flip": "examiner_control: penn_owned_forum -> double_edged_impartial_sword",
                "active_opposition_and_clock": "4:00 PM today for Miriam's unredacted Oct 15-16 pages; Friday 1:00 PM for Penn's portal headers; Nora heading straight toward Penn's lounge witness in the hall.",
                "someone_behaves_badly": "Nora telegraphs a sharp, territorial exit straight toward Penn's corridor witness despite Tobias's warning the night before.",
            },
            "core_problem": "Earning a genuinely impartial examiner (Dr. Hannah Okafor) means Konrad wins scrutiny of Penn's Zurich conduit ONLY at the brutal price of exposing Miriam's real October 15-16 journal pages.",
            "pressure_and_dilemma": "Miriam now has less than seven hours to decide whether to hand over unredacted notes documenting Konrad's Beat 1-2 cadence tricks, knowing those exact pages will cement his permanent ban from Alder Ridge.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam's commitment to honest self-observation immediately locks onto the 4:00 PM deadline without letting her rationalize altering a single date.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "blocked_by_exception",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "Remains formally overridden on Konrad's personal file by Vermont Bar Ethics Counsel's advisory; 72-hour timer approaches completion at 12:10 PM today.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "suppressed_by_context",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "SCOPE EXCEPTION ACTIVE INSIDE CHAMBER ('Inactive during formal faculty evaluations'): Nora stays clipped and polite while Dr. Okafor holds the gavel, yet immediately steps into the corridor where the formal evaluation pause ends and her re-ignited pride can snap back live.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "NEWLY PLANTED (48h): Anchors Dr. Okafor's accreditation rigor to testing primary timestamps on both Penn's external portal and Miriam's October 15-16 journal equally.",
                },
            ],
            "who_knows_what": {
                "npc_hannah_okafor": {
                    "knows": [
                        "Konrad openly admitted purchasing Miriam's undisclosed dark Sumatran roast behind the Montpelier hardware store on Oct 15",
                        "Konrad alleged a 2:40 AM Wednesday European-formatted PDF reached Penn's counsel portal six hours before Bern ruled",
                        "Miriam's June Stowe cooperative affidavits appear clean on initial review, while her October 15-16 journal notes bear directly on campus events",
                    ],
                    "falsely_believes": [
                        "Walter Penn will comply cleanly with her Friday 1:00 PM portal-header production order rather than moving to revoke her mandate",
                    ],
                    "hides": [
                        "Her sharp private irritation at realizing Walter Penn tried to use her accreditation reputation to rubber-stamp an incomplete exhibit binder",
                    ],
                    "must_not_know": [
                        "That Walter Penn already drafted a contingency two-thirds trustee resolution to terminate her independent examiner mandate",
                    ],
                    "nested_tom": [
                        "Okafor believes Walter Penn thinks an outside Boston consultant will defer automatically to university general counsel",
                    ],
                },
                "npc_walter_penn": {
                    "knows": [
                        "Dr. Okafor ordered him to disclose his complete external portal headers by Friday at 1:00 PM",
                        "Dr. Okafor ordered Miriam to produce her unredacted October 15-16 journal pages by 4:00 PM today",
                    ],
                    "falsely_believes": [
                        "Nora's exit into the hallway is harmless venting rather than an opening to catch her on corridor camera",
                    ],
                    "hides": [
                        "His growing alarm that Nora already noticed the 2:40 AM European PDF timestamp on his external counsel portal",
                    ],
                    "must_not_know": [
                        "That Konrad is already prepared to let Miriam enter her unredacted October 15-16 pages at the cost of his own permanent campus ban",
                    ],
                    "nested_tom": [
                        "Penn believes Konrad thinks Miriam will refuse the 4:00 PM journal order to shield him",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Dr. Okafor demanded Penn's portal headers by Friday 1:00 PM",
                        "Dr. Okafor ordered her unredacted October 15-16 journal pages by 4:00 PM today",
                    ],
                    "falsely_believes": [
                        "Handing over October 15-16 might still leave room for Konrad to appeal his Alder Ridge suspension later",
                    ],
                    "hides": [
                        "Her quiet dread at seeing her Beat 1-2 margin notes about Konrad's Tuesday sugar-jar double-tap enter a permanent trustee dossier",
                    ],
                    "must_not_know": [
                        "That Nora is about to confront Penn's lounge witness in the camera-monitored stairwell during recess",
                    ],
                    "nested_tom": [
                        "Miriam believes Dr. Okafor thinks she is protecting Konrad's reputation over her own methodology",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Dr. Okafor forced Penn onto a Friday 1:00 PM header deadline using her 2:40 AM portal discovery",
                        "Penn's lounge witness is waiting outside the ethics chamber for the morning interview block",
                    ],
                    "falsely_believes": [
                        "Testing the lounge witness's memory in the hall during recess is fair informal cross-examination with zero procedural fallout",
                    ],
                    "hides": [
                        "Her sharp competitive rush at the thought of exposing Penn's witness on the stairwell before Okafor even calls them",
                    ],
                    "must_not_know": [
                        "That corridor security cameras record the administration landing and Penn will immediately weaponize any witness contact",
                    ],
                    "nested_tom": [
                        "Nora believes Tobias thinks she will wait obediently in the library during recess",
                    ],
                },
            },
            "cause_and_effect": "Konrad owns Beat 1's Montpelier roast openly and challenges Dr. Hannah Okafor with Nora's 2:40 AM European upload timestamp -> Because of that, trg_open_charter_mirror activates on Okafor, putting Penn on a Friday 1:00 PM header deadline while simultaneously imposing a brutal 4:00 PM unredacted journal order on Miriam.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_okafor",
                    "obvious_cliche_reaction": "Sides wholly with either Walter Penn as a corrupt bureaucrat or Konrad as a misunderstood hero.",
                    "original_chosen_reaction": "Slices cleanly through both sides at once: forces Penn onto a Friday 1:00 PM header order AND hits Miriam with a ruthless 4:00 PM unredacted journal deadline.",
                    "new_light_reframe": "Establishes Dr. Okafor immediately as a towering, genuinely fair, dangerous HBO antagonist-arbiter.",
                    "voice_fingerprint_check": "Crisp accreditation-auditor authority ('curated clip packet', 'ghostwriting your witness binder', 'equal scrutiny cuts both ways').",
                },
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Argues loudly with Penn in front of the examiner.",
                    "original_chosen_reaction": "Respects the formal session's scope exception cleanly, then drops one razor-edged line about getting air while walking straight toward the corridor witness.",
                    "new_light_reframe": "Demonstrates how scope exceptions actually govern human restraint and rebound.",
                    "voice_fingerprint_check": "Dry acidic poise ('forgets what color my saucer was').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp recognition that Dr. Okafor's impartiality is the only honest weapon left—even though it now puts Miriam's October 15-16 pages squarely on the chopping block.",
                    "whole_life_pressure": "Visitor pass pinned to his wool lapel expires at 12:30 PM unless renewed by Okafor's clerk.",
                    "sensory_perceptions": {
                        "sight": "Dr. Okafor's brass-rimmed glasses resting squarely atop the Briggs Coffee Roasters receipt; Nora slipping out the tall oak door.",
                        "hearing": "Okafor naming 4:00 PM for Miriam's journal and Friday 1:00 PM for Penn's headers.",
                        "touch_and_kinesthetics": "Hard wooden rail of the visitor chair behind his back.",
                        "smell": "Cold morning floor polish and crisp linen binders.",
                        "taste": "Plain cold air.",
                    },
                    "triggered_memories": ["Miriam asking him on Saturday overlook for work that belongs to the people doing it, with zero scaffolding holding up the ceiling."],
                    "emotions": {"surface_emotion": "composed alert steadiness", "hidden_underlying_emotion": "quiet cold readiness to absorb a permanent campus ban so Miriam never alters a word of her journal"},
                    "needs": ["Keep Nora from sabotaging Dr. Okafor's Exception #1", "Meet Miriam cleanly before the 4:00 PM journal deadline"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "The Unredacted Methodology Rule locks straight onto her twenty-year hatred of being handed pre-packaged institutional verdicts.",
                    "whole_life_pressure": "Booked a Saturday evening train back to Boston and hates wasted weekends on messy university politics.",
                    "sensory_perceptions": {
                        "sight": "Two faint crease lines tightening between Walter Penn's brows; Miriam holding her composure without flinching.",
                        "hearing": "Prof. Gert's dry gratitude as he requests a seal on personal pages.",
                        "touch_and_kinesthetics": "Heavy bound accreditation checklist solid under her palms.",
                        "smell": "Dry oak, fresh ink, and faint wool.",
                        "taste": "Clean black coffee.",
                    },
                    "triggered_memories": ["Refusing to sign a tainted accreditation summary at a Massachusetts college in 2017 after discovering general counsel withheld two witness memos."],
                    "emotions": {"surface_emotion": "glacial impartial authority", "hidden_underlying_emotion": "sharp intellectual respect for both Konrad's lack of whining and Miriam's spine"},
                    "needs": ["Obtain Penn's unedited portal headers by Friday 1:00 PM", "Inspect Miriam's unredacted October 15-16 notes at 4:00 PM"],
                    "intentions": "Conduct thirty-minute individual witness interviews starting with the graduate-lounge witness at 9:45 AM.",
                    "internal_monologue": "Walter Penn brought me up from Boston expecting a tidy stamp by Friday dinner. If Zurich sent him that Montpelier receipt six hours before Bern ruled, somebody is lying to my face, and I intend to find out who before Saturday noon.",
                },
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Sudden sharp defensive urgency seeing Dr. Okafor turn her lens straight onto his external counsel portal.",
                    "whole_life_pressure": "Board chair is expecting an update call at 11:00 AM confirming receivership stays locked.",
                    "sensory_perceptions": {
                        "sight": "Dr. Okafor laying her glasses directly across his Briggs Coffee Roasters exhibit.",
                        "hearing": "Konrad's flat voice naming 'two-forty Wednesday morning'.",
                        "touch_and_kinesthetics": "Cool gold pen cap clicking cleanly shut between his thumb and forefinger.",
                        "smell": "Fresh bond paper and cold oak.",
                        "taste": "Dry metallic tension.",
                    },
                    "triggered_memories": ["Pulling Prof. Gert's sealed 2019 reprimand from the trustee vault Tuesday night as an emergency fallback."],
                    "emotions": {"surface_emotion": "imperturbable executive polish", "hidden_underlying_emotion": "cold calculating readiness to deploy the 2019 file and monitor every fellow in the hall"},
                    "needs": ["Keep his Zurich-counsel headers from destroying his trustee majority", "Catch any fellow violating Exception #1 during recess"],
                    "intentions": "Check the corridor monitor feed during recess and brief the board chair at eleven.",
                    "internal_monologue": "Nora Lindholm traced the two-forty upload. Fine. If Okafor insists on playing crusader, I have Gert's 2019 file and three trustee signatures sitting in my briefcase.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop keeps her mind crystalline as she weighs the exact human price of handing over October 15-16 unredacted.",
                    "whole_life_pressure": "Slept only four hours after driving back from Stowe in the rain.",
                    "sensory_perceptions": {
                        "sight": "Konrad sitting alone in the visitor chair without leaning forward or signaling her once.",
                        "hearing": "Okafor's crisp four o'clock deadline.",
                        "touch_and_kinesthetics": "Leather satchel heavy against her shin beneath the oak table.",
                        "smell": "Cold sunlight on varnished wood.",
                        "taste": "Dry coffee.",
                    },
                    "triggered_memories": ["Writing 'three-beat pause and double-tap against the sugar jar' in black ink on October fifteenth."],
                    "emotions": {"surface_emotion": "steady scholarly poise", "hidden_underlying_emotion": "fierce aching clarity knowing her honest October 15 pages will seal Konrad's permanent exile from this hill"},
                    "needs": ["Speak with Konrad privately before four o'clock", "Keep her methodology 100 percent unedited"],
                    "intentions": "Request a monitored parlor meeting with Prof. Gert and Konrad at two o'clock before submitting her pages.",
                    "internal_monologue": "Hannah Okafor is actually fair, which makes this ten times harder. If I hand over October fifteenth unredacted, Walter Penn gets Konrad's campus tricks in my own handwriting, and if I edit one line, Martin Lindqvist wins.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Exception #2 keeps him cleanly off Konrad's personal chair while watching Nora slip out the door with sharp unease.",
                    "whole_life_pressure": "The 72-hour window on his Monday Tainted-Instrument commitment hits noon in less than three hours.",
                    "sensory_perceptions": {
                        "sight": "Nora's rapid stride out through the oak double doors.",
                        "hearing": "Nora's parting barb about the lounge witness's saucer color.",
                        "touch_and_kinesthetics": "Yellow legal pad flat under his palm.",
                        "smell": "Paper and cold morning air.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Nora walking out of the seminar library six nights ago determined to prove she could outplay everyone on the hill."],
                    "emotions": {"surface_emotion": "composed procedural restraint", "hidden_underlying_emotion": "sharp alarm that Nora is walking straight into a trap in the hallway"},
                    "needs": ["Intercept Nora before she speaks to Penn's witness", "Formally close out his Bern evidentiary record aloud before noon"],
                    "intentions": "Pack his binder fast and follow Nora into the corridor as soon as Okafor calls recess.",
                    "internal_monologue": "She is going straight for that lounge witness. If Penn catches her leaning on a witness during recess, he hands Okafor Exception One on a silver platter.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Formal session scope exception lifts the instant she crosses the oak threshold, letting Rival Prestige Escalator surge back into sharp combative focus.",
                    "whole_life_pressure": "Three hours of sleep after auditing Penn's external portal metadata until dawn.",
                    "sensory_perceptions": {
                        "sight": "Tall oak corridor stretching clear toward the stairwell bench where a first-year economics grad sits nervously clutching a printed sheet.",
                        "hearing": "Okafor's gavel tapping once for morning recess behind her.",
                        "touch_and_kinesthetics": "Cool brass door handle releasing cleanly beneath her palm.",
                        "smell": "Hallway floor wax and cold pine draft.",
                        "taste": "Sharp espresso.",
                    },
                    "triggered_memories": ["Reading 'impressionable junior economist' on Penn's abstract last night."],
                    "emotions": {"surface_emotion": "cool razor poise", "hidden_underlying_emotion": "fierce vindictive rush to dismantle Penn's witness in ninety seconds flat"},
                    "needs": ["Confront the lounge witness before they walk into Okafor's room", "Prove she controls any room she enters"],
                    "intentions": "Step straight over to the stairwell bench and dismantle the witness's saucer story before 9:45 AM.",
                    "internal_monologue": "That is Ethan from the Friday colloquium sitting on the bench. Ninety seconds of clean questioning and he will admit he never even saw what card went under my coaster.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet satisfaction seeing Hannah Okafor refuse to play Walter Penn's game, tempered by worry over Miriam's four o'clock order.",
                    "whole_life_pressure": "Faculty senate secretary texted asking whether his Thursday afternoon seminar is still suspended under Section 9.",
                    "sensory_perceptions": {
                        "sight": "Okafor's calm impartial gaze sweeping the table; Penn shutting his pen with rigid control.",
                        "hearing": "Okafor ordering Penn's portal headers by Friday at one.",
                        "touch_and_kinesthetics": "Warm brass pocket watch cool inside his vest.",
                        "smell": "Old oak and crisp cold air.",
                        "taste": "Mild peppermint.",
                    },
                    "triggered_memories": ["Hearing Hannah Okafor cut down an arrogant provost in Boston with the exact same calm tone."],
                    "emotions": {"surface_emotion": "dignified formal relief", "hidden_underlying_emotion": "watchful dread wondering what Walter Penn still keeps buried in his briefcase"},
                    "needs": ["Arrange Miriam's two o'clock parlor review cleanly", "Keep every fellow strictly inside Okafor's rules"],
                    "intentions": "Confirm the 2:00 PM parlor slot with Dr. Okafor's clerk and check on Tobias and Nora on the portico.",
                    "internal_monologue": "Okafor just turned the tables on Walter's portal headers. Now we just have to survive four o'clock without handing Walter an excuse to blow up her mandate.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s44},
        "player_handoff": {
            "active_dilemma": "Dr. Hannah Okafor accepted your Unredacted Methodology challenge and ordered Walter Penn's portal headers by Friday 1:00 PM—yet simultaneously ordered Miriam's unredacted October 15-16 journal pages by 4:00 PM today, while Nora just slipped into the corridor hunting Penn's lounge witness.",
            "prompt": "Two hours and twenty-five minutes later at 11:40 AM on the cold administration portico during midday recess—just thirty minutes before Tobias's 72-hour Tainted-Instrument clock expires—how do you confront the fallout of Nora's corridor move and Tobias's bar line?",
        },
    }
    beats.append((p44, b44))

    return beats


def build_beats_45_to_48() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 45-48."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 45: Thu Oct 22, 2026 - 11:40 AM | Admin Portico | "The Cork Coaster Reckoning"
    # =========================================================================
    p45 = (
        "Advancing two hours and twenty-five minutes to 11:40 AM during Dr. Okafor's midday recess, I step outside "
        "onto the cold granite portico under my visitor escort thirty minutes before Tobias's seventy-two-hour Monday "
        "clock expires. When Tobias confronts Nora over Walter Penn's corridor-camera complaint from the stairwell and "
        "prepares to formally close out his personal representation under Vermont Bar Counsel's advisory, I offer "
        "neither rescue nor lectures. I tell Tobias plainly that he owes me zero sacrifice past his bar line, and I "
        "tell Nora straight that nobody is going to coax her out of this: either she walks back inside at four o'clock "
        "owning her own uncoached mistake beside the full forensic trail of Penn's two-forty AM upload, or Penn uses "
        "her silence to trigger Exception One and break Dr. Okafor's audit."
    )
    s45 = "\n".join([
        "EXT. ADMINISTRATION WING PORTICO - DAY",
        "",
        "Cold mountain wind whips yellow birch leaves across the wet granite landing. Tobias holds a crisp blue disciplinary notice from Walter Penn's clerk while Nora stands rigid against the stone balustrade, wool coat buttoned tight against the chill. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_admin_portico",
            magnitude=25,
            changes={
                "lighting": "brisk_cloudy_thursday_midday_over_wet_granite",
                "atmosphere": "raw_recess_reckoning_over_witness_camera_trap_and_bar_exit",
            },
            cause="Midday recess erupts into a confrontation over Nora's stairwell move and Tobias's expiring 72-hour bind",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "location": "admin_portico_visitor_steps",
            },
            cause="Konrad meets Tobias and Nora on the portico without pleading or deploying any persuasion cues",
        ),
        "",
        "TOBIAS",
        "Nine thirty-two on the stairwell security camera, Nora. Walter Penn already handed Dr. Okafor a two-page witness-interference complaint claiming you cornered Ethan from the Friday colloquium and tried to talk him out of his cork-coaster statement.",
        "He is demanding Okafor suspend her portal-header order under her witness-interference exception unless you sign a written stipulation claiming Konrad coached you to approach him. Why in God's name did you walk up to a witness on camera?",
        "",
        "Nora wheels sharply off the balustrade, color high along her cheekbones, her voice cutting razor-thin through the wind. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "admin_portico",
                "emotional": "cold_stung_combative_pride -> raw_cornered_humiliation_and_fury",
                "knowledge_gained": "corridor_camera_caught_her_932am_stairwell_confrontation_and_penn_filed_witness_interference_complaint",
            },
            cause="Learning Penn caught her impulsive 9:32 AM stairwell ambush on camera hits Nora's re-ignited pride head-on",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "colliding_violently_with_self_inflicted_stairwell_camera_fallout"},
            cause="Rival Prestige Escalator drove Nora's 9:32 AM solo ambush on Penn's lounge witness, nearly triggering Exception #1 on Dr. Okafor",
        ),
        "",
        "NORA",
        "Because Walter Penn wrote down that I was a gullible sophomore steered by a teacup tap, Tobias! I asked Ethan three factual questions about lighting distance in the lounge and he folded in forty seconds flat. I did not threaten him, and Konrad did not even know I walked out there!",
        "Fine. Look at me like I just burned the library down. I hated reading Miriam's wax-stamped Swiss testimonial right next to my cork coaster, so I tried to win the corridor solo like last Friday night, and I walked straight into Penn's camera. Happy?",
        "",
        "TOBIAS",
        "No, I am not happy, Nora, because you just handed Walter Penn a live match right next to Okafor's portal order. And Konrad, listen to me closely before twelve-ten strikes.",
        "Monday noon I gave you seventy-two hours to test Zurich's tampering without hiding a single comma. Bern verified page seventeen, Zurich is under federal investigation, and Vermont Bar Ethics Counsel formally barred me from sitting as your personal counsel. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_tainted_instrument_rule",
            trigger_id="trg_tainted_instrument_rule",
            targets=["npc_tobias"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "formally_completed_aloud_by_tobias_at_72_hour_mark",
            },
            cause="Tobias declares the Bern evidentiary record complete aloud before the 12:10 PM 72-hour mark, honoring the hard invariant and expiring The Tainted-Instrument Standard",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=75,
            changes={
                "location": "admin_portico",
                "emotional": "stark_bound_frustration -> austere_sovereign_resolve",
                "social_relational": "formally_ends_personal_representation_of_konrad_while_freely_defending_seminar_and_miriam",
            },
            cause="Tobias closes Konrad's personal Bern record aloud cleanly and chooses to remain strictly on the seminar and AARC defense",
        ),
        "I am declaring the Bern evidentiary record complete aloud right now. My personal defense of you ends cleanly on this step. From here to Saturday noon, I am standing strictly for Professor Gert's charter and Miriam's Stowe grant, and I am doing it on my own feet.",
        "",
        "Nora stops pacing altogether. She looks from Tobias's steady face to Konrad standing quietly without a single clever cue, then drops her chin once with cold, brutal self-clarity.",
        "",
        "NORA",
        "He is right, Tobias. Both of you are right. I am not signing Penn's lie about Konrad coaching me, and I am not hiding behind econometric excuses either. At four o'clock I walk into Dr. Okafor's room, admit my nine thirty-two stupidity straight onto the tape, and lay down the full server routing chain I just pulled on Penn's two-forty AM upload. Let Walter explain who actually runs Zurich's American legal desk.",
    ])

    b45 = {
        "turn_metadata": {
            "beat_id": 45,
            "scene_title": "The Cork Coaster Reckoning",
            "location_id": "loc_admin_portico",
            "in_world_timestamp": "2026-10-22T11:40:00Z",
            "in_world_day_label": "Thursday, Oct 22, 2026, 11:40 AM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 25 minutes",
            "calendar_check": "Advances monotonically +2h 25m from 2026-10-22T09:15:00Z to 2026-10-22T11:40:00Z; midday recess on the granite portico thirty minutes before the 12:10 PM 72-hour mark on trg_tainted_instrument_rule.",
            "why_cut_here": "Cuts right after Nora's re-activated pride triggers a genuine stairwell camera crisis threatening Exception #1 on Dr. Okafor, Tobias explicitly expires trg_tainted_instrument_rule aloud per its hard invariant, and Nora commits to owning her uncoached blunder at 4:00 PM alongside the complete Zurich-to-Penn routing proof.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Tobias wants Nora to realize her stairwell stunt nearly killed Okafor's portal order and wants Konrad to accept his clean bar-mandated exit; Nora wants to salvage her dignity without signing Penn's lie.",
                    "what_if_they_fail": "Penn invokes Exception #1 on Dr. Okafor, canceling Friday's portal-header order and locking in receivership.",
                    "why_now": "Penn already filed the 9:32 AM camera complaint and Tobias's 72-hour bind expires in thirty minutes.",
                },
                "value_charge_flip": "pride_and_alliance: impulsive_solo_blunder -> painful_honest_accountability",
                "active_opposition_and_clock": "4:00 PM afternoon session in 4h 20m; Penn's witness-interference complaint threatening Exception #1 of trg_open_charter_mirror.",
                "someone_behaves_badly": "Nora admits bitterly that envy over Miriam's Basel attestation drove her to ambush Ethan in the stairwell just like her Beat 2-6 wager.",
            },
            "core_problem": "Nora's re-activated Rival Prestige Escalator nearly handed Walter Penn Exception #1 on Dr. Okafor's audit, while Tobias must legally sever personal counsel ties to Konrad right before the climax.",
            "pressure_and_dilemma": "Nora can either swallow public humiliation by admitting her uncoached 9:32 AM error to Dr. Okafor, or sign Penn's false coaching stipulation to save her probation file.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Offscreen in North Hall, Miriam prepares her leather field journal for the 2:00 PM parlor meeting before Okafor's 4:00 PM deadline.",
                },
                {
                    "trigger_id": "trg_tainted_instrument_rule",
                    "status": "expired_explicitly",
                    "targets": ["npc_tobias"],
                    "interaction_or_collision": "EXPIRED EXPLICITLY: Honoring both Exception #2 (Vermont Bar conflict advisory) and Hard Invariant #2 ('declaring the evidentiary record complete aloud'), Tobias closes Konrad's personal file cleanly thirty minutes ahead of the 72-hour mark.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "firing",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "COLLISION PEAK: Nora's re-ignited pride drove her 9:32 AM stairwell confrontation with Penn's witness, nearly triggering Exception #1 on Dr. Okafor—forcing Nora to stare directly into the mirror of her own Beat 2-6 hubris.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "active_latent",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "THREATENED BY EXCEPTION #1: Penn's stairwell witness-interference complaint sits on Dr. Okafor's desk awaiting Nora's 4:00 PM accounting.",
                },
            ],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": [
                        "Corridor cameras recorded Nora confronting lounge witness Ethan on the stairwell at 9:32 AM",
                        "Walter Penn demanded Okafor cancel her Friday portal-header order under Exception #1 unless Nora blames Konrad",
                        "Nora traced the full server routing chain behind Penn's 2:40 AM Wednesday upload",
                    ],
                    "falsely_believes": [
                        "Admitting the uncoached 9:32 AM mistake cleanly at 4:00 PM will close Penn's last procedural ambush for today",
                    ],
                    "hides": [
                        "His quiet sorrow watching Konrad accept the end of their formal legal tie without a word of complaint",
                    ],
                    "must_not_know": [
                        "That Walter Penn already pulled Prof. Gert's sealed 2019 reprimand and three trustee signatures for 4:00 PM",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora thinks he still holds Friday's archive keycard against her",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Penn caught her 9:32 AM stairwell questioning on camera and filed a witness-interference complaint",
                        "Her server routing audit links the 2:40 AM PDF directly to Martin Lindqvist's American compliance counsel",
                        "Tobias formally ended his personal representation of Konrad aloud",
                    ],
                    "falsely_believes": [
                        "Exposing Penn's Zurich-to-counsel routing chain at 4:00 PM will knock Walter Penn completely off balance",
                    ],
                    "hides": [
                        "How much it stings realizing she fell right back into Friday's pride trap the second Miriam's Basel attestation was praised",
                    ],
                    "must_not_know": [
                        "That Penn will counter-strike at 4:10 PM by putting Prof. Gert's 2019 reprimand on the table",
                    ],
                    "nested_tom": [
                        "Nora believes Konrad thinks she is about to crack under Penn's probation threat",
                    ],
                },
            },
            "cause_and_effect": "Nora's re-ignited pride drives a 9:32 AM corridor confrontation caught on camera -> Because of that, Penn threatens Exception #1 on Dr. Okafor's audit while Tobias explicitly expires trg_tainted_instrument_rule aloud, forcing Nora into stark self-recognition ahead of 4:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Breaks down crying and apologizes profusely to everyone.",
                    "original_chosen_reaction": "Explodes defensively first, then stares down her own ugly envy over Miriam's Basel seal with brutal quantitative honesty and resolves to walk into Okafor's tape unshielded.",
                    "new_light_reframe": "Makes Nora's eventual dissolution of Rival Prestige Escalator earned through real self-inflicted pain.",
                    "voice_fingerprint_check": "Sharp unsentimental self-indictment ('lighting distance in the lounge', 'win the corridor solo', 'server routing chain').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Defies the Vermont Bar heroically to stay Konrad's lawyer.",
                    "original_chosen_reaction": "Invokes the exact hard invariant aloud to expire his personal bind cleanly at the 72-hour mark while anchoring his remaining loyalty strictly to the seminar and Miriam.",
                    "new_light_reframe": "Gives Tobias clean constitutional dignity and proves Konrad must stand on his own sacrifice.",
                    "voice_fingerprint_check": "Trial-lawyer clarity ('declaring the Bern evidentiary record complete aloud', 'on my own feet').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet respect watching Tobias keep his word to the letter and Nora stare down her own pride without Konrad lifting a finger to steer either of them.",
                    "whole_life_pressure": "Visitor escort stands twenty feet away by the glass door checking his wristwatch before the 12:30 PM lunch break.",
                    "sensory_perceptions": {
                        "sight": "Blue witness-interference notice fluttering in Tobias's hand; bright birch leaves skidding across dark wet granite.",
                        "hearing": "Tobias formally speaking the closing line of The Tainted-Instrument Standard aloud; Nora's harsh self-indictment.",
                        "touch_and_kinesthetics": "Cold October wind cutting clean through his wool coat collar.",
                        "smell": "Wet stone, crushed birch leaves, and sharp mountain cold.",
                        "taste": "Clean cold wind.",
                    },
                    "triggered_memories": ["Standing on this exact portico twenty-six hours ago realizing everyone left beside him chose the room free."],
                    "emotions": {"surface_emotion": "steady unhurried gravity", "hidden_underlying_emotion": "quiet pride in both Tobias's discipline and Nora's grit"},
                    "needs": ["Meet Miriam in the faculty parlor at 2:15 PM ahead of Okafor's 4:00 PM journal deadline", "Make sure Miriam does not sacrifice her integrity to spare his campus future"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Expunges the last trace of The Tainted-Instrument Standard aloud cleanly—operating now on 100 percent autonomous constitutional grit.",
                    "whole_life_pressure": "Must email Vermont Bar Ethics Counsel a signed confirmation by 1:00 PM verifying he stepped off Konrad's personal representation.",
                    "sensory_perceptions": {
                        "sight": "Nora's flushed defiant jaw softening into stark unsentimental focus.",
                        "hearing": "Wind rattling the brass portico lanterns.",
                        "touch_and_kinesthetics": "Crisp cold edge of Penn's blue complaint sheet against his knuckles.",
                        "smell": "Cold rain-washed granite and damp wool.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Signing his Monday evening Bern chain-of-custody attestation with zero hedging."],
                    "emotions": {"surface_emotion": "austere principled clarity", "hidden_underlying_emotion": "deep quiet relief seeing Nora finally confront her own pride without a crutch"},
                    "needs": ["Send Vermont Bar Counsel his step-off confirmation by 1:00 PM", "Prepare Nora's 4:00 PM statement so Okafor rejects Penn's Exception #1 motion"],
                    "intentions": "Walk Nora straight back to the library to print her authenticated server routing log before four o'clock.",
                    "internal_monologue": "That closes my seventy-two hours clean. Now let us make sure Nora's routing log lands on Hannah Okafor's desk before Walter Penn can kill Friday's header order.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Rival Prestige Escalator collides brutally with visible self-inflicted consequences, cracking the last illusion that solo status-chasing is pure craft.",
                    "whole_life_pressure": "Still has not eaten since yesterday evening; hands chilled sharp in the portico wind.",
                    "sensory_perceptions": {
                        "sight": "Konrad standing completely calm without mocking her or rescuing her; Tobias holding Penn's blue camera notice.",
                        "hearing": "Her own admission about Miriam's Basel attestation echoing ugly against the stone pillars.",
                        "touch_and_kinesthetics": "Cold granite rail bruising lightly against her palm through her coat pocket.",
                        "smell": "Wet leaves and cold limestone.",
                        "taste": "Bitter sharp humility.",
                    },
                    "triggered_memories": ["Looking down into her cooling chamomile tea in the graduate lounge on Friday night realizing how empty winning a wager felt."],
                    "emotions": {"surface_emotion": "clipped brutal candor", "hidden_underlying_emotion": "fierce cold determination to kill her own petty vanity once and for all at four o'clock"},
                    "needs": ["Print the authenticated server routing chain from Penn's portal", "Own her 9:32 AM error cleanly on Okafor's tape"],
                    "intentions": "Head straight upstairs with Tobias to compile the full Zurich-to-Penn routing proof for 4:00 PM.",
                    "internal_monologue": "I walked straight back into Friday night's exact stupid pride because I could not stand reading Miriam's gold seal beside my cork coaster. Never again. At four o'clock I eat my own mistake on tape and bury Penn's conduit.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop keeps her steady as she reads back through her October 15-16 ink word by word in North Hall.",
                    "whole_life_pressure": "Two hours until her monitored faculty-parlor meeting with Prof. Gert and Konrad.",
                    "sensory_perceptions": {
                        "sight": "Her own neat black handwriting dated October 15 describing dark Sumatran coffee and a three-beat sugar-jar tap.",
                        "hearing": "Radiator ticking softly in her quiet attic study.",
                        "touch_and_kinesthetics": "Smooth cream paper edges cool beneath her fingertips.",
                        "smell": "Old leather binding and faint cedar.",
                        "taste": "Plain warm tea.",
                    },
                    "triggered_memories": ["Konrad telling her in Beat 3 to run trial one right now without parlor tricks."],
                    "emotions": {"surface_emotion": "still sober clarity", "hidden_underlying_emotion": "quiet ache knowing what these exact pages will cost Konrad once Hannah Okafor reads them"},
                    "needs": ["Hear Konrad's unvarnished stance at 2:15 PM", "Protect her methodology without betraying him unfairly"],
                    "intentions": "Carry her unredacted leather journal downstairs to the faculty parlor at 2:15 PM.",
                    "internal_monologue": "Every word on October fifteenth is true, and every word hands Walter Penn a permanent ban against Konrad. Let us sit down at two-fifteen and look at the whole bill in daylight.",
                    "offscreen_activity": "Miriam bookmarks October 15 and 16 cleanly inside her leather field journal in North Hall ahead of the 2:15 PM faculty-parlor conference.",
                },
            ],
        },
        "screenplay_beat": {"script": s45},
        "player_handoff": {
            "active_dilemma": "Tobias has cleanly expired The Tainted-Instrument Standard aloud under Vermont Bar Counsel's advisory, and Nora committed to owning her uncoached stairwell mistake at 4:00 PM alongside Penn's Zurich routing log—leaving Dr. Okafor's 4:00 PM demand for Miriam's unredacted October 15-16 journal pages as the razor edge.",
            "prompt": "Two hours and thirty-five minutes later at 2:15 PM inside the glass-walled faculty parlor with Miriam and Prof. Gert, staring straight at Miriam's open October 15-16 pages, do you ask her to shield your campus standing or sacrifice your own appeal to protect her Stowe methodology?",
        },
    }
    beats.append((p45, b45))

    # =========================================================================
    # BEAT 46: Thu Oct 22, 2026 - 2:15 PM | Faculty Parlor | "The Ten-Percent Witness"
    # =========================================================================
    p46 = (
        "Advancing two hours and thirty-five minutes to 2:15 PM inside the glass-walled faculty parlor where Prof. Gert "
        "waits quietly beside the walnut table, I sit squarely across from Miriam as she lays her unclasped leather "
        "field journal open to October fifteenth and sixteenth, her own crisp black ink documenting my Montpelier dark "
        "Sumatran roast, my Tuesday sugar-jar double-tap, and her early suspicion of an undeclared campus experiment. "
        "Knowing full well that putting those unredacted pages before Dr. Hannah Okafor at four o'clock hands Walter "
        "Penn permanent grounds to bar me from Alder Ridge forever, I refuse to let Miriam trim or soften a single "
        "comma for my sake. Speaking completely plain with zero cadence tricks, I invoke her own Beat One thesis, that "
        "the remaining ten percent only counts when someone sees the gravity clearly and still decides where to put "
        "their feet, and lay down a clean thirty-six-hour pact: enter October fifteenth and sixteenth completely "
        "unredacted on her own sovereign terms without editing a syllable to spare me, keeping personal attic pages "
        "sealed outside scope, unless I ever attempt to steer a sentence of her testimony or AARC blocks Basel's "
        "sworn attestation."
    )
    s46 = "\n".join([
        "INT. FACULTY PARLOR - AFTERNOON",
        "",
        "Gray October rain gathers thinly along the tall parlor glass. On the walnut table lies Miriam's unclasped leather field journal, open flat to pages dated October fifteenth and sixteenth beside her Stowe cooperative folder. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_faculty_parlor",
            magnitude=25,
            changes={
                "lighting": "silver_overcast_thursday_afternoon_over_walnut_table",
                "atmosphere": "solemn_irreversible_sacrifice_over_unredacted_journal_pages",
            },
            cause="Konrad, Miriam, and Prof. Gert weigh the permanent cost of entering Miriam's Beat 1-2 journal pages before 4:00 PM",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_field_journal",
            magnitude=50,
            changes={
                "spatial_location": "faculty_parlor_walnut_table_open_to_oct_15_16",
                "physical_condition": "unclasped_showing_beat_1_montpelier_roast_and_tuesday_cadence_entries",
            },
            cause="Miriam lays her unedited October 15-16 methodological entries open in daylight",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "faculty_parlor",
                "emotional": "steady_unhurried_gravity -> stark_unflinching_sacrifice",
            },
            cause="Konrad sacrifices any remaining chance at reversing his campus suspension so Miriam's empirical record stays spotless",
        ),
        "",
        "PROF. GERT",
        "Let us be brutally clear about the price sitting on this walnut table before four o'clock, both of you.",
        "If Miriam enters October fifteenth and sixteenth completely unredacted, Dr. Okafor sees in Miriam's own handwriting that you ran an undisclosed acoustic cadence test in the pantry and brought her private roast to the library without consent. Combined with Bern's censure, Walter Penn gets an airtight permanent campus ban against you, Konrad. Not a temporary suspension. Permanent.",
        "Conversely, if Miriam trims one paragraph to spare you, and Penn's examiner catches the gap, Okafor invokes her first exception, receivership locks in until spring, and Martin Lindqvist destroys Miriam's Stowe doctorate.",
        "",
        "Miriam rests her fingertips lightly beside her October fifteenth entry, staring straight across the walnut table at Konrad with fierce, aching lucidity. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "faculty_parlor",
                "emotional": "taut_unblinking_reckoning -> fierce_luminous_sovereignty",
                "trust_in_konrad": "deepened_beyond_self_preservation_by_unhedged_sacrifice",
            },
            cause="Miriam sees Konrad choose her unredacted methodological integrity over his own academic future without bargaining",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_ten_percent_witness_rule",
            trigger_id="trg_ten_percent_witness_rule",
            targets=["npc_miriam"],
            magnitude=75,
            changes={
                "name": "The Ten-Percent Witness Standard",
                "activation_status": "active",
                "condition": "Whenever Miriam feels pulled to edit, soften, or withhold her Beat 1-2 methodological anomalies to shield Konrad from Walter Penn's compliance panel within thirty-six hours, her Beat 1 ethnographic conviction that the remaining ten percent only counts when someone sees social gravity clearly and still chooses where to put their feet compels her to place her unredacted methodological record into open daylight on her own sovereign terms, colliding directly with her private unfinished-hypothesis loop.",
                "exceptions": [
                    "Suspended immediately if Konrad attempts to rehearse, steer, or script a single sentence of her testimony",
                    "Overridden if the AARC panel chair bars Miriam from entering Dr. Helene Keller's sworn Basel attestation alongside her journal excerpts",
                ],
                "hard_invariants": [
                    "Miriam retains 100 percent sovereign authority to keep private personal pages outside October 15-16 strictly sealed",
                    "Cannot be dissolved until Miriam delivers her sworn opening statement at the AARC hearing aloud",
                ],
                "intensity_driver": "sovereign_ethnographic_honesty_colliding_directly_with_private_puzzle_loop",
                "cooldown_or_timer_hours": 36.0,
            },
            cause="Konrad invokes Miriam's own Beat 1 ten-percent thesis transparently, anchoring her sovereign commitment to unredacted daylight over private self-protection",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "colliding_live_with_ten_percent_witness_standard_over_closing_private_experiment"},
            cause="The Unfinished Hypothesis Loop pulls Miriam to keep studying the paradox privately while The Ten-Percent Witness Standard compels her to lay October 15-16 openly before Okafor",
        ),
        "",
        "MIRIAM",
        "You really just handed my own Thursday thesis straight back across the table and told me to let your Alder Ridge seat burn rather than edit one line of my fieldwork.",
        "Do you realize what putting October fifteenth onto Dr. Okafor's desk does to me too? Part of my head still wants to keep this notebook closed, keep dissecting the whole puzzle privately until every edge fits neat. Putting those two pages in public daylight means closing the experiment for good.",
        "Yet you are right. Ninety percent of every room is social gravity and clever nudges, and the remaining ten percent only exists when somebody looks dead at the mechanism and refuses to lie about it. I will enter October fifteenth and sixteenth completely unredacted at four o'clock, Konrad, and my private pages stay sealed with my own clasp.",
        "",
        "Miriam reaches down, separates the two dated methodological leaves neatly into a clear archival sleeve, and meets Konrad's eyes without blinking.",
        "",
        "MIRIAM",
        "Just hear my side of that pact cleanly: you do not script one word of what I say in there, and once four o'clock finishes and the visitor escort walks you back to Route Twelve, leave your porch lamp on tonight. I am not letting you sit alone in the dark after paying that bill.",
        "",
        "PROF. GERT",
        "Two clean pages, zero redactions, and zero lies. God help Walter Penn if he thinks he can break a table that tells the truth harder than he prosecutes. Come along, Miriam. Four o'clock in ninety minutes.",
    ])

    b46 = {
        "turn_metadata": {
            "beat_id": 46,
            "scene_title": "The Ten-Percent Witness",
            "location_id": "loc_faculty_parlor",
            "in_world_timestamp": "2026-10-22T14:15:00Z",
            "in_world_day_label": "Thursday, Oct 22, 2026, 2:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from 2026-10-22T11:40:00Z to 2026-10-22T14:15:00Z; ninety minutes before Dr. Okafor's 4:00 PM journal production deadline.",
            "why_cut_here": "Cuts right after Konrad sacrifices his own academic appeal to keep Miriam's record spotless, planting trg_ten_percent_witness_rule in live collision with trg_sisyphus_curiosity as Miriam seals October 15-16 unredacted for 4:00 PM and asks Konrad to leave his Route 12 porch lamp lit tonight.",
            "dramaturgy_pulse": {
                "beat_function": "midpoint",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad wants Miriam to put her unredacted October 15-16 journal pages into daylight without protecting him; Miriam wants to honor her own Beat 1 ethnographic ethics without letting Penn destroy either her craft or what she chose with Konrad.",
                    "what_if_they_fail": "Editing one line triggers Exception #1 on Dr. Okafor and destroys Miriam's AARC standing; handing them over unredacted permanently ends Konrad's Alder Ridge career.",
                    "why_now": "Dr. Okafor's 4:00 PM production deadline hits in 1h 45m.",
                },
                "value_charge_flip": "personal_survival_vs_craft: desperate_shielding -> irrevocable_chosen_sacrifice",
                "active_opposition_and_clock": "1h 45m until 4:00 PM submission to Dr. Okafor; permanent campus ban guaranteed for Konrad.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Konrad's Beat 1–2 parlor tricks sit recorded in Miriam's own handwriting, creating an impossible choice between saving his institutional future and preserving the unredacted empirical honesty that saves Miriam's Stowe grant and the seminar.",
            "pressure_and_dilemma": "Miriam's two triggers collide live: trg_sisyphus_curiosity pulls her to keep the private self-observation experiment open in her leather notebook, while newly planted trg_ten_percent_witness_rule demands she close the private riddle and publish the unedited October 15-16 truth in open daylight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "DIRECT COLLISION WITH trg_ten_percent_witness_rule: Miriam openly names the tug inside her to keep the notebook closed and solve the paradox privately, colliding head-on with her decision to put October 15-16 in public daylight.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "NEWLY PLANTED (36h, colliding with trg_sisyphus_curiosity): Anchors Miriam's Beat 1 ten-percent thesis transparently onto entering October 15-16 completely unredacted without sparing Konrad's campus seat while keeping private personal pages sealed.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Offscreen in the library, Nora compiles the Zurich-to-Penn routing audit preparing to own her 9:32 AM error at 4:00 PM.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "active_latent",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Awaits Miriam's 4:00 PM unredacted production to verify whether the seminar honors equal scrutiny.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Submitting October 15-16 unredacted guarantees Walter Penn a permanent campus ban against Konrad",
                        "Konrad explicitly refused to let her edit a single comma to spare him",
                        "Her private personal pages outside October 15-16 remain sealed under her own clasp",
                    ],
                    "falsely_believes": [
                        "Handing over unredacted truth at 4:00 PM will give Prof. Gert clean standing to chair Saturday's final hearing",
                    ],
                    "hides": [
                        "How fiercely moved she is watching the man who once delighted in hidden cues choose permanent exile so her scholarship stays clean",
                    ],
                    "must_not_know": [
                        "That Walter Penn already secured three trustee signatures to strip Prof. Gert of his Ethics Chair at 5:00 PM using his 2019 reprimand",
                    ],
                    "nested_tom": [
                        "Miriam believes Prof. Gert thinks she is holding her emotions back solely to keep the parlor formal",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Miriam is entering October 15-16 completely unredacted at 4:00 PM",
                        "Konrad knowingly accepted a permanent Alder Ridge ban to keep the seminar and Miriam's Stowe grant clean",
                    ],
                    "falsely_believes": [
                        "Unredacted compliance at 4:00 PM leaves Walter Penn with zero ammunition against his chair before Friday's header order",
                    ],
                    "hides": [
                        "His deep unguarded admiration for Konrad's willingness to absorb the full institutional blast alone",
                    ],
                    "must_not_know": [
                        "That Walter Penn is walking into the 4:00 PM session carrying Gert's sealed 2019 reprimand and an emergency trustee leave order",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks Miriam will try to hold back October fifteenth's notes",
                    ],
                },
            },
            "cause_and_effect": "Konrad invokes Miriam's Beat 1 ten-percent thesis and refuses any edits to spare his own standing -> Because of that, trg_ten_percent_witness_rule activates in direct collision with trg_sisyphus_curiosity, Miriam seals October 15-16 unredacted for Dr. Okafor, and she asks Konrad to leave his Route 12 porch lamp lit tonight.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Refuses to sacrifice Konrad and dramatically hides her journal.",
                    "original_chosen_reaction": "Names the exact internal tug of her curiosity loop aloud, chooses unredacted daylight at real cost to Konrad's career, sets clean boundaries against scripting, and quietly tells him to leave his porch lamp on tonight.",
                    "new_light_reframe": "Turns sacrifice into mutual adult sovereignty rather than martyrdom.",
                    "voice_fingerprint_check": "Ethnographic precision fused with restrained tenderness ('closing the experiment for good', 'sealed with my own clasp', 'leave your porch lamp on tonight').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Promises Konrad he will find a loophole to save his fellowship anyway.",
                    "original_chosen_reaction": "States the permanent campus ban bluntly with zero sugarcoating, then honors the room's integrity with one dry ferocious line aimed at Penn.",
                    "new_light_reframe": "Sets up heartbreaking irony right before Penn destroys Gert's chair at 4:10 PM.",
                    "voice_fingerprint_check": "Old-school New England gravity ('tells the truth harder than he prosecutes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep steady calm replacing every trace of Zurich's old obsession with keeping a hidden ace—knowing his campus career ends at four o'clock and choosing it freely.",
                    "whole_life_pressure": "Borrowed station wagon parked outside the visitor lot with one tank of gas left for the week.",
                    "sensory_perceptions": {
                        "sight": "Two crisp cream notebook leaves sliding neatly into Miriam's clear archival sleeve; pale gray rain streaking the tall parlor glass.",
                        "hearing": "Miriam's steady voice asking him to leave his Route 12 porch lamp lit tonight.",
                        "touch_and_kinesthetics": "Warm polished walnut edge cool beneath his resting wrist.",
                        "smell": "Old parlor wood, cedar leather, and faint rain mist.",
                        "taste": "Clean quiet stillness.",
                    },
                    "triggered_memories": ["Miriam asking him in Beat 1 whether he was defending the ninety percent or testing whether she was inside it."],
                    "emotions": {"surface_emotion": "quiet unblinking clarity", "hidden_underlying_emotion": "deep grounded relief realizing her craft and their honesty survived uncorrupted"},
                    "needs": ["Witness the 4:00 PM submission cleanly alongside Nora's routing proof", "Return off-campus without breaking visitor rules"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Active collision between The Unfinished Hypothesis Loop (urging private retention of the puzzle) and newly anchored The Ten-Percent Witness Standard (demanding open-daylight integrity).",
                    "whole_life_pressure": "Needs to email her Stowe dairy-cooperative contact before five to confirm their affidavits reached Dr. Okafor safely.",
                    "sensory_perceptions": {
                        "sight": "Konrad sitting completely still across the walnut table without flinching from the word 'permanent'.",
                        "hearing": "Prof. Gert naming the exact cost in clipped, unsparing English.",
                        "touch_and_kinesthetics": "Smooth clear plastic of the archival sleeve crisp against her fingers.",
                        "smell": "Leather journal ink and damp autumn rain outside the glass.",
                        "taste": "Clean focused air.",
                    },
                    "triggered_memories": ["Sitting beside Konrad on Saturday's sunlit overlook writing 'Still choosing the room' across the creased white index card."],
                    "emotions": {"surface_emotion": "fierce clear sovereignty", "hidden_underlying_emotion": "deep aching tenderness knowing she is driving down Route 12 to him tonight"},
                    "needs": ["Submit October 15-16 unredacted at 4:00 PM", "Keep her private pages completely sealed"],
                    "intentions": "Walk straight into Dr. Okafor's chamber at four o'clock with her unredacted pages and stand beside Nora.",
                    "internal_monologue": "He really meant it—not one comma altered to save himself. Putting October fifteenth on Hannah Okafor's table ends the private riddle for good, and tonight I am driving down Route Twelve in full daylight of who we are.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Profound academic pride in seeing his seminar embody genuine intellectual courage under fire.",
                    "whole_life_pressure": "His lower back aches sharply from standing in the damp portico wind earlier.",
                    "sensory_perceptions": {
                        "sight": "Miriam's leather clasp snapping cleanly over the rest of her notebook.",
                        "hearing": "Rain tapping light across the parlor mullions.",
                        "touch_and_kinesthetics": "Heavy silver watch chain cool against his tweed vest.",
                        "smell": "Beeswax polish and faint rain.",
                        "taste": "Mild dry tea.",
                    },
                    "triggered_memories": ["First opening this graduate seminar nineteen years ago hoping to attract minds that preferred truth over patronage."],
                    "emotions": {"surface_emotion": "granite formal admiration", "hidden_underlying_emotion": "quiet fierce pride in his cohort"},
                    "needs": ["Chair the 4:00 PM submission calmly", "Ensure Dr. Okafor seals Miriam's personal pages"],
                    "intentions": "Escort Miriam upstairs to the ethics chamber ahead of four o'clock.",
                    "internal_monologue": "Two unredacted pages and zero excuses. Walter Penn has never met a graduate room this willing to pay full price for an honest record.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Cold executive resolve shifting from routine compliance audit to decisive decapitation of the seminar's leadership.",
                    "whole_life_pressure": "Just got off a twelve-minute conference call with three trustees and AARC Chair Dr. Arthur Delaney.",
                    "sensory_perceptions": {
                        "sight": "Three fresh faxed trustee signatures resting atop Prof. Gert's sealed 2019 ethics-board reprimand inside his leather folio.",
                        "hearing": "Clerk printing Dr. Arthur Delaney's joint Saturday-noon hearing notice outside his door.",
                        "touch_and_kinesthetics": "Heavy gold pen resting cool beside the trustee resolution.",
                        "smell": "Warm laser toner and sharp espresso.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Learning in corporate litigation never to wait until opposing counsel finishes building momentum before changing the venue."],
                    "emotions": {"surface_emotion": "chilled strategic calm", "hidden_underlying_emotion": "hard ruthless readiness to take Prof. Gert off the board at 4:10 PM"},
                    "needs": ["Neutralize Gert's chair authority before Friday's header hearing", "Lock in the merged Saturday-noon Trustee and AARC hearing"],
                    "intentions": "Enter the 4:00 PM session carrying Gert's 2019 reprimand, the three-trustee administrative leave order, and Dr. Delaney's joint hearing notice.",
                    "internal_monologue": "Okafor wants portal headers tomorrow at one, and Nora thinks she found a smoking gun. Let us see how steady their room looks once Gert loses his chair at five and AARC merges Saturday noon.",
                    "offscreen_activity": "Walter Penn collects three emergency trustee signatures placing Prof. Gert on administrative leave over his sealed 2019 reprimand and receives AARC Panel Chair Dr. Arthur Delaney's notice merging Saturday noon's hearing.",
                },
            ],
        },
        "screenplay_beat": {"script": s46},
        "player_handoff": {
            "active_dilemma": "Miriam has committed under The Ten-Percent Witness Standard to entering her unredacted October 15-16 journal pages at 4:00 PM, locking in your permanent Alder Ridge exile so her methodology stays spotless.",
            "prompt": "One hour and fifty-five minutes later at 4:10 PM inside the ethics chamber before Dr. Hannah Okafor, when Miriam hands over her unredacted pages and Nora owns her 9:32 AM stairwell mistake alongside the Zurich-to-Penn routing proof, how do you brace as Walter Penn reaches into his briefcase?",
        },
    }
    beats.append((p46, b46))

    # =========================================================================
    # BEAT 47: Thu Oct 22, 2026 - 4:10 PM | Ethics Chamber | "The 2019 Ghost"
    # =========================================================================
    p47 = (
        "Advancing one hour and fifty-five minutes to 4:10 PM back in my lone visitor chair inside the ethics chamber, "
        "I sit completely silent without steering a single syllable as Miriam places her two unredacted October "
        "fifteenth and sixteenth journal leaves cleanly before Dr. Hannah Okafor and Nora steps forward to put her "
        "uncoached nine thirty-two stairwell error and her authenticated two-forty AM server routing proof straight "
        "onto the official tape. Watching Walter Penn's posture freeze the instant Dr. Okafor registers the American "
        "compliance-counsel relay linking Zurich directly to Penn's desk, I keep my eyes locked on the leather folio "
        "under Penn's hand as he reaches for his fallback counterstrike."
    )
    s47 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - LATE AFTERNOON",
        "",
        "Rain beats dark glass. Miriam slides her two unredacted October journal leaves cleanly across the oak to Dr. Hannah Okafor, and Nora sets her routing log right beside them. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_ten_percent_witness_rule",
            trigger_id="trg_ten_percent_witness_rule",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "executed_unredacted_oct_15_16_production_on_official_record"},
            cause="Miriam places her unredacted October 15-16 methodological record cleanly into Dr. Okafor's hands without editing a comma for Konrad",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_conduit_audit_log",
            magnitude=75,
            changes={
                "ownership_possession": "npc_nora_entered_into_dr_okafor_record",
                "spatial_location": "ethics_chamber_dr_okafor_blotter",
                "functional_or_digital_state": "authenticated_routing_log_linking_240am_montpelier_pdf_to_martin_lindqvist_american_compliance_counsel",
            },
            cause="Nora submits her verified server routing audit tying Penn's 2:40 AM Montpelier receipt upload straight to Lindqvist's American counsel",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_nora_proxy_pride",
            trigger_id="trg_nora_proxy_pride",
            targets=["npc_nora"],
            magnitude=100,
            changes={
                "activation_status": "expired",
                "intensity_level": "dissolved_explicitly_through_unshielded_public_self_recognition",
            },
            cause="Nora owns her pride-driven 9:32 AM stairwell blunder outright on Dr. Okafor's tape, dissolving Rival Prestige Escalator completely",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "raw_cornered_humiliation_and_fury -> stark_unarmored_integrity",
            },
            cause="Nora drops every last vestige of rival swagger to protect the audit with unsparing personal candor",
        ),
        "",
        "NORA",
        "First, Dr. Okafor, put this on the tape cleanly: I spoke to Ethan on the stairwell at nine thirty-two solely out of my own stung pride after reading Mr. Penn's abstract. Nobody coached me, Konrad was not even in the corridor, and it will not happen again.",
        "Second, read page one of my routing log. That two-forty AM Montpelier coffee PDF did not come from local counsel in Vermont. The relay header routes directly through Zurich Behavioral Advisory's retained American compliance firm in Boston forty-one minutes before Bern opened Wednesday morning.",
        "",
        "Dr. Hannah Okafor scans Nora's header and lowers her glasses onto Walter Penn. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_charter_mirror",
            trigger_id="trg_open_charter_mirror",
            targets=["npc_hannah_okafor"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "locked_razor_sharp_onto_penn_zurich_american_counsel_conduit"},
            cause="Nora's routing log triggers Dr. Okafor's Unredacted Methodology Rule directly against Walter Penn",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_hannah_okafor",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "razor_triggered_auditor_scrutiny -> cold_incisive_command",
                "knowledge_gained": "miriam_complied_unredacted_nora_admitted_uncoached_error_and_240am_pdf_routed_from_lindqvist_boston_firm",
            },
            cause="Dr. Okafor verifies Miriam's unredacted compliance and sees hard proof of Lindqvist's American counsel feeding Penn",
        ),
        "",
        "DR. HANNAH OKAFOR",
        "Ms. Hale's two pages are unredacted and noted, which closes Mr. Lindner's campus appeal permanently. Ms. Lindholm's stairwell error carries a formal reprimand, yet your coaching allegation dies right here, Walter. Now explain why Martin Lindqvist's Boston firm fed university counsel an off-campus witness file before Bern ruled.",
        "",
        "Walter Penn withdraws two sealed orders from his folio and lays the first over Prof. Gert's blotter. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "cold_cornered_calculation -> ruthless_institutional_counterstrike",
            },
            cause="Penn unleashes Gert's sealed 2019 reprimand, an emergency trustee leave order, and AARC's merged Saturday-noon hearing notice",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_gert_leave_order",
            magnitude=100,
            changes={
                "ownership_possession": "npc_walter_penn_served_to_npc_prof_gert",
                "spatial_location": "ethics_chamber_prof_gert_blotter",
                "functional_or_digital_state": "three_trustee_emergency_order_stripping_gert_of_ethics_chair_at_5pm_citing_sealed_2019_reprimand",
            },
            cause="Penn weaponizes Prof. Gert's Beat 8/10 sealed 2019 reprimand to place Gert on immediate administrative leave at 5:00 PM",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "granite_formal_admiration -> stark_wounded_steely_silence",
                "knowledge_gained": "placed_on_immediate_administrative_leave_as_chair_at_5pm_and_aarc_merged_saturday_noon_hearing",
            },
            cause="Gert is stripped of his Ethics Chair effective 5:00 PM over his 2019 file",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=75,
            changes={
                "emotional": "stark_unflinching_sacrifice -> cold_devastated_vigilance",
                "knowledge_gained": "campus_appeal_permanently_closed_gert_stripped_of_chair_at_5pm_and_saturday_noon_joint_trustee_aarc_hearing_set",
            },
            cause="Konrad hears his campus appeal closed permanently as Penn decapitates Gert's chair and merges AARC onto Saturday noon",
        ),
        "",
        "WALTER PENN",
        "You will get my headers tomorrow at one, Dr. Okafor. First, enter Exhibit Nine: Professor Gert's sealed 2019 ethics-board reprimand for unauthorized panel interference, paired with an emergency three-trustee order placing Professor Gert on administrative leave as Ethics Chair effective five o'clock today.",
        "Second, read this three-thirty dispatch from American Anthropological Review Committee Chair Dr. Arthur Delaney. Because Ms. Hale's own October fifteenth notes confirm an undisclosed campus behavioral intervention, Dr. Delaney has merged the AARC Stowe-grant revocation vote directly into Saturday noon's joint trustee hearing, and barred Mr. Lindner from the campus floor as a non-affiliated censured respondent.",
        "",
        "MIRIAM",
        "Wait a minute. Dr. Delaney merged an anthropological review into a university trustee vote thirty minutes after we turned in honest pages? That is not oversight, Walter, that is a trapdoor.",
        "",
        "PROF. GERT",
        "You pulled my 2019 file out of a locked trustee vault to steal Saturday's gavel, Walter. Five o'clock then. I will pack my study files cleanly, and we will see whose 2019 record actually survives sunlight.",
    ])

    b47 = {
        "turn_metadata": {
            "beat_id": 47,
            "scene_title": "The 2019 Ghost",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-22T16:10:00Z",
            "in_world_day_label": "Thursday, Oct 22, 2026, 4:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h 55m from 2026-10-22T14:15:00Z to 2026-10-22T16:10:00Z; Thursday afternoon compliance session reaches its devastating Act III low point.",
            "why_cut_here": "Cuts on the Act III 'all is lost' gut-punch: even after Miriam's unredacted pages and Nora's brave self-indictment break Penn's coaching lie and expose Zurich's Boston firm, Penn weaponizes Prof. Gert's Beat 8/10 sealed 2019 reprimand to strip Gert of his chair at 5:00 PM and merges AARC's Stowe-grant vote directly into Saturday noon's joint hearing while permanently banning Konrad.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Nora want unredacted truth and routing proof to break Penn's receivership; Walter Penn wants to decapitate Prof. Gert's chair and fold Miriam's Stowe grant into a single Saturday-noon kill zone.",
                    "what_if_they_fail": "With Gert stripped of the chair, Konrad permanently barred, and AARC merged onto Saturday noon, both the seminar charter and Miriam's doctorate collapse together in 44 hours.",
                    "why_now": "4:00 PM submission deadline just hit and Penn waited for Dr. Okafor to log Konrad's permanent ban before dropping the 2019 leave order.",
                },
                "value_charge_flip": "tactical_momentum: hard_won_honest_breakthrough -> devastating_institutional_decapitation",
                "active_opposition_and_clock": "Prof. Gert stripped of chair in 50 minutes (5:00 PM); Friday 1:00 PM portal-header conference; 43h 50m until Saturday noon Joint Trustee & AARC Hearing.",
                "someone_behaves_badly": "Walter Penn waits until Miriam's honest submission seals Konrad's permanent ban, then immediately uses Gert's sealed 2019 reprimand to strip an honorable nineteen-year chair of his office.",
            },
            "core_problem": "Doing the genuinely right thing—entering unredacted pages and owning Nora's mistake honestly—stripped away every cheap defense AND still provoked Walter Penn's most ruthless institutional strike yet.",
            "pressure_and_dilemma": "Konrad is now permanently barred from campus, Prof. Gert loses his chair in fifty minutes, and Miriam's Stowe grant is now chained directly to Saturday noon's trustee gavel.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Stands momentarily stunned beside The Ten-Percent Witness Standard as Miriam absorbs Penn weaponizing her own honest October 15 entry through Dr. Delaney.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam fulfills her unredacted submission cleanly with zero edits, now facing AARC Chair Dr. Arthur Delaney's merged Saturday hearing.",
                },
                {
                    "trigger_id": "trg_nora_proxy_pride",
                    "status": "expired_explicitly",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "EXPIRED EXPLICITLY: Nora dissolves Rival Prestige Escalator permanently by owning her pride-driven 9:32 AM error outright on Okafor's tape and prioritizing the Zurich routing proof.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Fires razor-sharp as Dr. Okafor rejects Penn's Exception #1 coaching claim and pins him directly to Friday's 1:00 PM header disclosure—prompting Penn's ruthless trustee counterstrike.",
                },
            ],
            "who_knows_what": {
                "npc_hannah_okafor": {
                    "knows": [
                        "Miriam produced October 15-16 unredacted, closing Konrad's campus appeal permanently",
                        "Nora's routing log links the 2:40 AM Montpelier receipt upload to Lindqvist's Boston compliance firm",
                        "Three trustees just placed Prof. Gert on administrative leave effective 5:00 PM citing his 2019 reprimand, and AARC merged Saturday noon's hearing",
                    ],
                    "falsely_believes": [
                        "The three trustees who signed Gert's leave order will still honor her independent examiner mandate through Saturday noon",
                    ],
                    "hides": [
                        "Her icy indignation at watching Penn sandbag her hearing with a pre-signed trustee leave order the instant she caught his Boston conduit",
                    ],
                    "must_not_know": [
                        "That Walter Penn is already circulating a Bylaw 14 two-thirds trustee petition to revoke her independent examiner mandate before Saturday noon",
                    ],
                    "nested_tom": [
                        "Okafor believes Walter Penn thinks stripping Gert of his chair will frighten her into softening tomorrow's header inspection",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Walter Penn pulled his sealed 2019 ethics-board reprimand to place him on immediate administrative leave at 5:00 PM",
                        "AARC Chair Dr. Arthur Delaney merged Miriam's Stowe inquiry into Saturday noon's joint trustee hearing",
                    ],
                    "falsely_believes": [
                        "Keeping his 2019 file sealed was protecting the university's reputation rather than shielding the trustee whose nephew he removed",
                    ],
                    "hides": [
                        "The explosive truth inside his sealed 2019 transcript: he removed a senior trustee's nephew for falsifying consent logs",
                    ],
                    "must_not_know": [
                        "That unsealing his 2019 transcript tomorrow could shatter Penn's two-thirds trustee coalition at the cost of his own Emeritus pension supplement",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks he will keep the 2019 details buried to protect his retirement",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Konrad's campus appeal is permanently closed by her unredacted October 15-16 pages",
                        "Prof. Gert loses his Ethics Chair at 5:00 PM over his 2019 file",
                        "AARC Chair Dr. Arthur Delaney merged her Stowe-grant revocation vote into Saturday noon's joint hearing",
                    ],
                    "falsely_believes": [
                        "Dr. Helene Keller's written Basel attestation will automatically be accepted as sworn evidence at Saturday's merged hearing",
                    ],
                    "hides": [
                        "Her sharp grief seeing Prof. Gert punished and Konrad exiled despite telling the whole truth",
                    ],
                    "must_not_know": [
                        "That merging AARC into a trustee hearing allows Dr. Delaney to reject Keller's paper attestation as inadmissible hearsay without live testimony",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she blames him for Dr. Delaney merging Saturday's hearing",
                    ],
                },
            },
            "cause_and_effect": "Miriam enters her unredacted October 15-16 pages and Nora dissolves her pride to expose Penn's Zurich-to-Boston conduit -> Because of that, Dr. Okafor pins Penn to Friday's header hearing while permanently closing Konrad's appeal, and Penn retaliates by stripping Prof. Gert of his chair via his Beat 8/10 2019 reprimand and merging AARC onto Saturday noon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_nora",
                    "obvious_cliche_reaction": "Makes excuses for confronting Ethan before bragging about her server log.",
                    "original_chosen_reaction": "Owns her stung-pride mistake in two stark unsentimental sentences with zero self-pity, then drops the Zurich-to-Boston routing proof cleanly on Okafor's blotter.",
                    "new_light_reframe": "Completes Nora's three-chunk transformation from competitive saboteur to unshakeable scholar.",
                    "voice_fingerprint_check": "Clipped forensic candor ('solely out of my own stung pride', 'relay header routes directly').",
                },
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Explodes in a fiery courtroom monologue defending his 2019 honor.",
                    "original_chosen_reaction": "Takes the five o'clock removal with terrifyingly quiet New England dignity, dropping one razor-calm line hinting that his 2019 file cuts Penn's trustees far harder than him.",
                    "new_light_reframe": "Seeds Beat 51's devastating 2019 unsealing revelation without spilling it prematurely.",
                    "voice_fingerprint_check": "Austere restraint ('pack my study files cleanly', 'survives sunlight').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Stark sobering shock absorbing the full triple blow—permanent exile, Gert's removal, and Miriam's merged Saturday hearing—without retreating into cynicism.",
                    "whole_life_pressure": "Visitor escort stands already at the corridor door waiting to walk him off campus permanently at 4:30 PM.",
                    "sensory_perceptions": {
                        "sight": "Penn's three-trustee administrative leave order lying square across Prof. Gert's blotter; Miriam's pale unyielding profile.",
                        "hearing": "Dr. Okafor declaring his campus appeal permanently closed; Gert's quiet granite warning about 2019 sunlight.",
                        "touch_and_kinesthetics": "Cold wooden rail of the visitor chair rigid behind his shoulders.",
                        "smell": "Wet autumn air through the casement and fresh laser toner.",
                        "taste": "Bitter dry silence.",
                    },
                    "triggered_memories": ["Nora holding up Prof. Gert's sealed 2019 archive printout on the foggy slate balcony in Beat 8."],
                    "emotions": {"surface_emotion": "still cold endurance", "hidden_underlying_emotion": "fierce aching resolve to stay wide awake for Miriam tonight and find the crack in Penn's merged hearing"},
                    "needs": ["Leave campus cleanly without giving Penn a single excuse", "Leave the Route 12 porch lamp burning tonight as promised"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "The Unredacted Methodology Rule burns razor-bright as she realizes Walter Penn tried to undercut her own independent inquiry with back-channel trustee orders.",
                    "whole_life_pressure": "Needs to issue an overnight formal inspection notice locking down Penn's email server headers before Friday morning.",
                    "sensory_perceptions": {
                        "sight": "Nora's printed routing log showing Lindqvist's Boston firm; Penn's pre-signed trustee order on Gert's desk.",
                        "hearing": "Penn calmly announcing Dr. Arthur Delaney's merged Saturday hearing.",
                        "touch_and_kinesthetics": "Brass frame of her glasses cool between her fingers.",
                        "smell": "Rain-chilled oak and fresh ink.",
                        "taste": "Sharp cold focus.",
                    },
                    "triggered_memories": ["Seeing a college board try to silence a department chair halfway through her 2019 Massachusetts audit."],
                    "emotions": {"surface_emotion": "glacial controlled authority", "hidden_underlying_emotion": "cold fierce determination to tear open Penn's server headers tomorrow at one"},
                    "needs": ["Preserve Penn's complete email headers overnight", "Protect the evidentiary conference tomorrow at 1:00 PM"],
                    "intentions": "Issue a formal 10:00 AM Friday server-header preservation notice to university IT tonight.",
                    "internal_monologue": "So Walter Penn brought three trustees into the back room the second my clock pointed at his Boston conduit. Fine. Tonight I subpoena IT's raw server headers directly.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Complete dissolution of Rival Prestige Escalator leaves her cleaner, sharper, and wholly free of performative vanity.",
                    "whole_life_pressure": "Needs to call Tobias tonight to verify whether Gert needs help boxing his study cabinet before five.",
                    "sensory_perceptions": {
                        "sight": "Dr. Okafor rejecting Penn's coaching allegation with one stroke of her pen; Gert taking his leave order with granite calm.",
                        "hearing": "Her own unhedged confession clearing the air before Penn dropped Exhibit Nine.",
                        "touch_and_kinesthetics": "Warmth returning slowly to her chilled fingers.",
                        "smell": "Paper, wool, and damp rain air.",
                        "taste": "Clean relief mixed with sharp anger at Penn.",
                    },
                    "triggered_memories": ["Realizing in Beat 26 that paying the honest price for standing clean beats every rigged prize on earth."],
                    "emotions": {"surface_emotion": "steely clear-eyed fury", "hidden_underlying_emotion": "quiet unshakeable pride at owning her error without flinching"},
                    "needs": ["Help Tobias and Prof. Gert tonight", "Prepare for tomorrow's 1:00 PM header confrontation"],
                    "intentions": "Stay beside Tobias and help Prof. Gert pack his study files before five o'clock.",
                    "internal_monologue": "Penn thought he could trap me with that camera, and when that broke he went straight for Gert's chair. Good. Now none of us has an illusion left.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Old 2019 restraint snapping cleanly into sober readiness to unseal the exact truth the trustees paid to hide.",
                    "whole_life_pressure": "Fifty minutes to clear nineteen years of chair ledgers out of his desk before the locks change at five.",
                    "sensory_perceptions": {
                        "sight": "Three familiar trustee signatures across the bottom of his administrative leave notice.",
                        "hearing": "Rain hammering the tall north casements.",
                        "touch_and_kinesthetics": "Heavy paper of his 2019 reprimand crisp beneath his thumb.",
                        "smell": "Old mahogany dust and damp slate.",
                        "taste": "Dry iron resolve.",
                    },
                    "triggered_memories": ["Signing the 2019 silence stipulation to keep a trustee's nephew's falsified consent logs out of the Boston Globe."],
                    "emotions": {"surface_emotion": "unruffled New England dignity", "hidden_underlying_emotion": "cold lucid readiness to unseal 2019 even if it costs his Emeritus pension supplement"},
                    "needs": ["Box his study archives cleanly before five", "Speak with Miriam and the fellows once the dust settles tomorrow"],
                    "intentions": "Accept Miriam's help packing his study files cleanly before five o'clock.",
                    "internal_monologue": "Walter Penn forgot why those three trustees sealed my 2019 reprimand in the first place. If they want sunlight on Saturday noon, I will bring the whole transcript.",
                },
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Ruthless institutional containment driving him to secure the remaining trustee votes to revoke Dr. Okafor's mandate before Friday afternoon.",
                    "whole_life_pressure": "Must dine with two swing trustees in Burlington tonight to lock in the two-thirds Bylaw 14 vote.",
                    "sensory_perceptions": {
                        "sight": "Prof. Gert standing without raising his voice; Dr. Okafor's cool gaze narrowing onto his folio.",
                        "hearing": "Gert's quiet line about whose 2019 record survives sunlight.",
                        "touch_and_kinesthetics": "Smooth leather flap of his folio clicking shut.",
                        "smell": "Cold rain and oak wax.",
                        "taste": "Dry espresso.",
                    },
                    "triggered_memories": ["Drafting Bylaw 14's two-thirds examiner-revocation clause three years ago during an earlier charter revision."],
                    "emotions": {"surface_emotion": "polished implacable poise", "hidden_underlying_emotion": "brief cold flicker of unease at Gert's calm reaction to the 2019 file"},
                    "needs": ["Secure the final trustee votes for Bylaw 14 before Saturday", "Ensure Dr. Delaney holds the hearsay line against Basel's paper attestation"],
                    "intentions": "Leave for Burlington right after five to meet two swing trustees.",
                    "internal_monologue": "Konrad is permanently off the hill and Gert loses his gavel in fifty minutes. Now lock in the two-thirds Bylaw Fourteen vote tonight before Hannah Okafor puts my Boston headers on the record.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s47},
        "player_handoff": {
            "active_dilemma": "Your Alder Ridge appeal is permanently closed, Prof. Gert has been stripped of his Ethics Chair effective 5:00 PM over his Beat 8/10 sealed 2019 reprimand, and AARC Chair Dr. Arthur Delaney merged Miriam's Stowe-grant revocation vote directly into Saturday noon's joint trustee hearing.",
            "prompt": "Six hours and twenty minutes later at 10:30 PM as heavy autumn rain hammers your off-campus Route 12 cedar cabin and headlights turn down your gravel lane under the porch lamp you left lit, how do you welcome Miriam in out of the storm?",
        },
    }
    beats.append((p47, b47))

    # =========================================================================
    # BEAT 48: Thu Oct 22, 2026 - 10:30 PM | Route 12 Cabin | "Rain on Cedar"
    # ADULT INTIMACY SEQUENCE — PART 1 (50% NON-GRAPHIC SOFT-EROTIC LITERARY PROSE)
    # =========================================================================
    p48 = (
        "Returning off-campus under visitor escort and advancing six hours and twenty minutes into heavy rain-lashed "
        "Thursday night at 10:30 PM, I keep the yellow porch lamp lit above the cedar steps of my Route 12 cabin beside "
        "a low woodstove fire. When Miriam's Subaru headlights sweep across the wet pines and she steps through the "
        "doorway carrying two dry stoneware mugs and the creased white index card from Saturday's overlook after "
        "helping Prof. Gert pack his study, I meet her with zero strategic armor, zero parlor cues, and zero self-pity "
        "about losing Alder Ridge permanently. I take her damp wool coat cleanly off her shoulders, tell her plainly "
        "that choosing her unredacted truth over a campus title was the easiest honest decision I have made in two "
        "years, and stay completely present as she steps into the firelight beside me."
    )
    s48 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Rain drums on cedar. Miriam sets two mugs and the creased white index card onto the sill, stepping close in her cream sweater. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "warm_woodstove_gold_against_rain_lashed_pine_glass",
                "atmosphere": "hushed_unarmored_adult_intimacy_after_act_three_catastrophe",
            },
            cause="Miriam drives down Route 12 alone in the rain to meet Konrad in full unmasked honesty",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_index_card",
            magnitude=25,
            changes={
                "spatial_location": "route12_cabin_pine_windowsill",
                "physical_condition": "creased_white_card_resting_dry_beside_two_mugs",
            },
            cause="Miriam sets the Beat 3/16 inscribed index card cleanly beside their mugs in the firelight",
        ),
        "",
        "MIRIAM",
        "Professor Gert boxed nineteen years of files in fifty minutes without dropping one page. He told me to tell you that watching you sit silent while my October fifteenth notes sealed your campus ban broke the last argument Zurich ever had about what kind of man you are.",
        "I drove down Route Twelve thinking I was supposed to bring a strategy binder and rehearse every legal angle for tomorrow. Instead I brought two dry mugs and that creased white card from the overlook, because I am tired of fighting Walter Penn across oak tables when I just want my hands on you.",
        "Stop standing a polite foot back by the woodstove like you still owe this room an apology. Come here.",
        "",
        "Miriam lifts both warm palms to frame his face, rising smoothly to meet his mouth in a slow, unhurried kiss. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "route12_cabin",
                "emotional": "fierce_luminous_sovereignty -> deep_unarmored_sensual_devotion",
                "physiological": "warm_flushed_unhurried_sensual_closeness",
                "trust_in_konrad": "unshakeable_chosen_intimacy_beyond_institutional_loss",
            },
            cause="Miriam initiates deeply chosen, unhurried adult intimacy free of every parlor trick and institutional shadow",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "suppressed", "intensity_level": "quieted_completely_by_chosen_physical_presence"},
            cause="Full unguarded closeness beside the hearth quiets Miriam's analytical puzzle loop completely",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "cold_devastated_vigilance -> warm_unshielded_presence",
            },
            cause="Konrad meets Miriam's unguarded tenderness completely present with zero tactical distance",
        ),
        "",
        "MIRIAM",
        "Look at me, Konrad. Not the censured fellow, not the man who wrote page four in Zurich. Just you, right here, with the rain loud on the roof and nobody keeping score.",
        "Your palms are warm from the fire, and I have been cold since four o'clock. Slide your hands under the hem of my sweater, right along my waist. Yes... right there. Do not hurry past a single second of this.",
        "",
        "Her fingers slip inside his open flannel collar, warm against his chest as his lips trace slow, lingering kisses along her jaw and the warm hollow above her collarbone.",
        "",
        "MIRIAM",
        "Mmm... right along my throat again, slower. Hear how quiet the room gets when neither of us is guarding a door or weighing the next move?",
        "Ease the knit off my shoulder, Konrad. Let me feel your breath warm right against my neck while the stove burns down low. Your heart is steady against my palm, and for the first time all week I do not want to solve a single riddle in this room.",
        "Tomorrow Walter Penn gets his portal hearing, and Saturday noon they come for everything left on that hill. Let them bring every binder they own. Tonight belongs strictly to the two of us. Stay right against me beside the fire, Konrad, and do not let go until daylight.",
    ])

    b48 = {
        "turn_metadata": {
            "beat_id": 48,
            "scene_title": "Rain on Cedar",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-22T22:30:00Z",
            "in_world_day_label": "Thursday, Oct 22, 2026, 10:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 20 minutes",
            "calendar_check": "Advances monotonically +6h 20m from 2026-10-22T16:10:00Z to 2026-10-22T22:30:00Z; Thursday night at Konrad's rented Route 12 cabin off-campus.",
            "why_cut_here": "Cuts cleanly at the warm sensual threshold of consensual adult intimacy (50% non-graphic soft-erotic literary prose), setting up Beat 49's crisp HBO FADE TO BLACK into Friday morning's psychological and strategic reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam wants unguarded physical and emotional closeness with Konrad after watching him sacrifice his campus future cleanly; Konrad wants to meet her with complete honesty and zero hollow control.",
                    "what_if_they_fail": "If either retreats into guarded analysis or martyrdom, their partnership fractures right before the final forty hours.",
                    "why_now": "Konrad's permanent campus ban and Gert's removal just landed six hours ago, leaving one quiet rain-wrapped night before Friday's portal confrontation.",
                },
                "value_charge_flip": "intimacy_after_sacrifice: bruised_crisis_exhaustion -> unarmored_chosen_closeness",
                "active_opposition_and_clock": "14h 45m until Friday's 1:00 PM portal-header conference; 37h 30m until Saturday noon's merged hearing.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "After sacrificing every institutional shield and watching Penn strike Prof. Gert, Konrad and Miriam face whether what stands between them is durable human belonging or just shared adrenaline under siege.",
            "pressure_and_dilemma": "Choosing genuine unhurried tenderness tonight without hiding behind strategy binders, knowing Friday and Saturday still demand everything they have left.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "suppressed_by_context",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Quieted completely (active -> suppressed) as Miriam chooses raw, unhurried physical presence beside the woodstove with zero lingering puzzle tension.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Rests steady and unthreatened in the background; Konrad honors Exception #1 completely by steering zero words of her upcoming testimony.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "active_latent",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Offscreen in Boston/Vermont, Dr. Okafor transmits her formal overnight server-header inspection order to university IT ahead of Friday morning.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Prof. Gert packed nineteen years of files cleanly before five o'clock",
                        "Konrad absorbed permanent campus exile so her October 15-16 record stayed completely unredacted",
                        "Her attraction and devotion to Konrad stand wholly free of parlor tricks or hidden cues",
                    ],
                    "falsely_believes": [
                        "Dr. Helene Keller's written Basel attestation can simply be read into Saturday's joint record without procedural objection",
                    ],
                    "hides": [
                        "How deeply relieved she feels breathing beside him in a warm room where neither of them is guarding a door",
                    ],
                    "must_not_know": [
                        "That Dr. Hannah Okafor just served university IT an emergency 10:00 AM Friday server-header preservation order",
                    ],
                    "nested_tom": [
                        "Miriam believes Konrad thinks she drove down Route 12 out of guilt over his campus ban",
                    ],
                },
            },
            "cause_and_effect": "Konrad keeps his Route 12 porch lamp lit after absorbing permanent campus exile for Miriam's unredacted record -> Because of that, Miriam drives down through the rain carrying the Beat 3/16 index card and bridges every last inch of distance into unhurried, consenting adult intimacy before Friday's storm.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Gives a solemn melodramatic speech about defeating evil together.",
                    "original_chosen_reaction": "Admits plainly she left the strategy binder behind because she simply wants her hands on him by the fire, guiding the slow physical intimacy with lucid adult certainty.",
                    "new_light_reframe": "Contrasts hollow dominance from Zurich with unhurried, mutually chosen adult warmth and meaning.",
                    "voice_fingerprint_check": "Grounded, intimate, unsentimental warmth ('two dry mugs and that creased card', 'nobody keeping score', 'guarding a door').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Every last vestige of hollow control dissolved cleanly into deep, quiet presence beside the fire.",
                    "whole_life_pressure": "Woodstove logs settled to steady deep red coals requiring one fresh birch split before midnight.",
                    "sensory_perceptions": {
                        "sight": "Soft gold firelight moving across Miriam's throat and cream knit sweater; the creased Beat 3/16 index card dry beside two mugs on the sill.",
                        "hearing": "Heavy rain drumming steady over cedar shakes; Miriam's warm quiet breath beside his jaw.",
                        "touch_and_kinesthetics": "Warmth of her palms resting flat inside his flannel collar; soft knit warming beneath his hands along her waist.",
                        "smell": "Birch woodsmoke, rain-clean wool, and warm skin.",
                        "taste": "Warm lips and clean evening air.",
                    },
                    "triggered_memories": ["Standing in the quiet attic on Tuesday night realizing hollow mastery never once felt like honest stillness."],
                    "emotions": {"surface_emotion": "unhurried grounded warmth", "hidden_underlying_emotion": "deep quiet certainty that losing a title was worth every second of this room"},
                    "needs": ["Stay fully present beside Miriam until daylight", "Wake sharp for Friday's evidentiary conference"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Unfinished Hypothesis Loop drops completely silent beneath real, unconditioned physical closeness.",
                    "whole_life_pressure": "Left her phone charging face-down inside her coat pocket on the peg by the door.",
                    "sensory_perceptions": {
                        "sight": "Low amber stove glow reflecting warm along Konrad's cheekbone and dark flannel collar.",
                        "hearing": "Rain rushing down the cedar eaves; quiet crackle of settling birch wood.",
                        "touch_and_kinesthetics": "Warmth of his mouth tracing slow below her jaw and across her collarbone; firm steady palms along her waist.",
                        "smell": "Cedar resin, woodsmoke, and clean flannel.",
                        "taste": "Warm unhurried closeness.",
                    },
                    "triggered_memories": ["Writing 'No parlor tricks. No scores kept. Still choosing the room.' across the white card on Saturday's windy bench."],
                    "emotions": {"surface_emotion": "warm unguarded desire", "hidden_underlying_emotion": "fierce luminous peace knowing she chose this man completely free"},
                    "needs": ["Stay held close beside the fire until dawn", "Wake clear-headed for Friday's final push"],
                    "intentions": "Stay beside Konrad through the rain-wrapped night without checking a single clock.",
                    "internal_monologue": "No puzzles left to solve tonight, no doors left to guard. Just firelight, rain on cedar, and the man who paid full price so neither of us had to lie.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_hannah_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "The Unredacted Methodology Rule drives her late-night administrative precision from her Montpelier inn desk.",
                    "whole_life_pressure": "Desk lamp buzzing softly in her inn room while she signs the university IT preservation order.",
                    "sensory_perceptions": {
                        "sight": "Signed 10:00 AM Friday IT server-header inspection order gleaming under her brass travel lamp.",
                        "hearing": "Heavy October rain hitting Montpelier slate roofs.",
                        "touch_and_kinesthetics": "Fountain pen steady in her right hand.",
                        "smell": "Fresh ink and hot chamomile.",
                        "taste": "Warm chamomile.",
                    },
                    "triggered_memories": ["Catching a university counsel trying to backdate an external email folder in 2017."],
                    "emotions": {"surface_emotion": "austere nocturnal focus", "hidden_underlying_emotion": "quiet cold satisfaction locking down the raw server headers before Penn wakes"},
                    "needs": ["Serve university IT electronically tonight", "Convene Tobias, Nora, Miriam, and Penn at 1:00 PM Friday with Konrad patched in via speakerphone"],
                    "intentions": "Transmit the 10:00 AM IT preservation order and notify Tobias by 7:00 AM sharp.",
                    "internal_monologue": "Walter Penn thought removing Prof. Gert would stall my clock. Let him try explaining raw server headers tomorrow at one.",
                    "offscreen_activity": "From her Montpelier inn desk, Dr. Hannah Okafor transmits a formal 10:00 AM Friday server-header preservation order directly to Alder Ridge IT and schedules a 1:00 PM pre-hearing evidentiary conference.",
                },
            ],
        },
        "screenplay_beat": {"script": s48},
        "player_handoff": {
            "active_dilemma": "In the rain-wrapped Route 12 cabin, every trace of guarded strategy melts into deeply chosen, unarmored intimacy beside the hearth fire—while outside, Dr. Hannah Okafor just signed an emergency overnight IT header order ahead of Friday.",
            "prompt": "Staying close beside Miriam through the storm until crisp Friday daylight breaks at 7:15 AM, execute a clean fade-to-black into the morning-after reckoning beside the creased index card.",
        },
    }
    beats.append((p48, b48))

    return beats


def build_beats_49_to_52() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 49-52."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 49: Fri Oct 23, 2026 - 7:15 AM | Route 12 Cabin | "Morning After the Fire"
    # ADULT INTIMACY SEQUENCE — PART 2 (50% CRISP HBO FADE TO BLACK -> AFTERMATH)
    # =========================================================================
    p49 = (
        "Staying close beside Miriam through the rain-wrapped night until gray Friday dawn clears the pines, I let "
        "a crisp fade-to-black carry us eight hours and forty-five minutes forward to 7:15 AM inside the quiet Route "
        "12 cabin. Setting two steaming mugs of black coffee on the pine sill beside the creased white index card "
        "from Saturday's overlook as Miriam pulls on her wool sweater cleanly in the morning light, I ask her straight "
        "what procedural trap she just spotted inside Dr. Arthur Delaney merging tomorrow's AARC inquiry into Walter "
        "Penn's trustee hearing, right as her phone begins ringing on the pine table."
    )
    s49 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Pale silver Friday light filters through wet pines. Steam rises from two mugs beside the creased white index card as Miriam pulls her cream wool sweater neat at the cuffs. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "pale_silver_friday_morning_light_through_wet_pines",
                "atmosphere": "lucid_morning_after_reckoning_turning_to_final_battle",
            },
            cause="Crisp morning light replaces Thursday's rainstorm as Konrad and Miriam confront Friday's final push",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "emotional": "deep_unarmored_sensual_devotion -> luminous_razor_morning_clarity",
                "clothing_appearance": "cream_wool_sweater_neat_over_dark_trousers",
            },
            cause="Morning-after stillness settles into grounded love and sudden sharp forensic realization about AARC's merger",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "warm_unshielded_presence -> sharp_clear_eyed_friday_focus",
            },
            cause="Konrad moves cleanly from unguarded morning warmth into Friday's decisive evidentiary push",
        ),
        "",
        "MIRIAM",
        "Seven-fifteen, dry mugs filled, and for the first time since Monday I woke up without a single shadow from Zurich sitting on my chest. Watching you let October fifteenth burn your own campus appeal yesterday settled the last doubt I ever had about you, Konrad.",
        "Which is why my brain just clicked wide awake five minutes ago about Dr. Arthur Delaney merging AARC into Walter Penn's Saturday trustee hearing. Think like a procedural predator for ten seconds: why merge an anthropological ethics review onto a university trustee docket?",
        "Because under joint trustee evidentiary rules, a signed foreign letter without live cross-examination can be ruled inadmissible hearsay. Walter Penn is not just grabbing the gavel; he is setting up Dr. Delaney to throw Dr. Helene Keller's written Basel attestation straight off the table tomorrow noon.",
        "",
        "Miriam's phone vibrates sharply against the scarred pine tabletop. She taps speaker cleanly, setting it down between the two coffee mugs as Tobias's brisk, caffeinated voice fills the quiet room. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "north_hall_foyer",
                "emotional": "austere_sovereign_resolve -> electric_urgent_momentum",
                "knowledge_gained": "dr_okafor_served_10am_it_header_preservation_order_and_scheduled_1pm_conference_patching_konrad_by_phone",
            },
            cause="Tobias receives Dr. Okafor's 7:00 AM notice locking down Penn's raw server headers for 1:00 PM Friday",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "knowledge_gained": "dr_okafor_subpoenaed_raw_it_server_headers_and_set_1pm_conference_with_konrad_on_speaker",
            },
            cause="Miriam learns Dr. Okafor bypassed Penn overnight via university IT",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "knowledge_gained": "dr_okafor_preserved_raw_it_headers_and_invited_konrad_via_speakerphone_at_1pm_friday",
            },
            cause="Konrad learns Dr. Okafor's Unredacted Methodology Rule drove an overnight IT preservation order",
        ),
        "",
        "TOBIAS (OVER SPEAKER)",
        "Miriam, tell me you are awake and near Konrad's cabin, because Dr. Hannah Okafor did not sleep a wink last night either.",
        "At eleven-thirty PM she bypassed Walter Penn entirely and served Alder Ridge IT with an emergency ten o'clock preservation order pulling Penn's raw incoming email server headers from Wednesday morning directly off the campus mail relay.",
        "Even better, she just emailed Nora, Miriam, Penn, and me convening a formal pre-hearing evidentiary conference at one o'clock sharp today, and she explicitly ordered a speakerphone line patched straight out to Konrad off-campus as a noticed witness. Penn did not buy her, Miriam. She is coming for his Boston conduit in six hours.",
        "",
        "MIRIAM",
        "Good. Tell Nora to bring her routing printout clean and tell Professor Gert not to leave town. Konrad and I just caught Penn's second trap for tomorrow noon: merging AARC lets Delaney toss Helene Keller's written Basel attestation as hearsay unless we get live Swiss testimony by Saturday. One o'clock on the bridge, Tobias. Let us see what IT pulls off Walter's server.",
    ])

    b49 = {
        "turn_metadata": {
            "beat_id": 49,
            "scene_title": "Morning After the Fire",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-23T07:15:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026, 7:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 45 minutes",
            "calendar_check": "Advances monotonically +8h 45m via crisp HBO FADE TO BLACK from 2026-10-22T22:30:00Z to 2026-10-23T07:15:00Z; Friday morning off-campus with 28h 45m left until Saturday noon.",
            "why_cut_here": "Cuts right after the unhurried morning-after reckoning resolves Miriam's last Zurich shadow, exposes Penn's hearsay trap against Dr. Keller's written Basel attestation, and delivers Dr. Okafor's explosive overnight IT server-header order ahead of Friday's 1:00 PM evidentiary conference.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want to uncover why Penn merged AARC onto the trustee docket and find live leverage before Saturday noon; Dr. Okafor wants Penn's unedited raw IT headers on the table at 1:00 PM.",
                    "what_if_they_fail": "Delaney throws out Keller's paper attestation as hearsay tomorrow noon and Penn's trustees kill the seminar.",
                    "why_now": "Six hours until Dr. Okafor's 1:00 PM header conference and less than twenty-nine hours until Saturday noon.",
                },
                "value_charge_flip": "momentum: post_gert_despair -> razor_clear_counteroffensive_against_dual_trap",
                "active_opposition_and_clock": "5h 45m until Friday's 1:00 PM IT-header conference; 28h 45m until Saturday noon's merged hearing.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Even as Dr. Okafor strikes back with an overnight IT server-header order validating trg_open_charter_mirror, Miriam realizes Penn's merged Saturday venue threatens to invalidate Dr. Helene Keller's written Basel attestation as hearsay.",
            "pressure_and_dilemma": "They must both expose Penn's Zurich-to-Boston conduit at 1:00 PM AND somehow secure live sworn Swiss corroboration before Saturday noon while Konrad remains permanently barred from campus.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "suppressed_by_context",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Remains calm and unhurried in the morning-after clarity; Miriam's sharp realization about the hearsay trap stems cleanly from sovereign ethnographic/procedural intellect.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "active_latent",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Holds steady ahead of tomorrow's AARC opening statement; Miriam immediately sees that Exception #2 ('bars Miriam from entering Dr. Helene Keller's sworn Basel attestation') is exactly what Penn's hearsay trap aims to trigger!",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Fires decisively offscreen overnight as Dr. Okafor bypasses Walter Penn to subpoena raw campus IT server headers directly for 1:00 PM.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Merging AARC onto the trustee docket lets Dr. Arthur Delaney exclude Dr. Helene Keller's written Basel attestation as inadmissible hearsay without live Swiss testimony",
                        "Dr. Hannah Okafor served Alder Ridge IT an emergency 10:00 AM server-header preservation order and set a 1:00 PM conference with Konrad patched in via speakerphone",
                    ],
                    "falsely_believes": [
                        "Exposing Penn's raw IT server headers at 1:00 PM will force the trustees to back off Dr. Okafor cleanly",
                    ],
                    "hides": [
                        "How profoundly steady she feels waking beside Konrad without a single ounce of suspicion left between them",
                    ],
                    "must_not_know": [
                        "That Walter Penn already collected six of seven trustee signatures overnight to revoke Dr. Okafor's examiner mandate under Bylaw 14",
                    ],
                    "nested_tom": [
                        "Miriam believes Dr. Okafor thinks Walter Penn has already played his last procedural card",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Dr. Okafor bypassed Penn to subpoena raw Wednesday email headers from campus IT at 10:00 AM",
                        "Miriam identified the merged-hearing hearsay trap threatening Dr. Keller's written Basel attestation",
                    ],
                    "falsely_believes": [
                        "The university trustees will remain neutral until Dr. Okafor publishes her final report tomorrow",
                    ],
                    "hides": [
                        "His deep relief hearing Miriam sound steady and completely unafraid on the phone from Route 12",
                    ],
                    "must_not_know": [
                        "That Walter Penn is only one trustee signature away from triggering Exception #2 on Dr. Okafor via Bylaw 14",
                    ],
                    "nested_tom": [
                        "Tobias believes Nora thinks Penn will try to stall IT's header handover until after one o'clock",
                    ],
                },
            },
            "cause_and_effect": "Unarmored night beside the hearth clears the last shadow of Zurich -> Because of that, Miriam wakes clear-eyed enough to spot Penn's AARC hearsay trap just as Tobias reports Dr. Okafor bypassed Penn overnight via campus IT for a 1:00 PM Friday conference.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Lingers in romantic small talk ignoring the ticking Saturday clock.",
                    "original_chosen_reaction": "Names the emotional peace of waking beside Konrad in two grounded sentences, then pivots razor-sharp straight into diagnosing Penn's joint-hearing hearsay trap.",
                    "new_light_reframe": "Fuses earned intimacy directly into peak intellectual clarity without sentimentality.",
                    "voice_fingerprint_check": "Crisp analytical poise ('procedural predator', 'inadmissible hearsay', 'throw Basel's attestation off the table').",
                },
                {
                    "character_id": "npc_tobias",
                    "obvious_cliche_reaction": "Apologizes awkwardly for interrupting Miriam's morning at Konrad's cabin.",
                    "original_chosen_reaction": "Acknowledges her location in half a brisk clause and fires straight into Okafor's 10:00 AM IT preservation order with pure trial-room adrenaline.",
                    "new_light_reframe": "Respects adult autonomy and accelerates the Friday countdown cleanly.",
                    "voice_fingerprint_check": "Rapid courtroom momentum ('bypassed Walter Penn entirely', 'campus mail relay', 'coming for his Boston conduit').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded, clear-headed steadiness completely untethered from ego—focused solely on breaking Penn's hearsay trap and protecting Miriam and the seminar.",
                    "whole_life_pressure": "Needs to brew a second pot of coffee and lay out his Route 12 phone charger before the 1:00 PM speakerphone bridge.",
                    "sensory_perceptions": {
                        "sight": "Silver morning mist clinging to wet pine needles outside the glass; Miriam fastening her wool cuffs beside the creased Beat 3/16 index card.",
                        "hearing": "Tobias's bright rapid voice crackling cleanly over the pine tabletop speaker.",
                        "touch_and_kinesthetics": "Warm stoneware mug resting steady in his palm.",
                        "smell": "Fresh black coffee, cooled wood ash, and crisp wet pine.",
                        "taste": "Clean dark coffee.",
                    },
                    "triggered_memories": ["Dr. Helene Keller bowing her silver head once on Wednesday's portico before stepping into her Burlington sedan."],
                    "emotions": {"surface_emotion": "sharp rested composure", "hidden_underlying_emotion": "fierce protective resolve to secure live Swiss corroboration without asking Keller for a single personal favor"},
                    "needs": ["Hold Dr. Okafor's 1:00 PM evidentiary bridge steady", "Convene Prof. Gert, Tobias, Nora, and Miriam at dusk to solve the live Swiss witness requirement"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Unfinished Hypothesis Loop stays quiet while her genuine scholarly intuition cuts straight through Delaney's merged-hearing trap.",
                    "whole_life_pressure": "Must drive back up Route 12 by 11:30 AM to pick up her Stowe cooperative binder before Okafor's 1:00 PM session.",
                    "sensory_perceptions": {
                        "sight": "Konrad watching her calmly across the steaming mugs; her creased white index card resting flat beside his wrist.",
                        "hearing": "Tobias announcing Okafor's 10:00 AM IT preservation order.",
                        "touch_and_kinesthetics": "Soft warm wool of her sweater settled cleanly over her shoulders.",
                        "smell": "Black coffee, cedar planks, and damp morning air.",
                        "taste": "Warm clean coffee.",
                    },
                    "triggered_memories": ["Reading Dr. Helene Keller's crisp red-wax attestation letter on Wednesday morning thinking paper alone would settle AARC."],
                    "emotions": {"surface_emotion": "luminous razor poise", "hidden_underlying_emotion": "deep grounded certainty standing beside Konrad on completely open ground"},
                    "needs": ["Confront Penn's IT headers at 1:00 PM", "Find a lawful way to secure live Swiss testimony before Saturday noon"],
                    "intentions": "Finish coffee with Konrad, drive cleanly back up the ridge, and walk into Okafor's 1:00 PM session beside Nora and Tobias.",
                    "internal_monologue": "Hannah Okafor actually went straight over Penn's head to IT. Now if we can break Penn's hearsay trap on Basel's attestation before Saturday noon, Martin Lindqvist loses everything.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Completely free of any artificial bind, energized by watching genuine institutional process bite back against Walter Penn.",
                    "whole_life_pressure": "Already drank three cups of dining-hall coffee since six-thirty waiting for Okafor's clerk to post the 1:00 PM agenda.",
                    "sensory_perceptions": {
                        "sight": "Okafor's stamped 10:00 AM IT preservation order glowing on his laptop screen in North Hall.",
                        "hearing": "Miriam's clear voice naming Penn's hearsay trap over speaker.",
                        "touch_and_kinesthetics": "Warm phone pressed briskly against his ear.",
                        "smell": "Radiator dust and sharp dining-hall roast.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Watching an appellate judge subpoena raw metadata during his summer clerkship in Burlington."],
                    "emotions": {"surface_emotion": "electric trial-ready focus", "hidden_underlying_emotion": "sharp admiration for Miriam catching the hearsay trap before he did"},
                    "needs": ["Brief Nora and Prof. Gert immediately", "Prepare clean cross-questions for Penn's 1:00 PM header production"],
                    "intentions": "Meet Nora in the library at 9:00 AM to cross-check IT's raw header export before Okafor convenes at one.",
                    "internal_monologue": "Miriam is dead right about hearsay under joint trustee rules. One o'clock we hammer Penn's Boston conduit, and tonight we solve Basel.",
                    "offscreen_activity": "Tobias briefs Nora on Dr. Okafor's 10:00 AM IT header order and prepares the pre-hearing evidentiary binder for 1:00 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": s49},
        "player_handoff": {
            "active_dilemma": "Miriam caught Penn's hidden hearsay trap aimed at disqualifying Dr. Helene Keller's written Basel attestation tomorrow noon, while Dr. Hannah Okafor bypassed Penn overnight via campus IT to convene a 1:00 PM Friday evidentiary conference.",
            "prompt": "Six hours later at 1:15 PM, patched strictly via brass speakerphone from your Route 12 cabin into the ethics chamber as Dr. Okafor lays campus IT's raw Wednesday email headers beside Nora's routing log, how do you press Walter Penn before he unveils his Bylaw 14 counterstrike?",
        },
    }
    beats.append((p49, b49))

    # =========================================================================
    # BEAT 50: Fri Oct 23, 2026 - 1:15 PM | Ethics Chamber | "The Unredacted Conduit"
    # =========================================================================
    p50 = (
        "Advancing six hours to 1:15 PM as Dr. Hannah Okafor's pre-hearing evidentiary conference reaches full heat "
        "inside the ethics chamber while I stay strictly off-campus on the Route 12 speakerphone bridge, I let campus "
        "IT's raw Wednesday server headers and Nora's routing printout speak without theatrical flourishes. When the "
        "authenticated relay timestamps confirm that Martin Lindqvist's Boston compliance firm emailed Walter Penn both "
        "the October fifteenth Montpelier coffee receipt and the draft wording of Miriam's AARC contamination petition "
        "at two-forty AM Wednesday, nearly six hours before Bern's ruling even opened, I ask Dr. Okafor calmly on the "
        "record whether an institutional counsel who colludes with a federally investigated Swiss office to smear a "
        "student's fieldwork holds clean legal standing to hold Section Nine receivership for one more hour."
    )
    s50 = "\n".join([
        "INT. SECOND-FLOOR ETHICS SEMINAR ROOM - AFTERNOON",
        "",
        "Cold Friday glare cuts across the oak table. Konrad's voice clears off the brass speakerphone as Dr. Hannah Okafor lays campus IT's stamped raw server log beside Nora's routing printout. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_ethics_chamber",
            magnitude=50,
            changes={
                "lighting": "stark_cold_friday_afternoon_glare_across_oak",
                "atmosphere": "explosive_pre_hearing_showdown_over_raw_it_conduit_headers",
            },
            cause="Campus IT's raw server headers prove Penn coordinated with Lindqvist's Boston firm six hours before Bern ruled",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_conduit_audit_log",
            magnitude=75,
            changes={
                "ownership_possession": "npc_hannah_okafor_authenticated_against_campus_it_mail_relay",
                "spatial_location": "ethics_chamber_dr_okafor_blotter",
                "functional_or_digital_state": "campus_it_verified_240am_wednesday_inbound_relay_from_lindqvist_boston_firm_carrying_montpelier_receipt_and_draft_aarc_petition",
            },
            cause="Campus IT's raw mail-relay headers authenticate Nora's routing audit in full",
        ),
        "",
        "DR. HANNAH OKAFOR",
        "Mr. Lindner's question sits squarely on my tape, Walter, and campus IT just closed the factual argument completely. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_charter_mirror",
            trigger_id="trg_open_charter_mirror",
            targets=["npc_hannah_okafor"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "verified_penn_lindqvist_pre_ruling_collusion_on_raw_it_headers"},
            cause="Campus IT's raw server headers prove Walter Penn received Lindqvist's Montpelier receipt and draft AARC petition six hours before Bern ruled",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_hannah_okafor",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "cold_incisive_command -> icy_unsparing_judgment",
                "knowledge_gained": "campus_it_confirmed_penn_received_montpelier_receipt_and_draft_aarc_petition_from_lindqvist_boston_firm_at_240am_wednesday",
            },
            cause="Dr. Okafor verifies raw IT proof of Penn's pre-ruling collusion with Zurich's Boston firm",
        ),
        "At two-forty Wednesday morning, nearly six hours before Bern's tribunal even connected, Martin Lindqvist's Boston compliance firm transmitted both the Montpelier coffee receipt and a draft copy of Ms. Hale's AARC contamination petition directly into your inbox. You did not stumble onto an independent receivership emergency, Walter. You staged one alongside a federally investigated Swiss office. Unless you show extraordinary cause, I am recommending immediate termination of Section Nine receivership tomorrow noon.",
        "",
        "NORA",
        "Notice how quiet the room gets when raw mail-relay timestamps replace polished memos, Mr. Penn. Same Boston firm that sat inside my Econometrica referee metadata six days ago, and every routing hop just cleared campus IT verification.",
        "",
        "Walter Penn unfastens his brass folio latch slowly and slides two formal notices across the oak toward Dr. Okafor and Miriam. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_walter_penn",
            magnitude=75,
            changes={
                "location": "ethics_chamber",
                "emotional": "ruthless_institutional_counterstrike -> glacial_endgame_command",
                "knowledge_gained": "okafor_intends_to_recommend_terminating_section_9_unless_revoked_by_bylaw_14",
            },
            cause="Cornered by raw IT headers, Penn deploys both Bylaw 14's two-thirds revocation petition and Delaney's hearsay ruling",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_bylaw_14_petition",
            magnitude=100,
            changes={
                "ownership_possession": "npc_walter_penn_served_to_npc_hannah_okafor",
                "spatial_location": "ethics_chamber_oak_table",
                "functional_or_digital_state": "bylaw_14_trustee_petition_bearing_six_of_seven_required_signatures_to_revoke_dr_okafor_examiner_mandate",
            },
            cause="Penn unveils a Bylaw 14 trustee petition one signature short of triggering Exception #2 to revoke Dr. Okafor's mandate",
        ),
        "",
        "WALTER PENN",
        "Save the victory speech, Dr. Okafor. Read Trustee Bylaw Fourteen, filed with the board secretary at eleven this morning. Six trustees have already signed a formal petition to revoke your independent examiner mandate prior to tomorrow's vote, one single signature short of the required two-thirds majority.",
        "And Ms. Hale, read page two from AARC Chair Dr. Arthur Delaney: under merged hearing rules, Dr. Helene Keller's written Basel attestation is formally excluded as inadmissible hearsay unless a primary Swiss signatory appears live for cross-examination tomorrow at noon. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "ethics_chamber",
                "emotional": "luminous_razor_morning_clarity -> stark_braced_urgency",
                "knowledge_gained": "delaney_formally_excluded_keller_written_attestation_as_hearsay_and_penn_has_six_of_seven_bylaw_14_votes",
            },
            cause="Miriam sees both Penn's Bylaw 14 strike against Okafor and Delaney's formal hearsay exclusion of Basel's paper letter",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "knowledge_gained": "penn_holds_six_of_seven_bylaw_14_votes_against_okafor_and_delaney_ruled_keller_letter_hearsay",
            },
            cause="Over speakerphone from Route 12, Konrad hears both endgame threats lock onto Saturday noon",
        ),
        "",
        "MIRIAM",
        "You really think excluding a Swiss foundation seal on a technicality erases June cooperative affidavits signed in Stowe, Walter? Put Delaney's hearsay order on the docket cleanly. We have twenty-two hours until noon.",
        "",
        "TOBIAS",
        "Six of seven signatures means you still do not have your two-thirds majority, Walter, and Dr. Okafor's IT header log just landed on the formal record. Conference adjourned until tomorrow noon, unless you care to explain why you are terrified of one Boston examiner reading your inbox aloud.",
    ])

    b50 = {
        "turn_metadata": {
            "beat_id": 50,
            "scene_title": "The Unredacted Conduit",
            "location_id": "loc_ethics_chamber",
            "in_world_timestamp": "2026-10-23T13:15:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026, 1:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "6 hours",
            "calendar_check": "Advances monotonically +6h 00m from 2026-10-23T07:15:00Z to 2026-10-23T13:15:00Z; Friday 1:15 PM evidentiary conference with Konrad lawfully patched via speakerphone from Route 12.",
            "why_cut_here": "Cuts at peak Act III crisis: Dr. Okafor verifies Penn's 2:40 AM collusion with Lindqvist's Boston firm and recommends killing Section 9, yet Penn counters instantaneously with a 6-of-7 Bylaw 14 trustee petition threatening Exception #2 on Okafor's mandate AND Dr. Delaney's formal ruling excluding Dr. Keller's paper attestation as hearsay.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Dr. Okafor and the fellows want IT's raw server headers to terminate Section 9 receivership immediately; Walter Penn wants one final trustee vote to fire Okafor under Bylaw 14 while Delaney strips Miriam's Basel shield via hearsay.",
                    "what_if_they_fail": "If Penn gets one more trustee signature, Exception #2 terminates Okafor's mandate and suppresses her IT header report; without live Swiss testimony, AARC revokes Miriam's Stowe grant.",
                    "why_now": "22 hours and 45 minutes left until Saturday noon's joint hearing.",
                },
                "value_charge_flip": "evidentiary_breakthrough: winning_raw_it_proof -> dual_procedural_execution_clock",
                "active_opposition_and_clock": "Penn needs only 1 more trustee signature for Bylaw 14 (Exception #2 on Dr. Okafor); Basel's written attestation formally excluded unless a live Swiss witness appears Saturday noon.",
                "someone_behaves_badly": "Walter Penn responds to hard IT proof of pre-ruling collusion not with contrition, but by threatening to fire the independent examiner mid-audit.",
            },
            "core_problem": "Proving Penn's collusion cleanly on raw IT server headers pushed Walter Penn straight to his nuclear option: firing the referee (Dr. Okafor) via Bylaw 14 Exception #2 while disqualifying Miriam's written Basel proof via hearsay.",
            "pressure_and_dilemma": "With less than twenty-three hours left, the coalition must somehow break Penn's six-trustee Bylaw 14 bloc AND produce live sworn Swiss testimony before Saturday noon.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "suppressed_by_context",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Remains quiet beside Miriam's sharp sovereign focus as Delaney's formal hearsay exclusion lands squarely on her desk.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "THREATENED BY EXCEPTION #2: Dr. Delaney's formal ruling excluding Keller's paper attestation threatens to block Miriam from entering Basel's testimony unless she secures live sworn Swiss participation before Saturday noon.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "PEAK FIRING vs. EXCEPTION #2 THREAT: Dr. Okafor verifies Penn's 2:40 AM Boston-firm collusion and moves to terminate receivership—prompting Penn to unveil 6 of 7 trustee signatures toward triggering Exception #2 ('two-thirds majority revokes examiner mandate').",
                },
            ],
            "who_knows_what": {
                "npc_hannah_okafor": {
                    "knows": [
                        "Campus IT raw headers confirm Lindqvist's Boston firm sent Penn the Montpelier receipt and draft AARC petition at 2:40 AM Wednesday",
                        "Walter Penn already gathered six of seven trustee signatures toward revoking her examiner mandate under Bylaw 14",
                    ],
                    "falsely_believes": [
                        "The trustee Bylaw 14 vote cannot occur before Saturday noon's scheduled joint hearing",
                    ],
                    "hides": [
                        "Her icy determination to warn Tobias immediately if Penn tries to reschedule the Bylaw 14 vote ahead of noon",
                    ],
                    "must_not_know": [
                        "That Walter Penn intends tonight to move the Bylaw 14 revocation vote up to 11:30 AM Saturday",
                    ],
                    "nested_tom": [
                        "Okafor believes Walter Penn thinks she will resign quietly tonight rather than face a public revocation vote",
                    ],
                },
                "npc_walter_penn": {
                    "knows": [
                        "Dr. Okafor verified the 2:40 AM Boston-firm email headers and intends to terminate Section 9 receivership",
                        "He holds six of seven required trustee signatures for Bylaw 14 and Delaney excluded Keller's written attestation as hearsay",
                    ],
                    "falsely_believes": [
                        "Prof. Gert will never unseal his 2019 transcript at the cost of his own Emeritus pension supplement",
                    ],
                    "hides": [
                        "That Martin Lindqvist is preparing to board an overnight flight from Zurich to testify in person beside Dr. Delaney tomorrow",
                    ],
                    "must_not_know": [
                        "That Prof. Gert plans to drive down to Konrad's Route 12 cabin at dusk carrying his personal bound copy of the 2019 transcript",
                    ],
                    "nested_tom": [
                        "Penn believes Prof. Gert thinks administrative leave removed his last leverage over the Board of Trustees",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Campus IT authenticated Penn's 2:40 AM collusion with Lindqvist's Boston firm",
                        "Penn holds 6 of 7 Bylaw 14 votes to fire Dr. Okafor and Delaney formally excluded Keller's written Basel attestation as hearsay",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist will remain in Zurich facing Dr. Lukas Meier's federal tampering inquiry rather than flying back to Vermont",
                    ],
                    "hides": [
                        "Her sharp alarm realizing both Exception #2 clauses on Okafor and her own AARC defense just hit the same Saturday clock",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist is boarding a red-eye into Burlington tonight",
                    ],
                    "nested_tom": [
                        "Miriam believes Dr. Helene Keller thinks Bern's two-year censure bars her from helping Miriam live on Saturday",
                    ],
                },
            },
            "cause_and_effect": "Campus IT raw headers authenticate Nora's routing log and drive Dr. Okafor to recommend killing Section 9 -> Because of that, Walter Penn deploys his 6-of-7 Bylaw 14 trustee petition threatening Exception #2 on Okafor AND Dr. Delaney's formal hearsay exclusion of Keller's paper attestation.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_okafor",
                    "obvious_cliche_reaction": "Explodes angrily at Penn's corruption and bangs her gavel.",
                    "original_chosen_reaction": "Reads the 2:40 AM IT mail-relay proof with chilled surgical precision and recommends immediate termination of Section 9 on the tape.",
                    "new_light_reframe": "Makes Penn's instant Bylaw 14 retaliation hit like a thunderbolt.",
                    "voice_fingerprint_check": "Clinical accreditation authority ('closed the factual argument completely', 'staged one alongside a federally investigated Swiss office').",
                },
                {
                    "character_id": "npc_walter_penn",
                    "obvious_cliche_reaction": "Stammers excuses about not realizing who sent the email.",
                    "original_chosen_reaction": "Doesn't even bother denying the Boston email; calmly opens his brass latch and puts six trustee signatures plus Delaney's hearsay ruling square on the oak.",
                    "new_light_reframe": "Shows raw institutional power fighting dirty without losing its tailored polish.",
                    "voice_fingerprint_check": "Ice-cold corporate finality ('Save the victory speech', 'one single signature short', 'excluded as inadmissible hearsay').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Instant strategic clarity hearing both Exception #2 threats lock simultaneously over the Route 12 speakerphone.",
                    "whole_life_pressure": "Seated alone at his scarred Route 12 pine table staring at a blank waiver sheet beside his phone.",
                    "sensory_perceptions": {
                        "sight": "Cold October clouds drifting low across the Route 12 clearing outside his cabin window.",
                        "hearing": "Penn's dry corporate baritone reciting 'six trustees' and 'inadmissible hearsay' through the phone speaker.",
                        "touch_and_kinesthetics": "Cool black fountain pen resting flat beside his palm.",
                        "smell": "Cold coffee and cedar plank.",
                        "taste": "Dry alert stillness.",
                    },
                    "triggered_memories": ["Prof. Gert saying quietly at 4:10 PM yesterday that we will see whose 2019 record actually survives sunlight."],
                    "emotions": {"surface_emotion": "razor cold calculation", "hidden_underlying_emotion": "fierce resolve to sign away every claim to Alder Ridge tonight if it clears the room for Miriam and Gert"},
                    "needs": ["Convene Prof. Gert, Tobias, Nora, and Miriam off-campus at dusk", "Reach Dr. Helene Keller in Basel without violating Bern's two-year censure"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah_okafor",
                    "entity_type": "human",
                    "unconscious_effects": "The Unredacted Methodology Rule steels her completely against Penn's Bylaw 14 intimidation—she will not resign one minute early.",
                    "whole_life_pressure": "Has to call her Boston firm partner at four to warn him this Vermont audit just turned into a full-board brawl.",
                    "sensory_perceptions": {
                        "sight": "Six crisp ink signatures along the bottom of Penn's Bylaw 14 sheet.",
                        "hearing": "Tobias reminding Penn sharply that six is still short of seven.",
                        "touch_and_kinesthetics": "Heavy stamped IT server log solid beneath her left palm.",
                        "smell": "Dry oak and crisp ink.",
                        "taste": "Sharp bitter resolve.",
                    },
                    "triggered_memories": ["Surviving a hostile board vote in 2019 by keeping every raw timestamp locked in duplicate."],
                    "emotions": {"surface_emotion": "unblinking glacial poise", "hidden_underlying_emotion": "cold professional fury at Penn attempting to fire her mid-report"},
                    "needs": ["Keep her IT server-header exhibit sealed on the permanent docket", "Watch closely for any back-channel move by Penn to change tomorrow's vote clock"],
                    "intentions": "Preserve duplicate certified copies of the IT headers and monitor the board secretary's filings tonight.",
                    "internal_monologue": "Six of seven signatures means Walter Penn is spending his Friday evening hunting one nervous trustee. Good. Let him hunt—I am keeping my eyes glued to the board docket all night.",
                },
                {
                    "character_id": "npc_walter_penn",
                    "entity_type": "human",
                    "unconscious_effects": "Pure endgame tunnel vision—determined to crush Okafor's report before a single journalist or accreditor reads the 2:40 AM Boston header.",
                    "whole_life_pressure": "Board chair waiting on Line Two to confirm whether tomorrow's Bylaw 14 vote can be moved ahead of noon.",
                    "sensory_perceptions": {
                        "sight": "Miriam reading Dr. Delaney's hearsay exclusion with pale fierce composure; Nora staring hard at his folio.",
                        "hearing": "Tobias calling adjournment before Penn can add another word.",
                        "touch_and_kinesthetics": "Warm brass latch of his red-tabbed folio closing clean.",
                        "smell": "Fresh bond paper and cold corridor air.",
                        "taste": "Dry winter mint.",
                    },
                    "triggered_memories": ["Martin Lindqvist confirming quietly by encrypted line this morning that he can make a Burlington arrival by Saturday dawn."],
                    "emotions": {"surface_emotion": "smooth unbothered authority", "hidden_underlying_emotion": "sharp urgent need to move the Bylaw 14 vote to 11:30 AM before Okafor speaks"},
                    "needs": ["Lock the seventh trustee signature tonight", "Move the Bylaw 14 vote up to 11:30 AM Saturday"],
                    "intentions": "Return straight to his office to lock the seventh trustee vote and coordinate Martin Lindqvist's morning arrival.",
                    "internal_monologue": "Okafor put the Boston header on tape. That settles it—we move Bylaw Fourteen to eleven-thirty tomorrow morning and let Martin walk straight into Delaney's noon session in person.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Ten-Percent Witness Standard locks hard onto preventing Delaney's hearsay ruling from silencing Basel's empirical proof.",
                    "whole_life_pressure": "Promised to drive Prof. Gert down to Konrad's Route 12 cabin at dusk since Gert's night vision hates Route 12 in sleet.",
                    "sensory_perceptions": {
                        "sight": "Dr. Arthur Delaney's crisp embossed AARC crest atop the formal hearsay exclusion.",
                        "hearing": "Konrad's calm breathing audible faintly through the brass speakerphone.",
                        "touch_and_kinesthetics": "Cold edge of the exclusion sheet crisp against her thumb.",
                        "smell": "Old oak varnish and damp wool.",
                        "taste": "Dry crisp urgency.",
                    },
                    "triggered_memories": ["Dr. Helene Keller saying on Wednesday's granite step that Bern did not tie her pen regarding Martin's cheap smear."],
                    "emotions": {"surface_emotion": "braced incisive stillness", "hidden_underlying_emotion": "fierce urgent determination to reach Helene Keller before Zurich closes for the night"},
                    "needs": ["Drive Prof. Gert, Tobias, and Nora down to Route 12 at dusk", "Secure live sworn Swiss testimony before Saturday noon"],
                    "intentions": "Collect Prof. Gert right after five and convene their final war council at Konrad's cabin.",
                    "internal_monologue": "My morning guess was dead right—Delaney just tossed Helene's written letter as hearsay, and Penn is one trustee vote from firing Okafor. Tonight at Route Twelve we pull out everything left.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly free of rival pride—burning with clean intellectual satisfaction watching her routing proof hold up against IT's raw relay logs.",
                    "whole_life_pressure": "Needs to verify whether Basel's board session breaks before midnight Zurich time (6:00 PM Vermont).",
                    "sensory_perceptions": {
                        "sight": "Campus IT's green verification seal stamped cleanly across her 2:40 AM routing audit.",
                        "hearing": "Penn dodging her Econometrica metadata reference completely.",
                        "touch_and_kinesthetics": "Warm laptop shell resting under her forearm.",
                        "smell": "Laser toner and crisp paper.",
                        "taste": "Clean black tea.",
                    },
                    "triggered_memories": ["Printing Martin Lindqvist's Econometrica referee metadata six days ago in the administration alcove."],
                    "emotions": {"surface_emotion": "dry barbed satisfaction", "hidden_underlying_emotion": "sharp urgent calculation on how to break Penn's seventh trustee vote"},
                    "needs": ["Check the six trustees on Penn's Bylaw 14 list against Alder Ridge's 2019 board roster", "Drive down to Route 12 with Tobias at dusk"],
                    "intentions": "Cross-reference the six Bylaw 14 signatories against the 2019 board list before meeting Prof. Gert at Route 12.",
                    "internal_monologue": "Wait a second—look at signature number four on Penn's Bylaw Fourteen sheet. Let me check the 2019 trustee roster before we drive down to Route Twelve.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Pure constitutional trial instinct operating at peak speed without a shred of hesitation.",
                    "whole_life_pressure": "Vermont Bar Ethics Counsel acknowledged his step-off email cleanly at noon; his license is safe.",
                    "sensory_perceptions": {
                        "sight": "Six inked signatures staring up from Penn's Bylaw 14 sheet.",
                        "hearing": "Dr. Okafor's crisp confirmation that raw IT logs verified the 2:40 AM relay.",
                        "touch_and_kinesthetics": "Heavy yellow legal pad tucked solid under his arm.",
                        "smell": "Cold hall air and oak.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Prof. Gert mentioning his 2019 record surviving sunlight twenty-one hours ago."],
                    "emotions": {"surface_emotion": "sharp combative poise", "hidden_underlying_emotion": "focused urgency to hear what Prof. Gert is finally willing to unseal tonight"},
                    "needs": ["Meet Prof. Gert at Route 12 at 6:45 PM", "Build an airtight parliamentary counter-motion for Saturday"],
                    "intentions": "Walk out with Miriam and Nora and prepare for the 6:45 PM Route 12 war council.",
                    "internal_monologue": "Six of seven means one cracked trustee kills Penn's Bylaw Fourteen vote dead. And I have a strong hunch Prof. Gert knows exactly which name on that sheet will blink first.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s50},
        "player_handoff": {
            "active_dilemma": "Campus IT proved Penn colluded with Lindqvist's Boston firm six hours before Bern ruled, pushing Dr. Okafor to recommend killing Section 9—yet Penn unveiled 6 of 7 Bylaw 14 trustee signatures to fire Okafor under Exception #2 AND Delaney formally excluded Keller's written Basel attestation as hearsay.",
            "prompt": "Five and a half hours later at dusk (6:45 PM) inside your off-campus Route 12 cabin, when Prof. Gert, Miriam, Tobias, and Nora all drive down off the mountain carrying Gert's bound 2019 transcript, what irreversible sacrifice do you lay on the pine table and what call do you place to Basel?",
        },
    }
    beats.append((p50, b50))

    # =========================================================================
    # BEAT 51: Fri Oct 23, 2026 - 6:45 PM | Route 12 Cabin | "The Last Clean Denominator"
    # =========================================================================
    p51 = (
        "Advancing five hours and thirty minutes to dusk at 6:45 PM as Prof. Gert, Miriam, Tobias, and Nora gather "
        "around the scarred pine table inside my off-campus Route 12 cabin, I set a freshly signed, irrevocable "
        "permanent waiver of any appeal against my Alder Ridge suspension squarely beside Miriam's Stowe consent "
        "dataset so Walter Penn cannot taint tomorrow's hearing as a personal vendetta on my behalf. After Prof. Gert "
        "breaks open the true 2019 story behind his sealed reprimand to shatter Penn's six-vote Bylaw 14 coalition, "
        "I dial Dr. Helene Keller's direct Basel board line on speaker, asking for zero help, zero reversal, and zero "
        "favors for myself, and putting one clean request on open ground: join tomorrow's AARC audio bridge live "
        "alongside Dr. Brunner's verification so Delaney's hearsay trick dies before noon."
    )
    s51 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - EVENING",
        "",
        "Dusk blue settles behind dark pines. Around the pine table sit Prof. Gert, Tobias, Nora, and Miriam beside Konrad's signed appeal waiver and Gert's gray 2019 transcript. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_konrad_appeal_waiver",
            magnitude=100,
            changes={
                "ownership_possession": "pc_konrad_signed_irrevocably_on_cabin_table",
                "spatial_location": "route12_cabin_pine_table",
                "functional_or_digital_state": "signed_irrevocable_permanent_waiver_of_any_alder_ridge_suspension_appeal",
            },
            cause="Konrad signs away any appeal of his Alder Ridge suspension permanently so Penn cannot paint Saturday as a personal vendetta",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_2019_unsealed_transcript",
            magnitude=100,
            changes={
                "ownership_possession": "npc_prof_gert_laid_open_on_cabin_pine_table",
                "spatial_location": "route12_cabin_pine_table",
                "functional_or_digital_state": "complete_2019_ethics_transcript_proving_gert_removed_trustee_nephew_for_falsifying_consent_logs",
            },
            cause="Prof. Gert places his personal copy of the sealed 2019 transcript onto the table, revealing the true scandal behind Beat 8's reprimand",
        ),
        "",
        "PROF. GERT",
        "Your irrevocable waiver strips Walter Penn's favorite smear right out of his mouth, Konrad. Now let me put my own cost beside yours on this pine board. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=75,
            changes={
                "location": "route12_cabin",
                "emotional": "stark_wounded_steely_silence -> austere_unyielding_liberation",
                "social_relational": "commits_to_unsealing_2019_transcript_at_cost_of_emeritus_pension_supplement",
            },
            cause="Gert commits to unsealing his 2019 transcript knowing it will likely cost his Emeritus pension supplement",
        ),
        "Nora already caught signature number four on Penn's Bylaw Fourteen sheet: trustee Arthur Caldwell. In 2019 I did not bury misconduct; I threw Caldwell's nephew off an ethics grant for falsifying human-subjects consent sheets, and Caldwell's faction slapped me with a sealed procedural reprimand to keep his family name out of the Boston papers. Unsealing this transcript tomorrow breaks my silence clause and probably costs me my Emeritus pension supplement. It also splits Penn's six-trustee vote straight down the middle.",
        "",
        "TOBIAS",
        "Wait, Caldwell signed Penn's revocation petition assuming you would stay quiet to protect your pension, Professor? Hand me that binder right now. One copy entered onto the board docket tomorrow morning kills Penn's seventh signature cold.",
        "",
        "NORA",
        "Basel line just picked up. Quiet, everyone, midnight in Zurich and Dr. Keller answered on the second ring.",
        "",
        "The speakerphone clicks crisp with Dr. Helene Keller's patrician Swiss voice. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_helene_keller",
            magnitude=75,
            changes={
                "location": "basel_foundation_study_over_speakerphone",
                "emotional": "austere_sovereign_farewell -> razor_exacting_alliance",
                "knowledge_gained": "delaney_ruled_written_basel_attestation_hearsay_and_konrad_signed_irrevocable_campus_waiver",
            },
            cause="Dr. Keller learns Konrad waived his own appeal permanently and Delaney ruled her written Basel attestation hearsay",
        ),
        "",
        "DR. HELENE KELLER (OVER SPEAKER)",
        "Do not waste breath apologizing for the hour, Konrad. My board session closed forty minutes ago, and I just read Dr. Delaney's cheap hearsay ruling myself. Bern forbids me from spending one franc on you, yet Bern cannot bar Basel's director from testifying live under oath regarding our own 2021-to-2024 ledger.",
        "Better yet, Dr. Heinrich Brunner himself agreed twenty minutes ago to sit beside my microphone at six o'clock Swiss time tomorrow, your noon, to verify his January 2025 release live on the AARC audio bridge.",
        "I have one strict condition, however, and it belongs strictly to Miriam Hale. Before Basel and Dr. Brunner open our line tomorrow noon, Miriam must read her own unredacted October fifteenth methodology and her ten-percent autonomy standard onto the joint record herself, proving zero European patrons scripted a word of her Stowe fieldwork.",
        "",
        "Miriam lifts her chin cleanly toward the speakerphone. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "route12_cabin",
                "emotional": "stark_braced_urgency -> incandescent_sovereign_readiness",
                "knowledge_gained": "dr_helene_keller_and_retired_dr_heinrich_brunner_will_testify_live_on_saturday_noon_aarc_bridge",
            },
            cause="Securing live sworn testimony from both Keller and retired Dr. Brunner locks Miriam's sovereign opening statement into place",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_sisyphus_curiosity",
            trigger_id="trg_sisyphus_curiosity",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "suppressed -> active", "intensity_level": "aligned_with_ten_percent_witness_standard_for_live_saturday_testimony"},
            cause="Keller's sovereign condition re-activates Miriam's empirical fire in live alignment with The Ten-Percent Witness Standard",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_ten_percent_witness_rule",
            trigger_id="trg_ten_percent_witness_rule",
            targets=["npc_miriam"],
            magnitude=50,
            changes={"activation_status": "firing", "intensity_level": "primed_for_sovereign_opening_statement_ahead_of_live_basel_bridge"},
            cause="Miriam accepts Keller's condition cleanly, locking The Ten-Percent Witness Standard onto tomorrow noon's live opening statement",
        ),
        "",
        "MIRIAM",
        "Done, Dr. Keller. Zero scripts, zero patrons, zero trimmed commas. Tomorrow noon I read October fifteenth and my ten-percent standard into the record myself, and then Dr. Brunner buries Martin Lindqvist's smear for good.",
    ])

    b51 = {
        "turn_metadata": {
            "beat_id": 51,
            "scene_title": "The Last Clean Denominator",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-23T18:45:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026, 6:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 30 minutes",
            "calendar_check": "Advances monotonically +5h 30m from 2026-10-23T13:15:00Z to 2026-10-23T18:45:00Z; Friday dusk war council off-campus with 17h 15m left until Saturday noon.",
            "why_cut_here": "Cuts right as every irreversible cost locks onto the pine table—Konrad's irrevocable appeal waiver, Prof. Gert's 2019 transcript risking his Emeritus pension to fracture Penn's Bylaw 14 vote, and Dr. Helene Keller plus retired Dr. Heinrich Brunner committing to live Saturday AARC testimony conditioned on Miriam's unscripted Beat 1 ten-percent opening.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The five allies want to shatter Penn's Bylaw 14 coalition and defeat Delaney's hearsay exclusion; Keller wants sovereign proof that Miriam speaks for herself before committing Basel and Dr. Brunner live.",
                    "what_if_they_fail": "Penn fires Okafor, suppresses the IT headers, and AARC strips Miriam's Stowe grant.",
                    "why_now": "Basel's midnight board session just closed and Saturday noon's joint hearing hits in seventeen hours.",
                },
                "value_charge_flip": "endgame_leverage: cornered_without_shield -> costly_irreversible_counterstrike_armed",
                "active_opposition_and_clock": "17h 15m until Saturday noon; Prof. Gert risking his Emeritus pension; Konrad's campus career permanently waived.",
                "someone_behaves_badly": "null",
            },
            "core_problem": "Defeating a rigged institutional coalition without reverting to covert tricks demands real personal sacrifice from every senior figure in the room: Konrad's permanent waiver and Gert's Emeritus pension.",
            "pressure_and_dilemma": "Even with live testimony from Keller and Dr. Brunner secured and Gert's 2019 transcript aimed straight at trustee Arthur Caldwell, Walter Penn still controls campus scheduling tonight.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "RE-ACTIVATED IN HARMONIOUS COLLISION WITH trg_ten_percent_witness_rule: Miriam's empirical fire snaps back active directly alongside her sovereign Ten-Percent Witness Standard as Dr. Brunner enters the Saturday picture.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Miriam accepts Keller's strict sovereign condition verbatim, neutralizing Delaney's Exception #2 hearsay threat by locking in live Basel and Brunner testimony.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "active_latent",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "Offscreen in Montpelier, Dr. Okafor watches the board secretary's late-Friday docket like a hawk.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": [
                        "Trustee Arthur Caldwell signed Penn's Bylaw 14 petition assuming Gert's 2019 silence clause holds",
                        "Unsealing the 2019 transcript exposes Caldwell's nephew falsifying consent logs and likely costs Gert his Emeritus pension supplement",
                        "Konrad signed an irrevocable waiver of any Alder Ridge suspension appeal",
                    ],
                    "falsely_believes": [
                        "He has until Saturday noon to enter the 2019 transcript onto the trustee docket",
                    ],
                    "hides": [
                        "His quiet relief at finally telling the truth about 2019 after seven silent years",
                    ],
                    "must_not_know": [
                        "That Walter Penn is moving the Bylaw 14 vote up to 11:30 AM Saturday",
                    ],
                    "nested_tom": [
                        "Gert believes trustee Arthur Caldwell thinks a retired professor will never sacrifice his pension for four graduate fellows",
                    ],
                },
                "npc_miriam": {
                    "knows": [
                        "Dr. Helene Keller and retired Dr. Heinrich Brunner will join Saturday noon's AARC audio bridge live",
                        "Keller conditioned their live testimony on Miriam reading her own unredacted October 15 methodology and Beat 1 ten-percent standard aloud first",
                        "Konrad signed an irrevocable waiver of his Alder Ridge appeal and Gert is unsealing 2019 at real pension cost",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist is pinned down in Zurich facing Dr. Lukas Meier's federal investigation",
                    ],
                    "hides": [
                        "Her fierce quiet awe at watching five people choose unrigged truth over every institutional carrot on earth",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist is boarding an overnight red-eye flight into Burlington tonight to appear in person Saturday",
                    ],
                    "nested_tom": [
                        "Miriam believes Martin Lindqvist thinks she will be too rattled by Delaney's hearsay ruling to reach Dr. Brunner in time",
                    ],
                },
                "npc_helene_keller": {
                    "knows": [
                        "Dr. Delaney excluded her written Basel attestation as hearsay",
                        "Konrad waived his campus appeal irrevocably and asked for zero personal favors",
                        "Retired Dr. Heinrich Brunner agreed to testify live beside her at 6:00 PM Swiss / 12:00 PM Vermont Saturday",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist is still inside his Zurich office preparing his Bern tampering defense",
                    ],
                    "hides": [
                        "Her genuine rare admiration seeing Konrad finally trade his own ego completely for honest science",
                    ],
                    "must_not_know": [
                        "That Martin Lindqvist boarded a red-eye to Burlington to testify in person at Alder Ridge tomorrow",
                    ],
                    "nested_tom": [
                        "Keller believes Miriam thinks European patrons only testify when their own ledger is at risk",
                    ],
                },
            },
            "cause_and_effect": "Konrad signs his irrevocable campus appeal waiver and Prof. Gert commits to unsealing his Beat 8/10 2019 transcript naming trustee Arthur Caldwell's nephew -> Because of that, Dr. Helene Keller and retired Dr. Heinrich Brunner commit to live Saturday AARC testimony conditioned on Miriam reading her Beat 1 ten-percent methodology unscripted.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Turns out his 2019 reprimand was a harmless clerical misunderstanding.",
                    "original_chosen_reaction": "Reveals an authentic, costly institutional wound: he threw trustee Caldwell's nephew off an ethics grant for falsifying consent sheets, took a silence reprimand, and now puts his own Emeritus pension supplement on the chopping block to shatter Penn's Bylaw 14 bloc.",
                    "new_light_reframe": "Pays off Beat 8 and Beat 10 forty-three beats later with devastating HBO weight.",
                    "voice_fingerprint_check": "Dry New England candor ('put my own cost beside yours on this pine board', 'breaks my silence clause').",
                },
                {
                    "character_id": "npc_helene_keller",
                    "obvious_cliche_reaction": "Warmly rescues Konrad and promises to overturn his Bern censure.",
                    "original_chosen_reaction": "Honors Bern's censure strictly, brings retired Dr. Brunner live to the microphone, and imposes a razor-sharp sovereignty test on Miriam herself.",
                    "new_light_reframe": "Keeps Keller's patrician edge intact and elevates Miriam as the sovereign voice of the Finale.",
                    "voice_fingerprint_check": "Swiss patrician precision ('one franc on you', 'six o'clock Swiss time', 'zero European patrons scripted a word').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet peace signing away his last claim to Alder Ridge—seeing genuine mutual belonging and earned craft accomplish what covert leverage never could.",
                    "whole_life_pressure": "Woodstove burning steady while sleet begins clicking faintly on the outer pine eaves.",
                    "sensory_perceptions": {
                        "sight": "His inked signature drying on the irrevocable appeal waiver beside Prof. Gert's thick gray 2019 transcript; Miriam's bright steady face.",
                        "hearing": "Dr. Helene Keller's crisp Swiss voice promising retired Dr. Heinrich Brunner live at noon tomorrow.",
                        "touch_and_kinesthetics": "Solid rough grain of the pine table under both wrists.",
                        "smell": "Birch smoke, wet wool, and steep black tea.",
                        "taste": "Clean warm tea.",
                    },
                    "triggered_memories": ["Walking into the seminar library eight nights ago believing subtle acoustic nudges were the cleanest lever in any room."],
                    "emotions": {"surface_emotion": "austere unarmored poise", "hidden_underlying_emotion": "deep sober gratitude seeing Gert, Tobias, Nora, Miriam, and Keller stand without a single string attached"},
                    "needs": ["Help organize every exhibit cleanly before midnight", "Prepare Miriam and Tobias for whatever final move Walter Penn tries before Saturday"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Seven years of sealed institutional compromise finally lifting as he lays his 2019 truth in daylight.",
                    "whole_life_pressure": "Called his wife Ruth before driving down; she told him cleanly not to let Caldwell buy his silence twice.",
                    "sensory_perceptions": {
                        "sight": "Gray-bound 2019 ethics transcript open beside Konrad's irrevocable appeal waiver.",
                        "hearing": "Tobias asking for the binder with razor trial urgency.",
                        "touch_and_kinesthetics": "Warm wool cardigan snug over his aching shoulders.",
                        "smell": "Woodsmoke and old archival paper.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["His wife Ruth telling him an hour ago that a pension bought with silence tastes sour anyway."],
                    "emotions": {"surface_emotion": "granite quiet liberation", "hidden_underlying_emotion": "deep sober affection for the four fellows gathered around this off-campus pine table"},
                    "needs": ["Help Tobias draft the parliamentary unsealing notice cleanly tonight", "Be ready at the campus gates before Saturday's docket opens"],
                    "intentions": "Stay through late evening helping Tobias index the 2019 exhibits cleanly.",
                    "internal_monologue": "Ruth was right. Seven years is long enough to carry Arthur Caldwell's dirt in a locked drawer. Tomorrow we lay it straight on the oak.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "The Unfinished Hypothesis Loop and The Ten-Percent Witness Standard snap into clean, luminous alignment—turning tomorrow's opening statement into the defining work of her life.",
                    "whole_life_pressure": "Needs to verify her Stowe cooperative affidavits and October 15 leaves sit in matching page order before midnight.",
                    "sensory_perceptions": {
                        "sight": "Konrad's signed waiver drying quietly beside Gert's gray 2019 binder; Nora grinning thinly over the speakerphone.",
                        "hearing": "Dr. Helene Keller naming retired Dr. Heinrich Brunner live on Saturday's bridge.",
                        "touch_and_kinesthetics": "Smooth brass clasp of her leather journal warm beneath her fingertips.",
                        "smell": "Cedar, black tea, and faint autumn sleet on the panes.",
                        "taste": "Clean focused air.",
                    },
                    "triggered_memories": ["Her Beat 1 words in the seminar library: 'The remaining ten percent is the part that actually matters.'"],
                    "emotions": {"surface_emotion": "incandescent calm resolve", "hidden_underlying_emotion": "fierce proud certainty that tomorrow noon they can win on completely honest ground"},
                    "needs": ["Finalize her unscripted opening outline tonight", "Stay alert for any overnight move by Penn"],
                    "intentions": "Work beside Tobias, Nora, Gert, and Konrad through late evening locking every exhibit into sequence.",
                    "internal_monologue": "Dr. Heinrich Brunner himself live beside Helene Keller at noon, and Arthur Caldwell's 2019 cover-up blowing Penn's trustee coalition apart. Tomorrow we finish what began in the library.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Pure constitutional craftsmanship humming at full pitch as he folds Gert's 2019 transcript straight into Saturday's parliamentary defense.",
                    "whole_life_pressure": "Left his phone ringer turned loud on the pine table in case Dr. Okafor's clerk posts any late docket change.",
                    "sensory_perceptions": {
                        "sight": "Trustee Arthur Caldwell's 2019 conflict documentation open inside Gert's gray binder.",
                        "hearing": "Miriam's clear fearless reply to Dr. Keller.",
                        "touch_and_kinesthetics": "Heavy fountain pen moving crisp across yellow legal paper.",
                        "smell": "Woodsmoke and old archival ink.",
                        "taste": "Bitter strong tea.",
                    },
                    "triggered_memories": ["First reading Alder Ridge's founding charter as a first-year fellow wondering whether anyone still enforced it."],
                    "emotions": {"surface_emotion": "sharp trial-lawyer fire", "hidden_underlying_emotion": "deep quiet reverence watching Prof. Gert put his pension on the table for the seminar"},
                    "needs": ["Draft the unsealing motion and Caldwell conflict notice cleanly tonight", "Watch for any late clerk filing from Walter Penn"],
                    "intentions": "Spend the next four hours locking every parliamentary motion with Gert and Nora.",
                    "internal_monologue": "Arthur Caldwell is signature number four on Bylaw Fourteen. The minute this 2019 conflict notice hits the trustees' hands, Penn loses his majority in five seconds flat.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Wholly unburdened by status envy—pure crisp econometric discipline driving their final assembly.",
                    "whole_life_pressure": "Her laptop battery sits at twelve percent and she needs an extension cord near the stove.",
                    "sensory_perceptions": {
                        "sight": "Every verified exhibit stacking clean across the pine planks.",
                        "hearing": "Keller hanging up with crisp Swiss finality.",
                        "touch_and_kinesthetics": "Warmth of the woodstove radiating steady across the small cabin.",
                        "smell": "Birch ash, paper, and damp pine.",
                        "taste": "Sharp black tea.",
                    },
                    "triggered_memories": ["Deleting Econometrica's lure on Sunday night and discovering how light clean ground feels."],
                    "emotions": {"surface_emotion": "razor dry focus", "hidden_underlying_emotion": "deep unsentimental belonging among the four people around this table"},
                    "needs": ["Index IT's 2:40 AM header chain beside Gert's 2019 binder", "Verify Basel's audio dial-in credentials"],
                    "intentions": "Stay at Route 12 through late evening locking down the digital exhibit packet.",
                    "internal_monologue": "Konrad waived his appeal, Gert laid his pension on the pine, and Dr. Brunner is calling in live from Basel. Walter Penn has no idea what is walking up his stairs tomorrow.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s51},
        "player_handoff": {
            "active_dilemma": "Every irreversible stake is locked onto the Route 12 pine table—your permanent campus appeal waiver, Prof. Gert's unsealed 2019 transcript risking his Emeritus pension against trustee Arthur Caldwell, and Dr. Helene Keller plus retired Dr. Heinrich Brunner committed live for Saturday noon.",
            "prompt": "Four and a half hours later at 11:15 PM as freezing October sleet clicks against the cabin glass and every exhibit sits sealed for tomorrow—twelve hours and forty-five minutes before noon—how do you take Dr. Hannah Okafor's sudden late-night warning call to Tobias's phone?",
        },
    }
    beats.append((p51, b51))

    # =========================================================================
    # BEAT 52: Fri Oct 23, 2026 - 11:15 PM | Route 12 Cabin | "Eve of the Joint Hearing"
    # CHUNK 5 CLIFFHANGER — EVE OF SEASON 1 FINALE (BEATS 53-64)
    # =========================================================================
    p52 = (
        "Advancing four hours and thirty minutes to 11:15 PM as freezing October sleet clicks steady against the dark "
        "Route 12 cabin panes and every final exhibit sits stacked clean on the pine table beside the creased white "
        "index card, my signed irrevocable appeal waiver, Prof. Gert's unsealed 2019 transcript, Nora's IT-verified "
        "conduit log, and Miriam's unredacted October fifteenth pages, I pour one final round of hot tea as Prof. "
        "Gert prepares to head home for four hours of sleep. When Tobias's phone rings suddenly on the pine board "
        "displaying Dr. Hannah Okafor's direct Montpelier number, I nod once for Tobias to put her straight on "
        "speaker so all five of us hear whatever last-minute move Walter Penn just filed before midnight."
    )
    s52 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "October sleet ticks on dark glass. Beside four binders, Konrad's signed appeal waiver, and the creased white index card, Tobias puts Dr. Hannah Okafor straight on speaker. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=50,
            changes={
                "lighting": "dying_woodstove_glow_against_sleeting_midnight_glass",
                "atmosphere": "electric_eve_of_joint_hearing_cliffhanger_with_irreversible_stakes_locked",
            },
            cause="Dr. Okafor's 11:15 PM emergency warning transforms Saturday morning into a dual-front sprint",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_open_charter_mirror",
            trigger_id="trg_open_charter_mirror",
            targets=["npc_hannah_okafor"],
            magnitude=75,
            changes={"activation_status": "firing", "intensity_level": "racing_penns_accelerated_1130am_bylaw_14_exception_2_vote"},
            cause="Penn accelerates the Bylaw 14 vote to 11:30 AM Saturday, putting Exception #2 thirty minutes ahead of AARC's noon opening",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_hannah_okafor",
            magnitude=50,
            changes={
                "location": "montpelier_inn_over_speakerphone",
                "emotional": "icy_unsparing_judgment -> urgent_tactical_warning",
                "knowledge_gained": "penn_moved_bylaw_14_revocation_vote_to_1130am_saturday_and_lindqvist_boarded_overnight_flight_to_burlington",
            },
            cause="Dr. Okafor intercepts Penn's 11:02 PM board schedule change and Lindqvist's in-person witness filing",
        ),
        "",
        "DR. HANNAH OKAFOR (OVER SPEAKER)",
        "Do not interrupt and write both times down cleanly, Mr. Marsh. Eleven-oh-two PM electronic notice from the board secretary: Walter Penn just secured a special quorum waiver moving the Bylaw Fourteen vote to revoke my examiner mandate up to eleven-thirty tomorrow morning, thirty full minutes before AARC opens at noon.",
        "If he gets one swing trustee to sign before eleven-thirty, my mandate dies on the floor and my IT server-header report never enters the permanent record. Second, read AARC's eleven-ten witness amendment: Dr. Martin Lindqvist himself boarded an overnight flight out of Zurich three hours ago, landing in Burlington at dawn to testify in person beside Dr. Arthur Delaney at noon. Be ready before eleven, all of you. Good night.",
        "",
        "The line clicks dead. Prof. Gert lifts his gray 2019 binder off the pine board cleanly. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_prof_gert",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "austere_unyielding_liberation -> granite_dawn_readiness",
                "knowledge_gained": "bylaw_14_vote_moved_to_1130am_and_lindqvist_arriving_in_person_saturday",
            },
            cause="Prof. Gert locks onto delivering his 2019 Caldwell conflict filing before 11:00 AM",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_martin_lindqvist",
            magnitude=75,
            changes={
                "location": "overnight_zurich_to_burlington_flight",
                "emotional": "cornered_lethal_ice -> scorched_earth_in_person_reckoning",
                "knowledge_gained": "bylaw_14_vote_accelerated_to_1130am_and_he_will_testify_in_person_beside_dr_delaney_at_noon",
            },
            cause="Martin Lindqvist boards an overnight transatlantic flight to confront Miriam and Alder Ridge in person at Saturday noon",
        ),
        "",
        "PROF. GERT",
        "Eleven-thirty sharp. That means Tobias and I hand Arthur Caldwell's 2019 transcript straight to the full trustee table at eleven o'clock on the dot, before Walter even calls roll. Let Caldwell explain his nephew's falsified consent logs before he touches Dr. Okafor's mandate.",
        "",
        "TOBIAS",
        "And Nora and I get our IT header exhibit certified into the faculty senate register by ten-thirty so even if Bylaw Fourteen passes, the proof stays public forever. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "sharp_trial_lawyer_fire -> cold_battle_ready_clarity",
                "knowledge_gained": "bylaw_14_vote_moved_to_1130am_and_lindqvist_landing_burlington_at_dawn",
            },
            cause="Tobias locks Saturday's 10:30 AM and 11:00 AM pre-vote filing schedule",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "razor_dry_focus -> icy_unsentimental_resolve",
                "knowledge_gained": "lindqvist_flying_back_in_person_and_bylaw_14_moved_to_1130am",
            },
            cause="Nora braces for Martin Lindqvist's return in person tomorrow noon",
        ),
        "",
        "NORA",
        "Martin Lindqvist actually flew back across the Atlantic while Bern has a federal tampering file open on his desk? That means he is terrified of what Dr. Brunner says at noon. Fine. Let him walk up those granite steps in the sleet and meet an unrigged room.",
        "",
        "Miriam snaps her leather journal shut beside the creased white index card and Konrad's signed waiver. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=75,
            changes={
                "location": "route12_cabin",
                "emotional": "incandescent_sovereign_readiness -> stark_unblinking_finale_resolve",
                "knowledge_gained": "bylaw_14_moved_to_1130am_and_lindqvist_testifying_in_person_beside_delaney_at_noon",
            },
            cause="Miriam locks eyes with Konrad twelve hours before Penn's 11:30 AM vote and Lindqvist's noon return",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "emotional": "austere_unarmored_poise -> razor_eve_of_finale_stillness",
                "knowledge_gained": "bylaw_14_vote_at_1130am_saturday_and_lindqvist_landing_burlington_at_dawn_to_testify_in_person",
            },
            cause="Konrad faces the final twelve hours barred from campus as Penn accelerates Bylaw 14 and Lindqvist flies in",
        ),
        "",
        "MIRIAM",
        "Twelve hours and fifteen minutes, Konrad. Your campus seat is waived, Professor Gert's pension is on the block, Walter Penn wants Dr. Okafor dead by eleven-thirty, and Martin Lindqvist lands in Burlington at dawn to face me in person. You cannot step inside that chamber tomorrow, yet every single person walking up that hill is carrying open truth you paid full price to keep clean. How do we close the loop before eleven-thirty strikes?",
    ])

    b52 = {
        "turn_metadata": {
            "beat_id": 52,
            "scene_title": "Eve of the Joint Hearing",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2026-10-23T23:15:00Z",
            "in_world_day_label": "Friday, Oct 23, 2026, 11:15 PM",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 30 minutes",
            "calendar_check": "Advances monotonically +4h 30m from 2026-10-23T18:45:00Z to 2026-10-23T23:15:00Z—exactly 62 hours into the 72-hour window, landing cleanly on the sleeting eve of Saturday's 11:30 AM Bylaw 14 vote and 12:00 PM Joint Trustee / AARC Hearing.",
            "why_cut_here": "Cuts on the defining Chunk 5 / Act III cliffhanger for Chunk 6 Season Finale: every irreversible sacrifice is locked onto the pine table (Konrad's appeal waiver, Gert's pension-risking 2019 transcript, Nora's IT conduit log, Miriam's unredacted October 15 journal & Beat 3/16 index card), right as Dr. Okafor warns that Penn accelerated Bylaw 14 to 11:30 AM and Martin Lindqvist boarded an overnight flight to testify in person beside Dr. Delaney at noon.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "All five allies want to shatter Penn's accelerated 11:30 AM Bylaw 14 vote and defeat Lindqvist's in-person noon AARC assault; Penn and Lindqvist want to kill Okafor's mandate at 11:30 AM and bury Miriam's Stowe grant before Dr. Brunner speaks.",
                    "what_if_they_fail": "Okafor is fired at 11:30 AM via Exception #2, Section 9 receivership locks in permanently, Gert loses both chair and pension, and Lindqvist destroys Miriam's doctorate at noon.",
                    "why_now": "12 hours and 15 minutes until Penn's accelerated 11:30 AM Bylaw 14 vote; Lindqvist lands in Burlington at dawn.",
                },
                "value_charge_flip": "eve_of_finale: prepared_for_noon -> ambushed_by_1130am_vote_and_lindqvist_in_person_return",
                "active_opposition_and_clock": "12h 15m until Penn's accelerated 11:30 AM Bylaw 14 revocation vote; 12h 45m until Saturday noon's Joint Trustee & AARC Hearing with Martin Lindqvist physically present.",
                "someone_behaves_badly": "Walter Penn files an 11:02 PM Friday quorum waiver trying to kill Dr. Okafor's mandate thirty minutes before AARC even opens.",
            },
            "core_problem": "Konrad is permanently barred from setting foot inside tomorrow's chamber—forcing everything built across fifty-two beats to stand or fall on the sovereign agency of Miriam, Prof. Gert, Tobias, Nora, Dr. Okafor, and live Swiss testimony against Penn and Lindqvist in person.",
            "pressure_and_dilemma": "With 12 hours and 15 minutes until 11:30 AM, Konrad must help choreograph a completely transparent, unmanipulated final morning from off-campus while Martin Lindqvist flies straight into Burlington for a face-to-face reckoning.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_sisyphus_curiosity",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "Locked razor-sharp alongside trg_ten_percent_witness_rule as Miriam braces to confront Martin Lindqvist face-to-face at noon.",
                },
                {
                    "trigger_id": "trg_ten_percent_witness_rule",
                    "status": "firing",
                    "targets": ["npc_miriam"],
                    "interaction_or_collision": "COLLIDES HARMONIOUSLY WITH trg_sisyphus_curiosity: Primes Miriam's unscripted Beat 1 ten-percent opening statement to trigger Dr. Keller and Dr. Brunner's live Saturday noon bridge.",
                },
                {
                    "trigger_id": "trg_open_charter_mirror",
                    "status": "firing",
                    "targets": ["npc_hannah_okafor"],
                    "interaction_or_collision": "PEAK CLOCK PRESSURE: Walter Penn's accelerated 11:30 AM Bylaw 14 vote puts Exception #2 on a 12h 15m execution clock unless Gert's 2019 Caldwell filing shatters Penn's coalition by 11:00 AM.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": [
                        "Walter Penn moved the Bylaw 14 vote to fire Dr. Okafor up to 11:30 AM Saturday",
                        "Martin Lindqvist boarded an overnight Zurich flight landing in Burlington at dawn to testify in person beside Dr. Delaney at noon",
                        "Dr. Helene Keller and retired Dr. Heinrich Brunner are locked to testify live at noon once Miriam reads her unredacted Beat 1 ten-percent opening",
                    ],
                    "falsely_believes": [
                        "Martin Lindqvist knows nothing yet about retired Dr. Heinrich Brunner joining Helene Keller's Basel microphone at noon",
                    ],
                    "hides": [
                        "Her quiet electric thrill realizing she gets to face Martin Lindqvist eye-to-eye in open daylight with zero Swiss patrons between them",
                    ],
                    "must_not_know": [
                        "What final desperate offer or threat Martin Lindqvist intends to whisper to trustee Arthur Caldwell or Dr. Delaney before noon",
                    ],
                    "nested_tom": [
                        "Miriam believes Martin Lindqvist thinks flying in overnight will break her nerve on the witness floor",
                    ],
                },
                "npc_prof_gert": {
                    "knows": [
                        "Bylaw 14 vote moved up to 11:30 AM Saturday, requiring his 2019 Caldwell transcript to reach the full trustee table by 11:00 AM sharp",
                        "Martin Lindqvist is landing in Burlington at dawn",
                    ],
                    "falsely_believes": [
                        "Trustee Arthur Caldwell will immediately fold once he sees the 2019 transcript unsealed at 11:00 AM",
                    ],
                    "hides": [
                        "His deep steady pride watching his seminar hold together off-campus in freezing sleet",
                    ],
                    "must_not_know": [
                        "How fiercely Walter Penn will try to block entry of the 2019 file on procedural confidentiality grounds at 11:00 AM",
                    ],
                    "nested_tom": [
                        "Gert believes Walter Penn thinks an 11:02 PM schedule jump will catch the seminar sleeping",
                    ],
                },
                "npc_tobias": {
                    "knows": [
                        "Penn accelerated Bylaw 14 to 11:30 AM and Lindqvist is arriving in person at noon",
                        "He and Nora must certify the IT header exhibit onto the faculty senate register by 10:30 AM",
                    ],
                    "falsely_believes": [
                        "Registering IT's headers with the faculty senate at 10:30 AM will face zero administrative obstruction from Penn's clerk",
                    ],
                    "hides": [
                        "His sharp excitement entering tomorrow's twin 11:00 AM and 12:00 PM showdowns completely free of any hidden strings",
                    ],
                    "must_not_know": [
                        "Whether Walter Penn ordered the clerk's office locked until 11:15 AM Saturday",
                    ],
                    "nested_tom": [
                        "Tobias believes Dr. Okafor thinks the fellows still have one more surprise saved for 11:00 AM",
                    ],
                },
                "npc_nora": {
                    "knows": [
                        "Martin Lindqvist is flying overnight into Burlington despite Bern's open federal tampering investigation",
                        "Penn moved Bylaw 14 to 11:30 AM Saturday",
                    ],
                    "falsely_believes": [
                        "Lindqvist's overnight flight is pure panic rather than a calculated last play with Dr. Delaney",
                    ],
                    "hides": [
                        "Her crisp, fiercely earned satisfaction at facing Martin Lindqvist again with zero Econometrica leverage over her head",
                    ],
                    "must_not_know": [
                        "What secondary compliance challenge Lindqvist prepared in Zurich for the flight over",
                    ],
                    "nested_tom": [
                        "Nora believes Martin Lindqvist thinks she is still smarting over her Econometrica desk rejection",
                    ],
                },
                "npc_hannah_okafor": {
                    "knows": [
                        "Penn moved her Bylaw 14 revocation vote up to 11:30 AM Saturday via an 11:02 PM quorum waiver",
                        "Martin Lindqvist filed an 11:10 PM AARC witness amendment to appear in person at noon",
                    ],
                    "falsely_believes": [
                        "Tobias and Prof. Gert only have her IT header exhibit to counter Penn's six-vote Bylaw 14 bloc at 11:30 AM",
                    ],
                    "hides": [
                        "Her fierce resolve to stay seated in that chamber until the gavel falls regardless of how Penn votes",
                    ],
                    "must_not_know": [
                        "That Prof. Gert is bringing his unsealed 2019 transcript exposing trustee Arthur Caldwell's nephew at 11:00 AM",
                    ],
                    "nested_tom": [
                        "Okafor believes Walter Penn thinks she failed to notice his 11:02 PM board secretary email",
                    ],
                },
            },
            "cause_and_effect": "Walter Penn accelerates his Bylaw 14 vote to 11:30 AM Saturday and Martin Lindqvist boards an overnight Zurich flight to testify in person beside Dr. Delaney at noon -> Because of that, Dr. Hannah Okafor warns Tobias at 11:15 PM, locking in every irreversible sacrifice on the Route 12 table for Chunk 6's Season 1 Finale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah_okafor",
                    "obvious_cliche_reaction": "Gives a passionate speech promising to join the fellows' crusade.",
                    "original_chosen_reaction": "Delivers both exact timestamps (11:02 PM, 11:30 AM, 11:10 PM) in two clipped, ice-cold sentences and hangs up cleanly—staying strictly impartial while refusing to be ambushed.",
                    "new_light_reframe": "Preserves Dr. Okafor's iconic restraint while detonating the Chunk 5 cliffhanger.",
                    "voice_fingerprint_check": "Crisp auditor steel ('write both times down cleanly', 'mandate dies on the floor', 'be ready before eleven').",
                },
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Begs Konrad to sneak onto campus anyway to save her.",
                    "original_chosen_reaction": "Snaps her brass journal clasp shut beside the Beat 3/16 index card and Konrad's signed waiver, honors his permanent exile openly, and puts the final 12h 15m strategic challenge straight to him as an equal.",
                    "new_light_reframe": "Locks in an unforgettable prestige-drama finale cliffhanger heading straight into Beats 53-64.",
                    "voice_fingerprint_check": "Sovereign grounded fire ('paid full price to keep clean', 'close the loop before eleven-thirty strikes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total lucid calm facing the exact endgame he cannot walk into physically—knowing every person heading up Alder Ridge at dawn goes there wholly free.",
                    "whole_life_pressure": "Woodstove dying down to deep glowing ash as sleet turns the Route 12 lane white.",
                    "sensory_perceptions": {
                        "sight": "Four sealed binders, his signed appeal waiver, and Miriam's creased white index card lined clean across the pine planks.",
                        "hearing": "Sleet clicking steady on dark glass; Miriam's clear fearless voice naming twelve hours and fifteen minutes.",
                        "touch_and_kinesthetics": "Warm teacup cooling slowly beneath his steady palm.",
                        "smell": "Birch ash, wet cedar, and steep tea.",
                        "taste": "Clean bitter tea.",
                    },
                    "triggered_memories": ["Miriam reading aloud on Saturday's windy overlook: 'No parlor tricks. No scores kept. Still choosing the room.'"],
                    "emotions": {"surface_emotion": "still razor clarity", "hidden_underlying_emotion": "deep fierce pride knowing tomorrow's fight stands on uncorrupted ground"},
                    "needs": ["Coordinate the final 10:30 AM, 11:00 AM, 11:30 AM, and 12:00 PM sequence cleanly before dawn", "Prepare his own remote audio witness readiness if Dr. Okafor calls him at noon"],
                    "intentions": "Await player move",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "Both The Unfinished Hypothesis Loop and The Ten-Percent Witness Standard hum in razor-clear alignment ahead of facing Martin Lindqvist eye-to-eye.",
                    "whole_life_pressure": "Set her phone alarm for 6:00 AM to beat the sleet back up Route 12 with Prof. Gert.",
                    "sensory_perceptions": {
                        "sight": "Brass clasp gleaming shut over her leather journal; Konrad's steady unblinking eyes across the pine table.",
                        "hearing": "Sleet ticking sharp against the dark glass.",
                        "touch_and_kinesthetics": "Creased white index card crisp beneath her fingertips beside Konrad's waiver.",
                        "smell": "Cedar smoke, damp wool, and black tea.",
                        "taste": "Sharp focused stillness.",
                    },
                    "triggered_memories": ["Looking up at Konrad across two dark Sumatran coffees in Beat 1, eight nights ago, never imagining what open ground would look like."],
                    "emotions": {"surface_emotion": "fierce unblinking resolve", "hidden_underlying_emotion": "deep quiet love and electric readiness to face Lindqvist in person"},
                    "needs": ["Hear Konrad's final off-campus counsel for the morning sprint", "Get four hours of rest before sunrise"],
                    "intentions": "Wait for Konrad's closing plan before locking down Saturday's dawn departures.",
                    "internal_monologue": "Martin Lindqvist flew overnight into freezing sleet thinking his presence still rules the room. Twelve hours and fifteen minutes, Konrad—let us finish this clean.",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Granite institutional honor fully mobilized to confront Arthur Caldwell at 11:00 AM sharp.",
                    "whole_life_pressure": "Needs to drive carefully home before the Route 12 slush freezes solid overnight.",
                    "sensory_perceptions": {
                        "sight": "Gray-bound 2019 transcript solid under his arm; four steady faces lit warm by the stove.",
                        "hearing": "Tobias locking 10:30 AM and 11:00 AM timestamps cleanly.",
                        "touch_and_kinesthetics": "Heavy coat collar turned up against the draft.",
                        "smell": "Woodsmoke and old archival glue.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Standing firm in 2019 when Arthur Caldwell first threatened the seminar budget."],
                    "emotions": {"surface_emotion": "granite calm", "hidden_underlying_emotion": "quiet fierce satisfaction knowing he gets one last clean swing at 11:00 AM"},
                    "needs": ["Get safely home for four hours of sleep", "Deliver Caldwell's 2019 conflict notice to the trustee table at 11:00 AM"],
                    "intentions": "Head home through the sleet after hearing Konrad's closing word.",
                    "internal_monologue": "Eleven o'clock sharp on the trustee floor. Let Arthur Caldwell explain his nephew's consent sheets before he casts vote number seven.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Pure trial-room discipline honed to razor precision ahead of Saturday's twin clocks.",
                    "whole_life_pressure": "Car defrost fan barely works; he will need twenty extra minutes scraping sleet at dawn.",
                    "sensory_perceptions": {
                        "sight": "Timestamps 10:30, 11:00, 11:30, and 12:00 underlined cleanly in black ink on his yellow pad.",
                        "hearing": "Sleet hissing faintly along the cabin eaves.",
                        "touch_and_kinesthetics": "Warm phone resting beside his legal pad.",
                        "smell": "Birch smoke and damp wool.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Swearing Monday noon never to let an active fraud outrun honest evidence."],
                    "emotions": {"surface_emotion": "battle-ready calm", "hidden_underlying_emotion": "sharp fierce determination to beat Penn's 11:30 AM jump cleanly"},
                    "needs": ["Certify the IT headers with the faculty senate at 10:30 AM", "Back Prof. Gert at 11:00 AM"],
                    "intentions": "Lock the exact morning handoff timings with Konrad and drive Nora back up the ridge.",
                    "internal_monologue": "Ten-thirty faculty senate register, eleven o'clock Caldwell conflict filing, eleven-thirty Bylaw Fourteen dies, twelve o'clock Brunner buries Lindqvist. Twelve hours to go.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Zero rival vanity remaining—pure unsentimental craft pride focused cleanly on tomorrow's showdown.",
                    "whole_life_pressure": "Laptop battery finally plugged into Konrad's wall outlet with every exhibit backed up onto two USB drives.",
                    "sensory_perceptions": {
                        "sight": "Two matching silver USB backups resting beside Tobias's yellow pad.",
                        "hearing": "Miriam's leather journal clasp snapping shut clean.",
                        "touch_and_kinesthetics": "Wool scarf looped snug around her neck.",
                        "smell": "Woodsmoke and clean paper.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Hearing Martin Lindqvist lecture her on Sunday terrace that economists who know their denominator survive."],
                    "emotions": {"surface_emotion": "icy unsentimental grit", "hidden_underlying_emotion": "sharp quiet exhilaration at facing Lindqvist tomorrow completely free"},
                    "needs": ["Keep duplicate USB copies of IT's headers and Basel's bridge codes safe until 10:30 AM"],
                    "intentions": "Slip one USB into her coat pocket, hand the backup to Tobias, and stand ready for dawn.",
                    "internal_monologue": "Martin Lindqvist flew six hours into Vermont sleet because he knows Bern and Brunner are closing in. Tomorrow at noon we check his denominator in public.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martin_lindqvist",
                    "entity_type": "human",
                    "unconscious_effects": "Cornered predatory composure refusing to concede defeat to an expelled analyst and four American graduate students.",
                    "whole_life_pressure": "Thirty-six thousand feet above the North Atlantic on three hours of fitful cabin sleep while Zurich's counsel prepares his Monday Bern deposition.",
                    "sensory_perceptions": {
                        "sight": "Blue reading light spilling across Miriam's October 15 journal excerpt and Dr. Delaney's noon AARC agenda on his tray table.",
                        "hearing": "Steady turbine hum inside the dark business-class cabin.",
                        "touch_and_kinesthetics": "Crisp linen folder resting cool across his tailored knee.",
                        "smell": "Recycled cabin air and faint espresso.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Konrad calmly signing his own Bern censure into federal jurisdiction without flinching."],
                    "emotions": {"surface_emotion": "glacial transatlantic stillness", "hidden_underlying_emotion": "bitter surgical determination to leave Miriam's Stowe doctorate in ashes before returning to Zurich"},
                    "needs": ["Land in Burlington at dawn", "Meet Walter Penn and Dr. Arthur Delaney ahead of the 11:30 AM and 12:00 PM votes"],
                    "intentions": "Review Miriam's October 15 journal excerpt word by word until touchdown in Burlington.",
                    "internal_monologue": "You burned Zurich in Bern, Konrad, and now your own lover's handwriting on October fifteenth sits right inside my briefcase. Let us see how tall Miriam Hale stands when I walk into that chamber at noon.",
                    "offscreen_activity": "Aboard an overnight transatlantic flight from Zurich to Burlington, Dr. Martin Lindqvist annotates Miriam's October 15 journal excerpt ahead of his in-person noon AARC testimony.",
                },
            ],
        },
        "screenplay_beat": {"script": s52},
        "player_handoff": {
            "active_dilemma": "Twelve hours and fifteen minutes before Saturday's showdown, every irreversible sacrifice is locked on the pine table—your permanent appeal waiver, Prof. Gert's pension-risking 2019 transcript, Nora's IT conduit proof, and Dr. Keller plus Dr. Brunner live at noon—just as Dr. Okafor warns that Penn moved Bylaw 14 up to 11:30 AM and Martin Lindqvist is flying in overnight to testify in person at noon.",
            "prompt": "Barred permanently from setting foot inside tomorrow's chamber, what final off-campus choreography do you lock with Miriam, Prof. Gert, Tobias, and Nora before the Season 1 Finale dawn breaks?",
        },
    }
    beats.append((p52, b52))

    return beats


def append_curated_chunk5_qa(out_jsonl: Path) -> int:
    """Append rich curated multi-hop, distant-callback, trigger-collision, and state-change QA items."""
    existing = [json.loads(ln) for ln in out_jsonl.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing) + 1

    curated = [
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_montpelier_receipt",
            "evidence_beats": [1, 42, 44, 50],
            "question": "How did Konrad's Beat 1 Montpelier dark Sumatran coffee gesture resurface in Chunk 5, where did the receipt originate, and what did campus IT's raw server headers prove about it in Beat 50?",
            "ground_truth": {
                "beat_1_origin": "Konrad brought Miriam undisclosed whole-bean coarse-grind dark Sumatran from Briggs Coffee Roasters behind the Montpelier hardware store.",
                "beat_42_ambush": "Walter Penn served a Section 9 demand for Miriam's field journal attaching the October 15 4:10 PM Briggs Coffee Roasters receipt and clerk statement at Konrad's 11:55 AM badge surrender.",
                "beat_44_admission": "Konrad openly admitted buying the roast before Dr. Hannah Okafor without excuses while raising Nora's 2:40 AM European PDF lead.",
                "beat_50_proof": "Campus IT raw mail-relay headers confirmed Martin Lindqvist's Boston compliance firm emailed Penn both the Montpelier receipt and the draft AARC petition at 2:40 AM Wednesday, nearly six hours before Bern ruled.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_archive_keycard",
            "evidence_beats": [2, 5, 6, 15, 42, 43, 45],
            "question": "Trace how Beat 2's double-tap saucer wager and Beat 6's faculty archive keycard slid beneath a cork coaster returned in Chunk 5 to trigger BOTH Tobias's Vermont Bar crisis and Nora's stairwell confrontation.",
            "ground_truth": {
                "early_origin": "In Beat 2 Konrad planted trg_velvet_mirror_cadence on Nora; in Beats 5-6 Nora double-tapped her saucer and slid Tobias's lent archive keycard under a cork coaster as Prof. Gert entered, resulting in Beat 15 written archive probation.",
                "tobias_bar_impact": "In Beat 42 Walter Penn forwarded Tobias's Friday archive probation file to Vermont Bar Ethics Counsel, generating Beat 43's formal conflict advisory that triggered Exception #2 on trg_tainted_instrument_rule.",
                "nora_pride_impact": "In Beat 43 Penn's hearing abstract contrasted Miriam's Basel attestation against calling Nora an 'impressionable junior economist' steered by a teacup tap and cork coaster, re-activating trg_nora_proxy_pride and sparking her 9:32 AM stairwell camera blunder in Beat 45.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_index_card",
            "evidence_beats": [3, 16, 42, 48, 49, 52],
            "question": "Track the exact physical trajectory and inscription of the white index card from Beat 3 and Beat 16 through Chunk 5 (Beats 42, 48, 49, and 52).",
            "ground_truth": {
                "beat_3_16_origin": "Konrad placed the blank white index card beside Miriam's journal in Beat 3; on Saturday's overlook in Beat 16 Miriam inscribed 'No parlor tricks. No scores kept. Still choosing the room.' and retired trg_honest_counterweight.",
                "beat_42_retention": "When surrendering his campus keycard and cottage key at 11:55 AM Wednesday, Konrad kept the creased white index card safely inside his wool coat pocket.",
                "beat_48_52_anchor": "Miriam placed the creased card beside two dry mugs on the Route 12 cabin sill during Thursday night's unarmored intimacy (Beats 48-49), and in Beat 52 rested her fingers beside it and Konrad's signed waiver on the eve of Saturday's hearing.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "obj_2019_unsealed_transcript",
            "evidence_beats": [8, 10, 47, 51, 52],
            "question": "What was the real truth behind Prof. Gert's sealed 2019 ethics-board reprimand first uncovered in Beat 8, how did Walter Penn weaponize it in Beat 47, and what personal cost did Gert accept to deploy it in Beat 51?",
            "ground_truth": {
                "beat_8_10_origin": "Nora's restricted archive printout in Beat 8 exposed Prof. Gert's sealed 2019 ethics-board reprimand, which Konrad anchored to due process in Beat 10.",
                "beat_47_weaponization": "Walter Penn entered the sealed 2019 reprimand as Exhibit Nine alongside a pre-signed three-trustee order stripping Prof. Gert of his Ethics Chair effective 5:00 PM Thursday.",
                "beat_51_truth_and_cost": "Gert revealed he removed trustee Arthur Caldwell's nephew from an ethics grant in 2019 for falsifying human-subjects consent sheets and accepted a silence reprimand; because Caldwell is signature #4 on Penn's 6-of-7 Bylaw 14 petition, unsealing the transcript Saturday at 11:00 AM shatters Penn's coalition at the probable cost of Gert's Emeritus pension supplement.",
            },
        },
        {
            "category": "distant_callback_multi_hop",
            "target_entity": "npc_miriam",
            "evidence_beats": [1, 46, 51],
            "question": "How did Miriam's Beat 1 thesis distinguishing 'ninety percent social gravity' from 'the remaining ten percent' evolve into both a formal conditional rule in Beat 46 and Dr. Helene Keller's condition for live Swiss testimony in Beat 51?",
            "ground_truth": {
                "beat_1_thesis": "Miriam argued 90% of graduate choices are post-hoc narration over social gravity while the remaining 10% occurs when someone notices the gravity and still decides where to put their feet.",
                "beat_46_rule": "Konrad invoked her exact thesis transparently to anchor trg_ten_percent_witness_rule (36h), compelling her to enter her unredacted October 15-16 journal pages into daylight even though it permanently ended Konrad's Alder Ridge appeal.",
                "beat_51_keller_condition": "Dr. Helene Keller conditioned her and retired Dr. Heinrich Brunner's live Saturday noon AARC testimony on Miriam reading her unredacted October 15 methodology and ten-percent standard aloud first, proving zero European patrons scripted her work.",
            },
        },
        {
            "category": "trigger_collision",
            "trigger_id": "trg_sisyphus_curiosity__x__trg_ten_percent_witness_rule",
            "targets": ["npc_miriam"],
            "evidence_beats": [46, 48, 51, 52],
            "question": "Explain the live multi-rule collision on Miriam between trg_sisyphus_curiosity and newly planted trg_ten_percent_witness_rule in Beat 46, how it shifted in Beat 48, and how both rules converged by Beats 51-52.",
            "ground_truth": {
                "beat_46_collision": "trg_sisyphus_curiosity pulled Miriam to keep her leather notebook closed and keep solving the paradox privately, colliding head-on with newly planted trg_ten_percent_witness_rule demanding she close the private experiment and submit October 15-16 completely unredacted without editing a word for Konrad.",
                "beat_48_suppression": "Unarmored chosen adult intimacy in the Route 12 cabin temporarily suppressed trg_sisyphus_curiosity while trg_ten_percent_witness_rule held steady (with Konrad honoring Exception #1 by steering zero words of her testimony).",
                "beat_51_52_alignment": "Securing live testimony from Keller and Dr. Brunner re-activated trg_sisyphus_curiosity in clean alignment with trg_ten_percent_witness_rule ahead of confronting Martin Lindqvist in person at Saturday noon.",
            },
        },
        {
            "category": "trigger_collision",
            "trigger_id": "trg_tainted_instrument_rule",
            "targets": ["npc_tobias"],
            "evidence_beats": [31, 42, 43, 45],
            "question": "How did Walter Penn trigger Scope Exception #2 of trg_tainted_instrument_rule on Tobias, and how did Tobias satisfy the trigger's hard invariant to expire it explicitly in Beat 45?",
            "ground_truth": {
                "exception_2_trigger": "Penn sent Tobias's Friday archive-probation file to Vermont Bar Ethics Counsel (Beat 42), prompting a formal conflict advisory barring Tobias from representing a federally censured foreign fellow (Beat 43), which satisfied Exception #2 verbatim.",
                "explicit_expiry": "Thirty minutes ahead of the 12:10 PM 72-hour mark in Beat 45, Tobias honored Hard Invariant #2 by declaring the Bern evidentiary record complete aloud on the portico, explicitly expiring trg_tainted_instrument_rule while freely choosing to keep defending Gert's seminar and Miriam's Stowe grant.",
            },
        },
        {
            "category": "trigger_collision",
            "trigger_id": "trg_nora_proxy_pride",
            "targets": ["npc_nora"],
            "evidence_beats": [43, 44, 45, 47],
            "question": "Trace the complete arc of trg_nora_proxy_pride across Chunk 5: what re-activated it from suppression in Beat 43, why was it briefly checked in Beat 44, what crisis did it cause in Beat 45, and how was it permanently expired in Beat 47?",
            "ground_truth": {
                "beat_43_reactivation": "Penn's hearing abstract praised Miriam's Basel backing while painting Nora as an impressionable junior economist steered by Konrad's teacup tap and cork coaster, flipping trg_nora_proxy_pride from suppressed back to active.",
                "beat_44_scope_exception": "Inside Dr. Okafor's formal session, the scope exception ('Inactive during formal faculty evaluations') kept Nora restrained until she stepped into the hallway recess.",
                "beat_45_collision": "Once outside formal session, Nora's pride drove her to ambush lounge witness Ethan on the stairwell at 9:32 AM on corridor camera, nearly handing Penn Exception #1 against Dr. Okafor.",
                "beat_47_expiry": "Nora voluntarily confessed her uncoached pride-driven blunder straight onto Dr. Okafor's tape and submitted her Zurich-to-Boston routing log, explicitly dissolving and expiring trg_nora_proxy_pride.",
            },
        },
        {
            "category": "trigger_collision",
            "trigger_id": "trg_open_charter_mirror",
            "targets": ["npc_hannah_okafor"],
            "evidence_beats": [44, 45, 47, 50, 52],
            "question": "How did Konrad plant trg_open_charter_mirror on outside compliance examiner Dr. Hannah Okafor in Beat 44, how did Walter Penn attempt to defeat it via BOTH Exception #1 and Exception #2 across Beats 45-52?",
            "ground_truth": {
                "planting_beat_44": "Without parlor tricks or excuses, Konrad admitted the Beat 1 roast and challenged Dr. Okafor's twenty-year accreditation standard to audit Nora's 2:40 AM European PDF timestamp equally alongside Miriam's journal.",
                "exception_1_attempt": "In Beat 45 Penn filed a witness-interference complaint over Nora's 9:32 AM stairwell camera clip seeking Exception #1; Nora's unhedged Beat 47 confession and Miriam's unredacted October 15-16 production defeated Exception #1 cleanly.",
                "exception_2_escalation": "After Dr. Okafor verified raw IT server headers proving Penn's 2:40 AM collusion with Lindqvist's Boston firm (Beat 50), Penn unveiled 6 of 7 Bylaw 14 trustee signatures to revoke Okafor's mandate under Exception #2—and in Beat 52 moved that vote up to 11:30 AM Saturday.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "pc_konrad",
            "evidence_beats": [40, 42, 46, 47, 51, 52],
            "question": "Trace Konrad's irreversible institutional losses and chosen sacrifices across Chunk 5 from Wednesday morning (Beat 40) to Friday night (Beat 52).",
            "ground_truth": {
                "beat_42": "Surrendered his campus keycard and cottage key at 11:55 AM Wednesday and relocated off-campus to a rented Route 12 cedar cabin.",
                "beat_46_47": "Refused to let Miriam edit a single word of her Beat 1-2 journal notes, causing Dr. Okafor to permanently close his Alder Ridge campus appeal at 4:10 PM Thursday.",
                "beat_51_52": "Signed an irrevocable permanent waiver of any Alder Ridge suspension appeal so Walter Penn could not frame Saturday's joint hearing as Konrad's personal vendetta, entering the Chunk 6 Finale permanently barred from the hearing floor.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_martin_lindqvist",
            "evidence_beats": [39, 43, 47, 50, 52],
            "question": "How did Martin Lindqvist's offscreen and transatlantic offensive escalate across Chunk 5 from Wednesday's AARC referral to Beat 52's cliffhanger?",
            "ground_truth": {
                "pre_ruling_conduit": "Nora's routing audit (Beat 47) and campus IT's raw mail-relay headers (Beat 50) proved Lindqvist's Boston compliance firm fed Walter Penn both the Montpelier coffee receipt and Miriam's draft AARC petition at 2:40 AM Wednesday, six hours before Bern ruled.",
                "merged_hearing_and_hearsay": "AARC Chair Dr. Arthur Delaney merged Miriam's Stowe revocation vote into Saturday noon's trustee hearing (Beat 47) and excluded Dr. Helene Keller's written Basel attestation as inadmissible hearsay (Beat 50).",
                "beat_52_return": "Despite Bern's open federal tampering inquiry, Lindqvist boarded an overnight Zurich-to-Burlington flight to testify in person beside Dr. Delaney at Saturday noon.",
            },
        },
        {
            "category": "state_change_chain",
            "target_entity": "npc_helene_keller",
            "evidence_beats": [40, 49, 50, 51],
            "question": "Why did Dr. Helene Keller's Beat 40 wax-stamped Basel attestation fail to shield Miriam on its own by Beat 50, and how did Keller counter that procedural trap in Beat 51?",
            "ground_truth": {
                "hearsay_trap": "Miriam realized in Beat 49—and Penn confirmed via Dr. Delaney's Beat 50 ruling—that merging AARC into a trustee hearing let Delaney exclude Keller's written attestation as inadmissible hearsay without live cross-examination.",
                "beat_51_counter": "Honoring Bern's two-year censure on Konrad strictly, Keller agreed to appear live on Saturday noon's AARC audio bridge alongside retired Dr. Heinrich Brunner himself, conditioned on Miriam reading her unredacted Beat 1 ten-percent methodology aloud first.",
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
    import re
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
    needs_chunk_4 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 40:
            needs_chunk_4 = False
    if needs_chunk_4:
        print("=== Rebuilding Chunk 4 checkpoint idempotently (beat_count != 40) ===")
        import build_chunk_04
        build_chunk_04.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 40, f"Expected Chunk 4 checkpoint beat_count == 40, got {engine.beat_count}"

    beats = build_beats_41_to_44() + build_beats_45_to_48() + build_beats_49_to_52()
    assert len(beats) == 12, f"Expected 12 beats in Chunk 5, got {len(beats)}"

    print(f"\n=== Validating & Folding Chunk 5 (Beats 41-52): {engine.title} ===")
    chunk5_visible_words = 0
    chunk5_dialogue_ratios: list[float] = []
    chunk5_true_dial_ratios: list[float] = []
    chunk5_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=41):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = v.metrics.get("clean_words", 0)
        d_ratio = v.metrics.get("dialogue_ratio", 0.0)
        sc_count = v.metrics.get("inline_state_changes", 0)
        from rpg_pipeline.state_engine import extract_inline_state_changes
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
        import re as _re
        assert not _re.search(r"\bperma\b", clean_txt, _re.IGNORECASE), f"Beat {offset} names PERMA aloud"

        engine.apply_beat(player_input, beat_json)
        chunk5_visible_words += clean_words
        chunk5_dialogue_ratios.append(d_ratio)
        chunk5_true_dial_ratios.append(true_d)
        chunk5_sc_total += sc_count

    assert engine.beat_count == 52, f"Expected 52 cumulative beats, got {engine.beat_count}"

    # Append crisp ~120-word factual chronicle entry for Chunk 5 (Beats 41-52)
    engine.arc_summaries.append({
        "chunk_index": 5,
        "beat_range": "41-52",
        "time_span": (
            "2026-10-21T09:15:00Z -> 2026-10-23T23:15:00Z (62h 00m across the 72h receivership clock, "
            "including +7h 35m Wed, +13h 45m Wed-Thu, +6h 20m Thu, and +8h 45m Thu-Fri fade-to-black skips)"
        ),
        "summary": (
            "Konrad surrenders his campus badge at noon and relocates to a Route 12 cabin while Walter Penn "
            "ambushes Miriam with Beat 1's Montpelier coffee receipt and triggers Vermont Bar Exception #2 on "
            "Tobias (trg_tainted_instrument_rule, expired aloud Beat 45). Penn's brief re-ignites Nora's "
            "trg_nora_proxy_pride, causing a stairwell camera trap before Nora dissolves her pride owning the "
            "error alongside proof of a 2:40 AM Zurich-to-Boston conduit. Konrad anchors Boston examiner Dr. "
            "Hannah Okafor (trg_open_charter_mirror) and Miriam (trg_ten_percent_witness_rule, colliding with "
            "trg_sisyphus_curiosity), sacrificing his campus appeal permanently so Miriam enters Beat 1-2 notes "
            "unredacted. Penn strips Gert's chair via Beat 8's 2019 file and merges AARC; after an unarmored "
            "cabin night, IT headers indict Penn, Gert unseals 2019 against trustee Caldwell, Keller and Dr. "
            "Brunner commit live, and Okafor warns Penn moved Bylaw 14 to 11:30 AM while Lindqvist flies in."
        ),
    })

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    engine.save_checkpoint(OUT_DIR)

    fountain_path = OUT_DIR / "FULL_SCREENPLAY.fountain"
    sp_info = export_human_screenplay(engine, fountain_path)
    # Guarantee zero em-dashes across the entire exported 52-beat screenplay file
    fountain_text = fountain_path.read_text(encoding="utf-8")
    if "—" in fountain_text:
        fountain_text = fountain_text.replace("—", " - ")
        fountain_path.write_text(fountain_text, encoding="utf-8")
    assert fountain_path.read_text(encoding="utf-8").count("—") == 0, "FULL_SCREENPLAY.fountain still contains em-dashes"

    qa_path = OUT_DIR / "benchmark_qa.jsonl"
    export_benchmark_qa(engine, qa_path)
    total_qa = append_curated_chunk5_qa(qa_path)
    assert total_qa >= 160, f"Expected >= 160 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=6,
        beats_per_chunk=12,
        out_path=OUT_DIR / "chunk_06_handoff.md",
    )
    finale_addendum = """
---

## 3. Season 1 Finale Stakes & Continuity Lock (Beats 53–64)

- **Exact World Clock Entering Beat 53:** `2026-10-23T23:15:00Z` (Friday, Oct 23, 2026 — 11:15 PM UTC; 12h 15m until Penn's accelerated Bylaw 14 vote, 12h 45m until Saturday noon's Joint Trustee & AARC Hearing).
- **Irreversible Costs Already Locked In (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** Formally censured two years by Bern; campus badge surrendered at Wednesday noon; campus appeal permanently closed by Miriam's unredacted October 15–16 journal pages; signed `obj_konrad_appeal_waiver` irrevocably waiving any Alder Ridge reinstatement. Legally barred from the campus hearing floor (may appear only via off-campus speakerphone if called by Dr. Okafor).
  2. **Prof. Gert (`npc_prof_gert`):** Stripped of Ethics Chair at 5:00 PM Thursday via his Beat 8/10 sealed 2019 reprimand; prepared to deliver `obj_2019_unsealed_transcript` at 11:00 AM Saturday exposing trustee Arthur Caldwell's nephew's falsified consent sheets, risking his Emeritus pension supplement to break Penn's 6-of-7 Bylaw 14 vote.
  3. **Miriam Hale (`npc_miriam`):** Unredacted October 15–16 journal pages already on Dr. Okafor's record; Dr. Arthur Delaney excluded Dr. Keller's written Basel attestation as hearsay; Miriam must read her unredacted Beat 1 ten-percent methodology aloud first at Saturday noon so Dr. Helene Keller and retired Dr. Heinrich Brunner join the AARC audio bridge live.
  4. **Tobias Marsh (`npc_tobias`) & Nora Lindholm (`npc_nora`):** Both `trg_tainted_instrument_rule` and `trg_nora_proxy_pride` are explicitly expired; Tobias's Vermont Bar clearance is secure after stepping off Konrad's personal representation; both are registering IT-verified `obj_conduit_audit_log` with the faculty senate at 10:30 AM Saturday.
  5. **Dr. Hannah Okafor (`npc_hannah_okafor`):** Active `trg_open_charter_mirror` (48h) facing Walter Penn's accelerated **11:30 AM Saturday Bylaw 14 vote** (Exception #2 threat: 6 of 7 trustee signatures).
  6. **Dr. Martin Lindqvist (`npc_martin_lindqvist`):** Flying overnight from Zurich into Burlington to testify **in person** beside AARC Chair Dr. Arthur Delaney at Saturday noon—unaware retired Dr. Heinrich Brunner is sitting beside Helene Keller's Basel microphone.
- **Active Triggers Entering Chunk 6:**
  - `trg_sisyphus_curiosity` (`active`, `npc_miriam`) — aligned with `trg_ten_percent_witness_rule`
  - `trg_ten_percent_witness_rule` (`active`, `npc_miriam`) — colliding live with `trg_sisyphus_curiosity`; dissolves aloud upon Miriam delivering her sworn AARC opening statement
  - `trg_open_charter_mirror` (`active`, `npc_hannah_okafor`) — dissolves aloud upon Dr. Okafor signing her final compliance report on the record
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + finale_addendum, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_5_beats": 12,
        "chunk_5_visible_words": chunk5_visible_words,
        "chunk_5_avg_dialogue_ratio": round(sum(chunk5_dialogue_ratios) / len(chunk5_dialogue_ratios), 3),
        "chunk_5_avg_true_dialogue_ratio": round(sum(chunk5_true_dial_ratios) / len(chunk5_true_dial_ratios), 3),
        "chunk_5_inline_state_changes": chunk5_sc_total,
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
        "arc_summary_chunk5_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_05.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa": str(qa_path),
            "chunk_06_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 5 BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
