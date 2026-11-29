#!/usr/bin/env python3
"""Build Chunk 9 (Beats 97-112, Season 2 Act III: The Seventy-Two-Hour Mole & The Sunday Times)
for Scenario 02: The Fourth Wall Rehearsal.

Resumes reproducibly from the verified Chunk 8 checkpoint (beat_count == 96,
running build_chunk_08.py first if needed), advances 16 sequential HBO-grade beats
(Beats 97-112) with monotonic ISO timestamps, validates every beat via validate_beat()
asserting 0 errors, 0 warnings, 350-500 visible words, and >=80% dialogue discipline,
folds all inline W/M/N state changes and conditional triggers, plants 2 intricate
Season 2 Act III triggers (trg_boardroom_watermark_audit_pact and
trg_transatlantic_arts_escrow_counteroffer), collides active triggers live, weaves
Season 1->2 distant callbacks, delivers earned consensual adult intimacy + dawn
aftermath reckoning, culminates in an irreversible 65-minute Season 2 Finale
launchpad cliffhanger at Beat 112, appends a ~140-word Chunk 9 chronicle summary to
engine.arc_summaries, and exports:
  - world_state.json (112 cumulative beats)
  - beats.jsonl (112 cumulative beats)
  - FULL_SCREENPLAY.fountain (all 112 beats, zero em-dashes)
  - benchmark_qa.jsonl (multi-hop, trigger-collision, and Season 1->2 distant-callback QA)
  - chunk_10_handoff.md (Season 2 Finale handoff pack for Beats 113-128)
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

REPO_ROOT = Path("/mnt/nvme/emobench/humaneness-long/longform-storytree")
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from rpg_pipeline.rollout_runner import (
    export_benchmark_qa,
    export_human_screenplay,
    generate_subagent_handoff_pack,
)
from rpg_pipeline.state_engine import RPGStateEngine
from rpg_pipeline.validators import validate_beat

OUT_DIR = REPO_ROOT / "rpg_rollouts/02_broadway_avant_garde_director"
CHUNK8_SCRIPT = OUT_DIR / "build_chunk_08.py"


def sc(
    layer: str,
    entity_type: str,
    entity_id: str,
    magnitude: int,
    changes: dict[str, Any],
    cause: str,
    *,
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


def ensure_chunk_08_checkpoint() -> RPGStateEngine:
    """Ensure OUT_DIR holds the exact Beat-96 Chunk 8 checkpoint before loading."""
    ws_path = OUT_DIR / "world_state.json"
    needs_rebuild = True
    if ws_path.exists():
        try:
            data = json.loads(ws_path.read_text(encoding="utf-8"))
            if int(data.get("beat_count", -1)) == 96:
                needs_rebuild = False
        except Exception:
            needs_rebuild = True

    if needs_rebuild:
        print("Rebuilding verified Chunk 8 checkpoint (Beats 1-96) first...")
        subprocess.run([sys.executable, str(CHUNK8_SCRIPT)], check=True)

    engine = RPGStateEngine.load_checkpoint(OUT_DIR)
    assert engine.beat_count == 96, f"Expected Chunk 8 checkpoint at beat_count==96, got {engine.beat_count}"
    return engine


def build_chunk_09_part_a() -> list[tuple[str, dict[str, Any]]]:
    """Beats 97-100: The 72-Hour Clean-Hands Pact, Montreal Video Parity, Sir Malcolm's Boardroom, Two Watermarks."""

    # =========================================================================
    # BEAT 97: Tue Jan 12, 2027 - 16:48:00Z (+8 minutes)
    # Royal Court Downstairs Stage. Direct payoff of Beat 96's cliffhanger.
    # Julian answers Hannah Doyle's ultimatum head-on and plants
    # trg_boardroom_watermark_audit_pact with Gareth, Tessa, Daniel, and Callum.
    # =========================================================================
    p97 = (
        "Eight minutes into the seventy-two-hour clock under Royal Court's work lamp, I leave my plain stitched "
        "notebook closed on the probate table beside the leaked Sunday Times proof and meet Hannah Doyle's eyes "
        "without flinching or bargaining for soft exits: "
        '"I accept your terms verbatim, Hannah, and I am putting them into Gareth Price\'s open ledger right now '
        "as a Seventy-Two-Hour Clean-Hands Audit Pact. Zero anonymous counter-leaks, zero tabloid trades, and zero "
        "backroom favors to save my own neck. Gareth files a formal Equity UK governance audit on Royal Court's "
        "six PM Tuesday portal download logs tonight before anyone scrubs an IP record, and Tessa sets us in front "
        "of her board chair tomorrow morning at nine-thirty. If we put the mole's name on the table cleanly by "
        "Friday at five, the full board votes in daylight on Arthur Lindholm's three hundred eighty thousand pounds; "
        "if we miss or if I touch one dirty trick, I step off Winter Quarters at five o'clock sharp so Daniel's "
        'play lives without my pride. Callum, rehearsal stays on schedule at ten-thirty tomorrow morning."'
    )
    script97 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - LATE AFTERNOON",
        "",
        "Rain beats softly against Chelsea glass overhead. Julian leaves his stitched notebook shut beside the Sunday Times proof and faces Hannah, Gareth, Tessa, Daniel, and Callum across the taped probate table.",
        "",
        "JULIAN",
        f"""I accept your terms verbatim, Hannah, and I am putting them into Gareth Price's open ledger right now as a Seventy-Two-Hour Clean-Hands Audit Pact. Zero anonymous counter-leaks, zero tabloid trades, and zero backroom favors to save my own neck. Gareth files a formal Equity UK governance audit on Royal Court's six PM Tuesday portal download logs tonight before anyone scrubs an IP record, and Tessa sets us in front of her board chair tomorrow morning at nine-thirty. If we put the mole's name on the table cleanly by Friday at five, the full board votes in daylight on Arthur Lindholm's three hundred eighty thousand pounds; if we miss or if I touch one dirty trick, I step off Winter Quarters at five o'clock sharp so Daniel's play lives without my pride. Callum, rehearsal stays on schedule at ten-thirty tomorrow morning. {sc("N", "rule_or_effect", "trg_boardroom_watermark_audit_pact", 100, {"name": "The 72-Hour Portal & Clean-Hands Audit Pact", "activation_status": "active", "condition": "Binds Julian, Hannah Doyle, Gareth Price, Tessa Byrne, and Daniel for 72 hours ending Friday Jan 15 at 5:00 PM GMT: Equity UK and Tessa audit Royal Court's encrypted Jan 5 6:00 PM trustee-portal download log strictly through formal charity-governance and union channels with zero anonymous counter-leaks or press spin; exposing the board mole with documentary proof before Friday 5:00 PM forces an on-the-record trustee quorum vote on Lindholm's £380,000 takeover, whereas failing OR breaching clean-hands protocol obligates Julian to resign from Winter Quarters at 5:00 PM sharp with zero severance.", "exceptions": ["Formal on-the-record legal statements signed by Equity UK counsel and Actors' Equity US (Greg Okafor)", "Verifiable primary-document right-of-reply submissions to Owen Pritchard at the London Sunday Times witnessed by Gareth Price and Hannah Doyle"], "hard_invariants": ["Forbids fighting Alistair Finch with anonymous smears or backroom intimidation; keeps Friday 5:00 PM as an absolute resignation guillotine if proof or clean hands fail"], "intensity_driver": "72h_clean_hands_mole_hunt_launched_on_sloane_square_floor", "cooldown_or_timer_hours": 72.0}, "Julian ratified Hannah Doyle's 72-hour ultimatum as a binding clean-hands union audit pact under Gareth Price's open ledger", trigger_id="trg_boardroom_watermark_audit_pact", targets=["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"])}""",
        "",
        "Gareth Price writes the pact swiftly onto a clean union sheet and snaps a photo of the watermarked corner code.",
        "",
        "GARETH",
        f"""Logged and timestamped at four-fifty PM, Julian. Equity UK legal counsel is already drafting a formal Data Protection preservation demand to Royal Court's IT administrator tonight. Whoever pulled Tuesday's six PM packet left a trustee credential and an IP address on that server. {sc("M", "person_or_agent", "npc_gareth", 25, {"emotional": "cold_protective_fury -> disciplined_forensic_command", "knowledge_gained": "Logged trg_boardroom_watermark_audit_pact and initiated Equity UK IT log preservation"}, "Gareth anchored the 72-hour clean-hands pact with immediate Equity UK legal preservation")}""",
        "",
        "Hannah Doyle studies Julian across the lamp for two quiet seconds, then pulls a pencil cleanly behind her ear.",
        "",
        "HANNAH",
        f"""Exceptions go in writing too, Gareth: formal union legal notices and verifiable right-of-reply proof to the Sunday Times only, never a whispered off-record tip. And if Sir Malcolm Aldridge tries stalling your audit past Wednesday noon, I come into that boardroom beside Tessa myself. {sc("M", "person_or_agent", "npc_hannah", 25, {"emotional": "fierce_respectful_alliance -> unsentimental_tactical_solidarity"}, "Hannah locked explicit clean-hands exceptions into the 72-hour audit pact")}""",
        "",
        "Tessa checks her phone calendar briskly, tapping out a crisp message to Royal Court's board secretary.",
        "",
        "TESSA",
        "Sir Malcolm hates confrontation before lunch, which makes nine-thirty sharp tomorrow morning the exact right hour. Philippa Shaw from Finance sits on his right hand; both of them will be in the room.",
        "",
        "Callum Reid picks up his dog-eared Act One script from the probate table with a dry Scottish grin.",
        "",
        "CALLUM",
        f"""Good. You lot hunt your boardroom thief at nine-thirty, and Hannah and I will be on these boards at ten-thirty sharp. Nobody is shutting down Winter Quarters while we still have ink left to test. {sc("M", "person_or_agent", "npc_callum", 25, {"emotional": "earned_collaborative_trust -> fierce_ensemble_defiance"}, "Callum refused to let boardroom politics pause Winter Quarters rehearsals")}""",
        "",
        "DANIEL",
        "My Dramatists Guild notice stays folded in my coat pocket until Friday five-oh-one. One question before you walk out into that rain, Julian: when are you telling Simone in Montreal?",
    ])

    beat97 = {
        "turn_metadata": {
            "beat_id": 97,
            "scene_title": "Seventy-Two Hours Without Spin",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-01-12T16:48:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 | 4:48 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "8 minutes",
            "calendar_check": "Advances monotonically +8m from Beat 96 (Tuesday Jan 12 16:40:00Z) on Royal Court's downstairs stage.",
            "why_cut_here": "Pays off Beat 96's Midpoint Reversal immediately by codifying Hannah's ultimatum into trg_boardroom_watermark_audit_pact, locking tomorrow's 9:30 AM boardroom collision with Sir Malcolm Aldridge and Philippa Shaw, and pivoting directly into Daniel's pointed reminder about Simone in Montreal.",
            "dramaturgy_pulse": {
                "beat_function": "hook",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to bind the 72-hour mole hunt inside formal union law without quitting today; Hannah wants zero backroom spin; Gareth wants server logs frozen tonight.",
                    "what_if_they_fail": "IT logs get quietly purged overnight or Julian loses Hannah's alliance and steps off Winter Quarters Friday at 5 PM.",
                    "why_now": "Only 72 hours remain before Friday 5:00 PM board expiration and Sunday Times print lock.",
                },
                "value_charge_flip": "agency: blindsided_crisis -> disciplined_binding_counteroffensive",
                "active_opposition_and_clock": "72-hour Friday 5:00 PM board ultimatum + Sir Malcolm Aldridge & Philippa Shaw + Lindholm's £380K Zurich guarantee.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Julian's honest Beat 90 signature has been weaponized by an unknown trustee while Lindholm holds Royal Court's £380K guarantee. SHOULD: Defending the room cannot rely on the same covert press tactics Alistair Finch uses.",
            "pressure_and_dilemma": "Binding himself to strict clean-hands rules strips away Julian's fastest dirty counter-punch while putting his Friday 5 PM resignation on paper.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Daniel explicitly reminds Julian that hiding London's crisis from Simone in Montreal would break their newly healed transatlantic parity.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "London half of the charter enters active 72-hour survival defense against Lindholm's Zurich funding squeeze.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado and Rafael continue holding St. Mark smoothly in New York while Simone shoots in Montreal.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Entry 02-B's encrypted 6 PM portal watermark becomes the legal basis for Gareth Price's union preservation demand.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah enforces her clean-hands standard directly onto the new 72-hour audit pact while Callum keeps rehearsals alive.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Kowalski's Cure Notice remains cleared at 92.8% while St. Mark carries through Simone's Jan 11-13 Montreal window.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Julian accepted her 72-hour ultimatum verbatim under trg_boardroom_watermark_audit_pact",
                        "Gareth is serving a formal Data Protection log preservation notice tonight",
                        "Tessa is booking Sir Malcolm Aldridge and Philippa Shaw for 9:30 AM tomorrow",
                    ],
                    "falsely_believes": [
                        "Sir Malcolm will cooperate quickly once he sees an Equity UK watermark was stolen",
                    ],
                    "hides": [
                        "Quiet steady pride watching Callum Reid refuse to shut down rehearsals",
                    ],
                    "must_not_know": [
                        "That Philippa Shaw holds an undeclared £45,000 retainer linked to Alistair Finch's Mayfair property trust",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian's hardest test over the next 72 hours will be resisting his old strategist instinct once Sir Malcolm stalls",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Sir Malcolm Aldridge and Finance Vice-Chair Philippa Shaw will face them tomorrow at 9:30 AM",
                        "Gareth Price is locking the IT portal access logs tonight",
                    ],
                    "falsely_believes": [
                        "Philippa Shaw is merely a cautious City accountant rather than the actual mole",
                    ],
                    "hides": [
                        "Sharp dread knowing her own chair holds legal authority over Royal Court's solvency vote",
                    ],
                    "must_not_know": [
                        "That Philippa Shaw already alerted Alistair Finch at 4:00 PM that Tessa saw the Sunday Times proof",
                    ],
                    "nested_tom": [
                        "Tessa believes confronting Sir Malcolm before lunch strips away his polished Brooks's Club deflection",
                    ],
                },
                "npc_gareth": {
                    "knows": [
                        "The 6 PM Tuesday Jan 5 watermarked portal copy carries a traceable trustee download credential",
                        "Equity UK legal counsel is locking the server log tonight",
                    ],
                    "falsely_believes": [
                        "Only a single trustee login touched Tuesday's Entry 02-B packet",
                    ],
                    "hides": [
                        "Deep respect for Julian signing his own Friday resignation clause without blinking",
                    ],
                    "must_not_know": [
                        "That two separate logins (Sir Malcolm's clerk and Philippa Shaw's Mayfair IP) accessed the file",
                    ],
                    "nested_tom": [
                        "Gareth believes Equity UK legal's formal Data Protection demand will rattle whoever leaked Entry 02-B",
                    ],
                },
            },
            "cause_and_effect": "Hannah Doyle issues her Beat 96 72-hour clean-hands ultimatum -> Because of that, Julian codifies trg_boardroom_watermark_audit_pact in Gareth's open ledger and Tessa schedules a 9:30 AM boardroom confrontation with Sir Malcolm and Philippa Shaw -> Irreversible consequence: Julian is contractually bound to unmask the mole cleanly or step off Winter Quarters Friday at 5:00 PM.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Gives a rousing speech about trusting Julian completely now.",
                    "original_chosen_reaction": "Tightens the written exceptions immediately and volunteers to walk into Sir Malcolm's boardroom if he stalls.",
                    "new_light_reframe": "Shows practical union solidarity paired with unsentimental accountability.",
                    "voice_fingerprint_check": "Crisp, grounded London rehearsal-room steel.",
                },
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Rages at Royal Court's trustees for two paragraphs.",
                    "original_chosen_reaction": "Keeps his Guild notice folded quietly and asks the one personal question Julian cannot dodge: when is he telling Simone?",
                    "new_light_reframe": "Links London's institutional crisis directly back to Julian's adult parity oath.",
                    "voice_fingerprint_check": "Dry, economical playwright clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp discipline overriding the old impulse to play covert chess in the dark.",
                    "whole_life_pressure": "Five hours behind in Montreal, Simone is wrapping outdoor snow takes unaware London is burning.",
                    "sensory_perceptions": {
                        "sight": "Gareth's black fountain ink drying fast on a fresh union sheet beside the Sunday Times proof.",
                        "hearing": "Rain steady on Sloane Square skylights and Daniel's quiet question about Simone.",
                        "touch_and_kinesthetics": "Cool wood of the probate table beneath his fingertips; stitched notebook shut beside his wrist.",
                        "smell": "Wet Chelsea wool and warm stage lamps.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 42 when placing the brass lighter in Equity custody felt terrifying until the room breathed clean."],
                    "emotions": {
                        "surface_emotion": "composed_unblinking_resolve",
                        "hidden_underlying_emotion": "sharp_awareness_that_telling_simone_straight_tonight_is_non_negotiable",
                    },
                    "needs": ["Keep clean hands through Wednesday's boardroom confrontation and tell Simone the unvarnished truth tonight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Protective loyalty toward this rehearsal room colliding with hard-earned vigilance from 2023.",
                    "whole_life_pressure": "Act Two blocking still needs two clean days before next week's preview designer run.",
                    "sensory_perceptions": {
                        "sight": "Julian keeping his notebook shut instead of drafting talking points.",
                        "hearing": "Callum refusing to let the company pause tomorrow morning.",
                        "touch_and_kinesthetics": "Cedar pencil snug behind her ear; wool cardigan warm at her elbows.",
                        "smell": "Old stage dust and rain.",
                        "taste": "Faint tea.",
                    },
                    "triggered_memories": ["Standing on this exact stage three weeks ago daring Julian to reach for his old Donmar playbook."],
                    "emotions": {
                        "surface_emotion": "unsentimental_practical_steel",
                        "hidden_underlying_emotion": "fierce_determination_to_protect_her_union_veto_from_mayfair_spin",
                    },
                    "needs": ["Keep Julian honest under pressure and expose whoever sold Entry 02-B"],
                    "intentions": "Lock the clean-hands exceptions in Gareth's book and prepare for tomorrow morning.",
                    "internal_monologue": "He put his Friday five o'clock resignation right into Gareth's ink without flinching. Fine. Now we see if he holds that line when Sir Malcolm tries to ice us out at nine-thirty.",
                },
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Trade-union pride fully aroused by a charity board leaking an official Equity UK minutes sheet.",
                    "whole_life_pressure": "Missed his six o'clock commuter train back to Surrey; needs to text his wife he is eating late.",
                    "sensory_perceptions": {
                        "sight": "Crisp macro photo of the Tuesday 6:00 PM margin watermark bright on his phone screen.",
                        "hearing": "Tessa typing rapidly to lock Sir Malcolm's morning calendar.",
                        "touch_and_kinesthetics": "Heavy fountain pen warm in his palm.",
                        "smell": "Paper ink and damp coat wool.",
                        "taste": "Plain black tea.",
                    },
                    "triggered_memories": ["Fighting a West End commercial house over altered call-sheet logs back in 2019."],
                    "emotions": {
                        "surface_emotion": "methodical_forensic_focus",
                        "hidden_underlying_emotion": "cold_indignation_at_trustee_betrayal_of_union_governance",
                    },
                    "needs": ["Serve Royal Court's IT administrator before close of business tonight"],
                    "intentions": "File Equity UK's Data Protection preservation notice before 6:00 PM.",
                    "internal_monologue": "Trustee portals keep immutable download logs for Charity Commission audits. Nobody wipes Tuesday six PM without leaving a bigger footprint than the leak itself.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_philippa",
                    "entity_type": "human",
                    "unconscious_effects": "Cool City-board pragmatism convincing herself she protected Royal Court from financial ruin.",
                    "whole_life_pressure": "Chairing a Mayfair charity dinner at 7:30 PM where two corporate patrons are expecting reassurance.",
                    "sensory_perceptions": {
                        "sight": "Tessa Byrne's abrupt 9:30 AM boardroom summons pinging across her tablet screen.",
                        "hearing": "Quiet traffic outside her Curzon Street consultancy office.",
                        "touch_and_kinesthetics": "Crisp silk blouse collar; polished mahogany desk cool under her wrist.",
                        "smell": "Fresh lilies and cold rain.",
                        "taste": "Sparkling water.",
                    },
                    "triggered_memories": ["Reviewing Royal Court's autumn cash-flow deficit with Sir Malcolm in October."],
                    "emotions": {
                        "surface_emotion": "composed_institutional_poise",
                        "hidden_underlying_emotion": "sharp_calculation_checking_how_much_tessa_actually_knows",
                    },
                    "needs": ["Keep Sir Malcolm focused strictly on £380,000 solvency tomorrow morning"],
                    "intentions": "Brief Sir Malcolm privately over breakfast at 8:15 AM before Tessa walks in.",
                    "internal_monologue": "Tessa wants a 9:30 AM boardroom ambush with Equity UK in tow. Let them talk about ethics all morning; charity trustees cannot sign off on a £380,000 hole.",
                    "offscreen_activity": "Receives Tessa's 9:30 AM Wednesday boardroom summons at her Mayfair office and schedules an 8:15 AM private solvency breakfast with Sir Malcolm Aldridge.",
                },
            ],
        },
        "screenplay_beat": {"script": script97},
        "player_handoff": {
            "active_dilemma": "trg_boardroom_watermark_audit_pact is locked in Gareth's ink and tomorrow's 9:30 AM boardroom collision with Sir Malcolm Aldridge and Philippa Shaw is set, while Daniel just asked when Julian is telling Simone in Montreal.",
            "prompt": "How does Julian honor trg_offstage_parity_vow with Simone tonight across five time zones before Wednesday morning's boardroom fight?",
        },
    }

    # =========================================================================
    # BEAT 98: Tue Jan 12, 2027 - 22:15:00Z (+5 hours 27 minutes)
    # Julian's Chelsea Rental Flat -> Video Call to Old Montreal (5:15 PM EST).
    # Direct test of trg_offstage_parity_vow: zero hero silence. Simone reveals
    # Katrin wrapped snow exteriors early and she is flying overnight tomorrow!
    # =========================================================================
    p98 = (
        "Five hours later, at 10:15 PM London time inside my quiet Chelsea rental flat, I prop my phone upright "
        "against a ceramic mug on the kitchen table and call Simone in Old Montreal the moment her exterior crew "
        "wraps at 5:15 PM Quebec time, laying both printed pages from Royal Court beside my elbow so nothing sits "
        "hidden off-camera: "
        '"I am not waiting until Friday to hand you a neat summary, Simone, because hiding a fire to keep you '
        "calm is just another version of December twenty-second. Here is the unvarnished mess in London: while I "
        "was on Forty-Fourth Street Sunday, Arthur Lindholm's Zurich trust bought Royal Court's three-hundred-"
        "eighty-thousand-pound spring guarantee, and someone on Tessa's own board leaked my Beat Ninety Entry "
        "Zero-Two-B signature straight to Alistair Finch and the London Sunday Times. I signed a seventy-two-hour "
        "clean-hands audit pact with Hannah Doyle and Gareth Price ending Friday at five; either we unmask the "
        "trustee cleanly and break Lindholm's leverage, or I step off Winter Quarters myself. I am not asking you "
        'to fix London, I just refuse to leave you in the dark across five time zones."'
    )
    script98 = "\n".join([
        "INT. JULIAN'S CHELSEA RENTAL FLAT - NIGHT",
        "",
        "10:15 PM. Rain taps softly on dark Chelsea glass. Julian props his phone beside two printed Royal Court pages on the kitchen table. On screen, Simone sits in a warm Old Montreal hotel room, winter parka tossed across a chair.",
        "",
        "JULIAN",
        f"""I am not waiting until Friday to hand you a neat summary, Simone, because hiding a fire to keep you calm is just another version of December twenty-second. Here is the unvarnished mess in London: while I was on Forty-Fourth Street Sunday, Arthur Lindholm's Zurich trust bought Royal Court's three-hundred-eighty-thousand-pound spring guarantee, and someone on Tessa's own board leaked my Beat Ninety Entry Zero-Two-B signature straight to Alistair Finch and the London Sunday Times. I signed a seventy-two-hour clean-hands audit pact with Hannah Doyle and Gareth Price ending Friday at five; either we unmask the trustee cleanly and break Lindholm's leverage, or I step off Winter Quarters myself. I am not asking you to fix London, I just refuse to leave you in the dark across five time zones. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "transatlantic_candor_zero_hero_silence"}, "Julian honored trg_offstage_parity_vow by telling Simone the full London crisis immediately without filtering or hero silence", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "",
        "Simone listens without interrupting, pulling her wool sleeves back cleanly from her wrists as a sharp, quiet flash of recognition lights her dark eyes.",
        "",
        "SIMONE (ON VIDEO)",
        f"""Arthur Lindholm really cannot stand losing a fair Sunday matinee, can he? Thank you for calling me at five-fifteen instead of rehearsing a heroic Friday phone call, Julian. Hearing you put the worst page right in front of the camera tells me our rule still breathes across an ocean. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_healed_sensual_trust -> razor_loyal_transatlantic_parity", "knowledge_gained": "Learned Lindholm's Zurich trust bought Royal Court's £380K guarantee and a board mole leaked Entry 02-B triggering a 72-hour Friday 5 PM ultimatum"}, "Simone received Julian's full unvarnished London crisis report under Offstage Parity")}""",
        "Now listen to my half of the ledger before you tell me to stay put. Today's Quebec blizzard gave Katrin Lindstrom golden snow light, so we wrapped every exterior test twenty-four hours ahead of schedule. Naomi Delgado and Rafael just texted me from St. Mark's half-hour call: Tuesday night sold ninety-four-point-one percent, and Claire already locked Naomi on the call sheet through Thursday evening so I get my contracted vocal-recovery day before Friday curtain.",
        "",
        "She lifts her phone slightly, flashing a crisp Air Canada seat confirmation straight at the lens with a wry, steady half-smile.",
        "",
        "SIMONE (ON VIDEO)",
        f"""Direct overnight Montreal to Heathrow leaves tomorrow night at nine-thirty and lands Thursday morning at eight-forty-five. I am not coming to rescue your boardroom, Julian, and I fly back Friday morning at eight-twenty-five in plenty of time for Friday night curtain on Forty-Fourth Street. I simply refuse to spend thirty free hours pacing a snowed-in Quebec hotel room when I can sit across your Chelsea kitchen table. {sc("M", "person_or_agent", "pc_julian", 25, {"knowledge_gained": "Learned Katrin wrapped Montreal exteriors early, St. Mark held 94.1% under Naomi Delgado, and Simone booked the Wed night YUL-LHR flight for 24 hours in London"}, "Julian learned Simone is flying to London Thursday morning on her contracted travel buffer while Naomi holds Broadway")}""",
        "Go win nine-thirty tomorrow morning with Gareth and Hannah, Julian. Keep your hands clean, and leave a mug out for Thursday breakfast.",
    ])

    beat98 = {
        "turn_metadata": {
            "beat_id": 98,
            "scene_title": "Five Time Zones Without Hero Silence",
            "location_id": "london_chelsea_flat",
            "in_world_timestamp": "2027-01-12T22:15:00Z",
            "in_world_day_label": "Tuesday, Jan 12, 2027 | 10:15 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 27 minutes",
            "calendar_check": "Advances monotonically +5h 27m from Beat 97 (Tuesday Jan 12 16:48:00Z -> 22:15:00Z; 5:15 PM EST in Old Montreal).",
            "why_cut_here": "Resolves trg_offstage_parity_vow's overdue timer cleanly by contrasting Julian's Beat 88 triage error with radical transparency tonight, confirms St. Mark's 94.1% Tuesday hold under Naomi Delgado, and sets up Simone's grounded, schedule-verified 24-hour Thursday arrival in London.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants to share London's brutal truth without managing Simone; Simone wants real adult presence on her own free travel-recovery day.",
                    "what_if_they_fail": "Hero-silence repeats Beat 88's patronizing fracture right when Julian needs unguarded grounding.",
                    "why_now": "Simone just wrapped Montreal exteriors early and tomorrow morning's 9:30 AM boardroom battle is 11 hours away.",
                },
                "value_charge_flip": "isolation: solitary_london_siege -> grounded_transatlantic_alliance",
                "active_opposition_and_clock": "66 hours 45 minutes left on Friday's 5:00 PM ultimatum; Sir Malcolm's 9:30 AM boardroom awaits.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Julian is isolated across an ocean under a 72-hour firing clock. SHOULD: Adult partnership shares real pressure honestly without collapsing into crisis management.",
            "pressure_and_dilemma": "Even with Simone flying in Thursday morning, Julian must survive Wednesday's boardroom and Fleet Street press gauntlet completely on his own clean hands first.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires cleanly in full parity: zero director polish, zero hero silence, mutual adult candor across five time zones.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Broadway half stays rock-solid at 94.1% while London prepares for tomorrow's boardroom fight.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado's 94.1% Tuesday performance and contracted Thursday coverage give Simone an unpressured 24-hour London window.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Leaked Entry 02-B proof lies openly on Julian's Chelsea table during the call.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Holds firm ahead of tomorrow's 9:30 AM boardroom and 10:30 AM rehearsal call.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Tuesday's 94.1% Broadway gross reinforces Week 8 solvency without discount codes.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Simone reinforces Hannah's clean-hands mandate before tomorrow morning's boardroom confrontation.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Lindholm's Zurich trust bought Royal Court's £380K spring guarantee and a board mole leaked Entry 02-B to Finch and the Sunday Times",
                        "Julian signed a 72-hour clean-hands audit pact with Hannah Doyle and Gareth Price ending Friday 5 PM",
                        "Her Montreal snow exteriors wrapped early and Naomi Delgado held St. Mark at 94.1% Tuesday night",
                    ],
                    "falsely_believes": [
                        "Unmasking the trustee mole cleanly will settle Royal Court's board before she lands Thursday morning",
                    ],
                    "hides": [
                        "Deep quiet steadiness realizing she no longer has to guard against Julian hiding bad news from her",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm is already preparing a Paragraph 7 Broadway accounting freeze against Martha's surplus",
                    ],
                    "nested_tom": [
                        "Simone believes Julian will stand straighter facing London's press knowing he does not have to perform composure for her",
                    ],
                },
            },
            "cause_and_effect": "Daniel's Beat 97 question reminds Julian of Offstage Parity -> Because of that, Julian tells Simone the full London crisis unvarnished tonight -> Irreversible consequence: Simone books tomorrow night's direct Montreal-Heathrow flight on her contracted travel buffer while Naomi holds Broadway at 94.1%.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Cries or begs Julian to quit London immediately and fly home to safety.",
                    "original_chosen_reaction": "Respects his 72-hour fight completely, verifies her own Broadway and film schedules with professional precision, and claims 24 hours in London on her own autonomous terms.",
                    "new_light_reframe": "Turns romantic partnership into genuine adult parity without undermining Naomi's Broadway run or Julian's London stakes.",
                    "voice_fingerprint_check": "Grounded, practical, wryly affectionate West Village actor clarity.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale hearing Simone respond with sharp parity rather than panic or distance.",
                    "whole_life_pressure": "Needs six hours of real sleep before 9:30 AM sharp against Sir Malcolm Aldridge.",
                    "sensory_perceptions": {
                        "sight": "Simone's warm dark eyes steady in the lit phone rectangle beside cold Chelsea rain.",
                        "hearing": "The easy, unhurried cadence of her voice over soft Quebec radiator hum.",
                        "touch_and_kinesthetics": "Warm ceramic mug resting against his left palm.",
                        "smell": "Fresh tea and damp London brick.",
                        "taste": "Bitter Earl Grey.",
                    },
                    "triggered_memories": ["The cold click of Simone ending December 22's video call when he tried to schedule her life from Chelsea."],
                    "emotions": {
                        "surface_emotion": "steady_unarmored_relief",
                        "hidden_underlying_emotion": "quiet_gratitude_knowing_she_is_coming_across_the_ocean_as_an_equal",
                    },
                    "needs": ["Hold clean hands tomorrow morning and keep Royal Court alive long enough to meet her Thursday"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective pride paired with real relief that Julian finally trusts her with ugly truths immediately.",
                    "whole_life_pressure": "Morning wardrobe wrap in Old Montreal at 9:00 AM before her 9:30 PM YUL flight; needs to check vocal hydration.",
                    "sensory_perceptions": {
                        "sight": "Julian sitting straight in a dim Chelsea kitchen with two harsh printed sheets laid openly beside his elbow.",
                        "hearing": "London rain clicking softly behind his voice.",
                        "touch_and_kinesthetics": "Heavy wool sweater sleeves pushed up; warm hotel radiator at her calves.",
                        "smell": "Snow-chilled pine coat and Quebec hotel cedar.",
                        "taste": "Hot lemon water.",
                    },
                    "triggered_memories": ["Placing the plain stitched notebook beside his passport on Grove Street before his first solo Heathrow flight."],
                    "emotions": {
                        "surface_emotion": "crisp_grounded_warmth",
                        "hidden_underlying_emotion": "quiet_hunger_to_hold_him_without_five_time_zones_in_between",
                    },
                    "needs": ["Wrap Montreal cleanly tomorrow morning and arrive in Chelsea Thursday rested and clear-eyed"],
                    "intentions": "Confirm her overnight flight calmly and let Julian get real rest before 9:30 AM.",
                    "internal_monologue": "He laid both pages right in front of the lens before asking me for a single favor. Naomi has Thursday locked at ninety-four percent. Twenty-four hours in Chelsea and back in Manhattan for Friday curtain.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_naomi",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp sovereign flow settling deeper with every Broadway curtain.",
                    "whole_life_pressure": "Half-hour call on 44th Street; knees warming up cleanly before Tuesday evening Act One.",
                    "sensory_perceptions": {
                        "sight": "94.1% attendance printout clipped neatly beside Claire's callboard.",
                        "hearing": "Orchestra patrons murmuring softly through the dressing-room intercom.",
                        "touch_and_kinesthetics": "Crisp wool coat sleeve waiting on her costume rack.",
                        "smell": "Stage makeup powder and hot tea.",
                        "taste": "Honey ginger.",
                    },
                    "triggered_memories": ["Standing on Beat 1's worn white spike tape refusing to mimic Simone's breath."],
                    "emotions": {
                        "surface_emotion": "calm_commanding_focus",
                        "hidden_underlying_emotion": "genuine_joy_giving_simone_a_clean_stress_free_week",
                    },
                    "needs": ["Deliver another airtight Tuesday performance with Rafael"],
                    "intentions": "Step onto St. Mark's stage cleanly at 8:00 PM.",
                    "internal_monologue": "Ninety-four-point-one on a freezing Tuesday night. Simone can take her Thursday recovery day without checking her phone once.",
                    "offscreen_activity": "Takes the St. Mark stage opposite Rafael for a 94.1% Tuesday night performance, keeping Broadway rock-solid while Simone prepares for London.",
                },
            ],
        },
        "screenplay_beat": {"script": script98},
        "player_handoff": {
            "active_dilemma": "Simone has booked tomorrow night's direct Montreal-Heathrow flight for Thursday morning while Naomi holds St. Mark at 94.1%, and Wednesday's 9:30 AM Royal Court boardroom collision with Sir Malcolm Aldridge and Philippa Shaw is eleven hours away.",
            "prompt": "Step into Royal Court's boardroom Wednesday at 9:30 AM alongside Tessa Byrne and Gareth Price to demand the Jan 5 6:00 PM portal download logs from Sir Malcolm Aldridge and Philippa Shaw.",
        },
    }

    # =========================================================================
    # BEAT 99: Wed Jan 13, 2027 - 09:30:00Z (+11 hours 15 minutes)
    # Royal Court Boardroom. FRICTION BEAT (someone_behaves_badly: Sir Malcolm
    # Aldridge & Philippa Shaw). Realistic British charity-board resistance vs.
    # Gareth Price's Equity UK forensic watermark hash.
    # =========================================================================
    p99 = (
        "I jump ahead eleven hours and fifteen minutes to Wednesday morning, January 13, at 9:30 AM GMT inside "
        "Royal Court's timber-paneled upstairs boardroom, sitting squarely opposite Board Chair Sir Malcolm Aldridge "
        "and Finance Vice-Chair Philippa Shaw beside Tessa Byrne and Equity UK deputy Gareth Price. When Sir "
        "Malcolm lectures Tessa crisply about charity solvency and refuses to open Tuesday's IT portal logs "
        "without a formal governance motion while Philippa smoothly proposes a dignified transition to a safe "
        "British director, I keep my hands flat on the oak table without raising my voice and put the exact "
        "institutional trap right in front of Sir Malcolm's own solicitor instincts: "
        '"Nobody in this room is asking you to ignore three hundred eighty thousand pounds, Sir Malcolm, and I '
        "did not fly to London to pick a fight with a charity board. We are asking one narrow question of basic "
        "governance: last Tuesday at six PM, Gareth Price uploaded an official Equity UK rehearsal minutes sheet "
        "into your restricted trustee portal, and within six days a watermarked photocopy landed on Alistair "
        "Finch's desk and inside the London Sunday Times. As a retired City solicitor, you know a trustee "
        "leaking confidential union records to a rival commercial producer is a direct Charity Commission breach. "
        'Authorize your IT officer to release the January fifth download log to Equity UK before noon, or explain '
        'to the Charity Commission why the board chair sealed evidence of a trustee leak."'
    )
    script99 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - MORNING",
        "",
        "Pale Chelsea winter light falls across polished oak. Sir Malcolm Aldridge folds his spectacles beside a crisp solvency folder while Philippa Shaw sits poised at his right hand opposite Tessa, Gareth, and Julian.",
        "",
        "SIR MALCOLM",
        f"""Let us dispense with theatrical indignation before ten o'clock, Tessa. I have chaired three London arts charities through austerity. Arthur Lindholm's Zurich facility legally guarantees three hundred eighty thousand pounds for our spring downstairs slate. I will not authorize an invasive fishing expedition into trustees' private IT records simply because an American director with a documented Donmar history dislikes how his own signed breach reads in print. {sc("M", "person_or_agent", "npc_sir_malcolm", 50, {"age": 67, "role": "royal_court_board_chair", "location": "royal_court_boardroom", "emotional": "paternalistic_city_certainty -> defensive_institutional_stonewall", "knowledge_gained": "Refused Tessa's initial request for Jan 5 portal logs citing £380K solvency"}, "Sir Malcolm stonewalled the portal audit behind charity-solvency authority")}""",
        "",
        "Philippa Shaw slides a neat cream memo half an inch toward Tessa without breaking her calm, corporate smile.",
        "",
        "PHILIPPA",
        f"""And nobody is questioning Julian's Broadway credentials. If he steps aside gracefully before Friday at five so a resident British director completes Winter Quarters, the Zurich guarantee clears Monday, the Sunday Times story dies on page twelve, and Sloane Square remains solvent through autumn. That is stewardship, not censorship. {sc("M", "person_or_agent", "npc_philippa", 50, {"age": 53, "role": "royal_court_finance_vice_chair", "location": "royal_court_boardroom", "emotional": "composed_institutional_poise -> silk_gloved_deflection", "knowledge_gained": "Pressed Tessa and Julian to accept a quiet British replacement director before Friday 5 PM"}, "Philippa smoothly framed Julian's removal as responsible charity stewardship")}""",
        "",
        "JULIAN",
        "Nobody in this room is asking you to ignore three hundred eighty thousand pounds, Sir Malcolm, and I did not fly to London to pick a fight with a charity board. We are asking one narrow question of basic governance: last Tuesday at six PM, Gareth Price uploaded an official Equity UK rehearsal minutes sheet into your restricted trustee portal, and within six days a watermarked photocopy landed on Alistair Finch's desk and inside the London Sunday Times. As a retired City solicitor, you know a trustee leaking confidential union records to a rival commercial producer is a direct Charity Commission breach. Authorize your IT officer to release the January fifth download log to Equity UK before noon, or explain to the Charity Commission why the board chair sealed evidence of a trustee leak.",
        "",
        "Gareth Price slides a stamped red-bordered Equity UK Data Protection preservation notice flat across the oak table right beside Sir Malcolm's folded spectacles.",
        "",
        "GARETH",
        f"""Our union legal department served your IT officer at eight-forty-five this morning, Sir Malcolm. That press proof carries an encrypted margin hash unique to Tuesday six PM downloads. Under UK Data Protection law and Charity Commission governance rules, blocking an audit of a stolen union welfare document puts every trustee at this table in personal breach. {sc("N", "rule_or_effect", "trg_royal_court_open_minutes", 50, {"activation_status": "firing", "intensity_level": "equity_uk_data_protection_notice_served_on_board_chair"}, "Gareth weaponized Equity UK legal notice to pierce Sir Malcolm's stonewall cleanly", trigger_id="trg_royal_court_open_minutes", targets=["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"])}""",
        "",
        "Sir Malcolm stares hard at the red union stamp, his aristocratic composure stiffening noticeably while Philippa's pen pauses one beat above her notepad.",
        "",
        "SIR MALCOLM",
        f"""Fine. Since Equity UK has chosen formal statutory language, I shall instruct IT to deliver the January fifth download timestamps to Tessa and Mr. Price by twelve-thirty. Understand me clearly, however: finding an indiscreet trustee changes nothing about three hundred eighty thousand pounds due Friday at five. {sc("M", "person_or_agent", "npc_sir_malcolm", 25, {"emotional": "defensive_institutional_stonewall -> stung_reluctant_compliance", "knowledge_gained": "Compelled by Equity UK statutory notice to release Jan 5 portal logs by 12:30 PM"}, "Sir Malcolm yielded the portal logs under Charity Commission legal exposure")}""",
        "",
        "TESSA",
        "Twelve-thirty in the rehearsal room, Malcolm. Let us see whose login touched a union document.",
    ])

    beat99 = {
        "turn_metadata": {
            "beat_id": 99,
            "scene_title": "Sir Malcolm's Ledger",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-01-13T09:30:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 9:30 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "11 hours 15 minutes",
            "calendar_check": "Advances monotonically +11h 15m from Beat 98 (Tuesday Jan 12 22:15:00Z -> Wednesday Jan 13 09:30:00Z).",
            "why_cut_here": "Introduces realistic, morally complex London trustees Sir Malcolm Aldridge and Philippa Shaw, forces Sir Malcolm to release the Jan 5 portal logs by 12:30 PM via formal statutory pressure without dirty tricks, and establishes the dual problem: catching the mole alone still leaves £380,000 unresolved.",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "obstacle_ladder",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Tessa, and Gareth want Sir Malcolm to release the Jan 5 IT download logs immediately; Sir Malcolm and Philippa want to bury the inquiry under £380K solvency.",
                    "what_if_they_fail": "The board stalls past Friday 5:00 PM and forces Julian out unchallenged.",
                    "why_now": "Only 55.5 hours remain until Friday 5:00 PM and the Sunday Times reporter is preparing his call.",
                },
                "value_charge_flip": "audit_access: stonewalled -> compelled_by_noon_at_solvency_cost",
                "active_opposition_and_clock": "Sir Malcolm's City-solicitor authority + Philippa Shaw's smooth cover + Friday 5:00 PM £380K deadline.",
                "someone_behaves_badly": "Sir Malcolm Aldridge condescendingly dismisses Tessa's complaint as 'theatrical indignation' and patronizes Julian as 'an American director with a documented Donmar history' while Philippa Shaw smoothly reframes a stolen union leak as 'stewardship.'",
            },
            "core_problem": "IS: Sir Malcolm treats £380K solvency as more sacred than trustee integrity while sitting right beside the mole. SHOULD: Charity governance cannot shield a trustee leaking union logs to a commercial rival.",
            "pressure_and_dilemma": "Even forcing Sir Malcolm to unlock the Jan 5 portal logs exposes Julian to the harsher reality: unmasking a trustee still leaves a £380K funding hole by Friday.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone is wrapping Montreal wardrobe ahead of tonight's Heathrow red-eye.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Lindholm's £380K Zurich guarantee is directly invoked by Sir Malcolm as legal necessity.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Broadway holds steady in New York while London battles inside the boardroom.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Encrypted open-minutes margin hash gives Equity UK legal standing to compel portal logs.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah and Callum prepare for 10:30 AM rehearsal downstairs.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "St. Mark runs clean in NYC with Cure Notice cleared.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "First formal clean-hands test succeeds: Gareth's statutory notice forces IT log disclosure by 12:30 PM.",
                },
            ],
            "who_knows_what": {
                "npc_sir_malcolm": {
                    "knows": [
                        "Equity UK served a formal statutory Data Protection preservation notice on Royal Court IT at 8:45 AM",
                        "Blocking the audit creates personal Charity Commission exposure for him and the trustees",
                        "He ordered IT to release the Jan 5 download timestamps by 12:30 PM",
                    ],
                    "falsely_believes": [
                        "A clumsy junior clerk or minor trustee made an accidental forwarding error rather than Philippa Shaw orchestrating the leak",
                    ],
                    "hides": [
                        "Genuine terror that losing Lindholm's £380K facility will force Royal Court to slash its spring downstairs staff",
                    ],
                    "must_not_know": [
                        "That Philippa Shaw is sitting right beside him hiding an undeclared £45,000 Mayfair retainer tied to Finch",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Julian and Tessa have zero realistic way to replace £380,000 in 55 hours regardless of the audit",
                    ],
                },
                "npc_philippa": {
                    "knows": [
                        "Equity UK already froze the Jan 5 portal logs at 8:45 AM before she could ask IT to rotate cache archives",
                        "Her 6:22 PM Mayfair IP download will appear alongside Sir Malcolm's clerk's 6:14 PM download at 12:30 PM",
                    ],
                    "falsely_believes": [
                        "Having two downloads on the log gives her plausible deniability until Friday's solvency vote finishes Julian off",
                    ],
                    "hides": [
                        "Sharp cold adrenaline realizing Gareth Price moved far faster than a typical arts union rep",
                    ],
                    "must_not_know": [
                        "That Daniel will recognize the photocopy's Mayfair printer micro-crop against his Season 1 watermark experience",
                    ],
                    "nested_tom": [
                        "Philippa believes Sir Malcolm will protect her quietly as long as she holds Lindholm's £380K guarantee intact",
                    ],
                },
            },
            "cause_and_effect": "Gareth serves Equity UK's Data Protection preservation notice at 8:45 AM -> Because of that, Julian corners Sir Malcolm on Charity Commission liability inside the 9:30 AM boardroom -> Irreversible consequence: Sir Malcolm reluctantly orders Jan 5 portal logs delivered by 12:30 PM while Philippa's composure cracks for a split second.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sir_malcolm",
                    "obvious_cliche_reaction": "Sneers like a corrupt villain and threatens to have security throw Julian out.",
                    "original_chosen_reaction": "Argues with icy, plausible City-solicitor stewardship and yields the IT logs strictly because statutory Charity Commission law matters to him—while reiterating £380K reality.",
                    "new_light_reframe": "Makes the institutional obstacle genuinely formidable and realistic rather than cartoonish.",
                    "voice_fingerprint_check": "Dry, measured retired-City-solicitor cadence ('dispense with theatrical indignation', 'statutory language').",
                },
                {
                    "character_id": "npc_philippa",
                    "obvious_cliche_reaction": "Sweats nervously or accidentally blurts out Alistair Finch's name.",
                    "original_chosen_reaction": "Stays ice-smooth, reframing Julian's firing as benevolent 'stewardship' while only her pen pauses for one silent beat.",
                    "new_light_reframe": "Shows a truly dangerous corporate operator who believes her own rationalization.",
                    "voice_fingerprint_check": "Polished Mayfair board-governance smoothness ('stewardship, not censorship').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Noticing that single paused millimeter of Philippa Shaw's pen the instant Gareth said 'encrypted margin hash.'",
                    "whole_life_pressure": "10:30 AM rehearsal starts downstairs in forty minutes; cannot let boardroom warfare infect Hannah and Callum's scene work.",
                    "sensory_perceptions": {
                        "sight": "Philippa Shaw's gold fountain pen pausing motionless one inch above cream stationery.",
                        "hearing": "Sir Malcolm's stiff City baritone yielding 12:30 PM access.",
                        "touch_and_kinesthetics": "Cold oak table surface under his open palms.",
                        "smell": "Beeswax polish and rain-chilled Chelsea air.",
                        "taste": "Plain black coffee.",
                    },
                    "triggered_memories": ["Watching Arthur Lindholm smile just that politely before sliding his $1.8M rider across Martha's table in Season 1 Beat 39."],
                    "emotions": {
                        "surface_emotion": "measured_surgical_calm",
                        "hidden_underlying_emotion": "electric_certainty_that_philippa_shaw_just_flinched",
                    },
                    "needs": ["Get through 10:30 AM rehearsal clean and read the 12:30 PM IT log with Gareth and Daniel"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sir_malcolm",
                    "entity_type": "human",
                    "unconscious_effects": "Lifelong reverence for proper City legal compliance overriding his distaste for Julian.",
                    "whole_life_pressure": "Cardiology checkup at 4:00 PM in Marylebone he refuses to cancel for theater drama.",
                    "sensory_perceptions": {
                        "sight": "Red Equity UK statutory notice sitting crisply beside his tortoiseshell spectacles.",
                        "hearing": "Julian using the exact Charity Commission language his own former partners at Lincoln's Inn would cite.",
                        "touch_and_kinesthetics": "Stiff wool cuff rubbing his watch bezel.",
                        "smell": "Old mahogany and paper toner.",
                        "taste": "Dry toast.",
                    },
                    "triggered_memories": ["Advising a museum board in 2016 that covering up a minor donor leak nearly cost them charity status."],
                    "emotions": {
                        "surface_emotion": "frosty_reluctant_authority",
                        "hidden_underlying_emotion": "uneasy_irritation_that_someone_on_his_board_actually_leaked_a_union_log",
                    },
                    "needs": ["Keep Charity Commission compliance spotless while preserving £380K solvency"],
                    "intentions": "Order IT to release the timestamps by 12:30 PM and watch closely who sweats.",
                    "internal_monologue": "Bloody Equity UK lawyers moving at eight-forty-five. Fine, release the logs; if one of my trustees was foolish enough to hand Alistair Finch a watermarked sheet, I want to know before the Charity Commission does.",
                },
                {
                    "character_id": "npc_philippa",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp corporate survival instinct instantly recalculating plausible deniability.",
                    "whole_life_pressure": "Three Mayfair corporate-giving clients awaiting her spring arts-patronage deck by Friday.",
                    "sensory_perceptions": {
                        "sight": "Gareth Price's calm unblinking stare moving from Sir Malcolm straight to her paused pen.",
                        "hearing": "Sir Malcolm agreeing to a 12:30 PM IT release.",
                        "touch_and_kinesthetics": "Cool brass barrel of her pen warm against her forefinger.",
                        "smell": "Beeswax polish and faint bergamot.",
                        "taste": "Mint.",
                    },
                    "triggered_memories": ["Printing Entry 02-B at 6:22 PM in her Curzon Street office convinced nobody at Royal Court ever checked portal margin hashes."],
                    "emotions": {
                        "surface_emotion": "silk_smooth_composure",
                        "hidden_underlying_emotion": "cold_urgency_to_warn_alistair_before_twelve_thirty",
                    },
                    "needs": ["Keep Sir Malcolm anchored to the £380,000 shortfall and get Owen Pritchard moving at the Sunday Times today"],
                    "intentions": "Step out calmly after the meeting and call Alistair Finch from Curzon Street.",
                    "internal_monologue": "Malcolm's clerk downloaded the same packet eight minutes before I did. That buys me forty-eight hours of fog, provided Owen Pritchard calls Tessa for comment before they connect my office.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Fleet Street skepticism refusing to swallow Alistair Finch's dossier at face value without hearing both sides.",
                    "whole_life_pressure": "Sunday Arts front-lead slot requires solid legal sign-off by Friday 6:00 PM GMT.",
                    "sensory_perceptions": {
                        "sight": "Watermarked Entry 02-B photocopy lying beside an edited 2023 Donmar excerpt on his London Bridge desk.",
                        "hearing": "Newsroom chatter and Thames rain tapping high glass.",
                        "touch_and_kinesthetics": "Plastic keyboard cool under rapid fingers.",
                        "smell": "Burnt pressroom espresso and newsprint.",
                        "taste": "Bitter coffee.",
                    },
                    "triggered_memories": ["Getting burned once in 2022 by a West End producer's selective leak that collapsed under right-of-reply."],
                    "emotions": {
                        "surface_emotion": "methodical_journalistic_skepticism",
                        "hidden_underlying_emotion": "keen_curiosity_about_why_a_brand_new_union_log_landed_in_his_inbox_so_fast",
                    },
                    "needs": ["Put Tessa Byrne, Hannah Doyle, and Julian on the record before 4:00 PM today"],
                    "intentions": "Draft a crisp right-of-reply text to Tessa Byrne for 12:45 PM.",
                    "internal_monologue": "Finch gave me Entry Zero-Two-B plus an edited slice of Hannah Doyle's 2023 Donmar memo. Too tidy. Let us see what Tessa Byrne and Julian say when I ask for comment by four o'clock.",
                    "offscreen_activity": "Reviews Alistair Finch's leaked Entry 02-B and edited 2023 Donmar excerpt at the Sunday Times Arts Desk and prepares a formal 4:00 PM right-of-reply demand to Tessa Byrne.",
                },
            ],
        },
        "screenplay_beat": {"script": script99},
        "player_handoff": {
            "active_dilemma": "Gareth's statutory notice forced Sir Malcolm to order the Jan 5 IT download logs delivered by 12:30 PM, and Philippa Shaw's pen paused for one telling beat—yet Sir Malcolm warned that £380,000 is still due Friday at 5:00 PM.",
            "prompt": "Jump ahead past morning rehearsal to 12:40 PM as Gareth Price and Daniel inspect the Jan 5 IT download metadata—and Owen Pritchard's Sunday Times right-of-reply text hits Tessa's phone.",
        },
    }

    # =========================================================================
    # BEAT 100: Wed Jan 13, 2027 - 12:40:00Z (+3 hours 10 minutes)
    # Royal Court Rehearsal Room. SEASON 1 BEAT 19 CALLBACK!
    # IT logs reveal TWO downloads (Sir Malcolm's clerk 6:14 PM & Philippa Shaw's
    # Mayfair IP 6:22 PM). Daniel spots the printer tray micro-crop echoing
    # Beat 19's yellow cut pages; Owen Pritchard texts a 4:00 PM deadline!
    # =========================================================================
    p100 = (
        "I step forward three hours and ten minutes past a blazing morning rehearsal straight to 12:40 PM GMT "
        "around the rehearsal room table as Gareth Price spreads Royal Court's stamped IT download sheet beside "
        "the leaked Sunday Times photocopy for Tessa, Hannah, Daniel, and Callum. Watching Gareth trace the exact "
        "two trustee credentials that pulled Tuesday's six PM Entry Zero-Two-B packet, Sir Malcolm's clerk at "
        "six-fourteen and Philippa Shaw's Curzon Street Mayfair IP at six-twenty-two, right as Owen Pritchard's "
        "four o'clock Sunday Times right-of-reply text lands on Tessa's phone quoting an edited slice of Hannah's "
        "2023 Donmar withdrawal, I point straight to the faint crop mark on the bottom corner and lock onto the "
        "one discrepancy Philippa cannot talk away: "
        '"Two downloads eight minutes apart, and Philippa Shaw paused half a second over her notepad this morning '
        "when Gareth said watermark. Look at the bottom left margin of that photocopy, Daniel, just like your "
        "yellow cut pages in Peter Halvorsen's binder back in November: Royal Court's boardroom printer leaves "
        "letterhead margins clean, whereas that faint duplex crop mark belongs to a high-speed corporate A4 tray. "
        "Wait before anyone calls Owen Pritchard back at the Sunday Times. Tessa, pull Royal Court's Charity "
        "Commission conflict register on Philippa Shaw's Curzon Street consultancy right now, and Hannah, read "
        'exactly which two sentences Finch chopped out of your 2023 Donmar record."'
    )
    script100 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - REHEARSAL ROOM - MIDDAY",
        "",
        "12:40 PM. Gareth Price lays Royal Court's stamped IT portal log flat beside the leaked Entry 02-B photocopy as Hannah, Daniel, Tessa, and Callum crowd around the work lamp.",
        "",
        "GARETH",
        f"""Only two trustee accounts touched Entry Zero-Two-B between Tuesday six PM and Sunday night: Sir Malcolm's private clerk downloaded a board binder copy at six-fourteen inside Sloane Square, and Finance Vice-Chair Philippa Shaw downloaded it at six-twenty-two from a Curzon Street Mayfair corporate IP address. {sc("M", "person_or_agent", "npc_gareth", 25, {"knowledge_gained": "Confirmed only two Jan 5 downloads: Sir Malcolm's clerk at 6:14 PM (local) and Philippa Shaw at 6:22 PM (Curzon Street Mayfair IP)"}, "Gareth extracted the verified Jan 5 portal audit metadata from Royal Court IT")}""",
        "",
        "Tessa's phone buzzes sharply on the wood; she reads the screen once and sets it face-up beside Gareth's log.",
        "",
        "TESSA",
        f"""Worse timing impossible. Owen Pritchard at the London Sunday Times just texted demanding on-the-record comment by four PM today on 'Same Director, Same Cage.' Finch did not just hand him Entry Zero-Two-B, Hannah; Finch handed him an edited excerpt of your 2023 Donmar withdrawal memo with your closing paragraph stripped off. {sc("M", "person_or_agent", "npc_tessa", 25, {"emotional": "devastated_embattled_crisis -> razor_alert_focus", "knowledge_gained": "Received Owen Pritchard's 4:00 PM Sunday Times right-of-reply deadline exposing Finch's edited 2023 Donmar excerpt"}, "Tessa received Owen Pritchard's 4:00 PM Sunday Times right-of-reply demand")}""",
        "",
        "JULIAN",
        "Two downloads eight minutes apart, and Philippa Shaw paused half a second over her notepad this morning when Gareth said watermark. Look at the bottom left margin of that photocopy, Daniel, just like your yellow cut pages in Peter Halvorsen's binder back in November: Royal Court's boardroom printer leaves letterhead margins clean, whereas that faint duplex crop mark belongs to a high-speed corporate A4 tray. Wait before anyone calls Owen Pritchard back at the Sunday Times. Tessa, pull Royal Court's Charity Commission conflict register on Philippa Shaw's Curzon Street consultancy right now, and Hannah, read exactly which two sentences Finch chopped out of your 2023 Donmar record.",
        "",
        "Daniel leans closely over the photocopy with a sharp, dry laugh of recognition, tapping the faint duplex bar in the lower corner.",
        "",
        "DANIEL",
        f"""Season One's yellow cut pages all over again. Look at that tiny feeder notch at the bottom left: Sir Malcolm's clerk prints single-sided on Royal Court's old copier. Whoever scanned Entry Zero-Two-B for Alistair Finch ran it straight through a Mayfair office tray after six-twenty-two. {sc("M", "person_or_agent", "npc_daniel", 25, {"knowledge_gained": "Identified the corporate A4 duplex feeder notch tying the leaked Entry 02-B copy to Philippa Shaw's 6:22 PM Mayfair download"}, "Daniel matched the printer crop mark to a corporate Mayfair tray echoing Beat 19's watermark reveal")}""",
        "",
        "Hannah lifts Tessa's phone briskly, reading Owen Pritchard's quoted Donmar lines aloud with cold precision.",
        "",
        "HANNAH",
        f"""Finch cut the exact sentence where I wrote I chose to remain on Sloane Square's board observer roll strictly because the new charter banned closed doors. Owen Pritchard is smart enough to smell a cropped document, Tessa, if we put the real proof on his desk before four o'clock. {sc("M", "person_or_agent", "npc_hannah", 25, {"knowledge_gained": "Confirmed Finch cropped her closing sentence from the 2023 Donmar memo handed to Owen Pritchard"}, "Hannah spotted Alistair Finch's deliberate excision of her closing paragraph")}""",
        "",
        "Tessa opens Royal Court's trustee conflict ledger on her laptop, her face hardening as one line scrolls into view.",
        "",
        "TESSA",
        f"""Found it. Last October, Philippa Shaw's Curzon Street consultancy billed forty-five thousand pounds to Belgravia Cultural Holdings, and guess which West End producer sits on Belgravia's advisory board? Alistair Finch. She never declared a penny of it on our charity register. {sc("M", "person_or_agent", "npc_philippa", 50, {"social_relational": "undeclared_45k_finch_retainer_uncovered_in_conflict_audit"}, "Tessa uncovered Philippa Shaw's undeclared £45,000 retainer tied to Alistair Finch's property trust")}""",
    ])

    beat100 = {
        "turn_metadata": {
            "beat_id": 100,
            "scene_title": "Two Watermarks in the Margin",
            "location_id": "royal_court_rehearsal_room",
            "in_world_timestamp": "2027-01-13T12:40:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 12:40 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "3 hours 10 minutes",
            "calendar_check": "Advances monotonically +3h 10m from Beat 99 (Wednesday Jan 13 09:30:00Z -> 12:40:00Z).",
            "why_cut_here": "Weaves the concrete Season 1 Beat 19 watermark callback to pinpoint Philippa Shaw's 6:22 PM Curzon Street download and uncovers her undeclared £45,000 Belgravia Cultural Holdings retainer—right as Owen Pritchard's 4:00 PM Sunday Times deadline ignites Julian's sharpest clean-hands temptation.",
            "dramaturgy_pulse": {
                "beat_function": "reframing_reveal",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Gareth, and Tessa want irrefutable proof naming the mole before Owen Pritchard's 4:00 PM deadline; Finch wants Pritchard to lock his smear piece first.",
                    "what_if_they_fail": "The Sunday Times prints 'Same Director, Same Cage' with Finch's cropped Donmar text unchallenged.",
                    "why_now": "Only 3 hours 20 minutes remain before Owen Pritchard's 4:00 PM right-of-reply window closes.",
                },
                "value_charge_flip": "mole_identity: anonymous_fog -> philippa_shaw_exposed_with_45k_conflict",
                "active_opposition_and_clock": "Owen Pritchard's 4:00 PM Sunday Times right-of-reply deadline + Friday 5:00 PM board ultimatum.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: They just found documentary dynamite on Philippa Shaw three hours before Owen Pritchard's press deadline. SHOULD: Using that dynamite anonymously would blow Philippa up fast—and violate trg_boardroom_watermark_audit_pact and trg_winter_quarters_no_ghosts_protocol.",
            "pressure_and_dilemma": "Handing Owen Pritchard an anonymous tip destroys Philippa before 4:00 PM but breaks Hannah's clean-hands vow; going on the record puts Julian and Hannah directly under Fleet Street's microscope.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone prepares for tonight's Montreal-Heathrow flight unaware Philippa's £45K retainer just surfaced.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Exposing Finch's financial link to a Royal Court trustee strengthens the open-door defense.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado prepares for Wednesday Broadway matinee in Manhattan.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Portal download logs directly connect Entry 02-B to Philippa's 6:22 PM Mayfair IP.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Finch's edited Donmar excerpt drags Hannah's personal 2023 record directly into Pritchard's 4:00 PM call.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Broadway Cure compliance remains green while London escalates.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Delivers the forensic trail within 20 hours of signing, immediately testing whether Julian honors its zero-anonymous-leak clause.",
                },
            ],
            "who_knows_what": {
                "npc_daniel": {
                    "knows": [
                        "Philippa Shaw downloaded Entry 02-B from Curzon Street at 6:22 PM and matched the corporate duplex tray crop mark",
                        "Philippa's consultancy billed £45,000 to Finch-linked Belgravia Cultural Holdings without declaring it",
                        "Owen Pritchard wants comment by 4:00 PM on Entry 02-B and a cropped 2023 Donmar memo",
                    ],
                    "falsely_believes": [
                        "Showing Sir Malcolm the £45,000 retainer will immediately collapse Lindholm's £380,000 leverage",
                    ],
                    "hides": [
                        "Fierce quiet vindication watching forensic attention beat slick Mayfair spin again",
                    ],
                    "must_not_know": [
                        "That Julian is about to feel a razor-sharp strategist impulse to slip Philippa's £45K invoice to Pritchard anonymously",
                    ],
                    "nested_tom": [
                        "Daniel believes Hannah's cropped Donmar paragraph just turned Owen Pritchard's story into a boomerang aimed at Finch",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Philippa Shaw downloaded Entry 02-B at 6:22 PM and hid a £45,000 retainer linked to Alistair Finch",
                        "Finch cropped her closing endorsement sentence from the 2023 Donmar memo given to Owen Pritchard",
                    ],
                    "falsely_believes": [
                        "Julian will automatically choose an on-the-record meeting with Pritchard without hesitating",
                    ],
                    "hides": [
                        "White-hot anger that Alistair Finch doctored her own words from 2023",
                    ],
                    "must_not_know": [
                        "That Julian's old strategist reflex is already calculating an off-record press leak to bury Philippa before 4 PM",
                    ],
                    "nested_tom": [
                        "Hannah believes Owen Pritchard will listen closely if she sits directly across from him on the record",
                    ],
                },
            },
            "cause_and_effect": "Sir Malcolm releases Jan 5 portal logs by 12:30 PM -> Because of that, Gareth, Daniel, and Tessa trace the corporate printer crop and undeclared £45K Belgravia retainer straight to Philippa Shaw right as Owen Pritchard's 4:00 PM Sunday Times deadline arrives -> Irreversible consequence: Julian holds lethal proof three hours before press lock, setting up Beat 101's clean-hands collision.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Explodes cheering that they caught the villain red-handed.",
                    "original_chosen_reaction": "Leans coolly over the paper edge, draws a crisp parallel to Beat 19's yellow cut pages, and anchors the physical printer evidence calmly.",
                    "new_light_reframe": "Rewards long-horizon Season 1 memory with genuine forensic grounding.",
                    "voice_fingerprint_check": "Detail-obsessed playwright eye for paper and margins.",
                },
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Breaks down upset over her 2023 Donmar trauma resurfacing in print.",
                    "original_chosen_reaction": "Identifies the exact deleted sentence coldly and calculates how a skeptical journalist reads a cropped source.",
                    "new_light_reframe": "Keeps Hannah fierce, lucid, and tactically formidable.",
                    "voice_fingerprint_check": "Sharp, unsentimental London actor intelligence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Old strategist adrenaline surging fast at the sight of Philippa's undeclared £45,000 retainer.",
                    "whole_life_pressure": "Three hours twenty minutes until Owen Pritchard's 4:00 PM deadline; lunch skipped completely.",
                    "sensory_perceptions": {
                        "sight": "£45,000 Belgravia Cultural Holdings glowing cleanly on Tessa's laptop screen beside Gareth's IT printout.",
                        "hearing": "Daniel's dry laugh over the feeder notch and Hannah's cool voice reading Finch's cropped quote.",
                        "touch_and_kinesthetics": "Warm brass desk lamp radiating beside his knuckles.",
                        "smell": "Fresh photocopier toner and dry rehearsal boards.",
                        "taste": "Stale coffee.",
                    },
                    "triggered_memories": ["Season 1 Beat 19 spotting Daniel's watermarked yellow cut pages inside Peter Halvorsen's binder."],
                    "emotions": {
                        "surface_emotion": "electrified_tactical_clarity",
                        "hidden_underlying_emotion": "fierce_temptation_to_slip_philippa_invoice_anonymously_before_four",
                    },
                    "needs": ["Decide how to answer Owen Pritchard before 4:00 PM without breaking Hannah's clean-hands pact"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Cold betrayed sting realizing her Finance Vice-Chair took £45,000 from a Finch-linked trust while lecturing her on stewardship.",
                    "whole_life_pressure": "Must draft a formal Charity Commission conflict memo without alerting Sir Malcolm prematurely.",
                    "sensory_perceptions": {
                        "sight": "Belgravia Cultural Holdings listed plainly on Companies House beside Alistair Finch's name.",
                        "hearing": "Rain drumming harder outside Sloane Square.",
                        "touch_and_kinesthetics": "Laptop keyboard warm under her steady fingertips.",
                        "smell": "Dusty office paper and cold Earl Grey.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Sitting across from Philippa three hours ago listening to her preach 'stewardship, not censorship.'"],
                    "emotions": {
                        "surface_emotion": "icy_betrayed_precision",
                        "hidden_underlying_emotion": "fierce_resolve_to_scrub_her_boardroom_clean",
                    },
                    "needs": ["Print Companies House proof before Sir Malcolm convenes Finance"],
                    "intentions": "Export the Belgravia filing immediately and wait for Julian and Hannah's call on Owen Pritchard.",
                    "internal_monologue": "Forty-five thousand pounds from Alistair Finch's property trust, undeclared, while she lectured me on stewardship at nine-thirty. Malcolm cannot defend that even if he wants to.",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Watching Julian's posture closely right now—recognizing the exact split-second glint of a brilliant director calculating a covert strike.",
                    "whole_life_pressure": "Act Two afternoon blocking waits at 2:30 PM unless they walk into London Bridge pressroom instead.",
                    "sensory_perceptions": {
                        "sight": "Julian's hand reaching unconsciously toward his stitched notebook.",
                        "hearing": "Tessa reading Belgravia Cultural Holdings aloud.",
                        "touch_and_kinesthetics": "Phone edge firm in her fingers.",
                        "smell": "Rehearsal floor varnish and ink.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Hearing Nadia Osei's Beat 43 tape where Julian owned his vanity instead of hiding behind clever framing."],
                    "emotions": {
                        "surface_emotion": "razor_focused_vigilance",
                        "hidden_underlying_emotion": "quiet_test_watching_which_move_julian_proposes_next",
                    },
                    "needs": ["Make sure Julian answers Owen Pritchard on the record without dirty leaks"],
                    "intentions": "Watch Julian's exact move on the 4:00 PM Sunday Times call.",
                    "internal_monologue": "Finch cropped my closing paragraph to turn my own 2023 record into a club. I know that look in Julian's eyes right now; let us see whether he reaches for a back-channel knife or walks through the front door.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Cool West End relish believing Owen Pritchard's 4:00 PM call will rattle Julian into a clumsy press mistake.",
                    "whole_life_pressure": "Rehearsals for The Harbour Lease at Duke of York's need final press-night seating confirmed.",
                    "sensory_perceptions": {
                        "sight": "A brief encrypted text from Philippa warning that Sir Malcolm released Jan 5 timestamps.",
                        "hearing": "Quiet clink of silverware inside Brooks's Club dining room.",
                        "touch_and_kinesthetics": "Crisp white linen napkin folded neatly on his knee.",
                        "smell": "Roast lamb and dry claret.",
                        "taste": "Sancerre.",
                    },
                    "triggered_memories": ["Losing two Mayfair trustees after Nadia Osei's Beat 82 freight-elevator expose."],
                    "emotions": {
                        "surface_emotion": "unruffled_patrician_amusement",
                        "hidden_underlying_emotion": "sharp_tactical_focus_knowing_380k_solvency_is_the_real_vise",
                    },
                    "needs": ["Let Pritchard pressure Tessa while Arthur Lindholm holds the £380K checkbook tight"],
                    "intentions": "Keep eyes on Sloane Square and prepare to pay Julian a quiet visit once Pritchard calls him for reply.",
                    "internal_monologue": "Philippa says Malcolm handed over the timestamps. Sloppy of her to print at Curzon Street, yet utterly irrelevant: catching one trustee will not conjure three hundred eighty thousand pounds by Friday at five.",
                    "offscreen_activity": "Receives Philippa Shaw's warning over lunch at Brooks's Club and calmly prepares his contingency knowing Royal Court still cannot replace £380,000 by Friday.",
                },
            ],
        },
        "screenplay_beat": {"script": script100},
        "player_handoff": {
            "active_dilemma": "They have Philippa Shaw's 6:22 PM Mayfair download, the corporate printer crop mark, and an undeclared £45,000 retainer from Finch-linked Belgravia Cultural Holdings—with 3 hours 20 minutes until Owen Pritchard's 4:00 PM Sunday Times deadline.",
            "prompt": "How does Julian test the razor edge between his old strategist instinct and Hannah Doyle's clean-hands pact before walking into Owen Pritchard's London Bridge pressroom?",
        },
    }

    return [(p97, beat97), (p98, beat98), (p99, beat99), (p100, beat100)]


def build_chunk_09_part_b() -> list[tuple[str, dict[str, Any]]]:
    """Beats 101-104: Hannah Halts Julian's Leak Reflex, Sunday Times On-Record Grilling, Nadia & Finch at the Pub, The £380K Wall."""

    # =========================================================================
    # BEAT 101: Wed Jan 13, 2027 - 14:15:00Z (+1 hour 35 minutes)
    # Royal Court Downstairs Stalls. FRICTION BEAT (someone_behaves_badly:
    # Julian's own strategist reflex tests trg_winter_quarters_no_ghosts_protocol
    # x trg_boardroom_watermark_audit_pact). Hannah catches him cold and forces
    # him to walk into Owen Pritchard's London Bridge office on the record.
    # =========================================================================
    p101 = (
        "Ninety-five minutes later in Royal Court's dim downstairs stalls while Tessa finishes pulling Companies "
        "House filings upstairs, I open Simone's plain stitched notebook across my knee and sketch a clean two-line "
        "play out loud to Hannah Doyle and Gareth Price, letting my old strategist instinct test the easiest shortcut "
        "before choosing where my feet actually land: "
        '"Wait one second before we walk into London Bridge unarmed, Hannah. We have Philippa Shaw\'s forty-five-'
        "thousand-pound Belgravia retainer sitting hot on Tessa's laptop. If an unnamed Royal Court source drops "
        "that Companies House sheet into Owen Pritchard's inbox at three-fifteen on deep background, Philippa is "
        "politically radioactive before four o'clock and I never have to sit under a Fleet Street microphone "
        'explaining Entry Zero-Two-B. Tell me straight: why hand Owen Pritchard my own head on tape when one '
        'anonymous envelope breaks Alistair Finch\'s trustee first?"'
    )
    script101 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STALLS - AFTERNOON",
        "",
        "2:15 PM. Empty crimson seats rise behind the dim work light. Julian sits in Row Three with Simone's plain stitched notebook open on his knee beside Hannah Doyle and Gareth Price.",
        "",
        "JULIAN",
        "Wait one second before we walk into London Bridge unarmed, Hannah. We have Philippa Shaw's forty-five-thousand-pound Belgravia retainer sitting hot on Tessa's laptop. If an unnamed Royal Court source drops that Companies House sheet into Owen Pritchard's inbox at three-fifteen on deep background, Philippa is politically radioactive before four o'clock and I never have to sit under a Fleet Street microphone explaining Entry Zero-Two-B. Tell me straight: why hand Owen Pritchard my own head on tape when one anonymous envelope breaks Alistair Finch's trustee first?",
        "",
        "Hannah Doyle steps across Row Three and lays her flat palm straight down over the blank stitched pages on Julian's knee.",
        "",
        "HANNAH",
        f"""There he is. I wondered how many hours it would take before the clever boy from 2023 crawled back out of the coat pocket. Listen to me once, Julian, because I am not repeating it: you signed Gareth's Clean-Hands Audit Pact twenty-two hours ago with zero anonymous leaks written in black ink. You slip one unnamed envelope to Fleet Street to dodge explaining Entry Zero-Two-B out loud, and I invoke my No-Ghosts floor veto right now, walk out onto Sloane Square, and let Winter Quarters go dark before teatime. {sc("N", "rule_or_effect", "trg_winter_quarters_no_ghosts_protocol", 75, {"activation_status": "firing", "intensity_level": "hannah_live_clean_hands_intervention_on_anonymous_leak_temptation"}, "Hannah caught Julian's old covert-leak reflex live and enforced No-Ghosts clean-hands discipline directly", trigger_id="trg_winter_quarters_no_ghosts_protocol", targets=["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"])}""",
        "",
        "Gareth Price folds his arms calmly against the brass aisle rail, meeting Julian's gaze with zero melodrama.",
        "",
        "GARETH",
        f"""Besides which, Julian, an anonymous tip makes us look exactly like Alistair Finch. Owen Pritchard is a real Fleet Street correspondent, not a gossip columnist. Hand him an unnamed tip and he prints Philippa's denial beside your silence. Sit opposite his recorder on the record with Hannah, me, and Greg Okafor on speaker from New York, and Finch's cropped Donmar memo dies on impact. {sc("N", "rule_or_effect", "trg_boardroom_watermark_audit_pact", 50, {"activation_status": "firing", "intensity_level": "clean_hands_exception_invoked_for_on_record_press_confrontation"}, "Gareth anchored the on-the-record right-of-reply path strictly inside trg_boardroom_watermark_audit_pact", trigger_id="trg_boardroom_watermark_audit_pact", targets=["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"])}""",
        "",
        "Tessa hurries down the center steps waving a thick stamped Companies House folder.",
        "",
        "TESSA",
        "Belgravia Cultural Holdings printed, certified, and highlighted. Tell me we are taking the Underground to London Bridge right now, because Owen Pritchard's four o'clock window will not wait for Sloane Square traffic.",
        "",
        "Hannah lifts her hand off Julian's blank notebook, her sharp blue eyes holding him completely level.",
        "",
        "HANNAH",
        f"""Well? Close the clever notebook and walk into Owen Pritchard's glass box with your own name on the tape, or send your anonymous envelope and watch me pack my locker. Your choice, Julian. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "electrified_tactical_clarity -> humbled_razor_resolve", "knowledge_gained": "Tested by Hannah Doyle against his old covert-leak reflex and forced onto full on-the-record accountability"}, "Hannah's direct collision forced Julian to drop anonymous tactics permanently")}""",
    ])

    beat101 = {
        "turn_metadata": {
            "beat_id": 101,
            "scene_title": "The Old Strategist's Reflex",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-01-13T14:15:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 2:15 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 100 (Wednesday Jan 13 12:40:00Z -> 14:15:00Z).",
            "why_cut_here": "Delivers a high-friction live trigger collision between trg_winter_quarters_no_ghosts_protocol and trg_boardroom_watermark_audit_pact: Julian genuinely flirts with his old covert-manipulation shortcut, Hannah shuts it down cold over Simone's blank stitched notebook, and the beat cuts right as Julian must commit to walking into Fleet Street on the record.",
            "dramaturgy_pulse": {
                "beat_function": "pinch_point",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian tests whether an anonymous Belgravia leak can neutralize Philippa without exposing himself on tape; Hannah demands he walk into London Bridge under his own name or lose her immediately.",
                    "what_if_they_fail": "Hannah walks out onto Sloane Square before 3:00 PM and Winter Quarters dies on the spot.",
                    "why_now": "Only 1 hour 45 minutes remain before Owen Pritchard's 4:00 PM Sunday Times window closes.",
                },
                "value_charge_flip": "integrity_under_fire: strategist_temptation -> forced_on_record_courage",
                "active_opposition_and_clock": "Owen Pritchard's 4:00 PM right-of-reply cutoff + Julian's own Svengali shortcut reflex.",
                "someone_behaves_badly": "Julian deliberately floats an anonymous back-channel leak to dodge explaining Entry 02-B on tape, testing whether he can bend the Clean-Hands Audit Pact under stress, and Hannah slaps his notebook shut calling him 'the clever boy from 2023.'",
            },
            "core_problem": "IS: Fighting Alistair Finch anonymously looks faster and safer for Julian's pride than explaining Beat 90's Entry 02-B on Fleet Street tape. SHOULD: Winning dirty destroys the exact trust and craft he built across both seasons.",
            "pressure_and_dilemma": "Walking into Owen Pritchard's office on the record risks seeing Julian's own signed Entry 02-B splashed across Sunday's paper if Pritchard isn't convinced; leaking anonymously loses Hannah Doyle instantly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone's plain stitched blank notebook sits physically beneath Hannah's palm as a silent reminder of Beat 84's anti-talisman vow.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Open-door charter prohibits covert press manipulation in London.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado prepares for Wednesday afternoon Broadway matinee.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Julian must defend his Beat 90 open-minutes signature aloud to Owen Pritchard rather than hiding behind anonymous tips.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Collides directly with Julian's strategist temptation; Hannah threatens immediate floor-veto walkout.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "St. Mark runs clean in NYC while Greg Okafor prepares to testify on speaker for London.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Enforces its strict exception: only verifiable on-the-record right-of-reply witnessed by Gareth and Hannah is permitted.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "Julian just floated an anonymous Belgravia leak to avoid sitting on tape over Entry 02-B",
                        "Tessa holds certified Companies House filings connecting Philippa Shaw to Alistair Finch's Belgravia trust",
                    ],
                    "falsely_believes": [
                        "Julian seriously intended to send an anonymous envelope rather than half-testing his own worst instinct aloud before her",
                    ],
                    "hides": [
                        "Sharp disappointment mixed with relief that he said it out loud where she could kill it immediately",
                    ],
                    "must_not_know": [
                        "That Julian is about to stand cleanly under Owen Pritchard's red light without dodging a single question",
                    ],
                    "nested_tom": [
                        "Hannah believes only raw public accountability on Pritchard's tape will prove Julian finally buried 2023",
                    ],
                },
                "npc_gareth": {
                    "knows": [
                        "Greg Okafor in New York is ready to confirm Equity File 44-B live on speaker for Owen Pritchard",
                        "An anonymous tip would hand Alistair Finch an easy counter-narrative",
                    ],
                    "falsely_believes": [
                        "Giving Owen Pritchard the 6:22 PM IP log and Belgravia filing today will kill 'Same Director, Same Cage' outright",
                    ],
                    "hides": [
                        "Dry amusement watching Hannah Doyle keep Julian brutally honest in thirty seconds flat",
                    ],
                    "must_not_know": [
                        "That Owen Pritchard will demand formal Charity Commission proof before killing Julian's side of the story",
                    ],
                    "nested_tom": [
                        "Gareth believes joint US-UK Equity testimony on the record will impress any serious London journalist",
                    ],
                },
            },
            "cause_and_effect": "Tessa uncovers Philippa's £45K Belgravia retainer in Beat 100 -> Because of that, Julian's old strategist reflex tempts him to leak it anonymously before 4 PM, colliding head-on with Hannah Doyle's No-Ghosts veto and Gareth's Clean-Hands Audit Pact -> Irreversible consequence: Julian must walk straight into Owen Pritchard's London Bridge pressroom on the record.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Gives a long tearful lecture about honesty and trust.",
                    "original_chosen_reaction": "Slaps her palm flat over his blank notebook and cuts straight to the bone in four lethal sentences.",
                    "new_light_reframe": "Refuses to let Julian slide into a smooth redemption arc—growth has to be chosen every single hour.",
                    "voice_fingerprint_check": "Blunt, rhythmic London stage authority ('crawled back out of the coat pocket').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Stung recognition that Hannah caught the exact reflex he used to pride himself on.",
                    "whole_life_pressure": "Tube from Sloane Square to London Bridge takes 25 minutes; 4:00 PM is closing fast.",
                    "sensory_perceptions": {
                        "sight": "Hannah's hand resting solid across the stitched black notebook Simone gave him in Beat 84.",
                        "hearing": "Tessa's brisk heels hurrying down the stalls aisle carrying the Companies House folder.",
                        "touch_and_kinesthetics": "Warm wool of his trouser knee beneath the weight of the notebook.",
                        "smell": "Velvet seat dust and cool Chelsea draft.",
                        "taste": "Dry mouth from skipped lunch.",
                    },
                    "triggered_memories": ["Season 1 Beat 35 tapping his knuckle on Nadia Osei's interview table thinking he could outsmart a recorder."],
                    "emotions": {
                        "surface_emotion": "stung_sober_lucidity",
                        "hidden_underlying_emotion": "fierce_gratitude_for_a_room_refusing_to_let_him_cheat",
                    },
                    "needs": ["Walk straight into London Bridge with Hannah and Gareth and answer Owen Pritchard completely on the record"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Old 2023 radar screaming the second she heard the phrase 'unnamed Royal Court source.'",
                    "whole_life_pressure": "Skipping afternoon Act Two staging with Callum to spend two hours under Fleet Street lamps.",
                    "sensory_perceptions": {
                        "sight": "Stitched blank pages cool beneath her palm and Julian's eyes steady without excuses.",
                        "hearing": "Gareth backing her cleanly beside the brass aisle rail.",
                        "touch_and_kinesthetics": "Cardboard cover firm under her fingers.",
                        "smell": "Dusty crimson plush and rain.",
                        "taste": "Plain tea.",
                    },
                    "triggered_memories": ["Watching a Donmar publicist bury a 2023 rehearsal complaint with an unnamed source quote."],
                    "emotions": {
                        "surface_emotion": "blistering_unblinking_warning",
                        "hidden_underlying_emotion": "fierce_hope_he_chooses_the_glass_box_cleanly",
                    },
                    "needs": ["Keep Julian completely clean through Owen Pritchard's interview"],
                    "intentions": "Hold his gaze until he closes the notebook and steps toward the Underground.",
                    "internal_monologue": "Do not slip back into the dark, Julian, not when we are forty-eight hours from winning this clean. Walk into Owen Pritchard's room with your chin up and let them record every word.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_greg",
                    "entity_type": "human",
                    "unconscious_effects": "Unsentimental transatlantic union solidarity standing ready on 46th Street.",
                    "whole_life_pressure": "9:15 AM EST in Manhattan; two off-Broadway arbitration binders stacked on his desk waiting for 11 AM.",
                    "sensory_perceptions": {
                        "sight": "Certified copy of Actors' Equity File 44-B deed resting beside his desk speakerphone.",
                        "hearing": "Midtown traffic low beyond ninth-floor glass.",
                        "touch_and_kinesthetics": "Heavy manila folder crisp under his thumb.",
                        "smell": "Hot deli coffee and radiator heat.",
                        "taste": "Black coffee.",
                    },
                    "triggered_memories": ["Watching Julian hand over the brass lighter freely in Beat 42."],
                    "emotions": {
                        "surface_emotion": "steady_grounded_readiness",
                        "hidden_underlying_emotion": "quiet_pride_backing_equity_uk_against_mayfair_sabotage",
                    },
                    "needs": ["Stand by for Gareth Price's 11:15 AM EST speaker call from London Bridge"],
                    "intentions": "Read the Beat 42 notarized deed verbatim for Owen Pritchard without spinning a syllable.",
                    "internal_monologue": "Gareth says London Bridge wants verification on File Forty-Four-B around eleven-fifteen New York time. Happy to read the notarized deed straight onto British tape.",
                    "offscreen_activity": "Pulls Actors' Equity File 44-B from the Manhattan union vault and stands by at his desk phone for Gareth Price's transatlantic speaker call from Owen Pritchard's office.",
                },
            ],
        },
        "screenplay_beat": {"script": script101},
        "player_handoff": {
            "active_dilemma": "Hannah Doyle slapped her palm over Simone's blank notebook and killed Julian's covert-leak shortcut cold: walk into Owen Pritchard's London Bridge pressroom on the record right now with Gareth, Hannah, and Tessa's Belgravia proof, or lose Winter Quarters before teatime.",
            "prompt": "Close the notebook, ride the Underground to London Bridge, and sit directly under Owen Pritchard's live red recording light at the Sunday Times Arts Desk.",
        },
    }

    # =========================================================================
    # BEAT 102: Wed Jan 13, 2027 - 16:10:00Z (+1 hour 55 minutes)
    # Sunday Times Arts Desk, London Bridge. SEASON 1 BEATS 1 & 42 CALLBACK!
    # Julian, Hannah, and Gareth face Owen Pritchard (41) ON THE RECORD.
    # Greg Okafor joins on speaker verifying File 44-B's permanent deed.
    # Owen refuses to be a PR tool: demands verified Charity Commission proof
    # by Friday 5 PM or he prints BOTH halves of the story!
    # =========================================================================
    p102 = (
        "I jump ahead one hour and fifty-five minutes straight off the Jubilee Line to 4:10 PM GMT inside Owen "
        "Pritchard's glass-walled Sunday Times Arts conference room above London Bridge, sitting square opposite "
        "the red recording light alongside Hannah Doyle and Gareth Price while rain streaks the Thames behind us. "
        "When Owen presses hard right out of the gate, quoting my Beat Ninety Entry Zero-Two-B signature, asking "
        "flatly about the vaulted brass lighter in Actors' Equity File Forty-Four-B, and holding up Alistair "
        "Finch's cropped copy of Hannah's 2023 Donmar memo, I do not dodge one millimeter, lean straight toward "
        "his digital recorder on the record, and put the unvarnished truth beside Gareth's forensic proof: "
        '"Put my name in bold beside every word, Owen. Yes, on Tuesday January fifth I slipped mid-scene and gave '
        "Hannah Doyle a physical blink-cadence cue; yes, she pulled her contractual No-Ghosts floor veto in front "
        "of the full cast; and yes, I countersigned my own mistake verbatim on Equity UK's open minutes instead "
        "of hiding it. As for the brass lighter from my old method, Greg Okafor at Actors' Equity New York is "
        "standing by on Gareth's speaker right now to read the November fifteenth notarized deed locking File "
        "Forty-Four-B in a union vault permanently. Now ask yourself the real Fleet Street question: how did an "
        "encrypted Royal Court trustee-portal file downloaded at six-twenty-two PM from a Curzon Street Mayfair "
        'office land on your desk with Hannah\'s closing paragraph conveniently sliced off?"'
    )
    script102 = "\n".join([
        "INT. SUNDAY TIMES ARTS DESK, LONDON BRIDGE - LATE AFTERNOON",
        "",
        "4:10 PM. Rain sweeps gray across the Thames outside tall glass. Owen Pritchard taps a red-lit digital recorder between himself, Julian, Hannah Doyle, and Gareth Price.",
        "",
        "OWEN",
        f"""Recording live at four-ten, Wednesday January thirteenth. Let us skip PR varnish, Julian. You signed Entry Zero-Two-B admitting a coercive cadence slip eight days ago, your name sits on a 2023 Donmar withdrawal memo, and New York Equity holds a brass lighter under File Forty-Four-B. Why should Sunday's readers see anything here except an old Svengali wearing a new coat? {sc("M", "person_or_agent", "npc_owen", 50, {"age": 41, "role": "sunday_times_arts_correspondent", "location": "london_bridge_pressroom", "emotional": "methodical_journalistic_skepticism -> razor_prosecutorial_probe", "knowledge_gained": "Opened live on-the-record interrogation of Julian, Hannah Doyle, and Gareth Price"}, "Owen Pritchard confronted Julian directly on tape with Entry 02-B, Donmar 2023, and Equity File 44-B")}""",
        "",
        "JULIAN",
        "Put my name in bold beside every word, Owen. Yes, on Tuesday January fifth I slipped mid-scene and gave Hannah Doyle a physical blink-cadence cue; yes, she pulled her contractual No-Ghosts floor veto in front of the full cast; and yes, I countersigned my own mistake verbatim on Equity UK's open minutes instead of hiding it. As for the brass lighter from my old method, Greg Okafor at Actors' Equity New York is standing by on Gareth's speaker right now to read the November fifteenth notarized deed locking File Forty-Four-B in a union vault permanently. Now ask yourself the real Fleet Street question: how did an encrypted Royal Court trustee-portal file downloaded at six-twenty-two PM from a Curzon Street Mayfair office land on your desk with Hannah's closing paragraph conveniently sliced off?",
        "",
        "Gareth taps speakerphone on the glass table; Greg Okafor's deep, unhurried Manhattan baritone fills the room immediately.",
        "",
        "GREG (V.O.)",
        f"""Greg Okafor, Actors' Equity New York, on the record. File Forty-Four-B was surrendered voluntarily and permanently into union archive custody November fifteenth after public confession. Not a hidden scandal, Mr. Pritchard; a closed public record. {sc("M", "person_or_agent", "npc_greg", 25, {"knowledge_gained": "Verified Season 1 Beat 42 permanent deed of Equity File 44-B on live London Sunday Times tape"}, "Greg Okafor corroborated Beat 42's permanent deed on the record for Owen Pritchard")}""",
        "",
        "Hannah slides her original uncropped 2023 Donmar memo flat across the glass beside Gareth's stamped Jan 5 IT download log.",
        "",
        "HANNAH",
        "Read paragraph four that Alistair Finch clipped off before handing you my name, Owen. I stayed on Sloane Square's charter precisely because this room logs every slip aloud. Someone on Royal Court's board stole my union safeguard from a six-twenty-two PM Curzon Street terminal and handed it to a rival West End producer.",
        "",
        "Owen reads the uncropped paragraph, lifts the IT log toward the desk lamp, and lets out one sharp, skeptical whistle.",
        "",
        "OWEN",
        f"""Well, Alistair Finch lied to me about your closing paragraph, Hannah, and I despise being used as a Mayfair errand boy. That does not mean I kill Julian's slip. Bring me verified Charity Commission proof tying that Curzon Street trustee to Alistair Finch before Friday five PM, and the real Sunday front page becomes a charity-board sabotage scandal. Miss Friday five PM, and I print both halves raw. Now if you will excuse me, I owe Mr. Finch an uncomfortable right-of-reply call. {sc("M", "person_or_agent", "npc_owen", 50, {"emotional": "razor_prosecutorial_probe -> electrified_investigative_hunt", "knowledge_gained": "Verified uncropped 2023 Donmar text, File 44-B deed, and Jan 5 6:22 PM Curzon Street IP log; demanded Charity Commission proof by Friday 5 PM"}, "Owen Pritchard pivoted from Finch's frame to a strict Friday 5 PM documentary threshold")}""",
    ])

    beat102 = {
        "turn_metadata": {
            "beat_id": 102,
            "scene_title": "File Forty-Four-B on the Record",
            "location_id": "london_bridge_pressroom",
            "in_world_timestamp": "2027-01-13T16:10:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 4:10 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 55 minutes",
            "calendar_check": "Advances monotonically +1h 55m from Beat 101 (Wednesday Jan 13 14:15:00Z -> 16:10:00Z).",
            "why_cut_here": "Executes a sharp Season 1 Beat 1 & Beat 42 callback via Greg Okafor's live transatlantic confirmation of File 44-B, establishes Owen Pritchard as a fiercely independent journalist rather than a compliant plot prop, and triggers Pritchard's immediate right-of-reply call to Alistair Finch—leading directly into Beat 103's pub ambush.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Hannah, and Gareth want Owen Pritchard to see Finch's sabotage cleanly; Owen wants hard verifiable Charity Commission proof before turning his Sunday lead.",
                    "what_if_they_fail": "Sunday's paper prints Julian's slip without flipping the frame onto Finch's trustee sabotage.",
                    "why_now": "Owen's 4:00 PM right-of-reply window is live and Finch is about to get Owen's counter-call.",
                },
                "value_charge_flip": "press_frame: predetermined_smear -> contested_front_page_pending_friday_proof",
                "active_opposition_and_clock": "Owen Pritchard's Friday 5:00 PM proof threshold + Alistair Finch receiving Owen's right-of-reply call within minutes.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Owen Pritchard refuses to swallow either Finch's smear or Julian's defense on faith alone. SHOULD: Serious journalism demands primary documentary proof before Friday's print lock.",
            "pressure_and_dilemma": "Triggering Owen Pritchard's right-of-reply call exposes their investigation directly to Alistair Finch 48 hours before Friday's board vote.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone heads toward Montreal YUL airport for tonight's direct Heathrow flight.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Open-door transparency passes its toughest British press interrogation cleanly.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado and Rafael play Wednesday Broadway matinee in Manhattan.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Entry 02-B and its 6:22 PM download trail sit directly under the Sunday Times lamp.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah confirms aloud on Fleet Street tape that her own veto worked exactly as designed.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Greg Okafor backs London on speaker while St. Mark's Cure compliance holds green.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Right-of-reply exception executed cleanly on record with Gareth and Hannah witnessing every word.",
                },
            ],
            "who_knows_what": {
                "npc_owen": {
                    "knows": [
                        "Julian admitted Beat 90's blink-cadence slip cleanly on live tape",
                        "Greg Okafor confirmed Actors' Equity File 44-B was voluntarily deeded November 15",
                        "Alistair Finch deliberately cropped paragraph four off Hannah Doyle's 2023 Donmar memo",
                        "Entry 02-B was downloaded from a Curzon Street Mayfair IP at 6:22 PM Jan 5",
                    ],
                    "falsely_believes": [
                        "Alistair Finch will panic and dodge his right-of-reply call tonight",
                    ],
                    "hides": [
                        "Genuine journalist's adrenaline—exposing a charity-board leak funded by a rival West End syndicate is a far bigger story than a director smear",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm is already preparing to freeze Martha Rosen's Broadway surplus from Zurich",
                    ],
                    "nested_tom": [
                        "Owen believes cross-checking Julian's November confession with Nadia Osei at the New York Times will tell him whether Julian's candor holds up across both cities",
                    ],
                },
            },
            "cause_and_effect": "Hannah forces Julian on the record in Beat 101 -> Because of that, Julian, Hannah, Gareth, and Greg Okafor expose Finch's cropped Donmar text and 6:22 PM Curzon Street watermark live to Owen Pritchard -> Irreversible consequence: Owen flips his investigative aim toward Finch and calls both Nadia Osei and Alistair Finch immediately.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_owen",
                    "obvious_cliche_reaction": "Immediately promises to kill the negative article and write a glowing puff piece praising Julian.",
                    "original_chosen_reaction": "Gets genuinely angry at Finch for doctoring a source, refuses to bury Julian's real slip, and demands formal Charity Commission proof before Friday 5 PM.",
                    "new_light_reframe": "Makes British arts journalism feel totally authentic and razor-sharp.",
                    "voice_fingerprint_check": "Crisp Fleet Street skepticism ('Mayfair errand boy', 'print both halves raw').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Strange, clean exhilaration discovering how steady his voice stays when he stops curating his own legend.",
                    "whole_life_pressure": "Alistair Finch is about to hear from Owen Pritchard within fifteen minutes; counter-strike is guaranteed.",
                    "sensory_perceptions": {
                        "sight": "Red recording light glowing steady beside Owen's sharp fountain pen and Thames rain.",
                        "hearing": "Greg Okafor's solid Manhattan cadence clearing through the conference speaker.",
                        "touch_and_kinesthetics": "Cool glass tabletop under his relaxed forearms.",
                        "smell": "London Bridge newsroom coffee and wet wool.",
                        "taste": "Clean water.",
                    },
                    "triggered_memories": ["Season 1 Beat 43 facing Nadia Osei's microphone in St. Mark's mezzanine without an escape hatch."],
                    "emotions": {
                        "surface_emotion": "unflinching_steady_candor",
                        "hidden_underlying_emotion": "keen_anticipation_of_alistair_finch_inevitable_retaliation",
                    },
                    "needs": ["Prepare for Finch's counter-move tonight and lock down Sir Malcolm's confrontation tomorrow morning"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Professional pride deeply insulted that Alistair Finch fed him a doctored 2023 document.",
                    "whole_life_pressure": "News desk editor wants a confirmed headline direction by Thursday evening before Friday 6 PM print lock.",
                    "sensory_perceptions": {
                        "sight": "Hannah's original paragraph four staring stark beside Finch's cropped photocopy.",
                        "hearing": "Greg Okafor confirming File 44-B without a hint of publicist spin.",
                        "touch_and_kinesthetics": "Plastic recorder switch clicking crisp beneath his thumb.",
                        "smell": "Sharp office espresso and wet city stone.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Calling Nadia Osei at the New York Times during a 2024 West End transfer dispute."],
                    "emotions": {
                        "surface_emotion": "sharp_unsentimental_skepticism",
                        "hidden_underlying_emotion": "thrilled_investigative_focus_smelling_a_front_page_boardroom_scandal",
                    },
                    "needs": ["Ring Nadia Osei in New York and press Alistair Finch on Curzon Street tonight"],
                    "intentions": "Make both phone calls the minute Julian, Hannah, and Gareth step out of the glass room.",
                    "internal_monologue": "Finch sliced paragraph four clean off Hannah Doyle's Donmar memo and hoped I would not check. Let me ring Nadia Osei in New York first, then ask Alistair how a six-twenty-two PM trustee file reached his desk.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_nadia",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp peer respect for Owen Pritchard's verification habits.",
                    "whole_life_pressure": "11:10 AM EST in Midtown; proofing a brief Friday culture column before Wednesday matinee check-in.",
                    "sensory_perceptions": {
                        "sight": "St. Mark's 94.1% Tuesday gross note pinned cleanly on her desk monitor.",
                        "hearing": "Newsroom buzz outside her glass booth on Eighth Avenue.",
                        "touch_and_kinesthetics": "Warm takeaway cup balanced beside her mechanical keyboard.",
                        "smell": "Roasted drip coffee and winter coat wool.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Listening to Julian's Beat 43 confession on her own recorder two months ago."],
                    "emotions": {
                        "surface_emotion": "crisp_editorial_alertness",
                        "hidden_underlying_emotion": "quiet_amusement_watching_fleet_street_discover_what_manhattan_already_verified",
                    },
                    "needs": ["Answer Owen Pritchard straight when he rings in an hour and give Julian a fair heads-up afterward"],
                    "intentions": "Verify facts peer-to-peer without crossing any journalistic boundary.",
                    "internal_monologue": "If Fleet Street is calling New York over Julian's old Donmar file, Alistair Finch just made his London move.",
                    "offscreen_activity": "Finishes her Wednesday morning Broadway column at the New York Times desk just before Owen Pritchard calls from London Bridge to cross-check Julian's Beat 43 confession.",
                },
            ],
        },
        "screenplay_beat": {"script": script102},
        "player_handoff": {
            "active_dilemma": "Owen Pritchard turned his investigative sights on Alistair Finch after seeing the cropped Donmar paragraph and 6:22 PM IP log—demanding Charity Commission proof by Friday 5 PM while ringing both Nadia Osei and Alistair Finch immediately.",
            "prompt": "Jump ahead to 7:05 PM in a quiet Sloane Square pub booth with Daniel and Tessa as Nadia Osei calls from New York—and Alistair Finch walks straight through the brass door uninvited.",
        },
    }

    # =========================================================================
    # BEAT 103: Wed Jan 13, 2027 - 19:05:00Z (+2 hours 55 minutes)
    # Sloane Square Pub Back Booth. SEASON 1 BEATS 35 & 43 CALLBACK!
    # Nadia Osei calls from NY confirming Owen cross-checked Beat 43 & Naomi's
    # 94.1% matinee—then Alistair Finch strolls in calmly and drops the real
    # cold checkmate: exposing Philippa Shaw will NOT manufacture £380,000!
    # =========================================================================
    p103 = (
        "I jump ahead two hours and fifty-five minutes to Wednesday evening, January 13, at 7:05 PM GMT inside a "
        "dim timber back booth at a Sloane Square pub with Daniel and Tessa over half-drunk bitters, taking Nadia "
        "Osei's call on speaker from New York as she warns me Owen Pritchard just rang her to verify my November "
        "Times tape and Naomi Delgado's ninety-four-point-one Broadway matinee, right as the brass pub door swings "
        "wide and Alistair Finch strolls straight up to our booth in a dry camel overcoat without blinking. When "
        "Finch sets a folded Mayfair business card politely beside my glass and tells me calmly that sacrificing "
        "one finance trustee will not conjure three hundred eighty thousand pounds before Sir Malcolm's Friday "
        "solvency vote, I do not rise or snap at the bait, leave his card untouched on the scarred oak, and answer "
        "him dead level across the table: "
        '"Thank you for the fair warning, Nadia; we will talk Friday. Sit down if you want a pint, Alistair, '
        "though you just confirmed two things without realizing it. First, Owen Pritchard's phone call rattled you "
        "enough to walk down Sloane Square in the rain yourself instead of sending solicitors. Second, you just "
        "threw Philippa Shaw under a London bus forty-eight hours before Sir Malcolm even opens her Belgravia "
        "retainer file. Tell Arthur Lindholm in Zurich that Broadway beat his ninety-two-percent vise at ninety-"
        "two-point-eight with zero discount codes, and forty-six hours is plenty of time to see what honest money "
        'looks like in Chelsea."'
    )
    script103 = "\n".join([
        "INT. SLOANE SQUARE PUB - BACK BOOTH - EVENING",
        "",
        "7:05 PM. Amber wall lamps glow over scarred oak and untouched pints. Julian sits with Daniel and Tessa as Nadia Osei's crisp New York voice sounds low from Julian's phone.",
        "",
        "NADIA (V.O.)",
        f"""Owen Pritchard just rang my desk ten minutes ago, Julian. He cross-checked your Beat Forty-Three tape confession word for word and confirmed Naomi Delgado hit ninety-four-point-one at Wednesday matinee. Watch your flanks tonight: Owen told me he already rang Alistair Finch for comment on Curzon Street, so Finch knows you are inside his perimeter. {sc("M", "person_or_agent", "npc_nadia", 25, {"knowledge_gained": "Cross-checked Julian's Beat 43 confession and Naomi's 94.1% Wednesday matinee with Owen Pritchard and alerted Julian that Finch received right-of-reply"}, "Nadia Osei corroborated Beat 43 peer-to-peer with Owen Pritchard and warned Julian of Finch's alert")}""",
        "",
        "The brass pub door bangs softly. Alistair Finch steps calmly out of the Chelsea mist in a dry camel overcoat, stopping neatly beside their booth with an unruffled smile.",
        "",
        "ALISTAIR",
        f"""No need to whisper, Nadia; tell your New York editor I send my regards. Evening, Tessa, Daniel. Owen Pritchard rang me at five-forty sounding terribly excited about a Curzon Street printer tray. Clever forensic footwork, Julian, truly. Let me save you forty-six wasted hours of euphoria: throw Philippa Shaw off the Finance Committee tomorrow morning if it thrills you. Arthur Lindholm's Zurich facility still holds three hundred eighty thousand pounds legally on Royal Court's spring ledger, and Sir Malcolm Aldridge cannot open a charity season insolvent Friday at five. {sc("M", "person_or_agent", "npc_alistair", 50, {"location": "sloane_square_pub", "emotional": "glacial_tactical_precision -> serene_surgical_checkmate", "knowledge_gained": "Received Owen Pritchard's right-of-reply call and openly abandoned Philippa Shaw to rely on Lindholm's £380K solvency vise"}, "Alistair Finch casually wrote off Philippa Shaw to expose the raw £380K solvency wall")}""",
        "",
        "JULIAN",
        "Thank you for the fair warning, Nadia; we will talk Friday. Sit down if you want a pint, Alistair, though you just confirmed two things without realizing it. First, Owen Pritchard's phone call rattled you enough to walk down Sloane Square in the rain yourself instead of sending solicitors. Second, you just threw Philippa Shaw under a London bus forty-eight hours before Sir Malcolm even opens her Belgravia retainer file. Tell Arthur Lindholm in Zurich that Broadway beat his ninety-two-percent vise at ninety-two-point-eight with zero discount codes, and forty-six hours is plenty of time to see what honest money looks like in Chelsea.",
        "",
        "Finch sets a single cream card flat beside Tessa's pint glass, his tone dry and utterly unhurried.",
        "",
        "ALISTAIR",
        "Bravo on the speech, Julian. Broadway needed thirty thousand dollars of ticket velocity; Sloane Square needs three hundred eighty thousand pounds cleared through Charity Commission audit by four-forty-five Friday afternoon. My card is for Tessa when Sir Malcolm reads her the bank balance tomorrow. Good evening.",
        "",
        "Finch turns cleanly into the Chelsea rain. Daniel stares hard at the untouched cream card as silence settles cold over the booth.",
        "",
        "DANIEL",
        f"""Hate to say it, Julian, but the bastard did not bluff one word. Exposing Philippa Shaw tomorrow cleans the boardroom and still leaves us three hundred eighty thousand pounds short. {sc("M", "person_or_agent", "npc_daniel", 25, {"emotional": "steady_protective_authorship -> stark_financial_dread", "knowledge_gained": "Realized Alistair Finch already wrote off Philippa Shaw and is betting wholly on Royal Court's £380K insolvency cutoff"}, "Daniel recognized that exposing the mole alone will not solve Friday's £380K solvency wall")}""",
    ])

    beat103 = {
        "turn_metadata": {
            "beat_id": 103,
            "scene_title": "Nadia's Warning & Finch's Counter-Move",
            "location_id": "sloane_square_pub",
            "in_world_timestamp": "2027-01-13T19:05:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 7:05 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 55 minutes",
            "calendar_check": "Advances monotonically +2h 55m from Beat 102 (Wednesday Jan 13 16:10:00Z -> 19:05:00Z).",
            "why_cut_here": "Weaves Season 1 Beat 35/43's NYT callback via Nadia Osei's verification call, then executes a chilling prestige-TV escalation: Alistair Finch does NOT panic over Philippa Shaw—he abandons her effortlessly and exposes the brutal second layer of Lindholm's trap (£380K cleared through Charity Commission audit by Friday 4:45 PM).",
            "dramaturgy_pulse": {
                "beat_function": "progressive_complication",
                "escalation_pattern": "narrowing_options",
                "mamet_test": {
                    "who_wants_what_from_whom": "Finch wants to break Tessa and Julian's morale by laying out the unbridgeable £380K math; Julian wants to keep Tessa and Daniel steady while hiding zero weakness.",
                    "what_if_they_fail": "Unmasking Philippa Shaw becomes a hollow moral victory that still kills Winter Quarters Friday at 5:00 PM.",
                    "why_now": "Only 46 hours remain until Friday 5:00 PM and banks close in less than two business days.",
                },
                "value_charge_flip": "momentum: forensic_breakthrough -> sobering_financial_checkmate",
                "active_opposition_and_clock": "£380,000 Charity Commission solvency threshold due Friday 4:45 PM GMT + Arthur Lindholm in Zurich.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Winning the moral and forensic battle against Philippa Shaw does not replace £380,000 in 46 hours. SHOULD: Unmasking corruption ought to save the play, yet charity law enforces hard arithmetic.",
            "pressure_and_dilemma": "Catching Philippa Shaw tomorrow strips Lindholm's cover story while simultaneously triggering the exact £380,000 funding cliff Finch designed.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone is boarding Montreal YUL Gate 54 in two hours unaware Finch just raised the wall to £380K.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "St. Mark's 94.1% Wednesday matinee proves Broadway's floor holds while London's funding wall looms.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Nadia Osei confirms Naomi Delgado hit 94.1% cleanly at Wednesday Broadway matinee.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Finch confirms Owen Pritchard rang him at 5:40 PM over the Curzon Street portal leak.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Holds intact; Julian stayed completely clean on Owen Pritchard's tape.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Broadway surplus grows quietly under Naomi's 94.1% Wednesday hold.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Exposing Philippa Shaw tomorrow satisfies the mole clause yet cannot erase the £380K solvency gap alone.",
                },
            ],
            "who_knows_what": {
                "npc_alistair": {
                    "knows": [
                        "Owen Pritchard called him at 5:40 PM about the 6:22 PM Curzon Street printer trail and cropped Donmar memo",
                        "Nadia Osei corroborated Julian's November NYT confession to Owen Pritchard",
                        "Philippa Shaw is now burned as a board asset, yet Lindholm's £380,000 facility legally binds Sir Malcolm",
                    ],
                    "falsely_believes": [
                        "Tessa and Julian have zero viable source to assemble £380,000 cleanly across two oceans in 46 hours",
                    ],
                    "hides": [
                        "That Arthur Lindholm is already flying from Zurich to London tomorrow night to deliver the coup de grace in person if needed",
                    ],
                    "must_not_know": [
                        "That Simone is boarding an overnight flight to London tonight and will spark Martha Rosen's transatlantic escrow idea tomorrow",
                    ],
                    "nested_tom": [
                        "Alistair believes watching Daniel realize £380,000 cannot be talked away will crack their unity before Thursday noon",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "Finch already sacrificed Philippa Shaw mentally and is relying completely on Sir Malcolm's £380K solvency mandate",
                        "Charity Commission auditors require conflict-free cleared funds by Friday 4:45 PM",
                    ],
                    "falsely_believes": [
                        "Arts Council UK alone can never bridge £380,000 in 46 hours",
                    ],
                    "hides": [
                        "Cold hollow fear realizing Finch's arithmetic on Royal Court's bank balance is completely accurate",
                    ],
                    "must_not_know": [
                        "That Martha Rosen's Week 8 Broadway surplus can cover £110,000 once structured cleanly",
                    ],
                    "nested_tom": [
                        "Tessa believes Sir Malcolm will force a suspension vote on Philippa tomorrow morning AND still hold the £380K guillotine over Winter Quarters",
                    ],
                },
            },
            "cause_and_effect": "Owen Pritchard calls both Nadia Osei and Alistair Finch after Beat 102 -> Because of that, Finch calmly walks into the Sloane Square pub, writes off Philippa Shaw on the spot, and drops the true £380K Charity Commission solvency vise onto Julian, Daniel, and Tessa -> Irreversible consequence: Unmasking the mole is no longer enough—they must solve a £380,000 capital crisis in 46 hours.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_alistair",
                    "obvious_cliche_reaction": "Storms in furious and threatens Julian with libel lawsuits.",
                    "original_chosen_reaction": "Strolls in dry and courteous, sacrifices Philippa Shaw effortlessly without a flicker of loyalty, and calmly recites Royal Court's real bank math.",
                    "new_light_reframe": "Elevates Finch into a chillingly realistic West End predator who wins with balance sheets, not temper tantrums.",
                    "voice_fingerprint_check": "Dry Mayfair patrician economy ('saved you forty-six wasted hours of euphoria').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold respect for how cleanly Finch pivoted from scandal defense straight to raw capital leverage.",
                    "whole_life_pressure": "46 hours left; needs to meet Hannah and Callum back at Royal Court tonight before banks open Thursday.",
                    "sensory_perceptions": {
                        "sight": "Alistair Finch's untouched cream business card lying stark beside Tessa's amber pint.",
                        "hearing": "Pub door closing softly behind Finch and Daniel's blunt concession.",
                        "touch_and_kinesthetics": "Cold glass condensation damping his thumb.",
                        "smell": "Malt beer, wet London wool, wood polish.",
                        "taste": "Bitter ale.",
                    },
                    "triggered_memories": ["Season 1 Beat 59 when Arthur Lindholm kept his $2.2M London money pulled even after Robert Gallagher's rave."],
                    "emotions": {
                        "surface_emotion": "composed_unblinking_grit",
                        "hidden_underlying_emotion": "sharp_realization_that_moral_victory_alone_will_lose_friday_five_pm",
                    },
                    "needs": ["Convene Daniel, Tessa, Hannah, and Callum tonight to map every realistic pound of £380,000"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_alistair",
                    "entity_type": "human",
                    "unconscious_effects": "Mild annoyance at Philippa's sloppy Curzon Street printing completely outweighed by satisfaction over Lindholm's airtight capital trap.",
                    "whole_life_pressure": "Arthur Lindholm arrives from Zurich at Farnborough private terminal tomorrow evening expecting clean execution.",
                    "sensory_perceptions": {
                        "sight": "Daniel's face going quiet the instant he heard 'three hundred eighty thousand pounds cleared by four-forty-five.'",
                        "hearing": "Julian answering without flinching even as the arithmetic landed hard.",
                        "touch_and_kinesthetics": "Dry cashmere collar warm around his neck.",
                        "smell": "Pub oak and cold Chelsea mist.",
                        "taste": "Dry gin.",
                    },
                    "triggered_memories": ["Watching two Mayfair charity trustees drop him after Nadia Osei's Beat 82 article—swearing never to underestimate press velocity again without holding the bank account too."],
                    "emotions": {
                        "surface_emotion": "effortless_civilized_poise",
                        "hidden_underlying_emotion": "quiet_respect_that_julian_never_took_the_bait_to_yell",
                    },
                    "needs": ["Let the £380,000 math grind them down overnight while briefing Arthur Lindholm"],
                    "intentions": "Step back to his waiting car on Sloane Street and text Zurich that Philippa is expendable.",
                    "internal_monologue": "Philippa is finished tomorrow morning, and Arthur will not shed a single franc over her. Let them stay up all night staring at three hundred eighty thousand pounds.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_philippa",
                    "entity_type": "human",
                    "unconscious_effects": "Cold rising alarm noticing Alistair Finch has not returned her 6:00 PM voicemail.",
                    "whole_life_pressure": "Preparing talking points for tomorrow's emergency Finance Committee while realizing Belgravia Cultural Holdings is publicly searchable.",
                    "sensory_perceptions": {
                        "sight": "Unanswered call log to Alistair Finch glowing starkly on her flat's marble counter.",
                        "hearing": "Quiet evening hum of Belgravia traffic.",
                        "touch_and_kinesthetics": "Cold stem of an untouched white-wine glass.",
                        "smell": "Scented beeswax candle.",
                        "taste": "Dry mineral water.",
                    },
                    "triggered_memories": ["Alistair assuring her over lunch at Brooks's Club that nobody at Royal Court ever reads Companies House footnotes."],
                    "emotions": {
                        "surface_emotion": "tight_controlled_poise",
                        "hidden_underlying_emotion": "chilling_realization_that_alistair_may_be_cutting_her_loose",
                    },
                    "needs": ["Prepare her fiercest institutional defense of Royal Court solvency before facing Sir Malcolm tomorrow"],
                    "intentions": "Stand on her solvency record rather than groveling if Tessa confronts her.",
                    "internal_monologue": "Alistair is not picking up, which means Owen Pritchard already rang him. Fine. If Tessa drags Belgravia in front of Malcolm tomorrow, I will not cry or apologize; I kept this building from going bankrupt.",
                    "offscreen_activity": "Realizes Alistair Finch is ignoring her evening calls after Owen Pritchard's inquiry and steels herself to defend her actions on hard institutional solvency grounds before Sir Malcolm tomorrow.",
                },
            ],
        },
        "screenplay_beat": {"script": script103},
        "player_handoff": {
            "active_dilemma": "Alistair Finch effortlessly wrote off Philippa Shaw and laid down the real checkmate: unmasking the mole tomorrow morning STILL leaves Royal Court £380,000 insolvent under Sir Malcolm's Friday 4:45 PM cutoff.",
            "prompt": "Return to Royal Court's empty stalls tonight with Daniel, Tessa, Hannah, and Callum to face the £380,000 wall head-on as Simone boards her Montreal-Heathrow flight.",
        },
    }

    # =========================================================================
    # BEAT 104: Wed Jan 13, 2027 - 21:40:00Z (+2 hours 35 minutes)
    # Royal Court Empty Stalls. Darkest pre-dawn strategic reckoning:
    # £380,000 wall vs. 43 hours left. Hannah & Callum refuse to quit;
    # Tessa sets tomorrow's 11:45 AM board ambush on Philippa; Simone's
    # YUL Gate 54 boarding photo lands on Julian's phone!
    # =========================================================================
    p104 = (
        "Two hours and thirty-five minutes later, at 9:40 PM GMT under Royal Court's lone ghost light in the empty "
        "downstairs stalls, I spread Tessa's autumn solvency sheets across three front-row seats beside Daniel, "
        "Hannah Doyle, Gareth Price, and Callum Reid, staring squarely at the brutal £380,000 gap Alistair Finch "
        "just threw in our teeth. When Tessa admits Royal Court's Arts Council match can only reach half that sum "
        "even in an emergency and Daniel concedes his Dramatists Guild threat can kill Winter Quarters without "
        "funding a single rehearsal week, my phone buzzes softly with Simone's boarding-pass photo from Montreal "
        "Gate Fifty-Four, and I lock tomorrow's two-step battle plan cleanly before midnight: "
        '"Finch is counting on us burning all of Thursday celebrating Philippa Shaw\'s suspension while the bank '
        "clock runs out at four-forty-five Friday. We do not give him that hour. Tomorrow at eleven-forty-five, "
        "Tessa, Gareth, Hannah, and I put Philippa's six-twenty-two Curzon Street log and her undeclared forty-"
        "five-thousand-pound Belgravia retainer straight in front of Sir Malcolm Aldridge in closed governance "
        "session so she loses her chair before noon and Owen Pritchard gets verified Charity Commission grounds. "
        "Then at one-fifteen sharp we solve the three hundred eighty thousand pounds openly, without begging one "
        "West End syndicate. Simone just boarded Heathrow from Montreal and lands at eight-forty-five tomorrow "
        'morning; everybody get six hours of real sleep, because Thursday decides whether this play lives."'
    )
    script104 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - EMPTY STALLS - NIGHT",
        "",
        "9:40 PM. A lone ghost light throws long pale shadows across bare boards. Tessa's balance sheets lie spread across three front-row seats before Julian, Daniel, Tessa, Hannah, Gareth, and Callum.",
        "",
        "TESSA",
        f"""I ran every Arts Council UK emergency reserve line twice after we left the pub, Julian. Even if Gareth gets Equity UK to co-sign a governance protection plea tomorrow afternoon, emergency match plus Chelsea independent patrons tops out near one hundred ninety thousand pounds. We are still one hundred ninety thousand short of replacing Arthur Lindholm's Zurich facility. {sc("W", "group_or_faction", "grp_production_equity", 50, {"resources": "royal_court_emergency_uk_ceiling_190k_leaving_190k_shortfall_against_lindholm_380k", "alert_level": "43h_remaining_dual_crisis_mole_and_380k_solvency_wall"}, "Tessa quantified the stark £190K capital gap remaining even after emergency Arts Council UK match")}""",
        "",
        "Daniel rubs his forehead once, folding his stamped Guild withdrawal envelope cleanly into his coat pocket.",
        "",
        "DANIEL",
        "And my Dramatists Guild threat is a demolition switch, not a bank loan. Pulling rights stops Alistair Finch from putting a house puppet on Winter Quarters, sure, yet it still leaves Hannah, Callum, and this whole company standing out on Sloane Square unemployed Friday evening.",
        "",
        "Callum Reid sits forward on the stage lip, elbows steady on his knees, eyeing the ghost light without a trace of defeat.",
        "",
        "CALLUM",
        f"""Then do not pull the switch tonight, Daniel. Put that Curzon Street trustee through Sir Malcolm's ceiling tomorrow before lunch, and give Tessa forty-eight hours to see who actually backs clean theater when a Mayfair bully tries to buy a charity board. {sc("M", "person_or_agent", "npc_callum", 25, {"emotional": "fierce_ensemble_defiance -> steady_unshakeable_grit"}, "Callum held ensemble morale firm against the £380K solvency wall")}""",
        "",
        "Julian's phone lights silently on his knee: a crisp photo of Montreal YUL Gate 54 under Simone's caption, 'Airborne. Touchdown Heathrow 8:45 AM. Save me black coffee.'",
        "",
        "JULIAN",
        "Finch is counting on us burning all of Thursday celebrating Philippa Shaw's suspension while the bank clock runs out at four-forty-five Friday. We do not give him that hour. Tomorrow at eleven-forty-five, Tessa, Gareth, Hannah, and I put Philippa's six-twenty-two Curzon Street log and her undeclared forty-five-thousand-pound Belgravia retainer straight in front of Sir Malcolm Aldridge in closed governance session so she loses her chair before noon and Owen Pritchard gets verified Charity Commission grounds. Then at one-fifteen sharp we solve the three hundred eighty thousand pounds openly, without begging one West End syndicate. Simone just boarded Heathrow from Montreal and lands at eight-forty-five tomorrow morning; everybody get six hours of real sleep, because Thursday decides whether this play lives.",
        "",
        "Hannah picks up her wool coat from Row One, pausing with one dry, unguarded smile.",
        "",
        "HANNAH",
        f"""Simone flying overnight from Montreal to sit inside Chelsea's mess? Good. Tell her from me she has better timing than half the producers in London. Eleven-forty-five sharp upstairs tomorrow, Julian. {sc("M", "person_or_agent", "npc_hannah", 25, {"social_relational": "warm_peer_respect_for_simone_ahead_of_london_meeting"}, "Hannah welcomed Simone's arrival while locking Thursday's 11:45 AM boardroom reckoning")}""",
    ])

    beat104 = {
        "turn_metadata": {
            "beat_id": 104,
            "scene_title": "The £380,000 Wall",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-01-13T21:40:00Z",
            "in_world_day_label": "Wednesday, Jan 13, 2027 | 9:40 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from Beat 103 (Wednesday Jan 13 19:05:00Z -> 21:40:00Z).",
            "why_cut_here": "Crystallizes Act III's midpoint financial wall (£190K UK ceiling vs. £380K Lindholm facility) with zero cheap miracles, locks Thursday's 11:45 AM governance showdown against Philippa Shaw and Sir Malcolm, and transitions cleanly into Simone's Thursday morning arrival in Chelsea.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Tessa need £190K beyond UK arts reserves in under 43 hours while executing Philippa's clean removal at 11:45 AM tomorrow.",
                    "what_if_they_fail": "Philippa gets suspended yet Royal Court still cancels Winter Quarters Friday at 5:00 PM.",
                    "why_now": "43 hours remain before Friday 5:00 PM and Simone's transatlantic flight just left Montreal.",
                },
                "value_charge_flip": "solvency_outlook: blind_hope -> stark_190k_shortfall_mapped_plainly",
                "active_opposition_and_clock": "43 hours to Friday 5:00 PM + £190K unbridged capital gap + tomorrow's 11:45 AM closed board governance session.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Emergency UK arts funds cap at £190K, leaving a £190K hole even after Philippa Shaw is exposed. SHOULD: Ensemble solidarity refuses to quit while searching for honest transatlantic capital.",
            "pressure_and_dilemma": "Daniel's Guild threat can destroy the show's hijacking, yet only real conflict-free cash by Friday 4:45 PM can actually save the production.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone's YUL Gate 54 boarding photo anchors Julian ahead of Thursday morning's reunion.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both cities remain tied under one open-door philosophy; London's £190K gap awaits a transatlantic answer.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado and Rafael take the St. Mark stage cleanly for Wednesday evening curtain in Manhattan.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Ready to anchor tomorrow's 11:45 AM governance confrontation with Sir Malcolm.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Ensemble solidarity stays intact under the ghost light with zero covert shortcuts.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Broadway Week 8 performance builds the exact clean surplus nobody in London has thought to tap yet.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Set for its decisive Thursday 11:45 AM boardroom unmasking of Philippa Shaw.",
                },
            ],
            "who_knows_what": {
                "npc_tessa": {
                    "knows": [
                        "Emergency UK Arts Council match plus Chelsea independent patrons maxes out at £190,000",
                        "Tomorrow at 11:45 AM they confront Sir Malcolm and Philippa Shaw with the 6:22 PM IP log and Belgravia £45K retainer",
                        "Simone is airborne from Montreal landing Heathrow 8:45 AM tomorrow",
                    ],
                    "falsely_believes": [
                        "Nobody on Broadway has spare capital in January after Martha's own bridge-loan scare",
                    ],
                    "hides": [
                        "Exhaustion pressing behind her eyes as she calculates how to tell twenty Chelsea stagehands their spring contracts might vanish",
                    ],
                    "must_not_know": [
                        "That Simone will connect Martha Rosen's Beat 59 playbook to Week 8's clean Broadway surplus tomorrow morning",
                    ],
                    "nested_tom": [
                        "Tessa believes Sir Malcolm will suspend Philippa immediately tomorrow yet still hold the £380K line like granite",
                    ],
                },
            },
            "cause_and_effect": "Alistair Finch exposes the £380K solvency checkmate in Beat 103 -> Because of that, Tessa audits Royal Court's emergency UK ceiling at £190K under the ghost light, leaving a £190K hole as Julian locks tomorrow's 11:45 AM board ambush -> Irreversible consequence: Thursday morning's reunion with Simone becomes the unexpected catalyst for solving the £190K gap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_daniel",
                    "obvious_cliche_reaction": "Gives a fiery speech swearing his Guild withdrawal will force Lindholm to blink.",
                    "original_chosen_reaction": "Admits bluntly that his Guild letter is a 'demolition switch, not a bank loan' that still leaves actors unemployed.",
                    "new_light_reframe": "Grounds institutional drama in real jobs, payroll, and unglamorous financial truth.",
                    "voice_fingerprint_check": "Plain-spoken, unsentimental playwright realism.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep quiet steadiness seeing Simone's Montreal boarding pass beside a wall of impossible numbers.",
                    "whole_life_pressure": "Needs real sleep before meeting Simone at his Chelsea flat at 10:00 AM and walking into Sir Malcolm's boardroom at 11:45 AM.",
                    "sensory_perceptions": {
                        "sight": "Simone's Gate 54 boarding message glowing warm on his phone under Royal Court's lone ghost light.",
                        "hearing": "Hannah's dry farewell echoing softly up the dark stalls aisle.",
                        "touch_and_kinesthetics": "Stiff paper balance sheets cool in his fingers.",
                        "smell": "Old Chelsea theater timber and damp rain.",
                        "taste": "Bitter ale fade.",
                    },
                    "triggered_memories": ["Standing under St. Mark's ghost light in Beat 28 realizing genuine ensemble work outlasts every trick."],
                    "emotions": {
                        "surface_emotion": "grave_unflinching_focus",
                        "hidden_underlying_emotion": "quiet_warmth_knowing_simone_is_already_over_the_atlantic",
                    },
                    "needs": ["Get through tonight rested, welcome Simone at 10 AM, and nail 11:45 AM in the boardroom"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp protective instinct over her building's crew and cast colliding with raw financial math.",
                    "whole_life_pressure": "Three calls to Arts Council UK directors waiting for 8:30 AM sharp tomorrow.",
                    "sensory_perceptions": {
                        "sight": "Three columns of crimson deficit figures sitting stark beneath the ghost light.",
                        "hearing": "Callum speaking up cleanly from the lip of the stage.",
                        "touch_and_kinesthetics": "Cold fingertips smoothing the curled corner of a ledger sheet.",
                        "smell": "Stage varnish and wool.",
                        "taste": "Dry tea.",
                    },
                    "triggered_memories": ["Taking over Royal Court four years ago swearing never to let private commercial money dictate her stage."],
                    "emotions": {
                        "surface_emotion": "embattled_practical_command",
                        "hidden_underlying_emotion": "fierce_gratitude_not_to_be_standing_alone_in_this_fight",
                    },
                    "needs": ["Lock Arts Council UK's £190K pledge by noon and strip Philippa Shaw of her Finance seat at 11:45 AM"],
                    "intentions": "Pack her ledger sheets cleanly and prepare Sir Malcolm's formal conflict dossier tonight.",
                    "internal_monologue": "One hundred ninety thousand pounds from Arts Council and Chelsea patrons. One hundred ninety thousand still missing before Friday four-forty-five. Still, watching Callum and Hannah stand on these boards makes quitting unthinkable.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, bright alertness buckling into a window seat over frozen Quebec runway lights.",
                    "whole_life_pressure": "Needs five solid hours of cabin sleep on AC864 so she steps off at Heathrow fresh and ready for Friday's return flight.",
                    "sensory_perceptions": {
                        "sight": "Snowplows sweeping yellow runway lights outside Montreal YUL Gate 54.",
                        "hearing": "Cabin doors arming cleanly before pushback.",
                        "touch_and_kinesthetics": "Heavy cashmere scarf wrapped warm around her throat to protect her voice in dry cabin air.",
                        "smell": "Clean jet cabin air and citrus hand cream.",
                        "taste": "Plain warm water.",
                    },
                    "triggered_memories": ["Watching Martha Rosen halve her producing royalty in Beat 59 rather than kneel to Arthur Lindholm."],
                    "emotions": {
                        "surface_emotion": "serene_focused_expectation",
                        "hidden_underlying_emotion": "warm_anticipation_of_stepping_into_julian_chelsea_kitchen_tomorrow_morning",
                    },
                    "needs": ["Protect her voice, get five hours of sleep, and land fresh in London at 8:45 AM"],
                    "intentions": "Switch her phone to airplane mode after sending Julian her Gate 54 note.",
                    "internal_monologue": "Naomi hit ninety-four-point-one at matinee, Claire signed off my Thursday recovery buffer, and in six hours I am drinking black coffee across from Julian in Chelsea.",
                    "offscreen_activity": "Boards Air Canada 864 overnight from Montreal YUL to London Heathrow while Naomi Delgado and Rafael hold Wednesday evening curtain at St. Mark.",
                },
            ],
        },
        "screenplay_beat": {"script": script104},
        "player_handoff": {
            "active_dilemma": "Royal Court's UK emergency ceiling stops at £190,000, leaving a stark £190,000 gap even after tomorrow's 11:45 AM boardroom confrontation with Philippa Shaw—while Simone is airborne across the Atlantic.",
            "prompt": "Jump ahead to Thursday morning at 10:10 AM GMT as Simone steps through Julian's Chelsea flat door off the Heathrow red-eye—and spots the transatlantic capital piece London missed.",
        },
    }

    return [(p101, beat101), (p102, beat102), (p103, beat103), (p104, beat104)]


def build_chunk_09_part_c() -> list[tuple[str, dict[str, Any]]]:
    """Beats 105-108: Simone Arrives in Chelsea, Unmasking Philippa Shaw, Planting the £380K Public-Ledger Escrow, Hannah & Simone Meet."""

    # =========================================================================
    # BEAT 105: Thu Jan 14, 2027 - 10:10:00Z (+12 hours 30 minutes)
    # Julian's Chelsea Rental Flat. Simone arrives off AC864 (YUL->LHR) fresh
    # and sharp; verifies Naomi hit 94.4% Wednesday night; spots Martha Rosen's
    # Beat 59 transatlantic surplus play on Tessa's balance sheets!
    # =========================================================================
    p105 = (
        "I jump ahead twelve hours and thirty minutes to Thursday morning, January 14, at 10:10 AM GMT as Simone "
        "steps straight through my Chelsea flat door off the overnight Heathrow flight, cheeks flushed from cold "
        "London air, tossing her Montreal wool scarf onto the hall hook before crossing into my arms for one "
        "long, unhurried embrace and warm mouth-to-mouth kiss with zero five-time-zone glass between us. Pouring "
        "two mugs of hot black coffee beside Tessa's red-inked £190,000 balance sheets on the kitchen table, I "
        "fill her in straight on Owen Pritchard's London Bridge grilling and Alistair Finch's pub ambush before "
        "heading to Sir Malcolm's eleven-forty-five boardroom: "
        '"Welcome to Chelsea, Simone. Naomi holding ninety-four-point-four last night bought us this morning '
        "cleanly. Here is where the math sits with thirty-one hours left: Gareth and Tessa have Philippa Shaw dead "
        "to rights on her six-twenty-two Curzon Street download and an undeclared forty-five-thousand-pound "
        "Belgravia retainer, so we strip her Finance seat at eleven-forty-five. The problem Alistair Finch walked "
        "into a pub to hand me last night is colder: Arts Council UK and independent Chelsea patrons max out at "
        "one hundred ninety thousand pounds, leaving us one hundred ninety thousand short of replacing Arthur "
        'Lindholm\'s Zurich guarantee by Friday four-forty-five. Tell me what I am too close to see."'
    )
    script105 = "\n".join([
        "INT. JULIAN'S CHELSEA RENTAL FLAT - MORNING",
        "",
        "10:10 AM. Pale winter sun hits the narrow kitchen table. Simone drops her overnight bag beside the radiator, crosses directly into Julian's warmth, and meets his mouth in a slow, steady kiss before pulling back with a wry smile over two steaming mugs.",
        "",
        "SIMONE",
        f"""Six hours over the Atlantic, black coffee waiting, and my phone says Naomi Delgado and Rafael hit ninety-four-point-four last night with zero sweat. Claire texted me to keep my feet up in London until tomorrow morning's eight-twenty-five Heathrow flight back for Friday curtain. {sc("M", "person_or_agent", "npc_simone", 50, {"location": "london_chelsea_flat", "emotional": "razor_loyal_transatlantic_parity -> warm_grounded_presence", "knowledge_gained": "Arrived in Chelsea on her contracted travel buffer after confirming Naomi Delgado and Rafael held St. Mark at 94.4% Wednesday night"}, "Simone arrived in Chelsea cleanly while Naomi Delgado held Broadway at 94.4%")}""",
        "",
        "JULIAN",
        "Welcome to Chelsea, Simone. Naomi holding ninety-four-point-four last night bought us this morning cleanly. Here is where the math sits with thirty-one hours left: Gareth and Tessa have Philippa Shaw dead to rights on her six-twenty-two Curzon Street download and an undeclared forty-five-thousand-pound Belgravia retainer, so we strip her Finance seat at eleven-forty-five. The problem Alistair Finch walked into a pub to hand me last night is colder: Arts Council UK and independent Chelsea patrons max out at one hundred ninety thousand pounds, leaving us one hundred ninety thousand short of replacing Arthur Lindholm's Zurich guarantee by Friday four-forty-five. Tell me what I am too close to see.",
        "",
        "Simone picks up Tessa's balance sheet, scanning the red column beside her warm coffee mug before tapping two crisp lines with her fingernail.",
        "",
        "SIMONE",
        f"""You are staring at London like New York is on another planet, Julian. Remember November nineteenth when Arthur Lindholm pulled two-point-two million and swore Broadway would fold? Martha Rosen cut her own producing royalty in half and built a clean domestic bridge out of real ticket velocity. St. Mark just cleared ninety-two-point-eight in Week Seven and opened Week Eight above ninety-four percent with zero discount codes; Martha has audited Broadway surplus sitting clean in operating reserve right now. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 25, {"activation_status": "firing", "intensity_level": "peer_strategic_insight_at_chelsea_kitchen_table"}, "Simone met Julian as a sharp peer over Tessa's balance sheet without crossing into stage control", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "Ring Martha Rosen and Robert Gallagher together right after you clean out Philippa Shaw at eleven-forty-five. If Martha rings-fences a clean Broadway co-production advance without touching our ninety-two-percent winter payroll, and you and Daniel subordinate your own London advances beside her in open Charity Commission escrow, Arthur Lindholm's three-hundred-eighty-thousand-pound wall cracks before teatime.",
        "",
        "She sets the balance sheet down and rests her warm palm briefly over his wrist across the table.",
        "",
        "SIMONE",
        f"""Go take Philippa Shaw's chair cleanly at eleven-forty-five. Tonight belongs to us once the ledgers close, no five time zones allowed. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "grave_unflinching_focus -> electrified_transatlantic_breakthrough", "knowledge_gained": "Realized Martha Rosen's audited Week 8 Broadway surplus plus subordinated author/director advances and Robert Gallagher's patron backing can close Royal Court's £190K gap"}, "Simone unlocked the transatlantic £380K counter-escrow architecture")}""",
    ])

    beat105 = {
        "turn_metadata": {
            "beat_id": 105,
            "scene_title": "Thirty Hours Across the Atlantic",
            "location_id": "london_chelsea_flat",
            "in_world_timestamp": "2027-01-14T10:10:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 10:10 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "12 hours 30 minutes",
            "calendar_check": "Advances monotonically +12h 30m from Beat 104 (Wednesday Jan 13 21:40:00Z -> Thursday Jan 14 10:10:00Z).",
            "why_cut_here": "Pays off Simone's overnight Montreal-Heathrow flight with warm grounded parity, confirms Naomi Delgado's 94.4% Wednesday night Broadway gross, invokes Season 1 Beat 59's Martha Rosen precedent to unlock the £380K transatlantic counter-escrow blueprint, and tees up both 11:45 AM's boardroom reckoning and tonight's Chelsea intimacy.",
            "dramaturgy_pulse": {
                "beat_function": "recognition",
                "escalation_pattern": "convergence",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants fresh eyes on the impossible £190K gap before facing Sir Malcolm; Simone wants to reconnect unguardedly and cut through London's tunnel vision.",
                    "what_if_they_fail": "They unmask Philippa Shaw at 11:45 AM with no financial counter-offer ready for Sir Malcolm's Friday 4:45 PM cutoff.",
                    "why_now": "Only 30 hours 35 minutes remain until Friday 4:45 PM escrow verification.",
                },
                "value_charge_flip": "capital_strategy: dead_end_wall -> viable_transatlantic_blueprint",
                "active_opposition_and_clock": "11:45 AM closed boardroom confrontation in 95 minutes + Friday 4:45 PM £380K escrow cutoff.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: London's team treated Broadway and Chelsea as separate wallets. SHOULD: Both cities survived Lindholm once by uniting clean ensemble economics across open ledgers.",
            "pressure_and_dilemma": "Tapping St. Mark's audited Week 8 surplus risks pulling Martha back into Arthur Lindholm's Broadway crosshairs unless every dollar stays legally ring-fenced.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone claims tonight strictly off-ledger once Thursday's institutional battles finish.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both halves of the Season 2 charter converge into one joint transatlantic counter-escrow strategy.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado and Rafael's 94.4% Wednesday night performance generates the exact clean Week 8 surplus Simone spots.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Prepared for 11:45 AM's closed boardroom presentation.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Holds clean ahead of 11:45 AM governance session and afternoon Act Two staging.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Simone insists any St. Mark advance must strictly protect the 92% winter floor and actor payroll.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Reaches its decisive unmasking test in 95 minutes.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Naomi Delgado and Rafael hit 94.4% Wednesday night on Broadway",
                        "Gareth and Tessa have Philippa Shaw's 6:22 PM Curzon Street IP log and £45K Belgravia retainer ready for 11:45 AM",
                        "Arts Council UK tops out at £190K, leaving a £190K gap against Lindholm's £380K facility",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm has no remaining legal hook over Martha Rosen's clean Week 8 Broadway surplus",
                    ],
                    "hides": [
                        "Warm quiet joy just sitting beside Julian in daylight without a screen separating them",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's Zurich counsel is ready to invoke Season 1's Paragraph 7 accounting audit covenant against Martha's surplus overnight",
                    ],
                    "nested_tom": [
                        "Simone believes Martha Rosen will leap at a chance to break Lindholm's London chokehold once her 92% floor stays ring-fenced",
                    ],
                },
            },
            "cause_and_effect": "Simone lands off AC864 in Chelsea and reads Tessa's Beat 104 balance sheets -> Because of that, she invokes Martha Rosen's Beat 59 precedent and connects Broadway's 94.4% Week 8 surplus to London's £190K gap -> Irreversible consequence: Julian walks into 11:45 AM's boardroom armed with both forensic proof and a live transatlantic financing blueprint.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Acts purely as romantic comfort telling Julian everything will magically work out.",
                    "original_chosen_reaction": "Kisses him cleanly with real warmth, then immediately dissects Tessa's balance sheet like a sharp Broadway veteran who lived through Beat 59.",
                    "new_light_reframe": "Honors Simone's full adult intelligence and parity while anchoring genuine tenderness.",
                    "voice_fingerprint_check": "Crisp, practical, warm West Village cadence.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Tension dropping straight out of his shoulders the moment Simone's warmth replaces four days of lonely Chelsea rain.",
                    "whole_life_pressure": "11:45 AM closed boardroom confrontation at Royal Court in ninety-five minutes.",
                    "sensory_perceptions": {
                        "sight": "Simone's dark hair tucked loosely behind her ear over Tessa's red balance sheet.",
                        "hearing": "Kettles cooling and Chelsea buses humming softly outside.",
                        "touch_and_kinesthetics": "Lingering warmth of her mouth and palm resting steady over his wrist.",
                        "smell": "Fresh black coffee and cold Heathrow wool.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Sitting across from Simone in Grove Street at Beat 62 realizing two unarmored minds see twice as far."],
                    "emotions": {
                        "surface_emotion": "warm_galvanized_clarity",
                        "hidden_underlying_emotion": "deep_unspoken_anchor_knowing_tonight_belongs_to_both_of_them",
                    },
                    "needs": ["Unmask Philippa Shaw cleanly at 11:45 AM and get Martha Rosen and Robert Gallagher on speaker at 1:15 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Mild jet-lag adrenaline sharpened cleanly by black coffee and the relief of touching Julian directly.",
                    "whole_life_pressure": "BA117 leaves Heathrow 8:25 AM tomorrow; needs to sleep properly tonight so her voice stays spotless for Friday Broadway curtain.",
                    "sensory_perceptions": {
                        "sight": "Red ink columns stacked beside two warm stoneware mugs in Julian's narrow London kitchen.",
                        "hearing": "Julian's steady voice explaining the 31-hour clock without a trace of self-pity.",
                        "touch_and_kinesthetics": "Warm wool sleeves pushed up; solid pulse steady under his wrist.",
                        "smell": "Coffee steam and Chelsea rain.",
                        "taste": "Hot black coffee.",
                    },
                    "triggered_memories": ["Watching Martha Rosen refuse Arthur Lindholm's London money in Beat 59 and cut her own check in half."],
                    "emotions": {
                        "surface_emotion": "crisp_affectionate_focus",
                        "hidden_underlying_emotion": "quiet_anticipation_of_slipping_into_royal_court_back_row_this_afternoon_to_watch_hannah_work",
                    },
                    "needs": ["Help crack the £190K puzzle cleanly and claim tonight completely off-clock"],
                    "intentions": "Send Julian off sharp for 11:45 AM and unpack quietly before joining the afternoon call.",
                    "internal_monologue": "Every single person in London forgot Martha Rosen has clean January surplus sitting on Forty-Fourth Street because Naomi and Rafael never blinked. Clean out Philippa at eleven-forty-five, then put Martha on speaker.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Buoyant, battle-tested producer swagger rising as Week 8 advance tracks above 94%.",
                    "whole_life_pressure": "5:10 AM EST in Manhattan; awake early reviewing St. Mark's overnight online ticket sales over black tea.",
                    "sensory_perceptions": {
                        "sight": "94.4% Wednesday close glowing green across her tablet screen.",
                        "hearing": "Early garbage trucks rumbling down West End Avenue.",
                        "touch_and_kinesthetics": "Warm fleece bathrobe sleeves; cold glass tablet edge.",
                        "smell": "Earl Grey tea and apartment radiator warmth.",
                        "taste": "Strong tea.",
                    },
                    "triggered_memories": ["Slashing her producing royalty in Beat 59 and swearing Arthur Lindholm would never own her calendar again."],
                    "emotions": {
                        "surface_emotion": "vindicated_sharp_energy",
                        "hidden_underlying_emotion": "fierce_readiness_to_strike_back_if_lindholm_tries_to_crush_julian_in_london",
                    },
                    "needs": ["Protect St. Mark's 92% winter floor while checking in on London's morning"],
                    "intentions": "Answer immediately when Julian and Tessa ring from Sloane Square after lunch.",
                    "internal_monologue": "Ninety-four-point-four on a freezing Wednesday night without one discount code. Let Arthur Lindholm chew on that in Zurich.",
                    "offscreen_activity": "Audits St. Mark's booming 94.4% Wednesday night gross from her Manhattan kitchen, unaware Julian and Tessa are about to call at 8:15 AM EST with a £110,000 transatlantic escrow proposal.",
                },
            ],
        },
        "screenplay_beat": {"script": script105},
        "player_handoff": {
            "active_dilemma": "Armed with Simone's transatlantic surplus blueprint AND Tessa's certified Belgravia conflict filings, Julian heads straight into Royal Court's 11:45 AM closed governance session to unmask Philippa Shaw before Sir Malcolm Aldridge.",
            "prompt": "Step into Royal Court's boardroom at 11:45 AM alongside Tessa Byrne, Gareth Price, and Hannah Doyle to confront Sir Malcolm Aldridge and Philippa Shaw with the 6:22 PM print tray and Belgravia retainer.",
        },
    }

    # =========================================================================
    # BEAT 106: Thu Jan 14, 2027 - 11:45:00Z (+1 hour 35 minutes)
    # Royal Court Boardroom. FRICTION BEAT (someone_behaves_badly: Philippa
    # Shaw defends her betrayal with chilling institutional pragmatism; Sir
    # Malcolm suspends her yet enforces the harsh Friday 4:45 PM £380K cutoff!).
    # =========================================================================
    p106 = (
        "I jump ahead one hour and thirty-five minutes to Thursday at 11:45 AM GMT inside Royal Court's closed "
        "upstairs boardroom, laying three clean sheets side by side across the polished oak between Sir Malcolm "
        "Aldridge and Philippa Shaw as Tessa Byrne, Gareth Price, and Hannah Doyle stand squarely beside me: "
        "Royal Court's Jan 5 IT log showing Philippa's 6:22 PM Curzon Street download, Daniel's comparison of the "
        "corporate duplex tray notch, and the certified Companies House filing showing Belgravia Cultural Holdings "
        "paid Philippa's consultancy forty-five thousand pounds undeclared. I keep my voice flat and calm, giving "
        "Sir Malcolm zero theatrical excuse to look away: "
        '"No anonymous tips, Sir Malcolm, and no tabloid games. Here are three primary records verified by Equity '
        "UK and Companies House. At six-twenty-two PM last Tuesday, Philippa Shaw downloaded Gareth Price's "
        "watermarked Entry Zero-Two-B sheet from her Curzon Street office, ran it through a Mayfair duplex tray, "
        "and placed it into Alistair Finch's hands alongside a cropped copy of Hannah Doyle's 2023 Donmar memo. "
        "Three months earlier, her consultancy billed forty-five thousand pounds to Belgravia Cultural Holdings, "
        "where Alistair Finch sits on the advisory board, with zero disclosure on Royal Court's charity register. "
        "Owen Pritchard at the London Sunday Times awaits Charity Commission confirmation before Friday at five. "
        'Under the law you practiced for forty years, Sir Malcolm, what is your ruling on your Finance Vice-Chair?"'
    )
    script106 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM - LATE MORNING",
        "",
        "11:45 AM. Winter glare cuts across polished oak. Julian sets three certified pages flat between Sir Malcolm Aldridge and Philippa Shaw as Tessa, Gareth Price, and Hannah Doyle hold steady opposite them.",
        "",
        "JULIAN",
        "No anonymous tips, Sir Malcolm, and no tabloid games. Here are three primary records verified by Equity UK and Companies House. At six-twenty-two PM last Tuesday, Philippa Shaw downloaded Gareth Price's watermarked Entry Zero-Two-B sheet from her Curzon Street office, ran it through a Mayfair duplex tray, and placed it into Alistair Finch's hands alongside a cropped copy of Hannah Doyle's 2023 Donmar memo. Three months earlier, her consultancy billed forty-five thousand pounds to Belgravia Cultural Holdings, where Alistair Finch sits on the advisory board, with zero disclosure on Royal Court's charity register. Owen Pritchard at the London Sunday Times awaits Charity Commission confirmation before Friday at five. Under the law you practiced for forty years, Sir Malcolm, what is your ruling on your Finance Vice-Chair?",
        "",
        "Sir Malcolm reads the Companies House sheet twice, his aristocratic face draining pale as he turns slowly toward Philippa Shaw.",
        "",
        "SIR MALCOLM",
        "Philippa. Tell me straight: did you take forty-five thousand pounds from Alistair Finch's trust and transmit an Equity UK minutes document out of our trustee portal?",
        "",
        "Philippa Shaw does not flinch, weep, or drop her gaze. She folds her hands cleanly atop the oak table and answers with cool, cutting institutional certainty.",
        "",
        "PHILIPPA",
        f"""Yes, Malcolm, I did, and if I had to sit through another autumn balance-sheet meeting watching Tessa gamble a seventy-year Chelsea institution on an American director with a Donmar file and an uninsurable playwright, I would do it again. Belgravia paid me for corporate patronage consulting last October; Arthur Lindholm brought us three hundred eighty thousand pounds of solvent capital when Arts Council UK left us bleeding. I let the Sunday Times read his own real signature. Call it a breach if you like; I call it keeping the doors open past Easter. {sc("M", "person_or_agent", "npc_philippa", 100, {"emotional": "silk_gloved_deflection -> defiant_unrepentant_pragmatism", "social_relational": "admitted_entry_02b_leak_and_undeclared_45k_retainer_before_board_chair"}, "Philippa Shaw owned the Entry 02-B leak unapologetically on hard solvency grounds")}""",
        "",
        "Hannah steps forward one quiet inch, her voice icy and razor-clear.",
        "",
        "HANNAH",
        "You stole my union floor veto and chopped the closing paragraph off my 2023 record to sell a West End rival our spring stage, Philippa. That is not stewardship; that is treason against every actor who walks on these boards.",
        "",
        "Sir Malcolm stands rigidly, sliding Philippa's board binder three inches away from her place.",
        "",
        "SIR MALCOLM",
        f"""Enough. Under Clause Nine of Royal Court's Charity Articles, Philippa Shaw is suspended from the Finance Committee and Board of Trustees effective immediately, and our secretary will notify the Charity Commission before two o'clock. {sc("M", "person_or_agent", "npc_sir_malcolm", 75, {"emotional": "stung_reluctant_compliance -> shaken_rigid_institutional_duty", "cognitive_beliefs": "False belief shattered: Finance Vice-Chair Philippa Shaw deliberately leaked Entry 02-B while holding an undeclared £45K Finch retainer", "knowledge_gained": "Suspended Philippa Shaw immediately and notified the Charity Commission"}, "Sir Malcolm suspended Philippa Shaw cleanly upon verified statutory proof")}""",
        f"""Do not mistake governance for arithmetic, however, Tessa and Julian. Suspending Philippa does not manufacture three hundred eighty thousand pounds. Unless a verified, conflict-free replacement escrow clears my external auditors by four-forty-five tomorrow afternoon, Charity law still binds me to honor Zurich's facility or cancel Spring 2027 at five o'clock sharp. {sc("N", "rule_or_effect", "trg_boardroom_watermark_audit_pact", 75, {"activation_status": "firing", "intensity_level": "board_mole_unmasked_and_suspended_29h_solvency_countdown_remaining"}, "Clean-hands unmasking succeeded yet Sir Malcolm locked the 4:45 PM £380K escrow threshold firmly", trigger_id="trg_boardroom_watermark_audit_pact", targets=["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"])}""",
    ])

    beat106 = {
        "turn_metadata": {
            "beat_id": 106,
            "scene_title": "The 6:22 PM Print Tray",
            "location_id": "royal_court_boardroom",
            "in_world_timestamp": "2027-01-14T11:45:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 11:45 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 35 minutes",
            "calendar_check": "Advances monotonically +1h 35m from Beat 105 (Thursday Jan 14 10:10:00Z -> 11:45:00Z).",
            "why_cut_here": "Delivers Act III's grounded, zero-cartoon boardroom unmasking: Philippa Shaw owns her betrayal without groveling, Sir Malcolm immediately suspends her and notifies the Charity Commission (giving Owen Pritchard verified proof!), yet Sir Malcolm enforces the unforgiving Friday 4:45 PM £380K replacement escrow guillotine.",
            "dramaturgy_pulse": {
                "beat_function": "climax",
                "escalation_pattern": "role_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Tessa, Gareth, and Hannah want Sir Malcolm to remove Philippa Shaw and notify the Charity Commission immediately; Sir Malcolm wants strict statutory solvency by Friday 4:45 PM.",
                    "what_if_they_fail": "Philippa stays on Finance and Owen Pritchard prints 'Same Director, Same Cage' uncontested.",
                    "why_now": "Charity Commission notification must file before 2:00 PM so Owen Pritchard gets verified proof and Tessa has 29 hours left for the escrow.",
                },
                "value_charge_flip": "boardroom_control: compromised_mole_in_power -> mole_suspended_yet_380k_guillotine_locked",
                "active_opposition_and_clock": "29 hours until Sir Malcolm's Friday 4:45 PM Charity Commission escrow verification cutoff.",
                "someone_behaves_badly": "Philippa Shaw coldly refuses to apologize for leaking a union log and taking £45K undeclared, declaring 'I would do it again' to keep the building solvent, while Sir Malcolm refuses to celebrate and immediately locks a merciless 4:45 PM solvency cutoff.",
            },
            "core_problem": "IS: Unmasking Philippa Shaw wins governance and the Sunday Times proof, yet triggers the exact £380K cliff Alistair Finch predicted. SHOULD: Now Julian and Tessa must build a conflict-free £380K counter-escrow in 29 hours.",
            "pressure_and_dilemma": "They have won the right to compete on open ledger terms—meaning every pound must now clear external charity audit before Friday 4:45 PM.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone's Chelsea kitchen insight immediately powers Beat 107's 1:15 PM transatlantic financing call.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Philippa's removal clears Royal Court's governance, leaving Lindholm's £380K money as the final wall.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Broadway holds steady in New York as Martha awaits London's 1:15 PM call.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Watermarked open-minutes protocol vindicated completely by Philippa's immediate suspension.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah directly confronts the trustee who stole her union veto and cropped her 2023 memo.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Ready to supply the audited Week 8 Broadway surplus piece at 1:15 PM.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Primary clean-hands mandate achieved: mole unmasked and suspended with zero anonymous leaks; 4:45 PM solvency battle remains live.",
                },
            ],
            "who_knows_what": {
                "npc_sir_malcolm": {
                    "knows": [
                        "Philippa Shaw admitted downloading Entry 02-B at 6:22 PM, leaking it to Finch, and holding an undeclared £45,000 Belgravia retainer",
                        "He suspended Philippa Shaw effective immediately and ordered Charity Commission filing before 2:00 PM",
                        "Tessa and Julian have until Friday 4:45 PM to place a verified £380,000 conflict-free escrow before external auditors",
                    ],
                    "falsely_believes": [
                        "Tessa and Julian cannot possibly assemble £380,000 conflict-free across two continents in 29 hours",
                    ],
                    "hides": [
                        "Deep personal mortification that a trusted City colleague used his boardroom behind his back",
                    ],
                    "must_not_know": [
                        "That Martha Rosen, Robert Gallagher, Daniel, and Julian are about to assemble all £380,000 in 90 minutes",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Julian conducted himself with surprising restraint compared to his 2023 reputation",
                    ],
                },
                "npc_philippa": {
                    "knows": [
                        "She has been suspended immediately from Royal Court's Board and Finance Committee with Charity Commission notification pending",
                        "Alistair Finch already abandoned her last night and Sir Malcolm still requires £380,000 by Friday 4:45 PM",
                    ],
                    "falsely_believes": [
                        "Her solvency argument will still be vindicated when Tessa fails to raise £380,000 by tomorrow afternoon",
                    ],
                    "hides": [
                        "Bitter sting realizing Alistair Finch never even warned her Owen Pritchard had the Curzon Street IP",
                    ],
                    "must_not_know": [
                        "That Julian and Tessa are already calling Martha Rosen in New York at 1:15 PM",
                    ],
                    "nested_tom": [
                        "Philippa believes Sir Malcolm secretly agrees with her solvency math even while suspending her under Clause Nine",
                    ],
                },
            },
            "cause_and_effect": "Julian, Tessa, Gareth, and Hannah confront Sir Malcolm and Philippa Shaw cleanly with certified Companies House and IT proof -> Because of that, Philippa confesses unapologetically and Sir Malcolm suspends her immediately with Charity Commission filing -> Irreversible consequence: Owen Pritchard gets verified proof to flip his Sunday front page, while Sir Malcolm locks a merciless Friday 4:45 PM £380K escrow deadline.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_philippa",
                    "obvious_cliche_reaction": "Breaks down weeping or shrieks melodramatically like a soap villain.",
                    "original_chosen_reaction": "Folds her hands calmly on the oak and owns her act with chilling, plausible City-charity pragmatism ('I call it keeping the doors open past Easter').",
                    "new_light_reframe": "Elevates the moral conflict far above good-vs-evil melodrama.",
                    "voice_fingerprint_check": "Unflinching Mayfair corporate poise even in disgrace.",
                },
                {
                    "character_id": "npc_sir_malcolm",
                    "obvious_cliche_reaction": "Apologizes profusely and instantly cancels Lindholm's guarantee on the spot.",
                    "original_chosen_reaction": "Executes Clause Nine suspension instantly out of real legal honor, then states the cold £380K charity-audit cutoff without softening a syllable.",
                    "new_light_reframe": "Preserves real institutional tension right into Beat 107's financing race.",
                    "voice_fingerprint_check": "Severe, exact retired-solicitor rigor ('Do not mistake governance for arithmetic').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Cold respect for Sir Malcolm's immediate statutory honor paired with sharp adrenaline for the 1:15 PM transatlantic financing call.",
                    "whole_life_pressure": "29 hours until Friday 4:45 PM; Martha Rosen and Robert Gallagher are scheduled for speaker in ninety minutes.",
                    "sensory_perceptions": {
                        "sight": "Sir Malcolm sliding Philippa's leather board binder crisply three inches away across polished oak.",
                        "hearing": "Philippa's cool, unrepentant voice defending solvency over union law.",
                        "touch_and_kinesthetics": "Plain stitched notebook resting quiet inside his wool jacket pocket.",
                        "smell": "Beeswax polish and rain-washed London air.",
                        "taste": "Plain coffee.",
                    },
                    "triggered_memories": ["Season 1 Beat 45 watching Peter Halvorsen concede defeat with dry dignity rather than a meltdown."],
                    "emotions": {
                        "surface_emotion": "grave_measured_command",
                        "hidden_underlying_emotion": "fierce_urgency_to_build_the_380k_counter_escrow_before_lindholm_reacts",
                    },
                    "needs": ["Send Owen Pritchard the Charity Commission suspension confirmation and assemble all £380K cleanly at 1:15 PM"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_sir_malcolm",
                    "entity_type": "human",
                    "unconscious_effects": "Deep Victorian-City pride bruised badly by Philippa's deception yet fiercely anchored in statutory duty.",
                    "whole_life_pressure": "Must summon Royal Court's external auditors by 2:00 PM and brief the Charity Commission cleanly before Owen Pritchard prints.",
                    "sensory_perceptions": {
                        "sight": "Belgravia Cultural Holdings printed cleanly beside Alistair Finch's name.",
                        "hearing": "Philippa saying 'I would do it again' without a flicker of shame.",
                        "touch_and_kinesthetics": "Cold leather edge of her board binder sliding under his knuckles.",
                        "smell": "Old mahogany and crisp ink.",
                        "taste": "Dry bitterness.",
                    },
                    "triggered_memories": ["Four decades at Lincoln's Inn teaching juniors that undeclared conflicts destroy institutions faster than debt."],
                    "emotions": {
                        "surface_emotion": "stern_unbending_duty",
                        "hidden_underlying_emotion": "deep_betrayed_disgust_at_philippa_combined_with_grudging_respect_for_julian_clean_proof",
                    },
                    "needs": ["File Clause Nine suspension by 2:00 PM and verify whether Tessa can actually deliver £380K cleanly by tomorrow 4:45 PM"],
                    "intentions": "Dismiss Philippa immediately and instruct the board secretary to alert Royal Court's external auditors.",
                    "internal_monologue": "Forty-five thousand pounds undeclared from Alistair Finch's circle right under my nose. She leaves this building today. Still, charity law is charity law: bring me three hundred eighty thousand pounds clean by four-forty-five tomorrow, Tessa, or I cannot vote yes.",
                },
                {
                    "character_id": "npc_philippa",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce aristocratic pride refusing to give Hannah Doyle or Julian the spectacle of tears.",
                    "whole_life_pressure": "Must alert her Curzon Street legal counsel before the Charity Commission filing hits Owen Pritchard's desk.",
                    "sensory_perceptions": {
                        "sight": "Her board binder sitting three inches beyond her fingertips on the oak.",
                        "hearing": "Hannah Doyle calling her act treason against every actor on Sloane Square's boards.",
                        "touch_and_kinesthetics": "Warm silk cuffs straight at her wrists; posture upright.",
                        "smell": "Beeswax polish and bergamot.",
                        "taste": "Dry air.",
                    },
                    "triggered_memories": ["Alistair Finch ignoring her voicemail last night the moment Owen Pritchard rang him."],
                    "emotions": {
                        "surface_emotion": "icy_unbowed_defiance",
                        "hidden_underlying_emotion": "cold_fury_at_alistair_finch_for_leaving_her_holding_the_bag",
                    },
                    "needs": ["Walk out of Sloane Square with dignity intact and contain damage at her consultancy"],
                    "intentions": "Stand calmly, collect her coat, and leave the boardroom without looking back.",
                    "internal_monologue": "Enjoy your moral triumph while it lasts, Tessa. Come four-forty-five tomorrow, Arthur Lindholm still holds the only three hundred eighty thousand pounds in Chelsea.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Glacial Zurich precision preparing his private jet hop to Farnborough with zero emotional attachment to Philippa Shaw.",
                    "whole_life_pressure": "Board seat review in Zurich finished at noon; Farnborough slot cleared for 7:00 PM GMT arrival in London.",
                    "sensory_perceptions": {
                        "sight": "His private counsel's Season 1 St. Mark Paragraph 7 accounting audit rider highlighted neatly on his leather folio.",
                        "hearing": "Quiet hum of his Bahnhofstrasse office heating.",
                        "touch_and_kinesthetics": "Heavy silver pen resting against crisp Swiss bond paper.",
                        "smell": "Espresso and cold Alpine air.",
                        "taste": "Bitter ristretto.",
                    },
                    "triggered_memories": ["Signing St. Mark's November Paragraph 7 escrow clause knowing Martha Rosen would someday try to leverage Broadway surplus overseas."],
                    "emotions": {
                        "surface_emotion": "serene_calculating_patience",
                        "hidden_underlying_emotion": "cold_determination_never_to_let_julian_win_london_outside_his_terms",
                    },
                    "needs": ["Monitor whether Tessa tries to tap Martha Rosen's Broadway surplus and strike instantly if she does"],
                    "intentions": "Put his New York commercial counsel on standby for an overnight Paragraph 7 Broadway surplus freeze notice.",
                    "internal_monologue": "Alistair says Philippa is done before noon. Expected. If Tessa and Julian stay inside London, they cap at one hundred ninety thousand. If they dare reach for Martha Rosen's Broadway surplus, Paragraph Seven locks that wire cold before dawn.",
                    "offscreen_activity": "Places his New York counsel on standby to monitor St. Mark's Paragraph 7 accounting ledger before flying from Zurich to London for Friday's endgame.",
                },
            ],
        },
        "screenplay_beat": {"script": script106},
        "player_handoff": {
            "active_dilemma": "Philippa Shaw is suspended effective immediately with Charity Commission notification filed before 2:00 PM (handing Owen Pritchard verified proof!), yet Sir Malcolm locked an unforgiving Friday 4:45 PM £380,000 conflict-free escrow cutoff.",
            "prompt": "Move straight to Tessa's office at 1:15 PM GMT to connect Martha Rosen, Greg Okafor, and Robert Gallagher on speaker and plant trg_transatlantic_arts_escrow_counteroffer.",
        },
    }

    # =========================================================================
    # BEAT 107: Thu Jan 14, 2027 - 13:15:00Z (+1 hour 30 minutes)
    # Tessa's Office. PLANTING TRIGGER #2 (trg_transatlantic_arts_escrow_counteroffer)
    # & SEASON 1 BEATS 56 & 59 CALLBACK!
    # £190K UK Arts Council + Gallagher Chelsea patrons + £110K Martha Rosen
    # audited Week 8 Broadway surplus + £80K Julian & Daniel subordinated advances!
    # =========================================================================
    p107 = (
        "Ninety minutes later inside Tessa Byrne's cramped Sloane Square office, with Gareth Price's Equity UK "
        "seal beside Sir Malcolm's stamped Clause Nine suspension notice already emailed to Owen Pritchard, I "
        "connect Martha Rosen in Manhattan, senior critic Robert Gallagher, and Actors' Equity deputy Greg Okafor "
        "onto speaker alongside Tessa, Daniel, Hannah Doyle, and Simone, laying out every exact pound of a Public-"
        "Ledger Three-Hundred-Eighty-Thousand-Pound Replacement Escrow before Friday at four-forty-five: "
        '"Philippa Shaw is out and the Charity Commission filing just hit Owen Pritchard\'s desk, Martha, Robert, '
        "Greg. Now we have twenty-seven hours and thirty minutes to clear three hundred eighty thousand pounds "
        "conflict-free past Sir Malcolm's external auditors. Tessa locked one hundred ninety thousand from Arts "
        "Council UK and independent Chelsea patrons, and Robert, your offer to co-chair an open-ledger craft "
        "evening seals the last twenty thousand of that UK tranche today. Martha, you beat Arthur Lindholm once "
        "on November nineteenth by cutting your royalty in half; Week Eight on Broadway just hit ninety-four-"
        "point-four with zero discounts. Put one hundred ten thousand pounds of audited St. Mark surplus into a "
        "strictly ring-fenced transatlantic co-production advance that never touches our ninety-two-percent "
        "winter payroll, and Daniel and I will place eighty thousand pounds of our own subordinated first-"
        "recoupment advances into open Charity Commission escrow right beside yours. Three tranches, zero secret "
        'side deals, every pound audited in daylight before four-forty-five tomorrow. Are we in?"'
    )
    script107 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - TESSA'S OFFICE - AFTERNOON",
        "",
        "1:15 PM. Stacked playscripts crowd Tessa's desk around a glowing speakerphone. Julian, Tessa, Daniel, Hannah, Gareth, and Simone gather close as Martha Rosen, Robert Gallagher, and Greg Okafor listen live.",
        "",
        "JULIAN",
        f"""Philippa Shaw is out and the Charity Commission filing just hit Owen Pritchard's desk, Martha, Robert, Greg. Now we have twenty-seven hours and thirty minutes to clear three hundred eighty thousand pounds conflict-free past Sir Malcolm's external auditors. Tessa locked one hundred ninety thousand from Arts Council UK and independent Chelsea patrons, and Robert, your offer to co-chair an open-ledger craft evening seals the last twenty thousand of that UK tranche today. Martha, you beat Arthur Lindholm once on November nineteenth by cutting your royalty in half; Week Eight on Broadway just hit ninety-four-point-four with zero discounts. Put one hundred ten thousand pounds of audited St. Mark surplus into a strictly ring-fenced transatlantic co-production advance that never touches our ninety-two-percent winter payroll, and Daniel and I will place eighty thousand pounds of our own subordinated first-recoupment advances into open Charity Commission escrow right beside yours. Three tranches, zero secret side deals, every pound audited in daylight before four-forty-five tomorrow. Are we in? {sc("N", "rule_or_effect", "trg_transatlantic_arts_escrow_counteroffer", 100, {"name": "The Public-Ledger £380K Replacement Escrow", "activation_status": "active", "condition": "Requires Tessa Byrne, Martha Rosen, Daniel, and Julian to clear a fully transparent, conflict-free £380,000 replacement guarantee before Friday Jan 15 at 4:45 PM GMT (£190,000 Arts Council UK & independent Chelsea patrons backed by Robert Gallagher's open craft evening, £110,000 St. Mark audited Week 8 Broadway surplus co-production advance signed by Martha Rosen, and £80,000 Daniel & Julian subordinated first-recoupment playwright/director royalty escrow). If even £1 falls short or fails Sir Malcolm's Charity Commission conflict audit by Friday 4:45 PM, Lindholm's Zurich facility stands and Winter Quarters is cancelled at 5:00 PM.", "exceptions": ["Written 24-hour Charity Commission clearing delay certified by Royal Court's external auditors", "Force majeure international bank wire halt"], "hard_invariants": ["Forbids replacing Lindholm's Zurich leverage with hidden Broadway cross-subsidies that endanger St. Mark's 92% winter floor or actor payroll; every pound sits in open ledger view"], "intensity_driver": "27_5h_race_to_clear_380k_three_tranche_public_escrow", "cooldown_or_timer_hours": 27.5}, "Julian, Tessa, Martha, Daniel, and Gallagher locked the three-tranche £380K Public-Ledger Replacement Escrow", trigger_id="trg_transatlantic_arts_escrow_counteroffer", targets=["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"])}""",
        "",
        "A crisp, fierce laugh cracks across the Atlantic from Martha Rosen's speaker line.",
        "",
        "MARTHA (V.O.)",
        f"""Arthur Lindholm thinks he can lose Forty-Fourth Street on Sunday and buy Chelsea behind my back on Tuesday? Not on my watch. Greg Okafor just audited our Week Eight cushion right beside my bookkeeper: one hundred ten thousand pounds moves cleanly out of post-floor Broadway surplus without touching one dime of Naomi's marquee or our ninety-two-percent reserve. I am wiring it to Royal Court's Charity Commission escrow desk at three PM New York time. {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "galvanized_accountable_grit -> fierce_transatlantic_defiance", "knowledge_gained": "Committed £110,000 from St. Mark's audited post-floor Week 8 surplus into Royal Court's transparent escrow"}, "Martha invoked Beat 59's grit and committed £110K ring-fenced Broadway surplus to save London")}""",
        "",
        "Robert Gallagher's dry, gravelly critical voice follows steadily over the conference bridge.",
        "",
        "GALLAGHER (V.O.)",
        f"""Count me in for the Chelsea patrons' craft evening, Tessa, strictly because every penny sits in daylight. I sat in Row Four in November and watched honest actors outlive a billionaire's leash; London deserves the same air. {sc("M", "person_or_agent", "npc_gallagher", 25, {"knowledge_gained": "Agreed to co-chair an open-ledger Chelsea patrons craft evening completing Tessa's £190K UK tranche"}, "Robert Gallagher lent his open critical authority to complete Tessa's £190K UK match")}""",
        "",
        "Daniel signs his £40,000 subordinated advance pledge cleanly beside Julian's £40,000 sheet and slides both straight into Tessa's leather escrow folder.",
        "",
        "DANIEL",
        f"""Forty thousand from my playwright advance, forty thousand from Julian's director stream, subordinated behind cast salaries. Eighty thousand locked. {sc("M", "person_or_agent", "npc_daniel", 50, {"emotional": "stark_financial_dread -> galvanized_all_in_authorship"}, "Daniel subordinated £40K of his own Winter Quarters advance into open escrow beside Julian")}""",
        "",
        "TESSA",
        f"""Three hundred eighty thousand pounds in open Charity Commission escrow, zero Zurich hooks, zero secret side letters. Gareth and I walk the draft deeds to Sir Malcolm's auditors right now, and Julian, get back downstairs at five-thirty because Hannah and Callum still have Act Two waiting. {sc("M", "person_or_agent", "npc_tessa", 50, {"emotional": "razor_alert_focus -> electric_defiant_momentum"}, "Tessa assembled the full £380K counter-escrow for external Charity Commission audit")}""",
    ])

    beat107 = {
        "turn_metadata": {
            "beat_id": 107,
            "scene_title": "The Public-Ledger £380,000 Counter-Escrow",
            "location_id": "royal_court_tessa_office",
            "in_world_timestamp": "2027-01-14T13:15:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 1:15 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "1 hour 30 minutes",
            "calendar_check": "Advances monotonically +1h 30m from Beat 106 (Thursday Jan 14 11:45:00Z -> 13:15:00Z; 8:15 AM EST in New York).",
            "why_cut_here": "Plants Chunk 09's second intricate conditional trigger (trg_transatlantic_arts_escrow_counteroffer) colliding Broadway's Cure Compact and London's Open-Door Charter, executes concrete Season 1 Beats 56 & 59 callbacks via Robert Gallagher and Martha Rosen, and puts Martha's £110,000 international wire directly in motion—setting up Arthur Lindholm's devastating overnight Paragraph 7 counter-strike in Beat 110.",
            "dramaturgy_pulse": {
                "beat_function": "reversal",
                "escalation_pattern": "expanding_scope",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Tessa want Martha Rosen, Robert Gallagher, and Daniel to assemble £380,000 conflict-free before Friday 4:45 PM; Martha wants St. Mark's 92% winter floor strictly ring-fenced.",
                    "what_if_they_fail": "Even £1 short voids the counter-escrow and hands Spring 2027 to Arthur Lindholm.",
                    "why_now": "Only 27.5 hours remain and transatlantic bank wires take overnight clearing.",
                },
                "value_charge_flip": "solvency_balance: hopeless_190k_hole -> full_380k_escrow_assembled_in_daylight",
                "active_opposition_and_clock": "27.5-hour international bank clearing clock until Friday 4:45 PM + Arthur Lindholm monitoring Broadway's Paragraph 7 ledger from Zurich.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Assembling £380,000 cleanly across two oceans requires Julian, Daniel, and Martha to put real personal and Broadway surplus skin on the table. SHOULD: Honest independent theater survives only when its makers back their own rooms openly.",
            "pressure_and_dilemma": "Wiring £110,000 from St. Mark's Broadway surplus rescues London cleanly—yet unknowingly exposes that exact wire to Arthur Lindholm's remaining Season 1 Paragraph 7 audit hook.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone watches quietly as her kitchen-table blueprint locks into real signed escrow.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Unites St. Mark and Royal Court into one open-ledger transatlantic alliance against Lindholm.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Martha explicitly protects Naomi Delgado's marquee and payroll inside the ring-fenced advance.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Every pound of the £380K counter-escrow sits in open Charity Commission view.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Tessa sends Julian right back onto the rehearsal floor at 5:30 PM so the actual play stays center stage.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Collides live with the new escrow: Greg Okafor verifies Week 8 surplus is strictly post-floor before Martha wires £110K.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Sir Malcolm's Clause Nine suspension notice has already been transmitted cleanly to Owen Pritchard.",
                },
            ],
            "who_knows_what": {
                "npc_martha": {
                    "knows": [
                        "Philippa Shaw was suspended immediately and Royal Court needs £380K cleared by Friday 4:45 PM",
                        "Greg Okafor verified St. Mark's post-floor Week 8 surplus can ring-fence £110,000 cleanly without touching actor payroll or the 92% floor",
                        "She is initiating the £110,000 international wire at 3:00 PM EST today",
                    ],
                    "falsely_believes": [
                        "Arthur Lindholm's November Paragraph 7 Broadway audit clause has zero power over post-floor co-production advances",
                    ],
                    "hides": [
                        "Fierce delight at sticking a second sharp knife into Arthur Lindholm's smug balance sheet",
                    ],
                    "must_not_know": [
                        "That Lindholm's New York counsel will slap an emergency overnight Paragraph 7 commercial freeze on that exact £110,000 wire at 1:30 AM EST",
                    ],
                    "nested_tom": [
                        "Martha believes wiring £110,000 today finishes Lindholm's London campaign cleanly before Friday lunch",
                    ],
                },
                "npc_tessa": {
                    "knows": [
                        "All £380,000 is now formally committed across UK match (£190K), Martha's Broadway surplus (£110K), and Daniel & Julian's subordinated advances (£80K)",
                        "Sir Malcolm's external auditors receive the draft escrow deeds this afternoon",
                    ],
                    "falsely_believes": [
                        "Once Martha's £110,000 wire initiates at 3:00 PM NY time, Lindholm has no legal lever left to stop clearing before Friday 4:45 PM",
                    ],
                    "hides": [
                        "Exhausted, incandescent relief watching an actual coalition rise out of honest work",
                    ],
                    "must_not_know": [
                        "That Lindholm is landing at Farnborough tonight ready to freeze Martha's £110,000 wire overnight",
                    ],
                    "nested_tom": [
                        "Tessa believes Sir Malcolm will vote with genuine pride once external auditors certify all £380,000 tomorrow",
                    ],
                },
            },
            "cause_and_effect": "Sir Malcolm locks the Friday 4:45 PM £380K cutoff in Beat 106 -> Because of that, Julian, Tessa, Martha Rosen, Robert Gallagher, Daniel, and Greg Okafor assemble the three-tranche Public-Ledger £380K Replacement Escrow (trg_transatlantic_arts_escrow_counteroffer) -> Irreversible consequence: Martha initiates a £110,000 transatlantic wire out of St. Mark surplus, unknowingly stepping directly into Arthur Lindholm's Paragraph 7 trap.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_martha",
                    "obvious_cliche_reaction": "Reluctantly hands over money after a sentimental speech about friendship.",
                    "original_chosen_reaction": "Laughs sharply at Lindholm's arrogance, confirms Greg Okafor already audited the post-floor cushion beside her bookkeeper, and treats £110K as hard-nosed transatlantic business.",
                    "new_light_reframe": "Keeps Martha 100% authentic to her razor-sharp Broadway producer DNA.",
                    "voice_fingerprint_check": "Brisk, unsentimental 44th Street producer punch ('Not on my watch').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Deep, grounded belonging watching Broadway and London lock arms cleanly without a single threat or manipulation.",
                    "whole_life_pressure": "Act Two Scene One staging with Hannah and Callum at 5:30 PM; Owen Pritchard's pressroom still verifying Belgravia.",
                    "sensory_perceptions": {
                        "sight": "His own £40,000 subordinated advance sitting beside Daniel's ink inside Tessa's leather escrow folder.",
                        "hearing": "Martha's fierce laugh and Robert Gallagher's dry baritone blending over speaker.",
                        "touch_and_kinesthetics": "Warm pen grip; Simone's shoulder resting calmly near his sleeve.",
                        "smell": "Dusty Chelsea playscripts and strong tea.",
                        "taste": "Plain water.",
                    },
                    "triggered_memories": ["Season 1 Beat 59 hearing Martha halve her Broadway royalty because honest work earned her loyalty."],
                    "emotions": {
                        "surface_emotion": "composed_galvanized_purpose",
                        "hidden_underlying_emotion": "quiet_awe_at_how_far_a_clean_room_reaches_across_an_ocean",
                    },
                    "needs": ["Return downstairs at 5:30 PM to serve Daniel's Act Two scene honestly while the escrow wires clear"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_tessa",
                    "entity_type": "human",
                    "unconscious_effects": "First real surge of hope in forty-eight hours tempered by crisp artistic-director realism.",
                    "whole_life_pressure": "External charity auditors close their reception desk at 5:00 PM; must hand-deliver draft deeds within the hour.",
                    "sensory_perceptions": {
                        "sight": "Three signed escrow commitment sheets stacked squarely on her crowded desk.",
                        "hearing": "Greg Okafor confirming Broadway's payroll stays untouched.",
                        "touch_and_kinesthetics": "Heavy leather portfolio firm beneath her arm.",
                        "smell": "Old Chelsea office paper and rain.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Walking down St. Mark's balcony stairs incognito in Beat 78 realizing Julian had built something rare."],
                    "emotions": {
                        "surface_emotion": "crisp_electric_command",
                        "hidden_underlying_emotion": "fierce_determination_to_put_these_deeds_on_malcolm_desk_before_tea",
                    },
                    "needs": ["Deliver the draft deeds to Royal Court's external auditors right now"],
                    "intentions": "Walk upstairs with Gareth immediately and send Julian straight back to the rehearsal floor.",
                    "internal_monologue": "One hundred ninety thousand here, one hundred ten from Broadway, eighty thousand subordinated by Daniel and Julian. Zero dirty money. Let Malcolm's auditors check every single pound.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Sharp Fleet Street triumph holding Sir Malcolm's official Clause Nine suspension notice and Charity Commission receipt.",
                    "whole_life_pressure": "Drafting a completely flipped Sunday Arts front-page lead for his 5:00 PM deputy editor pitch.",
                    "sensory_perceptions": {
                        "sight": "Royal Court's official Clause Nine suspension notice glowing bright on his twin monitors.",
                        "hearing": "Newsroom editors murmuring behind glass.",
                        "touch_and_kinesthetics": "Rapid keystrokes tapping cleanly on his keyboard.",
                        "smell": "Pressroom espresso and damp wool.",
                        "taste": "Strong coffee.",
                    },
                    "triggered_memories": ["Alistair Finch insisting yesterday at 5:40 PM that Curzon Street was 'routine governance oversight.'"],
                    "emotions": {
                        "surface_emotion": "razor_focused_satisfaction",
                        "hidden_underlying_emotion": "wary_journalist_instinct_wondering_what_zurich_still_has_up_its_sleeve",
                    },
                    "needs": ["Pitch the flipped Sunday front-page lead and check whether Arthur Lindholm offers a comment from Zurich"],
                    "intentions": "Send a formal right-of-reply query to Arthur Lindholm's Zurich office before 4:00 PM.",
                    "internal_monologue": "Philippa Shaw suspended under Clause Nine and referred to the Charity Commission. That kills 'Same Director, Same Cage' dead—unless Arthur Lindholm drops another bomb before Friday six PM.",
                    "offscreen_activity": "Receives Sir Malcolm's verified Clause Nine suspension filing and emails Arthur Lindholm's Zurich office for right-of-reply ahead of Friday's 6:00 PM Sunday Times print lock.",
                },
            ],
        },
        "screenplay_beat": {"script": script107},
        "player_handoff": {
            "active_dilemma": "trg_transatlantic_arts_escrow_counteroffer (£380K across UK match, Martha's £110K Broadway surplus wire, and Daniel & Julian's £80K subordinated advances) is locked in open Charity Commission escrow, and Owen Pritchard holds verified proof of Philippa's suspension.",
            "prompt": "Step back onto Royal Court's downstairs boards at 5:30 PM to direct Hannah Doyle and Callum Reid in Act Two Scene One—as Simone quietly watches from the dark back row.",
        },
    }

    # =========================================================================
    # BEAT 108: Thu Jan 14, 2027 - 17:30:00Z (+4 hours 15 minutes)
    # Royal Court Downstairs Stage. Pure unforced ensemble craft under the
    # open-minutes book—zero lighter, zero blink cues. Simone watches silently
    # from the back row and meets Hannah Doyle peer-to-peer on the boards.
    # =========================================================================
    p108 = (
        "I jump ahead four hours and fifteen minutes to Thursday early evening at 5:30 PM GMT on Royal Court's "
        "warm downstairs stage after Tessa delivers the escrow deeds upstairs, keeping my hands off the probate "
        "table and my plain stitched notebook shut as Hannah Doyle and Callum Reid run Daniel's devastating Act "
        "Two inheritance turn under Gareth Price's open-minutes book while Simone slips quietly into the dark "
        "back row. When Hannah drops the spoken ledger line altogether for two living seconds of unspoken grief "
        "and Callum answers her timing on pure instinct without a single directorial cue from me, I wait until "
        "the room exhales cleanly before offering one plain two-sentence craft note and nodding toward the back "
        "aisle where Simone is rising to her feet: "
        '"Do not touch a single syllable of that silence, Hannah, Callum; you just found the whole spine of '
        "Daniel's second act without me lifting a finger, and Gareth can log that in plain ink as your invention, "
        "not mine. Take the rest of the night off, both of you, because tomorrow afternoon decides whether London "
        "gets to witness this room in spring. And Hannah, before you grab your coat, I believe you already know "
        'the actress sitting quietly in Row Ten."'
    )
    script108 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - DOWNSTAIRS STAGE - EARLY EVENING",
        "",
        "5:30 PM. Under flat work lamps, Hannah Doyle sets a tin key on the probate table without speaking. Callum Reid holds two stark seconds of living silence opposite her before answering in a low, shattered half-voice as Simone watches motionless from Row Ten.",
        "",
        "CALLUM",
        "Blimey. That beat right there... nobody had to push a single line. It just fell open under the table.",
        "",
        "JULIAN",
        f"""Do not touch a single syllable of that silence, Hannah, Callum; you just found the whole spine of Daniel's second act without me lifting a finger, and Gareth can log that in plain ink as your invention, not mine. Take the rest of the night off, both of you, because tomorrow afternoon decides whether London gets to witness this room in spring. And Hannah, before you grab your coat, I believe you already know the actress sitting quietly in Row Ten. {sc("W", "location", "loc_rehearsal_stage", 50, {"atmosphere": "electric_sovereign_act_two_breakthrough_under_open_minutes"}, "Hannah Doyle and Callum Reid hit pure uncoerced Act Two ensemble flow on Sloane Square's boards")}""",
        "",
        "Gareth Price taps his open daily minutes ledger with one dry, satisfied nod, while Simone walks easily down the dark center aisle to meet Hannah Doyle at the wooden stage edge.",
        "",
        "GARETH",
        "Logged clean at five-thirty-four PM: zero directorial cadence cues, two sovereign actors earning every second of Daniel's ink. Good evening, Miss Baptiste.",
        "",
        "Hannah steps to the apron lip, looking straight at Simone with wry, piercing peer-to-peer clarity.",
        "",
        "HANNAH",
        f"""Well. Row Ten without announcing yourself, Simone? First you send Martha Rosen's Broadway surplus across an ocean to rescue our charity board, and now you come watch whether I still flinch at Sloane Square's ghost light. What is the verdict from Forty-Fourth Street? {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "unsentimental_tactical_solidarity -> radiant_unburdened_craft_joy", "social_relational": "met_simone_peer_to_peer_on_sloane_square_boards"}, "Hannah Doyle celebrated authentic Act Two flow and greeted Simone as an unthreatened equal")}""",
        "",
        "SIMONE",
        f"""My verdict is that Callum nearly forgot to breathe when you set that tin key down, Hannah, and neither of you glanced once toward the director's chair. That is the only review worth anything in either city. {sc("M", "person_or_agent", "npc_simone", 25, {"emotional": "warm_grounded_presence -> deeply_moved_peer_admiration", "knowledge_gained": "Witnessed Hannah Doyle and Callum Reid achieve pure uncoerced flow under Julian's hands-off direction in London"}, "Simone confirmed firsthand that Julian built a genuinely sovereign room in London")}""",
        "",
        "Hannah laughs softly once, slinging her heavy wool scarf around her neck and glancing cleanly at Julian.",
        "",
        "HANNAH",
        f"""Take her out of this cold theater, Julian, and feed her proper dinner before tomorrow's four-forty-five bank clock eats us all alive. No talk of Sir Malcolm until morning. {sc("N", "rule_or_effect", "trg_winter_quarters_no_ghosts_protocol", 25, {"activation_status": "firing", "intensity_level": "sovereign_act_two_breakthrough_zero_ghosts_verified_live"}, "Hannah confirmed the No-Ghosts room is genuinely alive and uncoerced", trigger_id="trg_winter_quarters_no_ghosts_protocol", targets=["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"])}""",
    ])

    beat108 = {
        "turn_metadata": {
            "beat_id": 108,
            "scene_title": "The Scene That Cannot Be Bought",
            "location_id": "royal_court_downstairs",
            "in_world_timestamp": "2027-01-14T17:30:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 5:30 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "4 hours 15 minutes",
            "calendar_check": "Advances monotonically +4h 15m from Beat 107 (Thursday Jan 14 13:15:00Z -> 17:30:00Z).",
            "why_cut_here": "Anchors the implicit theme vividly without ever naming frameworks aloud: genuine artistic flow, craft, and peer belonging achieved with zero coercion, witnessed silently by Simone before she and Julian claim their one quiet Chelsea night ahead of Heathrow and Friday's reckoning.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian wants Hannah and Callum to own Act Two completely free of boardroom noise; Simone wants to see with her own eyes what Julian and Hannah built in Chelsea.",
                    "what_if_they_fail": "Boardroom warfare reduces Winter Quarters to an ego trophy instead of a living play.",
                    "why_now": "Eve of Friday's 4:45 PM escrow verification and Simone's final night in London before 8:25 AM Heathrow.",
                },
                "value_charge_flip": "meaning: institutional_warfare -> luminous_living_craft_worth_saving",
                "active_opposition_and_clock": "23 hours 15 minutes until Friday 4:45 PM escrow verification; Arthur Lindholm's jet touches down at Farnborough tonight.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Twenty-three hours from possible cancellation, the company could easily lose sight of why they are fighting. SHOULD: The unforced stillness of two sovereign actors reminds everyone exactly what Arthur Lindholm cannot buy.",
            "pressure_and_dilemma": "Seeing how extraordinary Winter Quarters truly is raises the emotional cost of Friday's 5:00 PM guillotine tenfold.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Hannah sends Julian and Simone off theater property for an unguarded evening free of Sir Malcolm.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both cities' open-door craft stands visibly vindicated side by side as Simone greets Hannah.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado prepares for Thursday evening Broadway curtain in New York.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Gareth logs an immaculate zero-cue breakthrough directly onto the open daily sheet.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Reaches peak artistic vindication on the downstairs floor with zero coercion.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Martha's £110K surplus wire has initiated out of Manhattan.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Clean-hands standard remains unbroken with 23.5 hours to Friday 5:00 PM.",
                },
                {
                    "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"],
                    "interaction_or_collision": "Draft deeds sit with Royal Court's external auditors awaiting overnight clearing of Martha's £110K wire.",
                },
            ],
            "who_knows_what": {
                "npc_hannah": {
                    "knows": [
                        "She and Callum just unlocked Act Two's emotional spine completely free of directorial conditioning",
                        "Simone watched silently from Row Ten and recognized the room's genuine freedom immediately",
                        "All £380,000 has been committed into open Charity Commission escrow awaiting tomorrow's 4:45 PM clearing",
                    ],
                    "falsely_believes": [
                        "Tomorrow afternoon will be an orderly bank-clearing victory before Sunday's paper prints Philippa's scandal",
                    ],
                    "hides": [
                        "Deep, unexpected warmth realizing she finally enjoys walking onto a rehearsal floor with Julian again",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm is landing at Farnborough in ninety minutes to freeze Martha's £110K Broadway wire overnight",
                    ],
                    "nested_tom": [
                        "Hannah believes Simone's quiet presence in Row Ten proves Julian finally learned how to love an equal without directing her",
                    ],
                },
                "npc_simone": {
                    "knows": [
                        "Hannah Doyle and Callum Reid hit pure uncoerced theatrical fire on Royal Court's floor without glancing once at Julian",
                        "Tonight is her one unguarded Chelsea night with Julian before her 8:25 AM Heathrow flight back to Broadway",
                    ],
                    "falsely_believes": [
                        "Martha's £110K Broadway wire will clear smoothly overnight without Zurich interference",
                    ],
                    "hides": [
                        "Profound quiet certainty—seeing Julian let two brilliant actors own the room completely confirms everything she trusted on Grove Street",
                    ],
                    "must_not_know": [
                        "That both phones will detonate at 6:45 AM dawn with Lindholm's Paragraph 7 Broadway freeze",
                    ],
                    "nested_tom": [
                        "Simone believes Hannah Doyle finally laid 2023's ghost to rest permanently on those boards tonight",
                    ],
                },
            },
            "cause_and_effect": "Tessa delivers the £380K counter-escrow deeds upstairs after Beat 107 -> Because of that, Julian steps back onto the boards hands-off as Hannah and Callum unlock Act Two's living spine before a silent Simone -> Irreversible consequence: Both women recognize the unbuyable worth of this room right before Julian and Simone claim their one quiet Chelsea night ahead of Lindholm's dawn ambush.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_hannah",
                    "obvious_cliche_reaction": "Gives a tearful speech forgiving Julian for 2023 while hugging Simone.",
                    "original_chosen_reaction": "Teases Simone crisply about slipping into Row Ten unannounced, enjoys genuine peer warmth, and orders Julian to feed her proper dinner off-clock.",
                    "new_light_reframe": "Keeps both women sharp, unsentimental, and wholly adult.",
                    "voice_fingerprint_check": "Wry, grounded London theatrical ease.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Quiet, profound stillness watching the two most formidable actresses in his life talk peer-to-peer without needing his mediation.",
                    "whole_life_pressure": "Simone's Heathrow cab arrives at 7:05 AM tomorrow; wants tonight wholly free of boardroom noise.",
                    "sensory_perceptions": {
                        "sight": "Tin key resting still on the probate table between Hannah's wry smile and Simone's dark eyes.",
                        "hearing": "Callum exhaling in real wonder and Gareth's fountain pen ticking cleanly across open minutes.",
                        "touch_and_kinesthetics": "Stitched notebook light and shut inside his coat pocket.",
                        "smell": "Warm tungsten work-lamp dust and cool evening air.",
                        "taste": "Clean air.",
                    },
                    "triggered_memories": ["Season 1 Beat 56 watching Simone and Rafael hold seven seconds of stunned blackout silence on Cue Forty-Two."],
                    "emotions": {
                        "surface_emotion": "serene_unarmored_pride",
                        "hidden_underlying_emotion": "deep_quiet_hunger_to_step_out_into_chelsea_night_with_simone",
                    },
                    "needs": ["Leave the theater completely behind tonight and honor trg_offstage_parity_vow before tomorrow's dawn flight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical exhale seeing with her own eyes that Julian did not slip back into Svengali ego in London.",
                    "whole_life_pressure": "Evening Chelsea dinner then packing her small bag for 7:05 AM Heathrow pickup.",
                    "sensory_perceptions": {
                        "sight": "Hannah Doyle standing completely sovereign at the apron lip under flat London work light.",
                        "hearing": "Hannah's easy laugh echoing through empty crimson stalls.",
                        "touch_and_kinesthetics": "Warm wool coat belted neatly over her waist.",
                        "smell": "Old London wood, rain, faint cedar.",
                        "taste": "Dry winter chill.",
                    },
                    "triggered_memories": ["Standing in Row Four watching Naomi Delgado own St. Mark's stage in Beat 66 with the exact same unthreatened joy."],
                    "emotions": {
                        "surface_emotion": "luminous_peer_warmth",
                        "hidden_underlying_emotion": "deep_unguarded_desire_for_tonight_in_chelsea_with_zero_oceans_between_them",
                    },
                    "needs": ["Walk back to Chelsea beside Julian tonight with every ledger shut"],
                    "intentions": "Bid Hannah and Gareth goodnight cleanly and take Julian's arm out into Sloane Square.",
                    "internal_monologue": "Neither of them looked at his chair once when that tin key hit the table. That is the man I flew across the Atlantic for. Tonight, no Sir Malcolm and no five time zones.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold strategic satisfaction as his New York counsel alerts him to Martha Rosen's £110,000 St. Mark wire notice.",
                    "whole_life_pressure": "Touching down at Farnborough private terminal at 6:55 PM GMT; car waiting to take him straight to the Connaught in Mayfair.",
                    "sensory_perceptions": {
                        "sight": "Manhattan bank compliance alert regarding St. Mark Repertory's £110,000 overseas co-production transfer.",
                        "hearing": "Soft whine of jet engines throttling back over Surrey cloud cover.",
                        "touch_and_kinesthetics": "Smooth walnut cabin tray steady beneath his tablet.",
                        "smell": "Leather cabin trim and dark espresso.",
                        "taste": "Mineral water.",
                    },
                    "triggered_memories": ["Telling Martha Rosen in Season 1 Beat 59 that his Paragraph 7 Broadway audit rights stayed alive as long as his domestic escrow ran."],
                    "emotions": {
                        "surface_emotion": "glacial_unhurried_precision",
                        "hidden_underlying_emotion": "quiet_amusement_at_how_predictably_martha_walked_into_paragraph_seven",
                    },
                    "needs": ["Authorize his Manhattan counsel to file the overnight Paragraph 7 commercial freeze at 1:30 AM EST"],
                    "intentions": "Sign the digital authorization mid-descent so Martha's £110,000 wire freezes cold before Chelsea wakes up.",
                    "internal_monologue": "Martha Rosen wired one hundred ten thousand pounds of Broadway surplus straight into my Paragraph Seven audit clause. Authorize the freeze for one-thirty New York time, Alistair, and book the Connaught drawing room for Julian tomorrow afternoon.",
                    "offscreen_activity": "Authorizes his Manhattan counsel during final descent into Farnborough to serve an overnight Paragraph 7 commercial freeze locking Martha Rosen's £110,000 transatlantic wire mid-transfer.",
                },
            ],
        },
        "screenplay_beat": {"script": script108},
        "player_handoff": {
            "active_dilemma": "Act Two caught undeniable uncoerced fire on Royal Court's boards, Hannah and Simone met peer-to-peer, and every ledger sits closed for the evening before Simone's 8:25 AM Heathrow flight back to Broadway—while Arthur Lindholm just touched down in England.",
            "prompt": "Step into Julian's quiet Chelsea flat Thursday night at 11:15 PM GMT for an earned, unmasked consensual evening under trg_offstage_parity_vow before Friday's dawn reckoning.",
        },
    }

    return [(p105, beat105), (p106, beat106), (p107, beat107), (p108, beat108)]


def build_chunk_09_part_d() -> list[tuple[str, dict[str, Any]]]:
    """Beats 109-112: Chelsea Intimacy & Fade-to-Black, Dawn Aftermath & Lindholm's Paragraph 7 Freeze, Connaught Drawing Room Confrontation, 65 Minutes to 5 PM Cliffhanger."""

    # =========================================================================
    # BEAT 109: Thu Jan 14, 2027 - 23:15:00Z (+5 hours 45 minutes)
    # Julian's Chelsea Rental Flat. EARNED CONSENSUAL ADULT INTIMACY CENTERPIECE
    # (50% non-graphic soft-erotic literary prose / 50% crisp HBO fade-to-black).
    # Zero graphic pornography, zero rolling lexicon tics, full adult parity.
    # =========================================================================
    p109 = (
        "Five hours and forty-five minutes later, at 11:15 PM GMT inside my quiet Chelsea rental flat with winter "
        "rain drumming gently on the bay glass and Simone's packed Heathrow bag resting neatly by the hall door "
        "for tomorrow morning's eight-twenty-five flight back to Broadway, I turn my phone face-down on the "
        "bookshelf, pour out the last warm swallow of red wine, and step close to her beside the low amber lamp "
        "with zero directorial polish or talk of Sir Malcolm's bank clock: "
        '"Phone stays face-down until six-forty-five, Simone, and zero talk about Royal Court or three hundred '
        "eighty thousand pounds inside this room. Watching you stand at the apron lip talking to Hannah Doyle "
        "tonight without a single flicker of armor between the two of you reminded me why leaving the brass "
        "lighter in a union vault was the best thing I ever did. You flew across an ocean in January snow just to "
        "sit across a kitchen table with me, and I have spent all week trying not to think about how quiet my "
        'pulse gets the second you are standing three inches away. Come here."'
    )
    script109 = "\n".join([
        "INT. JULIAN'S CHELSEA RENTAL FLAT - NIGHT",
        "",
        "11:15 PM. Rain streaks softly down tall Chelsea glass. Simone's zipped Heathrow bag sits beside the hall door. Julian turns his phone face-down beside a low amber lamp and steps directly into her warmth.",
        "",
        "JULIAN",
        f"""Phone stays face-down until six-forty-five, Simone, and zero talk about Royal Court or three hundred eighty thousand pounds inside this room. Watching you stand at the apron lip talking to Hannah Doyle tonight without a single flicker of armor between the two of you reminded me why leaving the brass lighter in a union vault was the best thing I ever did. You flew across an ocean in January snow just to sit across a kitchen table with me, and I have spent all week trying not to think about how quiet my pulse gets the second you are standing three inches away. Come here. {sc("N", "rule_or_effect", "trg_offstage_parity_vow", 50, {"activation_status": "firing", "intensity_level": "unguarded_chelsea_evening_total_adult_parity_before_dawn_reckoning"}, "Julian and Simone honored Offstage Parity completely on the eve of Friday's verdict", trigger_id="trg_offstage_parity_vow", targets=["npc_simone", "pc_julian"])}""",
        "",
        "Simone sets her glass quietly onto the mantel, stepping right inside the warm reach of his arms as her palms slide slowly up his chest to rest steady against his collar.",
        "",
        "SIMONE",
        f"""Good, because I did not ride an overnight jet out of Quebec snow to listen to charity accounting at eleven-fifteen at night. Seeing Hannah and Callum own that tin key without glancing once toward your chair told me everything I wanted to know before I ever walked back through your front door. Right now you are not Broadway's problem and you are not London's problem. {sc("M", "person_or_agent", "npc_simone", 50, {"emotional": "deeply_moved_peer_admiration -> deeply_unguarded_sensual_closeness", "social_relational": "peak_unmasked_chelsea_intimacy_on_equal_terms"}, "Simone crossed freely into unguarded sensual closeness on full adult parity")}""",
        "",
        "Her lips lift smoothly to meet his, soft and unhurried in the low amber glow, parting warm beneath his kiss as Julian's hands glide gently down the curve of her back to draw her closer against his chest.",
        "",
        "SIMONE",
        "No five time zones tonight, Julian. Take your time.",
        "",
        "Julian's mouth moves slowly along the warm line of her jaw to the quiet pulse at the base of her neck and smooth collarbone, her fingers lacing softly through his hair as her breath warms against his ear and his wool shirt slips quietly onto the armchair beside them.",
        "",
        "SIMONE",
        f"""Right there. Stay right where I can feel you breathing until morning. {sc("M", "person_or_agent", "pc_julian", 50, {"emotional": "serene_unarmored_pride -> deeply_grounded_intimate_parity"}, "Julian met Simone in complete unarmored physical and emotional closeness")}""",
        "",
        "Their foreheads rest together in warm silence for one quiet beat before she guides him gently across the shadowed bedroom threshold and the wooden door closes softly against Chelsea rain.",
        "",
        "FADE TO BLACK.",
    ])

    beat109 = {
        "turn_metadata": {
            "beat_id": 109,
            "scene_title": "Before Heathrow & Five O'Clock",
            "location_id": "london_chelsea_flat",
            "in_world_timestamp": "2027-01-14T23:15:00Z",
            "in_world_day_label": "Thursday, Jan 14, 2027 | 11:15 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "5 hours 45 minutes",
            "calendar_check": "Advances monotonically +5h 45m from Beat 108 (Thursday Jan 14 17:30:00Z -> 23:15:00Z).",
            "why_cut_here": "Delivers Chunk 09's earned consensual adult sensual centerpiece (50% non-graphic soft-erotic literary prose paired with 50% crisp HBO fade-to-black) honoring trg_offstage_parity_vow at its highest point of genuine unarmored connection—creating maximum emotional contrast right before Arthur Lindholm's 6:45 AM dawn kill-shot in Beat 110.",
            "dramaturgy_pulse": {
                "beat_function": "contrast_breath",
                "escalation_pattern": "contrast_breath",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian and Simone both want one wholly unguarded, unhurried night together free of oceans, producers, and clocks.",
                    "what_if_they_fail": "Letting boardroom tension bleed into their final hours before Simone's 8:25 AM flight turns their rare night into another strategy session.",
                    "why_now": "Simone leaves for Heathrow in eight hours and Friday's 5:00 PM board verdict hits ten hours after that.",
                },
                "value_charge_flip": "closeness: transatlantic_distance -> peak_unmasked_adult_intimacy",
                "active_opposition_and_clock": "Simone's 7:05 AM Heathrow cab + Arthur Lindholm's incoming 1:30 AM EST Paragraph 7 freeze ticking silently across the Atlantic.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Tomorrow morning splits them across two cities facing Friday's decisive curtain and boardroom vote. SHOULD: Genuine love and parity claim stillness honestly without pretending tomorrow's storm does not exist.",
            "pressure_and_dilemma": "Surrendering every trace of guard tonight makes tomorrow morning's dawn detonation hit twice as sharply.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Fires at full strength: zero cues, zero stage talk, zero status games, complete mutual adult parity.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both London and New York pause quietly overnight ahead of Friday's decisive clearing.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado and Rafael hold Thursday evening Broadway curtain cleanly in Manhattan.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Clean daily minutes sit locked at Royal Court awaiting Friday.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Held spotless through Thursday's Act Two breakthrough.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Martha's £110K surplus wire is in overnight clearing—minutes from Lindholm's Manhattan ambush.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "17 hours 45 minutes left on the Friday 5:00 PM clock.",
                },
                {
                    "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"],
                    "interaction_or_collision": "All £380K believed safely clearing overnight toward Friday 4:45 PM.",
                },
            ],
            "who_knows_what": {
                "npc_simone": {
                    "knows": [
                        "Julian kept his phone face-down and chose genuine unguarded closeness over rehearsing tomorrow's board vote",
                        "Her Heathrow cab arrives at 7:05 AM sharp for BA117 back to JFK and Friday night Broadway curtain",
                    ],
                    "falsely_believes": [
                        "Tomorrow morning will be a quiet, warm goodbye before London clears £380,000 smoothly at 4:45 PM",
                    ],
                    "hides": [
                        "Deep quiet awe realizing she trusts Julian completely without needing to keep one hand on the door",
                    ],
                    "must_not_know": [
                        "That Arthur Lindholm's New York counsel is serving an emergency Paragraph 7 freeze on Martha's £110K wire in three hours",
                    ],
                    "nested_tom": [
                        "Simone believes Julian finally feels the difference between holding power over a room and belonging inside one",
                    ],
                },
            },
            "cause_and_effect": "Hannah and Simone witness genuine uncoerced craft on Royal Court's floor in Beat 108 -> Because of that, Julian and Simone put every clock face-down for an unmasked Chelsea night of consensual closeness and fade-to-black -> Irreversible consequence: Their deepest emotional parity anchors both of them right before Lindholm's 6:45 AM dawn ambush splits them across the Atlantic.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Gives a breathless melodramatic declaration ignoring her own morning flight and Broadway agency.",
                    "original_chosen_reaction": "Grounds her desire in sharp humor and vivid witness of Hannah's rehearsal before meeting Julian warmly and unhurriedly as an equal.",
                    "new_light_reframe": "Honors non-graphic soft-erotic HBO prose paired with clean emotional adult parity.",
                    "voice_fingerprint_check": "Warm, direct, unsentimentally sensual West Village voice.",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total release from strategic hyper-vigilance—discovering genuine presence needs zero control tricks.",
                    "whole_life_pressure": "6:45 AM alarm set quietly face-down on the bookshelf for Simone's Heathrow pickup.",
                    "sensory_perceptions": {
                        "sight": "Amber lamplight warm along Simone's cheek and dark eyes completely open to his.",
                        "hearing": "Soft Chelsea rain on the bay window and the quiet cadence of her breathing.",
                        "touch_and_kinesthetics": "Warmth of her palms against his collar, smooth curve of her back, soft lips parting beneath his.",
                        "smell": "Warm wool, faint rain, clean skin and red wine.",
                        "taste": "Soft wine and warmth.",
                    },
                    "triggered_memories": ["Opening Night on Grove Street in Beat 61 when the room finally stopped feeling like a test."],
                    "emotions": {
                        "surface_emotion": "unhurried_tender_presence",
                        "hidden_underlying_emotion": "profound_settled_belonging_without_a_single_wall_left_up",
                    },
                    "needs": ["Hold tonight completely present without looking past the bedroom door"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Deep physical warmth replacing three days of Montreal cold and transatlantic jet lag.",
                    "whole_life_pressure": "7:05 AM Heathrow cab waits in less than eight hours to put her back on 44th Street by Friday evening.",
                    "sensory_perceptions": {
                        "sight": "Julian's phone resting face-down across the room and steady warmth in his eyes.",
                        "hearing": "Gentle London rain against glass and the unhurried rhythm of his voice.",
                        "touch_and_kinesthetics": "His palms steady along her waist and shoulder blades; warm lips along her jawline and collarbone.",
                        "smell": "Warm rain, cedar, clean cotton shirt.",
                        "taste": "Warm lips and red wine.",
                    },
                    "triggered_memories": ["Placing her spare Grove Street key in his empty palm at the end of Season 1."],
                    "emotions": {
                        "surface_emotion": "warm_unhurried_desire",
                        "hidden_underlying_emotion": "complete_peace_knowing_she_chose_him_freely_with_eyes_wide_open",
                    },
                    "needs": ["Stay close and unhurried through the night before Heathrow dawn"],
                    "intentions": "Guide him quietly into the bedroom and leave tomorrow's storm outside the door.",
                    "internal_monologue": "Phone face-down, no ledgers, no five time zones. Just warmth, breath, and a man who finally stopped playing chess inside his own living room.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_martha",
                    "entity_type": "human",
                    "unconscious_effects": "Calm evening satisfaction watching Naomi Delgado take Thursday night bows at 93.9% just three hours before Lindholm's Manhattan lawyers strike.",
                    "whole_life_pressure": "6:15 PM EST in Manhattan; checking her bank's overnight SWIFT confirmation for the £110,000 Chelsea transfer.",
                    "sensory_perceptions": {
                        "sight": "Green SWIFT transmission receipt for £110,000 glowing on her mezzanine laptop.",
                        "hearing": "Half-hour house chime humming faintly downstairs on 44th Street.",
                        "touch_and_kinesthetics": "Warm teacup sitting beside her reading glasses.",
                        "smell": "Old Broadway lobby wool and strong tea.",
                        "taste": "Peppermint tea.",
                    },
                    "triggered_memories": ["Wiring her own halved-royalty bridge deposit in November with the same defiant grin."],
                    "emotions": {
                        "surface_emotion": "satisfied_defiant_calm",
                        "hidden_underlying_emotion": "slight_nagging_wonder_why_zurich_has_been_so_quiet_all_afternoon",
                    },
                    "needs": ["Verify overnight clearing by 2:00 AM EST before Friday morning London open"],
                    "intentions": "Keep her phone volume on tonight just in case the wire clearing desk pings.",
                    "internal_monologue": "One hundred ten thousand pounds sent clean out of audited post-floor surplus. Arthur Lindholm has been awfully quiet since Philippa got suspended; I am leaving my ringer on tonight.",
                    "offscreen_activity": "Confirms St. Mark's £110,000 international SWIFT transmission from her mezzanine office while leaving her phone ringer loud overnight—hours before Lindholm's Manhattan counsel hits her with a 1:30 AM Paragraph 7 freeze.",
                },
            ],
        },
        "screenplay_beat": {"script": script109},
        "player_handoff": {
            "active_dilemma": "After an unhurried, deeply unmasked Chelsea night cut crisply to fade-to-black, 6:45 AM Friday dawn arrives—twenty minutes before Simone's Heathrow cab and ten hours before Sir Malcolm's 5:00 PM board vote.",
            "prompt": "Fade in on 6:45 AM Chelsea dawn aftermath as Simone pulls on her coat for Heathrow—and both phones detonate simultaneously with Arthur Lindholm's overnight Paragraph 7 Broadway freeze and Owen Pritchard's press alert.",
        },
    }

    # =========================================================================
    # BEAT 110: Fri Jan 15, 2027 - 06:45:00Z (+7 hours 30 minutes)
    # Julian's Chelsea Rental Flat - Dawn. CRISP HBO MORNING AFTERMATH RECKONING!
    # Arthur Lindholm's Manhattan counsel freezes Martha's £110K wire mid-transfer
    # under Season 1 Paragraph 7! Owen Pritchard texts Zurich's insolvency claim;
    # Lindholm himself summons Julian to the Connaught Hotel at 1:20 PM!
    # =========================================================================
    p110 = (
        "I cut seven hours and thirty minutes past the fade-to-black straight into Friday dawn, January 15, at "
        "6:45 AM GMT inside my pale-lit Chelsea kitchen, handing Simone a steaming stoneware mug beside her zipped "
        "Heathrow suitcase twenty minutes before her cab arrives for Broadway, right as my phone explodes on the "
        "table with Martha Rosen calling frantic from 1:45 AM Manhattan AND two consecutive texts landing from "
        "Owen Pritchard and Arthur Lindholm's Mayfair concierge. Reading Owen's alert that Zurich just claimed "
        "Royal Court's counter-escrow is one hundred ten thousand pounds short right as Martha shouts over speaker "
        "that Lindholm's lawyers slapped an overnight Paragraph Seven commercial freeze on St. Mark's surplus "
        "wire, I lock eyes dead steady with Simone across the dawn counter and refuse to panic or meet Lindholm "
        "in the dark: "
        '"Get Greg Okafor and our Broadway counsel on your morning ledger immediately, Martha; Lindholm signed a '
        "November settlement release on post-floor surplus, so his Paragraph Seven freeze is a stalling weapon "
        "meant to trap us past four-forty-five London time. Owen Pritchard just texted that Zurich is feeding him "
        "our exact one-hundred-ten-thousand-pound shortfall for six o'clock print lock, and Arthur Lindholm just "
        "invited me to the Connaught drawing room in Mayfair at one-twenty today. I am going straight into that "
        "room, and I am bringing Tessa Byrne and Hannah Doyle through the front door beside me so zero backroom "
        'deals touch our open charter. Catch your Heathrow cab, Simone; hold Forty-Fourth Street tonight while I '
        'face Zurich in daylight."'
    )
    script110 = "\n".join([
        "INT. JULIAN'S CHELSEA RENTAL FLAT - DAWN",
        "",
        "FADE IN.",
        "",
        "6:45 AM. Gray Chelsea dawn crosses two steaming coffee mugs and Simone's zipped bag by the hall door. Julian's phone buzzes sharply on speaker as Martha Rosen's urgent 1:45 AM New York voice breaks the morning quiet.",
        "",
        "MARTHA (V.O.)",
        f"""Julian, wake up! At one-thirty New York time, Arthur Lindholm's Manhattan counsel served an emergency Paragraph Seven commercial accounting freeze straight onto St. Mark's operating bank! They locked my one-hundred-ten-thousand-pound transatlantic wire mid-clearing claiming a pending Season One audit review! My lawyer says it is pure bad-faith delay, yet the freeze holds the funds past your four-forty-five London cutoff! {sc("N", "rule_or_effect", "trg_transatlantic_arts_escrow_counteroffer", 100, {"activation_status": "firing", "intensity_level": "martha_110k_wire_frozen_mid_transfer_by_lindholm_paragraph_7_ambush"}, "Arthur Lindholm's overnight Paragraph 7 freeze dropped Royal Court's clearing escrow £110K short to £270K", trigger_id="trg_transatlantic_arts_escrow_counteroffer", targets=["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"])}""",
        "",
        "Two crisp text notifications flash bright across Julian's screen right beneath the active call. Simone leans calmly beside his shoulder reading both aloud without flinching.",
        "",
        "SIMONE",
        f"""Read the second alert too, Julian. Owen Pritchard at the Sunday Times says Lindholm's Zurich office just offered an on-the-record statement claiming Royal Court's counter-escrow is one hundred ten thousand pounds short and legally insolvent ahead of six PM print lock. And right beneath Owen's text: 'Connaught Drawing Room, Mayfair, 1:20 PM. Let us finish this like adults. Arthur Lindholm.' {sc("W", "group_or_faction", "grp_production_equity", 75, {"alert_level": "10h_critical_red_110k_wire_frozen_and_sunday_times_print_lock_threatened", "resources": "270k_verified_vs_380k_required_after_lindholm_paragraph_7_freeze"}, "Lindholm's coordinated freeze and Zurich press leak struck simultaneously at 6:45 AM dawn")}""",
        "",
        "JULIAN",
        "Get Greg Okafor and our Broadway counsel on your morning ledger immediately, Martha; Lindholm signed a November settlement release on post-floor surplus, so his Paragraph Seven freeze is a stalling weapon meant to trap us past four-forty-five London time. Owen Pritchard just texted that Zurich is feeding him our exact one-hundred-ten-thousand-pound shortfall for six o'clock print lock, and Arthur Lindholm just invited me to the Connaught drawing room in Mayfair at one-twenty today. I am going straight into that room, and I am bringing Tessa Byrne and Hannah Doyle through the front door beside me so zero backroom deals touch our open charter. Catch your Heathrow cab, Simone; hold Forty-Fourth Street tonight while I face Zurich in daylight.",
        "",
        "MARTHA (V.O.)",
        f"""Greg and my banking counsel will be in Manhattan court chambers at nine AM sharp! And Simone, Naomi and Claire are holding the stage door for you when your plane hits JFK at ten-forty-five! {sc("M", "person_or_agent", "npc_martha", 50, {"emotional": "fierce_transatlantic_defiance -> blazing_combat_urgency", "knowledge_gained": "Lindholm invoked Season 1 Paragraph 7 overnight to freeze St. Mark's £110K co-production wire mid-clearing"}, "Martha mobilized Broadway legal and Equity counsel against Lindholm's overnight freeze")}""",
        "",
        "A black cab horn chirps softly outside in Chelsea mist. Simone buttons her wool coat cleanly, lifts her mouth to Julian's for one brief, fierce kiss, and grips her suitcase handle.",
        "",
        "SIMONE",
        f"""Do not walk into the Connaught apologizing for a single inch of this play, Julian. I land at JFK at ten-forty-five New York time; keep me on Martha's afternoon speaker line before four-forty-five. Go burn his script down. {sc("M", "person_or_agent", "npc_simone", 25, {"location": "en_route_heathrow_to_nyc", "emotional": "deeply_unguarded_sensual_closeness -> razor_loyal_dawn_resolve", "knowledge_gained": "Learned Lindholm froze Martha's £110K wire under Paragraph 7 and summoned Julian to the Connaught at 1:20 PM"}, "Simone departed cleanly for Heathrow and Friday's Broadway curtain in full solidarity")}""",
    ])

    beat110 = {
        "turn_metadata": {
            "beat_id": 110,
            "scene_title": "Dawn Aftermath & The Zurich Injunction",
            "location_id": "london_chelsea_flat",
            "in_world_timestamp": "2027-01-15T06:45:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 6:45 AM GMT",
        },
        "author_simulation": {
            "time_step_duration": "7 hours 30 minutes",
            "calendar_check": "Advances monotonically +7h 30m from Beat 109 (Thursday Jan 14 23:15:00Z -> Friday Jan 15 06:45:00Z; 1:45 AM EST in New York).",
            "why_cut_here": "Executes the crisp HBO morning-aftermath reckoning straight off Beat 109's fade-to-black: Arthur Lindholm's devastating Paragraph 7 Broadway freeze blows a £110,000 hole in their counter-escrow ten hours before Sir Malcolm's cutoff, threatens Owen Pritchard's 6:00 PM print lock, and summons Julian directly to the Connaught Hotel in Mayfair as Simone departs cleanly for Heathrow to hold Broadway's Friday curtain.",
            "dramaturgy_pulse": {
                "beat_function": "all_is_lost",
                "escalation_pattern": "information_reversal",
                "mamet_test": {
                    "who_wants_what_from_whom": "Lindholm wants to stall £110K past 4:45 PM so Royal Court defaults into his hands; Julian wants to keep Broadway and London unified while facing Lindholm publicly at 1:20 PM.",
                    "what_if_they_fail": "Escrow closes £110K short at 4:45 PM, Owen Pritchard prints Royal Court's insolvency, and Julian must resign at 5:00 PM.",
                    "why_now": "Only 10 hours remain until 4:45 PM escrow verification and Simone's Heathrow cab is idling downstairs.",
                },
                "value_charge_flip": "security: settled_escrow_and_dawn_warmth -> sudden_110k_insolvency_ambush",
                "active_opposition_and_clock": "10 hours to 4:45 PM escrow cutoff + 11h 15m to Sunday Times 6:00 PM print lock + Arthur Lindholm waiting in Mayfair at 1:20 PM.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Lindholm weaponized a dormant Season 1 Broadway accounting clause to freeze Martha's £110K wire mid-transfer and feed insolvency directly to Owen Pritchard. SHOULD: Julian refuses to walk into Mayfair alone in secret, taking Tessa and Hannah straight into the lion's den under open-charter rules.",
            "pressure_and_dilemma": "Refusing Lindholm's Connaught invitation leaves £110K frozen with zero room to maneuver; walking in exposes Tessa and Hannah directly to whatever surgical offer Lindholm prepared.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Dawn aftermath holds total adult parity as Simone departs for Heathrow to hold Friday's Broadway curtain without panic or drama.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Lindholm collides both halves of the compact directly by using a Broadway Paragraph 7 clause to starve London.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado smoothly hands Friday evening St. Mark curtain back to Simone upon her 11:25 AM JFK landing.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Julian explicitly brings Tessa and Hannah into the Connaught meeting so zero closed-door backroom talks breach open minutes.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Bars Julian from meeting Lindholm alone off-record; Hannah accompanies him into Mayfair.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Martha's Week 8 Broadway surplus is directly attacked by Lindholm's bad-faith Paragraph 7 freeze.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "10 hours 15 minutes left on Friday's 5:00 PM resignation guillotine.",
                },
                {
                    "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"],
                    "interaction_or_collision": "Drops violently from £380K to £270K ten hours before Sir Malcolm's 4:45 PM audit cutoff.",
                },
            ],
            "who_knows_what": {
                "npc_lindholm": {
                    "knows": [
                        "His Manhattan counsel froze Martha Rosen's £110,000 wire cleanly under Paragraph 7 at 1:30 AM EST",
                        "His Zurich office alerted Owen Pritchard to Royal Court's exact £110,000 shortfall ahead of 6:00 PM print lock",
                        "He invited Julian to the Connaught Hotel drawing room at 1:20 PM GMT",
                    ],
                    "falsely_believes": [
                        "Julian will come to Mayfair alone hoping to negotiate a face-saving compromise away from Hannah and Tessa",
                    ],
                    "hides": [
                        "His surgical endgame offer: fully fund Winter Quarters and lift the Broadway freeze IF Julian voluntarily resigns by 5:00 PM",
                    ],
                    "must_not_know": [
                        "That Greg Okafor and Martha's banking counsel are already spotting his Season 1 Beat 59 settlement release flaw",
                    ],
                    "nested_tom": [
                        "Lindholm believes offering to save both Daniel's play and Martha's Broadway house in exchange for Julian's head will split Tessa and Hannah straight away from Julian",
                    ],
                },
                "npc_owen": {
                    "knows": [
                        "Philippa Shaw was suspended under Clause Nine yesterday",
                        "Zurich just claimed on the record that Royal Court's replacement escrow is £110,000 short and legally insolvent as of this morning",
                    ],
                    "falsely_believes": [
                        "Royal Court's counter-escrow has already collapsed and Friday 5:00 PM is merely a formality",
                    ],
                    "hides": [
                        "Sharp professional anticipation—either way, tonight's 6:00 PM print lock is the biggest London arts story of the year",
                    ],
                    "must_not_know": [
                        "That Martha Rosen, Simone, and Robert Gallagher are preparing a final 50-minute transatlantic counter-gambit",
                    ],
                    "nested_tom": [
                        "Owen believes waiting downstairs near Sloane Square around 3:45 PM puts him first in line for the final verdict before 6:00 PM lock",
                    ],
                },
            },
            "cause_and_effect": "Martha initiates the £110K St. Mark surplus wire in Beat 107 -> Because of that, Arthur Lindholm triggers an overnight Paragraph 7 Broadway audit freeze at 1:30 AM EST, alerts Owen Pritchard to the £110K insolvency gap, and summons Julian to the Connaught at 1:20 PM -> Irreversible consequence: Ten hours before Friday's guillotine, escrow sits at £270K vs. £380K and Julian walks into Mayfair with Tessa and Hannah.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_simone",
                    "obvious_cliche_reaction": "Cancels her flight back to Broadway in tears to stay dramatically beside Julian.",
                    "original_chosen_reaction": "Reads both bombshell texts aloud without flinching, kisses him once fiercely, and catches her Heathrow cab cleanly to honor her Broadway curtain and join Martha's afternoon speaker line.",
                    "new_light_reframe": "Shows real adult professionalism and mutual trust under maximum stress.",
                    "voice_fingerprint_check": "Crisp, fearless, grounded West Village steadiness ('Go burn his script down').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Ice-cold clarity snapping straight past dawn warmth as Lindholm's real Season 2 endgame finally reveals its face.",
                    "whole_life_pressure": "10 hours until 4:45 PM escrow verification; Tessa and Hannah need immediate morning briefing before 1:20 PM at the Connaught.",
                    "sensory_perceptions": {
                        "sight": "Two devastating alerts glowing cold on his phone screen beside Simone's steaming mug.",
                        "hearing": "Martha's fierce 1:45 AM voice over speaker and the black cab horn chirping outside in Chelsea mist.",
                        "touch_and_kinesthetics": "Brief fierce press of Simone's mouth against his before the front door latches softly.",
                        "smell": "Fresh black coffee and cold London dawn.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Season 1 Beat 39 when Lindholm slid his 48-hour $1.8M rider across St. Mark's table trying to isolate him from the company."],
                    "emotions": {
                        "surface_emotion": "razor_cold_composure",
                        "hidden_underlying_emotion": "fierce_combustible_focus_refusing_to_face_lindholm_behind_closed_doors",
                    },
                    "needs": ["Brief Tessa, Hannah, Gareth, and Daniel immediately and walk into the Connaught at 1:20 PM completely in daylight"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_simone",
                    "entity_type": "human",
                    "unconscious_effects": "Fierce protective adrenaline balanced cleanly by total trust in Julian's steadiness.",
                    "whole_life_pressure": "BA117 departs Heathrow at 8:25 AM sharp; cannot miss Friday 8:00 PM St. Mark curtain.",
                    "sensory_perceptions": {
                        "sight": "Arthur Lindholm's Mayfair summons glowing cold on Julian's lit glass.",
                        "hearing": "Martha promising Manhattan court chambers at 9:00 AM sharp.",
                        "touch_and_kinesthetics": "Heavy suitcase handle firm in her gloved hand; wool coat warm against January chill.",
                        "smell": "Chelsea coffee and crisp morning mist.",
                        "taste": "Dark roast.",
                    },
                    "triggered_memories": ["Stepping off her Montreal plane twenty-four hours ago ready to stand shoulder to shoulder with him."],
                    "emotions": {
                        "surface_emotion": "fearless_loyal_resolve",
                        "hidden_underlying_emotion": "sharp_determination_to_stand_right_beside_martha_and_naomi_the_minute_jfk_wheels_touch_down",
                    },
                    "needs": ["Catch BA117 cleanly, land at JFK at 11:25 AM EST, and join Martha's afternoon counter-strike before London hits 4:45 PM"],
                    "intentions": "Step briskly into the waiting black cab without looking back weakly.",
                    "internal_monologue": "Lindholm waited until one-thirty New York time so the wire would stall past four-forty-five London. Fine. I hit JFK at eleven-twenty-five New York time, which gives Martha, Naomi, and me twenty-five live minutes before Chelsea's clock dies.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Crisp Alpine calm sipping morning espresso in his Connaught suite watching every piece lock neatly onto the board.",
                    "whole_life_pressure": "Needs Julian's voluntary resignation signed before 4:30 PM so Sir Malcolm cancels nothing and Sunday's Times prints cleanly.",
                    "sensory_perceptions": {
                        "sight": "Morning sun glinting off Mayfair stone beyond the Connaught's tall windows.",
                        "hearing": "Quiet clink of bone china as Alistair Finch reviews the resignation draft.",
                        "touch_and_kinesthetics": "Warm porcelain cup; heavy cream bond paper crisp beneath his thumb.",
                        "smell": "Fresh ristretto and polished oak.",
                        "taste": "Bitter Italian espresso.",
                    },
                    "triggered_memories": ["Walking out of St. Mark in Season 1 Beat 59 telling Martha winter snow tests thin margins harder than critics."],
                    "emotions": {
                        "surface_emotion": "unhurried_patrician_certainty",
                        "hidden_underlying_emotion": "quiet_amusement_preparing_to_watch_julian_choose_between_his_name_and_daniel_play",
                    },
                    "needs": ["Present the surgical resignation-for-solvency offer cleanly at 1:20 PM"],
                    "intentions": "Wait serenely in the Connaught drawing room for 1:20 PM.",
                    "internal_monologue": "Ten hours left, one hundred ten thousand pounds frozen cold in Manhattan, and Owen Pritchard holding print lock. Let us see whether Julian truly outgrew his ego when his own signature is the sole price of saving Daniel's play.",
                    "offscreen_activity": "Reviews his surgical resignation-for-solvency draft alongside Alistair Finch inside the Connaught Hotel in Mayfair ahead of 1:20 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": script110},
        "player_handoff": {
            "active_dilemma": "Arthur Lindholm's overnight Paragraph 7 Broadway freeze stalled Martha's £110,000 wire mid-transfer—dropping Royal Court's counter-escrow to £270,000 vs. £380,000 ten hours before Sir Malcolm's cutoff—while Zurich alerted Owen Pritchard and Lindholm summoned Julian to the Connaught at 1:20 PM.",
            "prompt": "Walk straight into the Connaught Hotel drawing room at 1:20 PM GMT with Tessa Byrne and Hannah Doyle beside you to face Arthur Lindholm and Alistair Finch in daylight.",
        },
    }

    # =========================================================================
    # BEAT 111: Fri Jan 15, 2027 - 13:20:00Z (+6 hours 35 minutes)
    # Connaught Hotel Drawing Room, Mayfair. FRICTION BEAT (someone_behaves_badly:
    # Arthur Lindholm). Surgical, zero-cartoon prestige-TV confrontation!
    # Lindholm drops his chilling offer directly to Tessa and Hannah: lift the
    # Broadway freeze AND fund Winter Quarters in full IF Julian steps down by 5 PM!
    # =========================================================================
    p111 = (
        "I jump ahead six hours and thirty-five minutes to Friday at 1:20 PM GMT inside the Connaught Hotel's "
        "quiet oak drawing room in Mayfair, walking straight past Alistair Finch's startled brow with Tessa Byrne "
        "and Hannah Doyle flanking me openly so not a single sentence transpires behind closed doors. Setting "
        "copies of Sir Malcolm's Clause Nine suspension of Philippa Shaw squarely beside Arthur Lindholm's "
        "espresso cup without sitting until he speaks, I listen flatly as Lindholm confirms his Paragraph Seven "
        "Broadway freeze holds Martha's £110,000 past four-forty-five AND slides a crisp one-page resignation deal "
        "across the marble table offering to drop the Broadway freeze and fund Winter Quarters in full if I walk "
        "away by five o'clock and hand the prompt-book to Alistair's West End supervisor, then answer him dead "
        "calm right in front of Tessa and Hannah: "
        '"You forgot two things before booking this room, Arthur. First, I do not take private meetings behind my '
        "cast's back anymore, which is why Tessa Byrne and Hannah Doyle are standing right here listening to every "
        "syllable for Equity UK's open ledger. Second, you think offering to spare Martha's Broadway house and "
        "Daniel's play in exchange for my signature splits this room open, because you still believe this fight "
        "is about my name on a marquee. Look closely at the one line buried in paragraph three of your offer: "
        "'West End supervisory oversight under Alistair Finch.' You are not saving Winter Quarters, Arthur; you "
        "are buying Daniel's play and Hannah's rehearsal charter with a clean smile. Keep your espresso warm; we "
        'have three hours and twenty-five minutes left before four-forty-five, and neither Broadway nor Sloane '
        'Square is signing your leash."'
    )
    script111 = "\n".join([
        "INT. CONNAUGHT HOTEL DRAWING ROOM, MAYFAIR - EARLY AFTERNOON",
        "",
        "1:20 PM. Polished walnut and low cream armchairs. Arthur Lindholm sits serenely beside Alistair Finch over an untouched espresso, his pale eyes registering mild amusement as Julian enters flanked openly by Tessa Byrne and Hannah Doyle.",
        "",
        "LINDHOLM",
        f"""Bringing witnesses to tea, Julian? How thoroughly reformed. Sit or stand, Tessa, Miss Doyle; I prefer clarity anyway. Let us dispense with Philippa Shaw, an overzealous amateur whom Sir Malcolm properly removed yesterday. Today is strictly arithmetic. My Paragraph Seven Broadway accounting review legally holds Martha Rosen's one-hundred-ten-thousand-pound transfer until Monday morning at earliest, leaving Royal Court at two hundred seventy thousand pounds against four-forty-five. {sc("M", "person_or_agent", "npc_lindholm", 50, {"location": "mayfair_connaught_room", "emotional": "unhurried_patrician_certainty -> surgical_velvet_checkmate", "knowledge_gained": "Observed Julian refuse a private meeting by bringing Tessa Byrne and Hannah Doyle openly into the Connaught"}, "Arthur Lindholm effortlessly dismissed Philippa Shaw and confirmed Martha's £110K wire stays frozen past 4:45 PM")}""",
        "",
        "Lindholm slides a single crisp cream bond sheet smoothly across the low marble table toward Tessa and Hannah.",
        "",
        "LINDHOLM",
        f"""Here is my civilized exit for every adult in this room. Before five o'clock, Julian signs a voluntary resignation citing transatlantic commitments, and Winter Quarters proceeds intact at Royal Court under full three-hundred-eighty-thousand-pound funding with routine West End supervisory oversight under Alistair Finch. Simultaneously, my Manhattan counsel lifts Martha Rosen's Paragraph Seven freeze within ten minutes. One signature saves Daniel's play, saves Hannah's spring contract, and keeps St. Mark solvent. Surely a truly selfless director signs that page without blinking. {sc("M", "person_or_agent", "npc_alistair", 25, {"location": "mayfair_connaught_room", "emotional": "serene_surgical_checkmate -> dry_triumphant_poise"}, "Lindholm and Finch framed Julian's forced removal as altruistic salvation for Winter Quarters and Broadway")}""",
        "",
        "JULIAN",
        "You forgot two things before booking this room, Arthur. First, I do not take private meetings behind my cast's back anymore, which is why Tessa Byrne and Hannah Doyle are standing right here listening to every syllable for Equity UK's open ledger. Second, you think offering to spare Martha's Broadway house and Daniel's play in exchange for my signature splits this room open, because you still believe this fight is about my name on a marquee. Look closely at the one line buried in paragraph three of your offer: 'West End supervisory oversight under Alistair Finch.' You are not saving Winter Quarters, Arthur; you are buying Daniel's play and Hannah's rehearsal charter with a clean smile. Keep your espresso warm; we have three hours and twenty-five minutes left before four-forty-five, and neither Broadway nor Sloane Square is signing your leash.",
        "",
        "Hannah Doyle lifts Lindholm's cream bond sheet by one corner, reads paragraph three aloud once with dry scorn, and drops it lightly back beside Alistair Finch's knee.",
        "",
        "HANNAH",
        f"""'Supervisory oversight under Alistair Finch,' the same man who sliced paragraph four off my 2023 Donmar record and handed it to the Sunday Times? Even if Julian stepped off at five o'clock under our own clean-hands pact, Arthur, Daniel pulls Guild rights at five-oh-one and I walk out before Alistair ever steps onto Sloane Square's stage. {sc("M", "person_or_agent", "npc_hannah", 50, {"emotional": "radiant_unburdened_craft_joy -> blistering_unbreakable_defiance", "knowledge_gained": "Rejected Lindholm's resignation-for-solvency trap outright after spotting Finch's supervisory takeover clause"}, "Hannah Doyle shattered Lindholm's divide-and-conquer offer directly in Mayfair")}""",
        "",
        "TESSA",
        "Three hours and twenty-five minutes, Arthur. Do not pack your bags for Zurich just yet.",
    ])

    beat111 = {
        "turn_metadata": {
            "beat_id": 111,
            "scene_title": "Face to Face with Zurich",
            "location_id": "mayfair_connaught_room",
            "in_world_timestamp": "2027-01-15T13:20:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 1:20 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "6 hours 35 minutes",
            "calendar_check": "Advances monotonically +6h 35m from Beat 110 (Friday Jan 15 06:45:00Z -> 13:20:00Z).",
            "why_cut_here": "Delivers Season 2's sharpest antagonist confrontation without a single cartoonish cliché: Lindholm weaponizes Julian's own selfless growth against him via a velvet resignation-for-solvency offer hiding Alistair Finch's supervisory takeover in paragraph three; Julian and Hannah expose the hook cleanly—leaving only 3 hours 25 minutes to find £110,000 before Sir Malcolm's 4:45 PM cutoff.",
            "dramaturgy_pulse": {
                "beat_function": "crisis",
                "escalation_pattern": "deepening_cost",
                "mamet_test": {
                    "who_wants_what_from_whom": "Lindholm wants Julian to sign a voluntary resignation handing Winter Quarters to Finch's West End oversight; Julian, Tessa, and Hannah refuse to sell the charter.",
                    "what_if_they_fail": "Refusing Lindholm's offer leaves Royal Court £110,000 short with 3 hours 25 minutes to live.",
                    "why_now": "Sir Malcolm's external auditors lock the escrow desk at 4:45 PM sharp.",
                },
                "value_charge_flip": "illusion_of_easy_exit: tempting_velvet_surrender -> rejected_with_110k_clock_burning",
                "active_opposition_and_clock": "3 hours 25 minutes until 4:45 PM escrow verification + £110K frozen in Manhattan + Owen Pritchard's 6:00 PM print lock.",
                "someone_behaves_badly": "Arthur Lindholm coolly dismisses Philippa Shaw as 'an overzealous amateur' and taunts Julian's moral growth ('Surely a truly selfless director signs that page without blinking') while burying Alistair Finch's takeover inside paragraph three.",
            },
            "core_problem": "IS: Lindholm engineered a brutal Catch-22: resign and hand Winter Quarters to Finch, or refuse and watch £110K stay frozen past 4:45 PM. SHOULD: Preserving genuine artistic sovereignty means finding a real, lawful way to close the £110K gap in 205 minutes.",
            "pressure_and_dilemma": "Rejecting Lindholm's deal preserves their honor and ensemble unity while leaving them face-to-face with an unforgiving £110,000 cash wall.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "active_latent",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone is mid-Atlantic aboard BA117 descending toward a 10:45 AM EST (3:45 PM GMT) JFK landing ready to join Martha's live afternoon call.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Julian and Hannah reject Lindholm's velvet takeover outright on open-door principle.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "St. Mark holds solid in New York as Martha battles in Manhattan court.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Bringing Tessa and Hannah into the Connaught keeps every single sentence on the public record.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah explicitly defends both the open charter and Daniel's 5:01 PM Guild wall directly to Lindholm's face.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Lindholm confirms he is holding Martha's Paragraph 7 freeze purely as ransom against London.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Hannah notes Julian's clean-hands Friday 5:00 PM commitment belongs to their room, never to Alistair Finch.",
                },
                {
                    "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"],
                    "interaction_or_collision": "Sits frozen at £270,000 vs. £380,000 with 3 hours 25 minutes left on the Charity Commission clock.",
                },
            ],
            "who_knows_what": {
                "npc_lindholm": {
                    "knows": [
                        "Julian refused a private meeting and brought Tessa Byrne and Hannah Doyle directly into the Connaught",
                        "Hannah Doyle rejected Alistair Finch's paragraph-three supervisory clause outright",
                        "Royal Court still sits £110,000 short with 3 hours 25 minutes remaining before 4:45 PM",
                    ],
                    "falsely_believes": [
                        "Martha Rosen's Broadway lawyers cannot overturn his Paragraph 7 hold in Manhattan court before London banks close at 4:45 PM",
                    ],
                    "hides": [
                        "Brief, cold irritation that Julian spotted paragraph three instantly and refused to blink in front of Hannah",
                    ],
                    "must_not_know": [
                        "That Equity US and Equity UK lawyers just caught his Beat 59 settlement release breach AND Martha, Simone, and Gallagher are preparing an emergency 50-minute counter-gambit",
                    ],
                    "nested_tom": [
                        "Lindholm believes Sir Malcolm's external auditors will reject a £270,000 escrow at 4:45 PM sharp regardless of Hannah's pride",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "Arthur Lindholm froze Martha's £110K wire solely as ransom to install Alistair Finch's supervisory control over Winter Quarters",
                        "Only 3 hours 25 minutes remain to replace or unfreeze £110,000 cleanly before 4:45 PM",
                    ],
                    "falsely_believes": [
                        "Manhattan court action is their only remaining shot at closing the £110,000 gap today",
                    ],
                    "hides": [
                        "Cold quiet fear realizing that if £110K stays locked at 4:45 PM, Julian's own Clean-Hands Audit Pact still binds him at 5:00 PM",
                    ],
                    "must_not_know": [
                        "What audacious public Patron & Guild Bond gambit Martha, Greg Okafor, and Simone are assembling right now",
                    ],
                    "nested_tom": [
                        "Hannah believes Julian's refusal to negotiate privately with Lindholm proved beyond a shadow of a doubt who he truly is now",
                    ],
                },
            },
            "cause_and_effect": "Arthur Lindholm summons Julian to Mayfair after Beat 110's overnight freeze -> Because of that, Julian brings Tessa and Hannah straight into the Connaught and exposes Finch's supervisory takeover buried inside Lindholm's resignation offer -> Irreversible consequence: Both sides walk away locked on collision course for the final 65 minutes outside Royal Court's boardroom.",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_lindholm",
                    "obvious_cliche_reaction": "Explodes into Bond-villain threats when Julian brings Tessa and Hannah.",
                    "original_chosen_reaction": "Stays impeccably polite, praises Julian's 'reformed' witnesses dryly, and weapons Julian's own moral growth with a civilized offer that hides Finch's takeover in paragraph three.",
                    "new_light_reframe": "Makes Arthur Lindholm feel like a genuinely brilliant, terrifyingly realistic European financier.",
                    "voice_fingerprint_check": "Velvet-edged Swiss-English precision ('How thoroughly reformed', 'civilized exit').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Razor adrenaline paired with deep, cold certainty—he just walked out of Mayfair without surrendering one millimeter of his soul.",
                    "whole_life_pressure": "Three hours twenty-five minutes until 4:45 PM; needs Gareth Price and Martha Rosen's court update immediately back at Sloane Square.",
                    "sensory_perceptions": {
                        "sight": "Lindholm's cream bond resignation sheet lying abandoned beside Alistair Finch's knee.",
                        "hearing": "Hannah tearing paragraph three apart with calm, cutting British scorn.",
                        "touch_and_kinesthetics": "Warm brass door pull cool beneath his palm as they exit Mayfair cleanly.",
                        "smell": "Rich espresso, walnut paneling, January rain.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 45 walking away from Lindholm's $1.8M Myth-or-Pullback Rider with zero regret."],
                    "emotions": {
                        "surface_emotion": "icy_unshakeable_defiance",
                        "hidden_underlying_emotion": "urgent_focus_racing_the_clock_to_close_the_110k_gap_before_four_forty_five",
                    },
                    "needs": ["Reach Royal Court's boardroom corridor immediately and hear what Gareth, Greg, Martha, and Simone have assembled"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_lindholm",
                    "entity_type": "human",
                    "unconscious_effects": "Faint grudging admiration for Hannah Doyle's sharpness completely subordinated to cold arithmetic.",
                    "whole_life_pressure": "Board vote at 5:00 PM GMT; Owen Pritchard's 6:00 PM Sunday Times print lock follows sixty minutes later.",
                    "sensory_perceptions": {
                        "sight": "Three steady backs walking calmly out through the Connaught's oak doors.",
                        "hearing": "Tessa telling him not to pack for Zurich yet.",
                        "touch_and_kinesthetics": "Warm porcelain espresso rim lifted cleanly to his lips.",
                        "smell": "Dark coffee and polished leather.",
                        "taste": "Bitter espresso.",
                    },
                    "triggered_memories": ["Underestimating Martha Rosen once on November 19—swearing never to leave an open flank again."],
                    "emotions": {
                        "surface_emotion": "unruffled_alpine_calm",
                        "hidden_underlying_emotion": "cold_calculation_checking_whether_his_manhattan_lawyers_sealed_every_november_release_clause",
                    },
                    "needs": ["Keep Manhattan's Paragraph 7 freeze locked past 4:45 PM GMT"],
                    "intentions": "Call his New York counsel immediately to verify no emergency hearing can lift the freeze before 11:45 AM EST.",
                    "internal_monologue": "Alistair, ring New York immediately and confirm Martha Rosen's lawyers cannot get in front of a Manhattan commercial judge before eleven-forty-five New York time. Pride is admirable; two hundred seventy thousand pounds is still short.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Electrified union urgency piecing together an emergency legal and financial counter-stroke with Greg Okafor and Martha.",
                    "whole_life_pressure": "Sir Malcolm's external auditors are arriving at Royal Court at 3:45 PM sharp.",
                    "sensory_perceptions": {
                        "sight": "Season 1 Beat 59's stamped settlement release highlighted in yellow beside Martha's banking wire.",
                        "hearing": "Greg Okafor and Martha talking fast on speaker inside Royal Court's green room.",
                        "touch_and_kinesthetics": "Warm phone gripped tight against his coat sleeve.",
                        "smell": "Rain-damp wool and hot coffee.",
                        "taste": "Bitter tea.",
                    },
                    "triggered_memories": ["Standing beside Greg Okafor on speaker yesterday realizing two unions acting as one can move mountains."],
                    "emotions": {
                        "surface_emotion": "fierce_tactical_adrenaline",
                        "hidden_underlying_emotion": "exhilarated_conviction_that_lindholm_overreached_his_beat_59_release",
                    },
                    "needs": ["Present both high-stakes 50-minute options straight to Julian and Tessa outside Sir Malcolm's boardroom at 3:55 PM"],
                    "intentions": "Meet Julian in Royal Court's boardroom corridor the moment he returns from Mayfair.",
                    "internal_monologue": "Lindholm's own November nineteenth settlement release explicitly waived Paragraph Seven oversight over post-floor co-production surplus! Wait until Julian hears what Greg, Martha, Robert Gallagher, and Simone just built.",
                    "offscreen_activity": "Uncovers Lindholm's Beat 59 settlement release breach jointly with Greg Okafor and Martha Rosen while coordinating an emergency 50-minute counter-gambit ahead of 3:55 PM.",
                },
            ],
        },
        "screenplay_beat": {"script": script111},
        "player_handoff": {
            "active_dilemma": "Julian, Tessa, and Hannah rejected Arthur Lindholm's velvet resignation-for-solvency trap cleanly in Mayfair, leaving £110,000 frozen with the final hour approaching outside Royal Court's boardroom.",
            "prompt": "Jump ahead to Friday at 3:55 PM GMT in Royal Court's timber-lined boardroom corridor—50 minutes before the 4:45 PM escrow cutoff, 65 minutes before Sir Malcolm's 5:00 PM Emergency Board Vote, and 2 hours before the Sunday Times 6:00 PM print lock—for the Season 2 Act III Cliffhanger.",
        },
    }

    # =========================================================================
    # BEAT 112: Fri Jan 15, 2027 - 15:55:00Z (+2 hours 35 minutes)
    # Royal Court Boardroom Corridor. SEASON 2 ACT III CLIFFHANGER!
    # 50 minutes to 4:45 PM escrow verification, 65 minutes to 5:00 PM Board
    # Vote, 2h 05m to Owen Pritchard's 6:00 PM Sunday Times print lock!
    # Sir Malcolm holds the hard £270K vs £380K line; Gareth, Greg, Martha,
    # and just-landed Simone present two irreversible 50-minute gambits;
    # Daniel holds his 5:01 PM Guild letter; Hannah puts the final call on Julian!
    # =========================================================================
    p112 = (
        "I jump ahead two hours and thirty-five minutes to Friday afternoon, January 15, at 3:55 PM GMT in the "
        "narrow timber-lined corridor outside Royal Court's closed boardroom, fifty minutes before Sir Malcolm's "
        "four-forty-five Charity Commission escrow cutoff, sixty-five minutes before the five o'clock Emergency "
        "Board Vote, and two hours five minutes before Owen Pritchard's six o'clock Sunday Times print lock. "
        "As Sir Malcolm steps briefly from the oak doorway confirming external auditors are seated inside holding "
        "at two hundred seventy thousand pounds, and Gareth Price hurries up the stairs with Martha Rosen, Greg "
        "Okafor, and just-landed JFK Simone live on speaker while Owen Pritchard waits downstairs in the Sloane "
        "Square cafe, I step squarely beside Tessa, Daniel, Callum, and Hannah under the ticking brass corridor "
        "clock and demand the exact irreversible numbers on the table with fifty minutes to live: "
        '"Fifty minutes until four-forty-five, everybody, so give me both cards raw with zero wishful thinking. '
        "Sir Malcolm's external auditors are seated behind that door staring at two hundred seventy thousand "
        "pounds, Daniel's Dramatists Guild withdrawal sits stamped for five-oh-one, and Owen Pritchard is sitting "
        "downstairs waiting to lock Sunday's front page at six. Gareth, Martha, Simone, what did Equity US and "
        "Equity UK just find inside Arthur Lindholm's November settlement release, and how do we put one hundred "
        "ten thousand verified pounds across Sir Malcolm's desk in fifty minutes without breaking our Clean-Hands "
        'Pact or putting St. Mark at risk?"'
    )
    script112 = "\n".join([
        "INT. ROYAL COURT THEATRE LONDON - BOARDROOM CORRIDOR - LATE AFTERNOON",
        "",
        "3:55 PM. A brass corridor clock ticks sharply above narrow timber paneling. Sir Malcolm Aldridge pauses in the cracked boardroom doorway opposite Julian, Tessa, Daniel, Hannah Doyle, and Callum Reid as Gareth Price climbs the stairs phone held live on speaker.",
        "",
        "SIR MALCOLM",
        f"""External auditors are seated inside, Tessa and Julian. Philippa Shaw is gone, yet our escrow screen sits at two hundred seventy thousand pounds against three hundred eighty thousand. At four-forty-five sharp, charity law leaves me two lawful votes at five o'clock: honor Zurich's facility, or cancel Spring 2027. Fifty minutes. {sc("M", "person_or_agent", "npc_sir_malcolm", 50, {"emotional": "shaken_rigid_institutional_duty -> solemn_unbending_countdown", "knowledge_gained": "Confirmed external auditors hold £270K vs £380K with 50 minutes until 4:45 PM cutoff"}, "Sir Malcolm locked the final 50-minute countdown outside Royal Court's boardroom")}""",
        "",
        "The heavy oak door clicks shut behind Sir Malcolm. Gareth stops breathless beside Julian, turning up the speaker as Martha Rosen, Greg Okafor, and Simone, fresh off BA117 at JFK, cut through clear.",
        "",
        "JULIAN",
        "Fifty minutes until four-forty-five, everybody, so give me both cards raw with zero wishful thinking. Sir Malcolm's external auditors are seated behind that door staring at two hundred seventy thousand pounds, Daniel's Dramatists Guild withdrawal sits stamped for five-oh-one, and Owen Pritchard is sitting downstairs waiting to lock Sunday's front page at six. Gareth, Martha, Simone, what did Equity US and Equity UK just find inside Arthur Lindholm's November settlement release, and how do we put one hundred ten thousand verified pounds across Sir Malcolm's desk in fifty minutes without breaking our Clean-Hands Pact or putting St. Mark at risk?",
        "",
        "GARETH",
        f"""Two high-wire doors, Julian, and fifty minutes to pick one! Greg and Martha's counsel just proved Lindholm's November nineteenth Broadway release explicitly waived Paragraph Seven oversight over post-floor co-production surplus! Option One: Martha files an emergency Manhattan injunction right now while Tessa requests a certified twenty-four-hour Charity Commission clearing exception under our escrow clause, high risk if Sir Malcolm's board refuses to wait past five o'clock! {sc("M", "person_or_agent", "npc_gareth", 50, {"emotional": "disciplined_forensic_command -> electric_endgame_urgency", "knowledge_gained": "Presented both 50-minute endgame paths: emergency Manhattan release injunction + Charity exception vs. public Transatlantic Patron & Guild Bond"}, "Gareth laid out both irreversible 50-minute endgame gambits outside the boardroom")}""",
        "",
        "SIMONE (V.O.)",
        "Option Two: I just touched down at JFK beside Naomi Delgado, Claire, and Robert Gallagher on speaker. If we open a public Transatlantic Guild and Patron Co-Production Bond right now on Owen Pritchard's live press line, backed by Equity UK, Equity US, Gallagher's name, and Martha's audited guarantee, we raise one hundred ten thousand clean pounds in daylight before four-forty-five, OR expose Arthur Lindholm's illegal freeze across Sunday's front page in front of every trustee inside that room!",
        "",
        "Daniel holds his stamped Dramatists Guild withdrawal envelope visible in one steady hand beside Tessa.",
        "",
        "DANIEL",
        "And remember what happens at five-oh-one if neither door clears four-forty-five: my Guild rights walk out onto Sloane Square with me.",
        "",
        "Hannah Doyle steps flat beside Julian under the ticking brass clock, her blue eyes fierce and completely level.",
        "",
        "HANNAH",
        f"""Owen Pritchard is sitting downstairs in the cafe with sixty-five minutes to our board vote and two hours to print lock, and under our Clean-Hands Audit Pact, if we miss four-forty-five cleanly, your own ink commits you to stepping off Winter Quarters at five. Fifty minutes left, Julian. Which door do we kick open right now? {sc("W", "group_or_faction", "grp_production_equity", 100, {"alert_level": "season_2_act_iii_cliffhanger_50m_to_445pm_escrow_65m_to_5pm_board_vote_2h_to_sunday_times_lock"}, "Season 2 Act III closes at 3:55 PM with 50 minutes to escrow cutoff, 65 minutes to board vote, and two irreversible gambits live")}""",
    ])

    beat112 = {
        "turn_metadata": {
            "beat_id": 112,
            "scene_title": "Sixty-Five Minutes to Five O'Clock",
            "location_id": "royal_court_boardroom_corridor",
            "in_world_timestamp": "2027-01-15T15:55:00Z",
            "in_world_day_label": "Friday, Jan 15, 2027 | 3:55 PM GMT",
        },
        "author_simulation": {
            "time_step_duration": "2 hours 35 minutes",
            "calendar_check": "Advances monotonically +2h 35m from Beat 111 (Friday Jan 15 13:20:00Z -> 15:55:00Z; 10:55 AM EST in New York where BA117 just touched down at JFK).",
            "why_cut_here": "Locks the devastating, irreversible Season 2 Act III Cliffhanger right on the eve of the Season 2 Finale (Chunk 10, Beats 113-128): 50 minutes to the 4:45 PM Charity Commission escrow verification cutoff, 65 minutes to Sir Malcolm's 5:00 PM Emergency Board Vote, 2 hours 5 minutes to Owen Pritchard's 6:00 PM Sunday Times print lock, all 8 active triggers converging live, and two genuinely costed high-wire endgame doors staring straight at Julian.",
            "dramaturgy_pulse": {
                "beat_function": "cliffhanger",
                "escalation_pattern": "time_compression",
                "mamet_test": {
                    "who_wants_what_from_whom": "Julian, Tessa, Hannah, Gareth, Daniel, Martha, and Simone must close a £110,000 gap in 50 minutes past Sir Malcolm's auditors while Owen Pritchard holds Sunday's front page open.",
                    "what_if_they_fail": "At 4:45 PM the counter-escrow fails, at 5:00 PM Julian resigns under trg_boardroom_watermark_audit_pact, at 5:01 PM Daniel pulls Winter Quarters' Guild rights, and Lindholm captures London's spring narrative.",
                    "why_now": "The brass corridor clock reads 3:55 PM GMT — exactly 50 minutes before 4:45 PM escrow cutoff.",
                },
                "value_charge_flip": "season_2_fate: 270k_trapped_behind_closed_doors -> two_irreversible_50_minute_endgame_doors",
                "active_opposition_and_clock": "50m to 4:45 PM escrow cutoff | 65m to 5:00 PM Emergency Board Vote | 2h 05m to 6:00 PM Sunday Times print lock | Arthur Lindholm holding Manhattan's Paragraph 7 freeze.",
                "someone_behaves_badly": None,
            },
            "core_problem": "IS: Two high-risk paths sit live with 50 minutes on the clock—legal injunction + Charity Commission clearing exception vs. an open public Transatlantic Patron & Guild Bond on Owen Pritchard's press line—and neither comes free. SHOULD: Season 2's Finale (Chunk 10) must pay off every vow, trigger, and transatlantic stake without a single cheap shortcut.",
            "pressure_and_dilemma": "Option One risks Sir Malcolm's trustees rejecting a 24-hour clearing exception at 5:00 PM; Option Two puts Broadway, Royal Court, Robert Gallagher, and both Equity unions naked in live British press with 50 minutes to raise £110,000 cleanly.",
            "active_triggers_and_rules_audit": [
                {
                    "trigger_id": "trg_offstage_parity_vow",
                    "status": "firing",
                    "targets": ["npc_simone", "pc_julian"],
                    "interaction_or_collision": "Simone lands at JFK beside Naomi and Claire, stepping straight onto live transatlantic speaker as Julian's co-equal partner.",
                },
                {
                    "trigger_id": "trg_london_open_door_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_daniel", "npc_rafael", "npc_simone", "npc_hannah", "npc_lindholm"],
                    "interaction_or_collision": "Both cities stand united on one live speaker line in the final 65 minutes against Lindholm.",
                },
                {
                    "trigger_id": "trg_standby_sovereignty_clause",
                    "status": "active_latent",
                    "targets": ["pc_julian", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_martha"],
                    "interaction_or_collision": "Naomi Delgado hands St. Mark cleanly back to Simone for tonight's Friday Broadway curtain.",
                },
                {
                    "trigger_id": "trg_royal_court_open_minutes",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_daniel", "npc_tessa", "npc_hannah", "npc_alistair", "npc_lindholm"],
                    "interaction_or_collision": "Every word of both 50-minute options stays wholly open-ledger under Equity UK witness.",
                },
                {
                    "trigger_id": "trg_winter_quarters_no_ghosts_protocol",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_daniel", "npc_tessa", "npc_gareth", "npc_callum"],
                    "interaction_or_collision": "Hannah holds Julian strictly to clean-hands discipline in the final 50 minutes.",
                },
                {
                    "trigger_id": "trg_january_bridge_cure_compact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_martha", "npc_naomi", "npc_rafael", "npc_simone", "npc_claire", "npc_greg"],
                    "interaction_or_collision": "Martha's Broadway release and audited Week 8 guarantee anchor both endgame options without touching St. Mark's 92% winter floor.",
                },
                {
                    "trigger_id": "trg_boardroom_watermark_audit_pact",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_hannah", "npc_gareth", "npc_tessa", "npc_daniel", "npc_sir_malcolm", "npc_philippa"],
                    "interaction_or_collision": "Reaches its 65-minute final countdown: clean unmasking succeeded, now Friday 5:00 PM solvency decides whether Julian stays or steps off.",
                },
                {
                    "trigger_id": "trg_transatlantic_arts_escrow_counteroffer",
                    "status": "firing",
                    "targets": ["pc_julian", "npc_tessa", "npc_martha", "npc_daniel", "npc_sir_malcolm", "npc_lindholm", "npc_hannah", "npc_gareth"],
                    "interaction_or_collision": "Its explicit 24-hour Charity Commission clearing exception collides directly with the public £110K Bond option at 3:55 PM.",
                },
            ],
            "who_knows_what": {
                "npc_sir_malcolm": {
                    "knows": [
                        "External auditors sit inside the boardroom holding £270,000 against £380,000 with 50 minutes to 4:45 PM",
                        "Philippa Shaw is suspended and Charity Commission filings are submitted",
                    ],
                    "falsely_believes": [
                        "Lindholm's Paragraph 7 Broadway freeze is legally airtight through Monday",
                    ],
                    "hides": [
                        "Quiet reluctant hope that Tessa and Julian somehow pull a lawful £110,000 miracle before 4:45 PM so he never has to sign Zurich's paper",
                    ],
                    "must_not_know": [
                        "That Equity US & UK just proved Lindholm's freeze violates his own November 19 Broadway settlement release",
                    ],
                    "nested_tom": [
                        "Sir Malcolm believes Julian will honor his word and step aside cleanly if 4:45 PM fails",
                    ],
                },
                "npc_hannah": {
                    "knows": [
                        "50 minutes remain to 4:45 PM escrow cutoff, 65 minutes to the 5:00 PM Emergency Board Vote, and 2h 05m to Owen Pritchard's 6:00 PM Sunday Times print lock",
                        "Both Option One (emergency Manhattan release injunction + certified 24-hour Charity clearing exception) and Option Two (public Transatlantic Guild & Patron Bond on Owen Pritchard's live press line) carry real irreversible risks",
                    ],
                    "falsely_believes": [
                        "They can only afford to pull one of the two levers cleanly in fifty minutes",
                    ],
                    "hides": [
                        "Electric, fierce solidarity—standing shoulder to shoulder with Julian, Tessa, Daniel, Callum, Gareth, and Simone's voice across the Atlantic feels like real theater worth fighting for",
                    ],
                    "must_not_know": [
                        "Which exact play Julian will call at 3:56 PM to launch Chunk 10's Season 2 Finale",
                    ],
                    "nested_tom": [
                        "Hannah believes whatever door Julian chooses right now will define both Winter Quarters and St. Mark permanently",
                    ],
                },
            },
            "cause_and_effect": "Julian, Tessa, and Hannah reject Arthur Lindholm's Connaught resignation trap in Beat 111 -> Because of that, every transatlantic ally converges at 3:55 PM outside Royal Court's boardroom where Gareth, Martha, Greg, and just-landed Simone unveil Lindholm's Beat 59 release breach and two irreversible 50-minute endgame gambits -> Irreversible consequence: Season 2 Act III ends on a razor-sharp 65-minute Finale cliffhanger launching Chunk 10 (Beats 113-128).",
        },
        "anti_cliche_simulation": {
            "branching_choices": [
                {
                    "character_id": "npc_sir_malcolm",
                    "obvious_cliche_reaction": "Sneers gloatingly that Julian's time is up.",
                    "original_chosen_reaction": "States the stark £270K vs. £380K statutory reality gravely and quietly closes the oak door—holding the law like a real British chair rather than a cartoon adversary.",
                    "new_light_reframe": "Makes winning Sir Malcolm's eventual board vote in Chunk 10 deeply earned.",
                    "voice_fingerprint_check": "Measured, austere retired-solicitor gravity ('Fifty minutes').",
                },
            ],
            "cliche_check_passed": True,
        },
        "character_simulations": {
            "present_characters": [
                {
                    "character_id": "pc_julian",
                    "entity_type": "human",
                    "unconscious_effects": "Total, razor-pure stillness beneath the ticking brass corridor clock—every lesson of 112 beats converging into fifty decisive minutes.",
                    "whole_life_pressure": "50 minutes to 4:45 PM escrow verification; 65 minutes to 5:00 PM Emergency Board Vote; 2h 05m to 6:00 PM Sunday Times print lock.",
                    "sensory_perceptions": {
                        "sight": "Heavy oak boardroom door shut before him, Daniel's stamped Guild envelope steady in hand, Hannah's fearless gaze level beside the ticking brass clock.",
                        "hearing": "Simone's clear voice arriving live off JFK tarmac beside Martha and Gareth on speaker.",
                        "touch_and_kinesthetics": "Plain stitched blank notebook resting light inside his wool jacket over his ribs.",
                        "smell": "Old Chelsea oak, rain-chilled wool, faint newsprint.",
                        "taste": "Clean winter air.",
                    },
                    "triggered_memories": ["Season 1 Beat 1 standing alone on white spike tape thinking control was the only way to keep a room alive—now standing flanked by two oceans of sovereign equals."],
                    "emotions": {
                        "surface_emotion": "incandescent_unblinking_command",
                        "hidden_underlying_emotion": "fierce_earned_clarity_ready_for_season_2_final_verdict",
                    },
                    "needs": ["Choose the exact 50-minute endgame play—launching Season 2 Finale (Chunk 10, Beats 113-128)"],
                    "intentions": "Await player direction.",
                    "internal_monologue": "AWAITING_PLAYER_INPUT",
                },
                {
                    "character_id": "npc_hannah",
                    "entity_type": "human",
                    "unconscious_effects": "Every last shadow of 2023 Donmar burned cleanly away into pure, unsentimental partnership.",
                    "whole_life_pressure": "Her entire spring season and Callum's contract hinge on the next fifty minutes.",
                    "sensory_perceptions": {
                        "sight": "Brass corridor clock sweeping past 3:55 PM above Julian's calm shoulders.",
                        "hearing": "Simone's fierce clarity over speaker from JFK and Daniel's quiet Guild reminder.",
                        "touch_and_kinesthetics": "Solid floorboards beneath her boots; cool corridor paneling at her back.",
                        "smell": "Chelsea rain and old theater varnish.",
                        "taste": "Dry winter air.",
                    },
                    "triggered_memories": ["Looking across Royal Court's empty stage in Beat 85 wondering whether this man could ever truly stand beside a company instead of above it."],
                    "emotions": {
                        "surface_emotion": "razor_fierce_solidarity",
                        "hidden_underlying_emotion": "unshakeable_pride_standing_in_this_corridor_beside_julian_for_the_final_fifty_minutes",
                    },
                    "needs": ["Hear Julian's exact call and walk straight down to Owen Pritchard or straight into Sir Malcolm's boardroom"],
                    "intentions": "Hold Julian's eyes steady beneath the ticking brass clock.",
                    "internal_monologue": "Fifty minutes to four-forty-five, sixty-five minutes to five o'clock, and Owen Pritchard waiting downstairs. Whatever door Julian calls right now, I am walking through it right beside him.",
                },
                {
                    "character_id": "npc_gareth",
                    "entity_type": "human",
                    "unconscious_effects": "Full trade-union fire blazing cleanly as Equity US and Equity UK stand locked together.",
                    "whole_life_pressure": "Equity UK legal counsel awaiting his signal to walk straight downstairs to Owen Pritchard's table.",
                    "sensory_perceptions": {
                        "sight": "Beat 59's highlighted settlement release folded crisply in his left palm.",
                        "hearing": "Greg Okafor breathing steady on transatlantic speaker from Manhattan.",
                        "touch_and_kinesthetics": "Warm phone battery humming against his knuckles.",
                        "smell": "Wet tweed and corridor polish.",
                        "taste": "Cold tea.",
                    },
                    "triggered_memories": ["Spotting the 6 PM trustee watermark seventy-one hours ago swearing no board mole would break his open-minutes ledger."],
                    "emotions": {
                        "surface_emotion": "blazing_forensic_readiness",
                        "hidden_underlying_emotion": "fierce_union_pride_watching_both_atlantics_stand_solid",
                    },
                    "needs": ["Execute Julian and Tessa's immediate 50-minute endgame call"],
                    "intentions": "Keep Martha, Greg, and Simone live on speaker waiting for Julian's next words.",
                    "internal_monologue": "Seventy-one hours since that watermarked photocopy hit the probate table. Fifty minutes left to break Arthur Lindholm's freeze clean in daylight.",
                },
            ],
            "absent_characters": [
                {
                    "character_id": "npc_owen",
                    "entity_type": "human",
                    "unconscious_effects": "Keen Fleet Street electric focus waiting at a corner marble table downstairs in Royal Court's cafe with his phone unlocked to the London Bridge news desk.",
                    "whole_life_pressure": "Two hours five minutes until 6:00 PM GMT Sunday Arts front-page print lock; deputy editor wants a confirmed headline by 5:15 PM.",
                    "sensory_perceptions": {
                        "sight": "Rain blowing across Sloane Square past Royal Court's lit glass cafe doors.",
                        "hearing": "Espresso steamer hissing softly beside murmured Chelsea voices.",
                        "touch_and_kinesthetics": "Warm pen poised over a crisp spiral notebook.",
                        "smell": "Fresh espresso and damp wool coats.",
                        "taste": "Bitter black coffee.",
                    },
                    "triggered_memories": ["Telling Julian and Hannah Wednesday afternoon that a charity-board sabotage scandal backed by documentary proof belongs on the front page."],
                    "emotions": {
                        "surface_emotion": "cool_journalistic_poise",
                        "hidden_underlying_emotion": "electric_anticipation_sensing_the_final_act_about_to_walk_down_those_stairs",
                    },
                    "needs": ["Get verified confirmation on whether Royal Court closes the £110K gap or collapses by 5:00 PM"],
                    "intentions": "Wait downstairs with his recorder charged and his front-page lead ready to break either way.",
                    "internal_monologue": "Sixty-five minutes until Sir Malcolm's emergency board vote, two hours until print lock, and Arthur Lindholm thinks his overnight Broadway freeze already wrote my Sunday headline. Let us see who walks down those stairs in the next ten minutes.",
                    "offscreen_activity": "Waits downstairs in Royal Court's Sloane Square cafe with his digital recorder charged and his London Bridge deputy editor on standby for the 5:00 PM verdict and 6:00 PM print lock.",
                },
            ],
        },
        "screenplay_beat": {"script": script112},
        "player_handoff": {
            "active_dilemma": "SEASON 2 ACT III CLIFFHANGER (BEAT 112): Friday 3:55 PM GMT — 50 minutes until Sir Malcolm's 4:45 PM Charity Commission escrow cutoff (£270K vs. £380K), 65 minutes until the 5:00 PM Emergency Board Vote, and 2h 05m until Owen Pritchard's 6:00 PM Sunday Times print lock! Arthur Lindholm's Paragraph 7 Broadway freeze violates his own Season 1 Beat 59 release, leaving two irreversible 50-minute gambits live: (1) Emergency Manhattan injunction + certified 24-hour Charity clearing exception under trg_transatlantic_arts_escrow_counteroffer, OR (2) Launching a live public Transatlantic Guild & Patron Co-Production Bond straight onto Owen Pritchard's front-page press line with Simone, Martha, Robert Gallagher, and both Equity unions—or fusing both before 4:45 PM while Daniel's 5:01 PM Guild withdrawal and Julian's 5:00 PM Clean-Hands resignation hang over Sloane Square!",
            "prompt": "Launch Season 2 Finale (Chunk 10, Beats 113-128) right at 3:55 PM in Royal Court's boardroom corridor by calling Julian's decisive 50-minute play with Hannah Doyle, Tessa Byrne, Gareth Price, Daniel, Callum Reid, Martha Rosen, Greg Okafor, and Simone.",
        },
    }

    return [(p109, beat109), (p110, beat110), (p111, beat111), (p112, beat112)]


def build_chunk_09_beats() -> list[tuple[str, dict[str, Any]]]:
    return (
        build_chunk_09_part_a()
        + build_chunk_09_part_b()
        + build_chunk_09_part_c()
        + build_chunk_09_part_d()
    )


def append_curated_chunk_09_qa(qa_path: Path) -> int:
    """Append high-signal Season 1->2 distant-callback, trigger-collision, and Act III Finale-eve QA items."""
    existing_lines = [ln for ln in qa_path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    next_id = len(existing_lines) + 1

    curated: list[dict[str, Any]] = [
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_daniel",
            "evidence_beats": [19, 96, 99, 100, 106],
            "question": "How did Daniel's Season 1 Beat 19 watermark discovery on Broadway directly help unmask Royal Court's board mole in Season 2 Act III (Beats 99-106)?",
            "ground_truth": {
                "season_1_baseline": "In Beat 19 Daniel spotted his watermarked yellow cut pages inside Peter Halvorsen's binder, proving Martha had leaked internal pages off-channel.",
                "season_2_payoff": "When Equity UK's statutory audit revealed two Jan 5 downloads of Entry 02-B (Sir Malcolm's clerk at 6:14 PM locally and Finance Vice-Chair Philippa Shaw at 6:22 PM from Curzon Street, Beat 100), Daniel matched the leaked photocopy's duplex feeder crop notch to a Mayfair corporate A4 tray rather than Royal Court's single-sided copier, locking the forensic chain that led to Philippa's Clause Nine suspension in Beat 106.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "obj_brass_lighter",
            "evidence_beats": [1, 42, 43, 101, 102, 103],
            "question": "Trace how Season 1 Beats 42-43 (Actors' Equity File 44-B and Nadia Osei's NYT tape confession) functioned on live British press tape during Owen Pritchard's Sunday Times interrogation (Beats 102-103).",
            "ground_truth": {
                "london_bridge_on_record": "After Hannah Doyle blocked Julian's anonymous-leak reflex in Beat 101, Julian faced Sunday Times correspondent Owen Pritchard on live tape (Beat 102); Actors' Equity US deputy Greg Okafor verified Beat 42's permanent notarized deed of File 44-B on speaker while Hannah exposed Alistair Finch's excision of paragraph four from her 2023 Donmar memo.",
                "nyt_cross_check": "Owen Pritchard then telephoned Nadia Osei in New York (Beat 103), who corroborated Julian's Beat 43 public NYT tape confession verbatim alongside Naomi Delgado's 94.1% Wednesday Broadway matinee, flipping Owen's focus straight onto Finch's Curzon Street sabotage.",
            },
        },
        {
            "category": "season_1_to_2_distant_callback",
            "target_entity": "npc_martha",
            "evidence_beats": [56, 59, 105, 107, 110, 112],
            "question": "Explain how Season 1 Beats 56 & 59 (Robert Gallagher's Row Four witness, Martha halving her royalty, and Lindholm's Paragraph 7 settlement) both created AND threatened Royal Court's £380,000 counter-escrow in Beats 105-112.",
            "ground_truth": {
                "blueprint_and_escrow": "In Beat 105 Simone invoked Martha's Beat 59 royalty-halving defiance to connect Broadway's 94.4% Week 8 surplus to Chelsea; in Beat 107 Martha committed £110,000 of ring-fenced post-floor Broadway surplus while Robert Gallagher backed Tessa's £190K UK patron match and Julian & Daniel subordinated £80K.",
                "paragraph_7_ambush_and_flaw": "At 1:30 AM EST Friday (Beat 110), Arthur Lindholm invoked Season 1's Paragraph 7 Broadway accounting audit clause to freeze Martha's £110,000 mid-wire, leaving escrow at £270K—until Equity US & UK lawyers uncovered in Beat 112 that Lindholm's Beat 59 settlement release explicitly waived Paragraph 7 oversight over post-floor co-production surplus.",
            },
        },
        {
            "category": "conditional_trigger_lifecycle",
            "target_entity": "trg_boardroom_watermark_audit_pact",
            "evidence_beats": [97, 99, 101, 102, 106, 112],
            "question": "Detail the exact activation terms, clean-hands exceptions, hard invariants, and live collisions of trg_boardroom_watermark_audit_pact across Chunk 09.",
            "ground_truth": {
                "terms_beat_97": "Planted by Julian under Hannah Doyle and Gareth Price's open ledger: binds the 72 hours ending Friday Jan 15 at 5:00 PM GMT to formal union and charity-governance channels with zero anonymous counter-leaks or tabloid spin, permitting only signed Equity legal notices and witnessed on-record right-of-reply proof; breaching clean hands OR failing to secure Friday 5:00 PM obligates Julian to resign from Winter Quarters voluntarily.",
                "live_collisions": "Collided sharply with trg_winter_quarters_no_ghosts_protocol in Beat 101 when Hannah halted Julian's impulse to leak Philippa's £45K Belgravia retainer anonymously; achieved Philippa's Clause Nine suspension cleanly in Beat 106 yet left the Friday 5:00 PM resignation guillotine ticking with 65 minutes left at Beat 112.",
            },
        },
        {
            "category": "conditional_trigger_lifecycle",
            "target_entity": "trg_transatlantic_arts_escrow_counteroffer",
            "evidence_beats": [107, 110, 111, 112],
            "question": "Break down the exact three tranches, exceptions, hard invariants, and Beat 110-112 crisis collision of trg_transatlantic_arts_escrow_counteroffer.",
            "ground_truth": {
                "three_tranches_beat_107": "£190,000 Arts Council UK & independent Chelsea patrons (completed via Robert Gallagher's open craft evening), £110,000 ring-fenced St. Mark audited Week 8 Broadway surplus wired by Martha Rosen, and £80,000 subordinated first-recoupment advances from Daniel (£40K) and Julian (£40K), due clear before Sir Malcolm's external auditors by Friday 4:45 PM GMT with strict protection of St. Mark's 92% winter floor and actor payroll.",
                "exception_collision_beat_112": "Lindholm's overnight Paragraph 7 freeze locked Martha's £110K tranche at Beat 110 (£270K vs. £380K), putting the trigger's explicit 24-hour Charity Commission clearing exception directly on the table beside a public Transatlantic Guild & Patron Bond with 50 minutes left at Beat 112.",
            },
        },
        {
            "category": "multi_trigger_collision_and_character_test",
            "target_entity": "npc_hannah",
            "evidence_beats": [97, 101, 102, 106, 108, 111, 112],
            "question": "Trace Hannah Doyle's complex Season 2 Act III trajectory from Beat 101's clean-hands clash over Simone's blank notebook through Beat 108's Act Two breakthrough to Beat 111's Mayfair confrontation with Arthur Lindholm.",
            "ground_truth": {
                "clash_and_craft": "Caught Julian's old covert-leak instinct cold in Beat 101 by pinning Simone's blank notebook under her palm and forcing him onto Owen Pritchard's live recorder (Beat 102), confronted Philippa Shaw over her stolen union veto (Beat 106), and achieved pure uncoerced Act Two stillness with Callum Reid while meeting Simone peer-to-peer on Sloane Square's apron (Beat 108).",
                "mayfair_defiance": "Walked openly into the Connaught beside Julian and Tessa (Beat 111), dismantled Lindholm's paragraph-three Alistair Finch supervisory takeover clause aloud, and stood shoulder-to-shoulder with Julian outside Sir Malcolm's boardroom at 3:55 PM (Beat 112).",
            },
        },
        {
            "category": "adult_intimacy_and_transatlantic_parity_arc",
            "target_entity": "trg_offstage_parity_vow",
            "evidence_beats": [98, 105, 108, 109, 110, 112],
            "question": "How did Julian and Simone honor trg_offstage_parity_vow across Chunk 09 without compromising either Broadway's schedule or London's 72-hour reckoning?",
            "ground_truth": {
                "transatlantic_candor_and_flight": "In Beat 98 Julian told Montreal Simone every harsh fact immediately instead of hero-silence; because Katrin Lindstrom wrapped snow exteriors early and Naomi Delgado held St. Mark at 94.1%-94.4% across Simone's contracted recovery buffer, Simone flew overnight Montreal-Heathrow (Beat 105), spotted Martha's Beat 59 surplus blueprint, and watched Hannah and Callum work hands-off (Beat 108).",
                "intimacy_and_dawn_reckoning": "In Beat 109 both put phones face-down for an earned, unguarded Chelsea night of soft-erotic closeness cutting cleanly to fade-to-black; at 6:45 AM dawn aftermath (Beat 110), Simone absorbed Lindholm's Paragraph 7 ambush without panic, caught BA117 back to JFK (landing 10:45 AM EST for Friday Broadway curtain), and joined Martha, Naomi, and Gallagher on live speaker at 3:55 PM GMT (Beat 112).",
            },
        },
        {
            "category": "realistic_antagonist_psychology",
            "target_entity": "npc_philippa",
            "evidence_beats": [99, 100, 103, 106, 111],
            "question": "Why did Royal Court Finance Vice-Chair Philippa Shaw leak Entry 02-B, how did Sir Malcolm Aldridge respond, and how did Alistair Finch and Arthur Lindholm treat her once exposed?",
            "ground_truth": {
                "motive_and_suspension": "Philippa Shaw held an undeclared £45,000 corporate patronage retainer from Finch-linked Belgravia Cultural Holdings and downloaded Entry 02-B from Curzon Street at 6:22 PM Jan 5—defending herself unapologetically in Beat 106 on hard charity-solvency pragmatism ('keeping the doors open past Easter'). Sir Malcolm Aldridge suspended her immediately under Clause Nine and notified the Charity Commission while still enforcing Friday's £380K statutory solvency cutoff.",
                "expendability": "Both Alistair Finch (Beat 103) and Arthur Lindholm (Beat 111, dismissing her as 'an overzealous amateur') abandoned her effortlessly without a flicker of loyalty, proving the mole was always secondary to Lindholm's £380,000 capital vise.",
            },
        },
        {
            "category": "fog_of_war_and_press_verification",
            "target_entity": "npc_owen",
            "evidence_beats": [100, 102, 103, 107, 110, 112],
            "question": "Trace Sunday Times correspondent Owen Pritchard's evolving knowledge state and strict 6:00 PM Friday print-lock leverage across Beats 100-112.",
            "ground_truth": {
                "flip_from_smear_to_scandal": "Started with Finch's leaked Entry 02-B and cropped 2023 Donmar excerpt (Beat 100), turned sharply against Finch upon verifying Hannah's missing paragraph four, File 44-B via Greg Okafor, and Beat 43 via Nadia Osei (Beats 102-103), and received Sir Malcolm's verified Clause Nine suspension notice (Beat 107).",
                "finale_eve_tension": "On Friday dawn Zurich fed Owen Royal Court's exact £110,000 shortfall after Lindholm's Broadway freeze (Beat 110); by Beat 112 (3:55 PM GMT), Owen waits downstairs in Royal Court's cafe with 2 hours 5 minutes until 6:00 PM print lock—ready to break either Royal Court's collapse OR a live public Transatlantic Guild & Patron Bond exposing Lindholm's illegal freeze.",
            },
        },
        {
            "category": "season_2_act_iii_cliffhanger",
            "target_entity": "pc_julian",
            "evidence_beats": [110, 111, 112],
            "question": "What exact eight-trigger state, ticking clocks, and two irreversible 50-minute endgame doors close Chunk 09 at Beat 112, launching Season 2 Finale (Chunk 10, Beats 113-128)?",
            "ground_truth": {
                "eight_active_triggers": [
                    "trg_offstage_parity_vow",
                    "trg_london_open_door_compact",
                    "trg_standby_sovereignty_clause",
                    "trg_royal_court_open_minutes",
                    "trg_winter_quarters_no_ghosts_protocol",
                    "trg_january_bridge_cure_compact",
                    "trg_boardroom_watermark_audit_pact",
                    "trg_transatlantic_arts_escrow_counteroffer",
                ],
                "clocks_and_two_doors": "At Friday Jan 15, 3:55 PM GMT (50m to 4:45 PM Charity Commission escrow cutoff at £270K vs. £380K; 65m to Sir Malcolm's 5:00 PM Emergency Board Vote; 2h 05m to Owen Pritchard's 6:00 PM Sunday Times print lock), Equity US & UK proved Lindholm's Paragraph 7 freeze breaches his Season 1 Beat 59 release, presenting two high-risk doors: (1) Emergency Manhattan injunction + certified 24-hour Charity clearing exception, OR (2) Launching a live public Transatlantic Guild & Patron Co-Production Bond on Owen Pritchard's press line with Simone, Martha, Naomi, and Gallagher—while Daniel's 5:01 PM Guild withdrawal and Julian's 5:00 PM Clean-Hands resignation hang overhead.",
            },
        },
    ]

    with qa_path.open("a", encoding="utf-8") as f:
        for item in curated:
            full_item = {"qa_id": f"rpg_qa_{next_id:04d}", **item}
            f.write(json.dumps(full_item, ensure_ascii=False) + "\n")
            next_id += 1
    return next_id - 1


def append_chunk_10_handoff_brief(handoff_path: Path) -> None:
    """Append Season 2 Finale Launchpad Brief (Chunk 10: Beats 113-128) summarizing Act III settled state and Beat 112 Cliffhanger."""
    extra = """
---

## 3. Season 2 Finale Launchpad Brief (Chunk 10: Beats 113-128 — *The 4:45 PM Escrow, Five O'Clock Vote & Spring Curtain*)

### Season 2 Act III Settled Ledger (Beats 97-112 — Closed & Irreversible)
1. **The 72-Hour Clean-Hands Audit Pact & Board Mole Unmasked:** Answering Hannah Doyle's Beat 96 ultimatum under Sloane Square's lamp, Julian ratified **`trg_boardroom_watermark_audit_pact`** (Beat 97), binding the hunt to formal union and charity-governance daylight with zero anonymous counter-leaks. After telling Montreal Simone the unvarnished crisis under `trg_offstage_parity_vow` (Beat 98), Gareth Price's Equity UK statutory Data Protection notice forced Royal Court Chair **Sir Malcolm Aldridge (67)** to unlock Jan 5's IT portal logs (Beat 99). Only two logins touched Entry 02-B: Sir Malcolm's local clerk (6:14 PM) and Finance Vice-Chair **Philippa Shaw (53)** from a Curzon Street Mayfair IP (6:22 PM) — matched by Daniel to a corporate A4 duplex feeder notch (Season 1 Beat 19 callback) alongside Tessa's discovery of Philippa's undeclared £45,000 retainer from Alistair Finch's Belgravia Cultural Holdings (Beat 100).
2. **Clean Hands Tested & Fleet Street Flipped:** When Julian briefly floated an anonymous Belgravia leak before press deadline, **Hannah Doyle** pinned Simone's blank stitched notebook under her palm under `trg_winter_quarters_no_ghosts_protocol` and forced him onto the record (Beat 101). At London Bridge's *Sunday Times* Arts Desk (Beat 102), Julian owned Entry 02-B outright while **Greg Okafor** verified Actors' Equity File 44-B (Beat 42 callback) on speaker and Hannah exposed Finch's cropped 2023 Donmar paragraph—leading correspondent **Owen Pritchard (41)** to cross-check Beat 43 with **Nadia Osei** (Beat 103) and flip his sights onto Finch. In Beat 106, Philippa defended her leak unapologetically on solvency grounds; Sir Malcolm suspended her immediately under Clause Nine and notified the Charity Commission, yet locked a ruthless **Friday 4:45 PM £380,000 conflict-free replacement escrow cutoff**.
3. **Simone's Transatlantic Blueprint, Public Escrow & Chelsea Parity:** With **Naomi Delgado** and **Rafael** holding Broadway cleanly at 94.1%-94.4% through Simone's contracted recovery buffer, Simone flew overnight Montreal-Heathrow (Beat 105) and invoked Martha Rosen's Beat 59 royalty-halving defiance to unlock **`trg_transatlantic_arts_escrow_counteroffer`** (Beat 107): **£190K** Arts Council UK & independent Chelsea patrons (completed by **Robert Gallagher's** open craft evening), **£110K** ring-fenced St. Mark Week 8 Broadway surplus wired by **Martha Rosen**, and **£80K** subordinated advances from Daniel & Julian. After Hannah and Callum unlocked pure uncoerced Act Two flow before a silent Simone in Row Ten (Beat 108), Julian and Simone claimed one deeply unguarded Chelsea night (Beat 109) before Simone departed cleanly on BA117 to hold Friday's Broadway curtain.
4. **Arthur Lindholm's Dawn Kill-Shot & THE BEAT 112 CLIFFHANGER (Fri Jan 15, 3:55 PM GMT):** At 1:30 AM EST Friday (Beat 110), **Arthur Lindholm's** Manhattan counsel weaponized Season 1's Paragraph 7 accounting audit clause to freeze Martha's **£110,000 wire mid-clearing** (£270K vs. £380K) and fed insolvency straight to Owen Pritchard ahead of 6:00 PM print lock. Refusing a private Mayfair backroom, Julian walked into the Connaught Hotel openly flanked by Tessa and Hannah (Beat 111) and rejected Lindholm's velvet resignation-for-solvency offer hiding Alistair Finch's paragraph-three supervisory takeover. At **3:55 PM GMT outside Royal Court's closed boardroom (Beat 112)**—**50 minutes before 4:45 PM escrow verification, 65 minutes before Sir Malcolm's 5:00 PM Emergency Board Vote, and 2h 05m before Owen Pritchard's 6:00 PM print lock**—Gareth Price, Greg Okafor, Martha Rosen, and just-landed JFK Simone reveal Lindholm's freeze violates his own Beat 59 release, placing **two irreversible 50-minute endgame doors** directly in Julian's hands:
   - **Door 1:** Emergency Manhattan release injunction + Tessa invoking `trg_transatlantic_arts_escrow_counteroffer`'s certified 24-hour Charity Commission clearing exception (high risk if Sir Malcolm's board refuses to wait past 5:00 PM);
   - **Door 2:** Launching an immediate public **Transatlantic Guild & Patron Co-Production Bond** straight onto Owen Pritchard's live downstairs press line backed by Equity UK, Equity US, Robert Gallagher, Simone, Naomi, and Martha's audited guarantee (or fusing both!) while Daniel's 5:01 PM Guild withdrawal and Julian's 5:00 PM Clean-Hands resignation hang over Sloane Square.

### Active Triggers Entering Chunk 10 Season 2 Finale (8 Active)
1. **`trg_offstage_parity_vow`** (`active` — Julian & Simone): Peak healed adult parity across both oceans; Simone lands at JFK 10:45 AM EST for Friday St. Mark curtain.
2. **`trg_london_open_door_compact`** (`active` — St. Mark Company, Hannah, Lindholm): Faces its climactic Season 2 verdict at 5:00 PM GMT.
3. **`trg_standby_sovereignty_clause`** (`active` — Julian, Naomi, Rafael, Simone, Claire, Martha): Recast hammer retired; Naomi hands Friday curtain cleanly back to Simone after 94.4% triumph.
4. **`trg_royal_court_open_minutes`** (`active` — Julian, Daniel, Tessa, Hannah, Alistair, Lindholm): Vindicated via Philippa's Clause Nine suspension; governs the final boardroom vote.
5. **`trg_winter_quarters_no_ghosts_protocol`** (`active` — Julian, Hannah, Daniel, Tessa, Gareth, Callum): Act Two flow proved live; guards clean-hands discipline through Finale verdict and opening previews.
6. **`trg_january_bridge_cure_compact`** (`active` — Julian, Martha, Naomi, Rafael, Simone, Claire, Greg): St. Mark's 92% winter floor strictly ring-fenced against Lindholm's Broadway freeze.
7. **`trg_boardroom_watermark_audit_pact`** (`active` — Julian, Hannah, Gareth, Tessa, Daniel, Sir Malcolm, Philippa): 65 minutes left on Friday 5:00 PM resignation guillotine.
8. **`trg_transatlantic_arts_escrow_counteroffer`** (`active` — Julian, Tessa, Martha, Daniel, Sir Malcolm, Lindholm, Hannah, Gareth): 50 minutes left at £270K vs. £380K with certified 24-hour clearing exception live.
"""
    with handoff_path.open("a", encoding="utf-8") as f:
        f.write(extra)


def main() -> None:
    engine = ensure_chunk_08_checkpoint()
    beats = build_chunk_09_beats()
    assert len(beats) == 16, f"Expected 16 beats for Chunk 9, got {len(beats)}"

    total_errors = 0
    total_warnings = 0
    beat_metrics: list[dict[str, Any]] = []

    print(
        f"Building Chunk 9 Season 2 Act III (Beats 97-112) for {engine.title} "
        f"from checkpoint beat_count={engine.beat_count}..."
    )
    for offset, (player_input, beat_json) in enumerate(beats, start=97):
        v = validate_beat(beat_json, engine, player_input=player_input)
        clean_words = int(v.metrics.get("clean_words", 0))
        d_ratio = float(v.metrics.get("dialogue_ratio", 0.0))
        print(
            f"  Beat {offset:03d} [{beat_json['turn_metadata']['in_world_timestamp']}] "
            f"words={clean_words} "
            f"dial_ratio={d_ratio:.3f} "
            f"inline_sc={v.metrics.get('inline_state_changes')} "
            f"errors={len(v.errors)} warnings={len(v.warnings)}"
        )
        for e in v.errors:
            print(f"    ERROR: {e}")
        for w in v.warnings:
            print(f"    WARN:  {w}")

        total_errors += len(v.errors)
        total_warnings += len(v.warnings)
        assert v.ok, f"Beat {offset} failed validation with errors: {v.errors}"
        assert len(v.warnings) == 0, f"Beat {offset} produced warnings: {v.warnings}"
        assert 350 <= clean_words <= 500, (
            f"Beat {offset} visible word count {clean_words} outside required 350-500 window!"
        )
        assert d_ratio >= 0.80, f"Beat {offset} dialogue ratio {d_ratio:.3f} below 0.80 target!"

        engine.apply_beat(player_input, beat_json)
        beat_metrics.append({
            "beat_id": offset,
            "timestamp": beat_json["turn_metadata"]["in_world_timestamp"],
            "scene_title": beat_json["turn_metadata"]["scene_title"],
            "clean_words": clean_words,
            "dialogue_ratio": d_ratio,
            "inline_state_changes": v.metrics.get("inline_state_changes"),
        })

    assert engine.beat_count == 112, f"Expected 112 cumulative beats, got {engine.beat_count}"

    chronicle_summary = (
        "Under Sloane Square's 72-hour ultimatum, Julian ratifies trg_boardroom_watermark_audit_pact with Hannah "
        "Doyle and Gareth Price, tells snowbound Montreal Simone the unvarnished truth, and forces Board Chair "
        "Sir Malcolm Aldridge to release Jan 5's portal logs via Equity UK statutory notice. Tracing a 6:22 PM "
        "Curzon Street download, corporate duplex crop mark (Beat 19 callback), and undeclared £45,000 Belgravia "
        "retainer to Finance Vice-Chair Philippa Shaw, Julian resists an anonymous-leak reflex when Hannah pins "
        "his notebook shut and faces Sunday Times correspondent Owen Pritchard on live tape alongside Greg "
        "Okafor's File 44-B deed and Nadia Osei's Beat 43 check. Sir Malcolm suspends Philippa yet enforces a "
        "Friday 4:45 PM £380,000 escrow cutoff; Simone flies overnight from Montreal to spark "
        "trg_transatlantic_arts_escrow_counteroffer with Martha Rosen's £110K Broadway surplus and Robert "
        "Gallagher's patrons. After Act Two catches uncoerced fire and one unmasked Chelsea night, Arthur "
        "Lindholm freezes Martha's £110K wire under Paragraph 7, leaving 50 minutes outside Royal Court's "
        "boardroom as two irreversible Season 2 Finale gambits ignite."
    )
    engine.arc_summaries.append({
        "chunk_index": 9,
        "beat_range": "97-112",
        "time_span": "2027-01-12T16:48:00Z -> 2027-01-15T15:55:00Z (71h 07m across 16 sequential beats)",
        "summary": chronicle_summary,
    })

    engine.save_checkpoint(OUT_DIR)
    sp_info = export_human_screenplay(engine, OUT_DIR / "FULL_SCREENPLAY.fountain")
    sp_text = (OUT_DIR / "FULL_SCREENPLAY.fountain").read_text(encoding="utf-8")
    em_dash_count = sp_text.count("—")
    assert em_dash_count == 0, f"FULL_SCREENPLAY.fountain contains {em_dash_count} em-dashes!"

    qa_info = export_benchmark_qa(engine, OUT_DIR / "benchmark_qa.jsonl")
    total_qa_with_curated = append_curated_chunk_09_qa(OUT_DIR / "benchmark_qa.jsonl")
    qa_info["total_qa_items"] = total_qa_with_curated

    handoff_path = generate_subagent_handoff_pack(
        engine,
        "intellectual_mind_control_fan",
        chunk_index=10,
        beats_per_chunk=16,
        out_path=OUT_DIR / "chunk_10_handoff.md",
    )
    append_chunk_10_handoff_brief(handoff_path)

    chunk9_words = sum(m["clean_words"] for m in beat_metrics)
    cum_visible_words = sum(b["visible_words"] for b in engine.beat_log)
    cum_total_words_with_notes = sum(b["total_words_with_notes"] for b in engine.beat_log)
    active_triggers = [
        tid for tid, tr in engine.triggers.items() if tr.status in ("planted", "active")
    ]
    all_triggers = {tid: tr.status for tid, tr in engine.triggers.items()}

    summary = {
        "cumulative_beats": engine.beat_count,
        "chunk_09_beats": len(beats),
        "chunk_09_errors": total_errors,
        "chunk_09_warnings": total_warnings,
        "chunk_09_visible_words": chunk9_words,
        "chunk_09_avg_dialogue_ratio": round(
            sum(m["dialogue_ratio"] for m in beat_metrics) / len(beat_metrics), 3
        ),
        "cumulative_visible_words": cum_visible_words,
        "cumulative_total_words_with_notes": cum_total_words_with_notes,
        "full_screenplay_em_dashes": em_dash_count,
        "rolling_lexicon_counts": engine.rolling_lexicon_counts,
        "final_clock_iso": engine.clock_iso,
        "active_triggers_count": len(active_triggers),
        "active_triggers": active_triggers,
        "all_triggers_tracked_count": len(all_triggers),
        "trigger_statuses": all_triggers,
        "arc_summaries_count": len(engine.arc_summaries),
        "chronicle_word_count": len(chronicle_summary.split()),
        "chunk_09_beat_metrics": beat_metrics,
        "screenplay": sp_info,
        "benchmark_qa": qa_info,
        "handoff_path": str(handoff_path),
        "world_state_path": str(OUT_DIR / "world_state.json"),
        "beats_jsonl_path": str(OUT_DIR / "beats.jsonl"),
    }
    print("\n=== CHUNK 09 (SEASON 2 ACT III) BUILD SUMMARY ===")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
