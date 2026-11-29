"""Build, validate, fold, and export Chunk 14 - Season 3 Finale: Senator Sixty
& The Brussels Tiebreaker (Beats 177-192) of The Alder Ridge Seminar.

Scenario: 01_appalachian_graduate_fellowship
Player Persona: intellectual_mind_control_fan
Pipeline: rpg_pipeline (RPGStateEngine + validate_beat + Fountain/QA/Handoff exporters)

Idempotently resumes from Chunk 13 checkpoint (beat_count == 176), rebuilding Chunk 13 first
if world_state.json is absent or not at beat 176.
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


def build_beats_177_to_180() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 177-180 (Episode 13: Senator Sixty)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 177: Wed Feb 10, 2027 - 7:55 AM | Dirksen Caucus Room 124 | "The Sixtieth Chair"
    # =========================================================================
    p177 = (
        "Advancing nine hours and forty minutes past a short, frost-bright Washington night to 7:55 AM Wednesday, "
        "February tenth inside the Dirksen Senate Office Building two hours and five minutes before the ten AM "
        "Rule Twenty-Two Senate cloture gavel, I stop cleanly outside the open frosted-glass doorway of Caucus Room "
        "One-Twenty-Four beside my self-paid Amtrak coach stubs and intact October 2028 Bern censure slip so zero "
        "floor lobbying or consulting crosses my rail. Watching senior Minnesota Appropriations Senator Paula Sorenson "
        "take the head chair opposite trigger-free Miriam Hale, Claire Hargrove, Owen Gallagher, Dr. Rachel Solis, "
        "and Dr. Nora Lindholm, I listen without speaking a word as Sorenson cuts straight past Boston pleasantries "
        "and puts Appropriations' brutal seventy-five-minute warning directly onto the walnut table."
    )
    s177 = "\n".join([
        "INT. DIRKSEN SENATE CAUCUS ROOM 124 - MORNING",
        "",
        "Sharp February sun glares off Capitol snow past tall glass. Senator Paula Sorenson, sixty-one, trim steel-gray bun above a navy blazer, drops a tabbed Appropriations sheet onto walnut opposite Claire Hargrove and Miriam while Konrad stands silent outside the open doorway. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_dirksen_caucus_124",
            magnitude=25,
            changes={
                "lighting": "stark_wednesday_morning_glare_across_walnut_caucus_table",
                "atmosphere": "high_pressure_open_caucus_for_decisive_senate_vote_60",
                "access_security": "open_bipartisan_caucus_room_konrad_strictly_outside_glass_threshold",
            },
            cause="Undecided Senator #60 convenes 8:00 AM open caucus two hours before Rule XXII cloture",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_paula_sorenson",
            magnitude=50,
            changes={
                "location": "dirksen_caucus_124",
                "age": 61,
                "role": "us_senator_minnesota_senior_appropriations_member_vote_60",
                "emotional": "blunt_midwestern_skepticism -> hard_nosed_fiscal_interrogation",
                "knowledge_gained": "appropriations_chair_harlan_threatened_14m_minnesota_rural_weatherization_earmark_at_715am",
            },
            cause="Senator Paula Sorenson opens Vote #60 caucus under direct Appropriations earmark pressure",
        ),
        "",
        "SENATOR PAULA SORENSON",
        "Keep the glass door propped open, Owen, so nobody whispers about backroom deals, and thank your Swiss scholar out in the hall for staying behind his rail. Skip every speech about civic virtue, Ms. Hargrove; we have thirty-five minutes before Appropriations Chairman Gerald Harlan hits the floor.",
        "At seven-fifteen, Chairman Harlan warned me that crossing my own committee on S-Amendment Four-Twelve drops fourteen million dollars in Minnesota rural winter weatherization grants to the bottom of the spring queue. He ALSO handed me your Six-University release showing TWO Amherst doctoral fellows still deferred until autumn. Why should I gamble fourteen million dollars in frozen northern counties for an audit fight that already cost two graduate students their spring chairs?!",
        "",
        "CLAIRE HARGROVE",
        "Thank you for calling an open room, Senator Sorenson. Under Massachusetts's sunlight mandate, I will NOT spin Amherst's budget scar: two doctoral fellows remain honestly deferred to autumn on bridge stipends while ten were bridged cleanly.",
        "Now look beside Amherst at Massachusetts's forty-eight million dollars in LIHEAP winter heating aid held hostage inside Section Nine-Fourteen, AND Dorchester's unredacted seventy-nine-point-five percent winter ledger! We are not asking Minnesota to fund a Boston crusade. We are asking why an overseas software firm gets to use federal heating money to force an unlisted eleven-point-one-percent municipal rate-base surcharge onto every homeowner in Hartford and Duluth without a public vote!",
        "",
        "RACHEL SOLIS",
        "And notice who sits in Brussels instead of answering Connecticut's docket, Senator: Thomas Vermeer swore to eleven-point-four percent deferred fee modeling under oath in Room Two-Fifty-Three, then shifted eleven-point-one percent onto Hartford's general gas rates four days later under Schedule B-Two.",
        "",
        "Sorenson taps Stowe's printed sheet with her spectacles, turning squarely onto Miriam.",
        "",
        "SENATOR PAULA SORENSON",
        "I read Hartford's docket last night, Dr. Solis, and I hate hidden surcharges as much as Ellen McGrath. What scares MY northern Minnesota counties is minus twenty-five degrees in February when an elderly farmer clicks out of budget billing by mistake and gets cut off! Ms. Hale, you wrote this rural Vermont baseline. Tell me straight whether zero-friction paper actually holds at twenty below, or whether Boston dressed up a polite college study to save its own board!",
    ])
    beats.append((p177, {
        "turn_metadata": {
            "beat_id": 177,
            "scene_title": "The Sixtieth Chair",
            "location_id": "loc_dirksen_caucus_124",
            "in_world_timestamp": "2027-02-10T07:55:00Z",
            "in_world_day_label": "Wednesday, Feb 10, 2027 - 7:55 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 40 minutes",
            "calendar_check": "Advances monotonically +9h 40m overnight from 2027-02-09T22:15:00Z to 2027-02-10T07:55:00Z (Wed Feb 10, 2h 05m before Rule XXII cloture).",
            "why_cut_here": "Enters directly into undecided Senator Paula Sorenson's blunt, unsentimental interrogation citing real Appropriations retaliation ($14M MN weatherization) and Amherst's real 2 deferred fellows, cutting right as she puts the rural -25F survival test directly on Miriam Hale.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Miriam, Rachel, and Gallagher need Senator Paula Sorenson's decisive 60th vote; Sorenson wants hard empirical proof that zero-friction exits do not kill frozen rural ratepayers before she sacrifices $14M in Minnesota weatherization aid.",
                    "what_if_they_fail": "Sorenson votes No at 10:00 AM, S. Amdt. 412 dies 59-41, Section 914 locks $48M MA LIHEAP hostage, and Brussels loses its 7-7 tiebreaker Friday.",
                    "why_now": "125 minutes until the irreversible 10:00 AM Rule XXII Senate cloture gavel.",
                },
                "value_charge_flip": "vote_60_opening: uncertain -> sharply_hostile_pressure_test",
                "active_opposition_and_clock": "Appropriations Chair Gerald Harlan's 7:15 AM $14M earmark squeeze + 10:00 AM Rule XXII cloture clock (2h 05m).",
                "someone_behaves_badly": "Senator Sorenson cuts Claire off bluntly, weaponizes Amherst's real 2 deferred doctoral fellows, and accuses Boston of dressing up a polite college study.",
            },
            "core_problem": "Sorenson is neither corrupt nor gullible; she faces real $14M constituent retaliation from her own Appropriations chair AND genuinely fears impulsive winter shutoffs in sub-zero rural counties.",
            "pressure_and_dilemma": "Miriam and Claire cannot hide Amherst's 2 deferred fellows or promise Sorenson federal earmark cover; they can only prove in plain daylight that transparent rural consent outperforms hidden fees at sub-zero temperatures.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire refuses to spin Amherst's 2 deferred fellows and places unredacted Dorchester and Hartford ledgers directly onto Sorenson's table.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Watching from Brussels (1:55 PM CET) as Belgium's 7-7 Friday tiebreaker waits on Sorenson's chair.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "active_latent",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Gallagher keeps the open caucus door propped wide and preps Room 253 exhibits for 9:30 AM floor entry.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "active_latent",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Pritchard holds 59 votes on the floor awaiting word from Caucus Room 124.",
                },
            ],
            "who_knows_what": {
                "npc_paula_sorenson": {
                    "knows": ["Appropriations Chair Harlan threatened Minnesota's $14M rural weatherization earmark at 7:15 AM", "Amherst still has 2 deferred Autumn 2027 fellows", "Hartford rejected Schedule B-Two's 11.1% pass-through"],
                    "falsely_believes": ["Stowe's rural retention study might be a polite academic dataset rather than verified January 2027 cold-snap utility billing data"],
                    "hides": ["Quiet anger at Harlan trying to bully a senior Appropriations member over an overseas software vendor"],
                    "must_not_know": ["That Belgium's Friday 7-7 EU Council tiebreaker is also hanging on her morning decision"],
                    "nested_tom": ["Sorenson believes Claire Hargrove respects her enough not to feed her fairy tales about Amherst's budget"],
                },
                "npc_miriam": {
                    "knows": ["She is 100% trigger-free", "Sorenson faces a real $14M Appropriations earmark threat", "Stowe's January 2027 -18F return is certified municipal utility math, not theory"],
                    "falsely_believes": ["Winning Sorenson cleanly in this room finishes Appropriations' resistance before 10:00 AM"],
                    "hides": ["Steady focus recognizing Sorenson's rural concern as authentic rather than lobbyist theater"],
                    "must_not_know": ["That Chairman Harlan has already drafted a surprise Second-Degree Floor Substitute Amendment (Section 914-B) for 9:35 AM"],
                    "nested_tom": ["Miriam believes Sorenson is testing whether anyone at this table tries to flatter or manage her"],
                },
            },
            "cause_and_effect": "Beat 176 eve-of-cloture readiness -> Because Appropriations Chair Harlan threatened Sorenson's $14M rural weatherization earmark at 7:15 AM -> Sorenson opens the 8:00 AM caucus by hammering both Amherst's real 2 deferred fellows and sub-zero rural winter shutoff fears straight onto Miriam Hale.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_paula_sorenson",
                    "obvious_cliche_reaction": "Turns out to be secretly taking K Street donations or melts immediately after one moving speech.",
                    "original_chosen_reaction": "Interrogates Claire and Miriam like a battle-tested Midwestern Appropriations realist defending $14M in genuine rural winter grants and elderly farmers.",
                    "new_light_reframe": "Makes winning Vote #60 genuinely hard-earned on empirical utility craft rather than partisan melodrama.",
                    "voice_fingerprint_check": "Blunt Upper-Midwest Senate pragmatism ('frozen northern counties', 'minus twenty-five degrees in February').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Absolute discipline keeping two paces outside the glass doorway so Bern's October 2028 rail remains spotless.",
                    "whole_life_pressure": "Cold Dirksen hallway marble radiating through wool coat soles.",
                    "sensory_perceptions": {"sight": "Sorenson tapping Stowe's cold-snap sheet with tortoiseshell glasses", "hearing": "Harlan's $14M earmark warning echoing off walnut", "touch_and_kinesthetics": "Intact Bern slip tucked flat inside breast pocket", "smell": "Fresh Senate coffee and cold stone", "taste": "Dark Sumatran from breakfast"},
                    "triggered_memories": ["Beat 158 watching trigger-free Miriam hold Room 253 under oath without a single cue"],
                    "emotions": {"surface_emotion": "composed observant stillness", "hidden_underlying_emotion": "sharp respect for Sorenson's refusal to buy easy speeches"},
                    "needs": ["Honor Bern's unpaid boundary completely unless directly addressed on open scholarship"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_paula_sorenson",
                    "entity_type": "human",
                    "unconscious_effects": "Deep Midwestern protective reflex over rural winter heating grids colliding with pride at resisting Harlan's 7:15 AM threat.",
                    "whole_life_pressure": "Minnesota county commissioners calling her St. Paul office about spring weatherization matching funds.",
                    "sensory_perceptions": {"sight": "Miriam's calm unblinking face opposite Claire's unredacted ledgers", "hearing": "Claire honestly admitting Amherst's 2 deferred fellows without spin", "touch_and_kinesthetics": "Tortoiseshell frames resting firm between thumb and forefinger", "smell": "Paper folders and brewed dark coffee", "taste": "Black Senate drip"},
                    "triggered_memories": ["January 2019 polar vortex in Duluth when three rural co-ops nearly missed heating deliveries"],
                    "emotions": {"surface_emotion": "blunt skeptical interrogation", "hidden_underlying_emotion": "guarded hope that Miriam's rural Vermont numbers actually hold up under fire"},
                    "needs": ["Verify whether zero-friction rural paper protects frozen seniors better than Vermeer's buffer"],
                    "intentions": "Press Miriam hard on Stowe's real -18F utility mechanics before deciding how to walk onto the Senate floor.",
                    "internal_monologue": "Harlan thinks waving fourteen million dollars makes me fold in ten minutes. Fine, let us see if this Vermont anthropologist actually walked winter roads or just ran regressions from a warm dorm.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant firing cleanly, keeping her wholly honest about Amherst's real cost.",
                    "whole_life_pressure": "$48M in Massachusetts winter heat and three frozen expansions riding on this single room.",
                    "sensory_perceptions": {"sight": "Sorenson's hard eyes cutting straight toward Miriam", "hearing": "Harlan's name hitting the room like iron", "touch_and_kinesthetics": "Unredacted Dorchester ledger steady beneath her palm", "smell": "Polished walnut and wool", "taste": "Clean water"},
                    "triggered_memories": ["Beat 169 earning Gordon Bates's respect by never bluffing"],
                    "emotions": {"surface_emotion": "level unsentimental candor", "hidden_underlying_emotion": "deep trust in Miriam's plain rural voice"},
                    "needs": ["Let Miriam answer the rural -25F question on her own empirical feet"],
                    "intentions": "Hold steady without rescuing Miriam, ready to back any ratepayer question with hard schedules.",
                    "internal_monologue": "She respected that I did not sugarcoat Amherst's two deferred fellows. Now let Miriam speak straight to a Minnesota realist about minus eighteen degrees.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; zero defensiveness facing Sorenson's rural challenge.",
                    "whole_life_pressure": "Two hours until cloture and sixty hours of transatlantic stakes sitting quietly behind one sheet of Stowe math.",
                    "sensory_perceptions": {"sight": "Sorenson's worn leather Appropriations binder and steady gaze", "hearing": "The genuine fear for frozen rural elders inside Sorenson's voice", "touch_and_kinesthetics": "Certified Stowe municipal return cool beneath her fingertips", "smell": "Cold Capitol limestone and paper", "taste": "Warm Sumatran finish"},
                    "triggered_memories": ["Walking snowy Stowe farmhouse porches in June and January listening to dairy families explain why surprise fees made them stop opening mail"],
                    "emotions": {"surface_emotion": "calm grounded readiness", "hidden_underlying_emotion": "genuine respect for a senator asking the single real question that matters"},
                    "needs": ["Show Sorenson Stowe's exact verified -18F arrears drop with zero academic vanity"],
                    "intentions": "Lay Stowe's real rural utility return beside Hartford's Schedule B-Two and answer Sorenson person to person.",
                    "internal_monologue": "She is not defending Thomas Vermeer; she is defending elderly rural farmers at twenty below. Good. That is the exact truth Stowe was built to answer.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_floor_jurisdiction_oath holding flint-steady inside the Senate cloakroom ahead of 9:30 AM.",
                    "whole_life_pressure": "Appropriations Chair Gerald Harlan whispering furiously with two Western co-sponsors near the Marble Room.",
                    "sensory_perceptions": {"sight": "Harlan's floor clerk carrying a freshly stapled blue second-degree amendment draft", "hearing": "Low cloakroom murmurs before the morning prayer", "touch_and_kinesthetics": "Room 253 sworn transcript tucked under his arm", "smell": "Old Senate leather and espresso", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 171 risking his spring broadband bill to defend his Commerce gavel"],
                    "emotions": {"surface_emotion": "imperturbable veteran calm", "hidden_underlying_emotion": "sharp tactical alarm noticing Harlan's blue floor draft"},
                    "needs": ["Secure Sorenson's vote and brace Owen Gallagher for whatever substitute Harlan drops at 9:30"],
                    "intentions": "Send Owen a quiet floor warning the instant Harlan's substitute wording hits the desk.",
                    "internal_monologue": "Gerald is not sitting still waiting for ten o'clock. That blue packet in his clerk's hand smells like a second-degree safe-harbor substitute aimed straight at my Western co-sponsors.",
                    "offscreen_activity": "Monitors Appropriations Chairman Gerald Harlan preparing a surprise Second-Degree Floor Substitute Amendment (Section 914-B) outside the Senate chamber.",
                },
            ],
        },
        "screenplay_beat": {"script": s177},
        "player_handoff": {
            "active_dilemma": "Undecided Senator Paula Sorenson just laid Appropriations Chair Harlan's $14M Minnesota weatherization squeeze and Amherst's real 2 deferred fellows onto the table, challenging Miriam directly on whether zero-friction rural paper survives -25F winter nights.",
            "prompt": "Remain cleanly behind the open doorway honoring Bern's October 2028 rail as Miriam answers Sorenson's sub-zero rural test, speaking one unpaid scholarly line only if Sorenson turns to you directly.",
        },
    }))

    # =========================================================================
    # BEAT 178: Wed Feb 10, 2027 - 8:35 AM | Dirksen Caucus Room 124 | "Minus Eighteen in Daylight"
    # =========================================================================
    p178 = (
        "Holding my exact quiet posture outside the propped-open glass doorway for forty minutes while Miriam walks "
        "Senator Paula Sorenson line by line through Stowe's certified January minus-eighteen rural municipal billing "
        "return and Dr. Nora Lindholm pairs the four-point arrears drop straight against Hartford's hidden eleven-point-one "
        "percent rate-base pass-through, I say nothing until Sorenson glances sharply past the open frame directly at "
        "me and asks why the censured European theorist out in the corridor is not trying to sell her on Massachusetts's "
        "side. Answering strictly as an unpaid author honoring my intact October 2028 Bern rail without lobbying one "
        "vote, I observe plainly that hidden friction always looks compassionate on a policy slide until the families "
        "paying the heating bill discover nobody trusted them with an honest door."
    )
    s178 = "\n".join([
        "INT. DIRKSEN SENATE CAUCUS ROOM 124 - MORNING",
        "",
        "Stowe's notarized municipal ledger lies flat beside Hartford's Schedule B-Two under bright winter sun. Miriam keeps both hands quiet on oak opposite Senator Paula Sorenson as Owen Gallagher checks a sudden flashing text from Chairman Pritchard. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "luminous_eve_of_finale_resolve -> unshakeable_empirical_candor",
                "social_relational": "answers_senator_60_rural_cold_snap_test_trigger_free_with_honest_amherst_accounting",
            },
            cause="Trigger-free Miriam meets Sorenson's sub-zero rural challenge with verified Stowe municipal data",
        ),
        "",
        "MIRIAM",
        "It is NOT a polite college study, Senator Sorenson; these are raw municipal returns certified by Montpelier's clerk. Stowe's electric and heating co-op sits on mountain gravel roads that hit minus eighteen degrees for four straight nights last month. Column four: seventy-nine-point-three percent of households stayed voluntarily enrolled on one plain bilingual sheet with ZERO forty-eight-hour pause, ZERO late-fee bucket, and ZERO elderly shutoffs.",
        "Now read why rural arrears dropped FOUR FULL POINTS below the three-year private-vendor average. Rural families do not freeze because an opt-out button is too clear; they freeze when surprise deferred fees hit their February mailbox and pride makes them stop opening envelopes from a utility they stopped trusting. Plain paper keeps doors open at twenty below.",
        "",
        "NORA",
        "Compare Stowe's four-point arrears drop beside Hartford's Schedule B-Two, Senator: Vermeer did not waive eleven percent out of rural mercy. He buried an eleven-point-one-percent surcharge inside general winter base rates so Minnesota farmers would subsidize an overseas software fee without a public rate hearing!",
        "",
        "Sorenson studies column four, then meets Konrad's gaze past the propped doorway, absorbing his single unpaid observation about hidden friction and honest doors. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_paula_sorenson",
            magnitude=50,
            changes={
                "emotional": "hard_nosed_fiscal_interrogation -> austere_convinced_vigilance",
                "cognitive_beliefs": "verifies_stowe_minus_18f_rural_arrears_drop_outperforms_hidden_vendor_pass_throughs",
                "knowledge_gained": "appropriations_chair_harlan_just_filed_surprise_section_914b_safe_harbor_substitute",
            },
            cause="Miriam's Stowe arrears proof and Konrad's unpaid observation break Sorenson's skepticism as Harlan springs a floor substitute",
        ),
        "",
        "SENATOR PAULA SORENSON",
        "Fair point from the hallway, Mr. Lindner, and I respect a man who stays behind his own line while serving out a Swiss order without whining. As for you, Ms. Hale: four full points below private-vendor arrears at minus eighteen degrees is the first honest piece of rural arithmetic anyone put on my desk all week.",
        "Do NOT write my name into your press release yet, Owen, because I decide on the floor after I hear Chairman Pritchard's full sworn record at nine-thirty. Before you walk out smiling, though, check your phone! Chairman Harlan did not sit idle while we drank coffee.",
        "",
        "Owen Gallagher reads Pritchard's flashing text, his crisp Capitol Hill poise snapping straight into cold emergency speed. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_section_914b_substitute",
            magnitude=75,
            changes={
                "ownership_possession": "appropriations_chair_gerald_harlan_filed_at_senate_desk",
                "spatial_location": "us_senate_floor_parliamentarian_desk",
                "functional_or_digital_state": "surprise_second_degree_floor_substitute_delaying_liheap_penalties_to_2029_where_vendors_waive_direct_consumer_late_fees_threatening_western_cosponsors",
            },
            cause="Appropriations Chair Gerald Harlan springs a slick Second-Degree Floor Substitute Amendment 85 minutes before cloture",
        ),
        "",
        "OWEN GALLAGHER",
        "Damn it, Gerald Harlan just dropped a surprise Second-Degree Floor Substitute Amendment onto the Senate desk: 'Section Nine-Fourteen-B Safe Harbor Sunset'! He delays Massachusetts's LIHEAP penalty until 2029 ONLY for vendors waiving direct consumer late fees, and two of our Western conservative co-sponsors are already wobbling because it sounds like a bipartisan compromise!",
        "",
        "CLAIRE HARGROVE",
        "Wait a second, Owen! Read Harlan's exact words again: 'waiving direct consumer late fees'! That is Thomas Vermeer's EXACT Hartford Schedule B-Two loophole rewritten into federal statute! It bans direct late fees while legalizing his eleven-point-one-percent general winter base-rate surcharge nationwide! Grab Hartford's Saturday docket and meet Chairman Pritchard outside the floor doors RIGHT NOW!",
    ])
    beats.append((p178, {
        "turn_metadata": {
            "beat_id": 178,
            "scene_title": "Minus Eighteen in Daylight",
            "location_id": "loc_dirksen_caucus_124",
            "in_world_timestamp": "2027-02-10T08:35:00Z",
            "in_world_day_label": "Wednesday, Feb 10, 2027 - 8:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "40 minutes",
            "calendar_check": "Advances monotonically +40m from 2027-02-10T07:55:00Z to 2027-02-10T08:35:00Z (85 minutes before 10:00 AM Rule XXII cloture).",
            "why_cut_here": "Delivers Miriam's authentic Stowe rural breakthrough winning Sorenson's deep respect, then immediately snaps into Appropriations Chair Harlan's surprise Second-Degree Floor Substitute (Section 914-B) threatening to peel Western co-sponsors away before 9:30 AM.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Claire want Sorenson's 60th vote; Harlan wants Section 914-B's slick 'zero consumer late fee' compromise to strip away Pritchard's Western co-sponsors before cloture.",
                    "what_if_they_fail": "Western conservatives accept Harlan's fake safe harbor, S. Amdt. 412 collapses below 60, and Schedule B-Two's 11.1% base-rate surcharge becomes federal law.",
                    "why_now": "55 minutes until Pritchard's 9:30 AM floor speech and 85 minutes until the 10:00 AM Rule XXII gavel.",
                },
                "value_charge_flip": "senate_coalition: 59_rising_toward_60 -> ambushed_by_second_degree_substitute",
                "active_opposition_and_clock": "Harlan's Section 914-B Second-Degree Substitute peeling Western co-sponsors + 10:00 AM Rule XXII Cloture (85m).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Just as Stowe's rural arrears drop breaks Sorenson's skepticism, Appropriations leadership weaponizes Vermeer's exact Hartford 'zero direct consumer late fee' sleight-of-hand inside a federal second-degree floor substitute.",
            "pressure_and_dilemma": "Pritchard and Gallagher must expose the Schedule B-Two municipal pass-through loophole live on the U.S. Senate floor in under 30 minutes before wobbling Western senators take cover behind Harlan's 'compromise.'",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire instantly spots Schedule B-Two's rate-base surcharge hidden inside Harlan's 'zero direct consumer late fee' safe harbor.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Brussels's 7-7 council awaits Washington's 10:00 AM gavel (4:00 PM CET).",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Gallagher races straight to Chairman Pritchard with Hartford's Saturday docket and Room 253's Schedule C-four sworn transcript.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "active_latent",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Pritchard prepares to dismantle Harlan's Second-Degree Substitute on the floor at 9:30 AM.",
                },
            ],
            "who_knows_what": {
                "npc_paula_sorenson": {
                    "knows": ["Stowe's -18F rural arrears dropped 4 points below private vendors", "Harlan filed Section 914-B hiding Schedule B-Two's rate-base pass-through behind a direct late-fee waiver"],
                    "falsely_believes": ["Harlan might pull Section 914-B quietly once Pritchard calls out the loophole"],
                    "hides": ["Cold irritation watching her own Appropriations chair slip Vermeer's Connecticut surcharge onto the U.S. Senate floor"],
                    "must_not_know": ["That Brussels's 7-7 vote on Friday is riding directly on her floor roll call"],
                    "nested_tom": ["Sorenson believes Pritchard and Gallagher now hold the exact statutory ammunition needed to hold their Western co-sponsors"],
                },
                "npc_owen_gallagher": {
                    "knows": ["Harlan's Section 914-B is shaking two Western conservative co-sponsors", "Hartford's Schedule B-Two docket exposes the exact pass-through loophole inside Harlan's text"],
                    "falsely_believes": ["Exposing Section 914-B cleanly might even push their vote count past 60"],
                    "hides": ["Razor-sharp adrenaline realizing Claire's Saturday Hartford win just saved Wednesday's Senate floor"],
                    "must_not_know": ["Whether Sorenson will actually vote Aye until her name is called at 10:00 AM"],
                    "nested_tom": ["Gallagher believes Harlan underestimated how fast Massachusetts's Audit Board reads statutory riders"],
                },
            },
            "cause_and_effect": "Beat 177 Sorenson's sub-zero rural test -> Because Miriam proved Stowe's -18F arrears dropped 4 points while Harlan tried to hide Vermeer's Hartford Schedule B-Two loophole inside Section 914-B -> Claire and Gallagher sprint Hartford's docket straight to Chairman Pritchard for the 9:30 AM Senate floor collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_paula_sorenson",
                    "obvious_cliche_reaction": "Dramatically shakes Miriam's hand and declares she is Vote #60 right then and there.",
                    "original_chosen_reaction": "Acknowledges Stowe's rural proof with dry respect, refuses to sign any press release prematurely, and points Gallagher straight at Harlan's live floor ambush.",
                    "new_light_reframe": "Preserves genuine roll-call suspense straight to the 10:00 AM Senate floor gavel.",
                    "voice_fingerprint_check": "Crisp, unsentimental Senate veteran discipline.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet poise seeing Beat 167's Hartford Schedule B-Two audit suddenly become the exact key to the U.S. Senate floor.",
                    "whole_life_pressure": "Twenty minutes to clear public gallery security lines before the 9:30 AM Senate floor debate opens.",
                    "sensory_perceptions": {"sight": "Sorenson's eyes meeting his across the glass frame with unexpected respect", "hearing": "Claire naming Hartford's Schedule B-Two loophole on the spot", "touch_and_kinesthetics": "Coach stub and Bern slip flat in his wool pocket", "smell": "Paper and winter corridor air", "taste": "Clean coffee finish"},
                    "triggered_memories": ["Beat 164 watching Rachel and Nora uncover Schedule B-Two in Hartford snow"],
                    "emotions": {"surface_emotion": "austere steady calm", "hidden_underlying_emotion": "quiet pride watching Miriam's honest Stowe craft stand completely on its own"},
                    "needs": ["Take a silent public gallery seat above the Senate chamber honoring October 2028"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; grounded equilibrium seeing real institutional counter-moves unfold.",
                    "whole_life_pressure": "Walking straight across Capitol Plaza into Senate public gallery security with Claire, Nora, and Rachel.",
                    "sensory_perceptions": {"sight": "Sorenson closing her leather binder sharply", "hearing": "Gallagher reading Section 914-B off his phone", "touch_and_kinesthetics": "Stowe municipal sheet sliding cleanly into her satchel", "smell": "Old oak and wool coats", "taste": "Dry winter air"},
                    "triggered_memories": ["Beat 167 Ellen McGrath calling Schedule B-Two an unlisted rate hike in Hartford"],
                    "emotions": {"surface_emotion": "composed razor focus", "hidden_underlying_emotion": "fierce gratitude that Hartford's Saturday grind wasn't wasted"},
                    "needs": ["Get into the Senate gallery by 9:25 AM and watch Pritchard hold the floor"],
                    "intentions": "Gather notebooks and follow Claire across to the Capitol public gallery.",
                    "internal_monologue": "Harlan copied Thomas Vermeer's Hartford loophole almost word for word. Good thing Ellen McGrath already put Schedule B-Two onto public record Saturday.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_preemption_record_test firing at peak Hill evidentiary speed.",
                    "whole_life_pressure": "Two wobbling Western conservative chiefs of staff waiting outside the Senate Reception Room right now.",
                    "sensory_perceptions": {"sight": "Rachel handing him the exact highlighted Hartford Schedule B-Two tariff sheet", "hearing": "Capitol subway bells faint below Dirksen", "touch_and_kinesthetics": "Leather binder snapping crisp under his arm", "smell": "Fresh toner and cold corridor air", "taste": "Sharp espresso"},
                    "triggered_memories": ["Beat 158 entering Schedule C-four under 18 U.S.C. 1001 in Room 253"],
                    "emotions": {"surface_emotion": "electric litigation command", "hidden_underlying_emotion": "ferocious relish catching Appropriations red-handed with an unlisted homeowner surcharge"},
                    "needs": ["Put Hartford's Schedule B-Two sheet straight into Chairman Pritchard's hand before 9:00 AM"],
                    "intentions": "Sprint to the Capitol basement subway, lock the two Western co-sponsors back down, and load Pritchard's 9:30 AM floor desk.",
                    "internal_monologue": "A hidden eleven-point-one-percent winter homeowner gas surcharge dressed up as a safe harbor. Wait until my two Western fiscal hawks read line nine of Hartford's docket.",
                },
                {
                    "character_id": "npc_paula_sorenson",
                    "entity_type": "human",
                    "unconscious_effects": "Veteran Midwestern pride hardening against Appropriations' backroom loophole.",
                    "whole_life_pressure": "Floor debate opens in fifty-five minutes; Harlan will catch her at the chamber door.",
                    "sensory_perceptions": {"sight": "Claire and Gallagher moving with zero panic and pure paper proof", "hearing": "Miriam's quiet phrase about families stopping opening envelopes when trust breaks", "touch_and_kinesthetics": "Folder edge firm under her fingertips", "smell": "Cold stone and wool", "taste": "Plain water"},
                    "triggered_memories": ["Small-town Minnesota utility board meetings where one buried rider angered three counties"],
                    "emotions": {"surface_emotion": "guarded dry composure", "hidden_underlying_emotion": "growing certainty that Gerald Harlan just overplayed his hand"},
                    "needs": ["Hear Chairman Pritchard confront Harlan live on the floor before casting Vote #60"],
                    "intentions": "Walk cleanly to the Senate floor and watch whether Harlan can defend Schedule B-Two in open C-SPAN daylight.",
                    "internal_monologue": "Four points below private arrears at minus eighteen, and Gerald tries to slip an unlisted eleven-percent homeowner pass-through onto the floor at eight-thirty. Let us hear how he explains that under the gallery lights.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_geneva_open_benchmark_rule holding vigilant in Brussels at 2:35 PM CET.",
                    "whole_life_pressure": "Belgian Federal Trade Ministry press office asking for her reaction to Vermeer's new Antwerp zero-royalty briefing.",
                    "sensory_perceptions": {"sight": "C-SPAN Senate floor live feed open beside Antwerp's notarized court ledger", "hearing": "Brussels rain tapping high windows near Schuman Square", "touch_and_kinesthetics": "Silver pen tapping slowly beside her diplomatic binder", "smell": "Strong black coffee and damp limestone", "taste": "Crisp espresso"},
                    "triggered_memories": ["Beat 175 Belgium's Trade Minister tying Friday's tiebreaker directly to Wednesday's Senate gavel"],
                    "emotions": {"surface_emotion": "austere diplomatic steadiness", "hidden_underlying_emotion": "sharp vigilance watching both Washington's 10:00 AM floor and Vermeer's quiet Brussels pivot"},
                    "needs": ["See S. Amdt. 412 clear 60 votes in eighty-five minutes so she can carry Washington's gavel into Brussels Thursday"],
                    "intentions": "Watch the Senate floor debate live and dial Claire the instant the roll call closes.",
                    "internal_monologue": "Eighty-five minutes until Washington counts to sixty, and Thomas Vermeer is already whispering zero-royalty promises inside Belgium's trade ministry. Hold your floor, Kenneth Pritchard.",
                    "offscreen_activity": "Monitors C-SPAN's live Senate chamber feed in Brussels while tracking Thomas Vermeer's quiet pre-council meetings with Belgian trade officials.",
                },
            ],
        },
        "screenplay_beat": {"script": s178},
        "player_handoff": {
            "active_dilemma": "Miriam's Stowe -18F arrears proof cracked Senator Paula Sorenson's skepticism, yet Appropriations Chair Gerald Harlan just dropped a surprise Second-Degree Floor Substitute (Section 914-B) copying Vermeer's Hartford Schedule B-Two loophole to peel away two Western conservative co-sponsors.",
            "prompt": "Cross to the U.S. Senate Public Gallery strictly behind the unpaid spectator rail beside Miriam, Claire, Nora, and Rachel as Chairman Pritchard and Owen Gallagher confront Harlan's Section 914-B ambush at 9:35 AM.",
        },
    }))

    # =========================================================================
    # BEAT 179: Wed Feb 10, 2027 - 9:35 AM | U.S. Senate Chamber & Public Gallery | "The Second-Degree Ambush"
    # =========================================================================
    p179 = (
        "Advancing one hour across snowy Capitol Plaza through public visitor security to 9:35 AM inside the hushed "
        "public gallery overlooking the United States Senate chamber with twenty-five minutes left until Rule Twenty-Two "
        "cloture, I keep my wool coat folded across my knees and my intact October 2028 Bern censure slip tucked cleanly "
        "inside my breast pocket beside Miriam, Claire Hargrove, Dr. Nora Lindholm, and Dr. Rachel Solis so not one "
        "whisper of unauthorized floor consulting leaves my lips. Looking straight down at the mahogany desks as "
        "Appropriations Chairman Gerald Harlan unveils Section Nine-Fourteen-B to peel off two Western co-sponsors, "
        "I watch Owen Gallagher hand Chairman Kenneth Pritchard Hartford's unsealed Schedule B-Two sheet right beside "
        "Thomas Vermeer's sworn Room Two-Fifty-Three transcript."
    )
    s179 = "\n".join([
        "INT. U.S. SENATE CHAMBER AND PUBLIC GALLERY - MORNING",
        "",
        "Chamber lights blaze over mahogany desks. Behind the public rail sit Konrad, Miriam, Claire, Nora, and Rachel as Appropriations Chairman Gerald Harlan rises opposite Senator Kenneth Pritchard and Owen Gallagher. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_us_senate_chamber",
            magnitude=50,
            changes={
                "lighting": "bright_c_span_chamber_lights_over_mahogany_senate_desks",
                "atmosphere": "live_floor_collision_over_second_degree_substitute_before_rule_22_cloture",
                "access_security": "open_public_senate_gallery_konrad_silent_behind_spectator_rail",
            },
            cause="U.S. Senate floor convenes final 25-minute debate on S. Amdt. 412 and Harlan's Section 914-B substitute",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_gerald_harlan",
            magnitude=50,
            changes={
                "location": "us_senate_chamber",
                "age": 67,
                "role": "us_senate_appropriations_committee_chairman",
                "emotional": "commanding_senate_baron_assurance -> stung_exposed_irritation",
                "knowledge_gained": "pritchard_entered_hartford_schedule_b2_and_vermeer_sworn_11_4_percent_transcript_onto_congressional_record",
            },
            cause="Chairman Harlan faces Pritchard and Gallagher's live statutory rebuttal of Section 914-B on the Senate floor",
        ),
        "",
        "SENATOR GERALD HARLAN",
        "Mr. President, spare this chamber federalism theater over a winter heating bill! My Second-Degree Substitute, Section Nine-Fourteen-B, extends every state's LIHEAP protection straight through 2029 whenever a certified stability vendor waives direct consumer late fees to zero percent! That answers Massachusetts's fears, protects vulnerable winter grids, and spares sixty senators from voting against energy reliability! I urge our Western colleagues to table S-Amendment Four-Twelve cleanly and adopt Nine-Fourteen-B!",
        "",
        "Gallagher slides two certified exhibits onto Pritchard's desk. Pritchard lifts both sheets cleanly. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_preemption_record_test",
            trigger_id="trg_senate_preemption_record_test",
            targets=["npc_owen_gallagher"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "entering_sworn_room_253_and_hartford_schedule_b2_onto_congressional_record",
            },
            cause="Owen Gallagher enters Vermeer's sworn 11.4% Room 253 admission and Hartford's 11.1% Schedule B-Two docket directly onto the Senate floor record",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_floor_jurisdiction_oath",
            trigger_id="trg_senate_floor_jurisdiction_oath",
            targets=["npc_kenneth_pritchard"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "dismantling_harlan_second_degree_substitute_in_open_floor_debate",
            },
            cause="Senator Kenneth Pritchard reads sworn Schedule C-four and Schedule B-Two into the Congressional Record to hold Western co-sponsors and answer Vote #60",
        ),
        "",
        "SENATOR KENNETH PRITCHARD",
        "Will the distinguished Chairman of Appropriations yield for ONE factual question under Rule Sixteen before he sells our Western colleagues a bridge in February?! Read page fourteen of my subcommittee's sworn Room Two-Fifty-Three transcript, entered under penalty of eighteen U.S.C. one-thousand-one: Thomas Vermeer of Adaptive Civic Systems testified under oath that his American tariff models eleven-point-four percent deferred reconciliation revenue!",
        "Now read what happened four days later in Hartford when Connecticut Utility Commissioner Ellen McGrath audited Mr. Vermeer's exact 'zero direct consumer late fee' compromise! Under Schedule B-Two, waiving direct consumer late fees simply shifts an UNLISTED ELEVEN-POINT-ONE-PERCENT SURCHARGE straight onto every homeowner's general winter heating base rate without a single public rate case! Section Nine-Fourteen-B does NOT protect rural ratepayers, Gerald; it writes an overseas vendor's hidden gas tax straight into federal appropriations law while holding forty-eight million dollars of Massachusetts winter heat hostage!",
        "Six sovereign New England governors, including New Hampshire's Concord Clause, certified zero-surcharge open retention at seventy-nine-point-five percent in urban Dorchester and seventy-nine-point-three percent at minus eighteen degrees in rural Stowe! Vote NO on Nine-Fourteen-B, defend regular committee order, and vote AYE on S-Amendment Four-Twelve!",
        "",
        "Row two's Western co-sponsors pull back from Harlan's clerk as the ten o'clock Rule XXII bell chimes.",
        "",
        "CLAIRE HARGROVE",
        "He held both Western co-sponsors cleanly, Miriam, and look at Paula Sorenson laying her pen flat beside Stowe's sheet. Nine-Fourteen-B is dead on arrival. Now the whole room comes down to Minnesota's chair.",
    ])
    beats.append((p179, {
        "turn_metadata": {
            "beat_id": 179,
            "scene_title": "The Second-Degree Ambush",
            "location_id": "loc_us_senate_chamber",
            "in_world_timestamp": "2027-02-10T09:35:00Z",
            "in_world_day_label": "Wednesday, Feb 10, 2027 - 9:35 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour",
            "calendar_check": "Advances monotonically +1h 00m from 2027-02-10T08:35:00Z to 2027-02-10T09:35:00Z inside the U.S. Senate Chamber ahead of the 10:00 AM Rule XXII roll call.",
            "why_cut_here": "Collides Harlan's slick Section 914-B floor ambush directly against Owen Gallagher's and Chairman Pritchard's firing triggers, exposing the Schedule B-Two homeowner surcharge live on C-SPAN and cutting right as the 10:00 AM Rule XXII roll-call bell rings.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Chairman Pritchard and Owen Gallagher want to crush Harlan's Section 914-B substitute and hold 59+1 votes onto S. Amdt. 412; Harlan wants to peel away Western fiscal conservatives.",
                    "what_if_they_fail": "Section 914-B passes as a fake compromise, legalizing Schedule B-Two's 11.1% municipal pass-through nationally and killing S. Amdt. 412.",
                    "why_now": "Final floor debate minutes before the 10:00 AM Rule XXII Cloture bell.",
                },
                "value_charge_flip": "harlan_ambush: dangerous_split -> exposed_on_congressional_record",
                "active_opposition_and_clock": "Appropriations Chairman Gerald Harlan's Section 914-B + 10:00 AM Rule XXII Cloture bell ringing now.",
                "someone_behaves_badly": "Appropriations Chairman Gerald Harlan attempts to smuggle Vermeer's rejected Connecticut rate-base pass-through into federal law disguised as a consumer-friendly late-fee waiver.",
            },
            "core_problem": "Harlan's 'zero direct consumer late fee' safe harbor looks seductively moderate until Pritchard reads Vermeer's sworn Room 253 admission and Ellen McGrath's Hartford Schedule B-Two proof straight into the Congressional Record.",
            "pressure_and_dilemma": "Even with Harlan's substitute dismantled and both Western co-sponsors locked back in at 59, Senator Paula Sorenson still has not cast Vote #60.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire watches silently from the gallery as Massachusetts's and Hartford's unredacted ledgers anchor the U.S. Senate floor.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter watches C-SPAN live in Brussels at 3:35 PM CET alongside Antwerp's docket.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "firing",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Fires live on the Senate floor as Gallagher delivers Vermeer's sworn Room 253 transcript and Hartford Schedule B-Two onto Pritchard's mahogany desk.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "firing",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Fires at full legislative authority as Pritchard exposes Harlan's hidden 11.1% homeowner surcharge live on C-SPAN.",
                },
            ],
            "who_knows_what": {
                "npc_gerald_harlan": {
                    "knows": ["Pritchard just read Vermeer's sworn 11.4% Room 253 transcript and Hartford's 11.1% Schedule B-Two pass-through onto the Congressional Record", "Both Western co-sponsors just backed away from Section 914-B"],
                    "falsely_believes": ["His 7:15 AM $14M weatherization warning still holds Paula Sorenson at 59-41"],
                    "hides": ["Furious pride knowing Pritchard just humiliated an Appropriations floor substitute on live C-SPAN"],
                    "must_not_know": ["That Sorenson already verified Stowe's 4-point rural arrears drop at 8:35 AM"],
                    "nested_tom": ["Harlan believes Pritchard will pay heavily for this in March when his broadband bill hits Appropriations"],
                },
                "npc_kenneth_pritchard": {
                    "knows": ["Both Western co-sponsors held firm", "Harlan had zero counter-arithmetic for Schedule B-Two", "59 Aye votes are locked going into the 10:00 AM roll call"],
                    "falsely_believes": ["Harlan might still try one parliamentary point of order before the clerk starts calling names"],
                    "hides": ["Fierce veteran pride defending his Commerce gavel under the chamber lights"],
                    "must_not_know": ["For certain how Paula Sorenson votes until the clerk reaches the S's"],
                    "nested_tom": ["Pritchard believes Owen Gallagher's Room 253 + Hartford paper trail just gave every fiscal conservative cover to vote Aye"],
                },
            },
            "cause_and_effect": "Beat 178 discovery of Section 914-B -> Because Gallagher and Pritchard fire both Senate triggers live on the floor entering Schedule C-four and Hartford's Schedule B-Two into permanent print -> Harlan's fake safe harbor collapses, locking 59 Aye votes cleanly as the 10:00 AM Rule XXII roll call begins.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "obvious_cliche_reaction": "Delivers a sweeping sentimental monologue about democracy and human dignity.",
                    "original_chosen_reaction": "Targets the exact statutory loophole—turning Harlan's 'zero consumer late fee' safe harbor into a 'hidden 11.1% homeowner winter gas tax' in plain conservative fiscal terms.",
                    "new_light_reframe": "Explains authentically why two Western fiscal hawks reject Harlan's substitute on the spot.",
                    "voice_fingerprint_check": "Acidic Senate institutionalist precision ('sell our Western colleagues a bridge in February', 'regular committee order').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Still awe behind the public gallery rail watching six months of unrigged empirical craft land straight onto the Congressional Record without his name ever needing to be called.",
                    "whole_life_pressure": "Gallery guard watching spectators strictly for silence and zero electronics.",
                    "sensory_perceptions": {"sight": "Two Western senators pulling their sheets back from Harlan's whip clerk", "hearing": "The bright brass Rule XXII roll-call bell ringing across the chamber", "touch_and_kinesthetics": "Miriam's warm forearm brushing his wool sleeve lightly on the gallery bench", "smell": "Polished gallery wood and cold wool", "taste": "Clean air"},
                    "triggered_memories": ["Beat 171 speaking one unpaid sentence six feet behind Dirksen's balustrade"],
                    "emotions": {"surface_emotion": "unblinking still composure", "hidden_underlying_emotion": "deep quiet wonder at how unforced truth scales when nobody cheats the denominator"},
                    "needs": ["Witness the 10:00 AM Rule XXII roll call silently honoring Bern's October 2028 rail"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_kenneth_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_floor_jurisdiction_oath burning crisp and clean as his gavel's record holds the chamber.",
                    "whole_life_pressure": "Knowing with 100% certainty his spring rural broadband bill is dead in Harlan's committee the second this gavel falls.",
                    "sensory_perceptions": {"sight": "Harlan's reddened neck two desks over and Sorenson's flat pen", "hearing": "Clerk stepping forward for the Rule XXII call", "touch_and_kinesthetics": "Sworn Room 253 transcript warm in his left hand", "smell": "Old mahogany and wool suits", "taste": "Dry throat"},
                    "triggered_memories": ["Twenty-two years on the Commerce Committee watching Appropriations try to swallow subcommittee hearings"],
                    "emotions": {"surface_emotion": "flinty parliamentary command", "hidden_underlying_emotion": "quiet cold resolve accepting the price on his spring broadband bill"},
                    "needs": ["Watch Paula Sorenson stand up when the Clerk calls her name"],
                    "intentions": "Hold his seat stone-still through the roll call and meet Harlan's glare without blinking.",
                    "internal_monologue": "My broadband bill just died until 2028, and I do not regret one syllable. Your move, Paula.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_preemption_record_test fully discharged onto the permanent Congressional Record.",
                    "whole_life_pressure": "Standing upright along the floor staff rail holding his breath for sixty names.",
                    "sensory_perceptions": {"sight": "Pritchard setting both certified exhibits cleanly onto the Senate clerk's print tray", "hearing": "First roll-call names echoing down the well", "touch_and_kinesthetics": "Leather binder pressed tight against his ribs", "smell": "Ink and warm chamber air", "taste": "Stale coffee"},
                    "triggered_memories": ["Beat 135 warning Claire and Hofstetter in Boston Public Library how thin their Washington ice was"],
                    "emotions": {"surface_emotion": "razor calm staff discipline", "hidden_underlying_emotion": "rare stunned pride watching a real evidentiary record beat K Street"},
                    "needs": ["Tally every Aye down to sixty"],
                    "intentions": "Check off every confirmed vote cleanly as the Clerk reaches the S's.",
                    "internal_monologue": "Fifty-nine locked, Nine-Fourteen-B crushed cleanly. Come on, Senator Sorenson.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant steady and hushed behind the gallery rail.",
                    "whole_life_pressure": "$48M in Massachusetts winter heating aid and Worcester, Springfield, and Lowell hanging on the next twelve minutes.",
                    "sensory_perceptions": {"sight": "Senator Sorenson sitting perfectly still down on the floor", "hearing": "The Clerk beginning the alphabetical Rule XXII call", "touch_and_kinesthetics": "Fingers folded steady over her leather satchel", "smell": "Gallery cedar and winter wool", "taste": "Clean water"},
                    "triggered_memories": ["Beat 159 hearing Section 914 hold $48M hostage in Dirksen's marble corridor"],
                    "emotions": {"surface_emotion": "still dignified vigilance", "hidden_underlying_emotion": "fierce breathless hope as the roll call opens"},
                    "needs": ["Hear sixty Ayes land on the Senate Clerk's tally"],
                    "intentions": "Watch the well without moving until the presiding officer calls the final count.",
                    "internal_monologue": "Every unredacted table from Elm City, Dorchester, Hartford, and Stowe is sitting down on that mahogany desk. Now count to sixty.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_diane_calloway",
                    "entity_type": "human",
                    "unconscious_effects": "Steady Massachusetts regulatory readiness beside the Governor's chief counsel on Beacon Hill.",
                    "whole_life_pressure": "Three unsigned Audit Board expansion orders for Worcester, Springfield, and Lowell sitting open on the Governor's desk.",
                    "sensory_perceptions": {"sight": "C-SPAN muted captions flashing Pritchard's Schedule B-Two floor rebuttal on the State House screen", "hearing": "Governor's chief counsel asking for the exact roll-call countdown", "touch_and_kinesthetics": "Fountain pen uncapped beside the three unfreeze orders", "smell": "Beacon Hill coffee and cold marble", "taste": "Hot black tea"},
                    "triggered_memories": ["Beat 161 telling Claire Beacon Hill cannot gamble $48M solo"],
                    "emotions": {"surface_emotion": "calm executive control", "hidden_underlying_emotion": "rising electric optimism watching Pritchard crush Section 914-B"},
                    "needs": ["Get the Governor's signature on the three Audit Board unfreeze orders the minute cloture hits 60"],
                    "intentions": "Dial Claire Hargrove directly once the presiding officer announces the Senate vote.",
                    "internal_monologue": "Chairman Pritchard just buried Nine-Fourteen-B in broad daylight. Keep the Governor's pen ready; Worcester, Springfield, and Lowell are ten minutes from waking up.",
                    "offscreen_activity": "Watches the live Senate floor debate beside the Massachusetts Governor's counsel with the Worcester, Springfield, and Lowell unfreeze orders ready for signature.",
                },
            ],
        },
        "screenplay_beat": {"script": s179},
        "player_handoff": {
            "active_dilemma": "Chairman Pritchard and Owen Gallagher just dismantled Harlan's Section 914-B ambush live on the Senate floor, holding all 59 confirmed Aye votes as the 10:00 AM Rule XXII Cloture roll call opens and every eye turns to undecided Senator Paula Sorenson.",
            "prompt": "Remain silent behind the public gallery rail beside Miriam, Claire, Nora, and Rachel through the final twelve minutes of the Rule XXII Senate Cloture roll call.",
        },
    }))

    # =========================================================================
    # BEAT 180: Wed Feb 10, 2027 - 10:12 AM | U.S. Senate Chamber & Public Gallery | "Sixty to Forty"
    # =========================================================================
    p180 = (
        "Sitting completely motionless behind the public gallery rail through thirty-seven taut minutes as the Senate "
        "Clerk tables Section Nine-Fourteen-B cleanly and calls the final Rule Twenty-Two cloture roll on S-Amendment "
        "Four-Twelve right up to fifty-nine Ayes and forty Nays with a single name still unrecorded on the tall sheet, "
        "I rest my warm fingertips lightly beside Miriam's sleeve without speaking a word as Senator Paula Sorenson "
        "rises from her Appropriations chair and the presiding officer's ivory gavel settles both Section Nine-Fourteen "
        "and the real personal price Chairman Kenneth Pritchard just paid on the floor."
    )
    s180 = "\n".join([
        "INT. U.S. SENATE CHAMBER AND PUBLIC GALLERY - MORNING",
        "",
        "Complete hush locks the chamber at FIFTY-NINE AYES, FORTY NAYS. Behind the public gallery rail, Konrad rests his fingers beside Miriam's sleeve as Senator Paula Sorenson rises from row three. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_s_amdt_412_filing",
            magnitude=100,
            changes={
                "ownership_possession": "us_senate_clerk_certified_passed_60_to_40_striking_section_914",
                "spatial_location": "us_senate_chamber_clerk_desk",
                "functional_or_digital_state": "cloture_invoked_and_s_amdt_412_adopted_60_to_40_permanently_striking_section_914_and_preserving_48m_ma_liheap_grants",
            },
            cause="Senator Paula Sorenson casts decisive 60th Aye stripping Section 914 cleanly from the Winter Energy Reliability Omnibus",
        ),
        "",
        "SENATE ROLL-CALL CLERK",
        "Ms. Sorenson of Minnesota?",
        "",
        "SENATOR PAULA SORENSON",
        "Mr. President, Minnesota rural co-ops run on plain paper, not hidden eleven-percent surcharges. Aye. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_paula_sorenson",
            magnitude=75,
            changes={
                "emotional": "austere_convinced_vigilance -> unshakeable_midwestern_pride",
                "social_relational": "cast_decisive_60th_senate_vote_striking_section_914_for_open_rural_and_urban_utility_audits",
            },
            cause="Senator Sorenson chooses verified rural Stowe math and open ratepayer daylight over Appropriations earmark pressure",
        ),
        "",
        "THE PRESIDING OFFICER",
        "On this vote, the yeas are SIXTY, the nays are FORTY! Three-fifths of the Senators duly chosen and sworn having voted in the affirmative, cloture is invoked and S-Amendment Four-Twelve is AGREED TO! Section Nine-Fourteen is formally STRICKEN from the Federal Winter Energy Reliability Omnibus!",
        "",
        "The ivory gavel cracks once. Owen Gallagher exhales quietly at the staff rail as Harlan stops beside Pritchard's desk. "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_preemption_record_test",
            trigger_id="trg_senate_preemption_record_test",
            targets=["npc_owen_gallagher"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_on_60_to_40_senate_floor_strike",
            },
            cause="Section 408 and Section 914 federal preemption defeated cleanly on permanent sworn U.S. Senate record",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_senate_floor_jurisdiction_oath",
            trigger_id="trg_senate_floor_jurisdiction_oath",
            targets=["npc_kenneth_pritchard"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_regular_order_gavel_defended_at_real_broadband_cost",
            },
            cause="Chairman Pritchard's Rule XVI floor strike S. Amdt. 412 clears Rule XXII cloture 60-40, expiring his floor oath cleanly",
        ),
        "",
        "SENATOR GERALD HARLAN",
        "Sixty to forty on an omnibus rider, Kenneth. Congratulations on your regular-order sermon. Now scratch your spring rural broadband appropriation straight off my March markup calendar, because it is sitting in a drawer until 2028, and tell Minnesota her weatherization chair waits in line too.",
        "",
        "SENATOR KENNETH PRITCHARD",
        "Keep the broadband bill in your drawer until 2028, Gerald; I priced that bill Monday morning before I called the Parliamentarian. My subcommittee still owns its sworn gavel, six sovereign governors still own their winter grids, and not one homeowner in Connecticut, Massachusetts, or Minnesota is paying an overseas eleven-percent hidden surcharge today. Good morning, Mr. Chairman. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_kenneth_pritchard",
            magnitude=50,
            changes={
                "emotional": "flinty_regular_order_command -> austere_scarred_institutional_peace",
                "social_relational": "accepted_real_spring_broadband_delay_to_defend_commerce_jurisdiction_and_pass_s_amdt_412_60_to_40",
            },
            cause="Pritchard absorbs Harlan's genuine broadband retaliation without blinking after winning 60-40",
        ),
        "",
        "CLAIRE HARGROVE",
        "Forty-eight million dollars in Massachusetts winter heat saved cleanly on the Senate floor, Rachel, Nora, Miriam. Not one backroom compromise anywhere in the bill, and look down in the well at Kenneth Pritchard taking Gerald Harlan's March broadband retaliation straight on the chin without blinking once.",
        "",
        "RACHEL SOLIS",
        "Sixty to forty, Claire, and every single sworn decimal from Dorchester, Hartford, and Stowe now sits locked inside permanent Senate print! Look at Owen Gallagher already signaling us from the staff rail to meet him down in the rotunda alcove.",
        "",
        "MIRIAM",
        "Sixty to forty, Konrad. Zero strings tied to anyone in this building, your October 2028 Bern rail spotless to the inch, and not one shortcut taken anywhere on the hill. Now let us get downstairs to the rotunda alcove; Commissioner Calloway and Brussels are both dialing in ten minutes.",
    ])
    beats.append((p180, {
        "turn_metadata": {
            "beat_id": 180,
            "scene_title": "Sixty to Forty",
            "location_id": "loc_us_senate_chamber",
            "in_world_timestamp": "2027-02-10T10:12:00Z",
            "in_world_day_label": "Wednesday, Feb 10, 2027 - 10:12 AM",
        },
        "author_simulation": {
            "time_step_duration": "37 minutes",
            "calendar_check": "Advances monotonically +37m from 2027-02-10T09:35:00Z to 2027-02-10T10:12:00Z as the Rule XXII Cloture roll call concludes 60-40.",
            "why_cut_here": "Delivers the decisive 60-40 Senate gavel via Senator Paula Sorenson's Aye, expires both Washington triggers cleanly (trg_senate_preemption_record_test and trg_senate_floor_jurisdiction_oath), honors Pritchard's real broadband loss, and pivots cleanly toward Brussels.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "The entire six-state coalition and Pritchard need Vote #60 from Senator Sorenson; Harlan needs 41 Nays to lock Section 914 permanently.",
                    "what_if_they_fail": "59-41 kills S. Amdt. 412 permanently, forfeits $48M MA LIHEAP, and collapses Brussels Friday.",
                    "why_now": "Final unrecorded name on the Rule XXII Cloture roll call.",
                },
                "value_charge_flip": "section_914_threat: 59_short -> stricken_60_to_40_at_real_cost",
                "active_opposition_and_clock": "Harlan's real March broadband retaliation + Brussels's 7-7 Ministerial Council still ticking 48 hours away.",
                "someone_behaves_badly": "Appropriations Chair Harlan coldly pulls Pritchard's spring rural broadband bill off the March calendar straight in the Senate well.",
            },
            "core_problem": "Winning 60-40 saves $48M in Massachusetts winter heating aid and kills federal preemption, yet proves institutional courage carries a real calendar cost for Chairman Pritchard—and Europe's Friday council is not won yet.",
            "pressure_and_dilemma": "Washington's verdict is finally secured cleanly on open denominators; now the entire transatlantic ledger moves straight to Friday's Brussels 7-7 Ministerial Council.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Awaits Beacon Hill lifting the three Audit Board freezes and Adaptive withdrawing its Consortium confidentiality claim.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Washington's 60-40 gavel now arms Hofstetter for Friday's 7-7 Brussels tiebreaker.",
                },
                {
                    "trigger_id": "trg_senate_preemption_record_test",
                    "status": "expired_explicitly",
                    "targets": ["npc_owen_gallagher"],
                    "interaction_or_collision": "Explicitly expired as S. Amdt. 412 clears 60-40 on the permanent sworn U.S. Senate record.",
                },
                {
                    "trigger_id": "trg_senate_floor_jurisdiction_oath",
                    "status": "expired_explicitly",
                    "targets": ["npc_kenneth_pritchard"],
                    "interaction_or_collision": "Explicitly expired as Section 914 is formally stricken on roll call while honoring Pritchard's real broadband penalty.",
                },
            ],
            "who_knows_what": {
                "npc_kenneth_pritchard": {
                    "knows": ["S. Amdt. 412 passed 60-40", "Harlan genuinely shelved his spring rural broadband bill until 2028"],
                    "falsely_believes": ["His day's work ends once the roll call closes"],
                    "hides": ["Quiet deep satisfaction knowing his Commerce gavel meant something today"],
                    "must_not_know": ["What zero-royalty Belgian license Thomas Vermeer is pitching in Brussels right now"],
                    "nested_tom": ["Pritchard believes Paula Sorenson just earned the quiet respect of half the Senate floor"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Section 914 is stricken 60-40", "$48M MA LIHEAP winter grants are safe"],
                    "falsely_believes": ["Belgium's Friday tiebreaker is now almost automatic after Washington's 60-40 gavel"],
                    "hides": ["Fierce warm relief feeling six months of Delaware and Beacon Hill weight lift off her chest"],
                    "must_not_know": ["That Thomas Vermeer just tabled a last-minute zero-royalty Belgian license offer to hold Minister De Vries in Brussels"],
                    "nested_tom": ["Claire believes Commissioner Calloway is already walking the three unfreeze orders across Beacon Hill"],
                },
            },
            "cause_and_effect": "Beat 179 exposure of Section 914-B -> Because Senator Paula Sorenson casts the decisive 60th Aye -> S. Amdt. 412 passes 60-40, permanently striking Section 914, expiring both Washington triggers cleanly, costing Pritchard his spring broadband bill, and launching the final 48-hour sprint to Brussels.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_kenneth_pritchard",
                    "obvious_cliche_reaction": "Gets a miraculous call that Harlan relented and restored his broadband bill anyway.",
                    "original_chosen_reaction": "Takes the real broadband loss straight on the chin in the well without complaint, proving institutional dignity is never free.",
                    "new_light_reframe": "Locks Season 3's zero-cheap-reset integrity squarely into Washington's victory.",
                    "voice_fingerprint_check": "Dry, flinty Senate institutionalism ('I priced that bill Monday morning').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep settled quiet honoring October 2028 behind the gallery rail while witnessing Beat 1's remaining ten percent carry sixty U.S. Senate desks.",
                    "whole_life_pressure": "Descending narrow Capitol stone stairs to the rotunda alcove for Hofstetter's Brussels check-in.",
                    "sensory_perceptions": {"sight": "Sixty green lamps gleaming on the Senate tally board", "hearing": "The sharp crack of the presiding officer's ivory gavel", "touch_and_kinesthetics": "Miriam's warm squeeze on his wool wrist", "smell": "Old cedar gallery rail and cold marble", "taste": "Clean air"},
                    "triggered_memories": ["Beat 1 questioning whether autonomy is more than social gravity across two black coffees"],
                    "emotions": {"surface_emotion": "austere radiant stillness", "hidden_underlying_emotion": "profound unforced peace watching open daylight win at national scale"},
                    "needs": ["Hear Beacon Hill's unfreeze confirmation and Brussels's exact Friday odds cleanly from six feet back"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_paula_sorenson",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet Midwestern certainty having chosen empirical winter math over backroom threats.",
                    "whole_life_pressure": "Explaining her vote directly to Minnesota's rural electric co-op directors this afternoon.",
                    "sensory_perceptions": {"sight": "Harlan stalking past without meeting her eyes", "hearing": "Sixty to forty announced from the rostrum", "touch_and_kinesthetics": "Stowe's certified rural billing sheet folded neat into her blazer pocket", "smell": "Mahogany and warm lamps", "taste": "Clean water"},
                    "triggered_memories": ["Beat 178 Miriam saying rural families stop opening envelopes when nobody trusts them with an honest door"],
                    "emotions": {"surface_emotion": "dry unhurried steadiness", "hidden_underlying_emotion": "fierce satisfaction standing upright on her own two feet"},
                    "needs": ["Return to her office and brief Minnesota rural co-ops on Stowe's 4-point arrears drop"],
                    "intentions": "Walk cleanly off the floor ignoring Harlan's icy glare.",
                    "internal_monologue": "Sixty to forty. Let Gerald explain to northern Minnesota why he wanted to slip an unlisted eleven-percent vendor tax onto winter heating bills.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; profound grounded joy without triumphalism.",
                    "whole_life_pressure": "Dr. Sabine Hofstetter waiting across the ocean in ten minutes.",
                    "sensory_perceptions": {"sight": "Konrad's steady quiet profile beside her behind the public rail", "hearing": "Harlan's cold exchange fading under chamber chatter", "touch_and_kinesthetics": "Warm wool sleeve under her fingers", "smell": "Capitol stone and winter snow", "taste": "Clean air"},
                    "triggered_memories": ["Beat 58 AARC hearing, Beat 118 Swiss Consulate, Beat 158 Room 253, and now the U.S. Senate floor"],
                    "emotions": {"surface_emotion": "luminous quiet poise", "hidden_underlying_emotion": "deep love seeing how clean Konrad kept every single step of his wall"},
                    "needs": ["Step downstairs to the rotunda alcove and hear both Boston and Brussels"],
                    "intentions": "Lead Claire, Nora, and Rachel down to the rotunda alcove with Konrad six feet behind.",
                    "internal_monologue": "Sixty to forty, zero strings on my wrist, and forty-eight million dollars in winter heat saved. Now finish Brussels cleanly so we can go home to Vermont.",
                },
                {
                    "character_id": "npc_owen_gallagher",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_preemption_record_test expired cleanly with deep craft pride.",
                    "whole_life_pressure": "Certifying the Congressional Record print for both Beacon Hill and Geneva before lunch.",
                    "sensory_perceptions": {"sight": "Chairman Pritchard standing unbowed across from Harlan", "hearing": "Gavel settling S. Amdt. 412 permanently", "touch_and_kinesthetics": "Heavy floor binder lightening in his hands", "smell": "Warm Senate leather", "taste": "Dry air"},
                    "triggered_memories": ["Beat 157 reading Schedule C-four's 11.4% line in Dirksen Courtyard"],
                    "emotions": {"surface_emotion": "crisp satisfied command", "hidden_underlying_emotion": "genuine respect for the unsentimental circle up in the gallery"},
                    "needs": ["Hand Claire the certified Congressional Record print in the rotunda alcove at 11:20"],
                    "intentions": "Collect certified floor print from the Senate Clerk and join Pritchard in the rotunda alcove.",
                    "internal_monologue": "Sixty to forty on pure sworn arithmetic. Not a bad week on Capitol Hill.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Cool European realism instantly pivoting the second C-SPAN flashes 60-40 in Brussels (4:12 PM CET).",
                    "whole_life_pressure": "Sitting inside Belgium's Federal Trade Ministry anteroom holding his last domestic licensing counter-offer.",
                    "sensory_perceptions": {"sight": "Sixty-to-forty headline flashing silent across his slate tablet", "hearing": "Belgian ministry clerks murmuring down the marble hall", "touch_and_kinesthetics": "Clean linen folder resting square across his knees", "smell": "Brussels espresso and polished oak", "taste": "Bitter dark roast"},
                    "triggered_memories": ["Beat 167 conceding Hartford cleanly without raising his voice"],
                    "emotions": {"surface_emotion": "imperturbable continental calm", "hidden_underlying_emotion": "sharp acknowledgment that Friday's 8-7 margin now demands his final zero-royalty Antwerp offer"},
                    "needs": ["Persuade Minister Luc De Vries that a zero-royalty Belgian stability license protects Antwerp better than Geneva's binding veto"],
                    "intentions": "Step into De Vries's office at 4:30 PM CET and table his final European Interoperability Compromise.",
                    "internal_monologue": "Sixty to forty. Well played, Kenneth Pritchard and Claire Hargrove. One last play in Belgium, and if Luc De Vries rejects it Friday morning, Adaptive adapts.",
                    "offscreen_activity": "Watches Washington's 60-40 vote on his tablet in Brussels and steps into Belgium's Federal Trade Ministry with a final zero-royalty Belgian licensing offer.",
                },
            ],
        },
        "screenplay_beat": {"script": s180},
        "player_handoff": {
            "active_dilemma": "Senator Paula Sorenson cast the decisive 60th Aye! S. Amdt. 412 passed 60-40 striking Section 914 and saving $48M in Massachusetts LIHEAP grants—expiring both Washington triggers cleanly at the real cost of Pritchard's spring broadband bill—yet Thomas Vermeer is already moving inside Brussels ahead of Friday's 7-7 Ministerial Council.",
            "prompt": "Meet Pritchard, Gallagher, Commissioner Calloway, and Dr. Sabine Hofstetter in the Capitol Rotunda alcove at 11:20 AM while keeping six feet behind Bern's compliance rail.",
        },
    }))

    return beats


def build_beats_181_to_184() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 181-184 (Episode 14: The Price of Sixty)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 181: Wed Feb 10, 2027 - 11:20 AM | Capitol Rotunda Marble Alcove | "The Thaw and the Wire"
    # =========================================================================
    p181 = (
        "Advancing one hour and eight minutes to 11:20 AM inside the sunlit marble alcove off the Capitol Rotunda "
        "after the sixty-to-forty vote clears the clerk's desk, I take my familiar quiet spot six full feet back "
        "beside a fluted limestone column with my self-paid Amtrak coach stubs and intact October 2028 Bern censure "
        "slip flat in my coat pocket so zero Senate staff consulting or fee ever touches my name. Listening steadily "
        "as Owen Gallagher hands Claire Hargrove the certified Congressional Record print, Senator Kenneth Pritchard "
        "shares an unsentimental farewell, Commissioner Diane Calloway confirms Beacon Hill's thaw order, and "
        "Dr. Sabine Hofstetter breaks in from Brussels with Thomas Vermeer's last-ditch Belgian counter-offer, "
        "I watch the entire final forty-eight hours swing straight across the Atlantic."
    )
    s181 = "\n".join([
        "INT. CAPITOL ROTUNDA MARBLE ALCOVE - LATE MORNING",
        "",
        "Bright February sunlight slashes high stone windows. Owen Gallagher hands Claire Hargrove a ribbon-stamped Congressional Record print beside Senator Kenneth Pritchard while Konrad stands six full feet back beside a limestone column as Diane Calloway and Sabine Hofstetter connect live over speakerphone. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_rotunda_alcove",
            magnitude=25,
            changes={
                "lighting": "bright_late_morning_sunbeams_across_capitol_limestone",
                "atmosphere": "unsentimental_washington_farewell_pivoting_toward_brussels_tiebreaker",
                "access_security": "open_capitol_alcove_konrad_six_feet_back_by_column",
            },
            cause="Coalition receives certified 60-40 Senate print and Beacon Hill unfreeze notice while Brussels escalates",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_diane_calloway",
            magnitude=50,
            changes={
                "emotional": "sober_governor_freeze_pressure -> crisp_unfrozen_civic_command",
                "knowledge_gained": "ma_governor_signed_formal_unfreeze_order_for_worcester_springfield_and_lowell_audit_expansions",
            },
            cause="Massachusetts Governor lifts all three Audit Board expansion freezes after S. Amdt. 412 clears 60-40",
        ),
        "",
        "SENATOR KENNETH PRITCHARD",
        "Keep your ribbon-stamped floor print dry on the train north, Ms. Hargrove, and tell Gordon Bates in Concord his New Hampshire federalism clause carried four Western chairs today. Mr. Lindner, thank you for staying six feet behind that stone pillar all week; K Street checked our guest logs twice and walked away empty-handed. Now excuse me, Owen, I have a rural broadband press release to rewrite for next year. Good luck in Massachusetts.",
        "",
        "OWEN GALLAGHER",
        "Not every week a sworn committee record survives Appropriations, Claire, Miriam, Dr. Lindholm, Dr. Solis. Take that certified print straight onto Dr. Hofstetter's Brussels wire before midnight.",
        "",
        "COMMISSIONER DIANE CALLOWAY (OVER SPEAKER)",
        "Beacon Hill checking in live ten minutes after the gavel, Claire! Forty-eight million dollars in Massachusetts LIHEAP winter heating aid stands completely protected, AND the Governor just signed our formal executive order UNFREEZING Worcester, Springfield, and Lowell Open Civic Utility Audit Board expansions effective tomorrow afternoon! Come home to State Street by five PM Thursday to countersign all three charters in daylight.",
        "",
        "CLAIRE HARGROVE",
        "Three unfrozen Massachusetts cities and forty-eight million dollars in winter heat saved cleanly, Diane; Rachel and I will be on State Street at five tomorrow. Dr. Hofstetter, you are live from Brussels at five-twenty PM European time: did sixty to forty break Belgium's tie?",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Congratulations, Washington, sincerely, AND drop your coats immediately because Thomas Vermeer did NOT pack his bag when C-SPAN hit sixty! Thirty minutes ago he walked straight into Belgium's Federal Trade Ministry and pitched Minister Luc De Vries a slick final compromise: 'European Sovereign Interoperability.' Adaptive Civic Systems offered Belgium ZERO-ROYALTY domestic software licensing for Antwerp and Ghent municipal grids IF Minister De Vries still votes Friday at ten AM CET to strip my 2027 Inquiry of binding procurement veto power! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_brussels_zero_royalty_pitch",
            magnitude=75,
            changes={
                "ownership_possession": "npc_thomas_vermeer_submitted_to_belgian_trade_minister_luc_de_vries",
                "spatial_location": "belgian_federal_trade_ministry_brussels",
                "functional_or_digital_state": "zero_royalty_belgian_domestic_license_offer_trading_antwerp_ghent_free_software_for_stripping_hofstetter_binding_procurement_veto_friday",
            },
            cause="Thomas Vermeer counters Washington's 60-40 vote with a last-ditch zero-royalty Belgian domestic license offer",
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
                "intensity_level": "countering_vermeer_zero_royalty_belgian_pitch_before_fri_10am_cet_tiebreaker",
            },
            cause="Hofstetter triggers open baseline scrutiny against Vermeer's zero-royalty Belgian compromise",
        ),
        "",
        "RACHEL SOLIS",
        "Wait a second, Dr. Hofstetter! Free Belgian software?! We ALREADY saw Thomas Vermeer play that exact card in Hartford five days ago! Send us the three-page draft he handed Minister De Vries right now; I guarantee there is a hidden telemetry lock sitting in the API annex!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Sending Belgium's redacted summary to your Massachusetts portal now, Dr. Solis. Forty-seven hours until Friday ten AM Brussels time, four AM Boston time. Audit his 'free' license before tomorrow evening, and stand ready on our open transatlantic bridge Friday pre-dawn!",
    ])
    beats.append((p181, {
        "turn_metadata": {
            "beat_id": 181,
            "scene_title": "The Thaw and the Wire",
            "location_id": "loc_capitol_rotunda_alcove",
            "in_world_timestamp": "2027-02-10T11:20:00Z",
            "in_world_day_label": "Wednesday, Feb 10, 2027 - 11:20 AM",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 8 minutes",
            "calendar_check": "Advances monotonically +1h 08m from 2027-02-10T10:12:00Z to 2027-02-10T11:20:00Z inside the Capitol Rotunda alcove.",
            "why_cut_here": "Pays off Massachusetts's unfrozen Worcester/Springfield/Lowell expansions and Pritchard's unsentimental farewell, then immediately denies an easy European walkover as Vermeer pitches Belgium a zero-royalty domestic license to hold Minister Luc De Vries.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter needs Rachel, Nora, and Claire to decode Vermeer's zero-royalty Belgian license offer before Friday 10:00 AM CET; Vermeer wants Minister De Vries to trade Geneva's binding veto for free Belgian software.",
                    "what_if_they_fail": "Belgium breaks the 7-7 council tie against Geneva on Friday, stripping Hofstetter's 2027 binding procurement veto permanently.",
                    "why_now": "47 hours until Friday's Brussels Ministerial Council gavel.",
                },
                "value_charge_flip": "transatlantic_aftermath: washington_won -> brussels_counter_ambush_live",
                "active_opposition_and_clock": "Vermeer's zero-royalty Belgian domestic license offer + Fri Feb 12 10:00 AM CET (4:00 AM EST) Ministerial Council (47h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Winning 60-40 in Washington unfreezes Massachusetts's three cities cleanly, yet Vermeer refuses to collapse like a cartoon villain and pivots immediately to tempting Belgium with zero-royalty domestic software.",
            "pressure_and_dilemma": "Belgian trade officials genuinely love free domestic municipal software for Antwerp and Ghent; only proving the 'free' license still locks municipal auditors out of Day-45 scoring telemetry can swing Minister De Vries Friday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Massachusetts unfreezes Worcester, Springfield, and Lowell; Claire now prepares the unfrozen three-city charters for both Boston and Brussels.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Fires against Vermeer's zero-royalty Belgian licensing pitch, convening Friday's 4:00 AM EST / 10:00 AM CET open transatlantic evidentiary bridge.",
                },
            ],
            "who_knows_what": {
                "npc_sabine_hofstetter": {
                    "knows": ["S. Amdt. 412 passed 60-40", "Vermeer just offered Belgium's Minister Luc De Vries zero-royalty domestic software for Antwerp and Ghent if Geneva loses its binding veto Friday"],
                    "falsely_believes": ["Minister De Vries is leaning heavily toward taking Vermeer's free Belgian license"],
                    "hides": ["Sharp exhaustion after ten sleepless days across Washington, Geneva, and Brussels"],
                    "must_not_know": ["What exact proprietary API telemetry gate Rachel and Nora will uncover inside Vermeer's three-page Belgian draft this afternoon"],
                    "nested_tom": ["Hofstetter believes Rachel Solis and Dr. Lindholm can dissect Vermeer's Belgian API wording faster than any Brussels trade clerk"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Massachusetts Governor just unfroze Worcester, Springfield, and Lowell Audit Board expansions", "$48M LIHEAP is safe", "Vermeer offered Belgium zero-royalty licensing"],
                    "falsely_believes": ["Amherst's budget aftermath can wait calmly until Friday"],
                    "hides": ["Deep steadiness stepping into her expanded three-city Massachusetts mandate"],
                    "must_not_know": ["That an Amherst trustee is about to ask whether Massachusetts's newly unfrozen audit board funds can quietly bail out Amherst's 2 deferred fellows"],
                    "nested_tom": ["Claire believes Pritchard paid his broadband cost with real Senate grace"],
                },
            },
            "cause_and_effect": "Beat 180 60-40 Senate gavel -> Because Massachusetts immediately unfreezes three Audit Board expansions while Vermeer counters in Brussels with a zero-royalty Belgian license offer -> Rachel, Nora, and Claire pivot straight to auditing Vermeer's three-page Belgian draft ahead of Friday's 4:00 AM EST transatlantic bridge.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Gives up cleanly in Brussels the instant Washington hits 60-40.",
                    "original_chosen_reaction": "Walks straight into Belgium's Trade Ministry thirty minutes later with a smart, localized zero-royalty domestic license designed specifically for Flemish municipal pride.",
                    "new_light_reframe": "Keeps Brussels's Friday tiebreaker genuinely suspenseful and earned.",
                    "voice_fingerprint_check": "Cool Brussels technocrat pragmatism mirrored through Hofstetter's crisp report.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Dry respect watching Thomas Vermeer prove once again why a polite European technocrat is ten times harder to beat than a loud bully.",
                    "whole_life_pressure": "Afternoon coffeehouse check-in with Amherst and Montpelier before tomorrow's Acela north.",
                    "sensory_perceptions": {"sight": "Pritchard nodding once cleanly across six feet of sunlit marble", "hearing": "Hofstetter naming Vermeer's zero-royalty Antwerp pitch over speaker", "touch_and_kinesthetics": "Warm wool collar and flat Bern slip", "smell": "Limestone dust and cold air", "taste": "Clean water"},
                    "triggered_memories": ["Beat 164 Schedule B-Two hiding an 11.1% pass-through under a 'zero late fee' banner"],
                    "emotions": {"surface_emotion": "composed observant alertness", "hidden_underlying_emotion": "sharp clarity spotting the exact same free-gift illusion crossing the Atlantic"},
                    "needs": ["Watch Rachel and Nora dissect Vermeer's Belgian API draft while keeping his Bern wall spotless"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant alive and clear as Worcester, Springfield, and Lowell thaw.",
                    "whole_life_pressure": "Signing three Massachusetts city expansion orders tomorrow at 5:00 PM while preparing for Friday's 4:00 AM Brussels bridge.",
                    "sensory_perceptions": {"sight": "Ribbon-stamped Congressional Record print tucked crisp in her satchel", "hearing": "Diane Calloway confirming the Governor's unfreeze order", "touch_and_kinesthetics": "Phone warming in her palm", "smell": "Capitol stone and fresh print ink", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 121 standing on Kendall Square brick wondering if Massachusetts's new Audit Board would last one winter"],
                    "emotions": {"surface_emotion": "level purposeful resolve", "hidden_underlying_emotion": "deep quiet pride hearing Worcester, Springfield, and Lowell come back online"},
                    "needs": ["Audit Vermeer's Belgian draft with Rachel and Nora this afternoon and check in with Amherst"],
                    "intentions": "Head to the Capitol Hill coffeehouse to dial Amherst and Montpelier while Rachel and Nora crack Vermeer's three-page Belgian draft.",
                    "internal_monologue": "Worcester, Springfield, and Lowell back on the board tomorrow at five. Now let us see what strings Thomas Vermeer hid inside 'free' software for Antwerp.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp quantitative instinct scenting a hidden telemetry gate inside any 'zero-royalty' vendor pitch.",
                    "whole_life_pressure": "Running on four hours of sleep ahead of another overnight technical audit.",
                    "sensory_perceptions": {"sight": "Hofstetter's PDF summary downloading onto her tablet screen", "hearing": "Pritchard's footsteps fading down marble", "touch_and_kinesthetics": "Stylus clicking crisp in her fingers", "smell": "Cold stone and coffee", "taste": "Mint gum"},
                    "triggered_memories": ["Beat 73 spotting k=0.142 hidden under a benign weather label"],
                    "emotions": {"surface_emotion": "razor analytical eagerness", "hidden_underlying_emotion": "grim amusement that Vermeer keeps reusing the same structural move"},
                    "needs": ["Spread Vermeer's three-page Belgian draft on a coffeehouse table beside Nora right now"],
                    "intentions": "Find the hidden telemetry or scoring lock inside Vermeer's Antwerp license before dinner.",
                    "internal_monologue": "Zero late fees in Hartford meant an eleven-percent base-rate surcharge. Zero royalties in Antwerp means he is getting paid in locked municipal data. Let us find the exact paragraph.",
                },
                {
                    "character_id": "npc_kenneth_pritchard",
                    "entity_type": "human",
                    "unconscious_effects": "trg_senate_floor_jurisdiction_oath expired cleanly; deep veteran equilibrium.",
                    "whole_life_pressure": "Explaining the March broadband delay honestly to his state press director before noon.",
                    "sensory_perceptions": {"sight": "Konrad standing six full feet back beside the marble column with spotless discipline", "hearing": "Calloway confirming three Massachusetts expansions unfrozen", "touch_and_kinesthetics": "Leather portfolio firm under his elbow", "smell": "Capitol stone", "taste": "Dry coffee"},
                    "triggered_memories": ["Beat 171 weighing twenty years of comity against an erased subcommittee gavel"],
                    "emotions": {"surface_emotion": "dry gruff warmth", "hidden_underlying_emotion": "genuine satisfaction leaving this fight cleaner than he found it"},
                    "needs": ["Return cleanly to his office and handle his own Senate fallout without drama"],
                    "intentions": "Offer one crisp unsentimental goodbye and step back into Capitol business.",
                    "internal_monologue": "Sixty to forty, six governors intact, and not one Bern rule breached. Worth every headache Gerald Harlan sends my way this spring.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_carolyne_ostrowski",
                    "entity_type": "human",
                    "unconscious_effects": "Bruised fiduciary pride watching Amherst's trustees react to Washington's 60-40 win.",
                    "whole_life_pressure": "One Amherst trustee just emailed asking if Massachusetts's unfrozen Audit Board expansions could quietly cover the 2 deferred doctoral fellows' spring stipends.",
                    "sensory_perceptions": {"sight": "Two signed Autumn 2027 deferral letters resting face-up beside the 60-40 wire bulletin", "hearing": "Richard Halstead pacing quietly past her office door", "touch_and_kinesthetics": "Warm ceramic tea mug in chilled fingers", "smell": "Old Amherst oak and rain", "taste": "Earl Grey"},
                    "triggered_memories": ["Beat 151 losing $900,000 at Amherst Town Hall to protect six universities' scholarly independence"],
                    "emotions": {"surface_emotion": "sober clear-eyed fatigue", "hidden_underlying_emotion": "unease knowing she must relay her trustee's improper funding inquiry to Claire honestly this afternoon"},
                    "needs": ["Dial Washington at 4:40 PM with Richard Halstead and keep Amherst's budget scars wholly transparent"],
                    "intentions": "Report both students' honest Autumn 2027 deferrals and put the trustee's improper bailout question cleanly on the table.",
                    "internal_monologue": "Washington hit sixty, and within twenty minutes a trustee asks whether Beacon Hill's utility board can quietly absorb our two deferred fellows. Claire Hargrove is going to tear that memo in half, and she will be right.",
                    "offscreen_activity": "Prepares Amherst's 4:40 PM afternoon check-in beside President Halstead while holding a trustee's improper request to tap Massachusetts utility funds.",
                },
            ],
        },
        "screenplay_beat": {"script": s181},
        "player_handoff": {
            "active_dilemma": "Massachusetts's Governor just unfroze Worcester, Springfield, and Lowell Audit Board expansions, yet Thomas Vermeer immediately pitched Belgium's Trade Minister zero-royalty Antwerp software to strip Dr. Hofstetter's binding veto on Friday.",
            "prompt": "Sit two tables back at the Capitol Hill coffeehouse at 4:40 PM as Rachel and Nora decode Vermeer's Belgian API draft and Amherst dials in with an uncomfortable post-victory budget test.",
        },
    }))

    # =========================================================================
    # BEAT 182: Wed Feb 10, 2027 - 4:40 PM | Capitol Hill Public Coffeehouse | "No Fairy Tales in Amherst"
    # =========================================================================
    p182 = (
        "Advancing five hours and twenty minutes into crisp late Washington afternoon at 4:40 PM inside our quiet "
        "Capitol Hill public coffeehouse two blocks from Dirksen, I sit two tables back beside my intact October 2028 "
        "Bern censure slip and printed monograph preprint while Claire Hargrove, Miriam, Dr. Nora Lindholm, and "
        "Dr. Rachel Solis connect live with Provost Carolyne Ostrowski, President Richard Halstead in Amherst, and "
        "Prof. Gert in Montpelier. Watching a sharp, honest clash erupt over Amherst's two deferred Autumn 2027 "
        "fellows before Rachel and Nora lay bare the proprietary scoring lock buried inside Thomas Vermeer's "
        "'free' Belgian license, I keep silent behind my rail and watch genuine integrity hold its own line."
    )
    s182 = "\n".join([
        "INT. CAPITOL HILL PUBLIC COFFEEHOUSE - LATE AFTERNOON",
        "",
        "Low winter light warms brick tables and half-empty coffee mugs. Rachel Solis taps a highlighted paragraph inside Vermeer's Belgian draft as Provost Ostrowski, President Halstead, and Prof. Gert ring live on speaker while Konrad sits quietly two tables away. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_carolyne_ostrowski",
            magnitude=25,
            changes={
                "emotional": "bruised_fiduciary_grit -> sober_unsparing_honesty",
                "social_relational": "confirms_2_amherst_fellows_stay_honestly_deferred_to_autumn_2027_with_zero_magical_bailout",
            },
            cause="Ostrowski confirms Amherst's two deferred fellows remain deferred to Autumn 2027 and relays a trustee's improper bailout query",
        ),
        "",
        "DEAN CAROLYNE OSTROWSKI (OVER SPEAKER)",
        "Cheers from Amherst on sixty to forty, all of you; six university presidents just backed Senator Pritchard's record. Zero fairy tales, though: our two unfunded doctoral fellows signed clean Autumn 2027 deferrals on bridge stipends this morning. No secret donor arrived.",
        "One awkward note from a senior Amherst trustee: since Beacon Hill just unfroze Worcester, Springfield, and Lowell's Audit Board budgets, he asked if Massachusetts could quietly route two visiting audit contracts to cover those students' spring tuition.",
        "",
        "Nora sets her espresso cup down sharply, turning straight onto Claire.",
        "",
        "NORA",
        "Wait before you lecture me, Claire! Those two twenty-four-year-olds lost spring funding because Amherst stood beside us! If Worcester and Lowell genuinely need quantitative fellows auditing municipal pipes, why is hiring two brilliant Amherst students a crime?!",
        "",
        "CLAIRE HARGROVE",
        "Because routing state ratepayer funds quietly to rescue a friendly trustee's budget is the EXACT donor-overlap shell game we just spent six weeks killing, Dr. Lindholm! Hand out quiet side contracts without open competitive bidding, and K Street prints my scalp on page one of the Globe Monday! Those two students stay honestly deferred until autumn, OR they apply openly through Massachusetts's civil-service portal next quarter. End of debate! "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_claire_hargrove",
            magnitude=25,
            changes={
                "emotional": "calm_steely_command -> flinty_uncorrupted_clarity",
                "social_relational": "refuses_improper_state_bailout_of_amherst_trustee_preserving_audit_board_integrity",
            },
            cause="Claire shuts down a trustee's backdoor bailout pitch sharply to keep Massachusetts's Audit Board spotless",
        ),
        "",
        "PRESIDENT RICHARD HALSTEAD (OVER SPEAKER)",
        "She is dead right, Dr. Lindholm; thank you for keeping our trustees honest, Claire. We carry our two autumn deferrals cleanly.",
        "",
        "Nora exhales slowly, tapping Rachel's highlighted Brussels draft with crisp respect.",
        "",
        "NORA",
        "Fine. You are right, Claire, and I owe you an apology; quiet bailouts rot clean boards fast. Now look at what Rachel and I cracked inside Vermeer's 'zero-royalty' Belgian license! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_belgian_api_telemetry_proof",
            magnitude=75,
            changes={
                "ownership_possession": "npc_rachel_solis_and_npc_nora_verified_for_brussels_council",
                "spatial_location": "capitol_hill_coffeehouse_oak_table",
                "functional_or_digital_state": "proves_vermeer_zero_royalty_belgian_license_locks_municipal_auditors_out_of_day_45_credit_scoring_apis_via_section_7_proprietary_telemetry_gate",
            },
            cause="Rachel and Nora expose Section 7's proprietary telemetry gate inside Vermeer's zero-royalty Belgian license",
        ),
        "",
        "RACHEL SOLIS",
        "Section Seven waives municipal software royalties to zero euros while locking Antwerp and Ghent auditors behind a 'Proprietary Stability Telemetry Gate'! Adaptive harvests live Day-Forty-Five household utility-deferral scores and resells aggregated credit-risk feeds commercially while FORBIDDING Belgian municipal auditors from inspecting raw exit denominators! Belgian renters are the product!",
        "",
        "PROF. GERT (OVER SPEAKER)",
        "Zero euros at the front door, commercial behavioral credit-risk harvesting out the back! Send that proof straight to Sabine Hofstetter tonight, Rachel. Wait until Belgium's Trade Minister reads Section Seven beside Antwerp's court docket Friday!",
    ])
    beats.append((p182, {
        "turn_metadata": {
            "beat_id": 182,
            "scene_title": "No Fairy Tales in Amherst",
            "location_id": "loc_capitol_hill_coffeehouse",
            "in_world_timestamp": "2027-02-10T16:40:00Z",
            "in_world_day_label": "Wednesday, Feb 10, 2027 - 4:40 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 20 minutes",
            "calendar_check": "Advances monotonically +5h 20m from 2027-02-10T11:20:00Z to 2027-02-10T16:40:00Z at the Capitol Hill coffeehouse.",
            "why_cut_here": "Delivers genuine post-victory institutional friction (confirming Amherst's 2 deferred fellows stay honestly deferred with zero backdoor bailout) and lands the exact forensic key to Brussels's Friday tiebreaker (Section 7's commercial behavioral credit-risk telemetry lock).",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Amherst's trustee wants a quiet backdoor state bailout; Nora wants to protect two graduate students; Claire refuses to corrupt Massachusetts's new Audit Board while Rachel decodes Vermeer's Section 7 Belgian trap.",
                    "what_if_they_fail": "Bending public-audit rules for friends destroys the entire moral and legal foundation of Season 3, AND failing to decode Section 7 lets Belgium flip against Geneva Friday.",
                    "why_now": "Right as Amherst signs the 2 Autumn 2027 deferrals and 41 hours remain until Brussels's Friday Ministerial Council.",
                },
                "value_charge_flip": "post_senate_integrity: tempted_by_friendly_shortcut -> hardened_and_armed_for_brussels",
                "active_opposition_and_clock": "Friendly institutional corruption temptation + Fri Feb 12 10:00 AM CET Brussels Ministerial Council (41h 20m).",
                "someone_behaves_badly": "Nora snaps sharply at Claire defending a quiet backdoor bailout for Amherst's two deferred fellows before Claire cuts her off bluntly and earns Nora's genuine apology.",
            },
            "core_problem": "Real victory tempts victors to bend the rules for deserving allies; honoring the two Amherst deferrals honestly hurts, yet proves their open standard is real—and sharpens their eyes for Section 7 of Vermeer's 'free' Belgian deal.",
            "pressure_and_dilemma": "Hold the line cleanly on Amherst's real cost AND transmit an airtight Section 7 telemetry proof to Brussels before Thursday's northbound train.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire applies her own public-audit sunlight standard ruthlessly even against friendly Amherst trustees, refusing quiet side deals.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "About to receive Rachel and Nora's Section 7 commercial credit-risk telemetry proof for Friday's 7-7 Brussels tiebreaker.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Amherst's 2 fellows stay honestly deferred to Autumn 2027", "Vermeer's zero-royalty Belgian license hides Section 7 commercial behavioral credit-risk telemetry harvesting"],
                    "falsely_believes": ["Section 7 immediately guarantees Belgium's Trade Minister rejects Vermeer on Friday"],
                    "hides": ["Quiet sorrow that saying no to two genuinely harmed Amherst students is the price of keeping a public board clean"],
                    "must_not_know": ["What new healthcare actuarial scoring dossier Commissioner Calloway is about to drop on her desk next Saturday"],
                    "nested_tom": ["Claire believes Nora's quick honest apology proves she has grown into a formidable sovereign scholar"],
                },
                "npc_nora": {
                    "knows": ["Claire was right to refuse quiet backdoor contracts", "Section 7 of Vermeer's Belgian license locks municipal auditors out of Day-45 scoring telemetry"],
                    "falsely_believes": ["Her own academic publishing calendar will be peaceful once Friday's Brussels vote clears"],
                    "hides": ["Stinging guilt over the two Amherst students mixed with real admiration for Claire's spine"],
                    "must_not_know": ["That an anonymous commercial-actuarial referee is about to target Konrad's monograph next week"],
                    "nested_tom": ["Nora believes Richard Halstead backed Claire instantly because he has lived through one trustee shortcut too many"],
                },
            },
            "cause_and_effect": "Beat 181 Belgian zero-royalty ambush -> Because Claire refuses a friendly backdoor bailout for Amherst's 2 deferred fellows while Rachel and Nora crack Section 7's hidden telemetry harvesting inside Vermeer's Belgian draft -> Their public standard stays spotless and Hofstetter receives the decisive Brussels weapon.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Happily invents two consulting fellowships to save Amherst's last two students so nobody feels any lingering cost.",
                    "original_chosen_reaction": "Kills the friendly trustee bailout dead on the spot, enforcing open civil-service competition even when it hurts allies she cares about.",
                    "new_light_reframe": "Proves Season 3's integrity isn't partisan—it bites friends just as hard as adversaries.",
                    "voice_fingerprint_check": "Crisp former Assistant AG bluntness ('K Street prints my scalp on page one of the Globe before Monday').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet admiration watching Claire defend an unrigged line against her own side and hearing Section 7 echo Chapter Three of his monograph.",
                    "whole_life_pressure": "One last evening in the Capitol Hill rowhouse before riding north on self-paid Acela tomorrow morning.",
                    "sensory_perceptions": {"sight": "Nora's bristle softening into unguarded respect across the oak table", "hearing": "Rachel naming Section 7's commercial credit-risk feed", "touch_and_kinesthetics": "Warm ceramic mug between his palms", "smell": "Fresh roasted coffee and brick warmth", "taste": "Clean bitter dark roast"},
                    "triggered_memories": ["Chapter Three of On Social Gravity and Unrigged Choice warning that 'free' proprietary interfaces collect rent in compliance"],
                    "emotions": {"surface_emotion": "composed reflective stillness", "hidden_underlying_emotion": "warm satisfaction realizing nobody at that table needs his guidance to hold an honest standard anymore"},
                    "needs": ["Draft one brief unpaid open-preprint citation for Geneva's public portal tomorrow morning and share one quiet evening with Miriam tonight"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Protective solidarity with junior graduate students briefly colliding with her own open-denominator rigor.",
                    "whole_life_pressure": "Packing up her Washington laptop before tomorrow's northbound train and finalizing her open-econometrics lectureship reply.",
                    "sensory_perceptions": {"sight": "Claire's level unblinking stare across the saucer", "hearing": "Halstead backing Claire cleanly from Amherst", "touch_and_kinesthetics": "Pen tapping once against Section 7's margin", "smell": "Espresso and damp coats", "taste": "Rich espresso"},
                    "triggered_memories": ["Beat 96 watching her own New Haven doctoral committee dissolve overnight"],
                    "emotions": {"surface_emotion": "clipped sheepish candor", "hidden_underlying_emotion": "deep respect for Claire refusing to bend one millimeter"},
                    "needs": ["Format the three-page Section 7 Brussels audit cleanly with Rachel tonight"],
                    "intentions": "Transmit the airtight Section 7 proof to Dr. Hofstetter before midnight.",
                    "internal_monologue": "Claire was right and I hated hearing it for five seconds. Two honest autumn deferrals beat one corrupt backdoor bailout every day of the week.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Pure quantitative satisfaction catching Vermeer's commercial data-harvesting angle in under four hours.",
                    "whole_life_pressure": "Getting back to Boston tomorrow afternoon to help Claire open Worcester, Springfield, and Lowell.",
                    "sensory_perceptions": {"sight": "Section 7 highlighted yellow beside Antwerp's notarized housing-court ledger", "hearing": "Prof. Gert's dry laugh over speaker", "touch_and_kinesthetics": "Warm laptop keys under her fingertips", "smell": "Coffeehouse pastry and rain", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 141 discovering Vermeer's hidden Day-45 billing horizon behind a smiling Day-30 slide"],
                    "emotions": {"surface_emotion": "crisp dry triumph", "hidden_underlying_emotion": "genuine thrill knowing Belgium's Trade Minister cannot ignore Section 7"},
                    "needs": ["Cross-verify every statutory citation in the Brussels brief with Nora before dinner"],
                    "intentions": "Lock the Section 7 verification packet and upload it onto Hofstetter's open Geneva-Brussels portal.",
                    "internal_monologue": "Zero royalties upfront, proprietary behavioral credit-risk harvesting out the back door. Wait until Luc De Vries reads paragraph seven beside Antwerp's own court dockets.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quiet warmth watching every person at the table stand taller on their own feet.",
                    "whole_life_pressure": "Looking forward to one unhurried night in the Capitol Hill rowhouse with Konrad after sixty-to-forty.",
                    "sensory_perceptions": {"sight": "Konrad's calm eyes catching hers cleanly across two wooden tables", "hearing": "Gert's steady Vermont baritone grounding the room", "touch_and_kinesthetics": "Warm scarf loosened at her neck", "smell": "Dark coffee and wet wool", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 176 laying every honest scar face-up on oak last night"],
                    "emotions": {"surface_emotion": "serene amused poise", "hidden_underlying_emotion": "deep tenderness watching Konrad hold his compliance rail without a trace of vanity"},
                    "needs": ["Wrap the Brussels packet cleanly so tonight belongs to her and Konrad"],
                    "intentions": "Walk back to the rowhouse beside Konrad once Rachel sends Brussels's brief.",
                    "internal_monologue": "Two honest autumn deferrals, zero secret bailouts, and Section Seven cracked clean before five o'clock. Tonight we close the door on Capitol Hill and breathe.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Zero-pension Montpelier archival poise enjoying every honest crack in Brussels's facade.",
                    "whole_life_pressure": "Ruth pulling hot maple-sourdough rolls out of the Montpelier oven for Tobias's brief Friday stopover.",
                    "sensory_perceptions": {"sight": "Late snow drifting over Montpelier's gold capitol dome outside the reading room", "hearing": "Claire cutting off an improper trustee bailout cleanly over speaker", "touch_and_kinesthetics": "Steel spectacles folded neatly over his notebook", "smell": "Old library binding and winter air", "taste": "Hot black tea"},
                    "triggered_memories": ["Beat 55 forfeiting his own Emeritus pension to unseal 2019 rather than cut a quiet deal"],
                    "emotions": {"surface_emotion": "dry gruff delight", "hidden_underlying_emotion": "deep quiet pride in the entire cohort"},
                    "needs": ["Archive Washington's 60-40 print cleanly on Vermont's public shelf and welcome them home Friday"],
                    "intentions": "Keep Montpelier warm and spotless until Brussels finishes Friday morning.",
                    "internal_monologue": "Claire Hargrove just turned down a friendly backdoor bailout without blinking, and Rachel caught Vermeer harvesting Belgian credit scores behind a free license. Worth every cent of that pension.",
                    "offscreen_activity": "Logs the certified 60-40 U.S. Senate roll call onto Montpelier's open civic archive alongside Stowe's certified -18F return.",
                },
            ],
        },
        "screenplay_beat": {"script": s182},
        "player_handoff": {
            "active_dilemma": "Claire upheld open-audit purity even against a friendly Amherst trustee (keeping Amherst's 2 Autumn 2027 deferrals honest), while Rachel and Nora exposed Section 7's proprietary behavioral credit-risk harvesting inside Vermeer's 'free' Belgian license ahead of Friday's 7-7 Brussels council.",
            "prompt": "Return to the quiet Capitol Hill rowhouse guestroom at 10:30 PM with Miriam after Washington's sixty-to-forty verdict settles cleanly.",
        },
    }))

    # =========================================================================
    # BEAT 183: Wed Feb 10, 2027 - 10:30 PM | Capitol Hill Rowhouse Guestroom | "After the Gavel"
    # EARNED CONSENSUAL ADULT INTIMACY #1 (50% non-graphic soft-erotic prose -> Beat 184 HBO fade-to-black!)
    # =========================================================================
    p183 = (
        "Advancing five hours and fifty minutes into a hushed, snow-softened Washington night at 10:30 PM inside our "
        "warm second-floor Capitol Hill rowhouse guestroom once Rachel and Nora transmit the Section Seven Brussels "
        "proof cleanly from downstairs, I set the folded sixty-to-forty Senate roll-call print beside Beat Sixteen's "
        "creased white index card, my self-paid Amtrak coach stubs, and my intact October 2028 Bern censure slip under "
        "the amber bedside lamp. Telling Miriam quietly that watching her answer Senator Sorenson completely free "
        "while I stayed silent behind the gallery rail proved Beat One's remaining ten percent belongs to open air "
        "rather than clever hands, I click off the hall light and draw her warmly into my arms as she crosses the rug."
    )
    s183 = "\n".join([
        "INT. CAPITOL HILL ROWHOUSE GUESTROOM - NIGHT",
        "",
        "Fresh snow settles silently along brick eaves. Low amber lamplight warms the folded sixty-to-forty print beside Beat Sixteen's white index card and Konrad's intact Bern slip as Miriam steps smoothly into his arms, her fingers resting warm at his collar. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_hill_rowhouse",
            magnitude=25,
            changes={
                "lighting": "low_amber_bedside_lamp_against_quiet_snowy_washington_brick",
                "atmosphere": "unhurried_unarmored_post_gavel_intimacy_and_adult_parity",
            },
            cause="Konrad and trigger-free Miriam close Washington's 60-40 night completely unguarded",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "unshakeable_empirical_candor -> deep_warm_unguarded_closeness",
                "physiological": "warm_unhurried_breath_and_relaxed_shoulders_in_amber_lamplight",
            },
            cause="Trigger-free Miriam meets Konrad completely free of Washington's clocks and institutional armor",
        ),
        "",
        "MIRIAM",
        "Sixty to forty on the United States Senate floor, Konrad, and not one syllable of your name needed on C-SPAN for the truth to hold the room. Do you have any idea what it felt like glancing up to that public gallery when Paula Sorenson stood up, seeing you sitting totally calm behind the wood rail with your coat across your knees and zero urge to claim credit? Four months ago we began across two black coffees wondering whether ninety percent of every room only moved when someone pulled an unseen wire. Today sixty senators voted on open paper.",
        "Now leave Washington, Brussels, and tomorrow's train outside in the snow for nine hours. Come close to me right here under the lamp and let me slip this heavy dark sweater smoothly over your shoulders so my palms can rest warm along your chest.",
        "",
        "She lifts onto her toes, kissing him slowly and deeply as his warm hands slide beneath soft knit along her waist. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "braced_eve_of_finale_clarity -> deeply_present_unarmored_warmth",
            },
            cause="Konrad drops every vestige of Washington tension to meet Miriam in complete adult parity",
        ),
        "",
        "MIRIAM",
        "Mmm... kiss me slow like that again, Konrad, letting your mouth stay warm against mine before tracing smoothly across my jaw and down the quiet curve of my neck. Feel how steady and effortless my breath turns beneath your fingertips when not one committee clock or European cable sits inside this door? Slide both warm palms slowly along my waist and ribs and draw me flush against you.",
        "Yes... right there along the warm hollow below my collarbone, slow and unhurried while my fingers weave softly into the hair at your nape. Ease the soft wool cleanly off my shoulder and pull me down beside you onto the warm quilt.",
        "",
        "Folded wool settles across the wooden chair as amber lamplight softens over warm skin and quiet snowy glass.",
        "",
        "MIRIAM",
        "Stay right here close over me, warm palms resting steady along my spine and hip while your lips return soft and deep to mine without hurrying a single breath of the dark. Feel how rare it is to belong wholly to a room where neither of us is guarding an exit or counting who spoke last? Tomorrow morning we ride north to Boston for Worcester, Springfield, and Lowell, and Friday pre-dawn we finish Brussels cleanly. Tonight belongs completely to the warmth between us, Konrad. Hold me close against you, kiss me slowly, and let snow seal Capitol Hill until morning.",
    ])
    beats.append((p183, {
        "turn_metadata": {
            "beat_id": 183,
            "scene_title": "After the Gavel",
            "location_id": "loc_capitol_hill_rowhouse",
            "in_world_timestamp": "2027-02-10T22:30:00Z",
            "in_world_day_label": "Wednesday, Feb 10, 2027 - 10:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 50 minutes",
            "calendar_check": "Advances monotonically +5h 50m from 2027-02-10T16:40:00Z to 2027-02-10T22:30:00Z inside the Capitol Hill rowhouse guestroom.",
            "why_cut_here": "Delivers earned consensual adult intimacy (50% non-graphic soft-erotic literary prose paired with Beat 184's crisp HBO fade-to-black) grounding Season 3's thematic proof in unguarded mutual belonging.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Miriam and Konrad want one unhurried, unarmored night together after Washington's 60-40 floor war before boarding tomorrow's northbound train and facing Brussels Friday.",
                    "what_if_they_fail": "Letting nonstop institutional battles swallow their actual chosen life reduces them to the hollow technocrats they fought.",
                    "why_now": "Night immediately following Washington's 60-40 victory, with 30 hours before Friday's Brussels Ministerial Council.",
                },
                "value_charge_flip": "relational_stillness: braced_for_cloture -> unarmored_mutual_parity",
                "active_opposition_and_clock": "Fri Feb 12 4:00 AM EST / 10:00 AM CET Brussels Ministerial Council waiting 29.5 hours away.",
                "someone_behaves_badly": None,
            },
            "core_problem": "After surviving four months of institutional warfare from Alder Ridge to the U.S. Senate floor, Konrad and Miriam claim the exact unrigged human presence Beat 1's remaining ten percent exists to protect.",
            "pressure_and_dilemma": "Savor real adult warmth cleanly tonight without losing razor readiness for Boston's three-city thaw tomorrow and Brussels's pre-dawn tiebreaker Friday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Awaits tomorrow's 5:00 PM Boston unfreeze signing and Adaptive's final Consortium surrender.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "active_latent",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Hofstetter is reviewing Rachel and Nora's Section 7 Belgian telemetry proof in pre-dawn Brussels (4:30 AM CET).",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "S. Amdt. 412 passed 60-40", "Rachel and Nora transmitted Section 7's Brussels proof cleanly", "Konrad stayed behind the gallery rail with zero vanity"],
                    "falsely_believes": ["They will get a full quiet weekend in Vermont immediately after Friday's Brussels vote"],
                    "hides": ["Deep serene joy feeling completely equal and unguarded beside Konrad"],
                    "must_not_know": ["That an anonymous actuarial referee and a private Massachusetts health-scoring dossier will open Season 4 on Saturday"],
                    "nested_tom": ["Miriam believes Konrad has wholly outgrown the need to hold any hidden wheel in a room"],
                },
            },
            "cause_and_effect": "Beat 182 Brussels Section 7 proof transmitted -> Because Washington's 60-40 floor battle is won cleanly and Brussels's brief is sent -> Konrad and trigger-free Miriam share an unhurried, unarmored night before crisp HBO fade-to-black into Thursday morning.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Uses melodramatic romance clichés or slips into graphic explicit prose.",
                    "original_chosen_reaction": "Anchors tactile, non-graphic sensual warmth directly in her Beat 1-to-Beat 180 thematic parity with Konrad, free of stock clichés.",
                    "new_light_reframe": "Turns intimacy into the emotional proof of Season 3's unrigged-choice thesis.",
                    "voice_fingerprint_check": "Warm, observant, grounded Miriam Hale voice ('zero urge to claim credit', 'neither of us is guarding an exit').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total relaxation of four months of European defensive posture beside a wholly free equal partner.",
                    "whole_life_pressure": "Northbound self-paid Acela tickets tucked neatly inside his wool coat for 9:30 AM tomorrow.",
                    "sensory_perceptions": {"sight": "Amber lamplight softening across Miriam's warm shoulders and quiet snow on brick", "hearing": "Her slow quiet breathing close beside his ear", "touch_and_kinesthetics": "Warm skin, soft wool, and steady fingers tangled at his nape", "smell": "Clean wool, cedar soap, and winter snow", "taste": "Warm lips"},
                    "triggered_memories": ["Beat 16 writing 'No parlor tricks. No scores kept. Still choosing the room.' on the white card"],
                    "emotions": {"surface_emotion": "warm unguarded stillness", "hidden_underlying_emotion": "deep quiet gratitude for unrigged belonging"},
                    "needs": ["Stay completely present in the warmth tonight before tomorrow's train north"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; complete sensual warmth and emotional parity.",
                    "whole_life_pressure": "8:15 AM kitchen coffee and packing for Boston tomorrow morning.",
                    "sensory_perceptions": {"sight": "Konrad's calm unguarded eyes close above hers in low amber glow", "hearing": "Snow hushed against Washington eaves", "touch_and_kinesthetics": "Warm palms moving steady along her waist, ribs, and spine", "smell": "Warm skin and winter cedar", "taste": "Slow warm kiss"},
                    "triggered_memories": ["Beat 127 beside the Vermont birch stove knowing neither of them was keeping score"],
                    "emotions": {"surface_emotion": "tender playful warmth", "hidden_underlying_emotion": "profound settled love for the man who stood silent behind a Senate rail"},
                    "needs": ["Hold onto this unhurried warmth all night before Friday's Brussels push"],
                    "intentions": "Kiss him slowly and let Capitol Hill sleep outside until morning.",
                    "internal_monologue": "Sixty to forty in broad daylight, zero strings anywhere in the world, and warm hands resting steady along my ribs. Not one shortcut needed.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_geneva_open_benchmark_rule glowing razor-bright at 4:30 AM CET in Brussels as she reads Rachel and Nora's Section 7 proof.",
                    "whole_life_pressure": "Scheduled 9:00 AM CET pre-council briefing with Belgian Federal Trade Minister Luc De Vries in four and a half hours.",
                    "sensory_perceptions": {"sight": "Section 7's commercial credit-risk telemetry clause printed beside Antwerp's notarized court ledger", "hearing": "Early Brussels street sweepers faint below her mission window", "touch_and_kinesthetics": "Warm wool shawl wrapped tight across her shoulders", "smell": "Dark European coffee and fresh laser print", "taste": "Sharp espresso"},
                    "triggered_memories": ["Beat 126 promising Montpelier she would never audit polished vendor slide decks again"],
                    "emotions": {"surface_emotion": "austere incandescent focus", "hidden_underlying_emotion": "keen surgical satisfaction seeing Section 7 dismantle Vermeer's free-license mirage"},
                    "needs": ["Place Section 7 straight across Minister De Vries's desk at 9:00 AM CET and lock tomorrow's 10:00 AM CET live bridge"],
                    "intentions": "Dial Washington's kitchen at 8:15 AM EST once she steps out of Belgium's Federal Trade Ministry.",
                    "internal_monologue": "Belgian households harvested for commercial credit-risk feeds behind a zero-royalty municipal banner. Luc De Vries is going to read Section Seven twice before lunch.",
                    "offscreen_activity": "Reviews Rachel and Nora's Section 7 Belgian telemetry-gate proof in pre-dawn Brussels ahead of her Thursday morning briefing with Minister Luc De Vries.",
                },
            ],
        },
        "screenplay_beat": {"script": s183},
        "player_handoff": {
            "active_dilemma": "Washington's night settles warmly around you and Miriam while Dr. Sabine Hofstetter carries Rachel and Nora's Section 7 proof straight into Belgium's Federal Trade Ministry ahead of Friday's 7-7 Ministerial Council tiebreaker.",
            "prompt": "Cut cleanly across an overnight HBO fade-to-black into frost-bright Thursday morning at 8:15 AM in the Capitol Hill rowhouse kitchen as Hofstetter dials in from Brussels before your northbound train to Boston.",
        },
    }))

    # =========================================================================
    # BEAT 184: Thu Feb 11, 2027 - 8:15 AM | Capitol Hill Rowhouse Kitchen | "Northbound with Antwerp's Proof"
    # CRISP HBO FADE-TO-BLACK MORNING AFTERMATH -> BRUSSELS PRE-VOTE CONFIRMATION
    # =========================================================================
    p184 = (
        "Cutting cleanly across a nine-hour-and-forty-five-minute overnight fade-to-black into frost-sharp Thursday "
        "morning at 8:15 AM, February eleventh inside our sunlit Capitol Hill rowhouse kitchen, I press steaming Briggs "
        "dark Sumatran coffee beside Beat Sixteen's creased white index card, my self-paid northbound Acela coach stub, "
        "and my intact October 2028 Bern censure slip while Miriam joins Claire Hargrove, Dr. Rachel Solis, and "
        "Dr. Nora Lindholm around packed winter satchels. Listening steadily as Dr. Sabine Hofstetter calls live from "
        "Brussels right out of Belgium's Federal Trade Ministry, I offer strictly one unpaid published citation from "
        "Chapter Three of my open monograph for Geneva's public record before we shoulder our coats for Union Station."
    )
    s184 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. CAPITOL HILL ROWHOUSE KITCHEN - MORNING",
        "",
        "Crisp Thursday sun flashes across snowy brick. Steam rises from dark Sumatran mugs beside Beat Sixteen's white index card and packed train bags as Miriam, wearing her warm cream cardigan, taps speakerphone for Dr. Sabine Hofstetter dialing live from Brussels. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_capitol_hill_rowhouse",
            magnitude=25,
            changes={
                "lighting": "frost_bright_thursday_morning_sun_across_kitchen_oak",
                "atmosphere": "lucid_morning_after_focus_locking_final_brussels_tiebreaker_bridge",
            },
            cause="Crisp HBO fade-to-black opens Thursday morning northbound departure and Brussels final bridge call",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_sabine_hofstetter",
            magnitude=50,
            changes={
                "emotional": "razor_seven_to_seven_knife_edge -> austere_charged_anticipation",
                "knowledge_gained": "minister_luc_de_vries_read_section_7_and_scheduled_live_friday_10am_cet_right_of_reply_bridge",
            },
            cause="Belgian Minister Luc De Vries demands live Friday 10:00 AM CET confrontation between Vermeer, Hofstetter, and Massachusetts's Audit Board",
        ),
        "",
        "MIRIAM",
        "Eight-fifteen, fresh Sumatran poured hot, coach bags by the front steps, and twenty-four hours until Brussels votes. Go ahead, Dr. Hofstetter: what did Belgium's Trade Minister say when you laid Section Seven beside Antwerp's court docket?",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Good morning, Washington, two-fifteen PM Brussels time, and thank Dr. Solis and Dr. Lindholm for saving Europe's charter! When Minister Luc De Vries saw Section Seven's 'Proprietary Stability Telemetry Gate' sitting right beside Antwerp's notarized twelve-point-four-percent heating-surcharge ledger, the color drained straight out of his trade deputy's face. Belgium had NOT been told Adaptive planned to harvest Day-Forty-Five domestic deferral scores as a commercial credit-risk product!",
        "Now hear the final wrinkle before you board your train north: Thomas Vermeer demanded an extraordinary ten-minute commercial right-of-reply directly before tomorrow morning's ten AM Brussels roll call, four AM Boston time, insisting he can justify Section Seven as anonymized macro-grid forecasting! Minister De Vries granted him ten minutes on one condition: that Massachusetts's newly unfrozen Open Audit Board appear live on our recorded Geneva-Brussels evidentiary bridge at four-fifteen AM Boston time to cross-examine his numbers in daylight!",
        "",
        "CLAIRE HARGROVE",
        "Four-fifteen AM Friday at Boston Public Library's civic annex bridge, Dr. Hofstetter; Rachel, Nora, and I will sit squarely under the green lamps with Washington's certified sixty-to-forty print, Dorchester's seventy-nine-point-five percent, Stowe's minus-eighteen return, AND our unfrozen Worcester, Springfield, and Lowell charters signed tonight!",
        "",
        "RACHEL SOLIS",
        "And thank you for that clean Chapter Three citation from your open preprint, Konrad, strictly unpaid and strictly off published scholarship: 'A zero-price commercial interface whose exit denominator remains proprietary is never a public gift; it is rent collected in citizen compliance.' Putting that exact sentence right into our open municipal verification sheet, Dr. Hofstetter!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Logged strictly as published open scholarship with zero fee or appointment under Dr. Vogel's October 2028 order, Mr. Lindner. Catch your train north cleanly, sign Massachusetts's three cities into law at five PM today, and meet me at four-fifteen AM sharp tomorrow morning. One last room across an ocean, everyone.",
        "",
        "The speaker clicks quiet. Miriam slips Beat Sixteen's white card gently into Konrad's coat beside his self-paid coach stub, smiling brightly into the cold morning sun.",
        "",
        "MIRIAM",
        "Wash the two Sumatran mugs cleanly, grab your scarf, and let us ride home to New England. Tomorrow before dawn, Europe counts to eight.",
    ])
    beats.append((p184, {
        "turn_metadata": {
            "beat_id": 184,
            "scene_title": "Northbound with Antwerp's Proof",
            "location_id": "loc_capitol_hill_rowhouse",
            "in_world_timestamp": "2027-02-11T08:15:00Z",
            "in_world_day_label": "Thursday, Feb 11, 2027 - 8:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "9 hours 45 minutes",
            "calendar_check": "Advances monotonically +9h 45m overnight fade-to-black from 2027-02-10T22:30:00Z to 2027-02-11T08:15:00Z (Thursday morning).",
            "why_cut_here": "Cuts cleanly via HBO fade-to-black into Thursday morning's Brussels news: Minister Luc De Vries caught Section 7's credit-risk harvesting and ordered a live Fri 4:15 AM EST / 10:15 AM CET transatlantic showdown between Vermeer, Hofstetter, and Massachusetts's Audit Board.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter and Massachusetts's Audit Board want to dismantle Vermeer's Section 7 defense live before Minister De Vries; Vermeer wants 10 final minutes to reframe Section 7 as benign anonymized macro-grid forecasting.",
                    "what_if_they_fail": "Belgium accepts Vermeer's framing, breaks the 7-7 council tie against Geneva, and strips Hofstetter's binding procurement veto permanently.",
                    "why_now": "20 hours until the live Fri Feb 12 4:15 AM EST / 10:15 AM CET Ministerial Council bridge.",
                },
                "value_charge_flip": "brussels_tiebreaker: locked_behind_doors -> forced_into_live_transatlantic_daylight",
                "active_opposition_and_clock": "Vermeer's 10-minute commercial right-of-reply before Minister Luc De Vries + Fri Feb 12 4:15 AM EST bridge (20h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Vermeer does not collapse quietly when caught on Section 7; he demands 10 live minutes before the 15-nation council to argue his telemetry gate is anonymized macro-grid forecasting.",
            "pressure_and_dilemma": "Ride north today, sign Massachusetts's three unfrozen city charters at 5:00 PM, and sit live at Boston Public Library at 4:15 AM pre-dawn Friday to face Thomas Vermeer one final time across the Atlantic.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire heads north to sign Worcester, Springfield, and Lowell at 5:00 PM and carry Massachusetts's unfrozen open charters onto Brussels's Friday bridge.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Locked onto Friday's 10:15 AM CET live transatlantic cross-examination opposite Thomas Vermeer and Minister Luc De Vries.",
                },
            ],
            "who_knows_what": {
                "npc_sabine_hofstetter": {
                    "knows": ["Minister Luc De Vries was blindsided by Section 7's commercial behavioral credit-risk harvesting", "Vermeer secured a 10-minute right-of-reply directly before Friday's 10:15 AM CET vote", "Claire, Rachel, and Nora will appear live from Boston at 4:15 AM EST"],
                    "falsely_believes": ["Vermeer will fight bitterly to the end rather than restructure Adaptive cleanly if he loses 8-7"],
                    "hides": ["Fierce constitutional resolve knowing tomorrow morning crowns her entire 2027 inquiry"],
                    "must_not_know": ["That Vermeer's Brussels board already authorized an open-interface restructuring fallback if Belgium breaks 8-7"],
                    "nested_tom": ["Hofstetter believes Konrad's unpaid Chapter Three line will hit Minister De Vries square between the eyes"],
                },
                "npc_miriam": {
                    "knows": ["They catch the 9:30 AM northbound Acela to Boston", "Worcester, Springfield, and Lowell sign at 5:00 PM", "Brussels votes live at 4:15 AM EST Friday"],
                    "falsely_believes": ["Friday's vote closes out their winter regulatory storm cleanly"],
                    "hides": ["Warm morning serenity still glowing off last night beside Konrad"],
                    "must_not_know": ["What two fresh Season 4 envelopes await them back in Vermont Saturday"],
                    "nested_tom": ["Miriam believes Rachel's quantitative precision is about to leave Vermeer zero shelter on anonymized macro-grid claims"],
                },
            },
            "cause_and_effect": "Beat 183 unguarded Washington night -> Because Hofstetter laid Rachel and Nora's Section 7 proof before Minister Luc De Vries -> Belgium opens a live Friday pre-dawn transatlantic evidentiary bridge pitting Claire, Rachel, Nora, and Hofstetter directly against Thomas Vermeer's final stand.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "obvious_cliche_reaction": "Announces triumphantly that Belgium already pledged its vote privately behind closed doors.",
                    "original_chosen_reaction": "Reports honestly that Minister De Vries granted Vermeer a fair 10-minute right-of-reply and insisted on testing both sides live in public daylight before breaking the 7-7 tie.",
                    "new_light_reframe": "Gives Brussels a genuinely dramatic, fair, high-wire final confrontation in Beat 186.",
                    "voice_fingerprint_check": "Crisp Swiss-EU constitutional restraint ('logged strictly as published open scholarship').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Clear, rested morning sharpness; citing his own published monograph strictly unpaid inside Vogel's December 4 compliance line.",
                    "whole_life_pressure": "Twenty minutes to catch the cab to Union Station for the 9:30 AM northbound Acela.",
                    "sensory_perceptions": {"sight": "Miriam tucking Beat 16's white card gently into his wool coat pocket in bright sun", "hearing": "Hofstetter logging his October 2028 boundary cleanly onto Geneva's wire", "touch_and_kinesthetics": "Warm porcelain mug and crisp coach stub", "smell": "Fresh dark Sumatran coffee", "taste": "Clean bitter coffee"},
                    "triggered_memories": ["Beat 128 leaving Washington and Boston behind for Vermont snow, now riding north one final time"],
                    "emotions": {"surface_emotion": "lucid grounded calm", "hidden_underlying_emotion": "warm deep steadiness after an unhurried night beside Miriam"},
                    "needs": ["Board the northbound train on self-paid coach and witness Boston's thaw and Brussels's vote cleanly behind his rail"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; warm morning lightness paired with crisp focus on Friday's final bridge.",
                    "whole_life_pressure": "Packing field notebooks and warm boots for Boston and Vermont snow.",
                    "sensory_perceptions": {"sight": "Frost glittering on red brick outside the sunny kitchen window", "hearing": "Claire confirming four-fifteen AM at Boston Public Library", "touch_and_kinesthetics": "Soft cream cardigan cuffs warm at her wrists", "smell": "Briggs Sumatran roast", "taste": "Hot black coffee"},
                    "triggered_memories": ["Beat 174 standing in this exact kitchen forty-eight hours ago praying Stowe's ledger would hold"],
                    "emotions": {"surface_emotion": "bright unhurried warmth", "hidden_underlying_emotion": "quiet exhilaration knowing home in Vermont is thirty-six hours away"},
                    "needs": ["Get everyone onto the 9:30 AM train and see Claire sign Massachusetts's three unfrozen cities at five"],
                    "intentions": "Shoulder her satchel beside Konrad and head to Union Station.",
                    "internal_monologue": "Twenty-four hours until Europe counts to eight, and then we drive straight back up Interstate Eighty-Nine to our cabin in the snow.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant ready to close cleanly once three Massachusetts cities open and Brussels decides.",
                    "whole_life_pressure": "Five PM signing ceremony on State Street and four-fifteen AM pre-dawn bridge at Copley Square.",
                    "sensory_perceptions": {"sight": "Three thick Massachusetts city charter binders strapped tight in her leather bag", "hearing": "Hofstetter locking four-fifteen AM sharp", "touch_and_kinesthetics": "Coat buttoned crisp against February chill", "smell": "Fresh coffee and leather", "taste": "Hot coffee"},
                    "triggered_memories": ["Beat 135 first meeting Dr. Sabine Hofstetter under Copley's green library lamps three weeks ago"],
                    "emotions": {"surface_emotion": "brisk executive poise", "hidden_underlying_emotion": "fierce pride carrying Massachusetts's expanded public board straight onto Europe's docket"},
                    "needs": ["Countersign Worcester, Springfield, and Lowell at five PM and dismantle Vermeer's macro-grid claim before dawn"],
                    "intentions": "Catch the northbound Acela and prepare Rachel and Nora for four-fifteen AM Friday.",
                    "internal_monologue": "Three unfrozen cities at five PM, and one final cross-examination of Thomas Vermeer before sunrise. Let us finish what we started in Boston.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Razor mathematical readiness to shred Vermeer's 'anonymized macro-grid' excuse on the Acela ride north.",
                    "whole_life_pressure": "Six-hour train ride to build a one-page mathematical disproof of Section 7's re-identification risk.",
                    "sensory_perceptions": {"sight": "Konrad's Chapter Three line copied cleanly atop her legal pad", "hearing": "Nora snapping her laptop bag shut ready for the cab", "touch_and_kinesthetics": "Stylus and travel mug steady in hand", "smell": "Sumatran roast", "taste": "Crisp coffee"},
                    "triggered_memories": ["Beat 157 pulling Schedule C-four out of Massachusetts's sub-vendor prospectus"],
                    "emotions": {"surface_emotion": "sharp amused determination", "hidden_underlying_emotion": "real eagerness to dismantle Vermeer's macro-grid claim live before fifteen European ministers"},
                    "needs": ["Show mathematically on the train north that postal-level Day-45 deferral telemetry maps directly into commercial credit-risk pricing"],
                    "intentions": "Write the clean one-page mathematical disproof on the northbound Acela with Nora.",
                    "internal_monologue": "Anonymized macro-grid forecasting does not need household Day-45 deferral flags stamped by four-digit postal code, Thomas. Six hours on Amtrak is plenty of time to prove it.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Spotless Burlington appellate judicial discipline while quietly celebrating sixty-to-forty off-clock.",
                    "whole_life_pressure": "Finishing a Friday morning appellate bench memo for Judge Morales before driving down to Montpelier at 3:00 PM tomorrow.",
                    "sensory_perceptions": {"sight": "Lake Champlain ice gleaming white past his Burlington courthouse window", "hearing": "Judge Morales stopping by his desk with warm praise on his spotless conflict log", "touch_and_kinesthetics": "Heavy bound Vermont appellate reporter resting flat beside his laptop", "smell": "Polished courthouse oak and winter air", "taste": "Plain office coffee"},
                    "triggered_memories": ["Beat 119 sprinting Storrow Drive with Dr. Brunner's Basel notary pouch"],
                    "emotions": {"surface_emotion": "composed young-jurist pride", "hidden_underlying_emotion": "deep quiet joy hearing Judge Morales mention a federal appellate recommendation"},
                    "needs": ["Finish his bench memo cleanly by Friday noon and meet the whole circle in Montpelier at 3:30 PM"],
                    "intentions": "Keep his judicial firewall pristine until off-clock Friday afternoon.",
                    "internal_monologue": "Sixty to forty in Washington, three Massachusetts cities thawing today, and Judge Morales just asked if I want a federal appellate recommendation next winter. Stay clean on the bench until Friday afternoon.",
                    "offscreen_activity": "Completes his Burlington appellate bench memo cleanly for Judge Morales, who commends his spotless conflict firewall and offers a federal appellate clerkship recommendation.",
                },
            ],
        },
        "screenplay_beat": {"script": s184},
        "player_handoff": {
            "active_dilemma": "Belgian Minister Luc De Vries granted Thomas Vermeer a final 10-minute right-of-reply right before Friday's 10:15 AM CET / 4:15 AM EST tiebreaker—and summoned Massachusetts's Audit Board live onto Brussels's open transatlantic bridge to cross-examine Section 7.",
            "prompt": "Ride north on self-paid Acela to Boston for the 5:00 PM signing of Worcester, Springfield, and Lowell's unfrozen Audit Board expansions ahead of Friday's pre-dawn Brussels showdown.",
        },
    }))

    return beats


def build_beats_185_to_188() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 185-188 (Episode 15: The Brussels Tiebreaker)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 185: Thu Feb 11, 2027 - 5:10 PM | MA Open Audit Board Office, Boston | "The Unfrozen Desks"
    # =========================================================================
    p185 = (
        "Advancing eight hours and fifty-five minutes north off the Acela back into late winter Boston dusk at "
        "5:10 PM Thursday, February eleventh at Massachusetts's State Street Open Civic Utility Audit Board suite, "
        "I keep my winter coat buttoned and take my familiar plain hallway chair cleanly two feet outside the open "
        "frosted-glass doorway beside my self-paid Amtrak coach stub and intact October 2028 Bern censure slip so "
        "not one word of Boston utility consulting crosses my threshold. Watching Commissioner Diane Calloway, "
        "Claire Hargrove, Dr. Rachel Solis, Dr. Nora Lindholm, and Miriam formally countersign the unfrozen "
        "Worcester, Springfield, and Lowell municipal expansion charters eleven hours before Brussels's pre-dawn "
        "vote, I listen quietly as Dr. Sabine Hofstetter checks in from midnight Brussels with her final bridge rules."
    )
    s185 = "\n".join([
        "INT. MASSACHUSETTS OPEN AUDIT BOARD OFFICE - EARLY EVENING",
        "",
        "Dusk snow glints along State Street glass. Konrad sits outside the open frosted doorway beside his self-paid Amtrak stub as Commissioner Diane Calloway slides three gold-sealed city charters across steel desks to Claire Hargrove and Rachel Solis while Dr. Sabine Hofstetter holds live on speaker from Brussels. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_three_city_audit_expansions",
            magnitude=75,
            changes={
                "ownership_possession": "npc_diane_calloway_and_npc_claire_hargrove_executed_publicly",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "worcester_springfield_and_lowell_open_civic_utility_audit_charters_formally_unfrozen_and_countersigned_into_law",
            },
            cause="Massachusetts formally unfreezes and countersigns Worcester, Springfield, and Lowell Open Audit Board expansions after Section 914 falls 60-40",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_rachel_solis",
            magnitude=50,
            changes={
                "emotional": "sharp_amused_determination -> quiet_grounded_civic_pride",
                "social_relational": "countersigned_as_lead_auditor_over_expanded_four_city_massachusetts_open_utility_board",
            },
            cause="Rachel Solis steps into permanent four-city public utility audit authority cleanly alongside Claire Hargrove",
        ),
        "",
        "COMMISSIONER DIANE CALLOWAY",
        "Ink dry on all three charters at five-twelve PM, Claire and Rachel: Worcester, Springfield, and Lowell join Dorchester's seventy-nine-point-five percent open zero-friction standard effective Monday morning, with every dollar of Massachusetts's forty-eight million in federal LIHEAP winter heating aid locked safe from Washington! Two months ago you walked out of Meridian Civic Labs with a frozen checking account and a private-equity lawsuit, Claire. Today four Massachusetts cities run on daylight arithmetic because you refused to blink.",
        "",
        "CLAIRE HARGROVE",
        "And notice every single new analyst desk in Worcester, Springfield, and Lowell opens under public competitive posting Monday morning, Diane; zero quiet backroom appointments, zero hidden donor overlaps. One small personal note before I close the binder: I do not miss Back Bay equity for half a second.",
        "",
        "RACHEL SOLIS",
        "Wait until you hear what Nora and I built on the Amtrak tray table coming north, Dr. Hofstetter! Thomas Vermeer plans to tell Belgium's Trade Minister tomorrow morning that Section Seven's Day-Forty-Five telemetry gate only extracts 'anonymized four-digit postal macro-grid forecasts.' We just tested Antwerp's public postal census buckets against his own schema: combining four-digit postal codes with winter tier-deferral dates re-identifies multi-family heating arrears blocks at EIGHTY-SEVEN PERCENT commercial pricing accuracy! That is NOT macro-grid forecasting; it is a turnkey subprime consumer credit-risk feed handed free to Brussels's commercial banks!",
        "",
        "DR. SABINE HOFSTETTER (OVER SPEAKER)",
        "Eleven-fifteen PM in Brussels, Dr. Solis, and you just handed Europe the exact mathematical scalpel I needed! Upload that one-page eighty-seven-percent re-identification proof onto our open Geneva-Brussels evidentiary portal tonight. Tomorrow at ten-fifteen AM Brussels time, four-fifteen AM Boston time, Minister Luc De Vries opens the fifteen-nation Ministerial Council chamber.",
        "Thomas Vermeer gets his fair ten minutes to defend Adaptive's zero-royalty Belgian license. Then I put your eighty-seven-percent telemetry proof, Antwerp's notarized twelve-point-four-percent court ledger, Dorchester's unfrozen four-city Massachusetts standard, and Washington's sixty-to-forty Senate print straight onto the council floor. Sleep five clean hours, Boston; four-fifteen AM at Copley Square finishes the winter.",
        "",
        "MIRIAM",
        "Five hours of sleep, hot Sumatran thermos packed for four AM at Boston Public Library, and our intact October 2028 line holding cleanly right by the frosted glass. Good night, Dr. Hofstetter. See you before sunrise.",
    ])
    beats.append((p185, {
        "turn_metadata": {
            "beat_id": 185,
            "scene_title": "The Unfrozen Desks",
            "location_id": "loc_ma_audit_board_office",
            "in_world_timestamp": "2027-02-11T17:10:00Z",
            "in_world_day_label": "Thursday, Feb 11, 2027 - 5:10 PM",
        },
        "author_simulation": {
            "time_step_duration": "8 hours 55 minutes",
            "calendar_check": "Advances monotonically +8h 55m from 2027-02-11T08:15:00Z to 2027-02-11T17:10:00Z back in Boston at Massachusetts's State Street Audit Board.",
            "why_cut_here": "Pays off Claire and Rachel's expanded four-city Massachusetts civic institution cleanly (honoring open public hiring and Claire's forfeited Meridian equity), and arms Hofstetter with Rachel and Nora's 87% postal re-identification proof right before Friday's 4:15 AM EST / 10:15 AM CET Brussels climax.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Claire, Rachel, Nora, and Hofstetter want to lock Massachusetts's four-city open charters and arm Brussels with the 87% re-identification disproof of Vermeer's 'anonymized macro-grid' claim.",
                    "what_if_they_fail": "Vermeer persuades Minister Luc De Vries at 10:15 AM CET that Section 7 is harmless macro-grid forecasting, stripping Geneva's binding procurement veto 8-7.",
                    "why_now": "11 hours until the final Brussels Ministerial Council 7-7 tiebreaker.",
                },
                "value_charge_flip": "ma_audit_board: frozen_under_hostage -> four_city_public_institution_armed_for_brussels",
                "active_opposition_and_clock": "Fri Feb 12 4:15 AM EST / 10:15 AM CET Brussels Ministerial Council (11h 05m).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Vermeer's final defense ('anonymized four-digit postal macro-grid forecasting') sounds technically plausible to non-statistician European trade ministers unless Rachel and Nora prove mathematically that it yields an 87% accurate commercial credit-risk product.",
            "pressure_and_dilemma": "Rest briefly in Boston and walk into Boston Public Library at 4:15 AM sharp to settle Europe's 2027 governance standard live across an ocean.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Massachusetts signs Worcester, Springfield, and Lowell under open competitive hiring; awaits Adaptive's formal withdrawal of its Consortium confidentiality annex after Brussels.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "firing",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Locked and loaded with the 87% postal re-identification proof for Friday's 10:15 AM CET Brussels council climax.",
                },
            ],
            "who_knows_what": {
                "npc_claire_hargrove": {
                    "knows": ["Worcester, Springfield, and Lowell are formally unfrozen and countersigned", "Rachel and Nora proved Section 7 re-identifies block credit-risk at 87% accuracy", "Brussels live bridge opens at 4:15 AM EST"],
                    "falsely_believes": ["Signing these three city charters means Massachusetts's new audit agenda will focus solely on utilities all spring"],
                    "hides": ["Deep unhurried peace knowing leaving Meridian's equity was the best trade of her life"],
                    "must_not_know": ["That Commissioner Calloway is already reviewing a Massachusetts state-subsidized healthcare actuarial complaint from Northstar Actuarial Group"],
                    "nested_tom": ["Claire believes Rachel Solis has grown into the finest public-utility quantitative lead in New England"],
                },
                "npc_rachel_solis": {
                    "knows": ["She is now lead quantitative auditor across Dorchester, Worcester, Springfield, and Lowell", "Her 87% postal re-identification proof destroys Vermeer's macro-grid defense"],
                    "falsely_believes": ["Vermeer will have no coherent answer once she displays the 87% accuracy curve"],
                    "hides": ["Quiet pride thinking of how terrified she felt in Back Bay's stairwell three months ago compared to today"],
                    "must_not_know": ["That Vermeer already has a board-approved open-interface restructuring statement in his inside coat pocket if Belgium votes 8-7"],
                    "nested_tom": ["Rachel believes Nora's econometrics precision makes their cross-examination airtight"],
                },
            },
            "cause_and_effect": "Beat 184 Brussels live-bridge summons -> Because Massachusetts countersigns Worcester, Springfield, and Lowell cleanly while Rachel and Nora build the 87% postal re-identification disproof on the northbound train -> Both Boston and Geneva walk into Friday's 4:15 AM EST / 10:15 AM CET Brussels tiebreaker completely armed.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_claire_hargrove",
                    "obvious_cliche_reaction": "Pops champagne and delivers a sentimental victory toast forgetting what she paid in Delaware.",
                    "original_chosen_reaction": "Notes dryly over plain steel desks that every new analyst seat opens to competitive posting Monday and that she doesn't miss Back Bay equity for half a second.",
                    "new_light_reframe": "Grounds Claire's Season 2-3 redemption arc in quiet public-service dignity.",
                    "voice_fingerprint_check": "Crisp, unsentimental Massachusetts prosecutor-turned-regulator cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet contentment sitting outside the frosted glass door honoring October 2028 while watching Claire and Rachel sign four Massachusetts cities into open public daylight.",
                    "whole_life_pressure": "Five hours of sleep in Cambridge before walking into Copley Square snow at 4:00 AM.",
                    "sensory_perceptions": {"sight": "Three gold-sealed Massachusetts municipal charters drying across steel desks", "hearing": "Rachel explaining eighty-seven percent postal re-identification with crisp certainty", "touch_and_kinesthetics": "Self-paid Amtrak stub flat beside his intact Bern slip", "smell": "Cold State Street dusk and fresh ink", "taste": "Clean water"},
                    "triggered_memories": ["Beat 74 promising Rachel Solis in a rainy Back Bay stairwell never to smooth an honest residual"],
                    "emotions": {"surface_emotion": "composed quiet warmth", "hidden_underlying_emotion": "deep admiration seeing Claire and Rachel own their public institution completely"},
                    "needs": ["Witness Friday's 4:15 AM Brussels tiebreaker cleanly behind his six-foot Copley wall"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_diane_calloway",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp regulatory pride seeing her public utility board expand across four cities cleanly.",
                    "whole_life_pressure": "Already holding a confidential state health-benefits actuarial inquiry on her desk for Saturday morning.",
                    "sensory_perceptions": {"sight": "Claire's clean bold signature across Lowell's charter", "hearing": "Dr. Hofstetter locking four-fifteen AM sharp", "touch_and_kinesthetics": "Brass fountain pen resting flat on leather blotter", "smell": "Paper folders and snowy Boston air", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 108 certifying Dorchester's first open charter in December blizzard"],
                    "emotions": {"surface_emotion": "steady executive satisfaction", "hidden_underlying_emotion": "quiet respect for how cleanly Claire turned down every improper shortcut"},
                    "needs": ["Let Claire and Rachel finish Brussels tomorrow morning before briefing them on Massachusetts's next behavioral-scoring docket"],
                    "intentions": "Deliver the countersigned city charters to Beacon Hill's register and watch Brussels live at dawn.",
                    "internal_monologue": "Four cities cleanly on open math before mid-February. Wait until Claire finishes Brussels tomorrow; then I show her what Northstar Actuarial Group just filed under Massachusetts health plans.",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant standing upright on four real cities.",
                    "whole_life_pressure": "Setting an alarm for 3:30 AM to reach Boston Public Library's civic annex before snowplows clear Copley.",
                    "sensory_perceptions": {"sight": "Rachel's smiling steady eyes across the steel desk", "hearing": "Calloway confirming $48M LIHEAP safe from Washington", "touch_and_kinesthetics": "Heavy fountain pen clicking closed cleanly", "smell": "Old office paper and winter air", "taste": "Plain black tea"},
                    "triggered_memories": ["Beat 102 waking up to a frozen bank account and Halvorsen's Delaware clawback"],
                    "emotions": {"surface_emotion": "grounded unsentimental clarity", "hidden_underlying_emotion": "quiet full-hearted pride in what she and Rachel built"},
                    "needs": ["Get five hours of sleep and sit ready at Copley Square by 4:10 AM"],
                    "intentions": "Pack the certified four-city charters and meet Hofstetter live before dawn.",
                    "internal_monologue": "Four Massachusetts cities open to daylight, zero backroom hires, and one final European council before dawn. Let us close this chapter cleanly.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; warm steady poise beside Konrad's hallway chair.",
                    "whole_life_pressure": "Packing their warm Vermont thermos for 4:15 AM at Copley Square before driving north to Montpelier tomorrow afternoon.",
                    "sensory_perceptions": {"sight": "Konrad resting calm outside the open frosted door without a trace of envy", "hearing": "Hofstetter's brisk Swiss cadence setting the final morning clock", "touch_and_kinesthetics": "Warm wool gloves tucked inside her coat pocket", "smell": "Wet Boston snow and coffee", "taste": "Clean air"},
                    "triggered_memories": ["Beat 126 first hearing Sabine Hofstetter's voice in Montpelier's sunlit reading room"],
                    "emotions": {"surface_emotion": "serene focused warmth", "hidden_underlying_emotion": "deep eagerness to finish Brussels and ride back up to Vermont snow"},
                    "needs": ["Get five real hours of rest before four AM at Copley Square"],
                    "intentions": "Walk out into State Street snow beside Konrad and set their pre-dawn alarm.",
                    "internal_monologue": "One last pre-dawn room across the Atlantic, and then Montpelier at three-thirty tomorrow afternoon.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_sabine_hofstetter",
                    "entity_type": "human",
                    "unconscious_effects": "trg_geneva_open_benchmark_rule burning cool and razor-clear at 11:15 PM CET in Brussels.",
                    "whole_life_pressure": "Fifteen European trade delegations taking their seats in the Justus Lipsius council chamber in eleven hours.",
                    "sensory_perceptions": {"sight": "Rachel's eighty-seven percent re-identification curve printing crisp beside Antwerp's wax seal", "hearing": "Quiet Brussels rain tapping tall diplomatic glass", "touch_and_kinesthetics": "Silver glasses folded neatly atop her council speech", "smell": "Fresh ink and cold rain", "taste": "Plain mineral water"},
                    "triggered_memories": ["Beat 135 telling Owen Gallagher in Boston Public Library why Geneva refuses to audit glossy slide decks"],
                    "emotions": {"surface_emotion": "austere constitutional steel", "hidden_underlying_emotion": "quiet rare gratitude for four unbought allies across the Atlantic"},
                    "needs": ["Deliver tomorrow's 10:15 AM CET cross-examination without wasting one syllable"],
                    "intentions": "Sleep four hours and walk into the Brussels Ministerial Council carrying Europe's 2027 Open Interface Charter.",
                    "internal_monologue": "Eighty-seven percent commercial credit-risk re-identification hidden behind zero royalties. Sleep well, Thomas Vermeer; ten-fifteen tomorrow morning belongs to open law.",
                    "offscreen_activity": "Prints Rachel and Nora's 87% postal re-identification audit into fifteen multilingual council folders for Friday morning's Brussels Ministerial Council.",
                },
            ],
        },
        "screenplay_beat": {"script": s185},
        "player_handoff": {
            "active_dilemma": "Massachusetts's Worcester, Springfield, and Lowell Audit Board expansions are formally countersigned into law, and Rachel and Nora's 87% postal re-identification proof is uploaded to Geneva with 11 hours until Friday's 7-7 Brussels Ministerial Council tiebreaker.",
            "prompt": "Take your silent seat six feet back along the stone windowsill of Boston Public Library's civic annex at 4:15 AM pre-dawn Friday as Brussels's 15-nation Ministerial Council opens live.",
        },
    }))

    # =========================================================================
    # BEAT 186: Fri Feb 12, 2027 - 4:15 AM EST (10:15 AM CET) | BPL Civic Annex Bridge & Brussels Council | "Eight to Seven"
    # CLIMAX #2 — BRUSSELS 8-7 TIEBREAKER & EXPIRATION OF trg_geneva_open_benchmark_rule
    # =========================================================================
    p186 = (
        "Advancing eleven hours and five minutes through pre-dawn snow to 4:15 AM Friday, February twelfth inside the "
        "tall green-lamped civic annex of Boston Public Library, 10:15 AM Brussels time, I honor my October 2028 "
        "Bern censure strictly by taking my silent seat six full feet back along the cold stone windowsill beside "
        "wholly unconditioned Miriam with my wool coat across my knees while Claire Hargrove, Dr. Rachel Solis, and "
        "Dr. Nora Lindholm face the live Geneva-Brussels Ministerial Council bridge. Listening stone-still as Thomas "
        "Vermeer delivers his calm final ten-minute pitch for zero-royalty Belgian licensing and Dr. Sabine Hofstetter "
        "springs Europe's open baseline rule straight across Belgian Federal Trade Minister Luc De Vries's desk, "
        "I watch the seven-to-seven European deadlock break in plain daylight."
    )
    s186 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - PRE-DAWN",
        "",
        "Pre-dawn snow dusts tall Copley arches. Green banker's lamps illuminate the live transatlantic audio-video bridge linking Boston to Brussels's fifteen-nation Ministerial Council as Konrad sits silent six feet back beside Miriam while Thomas Vermeer, Dr. Sabine Hofstetter, and Belgian Minister Luc De Vries appear live across the table. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_bpl_civic_annex",
            magnitude=50,
            changes={
                "lighting": "green_bankers_lamps_against_pre_dawn_copley_snow",
                "atmosphere": "decisive_transatlantic_brussels_ministerial_council_tiebreaker",
            },
            cause="Live 4:15 AM EST / 10:15 AM CET Geneva-Brussels Ministerial Council session convenes to break the 7-7 tie",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_luc_de_vries",
            magnitude=50,
            changes={
                "location": "brussels_ministerial_council_chamber",
                "age": 54,
                "role": "belgian_federal_trade_minister_council_tiebreaker",
                "emotional": "measured_flemish_caution -> decisive_sovereign_clarity",
                "knowledge_gained": "section_7_zero_royalty_license_re_identifies_belgian_household_arrears_at_87_percent_for_commercial_credit_scoring",
            },
            cause="Belgian Minister Luc De Vries weighs Vermeer's zero-royalty pitch directly against Rachel's 87% re-identification proof and Antwerp's court ledger",
        ),
        "",
        "THOMAS VERMEER (OVER BRIDGE)",
        "Ministers, thank you for ten honest minutes in daylight. Yes, the United States Senate struck Section Nine-Fourteen sixty to forty on Wednesday, and yes, Massachusetts runs a clean four-city board. Europe's energy grids still face violent wholesale winter spikes! My European Sovereign Interoperability offer grants Antwerp and Ghent ZERO-ROYALTY stability software so Belgian municipalities save four million euros immediately, while keeping Geneva's 2027 Inquiry advisory rather than imposing rigid procurement vetoes. Section Seven only aggregates anonymized four-digit postal telemetry for macro-grid forecasting!",
        "",
        "DR. SABINE HOFSTETTER (OVER BRIDGE)",
        "Under my constitutional open-baseline standard, Minister De Vries, test Mr. Vermeer's 'anonymized' claim live right now against Dr. Rachel Solis and Dr. Nora Lindholm's published four-digit postal audit sitting inside your council binder! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "activation_status": "firing",
                "intensity_level": "testing_vermeer_zero_royalty_belgian_license_live_against_87_percent_reidentification_and_antwerp_docket",
            },
            cause="Hofstetter fires Europe's open baseline rule live before 15 EU trade ministers to break the 7-7 tie",
        ),
        "",
        "RACHEL SOLIS",
        "Turn to page one of your blue tab, Minister De Vries. Combining four-digit Antwerp postal codes with Day-Forty-Five utility deferral dates re-identifies multi-family heating arrears clusters at EIGHTY-SEVEN PERCENT commercial credit-pricing accuracy! Meanwhile Dorchester holds seventy-nine-point-five percent urban retention, minus-eighteen rural Stowe holds seventy-nine-point-three percent, and Antwerp's own notarized court ledger already proved Adaptive's deferred tier added twelve-point-four percent in winter heating surcharges!",
        "",
        "CLAIRE HARGROVE",
        "And notice the one line sitting directly below Washington's sixty-to-forty certified Senate print, Minister: a zero-euro interface whose exit denominator remains proprietary is never a public gift; it is rent collected in citizen compliance. If Section Seven forbids Belgian city auditors from inspecting raw household exit denominators, who governs Antwerp's winter utilities: Belgium's elected parliament, or Adaptive's commercial credit desk?",
        "",
        "Complete silence holds the Brussels council floor across the Atlantic line. Minister Luc De Vries removes his reading glasses slowly, looks once at Thomas Vermeer without animosity, and taps his brass desk microphone.",
        "",
        "MINISTER LUC DE VRIES (OVER BRIDGE)",
        "Four million euros in saved software fees is an expensive bargain if Belgian families pay for it with secret commercial credit scores locked outside our own city auditors' reach, Mr. Vermeer. Belgium rejects the motion to strip Geneva's enforcement authority. Belgium casts the eighth vote to UPHOLD Dr. Sabine Hofstetter's binding procurement veto and adopt the 2027 Geneva-Brussels Open Interface Charter into European public law!",
        "",
        "COUNCIL PRESIDING CHAIR (OVER BRIDGE)",
        "Eight votes to seven! The veto-strip motion FAILS! The 2027 Geneva-Brussels Open Interface Charter and binding open-denominator procurement standard stand ADOPTED! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_eu_open_interface_charter",
            magnitude=100,
            changes={
                "ownership_possession": "brussels_ministerial_council_adopted_8_to_7_into_eu_public_law",
                "spatial_location": "brussels_ministerial_council_and_geneva_register",
                "functional_or_digital_state": "2027_geneva_brussels_open_interface_charter_adopted_8_to_7_preserving_hofstetter_binding_procurement_veto_across_eu_ministries",
            },
            cause="Belgium breaks the 7-7 tie 8-7 adopting the 2027 Geneva-Brussels Open Interface Charter and preserving Hofstetter's binding procurement veto",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_geneva_open_benchmark_rule",
            trigger_id="trg_geneva_open_benchmark_rule",
            targets=["npc_sabine_hofstetter"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_2027_geneva_brussels_open_interface_charter_entered_into_binding_law",
            },
            cause="Geneva-Brussels 2027 Behavioral Governance Inquiry formally enters its public open-interface charter into binding European law, expiring Hofstetter's rule cleanly",
        ),
        "",
        "DR. SABINE HOFSTETTER (OVER BRIDGE)",
        "Eight to seven, Boston. My 2027 open-benchmark inquiry mandate stands formally ratified into European law, with zero fee or waiver ever granted across October 2028. Hold the bridge open five minutes, Claire; Thomas Vermeer just requested the open press microphone outside the council doors.",
    ])
    beats.append((p186, {
        "turn_metadata": {
            "beat_id": 186,
            "scene_title": "Eight to Seven",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2027-02-12T04:15:00Z",
            "in_world_day_label": "Friday, Feb 12, 2027 - 4:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 5 minutes",
            "calendar_check": "Advances monotonically +11h 05m from 2027-02-11T17:10:00Z to 2027-02-12T04:15:00Z (4:15 AM EST / 10:15 AM CET Fri Feb 12 Brussels Ministerial Council).",
            "why_cut_here": "Pays off the entire transatlantic Brussels 7-7 tiebreaker live across Boston and Brussels: Minister Luc De Vries casts Belgium's deciding 8-7 vote upholding Geneva's binding procurement veto, adopting the 2027 Open Interface Charter, and cleanly expiring trg_geneva_open_benchmark_rule before cutting to Vermeer's press microphone.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Hofstetter, Claire, Rachel, and Nora want Minister Luc De Vries to reject Vermeer's zero-royalty pitch and cast Vote #8; Vermeer wants Belgium to trade Geneva's binding veto for 4M euros of free software.",
                    "what_if_they_fail": "Belgium breaks the tie 7-8 against Geneva, stripping Hofstetter's binding procurement veto permanently across Europe.",
                    "why_now": "Live 10:15 AM CET / 4:15 AM EST final roll call of the 15-nation Brussels Ministerial Council.",
                },
                "value_charge_flip": "brussels_council_7_7: hanging_on_free_software_temptation -> adopted_8_to_7_into_binding_eu_law",
                "active_opposition_and_clock": "Vermeer's final 10-minute commercial right-of-reply before 15 EU trade delegations.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Minister De Vries genuinely weighs 4M euros in Belgian municipal savings against hidden private credit-risk harvesting until Rachel's 87% re-identification audit and Claire's sovereignty question prove who would really govern Antwerp's utilities.",
            "pressure_and_dilemma": "Now that Washington fell 60-40 and Brussels fell 8-7 cleanly in open daylight, how does a dignified, unsentimental technocrat like Thomas Vermeer answer defeat at the press microphone?",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "firing",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Claire carries Massachusetts's unfrozen four-city sunlight standard directly onto the Brussels council bridge; awaits Vermeer's final Consortium withdrawal in Beat 187.",
                },
                {
                    "trigger_id": "trg_geneva_open_benchmark_rule",
                    "status": "expired_explicitly",
                    "targets": ["npc_sabine_hofstetter"],
                    "interaction_or_collision": "Fires decisively on Rachel's 87% proof and expires cleanly as the 2027 Geneva-Brussels Open Interface Charter enters binding European public law 8-7.",
                },
            ],
            "who_knows_what": {
                "npc_luc_de_vries": {
                    "knows": ["Section 7 re-identifies Antwerp arrears blocks at 87% credit-scoring accuracy", "Washington struck Section 914 60-40", "Antwerp's court docket proved +12.4% Day-45 heating surcharges"],
                    "falsely_believes": ["Adaptive Civic Systems will now litigate the 2027 Open Interface Charter in European commercial courts for years"],
                    "hides": ["Quiet Flemish pride refusing to sell Antwerp's municipal audit sovereignty for four million euros"],
                    "must_not_know": ["That Thomas Vermeer is about to announce an open-interface restructuring right outside the chamber"],
                    "nested_tom": ["De Vries believes Dr. Hofstetter's binding veto just protected every European municipality from hidden behavioral rent"],
                },
                "npc_sabine_hofstetter": {
                    "knows": ["The 2027 Geneva-Brussels Open Interface Charter passed 8-7 with binding procurement veto intact", "Her trigger mandate is cleanly fulfilled", "Vermeer just stepped to the press microphone"],
                    "falsely_believes": ["Vermeer is about to announce a formal European Court of Justice challenge"],
                    "hides": ["Deep rare relief after three exhausting weeks across two continents"],
                    "must_not_know": ["That Vermeer is about to concede cleanly and withdraw Adaptive's Stability Annexes on both continents"],
                    "nested_tom": ["Hofstetter believes Boston's pre-dawn crew earned a permanent place in European public-governance history"],
                },
            },
            "cause_and_effect": "Beat 185 87% postal re-identification audit -> Because Hofstetter, Rachel, and Claire prove Section 7 harvests Belgian household credit risk behind a zero-royalty mask -> Minister Luc De Vries breaks the 7-7 tie 8-7, adopting the 2027 Open Interface Charter into binding European law and cleanly expiring trg_geneva_open_benchmark_rule.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_luc_de_vries",
                    "obvious_cliche_reaction": "Gives a theatrical speech accusing Vermeer of being an evil mastermind.",
                    "original_chosen_reaction": "Weighs 4M euros in Belgian municipal savings soberly like a real European trade minister and votes 8-7 on pure parliamentary sovereignty over Antwerp's auditors.",
                    "new_light_reframe": "Elevates Brussels's verdict to genuine international-policy realism.",
                    "voice_fingerprint_check": "Dry, balanced Belgian ministerial diplomacy ('an expensive bargain if Belgian families pay for it').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Still, profound quiet along the cold Copley stone sill watching his published Chapter Three principle echo across fifteen European ministries while his October 2028 Bern censure remains spotless.",
                    "whole_life_pressure": "Pre-dawn snow lightening faintly toward five AM outside Copley Square.",
                    "sensory_perceptions": {"sight": "Green banker's lamps reflected in Miriam's bright eyes beside him", "hearing": "Eight votes to seven ringing cleanly across the Atlantic bridge", "touch_and_kinesthetics": "Cold stone bench beneath wool coat hem", "smell": "Old library oak and hot Sumatran thermos steam", "taste": "Warm coffee"},
                    "triggered_memories": ["Beat 126 first asking Sabine Hofstetter over Montpelier's public speaker whether Europe would audit slide decks or live baselines"],
                    "emotions": {"surface_emotion": "austere serene stillness", "hidden_underlying_emotion": "deep completed peace watching open denominators govern two continents"},
                    "needs": ["Hear Thomas Vermeer's press statement cleanly without gloating"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant watching closely to see if Vermeer finally surrenders his Consortium confidentiality annex.",
                    "whole_life_pressure": "Five AM exhaustion softened by total institutional clarity.",
                    "sensory_perceptions": {"sight": "Nora and Rachel smiling silently across the oak table", "hearing": "Hofstetter asking them to hold the bridge open for Vermeer's press statement", "touch_and_kinesthetics": "Four-city Massachusetts charter resting neat beneath her palm", "smell": "Coffee steam and snow", "taste": "Warm dark roast"},
                    "triggered_memories": ["Beat 136 meeting Thomas Vermeer for the first time across Copley Square right next door"],
                    "emotions": {"surface_emotion": "composed attentive poise", "hidden_underlying_emotion": "deep curiosity about what a sharp adversary says when he runs out of rooms"},
                    "needs": ["Hear whether Adaptive formally withdraws its Northeast Consortium confidentiality claim"],
                    "intentions": "Keep the Copley bridge live and listen to Thomas Vermeer with full professional respect.",
                    "internal_monologue": "Eight to seven across Europe, sixty to forty across Washington. Let us see what Thomas Vermeer says when there is no second door left.",
                },
                {
                    "character_id": "npc_rachel_solis",
                    "entity_type": "human",
                    "unconscious_effects": "Exhilarated exhaustion watching her Amtrak math flip Belgium's trade minister live.",
                    "whole_life_pressure": "Driving home to Somerville for three hours of sleep before Monday's four-city launch.",
                    "sensory_perceptions": {"sight": "Eighty-seven percent curve sitting calm on her laptop screen", "hearing": "Minister De Vries reading her exact municipal audit warning", "touch_and_kinesthetics": "Warm ceramic mug cradled in both palms", "smell": "Paper and hot dark coffee", "taste": "Bitter Sumatran"},
                    "triggered_memories": ["Beat 74 standing in Back Bay scared of her mother's mortgage"],
                    "emotions": {"surface_emotion": "quiet radiant relief", "hidden_underlying_emotion": "astonished pride that honest math just moved two continents"},
                    "needs": ["Listen to Vermeer's closing statement and then head home to sleep"],
                    "intentions": "Stay silent beside Nora as the Brussels corridor microphone opens.",
                    "internal_monologue": "Eight to seven. Every single unsmoothed residual from November to February just paid off in full.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; quiet awe seeing Stowe's -18F rural ledger cited into European public law.",
                    "whole_life_pressure": "Morning highway drive north up Interstate 89 to Montpelier at 3:30 PM.",
                    "sensory_perceptions": {"sight": "Konrad's calm silhouette six feet from the table, unhurried and wholly present", "hearing": "Brussels adopting the 2027 Open Interface Charter", "touch_and_kinesthetics": "Warm wool shoulder resting lightly against his", "smell": "Sumatran coffee and snowy Boston morning", "taste": "Warm coffee"},
                    "triggered_memories": ["Beat 158 testifying in Room 253 that autonomy starts where people put their own feet"],
                    "emotions": {"surface_emotion": "luminous quiet calm", "hidden_underlying_emotion": "deep gratitude that neither victory turned them into cynics"},
                    "needs": ["Hear Vermeer's farewell statement cleanly and pack up for Vermont"],
                    "intentions": "Listen steadily beside Konrad as the Brussels corridor line opens.",
                    "internal_monologue": "Stowe, Vermont at minus eighteen degrees just helped write European public law. Now let us hear how Thomas Vermeer exits the stage.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental European commercial pragmatism accepting total strategic defeat with zero melodrama.",
                    "whole_life_pressure": "Adaptive's Amsterdam and Brussels institutional investors already cleared his Plan B open-interface restructuring memo twenty minutes ago.",
                    "sensory_perceptions": {"sight": "Cluster of European trade reporters raising microphones outside the Justus Lipsius glass doors", "hearing": "Dr. Hofstetter stepping quietly into the marble hall behind him", "touch_and_kinesthetics": "Clean slate overcoat buttoned neat against Brussels rain", "smell": "Wet European limestone and espresso", "taste": "Clean mineral water"},
                    "triggered_memories": ["Beat 136 telling Boston calmly that Adaptive never forged a timestamp like Martin Lindqvist"],
                    "emotions": {"surface_emotion": "imperturbable dry dignity", "hidden_underlying_emotion": "sharp grudging respect for the circle that beat him strictly on open arithmetic"},
                    "needs": ["Preserve Adaptive's engineering talent and lawful European solvency by pivoting cleanly to open-interface utility engineering today"],
                    "intentions": "Announce Adaptive's formal withdrawal of all proprietary Stability Annexes across Europe and New England without bitterness or excuses.",
                    "internal_monologue": "Sixty to forty in Washington, eight to seven in Brussels, and zero criminal stains on my name. Only amateurs fight yesterday's statute; smart engineers build for the new law first.",
                    "offscreen_activity": "Steps cleanly to the Brussels council press microphones with Adaptive's board-approved open-interface restructuring statement.",
                },
            ],
        },
        "screenplay_beat": {"script": s186},
        "player_handoff": {
            "active_dilemma": "Belgium broke the 7-7 Brussels tie 8-7, adopting the 2027 Geneva-Brussels Open Interface Charter into binding European law and cleanly expiring trg_geneva_open_benchmark_rule, while Thomas Vermeer just stepped up to the open Brussels press microphone.",
            "prompt": "Hold your silent seat six feet back along the Copley windowsill for fifty minutes as Thomas Vermeer delivers Adaptive Civic Systems' unsentimental answer and Claire's Consortium Sunlight Covenant reaches final closure.",
        },
    }))

    # =========================================================================
    # BEAT 187: Fri Feb 12, 2027 - 5:05 AM EST (11:05 AM CET) | BPL Civic Annex Bridge | "An Honorable Restructuring"
    # VERMEER'S UNSENTIMENTAL DEFEAT (ZERO CARTOON JAIL) & EXPIRATION OF trg_consortium_sunlight_covenant
    # =========================================================================
    p187 = (
        "Holding my quiet seat six feet back along the Copley windowsill for fifty minutes as pale February twilight "
        "softens the tall Boston Public Library windows to 5:05 AM, I listen completely unmoving beside Miriam while "
        "Thomas Vermeer steps cleanly before the Brussels press microphones and Dr. Sabine Hofstetter links him onto "
        "the closing open bridge with Claire Hargrove, Dr. Rachel Solis, and Dr. Nora Lindholm. Watching a sharp, "
        "unsentimental adversary absorb defeat without melodrama or handcuffs, surrender Adaptive's proprietary "
        "Stability Annexes across both continents, and dissolve the final Northeast Interstate Consortium confidentiality "
        "claim cleanly in daylight, I witness Season Three's last active trigger close without a single shortcut."
    )
    s187 = "\n".join([
        "INT. BOSTON PUBLIC LIBRARY CIVIC ANNEX - DAWN",
        "",
        "Pale dawn touches Copley snow. On the bridge, Thomas Vermeer stands beside Dr. Sabine Hofstetter while Konrad sits six feet back with Miriam. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_thomas_vermeer",
            magnitude=75,
            changes={
                "location": "brussels_ministerial_council_corridor",
                "emotional": "austere_unrepentant_concession -> unsentimental_dignified_realism",
                "social_relational": "formally_withdrew_stability_annexes_across_eu_and_new_england_restructuring_adaptive_as_open_interface_engineering_vendor",
            },
            cause="Thomas Vermeer absorbs 60-40 and 8-7 defeats with unsentimental grace, restructuring Adaptive cleanly around the new open law",
        ),
        "",
        "THOMAS VERMEER (OVER BRIDGE)",
        "Let us skip funerals and villain speeches, Dr. Hofstetter, Ms. Hargrove, Dr. Lindholm, and Mr. Lindner sitting cleanly behind your six-foot rail. Adaptive Civic Systems did not break criminal statutes like Martin Lindqvist, and I am not walking out of Brussels in handcuffs or wasting five years paying litigation partners to fight settled votes.",
        "Ten minutes ago my board ratified our immediate restructuring: Adaptive Civic Systems formally WITHDRAWS every proprietary Stability Annex and Day-Forty-Five deferred-tier clause across both Europe and New England, effective today. We also formally surrender our confidentiality claim over the Northeast Interstate Consortium's withdrawn Beacon Hill filings in public daylight. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_adaptive_restructuring_filing",
            magnitude=75,
            changes={
                "ownership_possession": "npc_thomas_vermeer_filed_publicly_with_brussels_and_ma_audit_board",
                "spatial_location": "brussels_register_and_ma_public_portal",
                "functional_or_digital_state": "adaptive_permanently_withdraws_stability_annexes_and_consortium_confidentiality_restructuring_as_open_interface_municipal_vendor",
            },
            cause="Adaptive Civic Systems formally surrenders proprietary Stability Annexes and Consortium confidentiality on both continents",
        )
        + " "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_consortium_sunlight_covenant",
            trigger_id="trg_consortium_sunlight_covenant",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "activation_status": "active -> expired",
                "intensity_level": "completed_consortium_confidentiality_annex_permanently_withdrawn_and_four_ma_cities_open",
            },
            cause="Northeast Interstate Consortium page-three confidentiality annex is formally withdrawn in public daylight and all four Massachusetts cities stand open, expiring Claire's covenant cleanly",
        ),
        "We are restructuring strictly as an open-interface municipal engineering vendor. Starting next quarter, Adaptive competes cleanly under Geneva's 2027 Charter and Massachusetts's open-denominator standard on pure grid uptime, billing speed, and zero hidden friction. You beat paternalism on hard numbers in both capitals, Claire; let us see whether open competition builds a better winter grid next November. Good morning, Boston.",
        "",
        "Vermeer nods once and steps into Brussels noon. Hofstetter smiles briefly.",
        "",
        "DR. SABINE HOFSTETTER (OVER BRIDGE)",
        "An honorable adversary who knows how to read an eight-to-seven scoreboard without burning down the courthouse; Europe needs more of that. Farewell cleanly until your October 2028 calendar completes, Mr. Lindner. My formal gazette notice hits Geneva Monday citing Dorchester seventy-nine-point-five percent, Stowe seventy-nine-point-three percent, and your published open chapters with zero franc paid. Good morning, New England.",
        "",
        "The screen dims. Claire closes her binder into pale Copley dawn.",
        "",
        "CLAIRE HARGROVE",
        "Consortium confidentiality claim formally withdrawn in public daylight, forty-eight million in LIHEAP safe, Worcester, Springfield, and Lowell signed into law, and Brussels ratified eight to seven. My Consortium Sunlight Covenant just closed out clean down to the last footnote. Now drive north to Montpelier, Miriam, Nora, Konrad; Rachel and I will check in by speaker at three-thirty once we catch four real hours of sleep.",
    ])
    beats.append((p187, {
        "turn_metadata": {
            "beat_id": 187,
            "scene_title": "An Honorable Restructuring",
            "location_id": "loc_bpl_civic_annex",
            "in_world_timestamp": "2027-02-12T05:05:00Z",
            "in_world_day_label": "Friday, Feb 12, 2027 - 5:05 AM",
        },
        "author_simulation": {
            "time_step_duration": "50 minutes",
            "calendar_check": "Advances monotonically +50m from 2027-02-12T04:15:00Z to 2027-02-12T05:05:00Z as dawn rises over Boston Public Library.",
            "why_cut_here": "Delivers Thomas Vermeer's unsentimental, realistic restructuring defeat (zero cartoon jail!), retires Season 3's fourth and final active trigger (trg_consortium_sunlight_covenant) cleanly, and sends the Vermont circle home for the ensemble reckoning in Montpelier.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Thomas Vermeer wants to preserve Adaptive's real engineering solvency by adopting the new open law first rather than bleeding out in litigation; Claire wants formal public withdrawal of the Consortium confidentiality annex.",
                    "what_if_they_fail": "Years of European commercial litigation could stall the 2027 Open Interface Charter before next winter.",
                    "why_now": "Fifty minutes after the 8-7 Brussels gavel while European trade press stands right outside the chamber.",
                },
                "value_charge_flip": "season3_antagonist_closure: hidden_stability_adversary -> open_interface_competitor_under_new_law",
                "active_opposition_and_clock": "Immediate Season 3 legislative clocks cleanly settled (zero active triggers remain as the Vermont drive begins).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Real technocratic adversaries like Vermeer are neither caricatures nor penitents; they pivot smoothly to compete cleanly under the exact open law that defeated their proprietary tier.",
            "pressure_and_dilemma": "Accept a clean, unsentimental victory without illusions—knowing open standards survive only if regulators and scholars keep auditing whoever comes next.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_consortium_sunlight_covenant",
                    "status": "expired_explicitly",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Explicitly expired as Adaptive formally withdraws its Northeast Consortium confidentiality claim and proprietary Stability Annexes across both continents.",
                },
            ],
            "who_knows_what": {
                "npc_thomas_vermeer": {
                    "knows": ["Adaptive formally surrendered all proprietary Stability Annexes and Consortium confidentiality claims", "His company survives cleanly as an open-interface municipal engineering vendor"],
                    "falsely_believes": ["Next November Adaptive's engineering uptime will quietly beat open public benchmarks on speed alone"],
                    "hides": ["Genuine sharp admiration for the four people across the ocean who beat him without a single smear"],
                    "must_not_know": ["What private healthcare actuarial firm in Massachusetts is about to repeat his old secrecy mistake next week"],
                    "nested_tom": ["Vermeer believes Claire Hargrove respects a clean concession far more than an apology"],
                },
                "npc_claire_hargrove": {
                    "knows": ["All four Season 3 triggers are resolved cleanly", "Consortium confidentiality is formally dead", "Four Massachusetts cities stand open on Monday"],
                    "falsely_believes": ["She has earned a quiet month focused strictly on onboarding Worcester, Springfield, and Lowell"],
                    "hides": ["Deep bone-tired satisfaction closing the binder with zero lingering regrets"],
                    "must_not_know": ["That Diane Calloway is bringing Northstar Actuarial Group's Massachusetts health-tier complaint to her Saturday morning"],
                    "nested_tom": ["Claire believes Thomas Vermeer will actually be a formidable honest competitor next winter"],
                },
            },
            "cause_and_effect": "Beat 186 8-7 Brussels verdict -> Because Thomas Vermeer chooses unsentimental open-interface restructuring over futile litigation and formally surrenders the Consortium confidentiality annex -> trg_consortium_sunlight_covenant expires cleanly, completing all four Season 3 triggers with zero cheap resets.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_thomas_vermeer",
                    "obvious_cliche_reaction": "Gets arrested by Belgian police in cartoon disgrace or vows melodramatic revenge.",
                    "original_chosen_reaction": "Pivots coolly and lawfully to competing as an open-interface municipal engineering vendor under the exact new 2027 Charter that beat him.",
                    "new_light_reframe": "Confirms Season 3's institutional triumph: winning isn't jailing every opponent, it's changing the open rules of the room so even rivals have to play cleanly.",
                    "voice_fingerprint_check": "Crisp, unsentimental Brussels executive diction ('skip funerals and villain speeches', 'let us see whether open competition builds a better winter grid').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Rare intellectual satisfaction seeing a brilliant adversary forced onto open ground rather than melodramatically destroyed.",
                    "whole_life_pressure": "Three-hour snowy highway drive back up Interstate 89 to Montpelier ahead of 3:30 PM.",
                    "sensory_perceptions": {"sight": "Pale blue Boston dawn catching green library lamps", "hearing": "Vermeer's crisp dry concession closing across the bridge", "touch_and_kinesthetics": "Intact Bern slip warm inside his wool coat", "smell": "Cold library stone and dying coffee steam", "taste": "Clean water"},
                    "triggered_memories": ["Beat 141 first respecting Vermeer's intellect while refusing his hidden Day-45 horizon"],
                    "emotions": {"surface_emotion": "austere deep contentment", "hidden_underlying_emotion": "quiet pride realizing the new law actually works even when your rival stays in business"},
                    "needs": ["Ride north to Montpelier beside Miriam and Nora for the 3:30 PM reckoning ledger"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_consortium_sunlight_covenant expired cleanly; deep earned equilibrium.",
                    "whole_life_pressure": "Walking home to her smaller Back Bay apartment for four hours of uninterrupted sleep.",
                    "sensory_perceptions": {"sight": "Closed Massachusetts binder resting cleanly on oak", "hearing": "Hofstetter's rare warm farewell fading off the speaker", "touch_and_kinesthetics": "Warm wool scarf looped softly at her neck", "smell": "Boston dawn air through vestibule doors", "taste": "Dry mouth"},
                    "triggered_memories": ["Beat 125 first speaking her Consortium Sunlight Covenant onto Montpelier's oak table"],
                    "emotions": {"surface_emotion": "calm bone-deep relief", "hidden_underlying_emotion": "quiet awe seeing her public covenant complete cleanly"},
                    "needs": ["Sleep four real hours and dial Montpelier at 3:30 PM beside Rachel"],
                    "intentions": "See Konrad, Miriam, and Nora off to Vermont and take Rachel for hot breakfast before sleeping.",
                    "internal_monologue": "He folded the annex cleanly and switched to open interfaces. That is how you know a statute actually won.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Sovereign post-doctoral confidence feeling the full weight of a completed transatlantic proof.",
                    "whole_life_pressure": "Driving north to Montpelier to sign her NDA-free Six-University open-econometrics lectureship contract.",
                    "sensory_perceptions": {"sight": "Dawn light brightening Copley snow", "hearing": "Vermeer saying her name with dry professional respect", "touch_and_kinesthetics": "Laptop clicking shut inside leather sleeve", "smell": "Coffee and cold brick", "taste": "Bitter espresso"},
                    "triggered_memories": ["Beat 1 bitter over-extracted coffee in Alder Ridge's library feeling overlooked"],
                    "emotions": {"surface_emotion": "dry amused poise", "hidden_underlying_emotion": "profound pride knowing she earned Dr. Lindholm wholly unbought"},
                    "needs": ["Get north to Montpelier to celebrate with Gert and Tobias"],
                    "intentions": "Pack up with Miriam and Konrad and ride home to Vermont.",
                    "internal_monologue": "No handcuffs, no melodrama, just an open-interface market under daylight rules. Not a bad first month as Dr. Lindholm.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; profound grounded joy heading home to Route 12.",
                    "whole_life_pressure": "Getting the Subaru warmed up in the Back Bay garage for Interstate 89 north.",
                    "sensory_perceptions": {"sight": "Konrad rising calmly beside her as the bridge goes dark", "hearing": "Boston plows scraping Copley snow in early dawn", "touch_and_kinesthetics": "His warm palm brushing hers lightly as they collect coats", "smell": "Cold crisp snow and cedar", "taste": "Clean air"},
                    "triggered_memories": ["Beat 122 driving north out of Boston after the Swiss Consulate cleared Konrad"],
                    "emotions": {"surface_emotion": "radiant quiet warmth", "hidden_underlying_emotion": "deep longing for birch smoke and snowy Vermont silence"},
                    "needs": ["Bring everyone together cleanly in Montpelier at 3:30 PM"],
                    "intentions": "Hug Claire and Rachel goodbye and drive Konrad and Nora straight home to Vermont.",
                    "internal_monologue": "Every single winter clock settled cleanly without one cheat. Let us drive north into the snow.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Granite Vermont satisfaction preparing Montpelier's reading room for the 3:30 PM homecoming.",
                    "whole_life_pressure": "Tobias arriving off Burlington's appellate clock at 3:15 PM with hot coffee from Briggs Coffee Roasters.",
                    "sensory_perceptions": {"sight": "Bright Vermont sun glittering off frozen Winooski pines", "hearing": "Radio news reporting Brussels's 8-7 vote and Adaptive's restructuring", "touch_and_kinesthetics": "Freshly brewed thermos warm beside his open archive ledger", "smell": "Old library oak and Ruth's maple bread", "taste": "Black tea"},
                    "triggered_memories": ["Beat 64 carrying sourdough down Route 12 after Season 1 closed"],
                    "emotions": {"surface_emotion": "dry warm pride", "hidden_underlying_emotion": "rare deep emotion watching his former cohort come home whole"},
                    "needs": ["Welcome Konrad, Miriam, Nora, and Tobias at 3:30 PM and put every real Season 3 scar honestly on the table"],
                    "intentions": "Set out four chairs, Ruth's maple bread, and the Montpelier public archive register.",
                    "internal_monologue": "Sixty to forty, eight to seven, and Adaptive pivoting to open interfaces without one lawsuit. Ruth baked two loaves for a reason.",
                    "offscreen_activity": "Prepares the Montpelier Public Reading Room table with Ruth's hot maple bread and archives Brussels's 8-7 Open Interface Charter announcement.",
                },
            ],
        },
        "screenplay_beat": {"script": s187},
        "player_handoff": {
            "active_dilemma": "Thomas Vermeer surrendered Adaptive's proprietary Stability Annexes and Consortium confidentiality cleanly on both continents, retiring Season 3's final active trigger (trg_consortium_sunlight_covenant) and opening the highway north to Vermont.",
            "prompt": "Drive north to Montpelier's sunlit public reading room at 3:30 PM Friday wholly off Alder Ridge campus to join Prof. Gert, off-clock Tobias, Dr. Nora Lindholm, Miriam, and Claire and Rachel on speaker for the honest Season 3 reckoning ledger.",
        },
    }))

    # =========================================================================
    # BEAT 188: Fri Feb 12, 2027 - 3:30 PM | Montpelier Public Reading Room | "The Reckoning Ledger"
    # ENSEMBLE CONVERGENCE & HONEST PERMANENT COST ACCOUNTING (ZERO CHEAP RESETS!)
    # =========================================================================
    p188 = (
        "Advancing ten hours and twenty-five minutes north up Interstate Eighty-Nine into bright Vermont snow to "
        "3:30 PM Friday, February twelfth inside Montpelier's sunlit municipal public reading room wholly off Alder "
        "Ridge campus grounds, I lay my printed monograph preprint beside my intact October 2028 Bern censure slip "
        "(nineteen-point-five honest months still remaining) and my stack of self-paid Amtrak coach stubs as Prof. "
        "Gert sets out Ruth's warm maple bread and Tobias Marsh steps in cleanly off the Burlington appellate clock "
        "beside Dr. Nora Lindholm and Miriam while Claire Hargrove and Dr. Rachel Solis dial in from Boston. Taking "
        "my chair without speechifying or claiming one cent of credit, I listen quietly as our whole circle tallies "
        "every earned victory alongside every permanent scar that stays untouched."
    )
    s188 = "\n".join([
        "INT. MONTPELIER PUBLIC READING ROOM - AFTERNOON",
        "",
        "Low bright Vermont sun warms tall municipal shelves and oak reading tables. Steam lifts off Ruth's maple bread beside Konrad's printed preprint, coach stubs, and intact Bern censure slip as Prof. Gert, Tobias, Nora, and Miriam gather around the speakerphone connecting Claire Hargrove and Rachel Solis in Boston. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_montpelier_reading_room",
            magnitude=25,
            changes={
                "lighting": "bright_late_winter_vermont_sun_across_municipal_oak",
                "atmosphere": "grounded_unsentimental_season_3_homecoming_and_honest_ledger",
            },
            cause="Entire Vermont and Boston circle converges in Montpelier to tally Season 3's real victories and permanent costs",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_tobias",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "disciplined_off_clock_departure -> warm_grounded_jurist_pride",
                "social_relational": "commended_by_judge_morales_for_spotless_judicial_firewall_offered_federal_appellate_clerkship_recommendation",
            },
            cause="Tobias's spotless Season 3 clerkship neutrality earns Judge Morales's federal appellate clerkship recommendation",
        ),
        "",
        "PROF. GERT",
        "Welcome home off the highway, all three of you, and eat Ruth's maple bread before it cools! Let an old unpaid Emeritus fellow read the real Season Three balance sheet aloud so nobody invents a Hollywood ending. Konrad's October 2028 Bern censure stands completely intact with twenty months left to serve, his Alder Ridge campus ban stays permanent, my Emeritus pension supplement stays permanently gone, Senator Kenneth Pritchard genuinely lost his March rural broadband slot in Washington, AND Carolyne Ostrowski confirmed an hour ago that Amherst's two deferred doctoral fellows stay honestly deferred until Autumn 2027 on bridge stipends!",
        "Now read the right-hand column right beside those scars: forty-eight million dollars in Massachusetts winter heat saved sixty to forty, Worcester, Springfield, and Lowell unfrozen into daylight, Europe's 2027 Open Interface Charter ratified eight to seven with binding procurement vetoes, AND Adaptive Civic Systems restructuring onto open denominators without a single dirty shortcut!",
        "",
        "TOBIAS",
        "And speaking wholly off-clock after submitting my Friday bench memo at noon, Professor: Judge Morales signed off on my ethics conflict log this morning without one single mark, commended our Burlington chambers firewall, and offered to write my recommendation for a federal First Circuit appellate clerkship next winter! Keeping my mouth shut all month turned out to be the smartest legal move I ever made.",
        "",
        "NORA",
        "Put my news straight beside Tobias's, Arthur, and try not to look surprised: twenty minutes ago I signed my contract as Visiting Open-Econometrics Lecturer co-sponsored by the Six-University Open Charter! Zero NDAs, zero Annex B, full raw public-data replication rights, and my Rule Nine audit just crossed nineteen thousand downloads. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_nora",
            magnitude=50,
            changes={
                "location": "montpelier_reading_room",
                "emotional": "raw_exhausted_flare -> sovereign_unbought_scholarly_pride",
                "social_relational": "signed_nda_free_six_university_open_econometrics_lectureship_with_19000_audit_downloads",
            },
            cause="Dr. Nora Lindholm enters full sovereign academic stature wholly free of NDAs",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Congratulations, Dr. Lindholm and Mr. Marsh, from both of us at State Street! Rachel and I are taking one honest evening off before opening Worcester, Springfield, and Lowell Monday. Wait, Konrad and Nora: before you disappear completely into Vermont snow, Commissioner Calloway just handed me a strange Massachusetts state health-benefits filing for tomorrow morning, so let us grab eleven-fifteen coffee by speaker across from Briggs tomorrow.",
        "",
        "MIRIAM",
        "Eleven-fifteen tomorrow across from Briggs, Claire, and not one minute earlier tonight! Go sleep ten hours, Boston; Tobias, take half a loaf back to Burlington; and Konrad, let us drive twenty minutes down Route Twelve before the stove goes cold.",
    ])
    beats.append((p188, {
        "turn_metadata": {
            "beat_id": 188,
            "scene_title": "The Reckoning Ledger",
            "location_id": "loc_montpelier_reading_room",
            "in_world_timestamp": "2027-02-12T15:30:00Z",
            "in_world_day_label": "Friday, Feb 12, 2027 - 3:30 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 25 minutes",
            "calendar_check": "Advances monotonically +10h 25m from 2027-02-12T05:05:00Z to 2027-02-12T15:30:00Z back in Montpelier's public reading room.",
            "why_cut_here": "Brings the entire Vermont and Boston ensemble together to honor every single permanent Season 1-3 scar alongside Tobias's spotless appellate clerkship recommendation and Nora's sovereign NDA-free lectureship, while gently telegraphing Saturday's Season 4 launchpad.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "The ensemble wants an honest, unsentimental accounting of both what they built and what it permanently cost before heading into winter rest.",
                    "what_if_they_fail": "Forgetting the real scars invites the same institutional hubris they spent three seasons fighting.",
                    "why_now": "Friday afternoon homecoming immediately following Washington's 60-40 and Brussels's 8-7 verdicts.",
                },
                "value_charge_flip": "season3_ledger: active_transatlantic_crisis -> honestly_tallied_earned_equilibrium",
                "active_opposition_and_clock": "Zero active Season 3 triggers remain; Claire's quiet mention of a Massachusetts health-benefits filing hints softly at Saturday's Season 4 horizon.",
                "someone_behaves_badly": None,
            },
            "core_problem": "True institutional maturity means reading both columns of the ledger side by side—honoring Bern's 20 remaining months, Gert's lost pension, Pritchard's delayed broadband bill, and Amherst's 2 Autumn 2027 deferrals right beside 60-40 and 8-7.",
            "pressure_and_dilemma": "Hold this hard-won peace cleanly tonight before Saturday morning's two quiet Season 4 doors open.",
            "active_triggers_and_rules_audit": [],
            "who_knows_what": {
                "npc_tobias": {
                    "knows": ["Judge Morales commended his spotless conflict log and offered a First Circuit federal appellate recommendation", "Washington hit 60-40 and Brussels hit 8-7"],
                    "falsely_believes": ["His friends will get a quiet spring writing books and teaching lectures"],
                    "hides": ["Deep warm pride sitting cleanly at the table having never blurred his judicial oath"],
                    "must_not_know": ["What exact anonymous peer-review attack just arrived in Konrad's Route 12 mailbox"],
                    "nested_tom": ["Tobias believes Prof. Gert is secretly prouder of Nora and Miriam today than any cohort in nineteen years"],
                },
                "npc_nora": {
                    "knows": ["She signed an NDA-free Visiting Open-Econometrics Lectureship under the Six-University Open Charter", "Her audit crossed 19,000 downloads", "Claire wants to talk at 11:15 AM tomorrow"],
                    "falsely_believes": ["Konrad's completed unaffiliated monograph will glide cleanly through academic peer review"],
                    "hides": ["Genuine astonished warmth seeing how far she traveled from Beat 1's bitter jealousy"],
                    "must_not_know": ["That an anonymous commercial-actuarial referee is targeting Chapters Three and Four of Konrad's monograph tomorrow morning"],
                    "nested_tom": ["Nora believes Tobias's First Circuit recommendation proves clean rules pay off in the long run"],
                },
            },
            "cause_and_effect": "Beat 187 closure of all four Season 3 triggers -> Because the cohort returns home to Montpelier to honor every permanent scar alongside earned career milestones -> Season 3's relational and institutional ledger settles cleanly ahead of Saturday morning's Season 4 launchpad.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Waxes sentimental or announces a surprise donor restored his pension and Amherst's two seats.",
                    "original_chosen_reaction": "Reads the left-hand column of every permanent loss aloud first (Bern's 20 months, campus ban, forfeited pension, Pritchard's broadband bill, Amherst's 2 Autumn 2027 deferrals) before listing the victories.",
                    "new_light_reframe": "Locks in HBO prestige realism across all 188 beats.",
                    "voice_fingerprint_check": "Dry, unsentimental Vermont committee-chair clarity ('so nobody invents a Hollywood ending').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded equilibrium honoring twenty remaining months on Bern while listening to Tobias, Nora, Gert, and Claire stand wholly sovereign.",
                    "whole_life_pressure": "Unread university-press peer-review envelope waiting quietly in his Route 12 cedar mailbox.",
                    "sensory_perceptions": {"sight": "Bright Vermont snow sparkling past municipal oak and Ruth's steaming maple bread", "hearing": "Tobias sharing Judge Morales's First Circuit recommendation with quiet pride", "touch_and_kinesthetics": "Intact Bern slip resting flat beside his printed preprint", "smell": "Warm maple bread and library paper", "taste": "Sweet maple crust"},
                    "triggered_memories": ["Beat 1 sitting across a rainy library table from Miriam and Nora four months ago"],
                    "emotions": {"surface_emotion": "warm quiet stillness", "hidden_underlying_emotion": "profound unforced gratitude seeing every ally standing taller than they started"},
                    "needs": ["Drive back down Route 12 beside Miriam tonight and meet Nora and Claire across from Briggs tomorrow at 11:15"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep unvarnished contentment having paid his own pension cleanly to leave the hill and the archive free.",
                    "whole_life_pressure": "Ruth reminding him to stop by the Montpelier hardware store before five.",
                    "sensory_perceptions": {"sight": "Nora's bright relaxed smile beside Tobias's neat overcoat", "hearing": "Claire and Rachel sounding genuinely rested from Boston", "touch_and_kinesthetics": "Warm steel spectacles resting on the oak ledger", "smell": "Fresh maple bread and old bindings", "taste": "Hot black tea"},
                    "triggered_memories": ["Beat 55 unsealing 2019 in front of Margaret Hollis and Arthur Caldwell"],
                    "emotions": {"surface_emotion": "dry gruff affection", "hidden_underlying_emotion": "deep proud tenderness he would never phrase sentimentally"},
                    "needs": ["Send everyone home warm before dark"],
                    "intentions": "Lock the reading-room archive box cleanly and walk home to Ruth.",
                    "internal_monologue": "Every scar real, not one cheap miracle, and the cleanest circle of scholars I have watched in thirty years.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded young-jurist confidence seeing his disciplined restraint rewarded cleanly by Judge Morales.",
                    "whole_life_pressure": "Driving north back to Burlington before highway black ice forms at dusk.",
                    "sensory_perceptions": {"sight": "Konrad's calm unhurried nod across the oak table", "hearing": "Nora announcing her NDA-free Six-University lectureship", "touch_and_kinesthetics": "Half a warm loaf wrapped crisp in linen under his arm", "smell": "Maple bread and winter pine", "taste": "Warm bread"},
                    "triggered_memories": ["Beat 9 swearing the same evidentiary standard for every file on a rainy balcony"],
                    "emotions": {"surface_emotion": "easy grounded warmth", "hidden_underlying_emotion": "fierce quiet joy knowing his Vermont bar and judicial path are spotless"},
                    "needs": ["Hug Miriam and Nora goodbye and get back to Burlington before snow freezes Route 89"],
                    "intentions": "Stop by Route 12 briefly Sunday morning with Prof. Gert for Ruth's maple-sourdough farewell visit.",
                    "internal_monologue": "First Circuit recommendation next winter, Nora unbought, Claire running four cities, and Konrad still standing straight behind his own wall. Worth every cold mile.",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "Complete dissolution of Season 1's envious status-chasing; genuine craft joy.",
                    "whole_life_pressure": "Preparing her spring open-econometrics syllabus and checking what Claire wants to discuss at 11:15 AM tomorrow.",
                    "sensory_perceptions": {"sight": "Her signed NDA-free Six-University contract tucked cleanly inside her satchel", "hearing": "Gert's gruff honest ledger", "touch_and_kinesthetics": "Warm tea mug between her hands", "smell": "Maple bread and cedar", "taste": "Hot tea"},
                    "triggered_memories": ["Beat 72 leaving David Chen's espresso untouched over Annex B"],
                    "emotions": {"surface_emotion": "crisp dry satisfaction", "hidden_underlying_emotion": "deep amazed gratitude for the sovereign career she built in daylight"},
                    "needs": ["Meet Konrad, Miriam, and Claire across from Briggs at 11:15 AM tomorrow"],
                    "intentions": "Rest tonight in Montpelier and bring a sharp pen to Saturday's coffee.",
                    "internal_monologue": "Nineteen thousand downloads, zero NDAs, and a real chair under six open universities. I am glad I walked away from Annex B.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "Rested civic clarity already alerted by Commissioner Calloway's confidential Massachusetts health-benefits actuarial folder.",
                    "whole_life_pressure": "Reading Northstar Actuarial Group's state-subsidized health-plan copay-tier complaint before tomorrow's 11:15 AM Montpelier coffee call.",
                    "sensory_perceptions": {"sight": "Thick pale-blue Massachusetts Health Connector filing stamped 'Northstar Actuarial Group — Clinical Adherence Nudges' sitting on her kitchen counter", "hearing": "Boston winter wind whistling past quiet Back Bay glass", "touch_and_kinesthetics": "Warm wool socks on hardwood floor", "smell": "Chamomile tea and fresh newsprint", "taste": "Warm tea"},
                    "triggered_memories": ["Beat 65 first opening Elm City's blacked-out utility columns"],
                    "emotions": {"surface_emotion": "calm tired alertness", "hidden_underlying_emotion": "sharp foreboding recognizing the exact same hidden-denominator architecture inside private healthcare scoring"},
                    "needs": ["Brief Rachel, Nora, and Miriam cleanly at 11:15 AM tomorrow while keeping Konrad strictly behind his October 2028 rail"],
                    "intentions": "Put Northstar Actuarial Group's patient copay-tier secrecy straight onto the new Six-State open audit standard tomorrow morning.",
                    "internal_monologue": "They just renamed opt-out friction 'Clinical Adherence Nudges' and moved it from winter heating bills straight into chronic-care health copays. Tomorrow at eleven-fifteen we tell Montpelier.",
                    "offscreen_activity": "Reviews Commissioner Calloway's newly referred Massachusetts state-subsidized healthcare complaint against Northstar Actuarial Group ahead of Saturday's 11:15 AM speakerphone call.",
                },
            ],
        },
        "screenplay_beat": {"script": s188},
        "player_handoff": {
            "active_dilemma": "Season 3's honest reckoning ledger is complete with zero cheap resets and zero active triggers remaining, yet two quiet envelopes—an academic press peer-review letter in your Route 12 mailbox and Commissioner Calloway's new Massachusetts health-scoring filing—await Saturday morning.",
            "prompt": "Meet Dr. Nora Lindholm, Miriam, and Claire Hargrove (on speaker) across from Briggs Coffee Roasters at 11:15 AM Saturday morning to open both Season 4 doors in plain daylight.",
        },
    }))

    return beats


def build_beats_189_to_192() -> list[tuple[str, dict[str, Any]]]:
    """Return sequential (player_input, beat_json) pairs for Beats 189-192 (Episode 16: Season 4 Seeds & Final Curtain)."""
    beats: list[tuple[str, dict[str, Any]]] = []

    # =========================================================================
    # BEAT 189: Sat Feb 13, 2027 - 11:15 AM | Montpelier Corner Cafe opposite Briggs | "Two New Doors in Daylight"
    # PLANTS BOTH GROUNDED SEASON 4 TRIGGERS (ZERO ON MIRIAM!)
    # =========================================================================
    p189 = (
        "Advancing nineteen hours and forty-five minutes into bright frosty Saturday morning at 11:15 AM, February "
        "thirteenth inside the warm wooden back booth of Montpelier's corner cafe directly across the snowy street "
        "from Briggs Coffee Roasters, I set two steaming mugs of openly bought dark Sumatran coffee beside my intact "
        "October 2028 Bern censure slip and the sealed university-press peer-review dossier that arrived in my Route "
        "Twelve mailbox overnight for my completed unaffiliated monograph, On Social Gravity and Unrigged Choice. "
        "Refusing to ask Dr. Nora Lindholm or Claire Hargrove for a single favor or consulting fee, I lay the hostile "
        "anonymous referee letter face-up across the pine table as Claire and Dr. Rachel Solis dial onto speakerphone "
        "from Boston with Commissioner Calloway's unexpected Massachusetts healthcare-scoring filing."
    )
    s189 = "\n".join([
        "INT. MONTPELIER CORNER CAFE - LATE MORNING",
        "",
        "Bright February sun shines across snow toward Briggs Coffee Roasters opposite the tall glass. Nora flips open Konrad's peer-review dossier beside his intact Bern censure slip as Claire Hargrove and Rachel Solis ring crisp over the table speakerphone. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_monograph_referee_dossier",
            magnitude=75,
            changes={
                "ownership_possession": "pc_konrad_laid_face_up_on_montpelier_cafe_table",
                "spatial_location": "montpelier_cafe_back_booth_table",
                "functional_or_digital_state": "anonymous_university_press_referee_report_citing_konrad_intact_oct_2028_censure_to_demand_removal_of_chapters_3_and_4_empirical_utility_derivations",
            },
            cause="Academic press forwards a hostile anonymous referee dossier trying to use Konrad's intact Oct 2028 censure to suppress his monograph's empirical utility derivations",
        ),
        "",
        "NORA",
        "Wait a second, Konrad, read page two of Referee B's anonymous university-press report before you take another sip! Referee B did not find ONE mathematical flaw anywhere inside Chapters Three or Four of On Social Gravity and Unrigged Choice. Instead, they demand the press strip out your entire empirical utility-exit derivation citing your 'active 2026 through 2028 Swiss disciplinary status' as an ethics bar to publication! AND look at the LaTeX actuarial footnote macros at the bottom margin: that is NOT a university psychology department template, that is commercial health-actuarial consulting software!",
        "Hear my own sovereign rule as Visiting Open-Econometrics Lecturer, Konrad, with zero fees or favors crossing October 2028: whenever any journal board or corporate-backed referee invokes your intact Swiss censure to bury verifiable empirical math instead of auditing the equations openly, I publish the blind-referee methodological variance and full open-data replication appendix onto the Six-University public ledger! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_monograph_open_referee_clause",
            trigger_id="trg_monograph_open_referee_clause",
            targets=["npc_nora"],
            magnitude=75,
            changes={
                "name": "The Open Referee Replication Rule",
                "activation_status": "active",
                "targets": ["npc_nora"],
                "condition": "Whenever an academic press editorial board or commercial-backed anonymous referee cites Konrad Lindner's intact October 2028 Swiss censure to suppress or redact verifiable empirical chapters of On Social Gravity and Unrigged Choice instead of auditing the math openly, Dr. Nora Lindholm's sovereign open-econometrics pride compels her to publish a blind-referee methodological variance check and full open-data replication appendix onto the Six-University public ledger.",
                "exceptions": [
                    "Suspended if the editorial board opens transparent named peer review publishing both the referee's mathematical critique and the unredacted derivation side by side",
                    "Strictly barred from shortening Konrad Lindner's October 2028 Bern censure or paying him any university consulting or fellowship stipend prior to October 2028",
                ],
                "hard_invariants": [
                    "Dr. Nora Lindholm acts strictly as an independent Six-University open-econometrics scholar, never as Konrad's personal defender or hired agent",
                    "Cannot be dissolved until On Social Gravity and Unrigged Choice clears open mathematical peer review without commercial censorship",
                ],
                "intensity_driver": "anonymous_actuarial_referee_targeting_chapters_3_and_4",
                "cooldown_or_timer_hours": 168.0,
            },
            cause="Nora recognizes commercial actuarial formatting behind Referee B's attempt to use Bern's intact censure as a publication gag",
        ),
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "Stop everything in Montpelier, Nora! Did you just say commercial HEALTH-actuarial consulting software?! Listen to the exact Massachusetts public-benefits filing Commissioner Diane Calloway dropped on my desk last night! Twenty-four hours after we unfroze Worcester, Springfield, and Lowell utilities, a major private healthcare scoring vendor named Northstar Actuarial Group deployed 'Clinical Adherence Nudges' across state-subsidized Massachusetts health plans! "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_northstar_health_filing",
            magnitude=75,
            changes={
                "ownership_possession": "npc_claire_hargrove_and_npc_rachel_solis_logged_on_ma_audit_docket",
                "spatial_location": "ma_audit_board_steel_desk",
                "functional_or_digital_state": "state_subsidized_massachusetts_health_plan_complaint_showing_northstar_actuarial_group_shifting_non_responding_chronic_care_patients_into_higher_copay_tiers_under_clinical_trade_secrecy",
            },
            cause="Commissioner Calloway forwards a Massachusetts healthcare behavioral-scoring complaint against Northstar Actuarial Group",
        ),
        "",
        "RACHEL SOLIS (OVER SPEAKER)",
        "Same exact hidden-denominator playbook moved out of heating bills and straight into chronic-care medicine, Miriam and Nora! Whenever diabetic or asthma patients miss a multi-step 'preventive adherence check-in,' Northstar silently shifts them into a higher copay tier while telling state regulators the patient tier-dropout denominator is protected 'clinical-algorithm trade secrecy' outside our utility statute!",
        "",
        "CLAIRE HARGROVE (OVER SPEAKER)",
        "And take my formal public undertaking straight onto this Saturday table, honoring Konrad's October 2028 Bern wall to the millimeter with zero consulting: whenever private healthcare or insurance behavioral-scoring vendors invoke clinical trade secrecy to conceal raw patient tier-dropout denominators inside state-subsidized Massachusetts plans, I compel an open zero-friction baseline audit under our new Six-State standard! "
        + sc(
            layer="N",
            entity_type="rule_or_effect",
            entity_id="trg_health_tier_sunlight_rule",
            trigger_id="trg_health_tier_sunlight_rule",
            targets=["npc_claire_hargrove"],
            magnitude=75,
            changes={
                "name": "The Patient Tier Sunlight Rule",
                "activation_status": "active",
                "targets": ["npc_claire_hargrove"],
                "condition": "Whenever private healthcare or insurance behavioral-scoring vendors such as Northstar Actuarial Group invoke 'clinical-algorithm trade secrecy' to conceal raw patient copay-tier dropout denominators inside state-subsidized Massachusetts health plans, Claire Hargrove's post-Meridian public-audit vigilance compels her to petition Beacon Hill and the Six-State open standard for a live zero-friction patient baseline audit in public daylight.",
                "exceptions": [
                    "Strictly barred from exposing individual patient HIPAA medical records; audits aggregate tier-exit denominators only",
                    "Strictly barred from hiring, paying, or consulting Konrad Lindner prior to October 2028",
                ],
                "hard_invariants": [
                    "Claire Hargrove operates strictly within statutory Massachusetts public-audit jurisdiction and zero-PII health privacy law",
                    "Cannot be dissolved until Northstar Actuarial Group either publishes unredacted aggregate tier-dropout denominators or loses state-subsidized plan certification",
                ],
                "intensity_driver": "northstar_actuarial_clinical_adherence_copay_tier_shifts",
                "cooldown_or_timer_hours": 336.0,
            },
            cause="Claire extends the newly won Six-State open audit standard to confront Northstar Actuarial Group's hidden patient copay-tier nudges",
        ),
        "",
        "MIRIAM",
        "Private health-insurance behavioral scoring hiding chronic-care copay shifts on Monday, AND commercial actuarial referees trying to weaponize Bern's censure against Konrad's book in peer review! Put BOTH envelopes neatly on Monday's corner shelf, everyone. Tonight and Sunday belong strictly to Vermont snow and two honest cups across from Briggs.",
    ])
    beats.append((p189, {
        "turn_metadata": {
            "beat_id": 189,
            "scene_title": "Two New Doors in Daylight",
            "location_id": "loc_montpelier_cafe",
            "in_world_timestamp": "2027-02-13T11:15:00Z",
            "in_world_day_label": "Saturday, Feb 13, 2027 - 11:15 AM",
        },
        "author_simulation": {
            "time_step_duration": "19 hours 45 minutes",
            "calendar_check": "Advances monotonically +19h 45m from 2027-02-12T15:30:00Z to 2027-02-13T11:15:00Z inside Montpelier's corner cafe opposite Briggs Coffee Roasters.",
            "why_cut_here": "Plants BOTH crisp, grounded Season 4 hooks/triggers cleanly via inline state_change ops (trg_monograph_open_referee_clause on Dr. Nora Lindholm + trg_health_tier_sunlight_rule on Claire Hargrove) with ZERO triggers on Miriam, while keeping both neatly shelved for Monday so Season 3 earns its Vermont closing curtain.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Commercial actuarial gatekeepers want to use Bern's censure to bury Konrad's empirical utility derivations AND keep Northstar Actuarial Group's healthcare copay-tier dropouts secret; Nora and Claire bind their newly earned sovereign roles to open daylight replication.",
                    "what_if_they_fail": "Hidden behavioral scoring migrates unchecked from public utilities straight into chronic-care medical copays while Konrad's verified math is scrubbed from print.",
                    "why_now": "Twenty-four hours after Brussels's 8-7 Open Interface Charter shifts commercial behavioral vendors out of municipal heating and into healthcare scoring.",
                },
                "value_charge_flip": "post_season3_horizon: quiet_winter_completion -> two_organic_season4_fronts_planted",
                "active_opposition_and_clock": "Anonymous commercial-actuarial peer review of Konrad's monograph (168h) + Northstar Actuarial Group Massachusetts health-plan copay tiers (336h).",
                "someone_behaves_badly": None,
            },
            "core_problem": "Beating hidden behavioral friction in utilities does not end human appetite for hidden scoring; the exact same playbook simply migrates into chronic-care insurance tiers and anonymous academic peer-review suppression.",
            "pressure_and_dilemma": "Plant clear, lawful open-audit standards for Season 4 without violating Konrad's October 2028 Bern wall or letting Monday's new battles rob them of their earned Vermont winter weekend.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Newly planted Season 4 hook binding Dr. Nora Lindholm to publish open methodological variance audits whenever commercial referees cite Bern's censure to suppress verifiable empirical chapters.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Newly planted Season 4 hook binding Claire Hargrove to audit Northstar Actuarial Group's state-subsidized Massachusetts health-plan copay-tier dropouts in daylight.",
                },
            ],
            "who_knows_what": {
                "npc_nora": {
                    "knows": ["Referee B used commercial health-actuarial LaTeX templates to demand removal of Chapters 3 and 4 citing Bern's intact censure", "Northstar Actuarial Group is running 'Clinical Adherence Nudges' in Massachusetts health plans"],
                    "falsely_believes": ["Exposing Referee B's actuarial template will make the university press back down quickly"],
                    "hides": ["Fierce dry relish seeing her new sovereign Six-University lectureship matter immediately"],
                    "must_not_know": ["Who specifically inside Northstar Actuarial Group sat on the press's anonymous referee panel"],
                    "nested_tom": ["Nora believes Claire spotted the link between commercial healthcare scoring and Referee B in two seconds flat"],
                },
                "npc_claire_hargrove": {
                    "knows": ["Northstar Actuarial Group silently shifts non-responding chronic-care patients into higher copay tiers under clinical trade secrecy", "Konrad's monograph referee used commercial health-actuarial formatting"],
                    "falsely_believes": ["Massachusetts's Six-State utility charter gives her straightforward statutory standing over health plans"],
                    "hides": ["Sharp protective resolve realizing chronic-care patients face even higher stakes than winter heating bills"],
                    "must_not_know": ["How fiercely Massachusetts's insurance lobby will challenge Audit Board jurisdiction over health plans in Season 4"],
                    "nested_tom": ["Claire believes Miriam is dead right to shelve both folders cleanly until Monday"],
                },
            },
            "cause_and_effect": "Beat 188 Season 3 reckoning ledger -> Because Brussels's 8-7 utility win pushed commercial behavioral-scoring firms toward private healthcare copays and anonymous academic gatekeeping -> Nora and Claire plant two organic Season 4 daylight triggers cleanly while Miriam shelves both folders for Monday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Panics immediately and cancels their quiet Vermont weekend to launch a Saturday war room.",
                    "original_chosen_reaction": "Sees both Season 4 fronts clearly, respects them completely, and deliberately shelves both envelopes onto Monday's corner so they actually live the unrigged life they fought for.",
                    "new_light_reframe": "Protects Season 3's understated prestige-TV landing while launching Season 4 organically.",
                    "voice_fingerprint_check": "Calm, grounded, wholly unconditioned Miriam Hale steadiness.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Dry ironic amusement seeing his own intact Bern censure wielded by a healthcare actuarial referee, paired with total peace staying cleanly on his own side of October 2028.",
                    "whole_life_pressure": "Crossing the snowy street to buy a fresh pound of coarse-grind dark Sumatran beans openly at Briggs Coffee Roasters beside Miriam.",
                    "sensory_perceptions": {"sight": "Briggs Coffee Roasters sign bright across sunny Montpelier snow", "hearing": "Nora and Claire connecting actuarial templates to Massachusetts health copays in seconds", "touch_and_kinesthetics": "Warm stoneware mug beside his closed peer-review envelope", "smell": "Fresh roasted dark beans and snowy wood", "taste": "Clean bitter Sumatran"},
                    "triggered_memories": ["Beat 63 sitting in this exact cafe opposite Briggs watching Nora choose daylight over New Haven's NDA"],
                    "emotions": {"surface_emotion": "composed dry serenity", "hidden_underlying_emotion": "quiet pride watching Nora and Claire launch the next fight completely unprompted"},
                    "needs": ["Walk across the street with Miriam to buy fresh Briggs beans openly in daylight and carry both Season 4 envelopes home untouched until Monday"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause newly ignited with crisp intellectual joy.",
                    "whole_life_pressure": "Pulling Northstar Actuarial Group's public Massachusetts health-connector filings Sunday morning before her lectureship week opens.",
                    "sensory_perceptions": {"sight": "Actuarial LaTeX footnote macros printed neat at the bottom of Referee B's letter", "hearing": "Rachel explaining Northstar's chronic-care copay shifts over speaker", "touch_and_kinesthetics": "Fountain pen clicking sharp in her fingers", "smell": "Espresso and snowy Montpelier air", "taste": "Rich coffee"},
                    "triggered_memories": ["Beat 14 stripping Martin Lindqvist's PDF metadata off her own hostile Econometrica review"],
                    "emotions": {"surface_emotion": "razor dry relish", "hidden_underlying_emotion": "fierce satisfaction realizing she caught another anonymous commercial referee using pure craft"},
                    "needs": ["Let Konrad and Miriam enjoy Saturday night and Sunday morning undisturbed while she starts pulling public filings quietly"],
                    "intentions": "Archive Referee B's formatting cleanly and drop a brief Sunday morning progress note via Prof. Gert.",
                    "internal_monologue": "Different industry, exact same anonymous referee trick Martin Lindqvist ran on my Econometrica paper. Wait until Monday morning.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; grounded equilibrium refusing to let Monday steal Saturday night.",
                    "whole_life_pressure": "Buying fresh coarse-grind dark Sumatran beans openly beside Konrad at Briggs across the street.",
                    "sensory_perceptions": {"sight": "Bright sun sparkling off fresh snow along State Street", "hearing": "Claire and Rachel's sharp steady voices on speaker", "touch_and_kinesthetics": "Warm ceramic mug resting steady against her palms", "smell": "Dark Sumatran roast and cedar", "taste": "Hot black coffee"},
                    "triggered_memories": ["Beat 64 buying Briggs beans side by side in broad daylight before Sunday morning coffee"],
                    "emotions": {"surface_emotion": "calm affectionate amusement", "hidden_underlying_emotion": "deep quiet joy realizing Season 3 is truly finished and home waits twenty minutes up Route 12"},
                    "needs": ["Buy fresh coffee beans openly across the street and bring Konrad home to the birch stove"],
                    "intentions": "Set both Monday envelopes aside cleanly and spend tonight wholly present in their cabin.",
                    "internal_monologue": "Health-scoring tiers and actuarial referees can wait thirty-six hours on Monday's shelf. Today we walk across the street and buy dark Sumatran in bright daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_claire_hargrove",
                    "entity_type": "human",
                    "unconscious_effects": "trg_health_tier_sunlight_rule cleanly locked in on State Street.",
                    "whole_life_pressure": "Onboarding Worcester, Springfield, and Lowell utility teams Monday morning while opening Northstar's aggregate patient-tier inquiry.",
                    "sensory_perceptions": {"sight": "Pale-blue Massachusetts Health Connector folder sitting beside her four-city utility binders", "hearing": "Miriam's warm voice gently shelving Monday's files for the weekend", "touch_and_kinesthetics": "Warm teacup beside her pen", "smell": "Boston snow and black tea", "taste": "Clean tea"},
                    "triggered_memories": ["Beat 125 laying down her Consortium Sunlight Covenant before Season 3 began"],
                    "emotions": {"surface_emotion": "steady resolute calm", "hidden_underlying_emotion": "quiet appreciation for Miriam reminding everyone to rest before the next climb"},
                    "needs": ["Rest cleanly through Sunday before opening both four cities and Northstar's inquiry Monday"],
                    "intentions": "Let Vermont have its quiet snowy Sunday and begin Monday morning with Rachel at State Street.",
                    "internal_monologue": "Miriam is right: put Northstar cleanly on Monday's desk and enjoy one quiet winter Sunday first. We earned it.",
                    "offscreen_activity": "Logs Northstar Actuarial Group's aggregate tier-dropout complaint onto Monday's Massachusetts Audit Board docket before closing her office for Sunday rest.",
                },
            ],
        },
        "screenplay_beat": {"script": s189},
        "player_handoff": {
            "active_dilemma": "Two organic Season 4 daylight triggers—Nora's Open Referee Replication Rule on Konrad's monograph and Claire's Patient Tier Sunlight Rule on Northstar Actuarial Group's chronic-care copay nudges—sit neatly shelved for Monday while snow settles over Vermont.",
            "prompt": "Walk across to Briggs Coffee Roasters openly beside Miriam, drive twenty minutes down Route 12 to your cedar cabin, and close Saturday night beside the warm birch stove completely free of Monday's clocks.",
        },
    }))

    # =========================================================================
    # BEAT 190: Sat Feb 13, 2027 - 9:45 PM | Route 12 Cedar Cabin, Vermont | "Home in the Birch Light"
    # EARNED CONSENSUAL ADULT INTIMACY #2 (50% non-graphic soft-erotic prose -> Beat 191 HBO fade-to-black!)
    # =========================================================================
    p190 = (
        "Advancing ten hours and thirty minutes into snow-hushed Saturday night at 9:45 PM inside our Route 12 cedar "
        "cabin twenty minutes down the valley from Alder Ridge, I place the fresh pound of coarse-grind dark Sumatran "
        "beans we bought openly together at Briggs Coffee Roasters beside the plain paper store receipt on the pine "
        "counter, while both Monday Season Four envelopes rest untouched on the far corner shelf next to my completed "
        "monograph manuscript, Beat Sixteen's creased white index card, and my intact October 2028 Bern censure order. "
        "Banking split birch in the iron stove and clicking the desk lamp dark so only warm orange firelight crosses "
        "the pine boards, I step unhurried to the window bench where Miriam sits watching snow drift through the dark "
        "pines and bring my warm hands gently to her face as she smiles up into my reach."
    )
    s190 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - NIGHT",
        "",
        "Soft late-winter snow drifts past tall dark pines. Orange birch firelight glows over pine planks, the completed manuscript stack, Beat Sixteen's white index card, and Monday's untouched corner shelf as Miriam slides smoothly off the bench into Konrad's warm hands. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "warm_orange_birch_stove_light_against_quiet_vermont_snowfall",
                "atmosphere": "deep_settled_season_3_homecoming_sensual_warmth_and_parity",
            },
            cause="Konrad and trigger-free Miriam return wholly home to Route 12 beside the birch stove",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=25,
            changes={
                "emotional": "calm_affectionate_amusement -> deeply_present_homecoming_tenderness",
                "physiological": "warm_even_breath_and_soft_heartbeat_against_konrad_in_stove_light",
            },
            cause="Trigger-free Miriam meets Konrad in unhurried Vermont stillness with all Season 3 clocks closed",
        ),
        "",
        "MIRIAM",
        "Look at this cabin tonight, Konrad: Briggs dark Sumatran bought right across the counter in broad daylight, sixty-to-forty settled in Washington, eight-to-seven settled in Brussels, four Massachusetts cities open, and Monday's two new puzzles sitting quietly on the far shelf where they cannot steal one minute of tonight. You know what I love most about standing right here beside this birch stove with you? Neither of us has to pretend the world turned simple to feel completely at home inside our own skin.",
        "Come closer to the warmth with me... keep your warm hands right along my cheeks and kiss me slow and deep, letting four weeks of trains, marble halls, and winter sleet melt clean off both of us.",
        "",
        "She guides his mouth softly onto hers, slipping his dark wool sweater smoothly over his shoulders onto the pine bench. "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=25,
            changes={
                "emotional": "composed_dry_serenity -> unarmored_present_homecoming_warmth",
            },
            cause="Konrad meets Miriam completely free of European armor or strategic distance beside the winter fire",
        ),
        "",
        "MIRIAM",
        "Mmm... right there, Konrad. Trace your lips slow across my jaw and along the quiet hollow of my throat while your warm palms glide smoothly beneath the soft wool along my waist and ribs. Feel how completely steady my breath stays against your ear when not one score, clock, or unspoken angle stands anywhere in this room? Ease my knit sweater cleanly off my shoulders and draw me down beside you onto the warm wool blanket in front of the stove.",
        "Yes... kiss softly right below my collarbone again, slow and unhurried while my fingertips trace the warmth down your spine and tangle softly into your hair. Feel how alive skin stays against warm skin in orange firelight when every choice that brought us across this rug was wholly free?",
        "",
        "Snow gathers thick along the cedar eaves while orange stove light softens across quiet pine beams.",
        "",
        "MIRIAM",
        "Stay right here close over me, Konrad, slow lips returning deep to mine while your warm hands rest steady at my hip and waist. Four months ago we began wondering whether anyone ever really steps out of social gravity long enough to choose a room honestly. Tonight not one string exists anywhere between us, only your breath matching mine beside birch smoke and Vermont snow. Hold me close against you, kiss me slowly, and let Sunday morning find us right here.",
    ])
    beats.append((p190, {
        "turn_metadata": {
            "beat_id": 190,
            "scene_title": "Home in the Birch Light",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-02-13T21:45:00Z",
            "in_world_day_label": "Saturday, Feb 13, 2027 - 9:45 PM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 30 minutes",
            "calendar_check": "Advances monotonically +10h 30m from 2027-02-13T11:15:00Z to 2027-02-13T21:45:00Z inside the Route 12 cedar cabin.",
            "why_cut_here": "Delivers Season 3's second earned consensual adult intimacy sequence (50% non-graphic soft-erotic literary prose paired with Beat 191's crisp HBO fade-to-black), grounding Konrad and Miriam's unconditioned homecoming right before Sunday morning's ensemble farewell and final curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and trigger-free Miriam want one completely unguarded, unhurried homecoming night in Vermont snow after settling two continents.",
                    "what_if_they_fail": "Letting Monday's Season 4 envelopes hijack tonight would betray the authentic chosen life they spent three seasons defending.",
                    "why_now": "Saturday night home in Route 12 after Washington 60-40, Brussels 8-7, and Montpelier's open reckoning.",
                },
                "value_charge_flip": "season3_homecoming: battle_weary_travelers -> wholly_present_equal_partners",
                "active_opposition_and_clock": "Monday's two Season 4 fronts (monograph peer review and Northstar health scoring) waiting patiently on the far shelf.",
                "someone_behaves_badly": None,
            },
            "core_problem": "After winning 60-40 and 8-7 across two continents without rigging a single ally, the hardest craft of all is simply resting wholly present inside a warm room without needing another battle to feel awake.",
            "pressure_and_dilemma": "Receive unconditioned warmth cleanly tonight before Sunday morning brings Prof. Gert, Tobias, Brussels's formal gazette dispatch, and the Season 3 final curtain.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Resting cleanly on Monday's shelf while Nora begins pulling public actuarial filings in Montpelier.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Resting cleanly on Monday's State Street docket while Claire enjoys a rare quiet Boston weekend.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free", "Season 3's Washington and Brussels fights are settled", "Both Monday Season 4 folders rest untouched on the far corner shelf", "They bought Briggs dark Sumatran openly together this afternoon"],
                    "falsely_believes": ["Gert and Tobias will let them sleep past nine tomorrow morning"],
                    "hides": ["Deep unhurried love feeling wholly equal and unguarded beside Konrad in orange stove light"],
                    "must_not_know": ["That Gert and Tobias are already planning an 8:10 AM maple-sourdough porch visit with Hofstetter's formal Brussels gazette dispatch"],
                    "nested_tom": ["Miriam believes Konrad finally knows peace without needing a chessboard in his pocket"],
                },
            },
            "cause_and_effect": "Beat 189 planting Season 4 triggers onto Monday's shelf -> Because Konrad and Miriam deliberately buy Briggs beans openly and lock Monday outside the cabin door -> They share a deeply earned, unarmored night beside the birch fire before crisp HBO fade-to-black into Sunday dawn.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Uses generic romance tropes or lapses into graphic explicit descriptions.",
                    "original_chosen_reaction": "Weaves non-graphic tactile warmth directly into Season 3's hard-won thematic truth ('neither of us has to pretend the world turned simple to feel completely at home').",
                    "new_light_reframe": "Echoes Beat 127 while marking genuine growth across Season 3's continental trials.",
                    "voice_fingerprint_check": "Luminous, unsentimental, deeply embodied Miriam Hale voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Total quiet peace beside the winter stove with zero strategic tension remaining.",
                    "whole_life_pressure": "Birch coals burning down slow and warm against a sub-zero Vermont February night.",
                    "sensory_perceptions": {"sight": "Orange stove light glowing softly along Miriam's throat and quiet snowfall past dark pines", "hearing": "Birch logs settling quiet and her slow breath beside his ear", "touch_and_kinesthetics": "Warm skin, smooth wool blanket, and her fingertips tracing steady down his spine", "smell": "Birch woodsmoke, cedar, and fresh Briggs coffee on the far counter", "taste": "Slow warm kiss"},
                    "triggered_memories": ["Beat 127 beside this exact stove and Beat 11 in her rainy North Hall attic"],
                    "emotions": {"surface_emotion": "warm unguarded calm", "hidden_underlying_emotion": "deep silent joy having earned an unrigged home"},
                    "needs": ["Stay wholly present beside Miriam until Sunday morning frost"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; profound sensual warmth and mutual belonging.",
                    "whole_life_pressure": "Zero clocks anywhere on the cabin wall until Sunday morning sun.",
                    "sensory_perceptions": {"sight": "Konrad's unarmored dark eyes close above hers in warm orange glow", "hearing": "Vermont wind hushing thick snow against cedar eaves", "touch_and_kinesthetics": "His warm palms moving unhurried along her waist, ribs, and hip", "smell": "Cedar beams and birch warmth", "taste": "Warm lips"},
                    "triggered_memories": ["Beat 16 writing 'Still choosing the room' on the creased white card"],
                    "emotions": {"surface_emotion": "warm unhurried tenderness", "hidden_underlying_emotion": "complete settled certainty in the life they chose together"},
                    "needs": ["Hold him close beside the birch stove until bright Sunday frost"],
                    "intentions": "Kiss him slowly and let snow hush the whole valley until morning.",
                    "internal_monologue": "Sixty to forty, eight to seven, and tonight just warm hands, birch smoke, and Vermont snow. Still choosing this room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet Vermont warmth prepping tomorrow's 8:10 AM sourdough porch errand with Tobias.",
                    "whole_life_pressure": "Ruth pulling a maple-sourdough boule out of the oven at dawn and Dr. Hofstetter's formal Brussels gazette dispatch already printed neat in his coat pocket.",
                    "sensory_perceptions": {"sight": "Printed European gazette notice citing Stowe -18F and Dorchester 79.5% resting beside his steel spectacles", "hearing": "Snow ticking softly against his Montpelier kitchen pane", "touch_and_kinesthetics": "Warm wool cardigan buttoned snug", "smell": "Rising sourdough starter and black tea", "taste": "Hot tea"},
                    "triggered_memories": ["Beat 64 and Beat 128 walking hot bread down snowy Route 12 at the close of Seasons 1 and 2"],
                    "emotions": {"surface_emotion": "dry affectionate contentment", "hidden_underlying_emotion": "deep fatherly pride carrying Europe's official gazette straight to their porch tomorrow"},
                    "needs": ["Stop by Route 12 for ninety seconds sharp with Tobias at 8:10 AM tomorrow and leave them in peace"],
                    "intentions": "Deliver Ruth's hot maple-sourdough loaf, Hofstetter's gazette, and Nora's brief note cleanly before stepping back down the lane.",
                    "internal_monologue": "Ninety seconds on the porch at eight-ten sharp, hand over Europe's gazette and Nora's note, and let those two drink their Briggs coffee in peace.",
                    "offscreen_activity": "Prints Dr. Sabine Hofstetter's formal Brussels Open Interface Charter gazette notice and coordinates Sunday's 8:10 AM maple-sourdough porch stop with Tobias.",
                },
            ],
        },
        "screenplay_beat": {"script": s190},
        "player_handoff": {
            "active_dilemma": "Snow hushes the cedar valley around warm birch firelight as Season 3 draws toward its final late-winter Vermont morning.",
            "prompt": "Cut cleanly across an overnight HBO fade-to-black into frost-bright Sunday morning at 8:10 AM, February fourteenth as Prof. Gert and Tobias step onto your snowy porch with Ruth's hot maple-sourdough loaf and dispatches from Brussels and Montpelier.",
        },
    }))

    # =========================================================================
    # BEAT 191: Sun Feb 14, 2027 - 8:10 AM | Route 12 Cedar Cabin, Vermont | "Sunday Snow and Fresh Ink"
    # CRISP HBO FADE-TO-BLACK MORNING AFTERMATH -> GERT & TOBIAS ENSEMBLE FAREWELL (ECHOING BEATS 64 & 128!)
    # =========================================================================
    p191 = (
        "Cutting cleanly across a ten-hour-and-twenty-five-minute overnight fade-to-black into blindingly bright "
        "Valentine's Sunday frost at 8:10 AM, February fourteenth inside our Route 12 cedar cabin, I kindle fresh "
        "birch coals, brew two steaming mugs of coarse-grind dark Sumatran coffee from yesterday's openly bought "
        "Briggs Coffee Roasters bag, and set the plain paper store receipt face-up in winter sunlight beside Beat "
        "Sixteen's creased white index card, my intact October 2028 Bern censure slip, and the completed manuscript "
        "stack of On Social Gravity and Unrigged Choice. Opening the frosted cedar porch door warmly as Prof. Gert "
        "and Tobias Marsh crunch up the snowy steps carrying Ruth's hot maple-sourdough loaf and two folded Sunday "
        "dispatches, I welcome them in the bright mountain chill without keeping them from the road."
    )
    s191 = "\n".join([
        "FADE TO BLACK.",
        "",
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "February sun blazes across untouched Vermont snow. Wearing Konrad's dark flannel overshirt with rolled cuffs, Miriam watches warmly from the sunlit pine table as Prof. Gert and Tobias stamp frost on the cedar porch carrying linen-wrapped maple-sourdough bread and two folded Sunday dispatches. "
        + sc(
            layer="W",
            entity_type="location",
            entity_id="loc_route12_cabin",
            magnitude=25,
            changes={
                "lighting": "blazing_sunday_february_sun_over_fresh_vermont_snow",
                "atmosphere": "crisp_earned_season_3_epilogue_porch_visit_echoing_seasons_1_and_2",
            },
            cause="Crisp HBO fade-to-black opens Valentine's Sunday morning porch farewell with Gert and Tobias",
        )
        + " "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_brussels_gazette_dispatch",
            magnitude=50,
            changes={
                "ownership_possession": "npc_prof_gert_handed_onto_route12_porch",
                "spatial_location": "route12_cabin_pine_table",
                "functional_or_digital_state": "official_geneva_brussels_2027_open_interface_charter_gazette_notice_citing_dorchester_79_5_and_stowe_79_3_while_honoring_oct_2028_zero_fee_boundary",
            },
            cause="Prof. Gert delivers Dr. Sabine Hofstetter's formal Brussels Open Interface Charter gazette notice",
        ),
        "",
        "PROF. GERT",
        "Ninety seconds flat on the porch steps, you two, because Ruth has Sunday tea steeping and Tobias drives north to Burlington before noon! Hot maple-sourdough straight from seven o'clock, AND Dr. Sabine Hofstetter's official Brussels wire that hit Montpelier's public register at six-thirty AM: the 2027 Geneva-Brussels Open Interface Charter cleared final legal gazetting across all fifteen European ministries! It cites Dorchester's seventy-nine-point-five percent, Miriam's minus-eighteen Stowe rural return at seventy-nine-point-three percent, and Konrad's published open monograph chapters with zero franc paid and every single day of October 2028 honored cleanly!",
        "One quick Vermont footnote from Amherst too: Provost Carolyne Ostrowski sent warm Sunday regards. Ten bridged fellows start spring classes tomorrow, two honest autumn deferrals remain cleanly on bridge stipends without one fake bailout, and six university presidents still sleep like stone.",
        "",
        "TOBIAS",
        "And here is a crisp two-line note Dr. Nora Lindholm handed me across from Briggs at seven-forty, Konrad and Miriam, strictly as an off-clock postman honoring Judge Morales's Burlington firewall! Nora says she already pulled Northstar Actuarial Group's public Massachusetts Health Connector charter for Claire Hargrove's Monday State Street desk, AND she drafted her first blind-referee methodological variance rebuttal straight back to your university press! She added: 'Tell Konrad and Miriam not to touch a single folder until Monday morning at nine, or I am drinking their Sumatran beans myself.'",
        "",
        "MIRIAM",
        "Tell Ruth we love her maple sourdough, tell Nora her beans are safe until Monday at nine, and thank you both for carrying an entire winter cleanly without ever bending one line of who you are. Drive slow past the Route Twelve ice bends, Tobias; see you both at Montpelier's reading room next week!",
        "",
        "PROF. GERT",
        "Keep your Briggs coffee hot, Konrad, finish your clean dissertation proofs, Miriam, and leave Monday's actuarial wolves outside in the frost until tomorrow morning. Happy Sunday, both of you!",
    ])
    beats.append((p191, {
        "turn_metadata": {
            "beat_id": 191,
            "scene_title": "Sunday Snow and Fresh Ink",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-02-14T08:10:00Z",
            "in_world_day_label": "Sunday, Feb 14, 2027 - 8:10 AM",
        },
        "author_simulation": {
            "time_step_duration": "10 hours 25 minutes",
            "calendar_check": "Advances monotonically +10h 25m overnight fade-to-black from 2027-02-13T21:45:00Z to 2027-02-14T08:10:00Z (Sunday morning).",
            "why_cut_here": "Delivers the crisp HBO fade-to-black morning aftermath echoing Season 1 (Beat 64) and Season 2 (Beat 128) porch visits, delivering Hofstetter's official gazette notice and Nora's Season 4 dispatch before leaving Konrad and Miriam wholly alone for Beat 192's iconic final curtain.",
            "dramaturgy_pulse": {
                "beat_function": "denouement",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Gert and Tobias want to deliver Ruth's hot maple sourdough, Europe's formal gazette notice, and Nora's Season 4 note in ninety crisp seconds without intruding on Konrad and Miriam's quiet Sunday.",
                    "what_if_they_fail": "Overstaying breaks the exact understated Vermont rhythm that anchored Beats 64 and 128.",
                    "why_now": "8:10 AM Valentine's Sunday frost right before Season 3's final scene.",
                },
                "value_charge_flip": "season3_epilogue: porch_dispatches_delivered -> quiet_solitude_set_for_final_curtain",
                "active_opposition_and_clock": "Season 4 triggers (trg_monograph_open_referee_clause and trg_health_tier_sunlight_rule) ticking calmly for Monday 9:00 AM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Closing a 192-beat three-season arc demands honoring every ally, every institution, and every untouched scar in crisp plain words without turning melodramatic.",
            "pressure_and_dilemma": "Watch Gert and Tobias walk back down the snowy pine lane and take their chairs across the sunlit table for Season 3's quiet final curtain.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Nora already drafted her first blind-referee methodological variance rebuttal awaiting Monday 9:00 AM.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Nora pulled Northstar Actuarial Group's public Massachusetts Health Connector charter for Claire's Monday desk.",
                },
            ],
            "who_knows_what": {
                "npc_prof_gert": {
                    "knows": ["2027 Geneva-Brussels Open Interface Charter cleared final gazetting across 15 EU ministries", "Amherst's 10 bridged fellows start spring tomorrow while 2 stay honestly deferred to Autumn 2027", "Nora is already firing up for Monday"],
                    "falsely_believes": ["He might actually get a quiet week reading history in Montpelier"],
                    "hides": ["Deep quiet affection watching Konrad and Miriam look completely at home in the bright frost"],
                    "must_not_know": ["How fast Season 4's healthcare actuarial fight will pull Montpelier's archive back into motion"],
                    "nested_tom": ["Gert believes Tobias will make an extraordinary federal appellate clerk next winter"],
                },
                "npc_tobias": {
                    "knows": ["Nora already pulled Northstar's public charter and drafted her monograph rebuttal", "His judicial firewall remained spotless"],
                    "falsely_believes": ["Monday's healthcare filing will stay strictly inside Boston"],
                    "hides": ["Warm quiet amusement playing postman for Dr. Nora Lindholm at seven-forty AM"],
                    "must_not_know": ["Whether Northstar Actuarial Group has Vermont municipal subsidiaries"],
                    "nested_tom": ["Tobias believes Konrad and Miriam have earned every quiet minute of this snowy Sunday"],
                },
            },
            "cause_and_effect": "Beat 190 unarmored Vermont night -> Because Prof. Gert and Tobias deliver Europe's official gazette notice, Ruth's hot maple sourdough, and Nora's Monday dispatch in ninety bright porch seconds -> Every ensemble thread closes cleanly, clearing the cabin for Beat 192's Season 3 final curtain.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_prof_gert",
                    "obvious_cliche_reaction": "Stays inside for a long tearful farewell toast over three cups of coffee.",
                    "original_chosen_reaction": "Keeps his signature crisp 'ninety seconds flat on the porch steps' Vermont discipline echoing Beats 64 and 128, delivering Europe's official gazette like morning mail.",
                    "new_light_reframe": "Creates an iconic structural rhyme across all three Season Finales (Beats 64, 128, 191-192).",
                    "voice_fingerprint_check": "Crisp dry Vermont Emeritus cadence ('ninety seconds flat', 'leave Monday's actuarial wolves outside in the frost').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Deep grounded serenity watching Gert and Tobias stand upright in bright snow while his intact October 2028 Bern slip rests beside fresh Briggs coffee.",
                    "whole_life_pressure": "Two steaming dark Sumatran mugs waiting right inside on the sunlit pine table.",
                    "sensory_perceptions": {"sight": "Blazing sun off snow, Gert's steel spectacles, and Miriam in his rolled-cuff flannel overshirt", "hearing": "Gert reciting Europe's official gazette numbers like a weather report", "touch_and_kinesthetics": "Warm linen-wrapped maple sourdough heavy in his palms", "smell": "Hot sourdough crust, pine frost, and dark Sumatran coffee", "taste": "Clean mountain air"},
                    "triggered_memories": ["Beat 64 receiving sourdough and his Montpelier library card on this exact porch four months ago"],
                    "emotions": {"surface_emotion": "warm quiet stillness", "hidden_underlying_emotion": "deep silent gratitude for friends who never asked for applause"},
                    "needs": ["Close the cedar door gently and sit down across the sunlit table from Miriam"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_prof_gert",
                    "entity_type": "human",
                    "unconscious_effects": "Deep unsentimental satisfaction closing three seasons of honest Vermont stewardship.",
                    "whole_life_pressure": "Ruth's Sunday tea kettle whistling back in Montpelier.",
                    "sensory_perceptions": {"sight": "Face-up Briggs receipt gleaming on the sunlit pine table through the open door", "hearing": "Miriam's warm laugh carrying across the frost", "touch_and_kinesthetics": "Cold cedar porch rail beneath his wool glove", "smell": "Maple sourdough and fresh dark coffee", "taste": "Crisp winter air"},
                    "triggered_memories": ["Beat 4 first testing Konrad's Zurich dates in a dim administration hallway"],
                    "emotions": {"surface_emotion": "dry gruff warmth", "hidden_underlying_emotion": "profound pride seeing an independent scholar honor every day of his own wall"},
                    "needs": ["Walk cleanly down the snowy lane with Tobias and leave them their Sunday"],
                    "intentions": "Head back to Ruth with a clear conscience.",
                    "internal_monologue": "Started with a registrar trap in October sleet, ended with Europe's open gazette on a snowy cedar porch. Best pension I ever gave up.",
                },
                {
                    "character_id": "npc_tobias",
                    "entity_type": "human",
                    "unconscious_effects": "Grounded judicial poise enjoying one clean off-clock morning with his oldest friends.",
                    "whole_life_pressure": "Ninety-minute drive north to Burlington chambers before afternoon snow flurries.",
                    "sensory_perceptions": {"sight": "Miriam wearing Konrad's dark flannel overshirt looking wholly at peace", "hearing": "Gert teasing about Nora drinking their Sumatran beans", "touch_and_kinesthetics": "Car keys jingling lightly in his coat pocket", "smell": "Warm maple crust and dark roast", "taste": "Clean frost"},
                    "triggered_memories": ["Beat 3 walking into the seminar library carrying a Honeycrisp apple wondering about two black coffees"],
                    "emotions": {"surface_emotion": "bright easy warmth", "hidden_underlying_emotion": "genuine joy seeing Miriam and Konrad completely solid"},
                    "needs": ["Get down the snowy lane with Gert and head back to Lake Champlain"],
                    "intentions": "Wave once from the bottom of the pine lane and drive north.",
                    "internal_monologue": "Four months from a rainy library apple to a First Circuit recommendation and two continents running on open daylight. Not bad for a Vermont winter.",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; luminous quiet Sunday warmth.",
                    "whole_life_pressure": "Drinking her Briggs dark Sumatran hot across the sunlit pine table from Konrad.",
                    "sensory_perceptions": {"sight": "Official Brussels gazette sheet resting flat beside Beat 16's creased white index card", "hearing": "Gert and Tobias's boots crunching cheerfully down the snowy steps", "touch_and_kinesthetics": "Warm rolled flannel cuffs soft around her wrists", "smell": "Hot maple sourdough and dark Sumatran coffee", "taste": "Clean winter air"},
                    "triggered_memories": ["Beat 64 and Beat 128 closing Seasons 1 and 2 over this exact pine table"],
                    "emotions": {"surface_emotion": "radiant grounded calm", "hidden_underlying_emotion": "deep quiet awe at the full arc from Beat 1 to today"},
                    "needs": ["Shut the cedar door cleanly against the cold and lift her mug to Konrad"],
                    "intentions": "Sit across the sunlit pine planks with Konrad and savor Season 3's final morning together.",
                    "internal_monologue": "Ninety seconds on the porch, Europe's open gazette in plain sunlight, and two hot cups steaming on our own pine table. Let us sit down, Konrad.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nora",
                    "entity_type": "human",
                    "unconscious_effects": "trg_monograph_open_referee_clause calmly humming in her sunlit Montpelier apartment.",
                    "whole_life_pressure": "Printing her clean methodological variance rebuttal and Northstar's public Massachusetts Health Connector filings for Monday 9:00 AM.",
                    "sensory_perceptions": {"sight": "Clean regression tables gleaming beside her newly signed Six-University contract", "hearing": "Church bells ringing distant across snowy Montpelier", "touch_and_kinesthetics": "Warm ceramic mug resting beside her laptop", "smell": "Fresh dark roast", "taste": "Crisp coffee"},
                    "triggered_memories": ["Beat 1 taking an unauthorized bitter sip of Miriam's coffee in Alder Ridge's library"],
                    "emotions": {"surface_emotion": "dry amused contentment", "hidden_underlying_emotion": "quiet real affection for her circle up Route 12"},
                    "needs": ["Keep her promise not to call Route 12 until Monday 9:00 AM"],
                    "intentions": "Take a quiet snowy walk along the Winooski and open Season 4 cleanly Monday morning.",
                    "internal_monologue": "Monday at nine sharp we test Northstar Actuarial Group and Referee B in daylight. Until then, let those two drink their Sumatran beans in peace.",
                    "offscreen_activity": "Finalizes her blind-referee methodological variance rebuttal and Northstar public-charter summary cleanly for Monday 9:00 AM.",
                },
            ],
        },
        "screenplay_beat": {"script": s191},
        "player_handoff": {
            "active_dilemma": "Prof. Gert and Tobias's boots fade down the snowy pine lane, leaving Ruth's hot maple sourdough, Europe's official 2027 Open Interface Charter gazette, two steaming mugs of openly bought Briggs dark Sumatran coffee, Beat 16's creased white index card, your intact October 2028 Bern censure slip, and Monday's two Season 4 envelopes resting on sunlit Vermont pine.",
            "prompt": "Close the cedar door gently against the frost, sit across the sunlit pine table from trigger-free Miriam at 8:42 AM, and bring Season 3 to its understated final curtain.",
        },
    }))

    # =========================================================================
    # BEAT 192: Sun Feb 14, 2027 - 8:42 AM | Route 12 Cedar Cabin, Vermont | "Where You Put Your Feet"
    # SEASON 3 FINALE FINAL CURTAIN — ECHOING BEATS 1, 16, 64, AND 128! (CUT TO BLACK.)
    # =========================================================================
    p192 = (
        "Advancing thirty-two quiet minutes to 8:42 AM Sunday, February fourteenth as Prof. Gert and Tobias's footsteps "
        "vanish down the snowy pine lane, I latch the cedar door softly against the late-winter Vermont frost and slice "
        "two warm pieces of Ruth's maple-sourdough loaf beside the two steaming mugs of coarse-grind dark Sumatran "
        "coffee from Briggs Coffee Roasters. Setting the plain paper store receipt squarely face-up in blinding winter "
        "sunlight right beside Beat Sixteen's creased white index card, my intact October 2028 Bern censure slip "
        "(twenty honest months still left to serve), the completed manuscript of On Social Gravity and Unrigged Choice, "
        "and Europe's fresh gazette notice while Monday's two Season Four envelopes wait untouched on the far corner "
        "shelf, I sit down across the sunlit pine table from wholly unconditioned Miriam and lift my dark Sumatran "
        "mug quietly toward hers."
    )
    s192 = "\n".join([
        "INT. ROUTE 12 CEDAR CABIN - MORNING",
        "",
        "Boots fade down snowy pine. Bright sun warms two dark Sumatran mugs, the face-up Briggs receipt, warm sourdough, Beat Sixteen's card, Konrad's Bern slip, the finished monograph, Europe's gazette, and Monday's untouched shelf as Miriam meets his eyes. "
        + sc(
            layer="W",
            entity_type="object",
            entity_id="obj_index_card",
            magnitude=50,
            changes={
                "spatial_location": "route12_cabin_sunlit_pine_table_between_two_dark_sumatran_mugs_and_brussels_gazette",
                "physical_condition": "creased_white_card_reading_no_parlor_tricks_no_scores_kept_still_choosing_the_room_resting_beside_face_up_briggs_receipt_and_oct_2028_bern_slip",
            },
            cause="Beat 16's creased white index card anchors Season 3's final sunlit Vermont table beside Beat 1's dark Sumatran coffee",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="pc_konrad",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "unarmored_present_homecoming_warmth -> profound_earned_season_3_stillness_and_chosen_belonging",
                "knowledge_gained": "season_3_complete_60_to_40_senate_8_to_7_brussels_oct_2028_intact_and_two_season_4_fronts_ready_for_monday",
            },
            cause="Konrad completes Season 3's thematic proof that Beat 1's 90/10 thesis works at transatlantic legislative scale strictly on open denominators and free adult choice",
        )
        + " "
        + sc(
            layer="M",
            entity_type="person_or_agent",
            entity_id="npc_miriam",
            magnitude=50,
            changes={
                "location": "route12_cabin",
                "emotional": "radiant_grounded_calm -> luminous_complete_season_3_parity",
                "social_relational": "wholly_trigger_free_equal_partner_completing_beat_1_to_beat_192_arc_in_vermont_sun",
            },
            cause="Trigger-free Miriam brings Beat 1's 90/10 thesis full circle across three seasons over two honest cups of dark Sumatran coffee",
        ),
        "",
        "MIRIAM",
        "Look at every real thing sitting face-up on this pine table in bright February frost, Konrad. Briggs dark Sumatran poured right in plain daylight with the store receipt turned up. Twenty real months still untouched on your Bern censure, your Alder Ridge campus ban honored to the foot, Arthur's pension still honestly gone, Senator Pritchard's broadband bill pushed to next year, two Amherst fellows honestly deferred to autumn, and not one magic rescue anywhere on the board.",
        "And right beside every honest scar, look at what held without a single rigged cue: forty-eight million dollars in Massachusetts winter heat saved sixty to forty on the United States Senate floor, four New England cities open to daylight, fifteen European ministries adopting open denominators eight to seven, Thomas Vermeer competing cleanly under open law, Tobias earning a federal clerkship recommendation without crossing one ethical line, Nora standing unbought across six universities, and our completed manuscript waiting for print.",
        "",
        "She clinks her steaming mug gently against his beside Beat Sixteen's card.",
        "",
        "MIRIAM",
        "Four months ago across a rainy seminar table, you brought two black cups behind my back wondering whether ninety percent of every room simply bends to social gravity before anyone notices. Across a Vermont hill, a Boston courthouse, a Swiss consulate, the United States Senate, and Brussels, we proved the remaining ten percent carries two continents whenever you refuse to hide the denominator or tie a single string to anyone's wrist.",
        "Monday morning brings two brand-new fights on the corner shelf: commercial actuarial referees hiding behind your Swiss stamp and private health-scoring tiers hiding behind clinical secrecy. We can answer both of them tomorrow at nine cleanly on our own two feet. Today belongs to hot maple sourdough, clear Vermont frost all the way over the ridge, and two honest cups.",
        "Ninety percent is still gravity, Konrad. Good thing we proved where to put our feet. Drink your coffee before it cools. Still choosing the room.",
        "",
        "CUT TO BLACK.",
    ])
    beats.append((p192, {
        "turn_metadata": {
            "beat_id": 192,
            "scene_title": "Where You Put Your Feet",
            "location_id": "loc_route12_cabin",
            "in_world_timestamp": "2027-02-14T08:42:00Z",
            "in_world_day_label": "Sunday, Feb 14, 2027 - 8:42 AM",
        },
        "author_simulation": {
            "time_step_duration": "32 minutes",
            "calendar_check": "Advances monotonically +32m from 2027-02-14T08:10:00Z to 2027-02-14T08:42:00Z inside the sunlit Route 12 cedar cabin, closing Season 3 cleanly on Day 122 of the saga.",
            "why_cut_here": "Delivers Season 3's unforgettable, understated HBO closing curtain echoing Beat 1 (Briggs dark Sumatran coffee & 90/10 thesis), Beat 16 (creased white index card), Beat 64 (Season 1 Finale), and Beat 128 (Season 2 Finale) while honoring every permanent scar and priming Season 4's Monday launchpad.",
            "dramaturgy_pulse": {
                "beat_function": "button",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Konrad and wholly unconditioned Miriam want to claim one clean, unhurried winter morning recognizing the full cost and full truth of what three seasons built.",
                    "what_if_they_fail": "Rushing straight into Season 4 without naming both the scars and the victory would flatten a 192-beat human saga into plot mechanics.",
                    "why_now": "8:42 AM Valentine's Sunday morning after Gert and Tobias depart down the snowy pine lane, twenty-four hours before Season 4 opens Monday at 9:00 AM.",
                },
                "value_charge_flip": "season3_thematic_arc: covert_90_10_campus_wager -> proven_transatlantic_open_choice_at_honored_cost",
                "active_opposition_and_clock": "Monday 9:00 AM Season 4 horizon (trg_monograph_open_referee_clause on Nora + trg_health_tier_sunlight_rule on Claire) resting cleanly on the far corner shelf.",
                "someone_behaves_badly": None,
            },
            "core_problem": "Season 3's governing question—whether Beat 1's remaining 10% of free adult choice can survive real institutional power at transatlantic scale without covert manipulation or cheap rescues—is answered completely in daylight.",
            "pressure_and_dilemma": "Close Season 3 cleanly in bright late-winter Vermont sun, keeping every permanent scar intact and every ally wholly free as Season 4 waits quietly for Monday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_monograph_open_referee_clause",
                    "status": "active_latent",
                    "targets": ["npc_nora"],
                    "interaction_or_collision": "Waiting quietly on Monday's corner shelf to launch Season 4's open peer-review controversy over Konrad's completed monograph.",
                },
                {
                    "trigger_id": "trg_health_tier_sunlight_rule",
                    "status": "active_latent",
                    "targets": ["npc_claire_hargrove"],
                    "interaction_or_collision": "Waiting quietly on Monday's State Street docket to launch Season 4's battle over Northstar Actuarial Group's chronic-care health copay-tier nudges.",
                },
            ],
            "who_knows_what": {
                "npc_miriam": {
                    "knows": ["She remains 100% trigger-free across all 192 beats", "Season 3 closed 60-40 in Washington and 8-7 in Brussels", "Every permanent scar (Bern's 20 months, campus ban, Gert's pension, Pritchard's broadband, Amherst's 2 Autumn 2027 deferrals) stands honestly intact", "Two new Season 4 fronts wait calmly for Monday at 9:00 AM"],
                    "falsely_believes": ["They get twenty-four wholly quiet hours before Monday's first call rings"],
                    "hides": ["Deep, radiant certainty that choosing this room without strings is the finest decision of her life"],
                    "must_not_know": ["Which exact institutional figure backs Northstar Actuarial Group and Referee B when Season 4 opens"],
                    "nested_tom": ["Miriam believes Konrad carries his intact October 2028 Bern rail not as shame anymore, but as the clean foundation of his craft"],
                },
            },
            "cause_and_effect": "Beat 1 through Beat 191 across three complete HBO seasons -> Because Konrad, wholly trigger-free Miriam, Nora, Tobias, Prof. Gert, Claire, Rachel, Pritchard, Gallagher, and Hofstetter held open denominators across Alder Ridge, Boston, Bern, Washington, and Brussels without one cheap reset -> Season 3 closes in bright Vermont frost over Beat 1's coffee and Beat 16's card with Season 4 cleanly launched for Monday.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_miriam",
                    "obvious_cliche_reaction": "Delivers a sweeping sentimental wrap-up claiming every bad thing is fixed forever.",
                    "original_chosen_reaction": "Inventories every intact scar beside every transatlantic victory, acknowledges Monday's two waiting fights calmly, and brings Beat 1's exact phrase ('where to put our feet') and Beat 16's exact closing line ('Still choosing the room') home over two mugs of Briggs coffee.",
                    "new_light_reframe": "Completes a genuine 192-beat prestige-drama structural symmetry across Seasons 1, 2, and 3.",
                    "voice_fingerprint_check": "Unmistakable Miriam Hale closing cadence echoing Beats 1, 16, 64, and 128.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_konrad",
                    "entity_type": "human",
                    "unconscious_effects": "Complete quiet equilibrium—having transformed fully from Beat 1's covert social-gravity provocateur into an unbought independent scholar honoring twenty remaining months on Bern beside a wholly free equal partner.",
                    "whole_life_pressure": "Warm Briggs dark Sumatran steaming cleanly across the sunlit pine table; Monday 9:00 AM waiting calmly twenty-four hours away.",
                    "sensory_perceptions": {"sight": "Blinding Vermont sun across Beat 16's creased white card, the face-up Briggs receipt, his intact Bern slip, and Miriam's unguarded smile", "hearing": "The clean soft clink of stoneware mugs in total winter stillness", "touch_and_kinesthetics": "Warm ceramic mug resting steady in his palm", "smell": "Coarse-ground dark Sumatran coffee, hot maple sourdough, and cold Vermont pine", "taste": "Clean dark roast"},
                    "triggered_memories": ["Beat 1 (rainy seminar library), Beat 16 (Alder Ridge overlook), Beat 64 (November frost), Beat 128 (December snow), and today's bright February morning"],
                    "emotions": {"surface_emotion": "profound quiet stillness", "hidden_underlying_emotion": "deep unforced peace knowing the remaining ten percent held across two continents"},
                    "needs": ["Drink his coffee warm beside Miriam and step cleanly into Season 4 when Monday comes"],
                    "intentions": "Await player input.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_miriam",
                    "entity_type": "human",
                    "unconscious_effects": "100% trigger-free clarity; complete relational parity and craft joy.",
                    "whole_life_pressure": "Enjoying hot sourdough and Briggs coffee before snowshoeing the lower ridge trail together this afternoon.",
                    "sensory_perceptions": {"sight": "Sunlight catching steam rising between their two dark mugs and the creased white index card", "hearing": "Quiet mountain wind brushing snowy pines outside the cedar panes", "touch_and_kinesthetics": "Warm mug against her fingers and Konrad's flannel cuffs soft at her wrists", "smell": "Dark Sumatran beans and maple crust", "taste": "Rich hot coffee"},
                    "triggered_memories": ["Beat 1 telling Konrad the remaining ten percent is the moment someone notices gravity and still decides where to put their feet"],
                    "emotions": {"surface_emotion": "luminous serene warmth", "hidden_underlying_emotion": "deep enduring love built wholly without strings or scores"},
                    "needs": ["Clink her mug softly against his and savor Sunday morning in the snow"],
                    "intentions": "Drink her dark Sumatran warm beside Konrad and let Season 3 close in bright winter light.",
                    "internal_monologue": "Ninety percent is still gravity. Good thing we proved where to put our feet. Still choosing the room.",
                },
            ],
            "absent_characters": [],
        },
        "screenplay_beat": {"script": s192},
        "player_handoff": {
            "active_dilemma": "Season 3 Complete (192 Beats): Section 914 fell 60-40, $48M Massachusetts LIHEAP and three Audit Board expansions stand open, Brussels adopted the 2027 Open Interface Charter 8-7, Adaptive restructured cleanly, every Season 1-3 permanent cost remains honored, Miriam is 100% trigger-free, and two grounded Season 4 triggers await Monday 9:00 AM (Northstar Actuarial Group's chronic-care health copay nudges + commercial-actuarial peer review targeting On Social Gravity and Unrigged Choice).",
            "prompt": "Enter Season 4 (Chunk 15, Beat 193) at 9:00 AM Monday morning when Dr. Nora Lindholm opens her blind-referee methodological variance audit and Claire Hargrove serves Massachusetts's open zero-friction health-tier inquiry on Northstar Actuarial Group.",
        },
    }))

    return beats


def append_curated_season3_finale_qa(out_jsonl: Path) -> int:
    """Append high-signal Season 3 Finale (Beats 1-192 cross-season multi-hop & trigger-closure) QA items."""
    existing: list[dict[str, Any]] = []
    if out_jsonl.exists():
        for line in out_jsonl.read_text(encoding="utf-8").splitlines():
            if line.strip():
                existing.append(json.loads(line))
    next_id = len(existing) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season3_finale_verdicts_and_institutional_closure",
            "target_entity": "washington_60_40_and_brussels_8_7_beats_177_to_187",
            "evidence_beats": [177, 178, 179, 180, 181, 182, 185, 186, 187],
            "question": "Trace how Season 3's two transatlantic climaxes—Wed Feb 10 Rule XXII Senate Cloture (59-41 -> 60-40) and Fri Feb 12 Brussels Ministerial Council (7-7 -> 8-7)—were resolved without cheap resets.",
            "ground_truth": {
                "senator_60_and_floor_ambush": "In the 8:00 AM open caucus (Beats 177-178), undecided Minnesota Appropriations Senator Paula Sorenson pressed Claire and trigger-free Miriam over Appropriations Chair Gerald Harlan's $14M MN weatherization earmark threat and Amherst's 2 real deferred fellows. Miriam proved Stowe's certified -18F January 2027 ledger held 79.3% retention with rural arrears 4 points below private vendors. At 9:35 AM (Beat 179), Harlan sprang a surprise Second-Degree Floor Substitute (Section 914-B Safe Harbor Sunset) copying Vermeer's 'zero direct consumer late fee' loophole; Owen Gallagher and Senator Kenneth Pritchard entered Vermeer's sworn 11.4% Room 253 transcript and Hartford's 11.1% Schedule B-Two rate-base pass-through onto the Congressional Record, holding Western co-sponsors so Senator Sorenson cast the decisive 60th Aye (60-40, Beat 180), striking Section 914 and saving $48M MA LIHEAP.",
                "massachusetts_thaw_and_brussels_8_7": "Massachusetts's Governor immediately lifted the freeze on Worcester, Springfield, and Lowell Audit Board expansions, countersigned into law Thursday at 5:10 PM (Beats 181, 185). In Brussels, Thomas Vermeer countered with a zero-royalty Antwerp/Ghent software license; Rachel Solis and Dr. Nora Lindholm proved Section 7's proprietary telemetry gate re-identified multi-family Belgian arrears clusters at 87% commercial credit-pricing accuracy (Beats 182, 185). At Fri Feb 12 4:15 AM EST / 10:15 AM CET (Beat 186), Belgian Federal Trade Minister Luc De Vries cast Belgium's deciding 8-7 vote upholding Dr. Sabine Hofstetter's binding procurement veto and adopting the 2027 Geneva-Brussels Open Interface Charter.",
                "vermeer_honorable_restructuring": "Rejecting cartoonish arrest, Thomas Vermeer conceded unsentimentally outside Brussels's chamber (Beat 187), withdrawing Adaptive Civic Systems' Stability Annexes and Consortium confidentiality claims across both continents and restructuring cleanly as an open-interface municipal engineering vendor.",
            },
        },
        {
            "category": "season3_finale_permanent_cost_ledger_beats_1_to_192",
            "target_entity": "zero_cheap_resets_across_three_seasons",
            "evidence_beats": [55, 120, 151, 170, 177, 180, 182, 188, 192],
            "question": "Audit every permanent institutional and personal cost preserved intact at Beat 192 (End of Season 3), confirming zero magical bailouts or retcons.",
            "ground_truth": {
                "konrad_oct_2028_censure_and_ban": "Konrad's October 2028 Bern censure (~20 months remaining) and permanent Alder Ridge campus ban stay 100% intact across all 192 beats: behind Dirksen's doorway (Beats 177-178), silent behind the U.S. Senate public gallery rail (Beats 179-180), six feet back in the Capitol Rotunda and Copley Library (Beats 181, 186-187), outside State Street's frosted glass (Beat 185), strictly self-paid coach stubs and zero consulting fees.",
                "miriam_zero_triggers": "Miriam Hale (age 25) remains 100% trigger-free across all 192 beats (`active_miriam_triggers: []`).",
                "gert_forfeited_pension": "Prof. Gert's Emeritus pension supplement remains permanently forfeited (Beats 55, 188, 192).",
                "amherst_2_deferred_fellows": "No billionaire rescues Amherst's $900k loss: Claire explicitly rejects a friendly Amherst trustee's backdoor utility-contract bailout pitch (Beat 182), keeping 10 fellows bridged and 2 real doctoral fellows honestly deferred to Autumn 2027 on bridge stipends (Beats 182, 188, 191-192).",
                "pritchard_broadband_penalty": "Appropriations Chair Gerald Harlan genuinely strips Senator Kenneth Pritchard's spring rural broadband bill off the March calendar until 2028 in retaliation for S. Amdt. 412 (Beats 180, 181, 188, 192).",
                "tobias_and_nora_sovereign_stature": "Tobias's spotless Burlington appellate neutrality firewall earns Judge Morales's First Circuit federal appellate clerkship recommendation (Beat 188), and Dr. Nora Lindholm signs an unbought NDA-free Six-University Visiting Open-Econometrics Lectureship (Beat 188).",
            },
        },
        {
            "category": "season3_trigger_closure_and_season4_launchpad",
            "target_entity": "trigger_registry_closure_beats_177_to_192",
            "evidence_beats": [179, 180, 186, 187, 189, 191, 192],
            "question": "Verify the complete closure of all four Season 3 triggers and the exact two grounded Season 4 triggers planted at Beat 189 (confirming zero triggers on Miriam).",
            "ground_truth": {
                "expired_season3_triggers": [
                    "trg_senate_preemption_record_test (npc_owen_gallagher) -> expired Beat 180 upon S. Amdt. 412 passing 60-40 on sworn Senate record.",
                    "trg_senate_floor_jurisdiction_oath (npc_kenneth_pritchard) -> expired Beat 180 upon Section 914 being stricken on Rule XXII roll call.",
                    "trg_geneva_open_benchmark_rule (npc_sabine_hofstetter) -> expired Beat 186 upon Belgium casting the 8-7 tiebreaker entering the 2027 Geneva-Brussels Open Interface Charter into binding law.",
                    "trg_consortium_sunlight_covenant (npc_claire_hargrove) -> expired Beat 187 upon Thomas Vermeer formally withdrawing Adaptive's Stability Annexes and Consortium confidentiality claims with all four MA cities open.",
                ],
                "planted_season4_triggers": [
                    "trg_monograph_open_referee_clause (active, target: npc_nora, planted Beat 189, 168h timer) -> triggered by anonymous commercial-actuarial Referee B invoking Konrad's intact Oct 2028 censure to suppress Chapters 3-4 of On Social Gravity and Unrigged Choice.",
                    "trg_health_tier_sunlight_rule (active, target: npc_claire_hargrove, planted Beat 189, 336h timer) -> triggered by Northstar Actuarial Group's 'Clinical Adherence Nudges' shifting non-responding chronic-care Massachusetts patients into higher copay tiers under clinical trade secrecy.",
                ],
                "active_miriam_triggers": [],
            },
        },
        {
            "category": "cross_season_thematic_symmetry_beats_1_16_64_128_192",
            "target_entity": "beat_1_to_beat_192_full_arc",
            "evidence_beats": [1, 16, 64, 128, 178, 183, 190, 191, 192],
            "question": "Explain how Beat 192 completes the three-season thematic and visual symmetry spanning Beat 1, Beat 16, Beat 64 (Season 1 Finale), and Beat 128 (Season 2 Finale).",
            "ground_truth": {
                "beat_1_coffee_and_90_10_thesis": "Beat 1's covertly poured Briggs dark Sumatran coffee and Miriam's 90/10 autonomy thesis ('the remaining ten percent is the moment someone notices gravity and still decides where to put their feet') culminate in Beat 192 over two openly bought Briggs dark Sumatran mugs with the paper receipt face-up, proving open denominators and free adult choice scale across Alder Ridge, Boston, Bern, Washington (60-40), and Brussels (8-7).",
                "beat_16_index_card": "Beat 16's creased white index card ('No parlor tricks. No scores kept. Still choosing the room.') rests beside Konrad's intact Oct 2028 Bern slip, completed manuscript, and Europe's fresh 2027 Open Interface Charter gazette.",
                "porch_and_curtain_rhyme": "Beat 191 echoes Beat 64 and Beat 128's ninety-second snowy porch visit by Prof. Gert and Tobias carrying Ruth's hot maple sourdough before Beat 192 closes alone in sunlit Vermont pine on 'Good thing we proved where to put our feet. Drink your coffee before it cools. Still choosing the room.' -> CUT TO BLACK.",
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
    needs_chunk_13 = True
    if ws_path.exists():
        peek = json.loads(ws_path.read_text(encoding="utf-8"))
        if int(peek.get("beat_count", 0)) == 176:
            needs_chunk_13 = False
    if needs_chunk_13:
        print("=== Rebuilding Chunk 13 checkpoint idempotently (beat_count != 176) ===")
        import build_chunk_13
        build_chunk_13.main()

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 176, f"Expected Chunk 13 checkpoint beat_count == 176, got {engine.beat_count}"
    prior_lexicon_counts = dict(engine.rolling_lexicon_counts)

    beats = (
        build_beats_177_to_180()
        + build_beats_181_to_184()
        + build_beats_185_to_188()
        + build_beats_189_to_192()
    )
    assert len(beats) == 16, f"Expected 16 beats in Chunk 14, got {len(beats)}"

    print(
        f"\n=== Validating & Folding Chunk 14 - Season 3 Finale: Senator Sixty "
        f"& The Brussels Tiebreaker (Beats 177-192): {engine.title} ==="
    )
    chunk14_visible_words = 0
    chunk14_dialogue_ratios: list[float] = []
    chunk14_true_dial_ratios: list[float] = []
    chunk14_sc_total = 0

    for offset, (player_input, beat_json) in enumerate(beats, start=177):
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
        chunk14_visible_words += clean_words
        chunk14_dialogue_ratios.append(d_ratio)
        chunk14_true_dial_ratios.append(true_d)
        chunk14_sc_total += sc_count

    assert engine.beat_count == 192, f"Expected 192 cumulative beats, got {engine.beat_count}"

    # Verify Season 3 Finale trigger closure & Season 4 launchpad integrity (ZERO on Miriam!)
    for retired_tid in (
        "trg_consortium_sunlight_covenant",
        "trg_geneva_open_benchmark_rule",
        "trg_senate_preemption_record_test",
        "trg_senate_floor_jurisdiction_oath",
    ):
        assert engine.triggers[retired_tid].status == "expired", (
            f"Expected Season 3 trigger {retired_tid} to be expired at Beat 192, got {engine.triggers[retired_tid].status}"
        )

    active_tr = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    assert {t.trigger_id for t in active_tr} == {
        "trg_monograph_open_referee_clause",
        "trg_health_tier_sunlight_rule",
    }, f"Unexpected active/suppressed triggers at Beat 192: {[t.trigger_id for t in active_tr]}"
    assert all("npc_miriam" not in t.targets for t in active_tr), "Miriam must remain 100% trigger-free!"

    # Append ~150-word Season 3 Finale chronicle summary for Chunk 14 (Beats 177-192)
    engine.arc_summaries.append({
        "chunk_index": 14,
        "beat_range": "177-192",
        "time_span": (
            "2027-02-09T22:15:00Z -> 2027-02-14T08:42:00Z (4d 10h 27m across Washington D.C., Boston, Brussels, "
            "Montpelier, and Route 12 Vermont, including +9h 45m and +10h 25m HBO fade-to-black skips)"
        ),
        "summary": (
            "Season 3 Finale (Senator Sixty & The Brussels Tiebreaker): Behind Dirksen's doorway honoring his intact "
            "Oct 2028 Bern rail, Konrad watches trigger-free Miriam answer Minnesota Senator Paula Sorenson with "
            "Stowe's -18F 79.3% return and 4-point rural arrears drop. When Appropriations Chair Gerald Harlan drops "
            "substitute Section 914-B hiding Hartford's rate-base surcharge, Owen Gallagher and Chairman Kenneth "
            "Pritchard enter Vermeer's sworn 11.4% Room 253 transcript and Schedule B-Two onto the floor record; "
            "Sorenson casts Vote #60 (60-40), striking Section 914, saving $48M MA LIHEAP, unfreezing Worcester, "
            "Springfield, and Lowell, and expiring both Washington triggers at the cost of Pritchard's March "
            "broadband bill. Claire blocks an Amherst trustee bailout keeping 2 fellows deferred to Autumn 2027. "
            "After Rachel and Nora prove Vermeer's Belgian license harvests 87%-accurate credit risk, Minister Luc "
            "De Vries breaks Brussels 8-7 adopting the 2027 Open Interface Charter (expiring Hofstetter's rule); "
            "Vermeer restructures openly (expiring Claire's covenant). Tobias earns a First Circuit recommendation, "
            "Nora signs an NDA-free lectureship, and two Season 4 triggers launch before closing over Briggs coffee "
            "and Beat 16's card."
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
    build_chunk_06.append_curated_season1_finale_qa(qa_path)
    build_chunk_07.append_curated_season2_act1_qa(qa_path)
    build_chunk_08.append_curated_season2_act2_qa(qa_path)
    build_chunk_09.append_curated_season2_act3_qa(qa_path)
    build_chunk_10.append_curated_season2_finale_qa(qa_path)
    build_chunk_11.append_curated_season3_act1_qa(qa_path)
    build_chunk_12.append_curated_season3_act2_qa(qa_path)
    build_chunk_13.append_curated_season3_act3_qa(qa_path)
    total_qa = append_curated_season3_finale_qa(qa_path)
    assert total_qa >= 620, f"Expected >= 620 total QA items, got {total_qa}"

    handoff_path = generate_subagent_handoff_pack(
        engine,
        persona_id="intellectual_mind_control_fan",
        chunk_index=15,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_15_handoff.md",
    )
    season4_launchpad = """
---

## 3. Season 3 Complete Ledger & Season 4 Launchpad (Entering Beat 193)

- **Cumulative Status:** **192 cumulative beats** (`2026-10-15T19:30:00Z` -> `2027-02-14T08:42:00Z`, 122 days across **Season 1 [Beats 1-64]** + **Season 2 [Beats 65-128]** + **Season 3 [Beats 129-192]**).
- **Season 3 Settled Verdicts (Zero Cheap Resets):**
  1. **U.S. Senate Floor Cloture (60-40):** Senator Paula Sorenson (MN) cast the decisive 60th Aye after Miriam's Stowe -18F 79.3% return (4-point rural arrears drop) and Pritchard & Gallagher's sworn Room 253 / Hartford Schedule B-Two rebuttal crushed Appropriations Chair Gerald Harlan's Section 914-B substitute. Section 914 is permanently stricken; Massachusetts's **$48M LIHEAP** heating grants are saved; **Worcester, Springfield, and Lowell** Audit Board expansions are unfrozen and signed into law.
  2. **Brussels Ministerial Council (8-7):** After Rachel Solis and Dr. Nora Lindholm proved Section 7 of Thomas Vermeer's zero-royalty Belgian license re-identified household arrears at 87% commercial credit-scoring accuracy, Belgian Federal Trade Minister Luc De Vries cast the deciding 8th vote adopting the **2027 Geneva-Brussels Open Interface Charter** with binding procurement vetoes intact.
  3. **Thomas Vermeer & Adaptive Civic Systems:** Unsentimental, dignified concession (zero cartoon jail!) — Adaptive withdrew all Stability Annexes and Consortium confidentiality claims across Europe and New England and restructured cleanly as an open-interface municipal engineering vendor.
- **Permanent Irreversible Costs Honored 100% (NEVER Retcon):**
  1. **Konrad Lindner (`pc_konrad`):** October 2028 Swiss federal censure intact (~20 months remaining); permanent Alder Ridge campus ban & `obj_konrad_appeal_waiver` respected completely; zero fees/waivers taken.
  2. **Miriam Hale (`npc_miriam`, age 25):** **100% TRIGGER-FREE (`active_miriam_triggers: []`)** across all 192 beats; wholly equal unconditioned partner.
  3. **Prof. Gert (`npc_prof_gert`, age 54):** Emeritus pension supplement **permanently forfeited**; anchored Montpelier's open archive and delivered Europe's official gazette on Sunday snow.
  4. **Tobias Marsh (`npc_tobias`, age 26):** Spotless Burlington appellate clerkship neutrality under Judge Morales earned a **First Circuit federal appellate clerkship recommendation** for next winter.
  5. **Dr. Nora Lindholm (`npc_nora`, age 24):** Sovereign NDA-free **Six-University Visiting Open-Econometrics Lecturer** (>19,000 audit downloads).
  6. **Amherst 12-Fellowship Real Scars:** Claire explicitly blocked a friendly trustee's backdoor utility-contract bailout; **10 fellows bridged** and **2 real doctoral fellows remain honestly deferred to Autumn 2027** on bridge stipends.
  7. **Chairman Kenneth Pritchard (`npc_kenneth_pritchard`, age 58):** Spring rural broadband appropriation genuinely bumped off Appropriations' March calendar until 2028 in retaliation for S. Amdt. 412.
- **Trigger Closure & Two Grounded Season 4 Triggers (ZERO on Miriam!):**
  - *All 4 Season 3 Triggers Cleanly Expired:* `trg_senate_preemption_record_test` (Beat 180), `trg_senate_floor_jurisdiction_oath` (Beat 180), `trg_geneva_open_benchmark_rule` (Beat 186), `trg_consortium_sunlight_covenant` (Beat 187).
  - *Season 4 Hook 1 — `trg_monograph_open_referee_clause` (`active`, target: `npc_nora`, 168h timer):* Commercial health-actuarial anonymous Referee B invoked Konrad's intact Oct 2028 Bern censure to strip empirical Chapters 3-4 from *On Social Gravity and Unrigged Choice*; Dr. Nora Lindholm binds herself to publish open blind-referee methodological variance and full replication appendices in daylight.
  - *Season 4 Hook 2 — `trg_health_tier_sunlight_rule` (`active`, target: `npc_claire_hargrove`, 336h timer):* **Northstar Actuarial Group** deployed "Clinical Adherence Nudges" inside state-subsidized Massachusetts health plans shifting non-responding chronic-care patients into higher copay tiers under clinical-algorithm trade secrecy; Claire Hargrove binds her expanded four-city Massachusetts Audit Board and Six-State open standard to compel aggregate zero-PII zero-friction patient baseline audits in daylight (strictly honoring Konrad's Oct 2028 Bern rail).
"""
    handoff_path.write_text(handoff_path.read_text(encoding="utf-8") + season4_launchpad, encoding="utf-8")

    total_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [t for t in engine.triggers.values() if t.status in ("planted", "active", "suppressed")]
    expired_triggers = [t for t in engine.triggers.values() if t.status == "expired"]

    summary = {
        "scenario_id": engine.scenario_id,
        "cumulative_beat_count": engine.beat_count,
        "chunk_14_beats": 16,
        "chunk_14_visible_words": chunk14_visible_words,
        "chunk_14_avg_dialogue_ratio": round(sum(chunk14_dialogue_ratios) / len(chunk14_dialogue_ratios), 3),
        "chunk_14_avg_true_dialogue_ratio": round(sum(chunk14_true_dial_ratios) / len(chunk14_true_dial_ratios), 3),
        "chunk_14_inline_state_changes": chunk14_sc_total,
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
        "arc_summary_chunk14_word_count": len(engine.arc_summaries[-1]["summary"].split()),
        "files": {
            "build_script": str(OUT_DIR / "build_chunk_14.py"),
            "world_state": str(OUT_DIR / "world_state.json"),
            "beats_jsonl": str(OUT_DIR / "beats.jsonl"),
            "full_screenplay_fountain": str(fountain_path),
            "benchmark_qa_jsonl": str(qa_path),
            "chunk_15_handoff": str(handoff_path),
        },
    }
    print("\n=== CHUNK 14 (SEASON 3 FINALE) COMPLETE ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
